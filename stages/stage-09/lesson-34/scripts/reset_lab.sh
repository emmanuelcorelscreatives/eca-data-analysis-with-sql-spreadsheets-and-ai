#!/usr/bin/env bash
# Lesson 34: reset to the Lesson 33 ending point: 204 orders through 2027-04-30.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p exports workbook
rm -f exports/* workbook/*.xlsx workbook/recalculated/*.xlsx 2>/dev/null || true
dropdb --if-exists harbormart_l34 >/dev/null 2>&1 || true
createdb harbormart_l34
psql -q -d harbormart_l34 -f sql/00_load_baseline_postgres.sql >/dev/null
echo "Lab reset: PostgreSQL harbormart_l34 holds the 204 orders through April 2027 (Lesson 33 ending point)."
