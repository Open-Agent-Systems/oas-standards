# 工程规范 · Engineering guide

[接入指南](../guides/adoption.md) · [English](../README.en.md)

## 记录放哪里 · Where to look

ADR 解释特定范围内的重要选择。开发过程、迁移步骤和验收结果各有记录位置。按下面的路径追踪一次变更。

An ADR explains an important choice within a defined scope. It is not the whole development log.

| 位置 · Location | 内容 · Responsibility |
| --- | --- |
| README → docs/README.md | 项目启动、负责人和文档索引 · Setup and navigation |
| docs/architecture/README.md | 当前架构，链接影响边界的 ADR · Current boundaries and data flow |
| AGENTS.md or contributing guide | 日常开发、测试命令与协作方式 · Daily commands and conventions |
| docs/features ↔ docs/adr | 验收标准与重要取舍 · Behavior and acceptance ↔ choices and alternatives |
| docs/migrations ↔ feature and decision | [迁移计划、兼容性与证据 · Plan, compatibility and evidence](migrations.md) |
| 版本化脚本和测试 · Versioned scripts and tests | 按迁移编号关联脚本、校验值及回归测试 · Executable steps |
| 评审与发布记录 · Change review and release log | 评审、发布批次、结果与回退记录 · Reviewed revision, checks, rollout and rollback |

从 FEAT 或 MIG 链到变更和发布记录，评审及发布记录回引同一编号。敏感日志只留受控引用。
[修剪空格 · Trim whitespace](../examples/bookmarks/docs/features/FEAT-0002-trim-query.md)
只补回归即可；[兼容旧写入 · Legacy writers](../examples/bookmarks/docs/adr/ADR-0002-title-key.md)
涉及跨版本读写契约，需要 ADR。替代时在新旧决策间互链，说明原因和适用版本。

Link the change and release from the feature or plan and cite the same IDs in the review
and release notes. Keep sensitive execution logs restricted. When replacing an ADR, link
both directions, explain why and preserve the original decision.

## 1. 项目边界 · Boundaries

项目 README 说明用途、负责人、支持环境和启动方式。文档索引指向架构与记录。
架构页只画出核心路径，标明谁能读写数据、依赖失败如何恢复。遵循语言生态的源码与测试布局。

Keep setup, ownership and supported environments in the project README.
Describe component responsibilities, inputs, trust boundaries and recovery in
the architecture page. Keep source and tests where the runtime expects them.

## 2. 何时写 ADR · Decisions

跨团队契约、数据迁移、隐私边界变化值得写。写清约束、备选、代价与复查条件。
采纳或拒绝时保留原因，替换时从旧记录指向新决定。局部重构、文案及小修可跳过。

Record a choice when reversing it requires migration or coordination, or when it changes
a trust boundary. Compare at least one viable alternative and describe the cost of undoing it.
Review Proposed → Accepted or Rejected. Keep history and point Superseded records to replacements.

## 3. 功能规格 · Features

需要协调时按用户可观察的结果写 FEAT，说明范围外事项，列出正常、空输入和失败用例。
若无长期决策，Decision 行简述理由。简单修复可直接在变更描述中写回归用例。

For coordinated work, start with a user outcome, exclusions and a small input/output table.
Move Draft → Ready once reviewers can test the criteria, then Done with evidence or Cancelled with a reason.

## 4. 评审与证据 · Review and evidence

核对完整差异、新增依赖和兼容性。按验收项记录环境、命令、测试名和实际结果，
注明未验证的风险。失败时保留最小复现，修复后重跑。示例见[书签规格](../examples/bookmarks/docs/features/FEAT-0001-title-search.md)。

Review the full diff, including generated files. Check compatibility, privacy, dependencies
and rollback. Tie each acceptance example to a test name or manual action, environment,
command, observed result and untested cases. Redact private data before sharing.

## 5. 发布和回滚 · Release

发布前指定负责人、候选版本、上一个可用版本和停止条件。发布后用代表性输入验证；
例如搜索结果顺序异常就暂停，确认数据兼容后恢复旧版本，再复跑相同用例。涉及数据变更先演练恢复或向前修复。

Identify the reviewed revision, previous working revision, owner and stop condition.
Smoke-test the released behavior. If it fails, stop rollout and verify data compatibility before restoring the previous version.
For data changes, test backup restoration or a forward repair before deploying.

## 交付检查

参照[边界表](../starter/docs/architecture/README.md)、[证据记录](../guides/evidence.md)、[风险矩阵](../guides/review.md)和[发行草稿](../guides/release.md)。旧记录兼容读取，新增字段可按需严格检查。
