# 04. Risk Register and Stakeholder Matrix

## Risk Register

| ID | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| **R-1** | Synthetic dataset (`71.89%` delay rate) mistaken for official Indian Railways performance | High | High | Prominent `"synthetic/simulated"` notice in README, Executive Narrative, Excel `Data_Notes`, and interview pitch. |
| **R-2** | Missing `ir_train.csv` blocks `Zone x Season` cross-tab (`zone_season_analysis.csv`) and infra avg delay minutes | High | Medium | Extracted all 10 verified tables from notebook outputs; built `02_export_zone_season_when_csv_ready.py` and flagged `PENDING ir_train.csv` cells honestly without inventing numbers. |
| **R-3** | Stakeholders treat operational associations (`87.34%` vs `64.96%`) as proven causation | Medium | High | Explicit association wording; recommendations designed as 4-week pilot + full-season year-over-year validation. |
| **R-4** | Small-sample train ranking bias (`20` tied `100%`-delayed trains) | High | Medium | Replaced raw % sort with Wilson 95% lower bound (`SQL Q8`), documented in `statistical_appendix.md`. |
| **R-5** | Excel row limit (`1,048,576`) exceeded by `1,500,000`-row CSV | High | Low | `Excel/Railway_Delay_Workbook.xlsx` loads aggregated CSVs only (`Data/`), documented in `Data_Notes`. |
| **R-6** | No cost, revenue, or passenger counts | High | Medium | Express all impacts strictly in **delayed journeys** and **delay-minutes avoided**, never money or passenger-hours. |

## Stakeholder Matrix

| Stakeholder | Influence | Interest | How to Engage |
|---|---|---|---|
| **Senior Management** | High | High | One-page Executive Narrative (`00`), KPI summary, capital infra priority (`R2`). |
| **Operations Manager** | High | High | Manage closely; Zone × Season Monsoon Readiness & top causes (`R1`, `R3`). |
| **Zone Managers (`ER`/`NR`/`NCR`/`ECR`/`NER`)** | Medium | High | Weekly WBR input checklists & Wilson Top-20 train list (`R1`, `R5`). |
| **Scheduling & Rake Team** | Medium | Medium | Seasonal Monsoon buffers vs flat time-of-day (`R3`, `R4`). |
| **Analytics / BI Team** | Low | High | Supply `ir_train.csv`, verify DuckDB SQL & Excel `Checks` (`12/12 PASS`). |
