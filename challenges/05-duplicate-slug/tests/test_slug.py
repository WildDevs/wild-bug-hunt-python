import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from slug import slugify, unique_slug


class SlugTests(unittest.TestCase):
    def test_slugs_are_lowercase_and_use_single_hyphens(self):
        self.assertEqual(slugify("Hello World"), "hello-world")
        self.assertEqual(slugify("  Already Slugged  "), "already-slugged")

    def test_existing_slug_gets_numeric_suffix(self):
        self.assertEqual(unique_slug("Hello World", ["hello-world"]), "hello-world-2")
        self.assertEqual(
            unique_slug("Hello World", ["hello-world", "hello-world-2"]),
            "hello-world-3",
        )

    def test_new_slug_is_not_changed(self):
        self.assertEqual(unique_slug("Hello World", ["something-else"]), "hello-world")


if __name__ == "__main__":
    unittest.main()
