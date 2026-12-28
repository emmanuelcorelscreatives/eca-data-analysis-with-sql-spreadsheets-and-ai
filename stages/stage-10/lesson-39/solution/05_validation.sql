-- Lesson 39: validation tests. One row per test, with PASS or FAIL.
\pset footer off
WITH tests AS (
  SELECT 1 AS ord, 'unique_mart_subscription_id' AS test_name,
         '0' AS expected,
         (count(*) - count(DISTINCT subscription_id))::text AS actual
  FROM mart_subscription
  UNION ALL
  SELECT 2, 'not_null_mart_subscription_id', '0',
         count(*) FILTER (WHERE subscription_id IS NULL)::text
  FROM mart_subscription
  UNION ALL
  SELECT 3, 'not_null_mart_customer_id', '0',
         count(*) FILTER (WHERE customer_id IS NULL)::text
  FROM mart_subscription
  UNION ALL
  SELECT 4, 'referential_mart_customer', '0',
         count(*)::text
  FROM mart_subscription m
  LEFT JOIN stg_customers c ON c.customer_id = m.customer_id
  WHERE c.customer_id IS NULL
  UNION ALL
  SELECT 5, 'referential_mart_plan', '0',
         count(*)::text
  FROM mart_subscription m
  LEFT JOIN stg_plans p ON p.plan_id = m.plan_id
  WHERE p.plan_id IS NULL
  UNION ALL
  SELECT 6, 'accepted_status_values', '0',
         count(*) FILTER (WHERE status NOT IN ('active', 'paused', 'cancelled'))::text
  FROM mart_subscription
  UNION ALL
  SELECT 7, 'accepted_region_values', '0',
         count(*) FILTER (WHERE region NOT IN ('East', 'North', 'South', 'West', 'Unknown'))::text
  FROM mart_subscription
  UNION ALL
  SELECT 8, 'control_total_subscriptions_raw_to_mart',
         (SELECT count(DISTINCT subscription_id)::text FROM raw_subscriptions),
         (
           (SELECT count(*) FROM mart_subscription)
           + (SELECT count(*) FROM int_subscription_exceptions)
         )::text
  UNION ALL
  SELECT 9, 'control_total_paid_revenue_valid_to_mart',
         (SELECT coalesce(sum(amount), 0)::numeric(12,2)::text
          FROM int_invoices_valid WHERE payment_status = 'paid'),
         (SELECT coalesce(sum(paid_revenue), 0)::numeric(12,2)::text FROM mart_subscription)
  UNION ALL
  SELECT 10, 'accepted_payment_status', '0',
         count(*) FILTER (WHERE payment_status NOT IN ('paid', 'failed'))::text
  FROM int_invoices_valid
  UNION ALL
  SELECT 11, 'invoice_exceptions_recorded', '524',
         count(*)::text
  FROM int_invoice_exceptions
  UNION ALL
  SELECT 12, 'control_total_paid_revenue_mart_to_monthly',
         (SELECT coalesce(sum(paid_revenue), 0)::numeric(12,2)::text FROM mart_subscription),
         (SELECT coalesce(sum(paid_revenue), 0)::numeric(12,2)::text FROM mart_monthly_revenue)
)
SELECT test_name, expected, actual,
       CASE WHEN expected = actual THEN 'PASS' ELSE 'FAIL' END AS status
FROM tests
ORDER BY ord;
