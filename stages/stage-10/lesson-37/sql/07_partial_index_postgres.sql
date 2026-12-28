-- Lesson 37: a partial index stores only the returned orders.
SET max_parallel_workers_per_gather = 0;

CREATE INDEX IF NOT EXISTS orders_returned_partial_idx ON orders (order_id) WHERE status = 'returned';
ANALYZE orders;

SELECT indexname, pg_size_pretty(pg_relation_size(indexname::regclass)) AS index_size
FROM pg_indexes
WHERE tablename = 'orders'
ORDER BY indexname;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id
FROM orders
WHERE status = 'returned';
