#!/usr/bin/env python3
"""Challenge solution: West / Web slice must match SQL and stay a filtered view."""
import subprocess
from pathlib import Path
from openpyxl import load_workbook

LAB = Path(__file__).resolve().parents[1]


def main():
    subprocess.run(["python3", "scripts/apply_filters.py", "West", "Web"], cwd=LAB, check=True)
    dash = load_workbook(LAB / "workbook" / "recalculated" / "harbormart_interactive_dashboard.xlsx", data_only=True)["dashboard"]
    orders = dash["B7"].value
    revenue = round(float(dash["D7"].value), 2)
    tie = dash["B10"].value
    control = dash["B5"].value
    print(f"West / Web filtered orders: {orders}")
    print(f"West / Web filtered net revenue: {revenue:.2f}")
    print(f"Control tie: {tie}")
    print(f"Control rows: {control}")
    ok = orders == 26 and revenue == 13493.57 and tie == "FILTERED VIEW" and control == 225
    subprocess.run(["python3", "scripts/apply_filters.py", "All", "All"], cwd=LAB, check=True)
    if not ok:
        raise SystemExit("CHALLENGE FAILED")
    print("CHALLENGE PASSED")


if __name__ == "__main__":
    main()
