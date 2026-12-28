#!/usr/bin/env bash
# Lesson 38: one-command refresh. Rebuilds the database from pinned seeds,
# writes metric results, the metric definition sheet, the quality checklist,
# and a deterministic handover package.
set -euo pipefail
cd "$(dirname "$0")/.."
export PAGER=cat
export PSQL_PAGER=cat

python3 scripts/check_environment.py

dropdb --if-exists harbormart_l38
createdb harbormart_l38
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -f sql/00_schema_postgres.sql >/dev/null
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -c "\\copy customers FROM 'seeds/customers.csv' WITH (FORMAT csv, HEADER true)" >/dev/null
gunzip -c seeds/orders.csv.gz | psql -d harbormart_l38 -v ON_ERROR_STOP=1 -c "\\copy orders FROM STDIN WITH (FORMAT csv, HEADER true)" >/dev/null
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -c "ANALYZE customers; ANALYZE orders;" >/dev/null

mkdir -p outputs
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -f sql/01_metric_results_postgres.sql > outputs/metric_results.csv
python3 scripts/build_metric_sheet.py
psql -d harbormart_l38 -v ON_ERROR_STOP=1 -f sql/02_quality_checklist_postgres.sql > outputs/quality_checklist.csv
python3 scripts/validate_metric_sheet.py
python3 scripts/build_handover.py

echo "Lesson 38 refresh complete."
echo "orders: $(psql -d harbormart_l38 -Atc 'SELECT count(*) FROM orders')"
echo "customers: $(psql -d harbormart_l38 -Atc 'SELECT count(*) FROM customers')"
