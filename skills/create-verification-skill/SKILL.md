---
name: create-verification-skill
description: 生成一个项目本地的验证技能，像用户一样驱动你的应用——支持任意语言、框架或平台。用于 /create-verification-skill、“make a control skill for this repo”，或当项目没有脚本化的方式来证明 UI/CLI/服务行为时。
disable-model-invocation: true
---

# 创建验证 skill

每个严肃的项目都需要一种脚本化的方式来驱动真实应用并证明其行为：启动它，像用户一样操作某个功能，并捕获证据。本 skill 会生成一个针对该仓库定制的项目本地 skill（`.cursor/skills/verify-<app>/`）。你编写的是生成器面向下一个 agent 的输出，而不是面向人类：它会在任务中途、在毫无背景的情况下，被一个从未见过该应用的 agent 阅读。

## 1. 调研仓库，而不是询问用户

从代码库中回答以下问题，只向用户询问你无法观察到的事项：

- **Surface:** 用户实际接触的是什么？Web UI、CLI/TUI、桌面应用、API、移动应用，还是库？一个仓库可能有多个；选出主要的一个，并记录其余的。
- **Run:** 应用如何在本地启动？优先使用仓库自身文档化的开发命令（package scripts、Makefile、README quickstart）。记录端口、环境变量、种子数据、认证。
- **Drive:** agent 如何以编程方式与其交互？优先使用现有 harness——Playwright/Cypress specs、expect scripts、PTY helpers、可 curl 的端点、debug port。只有在此之后才选择通用方案：Web 和 Electron 用 browser/CDP，CLI/TUI 用 tmux/PTY harness，服务用 plain HTTP。
- **Observe:** 可以捕获哪些证据？截图、终端记录、响应体、日志、退出码、DB 状态。
- **Isolate:** 两个实例能否并行运行（端口、数据目录、profiles）？如果不能，请在生成的 skill 中说明：拒绝同时驱动一个共享实例，胜过破坏用户的会话。

如果检出代码无法按原样构建或启动，先修复它（或精确报告问题），然后再生成；针对损坏基线编写的 skill 会教出错误步骤。当某个不相关的缺失资源阻塞启动时（API 从不提供的静态目录、一份示例配置），生成的 skill 可以创建它，明确标记为验证脚手架，并在清理时移除。

## 2. 生成 skill

编写 `.cursor/skills/verify-<app>/SKILL.md`，包含 YAML frontmatter（`name: verify-<app>` 以及一个 `description`，说明应用、交互面以及何时使用它——没有 frontmatter 的 skill 永远不会注册），并包含以下章节，每一节都基于调研实际发现的内容（不留占位符）：

- **Launch:** 用于验证时启动应用的精确命令，以及如何判断它已就绪（某行日志、某个提示符）。启动必须能从空数据目录到达可用状态，包括处理任何迁移和种子数据。就绪意味着可用，而不仅是进程有响应。数据库健康检查可能已经通过，而其初始化脚本仍在运行。包含 teardown。对于短生命周期的 CLI 或 TUI，没有需要保持存活的服务器：launch 意味着构建一次二进制文件（或安装依赖），然后在各自隔离的 PTY 或 tmux 会话中启动每次 drive。
- **Doctor:** 一个只读检查，回答“这个实例值得驱动吗？”——进程已启动、版本/构建正确、端口由我们持有、认证有效。只要出现任何异常，agent 就会先运行它。
- **Drive:** 使用本仓库中真实选择器/命令的 harness 配方，而不是示例。优先使用稳定句柄（ARIA labels、data attributes、提示符字符串、路由路径），而不是坐标和 tab 顺序。
- **Evidence:** 一次证明要捕获什么以及放到哪里。说明证明标准：走真实用户路径，而不是内部 setter 或仅测试用的端点；捕获动作和结果状态，而不只是最终屏幕；除了可见内容外，还要验证副作用（写入的文件、插入的行、发送的消息）；只有在生产边界已经隔离外部系统的地方才使用 mock。当安全路径是 dry-run 或测试模式时，通过观察（文件、网络、git refs）来验证它实际跳过了什么，而不是相信它的名字：有些 dry-run 仍会访问网络或打开浏览器。
- **Cleanup:** 如何销毁本次运行创建的实例。绝不要按进程名 kill；只 kill 你启动的进程。清理会移除实例和临时状态，但绝不移除证据：证明产物在 teardown 后仍保留，位于 skill 指定的位置。
- **Helpers:** skill 附带的任何脚本都必须可执行，并且其调用方式要在 skill 正文中展示。需要读者逆向分析的 helper 不算 helper。

## 3. 初始化功能地图

创建 `.cursor/skills/verify-<app>/features/README.md`，并为你能识别出的每个面向用户的功能创建一个文件（开始时目标为前 3-5 个，来源可以是路由、命令、菜单或文档）。遵循 [`references/feature-map-example/`](references/feature-map-example/) 中的结构，包含一个 README 索引和每个功能一个文件。每个文件都从用户视角回答：该功能是什么、如何到达它、如何用 harness 驱动它，以及什么可观察的最终状态能证明它有效。四个 H2 是 `Sub-features`、`How to get to it (user POV)`、`Driving it with <harness>` 和 `Gotchas`。如果种子数据缺少某条 journey 所需的前置条件，该 journey 应报告失败，原因写入该功能的 `Gotchas`。绝不要为了让 journey 通过而削弱它。功能地图是仓库维护的验证来源；当地图列出了其他入口时，只驱动一个方便入口的证明是不完整的。

## 4. 在交付前验证生成的 skill

将其自身说明端到端运行一次：launch、doctor、驱动一个已映射的功能（一个就够；地图的存在是为了让后续运行覆盖其余功能）、捕获证据、清理。清理后，确认证据仍存在于指定位置——吃掉证明的清理会导致此步骤失败。修复失败之处，并在每次失败迭代后也运行生成的清理，避免损坏的尝试留下进程和端口。从未执行过的生成 skill 只是草稿，不是可交付物。如果你是在真实目标的替身中完成验证（用容器代替全新 VM，用本地 stack 代替远程 stack），请列出替身执行了而真实目标不会执行的每一个设置步骤。在真实目标上的运行覆盖它们之前，这些步骤仍处于未验证状态。

## 5. 提供维护循环

引导用户使用 `/maintain-verification-skill`，以便在应用变化时保持功能地图准确。仅在用户询问时建议执行频率。
