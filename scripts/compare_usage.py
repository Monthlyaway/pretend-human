"""Compare the same sections of a verified collection of academic papers."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import re
import sys
import unicodedata

HAN = r"[\u3400-\u4dbf\u4e00-\u9fff\U00020000-\U000323af]"
EN = r"[a-z][a-z0-9]*(?:['-][a-z0-9]+)*"
WORDS = r"[^\W\d_][^\W_]*(?:['-][^\W_]+)*"
UNITS = {"zh": re.compile(HAN), "en": re.compile(EN),
         "words": re.compile(WORDS), "segmented": re.compile(r"\S+")}
PUNCT = str.maketrans({"‑": "-", "‐": "-", "’": "'"})


def check_collection(manifest, peers, absent):
    """Require a local original for every planned work, even if a section is absent."""
    root = manifest.resolve().parent
    ids, originals = set(), set()
    with manifest.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t")
        keys = {"id", "title", "source", "file"}
        if not keys.issubset(rows.fieldnames or []):
            raise ValueError("The manifest must include id, title, source and file.")
        for row in rows:
            key = (row["id"] or "").strip()
            if not all((row[k] or "").strip() for k in keys):
                raise ValueError(f"Incomplete manifest entry {key or rows.line_num}.")
            path = (root / row["file"].strip()).resolve()
            if key in ids or path in originals:
                raise ValueError(f"Duplicate ID or original for {key}.")
            if root not in path.parents or not path.is_file() or not path.stat().st_size:
                raise ValueError(f"Missing or empty local full text for {key}: {path}")
            if path.suffix.lower() == ".pdf":
                with path.open("rb") as pdf:
                    header = pdf.read(1024)
                    pdf.seek(max(0, path.stat().st_size - 4096))
                    if b"%PDF-" not in header or b"%%EOF" not in pdf.read():
                        raise ValueError(f"Check PDF for {key}: {path}")
            ids.add(key)
            originals.add(path)
    if not ids:
        raise ValueError("The collection is empty.")
    used = [p.stem for files in peers.values() for p in files]
    if len(used) != len(set(used)):
        raise ValueError("A paper occurs twice in the peer groups.")
    excluded = set(absent)
    if not excluded <= ids or excluded.intersection(used):
        raise ValueError("Only omit IDs with no corresponding section.")
    missing = ids - excluded - set(used)
    unknown = set(used) - ids
    if missing or unknown:
        raise ValueError(f"Check the extracted sections. Missing {sorted(missing)}, unknown {sorted(unknown)}.")
    if excluded:
        print("No corresponding section:", ", ".join(sorted(excluded)), file=sys.stderr)


def clean(text, lang):
    text = unicodedata.normalize("NFKC", text).translate(PUNCT)
    if lang == "zh":
        text = re.sub(r"(?<=" + HAN + r")\s+(?=" + HAN + r")", "", text)
    return " ".join(text.lower().split())


def phrase_pattern(phrase, lang):
    if lang == "segmented":
        return re.compile(r"(?<!\S)" + re.escape(phrase) + r"(?!\S)")
    edge = r"[\w'-]" if lang == "words" else r"[a-z0-9-]"
    left = f"(?<!{edge})" if re.match(edge, phrase) else ""
    right = f"(?!{edge})" if re.search(edge + "$", phrase) else ""
    return re.compile(left + re.escape(phrase) + right)


def read_group(files, lang, seen):
    docs = []
    for path in files:
        raw = path.read_text(encoding="utf-8-sig")
        body = "\n".join(clean(p, lang) for p in re.split(r"\n[ \t]*\n", raw))
        size = len(UNITS[lang].findall(body))
        if not size:
            raise ValueError(f"No units in {path}. Check --lang and the extracted text.")
        if body in seen:
            raise ValueError(f"Duplicate reference text in {path} and {seen[body]}.")
        seen[body] = path
        docs.append((path.name, body, size))
    return docs


def sequences(body, lang, n):
    if lang == "zh":
        for run in re.findall(HAN + "+", body):
            for i in range(len(run) - n + 1):
                yield run[i:i+n]
        return
    window = []
    last = 0
    for m in UNITS[lang].finditer(body):
        if body[last:m.start()] != " ":
            window.clear()
        window.append(m.group())
        if len(window) == n:
            yield " ".join(window)
            window.pop(0)
        last = m.end()


def discover(groups, lang, n, top):
    """Select terms from each group, so frequent omissions survive the comparison."""
    terms, counts = {}, {}
    for label, docs in groups.items():
        hits, coverage = Counter(), Counter()
        for name, body, _ in docs:
            local = Counter(sequences(body, lang, n))
            counts[label, name] = local
            hits.update(local)
            coverage.update(local.keys())
        ordered = sorted(hits, key=lambda t: (-coverage[t], -hits[t], t))
        terms.update({s: s for s in ordered[:top]})
    if not terms:
        raise ValueError("No sequences found. Check the language and sequence length.")
    return terms, counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=UNITS, required=True)
    parser.add_argument("--manifest", type=Path, required=True, help="TSV listing all selected full texts.")
    parser.add_argument("--peers", type=Path, nargs="+", required=True,
                        help="Folders of .txt files. Each stem must be a manifest ID.")
    parser.add_argument("--absent-section", nargs="+", default=[],
                        help="IDs whose verified originals lack this section.")
    parser.add_argument("--draft", type=Path)
    parser.add_argument("--revision", type=Path)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--terms", type=Path, help="UTF-8 file with one phrase per line.")
    choice.add_argument("--ngram", type=int, choices=range(1, 7), default=1)
    parser.add_argument("--top", type=int, default=50, help="Candidates per group for automatic discovery.")
    parser.add_argument("--examples", action="store_true", help="Include the first hit in context.")
    args = parser.parse_args()
    if args.top < 1:
        parser.error("--top must be positive.")
    try:
        folders = {}
        for folder in args.peers:
            files = sorted(p for p in folder.glob("*.txt") if p.is_file())
            label = folder.resolve().name
            if not files:
                raise ValueError(f"No .txt files in {folder}.")
            if label in folders or label in ("draft", "revision"):
                raise ValueError(f"Use distinct group names. Repeated label {label!r}.")
            folders[label] = files
        check_collection(args.manifest, folders, args.absent_section)
        groups, seen = {}, {}
        if args.draft:
            groups["draft"] = read_group([args.draft], args.lang, {})
        if args.revision:
            groups["revision"] = read_group([args.revision], args.lang, {})
        for label, files in folders.items():
            groups[label] = read_group(files, args.lang, seen)
        if args.terms:
            lines = args.terms.read_text(encoding="utf-8-sig").splitlines()
            terms = {clean(line, args.lang): line.strip() for line in lines if line.strip()}
            if not terms:
                raise ValueError("Supply at least one term.")
            counts = None
        else:
            terms, counts = discover(groups, args.lang, args.ngram, args.top)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))

    length = {"en": "english_words", "zh": "han_characters",
              "words": "unicode_words", "segmented": "tokens"}[args.lang]
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    extra = ["file", "context"] if args.examples else []
    writer.writerow(["term", "group", "hits", length, "per_10000",
                     "files_with_hits", "files"] + extra)
    for term, original in terms.items():
        pattern = phrase_pattern(term, args.lang)
        for label, docs in groups.items():
            hits = coverage = total = 0
            source = context = ""
            for name, body, size in docs:
                total += size
                count = (counts[label, name][term] if counts is not None
                         else len(pattern.findall(body)))
                hits += count
                coverage += int(count > 0)
                if count and args.examples and not context:
                    match = pattern.search(body)
                    at = match.start() if match else body.find(term)
                    start = max(body.rfind("\n", 0, at) + 1, at - 50)
                    source = name
                    context = body[start:at + len(term) + 50].split("\n", 1)[0]
            example = [source, context] if args.examples else []
            writer.writerow([original, label, hits, total, f"{10000 * hits / total:.2f}",
                             coverage, len(docs)] + example)


if __name__ == "__main__":
    main()
