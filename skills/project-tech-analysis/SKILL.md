---
name: project-tech-analysis
description: Produce one evidence-based Chinese technical analysis document for a whole software project - module decomposition, design patterns, Mermaid architecture and request-flow diagrams, refactoring proposals, annotated directory tree, and a runnable onboarding guide with a Hello World change. Use whenever the user asks to analyze, deconstruct, document, or hand over a codebase - phrases like "项目技术分析", "架构解构", "架构分析文档", "模块拆解", "设计模式分析", "二次开发规划", "项目交接文档", "新人入门指南", "画架构图", "explain this repo's architecture", "write an onboarding doc" - even if they only ask for one or two of these sections.
whenToUse: The user wants a written, code-grounded analysis of an existing project (architecture, modules, patterns, diagrams, improvement proposals, structure, onboarding), not a change to the code itself.
user-invocable: true
---

# 项目技术分析与二次开发规划文档

产出一份可直接作为技术文档或交接文档使用的 Markdown 文件。读者是要接手或二次开发这个项目的工程师：他们会照着文档去找代码、跑命令、改功能，所以每条结论都要能在仓库里找到出处，每条命令都要能跑。

## 核心原则

1. **以当前代码为准。** 只写读到的实现。README、注释、设计文档与代码冲突时以代码为准，并在文中指出冲突。看起来"应该有"但没找到的东西（比如鉴权、ORM、消息队列），明确写"本项目未实现 / 未发现"，并说明你检查了哪里。编造一个不存在的模块，比留空危害大得多：读者会去找它。
2. **结论带证据。** 关键类、函数、调用关系、设计模式都附相对路径链接，尽量带行号，形如 `[server.ts](packages/foo/src/server.ts#L40-L88)`。没有证据的判断要标"推断"。
3. **把用户给的模块清单当检查项，不当目录。** 用户列的"认证、业务层、API、持久化、配置、中间件"是通用模板。先找出项目真实的模块边界，再把模板逐项映射上去；对不上的写"不适用"及原因。不要为了凑齐模板把一个模块拆成六块。
4. **具体胜过全面。** "使用了 Observer 模式"没有信息量；"`EventBus.emit`（[bus.ts](src/bus.ts#L12)）向 3 个订阅方广播，订阅在 `apply()` 中注册但从不注销"才有用。

## 工作流程

### 阶段 1：侦察（先建立全局图，再精读）

一次并行完成以下检查，不要逐个文件打开：

- **清单与入口**：`package.json` / `pnpm-workspace.yaml` / `pyproject.toml` / `go.mod` / `Cargo.toml` / `pom.xml` 等；`main` / `bin` / `scripts` 字段；`main.*`、`app.*`、`index.*`、`cmd/`。
- **目录结构**：运行 `python <本技能目录>/scripts/repo_tree.py <项目根> --depth 3`，它基于 `git ls-files`，自动跳过构建产物并折叠大目录。
- **约定文档**：`README*`、`AGENTS.md`、`CONTRIBUTING.md`、`docs/`、ADR。它们说明意图，但只作线索，事实以代码为准。
- **构建、测试、部署**：CI 配置（`.github/workflows/` 等）、`Dockerfile`、`docker-compose*`、测试目录与测试框架配置、版本约束（`engines`、`packageManager`、`.nvmrc`、`.python-version`、`.tool-versions`）。

据此写下一份工作笔记：技术栈、模块候选清单、入口点、外部依赖。

### 阶段 2：逐模块精读

对每个候选模块：从入口 / 导出面开始读，沿调用链往下，用 `grep -rn` 找调用方确认依赖方向。记录：职责、核心流程、关键符号、上下游、问题（隐式耦合、重复逻辑、边界不清、全局状态、未清理的副作用）。

仓库较大（例如超过约 8 个模块或单模块超过数千行）时，把模块分给并行子代理，每个子代理只负责一个模块，并要求它按 [report-template.md](references/report-template.md) 第 1 章的"单模块小节"格式返回，附文件行号证据。你负责合并、去重、补跨模块关系。

### 阶段 3：设计模式与架构风格

只认有代码证据的模式。对每个模式判断它是否符合标准意图：名字叫 `XxxFactory` 但只是一个 `switch` 也要如实说明。"可以引入但尚未使用"的模式必须挂在一个具体痛点上（指向阶段 2 发现的问题），否则不写。

### 阶段 4：追踪一条真实链路

选一条最能代表项目的业务流程（通常是一次完整请求、一次 CLI 命令执行、或一次插件加载），从入口一路读到数据读写和响应 / 异常返回，每一跳记下文件与函数。流程图必须根据这次追踪绘制，而不是根据框架的通用流程想象。如果项目没有鉴权或持久化环节，图里就不画，并在正文说明。

### 阶段 5：画图

按 [mermaid-guide.md](references/mermaid-guide.md) 绘制，至少包含：一张系统架构图（分层、模块依赖与通信方式、外部依赖、关键模式所在位置），一张核心业务流程图（控制流 + 数据流 + 异常分支）。图中节点名与正文、代码中的名字保持一致，方便读者对照。

### 阶段 6：改进建议

至少 3 条，每条都要回指前面章节的具体发现（"见 1.3 节问题 2"）。按收益 / 成本排序。成本评估要具体到影响的文件或模块数、是否涉及公共接口、需要哪些测试兜底。不提与项目规模不匹配的重构（例如给三个文件的脚本引入六边形架构）。

### 阶段 7：入门指南

- 版本号从版本约束文件和 CI 配置里取，并注明出处；找不到约束就写"未声明，CI 使用 X"。
- 环境变量从代码里的读取点（`process.env`、`os.environ`、配置加载器）和 `.env.example` 收集，列出名称、用途、是否必填、默认值。
- 命令流程照仓库真实的脚本写。条件允许且不打扰正在运行的服务时，实际执行安装、构建、测试命令确认可用，并在文中注明"已验证"或"未验证"。
- Hello World 示例选一个最小、可观察、可验证的改动（新增一个接口、一条命令、一个 UI 文案或一个单测），给出文件路径、改动 diff、运行命令和预期输出。改动应符合项目自身的约定（命名、目录、测试要求）。不要把示例改动真的提交进仓库，除非用户要求。

### 阶段 8：自检后交付

写入前逐项核对：

- 每个章节都存在；用户模板中不适用的项已写明原因。
- 随机抽 5 个文件链接，确认路径和行号真实存在。
- Mermaid 代码块符合 mermaid-guide 的语法约束。
- 没有"可能使用了""一般来说"之类无证据的泛泛描述。
- 改进建议都能追溯到前文发现。

## 输出

- 默认写入 `docs/TECH_ANALYSIS.md`（项目没有 `docs/` 时写在根目录）。目标文件已存在时先问用户是覆盖还是另存为 `TECH_ANALYSIS-<日期>.md`。用户指定了路径或语言就照办。
- 结构严格按 [report-template.md](references/report-template.md)。用户只要其中几章时，只写那几章，但保留章节编号便于以后补全。
- 遵守项目自身的文档规则（例如禁止 emoji、文档放置位置）。
- 交付时在对话里只给：文件链接、一句话结论、未验证项与需要用户决定的问题。不要在对话里复述文档内容。
