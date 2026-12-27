# Lesson 17 Mini-Challenge: Channel Grain, HAVING & FILTER

Use the HarborMart orders in `lesson17.orders` (249 orders, $45,095.24).

1. Group by `channel`. Return `orders`, `paid_orders` with `COUNT(*) FILTER (WHERE net_amount > 0)`, and `revenue`.
2. Keep only channels whose revenue is greater than 10,000, using `HAVING`, not `WHERE`.
3. Confirm the kept channels still reconcile: the three channels above $10,000 should be Online, B2B_Direct, and Store.

Write your query before opening `solution/challenge_solution.sql`.
