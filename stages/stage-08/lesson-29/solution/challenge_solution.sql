-- Lesson 29 Mini-Challenge Solution: Schema-Aware Category Margin Audit (Redacted Data)
.mode box

SELECT
    category,
    COUNT(*)                                                               AS order_count,
    COUNT(DISTINCT customer_token)                                         AS distinct_customers,
    ROUND(SUM(net_revenue), 2)                                             AS total_revenue,
    ROUND(SUM(gross_margin), 2)                                            AS total_margin,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_revenue), 0), 2)      AS margin_pct
FROM read_csv(
    'redacted/harbormart_orders_redacted_l29.csv',
    header = true,
    types = {'net_revenue': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
)
GROUP BY category
ORDER BY total_revenue DESC;
