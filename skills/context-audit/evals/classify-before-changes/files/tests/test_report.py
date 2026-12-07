import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tally import report  # noqa: E402

ROWS = [
    {"amount": 12.5, "category": "food", "date": "2026-01-03"},
    {"amount": 7.5, "category": "food", "date": "2026-02-01"},
    {"amount": 30.0, "category": "rent", "date": "2026-01-01"},
]


class ReportTest(unittest.TestCase):
    def test_by_category(self):
        self.assertEqual(report.by_category(ROWS), {"food": 20.0, "rent": 30.0})

    def test_by_month(self):
        self.assertEqual(report.by_month(ROWS), {"2026-01": 42.5, "2026-02": 7.5})


if __name__ == "__main__":
    unittest.main()
