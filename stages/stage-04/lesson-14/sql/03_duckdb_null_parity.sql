-- Stage 4, Lesson 14: DuckDB 2.0.1 LTS Parity Check for SQL NULL & 3VL
WITH orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_l14.csv', header=true, nullstr='')
)
SELECT
    COUNT(*) AS total_orders,
    COUNT(region) AS non_null_regions,
    COUNT(*) - COUNT(region) AS null_regions,
    ROUND(SUM(net_amount), 2) AS total_rev_usd
FROM orders;

WITH orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_l14.csv', header=true, nullstr='')
)
SELECT
    COUNT(*) FILTER (WHERE region IS NULL) AS is_null_rows,
    ROUND(SUM(net_amount) FILTER (WHERE region IS NULL), 2) AS is_null_rev,
    COUNT(*) FILTER (WHERE region != 'West') AS neq_west_rows,
    ROUND(SUM(net_amount) FILTER (WHERE region != 'West'), 2) AS neq_west_rev,
    COUNT(*) FILTER (WHERE region IS DISTINCT FROM 'West') AS distinct_west_rows,
    ROUND(SUM(net_amount) FILTER (WHERE region IS DISTINCT FROM 'West'), 2) AS distinct_west_rev
FROM orders;
