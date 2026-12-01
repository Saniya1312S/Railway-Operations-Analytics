-- 01_setup.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: How do we separate raw, staging, and mart layers for the railway delay pipeline?

CREATE SCHEMA IF NOT EXISTS rail_raw;
CREATE SCHEMA IF NOT EXISTS rail_staging;
CREATE SCHEMA IF NOT EXISTS rail_mart;

CREATE TABLE IF NOT EXISTS rail_mart.etl_run_log (
    run_id        INTEGER,
    script_name   VARCHAR,
    started_at    TIMESTAMP,
    finished_at   TIMESTAMP,
    status        VARCHAR,
    rows_affected BIGINT
);
