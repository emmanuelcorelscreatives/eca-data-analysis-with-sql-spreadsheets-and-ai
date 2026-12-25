-- Lesson 3 PostgreSQL 19 smoke test: row counts + control total
SET search_path TO lesson03;

SELECT 'customers'   AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL
SELECT 'orders',      COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
ORDER BY 1;

SELECT COUNT(*)                    AS order_rows,
       COUNT(DISTINCT order_id)    AS distinct_orders,
       ROUND(SUM(order_total), 2)  AS control_total
FROM orders;
