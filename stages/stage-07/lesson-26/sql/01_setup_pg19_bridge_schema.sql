-- Stage 7, Lesson 26: PostgreSQL 19 Source & Target Mart Schema for DuckDB Bridge
CREATE SCHEMA IF NOT EXISTS lesson26;
SET search_path TO lesson26, public;

DROP TABLE IF EXISTS channel_region_mart CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS regions CASCADE;

CREATE TABLE regions (
    region TEXT PRIMARY KEY,
    region_manager TEXT NOT NULL,
    warehouse_hub TEXT NOT NULL
);

CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    order_date DATE NOT NULL,
    order_month TEXT NOT NULL,
    region TEXT,
    channel TEXT NOT NULL,
    category TEXT NOT NULL,
    sku_id TEXT NOT NULL,
    sku_name TEXT NOT NULL,
    units INT NOT NULL,
    net_amount NUMERIC(10,2) NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL,
    cogs NUMERIC(10,2) NOT NULL,
    gross_margin NUMERIC(10,2) NOT NULL
);

CREATE TABLE channel_region_mart (
    channel TEXT NOT NULL,
    region_clean TEXT NOT NULL,
    orders INT NOT NULL,
    net_rev NUMERIC(12,2) NOT NULL,
    gross_margin NUMERIC(12,2) NOT NULL,
    margin_pct NUMERIC(6,2)
);

\copy regions FROM 'raw/harbormart_regions_l26.csv' CSV HEADER
\copy orders FROM 'raw/harbormart_orders_l26.csv' CSV HEADER

SELECT COUNT(*) AS orders,
       COUNT(*) FILTER (WHERE region IS NULL) AS null_region_orders,
       ROUND(SUM(net_amount), 2) AS net_rev,
       ROUND(SUM(gross_margin), 2) AS gross_margin
FROM orders;
