#!/usr/bin/env python3
"""Lesson 34: show the two ways a naive month-2 load fails.

1. pandas looks up columns by header name. The file renamed net_revenue to net_sales,
   so asking for net_revenue raises KeyError. Nothing is loaded.
2. PostgreSQL \\copy maps columns by position and skips the header, so the rename is
   invisible to it, but the currency text "$1,328.42" cannot be stored in NUMERIC(12,2).
   The load stops with: invalid input syntax for type numeric.
"""
import subprocess
from pathlib import Path
import pandas as pd

LAB = Path(__file__).resolve().parent.parent
raw = LAB / "data/harbormart_may_2027_month2_refresh.csv"

df = pd.read_csv(raw, dtype=str)
print("Raw month-2 headers:", list(df.columns))
print("Raw month-2 rows:", len(df))
try:
    df["net_revenue"]
    print("pandas found net_revenue")
except KeyError as exc:
    print("pandas KeyError: column", exc, "is missing because the header was renamed to net_sales")

print()
print("Sample money values as they arrived:", df["net_sales"].dropna().head(3).tolist())

proc = subprocess.run(
    ["psql", "-d", "harbormart_l34", "-f", "sql/03_naive_load_month2_postgres.sql"],
    cwd=LAB, text=True, capture_output=True,
)
print("PostgreSQL naive load exit code:", proc.returncode)
for line in (proc.stderr + proc.stdout).splitlines():
    if "ERROR" in line or "CONTEXT" in line:
        print(line)
