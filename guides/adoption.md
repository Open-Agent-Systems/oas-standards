# 已有项目接入与升级

[English](#english) · [返回首页](../README.md)

## 从一个功能开始

在干净分支试用。以下命令从规范仓库根目录执行，把 `demo` 替换为目标项目的真实路径。
已有文档放在 `handbook` 时，所有命令都带上 `--docs handbook`。沿用默认 `docs` 时去掉该参数。

```sh
python3 scripts/oas.py init demo --docs handbook --preview
python3 scripts/oas.py init demo --docs handbook
python3 scripts/oas.py check demo --docs handbook
```

预览后核对每个 `add` 和 `keep`。安装逐个创建文件，不覆盖原文，也不搬迁旧文档。
如原有目录结构差异较大，可选 `--docs handbook/oas` 并让两份索引互链，或只采用规范。
已有 AGENTS.md 时自行合并适用条目。只在可信且无人同时修改的目录运行，避免符号链接、`..` 和 `.git`。

## 登记记录

1. 在 `features` 或 `adr` 内复制同目录的 TEMPLATE.md，使用 UTF-8。每类分配唯一的四位编号，文件名用小写英文、数字和短横线，如 `FEAT-0001-title-search.md`，首行写 `# FEAT-0001 按标题搜索`。保留 README.md 和 TEMPLATE.md 作为索引和模板。
2. 在文档根目录的 README.md 保留 `[Architecture](architecture/README.md)`，逐条登记记录，如 `[FEAT-0001](features/FEAT-0001-title-search.md)`。示例外的反引号不要复制到实际字段或链接中。
3. 字段顶格，保留英文键和状态，使用英文冒号加空格。多个链接用英文逗号和空格分隔。正文可用中文。

| 记录 | 状态 | 关联与验收 |
| --- | --- | --- |
| FEAT | Draft、Ready、Done、Cancelled | 写 `Decision: [ADR-0001](../adr/ADR-0001-local-search.md)` 或 `Decision: None - 无需新决策的理由`。Done 要求 `Evidence: 命令和实测结果`，关联的 ADR 须为 Accepted 或 Superseded。 |
| ADR | Proposed、Accepted、Rejected、Superseded | 用 `Feature: [FEAT-0001](../features/FEAT-0001-title-search.md)` 回链，记录替代方案、影响和适用范围。 |
| MIG | Planned、Verified、Aborted | 仅数据库变更按需添加，见下文。 |

## 可选迁移计划

沿用上述路径，在预览和安装的 `init` 命令末尾加 `--migrations`。校验命令保持不变。安装只补文档，不访问数据库。

复制[模板](../starter/docs/migrations/TEMPLATE.md)为 `migrations/MIG-0001-title-key.md`，在索引登记 `[MIG-0001](migrations/MIG-0001-title-key.md)`。MIG 的 Feature 和 Decision 分别指向功能和决策，FEAT 也要引用同一 ADR。两者都加 `Migration: [MIG-0001](../migrations/MIG-0001-title-key.md)` 回链。

Verified 要求已采纳或后来被替代的决策，以及 Script、SHA256（64 位小写十六进制）、Evidence 三行。独立核验脚本字节和实际结果，参见[迁移规范](../standards/migrations.md)与[测试](../examples/bookmarks/test_migration.py)。关联迁移全部 Verified 后功能才能 Done。中止时保留历史，让原功能保持未完成或取消，修订方案另建功能和计划并互引。

## 校验失败怎么办

- **路径冲突或安装中断**。核对真实路径和已写文件。若独立声明与 [OAS 原文](../starter/OAS-STANDARDS-LICENSE.txt)不同，预览和安装都会在写入前停止。人工对照并保留原声明，避免覆盖。项目自己的 LICENSE 始终由项目维护。
- **缺索引、编号或回链**。对照[模板索引](../starter/docs/README.md)合并原 README，核对文件名、标题、编号、状态和相对路径。校验直接读取 features 和 adr 下的 .md 文件，跳过 README.md 和 TEMPLATE.md，迁移目录只检查 MIG- 开头的 .md 文件。
- **证据不全**。先运行验收命令再填结果。`check` 只读，非零退出表示失败。它按行匹配，跳过单反引号行内示例，代码块和注释仍可能被读取。它不执行证据命令，也不判断结论是否成立。

## 升级与回退

记录采用的 Git 提交。升级时比较两版 starter、scripts 和 standards，在分支上跑测试、按原参数预览，再补缺并手动合并。旧版可这样补齐独立许可声明。重新校验后单独提交，回退时撤销该提交。

已有持续集成可只复制 `scripts/oas.py` 到目标 `tools/`，携带完整的 OAS 英文许可声明，从项目根目录运行 `python3 tools/oas.py check .`。自定义文档根目录时仍需追加相同的 `--docs` 参数。

## English

[简体中文](adoption.md) · [English home](../README.en.md)

Run the three commands above from the standards repository on a clean branch. Replace demo with a trusted, idle project path. Avoid symlinks, `..` and `.git`. Use the same documentation root throughout. For incompatible layouts use `--docs handbook/oas` and cross-link indexes.

Init creates missing files individually. Inspect partial files after interruption. Merge navigation and AGENTS.md manually. A conflicting OAS notice blocks preview and installation. Preserve existing notices and keep the complete English OAS notice with copied material. Your LICENSE remains yours.

Use UTF-8 and one record per file. Copy the appropriate template, remove formatting backticks and use an unused four-digit ID, a lowercase slug and a matching first heading. Keep the literal Architecture link and list each record in the index. See the table above for field syntax and states. Start fields in column one and separate links with comma and space. FEAT and ADR must link back to each other unless the feature gives a reason for no decision. Done requires evidence and Accepted or Superseded decisions.

Append `--migrations` to init only for database changes. Register MIG records in the index. Link each to a feature and its decision, with Migration backlinks on both. Verified requires an accepted or superseded decision, script, 64 lowercase hexadecimal SHA256 digits and evidence. Done requires verified migrations. For Aborted, leave the feature open or cancel it and cross-link a replacement plan and feature.

Check exits nonzero on errors. Review names, index, links, states and evidence. It reads lines, skips single-backtick inline examples and can match comments or code blocks. Verify artifacts and results separately. For existing CI, copy scripts/oas.py to tools/ with its notice and run `python3 tools/oas.py check .` with the same docs option.

Record the adopted commit. Compare starter, scripts and standards on upgrade, test, preview, merge and recheck on a branch. Revert the adoption commit to roll back.
