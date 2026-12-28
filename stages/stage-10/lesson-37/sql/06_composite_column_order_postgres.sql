-- Lesson 37: composite indexes and why the leading column matters.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_region_date_idx ON orders (region, order_date);
CREATE INDEX IF NOT EXISTS orders_date_region_idx ON orders (order_date, region);
ANALYZE orders;

\echo === region and date: leading column region ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT count(*)
FROM orders
WHERE region = 'East' AND order_date >= DATE '2027-06-01';

\echo === date only: leading column order_date ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT count(*)
FROM orders
WHERE order_date = DATE '2027-03-15';
