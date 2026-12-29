"""Bookmark Library · 个人书签库"""
import sys

BOOKMARKS = (
    ("Python Docs", "https://docs.python.org/"),
    ("Git Reference", "https://git-scm.com/docs"),
    ("Python Tutorial", "https://docs.python.org/3/tutorial/"),
)


def search(query):
    term = query.strip().casefold()
    return [(title, url) for title, url in BOOKMARKS if term in title.casefold()]


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit('Usage: python3 bookmarks.py "title"')
    for title, url in search(sys.argv[1]):
        print(f"{title} | {url}")
