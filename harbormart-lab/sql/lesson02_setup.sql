-- Lesson 2: HarborMart Retail multi-line tables with explicit keys and data types
DROP TABLE IF EXISTS l02_order_items;
DROP TABLE IF EXISTS l02_orders;
DROP TABLE IF EXISTS l02_customers;

CREATE TABLE l02_customers (
    customer_id   text PRIMARY KEY,
    customer_name text NOT NULL,
    zip_code      text NOT NULL,   -- TEXT preserves leading zeros like '02138'
    segment       text NOT NULL
);

CREATE TABLE l02_orders (
    order_id           text PRIMARY KEY,
    customer_id        text NOT NULL REFERENCES l02_customers(customer_id),
    order_date         date NOT NULL,           -- ISO YYYY-MM-DD
    channel            text NOT NULL,
    order_shipping_fee numeric(12,2) NOT NULL,  -- Exact currency, never FLOAT
    order_total        numeric(12,2) NOT NULL
);

CREATE TABLE l02_order_items (
    order_item_id text PRIMARY KEY,
    order_id      text NOT NULL REFERENCES l02_orders(order_id),
    line_number   integer NOT NULL,
    sku_code      text NOT NULL,                -- TEXT preserves leading zeros like '04102'
    category      text NOT NULL,
    quantity      integer NOT NULL,
    unit_price    numeric(12,2) NOT NULL,
    line_total    numeric(12,2) NOT NULL,
    UNIQUE (order_id, line_number)              -- Natural composite key
);

\copy l02_customers   FROM '/workspace/data-analysis-2027/repo-rebuild/harbormart-lab/data/lesson02/l02_customers.csv'   WITH (FORMAT csv, HEADER true)
\copy l02_orders      FROM '/workspace/data-analysis-2027/repo-rebuild/harbormart-lab/data/lesson02/l02_orders.csv'      WITH (FORMAT csv, HEADER true)
\copy l02_order_items FROM '/workspace/data-analysis-2027/repo-rebuild/harbormart-lab/data/lesson02/l02_order_items.csv' WITH (FORMAT csv, HEADER true)
