-- Lesson 36: clean SQL export. The workbook reads this file, not a typed copy.
\copy (SELECT order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin FROM harbormart_orders ORDER BY order_id) TO 'exports/orders_clean_export.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
