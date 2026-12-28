-- Lesson 40: dashboard checks. Every row must print PASS before the brief is trusted.
WITH kpi AS (
  SELECT * FROM v_dashboard_kpi
),
plan_total AS (
  SELECT round(sum(paid_revenue), 2) AS paid_revenue FROM v_dashboard_plan
),
region_total AS (
  SELECT round(sum(paid_revenue), 2) AS paid_revenue FROM v_dashboard_region
),
month_total AS (
  SELECT round(sum(paid_revenue), 2) AS paid_revenue FROM v_dashboard_monthly
),
status_total AS (
  SELECT sum(subscriptions) AS subscriptions FROM v_dashboard_status
)
SELECT 'kpi_matches_subscription_mart' AS check_name,
       (SELECT round(sum(paid_revenue), 2) FROM mart_subscription)::text AS expected,
       kpi.paid_revenue::text AS actual,
       CASE WHEN kpi.paid_revenue = (SELECT round(sum(paid_revenue), 2) FROM mart_subscription) THEN 'PASS' ELSE 'FAIL' END AS status
FROM kpi
UNION ALL
SELECT 'subscription_mart_matches_monthly_mart',
       kpi.paid_revenue::text,
       kpi.monthly_paid_revenue::text,
       CASE WHEN kpi.paid_revenue = kpi.monthly_paid_revenue THEN 'PASS' ELSE 'FAIL' END
FROM kpi
UNION ALL
SELECT 'plan_view_reconciles_to_kpi',
       kpi.paid_revenue::text,
       plan_total.paid_revenue::text,
       CASE WHEN kpi.paid_revenue = plan_total.paid_revenue THEN 'PASS' ELSE 'FAIL' END
FROM kpi, plan_total
UNION ALL
SELECT 'region_view_reconciles_to_kpi',
       kpi.paid_revenue::text,
       region_total.paid_revenue::text,
       CASE WHEN kpi.paid_revenue = region_total.paid_revenue THEN 'PASS' ELSE 'FAIL' END
FROM kpi, region_total
UNION ALL
SELECT 'monthly_view_reconciles_to_kpi',
       kpi.paid_revenue::text,
       month_total.paid_revenue::text,
       CASE WHEN kpi.paid_revenue = month_total.paid_revenue THEN 'PASS' ELSE 'FAIL' END
FROM kpi, month_total
UNION ALL
SELECT 'status_view_counts_every_subscription',
       kpi.valid_subscriptions::text,
       status_total.subscriptions::text,
       CASE WHEN kpi.valid_subscriptions = status_total.subscriptions THEN 'PASS' ELSE 'FAIL' END
FROM kpi, status_total
UNION ALL
SELECT 'plan_view_one_row_per_plan',
       (SELECT count(DISTINCT plan_name) FROM mart_subscription)::text,
       (SELECT count(*) FROM v_dashboard_plan)::text,
       CASE WHEN (SELECT count(*) FROM v_dashboard_plan) = (SELECT count(DISTINCT plan_name) FROM mart_subscription) THEN 'PASS' ELSE 'FAIL' END
UNION ALL
SELECT 'monthly_view_one_row_per_month',
       (SELECT count(DISTINCT invoice_month) FROM mart_monthly_revenue)::text,
       (SELECT count(*) FROM v_dashboard_monthly)::text,
       CASE WHEN (SELECT count(*) FROM v_dashboard_monthly) = (SELECT count(DISTINCT invoice_month) FROM mart_monthly_revenue) THEN 'PASS' ELSE 'FAIL' END
ORDER BY 1;
