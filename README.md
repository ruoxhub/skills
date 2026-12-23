# skills

一套面向编码 agent 的工程类 skill 集合（中文版），每个 skill 是一个独立目录，核心入口为 `SKILL.md`。

内容译自 [mattpocock/skills](https://github.com/mattpocock/skills)（MIT），并补充了本地实践所需的 skill。

## 结构

```
skills/
  <skill-name>/
    SKILL.md          # 必选：frontmatter（name、description）+ 说明正文
    agents/openai.yaml # 可选：部分 harness 的展示配置
    ...               # 可选：该 skill 附带的文档
```

## 技能列表

| 技能 | 用途 |
|------|------|
| `bro` | 用平实的人类语言重述上一条消息 |
| `code-review` | 对固定点以来的改动做 Standards / Spec 双轴审查 |
| `codebase-design` | 深模块设计的共享词汇 |
| `create-verification-skill` | 生成项目本地的验证技能 |
| `fix-ci` | 定位失败的 PR 检查并应用聚焦修复 |
| `grilling` | 围绕计划/决策持续追问，直到达成共识 |
| `handoff` | 把当前对话压缩成交接文档，便于另一个 agent 接手 |
| `how` | 代码走读：解释某处如何工作、归属与分层 |
| `implement` | 基于 spec 或 ticket 实现一项工作 |
| `implement-spec` | 按 spec 实现改动 |
| `improve-codebase-architecture` | 审视并改进代码库架构 |
| `in-your-own-words` | 用自己的话重述用户目标与要解决的问题 |
| `no-prose` | 审计面向 agent 的散文，把可执行规则落成代码、类型、lint 与测试 |
| `pr-review-canvas` | 生成交互式 PR 审查 walkthrough 的 HTML 页面 |
| `reframe` | 为正在构建的东西找到准确的词，并重写描述 |
| `research` | 针对第一手来源调研问题并整理成 Markdown |
| `retro` | 对一次编码会话做回顾 |
| `run-smoke-tests` | 运行 Playwright 冒烟测试、调试失败并验证修复 |
| `setup-matt-pocock-skills` | 为仓库配置 issue 跟踪器、分诊标签与领域文档 |
| `sharpen` | 让任务更深入而非更大，并重写 prompt |
| `tdd` | 测试驱动开发（红-绿-重构） |
| `teach` | 在工作区里教一项新技能或概念 |
| `to-spec` | 把当前对话综合成 spec 并发布到 issue 跟踪器 |
| `to-tickets` | 把计划/spec/对话拆成带阻塞边的 ticket 并发布 |
| `verify-this` | 用新鲜的本地证据验证一项主张 |
| `weekly-review` | 按 bugfix、tech debt、net-new work 生成周度提交综述 |
| `why` | 依据记录解释设计决策与权衡 |
| `workflow-from-chats` | 从最近的 Cursor 聊天中提取持久工作偏好并转化为 skills/rules/文档 |

## 使用

将需要的 skill 目录复制或软链到 harness 的 skills 目录，例如：

```sh
ln -s "$PWD/skills/code-review" ~/.agents/skills/code-review
```

## 许可

MIT，见 [LICENSE](LICENSE)。
