-- Lesson 38: compute the HarborMart metric results that the definition sheet must match.
-- Each metric is one row: metric_name, metric_value.
-- Grain of the result file is one row per metric, not one row per order.
\pset footer off
COPY (
  SELECT 'completed_orders' AS metric_name, count(*)::numeric AS metric_value
  FROM orders WHERE status = 'completed'
  UNION ALL
  SELECT 'completed_net_revenue', round(sum(net_revenue), 2)
  FROM orders WHERE status = 'completed'
  UNION ALL
  SELECT 'returned_orders', count(*)::numeric
  FROM orders WHERE status = 'returned'
  UNION ALL
  SELECT 'return_rate_pct', round(100.0 * count(*) FILTER (WHERE status = 'returned') / count(*), 4)
  FROM orders
  UNION ALL
  SELECT 'average_completed_order_value', round(avg(net_revenue), 2)
  FROM orders WHERE status = 'completed'
  UNION ALL
  SELECT 'web_completed_net_revenue', round(sum(net_revenue), 2)
  FROM orders WHERE status = 'completed' AND channel = 'Web'
  UNION ALL
  SELECT 'cancelled_orders', count(*)::numeric
  FROM orders WHERE status = 'cancelled'
  ORDER BY 1
) TO STDOUT WITH (FORMAT csv, HEADER true);
