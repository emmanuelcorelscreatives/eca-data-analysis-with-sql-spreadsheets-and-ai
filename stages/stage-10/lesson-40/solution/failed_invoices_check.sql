-- Lesson 40 challenge solution: failed invoices preserved from the monthly mart to the dashboard view.
SELECT
  'failed_invoices_preserved' AS check_name,
  (SELECT sum(failed_invoices) FROM mart_monthly_revenue)::text AS expected,
  (SELECT sum(failed_invoices) FROM v_dashboard_monthly)::text AS actual,
  CASE
    WHEN (SELECT sum(failed_invoices) FROM mart_monthly_revenue)
       = (SELECT sum(failed_invoices) FROM v_dashboard_monthly)
    THEN 'PASS' ELSE 'FAIL'
  END AS status;
