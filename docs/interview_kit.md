# Interview Kit — Railway Operations Delay Analytics

> Prepared for Amazon-style Business Analyst interviews (Working Backwards, Dive Deep, Earn Trust, Input vs Output Metrics).

---

## 1. 30-Second Pitch

> "I analyzed `1.5 million` simulated Indian Railway journeys across `16` zones using Python, DuckDB SQL, Excel, and Power BI. Delays (`71.89%` in this synthetic dataset) concentrate in specific zones (`ER` `89.3%` vs `SWR` `50.2%`), Monsoon (`92.8%` vs Summer `48.6%`), single-track non-electrified diesel routes (`87.3%` vs `65.0%` doubled electric), and two operational causes—Track Congestion (`22.4%`) and Late Incoming Rake (`15.0%`)—while time-of-day is flat (`70.9%–74.7%`). I also caught a small-sample tie bug in my worst-train ranking and fixed it with a Wilson 95% lower bound. I estimated that closing half the delay gap in the top 5 zones could avoid ~`31,392` delayed journeys (`~4.2M` delay-minutes), validated via a `4`-week signal and `1`-season YoY comparison."

---

## 2. Two-Minute Story (STAR Format)

- **Situation:** Operations teams had `1.5` million journey logs (`45` columns) across `16` railway zones (`2018–2024`) with no aggregated view showing where delays concentrate or which zones and causes warrant priority review.
- **Task:** Build a repeatable pipeline from raw journey logs to executive KPIs, SQL segmentations, and prioritized recommendations without fabricating missing financial or passenger data.
- **Action:**
  1. Audited `1.5M` rows in Python (zero nulls, zero duplicates, bimodal delay distribution `<=14` min on time vs `>=37` min delayed) and ran `8` DuckDB SQL queries directly inside the notebook (`SQL/railway_delay_analysis.sql`).
  2. Caught a ranking bug in SQL `Q8`: sorting train × zone pairs by raw delay rate returned `20` tied `100%`-delayed trains (`<= 42` journeys each). Rewrote `Q8` using a `95%` Wilson lower bound, surfacing Train `11821` (`ER`, `42` runs, `91.62%` lower bound) as the most statistically defensible inspection start.
  3. Built an aggregated Excel workbook (`Excel/Railway_Delay_Workbook.xlsx` with `12/12` automated checks), Power BI dashboard (`Images/dashboard_page1.png`) plus full 6-page specs, and gap-closure estimates strictly in delayed journeys and delay-minutes.
- **Result (Estimated):** Showed that time-of-day rescheduling (`70.9%–74.7%`) is a low-yield lever, whereas targeting Top-5 zones (`ER`, `NR`, `NCR`, `ECR`, `NER`), single-track diesel bottlenecks (`87.34%`), and Congestion + Late Incoming Rake (`37.45%` of delays) drives the largest estimated savings (`31,392` delayed journeys / `4.2M` delay-minutes in `R1` Base, and `80,775` journeys / `11.2M` delay-minutes at `20%` reduction in `R3`), validated over a `4`-week weekly tracking signal and `1`-full-season comparison against prior years.

---

## 3. Five Likely Follow-Up Questions & Model Answers

1. **Q: A `71.89%` delay rate is wildly higher than real Indian Railways. Is this real data?**
   - **A:** No—it is a synthetic/simulated `1.5M`-row dataset, and I explicitly state that in the README, Executive Narrative, Excel `Data_Notes`, and report. The project demonstrates how to audit `1.5M` rows, write analytical SQL, catch small-sample ranking bugs, and structure operational priorities.
2. **Q: Why didn't you calculate monetary savings or passenger-hours lost?**
   - **A:** Because the dataset has no ticket price, operating cost, or passenger headcount columns. Inventing cost-per-minute assumptions would violate Earn Trust, so every impact card expresses savings strictly in **delayed journeys** and **delay-minutes avoided**.
