-- Stage 4, Lesson 13: Create lesson13 schema with Primary Key, Foreign Key & CHECK constraints
DROP SCHEMA IF EXISTS lesson13 CASCADE;
CREATE SCHEMA lesson13;
SET search_path TO lesson13, public;

CREATE TABLE lesson13.products (
    sku_id    VARCHAR(20) PRIMARY KEY,
    sku_name  VARCHAR(120) NOT NULL,
    category  VARCHAR(40)  NOT NULL,
    unit_cost NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0)
);

CREATE TABLE lesson13.orders (
    order_id     VARCHAR(30) PRIMARY KEY,
    order_date   DATE NOT NULL,
    order_month  CHAR(7) NOT NULL,
    region       VARCHAR(30) NOT NULL,
    channel      VARCHAR(30) NOT NULL,
    category     VARCHAR(40) NOT NULL,
    sku_id       VARCHAR(20) NOT NULL REFERENCES lesson13.products(sku_id),
    sku_name     VARCHAR(120) NOT NULL,
    units        INTEGER NOT NULL CHECK (units > 0),
    net_amount   NUMERIC(10,2) NOT NULL CHECK (net_amount >= 0),
    unit_cost    NUMERIC(10,2) NOT NULL CHECK (unit_cost >= 0),
    cogs         NUMERIC(10,2) NOT NULL CHECK (cogs >= 0),
    gross_margin NUMERIC(10,2) NOT NULL
);

\copy lesson13.products FROM 'raw/harbormart_products_l13.csv' WITH (FORMAT csv, HEADER true);
\copy lesson13.orders   FROM 'raw/harbormart_orders_l13.csv'   WITH (FORMAT csv, HEADER true);

SELECT 'products' AS table_name, COUNT(*) AS rows FROM lesson13.products
UNION ALL
SELECT 'orders', COUNT(*) FROM lesson13.orders;
