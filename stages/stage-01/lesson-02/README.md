# Stage 1, Lesson 2: Tables, Keys, Grain & Data Types

**Course:** Data Analysis 2027: SQL, Spreadsheets & AI  
**Instructor:** Emmanuel Corels (Emmanuel Corels Academy)

## What You Will Learn
- How to state the **grain** (what one row represents) of every table before writing a join.
- Primary keys, foreign keys, and natural composite keys (`(order_id, line_number)`).
- Why a naive 1-to-many join (`l02_orders` to `l02_order_items`) silently inflates shipping from **$12,006.00** to **$28,710.00** (2.39x) and revenue from **$212,471.00** to **$599,139.00** (2.82x).
- Three silent data-type traps: leading zeros stripped from ZIP/SKU codes, `FLOAT` rounding drift vs `NUMERIC(12,2)`, and ambiguous text dates + spreadsheet text numbers silently skipped by `SUM()`.
- The 3-line Production Reality Check (`row_count`, `distinct_key_count`, `metric_control_total`).

## Files
- `Lesson_02_Cheat_Sheet.pdf` — 1-page Grain, Keys & Data-Type Checklist
- `harbormart-lab/sql/lesson02_setup.sql` — PostgreSQL 19 schema & load
- `harbormart-lab/sql/lesson02_fanout_bug.sql` — Failure-first join fan-out bug
- `harbormart-lab/sql/lesson02_fanout_fix.sql` — CTE aggregate-before-join fix
- `harbormart-lab/sql/lesson02_types_duckdb.sql` — DuckDB 2.0.1 data-type & grain checks
- `harbormart-lab/workbooks/harbormart_l02_types_trap.xlsx` — LibreOffice Calc / Excel type-trap workbook
- `challenge/` and `solution/` — Mini-challenge on customer-level grain & shipping audit
