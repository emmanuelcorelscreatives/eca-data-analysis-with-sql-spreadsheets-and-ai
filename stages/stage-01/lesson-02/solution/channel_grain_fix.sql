-- Lesson 2 Mini-Challenge Solution: Channel summary at true order grain
WITH order_lines_agg AS (
    SELECT order_id,
           COUNT(*)        AS item_lines,
           SUM(line_total) AS merchandise_total
    FROM l02_order_items
    GROUP BY order_id
)
SELECT o.channel,
       COUNT(*)                  AS order_count,
       SUM(a.item_lines)         AS total_lines,
       SUM(o.order_shipping_fee) AS shipping_total,
       SUM(o.order_total)        AS revenue_total
FROM l02_orders o
JOIN order_lines_agg a
  ON o.order_id = a.order_id
GROUP BY o.channel
ORDER BY o.channel;
