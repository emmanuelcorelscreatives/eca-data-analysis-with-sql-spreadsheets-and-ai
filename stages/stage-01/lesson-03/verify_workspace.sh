#!/usr/bin/env bash
# Lesson 3 reproducible workspace verification (Data Analysis 2027, Emmanuel Corels Academy)
# Run from this lesson folder:  bash verify_workspace.sh
set -u
cd "$(dirname "$0")"
fail=0

echo "== 1. Folder layout =="
for d in raw working sql outputs; do
  if [ -d "$d" ]; then echo "OK   $d/"; else echo "MISS $d/"; fail=1; fi
done

echo "== 2. Pinned tool versions =="
psql --version
duckdb --version

echo "== 3. raw/ stays untouched (SHA-256) =="
sha256sum -c sql/raw_sha256.txt || fail=1

echo "== 4. PostgreSQL 19 row counts + control total =="
PSQLRC=sql/psqlrc psql -d harbormart -f sql/lesson03_smoke_test.sql || fail=1

echo "== 5. DuckDB 2.0.1 direct CSV check + exports =="
duckdb -f sql/lesson03_duckdb_check.sql || fail=1
duckdb -c "SELECT * FROM 'outputs/lesson03_control_total.parquet';" || fail=1

echo "== 6. Secrets stay out of version control =="
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  if git ls-files --error-unmatch .env >/dev/null 2>&1; then echo "FAIL .env is tracked"; fail=1; else echo "OK   .env is not tracked"; fi
fi

if [ "$fail" -eq 0 ]; then echo "WORKSPACE VERIFIED: control total 212471.00"; else echo "WORKSPACE CHECK FAILED"; fi
exit "$fail"
