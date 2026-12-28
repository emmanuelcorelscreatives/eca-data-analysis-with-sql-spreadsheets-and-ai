-- Lesson 38: deterministic HarborMart seed load for a reproducible handover.
-- Seeds are generated with fixed formulas, exported once, and reloaded from seeds/.
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
  customer_id integer PRIMARY KEY,
  segment text NOT NULL,
  home_region text NOT NULL
);

CREATE TABLE orders (
  order_id integer PRIMARY KEY,
  customer_id integer NOT NULL REFERENCES customers(customer_id),
  order_date date NOT NULL,
  region text NOT NULL,
  channel text NOT NULL,
  status text NOT NULL,
  net_revenue numeric(10,2) NOT NULL
);
