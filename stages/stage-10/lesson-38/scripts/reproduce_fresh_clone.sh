#!/usr/bin/env bash
# Lesson 38: copy the lab to a fresh folder, refresh it, and compare output hashes.
set -euo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)"
CLONE="${1:-/tmp/l38_fresh_clone}"
rm -rf "$CLONE"
mkdir -p "$CLONE"
# Copy source files only. Do not copy previous outputs, so the clone must rebuild them.
tar -C "$SRC" --exclude=./outputs --exclude=./__pycache__ -cf - . | tar -C "$CLONE" -xf -
echo "Fresh clone: $CLONE"
(cd "$CLONE" && bash scripts/refresh.sh >/tmp/l38_clone_refresh.log)
echo "Comparing SHA-256 of reproduced outputs"
fail=0
for f in metric_results.csv metric_definition_sheet.csv quality_checklist.csv handover_package.zip; do
  a=$(sha256sum "$SRC/outputs/$f" | awk '{print $1}')
  b=$(sha256sum "$CLONE/outputs/$f" | awk '{print $1}')
  if [ "$a" = "$b" ]; then
    echo "PASS $f $a"
  else
    echo "FAIL $f original=$a clone=$b"
    fail=1
  fi
done
if [ "$fail" -ne 0 ]; then
  echo "REPRODUCTION FAILED"
  exit 1
fi
echo "REPRODUCTION PASSED: fresh clone hashes match"
