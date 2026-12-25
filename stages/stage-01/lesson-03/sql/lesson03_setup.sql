-- Lesson 3: Set Up Your 2027 Analysis Workspace
-- Loads the untouched HarborMart Retail raw CSVs into the clean lesson03 schema
-- inside the harbormart database (PostgreSQL 19). Run from this lesson folder:
--   psql -d harbormart -f sql/lesson03_setup.sql

DROP SCHEMA IF EXISTS lesson03 CASCADE;
CREATE SCHEMA lesson03;
SET search_path TO lesson03;

CREATE TABLE customers (
    customer_id   TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    zip_code      TEXT NOT NULL,
    segment       TEXT
);

CREATE TABLE orders (
    order_id           TEXT PRIMARY KEY,
    customer_id        TEXT NOT NULL REFERENCES customers(customer_id),
    order_date         DATE NOT NULL,
    channel            TEXT NOT NULL,
    order_shipping_fee NUMERIC(12,2) NOT NULL,
    order_total        NUMERIC(12,2) NOT NULL
);

CREATE TABLE order_items (
    order_item_id TEXT PRIMARY KEY,
    order_id      TEXT NOT NULL REFERENCES orders(order_id),
    line_number   INTEGER NOT NULL,
    sku_code      TEXT NOT NULL,
    category      TEXT NOT NULL,
    quantity      INTEGER NOT NULL,
    unit_price    NUMERIC(12,2) NOT NULL,
    line_total    NUMERIC(12,2) NOT NULL,
    UNIQUE (order_id, line_number)
);

\copy customers   FROM 'raw/customers.csv'   WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
\copy orders      FROM 'raw/orders.csv'      WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
\copy order_items FROM 'raw/order_items.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL SELECT 'orders', COUNT(*) FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items
ORDER BY 1;
