# Stage 1, Lesson 3: Set Up Your 2027 Analysis Workspace (PostgreSQL 19, DuckDB & Sheets)

**Course:** Data Analysis 2027: SQL, Spreadsheets & AI  
**Instructor:** Emmanuel Corels (Emmanuel Corels Academy)

## What You Will Build
- One predictable 4-folder workspace layout: `raw/` (read-only), `working/` (editable copies), `sql/` (repeatable scripts), and `outputs/` (regenerable exports).
- Verified **PostgreSQL 19.0** connection, clean `lesson03` schema inside `harbormart`, `sql/psqlrc` settings, `\dt`, and control-total smoke test (**1,000 orders**, **$212,471.00**).
- Verified **DuckDB 2.0.1 LTS** zero-ETL query directly over `raw/orders.csv` plus clean CSV (`outputs/lesson03_channel_check.csv`) and Parquet (`outputs/lesson03_control_total.parquet`) exports.
- Protected spreadsheet workspace (`workbooks/harbormart_l03_workspace.xlsx`) with UTF-8 import rules, read-only `raw_orders`, editable `working_orders`, and cross-tool `Control_Check` tab tying all three engines to **$212,471.00**.
- Reproducible verification script (`verify_workspace.sh`) and `.env.example` / `.gitignore` secrets hygiene.

## Quick Verification
```bash
cd stages/stage-01/lesson-03
psql -d harbormart -f sql/lesson03_setup.sql
bash verify_workspace.sh
```

## Files
- `Lesson_03_Cheat_Sheet.pdf` — 1-page Workspace Setup & Verification Checklist
- `raw/` — Untouched HarborMart Retail CSVs (`customers.csv`, `orders.csv`, `order_items.csv`)
- `sql/lesson03_setup.sql` — Clean `lesson03` schema & UTF-8 CSV load for PostgreSQL 19
- `sql/psqlrc` — Clean `psql` display settings and `search_path`
- `sql/lesson03_smoke_test.sql` — Row counts & control-total check
- `sql/lesson03_duckdb_check.sql` — Direct CSV query + CSV/Parquet export
- `workbooks/harbormart_l03_workspace.xlsx` — LibreOffice Calc / Excel workspace workbook
- `verify_workspace.sh` — One-command folder, version, SHA-256, SQL, DuckDB & `.env` verification
