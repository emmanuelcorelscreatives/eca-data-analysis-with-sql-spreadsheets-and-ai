-- Stage 6, Lesson 24 (Project 2): Validated SQL Executive Analysis Pack (Cohorts, Retention & Margin)
CREATE SCHEMA IF NOT EXISTS lesson24;
SET search_path TO lesson24, public;

DROP TABLE IF EXISTS order_customers CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS regions CASCADE;

CREATE TABLE regions (
    region TEXT PRIMARY KEY,
    region_manager TEXT NOT NULL,
    warehouse_hub TEXT NOT NULL
);

CREATE TABLE products (
    sku_id TEXT PRIMARY KEY,
    sku_name TEXT NOT NULL,
    category TEXT NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL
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

CREATE TABLE order_customers (
    order_id TEXT PRIMARY KEY REFERENCES orders(order_id),
    customer_id TEXT NOT NULL,
    segment TEXT NOT NULL
);

\copy regions FROM 'raw/harbormart_regions_l24.csv' CSV HEADER
\copy products FROM 'raw/harbormart_products_l24.csv' CSV HEADER
\copy orders FROM 'raw/harbormart_orders_l24.csv' CSV HEADER
\copy order_customers FROM 'raw/harbormart_order_customers_l24.csv' CSV HEADER

SELECT COUNT(*) AS orders,
       (SELECT COUNT(DISTINCT customer_id) FROM order_customers) AS distinct_customers,
       ROUND(SUM(net_amount), 2) AS control_rev,
       ROUND(SUM(cogs), 2) AS control_cogs,
       ROUND(SUM(gross_margin), 2) AS control_margin
FROM orders;
