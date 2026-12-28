# Lesson 39 scoping document: HarborMart Plus subscriptions

## Business question
After the messy HarborMart Plus export is cleaned, which plans and regions produce paid subscription revenue, and how many subscriptions are active, paused, or cancelled?

## Stakeholders
- Finance, who needs paid revenue that reconciles from the raw invoices to the mart.
- Subscription operations, who needs active, paused, and cancelled counts.
- Regional managers, who need revenue by region, including customers whose region was missing.

## Decisions
- Where to focus retention work.
- Whether missing regions and missing invoice amounts are large enough to fix at the source.

## Metrics
- Paid revenue: sum of invoice amounts whose payment status is paid, after cleaning.
- Subscription count by status.
- Paid revenue by plan and by region.
- Exception counts: orphan keys and missing amounts.

## Grain
- mart_subscription: one row per valid subscription.
- mart_monthly_revenue: one row per invoice month, region, and plan.

## Scope
- The four raw files in raw/: plans, customers, subscriptions, and invoices.
- PostgreSQL 19 staging, intermediate, and mart models.
- Validation of uniqueness, not-null, referential integrity, accepted values, and control totals.

## Non-scope
- The dashboard and executive brief. Lesson 40 builds those on the validated marts.
- Forecasting, and any change to source systems.

## Acceptance criteria
- Every validation test prints PASS.
- mart_subscription has one row per valid subscription, with no orphan customers.
- Paid revenue in mart_subscription equals paid revenue in mart_monthly_revenue.
- outputs/mart_subscription.csv and outputs/mart_monthly_revenue.csv are the files Lesson 40 consumes.
