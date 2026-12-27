# Stage 4, Lesson 14 Mini-Challenge: Exclude West & East Without Dropping NULL Regions

Using lesson14.orders in PostgreSQL 19 (and verifying in DuckDB 2.0.1 LTS):
1. Compare naive WHERE region NOT IN ('West', 'East') against a NULL-safe filter (WHERE region IS DISTINCT FROM 'West' AND region IS DISTINCT FROM 'East').
2. Confirm how many rows and dollars the naive filter silently drops (9 NULL-region orders worth $796.73).
3. Return the verified NULL-safe count (128 orders) and net revenue ($23,366.58), plus the top 5 orders sorted deterministically with ORDER BY net_amount DESC, order_id ASC LIMIT 5.
4. Verify against solution/challenge_solution.sql and python3 verify_lesson14.py.
