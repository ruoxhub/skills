# Issue 跟踪器：GitLab

本仓库的 issue 和 spec 作为 GitLab issue 存在。所有操作都用 [`glab`](https://gitlab.com/gitlab-org/cli) CLI。

## 约定

- **创建 issue**：`glab issue create --title "..." --description "..."`。多行描述用 heredoc。传 `--description -` 打开编辑器。
- **读取 issue**：`glab issue view <number> --comments`（传 `-F json` 获得机器可读输出）。
- **列出 issue**：`glab issue list -O json`（注：`glab issue list` 使用 `-O json`，`glab issue view`/`glab mr list` 使用 `-F json`），配以合适的 `--label` 过滤。
- **关联父 issue / 子 issue**：在子 issue 描述顶部写 `Part of #<parent>`（若 GitLab 实例支持原生 epic/work-item 层次，也可直接挂到对应父项）。
- **声明阻塞边（Blocked by）**：在支持原生阻塞链接的实例上，通过快捷动作评论添加：`glab issue note <child> --message "/blocked_by #<blocker>"`；免费版或不可用时，退回在子 issue 描述顶部写 `Blocked by: #<n>, #<n>`。
- **在 issue 上评论**：`glab issue note <number> --message "..."`。GitLab 把评论叫 "notes"。
- **打上 / 移除标签**：`glab issue update <number> --label "..."` / `--unlabel "..."`。多个标签可以用逗号分隔，或重复该标志。
- **关闭**：`glab issue close <number>`。`glab issue close` 不接受关闭评论，所以先用 `glab issue note <number> --message "..."` 发布解释，再关闭。
- **合并请求（Merge requests）**：GitLab 把 PR 叫 "merge requests"。用 `glab mr create`、`glab mr view`、`glab mr note` 等，形状与 `gh pr ...` 相同，只是用 `mr` 代替 `pr`、用 `note`/`--message` 代替 `comment`/`--body`。

从 `git remote -v` 推断仓库；在克隆里运行时 `glab` 会自动这么做。

## 把合并请求当作分诊入口

**MR 作为请求入口：`no`。** _（如果本仓库把外部合并请求当作功能请求处理，就设为 `yes`；分诊流程会读取这个标志。）_

当设为 `yes` 时，MR 与 issue 走同样的标签和状态，使用 `glab mr` 的对应命令：

- **读取 MR**：`glab mr view <number> --comments`，diff 用 `glab mr diff <number>`。
- **列出待分诊的外部 MR**：`glab mr list -F json`，然后只保留作者不是项目成员/所有者的 MR（是贡献者的 MR，不是维护者正在进行中的工作）。
- **评论 / 打标签 / 关闭**：`glab mr note`、`glab mr update --label`/`--unlabel`、`glab mr close`。

与 GitHub 不同，GitLab 对 issue 和 MR 分别编号，所以一旦你知道维护者指的是哪个表面，`#42` 就是无歧义的。

## 当一个 skill 说"发布到 issue 跟踪器"

创建一个 GitLab issue。

## 当一个 skill 说"取回相关的 ticket"

运行 `glab issue view <number> --comments`。

## Wayfinding 操作（可选扩展）

仅当仓库使用可选的 `wayfinder` 工作流时适用。**地图**是单个 issue，其**子** issue 是 ticket。

- **地图**：一个打上 `wayfinder:map` 标签的 issue，持有 Notes / Decisions-so-far / Fog 正文。`glab issue create --label wayfinder:map`。（在拥有原生 epic 的 GitLab 版本上，也可以用一个 epic 持有地图；带标签的 issue 在任何地方都能用。）
- **子 ticket**：一个在其描述顶部带有 `Part of #<map>` 的 issue，标签为 `wayfinder:<type>`（`research`/`prototype`/`grilling`/`task`）。一旦被认领，ticket 被指派给驱动它的开发者。
- **阻塞**：GitLab 的**原生阻塞链接**，这是规范且 UI 可见的表达。用 `/blocked_by #<n>` 快捷动作添加它，以 note 形式发布（`glab issue note <child> --message "/blocked_by #<blocker>"`）。原生阻塞链接是 Premium/Ultimate 功能；在免费版（或不可用的地方）退回在描述顶部写一行 `Blocked by: #<n>, #<n>`。当所有阻塞者都已关闭时，ticket 就是未阻塞的。
- **前沿查询**：`glab issue list -O json`，限定到地图的子 issue，丢掉任何有开放阻塞者（指向一个开放 issue 的原生 `blocked_by` 链接（`glab api projects/:id/issues/<child-iid>/links`）、或 `Blocked by` 行里有一个开放 issue）或有受派人的；按地图顺序第一个胜出。
- **认领**：`glab issue update <n> --assignee @me`，这是本次会话的第一次写入。
- **解决**：`glab issue note <n> --message "<answer>"`，然后 `glab issue close <n>`，然后往地图的 Decisions-so-far 追加一个上下文指针（概述 + 链接）。
