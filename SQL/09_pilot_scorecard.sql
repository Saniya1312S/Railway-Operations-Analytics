-- 09_pilot_scorecard.sql (DuckDB SQL)
-- Status: NOT EXECUTED: needs ir_train.csv (337 MB) in Data/
-- Business question: How do we track baseline vs pilot performance in the Top-5 high-delay zones?

CREATE OR REPLACE VIEW rail_mart.pilot_scorecard_view AS
SELECT 'Top-5 Zone Pre-Monsoon Pilot (ER, NR, NCR, ECR, NER)' AS pilot_name,
       COUNT(*) AS baseline_journeys,
       SUM(is_delayed) AS baseline_delayed_journeys,
       ROUND(100.0 * AVG(is_delayed), 2) AS baseline_delay_rate_pct,
       ROUND(100.0 * (1 - AVG(is_delayed)), 2) AS baseline_promise_reliability_pct,
       NULL AS pilot_control_delay_rate_pct,
       NULL AS pilot_treatment_delay_rate_pct,
       'PENDING PILOT' AS decision_status
FROM rail_mart.fact_journeys
WHERE priority_tier = 'P1: Top-5 Priority';
