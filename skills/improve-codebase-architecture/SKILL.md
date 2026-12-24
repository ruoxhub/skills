---
name: improve-codebase-architecture
description: 扫描代码库寻找模块加深（把浅模块合并重构为深模块）机会，生成可视化 HTML 报告，并针对选定候选进行交互式追问评审（grilling）。
disable-model-invocation: true
---

# 改进代码库架构（Improve Codebase Architecture）

找出架构摩擦，提出**加深机会**：把浅模块变成深模块的重构，目标是可测试性和 AI 可导航性。

开始前加载 `codebase-design` skill（若当前环境未安装，则按本节核心术语执行）。它拥有本 skill 使用的全部架构词汇（**模块**、**接口**、**实现**、**深度**、**seam**、**适配器**、**杠杆效应**、**局部性**）和原则（删除测试、"接口就是测试面"、"一个适配器 = 假设的 seam，两个 = 真实的 seam"）。每条建议都用这些词，不要漂移到 component、service、API、boundary。

## 过程

### 1. 定范围

YAGNI：加深的回报在于让未来的修改更容易，所以先看近期在变的地方。

- 用户指明了方向（模块、子系统、痛点）：直接采用，跳过热点推断。
- 否则取热点：
  ```sh
  git log --since="6 months ago" --name-only --format= -- . | grep -v '^$' | sort | uniq -c | sort -rn | head -30
  ```
  排除锁文件、生成物和构建产物。历史太短或改动分散没有热点时，放宽时间窗或改按目录聚合。

读领域文档：`GLOSSARY.md`（多上下文仓库先读 `GLOSSARY-MAP.md`，再读相关的每个 `GLOSSARY.md`），以及触及这些区域的 `docs/adr/`。文件不存在就静默继续，不提议创建。

**完成标准**：一份 3 到 8 条的待查路径清单，每条附带入选理由（用户指定，或热点改动次数）。

### 2. 探索

派一个子 agent 探索第 1 步的路径（路径多且互不相干时可并行派多个）。子 agent 有机地探索、不套死板启发式，重点记录这些摩擦：

- 为理解一个概念，必须在许多小模块之间来回跳。
- **浅**模块：接口几乎和实现一样复杂。
- 只为可测试性抽出的纯函数，而真正的 bug 藏在调用方式里（缺乏**局部性**）。
- 紧耦合的模块越过 seam 泄漏。
- 没有测试，或通过当前接口很难测试的部分。

要求子 agent 对每个候选返回：

- **文件**：涉及的文件，关键位置带 `path:line`。
- **摩擦**：一句话，附可核对的证据（调用链、重复逻辑、测试缺口、热点次数）。
- **删除测试结果**：删掉这个浅模块后，复杂度是集中了还是只是挪走了。只有"集中"才算候选。
- **依赖类别**：按已加载的 `codebase-design` skill 中的 `DEEPENING.md` 归类为 `in-process`、`local-substitutable`、`ports & adapters` 或 `mock`（不要假设固定相对路径 `../codebase-design/`）。类别决定加深后怎么测试。
- **ADR 冲突**：与哪条 ADR 冲突（如有）。

子 agent 回来后，亲自打开每个候选的关键 `path:line` 核对证据。核对不住的直接丢掉，不要把子 agent 的猜测写进报告。

**ADR 冲突**：只有摩擦真实到值得重新讨论该 ADR 时才保留候选，并在卡片里标注（例如 _"与 ADR-0007 冲突，但值得重新讨论，因为……"_）。不要列出 ADR 已经否决的理论重构。

**完成标准**：3 到 6 个已核对的候选，每个都齐备上面五项，并按推荐强度排序：`Strong`（证据确凿、收益明确）、`Worth exploring`（证据成立但代价不明）、`Speculative`（信号弱，列出供参考）。核对后不足 3 个就照实报告，不要凑数。

### 3. 写 HTML 报告

按 [HTML-REPORT.md](HTML-REPORT.md) 写一个单文件 HTML 报告（默认通过 CDN 加载 Tailwind 与 Mermaid；离线/受限网络环境改用内联 CSS 与内联 SVG）。它拥有卡片字段、图示模式、样式和语调。

- 位置：项目路径下的 `.tmp/improve-codebase-architecture/`（相对仓库根；目录不存在则先创建），文件名 `architecture-review-<YYYYMMDD-HHMMSS>.html`。
- 尝试打开：Linux `xdg-open <path>`，macOS `open <path>`，Windows `start "" "<path>"`。打不开（无头环境、远程会话）不算失败，告诉用户绝对路径即可。
- 命名：领域概念用 `GLOSSARY.md` 的词（"Order intake 模块"，不说 "FooBarHandler" 或 "Order service"），架构概念用 `codebase-design` 的词。
- 报告语言跟随用户的对话语言。

这一步不要提出接口设计。

**完成标准**：文件已写出，绝对路径已告诉用户，并在聊天里用每个候选一行（标题 + 推荐强度）列出清单，然后问："你想探索其中哪一个？"

### 4. Grilling 循环

用户选定候选后，加载 `grilling` skill（若未安装，则按“逐项追问关键分支、给出推荐选项直至无未决分支”的方式交互评审），和用户一起走这棵决策树：约束、依赖、加深后模块的形状、seam 后面是什么、哪些测试能活下来（按 `DEEPENING.md` 的"替换，不要分层"）。

如当前环境已安装 `domain-modeling` skill，同时加载并在决策落定时就地维护领域文档；若未安装，则按仓库 `docs/agents/domain.md`（如有）直接维护 `GLOSSARY.md` 与 `docs/adr/`。本 skill 规定以下触发点：

- **给加深后的模块命名时用了 `GLOSSARY.md` 里没有的概念**：把术语加进去。
- **把某个模糊术语打磨清楚了**：就地更新 `GLOSSARY.md`。
- **用户以一条关键理由否决了候选**：若满足 ADR 门槛，问 *"要不要我把它记成 ADR，这样以后的架构评审不会再建议它？"* "现在不值得做"这类短暂理由和不言自明的理由跳过。
- **想比较加深后模块的几种接口**：按已加载的 `codebase-design` skill 中的 `DESIGN-IT-TWICE.md` 并行子 agent 模式对比 3 种以上方案。

**完成标准**：以下三种结局之一。

- **采纳**：给出一份简短结论：加深后的模块名、它的接口职责、seam 位置与适配器、要删除的浅模块、替换后的测试面。然后建议下一步（`to-spec` 写成 spec，或 `implement` 直接实现），由用户决定。
- **否决**：理由已按上面的规则处理（记成 ADR 或跳过）。
- **换一个**：回到第 3 步的候选清单。
