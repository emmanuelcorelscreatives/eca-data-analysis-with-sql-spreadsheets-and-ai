# Lesson 33 Challenge Solution

`python3 solution/challenge_solution.py`

1. Confirms `challenge/broken_channel_export.csv` (deliberately broken: reordered headers, `DD/MM/YYYY` dates, thousands separators) fails `scripts/check_export_contract.py`.
2. Writes `exports/channel_summary_clean.csv` with DuckDB: `channel, orders, net_revenue, gross_margin`, sorted by channel.

| channel | orders | net_revenue | gross_margin |
|---------|--------|-------------|--------------|
| Mobile | 67 | 24,609.61 | 11,620.30 |
| Store | 65 | 26,187.13 | 12,411.25 |
| Web | 72 | 24,033.31 | 11,133.52 |
| **Total** | **204** | **74,830.05** | |

3. Builds `workbook/channel_summary_refreshable.xlsx` with `=SUM()` totals.
4. Recalculates with LibreOffice headless and asserts 204 orders and 74,830.05 net revenue.
