#!/usr/bin/env python3
"""Verify the Bitcoin Observatory published power-law trend and planning floor.

Stdlib only. Loads data/btc_daily_closes.csv, applies the published Santostasi
formula from genesis (2009-01-03), and prints log-log R^2, the number of daily
closes, and the share of days that closed strictly below the floor (0.42 x trend),
overall and since 2016-01-01.

The floor is a conservative planning worst case, never a guarantee.
"""

from __future__ import annotations

import csv
import math
from datetime import datetime, timezone
from pathlib import Path

GENESIS = datetime(2009, 1, 3, tzinfo=timezone.utc)
LOG_A = -16.493
BETA = 5.688
FLOOR_MULT = 0.42
SINCE_2016 = "2016-01-01"
CSV_PATH = Path(__file__).resolve().parent / "data" / "btc_daily_closes.csv"


def days_since_genesis(iso_date: str) -> float:
    day = datetime.strptime(iso_date, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    return (day - GENESIS).total_seconds() / 86400


def trend_price(days: float) -> float:
    return (10 ** LOG_A) * (days ** BETA)


def load_closes(path: Path) -> list[dict]:
    if not path.is_file():
        raise SystemExit(f"Missing dataset: {path}")
    rows = []
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            date = (row.get("date") or "").strip()
            price_s = (row.get("price") or "").strip()
            if not date or not price_s:
                continue
            rows.append({"date": date, "price": float(price_s)})
    if not rows:
        raise SystemExit(f"No daily closes found in {path}")
    return rows


def log_log_r2(rows: list[dict]) -> float:
    xs = []
    ys = []
    for row in rows:
        days = days_since_genesis(row["date"])
        xs.append(math.log10(days))
        ys.append(math.log10(row["price"]))
    n = len(ys)
    mean = sum(ys) / n
    ss_tot = sum((y - mean) ** 2 for y in ys)
    ss_res = sum((y - (LOG_A + BETA * x)) ** 2 for x, y in zip(xs, ys))
    return 1 - ss_res / ss_tot


def floor_counts(rows: list[dict]) -> tuple[int, int, int]:
    below = below_2016 = n_2016 = 0
    for row in rows:
        days = days_since_genesis(row["date"])
        floor = trend_price(days) * FLOOR_MULT
        under = row["price"] < floor
        if under:
            below += 1
        if row["date"] >= SINCE_2016:
            n_2016 += 1
            if under:
                below_2016 += 1
    return below, below_2016, n_2016


def main() -> None:
    rows = load_closes(CSV_PATH)
    r2 = log_log_r2(rows)
    below, below_2016, n_2016 = floor_counts(rows)
    n = len(rows)
    first = rows[0]["date"]
    last = rows[-1]["date"]

    print("Bitcoin Observatory power-law verification")
    print(f"Dataset: {CSV_PATH.name} ({first} to {last})")
    print("Formula: trend = 10^-16.493 * days^5.688  (days since 2009-01-03)")
    print(f"Floor:   {FLOOR_MULT} * trend  (planning worst case, not a guarantee)")
    print()
    print(f"Daily closes:              {n:,}")
    print(f"Log-log R^2:               {r2:.3f}")
    print(f"Days below floor:          {below:,}  ({below / n * 100:.1f}%)")
    if n_2016:
        print(
            f"Days below floor since {SINCE_2016[:4]}: "
            f"{below_2016:,} of {n_2016:,}  ({below_2016 / n_2016 * 100:.1f}%)"
        )


if __name__ == "__main__":
    main()
