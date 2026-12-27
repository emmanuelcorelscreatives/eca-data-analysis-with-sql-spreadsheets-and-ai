#!/usr/bin/env python3
"""Print the evidence sheet: each claim, source rows, source query, and TIED check."""
from openpyxl import load_workbook
wb = load_workbook("workbook/recalculated/harbormart_executive_dashboard.xlsx", data_only=True)
ev = wb["evidence"]
print(f"{'claim':8} {'value':>12} {'rows':>6}  {'check':6}  source_query")
for r in range(2, 8):
    cid = ev.cell(r, 1).value
    val = ev.cell(r, 3).value
    rows = ev.cell(r, 4).value
    query = ev.cell(r, 5).value
    check = ev.cell(r, 6).value
    if isinstance(val, float):
        val = f"{val:,.2f}"
    print(f"{str(cid):8} {str(val):>12} {str(rows):>6}  {str(check):6}  {query}")
