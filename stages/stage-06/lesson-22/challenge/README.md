# Lesson 22 Mini-Challenge — #1 Top-Selling SKU per Category

Using `lesson22.orders` in PostgreSQL 19:
1. Aggregate total `net_amount` per `(category, sku_id)` in a CTE.
2. Attach `cat_rev = SUM(sku_rev) OVER (PARTITION BY category)`, `pct_of_cat`, `rn = ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id)`, and `drnk = DENSE_RANK() OVER (PARTITION BY category ORDER BY sku_rev DESC)`.
3. Filter `WHERE rn = 1` in the outer query to return the **5 category leaders**.
4. Verify that `SUM(cat_rev)` across those 5 category leaders equals `$45,095.24` (`$0.00` variance).
