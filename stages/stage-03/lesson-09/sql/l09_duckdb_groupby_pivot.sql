-- Lesson 9: Dynamic Aggregations with GROUP BY ROLLUP & PIVOT in DuckDB 2.0.1 LTS
-- Matches harbormart_dynamic_summary_l09.xlsx to $0.00 variance!

.echo on

-- 1. Baseline 234 Q4 Orders: GROUP BY ROLLUP(region)
SELECT
    COALESCE(region, 'GRAND TOTAL') AS region,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(SUM(cogs), 2) AS cogs,
    ROUND(SUM(gross_margin), 2) AS gross_margin,
    ROUND(100.0 * SUM(gross_margin) / SUM(net_amount), 1) AS gm_pct
FROM read_csv_auto('raw/harbormart_orders_enriched_l09.csv')
GROUP BY ROLLUP(region)
ORDER BY region IS NULL, region;

-- 2. Baseline 234 Q4 Orders: Live PIVOT (Region x Channel Cross-Tab)
PIVOT read_csv_auto('raw/harbormart_orders_enriched_l09.csv')
ON channel
USING ROUND(SUM(net_amount), 2)
GROUP BY region
ORDER BY region;

-- 3. Expansion Stress Test (234 Baseline + 12 Jan 2027 Expansion = 246 Orders)
WITH all_orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_enriched_l09.csv')
    UNION ALL
    SELECT * FROM read_csv_auto('raw/harbormart_expansion_batch.csv')
)
SELECT
    COALESCE(region, 'GRAND TOTAL') AS region,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(SUM(cogs), 2) AS cogs,
    ROUND(SUM(gross_margin), 2) AS gross_margin,
    ROUND(100.0 * SUM(gross_margin) / SUM(net_amount), 1) AS gm_pct
FROM all_orders
GROUP BY ROLLUP(region)
ORDER BY region IS NULL, region;

-- 4. Expanded Category Summary (Smart Home captured automatically!)
WITH all_orders AS (
    SELECT * FROM read_csv_auto('raw/harbormart_orders_enriched_l09.csv')
    UNION ALL
    SELECT * FROM read_csv_auto('raw/harbormart_expansion_batch.csv')
)
SELECT
    COALESCE(category, 'GRAND TOTAL') AS category,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue,
    ROUND(SUM(gross_margin), 2) AS gross_margin
FROM all_orders
GROUP BY ROLLUP(category)
ORDER BY category IS NULL, category;
