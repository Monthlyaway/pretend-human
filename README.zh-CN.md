<p align="center">
  <a href="#快速开始">
    <img src="assets/pretend-human.svg" width="100%" alt="pretend-human — 作者追问准确率提升的两个百分点来自哪里，修改后的正文给出了答案。" />
  </a>
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Codex-Skill-18181b?style=flat" alt="Codex Skill" /></a>
  <a href="references/workspace.md"><img src="https://img.shields.io/badge/Research-Semantic%20Scholar-18181b?style=flat" alt="Research with Semantic Scholar" /></a>
  <a href="scripts/compare_usage.py"><img src="https://img.shields.io/badge/Python-3-18181b?style=flat" alt="Python 3" /></a>
  <a href="README.md"><img src="https://img.shields.io/badge/README-English-18181b?style=flat" alt="English README" /></a>
</p>

**Auto Research 写完了论文。你读了两段，心想「我什么时候这么说话了？」**

**pretend-human（假装自己是人）** 是一个给 AI 论文初稿做深度学术润色的 Codex Skill。它先试改几段，听你说哪里改对了、哪里把话说过了，再按你的偏好调整全文的结构、论证和措辞。

适用于不同学科、体裁和语言。带上整篇初稿，或者只带一段你怎么看都不顺眼的文字。还在选题或准备从零起草时，可以先用 **Plan**。

## 别念表了，审稿人识字

**AI 初稿**

> 如表 3 所示，系统 A 的识别准确率为 90%，系统 B 为 92%。

**你的批注**

> 表我看了。多出来的两个百分点，来自哪些页面？

**试改**

> 多栏版面的文字只占总行数的五分之一，系统 B 领先的 2 个百分点却全部来自这些页面。

这个判断可以用动图里的示例数据复算。在 800 行单栏文字上，两套系统打平。在 200 行多栏文字上，系统 B 的准确率高出 10 个百分点，多认对了 20 行，恰好占全部 1,000 行的 2%。至于哪个模块起了作用，表 3 回答不了。

如果你说「结果部分就这么写，摘要里别展开」，Codex 会把这条偏好记在对应的章节里。你可以先看一段改得怎么样，再决定是否继续。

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

如果设置过 `CODEX_HOME`，请改用该目录下的 `skills` 文件夹。新建一个 Codex 对话，附上初稿，有原始资料或自己的旧作也可以一起附上。

```text
$pretend-human
这是 Auto Research 写的历史学论文。引言把前人的观点列了两页，
到第三页才提到我最在意的那封信。先用 Plan 和我商量怎么改。
试改一段给我看，等我反馈再改全文。
```

## 一轮润色怎么进行

1. **先读稿，和你定范围。** 每轮修改都先走 Plan。只改摘要就只动摘要。你确认计划后，Codex 才会开始执行。
2. **看看同行怎么写。** 在 Chrome 中用 [Semantic Scholar](https://www.semanticscholar.org/) 查找同领域、同体裁、同语言的论文。把选定的全文收齐到单独目录后，再分章节比较词频、搭配和上下文。
3. **试改后停下来。** 没有个人样稿时，Codex 会挑出有代表性的段落，给你看原文、改稿和修改理由。你可以直接划掉一句话，也可以告诉它哪些写法值得保留。AI 初稿里反复出现的句式，不能代表你的偏好。
4. **按反馈改全文。** 你在 Plan 里确认范围后，Codex 可以重排章节、删去空话、补上原有证据直接支持的分析。新的研究结论会单独拿出来和你核对。交稿前，再检查受影响的引用、数字和术语。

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
