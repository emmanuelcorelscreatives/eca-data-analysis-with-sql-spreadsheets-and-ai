# Stage 6, Lesson 21 — Common Table Expressions (CTEs), EXISTS, UNION ALL & Reusable Views

Kickoff lesson of **Stage 6: Readable SQL — CTEs, Window Functions & Project 2**. Continues the HarborMart dataset (`249` orders, `$45,095.24` control total, `277` parcels totaling `$2,818.00`).

## Lab Scripts
- `sql/01_setup_stage6_schema.sql` — loads `lesson21` schema in PostgreSQL 19.
- `sql/02_ctes_exists_union_views.sql` — demonstrates linear CTE pipelines, the `NOT IN` NULL trap vs `EXISTS`/`NOT EXISTS`, `UNION` silent row loss vs `UNION ALL`, and creating the reusable `lesson21.v_orders_reconciled` view.
- `sql/03_duckdb_parity_check.sql` — confirms identical results in DuckDB 2.0.1 LTS (`$0.00` variance).
- `challenge/README.md` & `solution/challenge_solution.sql` — two-row parcel scorecard using `v_orders_reconciled` and `UNION ALL`.
- `verify_lesson21.py` — automated verification across PostgreSQL 19 and DuckDB 2.0.1 LTS.
- `Lesson_21_Cheat_Sheet.pdf` — one-page Stage 6 reference.
