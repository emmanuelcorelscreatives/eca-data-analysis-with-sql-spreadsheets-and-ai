-- Lesson 27, Script 3: Simpson's Paradox & Mix-Adjusted Conversion in DuckDB 2.0 LTS
-- How an imbalanced traffic mix reverses a genuine +5.00 pp win into a fake -10.00 pp loss.

.mode box

-- 1. NAIVE AGGREGATE (NO SEGMENTATION): looks like New_Checkout loses by -10.00 pp!
SELECT
    variant,
    COUNT(*)                                       AS sessions,
    SUM(converted)                                 AS conversions,
    ROUND(100.0 * SUM(converted) / COUNT(*), 2)    AS conversion_rate_pct
FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
GROUP BY variant
ORDER BY variant DESC;

-- 2. SEGMENTED BY DEVICE: New_Checkout actually WINS by +5.00 pp on BOTH Desktop AND Mobile!
WITH seg AS (
    SELECT
        device_segment,
        variant,
        COUNT(*)                                    AS sessions,
        SUM(converted)                              AS conversions,
        ROUND(100.0 * SUM(converted) / COUNT(*), 2) AS conversion_rate_pct
    FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
    GROUP BY device_segment, variant
)
SELECT
    device_segment,
    variant,
    sessions,
    ROUND(100.0 * sessions / SUM(sessions) OVER (PARTITION BY variant), 2) AS variant_mix_pct,
    conversions,
    conversion_rate_pct
FROM seg
ORDER BY device_segment, variant DESC;

-- 3. MIX-ADJUSTED (STRATIFIED) RATE: weight both variants by the combined 50/50 device share
WITH device_weights AS (
    SELECT
        device_segment,
        COUNT(*) * 1.0 / SUM(COUNT(*)) OVER () AS combined_weight
    FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
    GROUP BY device_segment
),
seg_rates AS (
    SELECT
        variant,
        device_segment,
        AVG(converted) AS seg_rate
    FROM read_csv('raw/harbormart_checkout_ab_l27.csv', header = true)
    GROUP BY variant, device_segment
)
SELECT
    r.variant,
    ROUND(100.0 * SUM(r.seg_rate * w.combined_weight), 2) AS mix_adjusted_rate_pct
FROM seg_rates r
JOIN device_weights w ON w.device_segment = r.device_segment
GROUP BY r.variant
ORDER BY r.variant DESC;
