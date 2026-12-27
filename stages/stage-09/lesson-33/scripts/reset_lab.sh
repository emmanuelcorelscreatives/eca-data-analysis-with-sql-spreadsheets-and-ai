#!/usr/bin/env bash
# Lesson 33: reset the lab to the Q1 2027 starting point (before the April refresh).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p exports workbook
rm -f workbook/*.xlsx workbook/recalculated/*.xlsx
dropdb --if-exists harbormart_l33 >/dev/null 2>&1 || true
createdb harbormart_l33
psql -q -d harbormart_l33 -f sql/00_load_postgres.sql >/dev/null
psql -q -d harbormart_l33 -f sql/01_naive_formatted_export_postgres.sql >/dev/null
psql -q -d harbormart_l33 -f sql/02_clean_export_postgres.sql >/dev/null
duckdb -no-agent -f sql/03_clean_export_duckdb.sql >/dev/null
echo "Lab reset: PostgreSQL harbormart_l33 holds the 180 Q1 2027 orders; clean Q1 exports rebuilt."
