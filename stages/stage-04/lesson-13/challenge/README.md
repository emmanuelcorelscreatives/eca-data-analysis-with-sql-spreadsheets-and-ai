# Stage 4, Lesson 13 Mini-Challenge: Deterministic December Top-5 High-Margin Query

Using lesson13.orders in PostgreSQL 19 (and verifying in DuckDB 2.0.1 LTS):
1. Filter for orders in order_month = '2026-12' where channel IN ('Online', 'B2B_Direct') AND net_amount >= 150.
2. Project order_id, region, channel, category, net_amount, gross_margin, and ROUND(gross_margin * 100.0 / net_amount, 2) AS margin_pct.
3. Sort deterministically by gross_margin DESC, order_id ASC and return the top 5 rows (LIMIT 5).
4. Verify against solution/challenge_solution.sql and python3 verify_lesson13.py.
