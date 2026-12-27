#!/usr/bin/env python3
"""Deterministic PII Redaction & Pseudonymization for HarborMart (Lesson 29).
Replaces customer_id, customer_name, customer_email, customer_phone, and street_address
with irreversible salted SHA-256 tokens while keeping every analytical column intact.
"""
import csv, hashlib
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
SRC = LAB / "raw/harbormart_customers_orders_l29.csv"
DST = LAB / "redacted/harbormart_orders_redacted_l29.csv"
DST.parent.mkdir(parents=True, exist_ok=True)

SALT = "harbormart-l29-local-salt-2027"

def token(val: str, prefix: str) -> str:
    h = hashlib.sha256(f"{SALT}:{val}".encode("utf-8")).hexdigest()[:10]
    return f"{prefix}_{h}"

count = 0
with open(SRC, newline="") as fin, open(DST, "w", newline="") as fout:
    reader = csv.DictReader(fin)
    keep_fields = [
        "order_id", "order_date", "customer_token",
        "region", "channel", "category", "units", "net_revenue", "gross_margin"
    ]
    writer = csv.DictWriter(fout, fieldnames=keep_fields)
    writer.writeheader()
    for row in reader:
        writer.writerow({
            "order_id": row["order_id"],
            "order_date": row["order_date"],
            "customer_token": token(row["customer_id"], "ANON"),
            "region": row["region"],
            "channel": row["channel"],
            "category": row["category"],
            "units": row["units"],
            "net_revenue": row["net_revenue"],
            "gross_margin": row["gross_margin"],
        })
        count += 1

print(f"Redacted {count} rows -> {DST} (dropped name, email, phone, street_address; hashed customer_id)")
