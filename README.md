<p align="center">
  <a href="#get-started">
    <img src="assets/pretend-human.svg" width="100%" alt="pretend-human — An author asks where a two-point gain came from. The revised paper traces it to multi-column pages." />
  </a>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Codex-Skill-18181b?style=flat" alt="Codex Skill" /></a>
  <a href="references/workspace.md"><img src="https://img.shields.io/badge/Research-Semantic%20Scholar-18181b?style=flat" alt="Research with Semantic Scholar" /></a>
  <a href="scripts/compare_usage.py"><img src="https://img.shields.io/badge/Python-3-18181b?style=flat" alt="Python 3" /></a>
  <a href="README.zh-CN.md"><img src="https://img.shields.io/badge/README-中文-18181b?style=flat" alt="中文说明" /></a>
</p>

**pretend-human** is a Codex skill for collaborative academic writing across disciplines and languages.

- **Plan together.** Decide what to argue, what to keep and when to stop for your review.
- **Learn from your field.** See which words and phrases recur in papers like yours.
- **Keep your voice.** Show Codex a paragraph you like and tell it what to carry forward.

## See it in action

You have one sentence to explain a table of text recognition scores. What should the reader take away?

**Before**

> As Table 3 shows, system A achieved 90% accuracy and system B achieved 92%.

**After you ask “Where did the gain come from?”**

> Multi-column pages accounted for just 20% of the lines but for all of system B’s two-point advantage.

The example above uses illustrative data. The [results guide](references/results.md) walks through three comparisons using published data.

## Get started

You'll need Codex with the **Plan** skill, Chrome for literature searches and Python 3 for frequency analysis. Clone the repository into your Codex skills directory.

```sh
git clone https://github.com/Monthlyaway/pretend-human.git ~/.codex/skills/pretend-human
```

On Windows, use PowerShell.

```powershell
git clone https://github.com/Monthlyaway/pretend-human.git "$HOME\.codex\skills\pretend-human"
```

If you set `CODEX_HOME`, use its `skills` directory instead. Open a new Codex chat, attach your draft or notes and try this prompt.

```text
$pretend-human
I'm writing a history paper. Help me decide whether to open with
the diary entry or the debate among historians. Let's plan the
introduction first and leave the rest of the draft alone.
```

## How it works

1. **Agree on the scope.** Each round starts with Plan. Codex waits for you to approve the work, whether that’s a literature search, a sample paragraph or a full draft.
2. **Collect comparable papers.** Codex searches [Semantic Scholar](https://www.semanticscholar.org/) in Chrome and saves the selected full texts in a separate folder. If a paper is missing, it pauses the comparison until you supply it or agree on a replacement.
3. **Compare the language.** The included Python 3 script counts words and phrases across papers, section by section. With no draft yet, Codex starts with the reference papers. With a draft, it can also show what changed between revisions.
4. **Review the writing.** Codex returns the agreed work for your review. For LaTeX projects, it uses a working local toolchain or [Overleaf](https://www.overleaf.com/) in Chrome. When a site needs access, sign in and attach its tab to the chat.

## Explore pretend-human

- [Skill instructions](SKILL.md)
- Research
  - [Chrome, full texts and the writing environment](references/workspace.md)
  - [Compare vocabulary across papers](references/usage.md)
  - [Frequency analysis script](scripts/compare_usage.py)
- Writing
  - [Writing and revision](references/writing.md)
  - [Interpreting results](references/results.md)
  - [Writing in English](references/english.md)
  - [中文论文写作](references/chinese.md)
