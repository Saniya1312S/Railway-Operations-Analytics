# Changes Log — Business Analyst Upgrade (`Railway-Operations-Analytics`)

## 1. What Was Changed

### Phase 0 Accuracy Fixes
- **`README.md`:** Fixed repository structure tree to list both `Documentation/IR_Project_Report.docx` and `Documentation/IR_Project_Report.pdf`, plus all newly added `Data/`, `SQL/`, `Excel/`, `PowerBI/`, and `docs/` artifacts. Removed emojis from headings and highlighted the synthetic-data caveat (`71.89%` delay rate is simulated, not real Indian Railways performance).

### Business Analyst Upgrade (Sections 4, 5, 7C)
- **`Data/` (extracted by `Python/01_extract_notebook_tables.py`):** Saved the `10` verified aggregated CSV tables already printed in `Python/Indian_Railway_Delay_Analysis.ipynb` (`kpi_summary.csv`, `zone_analysis.csv`, `season_analysis.csv`, `train_type_analysis.csv`, `time_analysis.csv`, `delay_cause_analysis.csv`, `infra_analysis.csv`, `distance_analysis.csv`, `top_worst_trains.csv`, `correlation_analysis.csv`), all summing cleanly to `1,500,000` journeys and `1,078,329` delayed journeys. Also generated `recommendations_impact_summary.csv` and `wbr_metrics_baseline.csv` via `Python/03_build_railway_impact_data.py`.
- **`SQL/railway_delay_analysis.sql`:** Extracted the `8` DuckDB SQL queries verbatim from Notebook Section 11 with a one-line business question comment above each query.
- **`Excel/Railway_Delay_Workbook.xlsx` (built by `Python/04_build_railway_excel.py`):** Built strictly from the aggregated CSVs in `Data/` (since `1.5M` rows exceeds Excel's `1,048,576`-row limit). Includes `README_Guide`, `Executive_Dashboard` (5 KPI cards + 4 charts), `Analysis`, **`Zone_Season_Heatmap`** (all-season priority matrix with conditional formatting + `Zone x Season` grid template pending `ir_train.csv`), `Impact_Calculator` (delayed journeys & delay-minutes avoided), `Insights`, `Checks` (12 formula tests, all `PASS`), and `Data_Notes`.
- **`Python/02_export_zone_season_when_csv_ready.py`:** Added ready-to-run script to export `Data/zone_season_analysis.csv` and `Data/infra_avg_delay_supplement.csv` as soon as `ir_train.csv` is supplied.
- **`Python/verify_numbers.py`:** Added automated verification script checking 27 headline figures against `Data/*.csv` (`27/27 PASS`).
- **`docs/`:** Created full BA documentation suite (`00_executive_narrative.md`, `01`–`05`, `08_recommendation_impact_plan.md`, `09_metrics_and_wbr_view.md`, `10_assumptions_and_decision_log.md`, `statistical_appendix.md`, `interview_kit.md`).
- **`PowerBI/`:** Created `DATA_MODEL_AND_DAX.md`, `PAGE_SPEC.md` (including `Monsoon Readiness Heatmap`, `Recommendations and Impact`, and `WBR View`), and `BUILD_CHECKLIST.md`.
- **`README.md`:** Rebuilt with Table of Contents, 5-line Executive Summary, Mermaid Business Problem Tree, Top 6 findings in `Insight / So what / Action / Confidence` format, Impact & Timeline table, existing `Images/dashboard_page1.png`, and honest limitations.

---

## 2. Number Mismatches / Verification Notes
- **Correlation rounding in Notebook Section 14 vs Section 12:** Notebook Section 12 (`correlation_analysis`, cell 48) printed `season_severity_score = +0.378927`, `route_historical_ontime_pct = -0.373800`, and `zone_congestion_index = +0.227412` (accurately summarized as `~±0.38` in `IR_Project_Report.docx`). Notebook Section 14 markdown text (cell 51) rounded/cited `±0.40`, `+0.26`, and `late_incoming_rake (+0.25)` (note: `late_incoming_rake` is not in the Section 12 12-feature table). Left the notebook untouched per truth rules and used the exact Section 12 printed figures in `README.md` and `docs/statistical_appendix.md`.
- **All 27 headline KPIs and table sums reconcile (`27/27 PASS`).**

---

## 3. What Could Not Be Fixed Autonomously (Needs `ir_train.csv` or Power BI Desktop)
1. **Missing `ir_train.csv` (`337.2 MB`):**
   - `Data/zone_season_analysis.csv` (`16 zones x 6 seasons` cross-tabulation) could not be computed without `ir_train.csv`, so the **`Zone x Season` Monsoon Readiness Heatmap** grid in `Excel/Railway_Delay_Workbook.xlsx` and the **Monsoon-specific Top-5 Zone impact calculation** (`25% / 50% / 75%` gap closure to the `92.82%` Monsoon average) are marked **`PENDING ir_train.csv`** (R1 currently uses the verified all-season Top-5 Zone figures from `zone_analysis.csv`).
   - `Data/infra_avg_delay_supplement.csv` (per-infrastructure average delay minutes) also needs `ir_train.csv`, so R2 expresses impact in **delayed journeys avoided** (`4,432 / 8,865 / 13,297`) with delay-minutes marked `PENDING ir_train.csv`.
2. **Power BI `.pbix` & Page Screenshots:** No `.pbix` file is committed in this repo and Power BI Desktop cannot run headlessly. Only `Images/dashboard_page1.png` exists; Pages 2–7 need to be built/exported in Desktop.

---

## 4. What Saniya Must Do Manually
1. **Supply `ir_train.csv` and populate Monsoon Zone × Season tables:**
   - Place `ir_train.csv` in the repo root (or `Data/`) and run:
     `python Python/02_export_zone_season_when_csv_ready.py`
   - Then update the `Zone_Season_Heatmap` grid and Monsoon-specific top-5 impact block in `Excel/Railway_Delay_Workbook.xlsx` (and `R1` in `docs/08_recommendation_impact_plan.md` / `README.md`).
2. **Build & Export Power BI Pages:** Follow [`PowerBI/BUILD_CHECKLIST.md`](PowerBI/BUILD_CHECKLIST.md) in Power BI Desktop to build/polish Pages 1–7 (including `Monsoon Readiness Heatmap`, `Recommendations & Impact`, and `WBR View`), fix the Page 4 sort/title item, save the `.pbix`, and export screenshots (`Images/dashboard_page2.png` through `dashboard_page7.png`).
