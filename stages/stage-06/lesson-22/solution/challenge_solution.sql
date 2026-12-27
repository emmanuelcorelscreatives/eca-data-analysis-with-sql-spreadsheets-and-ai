SET search_path TO lesson22, public;

WITH sku_cat AS (
    SELECT category, sku_id, ROUND(SUM(net_amount), 2) AS sku_rev
    FROM orders
    GROUP BY category, sku_id
),
ranked AS (
    SELECT
        category,
        sku_id,
        sku_rev,
        ROUND(SUM(sku_rev) OVER (PARTITION BY category), 2) AS cat_rev,
        ROUND(100.0 * sku_rev / SUM(sku_rev) OVER (PARTITION BY category), 2) AS pct_of_cat,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id) AS rn,
        DENSE_RANK() OVER (PARTITION BY category ORDER BY sku_rev DESC) AS drnk
    FROM sku_cat
)
SELECT category, sku_id, sku_rev, cat_rev, pct_of_cat, rn, drnk
FROM ranked
WHERE rn = 1
ORDER BY cat_rev DESC;
