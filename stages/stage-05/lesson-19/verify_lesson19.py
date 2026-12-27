#!/usr/bin/env python3
import subprocess
from pathlib import Path

LAB = Path(__file__).resolve().parent

def psql(sql):
    return subprocess.check_output(
        ["psql", "-d", "harbormart", "-At", "-F", "|", "-c", sql],
        text=True, cwd=LAB,
    ).strip()

def duck(sql):
    return subprocess.check_output(
        ["duckdb", "-no-agent", "-csv", "-c", sql],
        text=True, cwd=LAB,
    ).strip()

subprocess.check_call(
    ["psql", "-d", "harbormart", "-f", "sql/01_setup_joins_schema.sql"],
    cwd=LAB, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)

ctrl = psql("""
SELECT (SELECT COUNT(*) FROM lesson19.orders) || '|' ||
       (SELECT ROUND(SUM(net_amount), 2) FROM lesson19.orders) || '|' ||
       (SELECT COUNT(*) FROM lesson19.regions) || '|' ||
       (SELECT COUNT(*) FROM lesson19.shipments) || '|' ||
       (SELECT COUNT(*) FROM lesson19.sku_promotions);
""")
assert ctrl == "249|45095.24|5|277|6", ctrl

inner_j = psql("""
SELECT COUNT(*) || '|' || ROUND(SUM(o.net_amount), 2) || '|' || ROUND(45095.24 - SUM(o.net_amount), 2)
FROM lesson19.orders o INNER JOIN lesson19.regions r ON o.region = r.region;
""")
assert inner_j == "239|44298.51|796.73", inner_j

left_j = psql("""
SELECT COUNT(*) || '|' || ROUND(SUM(o.net_amount), 2)
FROM lesson19.orders o LEFT JOIN lesson19.regions r ON o.region = r.region;
""")
assert left_j == "249|45095.24", left_j

anti_j = psql("""
SELECT COUNT(*) || '|' || ROUND(SUM(o.net_amount), 2)
FROM lesson19.orders o LEFT JOIN lesson19.regions r ON o.region = r.region
WHERE r.region IS NULL;
""")
assert anti_j == "10|796.73", anti_j

fan1n = psql("""
SELECT COUNT(*) || '|' || COUNT(DISTINCT o.order_id) || '|' ||
       (COUNT(*) - COUNT(DISTINCT o.order_id)) || '|' ||
       ROUND(SUM(o.net_amount), 2) || '|' || ROUND(SUM(o.net_amount) - 45095.24, 2)
FROM lesson19.orders o LEFT JOIN lesson19.shipments s ON o.order_id = s.order_id;
""")
assert fan1n == "277|249|28|77241.79|32146.55", fan1n

fanmn = psql("""
SELECT COUNT(*) || '|' || COUNT(DISTINCT o.order_id) || '|' || ROUND(SUM(o.net_amount), 2) || '|' ||
       (SELECT ROUND(SUM(net_amount), 2) FROM lesson19.orders WHERE sku_id IN (SELECT DISTINCT sku_id FROM lesson19.sku_promotions))
FROM lesson19.orders o INNER JOIN lesson19.sku_promotions p ON o.sku_id = p.sku_id;
""")
assert fanmn == "143|94|29259.29|16854.01", fanmn

challenge = psql("""
SELECT string_agg(channel || ':' || joined_rows || ':' || distinct_orders || ':' || extra_fanout_rows || ':' || inflated_revenue, ';' ORDER BY extra_fanout_rows DESC, channel ASC)
FROM (
  SELECT o.channel,
         COUNT(*) AS joined_rows,
         COUNT(DISTINCT o.order_id) AS distinct_orders,
         COUNT(*) - COUNT(DISTINCT o.order_id) AS extra_fanout_rows,
         ROUND(SUM(o.net_amount), 2) AS inflated_revenue
  FROM lesson19.orders o LEFT JOIN lesson19.shipments s ON o.order_id = s.order_id
  GROUP BY o.channel
) s;
""")
assert challenge == "Online:144:132:12:21516.31;B2B_Direct:36:27:9:42655.03;Store:96:89:7:13070.45;Direct:1:1:0:0.00", challenge

d = duck("""
CREATE TABLE o AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l19.csv', header=true);
CREATE TABLE r AS SELECT * FROM read_csv_auto('raw/harbormart_regions_l19.csv', header=true);
CREATE TABLE s AS SELECT * FROM read_csv_auto('raw/harbormart_shipments_l19.csv', header=true);
SELECT (SELECT COUNT(*) FROM o INNER JOIN r ON o.region = r.region) AS ir,
       (SELECT ROUND(SUM(o.net_amount), 2) FROM o LEFT JOIN s ON o.order_id = s.order_id) AS sf;
""")
assert d.splitlines()[-1] == "239,77241.79", d

print("ALL LESSON 19 VERIFICATION CHECKS PASSED!")
print("  PG19 Schema: 249 orders ($45,095.24), 5 regions, 277 shipments, 6 SKU promos")
print("  INNER JOIN regions: 239 rows / $44,298.51 (silently drops 10 NULL-region orders = $796.73)")
print("  LEFT JOIN regions: 249 rows / $45,095.24 | Anti-join IS NULL: 10 orders / $796.73")
print("  1:N Fan-out (orders LEFT JOIN shipments): 277 rows (+28), $77,241.79 (+$32,146.55 phantom)")
print("  M:N Fan-out (orders INNER JOIN sku_promotions): 143 rows (94 distinct), $29,259.29 vs $16,854.01 true")
print("  Challenge: Online +12 | B2B_Direct +9 ($42,655.03 inflated) | Store +7 | Direct +0")
print("  DuckDB 2.0.1 LTS parity variance $0.00")
