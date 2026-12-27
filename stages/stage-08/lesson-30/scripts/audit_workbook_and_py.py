#!/usr/bin/env python3
"""Compare LibreOffice-recalculated AI-broken workbook vs Audited workbook vs Pandas =PY() reference."""
import sys
from pathlib import Path
import openpyxl

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "py_snippets"))
from harbormart_excel_py_audit import run_audited_py_logic

def read_summary(xlsx_path: Path) -> dict:
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    ws = wb["Audit_Summary"]
    out = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0] is not None:
            out[str(row[0])] = row[1]
    return out

bad = read_summary(LAB / "formulas/ai_broken_workbook.xlsx")
good = read_summary(LAB / "formulas/audited_fixed_workbook.xlsx")
ref = run_audited_py_logic(LAB / "data")

print("=== LESSON 30 LIVE SPREADSHEET AUDIT (LibreOffice Calc vs Pandas =PY()) ===")
print(f"{'Metric':<26} {'AI Broken':>14} {'Audited Calc':>14} {'Pandas =PY()':>14} {'AI Error':>14}")
print("-" * 86)

for reg in ["East", "North", "South", "West"]:
    b = round(float(bad[reg]), 2)
    g = round(float(good[reg]), 2)
    r = round(float(ref["by_region"][reg]), 2)
    assert abs(g - r) < 0.005, f"Mismatch on {reg}: Calc={g} vs Ref={r}"
    print(f"{'Region: ' + reg:<26} {b:>14.2f} {g:>14.2f} {r:>14.2f} {b - r:>+14.2f}")

b_tot = round(float(bad["Total_By_Region"]), 2)
g_tot = round(float(good["Total_By_Region"]), 2)
r_tot = round(float(ref["total_revenue"]), 2)
assert abs(g_tot - r_tot) < 0.005
print("-" * 86)
print(f"{'Total Revenue':<26} {b_tot:>14.2f} {g_tot:>14.2f} {r_tot:>14.2f} {b_tot - r_tot:>+14.2f}")

b_jan = round(float(bad["Jan_2027_Revenue"]), 2)
g_jan = round(float(good["Jan_2027_Revenue"]), 2)
r_jan = round(float(ref["jan_2027_revenue"]), 2)
assert abs(g_jan - r_jan) < 0.005
print(f"{'Jan 2027 Revenue':<26} {b_jan:>14.2f} {g_jan:>14.2f} {r_jan:>14.2f} {b_jan - r_jan:>+14.2f}")

print(f"\nRetired SKU lookup (AI Broken): {bad['Sample_Retired_SKU_Cost']}  |  Audited Missing_SKU_Count: {int(good['Missing_SKU_Count'])} (Ref: {ref['missing_sku_count']})")
print(f"Blank_Qty_Count: {int(good['Blank_Qty_Count'])} (Ref: {ref['blank_qty_count']})  |  Reconciliation_Variance: ${float(good['Reconciliation_Variance']):.2f}")

assert int(good["Missing_SKU_Count"]) == ref["missing_sku_count"] == 3
assert int(good["Blank_Qty_Count"]) == ref["blank_qty_count"] == 2
assert abs(float(good["Reconciliation_Variance"])) < 0.005
assert b_tot < r_tot, "Expected AI broken workbook to silently under-report total revenue!"
assert b_jan < r_jan, "Expected AI broken workbook to silently drop Jan 31 timestamps!"
print("\nAUDIT PASSED: Audited Calc workbook matches Pandas =PY() reference to $0.00 variance!")
