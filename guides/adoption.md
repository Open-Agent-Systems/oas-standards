# Adoption and upgrades · 渐进接入与升级

Start in a clean branch. If the existing handbook already has an index, keep its prose.
先选一个功能试点。已有 handbook 时保留原文，预览后只补缺失文件。

```sh
python3 scripts/oas.py init demo --docs handbook --preview
python3 scripts/oas.py init demo --docs handbook
python3 scripts/oas.py check demo --docs handbook
```

| Default | Example mapping · 映射 |
| --- | --- |
| docs/README.md | handbook/README.md |
| docs/architecture/README.md | handbook/architecture/README.md |
| docs/features/ | handbook/features/ |
| docs/adr/ | handbook/adr/ |

Merge missing navigation from [the starter](../starter/docs/README.md) manually.
The checker expects these relative paths. For unrelated layouts keep a dedicated
subtree such as `--docs handbook/oas`, cross-link both indexes, or adopt the prose only.
若目录完全不同，可在原索引与专用子目录间互链，或只采用规范。脚本不会迁移旧文件。
已有 AGENTS.md 时自行合并适用条目。

## Keep the OAS notice · 保留随附声明

For an older installation, preview and rerun init with the original paths and options.
It adds [the OAS notice](../starter/OAS-STANDARDS-LICENSE.txt) at the target root
even with `--docs` or `--migrations`. Your own LICENSE is untouched.
If the notice already differs, both preview and installation stop before writing.
Compare the files manually and preserve existing notices. For partial adoption,
carry the complete OAS notice with copied templates or scripts.

旧项目沿用原路径和选项预览后再初始化，即可补齐独立声明。自定义目录和迁移模板共用目标根目录
的 OAS 声明，项目原 LICENSE 不变。同名声明内容不同时，预览和安装均会在写入前停止；
请人工比对并保留既有声明。单独复制模板或脚本时也请携带完整的 OAS 声明。

## Record format · 记录格式

Use UTF-8, one record per lowercase .md file directly inside features or adr.
README.md and TEMPLATE.md are reserved. Duplicate the appropriate template.
四位 ID 在同类中唯一，文件名形如 FEAT-0001-title-search.md，首行为
`# FEAT-0001 Title`。索引需含 `[Architecture](architecture/README.md)` 和每个记录的相对链接，
如 `[FEAT-0001](features/FEAT-0001-title-search.md)`。

- FEAT uses `Status: Draft`, Ready, Done or Cancelled. Use
  `Decision: [ADR-0001](../adr/ADR-0001-local-search.md)` or `Decision: None - reason`.
  Done requires `Evidence: command and result` and Accepted or Superseded decisions.
- ADR uses `Status: Proposed`, Accepted, Rejected or Superseded. Link back with
  `Feature: [FEAT-0001](../features/FEAT-0001-title-search.md)`.
- Fields start in column one. Separate multiple links with comma and space.
  字段顶格，多个链接用英文逗号和空格分隔。完成时须有证据和已采纳或后来被替代的决策（如适用）。

The checker matches literal record links by line, skipping inline backtick examples.
It does not parse Markdown rendering, execute evidence or judge its quality.
只检查约定格式，代码块和注释也可能被读取。人工复核链接呈现、证据和决定内容。

## Upgrades · 升级

Record the chosen Git commit in your project. Fetch upstream and compare the old and new
starter, scripts and standards. Test the new revision on a branch, preview, merge changes
manually and recheck. Revert that adoption commit to roll back.
记录采用的 Git 提交。升级时比较两版模板、规范和脚本，在分支上先跑测试并预览；
重复初始化只补缺，不会更新已有文件。手动合并、校验并独立提交，回退时撤销该提交。

## Optional migration plans · 可选迁移计划

No database? Keep the default layout. To upgrade an existing installation, rerun
`init demo --docs handbook --migrations --preview` with the same script, then remove
`--preview`. Only missing files are added. Merge index notes by hand.
无数据库跳过。沿用原目标和 --docs，追加 --migrations 预览后再执行。不会改写旧文件或访问数据库。
如已有 migrations 目录，先核对命名；必要时用独立文档根目录。

- Copy [the template](../starter/docs/migrations/TEMPLATE.md) to migrations/MIG-0001-title-key.md.
  Index it as `[MIG-0001](migrations/MIG-0001-title-key.md)`. Use Planned, Verified or Aborted.
  自动检查 migrations 下 MIG- 开头的 Markdown；其余文件忽略。无需向 check 传安装参数。
- Use one Feature and one Decision line as in the template. Put
  `Migration: [MIG-0001](../migrations/MIG-0001-title-key.md)` in both linked records.
  关联的 FEAT 必须也引用该 ADR。Done 需要已验证的迁移，Verified 需要已采纳或后续被替代的决策。
- After Aborted, keep the feature open or cancel it and link a new feature and plan for a revised approach.
  中止记录关联的功能不能标为 Done。保留历史，另建计划与功能并在正文互引。
- Verified requires Script, SHA256 (64 lowercase hex digits) and Evidence lines.
  The checker validates format and record links only. Verify artifact bytes independently
  as in [the tests](../examples/bookmarks/test_migration.py).
  人工复核实际脚本、校验值、环境与结果。示例的 Verified 仅指临时库演练。
  See [database rules](../standards/migrations.md) before planning a rollout.

## Optional CI · 可选持续集成

Copy scripts/oas.py to your project under tools/ and run
`python3 tools/oas.py check .` from the project root in an existing job.
只读校验无需 starter，非零退出表示检查失败。使用自定义路径时追加相同的 --docs 参数。
