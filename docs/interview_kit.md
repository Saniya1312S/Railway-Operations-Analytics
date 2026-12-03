# Interview Kit — On-Time Network (Railway Operations Analytics)

> **Truth note:** Synthetic / simulated dataset (`1,500,000` journeys, `1,078,329` delayed = `71.89%`, Jan 2018–Dec 2024). Real railways do not run `71.89%` delayed, and `ir_train.csv` (`337` MB) is excluded from git. Every impact figure is an **estimate / projection**, not a real operational result.

---

## 1. 30-Second and 60-Second Spoken Pitches

- **30-second pitch:** "Across 1.5 million simulated rail journeys, 71.89% are delayed, yet operations lacked a lane-level reliability scorecard. Using Python, DuckDB SQL, and Excel, I found that five zones run 85.28% delayed, Monsoon hits 92.82%, and Track Congestion plus Late Incoming Rake drive 37.45% of delays. I ranked problem trains with a cautious Wilson lower bound to break 100% small-sample ties and sized a pre-Monsoon Top-5 zone plan that avoids an estimated 31,395 delayed journeys at 50% gap closure."
- **60-second pitch:** "Across one and a half million simulated rail journeys, 71.89% are delayed, yet raw logs give operations teams no lane-level reliability scorecard. I analysed the full dataset using Python, DuckDB structured queries, and an aggregated Excel workbook. Two findings drive the plan. First, five high-delay zones and the Monsoon season concentrate a massive share of delays, while Track Congestion and Late Incoming Rake together drive over a third of all delays. Second, raw delay ranking tied twenty small-sample trains at one hundred percent, so I applied a conservative Wilson lower bound to put the highest-confidence problem train first for audit. Closing half the top five zone gap avoids an estimated 31,395 delayed journeys, testable in a four-week corridor pilot and confirmed over one full season, with seasonal zone detail awaiting the raw data file."

---

## 2. Two-Minute Story (No Notes)

1. **Problem:** Out of `1,500,000` simulated journeys (`45` columns, `16` zones), `1,078,329` (`71.8886%`) are delayed (`28.11%` promise reliability; `97.73` min average delay). Without segmented lane metrics, crews and turnaround buffers get spread too thinly.
2. **Approach:** Because `ir_train.csv` (`337` MB) exceeds Excel's `1,048,576`-row limit, the full table was audited in Python and DuckDB (`8` SQL queries in `Indian_Railway_Delay_Analysis.ipynb`), with aggregated CSVs feeding `Excel/Railway_Delay_Workbook.xlsx` (`21` sheets) and Power BI specs.
3. **Key Findings:** Five zones (`ER`, `NR`, `NCR`, `ECR`, `NER`) concentrate `37.1%` of all delays (`85.28%` vs `SWR` `50.22%`). Monsoon hits `92.82%` delayed (`126.68` min avg vs Summer `48.56%`). Single-track diesel (`87.34%`) trails doubled electric (`64.96%`) by `22.38` points. `Track Congestion` (`22.41%`) and `Late Incoming Rake` (`15.04%`) combine for `37.45%` of delays (`403,876` runs). Time-of-day is flat (`70.88%–74.65%`), and a cautious Wilson lower bound broke a `20`-train `100%` tie to rank `Train 11821` (`ER`, `42` runs, `91.62%` LB) #1.
4. **Recommendations:** R1 pre-Monsoon readiness in Top-5 zones (`31,395` Base delayed journeys avoided est., exact rate `1,078,329 / 1,500,000`), R3 congestion + turnaround buffers (`80,775` Base est.), R2 track-doubling CAPEX (`8,865` Base est.), R4 skip hourly departure tweaks, and R5 inspect trains in Wilson order.

---

## 3. Ten-Minute Walkthrough Outline (9 Headings)

