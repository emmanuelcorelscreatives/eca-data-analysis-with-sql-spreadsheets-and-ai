# Stage 3, Lesson 10: Building & Auditing Pivot Tables Without Hidden Filter Traps

**Course:** Data Analysis 2027: SQL, Spreadsheets & AI — Emmanuel Corels Academy  
**Instructor:** Emmanuel Corels

## What's Inside
- `raw/harbormart_orders_q4_l10.csv` — 234-order Q4 HarborMart baseline (`$40,495.24` revenue).
- `raw/harbormart_jan_batch_l10.csv` — 12 January expansion orders (`$4,600.00` revenue, adding Southwest).
- `raw/harbormart_text_typed_trap.csv` — 234-order table with 6 text-typed `net_amount` rows.
- `raw/harbormart_pivot_traps_broken.ods` & `.xlsx` — Real LibreOffice Calc DataPilot / Excel PivotTable workbook demonstrating Trap 1 (stale source range `-$4,600.00`), Trap 2 (hidden West region filter `-$14,177.40`), and Trap 3 (Count vs Sum default on text-typed numbers).
- `work/harbormart_pivot_audited_l10.ods` & `.xlsx` — Refreshed, reconciled 246-order Pivot Table (`$45,095.24`) with a 4-point Audit Control Panel and `Excel365_Notes` reference tab.
- `sql/l10_duckdb_pivot_audit.sql` — DuckDB 2.0.1 LTS `GROUP BY ROLLUP` and `PIVOT` parity queries.
- `verify_lesson10.py` — Automated parity checker confirming native DataPilot/`.xlsx` PivotTable objects and `$0.00` variance.
- `challenge/` & `solution/` — Warehouse Freight Pivot Audit mini-challenge.
- `Lesson_10_Cheat_Sheet.pdf` — 1-page printable Pivot Table Audit Cheat Sheet.

## Run Verification
```bash
python3 verify_lesson10.py
duckdb < sql/l10_duckdb_pivot_audit.sql
```
