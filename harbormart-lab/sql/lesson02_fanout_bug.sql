-- FAILURE-FIRST: Naive join from orders (1 row/order) to order_items (1 row/line)
-- Summing order-level columns after a 1-to-many join silently inflates totals!

SELECT 'TRUE_ORDER_GRAIN' AS check_name,
       COUNT(*)                  AS row_count,
       COUNT(DISTINCT order_id)  AS distinct_orders,
       SUM(order_shipping_fee)   AS shipping_total,
       SUM(order_total)          AS revenue_total
FROM l02_orders

UNION ALL

SELECT 'BROKEN_FANOUT_JOIN' AS check_name,
       COUNT(*)                   AS row_count,
       COUNT(DISTINCT o.order_id) AS distinct_orders,
       SUM(o.order_shipping_fee)  AS shipping_total,
       SUM(o.order_total)         AS revenue_total
FROM l02_orders o
JOIN l02_order_items oi
  ON o.order_id = oi.order_id;
