<p align="center">
  <a href="assets/pretend-human-zh.gif">
    <img src="https://cdn.jsdelivr.net/gh/Monthlyaway/pretend-human@c9c70b45b02ce01b1f16e1e4f43ff269fb06524c/assets/pretend-human-zh.gif" width="100%" alt="pretend-human · 帮我润色一下论文" />
  </a>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Codex-Skill-18181b?style=flat" alt="Codex Skill" /></a>
  <a href="references/workspace.md"><img src="https://img.shields.io/badge/Research-Semantic%20Scholar-18181b?style=flat" alt="Research with Semantic Scholar" /></a>
  <a href="scripts/compare_usage.py"><img src="https://img.shields.io/badge/Python-3-18181b?style=flat" alt="Python 3" /></a>
  <a href="README.en.md"><strong>English</strong></a>
</p>

**论文明天交，gpt写的初稿里还有 17 个「仅仅xxx未必代表xxx」**

**pretend-human（假装自己是人）** 是一个给 AI 论文初稿做深度润色的 Codex Skill。把 Auto Research 写的初稿和作业要求附上，它会找出重复的套话、没讲清楚的论证和对不上原文的引用，先改一段给你看。

你不用先想好要什么文风。选中 `$pretend-human`，说一句就行。

```text
帮我润色一下论文
```

<details>
<summary>看润色前后对照（动图文字版）</summary>

**AI 初稿**

> 根据本次问卷调查的结果可以看出，在参与调查的 200 名学生中，有 126 名学生表示，自己直到论文截止当天才开始动笔。

**润色后**

> 200 名受访学生中，126 人（63%）表示，自己到论文提交的最后一天才动笔。

删掉开头的套话，保留样本量和学生自述，补上读者关心的比例。这里的数字是演示用的，63% 由 126 ÷ 200 算出。

</details>

## 快速开始

请先确认 Codex 中可以使用 **Plan** 技能。文献检索会用到 Chrome，词频分析需要 Python 3。

把仓库克隆到 Codex 的技能目录。Windows 用户可以在 PowerShell 里运行下面的命令。

```powershell
git clone https://github.com/Monthlyaway/pretend-human.git "$HOME\.codex\skills\pretend-human"
```

在 macOS 或 Linux 上运行下面的命令。

```sh
git clone https://github.com/Monthlyaway/pretend-human.git ~/.codex/skills/pretend-human
```

如果设置过 `CODEX_HOME`，请改用该目录下的 `skills` 文件夹。安装后新建一个 Codex 对话，附上整篇论文或要改的段落。只有选题或笔记时，先用 **Plan** 准备初稿。

## 它会怎么改

1. **读稿。** Codex 对照作业要求或投稿规范找出最值得改的地方。每轮修改前先用 Plan 确认范围。只让它改摘要，正文就保持原样。
2. **对照同类论文。** 获批后，它在 Chrome 中用 [Semantic Scholar](https://www.semanticscholar.org/) 检索同领域、同体裁、同语言的论文，把选定的全文收齐到单独目录，再按章节比较词频、搭配和上下文。
3. **试改。** 没有自己的写作样本也没关系。Codex 会挑一段，把改前、改后和修改理由摆在一起。你看过再决定哪些改法适合全文。
4. **润色全文。** 经你确认后，它会调整结构、理顺论证、核对数字和引用。原有证据足以支持的分析可以写进正文。新的研究结论需要另有依据，并由你确认。

LaTeX 项目优先在本地编译。缺少本地环境时，使用 Chrome 中的 [Overleaf](https://www.overleaf.com/)。需要访问网页时，登录相应网站，把标签页附加到聊天框即可。

## 进一步了解

- [Skill 主文件](SKILL.md)
- 文献与工具
  - [Chrome、参考文献与写作环境](references/workspace.md)
  - [用词对照方法](references/usage.md)
  - [词频分析脚本](scripts/compare_usage.py)
- 学术润色
  - [试改与全文修订](references/writing.md)
  - [怎样读表，附三组可复算的论文实例](references/results.md)
  - [润色中文论文](references/chinese.md)
  - [Revise in English](references/english.md)
