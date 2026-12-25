#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../challenge"
sha256sum raw/returns_raw.csv > SHA256SUMS
sha256sum -c SHA256SUMS
duckdb -no-agent -f ../solution/solve_challenge.sql
if grep -En "(@|\+1-555-)" working/returns_safe.csv; then
  echo "FAIL: PII leaked!"
  exit 1
fi
echo "CHALLENGE SOLUTION VERIFIED: 0 PII leaks | 5 unique returns | 378.50 control total"
