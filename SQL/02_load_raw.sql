-- 02_load_raw.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: How do we ingest Data/ir_train.csv unchanged into raw storage?

CREATE OR REPLACE TABLE rail_raw.raw_journeys AS
SELECT *
FROM read_csv_auto('Data/ir_train.csv', header=TRUE);
