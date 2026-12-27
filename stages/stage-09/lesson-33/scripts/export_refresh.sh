#!/usr/bin/env bash
# Lesson 33: apply the April 2027 refresh batch and write fresh clean exports from PostgreSQL 19 and DuckDB 2.0 LTS.
set -euo pipefail
cd "$(dirname "$0")/.."
psql -q -d harbormart_l33 -f sql/04_apply_refresh_batch_postgres.sql
psql -q -d harbormart_l33 -f sql/02_clean_export_postgres.sql
duckdb -no-agent -f sql/05_clean_export_duckdb_refreshed.sql >/dev/null
echo "Refresh exports written: exports/harbormart_orders_clean_pg.csv, exports/harbormart_orders_clean_duckdb.csv, exports/harbormart_orders_clean.parquet"
