#!/usr/bin/env bash
# Lesson 37: rebuild the lab from a clean PostgreSQL 19 database.
set -euo pipefail
cd "$(dirname "$0")/.."
dropdb --if-exists harbormart_l37
createdb harbormart_l37
psql -d harbormart_l37 -v ON_ERROR_STOP=1 -f sql/00_build_tables_postgres.sql
echo "Lesson 37 lab reset: harbormart_l37 with 800,000 orders and 20,000 customers."
