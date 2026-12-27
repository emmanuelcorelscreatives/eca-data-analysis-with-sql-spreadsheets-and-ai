-- Lesson 27 Mini-Challenge Solution: Channel Skew Audit & Traffic-Mix Proof
.mode box

-- Part A: Which sales channels are distorted by Enterprise whale orders?
SELECT
    channel,
    COUNT(*)                                                                AS order_count,
    ROUND(AVG(order_value), 2)                                              AS mean_order,
    ROUND(MEDIAN(order_value), 2)                                           AS median_order,
    ROUND(AVG(order_value) / MEDIAN(order_value), 2)                        AS mean_to_median_ratio,
    ROUND(QUANTILE_CONT(order_value, 0.90), 2)                              AS p90_order,
    ROUND(QUANTILE_CONT(order_value, 0.75) - QUANTILE_CONT(order_value, 0.25), 2) AS iqr,
    CASE
        WHEN AVG(order_value) / MEDIAN(order_value) > 1.50 THEN 'WHALE_SKEWED'
        ELSE 'BALANCED'
    END                                                                     AS skew_flag
FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
GROUP BY channel
ORDER BY mean_to_median_ratio DESC;

-- Part B: Exact device-mix imbalance driving Simpson's Paradox
SELECT
    variant,
    SUM(CASE WHEN device_segment = 'Desktop' THEN 1 ELSE 0 END) AS desktop_sessions,
    SUM(CASE WHEN device_segment = 'Mobile'  THEN 1 ELSE 0 END) AS mobile_sessions,
    ROUND(100.0 * SUM(CASE WHEN device_segment = 'Mobile' THEN 1 ELSE 0 END) / COUNT(*), 2) AS mobile_share_pct
FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
GROUP BY variant
ORDER BY variant DESC;
