-- Lesson 37: a moderately selective filter. The planner builds a bitmap of matching rows,
-- then visits the heap in page order. region = East is 200,000 of 800,000 rows.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_region_idx ON orders (region);
ANALYZE orders;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id
FROM orders
WHERE region = 'East';
