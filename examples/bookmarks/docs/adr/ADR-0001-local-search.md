# ADR-0001 查询留在本地 · Keep search local

Status: Accepted
Feature: [FEAT-0001](../features/FEAT-0001-title-search.md)

个人收藏可能暴露偏好。远程索引需同步并传输查询，因此在本地对查询和标题做
casefold 后执行子串匹配。代价是每次扫描全部标题。若大库交互变慢，先测量，
再考虑本地索引。保留相同的输入输出接口即可切回扫描。

A personal collection may reveal interests. A remote index adds synchronization
and sends queries off-device. Scan local titles on demand, using Unicode casefold
on both sides. Preserve input order. Cost grows linearly with total title length.

Revisit a local index if measured latency hurts interaction. Keep the scan as fallback.
