# Lesson 36: Project 3: Publish a Review-Ready Interactive Retail Dashboard & Stakeholder Brief

**Stage 9: Repeatable SQL-to-Spreadsheet Pipelines, Dashboards & Project 3**

Project 3 pulls Stage 9 together. Lesson 33 produced a clean SQL export and a refreshable workbook. Lesson 34 added control totals and an exception table. Lesson 35 designed a focused dashboard and an evidence-backed memo. Lesson 36 publishes that work as an interactive retail dashboard, with region and channel filters, KPIs tied to the control totals, a stakeholder brief with evidence links, and a review checklist a reviewer can re-run.

## What You Will Learn
1. **Clean SQL export** (`sql/03_export_clean_orders_postgres.sql`): the workbook reads `exports/orders_clean_export.csv`, not a typed copy.
2. **Control totals and exceptions** (`sql/01_control_totals_postgres.sql`, `sql/02_exception_table_postgres.sql`): 225 rows, 225 distinct keys, net revenue 90,340.27, dates 2027-01-01 through 2027-05-31, and zero exceptions.
3. **Refreshable workbook** (`scripts/build_interactive_dashboard.py`): formulas calculate the KPIs. LibreOffice recalculates them.
4. **Interactive filters**: the filters sheet has Region and Channel dropdowns. All / All must PASS the control tie. A slice is labeled FILTERED VIEW.
5. **Stakeholder brief** (`brief/stakeholder_brief.md`): finding, filters, evidence links, caveats and recommendation.
6. **Review checklist** (`review/review_checklist.md`): the steps a reviewer re-runs.

## Verified results
| Filter | Orders | Net revenue | Control tie |
|--------|--------|-------------|-------------|
| All / All | 225 | 90,340.27 | PASS |
| East / All | 71 | 32,971.55 | FILTERED VIEW |
| East / Store | 26 | 12,836.00 | FILTERED VIEW |

Exception rows: 0. Evidence checks: TIED.

## Quick Start
```bash
python3 verify_lesson36.py
```

Requires `psql`/`createdb` (PostgreSQL 19), `soffice` (LibreOffice), and `openpyxl`.

## Challenge
`challenge/` asks the reviewer to confirm the West / Web slice. The solution is in `solution/`.
