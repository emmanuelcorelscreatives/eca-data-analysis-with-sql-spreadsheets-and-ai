#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
dropdb --if-exists harbormart_l36 >/dev/null
createdb harbormart_l36
psql -q -d harbormart_l36 -f sql/00_load_controlled_orders_postgres.sql
psql -q -d harbormart_l36 -f sql/03_export_clean_orders_postgres.sql
python3 scripts/build_interactive_dashboard.py
python3 scripts/recalc_libreoffice.py workbook/harbormart_interactive_dashboard.xlsx workbook/recalculated
echo "Lesson 36 lab reset: controlled orders loaded, clean export written, interactive workbook recalculated."
