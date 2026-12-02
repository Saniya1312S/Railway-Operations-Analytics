# SQL Data Pipeline — On-Time Network (DuckDB)

Plain-English ETL and monitoring flow from `ir_train.csv` (`1,500,000` simulated journeys) to lane scorecards, WBR, exceptions, and pilot tracking.

> **Execution status:** Scripts `01`–`10` and `99_run_all.sql` are **not executed: needs `ir_train.csv` (337 MB)** placed in `Data/`. `SQL/railway_delay_analysis.sql` holds the 8 DuckDB queries already executed inside `Python/Indian_Railway_Delay_Analysis.ipynb`.

```mermaid
flowchart LR
    A["Data/ir_train.csv (1.5M rows)"] --> B["01_setup & 02_load_raw (read_csv_auto)"]
    B --> C["03_validate_load (1.5M rows, 45 cols, 0 nulls)"]
    C --> D["04_clean_staging (feature bands + delay_category)"]
    D --> E["05_build_mart (fact_journeys + dim_zone + dim_season)"]
    E --> F["06_wbr_metrics & 07_exceptions & 08_dive_deep"]
    E --> G["09_pilot_scorecard & 10_data_health"]
```

*How to read this diagram: Follow left-to-right from `ir_train.csv` (`01`–`02`), load validation (`03`), and feature banding (`04`) into the journey mart (`05`) that feeds WBR, exceptions, and pilot scorecards (`06`–`10`).*
