# FEAT-0002 去掉粘贴时的首尾空白 · Trim pasted input

Status: Done
Decision: None - input cleanup within the existing local search boundary

粘贴 " PYth " 与 "PYth" 结果一致，纯空白列出全部。仅清理首尾空白，不改变存储、接口或数据流，无需新增 ADR。
Pasting " PYth " should return the same two titles as "PYth". Whitespace alone lists all.

Evidence: 在 examples/bookmarks 运行 / Run in examples/bookmarks: `python3 -B -m unittest -v test_bookmarks` — test_case_and_order and test_empty_lists_all passed.

移除 strip() 恢复原输入。Remove strip() to restore literal spaces.
