-- Stage 6, Lesson 21: CTEs, EXISTS/NOT EXISTS, UNION ALL vs UNION & Reusable Views

-- 1. READABLE MULTI-STEP CTE PIPELINE (linear stages instead of nested subqueries)
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson21.shipments
    GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count
    FROM lesson21.sku_promotions
    GROUP BY sku_id
),
enriched_orders AS (
    SELECT
        o.order_id,
        o.channel,
        COALESCE(r.region_manager, 'Unassigned') AS region_manager,
        o.net_amount,
        COALESCE(s.parcel_count, 0) AS parcel_count,
        COALESCE(s.total_shipping_cost, 0) AS total_shipping_cost,
        COALESCE(p.promo_count, 0) > 0 AS is_promo_sku
    FROM lesson21.orders o
    LEFT JOIN lesson21.regions r ON o.region = r.region
    LEFT JOIN ship_per_order s ON o.order_id = s.order_id
    LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
)
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(net_amount), 2) AS total_rev,
    ROUND(SUM(total_shipping_cost), 2) AS total_shipping,
    COUNT(*) FILTER (WHERE is_promo_sku) AS promo_orders
FROM enriched_orders;

-- 2A. FAILURE-FIRST: NOT IN with a NULL in the subquery returns 0 rows silently!
SELECT COUNT(*) AS broken_not_in_rows
FROM lesson21.regions r
WHERE r.region NOT IN (SELECT o.region FROM lesson21.orders o WHERE o.channel = 'Online');

-- 2B. FIX: EXISTS & NOT EXISTS (NULL-safe and zero fan-out!)
SELECT
    COUNT(*) AS multi_parcel_orders,
    ROUND(SUM(o.net_amount), 2) AS multi_parcel_rev
FROM lesson21.orders o
WHERE EXISTS (
    SELECT 1 FROM lesson21.shipments s
    WHERE s.order_id = o.order_id AND s.parcel_no > 1
);

SELECT
    COUNT(*) AS unmatched_region_orders,
    ROUND(SUM(o.net_amount), 2) AS unmatched_region_rev
FROM lesson21.orders o
WHERE NOT EXISTS (
    SELECT 1 FROM lesson21.regions r
    WHERE r.region = o.region
);

-- 3. FAILURE-FIRST: UNION silently drops duplicate (channel, net_amount) rows vs UNION ALL
SELECT 'UNION (drops dupes)' AS mode, COUNT(*) AS rows_kept, ROUND(SUM(net_amount), 2) AS total_rev
FROM (
    SELECT channel, net_amount FROM lesson21.orders WHERE channel = 'Online'
    UNION
    SELECT channel, net_amount FROM lesson21.orders WHERE channel <> 'Online'
) u
UNION ALL
SELECT 'UNION ALL (exact)' AS mode, COUNT(*) AS rows_kept, ROUND(SUM(net_amount), 2) AS total_rev
FROM (
    SELECT channel, net_amount FROM lesson21.orders WHERE channel = 'Online'
    UNION ALL
    SELECT channel, net_amount FROM lesson21.orders WHERE channel <> 'Online'
) ua;

-- 4. REUSABLE SQL VIEW: Encapsulate the reconciled order grain once
CREATE OR REPLACE VIEW lesson21.v_orders_reconciled AS
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson21.shipments
    GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count
    FROM lesson21.sku_promotions
    GROUP BY sku_id
)
SELECT
    o.order_id,
    o.order_date,
    o.order_month,
    COALESCE(o.region, 'Unassigned') AS region,
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    o.channel,
    o.category,
    o.sku_id,
    o.units,
    o.net_amount,
    o.gross_margin,
    COALESCE(s.parcel_count, 0) AS parcel_count,
    COALESCE(s.total_shipping_cost, 0) AS total_shipping_cost,
    (COALESCE(p.promo_count, 0) > 0) AS is_promo_sku
FROM lesson21.orders o
LEFT JOIN lesson21.regions r ON o.region = r.region
LEFT JOIN ship_per_order s ON o.order_id = s.order_id
LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id;

SELECT
    channel,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS net_revenue,
    SUM(parcel_count) AS parcels,
    ROUND(SUM(total_shipping_cost), 2) AS shipping_cost
FROM lesson21.v_orders_reconciled
GROUP BY channel
ORDER BY net_revenue DESC;
