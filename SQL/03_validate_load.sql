-- 03_validate_load.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: Do loaded journey counts (1.5M), unique IDs, nulls, and delay bounds match expected values?

SELECT 'row_count_1500000' AS check_name, 1500000 AS expected_val, COUNT(*) AS actual_val,
       CASE WHEN COUNT(*) = 1500000 THEN 'PASS' ELSE 'FAIL' END AS status
FROM rail_raw.raw_journeys
UNION ALL
SELECT 'unique_journey_id_1500000', 1500000, COUNT(DISTINCT journey_id),
       CASE WHEN COUNT(DISTINCT journey_id) = 1500000 THEN 'PASS' ELSE 'FAIL' END
FROM rail_raw.raw_journeys
UNION ALL
SELECT 'zero_null_is_delayed', 0, SUM(CASE WHEN is_delayed IS NULL THEN 1 ELSE 0 END),
       CASE WHEN SUM(CASE WHEN is_delayed IS NULL THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM rail_raw.raw_journeys
UNION ALL
SELECT 'delay_minutes_range_0_to_579', 0, SUM(CASE WHEN delay_minutes < 0 OR delay_minutes > 579 THEN 1 ELSE 0 END),
       CASE WHEN SUM(CASE WHEN delay_minutes < 0 OR delay_minutes > 579 THEN 1 ELSE 0 END) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM rail_raw.raw_journeys;
