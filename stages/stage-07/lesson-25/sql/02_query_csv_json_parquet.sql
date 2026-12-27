-- Stage 7, Lesson 25: Querying CSV, JSON & Parquet Directly in DuckDB 2.0.1 LTS

-- 1. TYPE INFERENCE CHECK: read_csv guesses DOUBLE vs Parquet's embedded DECIMAL(10,2)
DESCRIBE SELECT order_id, order_date, units, net_amount, gross_margin
FROM read_csv('raw/harbormart_orders_l25.csv');

DESCRIBE SELECT order_id, order_date, units, net_amount, gross_margin
FROM read_parquet('raw/harbormart_orders_l25.parquet');

-- 2. EXPLICIT DECIMAL OVERRIDE + 3-FORMAT CONTROL-TOTAL PARITY
WITH three_formats AS (
    SELECT 'CSV' AS fmt, COUNT(*) AS orders,
           SUM(net_amount) AS net_rev,
           SUM(gross_margin) AS gross_margin
    FROM read_csv(
        'raw/harbormart_orders_l25.csv',
        header = true,
        types = {'net_amount': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
    )
    UNION ALL
    SELECT 'JSON', COUNT(*),
           ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))), 2),
           ROUND(SUM(CAST(gross_margin AS DECIMAL(10,2))), 2)
    FROM read_json('raw/harbormart_orders_l25.json')
    UNION ALL
    SELECT 'PARQUET', COUNT(*),
           SUM(net_amount),
           SUM(gross_margin)
    FROM read_parquet('raw/harbormart_orders_l25.parquet')
)
SELECT
    fmt,
    orders,
    net_rev,
    gross_margin,
    ROUND(net_rev - 45095.24, 2) AS rev_variance,
    ROUND(gross_margin - 25136.24, 2) AS margin_variance
FROM three_formats;

-- 3. QUERYING NESTED JSON STRUCTS DIRECTLY (shipping_meta.carrier & shipping_meta.expedited)
SELECT
    shipping_meta.carrier AS carrier,
    shipping_meta.expedited AS expedited,
    COUNT(*) AS orders,
    ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))), 2) AS net_rev
FROM read_json('raw/harbormart_orders_l25.json')
GROUP BY 1, 2
ORDER BY 1, 2;
