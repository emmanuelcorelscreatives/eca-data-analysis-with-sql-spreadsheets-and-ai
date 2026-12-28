-- Lesson 37: add many returned orders without ANALYZE, then refresh statistics.
SET max_parallel_workers_per_gather = 0;

\echo === before the new returned orders ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id FROM orders WHERE status = 'returned';

INSERT INTO orders
SELECT 800000 + g,
       1 + (g % 20000),
       DATE '2027-07-01',
       'East',
       'Web',
       'returned',
       50.00
FROM generate_series(1, 40000) AS g;

\echo === stale statistics: estimate still describes the old table ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id FROM orders WHERE status = 'returned';

ANALYZE orders;

\echo === after ANALYZE: estimate catches up to the actual rows ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id FROM orders WHERE status = 'returned';
