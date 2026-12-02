# On-Time Network: Reliability and Delay Root-Cause Analytics on 1.5M Simulated Rail Journeys

**Decision this supports:** Which zones, seasons and routes to fix first to protect the on-time promise.

> **Important simulation notice:** Learning project on a **synthetic / simulated dataset** (`1,500,000` journeys, Jan 2018–Dec 2024). A `71.89%` overall delay rate is far higher than real-world railway performance; these findings describe patterns inside the simulation and demonstrate analytical methodology and business reasoning, not official Indian Railways outcomes. No cost, revenue, or passenger-count fields exist, so `delay_minutes` acts as the cost-to-serve proxy.
>
> **Data file note:** `ir_train.csv` is not included in this repository because of its size (`337 MB`); download it and put it in `Data/` to run the full DuckDB pipeline (`Python/02_export_zone_season_when_csv_ready.py`).

![Power BI Executive Overview dashboard showing 71.89 percent delay rate, 97.73 min average delay, 1.50M journeys, zone slicer, five bar charts, and correlation table](Images/dashboard_page1.png)

**Figure 1. Power BI Executive Overview (Page 1).** Displays `71.89` delay rate %, `97.73` min avg delay, `41.19` severe share %, `1.50M` journeys, `Zones` slicer, five charts (`ER` `89.32`, `Monsoon` `93`, `Track Congestion` `22`, `Diesel` `87` vs `65`, `Passenger` `88`), and correlations. Supports `R1`–`R3`. *(Header has minor typo `"IINDIAN"`.)*

| 1,500,000 | 71.89% | 28.11% | 97.73 min | 37.45% |
|:---:|:---:|:---:|:---:|:---:|
| **simulated journeys** | **overall delay rate** | **promise reliability** | **average delay (cost proxy)** | **of delays from Congestion + Late Rake** |

