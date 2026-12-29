# Engineering guide · 工程规范

## 1. Boundaries · 项目边界

Keep setup, ownership and supported environments in the project README.
Describe component responsibilities, inputs, trust boundaries and recovery in
the architecture page. Keep source and tests where the runtime expects them.
项目 README 说明用途、负责人、支持环境和启动方式。文档索引指向架构与记录。
架构页只画出核心路径，标明谁能读写数据、依赖失败如何恢复。遵循语言生态的源码与测试布局。

## 2. Decisions · 何时写 ADR

Record a choice when reversing it requires migration or coordination, or when it changes
a trust boundary. Compare at least one viable alternative and describe the cost of undoing it.
Review Proposed → Accepted or Rejected. Keep history and point Superseded records to replacements.
跨团队契约、数据迁移、隐私边界变化值得写。写清约束、备选、代价与复查条件。
采纳或拒绝时保留原因，替换时从旧记录指向新决定。局部重构、文案及小修可跳过。

## 3. Features · 功能规格

For coordinated work, start with a user outcome, exclusions and a small input/output table.
Move Draft → Ready once reviewers can test the criteria, then Done with evidence or Cancelled with a reason.
需要协调时按用户可观察的结果写 FEAT，说明范围外事项，列出正常、空输入和失败用例。
若无长期决策，Decision 行简述理由。简单修复可直接在变更描述中写回归用例。

## 4. Review and evidence · 评审与证据

Review the full diff, including generated files. Check compatibility, privacy, dependencies
and rollback. Tie each acceptance example to a test name or manual action, environment,
command, observed result and untested cases. Redact private data before sharing.
核对完整差异、新增依赖和兼容性。按验收项记录环境、命令、测试名和实际结果，
注明未验证的风险。失败时保留最小复现，修复后重跑。示例见[书签规格](../examples/bookmarks/docs/features/FEAT-0001-title-search.md)。

## 5. Release · 发布和回滚

Identify the reviewed revision, previous working revision, owner and stop condition.
Smoke-test the released behavior. If it fails, stop rollout and restore the previous version.
For data changes, test backup restoration or a forward repair before deploying.
发布前指定负责人、候选版本、上一个可用版本和停止条件。发布后用代表性输入验证；
例如搜索结果顺序异常就暂停并恢复旧版本，再复跑相同用例。涉及数据变更先演练恢复或向前修复。
