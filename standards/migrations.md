# 数据库变更 · Database changes

无数据库或不涉及数据库变更时跳过。使用现有迁移工具即可，不需要第二套执行器。
Skip this guide for projects without persistent database changes. No database is required by the starter.
[计划模板 · Plan template](../starter/docs/migrations/TEMPLATE.md) /
[演练 · Rehearsal](../examples/bookmarks/docs/migrations/MIG-0001-title-key.md)

## 先明确边界 · Before

- 记录负责人、数据库引擎和版本，列出读写方、数据量、允许的锁时长和停写窗口。核查旧版是否依赖列顺序、整行插入或固定字段数。
  在新旧表结构上分别验证两版应用。把跨版本选择写入 ADR，实施和验收留在 MIG。
  Record the feature, compatibility decision, owner, engine/version, affected rows, lock budget,
  stop signal and recovery point. Test both application versions on old and expanded schemas.
- 每个数据库分别登记唯一有序版本、SHA-256 校验值、执行时间与结果，固定编码、换行、运行时及依赖。已执行文件不可改，修正另发新版本。
  校验值只比对内容，仍需审核来源。
  Assign a unique ordered version. Review a fixed artifact and its SHA-256 over exact bytes.
  Keep an execution ledger per database with version, digest, outcome and time. Never edit applied
  files. Stop on drift or unknown state and investigate before adding a corrective version.
- 备份须在隔离环境试恢复，核对关键记录和耗时。未验证恢复、无增量对账方案时不得冒险切换。
  Pause writers if consistent capture or cutover needs it. Take a consistent backup, restore
  separately, verify counts and invariants and time the drill. Define how to replay later writes.

## 执行顺序 · Sequence

1. **扩展 / Expand** — 先加可空列，保留原字段。禁止新代码提前访问尚未部署的列。
   Add compatible nullable fields before deploying new readers.
2. **回填 / Backfill** — 用数据库锁确保同一时间只运行一个迁移任务，按稳定主键分批并记录断点，避免覆盖并发更新。只对瞬时错误有限退避重试；
   不确定提交结果时先读台账和数据。验证重复执行零差异。旧写入仍在时用双写或增量追赶。
   Serialize runners with an engine lock. For large tables use bounded
   transactions, stable key ranges, progress checkpoints and conditional updates against current data.
3. **切换 / Switch** — 停用旧版写入、补齐增量，核对行数、键值、约束和典型查询后再切换读取路径。观察错误率和延迟。恢复写入前确认新写入能同步维护新旧数据。
   Drain old writers, pause writes, reconcile drift, compare counts, keys,
   constraints and representative queries. Enable new reads only after parity. Monitor errors and latency.
4. **收缩 / Contract** — 回退窗口内不删列，不提前加非空约束。清理必须另行评审，不能隐含在初次升级里。
   Wait until older clients and rollback windows expire. Review destructive
   changes separately, with a new version and fresh backup.

## 中止与恢复 · Stop and recover

锁超时、校验差异、异常即停，记录阶段及脱敏结果。核实引擎 DDL 是否可事务回滚；
部分提交先查实际状态。已提交优先向前修复；旧版仍兼容时可仅回退应用。
恢复备份前必须隔离写入，确认不丢新增数据或已批准补录方案。复验后再开放。

Stop on lock budget breach, mismatches or unexpected failures. Preserve sanitized evidence.
Roll back an open transaction only where the engine supports it. After commit, prefer a compatible
application rollback or forward repair. Restore only after write isolation and an approved plan for
post-backup writes. Recheck invariants before reopening.
