# Dive Deep Log — On-Time Network

Real analytical flaw uncovered and resolved inside `Python/Indian_Railway_Delay_Analysis.ipynb` (Section 11, Query 8).

---

## Issue: Small-Sample "100%-Tie" Bug in Train × Zone Ranking

| Stage | Detail |
|---|---|
| **Symptom** | Sorting `(train_number, zone_abbr)` pairs (`>= 20` journeys) by raw `delay_rate_pct` returned `20` tied trains all sitting at `100.00%`. |
| **Check** | Inspected group sample sizes in `SQL/railway_delay_analysis.sql` (`Q8`): no `(train_number, zone_abbr)` pair has more than `62` journeys, so small samples (`20–42` runs) hit `100%` by chance easily. |
| **Root cause** | Raw percentage ignores sample size uncertainty, letting tiny groups dominate operational inspection queues. |
| **Fix** | Replaced raw-rate sorting with the **95% Wilson lower confidence bound** (`wilson_lower_bound_pct`), breaking the 20-way tie into `7` distinct confidence scores and ranking Train `11821` (`Mail/Express`, `ER`, `42` journeys, `91.62%` lower bound) #1. |
| **Prevention** | Enforce `Small-Sample Flag` (`< 1,000` journeys) in `Lane_Scorecard` and require Wilson lower-bound sorting on Power BI Page 4 (`PowerBI/BUILD_CHECKLIST.md`). |
