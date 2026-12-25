-- Lesson 1 category bridge, PostgreSQL 19
WITH lines AS (
  SELECT to_char(o.order_ts, 'YYYY-MM') AS month,
         p.category,
         oi.quantity * oi.unit_price AS gross,
         oi.discount_amount AS discount,
         COALESCE(r.refund_amount, 0) AS refund
  FROM orders o
  JOIN order_items oi USING (order_id)
  JOIN products p USING (product_id)
  LEFT JOIN (
    SELECT order_item_id, SUM(refund_amount) AS refund_amount
    FROM returns GROUP BY order_item_id
  ) r USING (order_item_id)
  WHERE o.status = 'completed'
)
SELECT category,
       SUM(gross) FILTER (WHERE month = '2026-11') AS nov_gross,
       SUM(gross) FILTER (WHERE month = '2026-12') AS dec_gross,
       SUM(gross - discount - refund) FILTER (WHERE month = '2026-11') AS nov_net,
       SUM(gross - discount - refund) FILTER (WHERE month = '2026-12') AS dec_net,
       SUM(gross - discount - refund) FILTER (WHERE month = '2026-12')
         - SUM(gross - discount - refund) FILTER (WHERE month = '2026-11') AS net_change,
       SUM(refund) FILTER (WHERE month = '2026-11') AS nov_returns,
       SUM(refund) FILTER (WHERE month = '2026-12') AS dec_returns,
       SUM(discount) FILTER (WHERE month = '2026-11') AS nov_discounts,
       SUM(discount) FILTER (WHERE month = '2026-12') AS dec_discounts
FROM lines
GROUP BY category
ORDER BY net_change;
