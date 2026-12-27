-- Lesson 34: clean export of the accepted orders, same contract as Lesson 33.
\copy (SELECT order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin FROM harbormart_orders ORDER BY order_id) TO 'exports/harbormart_orders_clean_pg.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

\copy (SELECT source_row, order_id, rule, disposition, raw_value, explanation FROM month2_exceptions ORDER BY exception_id) TO 'exports/month2_exceptions.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
