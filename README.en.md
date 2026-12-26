<p align="center">
  <a href="assets/pretend-human-en.gif">
    <img src="https://cdn.jsdelivr.net/gh/Monthlyaway/pretend-human@c9c70b45b02ce01b1f16e1e4f43ff269fb06524c/assets/pretend-human-en.gif" width="100%" alt="pretend-human · Please polish my paper." />
  </a>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Codex-Skill-18181b?style=flat" alt="Codex Skill" /></a>
  <a href="references/workspace.md"><img src="https://img.shields.io/badge/Research-Semantic%20Scholar-18181b?style=flat" alt="Research with Semantic Scholar" /></a>
  <a href="scripts/compare_usage.py"><img src="https://img.shields.io/badge/Python-3-18181b?style=flat" alt="Python 3" /></a>
  <a href="README.md"><strong>简体中文</strong></a>
</p>

**Your paper is due tomorrow. The draft says “it is worth noting” 17 times.**

**pretend-human** is a Codex skill for deep academic editing of AI-generated papers. Attach your Auto Research draft and the assignment brief. Codex looks for filler, gaps in the argument and citations that don’t support the text, then shows you a sample edit.

You don’t need to describe your writing style. Select `$pretend-human` and ask.

```text
Please polish my paper.
```

<details>
<summary>Read the before and after from the animation</summary>

**AI draft**

> The results of the survey indicate that 126 of the 200 students who took part in the survey said they did not start writing their papers until the day they were due.

**Revised**

> Of the 200 students surveyed, 126 (63%) said they started their papers on the day they were due.

The edit drops the filler, keeps the sample size and makes clear that the students reported their own behavior. The numbers are illustrative. Dividing 126 by 200 gives 63%.

</details>

## Get started

You'll need Codex with the **Plan** skill, Chrome for literature searches and Python 3 for frequency analysis. Clone the repository into your Codex skills directory.

```sh
git clone https://github.com/Monthlyaway/pretend-human.git ~/.codex/skills/pretend-human
```

On Windows, use PowerShell.

```powershell
git clone https://github.com/Monthlyaway/pretend-human.git "$HOME\.codex\skills\pretend-human"
```

If you set `CODEX_HOME`, use its `skills` directory instead. Open a new Codex chat and attach the paper or just the passage you want to revise. If you only have a topic or notes, start with **Plan** to work on a first draft.

## How it works

1. **Read the draft.** Codex checks the paper against the assignment or venue guidelines. Each round begins in Plan so you can approve the scope. If you ask for an abstract edit, the body stays intact.
2. **Compare with published work.** After approval, Codex searches [Semantic Scholar](https://www.semanticscholar.org/) in Chrome for papers in the same field, genre and language. It saves all selected full texts in a separate folder before comparing word frequencies, phrases and context across matching sections.
3. **Show a sample edit.** If you have no writing sample, Codex shows the original passage, the revision and the reason for the change. You can see the result before deciding what to apply elsewhere.
4. **Revise the paper.** Once you approve the wider edit, Codex can reorder sections, sharpen the argument and check numbers and citations. It can add comparisons supported by the existing evidence. New research conclusions need supporting evidence and your approval.

For LaTeX, Codex uses a working local toolchain or [Overleaf](https://www.overleaf.com/) in Chrome. If a site needs access, sign in and attach its tab to the chat.

## Explore pretend-human

- [Skill instructions](SKILL.md)
- Research
  - [Chrome, full texts and the writing environment](references/workspace.md)
  - [Compare vocabulary across papers](references/usage.md)
  - [Frequency analysis script](scripts/compare_usage.py)
- Academic editing
  - [Trial edits and manuscript revision](references/writing.md)
  - [Interpreting results with three published examples](references/results.md)
  - [Revise in English](references/english.md)
  - [润色中文论文](references/chinese.md)
