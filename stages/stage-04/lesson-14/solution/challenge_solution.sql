-- Stage 4, Lesson 14 Mini-Challenge Solution (PostgreSQL 19)
SET search_path TO lesson14, public;

-- Naive filter (silently drops 9 NULL-region orders worth $796.73!)
SELECT COUNT(*) AS naive_rows, ROUND(SUM(net_amount), 2) AS naive_rev_usd
FROM orders
WHERE region NOT IN ('West', 'East');

-- NULL-safe filter (preserves all 128 non-West, non-East orders totaling $23,366.58)
SELECT COUNT(*) AS safe_rows, ROUND(SUM(net_amount), 2) AS safe_rev_usd
FROM orders
WHERE region IS DISTINCT FROM 'West'
  AND region IS DISTINCT FROM 'East';

SELECT order_id, order_date, region, channel, net_amount
FROM orders
WHERE region IS DISTINCT FROM 'West'
  AND region IS DISTINCT FROM 'East'
ORDER BY net_amount DESC, order_id ASC
LIMIT 5;
