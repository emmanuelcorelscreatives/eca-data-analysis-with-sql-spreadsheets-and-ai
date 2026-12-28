# Challenge: add cancelled orders to the handover

The current metric definition sheet has six metrics. It does not define cancelled orders.

1. Add a metric named `cancelled_orders`.
2. Business definition: count of orders with status cancelled.
3. SQL: `SELECT count(*) FROM orders WHERE status = 'cancelled';`
4. Grain: one row per metric.
5. Filters: status = cancelled.
6. Owner: Retail Analytics.
7. Caveat: cancelled orders are excluded from completed revenue.
8. Regenerate the sheet with `bash scripts/refresh.sh`, but first update the metric result query so the new metric is included. Otherwise the sheet builder cannot find its result.
9. Validate that the new SQL result matches the sheet.
10. Run the fresh-clone reproduction and confirm the hashes still match.

Do not change the existing six metric values.
