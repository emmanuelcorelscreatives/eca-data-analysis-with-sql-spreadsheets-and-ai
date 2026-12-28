-- Lesson 37 challenge solution: composite index for cancelled Web orders.
SET max_parallel_workers_per_gather = 0;

\echo === before composite index ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'cancelled' AND channel = 'Web';

CREATE INDEX IF NOT EXISTS orders_status_channel_idx ON orders (status, channel);
ANALYZE orders;

\echo === after composite index ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, net_revenue
FROM orders
WHERE status = 'cancelled' AND channel = 'Web';

SELECT CASE
  WHEN EXISTS (
    SELECT 1 FROM pg_indexes
    WHERE tablename = 'orders' AND indexname = 'orders_status_channel_idx'
  ) THEN 'CHALLENGE PASSED'
  ELSE 'CHALLENGE FAILED'
END AS challenge_result;
