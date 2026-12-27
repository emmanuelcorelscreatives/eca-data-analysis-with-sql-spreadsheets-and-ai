#!/usr/bin/env python3
import subprocess

def psql_val(sql):
    out = subprocess.check_output(
        ["psql", "-d", "harbormart", "-t", "-A", "-F", "|", "-c", sql],
        text=True,
    ).strip()
    return [line.split("|") for line in out.splitlines() if line.strip()]

# 1. Default RANGE vs explicit ROWS on 2026-10-01 tie (HM-7057)
r1 = psql_val("""
WITH oct AS (
    SELECT order_id,
           ROUND(SUM(net_amount) OVER (ORDER BY order_date), 2) AS range_sum,
           ROUND(SUM(net_amount) OVER (ORDER BY order_date, order_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), 2) AS rows_sum
    FROM lesson23.orders WHERE order_month = '2026-10'
)
SELECT order_id, range_sum, rows_sum FROM oct WHERE order_id = 'HM-7057';
""")
assert r1[0] == ["HM-7057", "286.45", "90.45"], f"RANGE vs ROWS mismatch: {r1}"

# 2. Monthly running total, 3M rolling avg, LAG/LEAD & NULLIF-safe MoM growth
r2 = psql_val("""
WITH m AS (SELECT order_month, ROUND(SUM(net_amount), 2) AS rev FROM lesson23.orders GROUP BY 1),
w AS (
    SELECT order_month, rev,
           ROUND(SUM(rev) OVER (ORDER BY order_month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), 2) AS rt,
           ROUND(AVG(rev) OVER (ORDER BY order_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS r3,
           ROUND(100.0 * (rev - LAG(rev) OVER (ORDER BY order_month)) / NULLIF(LAG(rev) OVER (ORDER BY order_month), 0), 2) AS mom
    FROM m
)
SELECT order_month, rt, r3, COALESCE(mom::text, 'NULL') FROM w WHERE order_month IN ('2026-12', '2027-01', '2027-03') ORDER BY order_month;
""")
assert r2 == [
    ["2026-12", "40495.24", "13498.41", "62.09"],
    ["2027-01", "45095.24", "9822.76", "-70.09"],
    ["2027-03", "45095.24", "1533.33", "NULL"],
], f"Monthly window mismatch: {r2}"

# 3. Challenge: Online running total ends at $17,823.76
r3 = psql_val("""
WITH cm AS (SELECT channel, order_month, ROUND(SUM(net_amount), 2) AS rev FROM lesson23.orders GROUP BY 1, 2),
w AS (SELECT channel, order_month, ROUND(SUM(rev) OVER (PARTITION BY channel ORDER BY order_month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), 2) AS rt FROM cm)
SELECT MAX(rt) FROM w WHERE channel = 'Online';
""")
assert r3[0] == ["17823.76"], f"Challenge mismatch: {r3}"

# 4. DuckDB 2.0.1 LTS parity
duck = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c", ".read sql/03_duckdb_parity_check.sql"],
    text=True,
).strip().splitlines()[-1].split(",")
assert duck == ["286.45", "90.45", "45095.24", "62.09", "13498.41", "0.0"], f"DuckDB parity mismatch: {duck}"

print("ALL LESSON 23 VERIFICATION CHECKS PASSED!")
print("  RANGE vs ROWS on 2026-10-01 (HM-7057): default RANGE=$286.45 vs explicit ROWS=$90.45")
print("  Monthly running total reaches exact $45,095.24 control total ($0.00 variance)")
print("  2026-12 MoM growth=+62.09% (3M rolling avg=$13,498.41) | 2027-03 NULLIF prevents /0 crash")
print("  Challenge (Online channel running total): $17,823.76")
print("  DuckDB 2.0.1 LTS parity variance: $0.00")
