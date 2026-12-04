# On-Time Network: Reliability and Delay Root-Cause Analytics on 1.5M Simulated Rail Journeys

**Decision this supports:** Which zones, seasons, and routes to fix first to protect the on-time promise.

> Learning project on a **synthetic / simulated dataset** (1,500,000 journeys, Jan 2018–Dec 2024). A 71.89% delay rate is far higher than real railways; findings show patterns inside the simulation, not official Indian Railways results. `ir_train.csv` (337 MB) is excluded from git; place it in `Data/` to run the full DuckDB pipeline.

**Start here:** 2-minute read: sections 1 to 3. 10-minute read: add sections 4 to 8. Deep dive: [`docs/`](docs/).

## 1. 60-Second Project Pitch

> Across one and a half million simulated rail journeys, 71.89% are delayed, yet raw logs give operations teams no lane-level reliability scorecard. I analysed the full dataset using Python, DuckDB structured queries, and an aggregated Excel workbook. Two findings drive the plan. First, five high-delay zones and the Monsoon season concentrate a massive share of delays, while Track Congestion and Late Incoming Rake together drive over a third of all delays. Second, raw delay ranking tied twenty small-sample trains at one hundred percent, so I applied a cautious ranking to put the highest-confidence problem train first for audit. Closing half the top five zone gap avoids an estimated 31,395 delayed journeys, testable in a four-week corridor pilot and confirmed over one full season, with seasonal zone detail awaiting the raw data file.

## 2. At a Glance

| Item | Summary |
|---|---|
| **Data size** | 1,500,000 simulated journeys (1,078,329 delayed, 45 columns, 16 zones, Jan 2018–Dec 2024) |
| **Tools** | Python & DuckDB SQL (8 queries executed in notebook; `SQL/01`–`10` pending `ir_train.csv`), Excel, Power BI specs |
| **Key finding** | Top-5 zones run 85.28% delayed; Monsoon hits 92.82%; Congestion + Late Rake drive 37.45% of delays |
| **Top recommendation** | R1: Pre-Monsoon readiness in Top-5 zones, plus R3 Congestion/Late Rake & R2 Diesel CAPEX |
| **Estimated result** | 15,698 / 31,395 / 47,093 delayed journeys avoided (approx. 2.1M–6.3M delay-min, estimate; Monsoon split pending CSV) |
| **Time until we see it** | First sign in 4 weeks on pilot corridors; confirmed in 1 full season vs prior year |

![Power BI Executive Overview dashboard showing 71.89 percent delay rate, 97.73 min average delay, 1.50M journeys, zone slicer, five bar charts, and correlation table](Images/dashboard_page1.png)

**Figure 1. Power BI Executive Overview (Page 1).** Displays 71.89% delay rate, 97.73 min avg delay, 41.19% severe share, 1.50M journeys, Zones slicer, five charts, and correlations. Supports R1–R3. *(Header has a doubled-letter typo to fix on rebuild.)*

## 3. Business Problem and Stakeholders

Without segmented lane reliability metrics, maintenance crews and turnaround buffers get spread evenly across reliable and bottleneck corridors alike.

| Stakeholder | Decision Needed | Primary Deliverable |
|---|---|---|
| Senior Management | Capital allocation across zones and track upgrades | [`00_executive_narrative.md`](docs/00_executive_narrative.md), `11_metric_catalogue_and_roadmap.md` |
| Operations Manager | Which lanes and causes drive most delayed volume | `Lane_Scorecard`, `Zone_Season_Heatmap`, `Exceptions` |
| Zone Managers (ER–NER) | Pre-Monsoon readiness and cautious-ranking train audits | `zone_analysis.csv`, `top_worst_trains.csv`, `pilot_data_plan.md` |
| Analytics & Control Room | Weekly Business Review & `ir_train.csv` ingestion | `WBR_View`, `SQL/01`–`10`, `02_export_zone_season_when_csv_ready.py` |

## 4. Problem-to-Result Tree

