-- DuckDB 2.0.1 LTS parity for Lesson 16
CREATE OR REPLACE TABLE raw_order_feed AS
SELECT * FROM read_csv_auto('raw/harbormart_raw_feed_l16.csv', header=true);

SELECT
    COALESCE(NULLIF(UPPER(LEFT(TRIM(region_raw), 1)) || LOWER(SUBSTR(TRIM(region_raw), 2)), ''), 'Unassigned') AS region_clean,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS revenue
FROM raw_order_feed
GROUP BY 1
ORDER BY revenue DESC;

WITH parsed AS (
  SELECT net_amount,
         CASE
           WHEN regexp_matches(order_date_raw, '^[0-9]{4}-[0-9]{2}-[0-9]{2}$') THEN CAST(order_date_raw AS DATE)
           WHEN regexp_matches(order_date_raw, '^[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}$') THEN CAST(strptime(order_date_raw, '%m/%d/%Y') AS DATE)
           ELSE CAST(strptime(order_date_raw, '%d-%b-%Y') AS DATE)
         END AS order_date
  FROM raw_order_feed
)
SELECT CAST(DATE_TRUNC('month', order_date) AS DATE) AS month_start,
       COUNT(*) AS orders,
       ROUND(SUM(net_amount), 2) AS revenue
FROM parsed
GROUP BY 1
ORDER BY 1;
