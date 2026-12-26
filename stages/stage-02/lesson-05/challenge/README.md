# Stage 2, Lesson 5 Mini-Challenge: Repair the Broken HarborMart Report

**Goal:** Turn `challenge/harbormart_orders_broken.xlsx` back into one structured table whose totals survive sorting, filtering, and copied formulas.

## Scenario
The December 2026 HarborMart orders export was damaged before it reached the report:
1. A merged title sits above the header, and blank separator rows break the table.
2. Someone sorted only `order_total`, largest to smallest, so totals no longer belong to the order IDs beside them.
3. Tax uses a relative reference (`=F4*J4`) that slides off the pinned 8.25% rate when the formula is copied down.
4. The pricing matrix was filled with relative references, so dragging the formula changes both the price column and the discount row.

## Your Tasks
1. Remove the merged title and the blank separator rows so the header is row 1 and each order is one row.
2. Restore row integrity: sort the whole table by `order_id`, never a single column. `ORD-2026-0001` must be paired with its real net total, 419.
3. Lock the tax rate with an absolute reference: `=F2*$J$2`, then copy it down. Gross stays `=F2+G2`.
4. Rebuild the pricing matrix with mixed references: `=$A4*(1-B$3)`.
5. Filter `channel` to Web and confirm `SUBTOTAL(9, ...)` returns the visible Web net, **$74,008.00** across **334** orders, while plain `SUM` still returns all **$212,471.00**.
6. Cross-check the repaired workbook with `sql/l05_duckdb_control_totals.sql` against `working/orders_enriched.parquet`.

Expected control totals: **1,000 orders | net $212,471.00 | tax $17,528.86 | gross $229,999.86**.

Compare your repaired workbook with `../solution/` when done.
