-- ============================================================================
-- Lesson 31 MRE 3: Window Frame Defaults (RANGE vs ROWS) & Timezone DATE_TRUNC
-- Known hand-calculated answers:
--   Tied dates on 2027-01-02 ($50, $50):
--     Default RANGE frame gives 100, 200, 200, 400 (clumps ties!)
--     Explicit ROWS frame gives 100, 150, 200, 400 (true row-by-row running total)
--   UTC timestamp '2027-02-01 01:30:00+00' = '2027-01-31 19:30:00' in America/Chicago!
-- ============================================================================
WITH sales_mre AS (
    SELECT 1 AS sale_id, DATE '2027-01-01' AS sale_date, CAST(100.00 AS DECIMAL(10,2)) AS amt
    UNION ALL SELECT 2, DATE '2027-01-02', CAST(50.00 AS DECIMAL(10,2))
    UNION ALL SELECT 3, DATE '2027-01-02', CAST(50.00 AS DECIMAL(10,2))
    UNION ALL SELECT 4, DATE '2027-01-03', CAST(200.00 AS DECIMAL(10,2))
)
SELECT
    sale_id,
    sale_date,
    amt,
    -- BROKEN AI DEFAULT: implicitly RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    SUM(amt) OVER (ORDER BY sale_date) AS ai_default_range_sum,
    -- AUDITED FIX: deterministic tie-breaker + explicit ROWS frame
    SUM(amt) OVER (
        ORDER BY sale_date, sale_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS audited_rows_sum
FROM sales_mre
ORDER BY sale_id;
