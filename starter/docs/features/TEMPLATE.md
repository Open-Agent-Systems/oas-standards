# FEAT-0001 标题 · Title

Status: Draft
Decision: None - 写明无需新增决策的理由 / explain why no decision is needed

按需替换决策行并反向链接，无 ADR 时写明理由。删除本段提示。
Use Draft / Ready / Done / Cancelled. Replace Decision when needed with
`Decision: [ADR-0001](../adr/ADR-0001-storage.md)` and link back.

## 用户、目标与非目标 · User and scope

## 前提、动作、可观察结果与边界 · Acceptance

## 验证与回退 · Verification and rollback

完成时另起一行写 `Evidence: 实际命令和结果`。
For Done, add a line starting with `Evidence: ` and actual command and result.

## 交付补充 · Optional

严格检查时取消下列行的行内代码格式并填写。指南必须位于 docs 内。

- `Guide: [使用指南](../search.md)`
- `Candidate: 完整版本或摘要`
- `Verification: 条件号、预期、实测、证据目录、签认与未测风险`

记录用户入口、错误恢复、适用版本、兼容性与指南链接检查结果。
