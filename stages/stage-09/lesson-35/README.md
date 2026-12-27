# Lesson 35: Designing Focused Executive Dashboards & Evidence-Backed Business Memos

**Stage 9: Repeatable SQL-to-Spreadsheet Pipelines, Dashboards & Project 3**

This lab continues Lesson 34. Lesson 34 ended with a controlled clean export: 225 orders, 225 distinct keys, net revenue 90,340.27, dates from 2027-01-01 through 2027-05-31. Lesson 35 turns that checked table into a focused executive dashboard and a one-page memo.

## Executive question
May net revenue is lower than April. Is each order smaller, or are there fewer orders, and which region explains the drop?

## What You Will Learn
1. **Decision metrics** (`sql/02_monthly_decision_metrics_postgres.sql`): keep only the measures that answer the question: monthly net revenue, order count, and average order value.
2. **Dashboard layout** (`scripts/build_executive_dashboard.py`): KPI tiles are spreadsheet formulas over the SQL-fed `orders`, `monthly` and `region_compare` sheets. The control tile must match 225 rows and 90,340.27.
3. **Chart choice**: a line chart for net revenue over months, and a clustered column chart for April versus May by region.
4. **Evidence links** (`sql/04_evidence_claims_postgres.sql` and the evidence sheet): each claim names the dashboard value, the source row count, and the SQL file.
5. **One-page memo** (`memo/executive_memo.md` and the memo sheet): finding, numbers, caveats and recommendation.

## Verified results
| Metric | April | May | Change |
|--------|-------|-----|--------|
| Orders | 27 | 18 | -9 |
| Net revenue | 17,209.73 | 13,379.69 | -3,830.04 |
| Average order value | 637.40 | 743.32 | higher in May |

East April-to-May revenue change: -4,500.96. North: +1,450.68. Region changes sum to -3,830.04.
Dashboard control check: PASS. Evidence checks: TIED.

## Quick Start
```bash
python3 verify_lesson35.py
```

Requires `psql`/`createdb` (PostgreSQL 19), `soffice` (LibreOffice), and `openpyxl`.

## Challenge
`challenge/` asks whether the May drop is concentrated in one sales channel. The solution is in `solution/`.
