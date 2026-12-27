# Stage 5, Lesson 19: INNER JOIN, LEFT JOIN & Catching One-to-Many / Many-to-Many Fan-Out Traps

**Dataset:** HarborMart Orders (`raw/harbormart_orders_l19.csv`, 249 orders, $45,095.24 control total, 10 NULL regions = $796.73), Products (`raw/harbormart_products_l19.csv`, 16 SKUs), Regions (`raw/harbormart_regions_l19.csv`, 5 named regions), Shipments (`raw/harbormart_shipments_l19.csv`, 277 parcel rows across 249 orders), and SKU Promotions (`raw/harbormart_sku_promotions_l19.csv`, 6 promo rows with overlapping SKUs).

## What you will practice
1. **`sql/01_setup_joins_schema.sql`** — Loads all five HarborMart tables into `lesson19` and verifies the baseline row counts and $45,095.24 control total.
2. **`sql/02_inner_left_join_fanout_traps.sql`** —
   - **Failure-First 1 (`INNER JOIN` row loss):** Joining `orders` to `regions` with `INNER JOIN` drops the 10 NULL-region orders ($796.73), cutting revenue to $44,298.51 (239 rows).
   - **Fix 1 (`LEFT JOIN` + anti-join):** `LEFT JOIN` preserves all 249 orders and $45,095.24; `LEFT JOIN ... WHERE r.region IS NULL` isolates the 10 unmatched orders.
   - **Failure-First 2 (1:N fan-out):** `orders LEFT JOIN shipments` expands 249 orders into 277 rows (+28 extra parcel rows) and inflates `SUM(net_amount)` from $45,095.24 to $77,241.79 (+$32,146.55 phantom revenue).
   - **Failure-First 3 (M:N fan-out):** `orders INNER JOIN sku_promotions` expands 94 distinct promo orders ($16,854.01 true revenue) into 143 rows and $29,259.29 inflated revenue.
3. **`sql/03_duckdb_parity_check.sql`** — Reproduces every join row count and revenue total in DuckDB 2.0.1 LTS with $0.00 variance.
4. **`challenge/README.md` & `solution/challenge_solution.sql`** — Channel-level 1:N shipment fan-out audit mini-challenge.

## Verify
```bash
python3 verify_lesson19.py
```
