-- HarborMart Retail schema for PostgreSQL 19
-- Lesson 1 uses the clean extracts. Grain notes:
--   customers: one row per customer
--   products: one row per product
--   orders: one row per order
--   order_items: one row per order line
--   returns: one row per returned order line
--   marketing_spend: one row per channel per day

DROP TABLE IF EXISTS returns;
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS marketing_spend;

CREATE TABLE customers (
    customer_id   text PRIMARY KEY,
    customer_name text NOT NULL,
    city          text NOT NULL,
    segment       text,
    signup_date   date NOT NULL
);

CREATE TABLE products (
    product_id   text PRIMARY KEY,
    product_name text NOT NULL,
    category     text NOT NULL,
    unit_cost    numeric(12,2) NOT NULL,
    list_price   numeric(12,2) NOT NULL
);

CREATE TABLE orders (
    order_id    text PRIMARY KEY,
    customer_id text REFERENCES customers(customer_id),
    order_ts    timestamp NOT NULL,
    channel     text NOT NULL,
    status      text NOT NULL
);

CREATE TABLE order_items (
    order_item_id   text PRIMARY KEY,
    order_id        text NOT NULL REFERENCES orders(order_id),
    product_id      text NOT NULL REFERENCES products(product_id),
    quantity        integer NOT NULL,
    unit_price      numeric(12,2) NOT NULL,
    discount_amount numeric(12,2) NOT NULL
);

CREATE TABLE returns (
    return_id     text PRIMARY KEY,
    order_item_id text NOT NULL REFERENCES order_items(order_item_id),
    return_ts     timestamp NOT NULL,
    quantity      integer NOT NULL,
    refund_amount numeric(12,2) NOT NULL,
    reason        text
);

CREATE TABLE marketing_spend (
    spend_id   text PRIMARY KEY,
    spend_date date NOT NULL,
    channel    text NOT NULL,
    campaign   text NOT NULL,
    amount     numeric(12,2) NOT NULL
);
