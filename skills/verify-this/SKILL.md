---
name: verify-this
description: 用新鲜的本地证据验证一项主张：以可证伪的方式重述它，采集 baseline 和 treatment，比较工件，并返回 VERIFIED、NOT VERIFIED 或 INCONCLUSIVE。
---

# 验证此声明

验证不是复述。它用可重复的证据证明或证伪一项具体声明。

## 何时使用

- 用户要求“验证这个”“证明它有效”“这修复了问题吗”或“给我看证据”。
- 缺陷修复需要前后复现。
- UI、CLI、API、性能或内存方面的声明需要测量。
- 测试通过，但用户可见行为仍需要确认。

不要用于“代码更整洁了”这类模糊声明。先要求给出可测量的声明。

## 工作流

1. 以可证伪的形式重述声明：条件、指标和阈值。
2. 选择能够证伪它的最小本地验证面。
3. 从旧状态采集基线：merge base、父提交、失败分支或当前故障复现。
4. 使用相同的命令、数据、预热和环境，从变更后的状态采集处理组结果。
5. 比较原始产物：数字、截图、终端记录、HTTP 响应、性能剖析、堆快照或测试输出。
6. 仅返回一个结论：`VERIFIED`、`NOT VERIFIED` 或 `INCONCLUSIVE`。

## 本地验证面

- 代码行为：聚焦的单元/集成测试或最小复现脚本。
- CLI/TUI 行为：`control-cli`、终端记录或演示录制。
- UI 行为：`control-ui`、截图、无障碍快照或浏览器跟踪。
- API 行为：本地 HTTP/RPC 请求与响应差异。
- 性能：同机基线/处理组计时或 CPU 剖析。
- 内存：可疑操作前后的堆快照。

## 产物布局

可以安全写入产物时：

```text
/tmp/verify-this/<claim-slug>/
├── claim.md
├── timeline.md
├── baseline/
├── treatment/
├── diff/
└── verdict.md
```

如果产物可能包含敏感代码、提示词、截图、HTTP 正文或堆数据，除非用户同意写入磁盘，否则仅保留最小化的内联证据。

## 结论规则

- `VERIFIED`：基线与处理组按预测方向变化，达到声明阈值，且无明显混杂因素。
- `NOT VERIFIED`：行为未改变、朝错误方向变化或未达到阈值。
- `INCONCLUSIVE`：没有有效基线、信号有噪声、测量失败，或环境差异使比较无效。

## 输出

使用以下形式：

```text
VERIFIED | NOT VERIFIED | INCONCLUSIVE
Claim: <falsifiable claim>

Evidence:
<metric/artifact>: baseline=<...>, treatment=<...>, delta=<...>, threshold=<...>

Reasoning:
<one tight paragraph naming the evidence and any confounds>
```

不要弱化负面结果。明确的 `NOT VERIFIED` 很有用。
