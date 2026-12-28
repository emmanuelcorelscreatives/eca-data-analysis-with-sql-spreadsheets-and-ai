-- Lesson 40: dashboard views on the validated marts.
-- Each view keeps one grain, so a chart cannot double count.

CREATE VIEW v_dashboard_kpi AS
SELECT
  (SELECT count(*) FROM mart_subscription) AS valid_subscriptions,
  (SELECT count(*) FILTER (WHERE status = 'active') FROM mart_subscription) AS active_subscriptions,
  (SELECT count(*) FILTER (WHERE status = 'paused') FROM mart_subscription) AS paused_subscriptions,
  (SELECT count(*) FILTER (WHERE status = 'cancelled') FROM mart_subscription) AS cancelled_subscriptions,
  (SELECT round(sum(paid_revenue), 2) FROM mart_subscription) AS paid_revenue,
  (SELECT round(sum(paid_revenue), 2) FROM mart_monthly_revenue) AS monthly_paid_revenue,
  (SELECT count(*) FROM l39_subscription_exceptions) AS subscription_exceptions,
  (SELECT count(*) FROM l39_invoice_exceptions) AS invoice_exceptions;

CREATE VIEW v_dashboard_plan AS
SELECT
  plan_name,
  count(*) AS subscriptions,
  round(sum(paid_revenue), 2) AS paid_revenue,
  round(100.0 * sum(paid_revenue) / sum(sum(paid_revenue)) OVER (), 1) AS revenue_share_pct
FROM mart_subscription
GROUP BY plan_name;

CREATE VIEW v_dashboard_region AS
SELECT
  region,
  count(*) AS subscriptions,
  round(sum(paid_revenue), 2) AS paid_revenue,
  round(100.0 * sum(paid_revenue) / sum(sum(paid_revenue)) OVER (), 1) AS revenue_share_pct
FROM mart_subscription
GROUP BY region;

CREATE VIEW v_dashboard_status AS
SELECT
  status,
  count(*) AS subscriptions,
  round(100.0 * count(*) / sum(count(*)) OVER (), 1) AS subscription_share_pct
FROM mart_subscription
GROUP BY status;

CREATE VIEW v_dashboard_monthly AS
SELECT
  invoice_month,
  sum(paid_invoices) AS paid_invoices,
  sum(failed_invoices) AS failed_invoices,
  round(sum(paid_revenue), 2) AS paid_revenue
FROM mart_monthly_revenue
GROUP BY invoice_month;
