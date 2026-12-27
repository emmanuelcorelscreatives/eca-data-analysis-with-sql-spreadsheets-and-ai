# Lesson 33 Challenge: Refresh a Channel Summary Workbook

The finance team wants a **channel** summary (Mobile, Store, Web) that refreshes the same way as the region workbook.

`challenge/broken_channel_export.csv` is a **deliberately broken export**: its columns are in a different order, the dates are `DD/MM/YYYY`, and revenue values of 1,000 or more carry thousands separators.

## Your mission
Write `solution/challenge_solution.py` (a starter is not provided; the reference solution is in `solution/`) that:
1. Runs the export-contract check on `challenge/broken_channel_export.csv` and confirms it FAILS.
2. Uses DuckDB to write a clean **channel summary** export `exports/channel_summary_clean.csv` from the refreshed orders (204 orders), with columns `channel, orders, net_revenue, gross_margin`, sorted by channel, money with 2 decimals.
3. Builds `workbook/channel_summary_refreshable.xlsx` with the summary rows and a `TOTAL` row using `=SUM(...)` formulas, plus SQL control totals.
4. Recalculates it with LibreOffice headless and asserts the totals equal **204 orders** and **74,830.05** net revenue.

Run the refreshed pipeline first: `bash scripts/reset_lab.sh && bash scripts/export_refresh.sh`.
