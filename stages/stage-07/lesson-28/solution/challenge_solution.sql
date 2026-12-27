-- Lesson 28 Mini-Challenge Solution: Like-for-Like MTD Orders & Per-Arm 95% CIs
.mode box

-- Part A: Like-for-like Days 1-18 order count & revenue across Jan, Feb, and Mar 2026
SELECT
    sale_month,
    COUNT(*)                     AS mtd_days,
    SUM(order_count)             AS mtd_orders,
    ROUND(SUM(daily_revenue), 2) AS mtd_revenue,
    ROUND(AVG(daily_revenue), 2) AS mtd_avg_daily_rev
FROM read_csv('raw/harbormart_daily_sales_l28.csv', header = true)
WHERE day_of_month <= 18
GROUP BY sale_month
ORDER BY sale_month;

-- Part B: Per-arm 95% confidence interval (p +/- 1.96 * SE) showing how n shrinks uncertainty
SELECT
    experiment_name,
    arm,
    COUNT(*)                                                                  AS n,
    ROUND(100.0 * AVG(converted), 2)                                          AS rate_pct,
    ROUND(100.0 * 1.96 * SQRT(AVG(converted)*(1-AVG(converted))/COUNT(*)), 2) AS half_width_pp,
    ROUND(100.0 * (AVG(converted) - 1.96 * SQRT(AVG(converted)*(1-AVG(converted))/COUNT(*))), 2) AS ci95_low_pct,
    ROUND(100.0 * (AVG(converted) + 1.96 * SQRT(AVG(converted)*(1-AVG(converted))/COUNT(*))), 2) AS ci95_high_pct
FROM read_csv('raw/harbormart_promo_ab_l28.csv', header = true)
GROUP BY experiment_name, arm
ORDER BY n, arm;
