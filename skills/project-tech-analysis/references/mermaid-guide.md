# Mermaid 绘图指南

目标：图在 GitHub、VS Code 和常见 Markdown 渲染器中都能直接渲染，并且节点名能和正文、代码一一对应。

## 语法约束（违反任何一条都可能导致整张图渲染失败）

- 只用常见图类型：`flowchart TD` / `flowchart LR`、`sequenceDiagram`、`stateDiagram-v2`、`classDiagram`、`erDiagram`。
- 节点标签含括号、斜杠、冒号、点号、中文标点或空格时，一律加双引号：`api["API 层 (routes/)"]`。
- 节点 ID 只用 ASCII 字母、数字、下划线，不用中文和连字符：`authMw`，不写 `auth-mw`。
- 标签里不用 HTML 标签（`<br/>` 等）。需要两行信息就拆成子图或写在正文。
- 不用 `end` 作为节点 ID（它是关键字）；子图写 `subgraph id["标题"]` ... `end`。
- 边标签含特殊字符也要加引号：`a -->|"HTTP/JSON"| b`。
- `sequenceDiagram` 中参与者别名用 `participant S as "Server (server.ts)"` 时注意引号成对。

## 系统架构图模板

用 `subgraph` 表达分层，用边标签表达通信方式，用节点标签后缀标出设计模式。

```mermaid
flowchart TB
    subgraph client["前端 / 调用方"]
        ui["Web UI"]
        cli["CLI"]
    end
    subgraph service["服务层"]
        gateway["HTTP 路由 (Facade)"]
        core["业务核心"]
        plugins["插件注册表 (Registry)"]
    end
    subgraph data["数据层"]
        repo["Repository (Adapter)"]
    end
    subgraph external["外部依赖"]
        db[("PostgreSQL")]
        thirdApi["第三方 API"]
    end
    ui -->|"HTTP/JSON"| gateway
    cli -->|"进程内调用"| core
    gateway --> core
    core --> plugins
    core --> repo
    repo -->|"SQL"| db
    core -->|"HTTPS"| thirdApi
```

## 请求生命周期模板

需要表达时序时用 `sequenceDiagram`，用 `alt` 画异常分支：

```mermaid
sequenceDiagram
    participant C as Client
    participant R as Router
    participant A as AuthMiddleware
    participant S as Service
    participant D as Repository
    C->>R: POST /items
    R->>A: 校验 token
    alt token 无效
        A-->>C: 401
    else token 有效
        A->>S: createItem(dto)
        S->>D: insert(item)
        D-->>S: item
        S-->>C: 201 item
    end
```

需要表达分支判断和数据流时用 `flowchart`，菱形节点表示判断：

```mermaid
flowchart TD
    start(["请求进入"]) --> parse["解析与校验参数"]
    parse --> valid{"参数合法?"}
    valid -->|"否"| err400["返回 400"]
    valid -->|"是"| biz["业务处理"]
    biz --> io[("读写存储")]
    io --> ok{"成功?"}
    ok -->|"是"| resp["返回结果"]
    ok -->|"否"| err500["记录日志并返回 500"]
```

以上只是骨架。真实的图必须用项目里真实存在的模块名和函数名替换，没有的环节（例如没有鉴权）就删掉，不要保留模板占位。
