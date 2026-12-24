# HTML 报告格式（HTML Report Format）

架构评审渲染成项目路径下 `.tmp/improve-codebase-architecture/` 里的单个自包含 HTML 文件。Tailwind 和 Mermaid 来自 CDN。Mermaid 处理图形状的结构；手搭的 div 和内联 SVG 处理更有编辑感的视觉（体量图、剖面图）。两者混用：全靠 Mermaid 会显得千篇一律。

## 脚手架（Scaffold）

```html
<!doctype html>
<html lang="{{用户对话语言，如 zh-CN}}">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{{仓库名}} 架构评审</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "strict" });
    </script>
    <style>
      /* Tailwind 不方便表达的少量样式：虚线 seam、泄漏边、深模块底色 */
      .seam { stroke-dasharray: 4 4; }
      .leak { stroke: #dc2626; }
      .deep { background: linear-gradient(135deg, #0f172a, #1e293b); }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-5xl mx-auto px-6 py-12 space-y-12">
      <header>...</header>
      <nav>...</nav>
      <section id="candidates" class="space-y-10">...</section>
      <section id="top-recommendation">...</section>
    </main>
  </body>
</html>
```

唯一的脚本是 Tailwind CDN 和 Mermaid ESM import。除此之外报告是静态的：没有应用代码，没有超出 Mermaid 自身渲染的交互。

## 页头与目录（Header & nav）

- **页头**：仓库名、日期、评审范围（第 1 步的路径和入选理由，一行），以及紧凑图例：实线框 = 模块，虚线 = seam，红色箭头 = 泄漏，深色粗框 = 深模块。不要引言段落。
- **目录**：每个候选一行，标题 + 推荐强度徽标，锚点链接到卡片。

## 候选卡片（Candidate card）

图承载重量，文字稀疏。每个候选是一个带 `id` 的 `<article>`，字段如下，顺序固定：

- **标题**：短，点名这次加深（例如 "收拢 Order intake 管线"）。
- **徽标行**：推荐强度（`Strong` = 翠绿，`Worth exploring` = 琥珀，`Speculative` = 石板灰）+ 依赖类别（`in-process`、`local-substitutable`、`ports & adapters`、`mock`）。
- **文件**：`font-mono text-sm` 列表，关键位置带 `path:line`。
- **改造前 / 改造后图**：核心件，两列并排。见下面的图示模式。
- **问题**：一句话，哪里疼，带一条证据（如"近 6 个月改动 23 次"、"理解下单要跳 7 个文件"）。
- **解决方案**：一句话，什么会变。
- **收益**：要点列表，每条点名所得：局部性、杠杆效应，或测试如何改善。
- **ADR 提示框**（如适用）：琥珀底色框里的一行。

如果一张图需要一段话才能看懂，就重画这张图。

## 图示模式（Diagram patterns）

按候选挑模式，混着用，不要每张图长一个样。

### Mermaid 图（依赖 / 调用流的主力）

要点是"X 调用 Y，Y 调用 Z，看看这一团乱"时，用 `flowchart` 或 `graph`；"改造前 6 次往返，改造后 1 次"用 `sequenceDiagram`。包在 Tailwind 卡片里，用 `classDef` 把泄漏边染红、把深模块染深。

```html
<div class="rounded-lg border border-slate-200 bg-white p-4">
  <pre class="mermaid">
    flowchart LR
      A[OrderHandler] --> B[OrderValidator]
      B --> C[OrderRepo]
      C -.leak.-> D[PricingClient]
      classDef leak stroke:#dc2626,stroke-width:2px;
      class C,D leak
  </pre>
</div>
```

Mermaid 源码写在 HTML 里，节点标签中的 `<`、`>`、`&` 必须转义成 `&lt;`、`&gt;`、`&amp;`，否则浏览器先把它们当标签解析，图会渲染失败。泛型名如 `Repo<Order>` 写成 `Repo&lt;Order&gt;`，或者干脆改成 `Repo of Order`。

### 手搭方框与箭头（Mermaid 布局不听话时）

模块用带边框和标签的 `<div>`，箭头用内联 SVG 的 `<line>` / `<path>`，绝对定位在相对定位的容器上。适合"改造后"那种粗边框深模块、内部灰掉的效果，Mermaid 画不出这种重量感。

### 剖面图（层层叠叠的浅）

堆叠水平色带（`h-12 border-l-4`）表示一次调用穿过的各层。改造前：6 层薄层，各自几乎不做事。改造后：1 条厚带，标注合并后的职责。

### 体量图（接口和实现一样宽）

每个模块两个矩形：一个表示接口表面积，一个表示实现。改造前两者几乎一样高（浅）；改造后接口矮、实现高（深）。

### 调用图折叠

改造前：一棵函数调用树，渲染成嵌套方框。改造后：同一棵树折叠成一个方框，原先的调用变成内部、在框里淡显。

## 风格（Style）

- 偏编辑感，不要企业 dashboard 感。留白宽松，标题可用 `font-serif`。
- 节制用色：一个强调色（翠绿或靛蓝），红色表泄漏，琥珀表警告。
- 图高约 320px，改造前/改造后能并排不滚动；窄屏（`md:` 以下）改为上下堆叠。
- 图内模块标签用 `text-xs uppercase tracking-wider`，读起来像示意图而不是 UI。

## 首要推荐（Top recommendation）

一张更大的卡片：候选名、一句为什么先做它、锚点链接到它的卡片。就这些。

## 语调（Tone）

平实、简洁，语言跟随用户的对话语言；架构名词和动词直接来自 `codebase-design` skill。简洁不是漂移的借口。

**准确使用**：模块、接口、实现、深度、深、浅、seam、适配器、杠杆效应、局部性。

**绝不替换**：用 component、service、unit 代替模块；用 API、signature 代替接口；用 boundary 代替 seam；想说模块时说 layer、wrapper。

**契合的措辞**：

- "Order intake 模块是浅的：接口几乎和实现一样。"
- "Pricing 越过 seam 泄漏。"
- "加深：一个接口，一个可测试的地方。"
- "两个适配器证明了这条 seam：生产用 HTTP，测试用内存。"

**收益要点**用词汇说出所得：*"局部性：bug 集中在一个模块里"*、*"杠杆效应：一个接口，N 个调用点"*、*"接口缩小，实现吸收了那些包装"*。不写"更易维护"、"代码更干净"：这些词不在词汇表里，也缺乏信息量。

不含糊，不写铺垫废话，不写"值得一提的是……"。能做成要点的句子就做成要点，能砍的要点就砍掉。词汇表里有现成的词，就不要发明新词。
