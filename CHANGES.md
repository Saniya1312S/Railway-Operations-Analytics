# Changes Log — Business Analyst Upgrade (`Railway-Operations-Analytics`)

## 1. GitHub About & Topics (Paste in Repo Settings)
- **About:** `On-Time Network: reliability, delay root-cause and Wilson confidence ranking analytics on 1.5M simulated rail journeys using Python, DuckDB SQL and Excel; Power BI page specs included.`
- **Topics:** `business-analytics`, `operations-analytics`, `duckdb`, `sql-pipeline`, `excel-dashboard`
- **Kaggle source link placeholder:** *(No Kaggle dataset URL was in the original repo; paste the exact Kaggle URL here if you want to link it publicly: `https://www.kaggle.com/datasets/<placeholder>`)*

---

## 2. Corrections & Verification Table

| Item | File | Old Text / Value | New Text / Value | Why |
|---|---|---|---|---|
| **Monsoon claim (`R1`)** | `README.md`, `00`, `08`, `Excel` `Impact_Calculator` | All-season Top-5 estimate | Explicitly labelled **"Monsoon-specific estimate pending `ir_train.csv`"** | `zone_season_analysis.csv` cannot be computed without `ir_train.csv` |
| **Overlapping causes (`R3`)** | `README.md`, `08`, `interview_kit.md` | `22.41%` Congestion + `15.04%` Late Rake | Verified from Notebook cell 11 & 40: `primary_delay_cause` has **1 recorded cause per delayed journey** (`14` causes = `1,078,329` = `100%`), and `late_incoming_rake` (`0/1` flag) is a separate column | Prevents false overlap claim |
| **Delay-minutes formula (`R1` vs `R3`)** | `08`, `Excel` `Impact_Calculator` | `R1` delay-minutes | Labelled **"approximate"** (`avg_delay / delay_rate`; non-delayed runs carry `0–14` min); `R3` uses exact delayed-only means (`134.70` & `144.95`) | Notebook cell 15 shows `Max delay when is_delayed=0: 14` |
| **Non-additive estimates** | `README.md`, `00`, `08`, `Excel` | Individual R1–R3 | Added `"estimates overlap and must not be added together"` | R1, R2, R3 overlap across journeys |
| **Top-5 zone list** | `Data/zone_analysis.csv`, `08` | `ER, NR, NCR, ECR, NER` | **Checked, no change** (`89.32%, 87.56%, 84.95%, 84.77%, 79.84%`) | Confirmed against Notebook cell 32 |
| **Public wording & title** | `README.md`, `00`, `interview_kit.md`, Notebook, Excel | Contained company-specific framing & LP labels | Renamed to `"On-Time Network: Reliability and Delay Root-Cause Analytics on 1.5M Simulated Rail Journeys"` + `"Decision this supports: ..."` and removed company-specific labels | Public portfolio alignment |
| **Independent verification** | `Python/verify_numbers.py` | Read `Data/*.csv` | Reads directly from `Python/Indian_Railway_Delay_Analysis.ipynb` saved cell outputs; prints `[SKIP]` for missing `ir_train.csv` | Independent source verification |
| **R1 gap-closure & Top-5 count** | `README.md`, `08_recommendation_impact_plan.md`, `Excel` | `15,698 / 31,395 / 47,093` (`25/50/75%` gap closure to exact `71.8886%` on `399,991` delayed in Top-5) | **Aligned:** `Excel`, `03_build_railway_impact_data.py`, `README`, `00`, `08`, `interview_kit` all use `15,698 / 31,395 / 47,093` (`2,115,523 / 4,231,046 / 6,346,570` approx. delay-min); `10%/20%/30%` sensitivity (`39,999 / 79,998 / 119,997`) in `08` | Matches `zone_analysis.csv` (`399,991 / 469,060`) & exact `1,078,329 / 1,500,000` |
| **R2 (`4,432 / 8,865 / 13,297`)** | `README.md`, `08`, `Excel`, `recommendations_impact_summary.csv` | `79,220 x (87.34% - 64.96%) x 25/50/75%` = `4,432 / 8,865 / 13,297` | **Checked, no change** (matches Excel Base `8,864.72`) | Exact `infra_analysis.csv` gap-closure math |
| **SQL execution & wording** | `README.md`, `SQL/README.md`, `03_build_railway_impact_data.py` | `SQL/01–10` marked `not executed: needs ir_train.csv`; `"reduced"` in `03` comment | **Checked & cleaned:** `8` DuckDB queries ran in notebook; `SQL/01–10` unexecuted (`ir_train.csv` absent); `"reduced"` -> `"avoided"` | Accurate execution scope & wording |
| **Exact delay-rate alignment** | `03_build_railway_impact_data.py`, `recommendations_impact_summary.csv`, `README`, `00`, `08`, `10`, `interview_kit` | Old rounded `71.89%` (`15,696 / 31,392 / 47,088`; `2,115,297 / 4,230,595 / 6,345,892` min) | New exact `71.8886%` (`15,698 / 31,395 / 47,093`; `2,115,523 / 4,231,046 / 6,346,570` min); added exact-ratio line to `10_assumptions_and_decision_log.md`; added captions, guides, and Mermaid notes | Single source of truth matching Excel COM `Impact_Calculator` |

---

