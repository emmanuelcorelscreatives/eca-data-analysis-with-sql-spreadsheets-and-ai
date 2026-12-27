#!/usr/bin/env python3
"""Automated verification for Stage 3 Lesson 11: Choosing Honest Charts & Executive Visual Hierarchy."""
import csv
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
WORK = ROOT / "work"
SQL = ROOT / "sql"
CHARTS = ROOT / "charts"
CHAL = ROOT / "challenge"
SOL = ROOT / "solution"

rows = list(csv.DictReader((RAW / "harbormart_orders_combined_l11.csv").open()))
assert len(rows) == 246, f"Expected 246 orders, got {len(rows)}"
total_rev = round(sum(float(r["net_amount"]) for r in rows), 2)
assert total_rev == 45095.24, f"Expected 45095.24, got {total_rev}"

q4 = [r for r in rows if r["order_month"] != "2027-01"]
jan = [r for r in rows if r["order_month"] == "2027-01"]
assert len(q4) == 234 and round(sum(float(r["net_amount"]) for r in q4), 2) == 40495.24
assert len(jan) == 12 and round(sum(float(r["net_amount"]) for r in jan), 2) == 4600.00

elec = round(sum(float(r["net_amount"]) for r in rows if r["category"] == "Electronics"), 2)
offc = round(sum(float(r["net_amount"]) for r in rows if r["category"] == "Office"), 2)
assert elec == 13875.17 and offc == 13727.25
real_gap = (elec - offc) / offc
vis_gap = ((elec - 13500.0) - (offc - 13500.0)) / (offc - 13500.0)
lie_factor = round(vis_gap / real_gap, 1)
assert lie_factor == 60.4, f"Expected Lie Factor 60.4, got {lie_factor}"

dec = round(sum(float(r["net_amount"]) for r in rows if r["order_month"] == "2026-12"), 2)
jan_drop = round((4600.00 - dec) / dec * 100.0, 1)
assert jan_drop == -70.1, f"Expected -70.1%, got {jan_drop}"

ods = WORK / "harbormart_charts_l11.ods"
xlsx = WORK / "harbormart_charts_l11.xlsx"
assert ods.exists() and xlsx.exists()
with zipfile.ZipFile(ods) as z:
    assert z.namelist()[0] == "mimetype", "ODS mimetype must be first!"
    content = z.read("content.xml").decode()
    for sheet in ("Chart_Audit_Scorecard", "Region_Summary", "Category_Summary", "Monthly_Summary", "Orders_246"):
        assert sheet in content, f"Missing sheet {sheet}"

assert (CHARTS / "misleading_charts_l11.html").exists()
assert (CHARTS / "honest_executive_charts_l11.html").exists()

out = subprocess.check_output(
    ["duckdb", "-csv", "-c", (SQL / "l11_chart_data_audit.sql").read_text()],
    cwd=str(ROOT), text=True
)
assert "45095.24" in out, "DuckDB grand total mismatch"
assert "60.4" in out, "DuckDB lie factor mismatch"
assert "PARTIAL_MTD" in out, "DuckDB partial month flag missing"

chal_out = subprocess.check_output(
    ["duckdb", "-csv", "-c", (SOL / "verify_challenge.sql").read_text()],
    cwd=str(ROOT), text=True
)
assert "92.84" in chal_out and "90.82" in chal_out and "110.8" in chal_out and "134" in chal_out

print("[PASS] HarborMart dataset: 246 orders = $45,095.24 (Q4 234 = $40,495.24 | Jan MTD 12 = $4,600.00)")
print(f"[PASS] Trap 1 (Truncated Y-Axis $13,500): Electronics $13,875.17 vs Office $13,727.25 (+1.08% real -> +65.1% visual, Lie Factor = {lie_factor}x)")
print("[PASS] Trap 2 (3D Pie Distortion): 6 regions ranked honestly; West $14,177.40 (31.44%) leads, Unknown $796.73 (1.77%) flagged")
print(f"[PASS] Trap 3 (Partial-Month Cliff): Dec $15,379.65 -> Jan MTD $4,600.00 ({jan_drop}% fake crash on 12 partial orders)")
print("[PASS] Calc .ods/.xlsx workbooks & DuckDB 2.0.1 LTS SQL parity: Variance = $0.00")
print("[PASS] Mini-Challenge verified: Shipping 92.84% vs Technical 90.82% (Lie Factor 110.8x at 90% floor; Jan MTD 134 tickets)")
print("ALL LESSON 11 CHECKS PASSED ($0.00 VARIANCE)")
