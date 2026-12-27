# Stage 4, Lesson 14: SQL NULL & Three-Valued Logic (The #1 Source of Missing Rows)

Part of **Data Analysis 2027: SQL, Spreadsheets & AI** by Emmanuel Corels.

## What You Build & Audit
- **NULL-Aware PostgreSQL 19 Schema (sql/01_setup_null_schema.sql):** Loads HarborMart's 246 verified orders ($45,095.24) with true SQL NULLs for the 9 unmapped region rows ($796.73) and an excluded_regions table containing 'West' and NULL.
- **Three-Valued Logic Traps & Fixes (sql/02_null_traps_and_fixes.sql):** Proves live why = NULL returns 0 rows (IS NULL recovers 9 rows / $796.73), why != 'West' silently drops 9 NULL rows (171 rows / $30,121.11 vs. IS DISTINCT FROM 'West' at 180 rows / $30,917.84), why NOT IN (subquery_with_NULL) returns 0 rows (NOT EXISTS recovers all 180 rows), and how NULLS LAST controls PostgreSQL ORDER BY ... DESC sorting.
- **DuckDB 2.0.1 LTS Parity (sql/03_duckdb_null_parity.sql):** Confirms identical NULL counts, filtered totals, and $0.00 variance across both engines.
- **Verification Script:** Run python3 verify_lesson14.py.
- **Mini-Challenge & Cheat Sheet:** challenge/, solution/, and Lesson_14_Cheat_Sheet.pdf.
