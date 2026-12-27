# Lesson 33: Clean SQL Exports & Refreshable Workbooks (`IMPORTCSV`, Power Query & Refresh Runbooks)

**Stage 9 opener: Repeatable SQL-to-Spreadsheet Pipelines, Dashboards & Project 3**

## What You Will Learn
Ad-hoc copy-paste exports break quietly: display formatting adds thousands separators (numbers arrive as text), `DD/MM/YYYY` dates are ambiguous, and column order drifts. This lab builds a clean export contract and a refreshable workbook that proves its totals after every refresh.

1. **Why copy-paste breaks** (`scripts/show_copypaste_breakage.py`): the naive formatted PostgreSQL export (`sql/01_naive_formatted_export_postgres.sql`) loads `net_revenue` as text; a coerced sum silently drops to 58,625.05 instead of 59,750.85.
2. **Clean typed exports** from PostgreSQL 19 (`\copy`, `sql/02_clean_export_postgres.sql`) and DuckDB 2.0 LTS (`COPY ... TO`, CSV + Parquet, `sql/03_clean_export_duckdb.sql`): explicit column order, ISO dates, `DECIMAL(12,2)`, UTF-8, stable headers, `ORDER BY order_id`. The two CSV exports are byte-identical.
3. **Export contract check** (`scripts/check_export_contract.py`).
4. **Refreshable workbook** (`scripts/build_refreshable_workbook.py`): `orders`, `summary` (COUNTIFS/SUMIFS by region, control totals, a PASS/FAIL refresh check) and `refresh_log`.
5. **Refresh + totals check** (`scripts/refresh_workbook.py`): reloads the export, recalculates for real with **LibreOffice headless**, compares with SQL. Initial Q1 2027: 180 orders, 59,750.85. After the April 2027 batch: 204 orders, 74,830.05.
6. **Refresh runbook**: `runbook/REFRESH_RUNBOOK.md`.

> **Excel-only pieces:** `excel/IMPORTCSV_reviewed_formula.txt` and `excel/power_query_clean_csv_reviewed.m` are reviewed Excel code. Excel is not installed on the lab machine, so they are not executed; the equivalent reload logic is verified with pandas, openpyxl and LibreOffice headless. No Excel UI output is simulated.

## Data
- `data/harbormart_q1_2027_orders.csv`: 180 anonymized Q1 2027 orders (2027-01-01 .. 2027-03-31).
- `data/harbormart_april_2027_refresh_batch.csv`: 24 new April 2027 orders (the refresh batch).

## Quick Start
```bash
python3 verify_lesson33.py
```

Requires `psql`/`createdb` (PostgreSQL 19, local user), the `duckdb` CLI, `soffice` (LibreOffice), `pandas` and `openpyxl`.
