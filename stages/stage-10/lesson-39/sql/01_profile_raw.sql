-- Lesson 39: profile the raw export before any cleaning.
\pset footer off
SELECT 'raw_customers' AS table_name, count(*) AS rows, count(DISTINCT customer_id) AS distinct_keys,
       count(*) - count(DISTINCT customer_id) AS duplicate_rows
FROM raw_customers
UNION ALL
SELECT 'raw_subscriptions', count(*), count(DISTINCT subscription_id),
       count(*) - count(DISTINCT subscription_id)
FROM raw_subscriptions
UNION ALL
SELECT 'raw_invoices', count(*), count(DISTINCT invoice_id),
       count(*) - count(DISTINCT invoice_id)
FROM raw_invoices
UNION ALL
SELECT 'raw_plans', count(*), count(DISTINCT plan_id),
       count(*) - count(DISTINCT plan_id)
FROM raw_plans
ORDER BY 1;

SELECT 'customers_null_region' AS issue, count(*) AS rows FROM raw_customers WHERE region IS NULL
UNION ALL SELECT 'customers_null_email', count(*) FROM raw_customers WHERE email IS NULL
UNION ALL SELECT 'customers_region_case_or_space', count(*) FROM raw_customers
  WHERE region IS NOT NULL AND region <> initcap(btrim(region))
UNION ALL SELECT 'subscriptions_orphan_customer', count(*) FROM raw_subscriptions s
  WHERE NOT EXISTS (SELECT 1 FROM raw_customers c WHERE c.customer_id = s.customer_id)
UNION ALL SELECT 'invoices_orphan_subscription', count(*) FROM raw_invoices i
  WHERE NOT EXISTS (SELECT 1 FROM raw_subscriptions s WHERE s.subscription_id = i.subscription_id)
UNION ALL SELECT 'invoices_null_amount', count(*) FROM raw_invoices WHERE amount IS NULL
UNION ALL SELECT 'invoices_dollar_amount', count(*) FROM raw_invoices WHERE amount LIKE '$%'
ORDER BY 1;

SELECT coalesce(quote_literal(status), 'NULL') AS status_value, count(*) AS rows
FROM raw_subscriptions
GROUP BY status
ORDER BY rows DESC, status_value;

SELECT coalesce(quote_literal(payment_status), 'NULL') AS payment_status_value, count(*) AS rows
FROM raw_invoices
GROUP BY payment_status
ORDER BY rows DESC, payment_status_value;

SELECT min(invoice_date) AS first_invoice_date, max(invoice_date) AS last_invoice_date,
       count(DISTINCT left(invoice_date, 7)) AS invoice_months
FROM raw_invoices;