1. **Simulation Context & Data Scale** — `1.5M` journeys (`337` MB), why Excel cannot hold raw rows, and using `delay_minutes` as cost-to-serve proxy.
2. **Tool Architecture (DuckDB + Python + Excel + Power BI)** — `8` executed notebook queries, `10` aggregated CSVs, `21`-sheet workbook, Page 1 visual.
3. **Zone Concentration (`ER–NER`)** — `85.28%` vs `50.22%` (`SWR`), representing `37.1%` of all network delays.
4. **Monsoon & Infrastructure Gaps** — Monsoon `92.82%` (`19.37%` Flooding/Waterlogging) and `22.38`-pt Single-Track Diesel gap.
5. **Mutually Exclusive Root Causes (`R3`)** — `primary_delay_cause` (`14` causes = `100%`) vs separate `late_incoming_rake` flag.
6. **Why Hourly Rescheduling Fails (`R4`) & Wilson Train Ranking (`R5`)** — `3.77`-pt hourly spread and breaking `20` `100%` ties.
7. **Correlations & Multi-Factor Reality** — `season_severity_score` (`+0.379`), `route_historical_ontime_pct` (`-0.374`), `zone_congestion_index` (`+0.227`).
8. **Excel Workbook & Power BI Walkthrough** — `Start_Here`, `Impact_Calculator`, `Lane_Scorecard`, `WBR_View`, `Checks` (`12/12` PASS), Page 1 typo note.
9. **Validation Horizon & `ir_train.csv` Pending Items** — `4`-week signal / `1`-season confirm; unlocking `Zone x Season` once CSV is placed in `Data/`.

---

## 4. Concepts in Plain Words (One-Page Quick Reference)

- **Promise Reliability %:** `100% - Delay Rate %` (`28.11%` baseline; `0–14` min counts as on-time, `>=37` min counts as delayed in this simulation).
- **Cost-to-serve proxy:** Using `delay_minutes` to measure operational impact because no ticket revenue, fuel cost, or passenger counts exist.
- **A cautious score (the 95% Wilson lower bound):** Reliability/delay floor that penalises trains with few runs (`3` runs at `100%` drops to `~43.9%`) so `Train 11821` (`42/42` = `91.62%`) rightly ranks #1.
- **How closely two things move together (Pearson correlation):** Number from `-1` to `+1` (`+0.379` for season severity vs delay minutes) showing no single score explains delays alone.
- **Mutually exclusive causes:** Each delayed journey gets one `primary_delay_cause` (`Track Congestion` `22.41%` + `Late Incoming Rake` `15.04%` = `37.45%` without overlap).

---

## 5. Recommendation Summary Table

| ID | Recommendation & Owner | Low / Base / High Estimate (Delayed Journeys Avoided) | First Signal / Confirm |
|---|---|---|---|
| **R1** | Pre-Monsoon readiness in Top-5 zones (Zone + Ops Mgrs) | `15,698 / 31,395 / 47,093` (`~2.1M / 4.2M / 6.3M` delay-min approx.) | `4` weeks / `1` full season |
| **R2** | Track-doubling & electrification on single-track diesel (CAPEX) | `4,432 / 8,865 / 13,297` (`25/50/75%` of `22.38`-pt gap) | `4` weeks / `1` full season |
| **R3** | Congestion & rake turnaround hotspots (Scheduling & Rake Ops) | `40,388 / 80,775 / 121,163` (`5.6M / 11.2M / 16.8M` min, `10/20/30%`) | `4` weeks / `12` weeks or `1` season |
| **R4 / R5** | Deprioritise hourly tweaks; inspect Wilson-ranked trains | Avoids wasted schedule changes; starts at `Train 11821` (`ER`) | Immediate / `4` weeks (`20` trains) |

---

## 6. Tool & Method Questions (DuckDB vs Python vs Excel vs Power BI)

