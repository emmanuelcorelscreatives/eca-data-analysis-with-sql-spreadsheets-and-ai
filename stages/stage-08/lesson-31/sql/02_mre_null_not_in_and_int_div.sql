-- ============================================================================
-- Lesson 31 MRE 2: NULL in NOT IN (3-Valued Logic) & Integer Division Audit
-- Known hand-calculated answers:
--   4 customers (C1..C4), 1 refunded customer (C2) + 1 NULL guest refund
--   -> Non-refunded customers = 3 (C1, C3, C4)
--   -> Conversion rate for 3 of 4 = 0.7500 (75.00%)
-- ============================================================================
WITH cust_mre AS (
    SELECT 'C1' AS customer_id
    UNION ALL SELECT 'C2'
    UNION ALL SELECT 'C3'
    UNION ALL SELECT 'C4'
),
refunds_mre AS (
    SELECT 'C2' AS customer_id
    UNION ALL SELECT NULL
),
ai_not_in AS (
    -- BROKEN AI SQL: NOT IN returns 0 rows whenever the subquery contains ANY NULL!
    SELECT 'AI_BROKEN_NOT_IN' AS check_name, COUNT(*) AS cust_count
    FROM cust_mre
    WHERE customer_id NOT IN (SELECT customer_id FROM refunds_mre)
),
audited_not_exists AS (
    -- AUDITED FIX: NOT EXISTS handles NULLs safely in both PostgreSQL and DuckDB
    SELECT 'AUDITED_NOT_EXISTS' AS check_name, COUNT(*) AS cust_count
    FROM cust_mre c
    WHERE NOT EXISTS (
        SELECT 1 FROM refunds_mre r WHERE r.customer_id = c.customer_id
    )
)
SELECT * FROM ai_not_in
UNION ALL
SELECT * FROM audited_not_exists
ORDER BY check_name;
