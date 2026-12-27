# Stage 4, Lesson 15: Business Categories with CASE, Safe Division (NULLIF/COALESCE) & Casting

Live PostgreSQL 19 + DuckDB 2.0.1 LTS lab for **Data Analysis 2027: SQL, Spreadsheets & AI**.

## Dataset & Control Totals
- `raw/harbormart_products_l15.csv` — 16 HarborMart SKUs
- `raw/harbormart_orders_l15.csv` — **249 orders** (246 paid orders + 3 `$0.00` warranty/promo replacements = **$45,095.24** exact control total; 10 `NULL` regions = 9 paid `$796.73` + 1 replacement `$0.00`)

## Lab Scripts
1. `sql/01_setup_case_cast_schema.sql` — Loads `lesson15.products`, `lesson15.orders`, and `lesson15.raw_price_import` into PostgreSQL 19.
2. `sql/02_case_nullif_coalesce_cast.sql` — Runs searched `CASE` tiering (Mid-Market `$16,678.60`, Standard `$14,929.64`, Enterprise `$13,487.00`, Promo / Replacement `$0.00`), safe division with `NULLIF` + `COALESCE`, regional `COALESCE(region, 'Unassigned')` rollup, integer division trap (`5 / 249 = 0`) vs explicit `::NUMERIC` casting (`2.01%`), and `CAST(... AS DATE)` / `::NUMERIC(10,2)` text parsing.
3. `sql/03_duckdb_parity_check.sql` — Confirms identical tier counts and `$0.00` revenue variance in DuckDB 2.0.1 LTS.
4. `challenge/` & `solution/` — Margin Health Bands mini-challenge (High Margin 80 orders / `$24,213.13`, Healthy 96 / `$14,883.03`, Watch 70 / `$5,999.08`, No Revenue 3 / `$0.00`).
5. `Lesson_15_Cheat_Sheet.pdf` — 1-page printable quick reference.

## Quick Verification
```bash
python3 verify_lesson15.py
```
