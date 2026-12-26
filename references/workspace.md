# Chrome, sources and the writing environment

Use the author's computer and their chosen project. During Plan, inspect existing materials and determine which access the proposed work will require. Wait for approval before downloading the collection, generating project files, editing or compiling.

## Ask for the right tab

Use the Chrome browser surface. Inspect attached tabs first. Reuse the relevant one when it is accessible. If access is missing, give one short instruction in the author's language. Ask only for the tabs needed now. When both are needed, combine the requests.

| Service | 中文 | English |
|---|---|---|
| [Semantic Scholar](https://www.semanticscholar.org/) | 请在电脑的 Chrome 里登录 Semantic Scholar，把打开的标签页附加到这个聊天框。 | Please sign in to Semantic Scholar in Chrome on your computer and attach that tab to this chat. |
| [Overleaf](https://www.overleaf.com/) | 请在电脑的 Chrome 里登录 Overleaf，打开这篇论文的项目，把项目标签页附加到这个聊天框。 | Please sign in to Overleaf in Chrome, open this paper's project and attach the project tab to this chat. |

If the browser client requires manual takeover for sign-in, use its handoff procedure. Leave credentials, verification codes and sign-in to the author. After attachment, verify the site and project before proceeding. If Chrome itself is unavailable, explain the missing access and keep the dependent step pending. Avoid silently switching to a different search service, API, browser or project.

## Search in Semantic Scholar

Use Semantic Scholar's interface in Chrome to search by the author's terms, relevant synonyms, key works and terms used in the target language. Follow references and citing papers to find competing approaches and suitable examples of the genre. Let the author’s proposed audience and question determine the scope. Use supplementary disciplinary indexes or primary archives when the plan calls for them.

Separate sources used to support claims from papers used as writing examples. An archive of letters may supply the evidence for a history paper. History articles written for the intended audience supply a comparison for the prose. Some sources can play both roles.

Choose a finite set of comparable publications under the approved criteria. Account for genre, subject, venue, language and period. Use the author's selected examples. Eliminate duplicate editions and overlapping preprints before counting. Keep differing versions when the differences themselves matter, and label them.

## Collect every selected full text

Use a dedicated folder within the project. An example layout follows. Use the author's existing organization when it serves the same purpose.

```text
paper-references/
  manifest.tsv
  originals/
    P01.pdf
    P02.pdf
  sections/
    abstract/
      classic/P01.txt
      recent/P02.txt
    body/
      classic/P01.txt
      recent/P02.txt
  reports/
```

Keep the manuscript, author samples and search notes out of the peer folders. Use one folder per independently defined comparison set when comparing languages or genres. Keep the source list even when some items are pending.

1. Record each selected work in a UTF-8 tab-separated manifest. Use a stable ID, the original title, a source URL or persistent identifier and the relative path to the local full text. Optional columns can record author, year, edition, group, retrieval status or page range. One row represents one work. For example,

```text
id	title	source	file
P01	Title of the selected study	Source URL or DOI	originals/P01.pdf
```

2. Download the full text from the paper's link, the publisher, a repository or an authorized copy. Prefer PDFs. Use a complete accessible HTML or text edition when needed and identify the format. Copy a verified local copy into the collection when it already exists. Preserve the originals.
3. Open each file. Check title, authors, edition, completeness and readable text against the manifest. Inspect a page or passage against the extraction. Repair encoding, columns and line breaks. Use OCR for scanned text and check it against the page before relying on counts.
4. Reconcile the whole selected list against local files **before frequency analysis**. If an item is missing or unusable, try another accessible full text of the correct version. Keep its entry pending. Ask for the missing file or use Plan to agree on a replacement or revised set. Do not silently drop items, report a partial set as complete or count abstracts as substitutes for full papers.
5. Once the collection is complete, extract each relevant section as one plain UTF-8 file named after its ID. Keep one paper per file. If a genre omits an abstract, record that fact. Analyze a section only against papers that contain it and report that section's denominator. See [Compare usage](usage.md).

## Choose where to revise

For a trial in chat, present the comparison there and leave the source files unchanged. Access to a project for reading does not authorize a trial in the live document.

For an approved file edit, respect the agreed format. For an existing Word document, history journal template or other non-LaTeX project, use its native workflow. If the format is still open and the choice matters, settle it in Plan.

For LaTeX, identify the root file, engine, bibliography tool and any project-specific build instructions. Check the required executables in the local environment, for example `latexmk`, `xelatex`, `lualatex`, `pdflatex`, `bibtex` or `biber`. A missing convenience command alone need not prevent a local build. Use a working local setup unless the author selected Overleaf explicitly. If there is no usable local LaTeX environment, use the attached Overleaf project in Chrome. Leave installations and changes to the author's setup out of the writing task.

Before a wider revision, reread the latest source and the feedback on the trial. Check that the approved scope covers the files you will edit. For Overleaf, verify the project and main file, check for new human edits and preserve the previous version. Reconcile conflicting changes with the author. Edit the agreed files, read them back, compile and examine errors, citations, fonts, figures and page breaks. Verify the output from the environment actually used. Report any unavailable check accurately. Writing access alone does not authorize submission, a public link or inviting collaborators.
