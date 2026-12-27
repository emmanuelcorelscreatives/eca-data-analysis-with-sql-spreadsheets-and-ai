-- Lesson 34: build the exception table for the month-2 file.
-- Every row that breaks a rule is COPIED here with the rule name and a plain-English reason.
-- Nothing is deleted from month2_raw, and nothing disappears without a reason.
DROP TABLE IF EXISTS month2_exceptions;
CREATE TABLE month2_exceptions (
    exception_id  INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source_row    INTEGER,
    order_id      TEXT,
    rule          TEXT NOT NULL,
    explanation   TEXT NOT NULL,
    disposition   TEXT NOT NULL,
    raw_value     TEXT
);

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT NULL, NULL, 'RENAMED_COLUMN',
       'Header says net_sales; the export contract requires net_revenue. Map net_sales -> net_revenue before loading.',
       'FILE_FIXED', 'net_sales'
WHERE EXISTS (
    SELECT 1 FROM information_schema.columns
    WHERE table_name = 'month2_raw' AND column_name = 'net_sales'
);

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT min(source_row), NULL, 'CURRENCY_FORMAT',
       'net_sales and gross_margin contain a currency symbol and thousands separators, for example $1,328.42. Strip $ and commas, then cast to NUMERIC(12,2).',
       'FILE_FIXED', min(net_sales)
FROM month2_raw
WHERE net_sales LIKE '%$%' OR net_sales LIKE '%,%' OR gross_margin LIKE '%$%' OR gross_margin LIKE '%,%'
HAVING count(*) > 0;

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT source_row, order_id, 'NULL_REQUIRED',
       CASE
         WHEN coalesce(net_sales, '') = '' THEN 'net_sales is blank, so the order has no revenue and cannot be totalled.'
         WHEN coalesce(region, '') = '' THEN 'region is blank, so the order cannot be placed in a regional total.'
         ELSE 'A required field is blank.'
       END,
       'REJECTED',
       CASE WHEN coalesce(net_sales, '') = '' THEN '(blank net_sales)' ELSE '(blank region)' END
FROM month2_raw
WHERE coalesce(order_id, '') = '' OR coalesce(order_date, '') = '' OR coalesce(region, '') = ''
   OR coalesce(channel, '') = '' OR coalesce(category, '') = '' OR coalesce(units_sold, '') = ''
   OR coalesce(net_sales, '') = '' OR coalesce(gross_margin, '') = '';

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT r.source_row, r.order_id, 'DUPLICATE_IN_FILE',
       'order_id ' || r.order_id || ' already appeared earlier in the month-2 file (source row ' || f.first_row || '). The repeat is rejected so revenue is not counted twice.',
       'REJECTED', r.order_id
FROM month2_raw r
JOIN (
    SELECT order_id, min(source_row) AS first_row
    FROM month2_raw
    GROUP BY order_id
    HAVING count(*) > 1
) f ON f.order_id = r.order_id AND r.source_row > f.first_row;

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT r.source_row, r.order_id, 'DUPLICATE_ALREADY_LOADED',
       'order_id ' || r.order_id || ' is already in harbormart_orders from the April refresh. Loading it again would double-count it.',
       'REJECTED', r.order_id
FROM month2_raw r
JOIN harbormart_orders o ON o.order_id = r.order_id;

INSERT INTO month2_exceptions (source_row, order_id, rule, explanation, disposition, raw_value)
SELECT r.source_row, r.order_id, 'LATE_ARRIVAL',
       'order_date ' || r.order_date || ' is before the May 2027 month-2 window, but the row arrived in the May file. It is a real order, so it is accepted and flagged.',
       'ACCEPTED_LATE', r.order_date
FROM month2_raw r
WHERE r.order_date < '2027-05-01'
  AND NOT EXISTS (SELECT 1 FROM harbormart_orders o WHERE o.order_id = r.order_id)
  AND coalesce(r.region, '') <> '' AND coalesce(r.net_sales, '') <> '';

SELECT rule, disposition, count(*) AS rows
FROM month2_exceptions
GROUP BY rule, disposition
ORDER BY rule;
