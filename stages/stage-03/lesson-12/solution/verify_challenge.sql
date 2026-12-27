WITH all_orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true)
  UNION ALL
  SELECT * FROM read_csv_auto('challenge/feb_batch_l12.csv', header=true)
)
SELECT COUNT(*) AS total_orders, ROUND(SUM(net_amount), 2) AS total_rev_usd,
       ROUND(SUM(gross_margin), 2) AS total_gm_usd, ROUND(SUM(gross_margin)*100.0/SUM(net_amount), 2) AS margin_pct
FROM all_orders;
WITH all_orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true)
  UNION ALL SELECT * FROM read_csv_auto('challenge/feb_batch_l12.csv', header=true)
)
SELECT region, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS rev_usd FROM all_orders GROUP BY region ORDER BY rev_usd DESC;
WITH all_orders AS (
  SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true)
  UNION ALL SELECT * FROM read_csv_auto('challenge/feb_batch_l12.csv', header=true)
)
SELECT order_month, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS rev_usd,
       CASE WHEN order_month IN ('2027-01','2027-02') THEN 'PARTIAL_MTD' ELSE 'FULL_MONTH' END AS period_flag
FROM all_orders GROUP BY order_month ORDER BY order_month;
