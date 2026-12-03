# Statistical Appendix — On-Time Network

All figures below come strictly from [`Python/Indian_Railway_Delay_Analysis.ipynb`](../Python/Indian_Railway_Delay_Analysis.ipynb). This project keeps **two** statistical methods: **a cautious score (the Wilson lower bound)** and **how closely two things move together (Pearson correlation)**.

---

## Method Card 1: A Cautious Score (the Wilson Lower Bound)

### 1. What It Is
A cautious score (the 95% Wilson lower bound) is a conservative reliability floor (or delay-rate floor) that penalises small journey counts so tiny groups do not tie at `100%`.

### 2. How It Works (with Worked Example)
Starting from a train's observed delay rate, the Wilson formula subtracts a safety margin that shrinks as the number of journeys grows.

- **Worked example (`Train 11821` vs a hypothetical 3-run tie):**
  - `Train 11821` (`Mail/Express`, `ER`) had `42` journeys, all `42` delayed (`100.0%` raw). Its cautious score (the 95% Wilson lower bound) is **`91.62%`**.
  - A train with only `3` journeys and `3` delays (`100.0%` raw) would have a much lower cautious score (`~43.9%`) and no longer ties at `100%`.

### 3. Why We Used It Here
In SQL Query 8 (`SQL/railway_delay_analysis.sql`), raw delay sorting tied the top `20` train × zone pairs at `100.0%` (`<= 42` journeys).

### 4. What It Showed
The cautious score (the 95% Wilson lower bound) broke the `20`-way `100%` tie into `7` confidence tiers, ranking `Train 11821` (`42` runs, `91.62%` lower bound) #1 for field inspection (`R5`).

### 5. What It Does Not Tell Us
It ranks statistical confidence in the observed rate; it does not identify whether delays come from track congestion, weather, or rake turnaround.

---

## Method Card 2: How Closely Two Things Move Together (Pearson Correlation)

### 1. What It Is
A number from `-1` to `+1` showing how closely two numeric variables move together (`0` means no straight-line link).

### 2. How It Works (with Worked Example)
It compares how each variable moves above or below its average across all `1,500,000` simulated journeys.

- **Worked example (`season_severity_score` vs `delay_minutes`):**
  - Pearson correlation = **`+0.379`** (`~+0.38`): in seasons scored more severe, delays tend to be longer, moderately.
  - `route_historical_ontime_pct` = **`-0.374`**: routes with higher historical on-time rates tend to have shorter delays.
  - `zone_congestion_index` = **`+0.227`**: more congested zones tend to have longer delays.

### 3. Why We Used It Here
To check whether a single numeric score explains most of the delay variation across `1.5M` journeys.

### 4. What It Showed
No single numeric factor exceeds `~0.38` in strength, so operational action targets zones, seasons, and infrastructure combinations (`R1`–`R3`) rather than one numeric threshold.

### 5. What It Does Not Tell Us
How closely two things move together (Pearson correlation) shows linear association, not cause and effect.
