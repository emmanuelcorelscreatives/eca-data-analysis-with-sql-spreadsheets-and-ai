-- HarborMart Stage 2 Lesson 6: Profiling & Cleaning Audit (DuckDB 2.0.1 LTS)
-- Reads raw/harbormart_messy_export.csv as all_varchar to inspect every defect before cleaning.

WITH raw AS (
    SELECT * FROM read_csv('raw/harbormart_messy_export.csv', header=true, all_varchar=true)
),
profiled AS (
    SELECT
        order_id,
        order_date_raw,
        store_city_raw,
        category_raw,
        sku_name_raw,
        line_amount_raw,
        -- 1. Text cleanup: replace NBSP (U+00A0), collapse spaces, trim
        trim(regexp_replace(replace(store_city_raw, chr(160), ' '), '\s+', ' ', 'g')) AS store_city_clean,
        trim(regexp_replace(replace(sku_name_raw, chr(160), ' '), '\s+', ' ', 'g')) AS sku_name_clean,
        -- 2. Category standardization
        CASE upper(trim(regexp_replace(replace(category_raw, chr(160), ' '), '\s+', ' ', 'g')))
            WHEN 'ELECTRONICS'      THEN 'Electronics'
            WHEN 'ELEC'             THEN 'Electronics'
            WHEN 'HOME & KITCHEN'   THEN 'Home & Kitchen'
            WHEN 'HOME AND KITCHEN' THEN 'Home & Kitchen'
            WHEN 'OFFICE SUPPLIES'  THEN 'Office Supplies'
            WHEN 'OFFICE'           THEN 'Office Supplies'
            WHEN 'APPAREL'          THEN 'Apparel'
            ELSE 'UNMAPPED'
        END AS category_clean,
        -- 3. Multi-format date normalization to ISO DATE
        COALESCE(
            try_strptime(trim(order_date_raw), '%Y-%m-%d')::DATE,
            try_strptime(trim(order_date_raw), '%m/%d/%Y')::DATE,
            try_strptime(trim(order_date_raw), '%d-%b-%Y')::DATE
        ) AS order_date_iso,
        -- 4. Numeric string parser (handles $, commas, NBSP/spaces, trailing minus refunds)
        CASE
            WHEN right(trim(replace(line_amount_raw, chr(160), ' ')), 1) = '-' THEN
                -CAST(replace(replace(left(trim(replace(line_amount_raw, chr(160), ' ')),
                     length(trim(replace(line_amount_raw, chr(160), ' '))) - 1), '$', ''), ',', '') AS DECIMAL(10,2))
            ELSE
                CAST(replace(replace(trim(replace(line_amount_raw, chr(160), ' ')), '$', ''), ',', '') AS DECIMAL(10,2))
        END AS line_amount_clean,
        CASE
            WHEN regexp_matches(line_amount_raw, '^[0-9]+\.[0-9]{2}$') THEN 0
            ELSE 1
        END AS was_messy_numeric
    FROM raw
)
SELECT
    count(*) AS total_rows,
    count(order_date_iso) AS valid_iso_dates,
    count(DISTINCT category_raw) AS raw_distinct_categories,
    count(DISTINCT category_clean) AS clean_distinct_categories,
    sum(was_messy_numeric) AS messy_numeric_rows,
    round(sum(CASE WHEN was_messy_numeric = 0 THEN line_amount_clean ELSE 0 END), 2) AS naive_numeric_sum,
    round(sum(line_amount_clean), 2) AS true_reconciled_sum,
    round(sum(line_amount_clean) - sum(CASE WHEN was_messy_numeric = 0 THEN line_amount_clean ELSE 0 END), 2) AS missing_dollar_gap
FROM profiled;

-- Canonical category breakdown
WITH raw AS (
    SELECT * FROM read_csv('raw/harbormart_messy_export.csv', header=true, all_varchar=true)
),
cleaned AS (
    SELECT
        CASE upper(trim(regexp_replace(replace(category_raw, chr(160), ' '), '\s+', ' ', 'g')))
            WHEN 'ELECTRONICS'      THEN 'Electronics'
            WHEN 'ELEC'             THEN 'Electronics'
            WHEN 'HOME & KITCHEN'   THEN 'Home & Kitchen'
            WHEN 'HOME AND KITCHEN' THEN 'Home & Kitchen'
            WHEN 'OFFICE SUPPLIES'  THEN 'Office Supplies'
            WHEN 'OFFICE'           THEN 'Office Supplies'
            WHEN 'APPAREL'          THEN 'Apparel'
            ELSE 'UNMAPPED'
        END AS category_clean,
        CASE
            WHEN right(trim(replace(line_amount_raw, chr(160), ' ')), 1) = '-' THEN
                -CAST(replace(replace(left(trim(replace(line_amount_raw, chr(160), ' ')),
                     length(trim(replace(line_amount_raw, chr(160), ' '))) - 1), '$', ''), ',', '') AS DECIMAL(10,2))
            ELSE
                CAST(replace(replace(trim(replace(line_amount_raw, chr(160), ' ')), '$', ''), ',', '') AS DECIMAL(10,2))
        END AS line_amount_clean
    FROM raw
)
SELECT
    category_clean,
    count(*) AS orders,
    round(sum(line_amount_clean), 2) AS net_revenue
FROM cleaned
GROUP BY category_clean
ORDER BY net_revenue DESC;
