-- Stage 6, Lesson 22: Window Functions Foundations (OVER, ROW_NUMBER, RANK, DENSE_RANK)

-- 1. OVER () & OVER (PARTITION BY category): Zero row collapse + $45,095.24 control total preserved!
WITH windowed AS (
    SELECT
        order_id,
        category,
        net_amount,
        ROUND(SUM(net_amount) OVER (PARTITION BY category), 2) AS category_rev,
        ROUND(SUM(net_amount) OVER (), 2) AS company_rev,
        ROUND(100.0 * net_amount / SUM(net_amount) OVER (), 4) AS pct_of_total
    FROM lesson22.orders
)
SELECT
    COUNT(*) AS rows_preserved,
    ROUND(SUM(net_amount), 2) AS control_total_rev,
    MAX(company_rev) AS window_company_rev,
    ROUND(SUM(pct_of_total), 2) AS pct_share_sum
FROM windowed;

-- 2. TIE COMPARISON: ROW_NUMBER vs RANK (gaps) vs DENSE_RANK (no gaps) on Home Goods Store orders
SELECT
    order_id,
    net_amount,
    ROW_NUMBER() OVER (ORDER BY net_amount DESC, order_id) AS rn,
    RANK()       OVER (ORDER BY net_amount DESC) AS rnk,
    DENSE_RANK() OVER (ORDER BY net_amount DESC) AS drnk
FROM lesson22.orders
WHERE category = 'Home Goods' AND channel = 'Store'
ORDER BY net_amount DESC, order_id
LIMIT 6;

-- 3. TOP-N PER GROUP: Top 2 SKUs per Category (CTE first, then filter WHERE rn <= 2)
WITH sku_cat AS (
    SELECT
        category,
        sku_id,
        COUNT(*) AS orders,
        ROUND(SUM(net_amount), 2) AS sku_rev
    FROM lesson22.orders
    GROUP BY category, sku_id
),
ranked AS (
    SELECT
        category,
        sku_id,
        orders,
        sku_rev,
        ROUND(SUM(sku_rev) OVER (PARTITION BY category), 2) AS cat_rev,
        ROUND(100.0 * sku_rev / SUM(sku_rev) OVER (PARTITION BY category), 2) AS pct_of_cat,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY sku_rev DESC, sku_id) AS rn
    FROM sku_cat
)
SELECT category, rn, sku_id, sku_rev, cat_rev, pct_of_cat
FROM ranked
WHERE rn <= 2
ORDER BY category, rn;
