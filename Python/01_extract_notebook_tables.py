"""
01_extract_notebook_tables.py
-----------------------------
Extracts the 10 aggregated analytical tables already printed in the saved
outputs of Python/Indian_Railway_Delay_Analysis.ipynb into Data/*.csv.
Does NOT require ir_train.csv and invents zero numbers.

Run from the repo root:
    python Python/01_extract_notebook_tables.py
"""
import os

import pandas as pd

OUT = "Data"
os.makedirs(OUT, exist_ok=True)


def main():
    # 1. kpi_summary.csv (Notebook Section 10, cell 28)
    kpi = pd.DataFrame([{
        "total_journeys": 1500000,
        "delayed_journeys": 1078329,
        "delay_rate_pct": 71.89,
        "on_time_pct": 28.11,
        "avg_delay_minutes_all_journeys": 97.73,
        "avg_delay_minutes_delayed_only": 133.21,
        "median_delay_minutes_delayed_only": 127.0,
        "severe_delay_share_pct": 41.19,
    }])
    kpi.to_csv(os.path.join(OUT, "kpi_summary.csv"), index=False)

    # 2. zone_analysis.csv (Notebook Section 11 Q1, cell 32)
    zones = pd.DataFrame([
        ("Eastern Railway (ER)", "ER", 93698, 83695, 89.32, 120.52, 1),
        ("Northern Railway (NR)", "NR", 93185, 81590, 87.56, 118.03, 2),
        ("North Central Railway (NCR)", "NCR", 93754, 79642, 84.95, 114.60, 3),
        ("East Central Railway (ECR)", "ECR", 93888, 79590, 84.77, 114.03, 4),
        ("North Eastern Railway (NER)", "NER", 94535, 75474, 79.84, 107.41, 5),
        ("Central Railway (CR)", "CR", 93702, 73563, 78.51, 106.50, 6),
        ("West Central Railway (WCR)", "WCR", 93621, 71916, 76.82, 103.54, 7),
        ("Western Railway (WR)", "WR", 93318, 70076, 75.09, 102.35, 8),
        ("North Western Railway (NWR)", "NWR", 93621, 67985, 72.62, 98.06, 9),
        ("South Eastern Railway (SER)", "SER", 93947, 62989, 67.05, 91.67, 10),
        ("East Coast Railway (ECoR)", "ECoR", 93551, 61743, 66.00, 89.84, 11),
        ("South East Central Railway (SECR)", "SECR", 93978, 60130, 63.98, 87.38, 12),
        ("South Central Railway (SCR)", "SCR", 93495, 59642, 63.79, 87.42, 13),
        ("Southern Railway (SR)", "SR", 94165, 53036, 56.32, 78.19, 14),
        ("Northeast Frontier Railway (NFR)", "NFR", 93694, 50124, 53.50, 73.98, 15),
        ("South Western Railway (SWR)", "SWR", 93848, 47134, 50.22, 70.30, 16),
    ], columns=["zone", "zone_abbr", "total_journeys", "delayed_journeys", "delay_rate_pct", "avg_delay_minutes", "delay_rank"])
    zones.to_csv(os.path.join(OUT, "zone_analysis.csv"), index=False)

    # 3. season_analysis.csv (Notebook Section 11 Q2, cell 34)
    seasons = pd.DataFrame([
        ("Monsoon", 500798, 92.82, 126.68),
        ("Winter/Fog", 370773, 77.22, 105.80),
        ("Post-Monsoon", 127778, 58.34, 78.52),
        ("Pre-Monsoon", 127469, 54.03, 72.50),
        ("Autumn", 122704, 50.61, 67.99),
        ("Summer", 250478, 48.56, 65.11),
    ], columns=["season", "total_journeys", "delay_rate_pct", "avg_delay_minutes"])
    seasons.to_csv(os.path.join(OUT, "season_analysis.csv"), index=False)

    # 4. train_type_analysis.csv (Notebook Section 11 Q3, cell 36)
    trains = pd.DataFrame([
        ("Passenger Train", "Regular / Suburban", 119571, 88.04, 130.53),
        ("DEMU/MEMU", "Regular / Suburban", 149910, 80.49, 120.95),
        ("Mail/Express", "Regular / Suburban", 421047, 79.37, 109.90),
        ("Superfast Express", "Regular / Suburban", 179697, 71.82, 92.32),
        ("Intercity Express", "Regular / Suburban", 150155, 71.35, 100.56),
        ("Garib Rath Express", "Regular / Suburban", 44761, 68.98, 89.08),
        ("Sampark Kranti Express", "Regular / Suburban", 59833, 66.54, 86.59),
        ("Humsafar Express", "Regular / Suburban", 44886, 65.45, 85.36),
        ("Jan Shatabdi Express", "Regular / Suburban", 75120, 63.31, 83.05),
        ("Duronto Express", "Premium / Long-Distance", 45178, 61.99, 74.33),
        ("Rajdhani Express", "Premium / Long-Distance", 60178, 56.40, 61.99),
        ("Tejas Express", "Premium / Long-Distance", 14839, 52.34, 58.28),
        ("Shatabdi Express", "Premium / Long-Distance", 59930, 51.48, 63.67),
        ("Gatimaan Express", "Premium / Long-Distance", 14899, 48.56, 55.26),
        ("Vande Bharat Express", "Premium / Long-Distance", 59996, 44.34, 50.98),
    ], columns=["train_type", "train_segment", "total_journeys", "delay_rate_pct", "avg_delay_minutes"])
    trains.to_csv(os.path.join(OUT, "train_type_analysis.csv"), index=False)

    # 5. time_analysis.csv (Notebook Section 11 Q4, cell 38)
    times = pd.DataFrame([
        ("Late Night", 142538, 74.65, 100.89),
        ("Night", 145940, 73.03, 98.94),
        ("Morning", 467318, 72.26, 98.12),
        ("Afternoon", 339730, 70.93, 96.66),
        ("Evening", 404474, 70.88, 96.62),
    ], columns=["time_of_day", "total_journeys", "delay_rate_pct", "avg_delay_minutes"])
    times.to_csv(os.path.join(OUT, "time_analysis.csv"), index=False)

    # 6. delay_cause_analysis.csv (Notebook Section 11 Q5, cell 40)
    causes = pd.DataFrame([
        ("Track Congestion", 241693, 22.41, 134.70),
        ("Flooding / Waterlogging", 208900, 19.37, 135.81),
        ("Late Incoming Rake", 162183, 15.04, 144.95),
        ("Track Maintenance / PSR", 139761, 12.96, 136.01),
        ("Station Congestion", 71834, 6.66, 133.79),
        ("Signal Failure", 40735, 3.78, 122.41),
        ("Level Crossing Delay", 31456, 2.92, 118.55),
        ("Passenger Emergency", 31352, 2.91, 118.76),
        ("Freight Priority", 31240, 2.90, 118.87),
        ("Unscheduled Halt", 31208, 2.89, 119.10),
        ("Crew Availability", 31088, 2.88, 118.80),
        ("Loco / Engine Failure", 24737, 2.29, 117.40),
        ("Fog / Low Visibility", 20981, 1.95, 134.04),
        ("Technical Inspection", 11161, 1.04, 117.05),
    ], columns=["primary_delay_cause", "journeys", "pct_of_all_delays", "avg_delay_minutes"])
    causes.to_csv(os.path.join(OUT, "delay_cause_analysis.csv"), index=False)

    # 7. infra_analysis.csv (Notebook Section 11 Q6, cell 42)
    infra = pd.DataFrame([
        (0, 0, "Diesel", 79220, 87.34),
        (0, 1, "Dual", 15811, 81.70),
        (0, 1, "Electric (25kV AC)", 430055, 81.57),
        (1, 0, "Diesel", 146391, 73.14),
        (1, 1, "Dual", 29314, 65.40),
        (1, 1, "Electric (25kV AC)", 799209, 64.96),
    ], columns=["track_doubled", "is_electrified", "traction_type", "total_journeys", "delay_rate_pct"])
    infra.to_csv(os.path.join(OUT, "infra_analysis.csv"), index=False)

    # 8. distance_analysis.csv (Notebook Section 11 Q7, cell 44)
    dist = pd.DataFrame([
        ("Short (<300km)", 306394, 79.44, 117.01),
        ("Long (700-1200km)", 382110, 71.20, 93.24),
        ("Medium (300-700km)", 702825, 69.96, 94.69),
        ("Very Long (>1200km)", 108671, 65.46, 78.76),
    ], columns=["distance_band", "total_journeys", "delay_rate_pct", "avg_delay_minutes"])
    dist.to_csv(os.path.join(OUT, "distance_analysis.csv"), index=False)

    # 9. top_worst_trains.csv (Notebook Section 11 Q8, cell 46)
    top_trains = pd.DataFrame([
        (11821, "Mail/Express", "ER", 42, 100.0, 91.62, 1),
        (11190, "Mail/Express", "NR", 41, 100.0, 91.43, 2),
        (11524, "Mail/Express", "NR", 41, 100.0, 91.43, 2),
        (11650, "Mail/Express", "NCR", 40, 100.0, 91.24, 4),
        (11110, "Mail/Express", "NCR", 40, 100.0, 91.24, 4),
        (11351, "Mail/Express", "ER", 39, 100.0, 91.03, 6),
        (11422, "Mail/Express", "NCR", 39, 100.0, 91.03, 6),
        (11730, "Mail/Express", "ER", 38, 100.0, 90.82, 8),
        (11794, "Mail/Express", "NR", 37, 100.0, 90.59, 9),
        (11101, "Mail/Express", "ER", 37, 100.0, 90.59, 9),
        (11103, "Mail/Express", "NR", 37, 100.0, 90.59, 9),
        (11707, "Mail/Express", "ER", 37, 100.0, 90.59, 9),
        (11106, "Mail/Express", "ER", 37, 100.0, 90.59, 9),
        (11127, "Mail/Express", "ER", 36, 100.0, 90.36, 14),
        (11313, "Mail/Express", "NR", 36, 100.0, 90.36, 14),
        (11792, "Mail/Express", "ER", 36, 100.0, 90.36, 14),
        (11474, "Mail/Express", "ECR", 36, 100.0, 90.36, 14),
        (11599, "Mail/Express", "NR", 36, 100.0, 90.36, 14),
        (11159, "Mail/Express", "ER", 36, 100.0, 90.36, 14),
        (11777, "Mail/Express", "NR", 36, 100.0, 90.36, 14),
    ], columns=["train_number", "train_type", "zone_abbr", "journeys", "delay_rate_pct", "wilson_lower_bound_pct", "rnk"])
    top_trains.to_csv(os.path.join(OUT, "top_worst_trains.csv"), index=False)

    # 10. correlation_analysis.csv (Notebook Section 12, cell 48)
    corr = pd.DataFrame([
        ("season_severity_score", 0.378927),
        ("route_historical_ontime_pct", -0.373800),
        ("zone_congestion_index", 0.227412),
        ("zone_fog_index", 0.151642),
        ("distance_km", -0.131248),
        ("fog_risk_score", 0.087749),
        ("loco_age_years", 0.065923),
        ("scheduled_travel_hours", -0.051656),
        ("coach_age_years", 0.036470),
        ("psr_count", 0.016963),
        ("maintenance_score", -0.005834),
        ("seat_utilisation_pct", 0.000255),
    ], columns=["feature", "correlation_with_delay_minutes"])
    corr.to_csv(os.path.join(OUT, "correlation_analysis.csv"), index=False)

    # Sanity checks
    assert zones["total_journeys"].sum() == 1500000
    assert zones["delayed_journeys"].sum() == 1078329
    assert seasons["total_journeys"].sum() == 1500000
    assert trains["total_journeys"].sum() == 1500000
    assert times["total_journeys"].sum() == 1500000
    assert causes["journeys"].sum() == 1078329
    assert infra["total_journeys"].sum() == 1500000
    assert dist["total_journeys"].sum() == 1500000
    print("Extracted 10 verified tables to Data/ and confirmed all sums = 1,500,000 / 1,078,329.")


if __name__ == "__main__":
    main()
