-- Lesson 19 mini-challenge solution: audit 1:N shipment fan-out by channel
SET search_path TO lesson19, public;

SELECT
    o.channel,
    COUNT(*) AS joined_rows,
    COUNT(DISTINCT o.order_id) AS distinct_orders,
    COUNT(*) - COUNT(DISTINCT o.order_id) AS extra_fanout_rows,
    ROUND(SUM(o.net_amount), 2) AS inflated_revenue
FROM lesson19.orders o
LEFT JOIN lesson19.shipments s ON o.order_id = s.order_id
GROUP BY o.channel
ORDER BY extra_fanout_rows DESC, o.channel ASC;
