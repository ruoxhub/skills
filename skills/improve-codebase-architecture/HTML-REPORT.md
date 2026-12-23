# HTML 报告格式（HTML Report Format）

架构评审渲染成操作系统临时目录里的单个自包含 HTML 文件。Tailwind 和 Mermaid 都来自 CDN。Mermaid 可靠地处理图形状的图；手搭的 div 和内联 SVG 处理更具编辑感的视觉（体量图、剖面图）。把两者混用：不要什么都靠 Mermaid，它会开始显得千篇一律。

## 脚手架（Scaffold）

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Architecture review for {{repo name}}</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "loose" });
    </script>
    <style>
      /* small custom layer for things Tailwind doesn't cover cleanly:
         dashed seam lines, hand-drawn-feeling arrow heads, etc. */
      .seam { stroke-dasharray: 4 4; }
      .leak { stroke: #dc2626; }
      .deep { background: linear-gradient(135deg, #0f172a, #1e293b); }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-5xl mx-auto px-6 py-12 space-y-12">
      <header>...</header>
      <section id="candidates" class="space-y-10">...</section>
      <section id="top-recommendation">...</section>
    </main>
  </body>
</html>
```

## 页头（Header）

仓库名、日期，以及一份紧凑的图例：实线框 = 模块，虚线 = seam，红色箭头 = 泄漏，深色粗框 = 深模块。不要引言段落。直接进入候选。

## 候选卡片（Candidate card）

图承载重量。散文稀疏、平实，并使用 glossary 术语（来自 `/codebase-design` skill），不加修饰。

每个候选是一个 `<article>`：

- **标题**：短，点名这次加深（例如 "Collapse the Order intake pipeline"）。
- **徽标行**：推荐强度（`Strong` = 翠绿，`Worth exploring` = 琥珀，`Speculative` = 石板灰），外加一个依赖类别标签（`in-process`、`local-substitutable`、`ports & adapters`、`mock`）。
- **文件**：等宽字体列表，`font-mono text-sm`。
- **改造前 / 改造后图**：核心件。两列，并排。见下面的模式。
- **问题**：一句话。哪里疼。
- **解决方案**：一句话。什么会变。
- **收益**：要点列表，每项 ≤6 个词。例如 "Tests hit one interface"、"Pricing logic stops leaking"、"Delete 4 shallow wrappers"。
- **ADR 提示框**（如适用）：琥珀底色框里的一行。

不要成段的解释。如果一张图需要一段话才能看懂，就重画这张图。

## 图示模式（Diagram patterns）

挑适合该候选的模式。混着用。不要每张图都长得一样。多样性正是要点之一。

### Mermaid 图（依赖 / 调用流的主力）

当要点是"X 调用 Y，Y 调用 Z，看看这一团乱"时，用一个 Mermaid `flowchart` 或 `graph`。把它包在 Tailwind 样式的卡片里，这样它不像被空降进来的。用 classDef 把泄漏的边染红、把深模块染深。时序图很适合"改造前：6 次往返；改造后：1 次。"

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

### 手搭的方框与箭头（当 Mermaid 的布局跟你作对时）

模块用带边框和标签的 `<div>` 表示。箭头用内联 SVG 的 `<line>` 或 `<path>` 元素，绝对定位在一个相对定位的容器上。当你希望"改造后"的图感觉像一个粗边框的深模块、内部灰掉时用它，因为 Mermaid 渲染不出那种正确的重量感。

### 剖面图（适合层层叠叠的浅）

堆叠水平色带（`h-12 border-l-4`）来展示一次调用穿过的各层。改造前：6 层薄薄的层，各自什么都不做。改造后：1 条厚厚的带，标注着合并后的职责。

### 体量图（适合"接口和实现一样宽"）

每个模块两个矩形：一个表示接口表面积，一个表示实现。改造前：接口矩形几乎和实现矩形一样高（浅）。改造后：接口矩形矮，实现矩形高（深）。

### 调用图折叠

改造前：一棵函数调用树，渲染成嵌套的方框。改造后：同一棵树折叠成一个方框，现在变为内部的调用在它里面淡显。

## 风格指导（Style guidance）

- 偏编辑感，不要企业 dashboard 感。宽松的留白。标题可选用衬线（`font-serif` 配 stone/slate 效果很好）。
- 节制用色：一个强调色（翠绿或靛蓝），加上红色表泄漏、琥珀表警告。
- 图保持约 320px 高，这样改造前/改造后能舒适地并排、无需滚动。
- 图内模块标签用 `text-xs uppercase tracking-wider`，让它们读起来像示意图，而不是 UI。
- 唯一的脚本是 Tailwind CDN 和 Mermaid ESM import。除此之外报告是静态的：没有应用代码，没有超出 Mermaid 自身渲染的交互。

## 首要推荐一节（Top recommendation section）

一张更大的卡片。候选名、一句为什么、锚点链接到它的卡片。就这些。

## 语调（Tone）

平实中文，简洁，但架构上的名词和动词直接来自 `/codebase-design` skill。简洁不是漂移的借口。

**准确使用**：模块（module）、接口（interface）、实现（implementation）、深度（depth）、深（deep）、浅（shallow）、seam、适配器（adapter）、杠杆效应（leverage）、局部性（locality）。

**绝不替换**：用 component、service、unit 代替 module · 用 API、signature 代替 interface · 用 boundary 代替 seam · 当你想说 module 时用 layer、wrapper。

**契合这种风格的措辞：**

- "Order intake 模块是浅的：接口几乎和实现一样。"
- "Pricing 越过 seam 泄漏。"
- "加深：一个接口，一个可测试的地方。"
- "两个适配器证明了这条 seam：生产用 HTTP，测试用内存。"

**收益要点**用 glossary 术语说出所得：*"局部性：bug 集中在一个模块里"*、*"杠杆效应：一个接口，N 个调用点"*、*"接口缩小；实现吸收了那些包装"*。不要写*"更易维护"*或*"代码更干净"*，因为那些术语不在 glossary 里，也挣不来它们的位置。

不要含糊其辞，不要清嗓子，不要"值得一提的是……"。如果一句话可以是一个要点，就把它做成要点。如果一个要点可以砍掉，就砍掉它。如果一个术语不在 `/codebase-design` 的 glossary 里，在发明新词之前先伸手去拿一个在里面的。
