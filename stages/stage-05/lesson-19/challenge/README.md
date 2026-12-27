# Lesson 19 Mini-Challenge

Left-join `lesson19.orders` to `lesson19.shipments` on `order_id` and audit the one-to-many fan-out by `channel`. Return:
1. `channel`
2. `joined_rows` (`COUNT(*)`)
3. `distinct_orders` (`COUNT(DISTINCT o.order_id)`)
4. `extra_fanout_rows` (`COUNT(*) - COUNT(DISTINCT o.order_id)`)
5. `inflated_revenue` (`ROUND(SUM(o.net_amount), 2)`)

Order by `extra_fanout_rows DESC, channel ASC`.
