-- Lesson 28, Script 2: Correlation vs Causation & Confounders in DuckDB 2.0 LTS
-- Overall correlation r > +0.90 between iced coffee and sunscreen collapses to ~0 once we control for temperature.

.mode box

-- 1. OVERALL (UNCONTROLLED) CORRELATIONS: looks like iced coffee and sunscreen move together!
SELECT
    COUNT(*)                                                  AS obs_days,
    ROUND(CORR(iced_coffee_sales, sunscreen_sales), 4)        AS r_coffee_vs_sunscreen,
    ROUND(CORR(avg_temp_c, iced_coffee_sales), 4)             AS r_temp_vs_coffee,
    ROUND(CORR(avg_temp_c, sunscreen_sales), 4)               AS r_temp_vs_sunscreen
FROM read_csv('raw/harbormart_marketing_weather_l28.csv', header = true);

-- 2. STRATIFIED BY CONFOUNDER (temp_band): inside each band, the spurious correlation disappears!
SELECT
    temp_band,
    COUNT(*)                                                  AS obs_days,
    ROUND(AVG(avg_temp_c), 1)                                 AS mean_temp_c,
    ROUND(AVG(iced_coffee_sales), 2)                          AS mean_coffee,
    ROUND(AVG(sunscreen_sales), 2)                            AS mean_sunscreen,
    ROUND(CORR(iced_coffee_sales, sunscreen_sales), 4)        AS within_band_corr
FROM read_csv('raw/harbormart_marketing_weather_l28.csv', header = true)
GROUP BY temp_band
ORDER BY temp_band;
