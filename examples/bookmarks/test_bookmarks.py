import unittest

from bookmarks import BOOKMARKS, search


class SearchTest(unittest.TestCase):
    def test_case_and_order(self):
        self.assertEqual(search(" PYth "), [BOOKMARKS[0], BOOKMARKS[2]])

    def test_no_url_match(self):
        self.assertEqual(search("https"), [])

    def test_empty_lists_all(self):
        self.assertEqual(search("  "), list(BOOKMARKS))

    def test_no_result(self):
        self.assertEqual(search("missing"), [])
