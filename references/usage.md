# Compare usage

Compare the supplied draft with peer writing before the first trial edit and before revising or translating any other section. Use the [verified full-text collection](workspace.md). Reuse a current profile of the same comparison set for later edits. Even for a short passage, inspect the relevant section and treat small counts cautiously.

## Build a fair comparison

Choose two roles for the reference papers when the materials allow it.

- Read earlier work of the same genre for titles, paragraph length, abstract content, citation placement and how authors move from data to interpretation.
- Read recent work on the same technical problem for names, verb and noun combinations, evaluation terminology and distinctions that older papers could not have made.

For each language, prefer work originally written in that language. Keep the AI draft, the author's own samples and the peer collection separate. Author feedback tells you which patterns to carry forward. Keep abstracts separate from body text, methods separate from surveys where genre matters, and translated abstracts separate from original articles.

For a translation with no existing target-language text, profile the verified target-language examples first. Compare the translated trial with those examples when it exists. Check meaning against the source separately. Frequencies across two languages are not directly comparable.

Use one version of each paper within a comparison. Clean running heads, footers, references, extraction errors, line breaks inside words and repeated captions. Inspect a few passages against the original. Do not count a search result snippet as an article. If only a small sample is available, describe it as a sample.

## Find expressions worth checking

Start with frequent terms and short combinations found in the texts. Read the passages before constructing a list. Put the following on the same footing.

- Phrases that recur across independent references but seem absent from the draft. In a retrieval survey, check *external knowledge* and *knowledge base*.
- Phrases repeated by the draft that seem rare in comparable paragraphs. Inspect each use of *the requested* or “在一定程度上” to find out what the phrase adds.
- Combinations that specify what actually happens, such as *retrieve a passage*, *rerank candidate articles*, “命中标注章节” or “按问题类型分组”.

Use a concordance or inspect repeated short sequences in the actual texts to extend the list. Include competing translations, inflections and technical compounds separately when they represent different choices. A phrase in this guide has no special status.

## Compare the original with peer papers

Use the bundled [comparison script](../scripts/compare_usage.py) with Python 3. It reads local UTF-8 plain text and prints a TSV report. Run from the collection root using the actual path to the script. Create the report directory first. Replace `<script>` with the quoted path to `compare_usage.py` and use the actual file and folder names.

Each peer file is named after its manifest ID, for example `sections/body/classic/P01.txt`. One command compares one kind of section in one language. The script checks that each selected original exists and that IDs match the extracted files before counting. It cannot verify edition, relevance or extraction quality for you. Use `--absent-section P01` only when the complete paper genuinely has no such section. Never use it for a missing full text.

Extract the corresponding section of the original draft into a separate file outside the peer folders. For example, compare English words and two-word combinations in the body of the paper. Save each report separately.

```text
python -X utf8 <script> --lang en --manifest manifest.tsv --peers sections/body/classic sections/body/recent --draft body.txt --ngram 1 > reports/words.tsv
python -X utf8 <script> --lang en --manifest manifest.tsv --peers sections/body/classic sections/body/recent --draft body.txt --ngram 2 --examples > reports/pairs.tsv
```

Automatic discovery collects the top 50 candidates from each group by document coverage, then raw count. Increase `--top` when common function words crowd out relevant vocabulary. Inspect words as well as combinations. Review high and low frequencies in context.

| Input | Setting | Interpretation |
|---|---|---|
| English | `--lang en` | Words, including hyphenated compounds |
| Text with word spaces, such as French or Spanish | `--lang words` | Unicode word forms. Inspect apostrophes, accents and compounds. |
| Chinese or other text with an appropriate tokenizer | `--lang segmented` | Prepare every file using the same word segmentation, with spaces between tokens and punctuation consistently removed or separated. |
| Unsegmented Chinese | `--lang zh` | Han characters as the denominator. Discover recurring character sequences with `--ngram 2` through `--ngram 4` and check candidate words against a field lexicon or the passages. |

For Chinese, count actual words using consistent segmentation or a checked word list. Do not present raw character sequences as segmented words. For other writing systems, prefer a tokenizer suitable for the language, preserve meaningful distinctions and use `segmented` when the built-in word boundaries are inappropriate. Check case-sensitive terms separately if lowercasing merges distinct concepts.

## Check the trial or revision

Keep the original in `--draft`. Once you have a trial or revision, pass the same span of revised text in `--revision`. For a one-paragraph trial, use the original paragraph as the baseline. Use `--terms` with one word or phrase per line for the specific expressions you identified. This mode counts literal, nonoverlapping matches. In segmented mode, spell phrases with the same token spaces as the text. Keep paragraphs separated by blank lines and keep the draft and terms outside the peer folders.

```text
python -X utf8 <script> --lang zh --manifest manifest.tsv --peers sections/abstract/中文期刊 --draft 摘要.txt --revision 修订摘要.txt --terms 用词.txt --examples > reports/摘要.tsv
```

Each report gives raw counts, text length, occurrences per 10,000 units and how many papers contain a term. Longer papers carry more weight in the pooled rate. Inspect coverage and the examples before treating a pattern as typical. Compare rates only with the same language, unit and section.

## Decide what to change

If the draft says “material” ten times, inspect all ten referents. Some may be articles, some sections, some passages. The right revision may introduce three terms and use each repeatedly. On the other hand, *retriever* may be missing from all the early papers and common in recent ones. Keep it when it names the component accurately.

Keep a concise record of the collection, section, counting unit and changes the author chose. Share the findings that matter to the author. Give the phrase, sections compared, count or coverage, one context and the resulting edit. Report extraction limits if they affect the finding. Do not target a frequency, infer authorship from counts or substitute words just to make the numbers converge.
