-- DuckDB 2.0.1 LTS parity for Lesson 19
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l19.csv', header=true);
CREATE OR REPLACE TABLE regions AS SELECT * FROM read_csv_auto('raw/harbormart_regions_l19.csv', header=true);
CREATE OR REPLACE TABLE shipments AS SELECT * FROM read_csv_auto('raw/harbormart_shipments_l19.csv', header=true);
CREATE OR REPLACE TABLE sku_promotions AS SELECT * FROM read_csv_auto('raw/harbormart_sku_promotions_l19.csv', header=true);

SELECT COUNT(*) AS inner_rows, ROUND(SUM(o.net_amount), 2) AS inner_rev
FROM orders o INNER JOIN regions r ON o.region = r.region;

SELECT COUNT(*) AS left_rows, ROUND(SUM(o.net_amount), 2) AS left_rev
FROM orders o LEFT JOIN regions r ON o.region = r.region;

SELECT COUNT(*) AS ship_rows, COUNT(DISTINCT o.order_id) AS distinct_orders,
       ROUND(SUM(o.net_amount), 2) AS inflated_rev
FROM orders o LEFT JOIN shipments s ON o.order_id = s.order_id;

SELECT COUNT(*) AS promo_rows, COUNT(DISTINCT o.order_id) AS distinct_promo_orders,
       ROUND(SUM(o.net_amount), 2) AS inflated_promo_rev
FROM orders o INNER JOIN sku_promotions p ON o.sku_id = p.sku_id;