- **Why DuckDB on `1.5M` rows instead of Excel?** Excel caps sheets at `1,048,576` rows; `ir_train.csv` (`1,500,000` rows, `337` MB) overflows Excel, whereas DuckDB runs analytical SQL directly in memory/notebook and exports `10` compact CSVs (`<50` KB) to Excel.
- **Why does `Python/03_build_railway_impact_data.py` use `1,078,329 / 1,500,000` instead of `71.89%`?** Using the exact unrounded ratio (`71.8886%`) keeps CSVs and Excel `Impact_Calculator` (`31,395` Base vs `31,392` rounded) 100% consistent.
- **What stays pending without `ir_train.csv`?** `Zone x Season` (`zone_season_analysis.csv`), exact R1/R2 delayed-only mean minutes, and `SQL/01`–`10` re-execution (`02_export_zone_season_when_csv_ready.py` is ready once the CSV is added).

---

## 7. Code & File Walkthrough

- `Python/01_extract_notebook_tables.py` — Extracts the `10` verified result tables from notebook outputs into `Data/`.
- `Python/02_export_zone_season_when_csv_ready.py` — Ready-to-run script for `Zone x Season` once `Data/ir_train.csv` is supplied.
- `Python/03_build_railway_impact_data.py` — Computes R1–R3 Low/Base/High estimates using the exact `1,078,329 / 1,500,000` rate.
- `Python/04_build_railway_excel.py` & `Excel/Railway_Delay_Workbook.xlsx` — `21` sheets (`Start_Here`, `Impact_Calculator`, `Lane_Scorecard`, `WBR_View`, `Exceptions`, `Pilot_Scorecard`, `Checks` `12/12` PASS).
- `Python/verify_numbers.py` — `21/21` PASS (`2` SKIP when `ir_train.csv` is absent).

---

## 8. Dashboard & Image Walkthrough

- [`Images/dashboard_page1.png`](../Images/dashboard_page1.png) — Power BI Page 1 Executive Overview showing `71.89%` delay rate, `97.73` min avg delay, `41.19%` severe share, `1.50M` journeys, Zones slicer, five bar charts, and Pearson correlations. *Honest note: the top banner has a doubled-letter typo (`IINDIAN`) to fix on rebuild, and Pages 2–7 live in `PowerBI/PAGE_SPEC.md`.*

---

## 9. Ten Likely Interview Q&As (5 Technical + 5 Business)

**Technical**
1. *Why did `R1` switch from `31,392` to `31,395`?* `31,392` used rounded `71.89%`, whereas Excel used exact `1,078,329 / 1,500,000` (`71.8886%`); aligning Python/docs to exact `31,395` keeps all layers identical.
2. *Why are R1 delay-minutes labelled approximate?* `zone_analysis.csv` stores all-journey mean delay (`0–14` min exists on non-delayed journeys too), so dividing by delay rate is approximate until `ir_train.csv` gives delayed-only zone means.
3. *Are `primary_delay_cause` and `late_incoming_rake` the same field?* No—`primary_delay_cause` assigns one exclusive cause per delayed run (`14` causes sum to `100%`), while `late_incoming_rake` is a separate `0/1` flag.
4. *How did you break the `20`-train `100%` tie in SQL Query 8?* Applied the 95% Wilson lower bound formula, ranking `Train 11821` (`ER`, `42/42` delayed, `91.62%` LB) first across `7` distinct tiers.
5. *How do you keep estimates honest when `ir_train.csv` is missing?* `verify_numbers.py` explicitly skips the `2` CSV-dependent checks while verifying all `21` available metrics, and `Zone_Season_Heatmap` is clearly marked pending.

