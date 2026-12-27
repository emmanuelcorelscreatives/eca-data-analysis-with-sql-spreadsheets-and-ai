-- Lesson 33: a NAIVE export that looks fine on screen but breaks downstream spreadsheets.
-- The to_char() format FM999G999D00 prints display-formatted numbers such as 1,125.80,
-- and to_char(..., 'DD/MM/YYYY') writes ambiguous day/month dates.
\copy (SELECT order_id, to_char(order_date, 'DD/MM/YYYY') AS order_date, region, channel, category, units_sold, to_char(net_revenue, 'FM999G999D00') AS net_revenue, to_char(gross_margin, 'FM999G999D00') AS gross_margin FROM harbormart_orders ORDER BY order_id) TO 'exports/naive_formatted_export.csv' WITH (FORMAT csv, HEADER true)