```mermaid
flowchart LR
    P["Problem: 71.89% delay rate (28.11% promise reliability; 97.73 min avg)"] --> C1["Cause 1: Top-5 zones & Monsoon weather spikes"]
    P --> C2["Cause 2: Single-track non-electrified diesel routes"]
    P --> C3["Cause 3: Track Congestion & Late Incoming Rake"]
    C1 --> E1["Evidence: ER 89.32% vs SWR 50.22%; Monsoon 92.82%"]
    C2 --> E2["Evidence: Single-track Diesel 87.34% vs Doubled Electric 64.96%"]
    C3 --> E3["Evidence: 241,693 Congestion + 162,183 Late Rake = 37.45%"]
    E1 --> A1["Action R1: Pre-Monsoon readiness in Top-5 zones"]
    E2 --> A2["Action R2: Prioritise track-doubling & electrification"]
    E3 --> A3["Action R3/R5: Turnaround buffers + cautious train audits"]
    A1 --> R1["Expected Result (est.): 31,395 delays avoided (50% gap), 4w / 1 season"]
    A2 --> R2["Expected Result (est.): 8,865 delays avoided (50% gap), 4w / 1 season"]
    A3 --> R3["Expected Result (est.): 80,775 delays avoided (20% cut), 4w / 12w"]
```

*How to read this diagram: Follow left-to-right from the overall delay problem through its causes, verified evidence, actions, and estimated Base results. Estimates are projections from this simulated dataset and stated assumptions, not real results.*

## 5. Why These Tools

| Tool | What I Used It For | Why This Tool (with Data Size) | What It Cannot Do Here |
|---|---|---|---|
| **Python & DuckDB** | Full 1.5M-row audit, 8 SQL queries, cautious ranking | 1.5M rows (337 MB) exceed Excel's 1,048,576-row limit | `SQL/01`–`10` need `ir_train.csv` to re-run |
| **Excel** | `Railway_Delay_Workbook.xlsx` (21 sheets, what-if, Weekly Business Review) | Holds aggregated tables for operations managers with live formulas | Cannot hold raw 1.5M-row `ir_train.csv` |
| **Power BI** | Page 1 screenshot (`Images/dashboard_page1.png`) + 7-page specs | Visualises zone, season, cause, and infrastructure cuts interactively | Full `.pbix` file not built/committed yet |

## 6. Key Findings

**Finding 1: Five zones concentrate 37.1% of all network delays.**
- What we found: Eastern (ER, 89.32%), Northern (NR, 87.56%), North Central (NCR, 84.95%), East Central (ECR, 84.77%), and North Eastern (NER, 79.84%) combine for 399,991 delays out of 469,060 runs (**85.28%** vs South Western, SWR, 50.22%).
- Why it matters: Fixing five zones reaches over a third of network delays.
- What to do: R1: Pre-Monsoon readiness in the Top-5 zones.
- How sure: High (~93,000+ runs per zone).

**Finding 2: Monsoon drives the sharpest seasonal spike.**
- What we found: Monsoon (500,798 runs, one-third of traffic) hits **92.82%** delayed (126.68 min avg) vs Summer 48.56% (65.11 min), with Flooding / Waterlogging causing 19.37% of delays.
- Why it matters: Weather peaks overwhelm schedules if drainage and congestion buffers wait until June.
- What to do: R1: Launch pre-Monsoon drainage and congestion checks before June.
- How sure: High (500,798 Monsoon runs).

**Finding 3: Single-track diesel routes lag doubled electric by 22.38 points.**
- What we found: Single-track non-electrified diesel routes (79,220 runs) run **87.34%** delayed vs 64.96% on doubled electric (799,209 runs).
- Why it matters: Infrastructure upgrades offer the widest physical-corridor reliability gap.
- What to do: R2: Prioritise track-doubling and electrification upgrades.
- How sure: High on volume; observational association across corridors.

**Finding 4: Track Congestion and Late Incoming Rake drive 37.45% of delays.**
- What we found: `primary_delay_cause` has one recorded cause per delayed run: Track Congestion (241,693, 22.41%, 134.70 min avg) and Late Incoming Rake (162,183, 15.04%, 144.95 min avg) combine for **37.45%** of delays.
- Why it matters: Over a third of delays link to dispatch coordination and turnaround rather than weather.
- What to do: R3: Target dispatch congestion and rake turnaround hotspots.
- How sure: High (403,876 delayed runs).

