-- DuckDB 2.0.1 LTS parity for Lesson 18
CREATE OR REPLACE TABLE orders AS
SELECT * FROM read_csv_auto('raw/harbormart_orders_l18.csv', header=true);

SELECT
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS true_weighted_margin_pct,
    ROUND(SUM(net_amount) / NULLIF(SUM(units), 0), 2) AS true_weighted_asp,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS paid_order_ret_pct
FROM orders;

SELECT
    channel,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS ret_rate_paid_pct,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS weighted_margin_pct
FROM orders
GROUP BY channel
ORDER BY paid_orders DESC;
