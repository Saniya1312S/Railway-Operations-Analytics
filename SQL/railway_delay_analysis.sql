-- =====================================================================
-- railway_delay_analysis.sql  (DuckDB SQL, extracted from Section 11 of
--                              Python/Indian_Railway_Delay_Analysis.ipynb)
--
-- Table expected: 'journeys' (1,500,000 simulated journeys from ir_train.csv
--                 with engineered columns delay_category, time_of_day,
--                 day_name, distance_band, route_category).
-- =====================================================================

-- ---------------------------------------------------------------------
-- Q1. Zone Delay Performance (GROUP BY + window RANK)
-- Business question: Which railway zones have the highest delay rate?
-- ---------------------------------------------------------------------
SELECT
    zone,
    zone_abbr,
    COUNT(*) AS total_journeys,
    SUM(is_delayed) AS delayed_journeys,
    ROUND(100.0 * AVG(is_delayed), 2) AS delay_rate_pct,
    ROUND(AVG(delay_minutes), 2) AS avg_delay_minutes,
    RANK() OVER (ORDER BY AVG(is_delayed) DESC) AS delay_rank
FROM journeys
GROUP BY zone, zone_abbr
ORDER BY delay_rate_pct DESC;

-- ---------------------------------------------------------------------
-- Q2. Seasonal Delay Performance
-- Business question: Which season has the worst delay performance?
-- ---------------------------------------------------------------------
SELECT
    season,
    COUNT(*) AS total_journeys,
    ROUND(100.0 * AVG(is_delayed), 2) AS delay_rate_pct,
    ROUND(AVG(delay_minutes), 2) AS avg_delay_minutes
FROM journeys
GROUP BY season
ORDER BY delay_rate_pct DESC;

-- ---------------------------------------------------------------------
-- Q3. Train-Type & Service-Segment Performance (CASE WHEN)
-- Business question: How does delay performance differ by train type and service segment?
-- ---------------------------------------------------------------------
SELECT
    train_type,
    CASE
        WHEN train_type IN ('Vande Bharat Express','Rajdhani Express','Shatabdi Express',
                             'Tejas Express','Gatimaan Express','Duronto Express')
        THEN 'Premium / Long-Distance'
        ELSE 'Regular / Suburban'
    END AS train_segment,
    COUNT(*) AS total_journeys,
    ROUND(100.0 * AVG(is_delayed), 2) AS delay_rate_pct,
    ROUND(AVG(delay_minutes), 2) AS avg_delay_minutes
FROM journeys
GROUP BY train_type, train_segment
ORDER BY delay_rate_pct DESC;

-- ---------------------------------------------------------------------
-- Q4. Time-of-Day Pattern (GROUP BY + HAVING)
-- Business question: Does departure time of day meaningfully affect delay likelihood?
-- ---------------------------------------------------------------------
SELECT
    time_of_day,
    COUNT(*) AS total_journeys,
    ROUND(100.0 * AVG(is_delayed), 2) AS delay_rate_pct,
    ROUND(AVG(delay_minutes), 2) AS avg_delay_minutes
FROM journeys
GROUP BY time_of_day
HAVING COUNT(*) > 1000
ORDER BY delay_rate_pct DESC;

-- ---------------------------------------------------------------------
-- Q5. Recorded Primary Delay Causes (WHERE + percentage share)
-- Business question: Which recorded causes account for the largest share of delayed journeys?
-- ---------------------------------------------------------------------
SELECT
    primary_delay_cause,
    COUNT(*) AS journeys,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM journeys WHERE is_delayed = 1), 2) AS pct_of_all_delays,
    ROUND(AVG(delay_minutes), 2) AS avg_delay_minutes
FROM journeys
WHERE is_delayed = 1
GROUP BY primary_delay_cause
ORDER BY journeys DESC;

-- ---------------------------------------------------------------------
-- Q6. Infrastructure Combinations (Multi-column GROUP BY)
-- Business question: Do double-tracking, electrification, and traction type relate to delay rates?
-- ---------------------------------------------------------------------
SELECT
    track_doubled,
    is_electrified,
    traction_type,
    COUNT(*) AS total_journeys,
    ROUND(100.0 * AVG(is_delayed), 2) AS delay_rate_pct
FROM journeys
GROUP BY track_doubled, is_electrified, traction_type
ORDER BY delay_rate_pct DESC;

-- ---------------------------------------------------------------------
-- Q7. Distance-Band Performance (CTE + CASE banding)
-- Business question: Does journey distance relate to delay likelihood and severity?
-- ---------------------------------------------------------------------
WITH banded AS (
    SELECT *,
        CASE
            WHEN distance_km < 300 THEN 'Short (<300km)'
            WHEN distance_km < 700 THEN 'Medium (300-700km)'
            WHEN distance_km < 1200 THEN 'Long (700-1200km)'
            ELSE 'Very Long (>1200km)'
        END AS distance_band
    FROM journeys
)
SELECT
    distance_band,
    COUNT(*) AS total_journeys,
    ROUND(100.0 * AVG(is_delayed), 2) AS delay_rate_pct,
    ROUND(AVG(delay_minutes), 2) AS avg_delay_minutes
FROM banded
GROUP BY distance_band
ORDER BY delay_rate_pct DESC;

-- ---------------------------------------------------------------------
-- Q8. Worst Train x Zone Combinations (CTE + Wilson Lower Bound + RANK)
-- Business question: Which specific train and zone pairs warrant inspection first without small-sample bias?
-- ---------------------------------------------------------------------
WITH per_train_zone AS (
    SELECT
        train_number,
        train_type,
        zone_abbr,
        COUNT(*) AS journeys,
        AVG(is_delayed) AS delay_rate
    FROM journeys
    GROUP BY train_number, train_type, zone_abbr
    HAVING COUNT(*) >= 20
),
scored AS (
    SELECT *,
        ROUND(100.0 * delay_rate, 2) AS delay_rate_pct,
        ROUND(100.0 * (
            (delay_rate + (1.96*1.96)/(2*journeys) -
             1.96 * SQRT((delay_rate*(1-delay_rate) + (1.96*1.96)/(4*journeys)) / journeys))
            / (1 + (1.96*1.96)/journeys)
        ), 2) AS wilson_lower_bound_pct
    FROM per_train_zone
)
SELECT
    train_number, train_type, zone_abbr, journeys, delay_rate_pct, wilson_lower_bound_pct,
    RANK() OVER (ORDER BY wilson_lower_bound_pct DESC) AS rnk
FROM scored
ORDER BY wilson_lower_bound_pct DESC
LIMIT 20;