**Finding 5: Time-of-day is flat, and a cautious ranking fixes 100%-tie rankings.**
- What we found: Hourly delay spans only 70.88% to 74.65%, whereas Train 11821 (ER, 42 runs, **91.62%** cautious score, the 95% Wilson lower bound) breaks a 20-train 100% small-sample tie.
- Why it matters: Re-timing departure hours wastes effort, while raw rankings chase small samples.
- What to do: R4: Skip hourly rescheduling; R5: Inspect trains using the cautious ranking.
- How sure: High on time-of-day; Medium on Train 11821 (42 runs).

## 7. Recommendations and What Happens If We Follow Them

*First sign* means 4 weeks of corridor tracking; *confirmed* means 1 full season compared against the same season in prior years. **Estimates overlap across journeys and must not be added together.** Full cards live in [`docs/08_recommendation_impact_plan.md`](docs/08_recommendation_impact_plan.md).

**R1: Pre-Monsoon readiness in Top-5 zones (ER, NR, NCR, ECR, NER).**
- What to do: Zone & Operations Managers pre-position drainage/congestion buffers before June.
- Why: 399,991 delayed of 469,060 runs (85.28% vs exact 71.8886% network avg).
- If we follow it, we expect (estimate): 15,698 / 31,395 / 47,093 delayed journeys avoided (approx. 2.1M / 4.2M / 6.3M delay-min; Monsoon-specific estimate pending `ir_train.csv`).
- First sign after: 4 weeks. We can be sure after: 1 full season vs prior year.
- How we will check: Pilot corridor delay rate vs adjacent control divisions.

**R2: Prioritise track-doubling & electrification on single-track diesel.**
- What to do: Capital Planning targets single-track diesel segments.
- Why: 79,220 runs at 87.34% vs 64.96% doubled electric (22.38-pt gap).
- If we follow it, we expect (estimate): 4,432 / 8,865 / 13,297 delayed journeys avoided (79,220 x 22.38% x 25/50/75%; delay-min pending `ir_train.csv`).
- First sign after: 4 weeks post-commissioning. We can be sure after: 1 full season.
- How we will check: Before/after seasonal comparison vs peer diesel corridors.

**R3: Target Track Congestion (22.4%) & Late Incoming Rake (15.0%) hotspots.**
- What to do: Scheduling & Rake Operations add spare turnaround rakes and slot discipline.
- Why: 403,876 delayed runs (37.45% of all delays).
- If we follow it, we expect (estimate): 40,388 / 80,775 / 121,163 delayed journeys avoided (5.6M / 11.2M / 16.8M delay-min at 10/20/30%).
- First sign after: 4 weeks. We can be sure after: 12 weeks or 1 full season.
- How we will check: Congestion + Late Rake share vs baseline (56.1M min).

*Enablers and later steps:* R4 deprioritise hourly departure tweaks; R5 inspect trains in cautious-ranking order starting with Train 11821 (ER).

```mermaid
timeline
    title Railway Pilot Validation Timeline (Pre-Monsoon Plan)
    Week 0 : Launch pre-Monsoon checklists & turnaround buffers
    Week 4 : First sign on corridor delay rate (R1, R3)
    Week 12 : Confirmation horizon for R3 operational hotspots
    Full Season : Confirmed vs prior-year Monsoon (R1) or post-upgrade (R2)
```

## 8. Statistics, Dashboards, and Next Steps

- **Statistics used:** This repo keeps two statistical methods: **a cautious score (the 95% Wilson lower bound)** (Finding 5, R5) and **how closely two things move together (Pearson correlation)** (More findings; worked examples in [`docs/statistical_appendix.md`](docs/statistical_appendix.md)).
- **Built dashboards:** Power BI (Page 1 screenshot `Images/dashboard_page1.png` built; Pages 2–7 planned in [`PowerBI/PAGE_SPEC.md`](PowerBI/PAGE_SPEC.md), no `.pbix` committed); Excel (`Excel/Railway_Delay_Workbook.xlsx`: 21 sheets including `Start_Here`, 4 charts, 12/12 Checks PASS, Zone × Season grid pending `ir_train.csv`). Open `Start_Here` first, then adjust `Impact_Calculator` (`B5` scenario dropdown).
- **Limitations & next steps:** Synthetic 71.89% delay rate; `ir_train.csv` (337 MB) absent so Zone × Season Monsoon heatmap and `SQL/01`–`10` are unexecuted; no money/passenger fields (`delay_minutes` is cost proxy); R1 delay-minutes are approximate (avg delay / delay rate). Next: (1) supply `ir_train.csv` to populate Zone × Season; (2) build Pages 1–7 in Power BI Desktop and fix the Page 1 header typo; (3) run the 30/60/90-day pre-Monsoon pilot.

