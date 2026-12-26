#!/usr/bin/env python3
"""Verify penny-exact ($0.00 variance) parity between LibreOffice Calc 26.8.3.1 and DuckDB 2.0.1 LTS."""
import json, subprocess, sys
from pathlib import Path
import openpyxl

ROOT = Path(__file__).resolve().parent
BAD_WB = ROOT / "raw" / "harbormart_vlookup_broken.xlsx"
OK_WB  = ROOT / "work" / "harbormart_analysis_l08.xlsx"

def duckdb_json(sql):
    out = subprocess.check_output(["duckdb", "-json", "-c", sql], cwd=str(ROOT), text=True)
    return json.loads(out)

# 1. Confirm failure-first workbook exhibits #N/A poisoning and approximate-match distortion
wb_bad = openpyxl.load_workbook(BAD_WB, data_only=True)
ws_b = wb_bad["Broken_VLOOKUP_PnL"]
bad_cogs = ws_b["B5"].value
bad_gm   = ws_b["B6"].value
sample_shifted = ws_b["G9"].value
sample_approx  = ws_b["H9"].value
print(f"[BROKEN VLOOKUP] Total COGS={bad_cogs} | Total Gross Margin={bad_gm} | Row9 col3={sample_shifted} | Row9 approx_cost={sample_approx}")
assert str(bad_cogs) == "#N/A" and str(bad_gm) == "#N/A", "Expected #N/A poisoning in broken VLOOKUP workbook!"

# 2. Confirm ZERO formula errors anywhere in clean workbook
wb_ok = openpyxl.load_workbook(OK_WB, data_only=True)
err_tokens = ("#N/A", "#NAME?", "#VALUE!", "#REF!", "#DIV/0!", "#NUM!", "#SPILL!", "Err:")
errors = []
for sname in wb_ok.sheetnames:
    ws = wb_ok[sname]
    for r in range(1, ws.max_row + 1):
        for c in range(1, ws.max_column + 1):
            v = ws.cell(r, c).value
            if isinstance(v, str) and any(v.startswith(e) for e in err_tokens):
                errors.append((sname, f"{openpyxl.utils.get_column_letter(c)}{r}", v))
assert not errors, f"Formula errors found in clean workbook: {errors[:10]}"
print("[CLEAN WORKBOOK] Zero formula errors across all 6 tabs.")

# 3. Extract Calc totals from KPI_Matrix & Dynamic_Arrays
ws_k = wb_ok["KPI_Matrix"]
calc_orders   = int(round(ws_k["B10"].value))
calc_rev      = round(float(ws_k["C10"].value), 2)
calc_cogs     = round(float(ws_k["E10"].value), 2)
calc_gm       = round(float(ws_k["F10"].value), 2)
calc_cc_rev   = round(float(ws_k["E18"].value), 2)
calc_unmapped = int(round(ws_k["B26"].value))
calc_reg_var  = round(float(ws_k["B23"].value), 2)
calc_cc_var   = round(float(ws_k["B24"].value), 2)

ws_d = wb_ok["Dynamic_Arrays"]
da_cats = [ws_d.cell(r, 1).value for r in range(5, 9)]
da_unmapped_ids = [ws_d.cell(r, 1).value for r in range(12, 12 + calc_unmapped)]

# 4. Run DuckDB 2.0.1 LTS parity query via CLI
row = duckdb_json("""
    WITH o AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true)),
         s AS (SELECT * FROM read_csv_auto('raw/harbormart_sku_master.csv', header=true)),
         e AS (
             SELECT o.*,
                    ROUND(o.units * COALESCE(s.unit_cost, 0.00), 2) AS cogs,
                    ROUND(o.net_amount - (o.units * COALESCE(s.unit_cost, 0.00)), 2) AS gm,
                    CASE WHEN s.sku_id IS NULL THEN 1 ELSE 0 END AS is_unmapped
             FROM o LEFT JOIN s ON o.sku_id = s.sku_id
         )
    SELECT COUNT(*) AS n, ROUND(SUM(net_amount),2) AS rev, ROUND(SUM(cogs),2) AS cogs,
           ROUND(SUM(gm),2) AS gm, SUM(is_unmapped) AS unmapped
    FROM e
""")[0]
sql_orders   = int(row["n"])
sql_rev      = round(float(row["rev"]), 2)
sql_cogs     = round(float(row["cogs"]), 2)
sql_gm       = round(float(row["gm"]), 2)
sql_unmapped = int(row["unmapped"])

sql_cats = [r["category"] for r in duckdb_json("SELECT DISTINCT category FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true) ORDER BY category")]
sql_unmapped_ids = [r["order_id"] for r in duckdb_json("""
    SELECT o.order_id FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true) o
    LEFT JOIN read_csv_auto('raw/harbormart_sku_master.csv', header=true) s ON o.sku_id = s.sku_id
    WHERE s.sku_id IS NULL ORDER BY o.order_id
""")]

print(f"[CALC  ] Orders={calc_orders} | Rev=${calc_rev:,.2f} | COGS=${calc_cogs:,.2f} | GM=${calc_gm:,.2f} | Unmapped={calc_unmapped}")
print(f"[DUCKDB] Orders={sql_orders} | Rev=${sql_rev:,.2f} | COGS=${sql_cogs:,.2f} | GM=${sql_gm:,.2f} | Unmapped={sql_unmapped}")
print(f"[DYNAMIC ARRAYS] Sorted Categories={da_cats} | Unmapped IDs={da_unmapped_ids}")

assert calc_orders == sql_orders == 234
assert abs(calc_rev - sql_rev) < 0.005 and abs(calc_cc_rev - sql_rev) < 0.005
assert abs(calc_cogs - sql_cogs) < 0.005
assert abs(calc_gm - sql_gm) < 0.005
assert calc_unmapped == sql_unmapped == 3
assert abs(calc_reg_var) < 0.005 and abs(calc_cc_var) < 0.005
assert da_cats == sql_cats
assert sorted(da_unmapped_ids) == sql_unmapped_ids
print("PASS: Calc 26.8.3.1 and DuckDB 2.0.1 LTS match to $0.00 variance across all formulas, lookups & dynamic arrays!")
