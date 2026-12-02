-- 06_wbr_metrics.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: How do weekly delay rate and promise reliability move WoW, trailing 4-week avg, and YoY?

WITH weekly AS (
    SELECT DATE_TRUNC('week', departure_date) AS dep_week,
           COUNT(*) AS journeys,
           ROUND(100.0 * AVG(is_delayed), 2) AS delay_rate_pct,
           ROUND(100.0 * (1 - AVG(is_delayed)), 2) AS promise_reliability_pct,
           ROUND(AVG(delay_minutes), 2) AS avg_delay_minutes
    FROM rail_mart.fact_journeys
    GROUP BY DATE_TRUNC('week', departure_date)
)
SELECT dep_week,
       journeys,
       delay_rate_pct,
       promise_reliability_pct,
       ROUND(delay_rate_pct - LAG(delay_rate_pct, 1) OVER (ORDER BY dep_week), 2) AS wow_change_pts,
       ROUND(AVG(delay_rate_pct) OVER (ORDER BY dep_week ROWS BETWEEN 3 PRECEDING AND CURRENT ROW), 2) AS trailing_4w_avg_pct,
       ROUND(delay_rate_pct - LAG(delay_rate_pct, 52) OVER (ORDER BY dep_week), 2) AS yoy_same_week_pts,
       avg_delay_minutes
FROM weekly
ORDER BY dep_week;
