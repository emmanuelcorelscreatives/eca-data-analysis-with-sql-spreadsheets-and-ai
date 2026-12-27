-- AUDITED PRODUCTION SQL (Verified against DuckDB DESCRIBE & PostgreSQL information_schema)
SELECT
    region,
    COUNT(*) AS order_count,
    ROUND(SUM(net_revenue), 2) AS net_revenue,
    ROUND(SUM(gross_margin), 2) AS gross_margin,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_revenue), 0), 2) AS margin_pct,
    CAST(MIN(order_date) AS VARCHAR) AS date_min,
    CAST(MAX(order_date) AS VARCHAR) AS date_max
FROM harbormart_orders
WHERE order_date >= DATE '2027-01-01' AND order_date < DATE '2027-04-01'
GROUP BY region
ORDER BY net_revenue DESC;
