#!/usr/bin/env python3
import subprocess

def psql_val(sql):
    out = subprocess.check_output(
        ["psql", "-d", "harbormart", "-t", "-A", "-F", "|", "-c", sql],
        text=True,
    ).strip()
    return [line.split("|") for line in out.splitlines() if line.strip()]

# 1. Baseline control totals
rows = psql_val("""
SELECT (SELECT COUNT(*) FROM lesson20.orders),
       (SELECT ROUND(SUM(net_amount), 2) FROM lesson20.orders),
       (SELECT COUNT(*) FROM lesson20.shipments),
       (SELECT ROUND(SUM(shipping_cost), 2) FROM lesson20.shipments),
       (SELECT COUNT(*) FROM lesson20.sku_promotions);
""")
assert rows[0] == ["249", "45095.24", "277", "2818.00", "6"], f"Baseline mismatch: {rows}"

# 2. Pre-aggregated 1:N shipment join
rows = psql_val("""
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson20.shipments GROUP BY order_id
)
SELECT COUNT(*), COUNT(DISTINCT o.order_id), ROUND(SUM(o.net_amount), 2),
       SUM(s.parcel_count), ROUND(SUM(s.total_shipping_cost), 2)
FROM lesson20.orders o
LEFT JOIN ship_per_order s ON o.order_id = s.order_id;
""")
assert rows[0] == ["249", "249", "45095.24", "277", "2818.00"], f"1:N fix mismatch: {rows}"

# 3. Pre-aggregated M:N promotion join
rows = psql_val("""
WITH promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count FROM lesson20.sku_promotions GROUP BY sku_id
)
SELECT COUNT(*), COUNT(DISTINCT o.order_id), ROUND(SUM(o.net_amount), 2)
FROM lesson20.orders o
INNER JOIN promo_per_sku p ON o.sku_id = p.sku_id;
""")
assert rows[0] == ["94", "94", "16854.01"], f"M:N fix mismatch: {rows}"

# 4. Combined 4-table reconciliation
rows = psql_val("""
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, SUM(shipping_cost) AS total_shipping_cost
    FROM lesson20.shipments GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count FROM lesson20.sku_promotions GROUP BY sku_id
),
joined AS (
    SELECT o.order_id, o.net_amount, COALESCE(s.total_shipping_cost, 0) AS ship_cost
    FROM lesson20.orders o
    LEFT JOIN lesson20.regions r ON o.region = r.region
    LEFT JOIN ship_per_order s ON o.order_id = s.order_id
    LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
)
SELECT COUNT(*), ROUND(SUM(net_amount), 2),
       ROUND(SUM(net_amount) - (SELECT SUM(net_amount) FROM lesson20.orders), 2),
       ROUND(SUM(ship_cost) - (SELECT SUM(shipping_cost) FROM lesson20.shipments), 2)
FROM joined;
""")
assert rows[0] == ["249", "45095.24", "0.00", "0.00"], f"Reconciliation mismatch: {rows}"

# 5. Challenge solution totals
rows = psql_val("""
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson20.shipments GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count FROM lesson20.sku_promotions GROUP BY sku_id
),
mgr AS (
    SELECT COALESCE(r.region_manager, 'Unassigned') AS region_manager,
           COUNT(*) AS orders, ROUND(SUM(o.net_amount), 2) AS net_revenue,
           SUM(COALESCE(s.parcel_count, 0)) AS total_parcels,
           ROUND(SUM(COALESCE(s.total_shipping_cost, 0)), 2) AS shipping_cost,
           COUNT(*) FILTER (WHERE p.promo_count > 0) AS promo_orders
    FROM lesson20.orders o
    LEFT JOIN lesson20.regions r ON o.region = r.region
    LEFT JOIN ship_per_order s ON o.order_id = s.order_id
    LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
    GROUP BY 1
)
SELECT COUNT(*), SUM(orders), ROUND(SUM(net_revenue), 2), SUM(total_parcels),
       ROUND(SUM(shipping_cost), 2), SUM(promo_orders)
FROM mgr;
""")
assert rows[0] == ["6", "249", "45095.24", "277", "2818.00", "94"], f"Challenge mismatch: {rows}"

# 6. DuckDB 2.0.1 LTS parity
duck = subprocess.check_output(
    ["duckdb", "-no-agent", "-csv", "-noheader", "-c", ".read sql/03_duckdb_parity_check.sql"],
    text=True,
).strip().splitlines()[-1].split(",")
assert duck == ["249", "45095.24", "277", "2818.0", "94", "0.0"], f"DuckDB parity mismatch: {duck}"

print("ALL LESSON 20 VERIFICATION CHECKS PASSED!")
print("  Baseline control totals: 249 orders / $45,095.24 | 277 parcels / $2,818.00 shipping | 6 SKU promos")
print("  1:N Fix (ship_per_order CTE): 249 rows / $45,095.24 ($0.00 variance vs L19's $77,241.79 fan-out)")
print("  M:N Fix (promo_per_sku CTE): 94 rows / $16,854.01 ($0.00 variance vs L19's $29,259.29 fan-out)")
print("  Combined 4-table reconciliation: RECONCILED_OK (rev_variance=$0.00, ship_variance=$0.00)")
print("  Challenge (6 region managers): 249 orders / $45,095.24 / 277 parcels / $2,818.00 / 94 promo orders")
print("  DuckDB 2.0.1 LTS parity variance: $0.00")
