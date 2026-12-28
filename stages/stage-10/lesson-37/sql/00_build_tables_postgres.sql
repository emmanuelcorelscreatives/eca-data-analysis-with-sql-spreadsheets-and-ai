-- Lesson 37: build a realistic HarborMart orders table on PostgreSQL 19.
-- 800,000 orders and 20,000 customers, generated deterministically so every reset matches.
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
  customer_id integer PRIMARY KEY,
  segment text NOT NULL,
  home_region text NOT NULL
);
INSERT INTO customers
SELECT g,
       (ARRAY['Consumer','Corporate','Small Business'])[1 + (g % 3)],
       (ARRAY['East','North','South','West'])[1 + (g % 4)]
FROM generate_series(1, 20000) AS g;

CREATE TABLE orders (
  order_id integer PRIMARY KEY,
  customer_id integer NOT NULL REFERENCES customers(customer_id),
  order_date date NOT NULL,
  region text NOT NULL,
  channel text NOT NULL,
  status text NOT NULL,
  net_revenue numeric(10,2) NOT NULL
);
INSERT INTO orders
SELECT g,
       1 + (g % 20000),
       DATE '2027-01-01' + ((g * 7) % 181),
       (ARRAY['East','North','South','West'])[1 + (g % 4)],
       (ARRAY['Store','Web','Mobile'])[1 + (g % 3)],
       CASE WHEN g % 200 = 0 THEN 'returned'
            WHEN g % 50 = 0 THEN 'cancelled'
            ELSE 'completed' END,
       round((20 + (g % 900) + (g % 7) * 0.13)::numeric, 2)
FROM generate_series(1, 800000) AS g;

ANALYZE customers;
ANALYZE orders;

SELECT 'orders' AS table_name, count(*) AS rows FROM orders
UNION ALL
SELECT 'customers', count(*) FROM customers;
SELECT status, count(*) AS rows FROM orders GROUP BY status ORDER BY rows DESC;
