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
    ["psql", "-d", "harbormart", "-f", "sql/01_setup_ratios_schema.sql"],
    cwd=LAB, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)

ctrl = psql("""
SELECT COUNT(*) || '|' || COUNT(*) FILTER (WHERE net_amount > 0) || '|' ||
       COUNT(*) FILTER (WHERE is_returned) || '|' || SUM(units) || '|' ||
       ROUND(SUM(net_amount), 2) || '|' || ROUND(SUM(gross_margin), 2)
FROM lesson18.orders;
""")
assert ctrl == "249|246|21|427|45095.24|25136.24", ctrl

ratios = psql("""
SELECT ROUND(100.0 * AVG(gross_margin / NULLIF(net_amount, 0)), 2) || '|' ||
       ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) || '|' ||
       ROUND(AVG(net_amount / units), 2) || '|' ||
       ROUND(SUM(net_amount) / NULLIF(SUM(units), 0), 2)
FROM lesson18.orders;
""")
assert ratios == "44.38|55.74|88.51|105.61", ratios

avg_reg = psql("""
SELECT ROUND(AVG(region_margin_pct), 2) || '|' || ROUND(100.0 * SUM(gm) / SUM(rev), 2)
FROM (
  SELECT COALESCE(region, 'Unassigned') AS region,
         SUM(net_amount) AS rev,
         SUM(gross_margin) AS gm,
         100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0) AS region_margin_pct
  FROM lesson18.orders GROUP BY 1
) s;
""")
assert avg_reg == "52.94|55.74", avg_reg

int_div = psql("""
SELECT string_agg(channel || ':' || COALESCE(v::text, 'NULL'), ';' ORDER BY paid DESC)
FROM (
  SELECT channel,
         COUNT(*) FILTER (WHERE net_amount > 0) AS paid,
         COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0) AS v
  FROM lesson18.orders GROUP BY channel
) s;
""")
assert int_div == "Online:0;Store:0;B2B_Direct:0;Direct:NULL", int_div

ret_rates = psql("""
SELECT string_agg(channel || ':' || ret_all || ':' || COALESCE(ret_paid::text, 'NULL') || ':' || COALESCE(gm_pct::text, 'NULL'), ';' ORDER BY paid DESC)
FROM (
  SELECT channel,
         COUNT(*) FILTER (WHERE net_amount > 0) AS paid,
         ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*), 0), 2) AS ret_all,
         ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS ret_paid,
         ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS gm_pct
  FROM lesson18.orders GROUP BY channel
) s;
""")
assert ret_rates == "Online:10.61:10.77:50.63;Store:6.74:6.74:51.62;B2B_Direct:3.70:3.70:64.49;Direct:0.00:NULL:NULL", ret_rates

overall_ret = psql("""
SELECT ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / COUNT(*), 2) || '|' ||
       ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / COUNT(*) FILTER (WHERE net_amount > 0), 2)
FROM lesson18.orders;
""")
assert overall_ret == "8.43|8.54", overall_ret

challenge = psql("""
SELECT string_agg(category || ':' || orders || ':' || paid_orders || ':' || returned_orders || ':' || revenue || ':' || weighted_margin_pct || ':' || paid_return_rate_pct, ';' ORDER BY revenue DESC)
FROM (
  SELECT category,
         COUNT(*) AS orders,
         COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
         COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
         ROUND(SUM(net_amount), 2) AS revenue,
         ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS weighted_margin_pct,
         ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS paid_return_rate_pct
  FROM lesson18.orders
  GROUP BY category
) s;
""")
assert challenge == "Electronics:51:48:3:13875.17:52.57:6.25;Office:69:69:8:13727.25:52.39:11.59;Home Goods:60:60:4:8307.99:67.84:6.67;Apparel:63:63:6:6554.83:53.04:9.52;Smart Home:6:6:0:2630.00:58.44:0.00", challenge

d = duck("""
SELECT ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS gm,
       ROUND(SUM(net_amount) / NULLIF(SUM(units), 0), 2) AS asp,
       ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS ret
FROM read_csv_auto('raw/harbormart_orders_l18.csv', header=true);
""")
assert d.splitlines()[-1] == "55.74,105.61,8.54", d

print("ALL LESSON 18 VERIFICATION CHECKS PASSED!")
print("  PG19 Schema: 249 orders (246 paid, 21 returned, 427 units), rev $45,095.24, GM $25,136.24")
print("  Weighted GM%: 55.74% (vs wrong AVG of order GM% 44.38% and wrong AVG of region GM% 52.94%)")
print("  Weighted ASP: $105.61 (vs wrong AVG of unit prices $88.51)")
print("  Return rate: 8.54% paid (21/246) vs 8.43% all-order (21/249); Online 10.77%, Store 6.74%, B2B_Direct 3.70%, Direct NULL")
print("  Challenge: Electronics 52.57%/6.25% | Office 52.39%/11.59% | Home Goods 67.84%/6.67% | Apparel 53.04%/9.52% | Smart Home 58.44%/0.00%")
print("  DuckDB 2.0.1 LTS parity variance $0.00 / 0.00%")
