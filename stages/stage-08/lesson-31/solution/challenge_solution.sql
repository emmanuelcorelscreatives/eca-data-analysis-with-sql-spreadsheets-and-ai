-- Lesson 31 Challenge Solution: Cross-Engine Audited Return-Rate MRE
WITH orders_c AS (
    SELECT 201 AS order_id, CAST(100.00 AS DECIMAL(10,2)) AS rev
    UNION ALL SELECT 202, CAST(200.00 AS DECIMAL(10,2))
    UNION ALL SELECT 203, CAST(300.00 AS DECIMAL(10,2))
),
shipments_c AS (
    SELECT 1 AS ship_id, 201 AS order_id
    UNION ALL SELECT 2, 201
    UNION ALL SELECT 3, 202
    UNION ALL SELECT 4, 202
    UNION ALL SELECT 5, 203
),
returns_c AS (
    SELECT 202 AS order_id
    UNION ALL SELECT NULL
),
ship_by_order AS (
    SELECT order_id, COUNT(*) AS ship_legs
    FROM shipments_c
    GROUP BY order_id
)
SELECT
    COUNT(*) AS total_orders,
    SUM(o.rev) AS total_revenue,
    SUM(CASE WHEN NOT EXISTS (SELECT 1 FROM returns_c r WHERE r.order_id = o.order_id) THEN 1 ELSE 0 END) AS clean_orders,
    ROUND(
        100.0 * SUM(CASE WHEN EXISTS (SELECT 1 FROM returns_c r WHERE r.order_id = o.order_id) THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0),
        2
    ) AS return_rate_pct
FROM orders_c o
JOIN ship_by_order s ON o.order_id = s.order_id;
