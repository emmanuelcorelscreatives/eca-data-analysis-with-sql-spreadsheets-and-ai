# Stage 6, Lesson 24 (Project 2) — Deliver a Validated SQL Executive Analysis Pack

Capstone project for Stage 6 on HarborMart (`249` orders, `110` customers, `$45,095.24` net revenue, `$19,959.00` COGS, `$25,136.24` gross margin / `55.74%`) in PostgreSQL 19 and DuckDB 2.0.1 LTS.

## Lab Files
- `project/README.md` — Executive project brief and acceptance criteria.
- `sql/01_setup_project2_schema.sql` — loads `lesson24` schema in PostgreSQL 19.
- `sql/02_executive_analysis_pack.sql` — Cohort grain trap vs deduplicated retention matrix, category gross margin & share, and automated control-total validation gate.
- `sql/03_duckdb_parity_check.sql` — verifies identical results in DuckDB 2.0.1 LTS (`$0.00` revenue & margin variance).
- `starter/project2_starter.sql` & `solution/project2_solution.sql` — B2B vs Consumer segment profitability extension reconciled to control totals.
- `verify_lesson24.py` — automated verification across PostgreSQL 19 and DuckDB 2.0.1 LTS.
- `Lesson_24_Cheat_Sheet.pdf` — one-page executive SQL pack quick reference.
