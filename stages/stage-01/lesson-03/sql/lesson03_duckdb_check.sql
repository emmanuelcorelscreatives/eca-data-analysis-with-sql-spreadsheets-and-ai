-- Lesson 3 DuckDB 2.0.1 LTS: query the raw CSV directly, zero ETL
SELECT COUNT(*)                   AS order_rows,
       COUNT(DISTINCT order_id)   AS distinct_orders,
       CAST(ROUND(SUM(order_total), 2) AS DECIMAL(12,2)) AS control_total
FROM read_csv_auto('raw/orders.csv');

-- Export a clean check file into outputs/
COPY (
    SELECT channel,
           COUNT(*)                   AS orders,
           CAST(ROUND(SUM(order_total), 2) AS DECIMAL(12,2)) AS channel_revenue
    FROM read_csv_auto('raw/orders.csv')
    GROUP BY channel
    ORDER BY channel
) TO 'outputs/lesson03_channel_check.csv' (HEADER, DELIMITER ',');

COPY (
    SELECT COUNT(*) AS order_rows, CAST(ROUND(SUM(order_total), 2) AS DECIMAL(12,2)) AS control_total
    FROM read_csv_auto('raw/orders.csv')
) TO 'outputs/lesson03_control_total.parquet' (FORMAT parquet);
