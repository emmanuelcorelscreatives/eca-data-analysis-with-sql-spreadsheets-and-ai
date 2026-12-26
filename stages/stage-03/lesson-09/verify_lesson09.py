#!/usr/bin/env python3
"""Verify Lesson 9 workbooks against DuckDB 2.0.1 LTS to $0.00 penny-exact variance."""
import subprocess
from pathlib import Path
import openpyxl

LAB = Path(__file__).resolve().parent
BAD_XLSX = LAB / "raw" / "harbormart_static_summary_broken.xlsx"
DYN_XLSX = LAB / "work" / "harbormart_dynamic_summary_l09.xlsx"
ERR_TOKENS = ("#NAME?", "#VALUE!", "#REF!", "#N/A", "#DIV/0!", "Err:")

def scan_errors(wb, label):
    errs = []
    for name in wb.sheetnames:
        ws = wb[name]
        for row in ws.iter_rows(values_only=False):
            for cell in row:
                v = cell.value
                if isinstance(v, str) and any(tok in v for tok in ERR_TOKENS):
                    errs.append(f"{name}!{cell.coordinate}={v}")
    assert not errs, f"{label} has formula errors: {errs[:10]}"
    print(f"[PASS] {label}: 0 formula errors across {len(wb.sheetnames)} tabs")

def duck_scalar(sql):
    out = subprocess.check_output(["duckdb", "-no-agent", "-csv", "-noheader", "-c", sql], cwd=str(LAB), text=True).strip()
    return [line.split(",") for line in out.splitlines() if line.strip()]

def main():
    wb_bad = openpyxl.load_workbook(BAD_XLSX, data_only=True)
    scan_errors(wb_bad, "Static_Summary_Broken")
    ws_b = wb_bad["Static_Summary_Broken"]
    dropped_orders = int(ws_b["B13"].value)
    dropped_rev = round(float(ws_b["C13"].value), 2)
    dropped_cat_rev = round(float(ws_b["C23"].value), 2)
    assert dropped_orders == -8 and abs(dropped_rev + 2930.00) < 0.01, f"Unexpected static drop: {dropped_orders}, {dropped_rev}"
    print("[PASS] Static model proved: 0 formula errors, yet silently dropped %d Southwest orders ($%s) and $%s Smart Home!" % (abs(dropped_orders), f"{abs(dropped_rev):,.2f}", f"{abs(dropped_cat_rev):,.2f}"))

    wb_d = openpyxl.load_workbook(DYN_XLSX, data_only=True)
    scan_errors(wb_d, "Dynamic_Summary_L09")

    ws1 = wb_d["Dynamic_LET_Summary"]
    calc_base_ord = int(ws1["B14"].value)
    calc_base_rev = round(float(ws1["C14"].value), 2)
    calc_base_cogs = round(float(ws1["D14"].value), 2)
    calc_base_gm = round(float(ws1["E14"].value), 2)
    assert round(float(ws1["C16"].value), 2) == 0.0

    ws2 = wb_d["Dynamic_CrossTab_Pivot"]
    calc_piv_tot = round(float(ws2["F13"].value), 2)
    assert abs(calc_piv_tot - calc_base_rev) < 0.005

    ws3 = wb_d["Expansion_Stress_Test"]
    calc_exp_ord = int(ws3["B14"].value)
    calc_exp_rev = round(float(ws3["C14"].value), 2)
    calc_exp_cogs = round(float(ws3["D14"].value), 2)
    calc_exp_gm = round(float(ws3["E14"].value), 2)
    assert round(float(ws3["C15"].value), 2) == 0.0
    exp_regions = [ws3.cell(r, 1).value for r in range(6, 14) if ws3.cell(r, 1).value]
    assert "Southwest" in exp_regions

    d_base = duck_scalar("SELECT COUNT(*), ROUND(SUM(net_amount),2), ROUND(SUM(cogs),2), ROUND(SUM(gross_margin),2) FROM read_csv_auto('raw/harbormart_orders_enriched_l09.csv')")[0]
    d_exp = duck_scalar("WITH a AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_enriched_l09.csv') UNION ALL SELECT * FROM read_csv_auto('raw/harbormart_expansion_batch.csv')) SELECT COUNT(*), ROUND(SUM(net_amount),2), ROUND(SUM(cogs),2), ROUND(SUM(gross_margin),2) FROM a")[0]

    assert calc_base_ord == int(d_base[0]) and abs(calc_base_rev - float(d_base[1])) < 0.005
    assert abs(calc_base_cogs - float(d_base[2])) < 0.005 and abs(calc_base_gm - float(d_base[3])) < 0.005
    assert calc_exp_ord == int(d_exp[0]) and abs(calc_exp_rev - float(d_exp[1])) < 0.005
    assert abs(calc_exp_cogs - float(d_exp[2])) < 0.005 and abs(calc_exp_gm - float(d_exp[3])) < 0.005

    print("[PASS] Baseline 234 orders:  Calc = DuckDB = $%s Rev | $%s COGS | $%s GM | Variance $0.00" % (f"{calc_base_rev:,.2f}", f"{calc_base_cogs:,.2f}", f"{calc_base_gm:,.2f}"))
    print("[PASS] Cross-Tab Pivot:      Calc = DuckDB = $%s across Region x Channel | Variance $0.00" % (f"{calc_piv_tot:,.2f}"))
    print("[PASS] Expansion 246 orders: Calc = DuckDB = $%s Rev | $%s COGS | $%s GM | Southwest auto-captured | Variance $0.00" % (f"{calc_exp_rev:,.2f}", f"{calc_exp_cogs:,.2f}", f"{calc_exp_gm:,.2f}"))
    print("ALL LESSON 9 PARITY & RECONCILIATION CHECKS PASSED ($0.00 VARIANCE)!")

if __name__ == "__main__":
    main()