-- Lesson 12 (Stage 3 Finale — Project 1): End-to-End Executive Sales Snapshot Audit
WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true))
SELECT COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS net_revenue_usd, ROUND(SUM(gross_margin), 2) AS gross_margin_usd,
       ROUND(SUM(gross_margin)*100.0/SUM(net_amount), 2) AS margin_pct, ROUND(SUM(net_amount)/COUNT(*), 2) AS aov_usd
FROM orders;

PIVOT (SELECT region, channel, net_amount FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true))
ON channel USING ROUND(SUM(net_amount), 2) GROUP BY region ORDER BY region;

WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true))
SELECT category, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS net_revenue_usd, ROUND(SUM(gross_margin), 2) AS gross_margin_usd,
       ROUND(SUM(gross_margin)*100.0/SUM(net_amount), 2) AS margin_pct
FROM orders GROUP BY category ORDER BY net_revenue_usd DESC;

WITH orders AS (SELECT * FROM read_csv_auto('raw/harbormart_orders_combined_l12.csv', header=true))
SELECT order_month, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS net_revenue_usd,
       CASE WHEN order_month = '2027-01' THEN 'PARTIAL_MTD' ELSE 'FULL_MONTH' END AS period_flag
FROM orders GROUP BY order_month ORDER BY order_month;
