# 05. Dashboard Wireframe and Reading Guide

1. **Existing Power BI Screenshot:** [`Images/dashboard_page1.png`](../Images/dashboard_page1.png) shows the executive overview built from the notebook's `outputs/` CSVs (`71.89%` delay rate, `97.73` avg delay min, `41.19%` severe delay share, `1.50M` journeys).
2. **Excel Workbook (`Excel/Railway_Delay_Workbook.xlsx`):** Built strictly from the 10 verified aggregated tables in `Data/`:
   - `Executive_Dashboard`: 5 live KPI cards + 4 charts (Zone, Season, Top Causes, Infrastructure).
   - `Zone_Season_Heatmap`: All-season zone priority table with conditional formatting + `Zone x Season` Monsoon Readiness grid (`PENDING ir_train.csv`).
   - `Impact_Calculator`: Low / Base / High dropdown computing delayed journeys & delay-minutes avoided for `R1`, `R2`, `R3`.
   - `Checks`: 12 automated tests verifying all sums match `1,500,000` journeys and `1,078,329` delayed journeys.
3. **Power BI Planned Extensions:** Full DAX and 6-page spec (including `Monsoon Readiness Heatmap`, `Recommendations & Impact`, and `WBR View`) live in [`PowerBI/PAGE_SPEC.md`](../PowerBI/PAGE_SPEC.md).
