-- Lesson 34: apply the fix and load only the rows that passed every rejection rule.
-- 1. The rename is handled by reading net_sales and writing net_revenue.
-- 2. Currency text is cleaned with replace(): remove '$' and ',' then cast to NUMERIC(12,2).
-- 3. Rows listed as REJECTED in month2_exceptions stay out of the table, but they remain in the exception table.
-- 4. Late rows are loaded, because they are real orders.
INSERT INTO harbormart_orders (order_id, order_date, region, channel, category, units_sold, net_revenue, gross_margin)
SELECT r.order_id,
       r.order_date::date,
       r.region,
       r.channel,
       r.category,
       r.units_sold::integer,
       replace(replace(r.net_sales, '$', ''), ',', '')::numeric(12, 2),
       replace(replace(r.gross_margin, '$', ''), ',', '')::numeric(12, 2)
FROM month2_raw r
WHERE NOT EXISTS (
    SELECT 1 FROM month2_exceptions e
    WHERE e.source_row = r.source_row AND e.disposition = 'REJECTED'
)
ORDER BY r.source_row;

SELECT count(*) AS row_count,
       count(DISTINCT order_id) AS distinct_keys,
       round(sum(net_revenue), 2) AS net_revenue,
       min(order_date) AS first_day,
       max(order_date) AS last_day
FROM harbormart_orders;
