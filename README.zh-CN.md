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

**pretend-human（假装自己是人）** 是一个帮你和 Codex 一起写论文的 Skill，适用于不同学科、体裁和语言。

- **先商量，再动笔。** 定好论文要回答什么问题、哪些段落要保留、写到哪里停下来给你看。
- **看看同行怎么写。** 找出同类论文经常用、你的稿子里却很少见的表达。
- **保留自己的写法。** 告诉 Codex 你喜欢哪一段、为什么喜欢，哪些写法值得沿用。

## 别念表了，审稿人识字

假设你有一张文字识别结果表，想在表格下方加一句分析。

**初稿**

> 如表 3 所示，系统 A 的识别准确率为 90%，系统 B 为 92%。

**你追问了一句「多出来的两个百分点，来自哪些页面？」**

> 多栏版面的文字只占总行数的五分之一，系统 B 领先的 2 个百分点却全部来自这些页面。

这里用的是示例数据。[实验分析指南](references/results.md) 里还有三组取自已发表论文的例子，可以对着原表复算。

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

如果设置过 `CODEX_HOME`，请改用该目录下的 `skills` 文件夹。新建一个 Codex 对话，附上草稿或笔记，就可以这样开始。

```text
$pretend-human
我在写一篇历史学论文。引言是从一则日记写起好，还是先介绍史学界的争论？
先和我一起定引言的思路，其他章节保持原样。
```

## 一轮协作怎么进行

1. **确定范围。** 每轮都从 Plan 开始。只查文献、试写一段，还是完成整篇初稿，由你决定。你确认计划后，Codex 才会动手。
2. **收齐文献。** Codex 在 Chrome 中用 [Semantic Scholar](https://www.semanticscholar.org/) 检索，将选定的同类论文全文存入单独目录。遇到缺失的全文，会等你补充或商定替代文献后再统计。
3. **比较用词。** 随附的 Python 3 脚本按章节统计词语和搭配的频次，以及有多少篇论文用过这些表达。还没动笔时可以先看同行的用法，已有草稿时还可以对比修改前后。
4. **交给你审阅。** Codex 按约定交回本轮成果。LaTeX 项目优先在本地编译，本地环境不可用时使用 Chrome 中的 [Overleaf](https://www.overleaf.com/)。需要访问网页时，登录相应网站并把标签页附加到聊天框即可。

## 进一步了解

- [Skill 主文件](SKILL.md)
- 文献与工具
  - [Chrome、参考文献与写作环境](references/workspace.md)
  - [用词对照方法](references/usage.md)
  - [词频分析脚本](scripts/compare_usage.py)
- 论文写作
  - [写作与修订](references/writing.md)
  - [实验结果分析](references/results.md)
  - [中文论文写作](references/chinese.md)
  - [Writing in English](references/english.md)
