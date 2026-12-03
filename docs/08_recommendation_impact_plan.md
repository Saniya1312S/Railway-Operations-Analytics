# 08. Recommendation Impact and Timeline Plan

> **Truth notice:** All impact numbers below are **projected, estimates based on stated assumptions**, computed by [`Python/03_build_railway_impact_data.py`](../Python/03_build_railway_impact_data.py) from the verified tables in `Data/` (`1,500,000` simulated journeys, `1,078,329` delayed). Because no cost, revenue, or passenger counts exist, `delay_minutes` serves as the cost-to-serve proxy and impacts are expressed strictly in **delayed journeys** and **delay-minutes avoided**. **Estimates overlap across journeys and must not be added together.**
>
> **Pending `ir_train.csv` & Cause / Formula notes:**
> - **Monsoon-specific estimate pending `ir_train.csv`:** `Zone x Season` (`zone_season_analysis.csv`) is not in the saved notebook outputs, so `R1` uses the verified all-season top-5 zone baseline (`ER`, `NR`, `NCR`, `ECR`, `NER`).
> - **R1 delay-minutes are approximate:** `zone_analysis.csv` reports all-journey `avg_delay_minutes`, and notebook cell 15 shows non-delayed journeys carry `0–14` minutes (not zero). Thus `avg_delay_minutes / delay_rate` is an approximate per-delayed-journey multiplier until `ir_train.csv` supplies exact per-zone delayed-only means.
> - **R3 causes are mutually exclusive:** Each delayed journey in `primary_delay_cause` has **one recorded cause** (`14` causes sum to `1,078,329 = 100.00%`), and `late_incoming_rake` (the binary `0/1` flag) is a separate column from `primary_delay_cause = 'Late Incoming Rake'`. `delay_cause_analysis.csv` (`WHERE is_delayed = 1`) already reports exact delayed-only mean minutes (`134.70` and `144.95`).

---

## Summary Table

| ID | Recommendation & Owner | Baseline (Verified Data) | Low / Base / High Estimate | First Signal / Confirm |
|---|---|---|---|---|
| **R1** | Zone & Monsoon readiness plan for Top-5 zones `ER, NR, NCR, ECR, NER` (Zone + Ops Mgrs) | `469,060` journeys, `399,991` delayed (`85.28%` vs `71.8886%` exact avg); Monsoon overall `92.82%` | `15,698 / 31,395 / 47,093` delayed journeys avoided (`2.1M / 4.2M / 6.3M` delay-min, approximate), **estimate** *(Zone×Monsoon pending `ir_train.csv`)* | `4` weeks / `1 full season` vs prior year |
| **R2** | Prioritise track-doubling & electrification on single-track Diesel routes (Capital Planning) | `79,220` journeys at `87.34%` vs `64.96%` on doubled Electric (`22.38`-pt gap) | `4,432 / 8,865 / 13,297` delayed journeys avoided (`25/50/75%` gap), **estimate** *(delay-min pending `ir_train.csv`)* | `4` weeks / `1 full season` post-upgrade |
| **R3** | Target `Track Congestion` (`22.4%`) & `Late Incoming Rake` (`15.0%`) hotspots (Scheduling & Rake Ops) | `403,876` delayed journeys (`37.45%` of all delays; `56.1M` delay-min) | `40,388 / 80,775 / 121,163` delayed journeys avoided (`5.6M / 11.2M / 16.8M` delay-min, `10/20/30%`), **estimate** | `4` weeks / `12` weeks or `1 full season` |
| **R4** | Deprioritise time-of-day departure re-timing (Scheduling Team) | `70.88%` (Evening) to `74.65%` (Late Night) — narrow `3.77`-pt spread | Avoids wasted schedule changes; redirects effort to `R1` & `R3` | Immediate planning shift |
| **R5** | Conduct physical inspections using Wilson 95% lower-bound train rank (Field Ops) | Train `11821` (`ER`, `42` journeys, `100%` raw -> `91.62%` Wilson LB) | Eliminates chasing tied small samples (`<=42` runs) | `4` weeks (first 20 trains inspected) |

---

## Detailed Recommendation Cards

### Card R1: Monsoon Readiness & Root-Cause Plan in Top-5 High-Delay Zones (`ER`, `NR`, `NCR`, `ECR`, `NER`)

