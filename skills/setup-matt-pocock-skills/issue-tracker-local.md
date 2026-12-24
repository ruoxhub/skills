# Issue 跟踪器：本地 Markdown

本仓库的 issue 和 spec 作为 `.scratch/` 下的 markdown 文件存在。

## 约定

- 每个功能一个目录：`.scratch/<feature-slug>/`
- spec 是 `.scratch/<feature-slug>/spec.md`
- 实现类 issue 是每个 ticket 一个文件，位于 `.scratch/<feature-slug>/issues/<NN>-<slug>.md`，从 `01` 开始编号，绝不用一个合并的 ticket 文件
- 分诊与执行状态记录在每个 issue 文件顶部附近的 `Status:` 行（初始通常为 `ready-for-agent` 等规范角色字符串，见 `triage-labels.md`）
- 阻塞关系记录在顶部附近的 `Blocked by:` 行（例如 `Blocked by: none` 或 `Blocked by: 01, 02`）；当列出的所有阻塞文件状态均为 `done` / `closed` / `resolved` 时，该 ticket 解锁
- **关闭实现类 ticket**：将顶部 `Status:` 更新为 `done`，勾选已满足的验收清单项，并在底部 `## Comments` 追加完成说明与提交哈希（commit SHA）
- 评论和对话历史追加到文件底部，在 `## Comments` 标题下

## 当一个 skill 说"发布到 issue 跟踪器"

在 `.scratch/<feature-slug>/` 下创建一个新文件（必要时创建目录）。

## 当一个 skill 说"取回相关的 ticket"

读取所引用路径上的文件。用户通常会直接传路径或 issue 编号。

## Wayfinding 操作（可选扩展）

仅当仓库使用可选的 `wayfinder` 工作流时适用。**地图**是一个文件，每张 ticket 对应一个**子**文件。

- **地图**：`.scratch/<effort>/map.md`（Notes / Decisions-so-far / Fog 正文）。
- **子 ticket**：`.scratch/<effort>/issues/NN-<slug>.md`，从 `01` 开始编号，正文里放那个问题。一行 `Type:` 记录 ticket 类型（`research`/`prototype`/`grilling`/`task`）；一行 `Status:` 记录 `claimed`/`resolved`。
- **阻塞**：顶部附近的一行 `Blocked by: NN, NN`。当它列出的每个文件都是 `resolved` 时，ticket 就是未阻塞的。
- **前沿**：扫描 `.scratch/<effort>/issues/` 下开放、未阻塞、未被认领的文件；编号最小的胜出。
- **认领**：在做任何工作之前设置 `Status: claimed` 并保存。
- **解决**：在 `## Answer` 标题下追加答案，设置 `Status: resolved`，然后往 `map.md` 中地图的 Decisions-so-far 追加一个上下文指针（概述 + 链接）。
