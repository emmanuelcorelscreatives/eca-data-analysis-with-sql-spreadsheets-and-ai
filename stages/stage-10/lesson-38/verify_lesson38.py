#!/usr/bin/env python3
"""Verify Lesson 38 reproducible handover outputs against live PostgreSQL 19 results."""
import csv
import hashlib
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

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()

subprocess.run(["bash", "scripts/refresh.sh"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)

version = subprocess.check_output(["psql", "-d", "harbormart_l38", "-Atc", "SHOW server_version"], text=True).strip()
print("PostgreSQL server_version:", version)
check("postgresql 19", version.startswith("19"))

results = {r["metric_name"]: r["metric_value"] for r in csv.DictReader((ROOT / "outputs/metric_results.csv").open())}
expected = {
    "completed_orders": "784000",
    "completed_net_revenue": "368746560.00",
    "returned_orders": "4000",
    "return_rate_pct": "0.5000",
    "average_completed_order_value": "470.34",
    "web_completed_net_revenue": "122649400.52",
}
for name, value in expected.items():
    check(f"metric {name}", results.get(name) == value, results.get(name, "missing"))

sheet = list(csv.DictReader((ROOT / "outputs/metric_definition_sheet.csv").open()))
needed = ["metric_name", "business_definition", "sql", "grain", "filters", "owner", "caveats", "result_value"]
check("definition sheet columns", list(sheet[0].keys()) == needed, ",".join(sheet[0].keys()))
check("definition sheet rows", len(sheet) == 6, str(len(sheet)))
for row in sheet:
    sql = row["sql"].strip().rstrip(";")
    actual = subprocess.check_output(["psql", "-d", "harbormart_l38", "-Atc", sql], text=True).strip()
    check(f"sheet sql {row['metric_name']}", actual == row["result_value"] == results[row["metric_name"]], actual)

quality = list(csv.DictReader((ROOT / "outputs/quality_checklist.csv").open()))
check("quality checks", len(quality) == 7, str(len(quality)))
check("quality all pass", all(r["status"] == "PASS" for r in quality))
names = [r["check_name"] for r in quality]
for required in [
    "orders_row_count",
    "customers_row_count",
    "null_order_keys",
    "duplicate_order_id",
    "referential_integrity_missing_customers",
    "control_total_status_counts",
    "freshness_max_order_date",
]:
    check(f"quality has {required}", required in names)

manifest = list(csv.DictReader((ROOT / "outputs/handover_package/MANIFEST.csv").open()))
check("manifest rows", len(manifest) == 8, str(len(manifest)))
for row in manifest:
    path = ROOT / "outputs/handover_package" / row["path"]
    check(f"manifest checksum {row['path']}", path.exists() and sha256(path) == row["sha256"])

zip_path = ROOT / "outputs/handover_package.zip"
check("handover zip exists", zip_path.exists(), sha256(zip_path) if zip_path.exists() else "missing")

repro = subprocess.run(["bash", "scripts/reproduce_fresh_clone.sh"], cwd=ROOT, text=True, capture_output=True)
print(repro.stdout)
check("fresh clone reproduction", repro.returncode == 0 and "REPRODUCTION PASSED" in repro.stdout)

if fails:
    print(f"LESSON 38 CHECKS FAILED: {fails}")
    sys.exit(1)
print("ALL LESSON 38 CHECKS PASSED")
