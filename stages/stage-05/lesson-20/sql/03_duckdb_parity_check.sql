-- Data Analysis 2027 · Stage 5, Lesson 20
-- DuckDB 2.0.1 LTS Parity Check for Pre-Aggregated Joins & Control-Total Reconciliation
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l20.csv');
CREATE OR REPLACE TABLE regions AS SELECT * FROM read_csv_auto('raw/harbormart_regions_l20.csv');
CREATE OR REPLACE TABLE shipments AS SELECT * FROM read_csv_auto('raw/harbormart_shipments_l20.csv');
CREATE OR REPLACE TABLE sku_promotions AS SELECT * FROM read_csv_auto('raw/harbormart_sku_promotions_l20.csv');

WITH ship_per_order AS (
    SELECT order_id, COUNT(*) AS parcel_count, ROUND(SUM(shipping_cost), 2) AS total_shipping_cost
    FROM shipments GROUP BY order_id
),
promo_per_sku AS (
    SELECT sku_id, COUNT(*) AS promo_count
    FROM sku_promotions GROUP BY sku_id
)
SELECT
    COUNT(*) AS joined_orders,
    ROUND(SUM(o.net_amount), 2) AS joined_rev,
    SUM(s.parcel_count) AS total_parcels,
    ROUND(SUM(s.total_shipping_cost), 2) AS total_shipping_cost,
    COUNT(*) FILTER (WHERE p.promo_count > 0) AS promo_eligible_orders,
    ROUND(SUM(o.net_amount) - (SELECT SUM(net_amount) FROM orders), 2) AS rev_variance
FROM orders o
LEFT JOIN regions r ON o.region = r.region
LEFT JOIN ship_per_order s ON o.order_id = s.order_id
LEFT JOIN promo_per_sku p ON o.sku_id = p.sku_id;
