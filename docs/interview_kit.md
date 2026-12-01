# Interview Kit — On-Time Network: Reliability and Delay Root-Cause Analytics on 1.5M Simulated Rail Journeys

> **Real-world analogy:** Treating zones and train types like lanes in a transport network and a delay (`is_delayed = 1`) like a broken delivery promise (`promise reliability % = 100% - delay rate %`), with `delay_minutes` acting as the cost-to-serve proxy (analogy on simulated data, not live Indian Railways operations).
>
> **BI tool transferability:** The metric layer, DAX formulas, and page layouts in `PowerBI/` transfer directly to Tableau or QuickSight (this repo implements Excel and Power BI specifications).

---

## 1. Two-Minute Explanation Script (No Notes)

1. **Business problem:** Across `1.5M` simulated journeys (`45` columns, `16` zones), `71.89%` (`1,078,329`) are delayed (`97.73` min avg), yet raw logs offer no lane-level reliability scorecard.
2. **Data & validation:** I audited `1.5M` rows in Python (`0` nulls, `0` duplicates, bimodal delay `<=14` min on time vs `>=37` min delayed), ran `8` DuckDB SQL queries (`SQL/railway_delay_analysis.sql`), and verified all `21` notebook-output figures in `Python/verify_numbers.py` plus `12` Excel `Checks` (`ALL PASS`).
3. **Three key findings:** (1) Five zones (`ER` `89.32%` down to `NER` `79.84%`) far lag `SWR` (`50.22%`), while **Monsoon** spikes to `92.82%` vs Summer `48.56%`; (2) single-track non-electrified diesel routes (`87.34%`) lag doubled electric (`64.96%`), whereas time-of-day is flat (`70.9%–74.7%`); (3) `Track Congestion` (`22.41%`) and `Late Incoming Rake` (`15.04%`) are mutually exclusive primary causes driving `37.45%` of delays.
4. **Recommendation, estimate & pilot:** I proposed a pre-Monsoon pilot in the Top-5 zones (`R1`), congestion/rake turnaround staging (`R3`), CAPEX prioritization on single-track diesel routes (`R2`), and Wilson-ranked train inspections starting with Train `11821` (`R5`). Closing `50%` of the all-season Top-5 gap is estimated to avoid `31,392` delayed journeys (approximate `4.2M` delay-minutes), with a `4`-week corridor signal and `1`-full-season YoY confirmation (Monsoon-specific Top-5 estimate pending `ir_train.csv`).
5. **Next step:** Supply `ir_train.csv` to populate `Zone x Season` (`zone_season_analysis.csv`) and execute the `30/60/90`-day pre-Monsoon launch plan.

---

## 2. Three STAR Stories

### Story A — Dive Deep (Q8 Small-Sample "100%-Tie" Bug)
- **Situation:** Ranking `(train_number, zone_abbr)` pairs (`>= 20` journeys) by raw `delay_rate_pct` returned `20` tied trains all at `100.00%`.
- **Task:** Separate genuine repeat offenders from small-sample statistical noise without hiding real problem trains.
- **Action:** Audited group sizes in `SQL/railway_delay_analysis.sql` (`Q8`)—no pair exceeded `62` journeys—and rewrote the ranking using the **95% Wilson lower confidence bound**.
- **Result (Proposed):** Broke the 20-way tie into `7` confidence tiers, ranking Train `11821` (`Mail/Express`, `ER`, `42` runs, `91.62%` lower bound) #1 for field inspection (`dive_deep_log.md`).

### Story B — Bias for Action (Lane Scorecard, Exceptions & Pre-Monsoon Plan)
- **Situation:** Operations teams lacked a clear launch sequence before Monsoon (`92.82%` delay rate) and risked wasting effort on hourly schedule tweaks (`70.9%–74.7%`).
- **Task:** Build a transport-style lane scorecard and 30/60/90-day pilot plan without inventing missing financial costs.
- **Action:** Built `Lane_Scorecard` (`Promise Reliability % = 100 - Delay Rate %`), `Exceptions` (`>80%` delay), `Pilot_Scorecard`, and `Impact_Calculator` in `Excel/Railway_Delay_Workbook.xlsx` using `delay_minutes` as the cost proxy.
- **Result (Estimated):** Focused effort on `R1` (`15,696 / 31,392 / 47,088` estimated delayed journeys avoided) and `R3` (`40,388 / 80,775 / 121,163`), timed to a `4`-week signal and `1`-season confirmation.

