# Stage 4, Lesson 16: Text Cleaning, Timestamps & Reporting Period Buckets (DATE_TRUNC, EXTRACT)

Live PostgreSQL 19 + DuckDB 2.0.1 LTS lab for **Data Analysis 2027: SQL, Spreadsheets & AI**. This is the Stage 4 finale.

## Dataset & Control Totals
- `raw/harbormart_products_l16.csv` — 16 HarborMart SKUs
- `raw/harbormart_orders_l16.csv` — **249 orders** (246 paid + 3 $0.00 warranty replacements = **$45,095.24**; 10 NULL regions)
- `raw/harbormart_raw_feed_l16.csv` — the same 249 orders with messy text: padded or mixed-case regions and channels, and mixed date formats (`YYYY-MM-DD`, `M/D/YYYY`, `DD-Mon-YYYY`)

## Lab Scripts
1. `sql/01_setup_text_time_schema.sql` — Loads `lesson16.products`, `lesson16.orders`, and `lesson16.raw_order_feed`.
2. `sql/02_text_clean_date_trunc_extract.sql` — Shows 19 dirty region labels, cleans them with `TRIM` + `INITCAP` into 6 regions, standardizes channels (Online 132, Store 89, B2B_Direct 28), parses mixed date text, and builds `DATE_TRUNC` month buckets plus `EXTRACT` quarter and weekday/weekend buckets.
3. `sql/03_duckdb_parity_check.sql` — Confirms the same region and month totals in DuckDB 2.0.1 LTS. DuckDB has no `INITCAP`, so the parity query uses `UPPER(LEFT(...)) || LOWER(SUBSTR(...))`.
4. `challenge/` & `solution/` — Quarterly reporting-period mini-challenge: 2026 Q4 = 234 orders / $40,495.24; 2027 Q1 = 15 orders / $4,600.00.
5. `Lesson_16_Cheat_Sheet.pdf` — 1-page printable quick reference.

## Quick Verification
```bash
python3 verify_lesson16.py
```
