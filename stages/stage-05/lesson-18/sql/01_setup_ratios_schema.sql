-- Stage 5, Lesson 18: HarborMart orders for business ratios, return rates, and weighted averages
DROP SCHEMA IF EXISTS lesson18 CASCADE;
CREATE SCHEMA lesson18;
SET search_path TO lesson18, public;

CREATE TABLE lesson18.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson18.orders (
    order_id       VARCHAR(30) PRIMARY KEY,
    order_date     DATE NOT NULL,
    order_month    CHAR(7) NOT NULL,
    region         VARCHAR(30),
    channel        VARCHAR(30) NOT NULL,
    category       VARCHAR(40) NOT NULL,
    sku_id         VARCHAR(20) NOT NULL REFERENCES lesson18.products(sku_id),
    sku_name       VARCHAR(120) NOT NULL,
    units          INTEGER NOT NULL CHECK (units > 0),
    net_amount     NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost      NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs           NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin   NUMERIC(10,2) NOT NULL,
    is_returned    BOOLEAN NOT NULL DEFAULT FALSE,
    returned_units INTEGER NOT NULL DEFAULT 0 CHECK (returned_units >= 0)
);

\copy lesson18.products FROM 'raw/harbormart_products_l18.csv' WITH (FORMAT csv, HEADER true)
\copy lesson18.orders   FROM 'raw/harbormart_orders_l18.csv'   WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE is_returned) AS returned_orders,
    SUM(units) AS total_units,
    ROUND(SUM(net_amount), 2) AS control_total_rev,
    ROUND(SUM(gross_margin), 2) AS total_gross_margin
FROM lesson18.orders;
