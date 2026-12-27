# Stage 5, Lesson 17 Lab: GROUP BY, Output Grain, WHERE vs HAVING & FILTER

HarborMart orders: 249 rows, control total $45,095.24, including 3 zero-dollar replacements and 10 NULL regions.

## Files

- `sql/01_setup_groupby_schema.sql` loads `raw/harbormart_products_l17.csv` and `raw/harbormart_orders_l17.csv` into schema `lesson17`.
- `sql/02_groupby_grain_having_filter.sql` shows region grain (6 rows), the GROUP BY error when `channel` is selected but not grouped, region-by-channel grain (19 rows), WHERE before grouping, HAVING after aggregation, and FILTER for paid versus zero-dollar orders.
- `sql/03_duckdb_parity_check.sql` repeats the region rollup, HAVING filter, and FILTER counts in DuckDB 2.0.1 LTS.
- `challenge/` asks for channel grain with FILTER and HAVING revenue above $10,000.
- `solution/challenge_solution.sql` returns Online 132 / $17,823.76, B2B_Direct 27 / $16,221.03, and Store 89 / $11,050.45.
- `verify_lesson17.py` checks the control total, grains, HAVING, FILTER, challenge, and DuckDB row count.
- `Lesson_17_Cheat_Sheet.pdf` is the one-page reference.

Run from this folder:

```bash
psql -d harbormart -f sql/01_setup_groupby_schema.sql
psql -d harbormart -f sql/02_groupby_grain_having_filter.sql
duckdb -c ".read sql/03_duckdb_parity_check.sql"
python3 verify_lesson17.py
```
