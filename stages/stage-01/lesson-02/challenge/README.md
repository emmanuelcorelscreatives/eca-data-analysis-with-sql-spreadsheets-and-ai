# Lesson 2 Mini-Challenge: Catch the Silent Fan-Out by Channel

Using `l02_orders` and `l02_order_items` in the `harbormart` database:
1. Write a query that joins `l02_orders` to `l02_order_items` **by channel** without pre-aggregating, and observe how `SUM(o.order_shipping_fee)` inflates for `Web` and `App`.
2. Fix the query by aggregating `l02_order_items` to `order_id` grain first in a CTE, then compute per-channel `order_count`, `item_lines`, `shipping_total`, and `revenue_total`.
3. Verify that the sum of `order_count` across all channels equals `1000` and total `revenue_total` equals `212471.00`.
