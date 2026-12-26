# Stage 2, Lesson 8 Mini-Challenge: Q1 Flash Sale Lookups & Dynamic Arrays

## Scenario
HarborMart ran a 10-order Q1 Flash Sale (`flash_sale_orders.csv`) paired with an unsorted SKU catalog (`flash_sku_master.csv`). One retired promo item (`SKU-OLD-7` on order `FS-106`) is missing from the master list.

## Your 4 Tasks
1. **Replace fragile VLOOKUP with XLOOKUP:** Enrich each order with `sku_name` (fallback `"UNMAPPED_SKU"`) and `unit_cost` (fallback `0`), then compute `cogs` and `gross_margin`.
2. **Build a Regional KPI Matrix (`SUMIFS`, `COUNTIFS`, `AVERAGEIFS`):** Compute Orders, Net Revenue, and Gross Margin per Region and prove `$0.00` variance against the grand total (`$710.00`).
3. **Create Two Dynamic Array Spills (`SORT`, `UNIQUE`, `FILTER`):**
   - Alphabetized distinct `category` list via `=SORT(UNIQUE(...))`
   - Live exception queue showing only unmapped SKU orders via `=FILTER(...)`
4. **Verify in DuckDB 2.0.1 LTS:** Run `solution/verify_challenge.sql` confirming identical totals.
