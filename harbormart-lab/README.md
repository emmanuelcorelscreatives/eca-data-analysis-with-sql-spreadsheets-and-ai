# HarborMart Retail Lab

Synthetic retail data for **Data Analysis 2027: SQL, Spreadsheets & AI**.

This folder is the 2027 rebuild lab. Legacy course folders (`lessons/`, `practice/`, `runs/`) stay in place until the Lesson 10 purge milestone.

## What Lesson 1 checks

HarborMart leadership asks why December felt weak.

Compared with November 2026, December 2026 **gross sales rose 2.50%** (480,000 to 492,000), while **net revenue fell 7.53%** (438,000 to 405,000).

The drop is concentrated in **Apparel**:

| Category | November net | December net | Net change |
| --- | ---: | ---: | ---: |
| Apparel | 99,000 | 64,000 | -35,000 |
| Beauty | 54,500 | 51,500 | -3,000 |
| Grocery | 72,500 | 72,500 | 0 |
| Home | 83,000 | 84,000 | +1,000 |
| Electronics | 129,000 | 133,000 | +4,000 |

Apparel December returns rose from 4,000 to 28,000, and Apparel December discounts rose from 7,000 to 20,000.

## What Lesson 2 checks

Lesson 2 uses the `l02_*` tables in `data/lesson02/` to show table grain, keys, and silent data-type traps.

A naive join from `l02_orders` (1,000 orders) to `l02_order_items` (2,400 line items) repeats each order total once per line item. Shipping inflates from **$12,006.00** to **$28,710.00**, and revenue inflates from **$212,471.00** to **$599,139.00**, with no SQL error. The fix aggregates `l02_order_items` to order grain in a CTE before joining.

Lesson 2 files:

- `data/lesson02/l02_customers.csv`, `data/lesson02/l02_orders.csv`, `data/lesson02/l02_order_items.csv`
- `sql/lesson02_setup.sql` — PostgreSQL schema and load for the Lesson 2 tables
- `sql/lesson02_fanout_bug.sql` — failure-first join fan-out
- `sql/lesson02_fanout_fix.sql` — CTE aggregate-before-join fix
- `sql/lesson02_types_duckdb.sql` — DuckDB leading-zero, FLOAT vs DECIMAL, and 3-line audit checks
- `workbooks/harbormart_l02_types_trap.xlsx` — LibreOffice Calc type-trap workbook
- `../stages/stage-01/lesson-02/` — lesson notes, mini-challenge, solution, and 1-page cheat sheet

## Metric definitions

Returns are attributed to the month of the original order.

- **Gross sales** = quantity × unit price on completed order lines
- **Discounts** = discount_amount on those lines
- **Returns** = refund_amount tied to those lines
- **Net revenue** = gross sales − discounts − returns

## Layout

- `scripts/generate_harbormart_data.py` — deterministic generator (seed 2027)
- `data/clean/` — clean CSV and Parquet tables
- `data/messy/` — realistic messy CSV exports for later cleaning lessons
- `data/month1/` — November 2026 extract
- `data/month2/` — December 2026 extract
- `sql/01_schema.sql` — PostgreSQL schema
- `sql/02_load_data.sql` — load clean CSVs into PostgreSQL
- `sql/lesson01_decision_pack.sql` — DuckDB decision queries
- `workbooks/harbormart_l01_snapshot.xlsx` — spreadsheet snapshot with formulas
- `tests/test_lesson01.py` — control-total checks
- `data/lesson02/` — Lesson 2 customers, orders, and order items
- `sql/lesson02_setup.sql` — Lesson 2 PostgreSQL setup
- `sql/lesson02_fanout_bug.sql` — Lesson 2 join fan-out bug
- `sql/lesson02_fanout_fix.sql` — Lesson 2 CTE fix
- `sql/lesson02_types_duckdb.sql` — Lesson 2 DuckDB type checks
- `workbooks/harbormart_l02_types_trap.xlsx` — Lesson 2 spreadsheet type traps

## Run

```bash
python scripts/generate_harbormart_data.py
duckdb -c ".read sql/lesson01_decision_pack.sql"
psql -d harbormart -f sql/01_schema.sql
psql -d harbormart -f sql/02_load_data.sql
pytest -q tests/test_lesson01.py
```
