-- Lesson 40: load the validated Lesson 39 marts. Do not reload the raw export.
DROP VIEW IF EXISTS v_dashboard_monthly CASCADE;
DROP VIEW IF EXISTS v_dashboard_status CASCADE;
DROP VIEW IF EXISTS v_dashboard_region CASCADE;
DROP VIEW IF EXISTS v_dashboard_plan CASCADE;
DROP VIEW IF EXISTS v_dashboard_kpi CASCADE;
DROP TABLE IF EXISTS mart_monthly_revenue;
DROP TABLE IF EXISTS mart_subscription;
DROP TABLE IF EXISTS l39_subscription_exceptions;
DROP TABLE IF EXISTS l39_invoice_exceptions;

CREATE TABLE mart_subscription (
  subscription_id integer,
  customer_id integer,
  region text,
  plan_id text,
  plan_name text,
  monthly_price numeric(12,2),
  status text,
  start_date date,
  cancel_date date,
  invoice_count integer,
  paid_invoice_count integer,
  paid_revenue numeric(12,2)
);

CREATE TABLE mart_monthly_revenue (
  invoice_month date,
  region text,
  plan_id text,
  plan_name text,
  paid_invoices integer,
  paid_revenue numeric(12,2),
  failed_invoices integer
);

CREATE TABLE l39_subscription_exceptions (
  subscription_id integer,
  customer_id integer,
  plan_id text,
  status text,
  start_date date,
  cancel_date date,
  exception_reason text
);

CREATE TABLE l39_invoice_exceptions (
  invoice_id integer,
  subscription_id integer,
  invoice_date date,
  amount numeric(12,2),
  payment_status text,
  exception_reason text
);

\copy mart_subscription FROM 'inputs/mart_subscription.csv' WITH (FORMAT csv, HEADER true)
\copy mart_monthly_revenue FROM 'inputs/mart_monthly_revenue.csv' WITH (FORMAT csv, HEADER true)
\copy l39_subscription_exceptions FROM 'inputs/subscription_exceptions.csv' WITH (FORMAT csv, HEADER true)
\copy l39_invoice_exceptions FROM 'inputs/invoice_exceptions.csv' WITH (FORMAT csv, HEADER true)
