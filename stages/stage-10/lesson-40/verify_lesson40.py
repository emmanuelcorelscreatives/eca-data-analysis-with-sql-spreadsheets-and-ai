#!/usr/bin/env python3
"""Verify Lesson 40 dashboard outputs against the validated Lesson 39 marts."""
import csv
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
errors = []

def rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))

kpi = rows(BASE / "outputs/dashboard_kpi.csv")[0]
if kpi["paid_revenue"] != "1263750.27":
    errors.append(f"paid revenue {kpi['paid_revenue']}")
if kpi["valid_subscriptions"] != "12000":
    errors.append(f"subscriptions {kpi['valid_subscriptions']}")
if kpi["active_subscriptions"] != "9600":
    errors.append("active count")

checks = (BASE / "outputs/dashboard_checks.txt").read_text()
if "FAIL" in checks or checks.count("PASS") != 8:
    errors.append("dashboard checks")

l39 = (BASE / "inputs/validation_results.txt").read_text()
if "FAIL" in l39 or l39.count("PASS") != 10:
    errors.append("lesson 39 validation input")

plan_sum = round(sum(float(r["paid_revenue"]) for r in rows(BASE / "outputs/dashboard_plan.csv")), 2)
region_sum = round(sum(float(r["paid_revenue"]) for r in rows(BASE / "outputs/dashboard_region.csv")), 2)
month_sum = round(sum(float(r["paid_revenue"]) for r in rows(BASE / "outputs/dashboard_monthly.csv")), 2)
if {plan_sum, region_sum, month_sum} != {1263750.27}:
    errors.append(f"view sums {plan_sum} {region_sum} {month_sum}")

audit = rows(BASE / "audit/ai_contribution_audit.csv")
if len(audit) != 6:
    errors.append("audit rows")
if not all(r["human_verification"] and r["prompt"] and r["ai_output"] for r in audit):
    errors.append("audit incomplete")

brief = (BASE / "docs/executive_brief.md").read_text()
for needle in ["1,263,750.27", "574,535.07", "560,787.82", "9,600", "30,508.84"]:
    if needle not in brief:
        errors.append(f"brief missing {needle}")

xlsx = BASE / "dashboard/harbormart_plus_dashboard.xlsx"
if not xlsx.exists() or xlsx.stat().st_size < 1000:
    errors.append("dashboard workbook missing")

if errors:
    print("Lesson 40 verification FAILED")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("Lesson 40 verification PASSED")
print("paid revenue 1263750.27 | valid subscriptions 12000 | dashboard checks 8 PASS | AI audit rows 6")
