-- Stage 6, Lesson 21: DuckDB 2.0.1 LTS Parity Check (CTEs, EXISTS, UNION ALL, View)
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l21.csv');
CREATE OR REPLACE TABLE regions AS SELECT * FROM read_csv_auto('raw/harbormart_regions_l21.csv');
CREATE OR REPLACE TABLE shipments AS SELECT * FROM read_csv_auto('raw/harbormart_shipments_l21.csv');
CREATE OR REPLACE TABLE sku_promotions AS SELECT * FROM read_csv_auto('raw/harbormart_sku_promotions_l21.csv');

CREATE OR REPLACE VIEW v_orders_reconciled AS
WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM shipments GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count FROM sku_promotions GROUP BY sku_id
)
SELECT
    o.order_id, o.channel,
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    o.net_amount,
    COALESCE(s.parcel_count, 0) AS parcel_count,
    COALESCE(s.total_shipping_cost, 0) AS total_shipping_cost,
    (COALESCE(p.promo_count, 0) > 0) AS is_promo_sku
FROM orders o
LEFT JOIN regions r ON o.region = r.region
LEFT JOIN ship_per_order s ON o.order_id = s.order_id
LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id;

SELECT
    (SELECT COUNT(*) FROM v_orders_reconciled) AS view_orders,
    (SELECT ROUND(SUM(net_amount), 2) FROM v_orders_reconciled) AS view_rev,
    (SELECT COUNT(*) FROM orders o WHERE EXISTS (SELECT 1 FROM shipments s WHERE s.order_id = o.order_id AND s.parcel_no > 1)) AS multi_parcel_orders,
    (SELECT COUNT(*) FROM orders o WHERE NOT EXISTS (SELECT 1 FROM regions r WHERE r.region = o.region)) AS unmatched_region_orders,
    ROUND((SELECT SUM(net_amount) FROM v_orders_reconciled) - (SELECT SUM(net_amount) FROM orders), 2) AS rev_variance;
