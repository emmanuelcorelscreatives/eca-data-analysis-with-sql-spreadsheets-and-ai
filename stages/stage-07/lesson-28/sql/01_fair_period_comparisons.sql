-- Lesson 28, Script 1: Fair Period Comparisons in DuckDB 2.0 LTS
-- Why raw month totals mislead (31d vs 28d vs 18d partial) and how run-rates, MTD, and weekday-weighting fix them.

.mode box

-- 1. NAIVE MONTH TOTALS vs DAILY RUN-RATE (fixes 31d vs 28d vs 18d partial month!)
WITH monthly AS (
    SELECT
        sale_month,
        COUNT(*)                                         AS days_in_data,
        SUM(CASE WHEN day_type = 'Weekend' THEN 1 ELSE 0 END) AS weekend_days,
        ROUND(SUM(daily_revenue), 2)                     AS raw_total_revenue,
        ROUND(SUM(daily_revenue) / COUNT(*), 2)          AS daily_run_rate
    FROM read_csv('raw/harbormart_daily_sales_l28.csv', header = true)
    GROUP BY sale_month
)
SELECT
    sale_month,
    days_in_data,
    weekend_days,
    raw_total_revenue,
    ROUND(100.0 * (raw_total_revenue / LAG(raw_total_revenue) OVER (ORDER BY sale_month) - 1), 2) AS naive_mom_pct,
    daily_run_rate,
    ROUND(100.0 * (daily_run_rate / LAG(daily_run_rate) OVER (ORDER BY sale_month) - 1), 2)       AS run_rate_mom_pct
FROM monthly
ORDER BY sale_month;

-- 2. LIKE-FOR-LIKE MTD (Days 1-18 across Jan, Feb, and Mar) + WEEKDAY-STANDARDIZED RATE (4/7 Weekday + 3/7 Weekend)
WITH mtd AS (
    SELECT
        sale_month,
        COUNT(*)                        AS mtd_days,
        ROUND(SUM(daily_revenue), 2)    AS mtd_1_to_18_rev
    FROM read_csv('raw/harbormart_daily_sales_l28.csv', header = true)
    WHERE day_of_month <= 18
    GROUP BY sale_month
),
day_type_avg AS (
    SELECT
        sale_month,
        AVG(CASE WHEN day_type = 'Weekday' THEN daily_revenue END) AS wkdy_avg,
        AVG(CASE WHEN day_type = 'Weekend' THEN daily_revenue END) AS wknd_avg
    FROM read_csv('raw/harbormart_daily_sales_l28.csv', header = true)
    GROUP BY sale_month
)
SELECT
    m.sale_month,
    m.mtd_days,
    m.mtd_1_to_18_rev,
    ROUND(100.0 * (m.mtd_1_to_18_rev / LAG(m.mtd_1_to_18_rev) OVER (ORDER BY m.sale_month) - 1), 2) AS mtd_mom_pct,
    ROUND((4.0 / 7.0) * d.wkdy_avg + (3.0 / 7.0) * d.wknd_avg, 2)                                   AS std_daily_rate,
    ROUND(100.0 * (((4.0/7.0)*d.wkdy_avg + (3.0/7.0)*d.wknd_avg)
          / LAG((4.0/7.0)*d.wkdy_avg + (3.0/7.0)*d.wknd_avg) OVER (ORDER BY m.sale_month) - 1), 2)  AS std_rate_mom_pct
FROM mtd m
JOIN day_type_avg d ON d.sale_month = m.sale_month
ORDER BY m.sale_month;
