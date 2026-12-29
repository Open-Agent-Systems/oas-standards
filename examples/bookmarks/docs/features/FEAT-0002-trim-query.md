# FEAT-0002 Trim pasted input · 去掉粘贴时的首尾空白

Status: Done
Decision: None - input cleanup within the existing local search boundary

Pasting " PYth " should return the same two titles as "PYth". Whitespace alone lists all.
仅清理首尾空白，不改变存储、接口或数据流，无需新增 ADR。

Evidence: From examples/bookmarks run `python3 -B -m unittest -v test_bookmarks` — test_case_and_order and test_empty_lists_all passed.

Rollback · Remove strip() to restore literal spaces. 移除 strip() 恢复原输入。
