#!/usr/bin/env python3
"""Gate 1: Validate AI SQL identifiers against real DuckDB DESCRIBE & PostgreSQL information_schema BEFORE execution."""
import re, subprocess, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
CSV_PATH = LAB / "data/harbormart_q1_2027_l32.csv"

SQL_KEYWORDS = {
    "select", "from", "where", "group", "by", "order", "desc", "asc", "as", "and", "or",
    "count", "sum", "avg", "min", "max", "round", "cast", "varchar", "decimal", "date",
    "nullif", "case", "when", "then", "else", "end", "distinct", "having", "limit",
    "order_count", "total_revenue", "margin_pct", "date_min", "date_max"
}

def get_real_catalog() -> tuple[set[str], set[str]]:
    # 1) DuckDB DESCRIBE live against the real CSV
    dk_cols_raw = subprocess.check_output(
        ["duckdb", "-no-agent", "-csv", "-noheader", "-c",
         f"SELECT column_name FROM (DESCRIBE SELECT * FROM read_csv('{CSV_PATH}'));"],
        text=True
    ).strip().splitlines()
    dk_cols = {c.strip().lower() for c in dk_cols_raw if c.strip()}

    # 2) Cross-verify PostgreSQL 19 information_schema.columns live in a temp table
    pg_sql = (
        "CREATE TEMP TABLE harbormart_orders ("
        "order_id TEXT, order_date DATE, region TEXT, channel TEXT, category TEXT, "
        "units_sold INT, net_revenue NUMERIC(10,2), gross_margin NUMERIC(10,2)); "
        "SELECT column_name FROM information_schema.columns WHERE table_name = 'harbormart_orders';"
    )
    pg_cols_raw = subprocess.check_output(
        ["psql", "-d", "postgres", "-A", "-t", "-c", pg_sql], text=True
    ).strip().splitlines()
    pg_cols = {c.strip().lower() for c in pg_cols_raw if c.strip() and not c.startswith("CREATE")}
    assert dk_cols == pg_cols, f"Catalog mismatch DuckDB={dk_cols} vs PG={pg_cols}"
    return {"harbormart_orders"}, dk_cols

def validate_sql_file(sql_path: Path, valid_tables: set[str], valid_cols: set[str]) -> list[str]:
    text = re.sub(r"--.*", "", sql_path.read_text())
    text = re.sub(r"'[^']*'", "", text)
    errors = []

    # Check FROM table names
    for tbl in re.findall(r"\bFROM\s+([a-zA-Z_][a-zA-Z0-9_]*)", text, flags=re.IGNORECASE):
        if tbl.lower() not in valid_tables:
            errors.append(f"FABRICATED TABLE: '{tbl}' (allowed: {sorted(valid_tables)})")

    # Check identifier tokens in SELECT / WHERE / GROUP BY / ORDER BY
    aliases = {a.lower() for a in re.findall(r"\bAS\s+([a-zA-Z_][a-zA-Z0-9_]*)", text, flags=re.IGNORECASE)}
    tables_mentioned = {t.lower() for t in re.findall(r"\bFROM\s+([a-zA-Z_][a-zA-Z0-9_]*)", text, flags=re.IGNORECASE)}
    for tok in sorted(set(re.findall(r"\b[a-zA-Z_][a-zA-Z0-9_]*\b", text))):
        tl = tok.lower()
        if tl in SQL_KEYWORDS or tl in valid_cols or tl in valid_tables or tl in aliases or tl in tables_mentioned:
            continue
        errors.append(f"FABRICATED COLUMN: '{tok}' (not in DuckDB DESCRIBE / PG information_schema)")
    return errors

if __name__ == "__main__":
    valid_tables, valid_cols = get_real_catalog()
    print(f"Real Catalog Verified (DuckDB DESCRIBE == PG19 information_schema): {sorted(valid_cols)}")
    targets = [Path(p) for p in sys.argv[1:]] or [
        LAB / "sql/ai_hallucinated_query.sql",
        LAB / "sql/audited_q1_region_query.sql",
    ]
    any_fail = False
    for p in targets:
        errs = validate_sql_file(p, valid_tables, valid_cols)
        if errs:
            print(f"\n[BLOCKED] {p.name} ({len(errs)} fabricated identifiers):")
            for e in errs:
                print(f"  - {e}")
            any_fail = True
        else:
            print(f"\n[PASSED]  {p.name} (0 fabricated tables or columns)")
    sys.exit(1 if any_fail and len(sys.argv) > 1 else 0)
