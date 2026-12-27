# Lesson 23 Mini-Challenge — Channel-Partitioned Monthly Running Totals & MoM Deltas

Using `lesson23.orders` in PostgreSQL 19:
1. Aggregate monthly `net_amount` per `(channel, order_month)` in a CTE.
2. Using `PARTITION BY channel ORDER BY order_month`, compute:
   - `channel_running_total` with an explicit `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` frame
   - `prev_month_rev` using `LAG(month_rev)`
   - `mom_delta` = `month_rev - prev_month_rev`
3. Filter to `channel = 'Online'` and verify its final `channel_running_total` equals `$17,823.76`.
