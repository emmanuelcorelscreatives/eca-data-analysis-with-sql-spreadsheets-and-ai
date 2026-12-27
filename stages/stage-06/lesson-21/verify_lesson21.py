#!/usr/bin/env python3
import subprocess

def psql_val(sql):
    out = subprocess.check_output(
        ["psql", "-d", "harbormart", "-t", "-A", "-F", "|", "-c", sql],
        text=True,
    ).strip()
    return [line.split("|") for line in out.splitlines() if line.strip()]

# 1. NOT IN NULL trap returns 0 rows vs NOT EXISTS returns 10
r_notin = psql_val("SELECT COUNT(*) FROM lesson21.regions r WHERE r.region NOT IN (SELECT o.region FROM lesson21.orders o WHERE o.channel = 'Online');")
assert r_notin[0] == ["0"], f"Expected NOT IN NULL trap = 0, got {r_notin}"

r_notexists = psql_val("SELECT COUNT(*), ROUND(SUM(o.net_amount), 2) FROM lesson21.orders o WHERE NOT EXISTS (SELECT 1 FROM lesson21.regions r WHERE r.region = o.region);")
assert r_notexists[0] == ["10", "796.73"], f"NOT EXISTS mismatch: {r_notexists}"

# 2. EXISTS multi-parcel orders (zero fan-out)
r_exists = psql_val("SELECT COUNT(*), ROUND(SUM(o.net_amount), 2) FROM lesson21.orders o WHERE EXISTS (SELECT 1 FROM lesson21.shipments s WHERE s.order_id = o.order_id AND s.parcel_no > 1);")
assert r_exists[0] == ["24", "19199.55"], f"EXISTS mismatch: {r_exists}"

# 3. UNION vs UNION ALL
r_union = psql_val("""
SELECT 'UNION', COUNT(*), ROUND(SUM(net_amount), 2) FROM (
    SELECT channel, net_amount FROM lesson21.orders WHERE channel = 'Online'
    UNION
    SELECT channel, net_amount FROM lesson21.orders WHERE channel <> 'Online'
) u
UNION ALL
SELECT 'UNION ALL', COUNT(*), ROUND(SUM(net_amount), 2) FROM (
    SELECT channel, net_amount FROM lesson21.orders WHERE channel = 'Online'
    UNION ALL
    SELECT channel, net_amount FROM lesson21.orders WHERE channel <> 'Online'
) ua;
""")
assert r_union[0] == ["UNION", "222", "41947.29"], f"UNION mismatch: {r_union}"
assert r_union[1] == ["UNION ALL", "249", "45095.24"], f"UNION ALL mismatch: {r_union}"

# 4. Reusable View lesson21.v_orders_reconciled
r_view = psql_val("SELECT COUNT(*), ROUND(SUM(net_amount), 2), SUM(parcel_count), ROUND(SUM(total_shipping_cost), 2) FROM lesson21.v_orders_reconciled;")
assert r_view[0] == ["249", "45095.24", "277", "2818.00"], f"View mismatch: {r_view}"

# 5. Challenge solution totals
r_chal = psql_val("""
WITH seg AS (
    SELECT 'Multi-Parcel Orders' AS segment, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS rev, ROUND(SUM(total_shipping_cost), 2) AS ship
    FROM lesson21.v_orders_reconciled WHERE parcel_count > 1
    UNION ALL
    SELECT 'Single-Parcel Orders', COUNT(*), ROUND(SUM(net_amount), 2), ROUND(SUM(total_shipping_cost), 2)
    FROM lesson21.v_orders_reconciled WHERE parcel_count = 1
)
SELECT SUM(orders), ROUND(SUM(rev), 2), ROUND(SUM(ship), 2) FROM seg;
""")
assert r_chal[0] == ["249", "45095.24", "2818.00"], f"Challenge mismatch: {r_chal}"

# 6. DuckDB 2.0.1 LTS parity
duck = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c", ".read sql/03_duckdb_parity_check.sql"],
    text=True,
).strip().splitlines()[-1].split(",")
assert duck == ["249", "45095.24", "24", "10", "0.0"], f"DuckDB parity mismatch: {duck}"

print("ALL LESSON 21 VERIFICATION CHECKS PASSED!")
print("  NOT IN NULL trap: 0 rows | NOT EXISTS fix: 10 unmatched orders ($796.73)")
print("  EXISTS multi-parcel orders: 24 orders ($19,199.55) with zero fan-out")
print("  UNION drops 27 rows (222 / $41,947.29) | UNION ALL preserves 249 / $45,095.24")
print("  Reusable View v_orders_reconciled: 249 orders / $45,095.24 / 277 parcels / $2,818.00")
print("  Challenge scorecard (Multi 24 + Single 225): 249 orders / $45,095.24 / $2,818.00")
print("  DuckDB 2.0.1 LTS parity variance: $0.00")
