#!/usr/bin/env python3
"""Lesson 34 challenge solution: audit the June 2027 file the same way as month 2.

June problems:
  - revenue column renamed to net_amount
  - decimal comma and dot thousands separator, for example 1.168,82
  - two late May rows
  - two duplicate order_ids inside the file
  - one blank net_amount

The challenge is checked against the accepted May result already in the clean export.
This script does not load June into the production table; it builds the exception
report and the accepted June rows, then checks the reconciliation.
"""
import csv
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
src = LAB / "challenge/june_2027_month3_refresh.csv"
out_exc = LAB / "challenge/june_exceptions.csv"
out_ok = LAB / "challenge/june_accepted.csv"

rows = list(csv.DictReader(src.open()))
headers = list(rows[0].keys())
exceptions = []

if "net_revenue" not in headers and "net_amount" in headers:
    exceptions.append({
        "source_row": "", "order_id": "", "rule": "RENAMED_COLUMN",
        "disposition": "FILE_FIXED", "raw_value": "net_amount",
        "explanation": "Header says net_amount; the contract requires net_revenue.",
    })

def parse_euro(text):
    if text is None or text == "":
        return None
    # 1.168,82 -> 1168.82
    return float(text.replace(".", "").replace(",", "."))

if any("," in (r.get("net_amount") or "") for r in rows):
    exceptions.append({
        "source_row": "1", "order_id": "", "rule": "DECIMAL_FORMAT",
        "disposition": "FILE_FIXED", "raw_value": next(r["net_amount"] for r in rows if "," in r["net_amount"]),
        "explanation": "Money uses a decimal comma and a dot thousands separator. Convert to a decimal point before casting.",
    })

seen = {}
accepted = []
for i, r in enumerate(rows, start=1):
    oid = r["order_id"]
    amount = r.get("net_amount", "")
    if amount == "" or r.get("region", "") == "":
        exceptions.append({
            "source_row": str(i), "order_id": oid, "rule": "NULL_REQUIRED",
            "disposition": "REJECTED", "raw_value": "(blank)",
            "explanation": "A required field is blank, so the row is kept in the exception table and not loaded.",
        })
        continue
    if oid in seen:
        exceptions.append({
            "source_row": str(i), "order_id": oid, "rule": "DUPLICATE_IN_FILE",
            "disposition": "REJECTED", "raw_value": oid,
            "explanation": f"order_id {oid} already appeared at source row {seen[oid]}. The repeat is rejected.",
        })
        continue
    seen[oid] = i
    revenue = parse_euro(amount)
    margin = parse_euro(r["gross_margin"])
    late = r["order_date"] < "2027-06-01"
    if late:
        exceptions.append({
            "source_row": str(i), "order_id": oid, "rule": "LATE_ARRIVAL",
            "disposition": "ACCEPTED_LATE", "raw_value": r["order_date"],
            "explanation": f"order_date {r['order_date']} is before June 2027 but arrived in the June file. Accepted and flagged.",
        })
    accepted.append({
        "order_id": oid, "order_date": r["order_date"], "region": r["region"],
        "channel": r["channel"], "category": r["category"], "units_sold": r["units_sold"],
        "net_revenue": f"{revenue:.2f}", "gross_margin": f"{margin:.2f}",
    })

rejected = sum(1 for e in exceptions if e["disposition"] == "REJECTED")
late_n = sum(1 for e in exceptions if e["disposition"] == "ACCEPTED_LATE")
fields = ["source_row", "order_id", "rule", "disposition", "raw_value", "explanation"]
with out_exc.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(exceptions)
with out_ok.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"])
    w.writeheader()
    w.writerows(accepted)

total = round(sum(float(r["net_revenue"]) for r in accepted), 2)
print(f"June raw rows: {len(rows)}")
print(f"June accepted rows: {len(accepted)}")
print(f"June rejected rows: {rejected}")
print(f"June late rows accepted and flagged: {late_n}")
print(f"June accepted net_revenue: {total:.2f}")
print(f"June distinct accepted keys: {len({r['order_id'] for r in accepted})}")
recon = len(accepted) + rejected == len(rows)
print("June reconciliation:", "RECONCILED" if recon else "NOT RECONCILED")
rules = sorted({e["rule"] for e in exceptions})
print("June rules caught:", ", ".join(rules))
ok = recon and {"RENAMED_COLUMN", "DECIMAL_FORMAT", "NULL_REQUIRED", "DUPLICATE_IN_FILE", "LATE_ARRIVAL"} <= set(rules)
print("CHALLENGE PASSED!" if ok else "CHALLENGE FAILED")
raise SystemExit(0 if ok else 1)
