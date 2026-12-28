-- Lesson 37: the baseline plan before any secondary index exists.
-- Read the plan bottom-up: the Seq Scan runs first, then the rows flow upward.
SET max_parallel_workers_per_gather = 0;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'returned';
