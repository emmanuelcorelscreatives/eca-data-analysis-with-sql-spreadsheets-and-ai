# Lesson 21 Mini-Challenge — Two-Row Parcel Scorecard Using Reusable View & UNION ALL

Using `lesson21.v_orders_reconciled` in PostgreSQL 19:
1. Write a `UNION ALL` query producing a 2-row executive scorecard:
   - Row 1: `'Multi-Parcel Orders'` where `parcel_count > 1`
   - Row 2: `'Single-Parcel Orders'` where `parcel_count = 1`
2. Return `segment`, `orders`, `net_revenue`, and `shipping_cost`.
3. Verify that both rows sum to `249` orders, `$45,095.24` revenue, and `$2,818.00` shipping cost (`$0.00` variance).
