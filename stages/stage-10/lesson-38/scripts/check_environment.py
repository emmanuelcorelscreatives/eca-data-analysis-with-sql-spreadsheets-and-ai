#!/usr/bin/env python3
"""Check the pinned Lesson 38 environment before a refresh."""
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
pins = {}
for line in (ROOT / "environment.lock").read_text().splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    key, value = line.split("=", 1)
    pins[key.strip()] = value.strip()

py = platform.python_version()
pg = subprocess.check_output(["psql", "--version"], text=True).strip()
# psql (PostgreSQL) 19.0 (Debian ...)
pg_ver = pg.split()[2]

print("Pinned environment")
print(f"  python expected {pins['python']} | actual {py}")
print(f"  postgresql expected {pins['postgresql']} | actual {pg_ver}")
ok = py == pins["python"] and pg_ver == pins["postgresql"]
print("  environment:", "PASS" if ok else "FAIL")
if not ok:
    sys.exit(1)
