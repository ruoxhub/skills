---
name: implement-spec
description: "以任务图 DAG 编排交付整份 /to-spec 与 /to-tickets 产出：创建集成分支，在独立 worktree 中并行调度子 agent 实现、合并并审查。单票轻量实现请使用 implement。"
disable-model-invocation: true
---

已经给你提供了一份 spec。这份 spec 应当关联着若干 ticket，描述如何实现它。

issue 跟踪器应当已经提供给你了。如果没有，让用户运行 `/setup-matt-pocock-skills`。

目标是在单个**集成分支（integration branch）**上实现整份 spec，并且每个 ticket 都按 issue 跟踪器关闭工作的方式被解决。

这些 ticket 不是一串步骤。它们是一张**任务图（task graph）**，彼此之间有阻塞关系。这意味着总存在一个**前沿（frontier）**，那里是随时可以抓取来做的 ticket。

与子 agent 之间的沟通应保持精简，主要通过**上下文指针（context pointers）**传递 spec、ticket、研究笔记和前置 commit，不要重复复述指针里已有的内容。

**实现者子 agent（implementer subagents）**在环境支持时放到后台并行运行，以获得最大并发度；若当前宿主不支持后台子 agent 或 git worktree，则按拓扑前沿顺序在集成分支上逐票串行实现。

## 步骤

1. 阅读 spec 和全部 ticket，理解任务图与阻塞依赖。

2. （可选）用一个**探索子 agent（exploration subagent）**收集相关代码文件或外部文档，将探索笔记写入系统临时目录或会话 scratch 目录（不要污染仓库工作树），供后续实现者通过指针读取，完成后清理。

3. 基于当前仓库的默认集成分支创建本次工作的集成分支，并记录分叉点 commit（`base_sha`）。如果 issue 跟踪器通过 PR 关闭工作，或用户明确要求，在第 5 步完成首次合入后开启 draft PR（领先于目标主分支尚无新提交的分支无法开 PR），并在 PR 描述中关联待关闭的 spec 与 ticket。

4. 为前沿中每个未阻塞的 ticket 启动**实现者子 agent**，各自在独立 worktree 与分支上工作。每个实现者子 agent：
   - 开始前确认工作树干净且基于最新集成分支（仅在工作树干净时对齐到集成分支，避免覆盖未保存改动）；
   - 按 `tdd` skill 的流程实现该 ticket；
   - 报告完成前合并集成分支的最新提交并确认测试通过。

5. 一旦某个**实现者子 agent**完成，用**合并子 agent（merger subagent）**将其分支合入集成分支；如遇冲突先解决冲突并重跑受影响测试，若子 agent 失败则分析根因后重试或退回主流程处理。

6. 合并解锁了新的前沿 ticket 后，继续调度下一批**实现者子 agent**，直至任务图全部完成。

7. 所有 ticket 完成后，在集成分支上以 `base_sha` 为基准点按 `code-review` skill 审查整组改动；将审查发现的问题交给单个**实现者子 agent**修复，并重跑全量测试确认通过。

8. 如果存在 draft PR，将其标记为可评审；否则按项目配置的 issue 跟踪器规范逐个关闭对应 ticket，并汇报集成分支与验证结果。

9. 清理所有临时 worktree 与探索笔记。
