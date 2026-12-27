# HarborMart Refresh Runbook (Lesson 33)

**Owner:** Data analyst on duty · **Frequency:** after every new order batch · **Tools:** PostgreSQL 19, DuckDB 2.0 LTS, Python (pandas, openpyxl), LibreOffice headless (or Excel for Microsoft 365)

## Export contract (every export must satisfy all of these)
1. UTF-8, no BOM, comma delimiter, exactly one header row.
2. Stable headers in this order: `order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin`.
3. Dates as ISO 8601 `YYYY-MM-DD`.
4. Money as plain decimals with exactly 2 decimals, decimal point, **no thousands separators**, no currency symbols.
5. Rows sorted by `order_id`; `order_id` unique.
6. PostgreSQL and DuckDB exports byte-identical; Parquet keeps `DATE` and `DECIMAL(12,2)` types.

## Steps
| # | Step | Command (run from the lab folder) | Expected result |
|---|------|-----------------------------------|-----------------|
| 1 | Load the new batch into PostgreSQL 19 | `bash scripts/export_refresh.sh` | `COPY 24` for the April batch; table holds 204 orders |
| 2 | Write clean exports (PostgreSQL + DuckDB CSV, DuckDB Parquet) | same command as step 1 | three files in `exports/` |
| 3 | Check the export contract | `python3 scripts/check_export_contract.py` | `EXPORT CONTRACT: PASSED` |
| 4 | Reload the workbook and recalculate | `python3 scripts/refresh_workbook.py exports/harbormart_orders_clean_duckdb.csv workbook/harbormart_refreshable.xlsx april_2027_refresh` | LibreOffice recalculates the SUMIFS/COUNTIFS formulas |
| 5 | **Totals check after refresh** | same command as step 4 | `REFRESH CHECK: PASS` and `summary!A17` = `PASS: workbook totals match SQL` |
| 6 | Record the refresh | automatic | one new row in the `refresh_log` sheet with PASS |

## Totals that must match after each refresh
| Refresh | Orders | Net revenue | Date range |
|---------|--------|-------------|------------|
| Initial Q1 2027 | 180 | 59,750.85 | 2027-01-01 .. 2027-03-31 |
| After April 2027 batch | 204 | 74,830.05 | 2027-01-01 .. 2027-04-30 |

## If the totals check says FAIL
1. Do **not** send the workbook. Keep the previous version.
2. Run `python3 scripts/check_export_contract.py` and read the first listed violation (header order, date format, thousands separator).
3. Re-export with `sql/02_clean_export_postgres.sql` or `sql/05_clean_export_duckdb_refreshed.sql`; never fix numbers by hand in the sheet.
4. Refresh again and confirm `REFRESH CHECK: PASS`.

## Excel for Microsoft 365 note
`excel/IMPORTCSV_reviewed_formula.txt` and `excel/power_query_clean_csv_reviewed.m` are **reviewed Excel-only code**. Excel is not installed on the lab machine, so they are not executed here. The same reload-and-check logic is verified for real with pandas, openpyxl and LibreOffice headless.
