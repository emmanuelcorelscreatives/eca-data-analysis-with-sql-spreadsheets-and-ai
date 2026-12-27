-- Stage 7, Lesson 25 Mini-Challenge Solution (DuckDB 2.0.1 LTS)
WITH exp_by_carrier AS (
    SELECT
        shipping_meta.carrier AS carrier,
        COUNT(*) AS exp_orders,
        ROUND(SUM(CAST(net_amount AS DECIMAL(10,2))), 2) AS exp_rev,
        ROUND(SUM(CAST(gross_margin AS DECIMAL(10,2))), 2) AS exp_margin
    FROM read_json('raw/harbormart_orders_l25.json')
    WHERE shipping_meta.expedited = true
    GROUP BY shipping_meta.carrier
)
SELECT
    carrier,
    exp_orders,
    exp_rev,
    exp_margin,
    SUM(exp_orders) OVER () AS total_exp_orders,
    ROUND(SUM(exp_rev) OVER (), 2) AS total_exp_rev
FROM exp_by_carrier
ORDER BY exp_rev DESC;
