# Lesson 25 Mini-Challenge — Expedited JSON Carrier Report & 3-Format Reconciliation

Using DuckDB 2.0.1 LTS directly on `raw/harbormart_orders_l25.json`:
1. Filter to expedited orders where `shipping_meta.expedited = true`.
2. Group by `shipping_meta.carrier` and compute `exp_orders`, `exp_rev` (cast to `DECIMAL(10,2)`), and `exp_margin`.
3. Add a window column `SUM(exp_rev) OVER ()` to verify expedited revenue sums to `$9,013.82` across `63` orders.
