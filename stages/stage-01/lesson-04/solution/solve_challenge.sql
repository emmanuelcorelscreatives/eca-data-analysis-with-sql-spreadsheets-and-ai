-- Stage 1 Finale Mini-Challenge Solution (DuckDB 2.0.1 LTS)
SELECT
    COUNT(*) AS raw_rows,
    COUNT(DISTINCT return_id) AS unique_returns,
    ROUND(SUM(refund_amount::DECIMAL(10,2)), 2) AS raw_refund_total
FROM read_csv('raw/returns_raw.csv', header=true, all_varchar=true);

COPY (
    SELECT DISTINCT
        return_id,
        order_id,
        left(sha256(customer_id || ':hm2027_salt'), 16) AS customer_token,
        split_part(email, '@', 2) AS email_domain,
        return_date::DATE AS return_date,
        reason,
        refund_amount::DECIMAL(10,2) AS refund_amount
    FROM read_csv('raw/returns_raw.csv', header=true, all_varchar=true)
    ORDER BY return_id
) TO 'working/returns_safe.csv' (HEADER, DELIMITER ',');

SELECT
    COUNT(*) AS clean_rows,
    ROUND(SUM(refund_amount), 2) AS clean_refund_total
FROM read_csv('working/returns_safe.csv', header=true);
