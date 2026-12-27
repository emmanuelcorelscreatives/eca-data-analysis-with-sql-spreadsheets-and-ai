-- Solution: Lesson 16 mini-challenge, quarterly reporting buckets
SET search_path TO lesson16, public;
WITH parsed AS (
  SELECT net_amount,
         CASE
           WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
           WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
           ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
         END AS order_date
  FROM lesson16.raw_order_feed
)
SELECT EXTRACT(YEAR FROM order_date)::INT AS report_year,
       EXTRACT(QUARTER FROM order_date)::INT AS report_quarter,
       DATE_TRUNC('quarter', order_date)::DATE AS quarter_start,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM parsed
GROUP BY 1, 2, 3
ORDER BY 3;
