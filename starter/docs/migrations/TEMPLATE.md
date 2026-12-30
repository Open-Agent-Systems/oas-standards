# MIG-0001 变更名称 · Change

Status: Planned
`Feature: [FEAT-0001](../features/FEAT-0001-title-search.md)`
`Decision: [ADR-0001](../adr/ADR-0001-storage.md)`

复制、去掉反引号并改编号、链接，双向登记。仅演练通过后填 Verified，注明验证环境。
Copy to MIG-0001-change.md with an unused ID. Remove backticks, replace links and add a Migration: backlink
in both records. Index all three. Use Planned / Verified / Aborted.

## 负责人、引擎版本、应用兼容矩阵、行数与锁预算 · Scope

Script: 填写固定版本和制品链接 / replace with immutable artifact link and version
SHA256: 填写文件摘要 / replace with 64 lowercase hex digits for exact bytes

## 停写、备份与隔离恢复、扩展、回填、核对、切换、延迟收缩 · Execution

如何串行化、断点重试、处理增量？已执行文件不可改，修复使用新版本。
How are writers serialized, checkpoints resumed and late writes reconciled?

## 中止条件、向前修复、回退条件、备份后写入如何补齐 · Recovery

## 行数、关键值、旧版读写、重跑零变化、失败恢复 · Acceptance

Evidence: 填写环境、命令、结果及未测风险 / replace with environment, command, actual results and untested risks

## 演练记录 · Optional

登记临时资源归属、空库与存量升级、并发与重试、取消点、恢复后的增量验证、候选摘要和责任人。
