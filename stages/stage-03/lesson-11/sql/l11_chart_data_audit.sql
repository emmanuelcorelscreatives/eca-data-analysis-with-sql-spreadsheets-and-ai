-- Lesson 11: DuckDB 2.0.1 LTS Chart Data & Lie-Factor Audit
WITH orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l11.csv', header=true)
)
SELECT
  'GRAND_TOTAL' AS check_name,
  COUNT(*) AS orders,
  ROUND(SUM(net_amount), 2) AS net_revenue_usd,
  ROUND(SUM(gross_margin), 2) AS gross_margin_usd
FROM orders;

WITH orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l11.csv', header=true)
), tot AS (
  SELECT SUM(net_amount) AS grand_total FROM orders
)
SELECT
  region,
  COUNT(*) AS orders,
  ROUND(SUM(net_amount), 2) AS net_revenue_usd,
  ROUND(SUM(net_amount) * 100.0 / (SELECT grand_total FROM tot), 2) AS share_pct
FROM orders
GROUP BY region
ORDER BY net_revenue_usd DESC;

WITH orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l11.csv', header=true)
), cats AS (
  SELECT category, ROUND(SUM(net_amount), 2) AS rev
  FROM orders GROUP BY category
), pair AS (
  SELECT
    MAX(CASE WHEN category = 'Electronics' THEN rev END) AS elec,
    MAX(CASE WHEN category = 'Office' THEN rev END) AS offc
  FROM cats
)
SELECT
  elec AS electronics_usd,
  offc AS office_usd,
  ROUND(elec - offc, 2) AS diff_usd,
  ROUND((elec - offc) / offc * 100.0, 2) AS real_gap_pct,
  ROUND(((elec - 13500.0) - (offc - 13500.0)) / (offc - 13500.0) * 100.0, 2) AS truncated_visual_gap_pct,
  ROUND(
    (((elec - 13500.0) - (offc - 13500.0)) / (offc - 13500.0))
    / ((elec - offc) / offc), 1
  ) AS lie_factor
FROM pair;

WITH orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l11.csv', header=true)
)
SELECT
  order_month,
  COUNT(*) AS orders,
  MIN(order_date) AS first_date,
  MAX(order_date) AS last_date,
  ROUND(SUM(net_amount), 2) AS net_revenue_usd,
  CASE WHEN order_month = '2027-01' THEN 'PARTIAL_MTD' ELSE 'FULL_MONTH' END AS period_flag
FROM orders
GROUP BY order_month
ORDER BY order_month;
