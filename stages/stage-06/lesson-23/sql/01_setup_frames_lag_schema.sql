-- Stage 6, Lesson 23: HarborMart schema for Running Totals, Explicit Frames & LAG/LEAD
DROP SCHEMA IF EXISTS lesson23 CASCADE;
CREATE SCHEMA lesson23;
SET search_path TO lesson23, public;

CREATE TABLE lesson23.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson23.regions (
    region         VARCHAR(30) PRIMARY KEY,
    region_manager VARCHAR(80) NOT NULL,
    warehouse_hub  VARCHAR(60) NOT NULL
);

CREATE TABLE lesson23.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson23.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson23.products FROM 'raw/harbormart_products_l23.csv' WITH (FORMAT csv, HEADER true)
\copy lesson23.regions  FROM 'raw/harbormart_regions_l23.csv'  WITH (FORMAT csv, HEADER true)
\copy lesson23.orders   FROM 'raw/harbormart_orders_l23.csv'   WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    (SELECT COUNT(*) FROM lesson23.orders) AS orders_rows,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson23.orders) AS control_total_rev,
    (SELECT COUNT(DISTINCT order_month) FROM lesson23.orders) AS months_count;
