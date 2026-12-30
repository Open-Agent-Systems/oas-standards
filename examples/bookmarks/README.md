# 个人书签库 · Bookmark Library

[English](#english) · [示例索引](docs/README.md) · [返回首页](../../README.md)

在本目录运行，预期依次返回 Python Docs 和 Python Tutorial。搜索忽略大小写，去掉查询首尾空白，不匹配网址。可修改 bookmarks.py 的 BOOKMARKS 更换样例，共享测试只用虚构或公开数据。

```sh
python3 bookmarks.py " PYth "
python3 -B -m unittest -v test_bookmarks
```

## 在新项目中记录一次变更

先回到规范仓库根目录（从本目录执行 `cd ../..`），假设已按首页步骤创建相邻的 my-project。把示例当作已完成的参考，自己的项目只记录真实结果。

1. 在目标 `docs/features/` 复制 TEMPLATE.md 为 `FEAT-0001-title-search.md`。参考[功能规格](docs/features/FEAT-0001-title-search.md)，写出标题匹配、空查询、只匹配网址的反例。未验收时保留 Draft。
2. 在 `docs/adr/` 同样创建 `ADR-0001-local-search.md`。对照[本地搜索决策](docs/adr/ADR-0001-local-search.md)比较远程索引与本地扫描。把 FEAT 的决策行改成 `Decision: [ADR-0001](../adr/ADR-0001-local-search.md)`，去掉 ADR 模板中 Feature 行的反引号，确认两个文件双向引用，在 `docs/README.md` 登记两个链接。
3. 使用下方命令校验目标项目。两条记录应显示 `OK: 2 records`。评审采纳后将 ADR 设为 Accepted，验收后在 FEAT 填写 Evidence 并改为 Done，再次检查。

```sh
python3 scripts/oas.py check "$(dirname "$PWD")/my-project"
```

[修剪空白](docs/features/FEAT-0002-trim-query.md)可跳过新 ADR。若要看兼容性变更，沿[功能](docs/features/FEAT-0003-title-key.md) → [决策](docs/adr/ADR-0002-title-key.md) → [临时库演练](docs/migrations/MIG-0001-title-key.md)阅读。从仓库根目录运行以下测试，不连接业务数据库。

```sh
python3 -B -m unittest discover -s examples/bookmarks -p test_migration.py -v
```

## English

[简体中文](README.md) · [English home](../../README.en.md)

Run the first block in this folder. Expect Python Docs and Python Tutorial in order. Edit BOOKMARKS to change the sample. Use synthetic or public data.

For a fresh sibling project created with the quick start, copy both templates to the filenames above, link the feature and decision both ways and list them in the index. Run the second block from the repository root. Expect two records. After approval, set the ADR to Accepted. Record actual evidence before marking the feature Done. The last block runs the independent SQLite rehearsal on temporary data.
