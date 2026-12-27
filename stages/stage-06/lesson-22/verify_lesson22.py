#!/usr/bin/env python3
import subprocess

def psql_val(sql):
    out = subprocess.check_output(
        ["psql", "-d", "harbormart", "-t", "-A", "-F", "|", "-c", sql],
        text=True,
    ).strip()
    return [line.split("|") for line in out.splitlines() if line.strip()]

# 1. OVER () preserves all 249 rows and $45,095.24
r1 = psql_val("""
WITH w AS (
    SELECT net_amount, ROUND(SUM(net_amount) OVER (), 2) AS company_rev,
           100.0 * net_amount / SUM(net_amount) OVER () AS pct
    FROM lesson22.orders
)
SELECT COUNT(*), ROUND(SUM(net_amount), 2), MAX(company_rev), ROUND(SUM(pct), 2) FROM w;
""")
assert r1[0] == ["249", "45095.24", "45095.24", "100.00"], f"OVER() mismatch: {r1}"

# 2. Tie handling on Home Goods / Store (HM-7010 & HM-7175 tie at $221.40; HM-7210 is rn=6, rnk=6, drnk=5)
r2 = psql_val("""
WITH t AS (
    SELECT order_id, net_amount,
           ROW_NUMBER() OVER (ORDER BY net_amount DESC, order_id) AS rn,
           RANK() OVER (ORDER BY net_amount DESC) AS rnk,
           DENSE_RANK() OVER (ORDER BY net_amount DESC) AS drnk
    FROM lesson22.orders
    WHERE category = 'Home Goods' AND channel = 'Store'
)
SELECT order_id, net_amount, rn, rnk, drnk FROM t WHERE order_id IN ('HM-7010', 'HM-7175', 'HM-7210') ORDER BY rn;
""")
assert r2 == [
    ["HM-7010", "221.40", "4", "4", "4"],
    ["HM-7175", "221.40", "5", "4", "4"],
    ["HM-7210", "199.00", "6", "6", "5"],
], f"Tie ranking mismatch: {r2}"

# 3. Top-2 SKUs per category = 10 rows across 5 categories
r3 = psql_val("""
WITH sc AS (SELECT category, sku_id, ROUND(SUM(net_amount), 2) AS sku_rev FROM lesson22.orders GROUP BY 1, 2),
rk AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id) AS rn FROM sc)
SELECT COUNT(*), COUNT(DISTINCT category) FROM rk WHERE rn <= 2;
""")
assert r3[0] == ["10", "5"], f"Top-2 mismatch: {r3}"

# 4. Challenge: 5 #1 SKUs, SUM(cat_rev) = $45,095.24
r4 = psql_val("""
WITH sc AS (SELECT category, sku_id, ROUND(SUM(net_amount), 2) AS sku_rev FROM lesson22.orders GROUP BY 1, 2),
rk AS (SELECT *, ROUND(SUM(sku_rev) OVER (PARTITION BY category), 2) AS cat_rev,
              ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id) AS rn FROM sc)
SELECT COUNT(*), ROUND(SUM(cat_rev), 2) FROM rk WHERE rn = 1;
""")
assert r4[0] == ["5", "45095.24"], f"Challenge mismatch: {r4}"

# 5. DuckDB 2.0.1 LTS parity
duck = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c", ".read sql/03_duckdb_parity_check.sql"],
    text=True,
).strip().splitlines()[-1].split(",")
assert duck == ["249", "45095.24", "6", "5", "10", "0.0"], f"DuckDB parity mismatch: {duck}"

print("ALL LESSON 22 VERIFICATION CHECKS PASSED!")
print("  OVER() preserves 249 rows / $45,095.24 / 100.00% share ($0.00 variance)")
print("  Tie demo (Home Goods Store): HM-7010 & HM-7175 tie at $221.40 -> HM-7210 is rn=6, RANK=6, DENSE_RANK=5")
print("  Top-2 SKUs per Category: 10 rows across 5 categories")
print("  Challenge (#1 SKU per category): 5 leaders, SUM(cat_rev) = $45,095.24")
print("  DuckDB 2.0.1 LTS parity variance: $0.00")
