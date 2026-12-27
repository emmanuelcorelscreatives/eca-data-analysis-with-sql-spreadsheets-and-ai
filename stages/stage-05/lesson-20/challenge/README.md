# Lesson 20 Mini-Challenge — Reconciled Region Manager Pack

Using the `lesson20` schema in PostgreSQL 19:
1. Pre-aggregate `lesson20.shipments` to 1 row per `order_id` (`parcel_count`, `total_shipping_cost`).
2. Pre-aggregate `lesson20.sku_promotions` to 1 row per `sku_id` (`promo_count`).
3. `LEFT JOIN` `lesson20.orders` to `lesson20.regions`, `ship_per_order`, and `promo_per_sku`.
4. Group by `COALESCE(r.region_manager, 'Unassigned')` and return:
   - `region_manager`
   - `orders`
   - `net_revenue`
   - `total_parcels`
   - `shipping_cost`
   - `promo_orders`
5. Confirm that `SUM(orders) = 249` and `SUM(net_revenue) = 45095.24` (`$0.00` variance).
