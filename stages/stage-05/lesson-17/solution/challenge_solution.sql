-- Lesson 17 mini-challenge solution
SET search_path TO lesson17, public;

SELECT channel,
       COUNT(*) AS orders,
       COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson17.orders
GROUP BY channel
HAVING SUM(net_amount) > 10000
ORDER BY revenue DESC;
