-- Stage 4, Lesson 14: SQL NULL & Three-Valued Logic Traps vs Fixes
SET search_path TO lesson14, public;

-- 1A. TRAP: = NULL evaluates to UNKNOWN -> returns 0 rows!
SELECT COUNT(*) AS eq_null_rows, ROUND(SUM(net_amount), 2) AS eq_null_rev
FROM orders
WHERE region = NULL;

-- 1B. FIX: IS NULL recovers all 9 unmapped orders ($796.73)
SELECT COUNT(*) AS is_null_rows, ROUND(SUM(net_amount), 2) AS is_null_rev
FROM orders
WHERE region IS NULL;

-- 2A. TRAP (#1 Source of Missing Rows): != 'West' silently drops NULL regions!
SELECT COUNT(*) AS neq_west_rows, ROUND(SUM(net_amount), 2) AS neq_west_rev
FROM orders
WHERE region != 'West';

-- 2B. FIX: IS DISTINCT FROM 'West' preserves all 180 non-West orders ($30,917.84)
SELECT COUNT(*) AS distinct_west_rows, ROUND(SUM(net_amount), 2) AS distinct_west_rev
FROM orders
WHERE region IS DISTINCT FROM 'West';

-- 3A. TRAP: NOT IN (subquery containing NULL) returns 0 rows!
SELECT COUNT(*) AS not_in_rows, ROUND(SUM(net_amount), 2) AS not_in_rev
FROM orders
WHERE region NOT IN (SELECT region FROM excluded_regions);

-- 3B. FIX: NOT EXISTS handles NULLs safely -> returns all 180 non-West orders ($30,917.84)
SELECT COUNT(*) AS not_exists_rows, ROUND(SUM(net_amount), 2) AS not_exists_rev
FROM orders o
WHERE NOT EXISTS (
    SELECT 1 FROM excluded_regions e WHERE e.region = o.region
);

-- 4. PostgreSQL 19 Sorting: DESC puts NULLs FIRST by default -> use NULLS LAST
SELECT order_id, region, net_amount
FROM orders
ORDER BY region DESC NULLS LAST, net_amount DESC, order_id ASC
LIMIT 6;
