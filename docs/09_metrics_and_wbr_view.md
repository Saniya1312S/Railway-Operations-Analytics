# 09. Metrics Dictionary and Weekly Business Review (WBR) View

> Grounded in `Data/kpi_summary.csv`, `Data/zone_analysis.csv`, and `Data/wbr_metrics_baseline.csv` (`1,500,000` simulated journeys).

---

## 1. Metric Dictionary

| Metric Name | Type | Formula | Source | Owner | Refresh |
|---|---|---|---|---|---|
| **Network Delay Rate %** | Output | `SUM(is_delayed) / COUNT(*) * 100` | `kpi_summary.csv` / SQL Q1 | Operations Manager | Weekly (WBR) |
| **Average Delay Minutes (All Journeys)** | Output | `AVG(delay_minutes)` | `kpi_summary.csv` (`97.73` min) | Operations Manager | Weekly (WBR) |
| **Severe Delay Share (>120 min) %** | Output | `COUNT(delay_minutes > 120) / COUNT(*) * 100` | `kpi_summary.csv` (`41.19%`) | Senior Management | Weekly (WBR) |
| **Top-5 Zone Delay Rate %** | Output | `SUM(delayed in ER,NR,NCR,ECR,NER) / SUM(journeys in top 5) * 100` | `zone_analysis.csv` (`85.28%`) | Zone Managers | Weekly (WBR) |
| **Monsoon Pre-Positioning Readiness %** | Input | `Completed drainage & crew checklists / Scheduled Monsoon stations * 100` | Operations Checklist (To-Be) | Zone Managers & Maintenance | Weekly (pre-Monsoon) |
| **Rake Turnaround On-Time Dispatch %** | Input | `Originating departures with non-late incoming rake / Total departures * 100` | `late_incoming_rake` telemetry | Scheduling & Rake Team | Weekly (WBR) |
| **Wilson Top-20 Train Inspections Completed %** | Input | `Inspected priority trains / Top 20 Wilson-ranked pairs * 100` | `top_worst_trains.csv` / Field log | ER / NR / NCR Field Ops | Weekly (WBR) |

---

## 2. Weekly Business Review (WBR) Layout

| Metric Type | Metric Name | Simulation Baseline | Target Direction | Green | Amber | Red |
|---|---|---:|---|---|---|---|
| **Input** | Monsoon Pre-Positioning Readiness % | `0.0%` *(To-Be)* | Up | `>= 95.0%` | `85.0% – 94.9%` | `< 85.0%` |
| **Input** | Rake Turnaround On-Time Dispatch % | `0.0%` *(To-Be)* | Up | `>= 85.0%` | `75.0% – 84.9%` | `< 75.0%` |
| **Input** | Wilson Top-20 Inspections Completed % | `0.0%` *(To-Be)* | Up | `>= 90.0%` | `70.0% – 89.9%` | `< 70.0%` |
| **Output** | Network Delay Rate % | `71.89%` | Down | `<= 68.0%` | `68.1% – 75.0%` | `> 75.0%` |
| **Output** | Avg Delay Minutes (All Journeys) | `97.73` | Down | `<= 90.0` | `90.1 – 105.0` | `> 105.0` |
| **Output** | Severe Delay Share (>120 min) % | `41.19%` | Down | `<= 35.0%` | `35.1% – 45.0%` | `> 45.0%` |
| **Output** | Top-5 Zone Avg Delay Rate % | `85.28%` | Down | `<= 78.0%` | `78.1% – 85.0%` | `> 85.0%` |

*(Note: Season-over-season comparisons must always benchmark against the **same season** in prior years—e.g. Monsoon vs prior Monsoon—rather than Monsoon vs Summer.)*
