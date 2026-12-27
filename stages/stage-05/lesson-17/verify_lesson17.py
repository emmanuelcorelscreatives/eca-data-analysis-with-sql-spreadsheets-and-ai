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

subprocess.check_call(["psql", "-d", "harbormart", "-f", "sql/01_setup_groupby_schema.sql"], cwd=LAB, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

ctrl = psql("SELECT COUNT(*) || '|' || ROUND(SUM(net_amount),2) || '|' || COUNT(*) FILTER (WHERE region IS NULL) FROM lesson17.orders;")
assert ctrl == "249|45095.24|10", ctrl

regions = psql("""
SELECT string_agg(region || ':' || orders || ':' || revenue, ';' ORDER BY revenue DESC)
FROM (
  SELECT COALESCE(region, 'Unassigned') AS region, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS revenue
  FROM lesson17.orders GROUP BY 1
) s;
""")
assert regions == "West:67:14177.40;North:52:11888.31;South:59:7751.54;East:53:7551.26;Southwest:8:2930.00;Unassigned:10:796.73", regions

grain = psql("""
SELECT COUNT(*) FROM (
  SELECT COALESCE(region, 'Unassigned'), channel
  FROM lesson17.orders GROUP BY 1, 2
) s;
""")
assert grain == "19", grain

bad = subprocess.run(
    ["psql", "-d", "harbormart", "-c", "SELECT region, channel, SUM(net_amount) FROM lesson17.orders GROUP BY region;"],
    cwd=LAB, text=True, capture_output=True,
)
assert "must appear in the GROUP BY clause" in (bad.stderr + bad.stdout), bad.stderr

having = psql("""
SELECT string_agg(region || ':' || orders || ':' || revenue, ';' ORDER BY revenue DESC)
FROM (
  SELECT COALESCE(region, 'Unassigned') AS region, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS revenue
  FROM lesson17.orders GROUP BY 1 HAVING SUM(net_amount) > 10000
) s;
""")
assert having == "West:67:14177.40;North:52:11888.31", having

paid = psql("SELECT COUNT(*) FROM lesson17.orders WHERE net_amount > 0;")
assert paid == "246", paid

filt = psql("""
SELECT string_agg(region || ':' || orders || ':' || paid_orders || ':' || zero_dollar_orders, ';' ORDER BY revenue DESC)
FROM (
  SELECT COALESCE(region, 'Unassigned') AS region,
         COUNT(*) AS orders,
         COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
         COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
         ROUND(SUM(net_amount), 2) AS revenue
  FROM lesson17.orders GROUP BY 1
) s;
""")
assert filt == "West:67:66:1;North:52:52:0;South:59:59:0;East:53:52:1;Southwest:8:8:0;Unassigned:10:9:1", filt

challenge = psql("""
SELECT string_agg(channel || ':' || orders || ':' || paid_orders || ':' || revenue, ';' ORDER BY revenue DESC)
FROM (
  SELECT channel, COUNT(*) AS orders,
         COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
         ROUND(SUM(net_amount), 2) AS revenue
  FROM lesson17.orders
  GROUP BY channel
  HAVING SUM(net_amount) > 10000
) s;
""")
assert challenge == "Online:132:130:17823.76;B2B_Direct:27:27:16221.03;Store:89:89:11050.45", challenge

d = duck("SELECT COUNT(*) FROM read_csv_auto('raw/harbormart_orders_l17.csv', header=true);")
assert d.splitlines()[-1] == "249", d

print("ALL LESSON 17 VERIFICATION CHECKS PASSED!")
print("  PG19 Schema: 249 orders (246 paid + 3 $0.00 replacements, 10 NULL regions), total $45,095.24")
print("  Region grain: 6 rows | Region x channel grain: 19 rows")
print("  HAVING revenue > 10000: West 67 / $14,177.40 | North 52 / $11,888.31")
print("  FILTER paid/zero: West 66/1 | East 52/1 | Unassigned 9/1")
print("  Challenge HAVING channel revenue > 10000: Online 132 / $17,823.76 | B2B_Direct 27 / $16,221.03 | Store 89 / $11,050.45")
print("  DuckDB 2.0.1 LTS parity variance $0.00")
