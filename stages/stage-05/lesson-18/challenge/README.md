# Lesson 18 Mini-Challenge

Group `lesson18.orders` by `category` and return:
1. `category`
2. `orders` (total orders)
3. `paid_orders` (orders with `net_amount > 0`)
4. `returned_orders` (orders with `is_returned = true`)
5. `revenue` (rounded to 2 decimals)
6. `weighted_margin_pct` (`100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0)`, rounded to 2 decimals)
7. `paid_return_rate_pct` (`100.0 * COUNT(*) FILTER (WHERE is_returned) / NULLIF(COUNT(*) FILTER (WHERE net_amount > 0), 0)`, rounded to 2 decimals)

Order the result by `revenue DESC`.
