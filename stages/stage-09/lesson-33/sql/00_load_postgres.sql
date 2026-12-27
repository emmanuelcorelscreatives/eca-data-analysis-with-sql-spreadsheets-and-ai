-- Lesson 33: load the HarborMart order extracts into PostgreSQL 19 with explicit types.
-- Run from the lab folder:  psql -d harbormart_l33 -f sql/00_load_postgres.sql
DROP TABLE IF EXISTS harbormart_orders;
CREATE TABLE harbormart_orders (
    order_id     TEXT PRIMARY KEY,
    order_date   DATE           NOT NULL,
    region       TEXT           NOT NULL,
    channel      TEXT           NOT NULL,
    category     TEXT           NOT NULL,
    units_sold   INTEGER        NOT NULL,
    net_revenue  NUMERIC(12, 2) NOT NULL,
    gross_margin NUMERIC(12, 2) NOT NULL
);

-- \copy runs on the client, so it reads files relative to the folder where psql was started.
\copy harbormart_orders FROM 'data/harbormart_q1_2027_orders.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

SELECT count(*) AS orders, sum(net_revenue) AS net_revenue, min(order_date) AS first_day, max(order_date) AS last_day
FROM harbormart_orders;
