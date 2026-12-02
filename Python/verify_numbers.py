"""
verify_numbers.py
-----------------
Verifies every headline figure in README.md directly against the saved cell
outputs inside Python/Indian_Railway_Delay_Analysis.ipynb (the original source
present in this repo), and checks Data/ir_train.csv if supplied.
Never prints PASS for Zone x Season metrics when ir_train.csv is absent.

Run from the repo root:
    python Python/verify_numbers.py
"""
import json
import os
import re
import sys


def get_notebook_text(nb_path):
    nb = json.load(open(nb_path, encoding="utf-8"))
    out_by_cell = {}
    for idx, cell in enumerate(nb["cells"]):
        texts = []
        for o in cell.get("outputs", []):
            if "text" in o:
                texts.append("".join(o["text"]))
            elif "data" in o and "text/plain" in o["data"]:
                texts.append("".join(o["data"]["text/plain"]))
        out_by_cell[idx] = "\n".join(texts)
    return out_by_cell


def check_regex(label, src, text, pattern, expected):
    m = re.search(pattern, text)
    ok = m is not None and m.group(1) == expected
    actual = m.group(1) if m else "NOT_FOUND"
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] ({src}) {label}: actual={actual}, expected={expected}")
    return ok


def main():
    nb_path = os.path.join("Python", "Indian_Railway_Delay_Analysis.ipynb")
    cells = get_notebook_text(nb_path)

    # Cell 28: kpi_summary; Cell 32: zone_analysis; Cell 34: season_analysis;
    # Cell 36: train_type_analysis; Cell 38: time_analysis; Cell 40: delay_cause_analysis;
    # Cell 42: infra_analysis; Cell 46: top_worst_trains; Cell 48: correlation_analysis
    c28 = cells.get(28, "")
    c32 = cells.get(32, "")
    c34 = cells.get(34, "")
    c36 = cells.get(36, "")
    c38 = cells.get(38, "")
    c40 = cells.get(40, "")
    c42 = cells.get(42, "")
    c46 = cells.get(46, "")
    c48 = cells.get(48, "")

    results = [
        check_regex("Total journeys", f"{nb_path}#cell28", c28, r"\b(1500000)\b", "1500000"),
        check_regex("Delayed journeys", f"{nb_path}#cell28", c28, r"\b(1078329)\b", "1078329"),
        check_regex("Overall delay rate %", f"{nb_path}#cell28", c28, r"\b(71\.89)\b", "71.89"),
        check_regex("Avg delay all journeys", f"{nb_path}#cell28", c28, r"\b(97\.73)\b", "97.73"),
        check_regex("Avg delay delayed only", f"{nb_path}#cell28", c28, r"\b(133\.21)\b", "133.21"),
        check_regex("Severe delay share %", f"{nb_path}#cell28", c28, r"\b(41\.19)\b", "41.19"),
        check_regex("ER delay rate %", f"{nb_path}#cell32", c32, r"\b(89\.32)\b", "89.32"),
        check_regex("SWR delay rate %", f"{nb_path}#cell32", c32, r"\b(50\.22)\b", "50.22"),
        check_regex("Monsoon delay rate %", f"{nb_path}#cell34", c34, r"Monsoon\s+500798\s+(92\.82)", "92.82"),
        check_regex("Summer delay rate %", f"{nb_path}#cell34", c34, r"Summer\s+250478\s+(48\.56)", "48.56"),
        check_regex("Passenger Train delay rate %", f"{nb_path}#cell36", c36, r"\b(88\.04)\b", "88.04"),
        check_regex("Vande Bharat delay rate %", f"{nb_path}#cell36", c36, r"\b(44\.34)\b", "44.34"),
        check_regex("Time Late Night delay rate %", f"{nb_path}#cell38", c38, r"Late Night\s+142538\s+(74\.65)", "74.65"),
        check_regex("Time Evening delay rate %", f"{nb_path}#cell38", c38, r"Evening\s+404474\s+(70\.88)", "70.88"),
        check_regex("Track Congestion share %", f"{nb_path}#cell40", c40, r"Track Congestion\s+241693\s+(22\.41)", "22.41"),
        check_regex("Flooding / Waterlogging share %", f"{nb_path}#cell40", c40, r"Flooding / Waterlogging\s+208900\s+(19\.37)", "19.37"),
        check_regex("Late Incoming Rake share %", f"{nb_path}#cell40", c40, r"Late Incoming Rake\s+162183\s+(15\.04)", "15.04"),
        check_regex("Single-track Diesel delay rate %", f"{nb_path}#cell42", c42, r"\b(87\.34)\b", "87.34"),
        check_regex("Doubled Electric delay rate %", f"{nb_path}#cell42", c42, r"\b(64\.96)\b", "64.96"),
        check_regex("Train 11821 Wilson LB %", f"{nb_path}#cell46", c46, r"\b(91\.62)\b", "91.62"),
        check_regex("season_severity_score corr", f"{nb_path}#cell48", c48, r"season_severity_score\s+(0\.378927)", "0.378927"),
    ]

    csv_exists = os.path.exists("ir_train.csv") or os.path.exists(os.path.join("Data", "ir_train.csv"))
    if csv_exists:
        print("[INFO] ir_train.csv found; run Python/02_export_zone_season_when_csv_ready.py to verify Zone x Season.")
    else:
        print("[SKIP] (ir_train.csv missing) Zone x Season Monsoon breakdown: not verifiable here")
        print("[SKIP] (ir_train.csv missing) Infra avg_delay_minutes per row: not verifiable here")

    passed = sum(results)
    print(f"\nSummary: {passed}/{len(results)} notebook-source checks PASSED (2 raw-CSV checks skipped: ir_train.csv absent).")
    sys.exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
