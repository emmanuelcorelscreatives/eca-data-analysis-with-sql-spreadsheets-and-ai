-- Lesson 35: load the Lesson 34 controlled clean export.
-- This is the checked month-2 table: 225 orders, net revenue 90,340.27, through 2027-05-31.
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
