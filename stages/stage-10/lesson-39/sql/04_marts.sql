-- Lesson 39: marts that Lesson 40 will use for the dashboard.
DROP TABLE IF EXISTS mart_monthly_revenue;
DROP TABLE IF EXISTS mart_subscription;

CREATE TABLE mart_subscription AS
WITH invoice_rollup AS (
  SELECT
    subscription_id,
    count(*) AS invoice_count,
    count(*) FILTER (WHERE payment_status = 'paid') AS paid_invoice_count,
    coalesce(sum(amount) FILTER (WHERE payment_status = 'paid'), 0)::numeric(12,2) AS paid_revenue
  FROM int_invoices_valid
  GROUP BY subscription_id
)
SELECT
  s.subscription_id,
  s.customer_id,
  c.region,
  s.plan_id,
  p.plan_name,
  p.monthly_price,
  s.status,
  s.start_date,
  s.cancel_date,
  coalesce(r.invoice_count, 0) AS invoice_count,
  coalesce(r.paid_invoice_count, 0) AS paid_invoice_count,
  coalesce(r.paid_revenue, 0)::numeric(12,2) AS paid_revenue
FROM int_subscriptions_valid s
JOIN stg_customers c ON c.customer_id = s.customer_id
JOIN stg_plans p ON p.plan_id = s.plan_id
LEFT JOIN invoice_rollup r ON r.subscription_id = s.subscription_id;

CREATE TABLE mart_monthly_revenue AS
SELECT
  date_trunc('month', i.invoice_date)::date AS invoice_month,
  c.region,
  s.plan_id,
  p.plan_name,
  count(*) FILTER (WHERE i.payment_status = 'paid') AS paid_invoices,
  coalesce(sum(i.amount) FILTER (WHERE i.payment_status = 'paid'), 0)::numeric(12,2) AS paid_revenue,
  count(*) FILTER (WHERE i.payment_status = 'failed') AS failed_invoices
FROM int_invoices_valid i
JOIN int_subscriptions_valid s ON s.subscription_id = i.subscription_id
JOIN stg_customers c ON c.customer_id = s.customer_id
JOIN stg_plans p ON p.plan_id = s.plan_id
GROUP BY 1, 2, 3, 4;
