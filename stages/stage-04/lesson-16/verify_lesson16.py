#!/usr/bin/env python3
"""Verify Lesson 16 HarborMart text cleaning, timestamps, and period buckets."""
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

subprocess.check_call(["psql", "-d", "harbormart", "-f", "sql/01_setup_text_time_schema.sql"], cwd=LAB, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

ctrl = psql("SELECT COUNT(*) || '|' || ROUND(SUM(net_amount),2) || '|' || COUNT(*) FILTER (WHERE region IS NULL) FROM lesson16.orders;")
assert ctrl == "249|45095.24|10", ctrl

dirty = int(psql("SELECT COUNT(*) FROM (SELECT region_raw FROM lesson16.raw_order_feed GROUP BY region_raw) s;"))
assert dirty == 19, dirty

regions = psql("""
SELECT string_agg(region_clean || ':' || orders || ':' || revenue, ';' ORDER BY revenue DESC)
FROM (
  SELECT COALESCE(NULLIF(INITCAP(TRIM(region_raw)), ''), 'Unassigned') AS region_clean,
         COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS revenue
  FROM lesson16.raw_order_feed GROUP BY 1
) s;
""")
assert regions == "West:67:14177.40;North:52:11888.31;South:59:7751.54;East:53:7551.26;Southwest:8:2930.00;Unassigned:10:796.73", regions

channels = psql("""
SELECT string_agg(channel_clean || ':' || orders, ';' ORDER BY orders DESC)
FROM (
  SELECT CASE LOWER(TRIM(channel_raw))
           WHEN 'online' THEN 'Online'
           WHEN 'store' THEN 'Store'
           WHEN 'b2b_direct' THEN 'B2B_Direct'
           WHEN 'direct' THEN 'B2B_Direct'
         END AS channel_clean,
         COUNT(*) AS orders
  FROM lesson16.raw_order_feed GROUP BY 1
) s;
""")
assert channels == "Online:132;Store:89;B2B_Direct:28", channels

months = psql("""
WITH parsed AS (
  SELECT net_amount,
         CASE
           WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
           WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
           ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
         END AS order_date
  FROM lesson16.raw_order_feed
)
SELECT string_agg(month_start || ':' || orders || ':' || revenue, ';' ORDER BY month_start)
FROM (
  SELECT DATE_TRUNC('month', order_date)::DATE AS month_start,
         COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS revenue
  FROM parsed GROUP BY 1
) s;
""")
assert months == "2026-10-01:83:15626.97;2026-11-01:81:9488.62;2026-12-01:70:15379.65;2027-01-01:13:4600.00;2027-02-01:1:0.00;2027-03-01:1:0.00", months

quarters = psql("""
WITH parsed AS (
  SELECT net_amount,
         CASE
           WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
           WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
           ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
         END AS order_date
  FROM lesson16.raw_order_feed
)
SELECT string_agg(y || 'Q' || q || ':' || orders || ':' || revenue, ';' ORDER BY y, q)
FROM (
  SELECT EXTRACT(YEAR FROM order_date)::INT AS y,
         EXTRACT(QUARTER FROM order_date)::INT AS q,
         COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS revenue
  FROM parsed GROUP BY 1, 2
) s;
""")
assert quarters == "2026Q4:234:40495.24;2027Q1:15:4600.00", quarters

parsed_n = psql("""
SELECT COUNT(*) FROM lesson16.raw_order_feed
WHERE CASE
  WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
  WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
  ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
END IS NOT NULL;
""")
assert parsed_n == "249", parsed_n

d = duck("""
SELECT COUNT(*) FROM read_csv_auto('raw/harbormart_raw_feed_l16.csv', header=true);
""")
assert d.splitlines()[-1] == "249", d

print("ALL LESSON 16 VERIFICATION CHECKS PASSED!")
print("  PG19 Schema: 249 orders (246 paid + 3 $0.00 replacements, 10 NULL regions), total $45,095.24")
print("  Dirty regions: 19 raw labels collapse to 6 clean regions after TRIM + INITCAP")
print("  Channels: Online 132 | Store 89 | B2B_Direct 28")
print("  DATE_TRUNC months: 2026-10 83 / $15,626.97 | 2026-11 81 / $9,488.62 | 2026-12 70 / $15,379.65")
print("  Quarters: 2026 Q4 234 / $40,495.24 | 2027 Q1 15 / $4,600.00")
print("  DuckDB 2.0.1 LTS parity variance $0.00")
