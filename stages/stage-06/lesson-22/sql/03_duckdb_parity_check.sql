-- Stage 6, Lesson 22: DuckDB 2.0.1 LTS Parity Check (OVER, ROW_NUMBER, RANK, DENSE_RANK)
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l22.csv');

WITH windowed AS (
    SELECT
        order_id,
        net_amount,
        SUM(net_amount) OVER () AS company_rev
    FROM orders
),
ties AS (
    SELECT
        order_id,
        RANK() OVER (ORDER BY net_amount DESC) AS rnk,
        DENSE_RANK() OVER (ORDER BY net_amount DESC) AS drnk
    FROM orders
    WHERE category = 'Home Goods' AND channel = 'Store'
),
top2 AS (
    SELECT category, sku_id, sku_rev,
           ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id) AS rn
    FROM (SELECT category, sku_id, ROUND(SUM(net_amount), 2) AS sku_rev FROM orders GROUP BY 1, 2)
)
SELECT
    (SELECT COUNT(*) FROM windowed) AS rows_preserved,
    (SELECT ROUND(SUM(net_amount), 2) FROM windowed) AS control_total_rev,
    (SELECT rnk FROM ties WHERE order_id = 'HM-7210') AS hm7210_rank,
    (SELECT drnk FROM ties WHERE order_id = 'HM-7210') AS hm7210_dense_rank,
    (SELECT COUNT(*) FROM top2 WHERE rn <= 2) AS top2_rows,
    ROUND((SELECT SUM(net_amount) FROM windowed) - 45095.24, 2) AS rev_variance;
