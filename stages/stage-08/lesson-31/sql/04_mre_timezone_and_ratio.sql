-- ============================================================================
-- Lesson 31 MRE 4: Timezone & DATE_TRUNC Month Boundary + Cross-Engine Division
-- ============================================================================
WITH tz_mre AS (
    SELECT
        'ORD-901' AS order_id,
        TIMESTAMPTZ '2027-02-01 01:30:00+00' AS created_utc,
        3 AS converted_cnt,
        4 AS total_cnt
)
SELECT
    order_id,
    CAST(DATE_TRUNC('month', created_utc AT TIME ZONE 'UTC') AS DATE) AS ai_utc_month,
    CAST(DATE_TRUNC('month', created_utc AT TIME ZONE 'America/Chicago') AS DATE) AS audited_chicago_month,
    CAST(ROUND(CAST(converted_cnt AS DECIMAL(10,4)) / NULLIF(total_cnt, 0), 4) AS DECIMAL(10,4)) AS audited_safe_ratio
FROM tz_mre;
