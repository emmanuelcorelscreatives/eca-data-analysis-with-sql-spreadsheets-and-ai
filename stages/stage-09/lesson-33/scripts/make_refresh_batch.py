#!/usr/bin/env python3
"""Regenerate the deterministic April 2027 refresh batch (24 new HarborMart orders) used in Lesson 33."""
import csv, random, datetime
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
random.seed(3304)
regions = ["West", "East", "North", "South"]
channels = ["Store", "Web", "Mobile"]
cats = ["Home", "Electronics", "Apparel", "Grocery"]
rows = []
for i in range(24):
    d = datetime.date(2027, 4, 1) + datetime.timedelta(days=random.randint(0, 29))
    units = random.randint(1, 8)
    rev = round(random.uniform(60, 1400), 2)
    mgn = round(rev * random.uniform(0.38, 0.55), 2)
    rows.append([f"HM-{3001+i}", d.isoformat(), random.choice(regions), random.choice(channels),
                 random.choice(cats), units, f"{rev:.2f}", f"{mgn:.2f}"])
rows.sort(key=lambda r: (r[1], r[0]))
out = LAB / "data" / "harbormart_april_2027_refresh_batch.csv"
with open(out, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["order_id", "order_date", "region", "channel", "category", "units_sold", "net_revenue", "gross_margin"])
    w.writerows(rows)
print(f"Wrote {out.name}: {len(rows)} orders")
