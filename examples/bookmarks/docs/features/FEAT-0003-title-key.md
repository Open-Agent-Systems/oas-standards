# FEAT-0003 Keep title search stable · 升级后标题搜索不变

Status: Done
Decision: [ADR-0002](../adr/ADR-0002-title-key.md)
Migration: [MIG-0001](../migrations/MIG-0001-title-key.md)

In an isolated SQLite fixture, keep original IDs and titles, including an empty string.
Legacy inserts and edits must survive reconciliation. Compare ordered results for
pyth, docs, git and empty input. No CLI or persistent database changes.
演练限定临时库。升级后旧版仍能按指定列读写，重跑无重复数据。失败时继续以原标题搜索。

Evidence: From repo root run `python3 -B -m unittest discover -s examples/bookmarks -v` — 10 passed, including test_old_writes_and_cutover and test_rollback_then_retry.
