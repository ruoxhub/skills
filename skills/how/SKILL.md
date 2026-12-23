---
name: how
description: 用于“how does X work”、修改前的代码走读，以及归属/放置/分层问题（“where should this live”“which package owns this”“is this the right layer”）。解释子系统架构、运行时流程和上手心智模型。动机类问题请用 why。
disable-model-invocation: true
---

# How

探索代码库，以回答“功能代码是如何工作的？”这类问题。

如果范围不明确，请说明你的理解并展开探索。用户可以进行纠正。

## 1. 解释

派生一个 Task 子代理，使用 `subagent_type: generalPurpose` 和 `readonly: true`，让它在一趟中完成探索与解释。把用户的问题和以下简要说明交给它：

> 你正在为一位资深工程师撰写架构说明。探索代码库并写出一份说明，使一位不熟悉该领域的资深工程师读完后能建立起扎实的心智模型。他们应当对架构有足够深入的理解，从而能够自信地着手在其中开展工作。你对代码库只有只读访问权限。

## 2. 呈现

呈现子代理的输出。为提升清晰度或补充对话中的上下文而做轻微编辑是可以的。不要对其进行大幅改写。
