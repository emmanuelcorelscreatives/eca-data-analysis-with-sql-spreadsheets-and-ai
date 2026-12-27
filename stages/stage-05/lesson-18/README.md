# Stage 5, Lesson 18: Business Ratios, Return Rates & Weighted Averages (Fixing Bad Denominators)

**Dataset:** HarborMart Orders (`raw/harbormart_orders_l18.csv`, 249 orders, 246 paid orders, 21 returned orders, 427 units, $45,095.24 control total, $25,136.24 gross margin) and Products (`raw/harbormart_products_l18.csv`, 16 SKUs).

## What you will practice
1. **`sql/01_setup_ratios_schema.sql`** — Loads `lesson18.products` and `lesson18.orders` (including `is_returned` and `returned_units`) and verifies the control totals (249 orders, 246 paid, 21 returned, 427 units, $45,095.24 revenue, $25,136.24 gross margin).
2. **`sql/02_ratios_return_rates_weighted_avg.sql`** —
   - Compares unweighted `AVG(order_margin_pct)` (44.38%) against true weighted `SUM(gross_margin) / NULLIF(SUM(net_amount), 0)` (55.74%), and unweighted `AVG(net_amount / units)` ($88.51) against weighted ASP `SUM(net_amount) / SUM(units)` ($105.61).
   - Shows why averaging the 6 region margin percentages (52.94%) differs from the true company weighted margin (55.74%).
   - Demonstrates the integer division trap (`0` for every channel) and fixes return rates with `100.0 *` and `NULLIF`, comparing all-order return rate (8.43%) vs. paid-order return rate (8.54%) while protecting the zero-paid `Direct` channel from division by zero.
3. **`sql/03_duckdb_parity_check.sql`** — Reproduces the exact same weighted margin %, weighted ASP, and paid return rates in DuckDB 2.0.1 LTS with $0.00 / 0.00% variance.
4. **`challenge/README.md` & `solution/challenge_solution.sql`** — Category-level weighted margin % and paid return rate % mini-challenge.

## Verify
```bash
python3 verify_lesson18.py
```
