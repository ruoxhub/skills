# GLOSSARY.md 格式

## 结构

```md
# {上下文名称}

{一两句话描述这个上下文是什么、以及它为何存在。}

## 语言（Language）

**Order（订单）**：
{对术语的一两句话描述}
_避免_：Purchase、transaction

**Invoice（发票）**：
在交付之后发给客户的付款请求。
_避免_：Bill、payment request

**Customer（客户）**：
下订单的个人或组织。
_避免_：Client、buyer、account
```

## 规则

- **要有主见。** 当同一个概念有多个词时，选最好的那个，把其余的列在 `_避免_` 下。
- **定义要短。** 最多一两句话。定义它是什么，而不是它做什么。
- **只收录本项目上下文特有的术语。** 通用编程概念（超时、错误类型、工具模式）即使项目大量使用它们也不该进来。在添加一个术语之前先问：这是本上下文独有的概念，还是一个通用编程概念？只有前者才该进来。
- **出现自然的簇时用子标题分组术语。** 如果所有术语都属于单一连贯的领域，一个扁平列表也可以。

## 单上下文 vs 多上下文仓库

**单上下文（大多数仓库）：** 仓库根目录一个 `GLOSSARY.md`。

**多上下文：** 仓库根目录一个 `GLOSSARY-MAP.md`，列出各个上下文、它们所在的位置，以及它们彼此如何关联：

```md
# Glossary Map

## 上下文（Contexts）

- [Ordering](./src/ordering/GLOSSARY.md)：接收并跟踪客户订单
- [Billing](./src/billing/GLOSSARY.md)：生成发票并处理付款
- [Fulfillment](./src/fulfillment/GLOSSARY.md)：管理仓库拣货与发货

## 关系（Relationships）

- **Ordering → Fulfillment**：Ordering 发出 `OrderPlaced` 事件；Fulfillment 消费它们以开始拣货
- **Fulfillment → Billing**：Fulfillment 发出 `ShipmentDispatched` 事件；Billing 消费它们以生成发票
- **Ordering ↔ Billing**：共享 `CustomerId` 和 `Money` 类型
```

这个 skill 推断适用哪种结构：

- 如果 `GLOSSARY-MAP.md` 存在，读它找出各个上下文
- 如果只有根目录的 `GLOSSARY.md`，就是单上下文
- 如果两者都不存在，就在第一个术语敲定时惰性创建一个根目录 `GLOSSARY.md`

当存在多个上下文时，推断当前主题关联的是哪一个。如果不清楚，就问。
