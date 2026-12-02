"""
04_build_railway_excel.py
-------------------------
Builds Excel/Railway_Delay_Workbook.xlsx strictly from the verified aggregated
tables in Data/ (never the 1.5M-row CSV, which exceeds Excel's row limit).
Includes all Section 4.7 sheets plus the Zone x Season Heatmap & Monsoon Readiness
Priority List template (marked PENDING ir_train.csv for the Zone x Season slice).

Run from the repo root:
    python Python/04_build_railway_excel.py
"""
import os

import openpyxl
import pandas as pd
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

DATA_DIR = "Data"
OUT_PATH = os.path.join("Excel", "Railway_Delay_Workbook.xlsx")
os.makedirs("Excel", exist_ok=True)

FONT_NAME = "Calibri"
F_TITLE = Font(name=FONT_NAME, size=14, bold=True, color="FFFFFF")
F_SUB = Font(name=FONT_NAME, size=10, italic=True, color="333333")
F_SEC = Font(name=FONT_NAME, size=11, bold=True, color="1F4E78")
F_HDR = Font(name=FONT_NAME, size=10, bold=True, color="FFFFFF")
F_BODY = Font(name=FONT_NAME, size=10, color="000000")
F_BOLD = Font(name=FONT_NAME, size=10, bold=True, color="000000")
F_INPUT = Font(name=FONT_NAME, size=10, bold=True, color="0000FF")
F_PASS = Font(name=FONT_NAME, size=10, bold=True, color="006100")
F_WARN = Font(name=FONT_NAME, size=10, bold=True, color="9C6500")
F_KPI_VAL = Font(name=FONT_NAME, size=16, bold=True, color="1F4E78")
F_KPI_LBL = Font(name=FONT_NAME, size=9, bold=True, color="595959")

FILL_NAVY = PatternFill("solid", fgColor="1F4E78")
FILL_HDR = PatternFill("solid", fgColor="2F5597")
FILL_INPUT = PatternFill("solid", fgColor="DCE6F1")
FILL_PASS = PatternFill("solid", fgColor="C6EFCE")
FILL_WARN = PatternFill("solid", fgColor="FFEB9C")
FILL_ZEBRA = PatternFill("solid", fgColor="F5F7FA")
FILL_KPI = PatternFill("solid", fgColor="EDF2F8")

THIN = Side(border_style="thin", color="D9D9D9")
BORDER_BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
BORDER_KPI = Border(
    left=Side(border_style="medium", color="2F5597"),
    right=Side(border_style="medium", color="2F5597"),
    top=Side(border_style="medium", color="2F5597"),
    bottom=Side(border_style="medium", color="2F5597"),
)


def style_banner(ws, max_col, title, subtitle):
    ws.cell(1, 1, title)
    for c in range(1, max_col + 1):
        cell = ws.cell(1, c)
        cell.fill = FILL_NAVY
        cell.font = F_TITLE
        cell.alignment = Alignment(vertical="center", indent=1 if c == 1 else 0)
    ws.row_dimensions[1].height = 28
    ws.cell(2, 1, subtitle).font = F_SUB
    ws.row_dimensions[2].height = 18


def write_df_sheet(wb, name, df, num_formats=None):
    ws = wb.create_sheet(name)
    for c_idx, col in enumerate(df.columns, 1):
        cell = ws.cell(1, c_idx, col)
        cell.font = F_HDR
        cell.fill = FILL_HDR
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 24
    for r_idx, row in enumerate(df.itertuples(index=False), 2):
        for c_idx, val in enumerate(row, 1):
            cell = ws.cell(r_idx, c_idx, val)
            cell.font = F_BODY
            cell.border = BORDER_BOX
            if num_formats and df.columns[c_idx - 1] in num_formats:
                cell.number_format = num_formats[df.columns[c_idx - 1]]
    ws.freeze_panes = "A2"
    return ws


def add_named_range(wb, name, sheet_name, cell_ref):
    wb.defined_names.add(DefinedName(name, attr_text=f"'{sheet_name}'!${cell_ref[0]}${cell_ref[1:]}"))


def autofit(ws, min_w=10, max_w=46):
    for col in ws.columns:
        col_letter = get_column_letter(col[0].column)
        best = min_w
        for cell in col:
            if cell.row == 1 and ws.title in ("README_Guide", "Executive_Dashboard", "Analysis", "Zone_Season_Heatmap", "Impact_Calculator", "Insights", "Checks", "Data_Notes"):
                continue
            val = str(cell.value or "")
            if val.startswith("="):
                best = max(best, 14)
            else:
                lines = val.splitlines() or [""]
                best = max(best, max(len(l) for l in lines) + 3)
        ws.column_dimensions[col_letter].width = min(max_w, best)


