# Stage 2, Lesson 8: Essential Formulas, Lookups & Dynamic Arrays for Analysis

Instructor: **Emmanuel Corels** — Emmanuel Corels Academy (Data Analysis 2027: SQL, Spreadsheets & AI)

## Files in This Lesson
- `raw/harbormart_orders_l08.csv` — 234 reconciled clean Q4 HarborMart orders (`$40,495.24`) from Lesson 7, enriched with `sku_id` (including 3 unmapped `SKU-LEGACY-99` rows) and `channel`.
- `raw/harbormart_sku_master.csv` — 12-SKU catalog intentionally unsorted by `sku_id`.
- `raw/harbormart_store_targets.csv` — Regional Q4 revenue targets.
- `raw/harbormart_vlookup_broken.xlsx` — Failure-first demo showing hardcoded column-shift, approximate-match distortion, and `#N/A` SUM poisoning.
- `work/harbormart_analysis_l08.xlsx` — Clean 6-tab LibreOffice Calc 26.8.3.1 workbook (`Orders`, `SKU_Master`, `Store_Targets`, `Enriched_Orders`, `KPI_Matrix`, `Dynamic_Arrays`) with zero formula errors and `$0.00` variance.
- `sql/l08_duckdb_parity.sql` — DuckDB 2.0.1 LTS parity audit (`LEFT JOIN` + `COALESCE`, `GROUP BY`, `SUM FILTER WHERE`, `ORDER BY`).
- `verify_lesson08.py` — Automated Calc-vs-DuckDB penny-exact cross-check.
- `challenge/` & `solution/` — 10-row Q1 Flash Sale Stage 2 mini-challenge.
- `Lesson_08_Cheat_Sheet.pdf` — 1-page printable quick reference.

## Quick Verification
```bash
python3 verify_lesson08.py
duckdb < sql/l08_duckdb_parity.sql
```
