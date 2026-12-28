-- Lesson 36: load the controlled clean export carried forward from Lessons 34 and 35.
-- Checked table: 225 orders, 225 distinct keys, net revenue 90,340.27, 2027-01-01 through 2027-05-31.
DROP TABLE IF EXISTS harbormart_orders;
CREATE TABLE harbormart_orders (
    order_id     TEXT PRIMARY KEY,
    order_date   DATE NOT NULL,
    region       TEXT NOT NULL,
    channel      TEXT NOT NULL,
    category     TEXT NOT NULL,
    units_sold   INTEGER NOT NULL,
    net_revenue  NUMERIC(12,2) NOT NULL,
    gross_margin NUMERIC(12,2) NOT NULL
);
\copy harbormart_orders FROM 'data/harbormart_orders_clean_month2.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
