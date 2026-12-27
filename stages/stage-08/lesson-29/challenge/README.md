# Lesson 29 Mini-Challenge: PII Leak Audit & Schema-Aware Category Margin Query

## Your Task
1. Run `python3 scripts/scan_pii_leaks.py` on `raw/harbormart_customers_orders_l29.csv` vs `redacted/harbormart_orders_redacted_l29.csv` and `prompts/schema_aware_prompt.txt` to observe how the pre-flight PII gate blocks raw customer files and clears safe artifacts.
2. Write a DuckDB 2.0 LTS query against `redacted/harbormart_orders_redacted_l29.csv` (with explicit `DECIMAL(10,2)` types) returning one row per `category` with `order_count`, `distinct_customers`, `total_revenue`, `total_margin`, and `margin_pct` ordered by `total_revenue DESC`.

Compare with `solution/challenge_solution.sql` and run `python3 verify_lesson29.py`.
