-- Lesson 37: a covering index. INCLUDE stores order_id and net_revenue in the index,
-- so the query can be answered without visiting the heap when the visibility map is current.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_status_cover_idx ON orders (status) INCLUDE (order_id, net_revenue);
VACUUM orders;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'returned';
