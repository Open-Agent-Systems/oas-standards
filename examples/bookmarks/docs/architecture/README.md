# 个人书签库 · Bookmark Library

CLI → search(query) → ordered (title, URL) pairs → stdout.
只读取内置样例。查询在本地处理，无网络、持久化或遥测。缺少参数时输出用法并返回非零。
No network or writes. Missing arguments fail with usage instructions.

Separate SQLite fixture · 独立临时演练库
[Decision](../adr/ADR-0002-title-key.md) → [Plan and evidence](../migrations/MIG-0001-title-key.md).
Only tests touch this database. 标题仍是唯一事实来源。
