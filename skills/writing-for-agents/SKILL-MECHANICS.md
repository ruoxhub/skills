# Skill 机制（Skill mechanics）

[`writing-for-agents`](SKILL.md) 中专门针对 skill 的那一支：当文档是一个 skill 时，什么会变（frontmatter、调用方式的选择，以及路由器 skill）。关于撰写它的其他一切都是 `SKILL.md` 中的通用参考。

## 调用方式（Invocation）

两种选择，交换的是两种负载：

- 一个**模型调用（model-invoked）**的 skill 保留 `description`，这样 agent 能自主触发它，其他 skill 也能触达它。你仍然可以键入它的名字：模型调用总是**包含**用户触达；description 只会增加 agent 的发现能力，从不会夺走人的。description 是 skill 的顶层上下文指针，被迫始终加载：用永久的上下文负载换取可发现性。一个内容全是参考的模型调用 skill，也是共享参考的一个归宿：另一个 skill 可以调用它，所以多个 skill 都需要的参考只住在一个地方。做法：省略 `disable-model-invocation`，并写一段面向模型、携带触发分支的 description（`SKILL.md` 里的指针撰写规则完全适用）。
- 一个**用户调用（user-invoked）**的 skill 会把 description 从 agent 的触达范围里剥掉：只有键入它名字的人才能调用它，其他任何 skill 都不能。零上下文负载，但它消耗认知负载：你就是那个必须记住它存在的索引。做法：设置 `disable-model-invocation: true`；`description` 变成面向人的：一行摘要，触发表被剥掉。

只有当 agent 必须自己触达该 skill、或另一个 skill 必须触达它时，才选模型调用。如果它永远只靠手工触发，就让它成为用户调用，不付任何上下文负载。

两个用户调用的 skill 都需要的共享参考，不能住在它们任何一个里面：没有 description，两者都无法触发对方。把它推到 skill 系统之外的一个普通文件：任何 skill 都能指向的外部参考。

## 按调用方式拆分

拆分的调用维度切法（序列维度的切法在 `SKILL.md` 里）：当你有一个应当单独触发它的独特引领词（一个你实际在提示词里使用的触发词），或另一个 skill 必须触达它时，就拆出一个模型调用的 skill。你会为那个新的常驻 description 付出上下文负载，所以那种独立触达必须值得。

## 路由器 skill（Router skills）

当用户调用的 skill 多到你记不住时，那份堆积起来的认知负载由**路由器 skill** 来治愈：一个用户调用的 skill，它点名其他 skill 以及何时该取用每一个，这样人只需要记住一个 skill 而不是许多个。它只能暗示，永远无法触发它们：用户调用的 skill 没有 description，所以除了人以外没有任何东西能触达它们。
