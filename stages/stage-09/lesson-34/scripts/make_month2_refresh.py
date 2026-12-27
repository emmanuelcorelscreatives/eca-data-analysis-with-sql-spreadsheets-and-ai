#!/usr/bin/env python3
"""Lesson 34: build the realistic month-2 (May 2027) refresh file and the challenge file.

The file is deliberately messy, the way a real monthly extract arrives:
  - the revenue column was renamed from net_revenue to net_sales
  - money is written as currency text: "$1,234.56"
  - three late rows carry April dates but arrived in the May file
  - two rows repeat an order_id that is already inside the same file
  - one row repeats an order_id that was already loaded in April
  - two rows have a null (blank net_sales, blank region)
Seed 3405 keeps the file identical on every run.
"""
import csv, random
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
random.seed(3405)
REGIONS = ["East", "North", "South", "West"]
CHANNELS = ["Web", "Mobile", "Store"]
CATS = ["Home", "Electronics", "Grocery", "Apparel"]

def money(v):
    return f"${v:,.2f}"

def order(oid, day, month):
    units = random.randint(1, 8)
    rev = round(random.uniform(80, 1400), 2)
    margin = round(rev * random.uniform(0.28, 0.52), 2)
    return {
        "order_id": oid,
        "order_date": f"2027-{month:02d}-{day:02d}",
        "region": random.choice(REGIONS),
        "channel": random.choice(CHANNELS),
        "category": random.choice(CATS),
        "units_sold": str(units),
        "net_sales": money(rev),
        "gross_margin": money(margin),
    }

rows = []
for i in range(18):
    rows.append(order(f"HM-4{i+1:03d}", random.randint(1, 31), 5))
# late rows: April dates that arrived in the May file
for i, day in enumerate([27, 28, 30]):
    rows.append(order(f"HM-4{19+i:03d}", day, 4))
# duplicates inside the file: repeat HM-4003 and HM-4007 exactly
by_id = {r["order_id"]: r for r in rows}
rows.append(dict(by_id["HM-4003"]))
rows.append(dict(by_id["HM-4007"]))
# duplicate of an order already loaded in April
april = list(csv.DictReader(open(LAB / "data/harbormart_april_2027_refresh_batch.csv")))
a = april[0]
rows.append({
    "order_id": a["order_id"], "order_date": a["order_date"], "region": a["region"],
    "channel": a["channel"], "category": a["category"], "units_sold": a["units_sold"],
    "net_sales": money(float(a["net_revenue"])), "gross_margin": money(float(a["gross_margin"])),
})
# nulls
n1 = order("HM-4022", 12, 5); n1["net_sales"] = ""
n2 = order("HM-4023", 18, 5); n2["region"] = ""
rows.extend([n1, n2])

headers = ["order_id", "order_date", "region", "channel", "category", "units_sold", "net_sales", "gross_margin"]
out = LAB / "data/harbormart_may_2027_month2_refresh.csv"
with out.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=headers)
    w.writeheader()
    w.writerows(rows)
print(f"wrote {out.name}: {len(rows)} data rows; april duplicate id = {a['order_id']}")

# Challenge: June 2027 file with the same kinds of problems, different details.
random.seed(3406)
crows = []
for i in range(12):
    r = order(f"HM-5{i+1:03d}", random.randint(1, 30), 6)
    crows.append(r)
for i, day in enumerate([26, 29]):
    crows.append(order(f"HM-5{13+i:03d}", day, 5))  # late May rows in the June file
by = {r["order_id"]: r for r in crows}
crows.append(dict(by["HM-5002"]))
crows.append(dict(by["HM-5005"]))
z = order("HM-5015", 9, 6); z["net_sales"] = ""
crows.append(z)
ch = LAB / "challenge/june_2027_month3_refresh.csv"
# challenge uses a different rename: net_amount, and European decimal comma "1.234,56"
headers_c = ["order_id", "order_date", "region", "channel", "category", "units_sold", "net_amount", "gross_margin"]
def euro(v):
    if v == "":
        return ""
    n = float(v.replace("$", "").replace(",", ""))
    s = f"{n:,.2f}"  # 1,234.56
    return s.replace(",", "X").replace(".", ",").replace("X", ".")
with ch.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=headers_c)
    w.writeheader()
    for r in crows:
        rr = dict(r)
        rr["net_amount"] = euro(rr.pop("net_sales"))
        rr["gross_margin"] = euro(rr["gross_margin"])
        w.writerow(rr)
print(f"wrote {ch.name}: {len(crows)} data rows")
