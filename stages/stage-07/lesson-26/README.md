# Stage 7, Lesson 26 — Bridging DuckDB & PostgreSQL 19 (Zero-ETL Local Exploration & COPY Pipelines)

Connects DuckDB 2.0.1 LTS directly to PostgreSQL 19 (`harbormart` database, `lesson26` schema: `249` orders, `10` NULL-region orders, `$45,095.24` net revenue, `$25,136.24` gross margin) using DuckDB's `postgres` extension (`ATTACH`), Parquet/CSV `COPY` pipelines, and 3-way control-total parity checks.

## Lab Files
- `sql/01_setup_pg19_bridge_schema.sql` — loads `lesson26.orders`, `lesson26.regions`, and target `lesson26.channel_region_mart` in PostgreSQL 19.
- `sql/02_duckdb_pg_attach_bridge.sql` — live `ATTACH ... (TYPE POSTGRES, READ_ONLY)`, `DESCRIBE` type-mapping check, Parquet vs CSV NULL-handling trap, and cross-engine PG19 + local CSV join.
- `sql/03_copy_pipeline_and_parity.sql` — bidirectional DuckDB -> PG19 mart write-back + Parquet export + 3-way control-total parity gate (`$0.00` variance).
- `challenge/README.md` & `solution/challenge_solution.sql` — live read-only `ATTACH` category & NULL-region audit.
- `verify_lesson26.py` — automated end-to-end verification across PostgreSQL 19 and DuckDB 2.0.1 LTS.
- `Lesson_26_Cheat_Sheet.pdf` — one-page quick reference.
