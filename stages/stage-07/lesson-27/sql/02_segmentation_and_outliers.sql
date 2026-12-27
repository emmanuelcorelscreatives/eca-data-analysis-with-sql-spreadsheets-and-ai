-- Lesson 27, Script 2: Segmentation & IQR Outlier Fencing in DuckDB 2.0 LTS
-- Separating Consumer retail orders from Enterprise B2B whales restores trustworthy averages.

.mode box

-- 1. Segment by customer_segment: watch the Mean/Median ratio drop back to ~1.00
SELECT
    customer_segment,
    COUNT(*)                                                                AS order_count,
    ROUND(AVG(order_value), 2)                                              AS mean_order,
    ROUND(MEDIAN(order_value), 2)                                           AS median_order,
    ROUND(AVG(order_value) / MEDIAN(order_value), 2)                        AS mean_to_median_ratio,
    ROUND(QUANTILE_CONT(order_value, 0.25), 2)                              AS p25,
    ROUND(QUANTILE_CONT(order_value, 0.75), 2)                              AS p75,
    ROUND(SUM(order_value), 2)                                              AS segment_revenue
FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
GROUP BY customer_segment
ORDER BY mean_order;

-- 2. Tukey IQR upper fence (Q3 + 1.5 * IQR): identify statistical outliers automatically
WITH stats AS (
    SELECT
        QUANTILE_CONT(order_value, 0.25) AS q1,
        QUANTILE_CONT(order_value, 0.75) AS q3,
        QUANTILE_CONT(order_value, 0.75) - QUANTILE_CONT(order_value, 0.25) AS iqr
    FROM read_csv('raw/harbormart_orders_l27.csv', header = true)
),
flagged AS (
    SELECT
        o.*,
        ROUND(s.q3 + 1.5 * s.iqr, 2) AS upper_fence,
        CASE WHEN o.order_value > s.q3 + 1.5 * s.iqr THEN 'OUTLIER' ELSE 'CORE' END AS fence_status
    FROM read_csv('raw/harbormart_orders_l27.csv', header = true) o
    CROSS JOIN stats s
)
SELECT
    fence_status,
    COUNT(*)                           AS order_count,
    MAX(upper_fence)                   AS iqr_upper_fence,
    ROUND(MIN(order_value), 2)         AS min_value,
    ROUND(AVG(order_value), 2)         AS mean_value,
    ROUND(MEDIAN(order_value), 2)      AS median_value,
    ROUND(MAX(order_value), 2)         AS max_value
FROM flagged
GROUP BY fence_status
ORDER BY fence_status;
