-- 04_clean_staging.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: How do we standardize delay categories, time-of-day buckets, and distance bands without dropping rows?

CREATE OR REPLACE TABLE rail_staging.stg_journeys AS
SELECT *,
       CASE WHEN delay_minutes <= 14 THEN 'On Time'
            WHEN delay_minutes <= 60 THEN 'Minor Delay'
            WHEN delay_minutes <= 120 THEN 'Moderate Delay'
            ELSE 'Severe Delay' END AS delay_category,
       CASE WHEN departure_hour BETWEEN 0 AND 5 THEN 'Late Night'
            WHEN departure_hour BETWEEN 6 AND 11 THEN 'Morning'
            WHEN departure_hour BETWEEN 12 AND 16 THEN 'Afternoon'
            WHEN departure_hour BETWEEN 17 AND 20 THEN 'Evening'
            ELSE 'Night' END AS time_of_day,
       CASE WHEN distance_km < 300 THEN 'Short (<300km)'
            WHEN distance_km < 700 THEN 'Medium (300-700km)'
            WHEN distance_km < 1200 THEN 'Long (700-1200km)'
            ELSE 'Very Long (>1200km)' END AS distance_band
FROM rail_raw.raw_journeys;
