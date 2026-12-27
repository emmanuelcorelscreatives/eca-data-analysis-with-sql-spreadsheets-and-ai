#!/usr/bin/env python3
import subprocess

def psql_val(sql):
    out = subprocess.check_output(
        ["psql", "-d", "harbormart", "-t", "-A", "-F", "|", "-c", sql],
        text=True,
    ).strip()
    return [line.split("|") for line in out.splitlines() if line.strip()]

# 1. Cohort grain trap: Oct naive=83 vs true=55
r1 = psql_val("""
WITH fm AS (SELECT oc.customer_id, MIN(o.order_month) AS cm FROM lesson24.orders o JOIN lesson24.order_customers oc ON oc.order_id = o.order_id GROUP BY 1)
SELECT fm.cm, COUNT(*), COUNT(DISTINCT oc.customer_id)
FROM lesson24.orders o JOIN lesson24.order_customers oc ON oc.order_id = o.order_id JOIN fm ON fm.customer_id = oc.customer_id
WHERE o.order_month = fm.cm AND fm.cm = '2026-10' GROUP BY 1;
""")
assert r1[0] == ["2026-10", "83", "55"], f"Cohort grain check failed: {r1}"

# 2. Retention matrix: Oct M1 = 50.91%, Nov M1 = 50.00%
r2 = psql_val("""
WITH cm AS (
    SELECT DISTINCT oc.customer_id, o.order_month,
           (SPLIT_PART(o.order_month, '-', 1)::int * 12 + SPLIT_PART(o.order_month, '-', 2)::int) AS ym
    FROM lesson24.orders o JOIN lesson24.order_customers oc ON oc.order_id = o.order_id
),
fm AS (SELECT customer_id, MIN(order_month) AS coh, MIN(ym) AS cym FROM cm GROUP BY 1),
ca AS (SELECT fm.coh, (cm.ym - fm.cym) AS off, COUNT(DISTINCT cm.customer_id) AS act FROM cm JOIN fm ON fm.customer_id = cm.customer_id GROUP BY 1, 2),
rp AS (SELECT coh, off, ROUND(100.0 * act / FIRST_VALUE(act) OVER (PARTITION BY coh ORDER BY off), 2) AS pct FROM ca)
SELECT coh, off, pct FROM rp WHERE (coh = '2026-10' AND off = 1) OR (coh = '2026-11' AND off = 1) ORDER BY coh;
""")
assert r2 == [["2026-10", "1", "50.91"], ["2026-11", "1", "50.00"]], f"Retention check failed: {r2}"

# 3. Executive pack validation: 249 orders, 110 customers, $45,095.24 rev, $25,136.24 margin, $0.00 variance
r3 = psql_val("""
SELECT COUNT(*),
       (SELECT COUNT(DISTINCT customer_id) FROM lesson24.order_customers),
       ROUND(SUM(o.net_amount), 2),
       ROUND(SUM(o.net_amount - o.units * p.unit_cost), 2),
       ROUND(SUM(o.net_amount) - 45095.24, 2),
       ROUND(SUM(o.net_amount - o.units * p.unit_cost) - 25136.24, 2)
FROM lesson24.orders o JOIN lesson24.products p ON p.sku_id = o.sku_id;
""")
assert r3[0] == ["249", "110", "45095.24", "25136.24", "0.00", "0.00"], f"Pack validation failed: {r3}"

# 4. Project 2 Solution reconciles segment totals to $45,095.24 & $25,136.24
r4 = psql_val("""
WITH e AS (
    SELECT oc.segment, o.net_amount, (o.net_amount - o.units * p.unit_cost) AS gm
    FROM lesson24.orders o JOIN lesson24.products p ON p.sku_id = o.sku_id JOIN lesson24.order_customers oc ON oc.order_id = o.order_id
)
SELECT COUNT(DISTINCT segment), ROUND(SUM(net_amount), 2), ROUND(SUM(gm), 2) FROM e;
""")
assert r4[0] == ["2", "45095.24", "25136.24"], f"Solution reconciliation failed: {r4}"

# 5. DuckDB 2.0.1 LTS parity
duck = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c", ".read sql/03_duckdb_parity_check.sql"],
    text=True,
).strip().splitlines()[-1].split(",")
assert duck == ["249", "110", "50.91", "45095.24", "25136.24", "0.0", "0.0"], f"DuckDB parity failed: {duck}"

print("ALL LESSON 24 (PROJECT 2) VERIFICATION CHECKS PASSED!")
print("  Cohort grain fix: Oct 2026 naive 83 rows -> true 55 unique customers (110 total customers)")
print("  Retention curves: Oct M1=50.91% (28/55), M2=36.36% (20/55) | Nov M1=50.00% (16/32)")
print("  Margin pack: $45,095.24 rev | $19,959.00 COGS | $25,136.24 gross margin (55.74%) | $0.00 variance")
print("  DuckDB 2.0.1 LTS parity variance: $0.00 revenue, $0.00 margin")
