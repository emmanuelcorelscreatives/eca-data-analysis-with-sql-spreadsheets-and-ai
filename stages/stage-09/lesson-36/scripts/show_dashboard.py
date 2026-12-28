#!/usr/bin/env python3
"""Print dashboard KPIs, filter formulas, evidence links, brief and review checklist."""
import sys
from pathlib import Path
from openpyxl import load_workbook

LAB = Path(__file__).resolve().parents[1]
mode = sys.argv[1] if len(sys.argv) > 1 else "values"
path = LAB / "workbook" / "recalculated" / "harbormart_interactive_dashboard.xlsx"
formula_path = LAB / "workbook" / "harbormart_interactive_dashboard.xlsx"

if mode == "formulas":
    wb = load_workbook(formula_path, data_only=False)
    d = wb["dashboard"]
    print("Dashboard formulas")
    for addr in ["B3", "D3", "B5", "D5", "B7", "D7", "B8", "B10", "B11"]:
        print(f"{addr}  {d[addr].value}")
    print("Filter dropdowns")
    f = wb["filters"]
    print(f"B4  {f['B4'].value}")
    print(f"B5  {f['B5'].value}")
    print("Region list:", ", ".join(wb["lists"].cell(i, 1).value for i in range(2, 7)))
    print("Channel list:", ", ".join(wb["lists"].cell(i, 2).value for i in range(2, 6)))
elif mode == "evidence":
    wb = load_workbook(path, data_only=True)
    ev = wb["evidence"]
    print("Evidence links")
    for row in ev.iter_rows(min_row=1, max_row=6, max_col=6, values_only=True):
        print(" | ".join("" if c is None else str(c) for c in row))
elif mode == "brief":
    wb = load_workbook(path, data_only=True)
    b = wb["brief"]
    print(b["A1"].value)
    for row in b.iter_rows(min_row=3, max_row=11, max_col=2, values_only=True):
        if row[0]:
            print(f"{row[0]}: {row[1]}")
elif mode == "checklist":
    wb = load_workbook(path, data_only=True)
    r = wb["review_checklist"]
    print("Review checklist")
    for row in r.iter_rows(min_row=1, max_row=11, max_col=3, values_only=True):
        print(" | ".join("" if c is None else str(c) for c in row))
else:
    wb = load_workbook(path, data_only=True)
    d = wb["dashboard"]
    print("HarborMart interactive retail dashboard")
    print(f"Selected region: {d['B3'].value}    Selected channel: {d['D3'].value}")
    print(f"Control rows: {d['B5'].value}    Control net revenue: {float(d['D5'].value):,.2f}")
    print(f"Filtered orders: {d['B7'].value}    Filtered net revenue: {float(d['D7'].value):,.2f}")
    print(f"Filtered average order: {float(d['B8'].value):,.2f}")
    print(f"Control tie: {d['B10'].value}")
    print(f"Exception rows: {d['B11'].value}")
    print("Monthly net revenue")
    for row in wb["monthly"].iter_rows(min_row=2, max_row=6, max_col=3, values_only=True):
        print(f"  {row[0]}  orders {row[1]}  net revenue {float(row[2]):,.2f}")
    print("Region totals")
    for row in wb["region_totals"].iter_rows(min_row=2, max_row=5, max_col=3, values_only=True):
        print(f"  {row[0]}  orders {row[1]}  net revenue {float(row[2]):,.2f}")
