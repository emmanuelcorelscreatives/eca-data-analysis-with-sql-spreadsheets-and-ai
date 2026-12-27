SET search_path TO lesson20, public;

WITH ship_per_order AS (
    SELECT
        order_id,
        COUNT(*) AS parcel_count,
        ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM shipments
    GROUP BY order_id
),
promo_per_sku AS (
    SELECT
        sku_id,
        COUNT(*) AS promo_count
    FROM sku_promotions
    GROUP BY sku_id
)
SELECT
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    COUNT(*) AS orders,
    ROUND(SUM(o.net_amount), 2) AS net_revenue,
    SUM(COALESCE(s.parcel_count, 0)) AS total_parcels,
    ROUND(SUM(COALESCE(s.total_shipping_cost, 0)), 2) AS shipping_cost,
    COUNT(*) FILTER (WHERE p.promo_count > 0) AS promo_orders
FROM orders o
LEFT JOIN regions r ON o.region = r.region
LEFT JOIN ship_per_order s ON o.order_id = s.order_id
LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id
GROUP BY 1
ORDER BY net_revenue DESC;
