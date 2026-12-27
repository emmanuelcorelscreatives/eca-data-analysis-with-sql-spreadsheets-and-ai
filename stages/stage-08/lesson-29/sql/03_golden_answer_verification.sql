-- Lesson 29, Script 3: Known-Answer Golden Baseline for AI SQL Verification
-- Always verify AI-generated SQL against a known-answer control check before trusting it.

.mode box

SELECT
    region,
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
GROUP BY region
ORDER BY region ASC;
