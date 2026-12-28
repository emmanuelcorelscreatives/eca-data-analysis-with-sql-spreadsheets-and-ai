-- Lesson 36: the four control totals a reviewer re-runs before trusting the dashboard.
SELECT
    count(*)                 AS row_count,
    count(DISTINCT order_id) AS distinct_keys,
    sum(net_revenue)         AS net_revenue,
    min(order_date)          AS first_order_date,
    max(order_date)          AS last_order_date
FROM harbormart_orders;
