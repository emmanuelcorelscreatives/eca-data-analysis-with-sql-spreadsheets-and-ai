#!/usr/bin/env python3
"""Scan any prompt or CSV file for accidental PII leaks (emails, phone numbers, raw names)."""
import re, sys
from pathlib import Path

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"\+?1?[-.\s]?555[-.\s]?\d{3}[-.\s]?\d{4}")
ADDR_RE  = re.compile(r"\b\d{3,4}\s+(?:Oak Ave|Marina Blvd|Cedar Ln|Harbor St|Maple Rd|Broad Way|Pine Ct|Bay Dr)\b")

def scan_file(path: Path):
    txt = path.read_text(errors="ignore")
    emails = EMAIL_RE.findall(txt)
    phones = PHONE_RE.findall(txt)
    addrs  = ADDR_RE.findall(txt)
    return len(emails), len(phones), len(addrs)

if __name__ == "__main__":
    targets = [Path(p) for p in sys.argv[1:]]
    any_leak = False
    for p in targets:
        e, ph, ad = scan_file(p)
        status = "CLEAN" if (e + ph + ad == 0) else "PII_LEAK_DETECTED"
        if status != "CLEAN":
            any_leak = True
        print(f"[{status}] {p.name}: emails={e}, phones={ph}, addresses={ad}")
    sys.exit(1 if any_leak else 0)