<details>
<summary>More details: Data and cleaning, more findings, Excel workbook guide, repo map, how to reproduce, and glossary</summary>

### Data and Cleaning
- **Source & size:** 1,500,000 simulated journeys (45 columns, Jan 2018–Dec 2024), zero nulls and zero duplicates verified in Python. Aggregated tables in `Data/` come directly from saved notebook outputs while `ir_train.csv` (337 MB) is absent.
- **Key fields & network model:** **Lane** = `zone` (16 zones) or `zone x train_type`; **Promise** = `is_delayed` = 0 (0–14 min) vs `is_delayed` = 1 (>=37 min in data); **Promise Reliability %** = 100% - Delay Rate % (28.11% baseline); `delay_minutes` acts as the **cost-to-serve proxy** (no money or passenger counts exist); `primary_delay_cause` records one cause per delayed run; `late_incoming_rake` is a separate 0/1 flag; `wilson_lower_bound_pct` ranks trains safely.

### More Findings
- Short (<300km) trips run 79.44% delayed vs 65.46% (>1200km); strongest linear correlations with `delay_minutes` are `season_severity_score` (+0.379), `route_historical_ontime_pct` (-0.374), and `zone_congestion_index` (+0.227).

### Excel Workbook Guide (`Excel/Railway_Delay_Workbook.xlsx`)
| Group | Sheets |
|---|---|
| **Read first** | `Start_Here`, `README_Guide`, `Executive_Dashboard`, `Insights` |
| **Analysis** | `Analysis`, `Zone_Season_Heatmap` (pending `ir_train.csv`) |
| **Decision tools** | `Impact_Calculator`, `Lane_Scorecard`, `WBR_View`, `Exceptions`, `Pilot_Scorecard` |
| **Data and checks** | `Checks` (12/12 PASS), `Data_Notes`, `Data_KPIs`, `Data_Zones`, `Data_Seasons`, `Data_Trains`, `Data_Causes`, `Data_Infra`, `Data_Distance`, `Data_Top_Trains` |

### Repo Map and How to Reproduce
- **Structure:** `Data/` (10 notebook CSVs, `recommendations_impact_summary.csv`, `wbr_metrics_baseline.csv`) | `SQL/` (`railway_delay_analysis.sql`, `01`–`10` pending CSV, `README.md`) | `Python/` (`Indian_Railway_Delay_Analysis.ipynb`, `01`–`04`, `verify_numbers.py`) | `Excel/` (`Railway_Delay_Workbook.xlsx`) | `PowerBI/` (specs only) | `Documentation/` (DOCX/PDF reports) | `docs/` (`00`–`11`, `dive_deep_log.md`, `pilot_data_plan.md`, `statistical_appendix.md`, `interview_kit.md`) | `Images/` (`dashboard_page1.png`).
- **Reproduce:** `pip install -r requirements.txt` -> `python Python/01_extract_notebook_tables.py` -> `python Python/03_build_railway_impact_data.py` -> `python Python/verify_numbers.py` (21/21 PASS, 2 SKIP).

### Glossary
- **Lane:** Zone or corridor.
- **Promise Reliability %:** 100% - Delay Rate %.
- **Cost-to-serve proxy:** `delay_minutes`.
- **Wilson lower bound:** Cautious score penalising small journey counts.
- **CAPEX:** Capital Expenditure.
- **PSR:** Permanent Speed Restriction.
- **SQL / CSV:** Structured Query Language / Comma-Separated Values.
- **ER / NR / NCR / ECR / NER / SWR:** Eastern, Northern, North Central, East Central, North Eastern, South Western Railway.

</details>
