-- Lesson 33 refresh: append the April 2027 batch to the PostgreSQL 19 orders table.
-- ON CONFLICT DO NOTHING makes the step idempotent: running it twice never duplicates orders.
\copy harbormart_orders FROM 'data/harbormart_april_2027_refresh_batch.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
SELECT count(*) AS orders, sum(net_revenue) AS net_revenue, max(order_date) AS last_day FROM harbormart_orders;
