#!/usr/bin/env python3
"""Validate every metric definition SQL statement against the live database output."""
import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sheet = list(csv.DictReader((ROOT / "outputs" / "metric_definition_sheet.csv").open()))
results = {
    row["metric_name"]: row["metric_value"]
    for row in csv.DictReader((ROOT / "outputs" / "metric_results.csv").open())
}

failed = 0
print("Metric definition validation")
for row in sheet:
    sql = row["sql"].strip().rstrip(";")
    actual = subprocess.check_output(
        ["psql", "-d", "harbormart_l38", "-Atc", sql],
        text=True,
    ).strip()
    expected = results[row["metric_name"]]
    sheet_value = row["result_value"]
    status = "PASS" if actual == expected == sheet_value else "FAIL"
    if status == "FAIL":
        failed += 1
    print(f"  {status} {row['metric_name']} | sql={actual} | results={expected} | sheet={sheet_value}")

if failed:
    print(f"METRIC VALIDATION FAILED: {failed}")
    sys.exit(1)
print("METRIC VALIDATION PASSED")
