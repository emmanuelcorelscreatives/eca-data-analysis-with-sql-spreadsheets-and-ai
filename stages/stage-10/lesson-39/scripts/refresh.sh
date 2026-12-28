#!/usr/bin/env bash
# Lesson 39: rebuild raw tables, staging, intermediate models, marts, and validation outputs.
set -euo pipefail
cd "$(dirname "$0")/.."
export PAGER=cat
export PSQL_PAGER=cat

dropdb --if-exists harbormart_l39
createdb harbormart_l39
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/00_load_raw.sql >/dev/null
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/02_staging.sql >/dev/null
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/03_intermediate.sql >/dev/null
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/04_marts.sql >/dev/null

mkdir -p outputs
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/01_profile_raw.sql > outputs/profile_raw.txt
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -f sql/05_validation.sql > outputs/validation_results.txt
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -c "\copy mart_subscription TO 'outputs/mart_subscription.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -c "\copy mart_monthly_revenue TO 'outputs/mart_monthly_revenue.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -c "\copy int_invoice_exceptions TO 'outputs/invoice_exceptions.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l39 -v ON_ERROR_STOP=1 -c "\copy int_subscription_exceptions TO 'outputs/subscription_exceptions.csv' WITH (FORMAT csv, HEADER true)"

if grep -q FAIL outputs/validation_results.txt; then
  echo "Lesson 39 validation FAILED"
  cat outputs/validation_results.txt
  exit 1
fi
echo "Lesson 39 refresh complete."
echo "mart_subscription rows: $(psql -d harbormart_l39 -Atc 'SELECT count(*) FROM mart_subscription')"
echo "mart_monthly_revenue rows: $(psql -d harbormart_l39 -Atc 'SELECT count(*) FROM mart_monthly_revenue')"
echo "paid revenue: $(psql -d harbormart_l39 -Atc 'SELECT round(sum(paid_revenue), 2) FROM mart_subscription')"
