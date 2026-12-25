#!/usr/bin/env python3
"""Deterministic HarborMart Retail generator for the Data Analysis 2027 rebuild.

Metric definitions used by Lesson 1:
  gross_sales  = quantity * unit_price on completed order lines
  discounts    = discount_amount on those lines
  returns      = refund_amount on returns tied to those lines
  net_revenue  = gross_sales - discounts - returns

December gross sales rise, while December net revenue falls, because Apparel
returns and Apparel promo discounts spike.
"""
from __future__ import annotations

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

import pyarrow.csv as pacsv
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SEED = 2027

CATEGORIES = ["Electronics", "Home", "Apparel", "Grocery", "Beauty"]

TARGETS = {
    "2026-11": {
        "gross": {"Electronics": 140000, "Home": 90000, "Apparel": 110000, "Grocery": 80000, "Beauty": 60000},
        "discount": {"Electronics": 6000, "Home": 4000, "Apparel": 7000, "Grocery": 4000, "Beauty": 3000},
        "returns": {"Electronics": 5000, "Home": 3000, "Apparel": 4000, "Grocery": 3500, "Beauty": 2500},
    },
    "2026-12": {
        "gross": {"Electronics": 145000, "Home": 92000, "Apparel": 112000, "Grocery": 83000, "Beauty": 60000},
        "discount": {"Electronics": 6500, "Home": 4500, "Apparel": 20000, "Grocery": 5500, "Beauty": 4500},
        "returns": {"Electronics": 5500, "Home": 3500, "Apparel": 28000, "Grocery": 5000, "Beauty": 4000},
    },
}

PRODUCTS = {
    "Electronics": [("P-E01", "HarborBuds Wireless", 42, 79), ("P-E02", "Desk Lamp LED", 18, 34), ("P-E03", "USB-C Hub 7-in-1", 22, 49), ("P-E04", "Portable Charger 20K", 16, 39)],
    "Home": [("P-H01", "Linen Throw Blanket", 14, 32), ("P-H02", "Ceramic Mug Set", 8, 22), ("P-H03", "Storage Bin 3-Pack", 11, 27), ("P-H04", "Scented Candle", 6, 18)],
    "Apparel": [("P-A01", "Merino Crew Sweater", 24, 68), ("P-A02", "Everyday Chino", 19, 54), ("P-A03", "Rain Shell Jacket", 31, 89), ("P-A04", "Cotton Tee 2-Pack", 9, 28)],
    "Grocery": [("P-G01", "Single-Origin Coffee 1kg", 7, 19), ("P-G02", "Olive Oil 750ml", 6, 16), ("P-G03", "Granola Family Pack", 4, 12), ("P-G04", "Sparkling Water 12-Pack", 5, 14)],
    "Beauty": [("P-B01", "Vitamin C Serum", 8, 26), ("P-B02", "Gentle Cleanser", 5, 17), ("P-B03", "Hand Cream Trio", 4, 15), ("P-B04", "Mineral Sunscreen", 6, 21)],
}

CITIES = ["Lagos", "Abuja", "Port Harcourt", "Ibadan", "Accra", "Nairobi"]
SEGMENTS = ["Consumer", "Small Business", "Loyalty"]
CHANNELS = ["Web", "Store", "App"]
FIRST = ["Ada", "Tunde", "Chioma", "Kemi", "Ife", "Sade", "Emeka", "Ngozi", "Yemi", "Bola", "Amaka", "Femi"]
LAST = ["Okafor", "Balogun", "Adeyemi", "Nwosu", "Eze", "Lawal", "Okeke", "Adebayo"]


def split_amount(total: int, parts: int, rng: random.Random, minimum: int = 1) -> list[int]:
    if total < parts * minimum:
        raise ValueError("cannot split amount")
    cuts = sorted(rng.randint(0, total - parts * minimum) for _ in range(parts - 1))
    raw = []
    prev = 0
    for c in cuts + [total - parts * minimum]:
        raw.append(c - prev + minimum)
        prev = c
    rng.shuffle(raw)
    assert sum(raw) == total
    return raw


def month_bounds(month: str) -> tuple[datetime, datetime]:
    start = datetime.strptime(month + "-01", "%Y-%m-%d")
    end = datetime(start.year + 1, 1, 1) if start.month == 12 else datetime(start.year, start.month + 1, 1)
    return start, end


