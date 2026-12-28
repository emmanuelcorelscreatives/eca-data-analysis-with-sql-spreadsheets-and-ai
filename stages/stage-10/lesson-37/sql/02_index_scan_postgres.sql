-- Lesson 37: a B-tree index on status, then the same returned-orders query.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_status_idx ON orders (status);
ANALYZE orders;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'returned';
