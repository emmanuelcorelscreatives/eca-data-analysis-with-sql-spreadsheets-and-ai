-- Lesson 1 decision pack for HarborMart Retail
-- Works in DuckDB 2.0.1 directly against the clean CSV files.
-- Run from harbormart-lab:
--   duckdb -c ".read sql/lesson01_decision_pack.sql"
--
-- Definitions, attributed to the month of the original order:
--   gross_sales = SUM(quantity * unit_price)
--   discounts   = SUM(discount_amount)
--   returns     = SUM(refund_amount)
--   net_revenue = gross_sales - discounts - returns

-- 1) Headline check: did gross sales and net revenue move together?
WITH lines AS (
    SELECT
        oi.order_item_id,
        strftime(o.order_ts, '%Y-%m') AS month,
        p.category,
        oi.quantity * oi.unit_price AS gross,
        oi.discount_amount AS discount,
        COALESCE(r.refund_amount, 0) AS refund
    FROM 'data/clean/orders.csv' o
    JOIN 'data/clean/order_items.csv' oi USING (order_id)
    JOIN 'data/clean/products.csv' p USING (product_id)
    LEFT JOIN (
        SELECT order_item_id, SUM(refund_amount) AS refund_amount
        FROM 'data/clean/returns.csv'
        GROUP BY order_item_id
    ) r USING (order_item_id)
    WHERE o.status = 'completed'
)
SELECT
    month,
    ROUND(SUM(gross), 2) AS gross_sales,
    ROUND(SUM(discount), 2) AS discounts,
    ROUND(SUM(refund), 2) AS returns,
    ROUND(SUM(gross) - SUM(discount) - SUM(refund), 2) AS net_revenue
FROM lines
GROUP BY month
ORDER BY month;

-- 2) Category bridge: where did net revenue actually move?
WITH lines AS (
    SELECT
        oi.order_item_id,
        strftime(o.order_ts, '%Y-%m') AS month,
        p.category,
        oi.quantity * oi.unit_price AS gross,
        oi.discount_amount AS discount,
        COALESCE(r.refund_amount, 0) AS refund
    FROM 'data/clean/orders.csv' o
    JOIN 'data/clean/order_items.csv' oi USING (order_id)
    JOIN 'data/clean/products.csv' p USING (product_id)
    LEFT JOIN (
        SELECT order_item_id, SUM(refund_amount) AS refund_amount
        FROM 'data/clean/returns.csv'
        GROUP BY order_item_id
    ) r USING (order_item_id)
    WHERE o.status = 'completed'
),
by_cat AS (
    SELECT
        category,
        month,
        SUM(gross) AS gross_sales,
        SUM(discount) AS discounts,
        SUM(refund) AS returns,
        SUM(gross) - SUM(discount) - SUM(refund) AS net_revenue
    FROM lines
    GROUP BY category, month
)
SELECT
    category,
    ROUND(SUM(CASE WHEN month = '2026-11' THEN gross_sales END), 2) AS nov_gross,
    ROUND(SUM(CASE WHEN month = '2026-12' THEN gross_sales END), 2) AS dec_gross,
    ROUND(SUM(CASE WHEN month = '2026-11' THEN net_revenue END), 2) AS nov_net,
    ROUND(SUM(CASE WHEN month = '2026-12' THEN net_revenue END), 2) AS dec_net,
    ROUND(
        SUM(CASE WHEN month = '2026-12' THEN net_revenue END)
        - SUM(CASE WHEN month = '2026-11' THEN net_revenue END),
        2
    ) AS net_change,
    ROUND(SUM(CASE WHEN month = '2026-11' THEN discounts END), 2) AS nov_discounts,
    ROUND(SUM(CASE WHEN month = '2026-12' THEN discounts END), 2) AS dec_discounts,
    ROUND(SUM(CASE WHEN month = '2026-11' THEN returns END), 2) AS nov_returns,
    ROUND(SUM(CASE WHEN month = '2026-12' THEN returns END), 2) AS dec_returns
FROM by_cat
GROUP BY category
ORDER BY net_change;
