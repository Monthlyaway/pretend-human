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

**Auto Research finished the draft. Two paragraphs in, you think, “I’d never say that.”**

**pretend-human** is a Codex skill for deep academic editing of AI-generated drafts. It revises a few passages, learns what you’d keep or change, and uses that feedback to sharpen the argument, structure and prose.

Bring a whole manuscript or just the paragraph that bothers you. The skill works across disciplines, genres and languages. If you’re choosing a topic or starting from notes, start with **Plan**.

## The reviewers can read Table 3

**AI draft**

> As Table 3 shows, system A achieved 90% accuracy and system B achieved 92%.

**Your margin note**

> I’ve seen the table. Which pages account for those two points?

**Trial edit**

> Multi-column pages accounted for just 20% of the lines but for all of system B’s two-point advantage.

You can check the claim against the example in the animation. The systems tied on the 800 single-column lines. On the 200 multi-column lines, B scored 80% to A’s 70%. That’s 20 more correct lines out of 1,000 overall. The table can’t tell us which component made the difference.

You might say, “Do that in the results. Keep the breakdown out of the abstract.” Codex records where that preference applies. You get to see the edit before deciding how far to take it.

## Get started

You'll need Codex with the **Plan** skill, Chrome for literature searches and Python 3 for frequency analysis. Clone the repository into your Codex skills directory.

```sh
git clone https://github.com/Monthlyaway/pretend-human.git ~/.codex/skills/pretend-human
```

On Windows, use PowerShell.

```powershell
git clone https://github.com/Monthlyaway/pretend-human.git "$HOME\.codex\skills\pretend-human"
```

If you set `CODEX_HOME`, use its `skills` directory instead. Open a new Codex chat and attach the draft. You can include source material or a sample of your own writing.

```text
$pretend-human
Auto Research wrote this history paper. The introduction spends two
pages on other historians before it gets to the letter I care about.
Let's use Plan to agree on the edit. Show me one revised passage
and wait for my feedback before revising the rest.
```

## How a revision works

1. **Decide what’s open to change.** Codex reads the draft and starts each round in Plan. Ask for an abstract edit and the body stays intact. Work begins once you approve the plan.
2. **See how your field writes.** Codex searches [Semantic Scholar](https://www.semanticscholar.org/) in Chrome for papers in the same field, genre and language. It saves all selected full texts in a separate folder before comparing word frequencies, phrases and context across matching sections.
3. **Review a trial edit.** If you have no writing sample, Codex shows the original, the revision and the reason for the change. Cross out a sentence or point to a choice worth keeping. A habit in an AI draft says little about your own preferences.
4. **Apply your feedback.** Once you approve the wider revision in Plan, Codex can reorder sections, cut filler and bring out comparisons the evidence supports. New research conclusions need supporting evidence and your approval. Codex checks the affected citations, numbers and terms before handing back the paper.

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
