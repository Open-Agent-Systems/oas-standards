# OAS Standards · 工程规范与项目文档骨架

[English](README.en.md) · [MIT 英文原文](LICENSE) · [中文参考译文](docs/LICENSE.zh-CN.md)

给新项目搭建文档入口，或从现有项目的一次变更开始，记录用户需要什么、为什么这样设计、如何验证和回退。
你可以只读[工程规范](standards/README.md)，也可以把 [Markdown 模板](starter/docs/README.md) 装到项目里。无需数据库、特定开发工具或其他 OAS 仓库。

## 快速开始

准备 Git 和 Python 3.9+（macOS 或 Linux，仅用标准库）。在同一工作目录执行以下三步，把 `my-project` 换成目标路径。新目录可以尚不存在，已有项目建议先切到干净分支。

```sh
git clone https://github.com/Open-Agent-Systems/oas-standards.git
python3 oas-standards/scripts/oas.py init my-project --preview
python3 oas-standards/scripts/oas.py init my-project && python3 oas-standards/scripts/oas.py check my-project
```

预览只列出计划。`add` 表示补齐缺失文件，`keep` 表示保留原文件。新项目应显示 `OK: 0 records`，模板不计入记录。

```text
my-project/
├── AGENTS.md
├── OAS-STANDARDS-LICENSE.txt
└── docs/
    ├── README.md
    ├── architecture/README.md
    ├── adr/TEMPLATE.md
    └── features/TEMPLATE.md
```

打开目标的 `docs/README.md`，先在架构页写清项目边界和数据流。项目根 README 和 LICENSE 由你维护。
已有索引不会自动合并，校验失败时请按[接入与升级指南](guides/adoption.md)补链接。自定义目录要在每次命令中使用相同的 `--docs handbook`。

## 跟着书签库做一次变更

在克隆的仓库根目录执行以下命令。前两条应依次列出 Python Docs 和 Python Tutorial，再显示 `OK: 6 records`。后两条运行示例和工具测试。

```sh
python3 examples/bookmarks/bookmarks.py " PYth "
python3 scripts/oas.py check examples/bookmarks
python3 -B -m unittest discover -s examples/bookmarks -v
python3 -B -m unittest discover -s scripts -v
```

1. **FEAT 写用户能看到的结果。** [按标题搜索](examples/bookmarks/docs/features/FEAT-0001-title-search.md)只匹配标题，保留原顺序。需要多人对齐验收时写，日常小修可直接在评审里记录回归结果。
2. **ADR 写重要选择。** [本地扫描](examples/bookmarks/docs/adr/ADR-0001-local-search.md)避免将查询发往外部，代价是每次扫描所有标题。[去掉首尾空白](examples/bookmarks/docs/features/FEAT-0002-trim-query.md)不改变系统边界，无需新 ADR。
3. **MIG 写数据库变更和证据。** [兼容旧版写入](examples/bookmarks/docs/adr/ADR-0002-title-key.md)时，先增加可空搜索键，再回填和核对。[临时库演练](examples/bookmarks/docs/migrations/MIG-0001-title-key.md)与命令行搜索相互独立。需要时给两次 `init` 追加 `--migrations`，只增加计划模板，不操作数据库。

接下来可按[示例步骤](examples/bookmarks/README.md)复制模板、登记编号并校验。升级时记录采用的提交，比较模板和脚本差异，预览、手动合并后复验。重复初始化不会更新已有文件。

## 贡献与许可

提交变更时说明场景、验证结果和回退方式，模板或字段变动应同步更新校验器并运行上面两组测试。
可选配套项目有 [OAS Design](https://github.com/Open-Agent-Systems/oas-design) · [OAS Skills](https://github.com/Open-Agent-Systems/oas-skills)。

本仓原创内容采用 [MIT 许可证英文原文](LICENSE)，[中文参考译文](docs/LICENSE.zh-CN.md)仅供阅读。
分发副本或实质性部分时须保留版权和英文许可声明。手动复制时请一并携带 [OAS-STANDARDS-LICENSE.txt](starter/OAS-STANDARDS-LICENSE.txt)，初始化会自动附带。下游项目、自写内容和第三方依赖的许可不变。
