-- Lesson 1 headline check, DuckDB
-- Returns are attributed to the original order month.
WITH lines AS (
  SELECT strftime(o.order_ts, '%Y-%m') AS month,
         oi.quantity * oi.unit_price AS gross,
         oi.discount_amount AS discount,
         COALESCE(r.refund_amount, 0) AS refund
  FROM 'data/clean/orders.csv' o
  JOIN 'data/clean/order_items.csv' oi USING (order_id)
  LEFT JOIN (
    SELECT order_item_id, SUM(refund_amount) AS refund_amount
    FROM 'data/clean/returns.csv'
    GROUP BY order_item_id
  ) r USING (order_item_id)
  WHERE o.status = 'completed'
)
SELECT month,
       SUM(gross) AS gross_sales,
       SUM(discount) AS discounts,
       SUM(refund) AS returns,
       SUM(gross) - SUM(discount) - SUM(refund) AS net_revenue
FROM lines
GROUP BY month
ORDER BY month;