### Story C — Ownership of Data Accuracy (Notebook Truthfulness & Pending CSV Discipline)
- **Situation:** The `337 MB` `ir_train.csv` file is not committed in git, blocking `Zone x Season` recalculation, and Section 14 notebook text rounded correlations differently from Section 12.
- **Task:** Upgrade the repo to BA standards without fabricating a single `Zone x Season` number.
- **Action:** Extracted all `10` verified tables from notebook outputs (`01_extract_notebook_tables.py`), built `02_export_zone_season_when_csv_ready.py`, marked `Zone_Season_Heatmap` cells `PENDING ir_train.csv`, and logged the Section 12 vs Section 14 correlation rounding difference in `CHANGES.md`.
- **Result:** `verify_numbers.py` verifies `21/21` notebook figures directly from `Indian_Railway_Delay_Analysis.ipynb` while explicitly skipping unverified `Zone x Season` checks.

---

## 3. Five Likely SQL Questions (with Repo References)

1. **Q: How did you validate the 1.5M-row ingestion and delay bounds?**
   - **A:** `SQL/03_validate_load.sql` checks `COUNT(*) = 1,500,000`, `COUNT(DISTINCT journey_id) = 1,500,000`, `0` nulls in `is_delayed`, and `delay_minutes` within `0–579`.
2. **Q: How did you join journey facts to zone and season dimensions?**
   - **A:** `SQL/05_build_mart.sql` joins `stg_journeys` to `dim_zone` (`priority_tier`) and `dim_season` (`risk_tier`) to build `rail_mart.fact_journeys`.
3. **Q: Show a window function used for ranking and WBR tracking.**
   - **A:** `SQL/railway_delay_analysis.sql` (`Q1`) uses `RANK() OVER (ORDER BY AVG(is_delayed) DESC)` for zones; `SQL/06_wbr_metrics.sql` uses `LAG(delay_rate_pct, 1)` (WoW), `LAG(..., 52)` (YoY), and a `4`-week trailing average.
4. **Q: How did you prevent small-sample bias in SQL?**
   - **A:** `SQL/railway_delay_analysis.sql` (`Q8`) filters `HAVING COUNT(*) >= 20` and ranks by the 95% Wilson lower bound formula inside a CTE.
5. **Q: How did you verify whether delay causes overlap?**
   - **A:** `SQL/railway_delay_analysis.sql` (`Q5`) groups `primary_delay_cause` (`WHERE is_delayed = 1`), and all 14 causes sum to `1,078,329` (`100.00%`), proving one primary cause per delayed journey.

---

## 4. Resume Bullets & Honest Limitation

- **Resume bullets:**
  - Analyzed `1.5 million` simulated railway journeys (`45` columns) in Python and DuckDB SQL, showing delays concentrate in five zones (`ER` `89.3%` vs `SWR` `50.2%`), Monsoon (`92.8%` vs Summer `48.6%`), and single-track diesel routes (`87.3%` vs `65.0%` doubled electric).
  - Diagnosed and fixed a small-sample `100%`-tie ranking flaw in DuckDB SQL using a `95%` Wilson lower bound, prioritizing Train `11821` (`ER`, `91.62%` lower bound) for physical inspection.
  - Built an aggregated Excel workbook (`Lane_Scorecard`, `WBR_View`, `Exceptions`, `Pilot_Scorecard`, `12` `PASS` checks) and estimated via gap-closure modeling that closing `50%` of the all-season Top-5-zone gap could avoid `31,392` delayed journeys (approximate `4.2M` delay-minutes), validated over a `4`-week signal and `1`-season YoY comparison.
- **Honest limitation:** This is a synthetic/simulated dataset (`71.89%` delay rate) with no cost, revenue, or passenger-count fields and no live pilot run; `ir_train.csv` (`337 MB`) is excluded from git, so `Zone x Season` Monsoon specifics remain pending until the CSV is supplied.
