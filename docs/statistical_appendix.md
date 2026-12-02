# Statistical Appendix — Railway Operations Delay Analytics

All statistics below come strictly from the saved outputs of [`Python/Indian_Railway_Delay_Analysis.ipynb`](../Python/Indian_Railway_Delay_Analysis.ipynb) (`1,500,000` simulated journeys; `1,078,329` delayed). Full tables live in `Data/*.csv`.

---

## 1. Numeric Feature Correlations with `delay_minutes`

Source: `Data/correlation_analysis.csv` (Notebook Section 12, cell 48)

| Rank | Feature | Pearson Correlation with `delay_minutes` | Plain-English Reading |
|---:|---|---:|---|
| 1 | `season_severity_score` | `+0.379` (`0.378927`) | Higher seasonal severity aligns moderately with longer delays |
| 2 | `route_historical_ontime_pct` | `-0.374` (`-0.373800`) | Historically punctual routes stay less delayed |
| 3 | `zone_congestion_index` | `+0.227` (`0.227412`) | Congested zones show moderately longer delays |
| 4 | `zone_fog_index` | `+0.152` (`0.151642`) | Mild positive association with fog-prone zones |
| 5 | `distance_km` | `-0.131` (`-0.131248`) | Longer routes show slightly shorter delays (express priority) |
| 6 | `fog_risk_score` | `+0.088` (`0.087749`) | Weak positive correlation |
| 7 | `loco_age_years` | `+0.066` (`0.065923`) | Very weak correlation |
| 8 | `scheduled_travel_hours` | `-0.052` (`-0.051656`) | Negligible |
| 9 | `coach_age_years` | `+0.036` (`0.036470`) | Negligible |
| 10 | `psr_count` | `+0.017` (`0.016963`) | Negligible |
| 11 | `maintenance_score` | `-0.006` (`-0.005834`) | No linear link |
| 12 | `seat_utilisation_pct` | `+0.0003` (`0.000255`) | No linear link |

*(Note: Notebook Section 14 text rounded correlations to `±0.40` and `+0.26`; Section 12 exact printed values are reported above.)*

---

## 2. Wilson 95% Lower-Confidence-Bound Ranking (SQL Q8)

Source: `Data/top_worst_trains.csv` (Notebook Section 11 Q8, cell 46)

- **The small-sample bug:** Every `(train_number, zone_abbr)` pair in the dataset has at most `62` journeys (`HAVING COUNT(*) >= 20`). Sorting by raw `delay_rate_pct` returned `20` tied trains at `100.0%`.
- **The statistical fix:** Rank by the 95% Wilson lower bound:
  $$\text{LB}_{95} = \frac{\hat{p} + \frac{z^2}{2n} - z\sqrt{\frac{\hat{p}(1-\hat{p}) + \frac{z^2}{4n}}{n}}}{1 + \frac{z^2}{n}}, \quad z = 1.96$$
- **Top 5 confidence-ranked pairs:**
  1. Train `11821` (`Mail/Express`, `ER`, `42` journeys, `100.0%` raw) -> `91.62%` Wilson LB
  2. Train `11190` (`Mail/Express`, `NR`, `41` journeys, `100.0%` raw) -> `91.43%` Wilson LB
  3. Train `11524` (`Mail/Express`, `NR`, `41` journeys, `100.0%` raw) -> `91.43%` Wilson LB
  4. Train `11650` (`Mail/Express`, `NCR`, `40` journeys, `100.0%` raw) -> `91.24%` Wilson LB
  5. Train `11110` (`Mail/Express`, `NCR`, `40` journeys, `100.0%` raw) -> `91.24%` Wilson LB

---

## 3. Distribution Shape & Thresholds

- `delay_minutes` range: `0` to `579` minutes (bimodal: on-time cluster `<= 14` min, delayed cluster `>= 37` min).
- Delayed journeys only (`n = 1,078,329`): average = `133.21` min, median = `127.0` min, severe (`> 120` min) = `41.19%` of all journeys.
- Binary flag consistency: `MAX(delay_minutes | is_delayed = 0) = 14`, `MIN(delay_minutes | is_delayed = 1) = 37`.
