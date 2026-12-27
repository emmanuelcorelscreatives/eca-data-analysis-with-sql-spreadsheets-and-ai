-- Lesson 33 refresh: DuckDB 2.0 LTS rebuilds the clean export from the Q1 file plus the April batch.
-- UNION ALL BY NAME stacks the two files by column name, and the same export contract applies:
-- explicit column order, DECIMAL(12,2) money, ISO dates, ORDER BY order_id.
COPY (
    SELECT order_id,
           order_date,
           region,
           channel,
           category,
           units_sold,
           CAST(net_revenue  AS DECIMAL(12, 2)) AS net_revenue,
           CAST(gross_margin AS DECIMAL(12, 2)) AS gross_margin
    FROM (
        SELECT * FROM read_csv('data/harbormart_q1_2027_orders.csv', header = true)
        UNION ALL BY NAME
        SELECT * FROM read_csv('data/harbormart_april_2027_refresh_batch.csv', header = true)
    )
    ORDER BY order_id
) TO 'exports/harbormart_orders_clean_duckdb.csv' (FORMAT csv, HEADER, DELIMITER ',', DATEFORMAT '%Y-%m-%d');

COPY (
    SELECT order_id, order_date, region, channel, category, units_sold,
           CAST(net_revenue AS DECIMAL(12, 2)) AS net_revenue,
           CAST(gross_margin AS DECIMAL(12, 2)) AS gross_margin
    FROM (
        SELECT * FROM read_csv('data/harbormart_q1_2027_orders.csv', header = true)
        UNION ALL BY NAME
        SELECT * FROM read_csv('data/harbormart_april_2027_refresh_batch.csv', header = true)
    )
    ORDER BY order_id
) TO 'exports/harbormart_orders_clean.parquet' (FORMAT parquet);
