-- Lesson 11 Mini-Challenge Solution (DuckDB 2.0.1 LTS)
WITH t AS (
  SELECT * FROM read_csv_auto('challenge/support_tickets_l11.csv', header=true)
), q4 AS (
  SELECT queue,
         SUM(tickets) AS q4_tickets,
         ROUND(SUM(tickets * csat_pct) / SUM(tickets), 2) AS weighted_csat
  FROM t WHERE period_status = 'FULL_MONTH'
  GROUP BY queue
), pair AS (
  SELECT
    MAX(CASE WHEN queue = 'Shipping' THEN weighted_csat END) AS ship_csat,
    MAX(CASE WHEN queue = 'Technical' THEN weighted_csat END) AS tech_csat
  FROM q4
)
SELECT
  ship_csat,
  tech_csat,
  ROUND(ship_csat - tech_csat, 2) AS real_pp_gap,
  ROUND((ship_csat - tech_csat) / tech_csat * 100.0, 2) AS real_rel_gap_pct,
  ROUND(((ship_csat - 90.0) - (tech_csat - 90.0)) / (tech_csat - 90.0) * 100.0, 2) AS trunc90_visual_gap_pct,
  ROUND((((ship_csat - 90.0) - (tech_csat - 90.0)) / (tech_csat - 90.0)) / ((ship_csat - tech_csat) / tech_csat), 1) AS lie_factor
FROM pair;

WITH t AS (
  SELECT * FROM read_csv_auto('challenge/support_tickets_l11.csv', header=true)
)
SELECT ticket_month, period_status, SUM(tickets) AS total_tickets
FROM t GROUP BY ticket_month, period_status ORDER BY ticket_month;
