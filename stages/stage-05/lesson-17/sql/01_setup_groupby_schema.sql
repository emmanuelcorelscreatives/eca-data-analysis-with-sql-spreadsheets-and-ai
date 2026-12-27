-- Stage 5, Lesson 17: HarborMart orders for GROUP BY, grain, WHERE vs HAVING, and FILTER
DROP SCHEMA IF EXISTS lesson17 CASCADE;
CREATE SCHEMA lesson17;
SET search_path TO lesson17, public;

CREATE TABLE lesson17.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson17.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson17.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson17.products FROM 'raw/harbormart_products_l17.csv' WITH (FORMAT csv, HEADER true)
\copy lesson17.orders   FROM 'raw/harbormart_orders_l17.csv'   WITH (FORMAT csv, HEADER true, NULL '')

SELECT
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
    COUNT(*) FILTER (WHERE region IS NULL) AS null_regions,
    ROUND(SUM(net_amount), 2) AS control_total_rev
FROM lesson17.orders;
