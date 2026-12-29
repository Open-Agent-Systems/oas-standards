# Project documentation · 项目文档

[Architecture](architecture/README.md) · 系统边界与数据流

## Features · 功能

## Decisions · 决策

For database changes only, use the optional migrations/TEMPLATE.md and index the plan here.
数据库项目按需安装迁移模板，将计划登记在这里。普通修复只需回归证据。

## Adding a record · 新增记录

Copy [FEAT](features/TEMPLATE.md) or [ADR](adr/TEMPLATE.md) within its folder.
复制对应模板，分配未使用的四位编号，替换标题和链接，在上方登记。
Use four digits and a lowercase slug, e.g. `features/FEAT-0001-title-search.md`.
Index it above as `[FEAT-0001](features/FEAT-0001-title-search.md)`.
Keep field names in English. Separate multiple links with comma and space.
保留英文字段名，多链接用英文逗号和空格隔开，双向引用。
