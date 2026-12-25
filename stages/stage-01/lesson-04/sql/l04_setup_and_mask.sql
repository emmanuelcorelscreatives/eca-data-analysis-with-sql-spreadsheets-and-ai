-- Stage 1 Finale Lesson 4: PostgreSQL 19 PII Masking & Control Total
DROP VIEW IF EXISTS l04_customers_safe CASCADE;
DROP TABLE IF EXISTS l04_orders CASCADE;
DROP TABLE IF EXISTS l04_customers_raw CASCADE;

CREATE TABLE l04_customers_raw (
    customer_id     TEXT PRIMARY KEY,
    customer_name   TEXT NOT NULL,
    email           TEXT NOT NULL,
    phone           TEXT NOT NULL,
    street_address  TEXT NOT NULL,
    zip_code        TEXT NOT NULL,
    segment         TEXT NOT NULL,
    payment_token   TEXT NOT NULL
);

CREATE TABLE l04_orders (
    order_id           TEXT PRIMARY KEY,
    customer_id        TEXT NOT NULL REFERENCES l04_customers_raw(customer_id),
    order_date         DATE NOT NULL,
    channel            TEXT NOT NULL,
    order_shipping_fee NUMERIC(10,2) NOT NULL,
    order_total        NUMERIC(10,2) NOT NULL
);

\copy l04_customers_raw FROM '/workspace/data-analysis-2027/lesson04/lab/raw/customers_raw.csv' WITH (FORMAT csv, HEADER true);
\copy l04_orders FROM '/workspace/data-analysis-2027/lesson04/lab/raw/orders.csv' WITH (FORMAT csv, HEADER true);

CREATE VIEW l04_customers_safe AS
SELECT
    left(encode(sha256((customer_id || ':hm2027_salt')::bytea), 'hex'), 16) AS customer_token,
    split_part(email, '@', 2) AS email_domain,
    left(zip_code, 3) || 'XX' AS zip_prefix,
    segment
FROM l04_customers_raw;

SELECT * FROM l04_customers_safe ORDER BY customer_token LIMIT 5;

SELECT
    COUNT(*) AS order_rows,
    COUNT(DISTINCT o.customer_id) AS unique_customers,
    SUM(o.order_total) AS net_revenue
FROM l04_orders o
JOIN l04_customers_raw c ON o.customer_id = c.customer_id;
