-- Stage 1 Finale Lesson 4: DuckDB 2.0.1 LTS PII Masking & Parquet/CSV Exports
COPY (
    SELECT
        left(sha256(customer_id || ':hm2027_salt'), 16) AS customer_token,
        split_part(email, '@', 2) AS email_domain,
        left(zip_code, 3) || 'XX' AS zip_prefix,
        segment
    FROM read_csv('raw/customers_raw.csv', header=true, all_varchar=true)
    ORDER BY customer_token
) TO 'working/customers_safe.csv' (HEADER, DELIMITER ',');

COPY (
    SELECT
        o.order_id,
        left(sha256(o.customer_id || ':hm2027_salt'), 16) AS customer_token,
        o.order_date::DATE AS order_date,
        o.channel,
        split_part(c.email, '@', 2) AS email_domain,
        c.segment,
        o.order_shipping_fee::DECIMAL(10,2) AS order_shipping_fee,
        o.order_total::DECIMAL(10,2) AS order_total
    FROM read_csv('raw/orders.csv', header=true, all_varchar=true) o
    JOIN read_csv('raw/customers_raw.csv', header=true, all_varchar=true) c
      ON o.customer_id = c.customer_id
    ORDER BY o.order_id
) TO 'working/orders_enriched.parquet' (FORMAT PARQUET);

COPY (
    SELECT
        channel,
        COUNT(*) AS order_rows,
        COUNT(DISTINCT customer_token) AS unique_customers,
        ROUND(SUM(order_total), 2) AS net_revenue
    FROM 'working/orders_enriched.parquet'
    GROUP BY channel
    ORDER BY net_revenue DESC
) TO 'outputs/stage1_summary.csv' (HEADER, DELIMITER ',');

SELECT
    COUNT(*) AS order_rows,
    COUNT(DISTINCT customer_token) AS unique_customers,
    ROUND(SUM(order_total), 2) AS net_revenue
FROM 'working/orders_enriched.parquet';
