-- Lesson 39: staging models. Clean types, trim text, and keep one row per key.
DROP TABLE IF EXISTS stg_invoices;
DROP TABLE IF EXISTS stg_subscriptions;
DROP TABLE IF EXISTS stg_customers;
DROP TABLE IF EXISTS stg_plans;

CREATE TABLE stg_plans AS
WITH cleaned AS (
  SELECT
    btrim(plan_id) AS plan_id,
    btrim(plan_name) AS plan_name,
    btrim(monthly_price)::numeric(10,2) AS monthly_price
  FROM raw_plans
)
SELECT * FROM cleaned;

CREATE TABLE stg_customers AS
WITH cleaned AS (
  SELECT
    customer_id::integer AS customer_id,
    btrim(customer_name) AS customer_name,
    CASE
      WHEN region IS NULL OR btrim(region) = '' THEN 'Unknown'
      ELSE initcap(btrim(region))
    END AS region,
    signup_date::date AS signup_date,
    NULLIF(btrim(email), '') AS email
  FROM raw_customers
),
deduped AS (
  SELECT DISTINCT ON (customer_id) *
  FROM cleaned
  ORDER BY customer_id
)
SELECT * FROM deduped;

CREATE TABLE stg_subscriptions AS
WITH cleaned AS (
  SELECT
    subscription_id::integer AS subscription_id,
    customer_id::integer AS customer_id,
    btrim(plan_id) AS plan_id,
    CASE lower(btrim(status))
      WHEN 'canceled' THEN 'cancelled'
      ELSE lower(btrim(status))
    END AS status,
    start_date::date AS start_date,
    NULLIF(btrim(cancel_date), '')::date AS cancel_date
  FROM raw_subscriptions
),
deduped AS (
  SELECT DISTINCT ON (subscription_id) *
  FROM cleaned
  ORDER BY subscription_id
)
SELECT * FROM deduped;

CREATE TABLE stg_invoices AS
WITH cleaned AS (
  SELECT
    invoice_id::integer AS invoice_id,
    subscription_id::integer AS subscription_id,
    invoice_date::date AS invoice_date,
    NULLIF(replace(btrim(amount), '$', ''), '')::numeric(10,2) AS amount,
    lower(btrim(payment_status)) AS payment_status
  FROM raw_invoices
),
deduped AS (
  SELECT DISTINCT ON (invoice_id) *
  FROM cleaned
  ORDER BY invoice_id
)
SELECT * FROM deduped;
