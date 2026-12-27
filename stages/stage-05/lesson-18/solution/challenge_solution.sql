-- Lesson 18 mini-challenge solution
SET search_path TO lesson18, public;

SELECT
    category,
    COUNT(*) AS orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS weighted_margin_pct,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS paid_return_rate_pct
FROM lesson18.orders
GROUP BY category
ORDER BY revenue DESC;
