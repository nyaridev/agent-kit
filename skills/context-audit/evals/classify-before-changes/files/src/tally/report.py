"""Totals by category and month."""

from __future__ import annotations

from collections import defaultdict

from tally.store import Expense


def by_category(expenses: list[Expense]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for e in expenses:
        totals[e["category"]] += e["amount"]
    return dict(sorted(totals.items()))


def by_month(expenses: list[Expense]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for e in expenses:
        totals[e["date"][:7]] += e["amount"]
    return dict(sorted(totals.items()))
