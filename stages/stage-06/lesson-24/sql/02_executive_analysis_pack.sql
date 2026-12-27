-- Stage 6, Lesson 24 (Project 2): Validated SQL Executive Analysis Pack (Cohorts, Retention & Margin)
SET search_path TO lesson24, public;

-- 1. FAILURE-FIRST: Why raw order rows inflate Month-0 cohort sizes (83 vs 55 in 2026-10)
WITH first_m AS (
    SELECT oc.customer_id, MIN(o.order_month) AS cohort_month
    FROM orders o
    JOIN order_customers oc ON oc.order_id = o.order_id
    GROUP BY oc.customer_id
)
SELECT
    f.cohort_month,
    COUNT(*) AS naive_order_rows,
    COUNT(DISTINCT oc.customer_id) AS true_cohort_customers
FROM orders o
JOIN order_customers oc ON oc.order_id = o.order_id
JOIN first_m f ON f.customer_id = oc.customer_id
WHERE o.order_month = f.cohort_month
GROUP BY f.cohort_month
ORDER BY f.cohort_month;

-- 2. COHORT RETENTION MATRIX (Deduplicated to (customer_id, order_month) grain first)
WITH cust_months AS (
    SELECT DISTINCT
        oc.customer_id,
        o.order_month,
        (SPLIT_PART(o.order_month, '-', 1)::int * 12 + SPLIT_PART(o.order_month, '-', 2)::int) AS ym_idx
    FROM orders o
    JOIN order_customers oc ON oc.order_id = o.order_id
),
first_m AS (
    SELECT customer_id, MIN(order_month) AS cohort_month, MIN(ym_idx) AS cohort_idx
    FROM cust_months
    GROUP BY customer_id
),
cohort_activity AS (
    SELECT
        f.cohort_month,
        (cm.ym_idx - f.cohort_idx) AS month_offset,
        COUNT(DISTINCT cm.customer_id) AS active_customers
    FROM cust_months cm
    JOIN first_m f ON f.customer_id = cm.customer_id
    GROUP BY f.cohort_month, (cm.ym_idx - f.cohort_idx)
)
SELECT
    cohort_month,
    month_offset,
    active_customers,
    FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY month_offset) AS cohort_size,
    ROUND(
        100.0 * active_customers
        / NULLIF(FIRST_VALUE(active_customers) OVER (PARTITION BY cohort_month ORDER BY month_offset), 0),
        2
    ) AS retention_pct
FROM cohort_activity
WHERE cohort_month IN ('2026-10', '2026-11', '2026-12') AND month_offset <= 3
ORDER BY cohort_month, month_offset;

-- 3. CATEGORY GROSS MARGIN & PROFITABILITY PACK (Reconciled to $45,095.24 / $25,136.24)
WITH cat_margin AS (
    SELECT
        o.category,
        COUNT(*) AS orders,
        SUM(o.units) AS units,
        ROUND(SUM(o.net_amount), 2) AS net_rev,
        ROUND(SUM(o.units * p.unit_cost), 2) AS recomputed_cogs,
        ROUND(SUM(o.net_amount - o.units * p.unit_cost), 2) AS gross_margin
    FROM orders o
    JOIN products p ON p.sku_id = o.sku_id
    GROUP BY o.category
)
SELECT
    category,
    orders,
    net_rev,
    recomputed_cogs,
    gross_margin,
    ROUND(100.0 * gross_margin / NULLIF(net_rev, 0), 2) AS margin_pct,
    ROUND(100.0 * gross_margin / SUM(gross_margin) OVER (), 2) AS share_of_margin_pct
FROM cat_margin
ORDER BY gross_margin DESC;

-- 4. EXECUTIVE PACK VALIDATION GATE (Control-Total & Cohort Reconciliation)
WITH raw_ctrl AS (
    SELECT
        COUNT(*) AS raw_orders,
        ROUND(SUM(net_amount), 2) AS raw_rev,
        ROUND(SUM(gross_margin), 2) AS raw_margin
    FROM orders
),
pack_margin AS (
    SELECT
        COUNT(*) AS pack_orders,
        ROUND(SUM(o.net_amount), 2) AS pack_rev,
        ROUND(SUM(o.net_amount - o.units * p.unit_cost), 2) AS pack_margin
    FROM orders o
    JOIN products p ON p.sku_id = o.sku_id
),
cohort_ctrl AS (
    SELECT COUNT(DISTINCT customer_id) AS cohort_customers
    FROM order_customers
)
SELECT
    r.raw_orders,
    p.pack_orders,
    c.cohort_customers,
    p.pack_rev,
    p.pack_margin,
    ROUND(p.pack_rev - r.raw_rev, 2) AS rev_variance,
    ROUND(p.pack_margin - r.raw_margin, 2) AS margin_variance,
    CASE
        WHEN r.raw_orders = p.pack_orders
         AND p.pack_rev = r.raw_rev
         AND p.pack_margin = r.raw_margin
         AND c.cohort_customers = 110
        THEN 'PACK_VALIDATED_OK'
        ELSE 'VALIDATION_FAILED'
    END AS pack_status
FROM raw_ctrl r
CROSS JOIN pack_margin p
CROSS JOIN cohort_ctrl c;
