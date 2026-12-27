-- Stage 4, Lesson 15 Mini-Challenge Solution: Margin Health Bands
SET search_path TO lesson15, public;

SELECT
    CASE
        WHEN net_amount = 0 THEN 'No Revenue'
        WHEN gross_margin / NULLIF(net_amount, 0) >= 0.60 THEN 'High Margin (>= 60%)'
        WHEN gross_margin / NULLIF(net_amount, 0) >= 0.40 THEN 'Healthy (40-59.99%)'
        ELSE 'Watch (< 40%)'
    END AS margin_band,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(100.0 * COUNT(*)::NUMERIC / (SELECT COUNT(*)::NUMERIC FROM lesson15.orders), 2) AS order_share_pct
FROM lesson15.orders
GROUP BY 1
ORDER BY revenue DESC;
