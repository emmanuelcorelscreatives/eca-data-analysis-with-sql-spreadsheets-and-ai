-- Data Analysis 2027 · Stage 5, Lesson 20
-- Fixing 1:N & M:N Fan-Outs by Pre-Aggregating Child Tables Before Joining

-- 1. FIX 1:N SHIPMENT FAN-OUT (collapse shipments to 1 row per order_id first)
WITH ship_per_order AS (
    SELECT
        order_id,
        COUNT(*) AS parcel_count,
        ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson20.shipments
    GROUP BY order_id
)
SELECT
    COUNT(*) AS joined_rows,
    COUNT(DISTINCT o.order_id) AS distinct_orders,
    ROUND(SUM(o.net_amount), 2) AS reconciled_rev,
    ROUND(SUM(s.parcel_count), 0) AS total_parcels,
    ROUND(SUM(s.total_shipping_cost), 2) AS total_shipping_cost,
    ROUND(SUM(o.net_amount) - (SELECT SUM(net_amount) FROM lesson20.orders), 2) AS rev_variance
FROM lesson20.orders o
LEFT JOIN ship_per_order s ON o.order_id = s.order_id;

-- 2. FIX M:N PROMOTION FAN-OUT (collapse sku_promotions to 1 row per sku_id first)
WITH promo_per_sku AS (
    SELECT
        sku_id,
        COUNT(*) AS promo_count,
        string_agg(promo_name, ', ' ORDER BY promo_id) AS promo_names
    FROM lesson20.sku_promotions
    GROUP BY sku_id
)
SELECT
    COUNT(*) AS promo_orders_rows,
    COUNT(DISTINCT o.order_id) AS distinct_promo_orders,
    ROUND(SUM(o.net_amount), 2) AS reconciled_promo_rev,
    ROUND(SUM(o.net_amount) - (
        SELECT SUM(net_amount) FROM lesson20.orders
        WHERE sku_id IN (SELECT DISTINCT sku_id FROM lesson20.sku_promotions)
    ), 2) AS promo_rev_variance
FROM lesson20.orders o
INNER JOIN promo_per_sku p ON o.sku_id = p.sku_id;

-- 3. COMBINED MULTI-TABLE EXECUTIVE CHANNEL REPORT (1:1 grain preserved across 4 tables)
WITH ship_per_order AS (
    SELECT
        order_id,
        COUNT(*) AS parcel_count,
        ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM lesson20.shipments
    GROUP BY order_id
),
promo_per_sku AS (
    SELECT
        sku_id,
        COUNT(*) AS promo_count
    FROM lesson20.sku_promotions
    GROUP BY sku_id
),
channel_report AS (
    SELECT
        o.channel,
        COUNT(*) AS orders,
        ROUND(SUM(o.net_amount), 2) AS net_revenue,
        SUM(COALESCE(s.parcel_count, 0)) AS total_parcels,
        ROUND(SUM(COALESCE(s.total_shipping_cost, 0)), 2) AS shipping_cost,
        COUNT(*) FILTER (WHERE p.promo_count > 0) AS promo_eligible_orders
    FROM lesson20.orders o
    LEFT JOIN lesson20.regions r ON o.region = r.region
    LEFT JOIN ship_per_order s ON o.order_id = s.order_id
    LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
    GROUP BY o.channel
)
SELECT * FROM channel_report ORDER BY net_revenue DESC;

-- 4. AUTOMATED CONTROL-TOTAL RECONCILIATION CHECK
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, SUM(shipping_cost) AS total_shipping_cost
    FROM lesson20.shipments GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count
    FROM lesson20.sku_promotions GROUP BY sku_id
),
joined_fact AS (
    SELECT
        o.order_id,
        o.net_amount,
        COALESCE(s.parcel_count, 0) AS parcel_count,
        COALESCE(s.total_shipping_cost, 0) AS total_shipping_cost
    FROM lesson20.orders o
    LEFT JOIN lesson20.regions r ON o.region = r.region
    LEFT JOIN ship_per_order s ON o.order_id = s.order_id
    LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
)
SELECT
    (SELECT COUNT(*) FROM lesson20.orders) AS baseline_orders,
    COUNT(*) AS joined_orders,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson20.orders) AS baseline_rev,
    ROUND(SUM(net_amount), 2) AS joined_rev,
    ROUND(SUM(net_amount) - (SELECT SUM(net_amount) FROM lesson20.orders), 2) AS rev_variance,
    ROUND(SUM(total_shipping_cost) - (SELECT SUM(shipping_cost) FROM lesson20.shipments), 2) AS ship_variance,
    CASE
        WHEN COUNT(*) = (SELECT COUNT(*) FROM lesson20.orders)
         AND ROUND(SUM(net_amount), 2) = (SELECT ROUND(SUM(net_amount), 2) FROM lesson20.orders)
         AND ROUND(SUM(total_shipping_cost), 2) = (SELECT ROUND(SUM(shipping_cost), 2) FROM lesson20.shipments)
        THEN 'RECONCILED_OK'
        ELSE 'RECONCILIATION_FAILED'
    END AS audit_status
FROM joined_fact;
