import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tally import budget  # noqa: E402

ROWS = [
    {"amount": 150.0, "category": "food", "date": "2026-03-02"},
    {"amount": 80.0, "category": "food", "date": "2026-03-20"},
    {"amount": 900.0, "category": "rent", "date": "2026-03-01"},
    {"amount": 500.0, "category": "food", "date": "2026-02-10"},
]


class BudgetTest(unittest.TestCase):
    def test_reports_how_far_over(self):
        self.assertEqual(budget.over_budget(ROWS, {"food": 200.0, "rent": 1000.0}, "2026-03"), {"food": 30.0})

    def test_other_months_are_ignored(self):
        self.assertEqual(budget.over_budget(ROWS, {"food": 300.0}, "2026-03"), {})

    def test_exactly_at_the_limit_is_not_over(self):
        self.assertEqual(budget.over_budget(ROWS, {"rent": 900.0}, "2026-03"), {})

    def test_category_without_spending(self):
        self.assertEqual(budget.over_budget(ROWS, {"travel": 50.0}, "2026-03"), {})


if __name__ == "__main__":
    unittest.main()
