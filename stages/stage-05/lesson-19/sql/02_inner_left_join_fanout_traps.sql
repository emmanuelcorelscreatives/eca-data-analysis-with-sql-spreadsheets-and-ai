-- Lesson 19: INNER JOIN, LEFT JOIN & Catching 1:N / M:N Fan-Out Traps
SET search_path TO lesson19, public;

\echo === FAILURE-FIRST 1: INNER JOIN to regions silently drops 10 NULL-region orders ===
SELECT
    COUNT(*) AS inner_join_rows,
    ROUND(SUM(o.net_amount), 2) AS inner_join_rev,
    ROUND(45095.24 - SUM(o.net_amount), 2) AS missing_rev
FROM lesson19.orders o
INNER JOIN lesson19.regions r ON o.region = r.region;

\echo === FIX 1: LEFT JOIN preserves all 249 orders and $45,095.24 ===
SELECT
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    COUNT(*) AS orders,
    ROUND(SUM(o.net_amount), 2) AS revenue
FROM lesson19.orders o
LEFT JOIN lesson19.regions r ON o.region = r.region
GROUP BY 1
ORDER BY revenue DESC;

\echo === ANTI-JOIN CHECK: Find the 10 unmatched orders with LEFT JOIN + IS NULL ===
SELECT
    COUNT(*) AS unmatched_orders,
    ROUND(SUM(o.net_amount), 2) AS unmatched_rev
FROM lesson19.orders o
LEFT JOIN lesson19.regions r ON o.region = r.region
WHERE r.region IS NULL;

\echo === FAILURE-FIRST 2: One-to-many fan-out (orders LEFT JOIN shipments) ===
SELECT
    COUNT(*) AS joined_rows,
    COUNT(DISTINCT o.order_id) AS distinct_orders,
    COUNT(*) - COUNT(DISTINCT o.order_id) AS extra_fanout_rows,
    ROUND(SUM(o.net_amount), 2) AS inflated_revenue,
    ROUND(SUM(o.net_amount) - 45095.24, 2) AS phantom_inflation
FROM lesson19.orders o
LEFT JOIN lesson19.shipments s ON o.order_id = s.order_id;

\echo === FAN-OUT DIAGNOSTIC: Which orders have multiple shipment rows? ===
SELECT
    parcel_count,
    COUNT(*) AS orders_with_count
FROM (
    SELECT order_id, COUNT(*) AS parcel_count
    FROM lesson19.shipments
    GROUP BY order_id
) s
GROUP BY parcel_count
ORDER BY parcel_count;

\echo === FAILURE-FIRST 3: Many-to-many fan-out (orders INNER JOIN sku_promotions) ===
SELECT
    COUNT(*) AS promo_joined_rows,
    COUNT(DISTINCT o.order_id) AS distinct_promo_orders,
    ROUND(SUM(o.net_amount), 2) AS inflated_promo_rev,
    (SELECT ROUND(SUM(net_amount), 2)
     FROM lesson19.orders
     WHERE sku_id IN (SELECT DISTINCT sku_id FROM lesson19.sku_promotions)) AS true_promo_rev
FROM lesson19.orders o
INNER JOIN lesson19.sku_promotions p ON o.sku_id = p.sku_id;
