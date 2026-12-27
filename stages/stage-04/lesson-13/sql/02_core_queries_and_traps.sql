-- Stage 4, Lesson 13: Core Queries (SELECT, WHERE, ORDER BY, LIMIT) & Precedence Trap
SET search_path TO lesson13, public;

-- A. TRAP: Unparenthesized OR/AND precedence bug!
SELECT COUNT(*) AS trap_row_count, ROUND(SUM(net_amount), 2) AS trap_rev_usd
FROM orders
WHERE region = 'West' OR region = 'North' AND net_amount >= 150;

-- B. FIXED: Parenthesized / IN (...) filter for West & North orders >= $150
SELECT COUNT(*) AS fixed_row_count, ROUND(SUM(net_amount), 2) AS fixed_rev_usd
FROM orders
WHERE region IN ('West', 'North')
  AND net_amount >= 150;

-- C. Explicit SELECT projection + deterministic ORDER BY + LIMIT 5
SELECT
    order_id, order_date, region, channel, category, net_amount, gross_margin,
    ROUND(gross_margin * 100.0 / net_amount, 2) AS margin_pct
FROM orders
WHERE region IN ('West', 'North')
  AND net_amount >= 150
ORDER BY net_amount DESC, order_id ASC
LIMIT 5;
