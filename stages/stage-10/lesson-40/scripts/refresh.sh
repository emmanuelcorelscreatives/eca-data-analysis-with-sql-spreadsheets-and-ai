#!/usr/bin/env bash
# Lesson 40: reload the validated Lesson 39 marts, rebuild dashboard views,
# export the view CSVs, rebuild the spreadsheet, and run dashboard checks.
set -euo pipefail
cd "$(dirname "$0")/.."
export PAGER=cat
export PSQL_PAGER=cat

dropdb --if-exists harbormart_l40
createdb harbormart_l40
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -f sql/00_load_marts.sql >/dev/null
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -f sql/01_dashboard_views.sql >/dev/null

mkdir -p outputs dashboard
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_kpi) TO 'outputs/dashboard_kpi.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_plan ORDER BY paid_revenue DESC) TO 'outputs/dashboard_plan.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_region ORDER BY paid_revenue DESC) TO 'outputs/dashboard_region.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_status ORDER BY subscriptions DESC) TO 'outputs/dashboard_status.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -c "\copy (SELECT * FROM v_dashboard_monthly ORDER BY invoice_month) TO 'outputs/dashboard_monthly.csv' WITH (FORMAT csv, HEADER true)"
psql -d harbormart_l40 -v ON_ERROR_STOP=1 -f sql/02_dashboard_checks.sql > outputs/dashboard_checks.txt

python3 scripts/build_dashboard.py

if grep -q FAIL outputs/dashboard_checks.txt; then
  echo "Lesson 40 dashboard checks FAILED"
  cat outputs/dashboard_checks.txt
  exit 1
fi
echo "Lesson 40 refresh complete."
echo "paid revenue: $(psql -d harbormart_l40 -Atc 'SELECT paid_revenue FROM v_dashboard_kpi')"
echo "valid subscriptions: $(psql -d harbormart_l40 -Atc 'SELECT valid_subscriptions FROM v_dashboard_kpi')"