def write_csv(path: Path, header: list[str], rows: list[list]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def to_parquet(csv_path: Path) -> None:
    table = pacsv.read_csv(csv_path)
    pq.write_table(table, csv_path.with_suffix(".parquet"))


def main() -> None:
    rng = random.Random(SEED)
    customers = []
    for i in range(1, 241):
        name = FIRST[(i - 1) % len(FIRST)] + " " + LAST[(i * 3) % len(LAST)]
        signup = datetime(2025, 1, 1) + timedelta(days=(i * 7) % 600)
        customers.append([
            "C%04d" % i,
            name,
            CITIES[i % len(CITIES)],
            SEGMENTS[i % len(SEGMENTS)],
            signup.strftime("%Y-%m-%d"),
        ])

    products = []
    for cat, items in PRODUCTS.items():
        for pid, name, cost, price in items:
            products.append([pid, name, cat, "%.2f" % cost, "%.2f" % price])

    orders = []
    order_items = []
    returns = []
    marketing = []
    order_n = 1
    item_n = 1
    return_n = 1
    spend_n = 1

    for month, spec in TARGETS.items():
        start, end = month_bounds(month)
        span_days = (end - start).days
        for cat in CATEGORIES:
            gross_target = spec["gross"][cat]
            disc_target = spec["discount"][cat]
            ret_target = spec["returns"][cat]
            n_lines = 56 if cat == "Apparel" else 48
            line_gross = split_amount(gross_target, n_lines, rng, minimum=20)

            discounts = [0] * n_lines
            remaining_disc = disc_target
            for i, g in enumerate(line_gross):
                if i == n_lines - 1:
                    discounts[i] = remaining_disc
                else:
                    share = min(g - 1, max(0, round(disc_target * g / gross_target)))
                    share = min(share, remaining_disc)
                    discounts[i] = share
                    remaining_disc -= share
            if discounts[-1] < 0 or discounts[-1] >= line_gross[-1]:
                overflow = discounts[-1]
                discounts[-1] = 0
                for i in range(n_lines - 1):
                    if overflow > 0:
                        room = line_gross[i] - 1 - discounts[i]
                        take = min(room, overflow)
                        discounts[i] += take
                        overflow -= take
                    elif overflow < 0:
                        give = min(discounts[i], -overflow)
                        discounts[i] -= give
                        overflow += give
                    if overflow == 0:
                        break
                if overflow != 0:
                    raise RuntimeError("discount rebalance failed for %s %s: %s" % (month, cat, overflow))
            assert sum(discounts) == disc_target
            assert all(0 <= d < g for d, g in zip(discounts, line_gross))

            refunds = [0] * n_lines
            remaining_ret = ret_target
            order_idx = list(range(n_lines))
            rng.shuffle(order_idx)
            for i in order_idx:
                if remaining_ret <= 0:
                    break
                capacity = line_gross[i] - discounts[i]
                if capacity <= 1:
                    continue
                if remaining_ret <= capacity:
                    take = remaining_ret
                else:
                    take = rng.randint(max(1, capacity // 3), capacity)
                refunds[i] = take
                remaining_ret -= take
            if remaining_ret != 0:
                for i in range(n_lines):
                    room = (line_gross[i] - discounts[i]) - refunds[i]
                    take = min(max(room, 0), remaining_ret)
                    refunds[i] += take
                    remaining_ret -= take
                    if remaining_ret == 0:
                        break
            if remaining_ret != 0:
                raise RuntimeError("return allocation failed for %s %s: left %s" % (month, cat, remaining_ret))
            assert sum(refunds) == ret_target

            catalog = PRODUCTS[cat]
            for i, g in enumerate(line_gross):
                pid = catalog[i % len(catalog)][0]
                qty = 1
                for q in (4, 3, 2, 1):
                    if g % q == 0 and g // q >= 8:
                        qty = q
                        break
                unit_price = g // qty
                assert qty * unit_price == g
                day = rng.randint(0, span_days - 1)
                ts = start + timedelta(days=day, hours=rng.randint(8, 20), minutes=rng.choice([0, 5, 10, 15, 20, 30, 45]))
                cust = customers[rng.randrange(len(customers))][0]
                oid = "O%05d" % order_n
                order_n += 1
                orders.append([oid, cust, ts.strftime("%Y-%m-%d %H:%M:%S"), CHANNELS[rng.randrange(len(CHANNELS))], "completed"])
                iid = "I%05d" % item_n
                item_n += 1
                order_items.append([iid, oid, pid, qty, "%.2f" % unit_price, "%.2f" % discounts[i]])
                if refunds[i] > 0:
                    rts = ts + timedelta(days=rng.randint(1, 6), hours=2)
                    if month == "2026-12" and cat == "Apparel":
                        reason = rng.choice(["Size issue", "Size issue", "Not as described", "Changed mind"])
                    elif cat == "Apparel":
                        reason = rng.choice(["Size issue", "Changed mind", "Damaged", "Not as described"])
                    else:
                        reason = rng.choice(["Changed mind", "Damaged", "Late delivery"])
                    returns.append([
                        "R%05d" % return_n,
                        iid,
                        rts.strftime("%Y-%m-%d %H:%M:%S"),
                        qty,
                        "%.2f" % refunds[i],
                        reason,
                    ])
                    return_n += 1

        for day in range(span_days):
            d = start + timedelta(days=day)
            for ch, base in (("Search", 420), ("Social", 310), ("Email", 140)):
                bump = 180 if month == "2026-12" and ch == "Social" else 0
                amount = base + bump + rng.randint(0, 40)
                marketing.append([
                    "M%04d" % spend_n,
                    d.strftime("%Y-%m-%d"),
                    ch,
                    "December Promo" if month == "2026-12" else "Always On",
                    "%.2f" % amount,
                ])
                spend_n += 1

    orders.sort(key=lambda r: r[2])
    clean = DATA / "clean"
    headers = {
        "customers": ["customer_id", "customer_name", "city", "segment", "signup_date"],
        "products": ["product_id", "product_name", "category", "unit_cost", "list_price"],
        "orders": ["order_id", "customer_id", "order_ts", "channel", "status"],
        "order_items": ["order_item_id", "order_id", "product_id", "quantity", "unit_price", "discount_amount"],
        "returns": ["return_id", "order_item_id", "return_ts", "quantity", "refund_amount", "reason"],
        "marketing_spend": ["spend_id", "spend_date", "channel", "campaign", "amount"],
    }
    tables = {
        "customers": customers,
        "products": products,
        "orders": orders,
        "order_items": order_items,
        "returns": returns,
        "marketing_spend": marketing,
    }
    for name, rows in tables.items():
        write_csv(clean / (name + ".csv"), headers[name], rows)
        to_parquet(clean / (name + ".csv"))

    for label, month in (("month1", "2026-11"), ("month2", "2026-12")):
        dest = DATA / label
        m_orders = [r for r in orders if r[2][:7] == month]
        m_ids = {r[0] for r in m_orders}
        m_items = [r for r in order_items if r[1] in m_ids]
        m_item_ids = {r[0] for r in m_items}
        m_returns = [r for r in returns if r[1] in m_item_ids]
        m_spend = [r for r in marketing if r[1][:7] == month]
        month_tables = {
            "customers": customers,
            "products": products,
            "orders": m_orders,
            "order_items": m_items,
            "returns": m_returns,
            "marketing_spend": m_spend,
        }
        for name, rows in month_tables.items():
            write_csv(dest / (name + ".csv"), headers[name], rows)
            to_parquet(dest / (name + ".csv"))

    messy = DATA / "messy"
    messy_customers = []
    for i, row in enumerate(customers):
        cid, name, city, segment, signup = row
        if i % 17 == 0:
            name = "  " + name.lower() + " "
        if i % 23 == 0:
            city = city.upper()
        if i % 29 == 0:
            segment = ""
        messy_customers.append([cid, name, city, segment, signup])
    messy_customers.append(list(messy_customers[3]))
    write_csv(messy / "customers.csv", headers["customers"], messy_customers)

    messy_products = []
    for i, row in enumerate(products):
        pid, name, cat, cost, price = row
        if i % 5 == 0:
            cat = cat.lower()
        if i % 7 == 0:
            price = "$" + price
        messy_products.append([pid, name, cat, cost, price])
    write_csv(messy / "products.csv", headers["products"], messy_products)

    messy_orders = []
    for i, row in enumerate(orders):
        oid, cust, ts, channel, status = row
        if i % 19 == 0:
            cust = ""
        if i % 31 == 0:
            ts = ts.replace("-", "/")
        if i % 41 == 0:
            status = "Completed "
        messy_orders.append([oid, cust, ts, channel, status])
    messy_orders.append(list(messy_orders[10]))
    write_csv(messy / "orders.csv", headers["orders"], messy_orders)

    messy_items = []
    for i, row in enumerate(order_items):
        iid, oid, pid, qty, price, disc = row
        if i % 13 == 0:
            price = price + " "
        if i % 27 == 0:
            disc = ""
        messy_items.append([iid, oid, pid, qty, price, disc])
    write_csv(messy / "order_items.csv", headers["order_items"], messy_items)

    messy_returns = []
    for i, row in enumerate(returns):
        rid, iid, ts, qty, refund, reason = row
        if i % 11 == 0:
            reason = reason.upper()
        if i % 15 == 0:
            refund = "$" + refund
        messy_returns.append([rid, iid, ts, qty, refund, reason])
    write_csv(messy / "returns.csv", headers["returns"], messy_returns)

    messy_mkt = []
    for i, row in enumerate(marketing):
        sid, dt, ch, camp, amount = row
        if i % 9 == 0:
            ch = " " + ch + " "
        messy_mkt.append([sid, dt, ch, camp, amount])
    write_csv(messy / "marketing_spend.csv", headers["marketing_spend"], messy_mkt)

    print("Wrote HarborMart data under", DATA)
    print("orders=%d items=%d returns=%d customers=%d" % (len(orders), len(order_items), len(returns), len(customers)))


if __name__ == "__main__":
    main()
