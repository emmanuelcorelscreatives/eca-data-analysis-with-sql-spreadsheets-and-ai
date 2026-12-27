-- Lesson 27, Script 1: Distributions, Mean vs Median & Quantiles in DuckDB 2.0 LTS
-- Why a single headline average hides right-skewed whale orders.

.mode box

-- 1. Overall headline summary: Mean vs Median, Quartiles (P25/P75), IQR, and Tail (P90/P95/P99)
SELECT
    COUNT(*)                                                                AS order_count,
    ROUND(AVG(order_value), 2)                                              AS mean_order,
    ROUND(MEDIAN(order_value), 2)                                           AS median_order,
    ROUND(AVG(order_value) / MEDIAN(order_value), 2)                        AS mean_to_median_ratio,
    ROUND(QUANTILE_CONT(order_value, 0.25), 2)                              AS p25,
    ROUND(QUANTILE_CONT(order_value, 0.75), 2)                              AS p75,
    ROUND(QUANTILE_CONT(order_value, 0.75) - QUANTILE_CONT(order_value, 0.25), 2) AS iqr,
    ROUND(QUANTILE_CONT(order_value, 0.90), 2)                              AS p90,
    ROUND(QUANTILE_CONT(order_value, 0.95), 2)                              AS p95,
    ROUND(MAX(order_value), 2)                                              AS max_order
FROM read_csv('raw/harbormart_orders_l27.csv', header = true);

-- 2. Distribution buckets: see where actual orders live vs where the dollars live
WITH bucketed AS (
    SELECT
        CASE
            WHEN order_value < 50   THEN '1. Under $50'
            WHEN order_value < 100  THEN '2. $50 to $99.99'
            WHEN order_value < 200  THEN '3. $100 to $199.99'
            WHEN order_value < 1000 THEN '4. $200 to $999.99'
            ELSE                         '5. $1,000+ (Whales)'
        END AS value_bucket,
        order_value
    FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
)
SELECT
    value_bucket,
    COUNT(*)                                                                AS orders,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2)                      AS order_share_pct,
    ROUND(SUM(order_value), 2)                                              AS total_revenue,
    ROUND(100.0 * SUM(order_value) / SUM(SUM(order_value)) OVER (), 2)      AS revenue_share_pct
FROM bucketed
GROUP BY value_bucket
ORDER BY value_bucket;
