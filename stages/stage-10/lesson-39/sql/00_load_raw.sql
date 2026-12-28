-- Lesson 39: load the messy HarborMart Plus subscription export as text.
DROP TABLE IF EXISTS raw_invoices;
DROP TABLE IF EXISTS raw_subscriptions;
DROP TABLE IF EXISTS raw_customers;
DROP TABLE IF EXISTS raw_plans;

CREATE TABLE raw_plans (
  plan_id text,
  plan_name text,
  monthly_price text
);
CREATE TABLE raw_customers (
  customer_id text,
  customer_name text,
  region text,
  signup_date text,
  email text
);
CREATE TABLE raw_subscriptions (
  subscription_id text,
  customer_id text,
  plan_id text,
  status text,
  start_date text,
  cancel_date text
);
CREATE TABLE raw_invoices (
  invoice_id text,
  subscription_id text,
  invoice_date text,
  amount text,
  payment_status text
);

\copy raw_plans FROM 'raw/plans.csv' WITH (FORMAT csv, HEADER true, NULL '')
\copy raw_customers FROM 'raw/customers.csv' WITH (FORMAT csv, HEADER true, NULL '')
\copy raw_subscriptions FROM 'raw/subscriptions.csv' WITH (FORMAT csv, HEADER true, NULL '')
\copy raw_invoices FROM 'raw/invoices.csv' WITH (FORMAT csv, HEADER true, NULL '')
