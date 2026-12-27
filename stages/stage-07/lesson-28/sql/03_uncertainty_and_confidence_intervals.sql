-- Lesson 28, Script 3: Communicating Uncertainty — Sample Size & 95% Confidence Intervals
-- Why a +7.50 pp lift on n=40/arm is noise, while a +4.00 pp lift on n=2,000/arm is a clear win.

.mode box

WITH arms AS (
    SELECT
        experiment_name,
        arm,
        COUNT(*)                         AS n,
        SUM(converted)                   AS conv,
        AVG(converted)                   AS p
    FROM read_csv('raw/harbormart_promo_ab_l28.csv', header = true)
    GROUP BY experiment_name, arm
),
paired AS (
    SELECT
        c.experiment_name,
        c.n                                                               AS n_per_arm,
        ROUND(100.0 * c.p, 2)                                             AS control_pct,
        ROUND(100.0 * t.p, 2)                                             AS promo_pct,
        ROUND(100.0 * (t.p - c.p), 2)                                     AS lift_pp,
        ROUND(100.0 * 1.96 * SQRT(c.p*(1-c.p)/c.n + t.p*(1-t.p)/t.n), 2)  AS margin_of_error_pp,
        ROUND(100.0 * ((t.p - c.p) - 1.96 * SQRT(c.p*(1-c.p)/c.n + t.p*(1-t.p)/t.n)), 2) AS ci95_low_pp,
        ROUND(100.0 * ((t.p - c.p) + 1.96 * SQRT(c.p*(1-c.p)/c.n + t.p*(1-t.p)/t.n)), 2) AS ci95_high_pp
    FROM arms c
    JOIN arms t ON t.experiment_name = c.experiment_name AND c.arm = 'Control' AND t.arm = 'Promo'
)
SELECT
    experiment_name,
    n_per_arm,
    control_pct,
    promo_pct,
    lift_pp,
    margin_of_error_pp,
    ci95_low_pp,
    ci95_high_pp,
    CASE
        WHEN ci95_low_pp > 0 THEN 'STATISTICALLY_CLEAR_WIN'
        ELSE 'INCONCLUSIVE_CROSSES_ZERO'
    END AS decision_status
FROM paired
ORDER BY n_per_arm;
