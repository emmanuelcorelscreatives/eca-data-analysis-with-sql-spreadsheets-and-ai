-- Stage 4, Lesson 13 Mini-Challenge Solution (PostgreSQL 19)
SET search_path TO lesson13, public;

SELECT COUNT(*) AS matching_orders, ROUND(SUM(net_amount), 2) AS matching_rev_usd
FROM orders
WHERE order_month = '2026-12'
  AND channel IN ('Online', 'B2B_Direct')
  AND net_amount >= 150;

SELECT
    order_id, region, channel, category, net_amount, gross_margin,
    ROUND(gross_margin * 100.0 / net_amount, 2) AS margin_pct
FROM orders
WHERE order_month = '2026-12'
  AND channel IN ('Online', 'B2B_Direct')
  AND net_amount >= 150
ORDER BY gross_margin DESC, order_id ASC
LIMIT 5;
