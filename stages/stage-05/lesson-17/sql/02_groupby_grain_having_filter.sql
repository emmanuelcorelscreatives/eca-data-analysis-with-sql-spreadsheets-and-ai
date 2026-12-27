-- Lesson 17: GROUP BY, output grain, WHERE vs HAVING, and FILTER
SET search_path TO lesson17, public;

\echo === OUTPUT GRAIN: one row per region ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1
ORDER BY revenue DESC;

\echo === FAILURE-FIRST: channel is not in GROUP BY ===
SELECT region, channel, SUM(net_amount) AS revenue
FROM lesson17.orders
GROUP BY region;

\echo === FINER GRAIN: one row per region and channel ===
SELECT COALESCE(region, 'Unassigned') AS region,
       channel,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1, 2
ORDER BY 1, 2;

\echo === WHERE filters rows before grouping ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS paid_orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
WHERE net_amount > 0
GROUP BY 1
ORDER BY revenue DESC;

\echo === HAVING filters groups after aggregation ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1
HAVING SUM(net_amount) > 10000
ORDER BY revenue DESC;

\echo === FILTER keeps every region and counts paid vs zero-dollar orders ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) AS orders,
       COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
       COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1
ORDER BY revenue DESC;

\echo === FILTER online revenue beside total revenue ===
SELECT COALESCE(region, 'Unassigned') AS region,
       COUNT(*) FILTER (WHERE channel = 'Online') AS online_orders,
       ROUND(SUM(net_amount) FILTER (WHERE channel = 'Online'), 2) AS online_revenue,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY 1
ORDER BY online_revenue DESC;
