# Power BI Data Model and DAX Reference — Railway Operations Analytics

> **Status note:** No `.pbix` file is committed in this repository; `Images/dashboard_page1.png` shows Page 1 (`Executive Overview`) exported from the original notebook CSVs. Use this spec with the CSVs in `Data/` to rebuild or extend the `.pbix` in Power BI Desktop.

## 1. Tables and Relationships

| Table | Source CSV | Grain | Relationship |
|---|---|---|---|
| `kpi_summary` | `Data/kpi_summary.csv` | 1 row (network headline KPIs) | Disconnected KPI card table |
| `zone_analysis` | `Data/zone_analysis.csv` | 1 row per zone (`16` rows) | Primary `zone_abbr` dimension |
| `season_analysis` | `Data/season_analysis.csv` | 1 row per season (`6` rows) | Season dimension |
| `train_type_analysis` | `Data/train_type_analysis.csv` | 1 row per train type (`15` rows) | Disconnected operational table |
| `time_analysis` | `Data/time_analysis.csv` | 1 row per time bucket (`5` rows) | Disconnected operational table |
| `delay_cause_analysis` | `Data/delay_cause_analysis.csv` | 1 row per recorded cause (`14` rows) | Disconnected root-cause table |
| `infra_analysis` | `Data/infra_analysis.csv` | 1 row per track/electric/traction combo (`6` rows) | Disconnected root-cause table |
| `distance_analysis` | `Data/distance_analysis.csv` | 1 row per distance band (`4` rows) | Disconnected operational table |
| `top_worst_trains` | `Data/top_worst_trains.csv` | Top 20 train × zone pairs | Many-to-one on `zone_abbr` -> `zone_analysis[zone_abbr]` |
| `correlation_analysis` | `Data/correlation_analysis.csv` | 12 numeric feature correlations | Disconnected table |
| `recommendations_impact_summary` | `Data/recommendations_impact_summary.csv` | 9 rows (R1–R3 × Low/Base/High) | Disconnected scenario table |
| `wbr_metrics_baseline` | `Data/wbr_metrics_baseline.csv` | 7 rows (WBR Input & Output metrics) | Disconnected scorecard table |
| `zone_season_analysis` *(pending CSV)* | `Data/zone_season_analysis.csv` | `16 x 6 = 96` rows (generated once `ir_train.csv` supplied) | Many-to-one on `zone_abbr` -> `zone_analysis` & `season` -> `season_analysis` |

---

## 2. DAX Measures (with Plain-English Meanings)

```DAX
Total Journeys = SUM(zone_analysis[total_journeys])
-- Total simulated journeys (1,500,000 across 16 zones).

Delayed Journeys = SUM(zone_analysis[delayed_journeys])
-- Total journeys delayed >= 15 minutes (1,078,329 baseline).

Delay Rate % = DIVIDE([Delayed Journeys], [Total Journeys])
-- Share of journeys delayed (71.89% baseline).

On-Time % = 1 - [Delay Rate %]
-- Share of journeys arriving within 14 minutes (28.11% baseline).

Avg Delay (All Journeys) = SELECTEDVALUE(kpi_summary[avg_delay_minutes_all_journeys], 97.73)
-- Mean delay minutes across all journeys (97.73 min).

Severe Delay Share % = DIVIDE(SELECTEDVALUE(kpi_summary[severe_delay_share_pct], 41.19), 100)
-- Share of all journeys delayed > 120 minutes (41.19%).

Excess Delayed vs Network Avg =
SUMX(
    zone_analysis,
    MAX(0, zone_analysis[delayed_journeys] - (zone_analysis[total_journeys] * 0.7189))
)
-- Journeys above the 71.89% network average used to size Zone priority (R1).

Est Delayed Journeys Avoided =
SUM(recommendations_impact_summary[delayed_journeys_avoided_est])
-- Estimated delayed journeys avoided under the selected Low/Base/High scenario.

Est Delay Minutes Avoided =
SUM(recommendations_impact_summary[delay_minutes_avoided_est])
-- Estimated delay-minutes avoided under the selected scenario (R1 and R3).
```
