# OAS Standards

[记录验收证据](guides/evidence.md) · 搜「检索」，核对标题 3 条与全文 4 条，再看 C1 退回、C2 复审。 参阅[评审矩阵](guides/review.md)与[发布演练](guides/release.md)。

![会话检索与交付核对](docs/readme/evidence.svg)

本地独立使用，阅读和手工演练无需 Python。只读查询不认领，低风险小修按宿主规则自验。权限、数据及风险不明的变更须独立只读评审与指定人员验收。保留 LICENSE 与署名，记录来源、完整版本或清单摘要。升级在新目录比对，冲突沿用宿主规则，旧引用可切回。缺少授权、同轮证据或必要环境立即暂停。

## 按需选用

[English](README.en.md) · [MIT 英文原文](LICENSE) · [中文参考译文](docs/LICENSE.zh-CN.md)

用 Markdown 模板记录功能如何验收、架构为何这样选、数据变更如何恢复，也可用 Python 检查记录之间的引用。

![历史会话标题索引的功能规格与架构决策互链，持久索引的迁移计划分别与两者互链，普通小修可以跳过](docs/readme/standards.svg)

*假设场景，双箭头表示文档互链。普通修复可只留回归证据。功能没有新决策时，在 FEAT 中写 `Decision: None - 理由`。*

## 30 秒试用

打开 [AGENTS.md](AGENTS.md) 和[分级、模板与检查单](guides/manual.md)，把需要的段落连同下面这段交给助手。无需 Python、安装或联网。

```text
为当前项目加一个只搜会话标题的搜索框。
四条合成会话中，前三条标题含「检索」，《整理周报》仅正文含该词。
输入「 检索 」应按原顺序命中三条，清空恢复四条，不跨项目。
给出最少记录、可复制的验收条件与一个反例。区分现有扫描和拟议索引，不实施迁移。
```

配合使用时，让 OAS Skills 的 oas-accept 按条件核对候选。可在 OAS Design 的 examples/sessions/index.html 试搜，不能用模拟结果证明拟议索引有效。

本地预览使用随包文件。下文克隆命令仅用于获取公开基线，新增入口与示例以实际所选版本为准。

## 从扫描到拟议索引

| 从哪个模板开始 | 本例在项目的 `docs/` 下写什么 |
| --- | --- |
| [功能规格](starter/docs/features/TEMPLATE.md) | [features/FEAT-0001-session-search.md](examples/session-search/docs/features/FEAT-0001-session-search.md) 约定按标题搜「检索」命中三条，清空恢复四条。 |
| [架构决策](starter/docs/adr/TEMPLATE.md) | [adr/ADR-0001-title-index.md](examples/session-search/docs/adr/ADR-0001-title-index.md) 比较扫描和索引，说明旧客户端写入时如何避免漏查。 |
| [迁移计划](starter/docs/migrations/TEMPLATE.md) | [migrations/MIG-0001-build-index.md](examples/session-search/docs/migrations/MIG-0001-build-index.md) 规划回填、增量核对和中止恢复。 |

在 [docs/README.md](starter/docs/README.md) 登记各记录，按类型分配未使用的四位编号。保留英文字段名。此例仍处于 Draft、Proposed 和 Planned。需人工对照新旧查询结果、写入成本和恢复演练，再据实更新状态。关联的 MIG 必须先 Verified，FEAT 才可 Done。

可单独阅读[工程规范](standards/README.md)和[数据库变更指南](standards/migrations.md)。基础模板不要求数据库或其他 OAS 项目。

## 进阶选用 Python 检查拟议索引方案

在仓库根目录用 Python 3.9+ 运行。两次检查分别读取[历史会话计划](examples/session-search/docs/README.md)和[书签库示例](examples/bookmarks/README.md)。

```sh
python3 scripts/oas.py check examples/session-search
python3 scripts/oas.py check examples/bookmarks
```

实测输出依次为 `OK: 3 records` 和 `OK: 6 records`。脚本检查架构入口、编号、标题、状态、索引登记、互链及特定状态的证据字段格式。它不会执行迁移或核实证据真实性。

## 进阶选用 Python 工具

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

## 可选严格模式

在仓根执行 `python3 scripts/oas.py check examples/session-search --strict`。检查各 FEAT 的 Candidate、Verification 和指向 docs 内文件的 Guide。默认只提示旧档缺项。通过不证明证据真实或发布获准。
