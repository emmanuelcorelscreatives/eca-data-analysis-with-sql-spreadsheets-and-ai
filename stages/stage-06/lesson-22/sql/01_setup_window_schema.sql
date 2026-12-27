-- Stage 6, Lesson 22: HarborMart schema for Window Functions Foundations
DROP SCHEMA IF EXISTS lesson22 CASCADE;
CREATE SCHEMA lesson22;
SET search_path TO lesson22, public;

CREATE TABLE lesson22.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson22.regions (
    region         VARCHAR(30) PRIMARY KEY,
    region_manager VARCHAR(80) NOT NULL,
    warehouse_hub  VARCHAR(60) NOT NULL
);

CREATE TABLE lesson22.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson22.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson22.products FROM 'raw/harbormart_products_l22.csv' WITH (FORMAT csv, HEADER true)
\copy lesson22.regions  FROM 'raw/harbormart_regions_l22.csv'  WITH (FORMAT csv, HEADER true)
\copy lesson22.orders   FROM 'raw/harbormart_orders_l22.csv'   WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    (SELECT COUNT(*) FROM lesson22.orders) AS orders_rows,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson22.orders) AS control_total_rev,
    (SELECT COUNT(DISTINCT category) FROM lesson22.orders) AS categories,
    (SELECT COUNT(*) FROM lesson22.products) AS products_rows;
