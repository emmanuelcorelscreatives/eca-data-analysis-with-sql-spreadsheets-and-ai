#!/usr/bin/env python3
"""Set the dashboard filters, then recalculate. Usage: apply_filters.py REGION CHANNEL"""
import sys
from pathlib import Path
from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recalc_libreoffice import recalc

LAB = Path(__file__).resolve().parents[1]
region, channel = sys.argv[1], sys.argv[2]
src = LAB / "workbook" / "harbormart_interactive_dashboard.xlsx"
wb = load_workbook(src)
wb["filters"]["B4"] = region
wb["filters"]["B5"] = channel
wb.save(src)
recalc(src, LAB / "workbook" / "recalculated")
print(f"Filters set to {region} / {channel} and workbook recalculated.")
