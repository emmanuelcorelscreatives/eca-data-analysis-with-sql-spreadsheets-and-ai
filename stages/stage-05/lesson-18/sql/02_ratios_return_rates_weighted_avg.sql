-- Lesson 18: Business ratios, return rates, and weighted averages
SET search_path TO lesson18, public;

\echo === FAILURE-FIRST 1: Unweighted AVG of order margin % vs true weighted margin % ===
SELECT
    ROUND(100.0 * AVG(gross_margin / NULLIF(net_amount, 0)), 2) AS wrong_avg_of_ratios_pct,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS true_weighted_margin_pct,
    ROUND(AVG(net_amount / units), 2) AS wrong_avg_unit_price,
    ROUND(SUM(net_amount) / NULLIF(SUM(units), 0), 2) AS true_weighted_asp
FROM lesson18.orders;

\echo === REGION WEIGHTED MARGIN % AND ASP ===
SELECT
    COALESCE(region, 'Unassigned') AS region,
    COUNT(*) AS orders,
    SUM(units) AS units,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS weighted_margin_pct,
    ROUND(SUM(net_amount) / NULLIF(SUM(units), 0), 2) AS weighted_asp
FROM lesson18.orders
GROUP BY 1
ORDER BY revenue DESC;

\echo === FAILURE-FIRST 2: Average of 6 region margin %s vs company weighted margin % ===
SELECT
    ROUND(AVG(region_margin_pct), 2) AS wrong_avg_of_region_pcts,
    ROUND(100.0 * SUM(gm) / SUM(rev), 2) AS true_company_margin_pct
FROM (
    SELECT
        COALESCE(region, 'Unassigned') AS region,
        SUM(net_amount) AS rev,
        SUM(gross_margin) AS gm,
        100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0) AS region_margin_pct
    FROM lesson18.orders
    GROUP BY 1
) r;

\echo === FAILURE-FIRST 3: Integer division trap on return rates ===
SELECT
    channel,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0) AS wrong_int_div
FROM lesson18.orders
GROUP BY channel
ORDER BY paid_orders DESC;

\echo === FIX: Safe return rates with 100.0 * and NULLIF (all orders vs paid orders) ===
SELECT
    channel,
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*), 0), 2) AS ret_rate_all_pct,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0), 2) AS ret_rate_paid_pct,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS weighted_margin_pct
FROM lesson18.orders
GROUP BY channel
ORDER BY paid_orders DESC;

\echo === OVERALL PAID RETURN RATE VS ALL-ORDER RETURN RATE ===
SELECT
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / COUNT(*), 2) AS all_order_ret_pct,
    ROUND(100.0 * COUNT(*) FILTER (WHERE is_returned) / COUNT(*) FILTER (WHERE net_amount > 0), 2) AS paid_order_ret_pct
FROM lesson18.orders;
