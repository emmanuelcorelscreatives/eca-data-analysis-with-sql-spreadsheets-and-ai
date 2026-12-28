-- Lesson 36: evidence links for the stakeholder brief.
-- Each claim names the value, the source row count, and the SQL file.
SELECT 'CONTROL' AS claim_id,
       'The checked export holds 225 orders and 90,340.27 net revenue.' AS claim,
       count(*) AS source_rows,
       'sql/01_control_totals_postgres.sql' AS source_query
FROM harbormart_orders
UNION ALL
SELECT 'EXCEPTIONS',
       'The exception table returns zero rows.',
       (SELECT count(*) FROM harbormart_orders),
       'sql/02_exception_table_postgres.sql'
UNION ALL
SELECT 'EAST',
       'East, all channels: 71 orders and 32,971.55 net revenue.',
       count(*) FILTER (WHERE region = 'East'),
       'sql/04_filter_slices_postgres.sql'
FROM harbormart_orders
UNION ALL
SELECT 'EAST_STORE',
       'East and Store: 26 orders and 12,836.00 net revenue.',
       count(*) FILTER (WHERE region = 'East' AND channel = 'Store'),
       'sql/04_filter_slices_postgres.sql'
FROM harbormart_orders
ORDER BY 1;
