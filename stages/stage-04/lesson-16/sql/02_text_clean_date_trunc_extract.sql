-- Lesson 16: text cleaning, timestamps, DATE_TRUNC and EXTRACT
SET search_path TO lesson16, public;

\echo === FAILURE-FIRST: dirty region labels split one region ===
SELECT COALESCE(NULLIF(region_raw, ''), '(blank)') AS region_raw,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM lesson16.raw_order_feed
GROUP BY 1
ORDER BY 1;

\echo === CLEAN TEXT: TRIM + INITCAP region, channel aliases, category ===
SELECT
    COALESCE(NULLIF(INITCAP(TRIM(region_raw)), ''), 'Unassigned') AS region_clean,
    CASE LOWER(TRIM(channel_raw))
        WHEN 'online' THEN 'Online'
        WHEN 'store' THEN 'Store'
        WHEN 'b2b_direct' THEN 'B2B_Direct'
        WHEN 'direct' THEN 'B2B_Direct'
        ELSE INITCAP(TRIM(channel_raw))
    END AS channel_clean,
    INITCAP(TRIM(category_raw)) AS category_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue
FROM lesson16.raw_order_feed
GROUP BY 1, 2, 3
ORDER BY revenue DESC
LIMIT 12;

\echo === REGION ROLLUP AFTER CLEANING ===
SELECT
    COALESCE(NULLIF(INITCAP(TRIM(region_raw)), ''), 'Unassigned') AS region_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue
FROM lesson16.raw_order_feed
GROUP BY 1
ORDER BY revenue DESC;

\echo === CHANNEL ROLLUP AFTER CLEANING ===
SELECT
    CASE LOWER(TRIM(channel_raw))
        WHEN 'online' THEN 'Online'
        WHEN 'store' THEN 'Store'
        WHEN 'b2b_direct' THEN 'B2B_Direct'
        WHEN 'direct' THEN 'B2B_Direct'
        ELSE INITCAP(TRIM(channel_raw))
    END AS channel_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue
FROM lesson16.raw_order_feed
GROUP BY 1
ORDER BY revenue DESC;

\echo === FAILURE-FIRST: mixed date text sorted as text ===
SELECT order_id, order_date_raw
FROM lesson16.raw_order_feed
ORDER BY order_date_raw
LIMIT 8;

\echo === PARSE MIXED DATE TEXT ===
SELECT order_id, order_date_raw,
       CASE
         WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
         WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
         ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
       END AS order_date,
       order_ts_raw::TIMESTAMP AS order_ts
FROM lesson16.raw_order_feed
ORDER BY order_id
LIMIT 8;

\echo === DATE_TRUNC MONTH BUCKETS ===
WITH parsed AS (
  SELECT net_amount,
         CASE
           WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
           WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
           ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
         END AS order_date
  FROM lesson16.raw_order_feed
)
SELECT DATE_TRUNC('month', order_date)::DATE AS month_start,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM parsed
GROUP BY 1
ORDER BY 1;

\echo === EXTRACT QUARTER AND DOW ===
WITH parsed AS (
  SELECT net_amount,
         order_ts_raw::TIMESTAMP AS order_ts,
         CASE
           WHEN order_date_raw ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' THEN order_date_raw::DATE
           WHEN order_date_raw ~ '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$' THEN TO_DATE(order_date_raw, 'MM/DD/YYYY')
           ELSE TO_DATE(order_date_raw, 'DD-Mon-YYYY')
         END AS order_date
  FROM lesson16.raw_order_feed
)
SELECT EXTRACT(YEAR FROM order_date)::INT AS order_year,
       EXTRACT(QUARTER FROM order_date)::INT AS order_quarter,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM parsed
GROUP BY 1, 2
ORDER BY 1, 2;

WITH parsed AS (
  SELECT net_amount, order_ts_raw::TIMESTAMP AS order_ts
  FROM lesson16.raw_order_feed
)
SELECT CASE WHEN EXTRACT(ISODOW FROM order_ts) IN (6, 7) THEN 'Weekend' ELSE 'Weekday' END AS day_type,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue,
       MIN(EXTRACT(HOUR FROM order_ts))::INT AS earliest_hour,
       MAX(EXTRACT(HOUR FROM order_ts))::INT AS latest_hour
FROM parsed
GROUP BY 1
ORDER BY 1;
