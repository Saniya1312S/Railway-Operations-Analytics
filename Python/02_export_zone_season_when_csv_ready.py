"""
02_export_zone_season_when_csv_ready.py
--------------------------------------
Run this script ONLY AFTER placing ir_train.csv in the repo root (or Data/ir_train.csv).
It generates Data/zone_season_analysis.csv (required for the Monsoon Readiness
Zone x Season heatmap and top-5 Monsoon zone gap-closure impact) and
Data/infra_avg_delay_supplement.csv.

Run from the repo root:
    python Python/02_export_zone_season_when_csv_ready.py
"""
import os
import sys

import pandas as pd


def main():
    candidates = ["ir_train.csv", os.path.join("Data", "ir_train.csv")]
    csv_path = next((p for p in candidates if os.path.exists(p)), None)
    if not csv_path:
        print("STOP: ir_train.csv not found. Place ir_train.csv in repo root or Data/ and re-run.")
        sys.exit(1)

    df = pd.read_csv(csv_path, usecols=[
        "zone", "zone_abbr", "season", "track_doubled", "is_electrified",
        "traction_type", "is_delayed", "delay_minutes"
    ])

    # Zone x Season aggregation for Monsoon Readiness Heatmap
    zs = (
        df.groupby(["zone", "zone_abbr", "season"], observed=True)
        .agg(
            total_journeys=("is_delayed", "size"),
            delayed_journeys=("is_delayed", "sum"),
            delay_rate_pct=("is_delayed", lambda s: round(100.0 * s.mean(), 2)),
            avg_delay_minutes=("delay_minutes", lambda s: round(float(s.mean()), 2)),
            total_delay_minutes=("delay_minutes", "sum"),
        )
        .reset_index()
        .sort_values(["season", "delayed_journeys"], ascending=[True, False])
    )
    zs.to_csv(os.path.join("Data", "zone_season_analysis.csv"), index=False)

    # Infrastructure avg delay minutes supplement
    infra_sup = (
        df.groupby(["track_doubled", "is_electrified", "traction_type"], observed=True)
        .agg(
            total_journeys=("is_delayed", "size"),
            delayed_journeys=("is_delayed", "sum"),
            delay_rate_pct=("is_delayed", lambda s: round(100.0 * s.mean(), 2)),
            avg_delay_minutes=("delay_minutes", lambda s: round(float(s.mean()), 2)),
            avg_delay_delayed_only=("delay_minutes", lambda s: round(float(s[df.loc[s.index, "is_delayed"] == 1].mean()), 2)),
        )
        .reset_index()
    )
    infra_sup.to_csv(os.path.join("Data", "infra_avg_delay_supplement.csv"), index=False)
    print("Exported Data/zone_season_analysis.csv and Data/infra_avg_delay_supplement.csv successfully.")


if __name__ == "__main__":
    main()
