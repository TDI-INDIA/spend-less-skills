#!/usr/bin/env python3
"""Estimate a monthly pay-per-use bill and compare it with a cap.

Exit codes: 0 within the cap, 1 over the cap, 2 wrong input.
Needs only the Python standard library. Sends nothing anywhere.
You supply the prices. None are built in, because prices change.
"""
import argparse
import sys


def estimate(runs, units_in=0, price_in=0, units_out=0, price_out=0, per=1_000_000, flat=0, keep=1):
    """runs = usable results needed in a month. keep = share of runs good enough to use."""
    per_run = flat + (units_in * price_in + units_out * price_out) / per
    per_usable = per_run / keep
    return per_run, per_usable, per_usable * runs


def number(text):
    value = float(text)
    if not 0 <= value < float("inf"):
        raise argparse.ArgumentTypeError("must be zero or more")
    return value


def main(argv=None):
    p = argparse.ArgumentParser(description="Estimate a monthly pay-per-use bill.")
    p.add_argument("--runs", type=number, required=True, help="usable results needed per month")
    p.add_argument("--units-in", type=number, default=0)
    p.add_argument("--price-in", type=number, default=0)
    p.add_argument("--units-out", type=number, default=0)
    p.add_argument("--price-out", type=number, default=0)
    p.add_argument("--per", type=number, default=1_000_000, help="units the price covers")
    p.add_argument("--flat", type=number, default=0, help="flat price per run")
    p.add_argument("--keep", type=number, default=1, help="share of runs you keep, above 0 and up to 1")
    p.add_argument("--cap", type=number, required=True, help="most you will pay per month")
    a = p.parse_args(argv)
    if not 0 < a.keep <= 1:
        p.error("--keep must be above 0 and no more than 1")
    if a.per == 0:
        p.error("--per must be above 0")
    per_run, per_usable, month = estimate(
        a.runs, a.units_in, a.price_in, a.units_out, a.price_out, a.per, a.flat, a.keep)
    if month == 0 and a.runs > 0:
        p.error("the cost comes to zero. Add a price and the units used, or --flat")
    print(f"Cost per run:           {per_run:.4f}")
    print(f"Cost per usable result: {per_usable:.4f}")
    print(f"Normal month:           {month:.2f}")
    print(f"Month 3 times as busy:  {month * 3:.2f}")
    print(f"Your cap:               {a.cap:.2f}")
    if month > a.cap:
        print("\nOVER THE CAP: use it less, pick a cheaper route, or do it by hand.")
        return 1
    print("\nWithin the cap." + (" A busy month would break it, so set a hard limit." if month * 3 > a.cap else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
