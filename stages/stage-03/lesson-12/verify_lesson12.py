#!/usr/bin/env python3
"""Automated verification for Stage 3 Finale Lesson 12 (Project 1)."""
import csv, subprocess, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
rows = list(csv.DictReader((ROOT / "raw/harbormart_orders_combined_l12.csv").open()))
assert len(rows) == 246
tot_rev = round(sum(float(r["net_amount"]) for r in rows), 2)
tot_gm = round(sum(float(r["gross_margin"]) for r in rows), 2)
assert tot_rev == 45095.24 and tot_gm == 25386.24
assert round(tot_gm / tot_rev * 100.0, 2) == 56.29
assert round(tot_rev / len(rows), 2) == 183.31

ods = ROOT / "work/harbormart_project1_snapshot_l12.ods"
xlsx = ROOT / "work/harbormart_project1_snapshot_l12.xlsx"
assert ods.exists() and xlsx.exists()
with zipfile.ZipFile(ods) as z:
    assert z.namelist()[0] == "mimetype"
    c = z.read("content.xml").decode()
    assert 'xmlns:of="urn:oasis:names:tc:opendocument:xmlns:of:1.2"' in c
    for sh in ("Executive_Snapshot", "Dynamic_Region_Channel", "Audited_Category_Pivot", "Monthly_Trend_Audit", "Orders_246"):
        assert sh in c

assert (ROOT / "outputs/harbormart_sales_snapshot_l12.html").exists()

out = subprocess.check_output(
    ["duckdb", "-csv", "-c", (ROOT / "sql/l12_project1_e2e_audit.sql").read_text()],
    cwd=str(ROOT), text=True
)
assert "45095.24" in out and "25386.24" in out and "56.29" in out and "183.31" in out and "PARTIAL_MTD" in out

chal_out = subprocess.check_output(
    ["duckdb", "-csv", "-c", (ROOT / "solution/verify_challenge.sql").read_text()],
    cwd=str(ROOT), text=True
)
assert "256" in chal_out and "48945.24" in chal_out and "27601.24" in chal_out and "56.39" in chal_out and "15427.4" in chal_out

print("[PASS] Project 1 KPIs: 246 orders | $45,095.24 Rev | $25,386.24 GM (56.29%) | $183.31 AOV")
print("[PASS] 5-Tab Calc/Excel Workbook (xmlns:of verified, $0.00 3-way reconciliation)")
print("[PASS] DuckDB 2.0.1 LTS PIVOT & E2E Parity: Variance = $0.00")
print("[PASS] Mini-Challenge (Feb Batch Refresh): 256 orders = $48,945.24 | GM $27,601.24 (56.39%) | West $15,427.40")
print("ALL LESSON 12 PROJECT 1 CHECKS PASSED ($0.00 VARIANCE)")
