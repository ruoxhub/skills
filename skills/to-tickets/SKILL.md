---
name: to-tickets
description: 把计划、spec 或当前对话拆成一组端到端纵向切片（vertical slice）ticket，声明各自的阻塞依赖边，并发布到已配置的 issue 跟踪器。
disable-model-invocation: true
---

# To Tickets

把一个计划、spec 或对话拆成一组 **ticket**：端到端纵向切片（vertical slice，又称 tracer-bullet / 曳光弹式切片），每个都声明**阻塞**它的那些 ticket。

issue 跟踪器应当已经配置好；若尚未配置，让用户运行 `/setup-matt-pocock-skills`。若仅缺少分诊标签词表（`triage-labels.md`），默认使用 `ready-for-agent` 标签即可，不必阻断。

## 过程

### 1. 收集上下文

基于对话上下文中已有的内容工作。如果用户以参数形式传了一个引用（spec 路径、issue 编号或 URL），取回它并阅读其完整正文与评论。

### 2. 探索代码库（可选）

如果你还没有探索过代码库，就探索一遍，了解代码的当前状态。ticket 的标题和描述应使用项目的领域 glossary 词汇，并尊重你所触及区域的 ADR。

寻找对代码做前置重构（prefactor）以让实现更简单的机会。"先让改动变得容易，再做那个容易的改动。"

### 3. 起草纵向切片

把工作拆成**曳光弹** ticket。

<vertical-slice-rules>

- 每个切片都切出一条狭窄但完整的路径，贯穿每一层（schema、API、UI、测试）：是纵向的，而不是某一层的横向切片
- 一个完成的切片本身就可以演示或验证
- 每个切片的规模控制在一个全新的上下文窗口之内
- 任何前置重构都应先做

</vertical-slice-rules>

给每个 ticket 标出它的**阻塞边**：也就是在它开始之前必须完成的其他 ticket。没有阻塞者的 ticket 可以立即开始。

**大范围重构是纵向切片的例外。** **大范围重构（wide refactor）**是一次机械性变更（重命名一个列、更改一个共享符号的类型），其**影响半径（blast radius）**横跨整个代码库，因此单次编辑会同时破坏成千上万个调用点，任何纵向切片都无法通过。不要强行把它塞进曳光弹；而是按**扩展-收缩（expand–contract）**来排序。先扩展：在旧形式旁边加上新形式，什么都不破坏。然后按影响半径分批迁移调用点（按包、按目录），每批都是自己的 ticket，被那个扩展 ticket 阻塞；因为旧形式仍然存在，CI 能逐批保持绿色。最后收缩：在没有调用者剩余时删除旧形式，这个 ticket 被所有迁移批次阻塞。如果连这些批次单独都无法保持绿色，就保留这个顺序，但让它们共享一个集成分支，并且所有批次都阻塞一个最终的集成与验证 ticket；只在那个点上承诺绿色。

### 4. 向用户提问确认

把提议的拆分以编号列表呈现。对每个 ticket，展示：

- **标题**：简短描述性的名字
- **被谁阻塞（Blocked by）**：哪些其他 ticket（如果有）必须先完成
- **它交付什么**：这个 ticket 让什么端到端的行为跑通

问用户：

- 这个粒度感觉对吗？（太粗 / 太细）
- 阻塞边正确吗：每个 ticket 是否只依赖真正卡住它的 ticket？
- 有没有 ticket 应被合并或进一步拆分？

迭代直到用户批准这份拆分。

### 5. 把 ticket 发布到已配置的跟踪器

发布已批准的 ticket。**如何**发布取决于 `/setup-matt-pocock-skills` 配置的跟踪器；两种情况下 ticket 都一样，只有阻塞边的形态变了：

- **本地文件** → 在 `.scratch/<feature-slug>/issues/<NN>-<slug>.md` 下每个 ticket 写一个文件，按依赖顺序从 `01` 开始编号（阻塞者在前）。文件顶部使用与 `issue-tracker-local.md` 一致的 `Status:` 和 `Blocked by:` 字段，绝不用一个合并文件。
- **远程 issue 跟踪器（GitHub、GitLab 等）** → 按依赖拓扑顺序（先创建无阻塞者的 ticket，再创建下游 ticket）逐个发布 issue，确保阻塞边能引用真实编号。平台有原生阻塞关系就用它；否则在正文顶部写 `Blocked by: #<n>`。若来源是既有父 issue，按跟踪器文档将其关联为子 issue。除非另有指示，打上 `ready-for-agent` 分诊标签。

创建顺序按**拓扑前沿**推进：先发布所有前置阻塞项均已创建的 ticket（纯线性链条即从顶到底依次创建）。

不要关闭或修改任何父 issue。

<local-ticket-template>

# <NN>：<Ticket 标题>

Status: ready-for-agent
Blocked by: none（或阻塞 ticket 编号，如 01, 02）

## 要构建什么

这个 ticket 让什么端到端的行为跑通，从用户的视角描述，而不是逐层列实现。

## 验收标准

- [ ] 验收标准 1
- [ ] 验收标准 2

</local-ticket-template>

<issue-template>

## 父 issue

对跟踪器上父 issue 的引用（如果来源是一个既有 issue，否则省略本节）。

## 要构建什么

这个 ticket 让什么端到端的行为跑通，从用户的视角描述，而不是逐层列实现。

## 验收标准

- [ ] 标准 1
- [ ] 标准 2

## 被谁阻塞

- 对每个阻塞 ticket 的引用，或"无（可立即开始）"。当阻塞者已用原生边设置时，省略本节。

</issue-template>

无论哪种形式，都要避免具体的文件路径或代码片段：它们过时得很快。例外：如果某个原型产出了一段比散文更精确地编码了某个决策的代码片段（状态机、reducer、schema、类型形状），就把它内联并简要说明它来自原型。只保留决策信息丰富的部分，不是可运行的 demo，只要关键的那些。
