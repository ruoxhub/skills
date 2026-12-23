---
name: improve-codebase-architecture
description: 扫描代码库寻找加深（deepening）机会，以可视化 HTML 报告的形式呈现，然后针对你选中的那一个进行 grilling。
disable-model-invocation: true
---

# 改进代码库架构（Improve Codebase Architecture）

暴露架构上的摩擦点，并提出**加深机会（deepening opportunities）**：把浅模块变成深模块的重构。目标是可测试性和 AI 可导航性（AI-navigability）。

这项命令是由项目的领域模型*启发*的，并建立在一套共享的设计词汇之上：

- 调用 Skill 工具并传 "codebase-design"，获取架构词汇（**模块**、**接口**、**深度**、**seam**、**适配器**、**杠杆效应**、**局部性**）及其原则（删除测试（deletion test）、"接口就是测试面"、"一个适配器 = 假设的 seam，两个 = 真实的 seam"）。在每个建议里都准确地使用这些词，不要漂移到 "component"、"service"、"API" 或 "boundary"。
- `GLOSSARY.md` 中的领域语言为好 seam 提供命名；`docs/adr/` 中的 ADR 记录了这项命令不应重新翻案的决定。

## 过程

### 1. 探索

**扫描之前先定范围：YAGNI。** 加深一个模块的回报在于让未来对它的修改更容易，所以对代码库中近期发生过变化的部分给予额外权重。在看之前先决定*往哪看*：

- 如果用户指明了方向（某个模块、子系统、痛点），就采用它，跳过下面的推断。
- 否则，往回翻足够长的一段 commit 历史（`git log --oneline`）去找代码库的热点，即反复出现的文件和区域，让这些路径先牵引你的注意力。如果改动是分散的、没有明确热点，就扩大网。

先阅读项目的领域 glossary（`GLOSSARY.md`），以及你所触及区域的任何 ADR。

然后派一个子 agent 走一遍代码库。不要遵循死板的启发式；有机地探索，并记录你在哪里感受到摩擦：

- 哪里为了理解一个概念，必须在许多小模块之间来回跳？
- 哪些模块是**浅**的，接口几乎和实现一样复杂？
- 哪些地方仅为可测试性而抽出了纯函数，而真正的 bug 藏在它们如何被调用上（缺乏**局部性**）？
- 哪些地方紧密耦合的模块越过 seam 泄漏了出来？
- 代码库的哪些部分没有测试，或者通过当前接口很难测试？

对你怀疑是浅的地方应用**删除测试**：删掉它会让复杂度集中，还是只是把它挪走？"是，会集中"才是你想要的信号。

### 2. 以 HTML 报告呈现候选

写一个自包含的 HTML 文件到操作系统临时目录，这样什么都不会落到仓库里。从 `$TMPDIR` 解析临时目录，回退到 `/tmp`（Windows 上是 `%TEMP%`），写入 `<tmpdir>/architecture-review-<timestamp>.html`，让每次运行都得到一个新文件。为用户打开它（Linux 上 `xdg-open <path>`，macOS 上 `open <path>`，Windows 上 `start <path>`），并告诉他们绝对路径。

报告用 **CDN 引入的 Tailwind** 做布局和样式，用 **CDN 引入的 Mermaid** 在能用图/流程/时序可靠表达结构时画图。把 Mermaid 与手工制作的 CSS/SVG 视觉混用：当关系是图形状的（调用图、依赖、时序）就用 Mermaid；当你想要更具编辑感的东西（体量图、剖面图、折叠动画）就用手工搭建的 div/SVG。每个候选都配一个**改造前/改造后的可视化**。要有视觉表现力。

对每个候选，渲染一张卡片，包含：

- **文件（Files）**：涉及哪些文件/模块
- **问题（Problem）**：为什么当前架构造成了摩擦
- **解决方案（Solution）**：用平实的语言描述会改变什么
- **收益（Benefits）**：用局部性和杠杆效应来解释，以及测试会如何改善
- **改造前 / 改造后图（Before / After diagram）**：并排、手绘风格，展示其浅与加深
- **推荐强度（Recommendation strength）**：`Strong`、`Worth exploring`、`Speculative` 之一，以徽标呈现

报告结尾给出一个**首要推荐（Top recommendation）**一节：你会先处理哪个候选，以及为什么。

**领域用 GLOSSARY.md 的词汇，架构用 `/codebase-design` 的词汇。** 如果 `GLOSSARY.md` 定义了 "Order"，就说 "Order intake 模块"，而不是 "FooBarHandler"，也不是 "Order service"。

**ADR 冲突**：如果一个候选与既有 ADR 相矛盾，只有当摩擦足够真实、值得重新审视该 ADR 时才呈现它。在卡片里清楚标注（例如一个警告提示框：_"与 ADR-0007 冲突，但值得重新讨论，因为……"_）。不要列出每个 ADR 禁止的理论重构。

完整的 HTML 脚手架、图示模式和样式指导见 [HTML-REPORT.md](HTML-REPORT.md)。

现在还不要提出接口。文件写好后，问用户："你想探索其中哪一个？"

### 3. Grilling 循环

一旦用户选定某个候选，调用 Skill 工具并传 "grilling"，和他们一起走这棵决策树：约束、依赖、加深后模块的形状、seam 后面是什么、哪些测试能活下来。

决策落定时副作用就地发生；调用 Skill 工具并传 "domain-modeling"，在此过程中保持领域模型最新：

- **给加深后的模块命名时用了一个不在 `GLOSSARY.md` 里的概念？** 把这个术语加到 `GLOSSARY.md`。文件不存在就惰性创建。
- **对话中把某个模糊术语打磨清楚了？** 就地更新 `GLOSSARY.md`。
- **用户以一条承重理由拒绝了这个候选？** 提议一个 ADR，措辞为：_"要不要我把它记成 ADR，这样未来的架构评审就不会再重复建议它？"_ 只有当未来探索者确实需要这条理由来避免重复建议时才提议；跳过短暂的理由（"现在不值得做"）和不言自明的理由。
- **想探索加深后模块的备选接口？** 调用 Skill 工具并传 "codebase-design"，使用它的 design-it-twice 并行子 agent 模式。