3. **Q: Tell me about the Query 8 ranking bug and how you fixed it.**
   - **A:** Initially, `Q8` sorted `(train_number, zone_abbr)` by raw `delay_rate_pct` (`>= 20` journeys) and all Top 20 trains tied at `100.0%` because every group has `<= 62` journeys. Ranking on the `95%` Wilson lower bound rewards both high delay rate and larger sample size, breaking the tie cleanly so Train `11821` (`42` journeys, `91.62%` LB) ranks #1.
4. **Q: Why does confirmation take "one full season" instead of 14 days?**
   - **A:** Seasonality is the strongest categorical driver (`Monsoon` `92.82%` vs `Summer` `48.56%`; `season_severity_score` $r = +0.379$). Comparing Monsoon week 1 against Summer is invalid; you get a directional operational signal in `4` weeks on pilot corridors, and confirm by comparing a full season against the same season in prior years.
5. **Q: Why did you load aggregated tables into Excel instead of the 1.5M-row CSV?**
   - **A:** Excel's hard grid limit is `1,048,576` rows, so `1,500,000` rows cannot fit in a worksheet. Exporting the aggregated DuckDB tables keeps Excel fast, formula-driven, and auditable (`12/12` `Checks` pass), while DuckDB handles the `1.5M`-row heavy lifting.

---

## 4. What Went Wrong / What I Would Do Differently

1. **Source CSV excluded from repo:** `ir_train.csv` (`337 MB`) was not committed, so the `Zone x Season` Monsoon cross-tab could not be re-queried later without the file. In future big-data projects, I will always commit the full set of small aggregated `Data/*.csv` summaries (including `zone_season_analysis.csv`) alongside the notebook.
2. **Section 14 correlation rounding:** Notebook Section 14 text rounded correlations (`±0.40`, `+0.26`) slightly differently from Section 12's exact output (`+0.379`, `-0.374`, `+0.227`); I logged that discrepancy in `CHANGES.md` and used the exact Section 12 figures everywhere.
3. **Power BI polish item caught in report:** The Management Insights page had `wilson_lower_bound_pct` clipped on the right and sorted by `train_number` in the initial export; documented in `PowerBI/BUILD_CHECKLIST.md`.

---

## 5. Resume Bullets (Estimation & Pilot Framing)

- Analyzed `1.5 million` simulated railway journeys (`45` columns) in Python and DuckDB SQL, showing delays concentrate in specific zones (`ER` `89.3%` vs `SWR` `50.2%`), Monsoon (`92.8%` vs Summer `48.6%`), and single-track diesel routes (`87.3%` vs `65.0%` doubled electric).
- Diagnosed and fixed a small-sample `100%`-tie ranking flaw in DuckDB SQL using a `95%` Wilson lower bound, prioritizing Train `11821` (`ER`, `91.62%` lower bound) for physical inspection.
- Built an aggregated Excel workbook (`12` automated reconciliation checks) and estimated via gap-closure modeling that closing `50%` of the top-5-zone gap could avoid ~`31,392` delayed journeys (`~4.2M` delay-minutes), validated over a `4`-week signal and `1`-season YoY comparison.

---

## 6. Amazon Leadership Principles Mapping

1. **Dive Deep:** Caught and fixed the `Q8` small-sample `100%`-tie bug with Wilson lower-bound scoring, and verified `is_delayed` derivation (`<= 14` min on time vs `>= 37` min delayed) directly in data checks.
2. **Earn Trust:** Refused to present the `71.89%` simulated rate as real Indian Railways data, refused to invent monetary ROI without cost fields, and refused to fabricate `Zone x Season` numbers when `ir_train.csv` was missing.
3. **Insist on the Highest Standards:** Engineered a `1.5M`-row DuckDB SQL -> aggregated Excel (`12` `PASS` checks) -> Power BI spec workflow so every downstream number reconciles to `1,500,000` journeys and `1,078,329` delays.
