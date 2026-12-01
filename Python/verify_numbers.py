"""
verify_numbers.py
-----------------
Recomputes and verifies every headline figure in README.md strictly from the
extracted Data/*.csv tables (sourced from Python/Indian_Railway_Delay_Analysis.ipynb).

Run from the repo root:
    python Python/verify_numbers.py
"""
import os
import sys

import pandas as pd


def check(label, actual, expected, tol=0.05):
    ok = abs(actual - expected) <= tol
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}: actual={actual}, expected={expected}")
    return ok


def main():
    kpi = pd.read_csv(os.path.join("Data", "kpi_summary.csv")).iloc[0]
    zones = pd.read_csv(os.path.join("Data", "zone_analysis.csv"))
    seasons = pd.read_csv(os.path.join("Data", "season_analysis.csv"))
    trains = pd.read_csv(os.path.join("Data", "train_type_analysis.csv"))
    times = pd.read_csv(os.path.join("Data", "time_analysis.csv"))
    causes = pd.read_csv(os.path.join("Data", "delay_cause_analysis.csv"))
    infra = pd.read_csv(os.path.join("Data", "infra_analysis.csv"))
    top = pd.read_csv(os.path.join("Data", "top_worst_trains.csv"))
    corr = pd.read_csv(os.path.join("Data", "correlation_analysis.csv"))
    rec = pd.read_csv(os.path.join("Data", "recommendations_impact_summary.csv"))

    er = zones[zones["zone_abbr"] == "ER"].iloc[0]
    swr = zones[zones["zone_abbr"] == "SWR"].iloc[0]
    monsoon = seasons[seasons["season"] == "Monsoon"].iloc[0]
    summer = seasons[seasons["season"] == "Summer"].iloc[0]
    pass_t = trains[trains["train_type"] == "Passenger Train"].iloc[0]
    vb_t = trains[trains["train_type"] == "Vande Bharat Express"].iloc[0]
    cong = causes[causes["primary_delay_cause"] == "Track Congestion"].iloc[0]
    flood = causes[causes["primary_delay_cause"] == "Flooding / Waterlogging"].iloc[0]
    rake = causes[causes["primary_delay_cause"] == "Late Incoming Rake"].iloc[0]
    st_d = infra[(infra["track_doubled"] == 0) & (infra["is_electrified"] == 0)].iloc[0]
    dt_e = infra[(infra["track_doubled"] == 1) & (infra["is_electrified"] == 1) & (infra["traction_type"] == "Electric (25kV AC)")].iloc[0]

    results = [
        check("Total journeys", float(kpi["total_journeys"]), 1500000, 0),
        check("Delayed journeys", float(kpi["delayed_journeys"]), 1078329, 0),
        check("Zone table journey sum", float(zones["total_journeys"].sum()), 1500000, 0),
        check("Zone table delayed sum", float(zones["delayed_journeys"].sum()), 1078329, 0),
        check("Delay cause sum", float(causes["journeys"].sum()), 1078329, 0),
        check("Overall delay rate %", float(kpi["delay_rate_pct"]), 71.89, 0.01),
        check("Avg delay minutes (all)", float(kpi["avg_delay_minutes_all_journeys"]), 97.73, 0.01),
        check("Avg delay minutes (delayed only)", float(kpi["avg_delay_minutes_delayed_only"]), 133.21, 0.01),
        check("Severe delay share %", float(kpi["severe_delay_share_pct"]), 41.19, 0.01),
        check("ER delay rate %", float(er["delay_rate_pct"]), 89.32, 0.01),
        check("SWR delay rate %", float(swr["delay_rate_pct"]), 50.22, 0.01),
        check("Monsoon delay rate %", float(monsoon["delay_rate_pct"]), 92.82, 0.01),
        check("Summer delay rate %", float(summer["delay_rate_pct"]), 48.56, 0.01),
        check("Passenger Train delay rate %", float(pass_t["delay_rate_pct"]), 88.04, 0.01),
        check("Vande Bharat delay rate %", float(vb_t["delay_rate_pct"]), 44.34, 0.01),
        check("Time-of-day min delay rate %", float(times["delay_rate_pct"].min()), 70.88, 0.01),
        check("Time-of-day max delay rate %", float(times["delay_rate_pct"].max()), 74.65, 0.01),
        check("Single-track Diesel delay rate %", float(st_d["delay_rate_pct"]), 87.34, 0.01),
        check("Doubled Electric delay rate %", float(dt_e["delay_rate_pct"]), 64.96, 0.01),
        check("Track Congestion share %", float(cong["pct_of_all_delays"]), 22.41, 0.01),
        check("Flooding / Waterlogging share %", float(flood["pct_of_all_delays"]), 19.37, 0.01),
        check("Late Incoming Rake share %", float(rake["pct_of_all_delays"]), 15.04, 0.01),
        check("Top train #1 Wilson LB %", float(top.iloc[0]["wilson_lower_bound_pct"]), 91.62, 0.01),
        check("Top numeric correlation (season_severity_score)", round(float(corr.iloc[0]["correlation_with_delay_minutes"]), 3), 0.379, 0.001),
        check("R1 Base delayed journeys avoided est", float(rec[(rec["rec_id"] == "R1") & (rec["scenario"] == "Base")]["delayed_journeys_avoided_est"].iloc[0]), 31392.0, 1),
        check("R2 Base delayed journeys avoided est", float(rec[(rec["rec_id"] == "R2") & (rec["scenario"] == "Base")]["delayed_journeys_avoided_est"].iloc[0]), 8865.0, 1),
        check("R3 Base delayed journeys avoided est", float(rec[(rec["rec_id"] == "R3") & (rec["scenario"] == "Base")]["delayed_journeys_avoided_est"].iloc[0]), 80775.0, 1),
    ]

    passed = sum(results)
    print(f"\nSummary: {passed}/{len(results)} checks PASSED.")
    sys.exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
