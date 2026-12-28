# Lesson 40 challenge

The monthly dashboard view already exports failed invoices, but no check proves that those failed counts were preserved.

1. Add a dashboard check named failed_invoices_preserved.
2. Compare the sum of failed_invoices in v_dashboard_monthly with the sum of failed_invoices in mart_monthly_revenue.
3. Print PASS only when the two sums are equal.
4. Re-run bash scripts/refresh.sh, then confirm the executive brief still uses paid revenue 1,263,750.27.

Do not join the subscription mart to the monthly mart on plan_id to compute revenue.
