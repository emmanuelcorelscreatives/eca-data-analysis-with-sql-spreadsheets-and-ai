-- FIX: Aggregate order_items to ORDER GRAIN first, then join 1-to-1 to orders
WITH order_lines_agg AS (
    SELECT order_id,
           COUNT(*)        AS item_lines,
           SUM(quantity)   AS units_sold,
           SUM(line_total) AS merchandise_total
    FROM l02_order_items
    GROUP BY order_id
)
SELECT COUNT(*)                   AS row_count,
       COUNT(DISTINCT o.order_id) AS distinct_orders,
       SUM(a.item_lines)          AS total_lines,
       SUM(o.order_shipping_fee)  AS shipping_total,
       SUM(a.merchandise_total)   AS merchandise_total,
       SUM(o.order_total)         AS revenue_total
FROM l02_orders o
JOIN order_lines_agg a
  ON o.order_id = a.order_id;
