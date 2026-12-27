#!/usr/bin/env python3
"""Lesson 34 verification: baseline controls, month-2 exceptions, fix, workbook controls, challenge."""
import subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent

def run(cmd, check=True):
    return subprocess.run(cmd, cwd=LAB, text=True, capture_output=True, check=check)

def psql(sql_file):
    return run(["psql", "-d", "harbormart_l34", "-v", "ON_ERROR_STOP=1", "-f", sql_file])

def controls():
    out = run(["psql", "-d", "harbormart_l34", "-At", "-F", "|", "-f", "sql/01_control_totals_postgres.sql"]).stdout.strip().splitlines()[-1]
    n, d, rev, first, last = out.split("|")
    return int(n), int(d), float(rev), first, last

failures = []

def expect(label, got, want):
    ok = got == want
    print(f"{'PASS' if ok else 'FAIL'}  {label}: {got}" + ("" if ok else f"  (expected {want})"))
    if not ok:
        failures.append(label)

print("=== Lesson 34 verification ===")
run(["bash", "scripts/reset_lab.sh"])
base = controls()
expect("baseline row_count", base[0], 204)
expect("baseline distinct_keys", base[1], 204)
expect("baseline net_revenue", base[2], 74830.05)
expect("baseline date range", (base[3], base[4]), ("2027-01-01", "2027-04-30"))

naive = run(["psql", "-d", "harbormart_l34", "-f", "sql/03_naive_load_month2_postgres.sql"], check=False)
naive_text = naive.stderr + naive.stdout
expect("naive load rejects currency text", 'invalid input syntax for type numeric: "$1,328.42"' in naive_text, True)
expect("naive load left baseline unchanged", controls()[0], 204)

psql("sql/02_stage_month2_raw_postgres.sql")
psql("sql/04_build_exception_table_postgres.sql")
rules = run(["psql", "-d", "harbormart_l34", "-At", "-F", "|", "-c",
             "SELECT rule, disposition, count(*) FROM month2_exceptions GROUP BY 1, 2 ORDER BY 1"]).stdout.strip().splitlines()
got_rules = {tuple(line.split("|")[:2] + [int(line.split("|")[2])]) for line in rules}
want_rules = {
    ("CURRENCY_FORMAT", "FILE_FIXED", 1),
    ("RENAMED_COLUMN", "FILE_FIXED", 1),
    ("NULL_REQUIRED", "REJECTED", 2),
    ("DUPLICATE_IN_FILE", "REJECTED", 2),
    ("DUPLICATE_ALREADY_LOADED", "REJECTED", 1),
    ("LATE_ARRIVAL", "ACCEPTED_LATE", 3),
}
expect("exception rules", got_rules, want_rules)

psql("sql/05_apply_month2_fix_postgres.sql")
after = controls()
expect("after fix row_count", after[0], 225)
expect("after fix distinct_keys", after[1], 225)
expect("after fix net_revenue", after[2], 90340.27)
expect("after fix date range", (after[3], after[4]), ("2027-01-01", "2027-05-31"))

recon = psql("sql/06_reconciliation_postgres.sql").stdout
expect("reconciliation", "RECONCILED" in recon, True)
psql("sql/07_export_clean_postgres.sql")

duck = run(["duckdb", "-no-agent", "-csv", "-noheader", "-separator", "|", "-c",
            "SELECT count(*), count(DISTINCT order_id), round(sum(net_revenue),2), min(order_date), max(order_date) FROM 'exports/harbormart_orders_clean_pg.csv'"]).stdout.strip()
expect("DuckDB controls on clean export", duck, "225|225|90340.27|2027-01-01|2027-05-31")

run(["python3", "scripts/build_controls_workbook.py", "exports/harbormart_orders_clean_pg.csv", "workbook/harbormart_controls.xlsx"])
wb = run(["python3", "scripts/refresh_controls_workbook.py", "exports/harbormart_orders_clean_pg.csv", "workbook/harbormart_controls.xlsx", "month2_fixed"], check=False)
print(wb.stdout)
expect("workbook control check", "CONTROL CHECK: PASS" in wb.stdout, True)

ch = run(["python3", "solution/challenge_solution.py"], check=False)
print(ch.stdout)
expect("challenge", "CHALLENGE PASSED!" in ch.stdout, True)

if failures:
    print("FAILED:", ", ".join(failures))
    sys.exit(1)
print("ALL LESSON 34 CHECKS PASSED!")
