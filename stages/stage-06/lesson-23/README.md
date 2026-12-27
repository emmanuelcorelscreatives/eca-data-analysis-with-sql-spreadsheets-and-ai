# Stage 6, Lesson 23 — Running Totals, Explicit Frames, LAG/LEAD & Period-over-Period Growth

Continues HarborMart (`249` orders, `$45,095.24` control total across `6` months: `2026-10` to `2027-03`) in PostgreSQL 19 and DuckDB 2.0.1 LTS.

## Lab Scripts
- `sql/01_setup_frames_lag_schema.sql` — loads `lesson23` schema in PostgreSQL 19.
- `sql/02_running_totals_frames_lag_lead.sql` — demonstrates default `RANGE` vs explicit `ROWS` frame behavior on same-day ties, monthly running totals, 3-month rolling averages, `LAG()`/`LEAD()`, and `NULLIF`-safe MoM growth.
- `sql/03_duckdb_parity_check.sql` — verifies identical results in DuckDB 2.0.1 LTS (`$0.00` variance).
- `challenge/README.md` & `solution/challenge_solution.sql` — channel-partitioned running totals and MoM deltas.
- `verify_lesson23.py` — automated verification across PostgreSQL 19 and DuckDB 2.0.1 LTS.
- `Lesson_23_Cheat_Sheet.pdf` — one-page quick reference.
