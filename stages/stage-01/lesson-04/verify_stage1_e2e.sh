#!/usr/bin/env bash
# Stage 1 Finale Lesson 4 — Repeatable End-to-End Privacy & Control-Total Verification
set -u
cd "$(dirname "$0")"
fail=0

echo "== 1. Raw folder read-only & SHA-256 integrity =="
sha256sum -c SHA256SUMS || fail=1

echo "== 2. Zero PII leaks in working/ and outputs/ =="
if grep -En "(@|\+1-555-|tok_live_)" working/customers_safe.csv outputs/stage1_summary.csv; then
  echo "FAIL: PII pattern detected in working/ or outputs/!"
  fail=1
else
  echo "OK   0 PII patterns in working/customers_safe.csv and outputs/stage1_summary.csv"
fi

echo "== 3. PostgreSQL 19 control total =="
PG_TOTAL=$(psql -X -d harbormart -t -A -c "SELECT COUNT(*) || '|' || SUM(order_total) FROM l04_orders;")
echo "PostgreSQL 19 : $PG_TOTAL"

echo "== 4. DuckDB 2.0.1 LTS Parquet control total =="
DUCK_TOTAL=$(duckdb -no-agent -csv -noheader -c "SELECT COUNT(*) || '|' || ROUND(SUM(order_total), 2) FROM 'working/orders_enriched.parquet';")
echo "DuckDB 2.0.1  : $DUCK_TOTAL"

echo "== 5. Spreadsheet summary CSV control total =="
SHEET_TOTAL=$(awk -F, 'NR>1 {rows+=$2; rev+=$4} END {printf "%d|%.2f\n", rows, rev}' outputs/stage1_summary.csv)
echo "Calc Summary  : $SHEET_TOTAL"

if [ "$PG_TOTAL" = "$DUCK_TOTAL" ] && [ "$PG_TOTAL" = "$SHEET_TOTAL" ] && [ "$fail" -eq 0 ]; then
  echo "END-TO-END CHECK PASSED: 0 PII leaks | 3/3 tools agree on $PG_TOTAL"
else
  echo "END-TO-END CHECK FAILED"
  fail=1
fi
exit "$fail"
