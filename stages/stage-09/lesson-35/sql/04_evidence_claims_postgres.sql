-- Lesson 35: evidence table. Each claim names the query and the row count behind it.
WITH monthly AS (
    SELECT to_char(order_date, 'YYYY-MM') AS month,
           count(*) AS orders,
           sum(net_revenue) AS net_revenue
    FROM harbormart_orders
    GROUP BY 1
),
region_change AS (
    SELECT region,
           coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0)
             - coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS revenue_change
    FROM harbormart_orders
    GROUP BY region
)
SELECT 'CONTROL' AS claim_id,
       'The checked table holds 225 orders and 90,340.27 net revenue.' AS claim,
       (SELECT count(*) FROM harbormart_orders) AS source_rows,
       'sql/01_control_totals_postgres.sql' AS source_query
UNION ALL
SELECT 'APRIL',
       'April net revenue is ' || (SELECT net_revenue FROM monthly WHERE month = '2027-04') || ' from ' || (SELECT orders FROM monthly WHERE month = '2027-04') || ' orders.',
       (SELECT orders FROM monthly WHERE month = '2027-04'),
       'sql/02_monthly_decision_metrics_postgres.sql'
UNION ALL
SELECT 'MAY',
       'May net revenue is ' || (SELECT net_revenue FROM monthly WHERE month = '2027-05') || ' from ' || (SELECT orders FROM monthly WHERE month = '2027-05') || ' orders.',
       (SELECT orders FROM monthly WHERE month = '2027-05'),
       'sql/02_monthly_decision_metrics_postgres.sql'
UNION ALL
SELECT 'EAST',
       'East revenue change from April to May is ' || (SELECT revenue_change FROM region_change WHERE region = 'East') || '.',
       (SELECT count(*) FROM harbormart_orders WHERE region = 'East' AND order_date >= DATE '2027-04-01' AND order_date < DATE '2027-06-01'),
       'sql/03_region_april_may_postgres.sql'
ORDER BY 1;
