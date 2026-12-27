-- Stage 5, Lesson 20: HarborMart schema for INNER JOIN, LEFT JOIN, and fan-out traps
DROP SCHEMA IF EXISTS lesson20 CASCADE;
CREATE SCHEMA lesson20;
SET search_path TO lesson20, public;

CREATE TABLE lesson20.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson20.regions (
    region         VARCHAR(30) PRIMARY KEY,
    region_manager VARCHAR(80) NOT NULL,
    warehouse_hub  VARCHAR(60) NOT NULL
);

CREATE TABLE lesson20.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson20.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

CREATE TABLE lesson20.shipments (
    shipment_id   VARCHAR(20) PRIMARY KEY,
    order_id      VARCHAR(30) NOT NULL REFERENCES lesson20.orders(order_id),
    parcel_no     INTEGER NOT NULL CHECK (parcel_no > 0),
    carrier       VARCHAR(20) NOT NULL,
    shipping_cost NUMERIC(10,2) NOT NULL CHECK (shipping_cost >= 0)
);

CREATE TABLE lesson20.sku_promotions (
    promo_id   VARCHAR(20) PRIMARY KEY,
    sku_id     VARCHAR(20) NOT NULL REFERENCES lesson20.products(sku_id),
    promo_name VARCHAR(60) NOT NULL
);

\copy lesson20.products       FROM 'raw/harbormart_products_l20.csv'       WITH (FORMAT csv, HEADER true)
\copy lesson20.regions        FROM 'raw/harbormart_regions_l20.csv'        WITH (FORMAT csv, HEADER true)
\copy lesson20.orders         FROM 'raw/harbormart_orders_l20.csv'         WITH (FORMAT csv, HEADER true, NULL '')
\copy lesson20.shipments      FROM 'raw/harbormart_shipments_l20.csv'      WITH (FORMAT csv, HEADER true)
\copy lesson20.sku_promotions FROM 'raw/harbormart_sku_promotions_l20.csv' WITH (FORMAT csv, HEADER true)

SELECT
    (SELECT COUNT(*) FROM lesson20.orders) AS orders_rows,
    (SELECT ROUND(SUM(net_amount), 2) FROM lesson20.orders) AS control_total_rev,
    (SELECT COUNT(*) FROM lesson20.regions) AS region_lookup_rows,
    (SELECT COUNT(*) FROM lesson20.shipments) AS shipment_rows,
    (SELECT COUNT(*) FROM lesson20.sku_promotions) AS promo_rows;