| Field | Detail |
|---|---|
| **Recommendation** | Operations Manager and Zone Managers pre-position drainage/maintenance crews and congestion buffers ahead of Monsoon in `ER`, `NR`, `NCR`, `ECR`, and `NER`. |
| **Problem it solves** | Findings 1 & 2: Top 5 zones (`ER` `89.32%`, `NR` `87.56%`, `NCR` `84.95%`, `ECR` `84.77%`, `NER` `79.84%`) represent `469,060` journeys and `399,991` delayed journeys (`85.28%` combined vs `71.89%` network average), while Monsoon drives `92.82%` network delay (`500,798` journeys) and `Flooding / Waterlogging` causes `19.37%` of all delays. |
| **Lever** | Pre-Monsoon drainage/track readiness checklists and targeted congestion buffers in the top 5 zones before June onset. |
| **Projected impact (Low / Base / High)** | Closing `25% / 50% / 75%` of the all-season gap to the `71.8886%` exact network average (`1,078,329 / 1,500,000`) across the top 5 zones (`399,991` delayed out of `469,060` journeys = `85.28%`):<br>- **Low (25%):** `15,698` delayed journeys avoided (`1.46%` of network delays), `~2,115,523` delay-minutes avoided (approximate), **estimate**.<br>- **Base (50%):** `31,395` delayed journeys avoided (`2.91%`), `~4,231,046` delay-minutes avoided (approximate), **estimate**.<br>- **High (75%):** `47,093` delayed journeys avoided (`4.37%`), `~6,346,570` delay-minutes avoided (approximate), **estimate**.<br>*(Monsoon-specific Zone × Season top-5 calculation vs `92.82%` Monsoon average will populate via `Python/02_export_zone_season_when_csv_ready.py` once `ir_train.csv` is supplied.)*<br><br>**Sensitivity check (separate from main gap-closure estimate — uniform 10% / 20% / 30% cut on `399,991` Top-5 delayed journeys):** `39,999` (10%) / `79,998` (20%) / `119,997` (30%) delayed journeys avoided, **estimate**. |
| **How the estimate is calculated** | `SUM over top 5 zones [ max(0, zone_delayed - zone_journeys x 71.89%) ] x gap_closure (25% / 50% / 75%)`, multiplied by each zone's implied delay per delayed journey (`avg_delay_minutes / delay_rate`). |
| **Assumptions** | - Zone counts and delay rates (`zone_analysis.csv`) *(from the data)*.<br>- `25% / 50% / 75%` gap closure achievable *(assumption, to be validated)*.<br>- Synthetic dataset warning: numbers reflect simulation scale, not live Indian Railways. |
| **Time to first signal** | `4` weeks (`~28` days of weekly pilot route delay tracking after Monsoon readiness launch). |
| **Time to confirm** | `1 full season` (~`12–16` weeks of Monsoon) compared against the same season in prior years (`2018–2024` baseline) because seasonal severity (`r = +0.379`) dominates month-to-month noise. |
| **Input metric (leading)** | Pre-Monsoon readiness & drainage checklist completion % in `ER`, `NR`, `NCR`, `ECR`, `NER` (`>= 95%` target prior to June). |
| **Output metric (lagging)** | Zone delay rate % (`85.28%` top-5 baseline) and average delay minutes (`107.4–120.5` min). |
| **How to validate** | Pilot readiness playbook on selected `ER` and `NR` corridors timed to Monsoon onset; compare weekly delay rate for `4` weeks (signal) and full Monsoon YoY difference-in-differences vs adjacent control divisions (confirm). Stop rule: added schedule padding increases downstream turnaround clashes. |
| **Main risk** | Zone differences may stem from unmeasured local geography rather than dispatch controllable factors; mitigate with a controlled corridor pilot first. |

---

### Card R2: Infrastructure Review for Single-Track Non-Electrified Diesel Corridors

