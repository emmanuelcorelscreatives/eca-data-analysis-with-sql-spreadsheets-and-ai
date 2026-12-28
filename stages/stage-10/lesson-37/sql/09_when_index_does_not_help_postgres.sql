-- Lesson 37: cases where an index does not help.
SET max_parallel_workers_per_gather = 0;

\echo === low selectivity: completed is almost every row ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'completed';

\echo === function on the indexed column ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT count(*)
FROM orders
WHERE lower(region) = 'east';

\echo === same question written so the index can be used ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT count(*)
FROM orders
WHERE region = 'East';
