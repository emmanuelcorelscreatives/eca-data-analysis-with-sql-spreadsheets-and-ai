-- Stage 4, Lesson 16: HarborMart clean orders + messy text/timestamp staging feed
DROP SCHEMA IF EXISTS lesson16 CASCADE;
CREATE SCHEMA lesson16;
SET search_path TO lesson16, public;

CREATE TABLE lesson16.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson16.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson16.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson16.products FROM 'raw/harbormart_products_l16.csv' WITH (FORMAT csv, HEADER true)
\copy lesson16.orders   FROM 'raw/harbormart_orders_l16.csv'   WITH (FORMAT csv, HEADER true, NULL '')

CREATE TABLE lesson16.raw_order_feed (
    order_id       VARCHAR(30) PRIMARY KEY,
    order_date_raw TEXT NOT NULL,
    order_ts_raw   TEXT NOT NULL,
    region_raw     TEXT,
    channel_raw    TEXT NOT NULL,
    category_raw   TEXT NOT NULL,
    net_amount     NUMERIC(10,2) NOT NULL
);

\copy lesson16.raw_order_feed FROM 'raw/harbormart_raw_feed_l16.csv' WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
    COUNT(*) FILTER (WHERE region IS NULL) AS null_regions,
    ROUND(SUM(net_amount), 2) AS control_total_rev
FROM lesson16.orders;

SELECT COUNT(*) AS feed_rows, ROUND(SUM(net_amount), 2) AS feed_total
FROM lesson16.raw_order_feed;
