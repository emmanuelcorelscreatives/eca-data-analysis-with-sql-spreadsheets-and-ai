#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
dropdb --if-exists harbormart_l35 >/dev/null
createdb harbormart_l35
psql -q -d harbormart_l35 -f sql/00_load_controlled_orders_postgres.sql
psql -q -d harbormart_l35 -f sql/05_export_dashboard_tables_postgres.sql
python3 scripts/build_executive_dashboard.py
python3 scripts/recalc_libreoffice.py workbook/harbormart_executive_dashboard.xlsx workbook/recalculated
echo "Lesson 35 lab reset: controlled orders loaded, dashboard tables exported, workbook recalculated."
