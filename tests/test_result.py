import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from result import format_duration, render_markdown, render_share, render_svg, summarize


class ResultTests(unittest.TestCase):
    def setUp(self):
        self.challenges = [
            {"slug": "a", "title": "Alpha", "level": "easy"},
            {"slug": "b", "title": "Beta", "level": "medium"},
            {"slug": "c", "title": "Gamma", "level": "hard"},
        ]
        self.state = {
            "challenges": {
                "a": {
                    "status": "passed",
                    "attempts": 2,
                    "hintsUsed": 1,
                    "startedAt": "2026-01-01T10:00:00.000Z",
                    "completedAt": "2026-01-01T10:01:30.000Z",
                },
                "b": {
                    "status": "failed",
                    "attempts": 1,
                    "hintsUsed": 2,
                    "startedAt": "2026-01-01T10:02:00.000Z",
                },
            }
        }

    def test_summarizes_totals_and_levels(self):
        summary = summarize(
            self.challenges, self.state, "2026-01-01T11:00:00.000Z"
        )

        self.assertEqual(
            summary["totals"],
            {
                "challenges": 3,
                "fixed": 1,
                "failed": 1,
                "notStarted": 1,
                "hintsUsed": 3,
            },
        )
        self.assertEqual(
            summary["levels"],
            {
                "easy": {"fixed": 1, "total": 1},
                "medium": {"fixed": 0, "total": 1},
                "hard": {"fixed": 0, "total": 1},
            },
        )
        self.assertEqual(summary["challenges"][0]["elapsedMs"], 90000)

    def test_renders_markdown_share_and_svg(self):
        summary = summarize(
            self.challenges, self.state, "2026-01-01T11:00:00.000Z"
        )

        markdown = render_markdown(summary)
        share = render_share(summary)
        svg = render_svg(summary)

        self.assertIn("1/3 fixed", markdown)
        self.assertIn("Easy 1/1 · Medium 0/1 · Hard 0/1", markdown)
        self.assertIn("1m 30s", markdown)
        self.assertIn("Hints used: 3", share)
        self.assertTrue(svg.startswith("<svg "))
        self.assertIn('role="img"', svg)
        self.assertIn("1/3 fixed", svg)

    def test_formats_duration(self):
        self.assertEqual(format_duration(None), "-")
        self.assertEqual(format_duration(0), "0s")
        self.assertEqual(format_duration(90000), "1m 30s")
        self.assertEqual(format_duration(3660000), "1h 1m")


if __name__ == "__main__":
    unittest.main()
