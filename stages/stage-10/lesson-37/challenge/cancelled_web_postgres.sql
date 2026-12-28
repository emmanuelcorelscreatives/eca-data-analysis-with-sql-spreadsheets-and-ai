-- Lesson 37 challenge starter: cancelled Web orders, before a composite index.
SET max_parallel_workers_per_gather = 0;

EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'cancelled' AND channel = 'Web';
