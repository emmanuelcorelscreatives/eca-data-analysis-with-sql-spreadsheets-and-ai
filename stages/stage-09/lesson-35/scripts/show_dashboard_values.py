#!/usr/bin/env python3
"""Print calculated dashboard KPI values after LibreOffice recalculation."""
from openpyxl import load_workbook
wb = load_workbook("workbook/recalculated/harbormart_executive_dashboard.xlsx", data_only=True)
d = wb["dashboard"]
print(d["A1"].value)
for row in (3, 4, 5, 6):
    parts = []
    for col in ("A", "C", "E", "G", "I", "K"):
        v = d[f"{col}{row}"].value
        if isinstance(v, float):
            v = f"{v:,.2f}"
        parts.append(str(v))
    print(" | ".join(parts))
print("Charts:", len(d._charts))
