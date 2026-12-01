# Pilot Data Plan & Zone Readiness — On-Time Network

## 1. Pre-Pilot Data Plan (`R1`: Top-5 Zone Pre-Monsoon Readiness Pilot)

| Item | Specification |
|---|---|
| **Pilot objective** | Test whether pre-Monsoon drainage/crew readiness and congestion buffers lower delay rates in high-delay zones (`ER`, `NR`, `NCR`, `ECR`, `NER`). |
| **Control vs Treatment** | Selected `ER` and `NR` pilot corridors vs matched adjacent control divisions within the same season. |
| **Primary metrics** | **Output:** Zone Delay Rate % (Top-5 baseline `85.28%`), Promise Reliability % (`14.72%`), Avg Delay Minutes (cost proxy: `107.4–120.5` min). **Input:** Pre-Monsoon Readiness Checklist % (`>= 95%` target). |
| **Collection method** | Weekly journey logs (`departure_date`, `zone_abbr`, `is_delayed`, `delay_minutes`, `primary_delay_cause`) into `rail_mart.pilot_scorecard_view` (`SQL/09_pilot_scorecard.sql`). |
| **Duration** | **First signal:** `4` weeks of weekly corridor delay tracking. **Confirm:** `1 full season` (~`12–16` weeks of Monsoon) compared against the same season in prior years (`2018–2024`). |
| **Success criteria** | `>= 3` percentage-point improvement in Promise Reliability vs control divisions without worsening downstream turnaround clashes. |
| **Stop rule** | Pause added schedule padding if `Late Incoming Rake` share rises `> 2` pts on connecting corridors. |
| **Owner** | Zone Managers (`ER`, `NR`, `NCR`, `ECR`, `NER`) + Operations Control Room. |

---

## 2. Zone Readiness Table (All-Season Baseline; Zone × Monsoon Pending `ir_train.csv`)

| Priority Tier | Zones | Combined Journeys | Combined Delay Rate % | Promise Reliability % | Readiness Status |
|---|---|---:|---:|---:|---|
| **P1: Top-5 Priority** | `ER, NR, NCR, ECR, NER` | `469,060` | `85.28%` | `14.72%` | **Ready for Pre-Monsoon Pilot (`R1`) & Wilson Audit (`R5`)** |
| **P2: Watch** | `CR, WCR, WR, NWR` | `374,262` | `75.76%` | `24.24%` | **Monitor in WBR (`Exceptions` watch list)** |
| **P3: Baseline** | `SER, ECoR, SECR, SCR, SR, NFR, SWR` | `656,678` | `60.12%` | `39.88%` | **Control Benchmark (`SWR` `50.22%` delay / `49.78%` reliable)** |
