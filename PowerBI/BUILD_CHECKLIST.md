# Power BI Desktop Build Checklist — Railway Operations Analytics

Because no `.pbix` file is committed in this repo (only `Images/dashboard_page1.png` exists), follow this checklist in Power BI Desktop.

## Step 1: Supply `ir_train.csv` (for Monsoon Heatmap)
- [ ] Place `ir_train.csv` in the repo root (or `Data/`) and run:
  `python Python/02_export_zone_season_when_csv_ready.py`
  This creates `Data/zone_season_analysis.csv` and `Data/infra_avg_delay_supplement.csv`.

## Step 2: Load Tables & Build Measures
- [ ] Open Power BI Desktop and load all CSVs from `Data/` (`kpi_summary.csv`, `zone_analysis.csv`, `season_analysis.csv`, `train_type_analysis.csv`, `time_analysis.csv`, `delay_cause_analysis.csv`, `infra_analysis.csv`, `distance_analysis.csv`, `top_worst_trains.csv`, `correlation_analysis.csv`, `recommendations_impact_summary.csv`, `wbr_metrics_baseline.csv`, plus `zone_season_analysis.csv`).
- [ ] Relate `top_worst_trains[zone_abbr]` and `zone_season_analysis[zone_abbr]` -> `zone_analysis[zone_abbr]`.
- [ ] Create all DAX measures listed in [`DATA_MODEL_AND_DAX.md`](DATA_MODEL_AND_DAX.md).

## Step 3: Build & Polish Pages 1–7
- [ ] **Page 1 (`Executive Overview`):** Verify cards read `71.89%`, `97.73 min`, `41.19%`, `1.50M` (`1,500,000`).
- [ ] **Pages 2–4:** Build Operational, Root-Cause, and Management Insights. On Page 4, rename title to `"Top Worst-Performing Trains"`, widen `wilson_lower_bound_pct`, and sort by `rnk` ascending (fixing the polish item noted in `IR_Project_Report.pdf`).
- [ ] **Pages 5–7:** Build `Monsoon Readiness Heatmap`, `Recommendations & Impact`, and `WBR View` per [`PAGE_SPEC.md`](PAGE_SPEC.md).
- [ ] Save `PowerBI/Railway_Delay_Dashboard.pbix` and export screenshots (`Images/dashboard_page1.png` through `Images/dashboard_page7.png`).
