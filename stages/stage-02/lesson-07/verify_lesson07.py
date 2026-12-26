#!/usr/bin/env python3
import json, subprocess
from decimal import Decimal
from pathlib import Path
from openpyxl import load_workbook

LAB = Path(__file__).resolve().parent
wb = load_workbook(LAB / "work" / "harbormart_reconciled_l07.xlsx", data_only=True)
ws = wb["Reconciliation_Bridge"]

calc_raw_rows = int(ws["B4"].value)
calc_raw_dollars = Decimal(f"{float(ws['C4'].value):.2f}")
calc_exact_dups = abs(int(ws["B5"].value))
calc_near_dups = abs(int(ws["B6"].value))
calc_q_missing = abs(int(ws["B7"].value))
calc_q_outlier = abs(int(ws["B8"].value))
calc_clean_rows = int(ws["B10"].value)
calc_clean_dollars = Decimal(f"{float(ws['C10'].value):.2f}")
calc_row_var = int(ws["B11"].value)
calc_dollar_var = Decimal(f"{float(ws['C11'].value):.2f}")
calc_upper_fence = Decimal(f"{float(ws['C18'].value):.2f}")
calc_bulk_kept = int(ws["B19"].value)
calc_bulk_dollars = Decimal(f"{float(ws['C19'].value):.2f}")

duck_sql = (LAB / "sql" / "l07_duckdb_reconciliation.sql").read_text()
duck_query = duck_sql.split("SELECT '=== 1.")[0].replace(".mode box", "") + '''
SELECT
  COUNT(*) AS raw_rows,
  ROUND(SUM(COALESCE(net_amount, 0)), 2) AS raw_dollars,
  SUM(CASE WHEN row_disposition = 'EXACT_DUP' THEN 1 ELSE 0 END) AS exact_dups,
  SUM(CASE WHEN row_disposition = 'NEAR_DUP_STALE' THEN 1 ELSE 0 END) AS near_dups,
  SUM(CASE WHEN row_disposition = 'QUARANTINE_MISSING_NET' THEN 1 ELSE 0 END) AS q_missing,
  SUM(CASE WHEN row_disposition = 'QUARANTINE_OUTLIER' THEN 1 ELSE 0 END) AS q_outlier,
  SUM(CASE WHEN row_disposition = 'CLEAN_KEEP' THEN 1 ELSE 0 END) AS clean_rows,
  ROUND(SUM(CASE WHEN row_disposition = 'CLEAN_KEEP' THEN net_amount ELSE 0 END), 2) AS clean_dollars,
  MAX(upper_fence) AS upper_fence,
  SUM(CASE WHEN outlier_status = 'VERIFIED_BULK_KEEP' THEN 1 ELSE 0 END) AS bulk_kept,
  ROUND(SUM(CASE WHEN outlier_status = 'VERIFIED_BULK_KEEP' THEN net_amount ELSE 0 END), 2) AS bulk_dollars
FROM audited;
'''
out = subprocess.check_output(["duckdb", "-no-agent", "-json", "-c", duck_query], cwd=str(LAB), text=True)
dk = json.loads(out)[0]

checks = [
    ("raw_rows", calc_raw_rows, int(dk["raw_rows"])),
    ("raw_dollars", calc_raw_dollars, Decimal(f"{float(dk['raw_dollars']):.2f}")),
    ("exact_dups", calc_exact_dups, int(dk["exact_dups"])),
    ("near_dups", calc_near_dups, int(dk["near_dups"])),
    ("quarantine_missing_net", calc_q_missing, int(dk["q_missing"])),
    ("quarantine_outlier", calc_q_outlier, int(dk["q_outlier"])),
    ("clean_rows", calc_clean_rows, int(dk["clean_rows"])),
    ("clean_dollars", calc_clean_dollars, Decimal(f"{float(dk['clean_dollars']):.2f}")),
    ("upper_fence", calc_upper_fence, Decimal(f"{float(dk['upper_fence']):.2f}")),
    ("verified_bulk_kept", calc_bulk_kept, int(dk["bulk_kept"])),
    ("verified_bulk_dollars", calc_bulk_dollars, Decimal(f"{float(dk['bulk_dollars']):.2f}")),
]

print("=== HarborMart Lesson 7 Reconciliation Check (Calc vs DuckDB 2.0.1 LTS) ===")
all_ok = (calc_row_var == 0 and calc_dollar_var == Decimal("0.00"))
for name, cv, dv in checks:
    ok = (cv == dv)
    all_ok = all_ok and ok
    print(f"  [{'PASS' if ok else 'FAIL'}] {name:24s} Calc={str(cv):>12s} | DuckDB={str(dv):>12s}")
print(f"  [{'PASS' if calc_row_var == 0 else 'FAIL'}] {'calc_row_variance':24s} {calc_row_var}")
print(f"  [{'PASS' if calc_dollar_var == Decimal('0.00') else 'FAIL'}] {'calc_dollar_variance':24s} $" + f"{calc_dollar_var:.2f}")
if not all_ok:
    raise SystemExit(1)
print("ALL RECONCILIATION CONTROLS PASSED — Calc and DuckDB match to the exact row and cent.")
