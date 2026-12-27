#!/usr/bin/env python3
"""Lesson 33: show WHY an ad-hoc, display-formatted export breaks a downstream spreadsheet load.

Compares the naive formatted export (thousands separators, DD/MM/YYYY dates) with the clean
typed export, using pandas as the loader a workbook refresh would use.
"""
from pathlib import Path
import pandas as pd

LAB = Path(__file__).resolve().parent.parent
naive = pd.read_csv(LAB / "exports" / "naive_formatted_export.csv")
clean = pd.read_csv(LAB / "exports" / "harbormart_orders_clean_pg.csv")

print("NAIVE formatted export: exports/naive_formatted_export.csv")
print("  net_revenue dtype :", naive["net_revenue"].dtype, "-> numbers arrived as TEXT")
print("  first net_revenue :", repr(naive["net_revenue"].iloc[0]))
print("  first order_date  :", repr(naive["order_date"].iloc[0]), "-> DD/MM or MM/DD? ambiguous")
try:
    total = naive["net_revenue"].sum()
    print("  naive sum()       :", repr(total)[:60], "-> text was glued, not added")
except TypeError as exc:
    print("  naive sum()       : TypeError:", exc)
numeric = pd.to_numeric(naive["net_revenue"], errors="coerce")
print("  to_numeric coerce :", int(numeric.isna().sum()), "values became NaN (the ones with thousands separators)")
print("  silent wrong sum  :", round(float(numeric.sum()), 2), "(too low, and no error was raised)")

print()
print("CLEAN typed export: exports/harbormart_orders_clean_pg.csv")
print("  net_revenue dtype :", clean["net_revenue"].dtype)
print("  first order_date  :", repr(clean["order_date"].iloc[0]), "-> ISO 8601, unambiguous")
print("  correct sum       :", round(float(clean["net_revenue"].sum()), 2))
