-- Stage 4, Lesson 14: Load HarborMart with true SQL NULLs in region + excluded_regions table
DROP SCHEMA IF EXISTS lesson14 CASCADE;
CREATE SCHEMA lesson14;
SET search_path TO lesson14, public;

CREATE TABLE lesson14.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson14.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30),  -- NULLABLE: 9 unmapped orders have region IS NULL
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson14.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

CREATE TABLE lesson14.excluded_regions (
    region VARCHAR(30)
);
INSERT INTO lesson14.excluded_regions VALUES ('West'), (NULL);

\copy lesson14.products FROM 'raw/harbormart_products_l14.csv' WITH (FORMAT csv, HEADER true);
\copy lesson14.orders   FROM 'raw/harbormart_orders_l14.csv'   WITH (FORMAT csv, HEADER true, NULL '');

SELECT
    COUNT(*) AS total_orders,
    COUNT(region) AS non_null_regions,
    COUNT(*) - COUNT(region) AS null_regions,
    ROUND(SUM(net_amount), 2) AS total_rev_usd
FROM lesson14.orders;
