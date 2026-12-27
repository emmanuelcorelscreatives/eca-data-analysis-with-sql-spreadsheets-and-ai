-- Lesson 35: the same four control totals from Lesson 34.
-- Every dashboard KPI must tie back to these numbers.
SELECT
    count(*)                         AS row_count,
    count(DISTINCT order_id)         AS distinct_keys,
    sum(net_revenue)                 AS net_revenue,
    min(order_date)                  AS first_order_date,
    max(order_date)                  AS last_order_date
FROM harbormart_orders;
