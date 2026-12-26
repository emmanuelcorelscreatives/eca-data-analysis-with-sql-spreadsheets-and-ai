-- Stage 2, Lesson 8: DuckDB 2.0.1 LTS Parity Audit
-- Proves penny-exact ($0.00 variance) agreement with LibreOffice Calc XLOOKUP, SUMIFS & Dynamic Arrays

SELECT '=== 1. GRAND TOTALS & EXCEPTION COUNTS ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true)),
     sku_master AS (SELECT * FROM read_csv_auto('raw/harbormart_sku_master.csv', header=true)),
     enriched AS (
         SELECT o.*,
                COALESCE(s.sku_name, 'UNMAPPED_SKU') AS sku_name,
                COALESCE(s.unit_cost, 0.00) AS unit_cost,
                ROUND(o.units * COALESCE(s.unit_cost, 0.00), 2) AS cogs,
                ROUND(o.net_amount - (o.units * COALESCE(s.unit_cost, 0.00)), 2) AS gross_margin,
                CASE WHEN s.sku_id IS NULL THEN 'EXCEPTION_UNMAPPED' ELSE 'MAPPED' END AS mapping_flag
         FROM orders o LEFT JOIN sku_master s ON o.sku_id = s.sku_id
     )
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(net_amount), 2) AS total_revenue,
    ROUND(SUM(cogs), 2) AS total_cogs,
    ROUND(SUM(gross_margin), 2) AS total_gross_margin,
    COUNT(*) FILTER (WHERE mapping_flag = 'EXCEPTION_UNMAPPED') AS unmapped_rows,
    ROUND(SUM(net_amount) FILTER (WHERE mapping_flag = 'EXCEPTION_UNMAPPED'), 2) AS unmapped_revenue,
    COUNT(*) FILTER (WHERE net_amount >= 250) AS high_value_orders
FROM enriched;

SELECT '=== 2. REGIONAL KPI MATRIX (LEFT JOIN + GROUP BY) ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true)),
     sku_master AS (SELECT * FROM read_csv_auto('raw/harbormart_sku_master.csv', header=true)),
     store_targets AS (SELECT * FROM read_csv_auto('raw/harbormart_store_targets.csv', header=true)),
     enriched AS (
         SELECT o.*,
                ROUND(o.units * COALESCE(s.unit_cost, 0.00), 2) AS cogs,
                ROUND(o.net_amount - (o.units * COALESCE(s.unit_cost, 0.00)), 2) AS gross_margin
         FROM orders o LEFT JOIN sku_master s ON o.sku_id = s.sku_id
     )
SELECT
    e.region,
    COUNT(*) AS orders,
    ROUND(SUM(e.net_amount), 2) AS net_revenue,
    ROUND(AVG(e.net_amount), 2) AS avg_order_value,
    ROUND(SUM(e.cogs), 2) AS cogs,
    ROUND(SUM(e.gross_margin), 2) AS gross_margin,
    t.q4_revenue_target AS q4_target,
    ROUND(SUM(e.net_amount) - t.q4_revenue_target, 2) AS variance_to_target,
    ROUND(100.0 * SUM(e.net_amount) / t.q4_revenue_target, 1) AS attainment_pct
FROM enriched e
LEFT JOIN store_targets t ON e.region = t.region
GROUP BY e.region, t.q4_revenue_target
ORDER BY CASE e.region WHEN 'Unknown' THEN 2 ELSE 1 END, e.region;

SELECT '=== 3. CATEGORY x CHANNEL MATRIX (SUM FILTER WHERE) ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true))
SELECT
    category,
    ROUND(COALESCE(SUM(net_amount) FILTER (WHERE channel = 'Online'), 0), 2) AS online_rev,
    ROUND(COALESCE(SUM(net_amount) FILTER (WHERE channel = 'Store'), 0), 2) AS store_rev,
    ROUND(COALESCE(SUM(net_amount) FILTER (WHERE channel = 'B2B_Direct'), 0), 2) AS b2b_direct_rev,
    ROUND(SUM(net_amount), 2) AS category_total,
    COUNT(*) AS orders
FROM orders
GROUP BY category
ORDER BY category;

SELECT '=== 4. LIVE EXCEPTION QUEUE (UNMAPPED SKUS) ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true)),
     sku_master AS (SELECT * FROM read_csv_auto('raw/harbormart_sku_master.csv', header=true))
SELECT o.order_id, o.order_date, o.sku_id, o.region, o.category, o.units, o.net_amount
FROM orders o
LEFT JOIN sku_master s ON o.sku_id = s.sku_id
WHERE s.sku_id IS NULL
ORDER BY o.order_id;

SELECT '=== 5. TOP HIGH-VALUE ORDERS (>= $250) ===' AS section;
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l08.csv', header=true))
SELECT order_id, order_date, customer_segment, sku_id, region, category, units, net_amount, channel
FROM orders
WHERE net_amount >= 250
ORDER BY net_amount DESC, order_id;
