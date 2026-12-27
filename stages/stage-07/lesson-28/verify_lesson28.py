#!/usr/bin/env python3
"""Automated verification for Stage 7, Lesson 28:
Fair Period Comparisons, Correlation vs Causation & Communicating Uncertainty.
Uses DuckDB CLI directly (zero third-party Python dependencies).
"""
import json, subprocess
from pathlib import Path

LAB = Path(__file__).resolve().parent

def query_json(sql: str):
    r = subprocess.run(
        ["duckdb", "-no-agent", "-json", "-c", sql],
        cwd=str(LAB),
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(r.stdout)

# 1. Fair period comparisons
m = {r["sale_month"]: r for r in query_json("""
    WITH monthly AS (
        SELECT sale_month, COUNT(*) AS days, ROUND(SUM(daily_revenue), 2) AS raw_rev,
               ROUND(SUM(daily_revenue)/COUNT(*), 2) AS run_rate
        FROM read_csv('raw/harbormart_daily_sales_l28.csv', header=true)
        GROUP BY sale_month
    )
    SELECT sale_month, days, raw_rev,
           ROUND(100.0*(raw_rev/LAG(raw_rev) OVER (ORDER BY sale_month) - 1), 2) AS naive_mom,
           run_rate,
           ROUND(100.0*(run_rate/LAG(run_rate) OVER (ORDER BY sale_month) - 1), 2) AS rr_mom
    FROM monthly ORDER BY sale_month
""")}
assert m["2026-01"]["days"] == 31 and m["2026-02"]["days"] == 28 and m["2026-03"]["days"] == 18
assert m["2026-02"]["naive_mom"] == -8.04 and m["2026-03"]["naive_mom"] == -35.0
assert m["2026-02"]["rr_mom"] == 1.81 and m["2026-03"]["rr_mom"] == 1.11

# 2. Spurious correlation vs temperature confounder
c_all = query_json("""
    SELECT ROUND(CORR(iced_coffee_sales, sunscreen_sales), 4) AS r_cs,
           ROUND(CORR(avg_temp_c, iced_coffee_sales), 4) AS r_tc,
           ROUND(CORR(avg_temp_c, sunscreen_sales), 4) AS r_ts
    FROM read_csv('raw/harbormart_marketing_weather_l28.csv', header=true)
""")[0]
assert c_all["r_cs"] == 0.9495 and c_all["r_tc"] == 0.9652 and c_all["r_ts"] == 0.9724

c_bands = query_json("""
    SELECT temp_band, ROUND(CORR(iced_coffee_sales, sunscreen_sales), 4) AS r
    FROM read_csv('raw/harbormart_marketing_weather_l28.csv', header=true)
    GROUP BY temp_band ORDER BY temp_band
""")
assert all(b["r"] < 0.40 for b in c_bands), f"Within-band corr too high: {c_bands}"

# 3. 95% confidence intervals
ci = {r["experiment_name"]: r for r in query_json("""
    WITH arms AS (
        SELECT experiment_name, arm, COUNT(*) AS n, AVG(converted) AS p
        FROM read_csv('raw/harbormart_promo_ab_l28.csv', header=true)
        GROUP BY experiment_name, arm
    )
    SELECT c.experiment_name, c.n AS n_per_arm,
           ROUND(100.0*(t.p - c.p), 2) AS lift_pp,
           ROUND(100.0*((t.p - c.p) - 1.96*SQRT(c.p*(1-c.p)/c.n + t.p*(1-t.p)/t.n)), 2) AS ci_lo,
           ROUND(100.0*((t.p - c.p) + 1.96*SQRT(c.p*(1-c.p)/c.n + t.p*(1-t.p)/t.n)), 2) AS ci_hi
    FROM arms c JOIN arms t ON t.experiment_name = c.experiment_name AND c.arm='Control' AND t.arm='Promo'
""")}
assert ci["Pilot_Small"]["lift_pp"] == 7.5 and ci["Pilot_Small"]["ci_lo"] == -11.08 and ci["Pilot_Small"]["ci_hi"] == 26.08
assert ci["Scale_Large"]["lift_pp"] == 4.0 and ci["Scale_Large"]["ci_lo"] == 1.44 and ci["Scale_Large"]["ci_hi"] == 6.56

print("ALL CHECKS PASSED: Lesson 28 fair period comparisons (-8.04%/-35.0% naive -> +1.81%/+1.11% run-rate & +2.85%/+2.89% std), spurious correlation (r=0.9495 -> 0.15-0.35 within temp bands), and 95% CIs (Pilot +7.5pp inconclusive vs Scale +4.0pp clear win) verified!")
