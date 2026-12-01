-- 05_build_mart.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: How do we join journey facts to zone and season dimensions for lane scorecards?

CREATE OR REPLACE VIEW rail_mart.dim_zone AS
SELECT DISTINCT zone_abbr, zone,
       CASE WHEN zone_abbr IN ('ER','NR','NCR','ECR','NER') THEN 'P1: Top-5 Priority'
            WHEN zone_abbr IN ('CR','WCR','WR','NWR') THEN 'P2: Watch'
            ELSE 'P3: Baseline' END AS priority_tier
FROM rail_staging.stg_journeys;

CREATE OR REPLACE VIEW rail_mart.dim_season AS
SELECT DISTINCT season,
       CASE WHEN season = 'Monsoon' THEN 1
            WHEN season = 'Winter/Fog' THEN 2
            ELSE 3 END AS risk_tier
FROM rail_staging.stg_journeys;

CREATE OR REPLACE VIEW rail_mart.fact_journeys AS
SELECT s.*, z.priority_tier, se.risk_tier
FROM rail_staging.stg_journeys s
JOIN rail_mart.dim_zone z ON s.zone_abbr = z.zone_abbr
JOIN rail_mart.dim_season se ON s.season = se.season;
