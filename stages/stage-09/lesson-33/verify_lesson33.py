#!/usr/bin/env python3
"""End-to-end verification suite for Data Analysis 2027 - Lesson 33 (Stage 9 opener)."""
import subprocess, sys
from pathlib import Path
from openpyxl import load_workbook

LAB = Path(__file__).resolve().parent


def run_step(label, cmd, expect_code=0):
    print(f"\n--- {label} ---")
    res = subprocess.run(cmd, cwd=str(LAB), text=True, capture_output=True)
    if res.stdout:
        print(res.stdout.strip())
    if res.returncode != expect_code:
        print(res.stderr.strip(), file=sys.stderr)
        raise SystemExit(f"FAILED {label}: expected exit {expect_code}, got {res.returncode}")
    return res.stdout


run_step("0. Reset lab to Q1 2027", ["bash", "scripts/reset_lab.sh"])
run_step("1. Naive formatted export breaks the load (pandas)", [sys.executable, "scripts/show_copypaste_breakage.py"])
run_step("2. Naive formatted export FAILS the contract (expected exit 1)",
         [sys.executable, "scripts/check_export_contract.py", "exports/naive_formatted_export.csv"], expect_code=1)
run_step("3. Clean PostgreSQL + DuckDB CSV and Parquet exports PASS the contract",
         [sys.executable, "scripts/check_export_contract.py"])
run_step("4. Build refreshable workbook", [sys.executable, "scripts/build_refreshable_workbook.py"])
out = run_step("5. Initial refresh check (180 orders, 59,750.85)",
               [sys.executable, "scripts/refresh_workbook.py", "exports/harbormart_orders_clean_pg.csv",
                "workbook/harbormart_refreshable.xlsx", "initial_q1_2027"])
assert "orders=180  net_revenue=59750.85" in out and "REFRESH CHECK: PASS" in out

run_step("6. Apply April 2027 batch and re-export from PostgreSQL + DuckDB", ["bash", "scripts/export_refresh.sh"])
run_step("7. Refreshed exports PASS the contract", [sys.executable, "scripts/check_export_contract.py"])
out = run_step("8. Refresh check after April batch (204 orders, 74,830.05)",
               [sys.executable, "scripts/refresh_workbook.py", "exports/harbormart_orders_clean_duckdb.csv",
                "workbook/harbormart_refreshable.xlsx", "april_2027_refresh"])
assert "orders=204  net_revenue=74830.05" in out and "REFRESH CHECK: PASS" in out

print("\n--- 9. Refresh log records both refreshes ---")
log = list(load_workbook(LAB / "workbook/harbormart_refreshable.xlsx")["refresh_log"].iter_rows(values_only=True))
for row in log:
    print(row)
assert [r[0] for r in log[1:]] == ["initial_q1_2027", "april_2027_refresh"] and all(r[7] == "PASS" for r in log[1:])

print("\n--- 10. Excel-only reviewed code is present and honestly labeled ---")
for f in ["excel/IMPORTCSV_reviewed_formula.txt", "excel/power_query_clean_csv_reviewed.m"]:
    txt = (LAB / f).read_text()
    assert "REVIEWED EXCEL-ONLY CODE" in txt and "NOT EXECUTED" in txt, f
    print(f"{f}: labeled reviewed Excel-only code, not executed")
assert "IMPORTCSV(" in (LAB / "excel/IMPORTCSV_reviewed_formula.txt").read_text()
assert "Table.TransformColumnTypes" in (LAB / "excel/power_query_clean_csv_reviewed.m").read_text()

run_step("11. Challenge solution", [sys.executable, "solution/challenge_solution.py"])
print("\nALL LESSON 33 CHECKS PASSED!")
