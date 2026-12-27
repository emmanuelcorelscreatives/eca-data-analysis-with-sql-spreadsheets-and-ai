-- Stage 4, Lesson 15: Business Categories with CASE, Safe Division (NULLIF/COALESCE) & Casting
SET search_path TO lesson15, public;

-- 1. Business Categories with Searched CASE (ordered high-to-low, explicit ELSE)
SELECT
    CASE
        WHEN net_amount = 0    THEN 'Promo / Replacement'
        WHEN net_amount >= 500 THEN 'Enterprise'
        WHEN net_amount >= 150 THEN 'Mid-Market'
        ELSE 'Standard'
    END AS order_tier,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS order_share_pct
FROM lesson15.orders
GROUP BY 1
ORDER BY revenue DESC;

-- 2. Safe Division with NULLIF + COALESCE (prevents ERROR: division by zero on the 3 $0.00 orders)
SELECT
    order_id,
    COALESCE(region, 'Unassigned') AS region_clean,
    net_amount,
    gross_margin,
    ROUND(gross_margin / NULLIF(net_amount, 0) * 100, 2) AS margin_pct_nullable,
    COALESCE(ROUND(gross_margin / NULLIF(net_amount, 0) * 100, 2), 0.00) AS margin_pct_report
FROM lesson15.orders
WHERE net_amount = 0 OR order_id IN ('ORD-2026-0001', 'ORD-2026-0002')
ORDER BY net_amount ASC, order_id ASC
LIMIT 6;

-- 3. COALESCE for Clean Regional Rollup (reconciles 100% to $45,095.24 control total)
SELECT
    COALESCE(region, 'Unassigned') AS region_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    COALESCE(ROUND(SUM(gross_margin) / NULLIF(SUM(net_amount), 0) * 100, 2), 0.00) AS blended_margin_pct
FROM lesson15.orders
GROUP BY 1
ORDER BY revenue DESC;

-- 4. Integer Division Trap vs Explicit ::NUMERIC Casting
SELECT
    COUNT(*) FILTER (WHERE net_amount >= 500) AS enterprise_orders,
    COUNT(*) AS total_orders,
    (COUNT(*) FILTER (WHERE net_amount >= 500) / COUNT(*)) AS broken_int_div,
    ROUND(
        100.0 * (COUNT(*) FILTER (WHERE net_amount >= 500))::NUMERIC / COUNT(*)::NUMERIC,
        2
    ) AS exact_enterprise_pct
FROM lesson15.orders;

-- 5. Casting Raw Text Columns to Typed DATE and NUMERIC
SELECT
    sku_id,
    CAST(effective_text AS DATE) AS effective_date,
    price_text::NUMERIC(10,2) AS list_price,
    ROUND(price_text::NUMERIC(10,2) * 0.90, 2) AS promo_price_10off
FROM lesson15.raw_price_import
ORDER BY effective_date;
