---
name: implement
description: "基于一份 spec 或一组 ticket 实现一项工作。"
disable-model-invocation: true
---

实现用户在 spec 或 ticket 中描述的工作。

如果用户传了一个 ticket 引用，从 issue 跟踪器取回它，并在开始前说出它的标题。如果引用有歧义，就问。

在事先约定好的 seam（接缝）处，尽可能调用 Skill 工具并传 "tdd"。

定期跑类型检查，定期跑单个测试文件，最后完整跑一次全部测试。

完成后，调用 Skill 工具并传 "code-review" 来审查这项工作。

把工作提交到当前分支。
