-- DuckDB 2.0.1: Data-type traps (leading zeros, FLOAT vs DECIMAL, grain check)

-- 1. Storing SKU/ZIP codes as INTEGER strips leading zeros; VARCHAR preserves them
SELECT 'STORED_AS_INTEGER' AS mode,
       MIN(sku_code::INTEGER)::VARCHAR AS min_sku,
       MAX(sku_code::INTEGER)::VARCHAR AS max_sku
FROM read_csv('data/lesson02/l02_order_items.csv', types={'sku_code': 'VARCHAR'})
UNION ALL
SELECT 'STORED_AS_VARCHAR' AS mode,
       MIN(sku_code) AS min_sku,
       MAX(sku_code) AS max_sku
FROM read_csv('data/lesson02/l02_order_items.csv', types={'sku_code': 'VARCHAR'});

-- 2. Binary FLOAT rounding drift vs exact DECIMAL(12,2)
SELECT 0.1::DOUBLE + 0.2::DOUBLE                                     AS float_sum,
       (0.1::DOUBLE + 0.2::DOUBLE) = 0.3::DOUBLE                     AS float_equals_030,
       0.1::DECIMAL(12,2) + 0.2::DECIMAL(12,2)                       AS decimal_sum,
       (0.1::DECIMAL(12,2) + 0.2::DECIMAL(12,2)) = 0.30::DECIMAL(12,2) AS decimal_equals_030;

-- 3. Three-line Production Reality Check (row count, distinct key, control total)
SELECT COUNT(*)                 AS row_count,
       COUNT(DISTINCT order_id) AS distinct_orders,
       SUM(order_total)         AS control_total
FROM read_csv('data/lesson02/l02_orders.csv', types={'order_total': 'DECIMAL(12,2)'});
