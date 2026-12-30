# FEAT-0001 按标题搜索 · Search by title

Status: Done
Decision: [ADR-0001](../adr/ADR-0001-local-search.md)

读者输入部分标题即可找回页面，不匹配网址，不重新排序。
As a reader I want to find saved pages by part of their title. No URL matching or ranking.

| 查询 · Query | 预期顺序 · Expected titles in order |
| --- | --- |
| PYth | Python Docs, Python Tutorial |
| https | none / 无 |
| "" | all / 全部 |

Evidence: 在 examples/bookmarks 运行 / Run in examples/bookmarks: `python3 -B -m unittest -v test_bookmarks` — 4 passed, including test_case_and_order and test_no_url_match.

回退时撤掉过滤入口，直接列出内置书签。Restore unfiltered listing.
