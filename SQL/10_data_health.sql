-- 10_data_health.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: Do all journey-level completeness and range checks pass at 100%?

CREATE OR REPLACE VIEW rail_mart.data_health_checks AS
SELECT 'total_journeys_1500000' AS check_name, COUNT(*) AS actual_value,
       CASE WHEN COUNT(*) = 1500000 THEN 'PASS' ELSE 'FAIL' END AS status
FROM rail_mart.fact_journeys
UNION ALL
SELECT 'delayed_journeys_1078329', SUM(is_delayed),
       CASE WHEN SUM(is_delayed) = 1078329 THEN 'PASS' ELSE 'FAIL' END
FROM rail_mart.fact_journeys
UNION ALL
SELECT 'zero_null_zone_or_season', SUM(CASE WHEN zone_abbr IS NULL OR season IS NULL THEN 1 ELSE 0 END),
       CASE WHEN SUM(CASE WHEN zone_abbr IS NULL OR season IS NULL THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM rail_mart.fact_journeys;
