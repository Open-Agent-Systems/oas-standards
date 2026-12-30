# 历史会话检索 · 假设示例

[Architecture](architecture/README.md)

- [FEAT-0001](features/FEAT-0001-session-search.md)
- [ADR-0001](adr/ADR-0001-title-index.md)
- [MIG-0001](migrations/MIG-0001-build-index.md)

## 分开选路

1. S-01 在当前项目已授权列表中按标题扫描，保持顺序。只需 FEAT，决策行可用 `Decision: None - 沿用扫描`，移除索引相关引用并同步索引页。无需迁移。
2. S-02 增加全文入口，按[检索指南](search.md)复核正文定位、拒绝与重试。先验证权限，再讨论性能。
3. 上方互链展示可选持久索引分支。只有经测量需要且另获授权才执行。这里没有迁移制品，保留 Draft、Proposed 和 Planned。
