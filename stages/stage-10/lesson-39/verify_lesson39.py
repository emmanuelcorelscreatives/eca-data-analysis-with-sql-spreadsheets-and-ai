#!/usr/bin/env python3
"""Verify Lesson 39 profiling, models, validation, and Part 2 mart outputs."""
import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
fails = 0

def check(name, ok, detail=""):
    global fails
    status = "PASS" if ok else "FAIL"
    if not ok:
        fails += 1
    print(f"{status} {name}" + (f" | {detail}" if detail else ""))

def q(sql):
    return subprocess.check_output(["psql", "-d", "harbormart_l39", "-Atc", sql], text=True).strip()

subprocess.run(["bash", "scripts/refresh.sh"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)

version = q("SHOW server_version")
print("PostgreSQL server_version:", version)
check("postgresql 19", version.startswith("19"), version)

check("raw customers", q("SELECT count(*) FROM raw_customers") == "8120", q("SELECT count(*) FROM raw_customers"))
check("raw subscriptions", q("SELECT count(*) FROM raw_subscriptions") == "12125")
check("raw invoices", q("SELECT count(*) FROM raw_invoices") == "48090")
check("customer duplicates", q("SELECT count(*) - count(DISTINCT customer_id) FROM raw_customers") == "120")
check("null regions", q("SELECT count(*) FROM raw_customers WHERE region IS NULL") == "197")
check("null emails", q("SELECT count(*) FROM raw_customers WHERE email IS NULL") == "152")
check("orphan subscriptions", q("SELECT count(*) FROM int_subscription_exceptions") == "45")
check("invoice exceptions", q("SELECT count(*) FROM int_invoice_exceptions") == "524")
check("stg customers deduped", q("SELECT count(*) FROM stg_customers") == "8000")
check("mart subscriptions", q("SELECT count(*) FROM mart_subscription") == "12000")
check("mart monthly rows", q("SELECT count(*) FROM mart_monthly_revenue") == "40")
check("paid revenue", q("SELECT round(sum(paid_revenue), 2) FROM mart_subscription") == "1263750.27")
check("statuses accepted", q("SELECT count(*) FROM mart_subscription WHERE status NOT IN ('active','paused','cancelled')") == "0")

validation = (ROOT / "outputs" / "validation_results.txt").read_text()
check("validation has no FAIL", "FAIL" not in validation)
check("validation pass count", validation.count("PASS") == 10, str(validation.count("PASS")))

mart = list(csv.DictReader((ROOT / "outputs" / "mart_subscription.csv").open()))
monthly = list(csv.DictReader((ROOT / "outputs" / "mart_monthly_revenue.csv").open()))
check("exported mart_subscription rows", len(mart) == 12000, str(len(mart)))
check("exported mart_monthly_revenue rows", len(monthly) == 40, str(len(monthly)))
check("scoping doc exists", (ROOT / "docs" / "scoping.md").exists())

if fails:
    print(f"LESSON 39 CHECKS FAILED: {fails}")
    sys.exit(1)
print("ALL LESSON 39 CHECKS PASSED")
