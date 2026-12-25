-- Load the clean HarborMart Retail CSVs.
-- Run from the harbormart-lab directory:
--   psql -d harbormart -f sql/01_schema.sql
--   psql -d harbormart -f sql/02_load_data.sql

\copy customers FROM 'data/clean/customers.csv' WITH (FORMAT csv, HEADER true)
\copy products FROM 'data/clean/products.csv' WITH (FORMAT csv, HEADER true)
\copy orders FROM 'data/clean/orders.csv' WITH (FORMAT csv, HEADER true)
\copy order_items FROM 'data/clean/order_items.csv' WITH (FORMAT csv, HEADER true)
\copy returns FROM 'data/clean/returns.csv' WITH (FORMAT csv, HEADER true)
\copy marketing_spend FROM 'data/clean/marketing_spend.csv' WITH (FORMAT csv, HEADER true)
