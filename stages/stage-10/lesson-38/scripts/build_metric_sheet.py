#!/usr/bin/env python3
"""Generate the metric definition sheet and attach the SQL result for each metric."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
defs = list(csv.DictReader((ROOT / "metrics" / "metric_definitions.csv").open()))
results = {
    row["metric_name"]: row["metric_value"]
    for row in csv.DictReader((ROOT / "outputs" / "metric_results.csv").open())
}

out = ROOT / "outputs" / "metric_definition_sheet.csv"
fields = [
    "metric_name",
    "business_definition",
    "sql",
    "grain",
    "filters",
    "owner",
    "caveats",
    "result_value",
]
with out.open("w", newline="") as fh:
    writer = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    for row in defs:
        row = dict(row)
        row["result_value"] = results[row["metric_name"]]
        writer.writerow(row)

print(f"Wrote {out.relative_to(ROOT)} with {len(defs)} metrics")
for row in defs:
    print(f"  {row['metric_name']}: {results[row['metric_name']]}")