## 3. What Was Added / Changed
- **DuckDB SQL Pipeline (`SQL/`):** Added [`SQL/README.md`](SQL/README.md) with Mermaid ETL flow + `01_setup.sql` through `10_data_health.sql` + `99_run_all.sql` (marked `NOT EXECUTED: needs ir_train.csv`). Kept `SQL/railway_delay_analysis.sql` (8 executed DuckDB queries from notebook).
- **Excel (`Excel/Railway_Delay_Workbook.xlsx`):** Added `WBR_View`, `Exceptions`, `Pilot_Scorecard`, and `Lane_Scorecard` (`Promise Reliability % = 100 - Delay Rate %`) alongside `README_Guide`, `Executive_Dashboard`, `Analysis`, `Zone_Season_Heatmap` (`PENDING ir_train.csv`), `Impact_Calculator`, `Insights`, `Checks` (`12/12 PASS`), and `Data_Notes`.
- **BA Docs (`docs/`):** Added `dive_deep_log.md` (`Q8` 100%-tie bug), `pilot_data_plan.md`, and `11_metric_catalogue_and_roadmap.md` (30/60/90-day pre-Monsoon plan); updated `interview_kit.md` with 2-minute script, 3 STAR stories, 5 SQL Q&As, honest limitation, real-world analogy, and Tableau/QuickSight transferability note.

---

## 4. Five Hand-Checkable Numbers

| Number | Source File | One-Line Reproduction | Value |
|---|---|---|---:|
| Total simulated journeys | `Indian_Railway_Delay_Analysis.ipynb` (cell 28) | `df.shape[0]` | `1,500,000` |
| Overall delay rate % | `Indian_Railway_Delay_Analysis.ipynb` (cell 28) | `round(df['is_delayed'].mean()*100, 2)` | `71.89%` |
| `ER` zone delay rate % | `Indian_Railway_Delay_Analysis.ipynb` (cell 32) | `SELECT ROUND(100.0*AVG(is_delayed),2) FROM journeys WHERE zone_abbr='ER';` | `89.32%` |
| `Monsoon` delay rate % | `Indian_Railway_Delay_Analysis.ipynb` (cell 34) | `SELECT ROUND(100.0*AVG(is_delayed),2) FROM journeys WHERE season='Monsoon';` | `92.82%` |
| `Track Congestion` share % | `Indian_Railway_Delay_Analysis.ipynb` (cell 40) | `241693 / 1078329 * 100` | `22.41%` |

---

## 5. Number Mismatches & What Needs `ir_train.csv`
- **Correlation rounding in Notebook Section 14 vs Section 12:** Section 12 (`cell 48`) printed `season_severity_score = +0.378927`, `route_historical_ontime_pct = -0.373800`, `zone_congestion_index = +0.227412`, whereas Section 14 markdown (`cell 51`) rounded to `±0.40` / `+0.26`. Left notebook untouched; used exact Section 12 figures in README & appendix.
- **Pending `ir_train.csv` (`337 MB`):** `Zone x Season` Monsoon Readiness grid (`Data/zone_season_analysis.csv`), Monsoon-specific Top-5 impact, per-infra avg delay minutes (`R2`), and weekly `departure_date` WBR series cannot run until `ir_train.csv` is placed in `Data/`.

---

## 6. What Saniya Must Do Manually
1. **Supply `ir_train.csv` (`337 MB`)** into `Data/` and run `python Python/02_export_zone_season_when_csv_ready.py` (plus `SQL/01`–`10` in DuckDB) to populate `Zone_Season_Heatmap` and Monsoon-specific Top-5 estimates.
2. **Build & Export Power BI Pages:** Follow [`PowerBI/BUILD_CHECKLIST.md`](PowerBI/BUILD_CHECKLIST.md) to build Pages 1–7 (including `Monsoon Readiness Heatmap`, `Recommendations & Impact`, and `WBR View`) and export `Images/dashboard_page2.png`–`dashboard_page7.png`.
3. **(Optional) Re-export PDF/DOCX Report** with the new project title `"On-Time Network: Reliability and Delay Root-Cause Analytics on 1.5M Simulated Rail Journeys"`.

---

## 7. Clarity & Interview-Readiness Upgrade
- Rewrote `README.md` (`124` lines) with a `148`-word 60-Second Project Pitch, 5-level Problem-to-Result Tree, `Why These Tools`, plain-English Findings, 3 Recommendation cards + Timeline, Glossary, and 4-group Excel sheet map.
- Documented **a cautious score (the 95% Wilson lower bound)** and **how closely two things move together (Pearson correlation)** as 1-page Method Cards in `docs/statistical_appendix.md`.
- Added `Start_Here` sheet and 4-group tab colours to `Excel/Railway_Delay_Workbook.xlsx` via Excel COM (`21` sheets, `0` formula errors, `12/12 PASS`).
- **Manual PDF/DOCX note:** `Documentation/IR_Project_Report.*` were left untouched and need manual re-export if updated to the new title.

## 8. Final Polish
- Added `requirements.txt` listing only the packages imported by the runnable Python scripts (`pandas>=2.0`, `openpyxl>=3.1`, plus optional commented notebook packages).
- Rewrote `README.md` (`140` visible lines) with `<details>` collapsible reference blocks, moved `Images/dashboard_page1.png` as the hero image right after `At a Glance`, bolded one main number per finding, and removed backticks from plain numbers/abbreviations.
- Upgraded `docs/statistical_appendix.md` naming and `docs/interview_kit.md` to the full 12-section kit.
- Cleaned wording in `docs/08_recommendation_impact_plan.md` line 19 to `"Avoids wasted schedule changes; redirects effort to R1 & R3"`.

## Manual: re-export
- `Images/dashboard_page1.png`: Fix the title text box on Page 1 in Power BI Desktop (`INDIAN`, not `IINDIAN`) and re-export `Images/dashboard_page1.png` (also widen chart labels so `Flooding / Waterlogg...`, `Passenger Tr...`, `Superfast Ex...`, and `Average of delay_ra...` are not truncated).
- `Documentation/IR_Project_Report.*` (DOCX/PDF): Re-export with the updated project title `"On-Time Network: Reliability and Delay Root-Cause Analytics on 1.5M Simulated Rail Journeys"`.
