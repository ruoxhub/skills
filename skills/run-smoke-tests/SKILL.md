---
name: run-smoke-tests
description: 运行 Playwright 冒烟测试、调试失败并验证修复
---

# 运行冒烟测试

## 触发条件

在变更前后需要进行端到端冒烟验证。

## 工作流

1. 为目标应用构建前置依赖。
2. 运行相关的冒烟测试套件或聚焦的测试文件。
3. 如果失败，检查 traces/logs 并定位根本原因。
4. 应用最小修复并重新运行，直到稳定。

## 示例命令

```bash
# Run full smoke suite
npm run smoketest

# Run a specific smoke test file
npm run smoketest -- path/to/test.spec.ts

# Faster iteration when build artifacts are ready
npm run smoketest-no-compile -- path/to/test.spec.ts
```

## 防护措施

- 优先使用确定性的等待和断言，而非脆弱的超时设置。
- 重新运行已通过的修复，以减少不稳定的误报。
- 仅在明确要求并有记录的情况下隔离测试。

## 输出

- 测试结果摘要
- 根本原因与修复
- 剩余的偶发失败风险（如有）
