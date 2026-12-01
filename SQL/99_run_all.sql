-- 99_run_all.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: How do we execute the DuckDB pipeline in order and log each run?

.read SQL/01_setup.sql
.read SQL/02_load_raw.sql
.read SQL/03_validate_load.sql
.read SQL/04_clean_staging.sql
.read SQL/05_build_mart.sql
.read SQL/06_wbr_metrics.sql
.read SQL/07_exceptions.sql
.read SQL/08_dive_deep.sql
.read SQL/09_pilot_scorecard.sql
.read SQL/10_data_health.sql

INSERT INTO rail_mart.etl_run_log
SELECT 1, '99_run_all.sql', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP, 'PASS', COUNT(*)
FROM rail_mart.fact_journeys;
