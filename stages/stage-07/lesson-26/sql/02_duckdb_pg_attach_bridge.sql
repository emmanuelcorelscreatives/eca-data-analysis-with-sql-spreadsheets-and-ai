-- Stage 7, Lesson 26: Zero-ETL ATTACH Bridge, Type Mapping & NULL-Handling Trap
LOAD postgres;
ATTACH 'dbname=harbormart host=/var/run/postgresql' AS pg (TYPE POSTGRES, READ_ONLY);

-- 1. LIVE TYPE MAPPING CHECK: DuckDB maps PG19 NUMERIC(10,2) directly to exact DECIMAL(10,2)
DESCRIBE SELECT order_id, order_date, region, units, net_amount, gross_margin
FROM pg.lesson26.orders;

-- 2. EXPORT LIVE PG19 TABLE TO PARQUET (preserves DECIMAL + true SQL NULLs) vs CSV
COPY (SELECT * FROM pg.lesson26.orders) TO 'exports/orders_from_pg.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);
COPY (SELECT * FROM pg.lesson26.orders) TO 'exports/orders_from_pg.csv' (HEADER, DELIMITER ',');

-- 3. FAILURE-FIRST NULL TRAP: CSV read with nullstr='__NONE__' turns empty '' into phantom strings (0 NULLs!)
SELECT 'PARQUET_TRUE_NULLS' AS check_name,
       COUNT(*) AS total_orders,
       COUNT(*) FILTER (WHERE region IS NULL) AS null_region_orders,
       ROUND(SUM(net_amount) FILTER (WHERE region IS NULL), 2) AS null_region_rev
FROM read_parquet('exports/orders_from_pg.parquet')
UNION ALL
SELECT 'CSV_BROKEN_NULLSTR',
       COUNT(*),
       COUNT(*) FILTER (WHERE region IS NULL),
       COALESCE(ROUND(SUM(net_amount) FILTER (WHERE region IS NULL), 2), 0.00)
FROM read_csv('exports/orders_from_pg.csv', header=true, nullstr='__NONE__', types={'net_amount':'DECIMAL(10,2)'});

-- 4. CROSS-ENGINE JOIN: Live PostgreSQL 19 orders joined to local CSV regions in one SQL query!
SELECT
    COALESCE(r.region_manager, 'Unassigned') AS region_manager,
    COUNT(*) AS orders,
    ROUND(SUM(o.net_amount), 2) AS net_rev,
    ROUND(SUM(o.gross_margin), 2) AS gross_margin
FROM pg.lesson26.orders o
LEFT JOIN read_csv('raw/harbormart_regions_l26.csv', header=true) r
  ON r.region = o.region
GROUP BY 1
ORDER BY net_rev DESC;