## Table of Contents
1. [Executive Summary](#1-executive-summary)
2. [How This Works in the Real World & Network Model](#2-how-this-works-in-the-real-world--network-model)
3. [Business Problem, Stakeholders & Problem Tree](#3-business-problem-stakeholders--problem-tree)
4. [Dataset & Data Quality Scorecard](#4-dataset--data-quality-scorecard)
5. [Approach in 5 Steps & SQL Pipeline](#5-approach-in-5-steps--sql-pipeline)
6. [Key Findings (Insight, So What, Action)](#6-key-findings-insight-so-what-action)
7. [Recommendations, Estimated Impact & Timeline](#7-recommendations-estimated-impact--timeline)
8. [Dashboards (Excel & Power BI)](#8-dashboards-excel--power-bi)
9. [How to Read the Repo & Project Structure](#9-how-to-read-the-repo--project-structure)
10. [Limitations & Pending CSV Note](#10-limitations--pending-csv-note)
11. [How to Reproduce](#11-how-to-reproduce)
12. [Documentation Links](#12-documentation-links)

---

## 1. Executive Summary

- **Problem:** Across `1,500,000` simulated journeys, `71.89%` (`1,078,329`) are delayed (`28.11%` promise reliability; `97.73` min average delay), yet raw journey logs provide no lane-level reliability scorecard.
- **Biggest finding:** Delays concentrate in five zones (`ER` `89.32%`, `NR` `87.56%`, `NCR` `84.95%`, `ECR` `84.77%`, `NER` `79.84%`), **Monsoon** (`92.82%` vs Summer `48.56%`), single-track non-electrified diesel routes (`87.34%` vs `64.96%` doubled electric), and two mutually exclusive primary causes (`Track Congestion` `22.41%` + `Late Incoming Rake` `15.04%`), while time-of-day is flat (`70.88%–74.65%`).
- **Top recommendation:** Focus pre-Monsoon readiness on the Top-5 zones (`R1`), target Congestion and Late Incoming Rake hotspots (`R3`), and weight single-track diesel routes in capital upgrades (`R2`), while deprioritizing hourly rescheduling (`R4`).
- **Estimated impact:** I estimated that closing `25% / 50% / 75%` of the all-season gap in the Top-5 zones would avoid `15,698 / 31,395 / 47,093` delayed journeys (an approximate `2.1M / 4.2M / 6.3M` delay-minutes; Monsoon-specific estimate pending `ir_train.csv`), and a `10% / 20% / 30%` reduction in Congestion + Late Rake would avoid `40,388 / 80,775 / 121,163` delayed journeys (**projected, estimate based on stated assumptions**; recommendations overlap and must not be added together).
- **How long until we know:** Weekly delay tracking on pilot corridors yields a first signal in `4` weeks; confirming seasonal impact requires `1 full season` compared against the same season in prior years.

---

## 2. How This Works in the Real World & Network Model

Treat railway **zones and train types like lanes in a transport network**, and treat a journey delay like a **broken delivery promise** (analogy on simulated data, not live operations data). Every Monday, Operations Control reviews `Lane_Scorecard` and `Exceptions` (`>80%` delay rate) to assign turnaround staging, drainage prep, and Wilson-ranked train audits ahead of seasonal peaks.

| Network Concept | Definition in This Dataset (from Notebook) | Baseline |
|---|---|---|
| **Lane** | Operating `zone` (`16` zones) or `zone x train_type` corridor | `ER` (`89.32%`) to `SWR` (`50.22%`) |
| **Promise** | Journey on time (`is_delayed = 0`, `delay_minutes <= 14`) vs delayed (`is_delayed = 1`, `delay_minutes >= 37` in data) | `1,078,329` delayed / `1,500,000` |
| **Promise Reliability %** | `100% - Delay Rate %` | `28.11%` network baseline |
| **Cost-to-Serve Proxy** | `delay_minutes` (no cost, revenue, or passenger counts exist) | `97.73` min all / `133.21` min delayed |

---

## 3. Business Problem, Stakeholders & Problem Tree

Without segmented operational KPIs, turnaround effort and maintenance budgets get spread thinly across high-performing and bottleneck lanes alike.

```mermaid
flowchart TD
    P["Problem: 71.89% simulated delay rate (28.11% promise reliability; 97.73 min avg)"] --> C1["Cause 1: High-delay zones & Monsoon weather spikes"]
    P --> C2["Cause 2: Single-track non-electrified diesel bottlenecks"]
    P --> C3["Cause 3: Track Congestion & Late Incoming Rake turnaround failures"]
    C1 --> E1["Evidence: ER 89.32% vs SWR 50.22%; Monsoon 92.82% (500,798 runs); Flooding 19.37%"]
    C2 --> E2["Evidence: Single-track Diesel 87.34% vs Doubled Electric 64.96% (22.38-pt gap)"]
    C3 --> E3["Evidence: Congestion 22.41% (241,693) + Late Rake 15.04% (162,183) = 37.45%"]
    E1 --> A1["Action R1: Top-5 zone readiness & Zone x Season Monsoon priority plan"]
    E2 --> A2["Action R2: Prioritize track-doubling & electrification CAPEX"]
    E3 --> A3["Action R3/R5: Rake turnaround buffers + Wilson-ranked train inspections (Train 11821)"]
```

*How to read this diagram: Follow top-to-bottom from the overall delay problem to its three root causes, the verified metrics beneath each cause, and the mapped actions (`R1`–`R5`).*

| Stakeholder | Decision Needed | Primary Artifact |
|---|---|---|
| **Senior Management** | Capital allocation across zones & infrastructure upgrades | `00_executive_narrative.md`, `R2`, `11_metric_catalogue_and_roadmap.md` |
| **Operations Manager** | Which lanes and causes drive most delayed volume | `Lane_Scorecard`, `Zone_Season_Heatmap`, `Exceptions` |
| **Zone Managers (`ER`–`NER`)** | Pre-Monsoon readiness and Wilson-ranked train audits | `zone_analysis.csv`, `top_worst_trains.csv`, `pilot_data_plan.md` |
| **Scheduling & Rake Team** | Seasonal buffers vs time-of-day tweaks; turnaround SLA | `delay_cause_analysis.csv`, `R3`–`R4` |

---

## 4. Dataset & Data Quality Scorecard

- **Source:** Simulated `ir_train.csv` (`1,500,000` journeys × `45` columns, `2018-01-01` to `2024-12-30`, `16` zones, `6,293` train numbers). Excluded from git (`337 MB`); aggregated notebook output tables live in [`Data/`](Data/).

| Quality Check | Result | Action Taken |
|---|---|---|
| Missing values & duplicates | `0` nulls across all 45 columns; `0` duplicate `journey_id` | Verified clean in Notebook Sections 5–6 |
| Target logic (`is_delayed`) | Max delay when `0` = `14` min; min when `1` = `37` min (`0–579` min) | Defined `On Time` (`<=14`), `Minor` (`15–60`), `Moderate` (`61–120`), `Severe` (`>120`) |
| Small-sample train bias | Top 20 raw trains tied at `100.0%` (`<=42` runs) | Fixed `SQL Q8` using 95% Wilson lower bound (`Train 11821` #1 at `91.62%`) |
| Missing financial / passenger fields | No cost, revenue, or passenger counts | Used `delay_minutes` as cost proxy; never estimated money or passenger-hours |

---

## 5. Approach in 5 Steps & SQL Pipeline

1. **Audit & standardize in Python:** Checked `1.5M` rows (`ir_train.csv`), verified zero nulls/duplicates, and engineered `delay_category`, `time_of_day`, `day_name`, `distance_band`, and `route_category`.
2. **Calculate network KPIs:** Established headline delay rate (`71.89%`), promise reliability (`28.11%`), mean delay (`97.73` min all / `133.21` min delayed), median delay (`127.0` min delayed), and severe delay share (`41.19%`).
3. **Run 8 DuckDB SQL queries + structured pipeline:** [`SQL/railway_delay_analysis.sql`](SQL/railway_delay_analysis.sql) holds the 8 executed queries from Notebook Section 11; [`SQL/README.md`](SQL/README.md) documents `01_setup.sql`–`99_run_all.sql` (`not executed: needs ir_train.csv`).
4. **Build Excel decision workbook:** Loaded the `10` verified aggregated tables into [`Excel/Railway_Delay_Workbook.xlsx`](Excel/Railway_Delay_Workbook.xlsx) with `Zone_Season_Heatmap`, `Lane_Scorecard`, `WBR_View`, `Exceptions`, `Pilot_Scorecard`, `Impact_Calculator`, and `12` automated checks.
5. **Document BA deliverables & Power BI specs:** Authored `docs/00`–`11`, `dive_deep_log.md`, `pilot_data_plan.md`, `statistical_appendix.md`, `interview_kit.md`, and `PowerBI/` 7-page specifications.

---

## 6. Key Findings (Insight, So What, Action)

1. **Five zones concentrate severe delay exposure:** `ER` (`89.32%`), `NR` (`87.56%`), `NCR` (`84.95%`), `ECR` (`84.77%`), and `NER` (`79.84%`) combine for `399,991` delayed journeys (`85.28%` vs `50.22%` in `SWR` and `71.89%` network mean). **So what:** Focusing root-cause reviews on these five zones addresses `37.1%` of all network delays. **Action:** `R1`. **Confidence:** High (`~93,000+` journeys per zone).
2. **Monsoon is the dominant seasonal risk:** `Monsoon` (`500,798` journeys, one-third of traffic) hits a `92.82%` delay rate (`126.68` min avg) versus `48.56%` in `Summer` (`65.11` min), with `Flooding / Waterlogging` causing `19.37%` (`208,900`) of all delays. **So what:** Seasonal preparation before June and full-season YoY comparisons are essential. **Action:** `R1`. **Confidence:** High (`500,798` Monsoon journeys).
3. **Single-track non-electrified diesel routes lag sharply:** Single-track Diesel (`79,220` journeys) runs `87.34%` delayed versus `64.96%` for doubled Electric (`799,209` journeys)—a `22.38`-point spread. **So what:** Infrastructure upgrades provide the largest operational gap among physical route attributes tested. **Action:** `R2`. **Confidence:** High (`79,220` vs `799,209` journeys; observational association).
4. **Congestion and Late Incoming Rakes drive 37.45% of delays:** Each delayed journey has one recorded `primary_delay_cause`: `Track Congestion` (`241,693` delays, `22.41%`, `134.70` min avg) and `Late Incoming Rake` (`162,183` delays, `15.04%`, `144.95` min avg) are mutually exclusive and top all non-weather causes. **So what:** Over a third of delays link to dispatch coordination and rake turnaround rather than weather. **Action:** `R3`. **Confidence:** High (`403,876` delayed journeys).
5. **Time-of-day is flat; service class differs by 43.7 points:** Delay rates move only from `70.88%` (`Evening`) to `74.65%` (`Late Night`), whereas `Passenger Train` hits `88.04%` (`130.53` min) vs `44.34%` for `Vande Bharat Express` (`50.98` min). **So what:** Hourly departure re-timing is low-leverage; focus on service-class congestion and turnaround. **Action:** `R4`. **Confidence:** High (`142K–467K` journeys per bucket).
6. **Wilson ranking resolves small-sample noise:** Raw sorting tied Top-20 trains at `100.0%` (`<= 42` journeys); `95%` Wilson lower-bound scoring ranks Train `11821` (`Mail/Express`, `ER`, `42` runs, `91.62%` lower bound) #1. **So what:** Field teams avoid wasting inspections on tiny-sample flukes. **Action:** `R5`. **Confidence:** Medium (`42` journeys is modest, but the best justified starting point).

**More findings (detail):**

| Topic | Evidence |
|---|---|
| **Short-distance trips** | `Short (<300km)` runs `79.44%` delayed (`117.01` min) vs `65.46%` for `Very Long (>1200km)` (`78.76` min) (`distance_analysis.csv`). |
| **Numeric correlations** | Strongest linear correlations with `delay_minutes` are moderate: `season_severity_score` (`+0.379`), `route_historical_ontime_pct` (`-0.374`), `zone_congestion_index` (`+0.227`). |

*Correlation table and Wilson formula details live in [`docs/statistical_appendix.md`](docs/statistical_appendix.md).*

---

## 7. Recommendations, Estimated Impact & Timeline

All numbers below are **projected, estimates based on stated assumptions** computed by [`Python/03_build_railway_impact_data.py`](Python/03_build_railway_impact_data.py) from `Data/*.csv`. **Estimates overlap across journeys and must not be added together.** Full cards live in [`docs/08_recommendation_impact_plan.md`](docs/08_recommendation_impact_plan.md).

| ID | Recommendation (Owner) | Verified Baseline | Projected Impact (Low / Base / High, est.) | First Signal / Confirm |
|---|---|---|---|---|
| **R1** | Pre-Monsoon readiness & congestion audit in Top-5 zones `ER, NR, NCR, ECR, NER` (Zone + Ops Mgrs) | `469,060` runs, `399,991` delayed (`85.28%` vs `71.8886%` exact avg) | `15,698 / 31,395 / 47,093` delayed journeys avoided (approx. `2.1M / 4.2M / 6.3M` delay-min), **estimate** *(Monsoon-specific estimate pending `ir_train.csv`)* | `4` wks / `1 full season` YoY |
| **R2** | Track-doubling & electrification CAPEX on single-track Diesel routes (Capital Planning) | `79,220` runs at `87.34%` vs `64.96%` doubled Electric | `4,432 / 8,865 / 13,297` delayed journeys avoided (`25/50/75%` gap), **estimate** *(delay-min pending `ir_train.csv`)* | `4` wks / `1 full season` post-upgrade |
| **R3** | Target `Track Congestion` (`22.4%`) & `Late Incoming Rake` (`15.0%`) hotspots (Scheduling & Rake Ops) | `403,876` delayed journeys (`37.45%` of delays; 1 cause/journey) | `40,388 / 80,775 / 121,163` delayed journeys avoided (`5.6M / 11.2M / 16.8M` delay-min, `10/20/30%`), **estimate** | `4` wks / `12` wks or `1 season` |
| **R4** | Deprioritize hourly departure re-timing (Scheduling Team) | `70.88%–74.65%` across time-of-day | Redirects scheduling bandwidth to `R1` & `R3` | Immediate |
| **R5** | Inspect trains in Wilson lower-bound order starting Train `11821` (`ER`) (Field Ops) | `20` trains tied at `100%` raw -> ranked by `95%` Wilson LB | Prioritizes statistically reliable problem trains first | `4` wks (`20` trains audited) |

---

## 8. Dashboard Guide (Excel & Power BI)

- **Status:** **Excel:** built (`Excel/Railway_Delay_Workbook.xlsx`, `20` sheets, `0` PivotTables, `4` charts, `12/12` `PASS`; `Zone x Season` grid marked `PENDING ir_train.csv`). **Power BI:** specifications only (`PowerBI/PAGE_SPEC.md`, `7` planned pages) plus screenshot of Page 1 (`Images/dashboard_page1.png`; no `.pbix` file in repo).
- **How to use it:** In Excel `Impact_Calculator`, select `Low`, `Base`, or `High` in the blue scenario dropdown (`B5`) or adjust `R3` reduction `%` (`B9`) to recalculate delayed journeys and delay-minutes avoided. Use `Zone_Season_Heatmap` and `Lane_Scorecard` to filter priority zones (`ER`–`NER`) by `Promise Reliability %`.

### Excel Workbook Guide (`Excel/Railway_Delay_Workbook.xlsx`)
Blue text on light-blue fill marks editable assumptions; amber `PENDING` cells await `ir_train.csv`; `Impact_Calculator` uses a `Low / Base / High` scenario dropdown (`B5`).

| Sheet | Purpose | What to Look At |
|---|---|---|
| `README_Guide` | Navigation & colour rules | Sheet map, blue-input / amber-pending colour legend |
| `Executive_Dashboard` | Headline KPIs and visual story | `5` live KPI cards + `4` charts |
| `Analysis` | Formula-driven operational tables | Zones, seasons, causes, infrastructure, distance |
| `Zone_Season_Heatmap` | Signature Feature: Monsoon Readiness | All-season zone priority rank + `Zone x Season` grid (`PENDING ir_train.csv`) |
| `Impact_Calculator` | What-if gap-closure model | `R1` Top-5 zones, `R2` Single-track Diesel, `R3` Congestion + Late Rake |
| `Insights` | Decision-ready findings | Top `6` findings (`Insight / So what / Action / Confidence`) |
| `WBR_View` | Weekly business review scorecard | Input readiness vs lagging reliability KPIs |
| `Exceptions` | High-delay exception alerts | Zones/lanes exceeding `80%` delay threshold |
| `Pilot_Scorecard` | Pre-Monsoon corridor pilot tracker | `4`-week signal, `1`-season confirmation, and turnaround stop rules |
| `Lane_Scorecard` | Transport-style lane table | `Promise Reliability % = 100 - Delay Rate %` across `16` zones |
| `Checks` | Automated reconciliation audit | `12` formula tests (`100% PASS` on `1.5M` journeys & `1.078M` delays) |
| `Data_Notes` | Synthetic data caveats | Why `71.89%` is synthetic and what awaits `ir_train.csv` |
| `Data_*` (`8` sheets) | Aggregated notebook CSV tables | `Data_KPIs`, `Data_Zones`, `Data_Seasons`, `Data_Trains`, `Data_Causes`, `Data_Infra`, `Data_Distance`, `Data_Top_Trains` |

### Power BI Dashboard (`PowerBI/PAGE_SPEC.md` — Planned Specs + Page 1 Screenshot)

| Page / Status | Business Question | Main KPIs / Visuals | Slicers / Inputs | Supports |
|---|---|---|---|---|
| **1. Executive Overview** *(screenshot in `Images/dashboard_page1.png`)* | Which zones and seasons drive the `71.89%` delay rate? | `4` KPI cards (`71.89%`, `97.73` min, `41.19%`, `1.50M`), zone/season/cause/infra/train-type charts, correlation table | `Zones` (`zone_abbr`) | `R1`–`R3` |
| **2. Operational Performance** *(planned)* | Does time-of-day (`70.9%–74.7%`) or service class (`88.0%` vs `44.3%`) drive delays? | Train Type, Time of Day, Distance Band charts | `zone_abbr`, `train_segment` | `R4` |
| **3. Root-Cause & Infrastructure** *(planned)* | Which causes & track types associate most with delays? | Primary Cause Pareto (`22.41%` Congestion, `19.37%` Flooding, `15.04%` Late Rake), Infra bar (`87.34%` vs `64.96%`) | `traction_type`, `track_doubled` | `R2`, `R3` |
| **4. Management Insights & Zone Drill-Through** *(planned)* | Which trains need physical inspection without chasing `100%` small-sample ties? | Top-20 Wilson-ranked trains (`Train 11821`, `91.62%` LB) | `zone_abbr` | `R5` |
| **5. Monsoon Readiness Heatmap** *(planned)* | Which 10 zones require pre-Monsoon drainage & congestion prep first? | `Zone x Season` heatmap (`pending ir_train.csv`) + Top-10 priority table | `season`, `zone_abbr` | `R1` |
| **6. Recommendations and Impact** *(planned)* | How many delayed journeys & delay-minutes could `R1`–`R3` avoid? | Scenario bars + `4`-week / `1`-season validation table | `scenario` (`Low/Base/High`), `rec_id` | `R1`–`R3` |
| **7. Weekly Business Review (WBR View)** *(planned)* | Are readiness & turnaround inputs executing ahead of peaks? | Input checklists vs Output delay KPIs (`71.89%`, `85.28%` Top-5) | Reporting week | `R1`, `R3`, `R5` |

---

## 9. How to Read the Repo & Project Structure

```text
Railway-Operations-Analytics/
├── README.md
├── CHANGES.md
├── .gitignore
├── Data/                                 (10 verified aggregated CSVs + impact & WBR CSVs)
├── SQL/
│   ├── README.md                         (DuckDB ETL flow & Mermaid diagram)
│   ├── railway_delay_analysis.sql        (8 DuckDB queries extracted from notebook)
│   └── 01_setup.sql .. 10_data_health.sql & 99_run_all.sql (pending ir_train.csv)
├── Python/
│   ├── Indian_Railway_Delay_Analysis.ipynb
│   ├── 01_extract_notebook_tables.py
│   ├── 02_export_zone_season_when_csv_ready.py
│   ├── 03_build_railway_impact_data.py
│   ├── 04_build_railway_excel.py
│   └── verify_numbers.py
├── Excel/
│   └── Railway_Delay_Workbook.xlsx
├── PowerBI/
│   ├── DATA_MODEL_AND_DAX.md
│   ├── PAGE_SPEC.md
│   └── BUILD_CHECKLIST.md
├── Documentation/
│   ├── IR_Project_Report.docx
│   └── IR_Project_Report.pdf
├── docs/                                 (00, 01-05, 08-11, dive_deep_log, pilot_data_plan, statistical_appendix, interview_kit)
└── Images/
    └── dashboard_page1.png
```

---

## 10. Limitations & Pending CSV Note

- **Synthetic / simulated dataset:** The `71.89%` delay rate is a simulation property, not real Indian Railways punctuality.
- **Missing `ir_train.csv` (`337 MB`):** Because the raw CSV is not in the repo, the `Zone x Season` Monsoon Readiness cross-tab (`Data/zone_season_analysis.csv`) and per-infrastructure average delay minutes could not be recomputed yet. Put `ir_train.csv` in `Data/` and run `Python/02_export_zone_season_when_csv_ready.py` to populate them.
- **No financial or passenger fields:** Monetary ROI and passenger-hours cannot be estimated without inventing cost data.
- **Associational findings:** Observational/simulated correlations do not prove causal engineering impact without controlled corridor pilots.

---

## 11. How to Reproduce

```bash
python Python/01_extract_notebook_tables.py
python Python/03_build_railway_impact_data.py
python Python/04_build_railway_excel.py
python Python/verify_numbers.py
```

- **When `ir_train.csv` is available:** Place `ir_train.csv` in `Data/` and run `python Python/02_export_zone_season_when_csv_ready.py` to generate `Data/zone_season_analysis.csv` and `Data/infra_avg_delay_supplement.csv`.

---

## 12. Documentation Links

- [`00_executive_narrative.md`](docs/00_executive_narrative.md) — 1-page executive narrative
- [`01_business_context_and_domain.md`](docs/01_business_context_and_domain.md) — Domain glossary, KPIs, stakeholders
- [`02_BRD_lite_and_user_stories.md`](docs/02_BRD_lite_and_user_stories.md) — BRD-lite, functional requirements, user stories
- [`03_process_as_is_to_be.md`](docs/03_process_as_is_to_be.md) — As-Is vs To-Be process flows
- [`04_risk_register_and_stakeholder_matrix.md`](docs/04_risk_register_and_stakeholder_matrix.md) — Risks & stakeholder matrix
- [`05_dashboard_wireframe.md`](docs/05_dashboard_wireframe.md) — Dashboard reading guide
- [`08_recommendation_impact_plan.md`](docs/08_recommendation_impact_plan.md) — Impact & timeline cards (`R1`–`R5`)
- [`09_metrics_and_wbr_view.md`](docs/09_metrics_and_wbr_view.md) — Metric dictionary & WBR scorecard
- [`10_assumptions_and_decision_log.md`](docs/10_assumptions_and_decision_log.md) — Analytical decisions & assumptions
- [`11_metric_catalogue_and_roadmap.md`](docs/11_metric_catalogue_and_roadmap.md) — Metric catalogue, Now/Later roadmap & 30/60/90 plan
- [`dive_deep_log.md`](docs/dive_deep_log.md) & [`pilot_data_plan.md`](docs/pilot_data_plan.md) — Q8 Wilson dive deep & Top-5 zone pilot plan
- [`statistical_appendix.md`](docs/statistical_appendix.md) — Correlations & Wilson 95% lower-bound methodology
- [`interview_kit.md`](docs/interview_kit.md) — 2-min script, STAR stories, SQL Q&As, resume bullets
- [`Documentation/IR_Project_Report.pdf`](Documentation/IR_Project_Report.pdf) — Original full report
