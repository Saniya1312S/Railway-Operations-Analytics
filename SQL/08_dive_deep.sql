-- 08_dive_deep.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: Why did raw 100%-rate ranking tie 20 trains, and how does Wilson lower bound break the tie?

WITH per_train_zone AS (
    SELECT train_number, train_type, zone_abbr, COUNT(*) AS journeys, AVG(is_delayed) AS p
    FROM rail_mart.fact_journeys
    GROUP BY train_number, train_type, zone_abbr
    HAVING COUNT(*) >= 20
)
SELECT train_number, train_type, zone_abbr, journeys,
       ROUND(100.0 * p, 2) AS raw_delay_rate_pct,
       ROUND(100.0 * ((p + (1.96*1.96)/(2*journeys) - 1.96*SQRT((p*(1-p)+(1.96*1.96)/(4*journeys))/journeys)) / (1+(1.96*1.96)/journeys)), 2) AS wilson_lb_pct
FROM per_train_zone
ORDER BY wilson_lb_pct DESC
LIMIT 20;
