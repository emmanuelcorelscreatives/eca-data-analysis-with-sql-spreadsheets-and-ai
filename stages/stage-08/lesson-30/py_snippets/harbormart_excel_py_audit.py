"""
Lesson 30: Auditing Excel =PY() Snippets (Reviewed Code + Real Pandas Execution)

In Microsoft 365 Excel, =PY() runs Python in the cloud with xl("Orders[#All]", headers=True).
Because =PY() cannot execute natively inside Linux LibreOffice, we NEVER fake Excel UI.
Instead, we audit the exact =PY() logic line-by-line and execute the identical pandas
transformation locally against the exact same HarborMart CSVs.

--- UNSAFE AI-GENERATED =PY() SNIPPET (3 SILENT BUGS) ---
df = xl("Orders[#All]", headers=True)
# BUG 1: pd.to_numeric(..., errors="coerce") turns "$189.00" into NaN and silently drops revenue!
df["rev"] = pd.to_numeric(df["net_revenue_raw"], errors="coerce")
# BUG 2: No .str.strip() on region -> creates phantom " East " group!
# BUG 3: df[df["order_timestamp"] <= "2027-01-31"] drops Jan 31 afternoon/evening timestamps!
jan_rev = df[df["order_timestamp"] <= "2027-01-31"]["rev"].sum()
"""

from pathlib import Path
import pandas as pd


def run_audited_py_logic(data_dir: Path) -> dict:
    """Audited =PY()-equivalent pandas transformation with zero silent drops."""
    orders = pd.read_csv(data_dir / "harbormart_orders_messy_l30.csv", dtype={"net_revenue_raw": str})
    skus = pd.read_csv(data_dir / "harbormart_sku_prices_l30.csv")

    # 1) Clean region whitespace explicitly
    orders["region_clean"] = orders["region"].astype(str).str.strip()

    # 2) Strip "$" BEFORE numeric coercion, and assert ZERO NaNs produced!
    orders["net_revenue_clean"] = (
        orders["net_revenue_raw"].astype(str).str.replace("$", "", regex=False).str.strip().astype(float)
    )
    assert orders["net_revenue_clean"].isna().sum() == 0, "Unexpected NaN in net_revenue_clean!"

    # 3) Parse timestamps and use half-open interval [2027-01-01, 2027-02-01)
    orders["order_dt"] = pd.to_datetime(orders["order_timestamp"])
    jan_mask = (orders["order_dt"] >= "2027-01-01") & (orders["order_dt"] < "2027-02-01")
    jan_rev = round(float(orders.loc[jan_mask, "net_revenue_clean"].sum()), 2)

    # 4) Left-join SKU catalog to quarantine missing SKUs explicitly
    merged = orders.merge(skus[["sku_id", "unit_cost"]], on="sku_id", how="left")
    missing_sku_count = int(merged["unit_cost"].isna().sum())
    blank_qty_count = int(orders["quantity"].isna().sum())

    by_region = (
        orders.groupby("region_clean", as_index=True)["net_revenue_clean"]
        .sum()
        .round(2)
        .to_dict()
    )
    total_rev = round(float(orders["net_revenue_clean"].sum()), 2)

    return {
        "by_region": by_region,
        "total_revenue": total_rev,
        "jan_2027_revenue": jan_rev,
        "missing_sku_count": missing_sku_count,
        "blank_qty_count": blank_qty_count,
        "order_count": int(len(orders)),
    }


if __name__ == "__main__":
    res = run_audited_py_logic(Path(__file__).resolve().parent.parent / "data")
    print("=== AUDITED =PY() / PANDAS REFERENCE OUTPUT ===")
    for k, v in res.items():
        print(f"  {k}: {v}")
