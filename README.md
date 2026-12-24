# skills

一套面向编码 agent 的工程类 skill 集合（中文版），每个 skill 是一个独立目录，核心入口为 `SKILL.md`。

内容主体译自 [mattpocock/skills](https://github.com/mattpocock/skills)（MIT），并融合了本地工程实践所需的质量治理、文档润色、分析与媒体工具 skill。

## 结构

```
skills/
  <skill-name>/
    SKILL.md           # 必选：frontmatter（name、description）+ 说明正文
    agents/openai.yaml # 可选：部分 harness 的展示与调用策略配置
    references/        # 可选：按需加载的参考文档与模板
    scripts/           # 可选：辅助脚本
```

## 技能列表（共 37 个）

| 技能 | 调用方式 | 用途 |
|------|----------|------|
| `bro` | 手动 | 用通俗大白话重述 AI 上一条回复，保留事实去掉行话 |
| `code-review` | 自动 / 手动 | 对自基准点以来的本地 diff 做 Standards / Spec 双轴文本缺陷审计 |
| `codebase-design` | 自动 / 手动 | 深模块设计与接口原则的共享架构词汇 |
| `create-verification-skill` | 手动 | 为当前项目生成脚本化的本地验证技能与功能地图 |
| `delivery-no-pseudoblock` | 手动 | 最终交付前的反伪阻断与 D1–D12 缺陷终检闸门 |
| `dev-god` | 手动 | 复杂陌生项目的端到端全栈工程接管模式 |
| `domain-modeling` | 自动 / 手动 | 构建并维护项目领域词汇表（`GLOSSARY.md`）与架构决策记录（ADR） |
| `fix-ci` | 自动 / 手动 | 排查失败的远程 CI 检查日志，本地复现并聚焦修复至通过 |
| `grilling` | 自动 / 手动 | 围绕计划/方案逐层追问收敛隐含假设，输出结构化决策汇总 |
| `handoff` | 手动 | 把当前对话压缩为结构化交接文档写入系统临时目录，供下一会话接手 |
| `how` | 自动 / 手动 | 只读代码走读：解释子系统运行机制与归属分层（附路径行号证据） |
| `humanizer-zh` | 自动 / 手动 | 去除中文技术文档与文章中的空话、重复与模板化表达，保留事实与原声 |
| `implement` | 手动 | 单分支串行实现单个 ticket 或轻量 spec |
| `implement-spec` | 手动 | 以任务图 DAG、集成分支与独立 worktree 并行交付整份 spec 与 ticket |
| `improve-codebase-architecture` | 手动 | 扫描模块加深机会、生成可视化 HTML 报告并交互式追问评审 |
| `in-your-own-words` | 手动 | 动手前换词复述用户目标与假设，停下来等确认校准共识 |
| `karpathy-guidelines` | 自动 / 手动 | 增量修改与修 bug 时的最小改动、外科手术式编辑纪律 |
| `no-prose` | 手动 | 审计面向 agent 的说明文档，把可强制规则转为代码/lint/测试并盲测裁剪 |
| `pr-review-canvas` | 手动 | 为 GitHub PR 生成带注释与 moved-code 检测的交互式 HTML 审阅导览页 |
| `project-tech-analysis` | 自动 / 手动 | 为整个项目产出基于代码证据的书面中文技术分析与交接入门文档 |
| `reframe` | 手动 | 借用邻近领域专家术语重新定义问题并重写描述 |
| `research` | 自动 / 手动 | 针对外部一手资料深度调研并保存为仓库内持久化 Markdown 研究笔记 |
| `retro` | 手动 | 复盘编码会话摩擦点，为仓库导航、自动化检查与规范环境提改进建议 |
| `run-smoke-tests` | 自动 / 手动 | 定位并运行项目 Playwright / 端到端冒烟测试、调试失败并验证稳定 |
| `setup-matt-pocock-skills` | 手动 | 为仓库初始化 issue 跟踪器、分诊标签词表与领域文档布局 |
| `sharpen` | 手动 | 不扩大范围，补齐一手源头、专业方法与独立验收标准后重写 prompt |
| `tdd` | 自动 / 手动 | 基于测试接缝（seam）的测试先行红 → 绿循环（重构延后至评审） |
| `teach` | 手动 | 在本地学习工作区中通过互动 HTML 课程与学习记录跨会话教学 |
| `to-spec` | 手动 | 将已有讨论综合为 spec 并发布到项目 issue 跟踪器 |
| `to-tickets` | 手动 | 把计划/spec 拆成带阻塞依赖边的端到端纵向切片 ticket 并发布 |
| `verify-this` | 自动 / 手动 | 采集基线与变更后新鲜本地证据，对具体主张做实证证伪（只判真伪不改代码） |
| `weekly-review` | 自动 / 手动 | 基于 git 提交历史按缺陷修复、技术债与新功能生成周度工作摘要 |
| `why` | 自动 / 手动 | 基于 git/PR/ADR 历史记录解释设计动机、权衡与历史退化原因 |
| `workflow-from-chats` | 自动 / 手动 | 从近期编程会话记录提炼持久工作偏好并转化为 skills/rules/工作流文档 |
| `writing-for-agents` | 自动 / 手动 | 编写与精简 `AGENTS.md`/`CLAUDE.md` 与上下文指针的信息架构原则 |
| `writing-skills` | 自动 / 手动 | 基于 TDD 压测与失败类型匹配创建、编辑与验证 skill |
| `yt-dlp` | 自动 / 手动 | 仅在明确要求时使用 `yt-dlp` 下载多平台视频、提取音频或查询元信息 |

## 使用

将需要的 skill 目录复制或软链到 harness 的 skills 目录，例如：

```sh
ln -s "$PWD/skills/code-review" ~/.agents/skills/code-review
```

## 许可

MIT，见 [LICENSE](LICENSE)。
