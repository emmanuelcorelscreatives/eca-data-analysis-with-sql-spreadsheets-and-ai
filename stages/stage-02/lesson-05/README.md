# Stage 2, Lesson 5: Structured Tables, Sorting, Filtering & Bulletproof References

**Course:** Data Analysis 2027: SQL, Spreadsheets & AI  
**Instructor:** Emmanuel Corels (Emmanuel Corels Academy)

## What You Will Practice
- Keep one structured table: one header row, no merged cells, no blank separator rows, and consistent data types.
- See the broken single-column sort in `harbormart_orders_broken.xlsx`, where `order_total` moved but order IDs and customer tokens stayed put.
- Lock shared values with absolute references such as `=F2*$J$2`, and build a pricing matrix with mixed references such as `=$A4*(1-B$3)`.
- Filter the channel column and compare `SUBTOTAL(9, ...)`, `SUBTOTAL(3, ...)`, and plain `SUM(...)`.
- Cross-check the clean workbook against the Stage 1 working export with DuckDB 2.0.1 LTS.

## Quick Verification
```bash
cd stages/stage-02/lesson-05
python3 verify_lesson05.py
```

Expected:
- `LESSON 5 CHECK PASSED: 1000 orders | net 212,471.00 | tax 17,528.86 | gross 229,999.86 | spreadsheet = DuckDB 2.0.1 LTS | broken workbook flagged`

## Files
- `harbormart_orders_l05.xlsx` — Clean HarborMart orders workbook with Orders, Summary, and Pricing_Matrix sheets
- `harbormart_orders_broken.xlsx` — Failure-first workbook with a merged title, blank separator rows, a single-column sort, and sliding tax references
- `verify_lesson05.py` — DuckDB 2.0.1 LTS cross-check of spreadsheet net, tax, and gross totals
- `working/orders_enriched.parquet` — Privacy-safe Stage 1 working export: 1,000 December 2026 orders
- `Lesson_05_Cheat_Sheet.pdf` — 1-page structured table, sorting, filtering, and reference checklist
- `sql/l05_duckdb_control_totals.sql` — DuckDB 2.0.1 LTS control totals by all orders and by channel
- `challenge/` — Lesson 5 mini-challenge: repair the broken structured table, sort, filter, and references
- `solution/` — repaired workbook and expected control totals
