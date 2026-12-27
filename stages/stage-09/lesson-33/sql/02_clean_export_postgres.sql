-- Lesson 33: the CLEAN, typed export contract from PostgreSQL 19.
-- 1. Explicit column list in a fixed order  -> headers never drift.
-- 2. ISO 8601 dates (YYYY-MM-DD)            -> no day/month ambiguity.
-- 3. NUMERIC(12,2) values printed as-is    -> decimal point, 2 decimals, no thousands separators.
-- 4. UTF-8 encoding, comma delimiter, one header row.
-- 5. ORDER BY order_id                     -> byte-stable file for the same data.
\copy (SELECT order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin FROM harbormart_orders ORDER BY order_id) TO 'exports/harbormart_orders_clean_pg.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
