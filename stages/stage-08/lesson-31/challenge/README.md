# Lesson 31 Challenge: Debug a 3-Bug AI Return-Rate Query on Both Engines

## Your Mission
Write `solution/challenge_solution.sql` using a 3-order MRE (`$100`, `$200`, `$300` -> total `$600.00`), 5 shipment legs (creating a 1-to-many join fan-out), and a returns table containing `order_id = 202` plus one `NULL` row.

Prove in **both PostgreSQL 19 and DuckDB 2.0 LTS** that your audited query:
1. Pre-aggregates shipments to `order_id` grain so revenue equals **`$600.00`** (not inflated!).
2. Uses `NOT EXISTS` (not `NOT IN`) so non-returned order count equals **`2`** (not `0`!).
3. Casts to `DECIMAL` before dividing so return rate equals **`33.33`%** (not `0` in PostgreSQL!).
