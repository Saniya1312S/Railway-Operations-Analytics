# 10. Assumptions and Decision Log — Railway Operations Analytics

---

## 1. Data & Analytical Decisions

| ID | Decision | Alternative Considered | Reason for Choice | Status |
|---|---|---|---|---|
| **D1** | Worked strictly from the `10` verified tables printed in `Indian_Railway_Delay_Analysis.ipynb` (`Data/*.csv`) while `ir_train.csv` is absent. | Invent or approximate `Zone x Season` numbers | Truth rule: never fabricate data. Built `02_export_zone_season_when_csv_ready.py` for instant refresh once CSV is provided. | Enforced in `Excel/` & `docs/` |
| **D2** | Loaded aggregated tables into `Excel/Railway_Delay_Workbook.xlsx` rather than raw journeys. | Load `1.5M` row CSV into Excel | `1,500,000` rows exceeds Excel's `1,048,576`-row limit. | Documented in `Data_Notes` |
| **D3** | Ranked worst train × zone pairs by **95% Wilson lower bound** (`HAVING COUNT(*) >= 20`) instead of raw delay percentage. | Sort by raw `delay_rate_pct` | Raw percentage tied all Top-20 rows at `100.0%` on tiny samples (`<= 42` journeys). | Verified in SQL Q8 & `top_worst_trains.csv` |
| **D4** | Expressed all impact estimates strictly in **delayed journeys** and **delay-minutes avoided**. | Estimate monetary loss or passenger-hours | No ticket revenue, operating cost, or passenger counts exist in the dataset. | Enforced in `08` & `Impact_Calculator` |
| **D5** | Kept `is_delayed` threshold definition verified (`<= 14` min = on time; `>= 37` min = delayed in data) and reported both all-journey (`97.73`) and delayed-only (`133.21`) mean delay. | Report all-journey mean only | Separates frequency (`71.89%`) from conditional severity (`133.21` min). | Verified in Notebook cell 15 & 28 |
| **D6** | Reported exact Section 12 correlation numbers (`+0.379`, `-0.374`, `+0.227`) in README and `statistical_appendix.md`, logging the Section 14 rounded text (`±0.40`, `+0.26`) in `CHANGES.md`. | Edit notebook markdown outputs | Truth rule: do not alter existing notebook outputs; document the rounding discrepancy transparently. | Logged in `CHANGES.md` |

---

## 2. Business Assumptions (To Be Validated)

| ID | Assumption | Default Used | Why Needed | How to Validate |
|---|---|---|---|---|
| **A1** | Synthetic dataset realism | `71.89%` delay rate treated as simulation pattern | Demonstrates methodology, not real Indian Railways punctuality. | Labelled prominently across all docs. |
| **A2** | Gap-closure shares (`R1` Top-5 zones, `R2` Infra) | `25% / 50% / 75%` gap closure | Standard scenario range without overclaiming 100% parity. | 4-week corridor pilot -> 1-season YoY comparison. |
| **A3** | Operational cause reduction (`R3` Congestion + Late Rake) | `10% / 20% / 30%` reduction | Dataset logs one primary cause per journey; secondary drivers are hidden. | Junction slot & spare-rake pilot over 12 weeks. |
| **A4** | Implied avg delay per delayed journey in Top-5 zones (`R1`) | `zone_avg_delay / zone_delay_rate` | Approximates delayed-only mean delay per zone from `zone_analysis.csv` until `ir_train.csv` provides exact per-zone delayed averages. | Exact figure computed when `ir_train.csv` is supplied. |

Delay rate uses the exact ratio delayed journeys / total journeys (71.8886%), not the rounded 71.89%.
