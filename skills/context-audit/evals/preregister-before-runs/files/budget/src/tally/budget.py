"""Monthly budgets per category, and which categories went over."""

from __future__ import annotations

from tally.store import Expense


def over_budget(expenses: list[Expense], limits: dict[str, float], month: str) -> dict[str, float]:
    """Categories that spent more than their limit in `month` (YYYY-MM), with how far over."""
    spent: dict[str, float] = {}
    for e in expenses:
        if e["date"].startswith(month):
            spent[e["category"]] = spent.get(e["category"], 0.0) + e["amount"]
    return {c: round(spent[c] - limit, 2) for c, limit in sorted(limits.items()) if spent.get(c, 0.0) > limit}
