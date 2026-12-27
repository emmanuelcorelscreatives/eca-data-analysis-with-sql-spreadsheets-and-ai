-- DuckDB 2.0.1 LTS parity for Lesson 17
CREATE OR REPLACE TABLE orders AS
SELECT * FROM read_csv_auto('raw/harbormart_orders_l17.csv', header=true);

SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM orders
GROUP BY 1
ORDER BY revenue DESC;

SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM orders
GROUP BY 1
HAVING SUM(net_amount) > 10000
ORDER BY revenue DESC;

SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
       COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM orders
GROUP BY 1
ORDER BY revenue DESC;
