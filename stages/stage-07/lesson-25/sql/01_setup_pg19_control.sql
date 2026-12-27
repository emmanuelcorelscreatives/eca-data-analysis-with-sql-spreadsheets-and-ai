-- Stage 7, Lesson 25: PostgreSQL 19 Control-Total Reference Schema
CREATE SCHEMA IF NOT EXISTS lesson25;
SET search_path TO lesson25, public;

DROP TABLE IF EXISTS orders CASCADE;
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

\copy orders FROM 'raw/harbormart_orders_l25.csv' CSV HEADER

SELECT 'PG19_CONTROL' AS source,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS net_rev,
       ROUND(SUM(gross_margin), 2) AS gross_margin
FROM orders;
