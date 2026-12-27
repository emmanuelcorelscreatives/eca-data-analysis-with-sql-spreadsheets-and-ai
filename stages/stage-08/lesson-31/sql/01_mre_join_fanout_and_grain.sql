-- ============================================================================
-- Lesson 31 MRE 1: Join Fan-Out Double Counting & GROUP BY Grain Audit
-- Known hand-calculated answer:
--   3 orders: East ($100 + $150 = $250.00), West ($200.00) -> Total = $450.00
--   5 partial payments across those 3 orders -> Total paid = $450.00
-- ============================================================================
WITH orders_mre AS (
    SELECT 101 AS order_id, 'East' AS region, CAST(100.00 AS DECIMAL(10,2)) AS order_total
    UNION ALL SELECT 102, 'West', CAST(200.00 AS DECIMAL(10,2))
    UNION ALL SELECT 103, 'East', CAST(150.00 AS DECIMAL(10,2))
),
payments_mre AS (
    SELECT 1 AS pay_id, 101 AS order_id, CAST(60.00 AS DECIMAL(10,2)) AS paid_amt
    UNION ALL SELECT 2, 101, CAST(40.00 AS DECIMAL(10,2))
    UNION ALL SELECT 3, 102, CAST(120.00 AS DECIMAL(10,2))
    UNION ALL SELECT 4, 102, CAST(80.00 AS DECIMAL(10,2))
    UNION ALL SELECT 5, 103, CAST(150.00 AS DECIMAL(10,2))
),
-- [BROKEN AI SQL] Joining parent orders directly to 1-to-many payments inflates order_total!
ai_broken AS (
    SELECT
        'AI_BROKEN_FANOUT' AS variant,
        COUNT(*) AS row_count,
        SUM(o.order_total) AS reported_revenue,
        SUM(p.paid_amt) AS total_paid
    FROM orders_mre o
    JOIN payments_mre p ON o.order_id = p.order_id
),
-- [AUDITED FIX] Pre-aggregate payments to order_id grain BEFORE joining!
pay_by_order AS (
    SELECT order_id, COUNT(*) AS payment_parts, SUM(paid_amt) AS paid_amt
    FROM payments_mre
    GROUP BY order_id
),
audited_fixed AS (
    SELECT
        'AUDITED_PREAGG' AS variant,
        COUNT(*) AS row_count,
        SUM(o.order_total) AS reported_revenue,
        SUM(p.paid_amt) AS total_paid
    FROM orders_mre o
    JOIN pay_by_order p ON o.order_id = p.order_id
)
SELECT * FROM ai_broken
UNION ALL
SELECT * FROM audited_fixed
ORDER BY variant;
