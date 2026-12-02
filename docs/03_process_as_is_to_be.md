# 03. Process Flow: As-Is vs To-Be

## As-Is (Raw Journey Logging Without Prioritisation)

```mermaid
flowchart LR
    A["1.5M raw journey logs (45 columns)"] --> B["Ad-hoc zone or train lookups"]
    B --> C{"Sorted by raw delay %?"}
    C -- Yes --> D["Small-sample trains tie at 100% (noise)"]
    C -- No --> E["Uniform effort across all zones & hours"]
    D --> F["Wasted field inspections"]
    E --> G["Monsoon (92.8%) & congestion hotspots under-resourced"]
```

## To-Be (Prioritised Operations Analytics & WBR Loop)

```mermaid
flowchart LR
    A["Journey CSV -> Python cleaning & feature bands"] --> B["DuckDB SQL 8-query pipeline"]
    B --> C["Aggregated CSVs (Data/) -> Excel & Power BI"]
    C --> D["Zone x Season Priority + Wilson Train Ranking"]
    D --> E["Pre-Monsoon zone prep (ER/NR/NCR/ECR/NER)"]
    D --> F["Rake turnaround & congestion controls (R3)"]
    D --> G["Capital prioritisation: double-track + electrification (R2)"]
    E --> H["Weekly Business Review (WBR): 4-wk signal -> 1-season confirm"]
    F --> H
    G --> H
```

| As-Is Pain Point | To-Be Improvement | Recommendation |
|---|---|---|
| No zone/season prioritisation | Top-5 zone focus + Zone × Season Monsoon Readiness Heatmap | `R1` |
| Capital upgrades unranked by bottleneck | Weight single-track non-electrified Diesel routes (`87.34%` vs `64.96%`) | `R2` |
| Track congestion (`22.4%`) & late rakes (`15.0%`) unmonitored | Dedicated congestion & rake turnaround WBR metrics | `R3` |
| Time-of-day buffer tweaks | Deprioritise hourly rescheduling (`70.9%–74.7%` flat) | `R4` |
| Raw 100%-rate small-sample tie bug | Wilson 95% lower-bound ranking (`Train 11821` #1) | `R5` |
