# Stage 3, Lesson 9 Mini-Challenge: Regional Fulfillment Audit

HarborMart just opened a 5th fulfillment hub (Phoenix-Hub) in fulfillment_orders.csv.

## Your Mission
1. Build a dynamic Warehouse summary using SORT(UNIQUE(...)) + LET (in LibreOffice Calc 26.8.3.1) or =GROUPBY(...) (in Excel 365) that automatically lists all 5 hubs with Shipments, Revenue, Fulfillment Cost, Net Contribution, and Contribution Margin %.
2. Build a Warehouse x Tier (Express vs. Standard) dynamic cross-tab (PIVOTBY in Excel 365 or SORT(UNIQUE) + SUMIFS in Calc).
3. Add a Reconciliation Control Row proving $0.00 variance against the raw table (10 shipments, $4,140.00 revenue, $1,640.00 cost, $2,500.00 net contribution).
4. Verify your numbers in DuckDB 2.0.1 LTS using GROUP BY ROLLUP and PIVOT (compare against ../solution/verify_challenge.sql).
