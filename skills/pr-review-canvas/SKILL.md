---
name: pr-review-canvas
disable-model-invocation: true
description: 显式调用（/pr-review-canvas）：为指定 GitHub PR 生成交互式 HTML walkthrough 审阅页面，归类核心变更与机械性变更，附带审查者注释与带 moved-code 检测的 diff。文本级 Standards/Spec 缺陷审计请使用 code-review。
---

# PR Review Canvas

生成一个交互式 HTML 审阅页面，让整个体验就像一位同行在带你了解 PR 中真正重要的内容。

## 工作流程

### 1. 获取 PR 数据

并行运行以下 `gh api` 调用：

```bash
gh api repos/{owner}/{repo}/pulls/{number} --jq '{title, body, user: .user.login, state, additions, deletions, changed_files, base: .base.ref, head: .head.ref}'
gh api repos/{owner}/{repo}/pulls/{number}/files --paginate --jq '.[] | {filename, status, additions, deletions, patch}'
gh api repos/{owner}/{repo}/pulls/{number}/comments --jq '.[] | {user: .user.login, body, path, line}'
```

### 2. 分析 PR 并编写 body HTML

阅读 diff，理解 PR，并直接以 HTML 编写 `<body>` 内容。你拥有完全的创作自由——目标是用清晰的方式向审阅者解释该 PR。使用最适合该 PR 的结构。

**典型结构**（按需调整）：
- 包含标题、PR 编号、作者和统计信息的页眉
- 用通俗语言解释该 PR 所做工作的摘要框
- 包含注释和 diff 的核心文件区段
- 默认折叠的机械性/样板文件
- 底部的审阅清单

**但你也可以添加：**
- **伪代码摘要**，用于冗长代码——用通俗语言或简短伪代码展示算法，并将真实 diff 折叠在下方（使用标记为“显示完整实现”的 `.bp-section` 卡片）。当 150 行重试/退避/错误处理代码实际上只是“带指数退避和熔断器的 fetch”时，这非常有用。
- 图表（内联 SVG、通过 CDN 加载的 mermaid、`<pre>` 中的 ASCII 字符画）
- 展示变更前后控制流的流程图
- 对比新旧行为的表格
- 用于警告、问题或易错点的提示框
- 如果有帮助，可添加交互式组件
- 其他任何能让审阅更清晰的内容

**伪代码模式示例：**
```html
<div class="file-card">
  <div class="file-hdr" onclick="toggle(this)">
    <span class="fname">retryClient.ts</span>
    <div class="fstats"><span class="pill add">+173</span><span class="pill del">&minus;11</span><span class="chev open">&#9654;</span></div>
  </div>
  <div class="file-body open">
    <div class="file-note">
      <strong>What this does in plain English:</strong>
      <pre style="margin-top:8px;color:var(--text);font-size:12px;line-height:1.6;">
fetch(url):
  if circuit breaker is open → fail fast
  retry up to N times:
    try fetch with timeout
    on success → close circuit breaker, return
    on retryable error → wait (exponential backoff + jitter)
    on non-retryable error → throw
  circuit breaker records failure</pre>
    </div>
    <div class="bp-section" style="margin:0;border:0;border-radius:0;">
      <div class="bp-hdr" onclick="toggleBP(this)">
        <span>Show full implementation (+173 lines)</span><span class="chev">&#9654;</span>
      </div>
      <div class="bp-body"><div data-diff="retryClient"></div></div>
    </div>
  </div>
</div>
```

### 3. 可用的 CSS 类和 JS 工具函数

阅读此 skill 目录中的 [styles.css](styles.css) 和 [renderer.js](renderer.js)。它们提供了预构建的深色主题工具集。将它们原样注入 [template.html](template.html)。

**你可以使用的 CSS 类：**

| Class | Purpose |
|-------|---------|
| `.header`, `.header h1`, `.header-meta` | 页面页眉 |
| `.pill.add`, `.pill.del`, `.pill.files` | 统计徽章（+N、-N、N 个文件） |
| `.content` | 居中的内容容器（最大宽度 900px） |
| `.summary` | 摘要/TL;DR 框 |
| `.section-title` | 带底部边框的章节标题 |
| `.ic` | 行内代码引用（等宽、蓝色、深色背景） |
| `.file-card`, `.file-hdr`, `.file-body` | 可折叠的文件卡片（在 `.file-hdr` 上使用 `onclick="toggle(this)"`） |
| `.file-note` | 文件卡片内随滚动固定的审阅者注释 |
| `.bp-section`, `.bp-hdr`, `.bp-body` | 折叠的样板代码卡片（使用 `onclick="toggleBP(this)"`） |
| `.bp-note` | 样板代码卡片内的注释 |
| `.verdict` | 审阅清单框 |

**可用的 JS 函数：**

| Function | Usage |
|----------|-------|
| `toggle(hdrElement)` | 切换 `.file-body` 的展开/折叠状态 |
| `toggleBP(hdrElement)` | 切换 `.bp-body` 的展开/折叠状态 |
| `renderDiff(target, diffInput)` | 渲染统一 diff。`target` 可以是 DOM 元素、字符串 ID 或 CSS 选择器。`diffInput` 可以是原始 patch 字符串或行数组——两者都可用。自动过滤 import、折叠仅空白字符的变更、检测移动的代码（蓝色/紫色着色）。 |
| `esc(string)` | 对字符串进行 HTML 转义 |

