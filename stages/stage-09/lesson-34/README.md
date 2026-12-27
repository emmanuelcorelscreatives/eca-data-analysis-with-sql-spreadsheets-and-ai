# Lesson 34: Automated Control Totals, Exception Tables & Month-2 Data Refresh Stress Test

**Stage 9: Repeatable SQL-to-Spreadsheet Pipelines, Dashboards & Project 3**

This lab continues Lesson 33. Lesson 33 ended with 204 accepted orders, net revenue 74,830.05, and dates from 2027-01-01 through 2027-04-30. Lesson 34 adds automated control totals, an exception table, and a messy month-2 (May 2027) refresh.

## What You Will Learn
1. **Automated control totals** (`sql/01_control_totals_postgres.sql`): row count, distinct `order_id` keys, net revenue, and the first and last order date, computed in SQL and checked against the workbook.
2. **Exception tables** (`sql/04_build_exception_table_postgres.sql`): every row that breaks a rule is copied into `month2_exceptions` with the rule and a plain-English reason. Rejected rows are not silently dropped.
3. **Month-2 stress test**: `data/harbormart_may_2027_month2_refresh.csv` arrives with a renamed column (`net_sales`), currency text (`$1,328.42`), three late April rows, two duplicates inside the file, one duplicate of an April order, and two nulls.
4. **Fix and re-run** (`sql/05_apply_month2_fix_postgres.sql`): map the renamed column, strip `$` and commas, reject duplicates and nulls into the exception table, accept and flag late rows.
5. **Workbook controls** (`scripts/build_controls_workbook.py`, `scripts/refresh_controls_workbook.py`): LibreOffice headless recalculates the controls sheet and compares SQL side with workbook side.

## Verified results
| Point | Rows | Distinct keys | Net revenue | Date range |
|-------|------|---------------|-------------|------------|
| Lesson 33 ending point | 204 | 204 | 74,830.05 | 2027-01-01 .. 2027-04-30 |
| After the month-2 fix | 225 | 225 | 90,340.27 | 2027-01-01 .. 2027-05-31 |

Month-2 file: 26 raw rows = 21 accepted + 5 rejected. Late rows accepted and flagged: 3. Reconciliation: RECONCILED.

## Quick Start
```bash
python3 verify_lesson34.py
```

Requires `psql`/`createdb` (PostgreSQL 19), the `duckdb` CLI, `soffice` (LibreOffice), `pandas` and `openpyxl`.
