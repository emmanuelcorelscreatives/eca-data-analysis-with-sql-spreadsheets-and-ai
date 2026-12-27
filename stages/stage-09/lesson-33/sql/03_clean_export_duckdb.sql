-- Lesson 33: the same CLEAN export contract from DuckDB 2.0 LTS, as CSV and as typed Parquet.
-- CSV options: HEADER writes the stable header row, DELIMITER ',' fixes the separator,
-- DATEFORMAT '%Y-%m-%d' forces ISO 8601 dates.
COPY (
    SELECT order_id,
           order_date,
           region,
           channel,
           category,
           units_sold,
           CAST(net_revenue  AS DECIMAL(12, 2)) AS net_revenue,
           CAST(gross_margin AS DECIMAL(12, 2)) AS gross_margin
    FROM read_csv('data/harbormart_q1_2027_orders.csv', header = true)
    ORDER BY order_id
) TO 'exports/harbormart_orders_clean_duckdb.csv' (FORMAT csv, HEADER, DELIMITER ',', DATEFORMAT '%Y-%m-%d');

-- Parquet keeps the column types inside the file, so a reload never has to guess them.
COPY (
    SELECT order_id,
           order_date,
           region,
           channel,
           category,
           units_sold,
           CAST(net_revenue  AS DECIMAL(12, 2)) AS net_revenue,
           CAST(gross_margin AS DECIMAL(12, 2)) AS gross_margin
    FROM read_csv('data/harbormart_q1_2027_orders.csv', header = true)
    ORDER BY order_id
) TO 'exports/harbormart_orders_clean.parquet' (FORMAT parquet);

DESCRIBE SELECT * FROM 'exports/harbormart_orders_clean.parquet';
