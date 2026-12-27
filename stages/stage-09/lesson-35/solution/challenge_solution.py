#!/usr/bin/env python3
"""Lesson 35 challenge solution: April versus May net revenue by channel."""
import subprocess
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]

def psql(sql_file):
    return subprocess.check_output(
        ["psql", "-d", "harbormart_l35", "-A", "-F", "|", "-t", "-f", str(sql_file)],
        cwd=LAB, text=True,
    )

subprocess.run(["psql", "-q", "-d", "harbormart_l35", "-f", "sql/00_load_controlled_orders_postgres.sql"], cwd=LAB, check=True, stdout=subprocess.DEVNULL)
rows = []
for line in psql(LAB / "challenge" / "channel_april_may_postgres.sql").splitlines():
    if not line.strip():
        continue
    channel, april_orders, april_revenue, may_orders, may_revenue, change = line.split("|")
    rows.append({
        "channel": channel,
        "april_orders": int(april_orders),
        "april_revenue": float(april_revenue),
        "may_orders": int(may_orders),
        "may_revenue": float(may_revenue),
        "change": float(change),
    })

print("channel | april_orders | april_revenue | may_orders | may_revenue | revenue_change")
for r in rows:
    print(f"{r['channel']} | {r['april_orders']} | {r['april_revenue']:.2f} | {r['may_orders']} | {r['may_revenue']:.2f} | {r['change']:.2f}")

largest = min(rows, key=lambda r: r["change"])
total = round(sum(r["change"] for r in rows), 2)
print(f"Largest channel drop: {largest['channel']} {largest['change']:.2f}")
print(f"Channel changes sum: {total:.2f}")
ok = largest["channel"] == "Store" and abs(largest["change"] + 2310.36) < 0.01 and abs(total + 3830.04) < 0.01
print("CHALLENGE PASSED!" if ok else "CHALLENGE FAILED")
raise SystemExit(0 if ok else 1)