**Business**
6. *Why focus on Top-5 zones instead of nationwide blanket fixes?* Five of `16` zones (`ER`, `NR`, `NCR`, `ECR`, `NER`) hold `37.1%` of all delays (`85.28%` vs `SWR` `50.22%`), giving much higher leverage per crew deployed.
7. *Why not re-time departure hours to fix delays?* Hourly delay varies only `3.77` points (`70.88%` Evening to `74.65%` Late Night), so hourly rescheduling wastes effort (`R4`).
8. *Can you add R1 (`31,395`), R2 (`8,865`), and R3 (`80,775`) together?* No—a single delayed journey can be in `ER` (R1), on single-track diesel (R2), and caused by `Track Congestion` (R3), so estimates overlap.
9. *Why separate R2 (CAPEX) from R1 and R3 (Ops)?* Pre-Monsoon drainage and rake turnaround (`R1`/`R3`) can be tested in `4` weeks, whereas track-doubling and electrification (`R2`) require multi-quarter capital planning.
10. *What real-world caveat must you state upfront?* `71.89%` is synthetic simulation data—never cite it as official Indian Railways performance; emphasise transferable analytical design.

---

## 10. Three STAR Stories

1. **Handling `1.5M` Rows Beyond Excel's Limit:** *Situation:* `ir_train.csv` (`1,500,000` rows, `337` MB) exceeds Excel's `1,048,576`-row ceiling. *Task:* Deliver manager-ready scorecards without losing full-dataset accuracy. *Action:* Audited all `1.5M` rows in DuckDB/Python and exported `10` verified summary tables into `Excel/Railway_Delay_Workbook.xlsx` (`21` sheets, `Start_Here` + `Impact_Calculator`). *Result:* Managers slice zone, cause, and scenario assumptions in Excel with `12/12` `Checks` PASS.
2. **Breaking a `20`-Way `100%` Tie with Wilson Lower Bound (`R5`):** *Situation:* Raw delay sorting tied `20` trains at `100%` delayed, risking wasted inspections on `3`-run anomalies. *Task:* Create a trustworthy inspection priority list. *Action:* Implemented 95% Wilson lower-bound scoring in SQL Query 8 and Python. *Result:* Separated the `20` ties into `7` confidence tiers, placing `Train 11821` (`ER`, `42` runs, `91.62%` LB) #1 for field audit.
3. **Eliminating Rounding Drift Between Python, Excel, and Docs:** *Situation:* Docs initially used rounded `71.89%` (`31,392` Base R1) while Excel computed `31,395` from `1,078,329 / 1,500,000`. *Task:* Enforce a single source of truth. *Action:* Updated `03_build_railway_impact_data.py` to derive rates from exact counts, regenerated CSVs, and verified via Excel COM and `verify_numbers.py`. *Result:* `100%` numeric agreement across CSVs, `Excel`, `README`, `08`, and `interview_kit.md`.

---

## 11. Numbers to Memorise (8 Numbers)

1. **`1,500,000`** simulated journeys (`1,078,329` delayed = **`71.89%`**)
2. **`97.73`** min average delay (`41.19%` severe)
3. **`85.28%`** Top-5 zone delay rate (`399,991 / 469,060`, vs `SWR` `50.22%`)
4. **`92.82%`** Monsoon delay rate (`500,798` runs, vs Summer `48.56%`)
5. **`22.38`-pt** Single-track Diesel (`87.34%`) vs Doubled Electric (`64.96%`) gap
6. **`37.45%`** of delays from `Track Congestion` (`22.41%`) + `Late Incoming Rake` (`15.04%`)
7. **`91.62%`** Wilson LB on `Train 11821` (`ER`, `42/42` delayed)
8. **`31,395`** Base R1 delayed journeys avoided (estimate, `50%` gap closure)

---

## 12. Honest Weak Spots & BI Transfer Line

- **Honest weak spots:** Synthetic `71.89%` delay rate; `ir_train.csv` (`337` MB) absent so `Zone x Season` grid and `SQL/01`–`10` are unexecuted; Page 1 Power BI screenshot has `IINDIAN` header typo and Pages 2–7 exist as specs only.
- **Tableau / QuickSight transfer line:** "All `10` summary tables in `Data/` (`zone_analysis.csv`, `season_analysis.csv`, `delay_cause_analysis.csv`, `infrastructure_analysis.csv`) are pre-aggregated star tables, so rebuilding the Power BI specs in Tableau or QuickSight only requires binding those CSVs to the same KPI cards and filters."
