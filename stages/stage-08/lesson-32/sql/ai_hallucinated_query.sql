-- DELIBERATELY SEEDED AI HALLUCINATION EXAMPLE (Lesson 32 Lab)
-- Contains 3 fabricated identifiers that do NOT exist in the real HarborMart catalog:
--   1) Fabricated table:  harbormart_q1_summary
--   2) Fabricated column: net_sales_usd       (real column: net_revenue)
--   3) Fabricated column: profit_margin_pct   (must be computed from gross_margin / net_revenue)
SELECT
    region,
    COUNT(*) AS order_count,
    ROUND(SUM(net_sales_usd), 2) AS total_revenue,
    ROUND(AVG(profit_margin_pct), 2) AS margin_pct
FROM harbormart_q1_summary
WHERE order_date >= DATE '2027-01-01' AND order_date < DATE '2027-04-01'
GROUP BY region
ORDER BY total_revenue DESC;
