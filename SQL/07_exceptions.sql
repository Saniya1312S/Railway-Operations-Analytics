-- 07_exceptions.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: Which zones exceed an 80% delay-rate threshold with high volume (>=50,000 journeys)?

SELECT zone_abbr,
       zone,
       COUNT(*) AS journeys,
       ROUND(100.0 * AVG(is_delayed), 2) AS delay_rate_pct,
       ROUND(100.0 * (1 - AVG(is_delayed)), 2) AS promise_reliability_pct,
       'Zone Manager & Ops Control' AS owner,
       'HIGH DELAY (>80%): Trigger Monsoon readiness & congestion audit' AS action_required
FROM rail_mart.fact_journeys
GROUP BY zone_abbr, zone
HAVING COUNT(*) >= 50000 AND 100.0 * AVG(is_delayed) > 80.0
ORDER BY delay_rate_pct DESC;
