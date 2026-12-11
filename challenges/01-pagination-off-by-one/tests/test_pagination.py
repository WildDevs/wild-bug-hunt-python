import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pagination import paginate


class PaginationTests(unittest.TestCase):
    def setUp(self):
        self.items = ["a", "b", "c", "d", "e"]

    def test_first_page_contains_full_page_size(self):
        self.assertEqual(paginate(self.items, 1, 2), ["a", "b"])

    def test_middle_page_contains_full_page_size(self):
        self.assertEqual(paginate(self.items, 2, 2), ["c", "d"])

    def test_last_page_keeps_final_item(self):
        self.assertEqual(paginate(self.items, 3, 2), ["e"])

    def test_page_after_end_is_empty(self):
        self.assertEqual(paginate(self.items, 4, 2), [])


if __name__ == "__main__":
    unittest.main()
