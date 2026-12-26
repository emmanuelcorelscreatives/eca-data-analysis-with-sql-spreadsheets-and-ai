# Stage 3, Lesson 9: Dynamic Aggregations with GROUPBY, PIVOTBY & LET

Instructor: Emmanuel Corels — Emmanuel Corels Academy (Data Analysis 2027: SQL, Spreadsheets & AI)

## Files in This Lesson
- raw/harbormart_orders_enriched_l09.csv — 234 reconciled Q4 HarborMart orders ($40,495.24 revenue, $17,869.00 COGS, $22,626.24 Gross Margin)
- raw/harbormart_expansion_batch.csv — 12 Jan 2027 expansion orders introducing 5th region Southwest ($2,930.00) & new category Smart Home ($2,630.00)
- raw/harbormart_static_summary_broken.xlsx — Failure-first static workbook proving 0 formula errors yet silent $2,930.00 / $2,630.00 dropped rows
- work/harbormart_dynamic_summary_l09.xlsx — 6-tab reconciled Calc 26.8.3.1 workbook (LET + SORT(UNIQUE) + dynamic cross-tab + 246-order stress test + Excel 365 GROUPBY/PIVOTBY reference)
- sql/l09_duckdb_groupby_pivot.sql — Live DuckDB 2.0.1 LTS GROUP BY ROLLUP & PIVOT SQL parity script
- verify_lesson09.py — Automated parity check proving 0 formula errors and $0.00 variance across Calc & DuckDB
- challenge/ & solution/ — Regional Fulfillment Audit mini-challenge
- Lesson_09_Cheat_Sheet.pdf — 1-page printable quick-reference cheat sheet

## Run Verification
    python3 verify_lesson09.py
    duckdb -no-agent < sql/l09_duckdb_groupby_pivot.sql
