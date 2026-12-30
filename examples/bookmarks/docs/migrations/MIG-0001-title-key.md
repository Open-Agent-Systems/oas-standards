# MIG-0001 回填标题搜索键 · Backfill title_key

Status: Verified
Feature: [FEAT-0003](../features/FEAT-0003-title-key.md)
Decision: [ADR-0002](../adr/ADR-0002-title-key.md)
Script: [Python migration](../../mig_0001.py)
SHA256: 4980bef63e967512d588fcfd1ba077f7e776795a00602a11fbbe149dffcfecf6

## 边界 · Scope

仅用三条虚构数据，测试负责执行。下列命令从仓库根目录运行。
Owner is the test runner. Python 3.9.6 / SQLite 3.51.0 and Python 3.12.14 / SQLite 3.53.1, three synthetic rows.
Only temporary data, no production runner. Legacy clients name columns explicitly.
原标题为`TEXT NOT NULL`（禁止 NULL，允许空字符串）。旧版按列名读写，升级前后均可用。
新版仅在扩展后双写，旧写入仍在时禁止单独依赖键。切回旧版后再次切换必须重做核对。

## 执行 · Run

1. Simulate a write pause. Back up before migration and verify a separate in-memory restore after migration.
   模拟停写，迁移前备份，迁移后恢复到隔离库，核对原三行、两列和完整性。此恢复用例在备份后仅执行迁移，无新增业务写入。
2. BEGIN IMMEDIATE, zero wait. Check history(version, sha), expand with nullable TEXT,
   repair missing and stale keys, verify every row and commit the ledger atomically.
   This minimal ledger stores only version and digest. Production logs also need time and outcome.
   新增可空 title_key，修复缺失和过期键，逐行核验后与版本和摘要一并提交。锁冲突、摘要漂移或行不一致即停。单事务仅适合小样本。失败回滚，排除原因后手动重试。
3. After simulated legacy insert and update, pause and rerun before key reads.
   新版写入同时维护两列。比较查询顺序，差异则切回原标题读取并保留新列。
   Repair committed defects with a new version. Never restore over later writes.
4. Defer contraction until old clients and rollback window expire. 本次不删列、不收紧约束。

## 实测 · Results

Evidence: `python3 -B -m unittest discover -s examples/bookmarks -p test_migration.py -v` — 6 passed.

[Tests](../../test_migration.py) verified 3 → 0 updates on retry, empty → empty,
Straße → strasse, exact originals retained, one history row, integrity ok.
首次更新 3 行，重跑 0 行。空标题仍为空，Straße 转为 strasse。旧版新增和改名后修复 2 行，双写后再跑为 0。锁竞争拒绝并在释放后成功，
摘要漂移中止。触发器注入失败后恢复两列、无台账，重试成功。隔离恢复三行一致。
No live traffic, large batches, restore timing or other engines tested. 演练不证明生产可用。
