---
name: implement-spec
description: "用代码实现 /to-spec 和 /to-tickets 的产出。"
disable-model-invocation: true
---

已经给你提供了一份 spec。这份 spec 应当关联着若干 ticket，描述如何实现它。

issue 跟踪器应当已经提供给你了。如果没有，让用户运行 `/setup-matt-pocock-skills`。

目标是在单个**集成分支（integration branch）**上实现整份 spec，并且每个 ticket 都按 issue 跟踪器关闭工作的方式被解决。

这些 ticket 不是一串步骤。它们是一张**任务图（task graph）**，彼此之间有阻塞关系。这意味着总存在一个**前沿（frontier）**，那里是随时可以抓取来做的 ticket。

与子 agent 之间的沟通应当稀疏。主要通过**上下文指针（context pointers）**沟通：指向 spec、ticket、研究笔记和之前的 commit。不要重复指针已经能拿到的信息。

**实现者子 agent（implementer subagents）**在可能时应放到后台运行，以获得最大并发度。

## 步骤

1. 阅读 spec 和 ticket，理解任务图。

2. （可选）用一个**探索子 agent（exploration subagent）**完成 ticket 所需的任何探索，比如相关的代码库文件或外部文档。确保这个探索子 agent 能保存文件：它应当把自己的 markdown 笔记保存在仓库之外的一个目录里，让后续所有子 agent 都能访问。这样**实现者子 agent** 就能专注于实现而不是探索。

3. 创建集成分支。如果 issue 跟踪器通过 PR 关闭工作，或者用户要求，就在第 5 步第一次合并之后开一个 draft PR（在 main 之前没有 commit 的分支是开不了 PR 的），并标记它会关闭该 spec 及其 ticket。

4. 用**实现者子 agent** 实现每个 ticket，每个都在自己的工作树（worktree）和自己的分支上。每个实现者子 agent：
   - 开始前确认自己的工作树基于集成分支，如果不是就重置到集成分支上；
   - 调用 Skill 工具并传 `tdd` 来构建这个 ticket；
   - 在报告完成前，把集成分支的最新提交合并进自己的分支

5. 一旦某个**实现者子 agent** 完成，用一个**合并子 agent（merger subagent）**把它的工作合并到集成分支。

6. 如果这改变了可做 ticket 的**前沿**，就再启动更多**实现者子 agent** 去处理新出现的 ticket。这样能获得最大并发度。

7. 所有 ticket 完成后，在集成分支上调用 Skill 工具并传 `code-review`。在单个**实现者子 agent** 里修掉 code review 提出的所有问题。

8. 如果存在 draft PR，把它标记为可评审。否则，按 issue 跟踪器关闭工作的方式逐个解决 ticket，并汇报集成分支。

9. 清理所有**实现者子 agent** 的工作树。
