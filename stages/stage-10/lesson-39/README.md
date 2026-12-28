# Lesson 39: Capstone Part 1: Scope the Business Question, Profile Raw Data & Build Validated SQL Models

**Stage 10: Query Performance, Reproducibility & End-to-End Capstone (2027)**

This lab scopes a HarborMart Plus subscription question, profiles a messy multi-table export, and builds validated PostgreSQL 19 models. Lesson 40 uses the validated marts for the dashboard.

## Project layout
- docs/scoping.md: business question, stakeholders, decisions, metrics, grain, scope, non-scope, and acceptance criteria
- raw/: plans, customers, subscriptions, and invoices, stored as text so the mess stays visible
- sql/00_load_raw.sql: load the raw export
- sql/01_profile_raw.sql: row counts, duplicates, nulls, orphan keys, value variants, and date coverage
- sql/02_staging.sql: trim, cast, normalize, and deduplicate
- sql/03_intermediate.sql: separate valid rows from orphan keys and missing amounts
- sql/04_marts.sql: mart_subscription and mart_monthly_revenue
- sql/05_validation.sql: PASS or FAIL tests
- outputs/: profile, validation, exception tables, and the marts for Part 2

## Run steps
bash scripts/refresh.sh
psql -d harbormart_l39 -f sql/01_profile_raw.sql
python3 verify_lesson39.py

## What the models do
Staging keeps one row per key and standardizes region, status, payment status, and amounts. Intermediate models move orphan subscriptions, orphan invoices, and missing amounts into exception tables. The marts keep only valid subscriptions and valid invoices.

## Challenge
challenge/ asks you to add payment-status and exception-count tests. The solution is in solution/.
