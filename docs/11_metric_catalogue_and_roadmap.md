# 11. Metric & Dimension Catalogue, Data Roadmap, and 30/60/90-Day Plan

## 1. Metric & Dimension Catalogue

| Item | Kind | Formula / Grain | Source | Owner |
|---|---|---|---|---|
| `Delay Rate %` | Metric (Output) | `AVG(is_delayed) * 100` (`is_delayed = 1` means `>= 37` min in data; `<= 14` min is on time) | `Data/kpi_summary.csv` | Operations Manager |
| `Promise Reliability %` | Metric (Output) | `100% - Delay Rate %` (`28.11%` network baseline) | `Lane_Scorecard` | Operations Manager |
| `Avg Delay Minutes (Cost Proxy)` | Metric (Output) | `AVG(delay_minutes)` (`97.73` all; `133.21` delayed only) | `Data/kpi_summary.csv` | Operations Manager |
| `Zone Lane` (`zone_abbr`) | Dimension | `16` regional divisions (`ER` to `SWR`) | `dim_zone` | Zone Managers |
| `Season` | Dimension | `Monsoon`, `Winter/Fog`, `Post-Monsoon`, `Pre-Monsoon`, `Autumn`, `Summer` | `dim_season` | Scheduling Team |

---

## 2. Data Roadmap (Now vs Later)

| Now (Supported by Extracted Notebook Tables) | Later (Requires `ir_train.csv` or New Telemetry) |
|---|---|
| Zone, season, train-type, cause, infra, distance scorecards | **`Zone x Season` Monsoon Readiness matrix** (needs `ir_train.csv`) |
| Wilson 95% lower-bound train ranking (`SQL Q8`) | **Weekly WoW & YoY WBR series** (`departure_date` in `ir_train.csv`) |
| Gap-closure impact in delayed journeys & delay-minutes | **Ticket revenue, operating cost & passenger counts** (true ROI) |

---

## 3. 30 / 60 / 90-Day Launch Plan (Pre-Monsoon Window)

| Phase | Milestones | Owner | Dependencies | Key Risk |
|---|---|---|---|---|
| **Days 1–30** | Supply `ir_train.csv` to populate `Zone x Season` Monsoon heatmap; launch `ER`/`NR`/`NCR` Wilson Top-20 train inspections (`Train 11821` first); deploy `WBR_View` & `Exceptions`. | Analytics + ER/NR Field Ops | `ir_train.csv` upload; Ops Control Room sign-off | Field teams overwhelmed if raw `100%` ties used instead of Wilson LB |
| **Days 31–60** | Complete pre-Monsoon drainage & crew readiness (`>= 95%`) in Top-5 zones (`R1`); start spare-rake turnaround staging on `Track Congestion` & `Late Incoming Rake` hotspots (`R3`). | Zone Managers + Scheduling | Maintenance crew availability | `Track Maintenance / PSR` (`12.96%`) blocks adding temporary delays |
| **Days 61–90 (Monsoon Launch)** | Review `4`-week corridor pilot signal; hold formal pre-Monsoon readiness gate prior to June onset; track full-season YoY vs `2018–2024` baseline. | Senior Management + Ops Mgr | Weekly control-room telemetry | Seasonal severity swings masking operational gains without YoY control |
