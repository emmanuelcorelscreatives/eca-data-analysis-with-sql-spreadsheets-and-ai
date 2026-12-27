-- Stage 4, Lesson 13: DuckDB 2.0.1 LTS Parity Check against PostgreSQL 19
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l13.csv', header=true))
SELECT COUNT(*) AS fixed_row_count, ROUND(SUM(net_amount), 2) AS fixed_rev_usd
FROM orders
WHERE region IN ('West', 'North') AND net_amount >= 150;

WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_l13.csv', header=true))
SELECT
    order_id, order_date, region, channel, category, net_amount, gross_margin,
    ROUND(gross_margin * 100.0 / net_amount, 2) AS margin_pct
FROM orders
WHERE region IN ('West', 'North') AND net_amount >= 150
ORDER BY net_amount DESC, order_id ASC
LIMIT 5;
