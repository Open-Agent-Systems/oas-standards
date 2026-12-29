# FEAT-0001 Search by title · 按标题搜索

Status: Done
Decision: [ADR-0001](../adr/ADR-0001-local-search.md)

As a reader I want to find saved pages by part of their title. No URL matching or ranking.
读者输入部分标题即可找回页面，不匹配网址，不重新排序。

| Query | Expected titles in order · 预期顺序 |
| --- | --- |
| PYth | Python Docs, Python Tutorial |
| https | none / 无 |
| "" | all / 全部 |

Evidence: From examples/bookmarks run `python3 -B -m unittest -v test_bookmarks` — 4 passed, including test_case_and_order and test_no_url_match.

Rollback · 回退时撤掉过滤入口，直接列出内置书签。Restore unfiltered listing.