**渲染 diff——使用 `data-diff` 属性并自动发现。**
在 body HTML 中任何希望渲染 diff 的位置放置 `<div data-diff="KEY"></div>` 占位符。渲染器会在 DOM 加载后自动找到它们，并使用 `template.html` 中的 `<script id="pr-diffs-json" type="application/json">` 元素填充。

**关键：Patch 字符串除了换行符、反斜杠和引号之外，还可能包含 `</script>`。** 即使使用 `json.dumps(...)` 也不够，因为如果你将原始输出粘贴到可执行的 `<script>` 中，HTML 解析可能会提前终止该标签。绝不要手动将 patch 字符串嵌入 JS/JSON。而应使用以下安全方式：

1. 在获取步骤中，使用 `gh api --paginate --slurp` 合并多页结果后再通过 `jq` 保存到 JSON 文件（避免多页 PR 输出多个并列 JSON 对象导致解析失败）：
```bash
gh api repos/{owner}/{repo}/pulls/{number}/files --paginate --slurp \
  --jq 'add | map({key: (.filename | gsub("[^a-zA-Z0-9]"; "_")), value: (.patch // "")}) | from_entries' \
  > /tmp/pr-patches-{number}.json
```

2. 在组装步骤中，使用 Python 从**本 skill 目录**读取静态资源，并将 JSON 安全地注入 `template.html`（将 `<skill-dir>` 替换为本 skill 的实际目录路径）：
```bash
python3 <<'PY'
import json
from pathlib import Path

skill_dir = Path('<skill-dir>')
patches = json.loads(Path('/tmp/pr-patches-{number}.json').read_text())
html = Path('/tmp/pr-review-{number}-body.html').read_text()
css = (skill_dir / 'styles.css').read_text()
js = (skill_dir / 'renderer.js').read_text()
tmpl = (skill_dir / 'template.html').read_text()

# Prevent literal </script> from terminating HTML script tags early.
safe_json = json.dumps(patches).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')

out = (
  tmpl.replace('/* INJECT_CSS */', css)
      .replace('/* INJECT_JS */', js)
      .replace('<!-- INJECT_BODY -->', html)
      .replace('{"__PR_DIFFS_PLACEHOLDER__":true}', safe_json)
)

Path('/tmp/pr-review-{number}.html').write_text(out)
PY
```

这保证了 JSON 有效且 HTML 嵌入对脚本安全。智能体将 body HTML 写入临时文件，然后由 Python 安全地组装所有内容。

diff 数据键应与 HTML 中的 `data-diff` 属性值匹配：
```html
<div data-diff="path_to_file_ts"></div>
```

由于 renderer.js 在 `<head>` 中加载，如有自定义用例需要，你也可以直接从内联 `<script>` 标签调用 `renderDiff(target, lines)`。该函数接受 DOM 元素、ID 字符串或 CSS 选择器作为 `target`，以及字符串或数组作为 `lines`。

**你不受这些内容的限制。** 可以添加自己的内联 `<style>` 块、`<script>` 块、SVG、图表或其他任何内容。预构建的部分能节省时间，但不会约束你。

### 4. 组装并启动服务

1. 将 body HTML（所有要放入 `<body>` 的内容）写入 `/tmp/pr-review-{number}-body.html`
2. 使用上述步骤 3 中的 `jq` 命令将 patch 保存到 `/tmp/pr-patches-{number}.json`
3. 运行上述步骤 3 中的 Python 组装脚本（从该 skill 目录读取 styles.css、renderer.js、template.html，安全注入 body 和 patches，并写出最终 HTML）
4. 提供查看方式：直接返回 `/tmp/pr-review-{number}.html` 文件路径；若需要本地 HTTP 访问，先检查端口 `8432` 是否已有同目录服务运行，未运行时再在后台启动：
   ```bash
   cd /tmp && python3 -m http.server 8432 --bind 127.0.0.1
   ```
   若当前宿主具备内置浏览器，可打开 `http://127.0.0.1:8432/pr-review-{number}.html`；否则将 URL 与本地文件路径一并交给用户，并提醒审阅结束后清理后台临时服务。

   **为什么使用固定端口和 `cd /tmp`：** 后台 shell 没有 TTY，因此 Python 会无限期缓冲其启动消息（"Serving HTTP on..."）——使用端口 0 意味着你永远无法读取所选端口。并且 `--directory /tmp` 虽然可行，但 `cd /tmp` 在不同 Python 版本间更稳健。如果端口 8432 被占用，请尝试 8433、8434 等。

### diff 功能（由 renderer.js 自动处理）

- 过滤掉仅包含 import 的行
- 将仅空白字符的变更折叠为上下文行
- 检测移动的代码块（在一处连续删除 3 行及以上，并在另一处完全相同地添加）——以蓝色/紫色而非红色/绿色渲染
- 近似匹配（移动 + 少量编辑）会获得不同的紫色着色

### 样式说明

- 深色主题：`#1a1a1a` 背景，Inter 正文字体，代码使用 IBM Plex Mono
- 使用 `var(--warning)` 表示橙色，`var(--success)` 表示绿色，`var(--danger)` 表示红色，`var(--accent)` 表示蓝色
- 粘性文件页眉（`position: sticky; top: 0`）和注释（`top: 35px`）在滚动时固定
- 核心文件默认展开（`.file-body.open`），机械性文件默认折叠
