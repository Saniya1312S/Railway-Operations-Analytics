# 02. BRD-Lite, Functional Requirements and User Stories

> Portfolio simulation on `1,500,000` synthetic journeys (`ir_train.csv`).

## 1. Business Requirement Document (BRD-lite)

| Item | Detail |
|---|---|
| Project | Indian Railways Operations Delay Analytics |
| Requested by (assumed) | Senior Operations Management & Zone Leadership |
| Business problem | Journey-level logs (`1.5M` rows) lack aggregated visibility by zone, season, train class, infrastructure, and cause. |
| Goal | A reproducible Python -> DuckDB SQL -> Excel / Power BI decision framework ranking zones, causes, and seasonal readiness. |
| In scope | `1,500,000` simulated journeys (Jan 2018–Dec 2024), `8` DuckDB queries, Excel aggregated workbook, Power BI specs, BA docs |
| Out of scope | Ticket revenue, operating cost, passenger counts, monetary ROI, causal inference |
| Constraints | Synthetic data (`71.89%` delay rate); `ir_train.csv` (`337 MB`) excluded from git; `Zone x Season` table pending CSV |

## 2. Functional Requirements

| ID | Requirement | Priority | Delivery Status |
|---|---|---|---|
| **FR-1** | Headline KPIs (`1.5M`, `71.89%`, `97.73 min`, `41.19%` severe) match across Notebook, Excel, and Power BI | Must | Delivered (`Data/kpi_summary.csv`, `Excel/Railway_Delay_Workbook.xlsx`) |
| **FR-2** | Rank all `16` zones by delay rate and delayed volume | Must | Delivered (`zone_analysis.csv`, `Zone_Season_Heatmap`) |
| **FR-3** | Compare seasons (`Monsoon` vs `Summer`), train segments, time of day, causes, and infrastructure | Must | Delivered (`Data/*.csv`, `SQL/railway_delay_analysis.sql`) |
| **FR-4** | Rank worst train × zone combinations using Wilson 95% lower bound (`n >= 20`) | Should | Delivered (`top_worst_trains.csv`) |
| **FR-5** | Zone × Season Monsoon Readiness Heatmap | Must | Structure & conditional formatting delivered; data cells pending `ir_train.csv` |
| **FR-6** | Automated Checks sheet verifying all aggregated sums = `1,500,000` / `1,078,329` | Must | Delivered (`Checks` sheet, 12 tests) |

## 3. User Stories & Acceptance Criteria

| ID | User Story | Acceptance Criteria |
|---|---|---|
| **US-1** | As an **Operations Manager**, I want zones ranked by delay rate and delayed volume, so that big high-delay zones (`ER`, `NR`, `NCR`) are prioritised first. | `Zone_Season_Heatmap` ranks all 16 zones and computes excess delayed journeys vs `71.89%`. |
| **US-2** | As a **Scheduling Lead**, I want seasonal and time-of-day comparisons, so that I focus buffers on Monsoon (`92.82%`) rather than hourly rescheduling (`70.9%–74.7%`). | `season_analysis` and `time_analysis` tables appear side by side in `Analysis` and Power BI spec. |
| **US-3** | As a **Field Ops Manager**, I want small-sample train noise filtered out, so that inspections start with statistically reliable problem trains. | `top_worst_trains` sorts by `wilson_lower_bound_pct`, ranking Train `11821` (`ER`, `42` journeys, `91.62%` LB) #1. |
| **US-4** | As an **Analyst**, I want automated proof that aggregated CSVs match the notebook. | `Excel/Railway_Delay_Workbook.xlsx` `Checks` shows `ALL PASS` and `verify_numbers.py` passes all checks. |
