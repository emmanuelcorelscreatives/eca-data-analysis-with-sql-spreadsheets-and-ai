-- Stage 6, Lesson 24 (Project 2): DuckDB 2.0.1 LTS Parity Check
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l24.csv');
CREATE OR REPLACE TABLE products AS SELECT * FROM read_csv_auto('raw/harbormart_products_l24.csv');
CREATE OR REPLACE TABLE order_customers AS SELECT * FROM read_csv_auto('raw/harbormart_order_customers_l24.csv');

WITH cust_months AS (
    SELECT DISTINCT
        oc.customer_id,
        o.order_month,
        (CAST(SPLIT_PART(o.order_month, '-', 1) AS INT) * 12 + CAST(SPLIT_PART(o.order_month, '-', 2) AS INT)) AS ym_idx
    FROM orders o
    JOIN order_customers oc ON oc.order_id = o.order_id
),
first_m AS (
    SELECT customer_id, MIN(order_month) AS cohort_month, MIN(ym_idx) AS cohort_idx
    FROM cust_months
    GROUP BY customer_id
),
ret AS (
    SELECT
        f.cohort_month,
        (cm.ym_idx - f.cohort_idx) AS month_offset,
        COUNT(DISTINCT cm.customer_id) AS active_customers
    FROM cust_months cm
    JOIN first_m f ON f.customer_id = cm.customer_id
    GROUP BY f.cohort_month, (cm.ym_idx - f.cohort_idx)
),
ret_pct AS (
    SELECT
        cohort_month,
        month_offset,
        active_customers,
        ROUND(100.0 * active_customers / FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY month_offset), 2) AS retention_pct
    FROM ret
),
margin_agg AS (
    SELECT
        COUNT(*) AS orders,
        ROUND(SUM(o.net_amount), 2) AS net_rev,
        ROUND(SUM(o.net_amount - o.units * p.unit_cost), 2) AS gross_margin
    FROM orders o
    JOIN products p ON p.sku_id = o.sku_id
)
SELECT
    (SELECT orders FROM margin_agg) AS orders,
    (SELECT COUNT(DISTINCT customer_id) FROM order_customers) AS customers,
    (SELECT retention_pct FROM ret_pct WHERE cohort_month = '2026-10' AND month_offset = 1) AS oct_m1_ret_pct,
    (SELECT net_rev FROM margin_agg) AS net_rev,
    (SELECT gross_margin FROM margin_agg) AS gross_margin,
    ROUND((SELECT net_rev FROM margin_agg) - 45095.24, 2) AS rev_variance,
    ROUND((SELECT gross_margin FROM margin_agg) - 25136.24, 2) AS margin_variance;
