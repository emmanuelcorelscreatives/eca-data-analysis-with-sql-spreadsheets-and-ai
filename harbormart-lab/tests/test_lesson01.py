"""Lesson 1 ground-truth checks for HarborMart Retail."""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

import duckdb
import pytest
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "clean"

NOV = "2026-11"
DEC = "2026-12"


def read_csv(name: str) -> list[dict]:
    with (CLEAN / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def line_facts():
    orders = {r["order_id"]: r for r in read_csv("orders.csv")}
    products = {r["product_id"]: r for r in read_csv("products.csv")}
    refunds = defaultdict(float)
    for r in read_csv("returns.csv"):
        refunds[r["order_item_id"]] += float(r["refund_amount"])
    facts = []
    for item in read_csv("order_items.csv"):
        order = orders[item["order_id"]]
        product = products[item["product_id"]]
        facts.append({
            "month": order["order_ts"][:7],
            "category": product["category"],
            "status": order["status"],
            "gross": float(item["quantity"]) * float(item["unit_price"]),
            "discount": float(item["discount_amount"]),
            "refund": refunds[item["order_item_id"]],
        })
    return facts


def totals_by_month():
    out = defaultdict(lambda: {"gross": 0.0, "discount": 0.0, "refund": 0.0})
    for f in line_facts():
        if f["status"] != "completed":
            continue
        bucket = out[f["month"]]
        bucket["gross"] += f["gross"]
        bucket["discount"] += f["discount"]
        bucket["refund"] += f["refund"]
    for bucket in out.values():
        bucket["net"] = bucket["gross"] - bucket["discount"] - bucket["refund"]
    return out


def totals_by_category():
    out = defaultdict(lambda: {"gross": 0.0, "discount": 0.0, "refund": 0.0})
    for f in line_facts():
        key = (f["month"], f["category"])
        out[key]["gross"] += f["gross"]
        out[key]["discount"] += f["discount"]
        out[key]["refund"] += f["refund"]
    for bucket in out.values():
        bucket["net"] = bucket["gross"] - bucket["discount"] - bucket["refund"]
    return out


def test_row_counts():
    assert len(read_csv("customers.csv")) == 240
    assert len(read_csv("products.csv")) == 20
    assert len(read_csv("orders.csv")) == 496
    assert len(read_csv("order_items.csv")) == 496
    assert len(read_csv("returns.csv")) == 56
    assert len(read_csv("marketing_spend.csv")) == 183


def test_month_extract_order_counts():
    def count(path: Path) -> int:
        with path.open(newline="", encoding="utf-8") as f:
            return sum(1 for _ in csv.DictReader(f))
    assert count(ROOT / "data" / "month1" / "orders.csv") == 248
    assert count(ROOT / "data" / "month2" / "orders.csv") == 248


def test_monthly_control_totals():
    t = totals_by_month()
    assert t[NOV]["gross"] == 480000
    assert t[NOV]["discount"] == 24000
    assert t[NOV]["refund"] == 18000
    assert t[NOV]["net"] == 438000
    assert t[DEC]["gross"] == 492000
    assert t[DEC]["discount"] == 41000
    assert t[DEC]["refund"] == 46000
    assert t[DEC]["net"] == 405000


def test_headline_moves_in_opposite_directions():
    t = totals_by_month()
    gross_change = (t[DEC]["gross"] - t[NOV]["gross"]) / t[NOV]["gross"]
    net_change = (t[DEC]["net"] - t[NOV]["net"]) / t[NOV]["net"]
    assert gross_change == pytest.approx(0.025)
    assert net_change == pytest.approx(-33000 / 438000)
    assert gross_change > 0
    assert net_change < 0


def test_apparel_explains_the_net_decline():
    c = totals_by_category()
    apparel_net_change = c[(DEC, "Apparel")]["net"] - c[(NOV, "Apparel")]["net"]
    assert c[(NOV, "Apparel")]["net"] == 99000
    assert c[(DEC, "Apparel")]["net"] == 64000
    assert apparel_net_change == -35000
    assert c[(DEC, "Apparel")]["refund"] == 28000
    assert c[(NOV, "Apparel")]["refund"] == 4000
    assert c[(DEC, "Apparel")]["discount"] == 20000
    assert c[(NOV, "Apparel")]["discount"] == 7000
    other = 0.0
    for cat in ("Electronics", "Home", "Grocery", "Beauty"):
        other += c[(DEC, cat)]["net"] - c[(NOV, cat)]["net"]
    assert other == 2000
    assert apparel_net_change + other == -33000


def test_duckdb_matches_control_totals():
    con = duckdb.connect()
    rows = con.execute(
        '''
        WITH lines AS (
            SELECT
                strftime(o.order_ts, '%Y-%m') AS month,
                oi.quantity * oi.unit_price AS gross,
                oi.discount_amount AS discount,
                COALESCE(r.refund_amount, 0) AS refund
            FROM read_csv_auto(?) o
            JOIN read_csv_auto(?) oi USING (order_id)
            LEFT JOIN (
                SELECT order_item_id, SUM(refund_amount) AS refund_amount
                FROM read_csv_auto(?)
                GROUP BY order_item_id
            ) r USING (order_item_id)
        )
        SELECT month,
               SUM(gross),
               SUM(discount),
               SUM(refund),
               SUM(gross) - SUM(discount) - SUM(refund)
        FROM lines
        GROUP BY month
        ORDER BY month
        ''',
        [
            str(CLEAN / "orders.csv"),
            str(CLEAN / "order_items.csv"),
            str(CLEAN / "returns.csv"),
        ],
    ).fetchall()
    assert rows[0][0] == NOV
    assert float(rows[0][1]) == 480000
    assert float(rows[0][4]) == 438000
    assert rows[1][0] == DEC
    assert float(rows[1][1]) == 492000
    assert float(rows[1][4]) == 405000


def test_parquet_matches_csv_order_count():
    con = duckdb.connect()
    csv_n = con.execute("SELECT count(*) FROM read_csv_auto(?)", [str(CLEAN / "orders.csv")]).fetchone()[0]
    pq_n = con.execute("SELECT count(*) FROM read_parquet(?)", [str(CLEAN / "orders.parquet")]).fetchone()[0]
    assert csv_n == pq_n == 496


def test_workbook_control_totals():
    wb = load_workbook(ROOT / "workbooks" / "harbormart_l01_snapshot.xlsx", data_only=True)
    ms = wb["Monthly_Snapshot"]
    assert ms["B5"].value == 480000
    assert ms["E5"].value == 438000
    assert ms["B6"].value == 492000
    assert ms["E6"].value == 405000
    assert ms["F6"].value == pytest.approx(0.025)
    assert ms["G6"].value == pytest.approx(-33000 / 438000)
    cb = wb["Category_Bridge"]
    assert cb["A5"].value == "Apparel"
    assert cb["J5"].value == -35000
    assert cb["J10"].value == -33000


def test_messy_exports_exist_and_differ():
    messy = ROOT / "data" / "messy"
    for name in ("customers.csv", "products.csv", "orders.csv", "order_items.csv", "returns.csv", "marketing_spend.csv"):
        assert (messy / name).exists()
    clean_customers = (CLEAN / "customers.csv").read_text(encoding="utf-8")
    messy_customers = (messy / "customers.csv").read_text(encoding="utf-8")
    assert clean_customers != messy_customers
