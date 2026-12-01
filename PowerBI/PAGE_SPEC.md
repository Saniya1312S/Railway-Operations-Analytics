# Power BI Page Specification — Railway Operations Analytics

Defines the core operational pages (matching `Images/dashboard_page1.png` and `Documentation/IR_Project_Report.pdf`) plus the three BA upgrade pages (`Monsoon Readiness Heatmap`, `Recommendations and Impact`, and `WBR View`).

---

## Core Pages (from `Data/*.csv`)

| Page | Purpose | Visuals | Slicers | Question Answered | Rec Supported |
|---|---|---|---|---|---|
| **1. Executive Overview** *(screenshot in `Images/dashboard_page1.png`)* | Network headline KPIs & zone priority | 4 KPI cards (`71.89%`, `97.73 min`, `41.19%`, `1.50M`), `Delay Rate by Zone` bar chart, `Delay Rate by Season` bar/column chart | `zone_abbr` | Which zones and seasons drive the network delay rate? | R1 |
| **2. Operational Performance** | Service class, distance & time comparison | `Delay Rate by Train Type` bar, `Delay Rate by Time of Day`, `Delay Rate by Distance Band` | `zone_abbr`, `train_segment` | Do time-of-day tweaks matter (`70.9%–74.7%`), or does service class (`88.0%` vs `44.3%`) drive the spread? | R4 |
| **3. Root-Cause & Infrastructure** | Operational bottlenecks & CAPEX priorities | `Top Primary Delay Causes` Pareto bar (`22.41%` Congestion, `19.37%` Flooding, `15.04%` Late Rake), `Delay Rate by Infrastructure` (`87.34%` vs `64.96%`), `Correlation` table | `traction_type`, `track_doubled` | Which causes and track configurations associate most strongly with delays? | R2, R3 |
| **4. Management Insights & Zone Drill-Through** | Confidence-ranked problem trains | `Top 20 Worst Trains` table sorted by `rnk` ascending (`wilson_lower_bound_pct` visible), drill-through by `zone_abbr` | `zone_abbr` | Which specific trains should field teams inspect first without chasing 100% small-sample ties? | R5 |

---

## New Pages to Build in Power BI Desktop

### Page 5: Monsoon Readiness Heatmap (Signature Feature)
- **Purpose:** Rank Zone × Season combinations by both **delay rate %** and **delayed journey volume** so large high-delay zones are prepared before Monsoon.
- **Visuals:**
  - Matrix heatmap (`zone_abbr` rows × `season` columns) with conditional colour gradient on `delay_rate_pct` *(requires `Data/zone_season_analysis.csv` generated from `ir_train.csv`)*
  - Top-10 Monsoon Priority table showing `zone_abbr`, `Monsoon total_journeys`, `Monsoon delayed_journeys`, `Monsoon delay_rate_pct`, `Priority Tier`
  - All-season fallback table (`zone_analysis`) showing `ER`, `NR`, `NCR`, `ECR`, `NER` while CSV is pending
- **Slicers:** `season`, `zone_abbr`.
- **Question answered:** Which 10 zones require pre-Monsoon drainage and congestion prep first?
- **Recommendation supported:** R1.

### Page 6: Recommendations and Impact
- **Purpose:** Show estimated Low / Base / High delayed journeys and delay-minutes avoided for `R1`, `R2`, `R3`.
- **Visuals:**
  - Clustered bar chart (`Est Delayed Journeys Avoided` by `rec_id` and `scenario`)
  - KPI cards (`Est Delayed Journeys Avoided`, `Est Delay Minutes Avoided`) with disclaimer: *"Estimates based on stated assumptions; no cost or passenger fields"*
  - Summary table with `first_signal_weeks` (`4` weeks) and `confirm_horizon` (`1 full season` vs prior year)
- **Slicers:** `recommendations_impact_summary[scenario]` (`Low` / `Base` / `High`), `rec_id`.
- **Question answered:** How many delayed journeys and delay-minutes could each lever avoid, and how long is the validation cycle?
- **Recommendation supported:** R1, R2, R3.

### Page 7: Weekly Business Review (WBR View)
- **Purpose:** Weekly operational scorecard separating leading Input checklists from lagging Output delay metrics.
- **Visuals:**
  - Input Metrics scorecard (`Monsoon Pre-Positioning Readiness %`, `Rake Turnaround On-Time Dispatch %`, `Wilson Top-20 Inspections Completed %`)
  - Output Metrics scorecard (`Network Delay Rate %` `71.89%`, `Avg Delay` `97.73`, `Severe Share` `41.19%`, `Top-5 Zone Rate` `85.28%`) with Green/Amber/Red thresholds from `Data/wbr_metrics_baseline.csv`
- **Question answered:** Are zone readiness and turnaround inputs executing ahead of seasonal peaks?
- **Recommendation supported:** R1, R3, R5.
