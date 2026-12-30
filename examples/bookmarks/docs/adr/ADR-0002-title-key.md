# ADR-0002 保留旧版读写 · Preserve old writers

Status: Accepted
Feature: [FEAT-0003](../features/FEAT-0003-title-key.md)
Migration: [MIG-0001](../migrations/MIG-0001-title-key.md)

仅适用于演练。保留原标题为事实来源，新增可空派生键，旧写入退出前始终读取原标题。
Scope is the SQLite rehearsal only. Keep the local scan in
[ADR-0001](../adr/ADR-0001-local-search.md). The CLI remains unchanged.

每次读取时计算最简单，强制非空则破坏旧写入。选择可空键以演示分阶段部署，
代价是额外空间和一致性维护。未证明提速。若不能控制写入方，放弃切读。
Computing on every read avoids drift. A required column would break old inserts.
Choose a nullable cache to allow staged deployment and reuse folded text, at the cost of
storage and reconciliation. This does not guarantee faster substring scans.
Revisit on runtime Unicode changes. No decision is superseded.
