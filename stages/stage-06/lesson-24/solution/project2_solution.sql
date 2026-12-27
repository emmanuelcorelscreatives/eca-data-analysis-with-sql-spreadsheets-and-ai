-- Project 2 Solution: Segment Profitability & Reconciled Executive Pack
SET search_path TO lesson24, public;

WITH enriched AS (
    SELECT
        o.order_id,
        o.order_month,
        oc.customer_id,
        oc.segment,
        o.net_amount,
        (o.units * p.unit_cost) AS recomputed_cogs,
        (o.net_amount - o.units * p.unit_cost) AS recomputed_margin
    FROM orders o
    JOIN products p ON p.sku_id = o.sku_id
    JOIN order_customers oc ON oc.order_id = o.order_id
),
seg_summary AS (
    SELECT
        segment,
        COUNT(*) AS orders,
        COUNT(DISTINCT customer_id) AS customers,
        ROUND(SUM(net_amount), 2) AS net_rev,
        ROUND(SUM(recomputed_cogs), 2) AS total_cogs,
        ROUND(SUM(recomputed_margin), 2) AS gross_margin,
        ROUND(100.0 * SUM(recomputed_margin) / NULLIF(SUM(net_amount), 0), 2) AS margin_pct
    FROM enriched
    GROUP BY segment
)
SELECT
    segment,
    orders,
    customers,
    net_rev,
    total_cogs,
    gross_margin,
    margin_pct,
    ROUND(SUM(net_rev) OVER (), 2) AS pack_total_rev,
    ROUND(SUM(gross_margin) OVER (), 2) AS pack_total_margin
FROM seg_summary
ORDER BY gross_margin DESC;
