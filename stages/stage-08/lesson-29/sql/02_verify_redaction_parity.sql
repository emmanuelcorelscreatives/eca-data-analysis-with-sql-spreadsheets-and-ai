-- Lesson 29, Script 2: Verify Redaction Control-Total Parity ($0.00 Variance)
-- Dropping and pseudonymizing PII must NEVER change order count, distinct customers, revenue, or margin.

.mode box

WITH raw_totals AS (
    SELECT
        'RAW_WITH_PII'                 AS source_dataset,
        COUNT(*)                       AS orders,
        COUNT(DISTINCT customer_id)    AS distinct_customers,
        SUM(net_revenue)               AS total_revenue,
        SUM(gross_margin)              AS total_margin
    FROM read_csv(
        'raw/harbormart_customers_orders_l29.csv',
        header = true,
        types = {'net_revenue': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
    )
),
red_totals AS (
    SELECT
        'REDACTED_SAFE'                AS source_dataset,
        COUNT(*)                       AS orders,
        COUNT(DISTINCT customer_token) AS distinct_customers,
        SUM(net_revenue)               AS total_revenue,
        SUM(gross_margin)              AS total_margin
    FROM read_csv(
        'redacted/harbormart_orders_redacted_l29.csv',
        header = true,
        types = {'net_revenue': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
    )
)
SELECT * FROM raw_totals
UNION ALL
SELECT * FROM red_totals
UNION ALL
SELECT
    'VARIANCE (RAW - REDACTED)'        AS source_dataset,
    r.orders - d.orders                AS orders,
    r.distinct_customers - d.distinct_customers AS distinct_customers,
    r.total_revenue - d.total_revenue  AS total_revenue,
    r.total_margin - d.total_margin    AS total_margin
FROM raw_totals r CROSS JOIN red_totals d;
