"""Command-line entry point: tally add, tally report, tally budget."""

from __future__ import annotations

import argparse
import datetime as dt
import sys

from tally import budget, report, store


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tally")
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("add", help="record an expense")
    add.add_argument("amount", type=float)
    add.add_argument("category")
    add.add_argument("--date", default=dt.date.today().isoformat())
    rep = sub.add_parser("report", help="show totals")
    rep.add_argument("--by", choices=["category", "month"], default="category")
    bud = sub.add_parser("budget", help="list categories over their budget this month")
    bud.add_argument("limits", nargs="+", metavar="CATEGORY=AMOUNT")
    args = parser.parse_args(argv)

    expenses = store.load()
    if args.command == "add":
        expenses.append({"amount": args.amount, "category": args.category, "date": args.date})
        store.save(expenses)
        print(f"added {args.amount:.2f} to {args.category}")
        return 0
    if args.command == "budget":
        limits = {c: float(a) for c, a in (x.split("=", 1) for x in args.limits)}
        over = budget.over_budget(expenses, limits, dt.date.today().isoformat()[:7])
        for category, amount in over.items():
            print(f"over budget: {category} by {amount:.2f}")
        if not over:
            print("every category is within budget")
        return 0
    totals = report.by_category(expenses) if args.by == "category" else report.by_month(expenses)
    for key, total in totals.items():
        print(f"{key:<12} {total:>10.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
