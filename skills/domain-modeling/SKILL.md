---
name: domain-modeling
description: 构建并打磨项目的领域模型。当讨论代码库术语、编写或编辑 GLOSSARY.md，或记录、编辑 ADR 时使用。
---

# 领域建模（Domain Modeling）

在设计过程中主动构建并打磨项目的领域模型。这是一种*主动*实践：挑战术语、构想边界场景，并在 glossary 和决策一旦成形的当下就写下来。（仅仅为了查找词汇而*阅读* `GLOSSARY.md` 并不属于这个 skill：那是任何 skill 都能做到的一行习惯。这个 skill 用于你在改变模型的时候，而不只是消费它。）

## 文件结构

大多数仓库只有一个上下文：

```
/
├── GLOSSARY.md
├── docs/
│   └── adr/
│       ├── 0001-event-sourced-orders.md
│       └── 0002-postgres-for-write-model.md
└── src/
```

如果根目录存在 `GLOSSARY-MAP.md`，那么仓库有多个上下文。这张 map 指向每个上下文所在的位置：

```
/
├── GLOSSARY-MAP.md
├── docs/
│   └── adr/                          ← 系统级决策
├── src/
│   ├── ordering/
│   │   ├── GLOSSARY.md
│   │   └── docs/adr/                 ← 特定上下文的决策
│   └── billing/
│       ├── GLOSSARY.md
│       └── docs/adr/
```

惰性创建文件：只在有话要写时才创建。如果没有 `GLOSSARY.md`，就在第一个术语被确定时创建一个。如果没有 `docs/adr/`，就在需要第一个 ADR 时创建它。

## 会话过程中

### 对照 glossary 提出质疑

当用户使用的术语与 `GLOSSARY.md` 中的既有语言冲突时，立即指出。"你的 glossary 把 'cancellation' 定义为 X，但你似乎指的是 Y。是哪一个？"

### 打磨模糊的语言

当用户使用含糊或一词多义的术语时，提出一个精确的规范术语。"你说 'account'：你指的是 Customer 还是 User？这是两个不同的东西。"

### 讨论具体场景

当讨论领域关系时，用具体场景对它做压力测试。虚构一些能探测边界情况的场景，迫使用户把概念之间的边界说清楚。

### 与代码交叉验证

当用户陈述某事如何运作时，检查代码是否同意。如果你发现矛盾，就揭示出来："你的代码会取消整个 Order，但你刚说部分取消是可能的。哪个是对的？"

### 就地更新 GLOSSARY.md

当一个术语被确定时，就地更新 `GLOSSARY.md`。不要批量积攒：在它们发生的当下就记录下来。使用 [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md) 中的格式。

`GLOSSARY.md` 应当完全不带任何实现细节。不要把 `GLOSSARY.md` 当作 spec、草稿本或实现决策的存放处。它是 glossary，仅此而已。

### 审慎提议 ADR

只有以下三条全部成立时，才提议创建 ADR：

1. **难以逆转**：将来改变主意的代价是显著的
2. **脱离上下文会令人意外**：未来的读者会想"他们为什么这么做？"
3. **真实权衡的结果**：确实存在过真正的备选方案，而你出于具体理由选了其中一个

如果三条中缺任何一条，就跳过 ADR。使用 [ADR-FORMAT.md](./ADR-FORMAT.md) 中的格式。
