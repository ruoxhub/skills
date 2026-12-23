---
name: handoff
description: 把当前对话压缩成一份 handoff 文档，好让另一个 agent 接手。
argument-hint: "下一次会话将用来做什么？"
disable-model-invocation: true
---

写一份 handoff 文档，概述当前对话，让一个全新的 agent 能继续这项工作。保存到用户操作系统的临时目录（`$TMPDIR`，否则 `/tmp`；Windows 上是 `%TEMP%`），不要存到当前工作区。

在文档里加一个"建议使用的 skill"一节，说明下一个 agent 应该为哪些 skill 调用 Skill 工具。

不要重复其他产物里已经记录过的内容（spec、plan、ADR、issue、commit、diff）。改为按路径或 URL 引用它们。

隐去任何敏感信息，例如 API key、密码或个人身份信息。

如果用户传了参数，把它们当作对下次会话关注点的描述，并据此裁量文档内容。
