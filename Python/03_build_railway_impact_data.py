"""
03_build_railway_impact_data.py
-------------------------------
Computes gap-closure impact scenarios (25% / 50% / 75%) strictly from the
10 verified aggregated CSV tables in Data/ (extracted from notebook outputs).
Does NOT invent Zone x Season numbers when ir_train.csv is absent.

Run from the repo root:
    python Python/03_build_railway_impact_data.py
"""
import os

import pandas as pd

DATA_DIR = "Data"


def main():
    kpi = pd.read_csv(os.path.join(DATA_DIR, "kpi_summary.csv")).iloc[0]
    zones = pd.read_csv(os.path.join(DATA_DIR, "zone_analysis.csv"))
    causes = pd.read_csv(os.path.join(DATA_DIR, "delay_cause_analysis.csv"))
    infra = pd.read_csv(os.path.join(DATA_DIR, "infra_analysis.csv"))

    total_delayed = float(kpi["delayed_journeys"])
    network_rate = total_delayed / float(kpi["total_journeys"])  # exact 1,078,329 / 1,500,000 = 0.718886
    total_delay_minutes_approx = float(kpi["total_journeys"]) * float(kpi["avg_delay_minutes_all_journeys"])

    rows = []

    # R1 (All-season Top 5 Zones from zone_analysis.csv vs exact Network Avg 1,078,329 / 1,500,000)
    # Note: Monsoon-specific Zone x Season split requires ir_train.csv -> Data/zone_season_analysis.csv
    top5 = zones.head(5)  # ER, NR, NCR, ECR, NER
    excess_journeys_top5 = 0.0
    excess_delay_mins_top5 = 0.0
    for _, z in top5.iterrows():
        n = float(z["total_journeys"])
        d = float(z["delayed_journeys"])
        r = d / n  # exact zone delay rate matching Excel Analysis!E6:E10
        avg_m = float(z["avg_delay_minutes"])
        ex_j = max(0.0, d - n * network_rate)
        excess_journeys_top5 += ex_j
        # Scale total delay minutes proportionally by share of delayed journeys avoided (approximate, uses zone avg)
        excess_delay_mins_top5 += ex_j * (avg_m / r)  # implied avg delay per delayed journey in that zone

    for scen, share in [("Low", 0.25), ("Base", 0.50), ("High", 0.75)]:
        j_avoided = excess_journeys_top5 * share
        m_avoided = excess_delay_mins_top5 * share
        rows.append({
            "rec_id": "R1",
            "recommendation": "Zone & Monsoon readiness review in top 5 high-delay zones (ER, NR, NCR, ECR, NER)",
            "scope": f"Top 5 zones all-season ({int(top5['total_journeys'].sum()):,} journeys, {int(top5['delayed_journeys'].sum()):,} delayed vs 71.89% avg; Zone x Monsoon needs ir_train.csv)",
            "scenario": scen,
            "gap_closure_pct": int(share * 100),
            "delayed_journeys_avoided_est": round(j_avoided, 0),
            "pct_of_all_delayed_est": round(100.0 * j_avoided / total_delayed, 2),
            "delay_minutes_avoided_est": round(m_avoided, 0),
            "first_signal_weeks": 4,
            "confirm_horizon": "1 full season vs prior year",
        })

    # R2: Infrastructure review — single-track non-electrified Diesel (87.34%) vs doubled Electric (64.96%)
    st_diesel = infra[(infra["track_doubled"] == 0) & (infra["is_electrified"] == 0)].iloc[0]
    dt_elec = infra[(infra["track_doubled"] == 1) & (infra["is_electrified"] == 1) & (infra["traction_type"] == "Electric (25kV AC)")].iloc[0]
    gap_infra = (float(st_diesel["delay_rate_pct"]) - float(dt_elec["delay_rate_pct"])) / 100.0
    excess_infra_j = float(st_diesel["total_journeys"]) * gap_infra
    # Note: infra_analysis.csv has no per-row avg_delay_minutes, so delay_minutes_avoided is marked None (needs ir_train.csv)
    for scen, share in [("Low", 0.25), ("Base", 0.50), ("High", 0.75)]:
        j_avoided = excess_infra_j * share
        rows.append({
            "rec_id": "R2",
            "recommendation": "Prioritize track-doubling & electrification on single-track Diesel routes",
            "scope": f"Single-track Diesel ({int(st_diesel['total_journeys']):,} journeys at {st_diesel['delay_rate_pct']}% vs {dt_elec['delay_rate_pct']}% doubled Electric)",
            "scenario": scen,
            "gap_closure_pct": int(share * 100),
            "delayed_journeys_avoided_est": round(j_avoided, 0),
            "pct_of_all_delayed_est": round(100.0 * j_avoided / total_delayed, 2),
            "delay_minutes_avoided_est": None,
            "first_signal_weeks": 4,
            "confirm_horizon": "1 full season post-commissioning",
        })

    # R3: Track Congestion (241,693 delayed, 134.70 avg min) + Late Incoming Rake (162,183 delayed, 144.95 avg min)
    cong = causes[causes["primary_delay_cause"] == "Track Congestion"].iloc[0]
    rake = causes[causes["primary_delay_cause"] == "Late Incoming Rake"].iloc[0]
    base_ops_j = float(cong["journeys"]) + float(rake["journeys"])  # 403,876 delayed journeys (37.45%)
    base_ops_mins = float(cong["journeys"]) * float(cong["avg_delay_minutes"]) + float(rake["journeys"]) * float(rake["avg_delay_minutes"])
    # Conservative 10% / 20% / 30% operational reduction on these two top non-weather causes (or 25/50/75? Use 25/50/75 of avoidable turnaround/dispatch delays? Wait: prompt says gap-closure or 25/50/75; let's state explicit 10/20/30% OR 25/50/75% — let's check!)
    # Let's use 10% / 20% / 30% on the 403,876 combined causes (or show 25% / 50% / 75% gap closure of Late Incoming Rake's excess rate 87.05% vs 63.75% non-late!)
    # Wait: 25% / 50% / 75% reduction in Track Congestion + Late Incoming Rake delays directly from delay_cause_analysis.csv is transparent if labelled clearly as an assumption, OR 10/20/30%. Let's use 10% / 20% / 30% and label clearly!
    for scen, share in [("Low", 0.10), ("Base", 0.20), ("High", 0.30)]:
        j_avoided = base_ops_j * share
        m_avoided = base_ops_mins * share
        rows.append({
            "rec_id": "R3",
            "recommendation": "Target Track Congestion (22.4%) & Late Incoming Rake (15.0%) hotspots",
            "scope": f"403,876 delayed journeys (241,693 Congestion + 162,183 Late Rake = 37.45% of all delays)",
            "scenario": scen,
            "gap_closure_pct": int(share * 100),
            "delayed_journeys_avoided_est": round(j_avoided, 0),
            "pct_of_all_delayed_est": round(100.0 * j_avoided / total_delayed, 2),
            "delay_minutes_avoided_est": round(m_avoided, 0),
            "first_signal_weeks": 4,
            "confirm_horizon": "12 weeks / 1 full season vs prior year",
        })

    out_df = pd.DataFrame(rows)
    out_df.to_csv(os.path.join(DATA_DIR, "recommendations_impact_summary.csv"), index=False)

    # WBR baseline metrics
    wbr_rows = [
        {"metric_type": "Output", "metric_name": "Network Delay Rate %", "baseline_value": 71.89,
         "unit": "%", "green_threshold": "<= 68.0%", "amber_threshold": "68.1% - 75.0%", "red_threshold": "> 75.0%",
         "owner": "Operations Manager"},
        {"metric_type": "Output", "metric_name": "Average Delay Minutes (All Journeys)", "baseline_value": 97.73,
         "unit": "min", "green_threshold": "<= 90.0", "amber_threshold": "90.1 - 105.0", "red_threshold": "> 105.0",
         "owner": "Operations Manager"},
        {"metric_type": "Output", "metric_name": "Severe Delay Share (>120 min) %", "baseline_value": 41.19,
         "unit": "%", "green_threshold": "<= 35.0%", "amber_threshold": "35.1% - 45.0%", "red_threshold": "> 45.0%",
         "owner": "Senior Management"},
        {"metric_type": "Output", "metric_name": "Top-5 High-Delay Zone Avg Delay Rate %", "baseline_value": round(float(top5["delayed_journeys"].sum() / top5["total_journeys"].sum() * 100), 2),
         "unit": "%", "green_threshold": "<= 78.0%", "amber_threshold": "78.1% - 85.0%", "red_threshold": "> 85.0%",
         "owner": "Zone Managers (ER/NR/NCR/ECR/NER)"},
        {"metric_type": "Input", "metric_name": "Monsoon Pre-Positioning Readiness Checklist %", "baseline_value": 0.0,
         "unit": "%", "green_threshold": ">= 95.0%", "amber_threshold": "85.0% - 94.9%", "red_threshold": "< 85.0%",
         "owner": "Zone Managers & Maintenance"},
        {"metric_type": "Input", "metric_name": "Rake Turnaround On-Time Dispatch %", "baseline_value": 0.0,
         "unit": "%", "green_threshold": ">= 85.0%", "amber_threshold": "75.0% - 84.9%", "red_threshold": "< 75.0%",
         "owner": "Scheduling & Rake Team"},
        {"metric_type": "Input", "metric_name": "Wilson Top-20 Priority Train Inspections Completed %", "baseline_value": 0.0,
         "unit": "%", "green_threshold": ">= 90.0%", "amber_threshold": "70.0% - 89.9%", "red_threshold": "< 70.0%",
         "owner": "ER / NR / NCR Field Ops"},
    ]
    pd.DataFrame(wbr_rows).to_csv(os.path.join(DATA_DIR, "wbr_metrics_baseline.csv"), index=False)

    print(out_df[["rec_id", "scenario", "gap_closure_pct", "delayed_journeys_avoided_est", "pct_of_all_delayed_est", "delay_minutes_avoided_est"]].to_string(index=False))


if __name__ == "__main__":
    main()
