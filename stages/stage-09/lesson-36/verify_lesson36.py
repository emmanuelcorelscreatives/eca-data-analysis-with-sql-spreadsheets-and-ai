#!/usr/bin/env python3
"""Re-run the Lesson 36 review checks from a clean reset."""
import csv
import subprocess
import sys
from pathlib import Path

from openpyxl import load_workbook

LAB = Path(__file__).resolve().parent


def run(cmd):
    return subprocess.run(cmd, cwd=LAB, shell=True, text=True, capture_output=True)


def psql(sql_file):
    res = run(f"psql -d harbormart_l36 -f {sql_file}")
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr)
        raise SystemExit(res.returncode)
    return res.stdout


def check(label, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"{status} {label} {detail}".rstrip())
    if not ok:
        raise SystemExit(1)


def main():
    reset = run("bash scripts/reset_lab.sh")
    print(reset.stdout.strip())
    if reset.returncode != 0:
        print(reset.stderr)
        raise SystemExit(reset.returncode)

    controls = psql("sql/01_control_totals_postgres.sql")
    check("control rows 225", "225" in controls)
    check("control distinct keys 225", controls.count("225") >= 2)
    check("control net revenue 90340.27", "90340.27" in controls)
    check("control date range 2027-01-01..2027-05-31", "2027-01-01" in controls and "2027-05-31" in controls)

    exceptions = psql("sql/02_exception_table_postgres.sql")
    check("exception table empty", "(0 rows)" in exceptions)

    export_rows = list(csv.DictReader((LAB / "exports" / "orders_clean_export.csv").open()))
    check("clean export rows 225", len(export_rows) == 225, str(len(export_rows)))
    export_rev = round(sum(float(r["net_revenue"]) for r in export_rows), 2)
    check("clean export net revenue 90340.27", export_rev == 90340.27, str(export_rev))

    slices = psql("sql/04_filter_slices_postgres.sql")
    check("slice All / All 225 and 90340.27", "90340.27" in slices)
    check("slice East / All 71 and 32971.55", "32971.55" in slices and "71" in slices)
    check("slice East / Store 26 and 12836.00", "12836.00" in slices)

    wb = load_workbook(LAB / "workbook" / "recalculated" / "harbormart_interactive_dashboard.xlsx", data_only=True)
    d = wb["dashboard"]
    check("dashboard control rows 225", d["B5"].value == 225, str(d["B5"].value))
    check("dashboard control revenue 90340.27", round(float(d["D5"].value), 2) == 90340.27)
    check("dashboard All / All filtered orders 225", d["B7"].value == 225, str(d["B7"].value))
    check("dashboard All / All filtered revenue 90340.27", round(float(d["D7"].value), 2) == 90340.27)
    check("dashboard control tie PASS", d["B10"].value == "PASS", str(d["B10"].value))
    check("dashboard exception rows 0", d["B11"].value == 0, str(d["B11"].value))
    check("two charts", len(d._charts) == 2, str(len(d._charts)))

    checks = [row[5] for row in wb["evidence"].iter_rows(min_row=2, max_row=6, max_col=6, values_only=True)]
    check("evidence checks tied", checks == ["TIED"] * 5, str(checks))

    brief = (LAB / "brief" / "stakeholder_brief.md").read_text()
    for needle in ["Finding", "Evidence", "Caveats", "Recommendation", "90,340.27", "32,971.55", "12,836.00", "sql/04_filter_slices_postgres.sql"]:
        check(f"brief contains {needle}", needle in brief)

    checklist = (LAB / "review" / "review_checklist.md").read_text()
    check("review checklist names verify_lesson36.py", "verify_lesson36.py" in checklist)

    # Filtered views: East / All and East / Store.
    for region, channel, orders, revenue in [("East", "All", 71, 32971.55), ("East", "Store", 26, 12836.00)]:
        applied = run(f"python3 scripts/apply_filters.py {region} {channel}")
        if applied.returncode != 0:
            print(applied.stdout, applied.stderr)
            raise SystemExit(applied.returncode)
        filtered = load_workbook(LAB / "workbook" / "recalculated" / "harbormart_interactive_dashboard.xlsx", data_only=True)["dashboard"]
        check(f"{region} / {channel} filtered orders {orders}", filtered["B7"].value == orders, str(filtered["B7"].value))
        check(f"{region} / {channel} filtered revenue {revenue:.2f}", round(float(filtered["D7"].value), 2) == revenue, str(filtered["D7"].value))
        check(f"{region} / {channel} labeled FILTERED VIEW", filtered["B10"].value == "FILTERED VIEW", str(filtered["B10"].value))
        check(f"{region} / {channel} control rows stay 225", filtered["B5"].value == 225)

    # Restore the published All / All view.
    restored = run("python3 scripts/apply_filters.py All All")
    if restored.returncode != 0:
        print(restored.stdout, restored.stderr)
        raise SystemExit(restored.returncode)
    final = load_workbook(LAB / "workbook" / "recalculated" / "harbormart_interactive_dashboard.xlsx", data_only=True)["dashboard"]
    check("published view restored to PASS", final["B10"].value == "PASS", str(final["B10"].value))

    challenge = run("python3 solution/challenge_solution.py")
    print(challenge.stdout.strip())
    check("challenge solution", challenge.returncode == 0 and "CHALLENGE PASSED" in challenge.stdout)

    print("ALL LESSON 36 CHECKS PASSED")


if __name__ == "__main__":
    main()
