-- Lesson 34: automated control totals, computed on the SQL side.
-- Four controls, always together:
--   row_count      how many rows the table holds
--   distinct_keys  how many different order_id values (must equal row_count, or a key is duplicated)
--   net_revenue    the money total
--   first_day / last_day  the date range the data actually covers
SELECT count(*) AS row_count,
       count(DISTINCT order_id) AS distinct_keys,
       round(sum(net_revenue), 2) AS net_revenue,
       min(order_date) AS first_day,
       max(order_date) AS last_day
FROM harbormart_orders;
