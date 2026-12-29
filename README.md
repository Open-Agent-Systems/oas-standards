# OAS Standards

Reusable engineering conventions and a copyable documentation starter.
可独立使用的工程规范与文档骨架，适合新项目和逐步接入的已有项目。

## License · 许可

Original OAS Standards materials use the [MIT License](LICENSE). Keep the copyright
and permission notices with copies or substantial portions. Copy the whole starter
including `OAS-STANDARDS-LICENSE.txt`, or use `init` to include it automatically.
This does not change the license of your own work, your project or third-party dependencies.

本仓原创内容采用 [MIT 许可证](LICENSE)。复制全部或实质性部分时保留版权与许可声明。
手动复制 starter 时一并携带 `OAS-STANDARDS-LICENSE.txt`，初始化会自动附带。
此声明仅适用于 OAS 原创材料，不改变下游项目、自写内容或第三方依赖的许可。

## 快速开始 · Quick start

使用 Git 和 Python 3.9+（macOS 或 Linux，无第三方包）。在工作目录执行，替换
`my-project` 为目标项目路径，目标可尚不存在。工具在克隆目录内运行，以下路径相对当前工作目录。
Use Git and Python 3.9+ on macOS or Linux. Replace `my-project` with your target path.
Run these three steps from the same working directory.

```sh
git clone https://github.com/Open-Agent-Systems/oas-standards.git
python3 oas-standards/scripts/oas.py init my-project --preview
python3 oas-standards/scripts/oas.py init my-project && python3 oas-standards/scripts/oas.py check my-project
```

Expect `OK: 0 records` for a fresh project. Preview writes nothing. Init adds missing files only.
Use `--docs handbook` on each invocation to change the documentation root.
Avoid symlink components, `..` and `.git`. The root AGENTS.md is reserved.
Use a trusted, idle project directory.
Installation is per file. After an interruption inspect partial files before retrying.
已有文件保留，项目 README 由项目自己维护。新项目校验显示零条记录。
每次附加 `--docs handbook` 可自定义文档根目录。使用真实路径，避免符号链接、上级跳转和 .git。
安装期间避免并发修改，中断后先检查已写文件。已有索引可能需[手工合并与升级](guides/adoption.md)。

```text
starter/
├── AGENTS.md
├── OAS-STANDARDS-LICENSE.txt
└── docs/
    ├── README.md
    ├── architecture/README.md
    ├── adr/TEMPLATE.md
    └── features/TEMPLATE.md
```

## Try it · 运行个人书签库

From the cloned repository root / 在克隆仓库根目录执行

```sh
python3 examples/bookmarks/bookmarks.py " PYth "
python3 scripts/oas.py check examples/bookmarks
python3 -B -m unittest discover -s examples/bookmarks -v
python3 -B -m unittest discover -s scripts -v
```

Expected titles are Python Docs and Python Tutorial, with six records in the index.
预期按顺序输出两个标题及网址，索引含六条记录。
[Title search · 按标题搜索](examples/bookmarks/docs/features/FEAT-0001-title-search.md)
↔ [Local scan · 本地扫描](examples/bookmarks/docs/adr/ADR-0001-local-search.md)
· [Small fix · 无需 ADR 的小修](examples/bookmarks/docs/features/FEAT-0002-trim-query.md)

## Optional database changes · 可选数据库变更

Skip this section without a database. An ADR explains the choice, a FEAT specifies behavior,
and a MIG records rollout and verification. ADR 记录取舍，开发流程、执行脚本和验收证据各有归处。
[Responsibilities · 开发分工](standards/README.md) /
[Rules · 数据库规范](standards/migrations.md) /
[Upgrade · 已有项目接入](guides/adoption.md) /
[SQLite rehearsal · 临时演练](examples/bookmarks/docs/migrations/MIG-0001-title-key.md)

From the repository root / 在本仓根目录执行。初始化仅添加文档，测试仅使用临时数据库。

```sh
python3 scripts/oas.py init demo --migrations --preview
python3 scripts/oas.py init demo --migrations
python3 scripts/oas.py check demo
python3 -B -m unittest discover -s examples/bookmarks -p test_migration.py -v
```

## Design and contributions · 设计与贡献

[Standards · 工程规范](standards/README.md) cover review, evidence and rollback.
The [starter](starter/docs/README.md) contains plain Markdown so projects can keep their own tools.
Scripts stay outside the target to avoid runtime dependencies. Adopt only what helps.
规范与模板分开，项目只接收 Markdown 和随附许可，按需记录，无需安装其他仓库或绑定客户端。

For contributions, explain the use case, keep templates and checker aligned, run both suites
above and include results and rollback notes in the pull request.
贡献时说明场景，同步修改模板和校验规则，运行以上两组测试，在 PR 中附上结果与回退方式。

[OAS Standards](https://github.com/Open-Agent-Systems/oas-standards)
· Optional / 可选 [OAS Design](https://github.com/Open-Agent-Systems/oas-design)
· [OAS Skills](https://github.com/Open-Agent-Systems/oas-skills)
