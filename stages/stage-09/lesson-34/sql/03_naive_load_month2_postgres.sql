-- Lesson 34: the naive refresh. Append the month-2 file straight into the typed table.
-- This is expected to FAIL, and the failure is the lesson:
-- the header says net_sales, so the contract column net_revenue is missing.
\copy harbormart_orders (order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin) FROM 'data/harbormart_may_2027_month2_refresh.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
