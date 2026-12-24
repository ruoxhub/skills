---
name: setup-matt-pocock-skills
description: "为本仓库配置这套工程 skill：设置它的 issue 跟踪器、分诊标签词表和领域文档布局。在其他工程 skill 首次使用之前运行一次。"
disable-model-invocation: true
---

# Setup Matt Pocock's Skills

搭建这些工程 skill 所默认依赖的按仓库配置：

- **Issue 跟踪器**：issue 存在哪里（默认 GitHub；本地 markdown 也开箱即支持）
- **分诊标签**：用于五个规范分诊角色的字符串
- **领域文档**：`GLOSSARY.md` 和 ADR 存在哪里，以及读取它们的消费方规则

这是一个提示词驱动的 skill，不是确定性脚本。先探索，呈现你发现的东西，与用户确认，然后再写入。

## 过程

### 1. 探索

查看当前仓库以了解其初始状态。读到什么算什么，不要假设：

- `git remote -v` 和 `.git/config`：这是 GitHub 仓库吗？哪一个？
- 仓库根目录的 `AGENTS.md` 和 `CLAUDE.md`：是否存在其中之一？其中是否已有 `## Agent skills` 一节？
- 仓库根目录的 `GLOSSARY.md` 和 `GLOSSARY-MAP.md`
- `docs/adr/` 以及任何 `src/*/docs/adr/` 目录
- `docs/agents/`：这个 skill 之前的产出是否已经存在？
- `.scratch/`：表明本地 markdown issue 跟踪器的约定已在使用的信号
- 标签消费方 skill 是否已安装？（如 `triage`、`to-spec`、`to-tickets` 中任意一个存在。）只要其中任一消费方存在，就运行 B 节以生成 `triage-labels.md`。
- monorepo 信号：`pnpm-workspace.yaml`、`package.json` 里的 `workspaces` 字段，或 `packages/*` 下填满了内容并各自带有 `src/`。这些只会出现在真正的大型多包仓库里；它们缺失就意味着单上下文，几乎每个仓库都是如此。

### 2. 呈现发现并提问

总结哪些已存在、哪些缺失。然后按顺序处理各节。一节，一个答案，然后下一节。

每一节都以推荐的答案开头，这样用户一个词就能接受。只有当选择确实分叉时才给一行解释；当探索已经确定了答案时就整节跳过（无标签消费方 skill 时跳过 B 节，没有 monorepo 时跳过 C 节）。

**A 节：Issue 跟踪器。**

> 解释：这里的 "issue 跟踪器" 是 issue 在本仓库中存放的地方。`to-tickets`、`triage` 和 `to-spec` 这类 skill 会读写它。它们需要知道是调用 `gh issue create`、在 `.scratch/` 下写一个 markdown 文件，还是遵循你描述的某种其他流程。选你实际在本仓库跟踪工作的地方。

默认立场：这些 skill 是为 GitHub 设计的。如果某个 `git remote` 指向 GitHub，就提议它。如果某个 `git remote` 指向 GitLab（`gitlab.com` 或自托管主机），就提议 GitLab。否则（或如果用户更愿意），提供这些选项：

- **GitHub**：issue 存在仓库的 GitHub Issues 里（使用 `gh` CLI）
- **GitLab**：issue 存在仓库的 GitLab Issues 里（使用 [`glab`](https://gitlab.com/gitlab-org/cli) CLI）
- **本地 markdown**：issue 作为本仓库 `.scratch/<feature>/` 下的文件存在（适合单人项目或没有 remote 的仓库）
- **其他**（Jira、Linear 等）：请用户用一段话描述工作流；这个 skill 会把它记为自由格式的散文

把选择记录在 `docs/agents/issue-tracker.md`。GitHub 和 GitLab 模板带有一个"把 PR 作为请求入口"（PRs as a request surface）的标志，默认**关闭**。保持关闭，也不要主动提起：想要把外部 PR 放进分诊队列的用户，之后可以在文件里自己打开这个标志。

**B 节：分诊标签词表。** 如果仓库未安装任何标签消费方 skill（`triage`、`to-spec`、`to-tickets`），整节跳过。只要安装了其中任一个（本套技能默认包含 `to-spec` 与 `to-tickets`），就运行本节，只问一个问题：

> 你想保留默认的分诊标签吗？（推荐：**是**）

默认值就是五个规范角色，每个标签字符串与其名称相同：`needs-triage`、`needs-info`、`ready-for-agent`、`ready-for-human`、`wontfix`。选择**是**，就原样写入。只有当用户说不时（通常是因为他们的跟踪器已在使用别的名字，例如用 `bug:triage` 表示 `needs-triage`），才收集这些覆盖值，好让 `triage` 复用现有标签而不是创建重复的。

**C 节：领域文档。** 默认用**单上下文**（仓库根目录一个 `GLOSSARY.md` + `docs/adr/`）。这适合几乎每个仓库；不用问，直接写。

只有当探索发现了 monorepo 信号时，才提供**多上下文**（根目录一个 `GLOSSARY-MAP.md`，指向各上下文的 `GLOSSARY.md`）。随后确认他们想要哪种布局。

### 3. 确认并编辑

给用户看一份草稿：

- 要加到 `CLAUDE.md` / `AGENTS.md` 中正在编辑的那一个里的 `## Agent skills` 区块（选择规则见第 4 步）
- `docs/agents/issue-tracker.md`、`docs/agents/domain.md` 和 `docs/agents/triage-labels.md` 的内容（最后这个在 B 节跑过时包含）

先让他们编辑，再写入。

### 4. 写入

**选出要编辑的文件：**

- 如果 `CLAUDE.md` 存在，编辑它。
- 否则如果 `AGENTS.md` 存在，编辑它。
- 如果两者都不存在，问用户要创建哪一个；不要替他们选。

当 `CLAUDE.md` 已存在时，绝不要创建 `AGENTS.md`（反之亦然）；始终编辑已经存在的那个。

如果所选文件中已有 `## Agent skills` 区块，就地更新其内容，而不要追加一个重复的。不要覆盖用户对周围章节所做的编辑。

该区块：

```markdown
## Agent skills

### Issue tracker

[一句话说明 issue 在哪里跟踪]。见 `docs/agents/issue-tracker.md`。

### Triage labels

[一句话说明标签词表]。见 `docs/agents/triage-labels.md`。

### Domain docs

[一句话说明布局："单上下文" 或 "多上下文"]。见 `docs/agents/domain.md`。
```

仅当 B 节跑过时，才包含 `### Triage labels` 子区块并写入 `docs/agents/triage-labels.md`。没跑时，两者都省略。

当 B 节运行在 GitHub 或 GitLab 上时，为跟踪器缺少的每个已配置标签创建它（`gh label create` / `glab label create`）。

然后用本 skill 文件夹里的种子模板作为起点，写这些文档文件：

- [issue-tracker-github.md](./issue-tracker-github.md)：GitHub issue 跟踪器
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md)：GitLab issue 跟踪器
- [issue-tracker-local.md](./issue-tracker-local.md)：本地 markdown issue 跟踪器
- [triage-labels.md](./triage-labels.md)：标签映射（在 B 节跑过时写入）
- [domain.md](./domain.md)：领域文档的消费方规则 + 布局

对"其他" issue 跟踪器，根据用户的描述从零写 `docs/agents/issue-tracker.md`。

### 5. 完成

告诉用户设置已完成，以及哪些工程 skill 现在会读取这些文件。提醒他们之后可以直接编辑 `docs/agents/*.md`；只有在他们想切换 issue 跟踪器或从零重来时，才需要重新运行这个 skill。
