# Stage 7, Lesson 25 — Querying Large CSV, JSON & Parquet Files Directly with DuckDB 2.0 LTS

First lesson of Stage 7 on HarborMart (`249` orders, `$45,095.24` net revenue, `$25,136.24` gross margin) across **CSV**, **NDJSON (with nested `shipping_meta` struct)**, and **ZSTD Parquet** in DuckDB 2.0.1 LTS, reconciled against PostgreSQL 19.

## Lab Files
- `raw/harbormart_orders_l25.{csv,json,parquet}` — identical 249 HarborMart orders in all 3 formats.
- `sql/01_setup_pg19_control.sql` — loads `lesson25.orders` in PostgreSQL 19 as the control-total baseline.
- `sql/02_query_csv_json_parquet.sql` — compares `DESCRIBE` type inference (CSV `DOUBLE` vs Parquet `DECIMAL(10,2)`), overrides CSV types explicitly, checks 3-format `UNION ALL` parity, and queries nested JSON structs.
- `sql/03_parquet_columnar_benchmark.sql` — generates 50,000 events as CSV (~4.8 MB) vs ZSTD Parquet (~92 KB, >50x smaller) and runs columnar projection pushdown.
- `challenge/README.md` & `solution/challenge_solution.sql` — expedited JSON carrier summary reconciled via window total (`63` orders, `$9,013.82`).
- `verify_lesson25.py` — automated verification across PostgreSQL 19 and DuckDB 2.0.1 LTS.
- `Lesson_25_Cheat_Sheet.pdf` — one-page quick reference.
