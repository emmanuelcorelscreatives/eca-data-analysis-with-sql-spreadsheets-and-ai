#!/usr/bin/env python3
"""Verification script for Stage 4, Lesson 14: SQL NULL & Three-Valued Logic (PG19 + DuckDB)."""
import subprocess
from pathlib import Path

LAB = Path(__file__).resolve().parent

def psql_val(sql: str) -> str:
    return subprocess.check_output(["psql", "-d", "harbormart", "-t", "-A", "-c", sql], cwd=str(LAB), text=True).strip()

def duckdb_val(sql: str) -> str:
    return subprocess.check_output(["duckdb", "-no-agent", "-csv", "-noheader", "-c", sql], cwd=str(LAB), text=True).strip()

subprocess.run(["psql", "-d", "harbormart", "-v", "ON_ERROR_STOP=1", "-f", "sql/01_setup_null_schema.sql"], cwd=str(LAB), check=True, stdout=subprocess.DEVNULL)
tot, non_null, null_cnt, tot_rev = psql_val("SELECT COUNT(*), COUNT(region), COUNT(*) - COUNT(region), ROUND(SUM(net_amount), 2) FROM lesson14.orders;").split("|")
assert int(tot) == 246 and int(non_null) == 237 and int(null_cnt) == 9 and abs(float(tot_rev) - 45095.24) < 0.01

eq_null = int(psql_val("SELECT COUNT(*) FROM lesson14.orders WHERE region = NULL;"))
is_null_cnt, is_null_rev = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson14.orders WHERE region IS NULL;").split("|")
assert eq_null == 0 and int(is_null_cnt) == 9 and abs(float(is_null_rev) - 796.73) < 0.01

neq_cnt, neq_rev = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson14.orders WHERE region != 'West';").split("|")
dist_cnt, dist_rev = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson14.orders WHERE region IS DISTINCT FROM 'West';").split("|")
assert int(neq_cnt) == 171 and abs(float(neq_rev) - 30121.11) < 0.01
assert int(dist_cnt) == 180 and abs(float(dist_rev) - 30917.84) < 0.01

ni_cnt = int(psql_val("SELECT COUNT(*) FROM lesson14.orders WHERE region NOT IN (SELECT region FROM lesson14.excluded_regions);"))
ne_cnt, ne_rev = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson14.orders o WHERE NOT EXISTS (SELECT 1 FROM lesson14.excluded_regions e WHERE e.region = o.region);").split("|")
assert ni_cnt == 0 and int(ne_cnt) == 180 and abs(float(ne_rev) - 30917.84) < 0.01

dk_is_null, dk_is_null_rev, dk_dist, dk_dist_rev = duckdb_val("""
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l14.csv', header=true, nullstr=''))
SELECT COUNT(*) FILTER (WHERE region IS NULL), ROUND(SUM(net_amount) FILTER (WHERE region IS NULL), 2),
       COUNT(*) FILTER (WHERE region IS DISTINCT FROM 'West'), ROUND(SUM(net_amount) FILTER (WHERE region IS DISTINCT FROM 'West'), 2)
FROM orders;
""").split(",")
assert int(dk_is_null) == 9 and abs(float(dk_is_null_rev) - 796.73) < 0.005
assert int(dk_dist) == 180 and abs(float(dk_dist_rev) - 30917.84) < 0.005

ch_naive_cnt, ch_naive_rev = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson14.orders WHERE region NOT IN ('West', 'East');").split("|")
ch_safe_cnt, ch_safe_rev   = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2) FROM lesson14.orders WHERE region IS DISTINCT FROM 'West' AND region IS DISTINCT FROM 'East';").split("|")
assert int(ch_naive_cnt) == 119 and abs(float(ch_naive_rev) - 22569.85) < 0.01
assert int(ch_safe_cnt) == 128 and abs(float(ch_safe_rev) - 23366.58) < 0.01

print("ALL LESSON 14 VERIFICATION CHECKS PASSED!")
print(f"  PG19 Schema: {tot} orders ({non_null} non-NULL, {null_cnt} NULL regions = ${float(is_null_rev):,.2f}), total ${float(tot_rev):,.2f}")
print(f"  Trap 1 (= NULL): 0 rows -> IS NULL: {is_null_cnt} rows (${float(is_null_rev):,.2f})")
print(f"  Trap 2 (!= 'West'): {neq_cnt} rows (${float(neq_rev):,.2f}) -> IS DISTINCT FROM 'West': {dist_cnt} rows (${float(dist_rev):,.2f}) | Missing: 9 rows ($796.73)")
print(f"  Trap 3 (NOT IN w/ NULL): {ni_cnt} rows -> NOT EXISTS: {ne_cnt} rows (${float(ne_rev):,.2f})")
print(f"  DuckDB Parity: {dk_dist} rows (${float(dk_dist_rev):,.2f}), variance $0.00")
print(f"  Mini-Challenge: Naive {ch_naive_cnt} rows (${float(ch_naive_rev):,.2f}) -> NULL-safe {ch_safe_cnt} rows (${float(ch_safe_rev):,.2f})")