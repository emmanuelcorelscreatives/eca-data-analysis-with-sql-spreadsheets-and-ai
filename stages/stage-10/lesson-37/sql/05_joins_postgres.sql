-- Lesson 37: three join methods. Hash Join is the planner's usual choice here.
-- Nested Loop and Merge Join are shown by turning the other methods off, so the plan is readable.
SET max_parallel_workers_per_gather = 0;

\echo === Hash Join ===
EXPLAIN (ANALYZE, BUFFERS)
SELECT c.segment, count(*) AS returned_orders
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.status = 'returned'
GROUP BY c.segment
ORDER BY c.segment;

\echo === Nested Loop ===
SET enable_hashjoin = off;
SET enable_mergejoin = off;
EXPLAIN (ANALYZE, BUFFERS)
SELECT c.segment, o.net_revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.order_id BETWEEN 100 AND 120
ORDER BY o.order_id;
RESET enable_hashjoin;
RESET enable_mergejoin;

\echo === Merge Join ===
SET enable_hashjoin = off;
SET enable_nestloop = off;
EXPLAIN (ANALYZE, BUFFERS)
SELECT o.order_id, c.segment
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.status = 'cancelled'
ORDER BY o.order_id;
RESET enable_hashjoin;
RESET enable_nestloop;
