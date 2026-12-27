# Stage 6, Lesson 22 — Window Functions Foundations (OVER, ROW_NUMBER, RANK, DENSE_RANK)

Continues HarborMart (`249` orders, `$45,095.24` control total, `5` categories, `16` SKUs) in PostgreSQL 19 and DuckDB 2.0.1 LTS.

## Lab Scripts
- `sql/01_setup_window_schema.sql` — loads `lesson22` schema in PostgreSQL 19.
- `sql/02_window_foundations_ranking.sql` — demonstrates `OVER ()` and `OVER (PARTITION BY ...)` without row collapse, `ROW_NUMBER()` vs `RANK()` vs `DENSE_RANK()` on real revenue ties, and Top-2 SKUs per Category via CTE + `WHERE rn <= 2`.
- `sql/03_duckdb_parity_check.sql` — verifies identical results in DuckDB 2.0.1 LTS (`$0.00` variance).
- `challenge/README.md` & `solution/challenge_solution.sql` — #1 top-selling SKU per category with `cat_rev` and `pct_of_cat`.
- `verify_lesson22.py` — automated verification across PostgreSQL 19 and DuckDB 2.0.1 LTS.
- `Lesson_22_Cheat_Sheet.pdf` — one-page quick reference.