def main():
    kpi_df = pd.read_csv(os.path.join(DATA_DIR, "kpi_summary.csv"))
    zone_df = pd.read_csv(os.path.join(DATA_DIR, "zone_analysis.csv"))
    season_df = pd.read_csv(os.path.join(DATA_DIR, "season_analysis.csv"))
    train_df = pd.read_csv(os.path.join(DATA_DIR, "train_type_analysis.csv"))
    cause_df = pd.read_csv(os.path.join(DATA_DIR, "delay_cause_analysis.csv"))
    infra_df = pd.read_csv(os.path.join(DATA_DIR, "infra_analysis.csv"))
    dist_df = pd.read_csv(os.path.join(DATA_DIR, "distance_analysis.csv"))
    top_df = pd.read_csv(os.path.join(DATA_DIR, "top_worst_trains.csv"))

    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    ws_guide = wb.create_sheet("README_Guide")
    ws_dash = wb.create_sheet("Executive_Dashboard")
    ws_anal = wb.create_sheet("Analysis")
    ws_zs = wb.create_sheet("Zone_Season_Heatmap")
    ws_imp = wb.create_sheet("Impact_Calculator")
    ws_ins = wb.create_sheet("Insights")
    ws_wbr = wb.create_sheet("WBR_View")
    ws_exc = wb.create_sheet("Exceptions")
    ws_pil = wb.create_sheet("Pilot_Scorecard")
    ws_lane = wb.create_sheet("Lane_Scorecard")
    ws_chk = wb.create_sheet("Checks")
    ws_notes = wb.create_sheet("Data_Notes")

    write_df_sheet(wb, "Data_KPIs", kpi_df, {"total_journeys": "#,##0", "delayed_journeys": "#,##0"})
    write_df_sheet(wb, "Data_Zones", zone_df, {"total_journeys": "#,##0", "delayed_journeys": "#,##0", "delay_rate_pct": "0.00", "avg_delay_minutes": "0.00"})
    write_df_sheet(wb, "Data_Seasons", season_df, {"total_journeys": "#,##0", "delay_rate_pct": "0.00", "avg_delay_minutes": "0.00"})
    write_df_sheet(wb, "Data_Trains", train_df, {"total_journeys": "#,##0", "delay_rate_pct": "0.00", "avg_delay_minutes": "0.00"})
    write_df_sheet(wb, "Data_Causes", cause_df, {"journeys": "#,##0", "pct_of_all_delays": "0.00", "avg_delay_minutes": "0.00"})
    write_df_sheet(wb, "Data_Infra", infra_df, {"total_journeys": "#,##0", "delay_rate_pct": "0.00"})
    write_df_sheet(wb, "Data_Distance", dist_df, {"total_journeys": "#,##0", "delay_rate_pct": "0.00", "avg_delay_minutes": "0.00"})
    write_df_sheet(wb, "Data_Top_Trains", top_df, {"journeys": "#,##0", "delay_rate_pct": "0.00", "wilson_lower_bound_pct": "0.00"})

    # ---------------- 1. README_Guide ----------------
    style_banner(ws_guide, 5, "Railway Operations Delay Workbook — User Guide",
                 "Built strictly from aggregated notebook tables (1.5M simulated journeys exceeds Excel row limit). Simulated dataset caveat applies.")
    guide_rows = [
        ("Sheet Name", "Purpose", "Key Contents", "Notes"),
        ("README_Guide", "Navigation & colour rules", "Sheet map and input/formula legend", "Start here"),
        ("Executive_Dashboard", "Headline KPIs and visual story", "5 live KPI cards + 4 charts", "71.89% simulated delay rate"),
        ("Analysis", "Formula-driven summary tables", "Zones, seasons, causes, infrastructure, distance", "Dynamic formula tables (no PivotTables)"),
        ("Zone_Season_Heatmap", "Signature Feature: Monsoon Readiness", "All-season zone priority rank + Zone x Season heatmap template", "Zone x Season matrix awaits ir_train.csv"),
        ("Impact_Calculator", "What-if gap-closure model", "R1 Top-5 Zones, R2 Single-track Diesel, R3 Congestion + Late Rake", "Delayed journeys & delay-minutes only (no cost data)"),
        ("Insights", "Decision-ready findings", "Top 6 findings in Insight / So what / Action / Confidence format", "Grounded in DuckDB/notebook outputs"),
        ("Checks", "Automated reconciliation audit", "12 formula tests verifying 1.5M journeys and 1.078M delays", "All checks must read PASS"),
        ("Data_Notes", "Synthetic data caveats", "Why 71.89% is synthetic and what needs ir_train.csv", "Never cite as real Indian Railways performance"),
    ]
    ws_guide.cell(4, 1, "1. Sheet Map").font = F_SEC
    for r_i, row in enumerate(guide_rows, 5):
        for c_i, val in enumerate(row, 1):
            cell = ws_guide.cell(r_i, c_i, val)
            cell.border = BORDER_BOX
            if r_i == 5:
                cell.font = F_HDR
                cell.fill = FILL_HDR
            else:
                cell.font = F_BOLD if c_i == 1 else F_BODY
                if r_i % 2 == 1:
                    cell.fill = FILL_ZEBRA
    ws_guide.cell(15, 1, "2. Colour Legend").font = F_SEC
    legend = [
        ("Style", "Meaning"),
        ("Blue text on light-blue fill", "Editable assumption (gap-closure % or scenario selector)"),
        ("Black text", "Formula output referencing Data_* sheets"),
        ("Amber PENDING cell", "Awaiting ir_train.csv -> Data/zone_season_analysis.csv"),
    ]
    for r_i, row in enumerate(legend, 16):
        for c_i, val in enumerate(row, 1):
            cell = ws_guide.cell(r_i, c_i, val)
            cell.border = BORDER_BOX
            if r_i == 16:
                cell.font = F_HDR
                cell.fill = FILL_HDR
            elif r_i == 17 and c_i == 1:
                cell.font = F_INPUT
                cell.fill = FILL_INPUT
            elif r_i == 19 and c_i == 1:
                cell.font = F_WARN
                cell.fill = FILL_WARN
    ws_guide.freeze_panes = "A5"

    # ---------------- 3. Analysis ----------------
    style_banner(ws_anal, 7, "Analysis — Formula-Driven Operational Tables",
                 "All tables pull dynamically via SUMIFS / INDEX-MATCH from Data_* sheets (no PivotTables).")

    # Table A: Zones (rows 5-22)
    ws_anal.cell(4, 1, "A. Delay Performance by Railway Zone (16 Zones)").font = F_SEC
    hdrs_z = ["Zone Abbr", "Zone Name", "Total Journeys", "Delayed Journeys", "Delay Rate %", "Avg Delay (min)", "Rank"]
    for c_i, h in enumerate(hdrs_z, 1):
        c = ws_anal.cell(5, c_i, h)
        c.font = F_HDR
        c.fill = FILL_HDR
    for idx in range(16):
        r = 6 + idx
        sr = 2 + idx
        ws_anal.cell(r, 1, f"=Data_Zones!B{sr}")
        ws_anal.cell(r, 2, f"=INDEX(Data_Zones!A$2:A$17,MATCH(A{r},Data_Zones!B$2:B$17,0))")
        ws_anal.cell(r, 3, f"=SUMIFS(Data_Zones!C$2:C$17,Data_Zones!B$2:B$17,A{r})").number_format = "#,##0"
        ws_anal.cell(r, 4, f"=SUMIFS(Data_Zones!D$2:D$17,Data_Zones!B$2:B$17,A{r})").number_format = "#,##0"
        ws_anal.cell(r, 5, f"=D{r}/C{r}").number_format = "0.00%"
        ws_anal.cell(r, 6, f"=SUMIFS(Data_Zones!F$2:F$17,Data_Zones!B$2:B$17,A{r})").number_format = "0.00"
        ws_anal.cell(r, 7, f"=RANK(E{r},E$6:E$21)").number_format = "0"
        for c_i in range(1, 8):
            ws_anal.cell(r, c_i).font = F_BODY
            ws_anal.cell(r, c_i).border = BORDER_BOX
    ws_anal.cell(22, 1, "ALL")
    ws_anal.cell(22, 2, "Network Total / Weighted Avg")
    ws_anal.cell(22, 3, "=SUM(C6:C21)").number_format = "#,##0"
    ws_anal.cell(22, 4, "=SUM(D6:D21)").number_format = "#,##0"
    ws_anal.cell(22, 5, "=D22/C22").number_format = "0.00%"
    ws_anal.cell(22, 6, "=SUMPRODUCT(C6:C21,F6:F21)/C22").number_format = "0.00"
    for c_i in range(1, 8):
        ws_anal.cell(22, c_i).font = F_BOLD
        ws_anal.cell(22, c_i).fill = FILL_KPI
        ws_anal.cell(22, c_i).border = BORDER_BOX

    # Table B: Seasons (rows 25-32)
    ws_anal.cell(24, 1, "B. Delay Performance by Season").font = F_SEC
    for c_i, h in enumerate(["Season", "Total Journeys", "Share of Journeys", "Delay Rate %", "Avg Delay (min)"], 1):
        c = ws_anal.cell(25, c_i, h)
        c.font = F_HDR
        c.fill = FILL_HDR
    for idx in range(6):
        r = 26 + idx
        sr = 2 + idx
        ws_anal.cell(r, 1, f"=Data_Seasons!A{sr}")
        ws_anal.cell(r, 2, f"=SUMIFS(Data_Seasons!B$2:B$7,Data_Seasons!A$2:A$7,A{r})").number_format = "#,##0"
        ws_anal.cell(r, 3, f"=B{r}/B$32").number_format = "0.0%"
        ws_anal.cell(r, 4, f"=SUMIFS(Data_Seasons!C$2:C$7,Data_Seasons!A$2:A$7,A{r})/100").number_format = "0.00%"
        ws_anal.cell(r, 5, f"=SUMIFS(Data_Seasons!D$2:D$7,Data_Seasons!A$2:A$7,A{r})").number_format = "0.00"
        for c_i in range(1, 6):
            ws_anal.cell(r, c_i).font = F_BODY
            ws_anal.cell(r, c_i).border = BORDER_BOX
    ws_anal.cell(32, 1, "Total")
    ws_anal.cell(32, 2, "=SUM(B26:B31)").number_format = "#,##0"
    ws_anal.cell(32, 3, "=SUM(C26:C31)").number_format = "0.0%"
    for c_i in range(1, 6):
        ws_anal.cell(32, c_i).font = F_BOLD
        ws_anal.cell(32, c_i).fill = FILL_KPI
        ws_anal.cell(32, c_i).border = BORDER_BOX

    # Table C: Top 8 Delay Causes (rows 35-44 -> all 14 causes rows 35-49)
    ws_anal.cell(34, 1, "C. Primary Delay Causes (14 Causes, Delayed Journeys Only)").font = F_SEC
    for c_i, h in enumerate(["Primary Delay Cause", "Delayed Journeys", "Share of Delays", "Avg Delay (min)", "Est. Total Delay Minutes"], 1):
        c = ws_anal.cell(35, c_i, h)
        c.font = F_HDR
        c.fill = FILL_HDR
    for idx in range(14):
        r = 36 + idx
        sr = 2 + idx
        ws_anal.cell(r, 1, f"=Data_Causes!A{sr}")
        ws_anal.cell(r, 2, f"=Data_Causes!B{sr}").number_format = "#,##0"
        ws_anal.cell(r, 3, f"=B{r}/B$50").number_format = "0.00%"
        ws_anal.cell(r, 4, f"=Data_Causes!D{sr}").number_format = "0.00"
        ws_anal.cell(r, 5, f"=B{r}*D{r}").number_format = "#,##0"
        for c_i in range(1, 6):
            ws_anal.cell(r, c_i).font = F_BODY
            ws_anal.cell(r, c_i).border = BORDER_BOX
    ws_anal.cell(50, 1, "Total Delayed Journeys")
    ws_anal.cell(50, 2, "=SUM(B36:B49)").number_format = "#,##0"
    ws_anal.cell(50, 3, "=SUM(C36:C49)").number_format = "0.00%"
    ws_anal.cell(50, 5, "=SUM(E36:E49)").number_format = "#,##0"
    for c_i in range(1, 6):
        ws_anal.cell(50, c_i).font = F_BOLD
        ws_anal.cell(50, c_i).fill = FILL_KPI
        ws_anal.cell(50, c_i).border = BORDER_BOX

    # Table D: Infrastructure (rows 53-60)
    ws_anal.cell(52, 1, "D. Infrastructure Configuration (Track Doubling x Electrification x Traction)").font = F_SEC
    for c_i, h in enumerate(["Track Doubled", "Electrified", "Traction Type", "Total Journeys", "Delay Rate %", "Implied Delayed Journeys"], 1):
        c = ws_anal.cell(53, c_i, h)
        c.font = F_HDR
        c.fill = FILL_HDR
    for idx in range(6):
        r = 54 + idx
        sr = 2 + idx
        ws_anal.cell(r, 1, f"=Data_Infra!A{sr}")
        ws_anal.cell(r, 2, f"=Data_Infra!B{sr}")
        ws_anal.cell(r, 3, f"=Data_Infra!C{sr}")
        ws_anal.cell(r, 4, f"=Data_Infra!D{sr}").number_format = "#,##0"
        ws_anal.cell(r, 5, f"=Data_Infra!E{sr}/100").number_format = "0.00%"
        ws_anal.cell(r, 6, f"=ROUND(D{r}*E{r},0)").number_format = "#,##0"
        for c_i in range(1, 7):
            ws_anal.cell(r, c_i).font = F_BODY
            ws_anal.cell(r, c_i).border = BORDER_BOX
    ws_anal.cell(60, 1, "Total")
    ws_anal.cell(60, 4, "=SUM(D54:D59)").number_format = "#,##0"
    ws_anal.cell(60, 6, "=SUM(F54:F59)").number_format = "#,##0"
    for c_i in range(1, 7):
        ws_anal.cell(60, c_i).font = F_BOLD
        ws_anal.cell(60, c_i).fill = FILL_KPI
        ws_anal.cell(60, c_i).border = BORDER_BOX
    ws_anal.freeze_panes = "A6"

    # ---------------- 4. Zone_Season_Heatmap (Signature Feature) ----------------
    style_banner(ws_zs, 9, "Zone x Season Delay Risk Heatmap & Monsoon Readiness Priority List",
                 "Ranks zones by Delay Rate AND Delayed Volume. Zone x Season Monsoon matrix awaits ir_train.csv -> Data/zone_season_analysis.csv.")

    ws_zs.cell(4, 1, "1. All-Season Zone Priority Matrix (Verified from Notebook Outputs — Conditional Formatting Applied)").font = F_SEC
    hdrs_zp = ["Zone Abbr", "Zone Name", "Total Journeys", "Delayed Journeys", "Delay Rate %", "Avg Delay (min)", "Excess Delayed vs 71.89%", "Priority Tier", "Monsoon Readiness Status"]
    for c_i, h in enumerate(hdrs_zp, 1):
        c = ws_zs.cell(5, c_i, h)
        c.font = F_HDR
        c.fill = FILL_HDR
        c.alignment = Alignment(horizontal="center", wrap_text=True)
    for idx in range(16):
        r = 6 + idx
        ar = 6 + idx
        ws_zs.cell(r, 1, f"=Analysis!A{ar}")
        ws_zs.cell(r, 2, f"=Analysis!B{ar}")
        ws_zs.cell(r, 3, f"=Analysis!C{ar}").number_format = "#,##0"
        ws_zs.cell(r, 4, f"=Analysis!D{ar}").number_format = "#,##0"
        ws_zs.cell(r, 5, f"=Analysis!E{ar}").number_format = "0.00%"
        ws_zs.cell(r, 6, f"=Analysis!F{ar}").number_format = "0.00"
        ws_zs.cell(r, 7, f"=MAX(0,D{r}-(C{r}*Analysis!$E$22))").number_format = "#,##0"
        ws_zs.cell(r, 8, f'=IF(ROW()-5<=5,"P1: Top-5 Priority",IF(ROW()-5<=10,"P2: Watch","P3: Baseline"))')
        ws_zs.cell(r, 9, "PENDING ir_train.csv (Zone x Monsoon)")
        for c_i in range(1, 10):
            ws_zs.cell(r, c_i).font = F_WARN if c_i == 9 else F_BODY
            ws_zs.cell(r, c_i).border = BORDER_BOX
            if c_i == 9:
                ws_zs.cell(r, c_i).fill = FILL_WARN
    ws_zs.conditional_formatting.add("E6:E21", ColorScaleRule(start_type="min", start_color="63BE7B", mid_type="percentile", mid_value=50, end_type="max", end_color="F8696B"))
    ws_zs.conditional_formatting.add("D6:D21", ColorScaleRule(start_type="min", start_color="FFFFFF", end_type="max", end_color="F8696B"))

    # Section 2: Pending Zone x Season 16x6 Heatmap Grid (to populate when ir_train.csv supplied)
    ws_zs.cell(23, 1, "2. Zone x Season Delay Rate (%) Heatmap Grid (Populate via Python/02_export_zone_season_when_csv_ready.py)").font = F_SEC
    seasons_list = ["Monsoon", "Winter/Fog", "Post-Monsoon", "Pre-Monsoon", "Autumn", "Summer"]
    for c_i, h in enumerate(["Zone Abbr"] + seasons_list + ["Top-10 Monsoon Priority?"], 1):
        c = ws_zs.cell(24, c_i, h)
        c.font = F_HDR
        c.fill = FILL_HDR
    for idx in range(16):
        r = 25 + idx
        ws_zs.cell(r, 1, f"=A{6+idx}").font = F_BOLD
        ws_zs.cell(r, 1).border = BORDER_BOX
        for sc in range(2, 8):
            cell = ws_zs.cell(r, sc, "PENDING CSV")
            cell.font = F_WARN
            cell.fill = FILL_WARN
            cell.border = BORDER_BOX
            cell.alignment = Alignment(horizontal="center")
        ws_zs.cell(r, 8, "Pending ir_train.csv").border = BORDER_BOX
    ws_zs.freeze_panes = "A6"

    # ---------------- 5. Impact_Calculator ----------------
    style_banner(ws_imp, 8, "Impact_Calculator — Gap-Closure Scenarios (Delayed Journeys & Delay-Minutes)",
                 "Blue cells are editable assumptions. Expresses impact strictly in delayed journeys & delay-minutes avoided (no cost/passenger fields).")
    ws_imp.cell(4, 1, "1. Scenario Selector & Editable Assumptions").font = F_SEC
    imp_inputs = [
        ("Selected Impact Scenario", "Base", "@", "Select Low / Base / High", "Rail_Scenario"),
        ("Low Gap Closure % (R1 Zones & R2 Infra)", 0.25, "0%", "Conservative assumption", "Rail_Low"),
        ("Base Gap Closure % (R1 Zones & R2 Infra)", 0.50, "0%", "Central assumption", "Rail_Base"),
        ("High Gap Closure % (R1 Zones & R2 Infra)", 0.75, "0%", "Optimistic assumption", "Rail_High"),
        ("R3 Operational Cause Reduction % (Low/Base/High = 10/20/30%)", 0.20, "0%", "Active R3 assumption (edit or tie to scenario)", "Rail_R3_Active"),
    ]
    for idx, (lbl, val, fmt, note, nr) in enumerate(imp_inputs):
        r = 5 + idx
        ws_imp.cell(r, 1, lbl).font = F_BOLD
        c = ws_imp.cell(r, 2, val)
        c.font = F_INPUT
        c.fill = FILL_INPUT
        c.number_format = fmt
        c.border = BORDER_BOX
        ws_imp.cell(r, 3, note).font = F_SUB
        add_named_range(wb, nr, "Impact_Calculator", f"B{r}")
    dv = DataValidation(type="list", formula1='"Low,Base,High"', allow_blank=False)
    ws_imp.add_data_validation(dv)
    dv.add(ws_imp["B5"])

    ws_imp.cell(10, 1, "Active R1/R2 Gap-Closure %").font = F_BOLD
    ws_imp.cell(10, 2, '=IF(Rail_Scenario="Low",Rail_Low,IF(Rail_Scenario="Base",Rail_Base,Rail_High))').number_format = "0%"
    ws_imp.cell(10, 2).font = F_BOLD
    add_named_range(wb, "Rail_Active_Gap", "Impact_Calculator", "B10")

    ws_imp.cell(12, 1, "2. Projected Operational Impact (Computed from Verified Notebook Outputs)").font = F_SEC
    hdrs_ri = ["Rec ID", "Recommendation Scope", "Excess / Target Delayed Journeys", "Active %", "Delayed Journeys Avoided (Est.)", "% of Network Delays", "Delay-Minutes Avoided (Est.)", "Signal / Confirm"]
    for c_i, h in enumerate(hdrs_ri, 1):
        c = ws_imp.cell(13, c_i, h)
        c.font = F_HDR
        c.fill = FILL_HDR
        c.alignment = Alignment(horizontal="center", wrap_text=True)

    # Row 14: R1 Top 5 zones (Analysis rows 6-10) vs network avg (Analysis E22)
    ws_imp.cell(14, 1, "R1")
    ws_imp.cell(14, 2, "All-season Top 5 Zones (ER, NR, NCR, ECR, NER) vs 71.89% avg (Monsoon-specific pending ir_train.csv)")
    ws_imp.cell(14, 3, "=SUM(Zone_Season_Heatmap!G6:G10)").number_format = "#,##0"
    ws_imp.cell(14, 4, "=Rail_Active_Gap").number_format = "0%"
    ws_imp.cell(14, 5, "=C14*D14").number_format = "#,##0"
    ws_imp.cell(14, 6, "=E14/Analysis!$D$22").number_format = "0.00%"
    # Approximate delay-minutes avoided using avg_delay / delay_rate (non-delayed journeys carry 0-14 min)
    ws_imp.cell(14, 7, "=D14*SUMPRODUCT(Zone_Season_Heatmap!G6:G10,Analysis!F6:F10/Analysis!E6:E10)").number_format = "#,##0"
    ws_imp.cell(14, 8, "4 wks / 1 full season")

    # Row 15: R2 Single-track non-electrified Diesel (Analysis row 54) vs doubled Electric (Analysis row 59)
    ws_imp.cell(15, 1, "R2")
    ws_imp.cell(15, 2, "Single-track non-electrified Diesel (87.34%) vs Doubled Electric (64.96%)")
    ws_imp.cell(15, 3, "=Analysis!D54*(Analysis!E54-Analysis!E59)").number_format = "#,##0"
    ws_imp.cell(15, 4, "=Rail_Active_Gap").number_format = "0%"
    ws_imp.cell(15, 5, "=C15*D15").number_format = "#,##0"
    ws_imp.cell(15, 6, "=E15/Analysis!$D$22").number_format = "0.00%"
    ws_imp.cell(15, 7, "PENDING ir_train.csv (infra avg min)")
    ws_imp.cell(15, 8, "4 wks / 1 full season")

    # Row 16: R3 Track Congestion (Analysis row 36) + Late Incoming Rake (Analysis row 38)
    ws_imp.cell(16, 1, "R3")
    ws_imp.cell(16, 2, "Track Congestion (22.41%) + Late Incoming Rake (15.04%) reduction")
    ws_imp.cell(16, 3, "=Analysis!B36+Analysis!B38").number_format = "#,##0"
    ws_imp.cell(16, 4, '=IF(Rail_Scenario="Low",0.10,IF(Rail_Scenario="Base",0.20,0.30))').number_format = "0%"
    ws_imp.cell(16, 5, "=C16*D16").number_format = "#,##0"
    ws_imp.cell(16, 6, "=E16/Analysis!$D$22").number_format = "0.00%"
    ws_imp.cell(16, 7, "=(Analysis!E36+Analysis!E38)*D16").number_format = "#,##0"
    ws_imp.cell(16, 8, "4 wks / 12 wks or 1 season")

    for r in (14, 15, 16):
        for c_i in range(1, 9):
            ws_imp.cell(r, c_i).font = F_WARN if (r == 15 and c_i == 7) else (F_BOLD if c_i in (1, 5, 7) else F_BODY)
            ws_imp.cell(r, c_i).border = BORDER_BOX
            if r == 15 and c_i == 7:
                ws_imp.cell(r, c_i).fill = FILL_WARN
    ws_imp.cell(18, 1, "Note: R1, R2, and R3 overlap across journeys and MUST NOT be added together. R1 delay-minutes are approximate (per-zone delayed-only mean requires ir_train.csv).").font = F_SUB
    ws_imp.freeze_panes = "A4"

    # ---------------- 2. Executive_Dashboard ----------------
    style_banner(ws_dash, 10, "On-Time Network: Reliability and Delay Root-Cause Analytics on 1.5M Simulated Rail Journeys",
                 "Decision this supports: Which zones, seasons and routes to fix first to protect the on-time promise. (Simulated data; 71.89% delay rate).")
    kpis = [
        ("TOTAL JOURNEYS", "=Analysis!C22", "#,##0"),
        ("DELAYED JOURNEYS", "=Analysis!D22", "#,##0"),
        ("DELAY RATE %", "=Analysis!E22", "0.00%"),
        ("AVG DELAY (MIN)", "=Data_KPIs!E2", "0.00"),
        ("SEVERE DELAY (>120m)", "=Data_KPIs!H2/100", "0.00%"),
    ]
    for i, (lbl, form, fmt) in enumerate(kpis):
        col = 1 + i * 2
        c1 = ws_dash.cell(4, col, lbl)
        c1.font = F_KPI_LBL; c1.fill = FILL_KPI; c1.alignment = Alignment(horizontal="center"); c1.border = BORDER_KPI
        c2 = ws_dash.cell(5, col, form)
        c2.font = F_KPI_VAL; c2.fill = FILL_KPI; c2.number_format = fmt; c2.alignment = Alignment(horizontal="center"); c2.border = BORDER_KPI
    ws_dash.row_dimensions[4].height = 20
    ws_dash.row_dimensions[5].height = 30

    # Chart 1: Delay Rate by Zone
    ch1 = BarChart(); ch1.type = "bar"; ch1.title = "Delay Rate (%) by Zone"
    ch1.add_data(Reference(ws_anal, min_col=5, max_col=5, min_row=5, max_row=21), titles_from_data=True)
    ch1.set_categories(Reference(ws_anal, min_col=1, min_row=6, max_row=21)); ch1.legend = None; ch1.width = 14; ch1.height = 9
    ws_dash.add_chart(ch1, "A7")

    # Chart 2: Delay Rate by Season
    ch2 = BarChart(); ch2.type = "col"; ch2.title = "Delay Rate (%) by Season"
    ch2.add_data(Reference(ws_anal, min_col=4, max_col=4, min_row=25, max_row=31), titles_from_data=True)
    ch2.set_categories(Reference(ws_anal, min_col=1, min_row=26, max_row=31)); ch2.legend = None; ch2.width = 14; ch2.height = 9
    ws_dash.add_chart(ch2, "F7")

    # Chart 3: Top 8 Delay Causes
    ch3 = BarChart(); ch3.type = "bar"; ch3.title = "Top Recorded Delay Causes (Journeys)"
    ch3.add_data(Reference(ws_anal, min_col=2, max_col=2, min_row=35, max_row=43), titles_from_data=True)
    ch3.set_categories(Reference(ws_anal, min_col=1, min_row=36, max_row=43)); ch3.legend = None; ch3.width = 14; ch3.height = 9
    ws_dash.add_chart(ch3, "A25")

    # Chart 4: Infrastructure Delay Rate
    ch4 = BarChart(); ch4.type = "col"; ch4.title = "Delay Rate (%) by Infrastructure Combo"
    ch4.add_data(Reference(ws_anal, min_col=5, max_col=5, min_row=53, max_row=59), titles_from_data=True)
    ch4.set_categories(Reference(ws_anal, min_col=3, min_row=54, max_row=59)); ch4.legend = None; ch4.width = 14; ch4.height = 9
    ws_dash.add_chart(ch4, "F25")
    ws_dash.freeze_panes = "A4"

    # ---------------- 6. Insights ----------------
    style_banner(ws_ins, 5, "Insights — Top 6 Decision-Driving Findings",
                 "Insight / So what / Action / Confidence format on 1.5M simulated journeys.")
    ins_rows = [
        ("#", "Insight (with business number)", "So what", "Action", "Confidence"),
        ("1", "ER (89.32%), NR (87.56%), NCR (84.95%), and ECR (84.77%) sit far above SWR (50.22%) and network avg (71.89%).",
         "A small group of zones drives disproportionate delay volume across the network.", "R1", "High: ~93,000+ journeys per zone"),
        ("2", "Monsoon reaches 92.82% delay rate (126.68 min avg) vs Summer 48.56% (65.11 min), with Flooding at 19.37% of delays.",
         "A third of all journeys (500,798) occur in Monsoon, requiring seasonal readiness plans.", "R1", "High: 500,798 Monsoon journeys"),
        ("3", "Single-track non-electrified Diesel runs 87.34% delayed vs 64.96% for doubled Electric (22.4-pt gap).",
         "Infrastructure bottlenecks carry the largest operational spread in the simulation.", "R2", "High: 79,220 vs 799,209 journeys"),
        ("4", "Track Congestion (22.41%, 241,693 delays) and Late Incoming Rake (15.04%, 162,183 delays) cause 37.45% of all delays.",
         "Over a third of delays link to dispatch scheduling and congestion rather than weather.", "R3", "High: 403,876 delayed journeys"),
        ("5", "Time of day is nearly flat (70.88% Evening to 74.65% Late Night), and Passenger Trains hit 88.04% vs Vande Bharat 44.34%.",
         "Re-timing departures by hour will not move delays much; focus on zone, season, and regular-service turnaround.", "R4", "High: 142K-467K journeys per bucket"),
        ("6", "Raw 100%-delayed Top-20 trains were tied small samples (<=42 journeys); Wilson lower bound ranks Train 11821 (ER, 91.62%) #1.",
         "Confidence-aware ranking prevents field teams from chasing tiny-sample noise.", "R5", "Medium: 42 journeys (modest sample, best justified start)"),
    ]
    for r_i, row in enumerate(ins_rows, 4):
        for c_i, val in enumerate(row, 1):
            cell = ws_ins.cell(r_i, c_i, val)
            cell.border = BORDER_BOX; cell.alignment = Alignment(wrap_text=True, vertical="top")
            if r_i == 4:
                cell.font = F_HDR; cell.fill = FILL_HDR
            else:
                cell.font = F_BOLD if c_i in (1, 4) else F_BODY
    ws_ins.freeze_panes = "A5"

    # ---------------- 6b. WBR_View ----------------
    style_banner(ws_wbr, 7, "WBR_View — Weekly / Seasonal Business Review (Input vs Output Metrics)",
                 "Weekly departure_date series requires ir_train.csv; below tracks seasonal/network baselines and controllable operational inputs.")
    for c_i, h in enumerate(["Type", "Metric Name", "Baseline (Formula)", "Green", "Amber", "Red", "Owner"], 1):
        c = ws_wbr.cell(4, c_i, h); c.font = F_HDR; c.fill = FILL_HDR
    wbr_rows = [
        ("Output", "Network Delay Rate %", "=Analysis!E22", "<= 68.0%", "68.1% - 75.0%", "> 75.0%", "Operations Manager", "0.00%"),
        ("Output", "Promise Reliability % (100 - Delay Rate)", "=1-Analysis!E22", ">= 32.0%", "25.0% - 31.9%", "< 25.0%", "Operations Manager", "0.00%"),
        ("Output", "Avg Delay Minutes (Cost Proxy)", "=Data_KPIs!E2", "<= 90.0", "90.1 - 105.0", "> 105.0", "Operations Manager", "0.00"),
        ("Output", "Severe Delay Share (>120m) %", "=Data_KPIs!H2/100", "<= 35.0%", "35.1% - 45.0%", "> 45.0%", "Senior Management", "0.00%"),
        ("Input", "Monsoon Pre-Positioning Readiness % (To-Be)", "=0", ">= 95.0%", "85.0% - 94.9%", "< 85.0%", "Zone Managers & Maintenance", "0.0%"),
        ("Input", "Rake Turnaround On-Time Dispatch % (To-Be)", "=0", ">= 85.0%", "75.0% - 84.9%", "< 75.0%", "Scheduling & Rake Team", "0.0%"),
        ("Input", "Wilson Top-20 Inspections Completed % (To-Be)", "=0", ">= 90.0%", "70.0% - 89.9%", "< 70.0%", "ER / NR / NCR Field Ops", "0.0%"),
    ]
    for idx, (mt, mn, form, g, a, rd, own, nfmt) in enumerate(wbr_rows):
        r = 5 + idx
        ws_wbr.cell(r, 1, mt).font = F_BOLD; ws_wbr.cell(r, 2, mn).font = F_BODY
        c_v = ws_wbr.cell(r, 3, form); c_v.font = F_BOLD; c_v.number_format = nfmt
        ws_wbr.cell(r, 4, g); ws_wbr.cell(r, 5, a); ws_wbr.cell(r, 6, rd); ws_wbr.cell(r, 7, own)
        for c_i in range(1, 8): ws_wbr.cell(r, c_i).border = BORDER_BOX
    ws_wbr.freeze_panes = "A5"

    # ---------------- 6c. Exceptions ----------------
    style_banner(ws_exc, 7, "Exceptions — Lanes & Trains Above 80% Delay Threshold",
                 "Flags high-volume zones (>80% delay rate) and Wilson-ranked trains requiring operational review.")
    for c_i, h in enumerate(["Item", "Category", "Journeys", "Delay Rate %", "Reliability %", "Status", "Owner & Action"], 1):
        c = ws_exc.cell(4, c_i, h); c.font = F_HDR; c.fill = FILL_HDR
    for idx in range(5):
        r = 5 + idx
        ar = 6 + idx
        ws_exc.cell(r, 1, f"=Analysis!A{ar}").font = F_BOLD
        ws_exc.cell(r, 2, "Zone Lane")
        ws_exc.cell(r, 3, f"=Analysis!C{ar}").number_format = "#,##0"
        ws_exc.cell(r, 4, f"=Analysis!E{ar}").number_format = "0.00%"
        ws_exc.cell(r, 5, f"=1-D{r}").number_format = "0.00%"
        ws_exc.cell(r, 6, f'=IF(D{r}>0.80,"EXCEPTION (>80%)","WATCH (>75%)")')
        ws_exc.cell(r, 7, "Zone Mgr: Pre-Monsoon & congestion audit")
        for c_i in range(1, 8): ws_exc.cell(r, c_i).border = BORDER_BOX
    # Add Train 11821 #1 Wilson LB
    ws_exc.cell(10, 1, "=Data_Top_Trains!A2&\" (\"&Data_Top_Trains!C2&\")\"").font = F_BOLD
    ws_exc.cell(10, 2, "Train x Zone (Wilson #1)")
    ws_exc.cell(10, 3, "=Data_Top_Trains!D2").number_format = "#,##0"
    ws_exc.cell(10, 4, "=Data_Top_Trains!F2/100").number_format = "0.00%"
    ws_exc.cell(10, 5, "=1-D10").number_format = "0.00%"
    ws_exc.cell(10, 6, "EXCEPTION (Wilson LB 91.62%)")
    ws_exc.cell(10, 7, "ER Field Ops: Priority physical rake/route inspection")
    for c_i in range(1, 8): ws_exc.cell(10, c_i).border = BORDER_BOX
    ws_exc.freeze_panes = "A5"

    # ---------------- 6d. Pilot_Scorecard ----------------
    style_banner(ws_pil, 8, "Pilot_Scorecard — Top-5 Zone Pre-Monsoon Pilot",
                 "Pilot columns are blank ('to be filled during the pilot'). Decision updates automatically once pilot results are entered.")
    for c_i, h in enumerate(["Metric", "Baseline (Top-5 Zones)", "Target (Base 50% Gap)", "Pilot Control (to be filled)", "Pilot Treatment (to be filled)", "Stop Rule", "RAG Status", "Decision"], 1):
        c = ws_pil.cell(4, c_i, h); c.font = F_HDR; c.fill = FILL_HDR; c.alignment = Alignment(wrap_text=True, horizontal="center")
    pil_rows = [
        ("Top-5 Zone Delay Rate %", "=SUM(Analysis!D6:D10)/SUM(Analysis!C6:C10)", 0.786, "Abort if downstream turnaround clashes rise", "0.00%"),
        ("Promise Reliability % (100 - Delay)", "=1-B5", 0.214, "4-wk signal; 1-season YoY confirm", "0.00%"),
        ("Network Severe Delay Share %", "=Data_KPIs!H2/100", 0.350, "Monitor severe tail >120 min", "0.00%"),
    ]
    for idx, (m, bf, tf, sr, fmt) in enumerate(pil_rows):
        r = 5 + idx
        ws_pil.cell(r, 1, m).font = F_BOLD
        cb = ws_pil.cell(r, 2, bf); cb.number_format = fmt
        ct = ws_pil.cell(r, 3, tf); ct.number_format = fmt
        ws_pil.cell(r, 4).fill = FILL_INPUT; ws_pil.cell(r, 4).number_format = fmt
        ws_pil.cell(r, 5).fill = FILL_INPUT; ws_pil.cell(r, 5).number_format = fmt
        ws_pil.cell(r, 6, sr)
        if idx == 1:
            ws_pil.cell(r, 7, f'=IF(ISBLANK(E{r}),"PENDING",IF(E{r}>=C{r},"GREEN",IF(E{r}>=B{r},"AMBER","RED")))')
            ws_pil.cell(r, 8, f'=IF(ISBLANK(E{r}),"PENDING PILOT",IF(E{r}>=C{r},"SCALE",IF(E{r}>=B{r},"ITERATE","STOP")))')
        else:
            ws_pil.cell(r, 7, f'=IF(ISBLANK(E{r}),"PENDING",IF(E{r}<=C{r},"GREEN",IF(E{r}<=B{r},"AMBER","RED")))')
            ws_pil.cell(r, 8, f'=IF(ISBLANK(E{r}),"PENDING PILOT",IF(E{r}<=C{r},"SCALE",IF(E{r}<=B{r},"ITERATE","STOP")))')
        for c_i in range(1, 9): ws_pil.cell(r, c_i).border = BORDER_BOX
    ws_pil.freeze_panes = "A5"

    # ---------------- 6e. Lane_Scorecard ----------------
    style_banner(ws_lane, 7, "Lane_Scorecard — 16-Zone Promise Reliability & Cost-to-Serve Proxy",
                 "Promise = on-time (delay <= 14 min); Delay minutes = cost-to-serve proxy (no cost/passenger fields).")
    for c_i, h in enumerate(["Zone Lane", "Journeys", "Delay Rate %", "Promise Reliability %", "Avg Delay (min, Cost Proxy)", "Rank", "Small-Sample Flag"], 1):
        c = ws_lane.cell(4, c_i, h); c.font = F_HDR; c.fill = FILL_HDR
    for idx in range(16):
        r = 5 + idx
        ar = 6 + idx
        ws_lane.cell(r, 1, f"=Analysis!A{ar}").font = F_BOLD
        ws_lane.cell(r, 2, f"=Analysis!C{ar}").number_format = "#,##0"
        ws_lane.cell(r, 3, f"=Analysis!E{ar}").number_format = "0.00%"
        ws_lane.cell(r, 4, f"=1-C{r}").number_format = "0.00%"
        ws_lane.cell(r, 5, f"=Analysis!F{ar}").number_format = "0.00"
        ws_lane.cell(r, 6, f"=Analysis!G{ar}").number_format = "0"
        ws_lane.cell(r, 7, f'=IF(B{r}<1000,"SMALL SAMPLE (<1k)","OK (>=93k)")')
        for c_i in range(1, 8): ws_lane.cell(r, c_i).border = BORDER_BOX
    ws_lane.freeze_panes = "A5"

    # ---------------- 7. Checks ----------------
    style_banner(ws_chk, 5, "Checks — Automated Formula Reconciliation",
                 "Verifies all extracted notebook tables sum cleanly to 1,500,000 journeys and 1,078,329 delayed journeys.")
    for c_i, h in enumerate(["Test ID", "Check Description", "Expected", "Actual (Formula)", "Status"], 1):
        c = ws_chk.cell(4, c_i, h); c.font = F_HDR; c.fill = FILL_HDR
    checks = [
        ("CHK-01", "Zone table sums to 1,500,000 journeys", "=Data_KPIs!A2", "=Analysis!C22", '=IF(D5=C5,"PASS","FAIL")', "#,##0"),
        ("CHK-02", "Zone table sums to 1,078,329 delayed journeys", "=Data_KPIs!B2", "=Analysis!D22", '=IF(D6=C6,"PASS","FAIL")', "#,##0"),
        ("CHK-03", "Season table sums to 1,500,000 journeys", "=Data_KPIs!A2", "=Analysis!B32", '=IF(D7=C7,"PASS","FAIL")', "#,##0"),
        ("CHK-04", "Delay causes sum to 1,078,329 delayed journeys", "=Data_KPIs!B2", "=Analysis!B50", '=IF(D8=C8,"PASS","FAIL")', "#,##0"),
        ("CHK-05", "Infrastructure table sums to 1,500,000 journeys", "=Data_KPIs!A2", "=Analysis!D60", '=IF(D9=C9,"PASS","FAIL")', "#,##0"),
        ("CHK-06", "Distance table sums to 1,500,000 journeys", "=Data_KPIs!A2", "=SUM(Data_Distance!B2:B5)", '=IF(D10=C10,"PASS","FAIL")', "#,##0"),
        ("CHK-07", "Train-type table sums to 1,500,000 journeys", "=Data_KPIs!A2", "=SUM(Data_Trains!C2:C16)", '=IF(D11=C11,"PASS","FAIL")', "#,##0"),
        ("CHK-08", "Season shares sum to 100%", 1.0, "=Analysis!C32", '=IF(ABS(D12-C12)<0.0001,"PASS","FAIL")', "0.0%"),
        ("CHK-09", "Delay cause shares sum to 100%", 1.0, "=Analysis!C50", '=IF(ABS(D13-C13)<0.0001,"PASS","FAIL")', "0.00%"),
        ("CHK-10", "Network delay rate matches 71.89%", 0.7189, "=Analysis!E22", '=IF(ABS(D14-C14)<0.0002,"PASS","FAIL")', "0.00%"),
        ("CHK-11", "No negative zone counts", 0, "=MIN(Analysis!C6:D21)", '=IF(D15>=C15,"PASS","FAIL")', "#,##0"),
        ("CHK-12", "Impact calculator R1 journeys avoided > 0", 1, "=Impact_Calculator!E14", '=IF(D16>=C16,"PASS","FAIL")', "#,##0"),
    ]
    for idx, (tid, desc, exp_f, act_f, st_f, fmt) in enumerate(checks):
        r = 5 + idx
        ws_chk.cell(r, 1, tid).font = F_BOLD; ws_chk.cell(r, 2, desc).font = F_BODY
        ce = ws_chk.cell(r, 3, exp_f); ca = ws_chk.cell(r, 4, act_f); cs = ws_chk.cell(r, 5, st_f)
        ce.number_format = fmt; ca.number_format = fmt
        cs.font = F_PASS; cs.fill = FILL_PASS; cs.alignment = Alignment(horizontal="center")
        for c_i in range(1, 6):
            ws_chk.cell(r, c_i).border = BORDER_BOX
    ws_chk.cell(18, 1, "OVERALL AUDIT STATUS").font = F_BOLD
    cov = ws_chk.cell(18, 5, '=IF(COUNTIF(E5:E16,"FAIL")=0,"ALL PASS","CHECK FAILURES")')
    cov.font = F_PASS; cov.fill = FILL_PASS; cov.alignment = Alignment(horizontal="center")
    ws_chk.freeze_panes = "A5"

    # ---------------- 8. Data_Notes ----------------
    style_banner(ws_notes, 3, "Data_Notes — Synthetic Caveats & Pending ir_train.csv Steps",
                 "Explains why aggregated tables are embedded and which cells require ir_train.csv.")
    notes = [
        ("Topic", "Detail", "Action / Caveat"),
        ("Synthetic dataset", "1,500,000 simulated journeys (Jan 2018 - Dec 2024), 45 columns, 0 missing/duplicates.", "71.89% overall delay rate is synthetic; shows method & business reasoning, not official Indian Railways performance."),
        ("Excel row limit", "1,500,000 rows exceeds Excel's 1,048,576-row maximum.", "Loads the 10 aggregated CSV tables from Data/ extracted from notebook outputs."),
        ("No cost or passenger fields", "No ticket price, operating cost, or passenger counts exist.", "Impact is expressed in delayed journeys and delay-minutes avoided, never money or passenger-hours."),
        ("Pending ir_train.csv", "ir_train.csv (337 MB) is not in the repo.", "Zone x Season Monsoon Readiness grid (Zone_Season_Heatmap) and R2 infra avg delay minutes await running Python/02_export_zone_season_when_csv_ready.py."),
    ]
    for r_i, row in enumerate(notes, 4):
        for c_i, val in enumerate(row, 1):
            c = ws_notes.cell(r_i, c_i, val); c.border = BORDER_BOX; c.alignment = Alignment(wrap_text=True, vertical="top")
            if r_i == 4: c.font = F_HDR; c.fill = FILL_HDR
            else: c.font = F_BOLD if c_i == 1 else F_BODY
    ws_notes.freeze_panes = "A5"

    for ws in wb.worksheets:
        autofit(ws)
    ws_dash.column_dimensions["A"].width = 22
    ws_dash.column_dimensions["C"].width = 22
    ws_dash.column_dimensions["E"].width = 22
    ws_dash.column_dimensions["G"].width = 22
    ws_dash.column_dimensions["I"].width = 22
    ws_ins.column_dimensions["B"].width = 48
    ws_ins.column_dimensions["C"].width = 44
    ws_imp.column_dimensions["B"].width = 50
    ws_notes.column_dimensions["B"].width = 46
    ws_notes.column_dimensions["C"].width = 52

    wb.save(OUT_PATH)
    print(f"Saved {OUT_PATH} successfully.")


if __name__ == "__main__":
    main()
