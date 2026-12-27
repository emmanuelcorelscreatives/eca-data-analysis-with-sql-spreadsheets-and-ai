-- Lesson 34: land the raw month-2 file exactly as it arrived, every column as TEXT.
-- Why TEXT: the file has a renamed column (net_sales) and currency text ("$1,234.56").
-- Loading it straight into typed columns would fail or, worse, coerce values silently.
-- Staging as text keeps every raw character so the exception rules can explain each problem.
DROP TABLE IF EXISTS month2_raw;
CREATE TABLE month2_raw (
    source_row   INTEGER GENERATED ALWAYS AS IDENTITY,
    order_id     TEXT,
    order_date   TEXT,
    region       TEXT,
    channel      TEXT,
    category     TEXT,
    units_sold   TEXT,
    net_sales    TEXT,
    gross_margin TEXT
);

\copy month2_raw (order_id, order_date, region, channel, category, units_sold, net_sales, gross_margin) FROM 'data/harbormart_may_2027_month2_refresh.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

SELECT count(*) AS raw_rows FROM month2_raw;
