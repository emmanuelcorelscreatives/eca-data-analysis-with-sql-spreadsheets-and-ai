#!/usr/bin/env python3
"""Gate 2: Execute audited SQL in DuckDB 2.0 LTS and assert golden answers, unit consistency & time-period bounds."""
import csv, io, json, subprocess
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
CSV_PATH = LAB / "data/harbormart_q1_2027_l32.csv"
GOLDEN = json.loads((LAB / "golden/expected_q1_2027.json").read_text())

def run_golden_check() -> dict:
    sql_body = (LAB / "sql/audited_q1_region_query.sql").read_text()
    full_sql = (
        f"CREATE VIEW harbormart_orders AS SELECT * FROM read_csv('{CSV_PATH}', "
        f"types={{'net_revenue':'DECIMAL(10,2)','gross_margin':'DECIMAL(10,2)'}});\n"
        + sql_body
    )
    out = subprocess.check_output(["duckdb", "-no-agent", "-csv", "-c", full_sql], text=True)
    rows = list(csv.DictReader(io.StringIO(out)))

    assert len(rows) == 4, f"Expected 4 regions, got {len(rows)}"
    total_rev = 0.0
    total_margin = 0.0
    total_orders = 0

    print("=== GATE 2: GOLDEN-ANSWER, UNIT & TIME-PERIOD CHECK (DuckDB 2.0 LTS) ===")
    print(f"{'Region':<10} {'Orders':>8} {'Revenue':>12} {'Margin':>12} {'Margin%':>10} {'Period':>24}")
    print("-" * 80)
    for r in rows:
        reg = r["region"]
        exp = GOLDEN["by_region"][reg]
        o, rv, mg, mp = int(r["order_count"]), float(r["net_revenue"]), float(r["gross_margin"]), float(r["margin_pct"])
        dmin, dmax = r["date_min"], r["date_max"]
        print(f"{reg:<10} {o:>8d} {rv:>12.2f} {mg:>12.2f} {mp:>9.2f}% {dmin}..{dmax}")

        # Golden known-answer assertions
        assert o == exp["orders"], f"{reg} order count mismatch: {o} vs {exp['orders']}"
        assert abs(rv - exp["net_revenue"]) < 0.005, f"{reg} revenue mismatch: {rv} vs {exp['net_revenue']}"
        assert abs(mg - exp["gross_margin"]) < 0.005, f"{reg} margin mismatch: {mg} vs {exp['gross_margin']}"
        assert abs(mp - exp["margin_pct"]) < 0.005, f"{reg} margin_pct mismatch: {mp} vs {exp['margin_pct']}"

        # Unit consistency assertion: percentage points must be in (1.0, 100.0], NOT 0.47 decimal!
        assert 1.0 < mp <= 100.0, f"Unit error: margin_pct={mp} looks like a raw decimal instead of %"

        # Time-period boundary assertion: strictly inside Q1 2027
        assert dmin >= "2027-01-01" and dmax <= "2027-03-31", f"Period leak: {dmin}..{dmax}"

        total_orders += o
        total_rev += rv
        total_margin += mg

    assert total_orders == GOLDEN["total_orders"]
    assert abs(round(total_rev, 2) - GOLDEN["total_revenue"]) < 0.005
    assert abs(round(total_margin, 2) - GOLDEN["total_margin"]) < 0.005
    assert rows[0]["region"] == GOLDEN["top_region"]
    print("-" * 80)
    print(f"GOLDEN CHECK PASSED: {total_orders} orders | ${total_rev:,.2f} rev | ${total_margin:,.2f} margin | Top={rows[0]['region']} | Q1 2027 exact!")
    return {"rows": rows, "total_orders": total_orders, "total_revenue": round(total_rev, 2)}

if __name__ == "__main__":
    run_golden_check()
