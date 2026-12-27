#!/usr/bin/env python3
"""Print the dashboard KPI formulas so the lesson can read them line by line."""
from openpyxl import load_workbook
wb = load_workbook("workbook/harbormart_executive_dashboard.xlsx")
d = wb["dashboard"]
print("Dashboard KPI formulas")
for row in (3, 4, 5, 6):
    for col in ("A", "C", "E", "G", "I", "K"):
        cell = d[f"{col}{row}"]
        if cell.value is not None:
            print(f"{cell.coordinate:4} {cell.value}")
print("Charts:", len(d._charts))
for ch in d._charts:
    print(" -", type(ch).__name__, ch.title.tx.rich.p[0].r[0].t if ch.title and ch.title.tx and ch.title.tx.rich else "")
