import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from days import day_key, group_by_day


class DayTests(unittest.TestCase):
    def test_late_utc_event_belongs_to_next_local_day(self):
        self.assertEqual(day_key("2026-01-01T23:30:00Z", "Europe/Berlin"), "2026-01-02")

    def test_early_utc_event_belongs_to_current_local_day(self):
        self.assertEqual(day_key("2026-01-01T22:30:00Z", "Europe/Berlin"), "2026-01-01")

    def test_events_are_grouped_by_local_day(self):
        groups = group_by_day(
            [
                {"id": "a", "at": "2026-01-01T22:30:00Z"},
                {"id": "b", "at": "2026-01-01T23:30:00Z"},
            ],
            "Europe/Berlin",
        )

        self.assertEqual(list(groups), ["2026-01-01", "2026-01-02"])
        self.assertEqual([event["id"] for event in groups["2026-01-02"]], ["b"])


if __name__ == "__main__":
    unittest.main()
