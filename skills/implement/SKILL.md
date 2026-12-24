---
name: implement
description: "单分支串行实现单个 ticket 或轻量 spec（不建集成分支、worktree 或并发子 agent）。按任务图并行交付整份 spec 请使用 implement-spec。"
disable-model-invocation: true
---

实现用户在单个 ticket 或轻量 spec 中描述的工作。

1. **取回上下文并记录起点**：如果用户传了 ticket 引用，按项目配置的 issue 跟踪器取回（若未配置则提示运行 `/setup-matt-pocock-skills` 或请用户直接提供内容），并在开始前说出其标题；有歧义先询问。动手前记录当前 `HEAD` 作为本次审查基准点（`base_sha`）。
2. **测试先行实现**：在事先约定好的测试接缝（seam）处，尽可能按 `tdd` skill 的红 → 绿循环推进（若 ticket 未约定 seam，先在动手前与用户确认）。
3. **持续验证**：按项目配置定期运行类型检查/静态检查与相关单测，实现完毕后跑一次完整测试套件。
4. **审查与收尾提交**：按 `code-review` skill 以 `base_sha` 为基准点审查本次全部改动（含未提交工作区变更，或先提交再以 `base_sha...HEAD` 审查），修完合理问题并复跑验证；确认当前分支不是受保护主分支（除非用户明确要求）后提交改动，并按需要更新对应 ticket 状态。
