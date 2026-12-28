-- Lesson 38: automated data quality checklist. One row per check, with PASS or FAIL.
\pset footer off
COPY (
WITH checks AS (
  SELECT 1 AS ord, 'orders_row_count' AS check_name, '800000' AS expected, count(*)::text AS actual
  FROM orders
  UNION ALL
  SELECT 2, 'customers_row_count', '20000', count(*)::text FROM customers
  UNION ALL
  SELECT 3, 'null_order_keys', '0', count(*)::text
  FROM orders
  WHERE order_id IS NULL OR customer_id IS NULL OR order_date IS NULL OR status IS NULL OR net_revenue IS NULL
  UNION ALL
  SELECT 4, 'duplicate_order_id', '0', (count(*) - count(DISTINCT order_id))::text FROM orders
  UNION ALL
  SELECT 5, 'referential_integrity_missing_customers', '0', count(*)::text
  FROM orders o
  LEFT JOIN customers c ON c.customer_id = o.customer_id
  WHERE c.customer_id IS NULL
  UNION ALL
  SELECT 6, 'control_total_status_counts', (SELECT count(*)::text FROM orders),
         (SELECT sum(n)::text FROM (SELECT count(*) AS n FROM orders GROUP BY status) s)
  UNION ALL
  SELECT 7, 'freshness_max_order_date', '2027-06-30', max(order_date)::text FROM orders
)
SELECT check_name, expected, actual,
       CASE WHEN expected = actual THEN 'PASS' ELSE 'FAIL' END AS status
FROM checks
ORDER BY ord
) TO STDOUT WITH (FORMAT csv, HEADER true);
