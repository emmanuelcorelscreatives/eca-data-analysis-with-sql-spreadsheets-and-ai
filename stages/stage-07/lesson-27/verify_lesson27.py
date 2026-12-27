#!/usr/bin/env python3
"""Automated verification for Stage 7, Lesson 27:
Distributions, Mean vs Median, Segmentation & Simpson's Paradox.
Uses the DuckDB CLI directly (zero third-party Python dependencies).
"""
import json, subprocess
from pathlib import Path

LAB = Path(__file__).resolve().parent

def query_json(sql: str):
    r = subprocess.run(
        ["duckdb", "-no-agent", "-json", "-c", sql],
        cwd=str(LAB),
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(r.stdout)

# 1. Overall order distribution
ov = query_json("""
    SELECT
        COUNT(*) AS cnt,
        ROUND(AVG(order_value), 2) AS mean_v,
        ROUND(MEDIAN(order_value), 2) AS med_v,
        ROUND(AVG(order_value) / MEDIAN(order_value), 2) AS ratio,
        ROUND(QUANTILE_CONT(order_value, 0.25), 2) AS p25,
        ROUND(QUANTILE_CONT(order_value, 0.75), 2) AS p75,
        ROUND(QUANTILE_CONT(order_value, 0.75) - QUANTILE_CONT(order_value, 0.25), 2) AS iqr
    FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
""")[0]

assert ov["cnt"] == 300, f"Expected 300 orders, got {ov['cnt']}"
assert ov["mean_v"] == 253.74, f"Expected mean 253.74, got {ov['mean_v']}"
assert ov["med_v"] == 70.50, f"Expected median 70.50, got {ov['med_v']}"
assert ov["ratio"] == 3.60, f"Expected ratio 3.60, got {ov['ratio']}"
assert ov["iqr"] == 27.93, f"Expected IQR 27.93, got {ov['iqr']}"

# 2. Segment symmetry check
segs = {r["customer_segment"]: r for r in query_json("""
    SELECT customer_segment, COUNT(*) AS cnt,
           ROUND(AVG(order_value), 2) AS mean_v,
           ROUND(MEDIAN(order_value), 2) AS med_v,
           ROUND(AVG(order_value) / MEDIAN(order_value), 2) AS ratio
    FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
    GROUP BY customer_segment
""")}
assert (segs["Consumer"]["cnt"], segs["Consumer"]["mean_v"], segs["Consumer"]["med_v"], segs["Consumer"]["ratio"]) == (285, 69.58, 69.40, 1.00)
assert (segs["Enterprise"]["cnt"], segs["Enterprise"]["mean_v"], segs["Enterprise"]["med_v"], segs["Enterprise"]["ratio"]) == (15, 3752.90, 3480.50, 1.08)

# 3. Simpson's Paradox naive vs segmented vs mix-adjusted
naive = {r["variant"]: r["rate"] for r in query_json("""
    SELECT variant, ROUND(100.0 * SUM(converted) / COUNT(*), 2) AS rate
    FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
    GROUP BY variant
""")}
assert naive == {"Old_Checkout": 35.0, "New_Checkout": 25.0}, f"Naive mismatch: {naive}"

by_dev = {(r["device_segment"], r["variant"]): r["rate"] for r in query_json("""
    SELECT device_segment, variant, ROUND(100.0 * SUM(converted) / COUNT(*), 2) AS rate
    FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
    GROUP BY device_segment, variant
""")}
assert by_dev[("Desktop", "Old_Checkout")] == 40.0
assert by_dev[("Desktop", "New_Checkout")] == 45.0
assert by_dev[("Mobile", "Old_Checkout")] == 15.0
assert by_dev[("Mobile", "New_Checkout")] == 20.0

mix_adj = {r["variant"]: r["rate"] for r in query_json("""
    WITH w AS (
        SELECT device_segment, COUNT(*) * 1.0 / SUM(COUNT(*)) OVER () AS wt
        FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
        GROUP BY device_segment
    ),
    r AS (
        SELECT variant, device_segment, AVG(converted) AS rate
        FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
        GROUP BY variant, device_segment
    )
    SELECT r.variant, ROUND(100.0 * SUM(r.rate * w.wt), 2) AS rate
    FROM r JOIN w ON w.device_segment = r.device_segment
    GROUP BY r.variant
""")}
assert mix_adj == {"Old_Checkout": 27.5, "New_Checkout": 32.5}, f"Mix-adjusted mismatch: {mix_adj}"

print("ALL CHECKS PASSED: Lesson 27 distributions (mean $253.74 vs median $70.50, 3.60x skew), segment symmetry (Consumer 1.00x), and Simpson's Paradox (+5.00 pp in both segments, -10.00 pp naive, +5.00 pp mix-adjusted) verified!")
