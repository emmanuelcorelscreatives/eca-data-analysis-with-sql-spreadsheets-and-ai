-- Stage 7, Lesson 26: Bidirectional Bridge Pipeline (DuckDB -> PG19 Mart + Parquet) & 3-Way Parity
LOAD postgres;
ATTACH 'dbname=harbormart host=/var/run/postgresql' AS pg (TYPE POSTGRES);

-- 1. Build clean channel-region mart from Parquet snapshot and write back to PG19 + Parquet
DELETE FROM pg.lesson26.channel_region_mart;

INSERT INTO pg.lesson26.channel_region_mart
SELECT
    channel,
    COALESCE(region, 'Unassigned') AS region_clean,
    COUNT(*)::INT AS orders,
    ROUND(SUM(net_amount), 2) AS net_rev,
    ROUND(SUM(gross_margin), 2) AS gross_margin,
    ROUND(100.0 * SUM(gross_margin) / NULLIF(SUM(net_amount), 0), 2) AS margin_pct
FROM read_parquet('exports/orders_from_pg.parquet')
GROUP BY 1, 2;

COPY (SELECT * FROM pg.lesson26.channel_region_mart ORDER BY net_rev DESC)
TO 'exports/channel_region_mart.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);

-- 2. 3-WAY CONTROL-TOTAL PARITY GATE (PG19 Raw vs PG19 Mart vs Local Parquet)
WITH parity AS (
    SELECT 'PG19_RAW_ORDERS' AS source, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS net_rev, ROUND(SUM(gross_margin), 2) AS gross_margin
    FROM pg.lesson26.orders
    UNION ALL
    SELECT 'PG19_MART_TABLE', SUM(orders), ROUND(SUM(net_rev), 2), ROUND(SUM(gross_margin), 2)
    FROM pg.lesson26.channel_region_mart
    UNION ALL
    SELECT 'LOCAL_PARQUET_MART', SUM(orders), ROUND(SUM(net_rev), 2), ROUND(SUM(gross_margin), 2)
    FROM read_parquet('exports/channel_region_mart.parquet')
)
SELECT
    source,
    orders,
    net_rev,
    gross_margin,
    ROUND(net_rev - 45095.24, 2) AS rev_variance,
    ROUND(gross_margin - 25136.24, 2) AS margin_variance
FROM parity;
