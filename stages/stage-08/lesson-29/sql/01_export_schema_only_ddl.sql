-- Lesson 29, Script 1: Extract Schema-Only Metadata (ZERO Customer Rows, ZERO PII)
-- Give an AI assistant exact column names, types, and non-PII domain values — never raw customer records.

.mode box

-- 1. Exact column names and types (schema-only DDL context)
DESCRIBE SELECT * FROM read_csv(
    'raw/harbormart_customers_orders_l29.csv',
    header = true,
    types = {'net_revenue': 'DECIMAL(10,2)', 'gross_margin': 'DECIMAL(10,2)'}
);

-- 2. Safe non-PII categorical domain values & date range (zero emails, phones, names, or addresses)
SELECT
    COUNT(*)                              AS total_rows,
    MIN(order_date)                       AS min_order_date,
    MAX(order_date)                       AS max_order_date,
    STRING_AGG(DISTINCT region, ', ' ORDER BY region)     AS valid_regions,
    STRING_AGG(DISTINCT channel, ', ' ORDER BY channel)   AS valid_channels,
    STRING_AGG(DISTINCT category, ', ' ORDER BY category) AS valid_categories
FROM read_csv('raw/harbormart_customers_orders_l29.csv', header = true);
