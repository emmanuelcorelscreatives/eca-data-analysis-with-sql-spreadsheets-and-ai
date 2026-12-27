-- Stage 4, Lesson 15: DuckDB 2.0.1 LTS Parity Check for CASE, NULLIF, COALESCE & CAST
WITH orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_l15.csv', header=true)
),
tiered AS (
    SELECT
        CASE
            WHEN net_amount = 0    THEN 'Promo / Replacement'
            WHEN net_amount >= 500 THEN 'Enterprise'
            WHEN net_amount >= 150 THEN 'Mid-Market'
            ELSE 'Standard'
        END AS order_tier,
        COALESCE(region, 'Unassigned') AS region_clean,
        net_amount,
        gross_margin,
        COALESCE(ROUND(gross_margin / NULLIF(net_amount, 0) * 100, 2), 0.00) AS margin_pct_report
    FROM orders
)
SELECT
    order_tier,
    COUNT(*) AS orders,
    ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))), 2) AS revenue
FROM tiered
GROUP BY 1
ORDER BY revenue DESC;
