SELECT to_char(o.order_ts, 'YYYY-MM') AS month,
       SUM(oi.quantity * oi.unit_price) AS gross_sales,
       SUM(oi.quantity * oi.unit_price)
         - SUM(oi.discount_amount)
         - SUM(COALESCE(r.refund_amount, 0)) AS net_revenue
FROM orders o
JOIN order_items oi USING (order_id)
LEFT JOIN (
  SELECT order_item_id, SUM(refund_amount) AS refund_amount
  FROM returns
  GROUP BY order_item_id
) r USING (order_item_id)
GROUP BY 1
ORDER BY 1;
