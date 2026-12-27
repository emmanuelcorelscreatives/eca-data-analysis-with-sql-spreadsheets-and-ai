# Project 2 Brief — Deliver a Validated SQL Executive Analysis Pack

HarborMart's leadership team needs a repeatable, audit-ready SQL executive pack covering **249 orders**, **110 customers**, **$45,095.24** net revenue, and **$25,136.24** gross margin across `2026-10` to `2027-03`.

## Required Deliverables
1. **Cohort Retention Matrix:** Deduplicate to `(customer_id, order_month)` grain first so repeat same-month buyers do not inflate Month-0 cohort sizes. Compute `cohort_month`, `month_offset`, `active_customers`, `cohort_size`, and `retention_pct`.
2. **Category Margin & Profitability Pack:** Recompute COGS as `o.units * p.unit_cost` via a 1-to-1 join to `products`, compute `gross_margin`, `margin_pct`, and `share_of_margin_pct`.
3. **Executive Validation Gate:** Prove `0` order variance (`249`), `$0.00` revenue variance (`$45,095.24`), `$0.00` margin variance (`$25,136.24`), and `110` total cohort customers.
4. **Segment Profitability & Retention Extension (Starter -> Solution):** Split `gross_margin`, `margin_pct`, and M1 retention by `segment` (`B2B` vs `Consumer`) and verify `SUM(net_rev) = $45,095.24` and `SUM(gross_margin) = $25,136.24`.
