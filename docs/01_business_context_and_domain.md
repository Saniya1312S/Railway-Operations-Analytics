# 01. Business Context, Domain Knowledge, KPIs and Stakeholders

> **Simulation note:** This is a portfolio simulation on `1,500,000` synthetic journeys (`ir_train.csv`). Its `71.89%` delay rate demonstrates analytics method and BA reasoning, not real-world Indian Railways performance.

## Business Context
Punctuality drives customer trust, crew/rake scheduling, and network capacity across a `16`-zone rail network. Journey-level records alone cannot show operations leaders where delays concentrate across zones, seasons, service classes, and track infrastructure.

## Domain Glossary
| Term | Plain Meaning |
|---|---|
| **Zone (`zone_abbr`)** | One of `16` regional operating divisions (`ER`, `NR`, `NCR`, `SWR`, etc.) |
| **Rake** | Full set of coaches/wagons forming a train (`late_incoming_rake` flag) |
| **PSR** | Permanent Speed Restriction — fixed slow-down section on track |
| **HDN Route** | High-Density Network heavily trafficked rail corridor |
| **Track Doubling** | Two parallel tracks (`track_doubled = 1`) vs single line (`0`) |
| **Traction Type** | Locomotive power: `Electric (25kV AC)`, `Diesel`, or `Dual` |
| **Delay Rate %** | Share of journeys delayed `>= 15` minutes (`is_delayed = 1`, `71.89%` here) |
| **Severe Delay Share %** | Share of all journeys delayed `> 120` minutes (`41.19%` here) |

## Headline KPIs (from `Data/kpi_summary.csv`)
| KPI | Formula | Value |
|---|---|---:|
| Total Journeys | `COUNT(*)` | `1,500,000` |
| Delayed Journeys | `SUM(is_delayed)` | `1,078,329` |
| Delay Rate % | `Delayed / Total * 100` | `71.89%` |
| On-Time % | `100 - Delay Rate %` | `28.11%` |
| Avg Delay (All Journeys) | `AVG(delay_minutes)` | `97.73 min` |
| Avg Delay (Delayed Only) | `AVG(delay_minutes where is_delayed=1)` | `133.21 min` |
| Median Delay (Delayed Only) | `MEDIAN(delay_minutes where is_delayed=1)` | `127.0 min` |
| Severe Delay Share % | `% where delay_minutes > 120` | `41.19%` |

## Stakeholders
| Stakeholder | Interest | Primary Artifact |
|---|---|---|
| **Senior Management** | Network delay exposure & capital priorities | `00_executive_narrative.md`, Executive Dashboard |
| **Operations Manager** | Zone, train-type, and cause bottlenecks | `Zone_Season_Heatmap`, `Analysis` |
| **Zone Managers (`ER`/`NR`/`NCR`)** | Own zone's rank, delayed volume, and Monsoon readiness | `zone_analysis.csv`, Wilson Top-20 train list |
| **Scheduling & Rake Team** | Seasonal buffers and turnaround bottlenecks | `season_analysis.csv`, `delay_cause_analysis.csv` |
| **Analytics / BI Team** | Reproducibility, Wilson ranking, and pending CSV ingestion | `SQL/railway_delay_analysis.sql`, `verify_numbers.py` |
