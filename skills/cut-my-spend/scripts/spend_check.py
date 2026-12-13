#!/usr/bin/env python3
"""Reject any monthly plan that costs more than today.

Usage: python3 spend_check.py my-spend.csv
Exit codes: 0 pass, 1 plan rejected, 2 sheet cannot be read.
Needs only the Python standard library. Reads the file and sends nothing anywhere.
"""
import csv
import sys
from datetime import date
from decimal import Decimal, InvalidOperation

NEEDED = ["item", "now_per_month", "planned_per_month", "free_route_tried", "stop_rule", "stop_date"]


def amount(text):
    """Return a Decimal, or None if the text is not a plain, non-negative number."""
    try:
        value = Decimal((text or "").strip())
    except InvalidOperation:
        return None
    return value if value.is_finite() and value >= 0 else None


def check(rows, today=None):
    """Return (problems, total_now, total_planned)."""
    today = today or date.today()
    problems, now_total, plan_total = [], Decimal(0), Decimal(0)
    if not rows:
        problems.append("The sheet has no costs in it.")
    for number, row in enumerate(rows, start=2):
        name = (row.get("item") or "").strip() or f"row {number}"
        if None in row:
            problems.append(f"{name}: too many columns. Put quotes around text that contains a comma.")
            continue
        now, plan = amount(row["now_per_month"]), amount(row["planned_per_month"])
        if now is None or plan is None:
            problems.append(f"{name}: both amounts must be plain numbers, such as 25 or 25.50.")
            continue
        now_total += now
        plan_total += plan
        if plan > now:
            if not (row["free_route_tried"] or "").strip():
                problems.append(f"{name}: costs more than now, but no free route was tried first.")
            if not (row["stop_rule"] or "").strip():
                problems.append(f"{name}: costs more than now, but has no stop rule.")
            try:
                if date.fromisoformat((row["stop_date"] or "").strip()) < today:
                    problems.append(f"{name}: the stop date has passed.")
            except ValueError:
                problems.append(f"{name}: needs a stop date written as YYYY-MM-DD.")
    if plan_total > now_total:
        problems.append(f"The plan costs {plan_total - now_total} a month more than today. Cut something else or drop it.")
    return problems, now_total, plan_total


def main(argv):
    if len(argv) != 2:
        print("Usage: python3 spend_check.py my-spend.csv")
        return 2
    try:
        with open(argv[1], newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            missing = [c for c in NEEDED if c not in (reader.fieldnames or [])]
            if missing:
                print("Missing columns:", ", ".join(missing))
                return 2
            rows = [r for r in reader if any(isinstance(v, str) and v.strip() for v in r.values())]
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        print("Cannot read the sheet:", error)
        return 2
    problems, now, plan = check(rows)
    print(f"Spend now:     {now} a month")
    print(f"Spend planned: {plan} a month")
    if problems:
        print("\nREJECTED")
        for problem in problems:
            print(" -", problem)
        return 1
    print(f"Saving:        {now - plan} a month, {(now - plan) * 12} a year")
    print("\nPASS: this plan does not cost more than today.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
