-- Lesson 34: rebuild the Lesson 33 baseline (Q1 2027 + the April 2027 refresh) in PostgreSQL 19.
-- Run from the lab folder:  psql -d harbormart_l34 -f sql/00_load_baseline_postgres.sql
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

\copy harbormart_orders FROM 'data/harbormart_q1_2027_orders.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
\copy harbormart_orders FROM 'data/harbormart_april_2027_refresh_batch.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

SELECT count(*) AS row_count,
       count(DISTINCT order_id) AS distinct_keys,
       round(sum(net_revenue), 2) AS net_revenue,
       min(order_date) AS first_day,
       max(order_date) AS last_day
FROM harbormart_orders;
