-- Stage 7, Lesson 26 Mini-Challenge Solution (DuckDB -> PG19 READ_ONLY ATTACH)
LOAD postgres;
ATTACH 'dbname=harbormart host=/var/run/postgresql' AS pg (TYPE POSTGRES, READ_ONLY);

WITH cat_audit AS (
    SELECT
        category,
        COUNT(*) AS orders,
        COUNT(*) FILTER (WHERE region IS NULL) AS null_region_orders,
        ROUND(SUM(net_amount), 2) AS net_rev,
        ROUND(SUM(gross_margin), 2) AS gross_margin
    FROM pg.lesson26.orders
    GROUP BY category
)
SELECT
    category,
    orders,
    null_region_orders,
    net_rev,
    gross_margin,
    SUM(orders) OVER () AS total_orders,
    SUM(null_region_orders) OVER () AS total_null_regions,
    ROUND(SUM(net_rev) OVER (), 2) AS total_rev
FROM cat_audit
ORDER BY net_rev DESC;
