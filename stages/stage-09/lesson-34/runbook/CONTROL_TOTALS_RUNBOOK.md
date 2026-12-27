# HarborMart Control-Totals Runbook (Lesson 34)

Continues the Lesson 33 refresh runbook. Run every step from the lab folder.

## Controls that must be checked after every refresh
| Control | Why it exists |
|---------|----------------|
| row_count | A refresh that drops or doubles rows changes the count. |
| distinct_keys | If distinct order_id is smaller than row_count, a key is duplicated. |
| net_revenue | The money total must match between SQL and the workbook. |
| first_day and last_day | A late row or a missing month changes the date range. |

## Month-2 steps
| # | Step | Command | Expected result |
|---|------|---------|-----------------|
| 1 | Reset to the Lesson 33 ending point | `bash scripts/reset_lab.sh` | 204 orders, 74,830.05, through 2027-04-30 |
| 2 | Read baseline controls | `psql -d harbormart_l34 -f sql/01_control_totals_postgres.sql` | 204 / 204 / 74,830.05 |
| 3 | Show the naive load failing | `python3 scripts/show_naive_month2_failure.py` | pandas KeyError for net_revenue; PostgreSQL rejects "$1,328.42" |
| 4 | Stage the raw file as text | `psql -d harbormart_l34 -f sql/02_stage_month2_raw_postgres.sql` | 26 raw rows |
| 5 | Build the exception table | `psql -d harbormart_l34 -f sql/04_build_exception_table_postgres.sql` | renamed column, currency format, 2 nulls, 2 in-file duplicates, 1 already-loaded duplicate, 3 late rows |
| 6 | Apply the fix | `psql -d harbormart_l34 -f sql/05_apply_month2_fix_postgres.sql` | 225 orders, 90,340.27, through 2027-05-31 |
| 7 | Reconcile | `psql -d harbormart_l34 -f sql/06_reconciliation_postgres.sql` | 21 accepted + 5 rejected = 26 raw, RECONCILED |
| 8 | Export accepted orders and exceptions | `psql -d harbormart_l34 -f sql/07_export_clean_postgres.sql` | clean CSV plus month2_exceptions.csv |
| 9 | Refresh the workbook and check controls | `python3 scripts/refresh_controls_workbook.py exports/harbormart_orders_clean_pg.csv workbook/harbormart_controls.xlsx month2_fixed` | CONTROL CHECK: PASS |

## Exception dispositions
- `REJECTED`: kept out of `harbormart_orders`, still stored in `month2_exceptions` with the reason.
- `ACCEPTED_LATE`: loaded, and recorded so the late arrival is explained.
- `FILE_FIXED`: a file-level problem (renamed column or currency format) that the fix corrects before loading.
