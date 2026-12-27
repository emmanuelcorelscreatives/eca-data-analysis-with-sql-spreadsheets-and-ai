-- Stage 4, Lesson 15: Load HarborMart orders (246 paid + 3 $0.00 warranty replacements = 249 rows) + text staging table
DROP SCHEMA IF EXISTS lesson15 CASCADE;
CREATE SCHEMA lesson15;
SET search_path TO lesson15, public;

CREATE TABLE lesson15.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson15.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),  -- NULLABLE: 10 orders have region IS NULL (9 paid + 1 replacement)
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson15.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson15.products FROM 'raw/harbormart_products_l15.csv' WITH (FORMAT csv, HEADER true)
\copy lesson15.orders   FROM 'raw/harbormart_orders_l15.csv'   WITH (FORMAT csv, HEADER true, NULL '')

CREATE TABLE lesson15.raw_price_import (
    sku_id         TEXT NOT NULL,
    effective_text TEXT NOT NULL,
    price_text     TEXT NOT NULL
);
INSERT INTO lesson15.raw_price_import VALUES
    ('HM-EL-01', '2027-01-15', '149.95'),
    ('HM-OF-01', '2027-02-01', '84.50'),
    ('HM-HG-01', '2027-03-10', '62.00');

SELECT
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE net_amount > 0) AS paid_orders,
    COUNT(*) FILTER (WHERE net_amount = 0) AS zero_dollar_orders,
    COUNT(*) FILTER (WHERE region IS NULL) AS null_regions,
    ROUND(SUM(net_amount), 2) AS control_total_rev
FROM lesson15.orders;
