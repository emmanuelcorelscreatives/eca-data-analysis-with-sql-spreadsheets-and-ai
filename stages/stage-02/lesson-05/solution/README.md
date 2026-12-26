# Stage 2, Lesson 5 Mini-Challenge — Solution

The repaired workbook is `solution/harbormart_orders_l05.xlsx`.

- `Orders` is one structured table: header in row 1, no merged cells, no blank separator rows, 1,000 orders sorted as complete rows.
- `ORD-2026-0001` is paired with net **419**, not the single-column-sort value 615.
- Tax formula is `=F2*$J$2` (absolute lock on the 8.25% rate in `$J$2`).
- Pricing matrix uses mixed references `=$A4*(1-B$3)`.
- Web filter: `SUBTOTAL(9, ...)` = **$74,008.00** for **334** visible orders; plain `SUM` = **$212,471.00**.

Run from `stages/stage-02/lesson-05/`:

```bash
python3 verify_lesson05.py
duckdb -c ".read sql/l05_duckdb_control_totals.sql"
```

Expected:

```text
LESSON 5 CHECK PASSED: 1000 orders | net 212,471.00 | tax 17,528.86 | gross 229,999.86 | spreadsheet = DuckDB 2.0.1 LTS | broken workbook flagged
```
