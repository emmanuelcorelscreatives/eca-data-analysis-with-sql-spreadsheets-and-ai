# Lesson 15 Mini-Challenge: Margin Health Bands with CASE, NULLIF, COALESCE & Casting

## Business Brief
HarborMart Finance wants a **Margin Health Band** report across all **249 orders** in `lesson15.orders` (including the 3 `$0.00` warranty replacements and 10 `NULL`-region orders) without crashing on division by zero or truncating percentages via integer division.

## Requirements
Write a single PostgreSQL 19 query against `lesson15.orders` that:
1. Classifies every order into `margin_band` using searched `CASE` + `NULLIF(net_amount, 0)`:
   - `'No Revenue'` when `net_amount = 0`
   - `'High Margin (>= 60%)'` when `gross_margin / NULLIF(net_amount, 0) >= 0.60`
   - `'Healthy (40-59.99%)'` when `gross_margin / NULLIF(net_amount, 0) >= 0.40`
   - `'Watch (< 40%)'` for all remaining paid orders
2. Returns `margin_band`, `orders`, `revenue` (`ROUND(SUM(net_amount), 2)`), and `order_share_pct` computed with explicit `::NUMERIC` casting (rounded to 2 decimals).
3. Orders results by `revenue DESC`.

Check your result against `../solution/challenge_solution.sql`.
