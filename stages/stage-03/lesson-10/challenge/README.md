# Lesson 10 Mini-Challenge: Warehouse Freight Pivot Audit

## Scenario
HarborMart's logistics coordinator built a Pivot Table on `warehouse_shipments_l10.csv` (rows 2-13 only) and emailed out a freight cost total that disagrees with finance.

## Your Tasks
1. Identify the **3 text-typed `freight_cost` cells** (`$195.00 USD`, `$230.50 USD`, `$240.00 USD`) that cause a Pivot Table to default to `Count` or silently drop rows under `Sum`.
2. Clean the currency strings into true numbers and expand the Pivot Table source range to include all **16 shipments** (including the 4 January rows `SHP-113` through `SHP-116`, adding **Southwest**).
3. Build a `region x mode` Pivot Table in LibreOffice Calc (or Excel 365) with a reconciliation cell comparing Pivot Grand Total against `SUM(freight_cost)` (`$0.00` variance) and verifying all **5 regions** are visible with no hidden filters.
4. Verify your totals in DuckDB 2.0.1 LTS using `PIVOT` and compare against `solution/verify_challenge.sql`.
