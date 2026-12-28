-- Lesson 39: intermediate models. Separate valid rows from exceptions.
DROP TABLE IF EXISTS int_invoice_exceptions;
DROP TABLE IF EXISTS int_subscription_exceptions;
DROP TABLE IF EXISTS int_invoices_valid;
DROP TABLE IF EXISTS int_subscriptions_valid;

CREATE TABLE int_subscription_exceptions AS
SELECT s.*, 'orphan_customer' AS exception_reason
FROM stg_subscriptions s
LEFT JOIN stg_customers c ON c.customer_id = s.customer_id
WHERE c.customer_id IS NULL;

CREATE TABLE int_subscriptions_valid AS
SELECT s.*
FROM stg_subscriptions s
JOIN stg_customers c ON c.customer_id = s.customer_id;

CREATE TABLE int_invoice_exceptions AS
SELECT i.*,
       CASE
         WHEN s.subscription_id IS NULL THEN 'orphan_subscription'
         WHEN i.amount IS NULL THEN 'missing_amount'
         ELSE 'other'
       END AS exception_reason
FROM stg_invoices i
LEFT JOIN int_subscriptions_valid s ON s.subscription_id = i.subscription_id
WHERE s.subscription_id IS NULL OR i.amount IS NULL;

CREATE TABLE int_invoices_valid AS
SELECT i.*
FROM stg_invoices i
JOIN int_subscriptions_valid s ON s.subscription_id = i.subscription_id
WHERE i.amount IS NOT NULL;
