#!/usr/bin/env python3
"""Verify Lesson 35: focused executive dashboard and evidence-backed memo."""
import subprocess
import sys
from pathlib import Path

from openpyxl import load_workbook

LAB = Path(__file__).resolve().parent
checks = []

def record(name, ok, detail=""):
    checks.append((name, bool(ok), detail))
    print(("PASS" if ok else "FAIL"), name, detail)

def psql_file(path):
    return subprocess.check_output(
        ["psql", "-d", "harbormart_l35", "-A", "-F", "|", "-t", "-f", str(path)],
        cwd=LAB, text=True,
    ).strip()

def main():
    subprocess.run(["bash", "scripts/reset_lab.sh"], cwd=LAB, check=True)

    control = psql_file("sql/01_control_totals_postgres.sql").split("|")
    record("control rows", control[0] == "225", control[0])
    record("control distinct keys", control[1] == "225", control[1])
    record("control net revenue", control[2] == "90340.27", control[2])
    record("control date range", control[3] == "2027-01-01" and control[4] == "2027-05-31", f"{control[3]}..{control[4]}")

    monthly = {}
    for line in psql_file("sql/02_monthly_decision_metrics_postgres.sql").splitlines():
        month, orders, revenue, aov = line.split("|")
        monthly[month] = (int(orders), float(revenue), float(aov))
    record("april orders and revenue", monthly["2027-04"][0] == 27 and abs(monthly["2027-04"][1] - 17209.73) < 0.01, str(monthly["2027-04"]))
    record("may orders and revenue", monthly["2027-05"][0] == 18 and abs(monthly["2027-05"][1] - 13379.69) < 0.01, str(monthly["2027-05"]))
    record("may average order is higher", monthly["2027-05"][2] > monthly["2027-04"][2], f"{monthly['2027-04'][2]} -> {monthly['2027-05'][2]}")
    record("monthly revenue sums to control", abs(sum(v[1] for v in monthly.values()) - 90340.27) < 0.01, str(round(sum(v[1] for v in monthly.values()), 2)))

    regions = {}
    for line in psql_file("sql/03_region_april_may_postgres.sql").splitlines():
        parts = line.split("|")
        regions[parts[0]] = float(parts[5])
    record("east change", abs(regions["East"] + 4500.96) < 0.01, str(regions["East"]))
    record("region changes sum to april-may change", abs(sum(regions.values()) + 3830.04) < 0.01, str(round(sum(regions.values()), 2)))

    evidence = psql_file("sql/04_evidence_claims_postgres.sql")
    record("evidence names source queries", "sql/01_control_totals_postgres.sql" in evidence and "sql/03_region_april_may_postgres.sql" in evidence)

    wb = load_workbook(LAB / "workbook" / "recalculated" / "harbormart_executive_dashboard.xlsx", data_only=True)
    dash = wb["dashboard"]
    record("dashboard control rows", dash["A4"].value == 225, str(dash["A4"].value))
    record("dashboard control revenue", abs(float(dash["C4"].value) - 90340.27) < 0.01, str(dash["C4"].value))
    record("dashboard april revenue", abs(float(dash["E4"].value) - 17209.73) < 0.01, str(dash["E4"].value))
    record("dashboard may revenue", abs(float(dash["G4"].value) - 13379.69) < 0.01, str(dash["G4"].value))
    record("dashboard change", abs(float(dash["I4"].value) + 3830.04) < 0.01, str(dash["I4"].value))
    record("dashboard ties to control", dash["K4"].value == "PASS", str(dash["K4"].value))
    record("dashboard april orders", dash["A6"].value == 27, str(dash["A6"].value))
    record("dashboard may orders", dash["C6"].value == 18, str(dash["C6"].value))
    record("dashboard east change", abs(float(dash["I6"].value) + 4500.96) < 0.01, str(dash["I6"].value))
    record("two charts", len(dash._charts) == 2, str(len(dash._charts)))

    ev = wb["evidence"]
    statuses = [ev.cell(r, 6).value for r in range(2, 8)]
    record("evidence checks tied", statuses == ["TIED"] * 6, str(statuses))

    memo = (LAB / "memo" / "executive_memo.md").read_text()
    for needle in ["Finding", "Numbers", "Caveats", "Recommendation", "13,379.69", "17,209.73", "4,500.96", "90,340.27", "sql/02_monthly_decision_metrics_postgres.sql"]:
        record(f"memo contains {needle}", needle in memo)

    sheet_memo = wb["memo"]
    record("memo sheet has recommendation", sheet_memo["A10"].value == "Recommendation", str(sheet_memo["A10"].value))

    ch = subprocess.run(["python3", "solution/challenge_solution.py"], cwd=LAB, text=True, capture_output=True)
    print(ch.stdout)
    record("challenge solution", ch.returncode == 0 and "CHALLENGE PASSED!" in ch.stdout)

    failed = [c for c in checks if not c[1]]
    if failed:
        print("LESSON 35 CHECKS FAILED:", len(failed))
        return 1
    print("ALL LESSON 35 CHECKS PASSED!")
    return 0

if __name__ == "__main__":
    sys.exit(main())