| Field | Detail |
|---|---|
| **Recommendation** | Capital Planning prioritises track-doubling and electrification projects on single-track non-electrified Diesel routes (`track_doubled = 0, is_electrified = 0`). |
| **Problem it solves** | Finding 3 (`infra_analysis.csv`): Single-track non-electrified Diesel journeys (`79,220`) experience an `87.34%` delay rate versus `64.96%` on double-track electrified routes (`799,209` journeys)—a `22.38`-percentage-point gap. |
| **Lever** | Target civil doubling and 25kV AC electrification CAPEX toward single-track Diesel segments. |
| **Projected impact (Low / Base / High)** | Closing `25% / 50% / 75%` of the `22.38`-pt gap across `79,220` single-track Diesel journeys:<br>- **Low (25%):** `4,432` delayed journeys avoided (`0.41%` of network delays), **estimate**.<br>- **Base (50%):** `8,865` delayed journeys avoided (`0.82%`), **estimate**.<br>- **High (75%):** `13,297` delayed journeys avoided (`1.23%`), **estimate**.<br>*(Delay-minutes avoided requires `ir_train.csv` because `infra_analysis.csv` in notebook output omits `avg_delay_minutes`.)* |
| **How the estimate is calculated** | `Single-track Diesel journeys (79,220) x (87.34% - 64.96%) x gap_closure (25% / 50% / 75%)`. |
| **Assumptions** | - Infrastructure journey counts and rates (`infra_analysis.csv`) *(from the data)*.<br>- Cross-sectional gap partly reflects route density/terrain *(association, not controlled experiment; to be validated post-commissioning)*. |
| **Time to first signal** | `4` weeks post-commissioning of upgraded corridor segment. |
| **Time to confirm** | `1 full season` (comparing pre- vs post-upgrade performance in matching seasons). |
| **Input metric (leading)** | Share of single-track Diesel route-km under active doubling/electrification milestone completion. |
| **Output metric (lagging)** | Corridor delay rate % (`87.34%` baseline). |
| **How to validate** | Before/after comparison on newly doubled/electrified corridor matched against non-upgraded single-track Diesel peer corridors across matching seasons. |
| **Main risk** | Construction itself causes `Track Maintenance / PSR` delays (`12.96%` of delays) during rollout; mitigate with phased night-block scheduling. |

---

### Card R3: Track Congestion & Late Incoming Rake Hotspots

| Field | Detail |
|---|---|
| **Recommendation** | Scheduling and Rake Operations teams target turnaround discipline and junction dispatch on `Track Congestion` and `Late Incoming Rake` hotspots. |
| **Problem it solves** | Finding 4 (`delay_cause_analysis.csv`): `Track Congestion` (`241,693` delayed journeys, `22.41%`, `134.70` avg min) and `Late Incoming Rake` (`162,183`, `15.04%`, `144.95` avg min) are the top two non-weather causes, driving `37.45%` of all delayed journeys (`403,876` delays; `~56.1M` delay-minutes). |
| **Lever** | Increase terminal rake turnaround buffer / spare rake staging and clear bottleneck junction slot conflicts. |
| **Projected impact (Low / Base / High)** | Reducing these two operational causes by `10% / 20% / 30%`:<br>- **Low (10%):** `40,388` delayed journeys (`3.75%`) and `5,606,447` delay-minutes avoided, **estimate**.<br>- **Base (20%):** `80,775` delayed journeys (`7.49%`) and `11,212,895` delay-minutes avoided, **estimate**.<br>- **High (30%):** `121,163` delayed journeys (`11.24%`) and `16,819,342` delay-minutes avoided, **estimate**. |
| **How the estimate is calculated** | `(241,693 + 162,183) x reduction_share (10% / 20% / 30%)`; delay-minutes = `((241,693 x 134.70) + (162,183 x 144.95)) x reduction_share`. |
| **Assumptions** | - Cause counts and average delay minutes (`delay_cause_analysis.csv`) *(from the data)*.<br>- `10% / 20% / 30%` operational reduction *(assumption, to be validated; conservative because dataset records one primary cause per journey)*. |
| **Time to first signal** | `4` weeks of weekly turnaround & congestion tracking on pilot corridors. |
| **Time to confirm** | `12` weeks (or `1 full season` if overlapping Monsoon/Winter). |
| **Input metric (leading)** | On-time incoming rake dispatch % (`>= 85%` target) and junction slot adherence %. |
| **Output metric (lagging)** | Share of delays attributed to `Track Congestion` + `Late Incoming Rake` (`37.45%` baseline) and severe delay share (`41.19%`). |
| **How to validate** | Pilot dedicated spare-rake staging on top `ER`/`NR`/`NCR` Mail/Express corridors for `4–12` weeks. Stop rule: spare-rake holding reduces active fleet availability below schedule minimum. |
| **Main risk** | Single-cause labeling hides secondary triggers (`Late Incoming Rake` may originate from upstream weather); mitigate by auditing origin-to-destination turnaround logs. |

---

### Cards R4–R5: Scheduling Discipline & Confidence-Aware Inspection

- **R4 (Deprioritise time-of-day rescheduling — Scheduling Team):** Departure time-of-day buckets vary by only `3.77` percentage points (`70.88%` Evening to `74.65%` Late Night), so shifting departure hours will not materially fix network delays compared with `R1`–`R3`.
- **R5 (Wilson-ranked train inspection — Field Ops):** Start physical route/rake inspections with Train `11821` (`Mail/Express`, `ER`, `42` journeys, `91.62%` Wilson 95% lower bound) and work down `Data/top_worst_trains.csv` rather than raw `100%`-tied small samples (`<= 42` journeys). Confirm initial `20`-train audit completion within `4` weeks.
