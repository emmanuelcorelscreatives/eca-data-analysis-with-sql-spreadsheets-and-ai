#!/usr/bin/env python3
"""Lesson 30 Challenge Solution: Half-open February 2027 + Channel reconciliation."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
orders = pd.read_csv(DATA / "harbormart_orders_messy_l30.csv", dtype={"net_revenue_raw": str})

orders["region_clean"] = orders["region"].astype(str).str.strip()
orders["net_revenue_clean"] = (
    orders["net_revenue_raw"].astype(str).str.replace("$", "", regex=False).str.strip().astype(float)
)
assert orders["net_revenue_clean"].isna().sum() == 0

orders["order_dt"] = pd.to_datetime(orders["order_timestamp"])
jan_rev = round(float(orders.loc[(orders["order_dt"] >= "2027-01-01") & (orders["order_dt"] < "2027-02-01"), "net_revenue_clean"].sum()), 2)
feb_rev_safe = round(float(orders.loc[(orders["order_dt"] >= "2027-02-01") & (orders["order_dt"] < "2027-03-01"), "net_revenue_clean"].sum()), 2)
feb_rev_broken = round(float(orders.loc[(orders["order_dt"] >= "2027-02-01") & (orders["order_dt"] <= "2027-02-28"), "net_revenue_clean"].sum()), 2)
total_rev = round(float(orders["net_revenue_clean"].sum()), 2)

by_channel = orders.groupby("channel")["net_revenue_clean"].sum().round(2).to_dict()
variance = round((jan_rev + feb_rev_safe) - total_rev, 2)

print(f"Jan 2027 (safe):   ${jan_rev:,.2f}")
print(f"Feb 2027 (safe):   ${feb_rev_safe:,.2f}")
print(f"Feb 2027 (broken): ${feb_rev_broken:,.2f} (diff: ${feb_rev_broken - feb_rev_safe:+,.2f})")
print(f"Total Q1 Revenue:  ${total_rev:,.2f} (Jan+Feb variance: ${variance:.2f})")
print(f"By Channel:        {by_channel}")
assert abs(variance) < 0.005
assert abs(sum(by_channel.values()) - total_rev) < 0.005
print("CHALLENGE PASSED!")
