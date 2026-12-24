"""Builds content/excel-expert/notes-7.json (Excel Expert, Section 7 notes). Run: python3 scripts/make_excel_expert_notes7.py  (after make_excel_expert_section7.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_expert_section7.py, and the lesson pictures. Its data (Lantern Boats, made-up evening boat trips) is
different from the lessons'. The page engine works out each practice solution (needs node) and must pass the checks written here, which use numbers worked out in Python."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_expert_section7 import (XC, T, REM, GROUP_BOX, SHOW_BOX, CALC_BOX, SLICE_BOX, OPEN_BOX, shop, months, month, by, tot, num, pct,  # noqa: E402
                                        grouped, shown, named, calc, slicer, pc, pcell)

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-7.json").read_text(encoding="utf-8"))["lessons"]}
JS = """const R=process.argv[1]+'/';for(const [n,f] of [['ExcelPivotPlus','pivot-plus'],['ExcelPivotDash','pivot-dash'],['ExcelAdvanced','advanced']])globalThis[n]=require(R+'excel-'+f+'.js');const A=globalThis.ExcelAdvanced;require(R+'excel-course.js');
const i=JSON.parse(require('fs').readFileSync(0,'utf8')),d=A.solve(i.sheet,i.lines),s=d.sheets[0];console.log(JSON.stringify({cells:s.cells,pv:s.pv,bad:A.mark(i.checks,d).filter(m=>!m.ok)}))"""


def solve(sh, lines, checks):
    """The starter after its solution lines. Every check must pass."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js")], input=json.dumps({"sheet": sh, "lines": lines, "checks": checks}), capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr)
    got = json.loads(run.stdout)
    assert not got["bad"], got["bad"]
    return {k: v for k, v in sh.items() if k not in ("open", "target", "state")} | {"cells": got["cells"], "state": {"pivot": got["pv"]}}


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} for w in words]


def task(level, title, text, starter, lines, explain, checks):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, checks), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    solve(example[2], example[5] if len(example) > 5 else [], example[4])   # the results that the text talks about
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


HEAD = ["Date", "Boat", "People", "Income", "Fuel cost"]
TRIPS = [[d, b, str(n), str(n * 10), str(f)] for d, b, n, f in (("02/05/2026", "Heron", 4, 9), ("16/05/2026", "Otter", 7, 12), ("30/05/2026", "Heron", 9, 15), ("06/06/2026", "Otter", 3, 8),
                                                               ("20/06/2026", "Heron", 6, 11), ("04/07/2026", "Otter", 8, 14), ("18/07/2026", "Heron", 5, 10), ("25/07/2026", "Otter", 10, 16))]
W = {"A": 98, "B": 66, "C": 66, "D": 68, "E": 84}


def boats(rows=("Date",), values=("Sum of Income",), then=(), adv=(), **state):
    return shop(TRIPS, {"rows": list(rows), "values": list(values), "then": list(then)} | state, heads=HEAD, widths=W, adv=list(adv))


M, B, F = months(TRIPS), by(TRIPS, 1, 3), by(TRIPS, 1, 4)
ALL, FUEL = tot(TRIPS, 3), tot(TRIPS, 4)
Q2, Q3 = M["May"] + M["Jun"], M["Jul"]
BM, BQ, QF = "Group Date by Months", "Group Date by Months, Quarters", "Quarters (Date)"
assert M == {"May": 200, "Jun": 90, "Jul": 230} and B == {"Heron": 240, "Otter": 280} and F == {"Heron": 45, "Otter": 50} and ALL == 520, (M, B, F)
PEOPLE = {"1-5": 3, "6-10": 5}
assert sum(int(r[2]) <= 5 for r in TRIPS) == 3
TWO = ["Pivot table 2 from A1:E9", "Pivot table 2: Pivot rows: Boat", "Pivot table 2: Pivot values: Sum of Income", "Slicer Boat"]

CONCEPTS = [
    concept("group-dates-and-numbers", "Group Dates and Numbers",
            "<p>A pivot table with one row for each date is too long to read. Groups make it short.</p>",
            ["Group", "By", "Starting at", "Ending at", "Ungroup"],
            ["Put the date or number field in Rows.", "Right-click one date or number and choose Group.", "For dates, choose Months, Quarters or Years. You can choose more than one.", "For numbers, type where the groups start and end, and the size of each group.", "To go back, right-click and choose Ungroup."],
            GROUP_BOX,
            ("Lantern Boats", "<p>Lantern Boats has eight evening trips on the river. Group the dates by <strong>Months</strong>.</p>", boats(),
             [f"May has {num(M['May'])}, June has {num(M['Jun'])} and July has {num(M['Jul'])}.", f"The grand total is {num(ALL)}, before and after."], [pcell({"Date": "Jul"}, "Sum of Income", 230, "")], [BM]),
            [("Months only, for a list of two years", "January 2026 and January 2027 go in one row.", "Months and Years"), ("Group a column with one text date", "Excel says \"Cannot group that selection\".", "Correct the date in the list and refresh")],
            [task("Easy", "Quarters", "<p>Show the income for each <strong>quarter</strong>, without the months.</p>", boats(), ["Group Date by Quarters"], f"<p>Quarter 2 has {num(Q2)} (May and June). Quarter 3 has {num(Q3)}.</p>", [grouped("Date", ["Quarters"], ""), pcell({"Date": "Qtr2"}, "Sum of Income", Q2, "")]),
             task("Medium", "Small and big groups", "<p>How many trips had <strong>1 to 5</strong> people, and how many had <strong>6 to 10</strong>? Group the people.</p>", boats(["People"], ["Count of Boat"]), ["Group People from 1 to 10 by 5"], "<p>Three trips had 1 to 5 people. Five trips had 6 to 10.</p>",
                  [pcell({"People": k}, "Count of Boat", v, "") for k, v in PEOPLE.items()])], (1, 2, 3, 4)),
    concept("value-field-settings", "Value Field Settings",
            "<p>The same total can answer different questions: how much, what part of everything, or how much more than last month.</p>",
            ["Summarize Values By", "Show Values As", "% of Grand Total", "Running total", "Difference From", "Custom name"],
            ["Add the field to Values a second time.", "Open Value Field Settings for the second one.", "Choose % of Grand Total, Running Total In or Difference From.", "For a running total or a difference, choose the base field.", "Type a custom name that the reader understands."],
            SHOW_BOX,
            ("The share of each boat", "<p>The second value is the same field, shown as <strong>% of Grand Total</strong>.</p>", boats(["Boat"], ["Sum of Income", "Sum of Income"], ["Show Sum of Income2 as % of Grand Total", "Pivot value name Sum of Income2: Share"]),
             [f"Heron brings in {pct(B['Heron'] / ALL)} and Otter {pct(B['Otter'] / ALL)}.", "Together they are 100.00%."], [pcell({"Boat": "Otter"}, "Share", B["Otter"] / ALL, "")]),
            [("Average, when you want a percentage", "Average is another calculation.", "Sum, with Show Values As: % of Grand Total"), ("The custom name Income", "The list has a field with that name.", "A different name, such as Total income")],
            [task("Easy", "Up to now", "<p>Show <strong>Sum of Income2</strong> as a <strong>running total</strong> in Date.</p>", boats(values=["Sum of Income", "Sum of Income"], then=[BM]), ["Show Sum of Income2 as Running Total In Date"], f"<p>After June, the running total is {num(Q2)}. After July, it is {num(ALL)}.</p>",
                  [shown("Sum of Income2", "Running Total In", ""), pcell({"Date": "Jun"}, "Sum of Income2", Q2, "")]),
             task("Medium", "The change from last month", "<p>Show <strong>Sum of Income2</strong> as the difference from the <strong>previous</strong> month. Give it the custom name <strong>Change</strong>.</p>", boats(values=["Sum of Income", "Sum of Income"], then=[BM]),
                  ["Show Sum of Income2 as Difference From Date: (previous)", "Pivot value name Sum of Income2: Change"], f"<p>June shows {num(M['Jun'] - M['May'])} and July shows {num(M['Jul'] - M['Jun'])}. May is empty.</p>", [named("Sum of Income2", "Change", ""), pcell({"Date": "Jul"}, "Change", M["Jul"] - M["Jun"], "")])], (5, 6, 7, 8)),
    concept("calculated-fields", "Calculated Fields",
            "<p>You can make a new field from the fields that you have. The list does not change.</p>",
            ["Calculated field", "Field formula", "Insert Calculated Field"],
            ["Click a cell in the pivot table.", "Choose Fields, Items, & Sets, then Calculated Field.", "Type a name.", "Type a formula with field names, such as =Sales-Costs.", "Change the number format to Percentage if you need it."],
            CALC_BOX,
            ("What is left after the fuel?", "<p>The field <strong>Left</strong> is the income minus the fuel. Fuel cost has a space, so it needs quotes.</p>", boats(["Boat"], then=["Calculated field Left = Income-'Fuel cost'"]),
             [f"Heron: {num(B['Heron'])} - {num(F['Heron'])} = {num(B['Heron'] - F['Heron'])}.", f"Otter: {num(B['Otter'])} - {num(F['Otter'])} = {num(B['Otter'] - F['Otter'])}."], [pcell({"Boat": "Heron"}, "Sum of Left", 195, ""), pcell({"Boat": "Otter"}, "Sum of Left", 230, "")]),
            [("=D2-E2", "A field formula cannot use cells.", "=Income-'Fuel cost'"), ("The average of a percentage column", "A tiny row counts as much as a big one.", "A calculated field that divides the totals")],
            [task("Medium", "Income for each person", "<p>Make a calculated field called <strong>Each</strong>: the income divided by the people.</p>", boats(["Boat"]), ["Calculated field Each = Income/People"], "<p>Every ticket costs 10, so both boats show 10. The grand total is 10 too, because Excel divides the totals.</p>", [calc("Each", "Income/People", ""), pcell({}, "Sum of Each", 10, "")]),
             task("Challenge", "The fuel share", "<p>What part of the income goes to fuel? Make a calculated field called <strong>Fuel share</strong> and show it as a percentage.</p>", boats(["Boat"]), ["Calculated field Fuel share = 'Fuel cost'/Income", "Pivot value format Sum of Fuel share: Percentage"],
                  f"<p>The fuel takes {pct(F['Heron'] / B['Heron'])} for Heron, {pct(F['Otter'] / B['Otter'])} for Otter and {pct(FUEL / ALL)} for both boats together.</p>", [pcell({}, "Sum of Fuel share", FUEL / ALL, "")])], (9, 10, 11, 12)),
    concept("slicers", "Slicers",
            "<p>A slicer is a filter with buttons. Everybody can see what is chosen.</p>",
            ["Slicer", "Multi-Select", "Clear Filter", "Report Connections"],
            ["Click a cell in the pivot table and choose Insert > Slicer.", "Tick a field and click OK.", "Click a button to filter. Use Multi-Select for more than one.", "Use Report Connections to control another pivot table too.", "Click Clear Filter to show everything again."],
            SLICE_BOX,
            ("Two boats, one slicer", "<p>The slicer <strong>Boat</strong> controls both pivot tables. Click <strong>Heron</strong>, and then <strong>Clear Filter</strong>.</p>", boats(then=[BM, *TWO, "Connect slicer Boat to 1, 2"], adv=["slicer"]),
             [f"With Heron, both grand totals are {num(B['Heron'])}.", f"Without a filter, both are {num(ALL)}."], [pcell({}, "Sum of Income", 240, ""), pcell({}, "Sum of Income", 240, "") | {"table": 2}], ["Slicer Boat shows Heron"]),
            [("You delete the slicer with a button still on.", "The filter stays, and nobody can see it.", "Click Clear Filter first"), ("You click a button, but the second table does not change.", "The slicer is not connected to it.", "Tick it in Report Connections")],
            [task("Easy", "Only Otter", "<p>Add a slicer for <strong>Boat</strong> and show only <strong>Otter</strong>.</p>", boats(then=[BM], adv=["slicer"]), ["Slicer Boat", "Slicer Boat shows Otter"], f"<p>The grand total is {num(B['Otter'])}.</p>", [slicer(["Otter"], "", field="Boat"), pcell({}, "Sum of Income", B["Otter"], "")]),
             task("Medium", "Both tables", "<p>The slicer controls only the first pivot table. Connect it to <strong>both</strong>, and show only <strong>Heron</strong>.</p>", boats(then=[BM, *TWO], adv=["slicer"]), ["Connect slicer Boat to 1, 2", "Slicer Boat shows Heron"], f"<p>Both pivot tables have a grand total of {num(B['Heron'])} now.</p>",
                  [slicer(["Heron"], "", [1, 2], "Boat"), pcell({}, "Sum of Income", B["Heron"], "") | {"table": 2}])], (13, 14, 15, 16)),
    concept("pivot-chart-styles-and-drill-down", "Pivot Chart Styles and Drill Down",
            "<p>Make the chart easy to read, and open the numbers when somebody asks \"Why?\".</p>",
            ["Chart style", "Field buttons", "Expand", "Collapse", "Show Details"],
            ["Click the chart and choose a style in Design > Chart Styles.", "Hide the field buttons in PivotChart Analyze > Field Buttons.", "Put two fields in Rows, such as Quarters and Months.", "Click \u2212 to close a row and + to open it.", "Double-click a number to list its rows on a new sheet."],
            OPEN_BOX,
            ("Quarters with a chart", f"<p>Both quarters are closed. Click the <strong>+</strong> in front of <strong>Qtr2</strong>. Then double-click <strong>{num(Q3)}</strong>.</p>", boats(then=[BQ, "Collapse Quarters (Date)", "Pivot chart style 3"], chart={"type": "column", "title": "Income by quarter"}, adv=["drill"]),
             [f"Qtr2 opens to May ({num(M['May'])}) and June ({num(M['Jun'])}). The chart opens too.", "The new sheet lists the three trips in July: 80, 50 and 100."], [pc("open", "", field=QF, open=["Qtr2"], shut=["Qtr3"]), pc("details", "", at={QF: "Qtr3"}, rows=3)], ["Expand Quarters (Date): Qtr2", "Show Details of Sum of Income: Quarters (Date) = Qtr3"]),
            [("You correct a number on the Show Details sheet.", "That sheet is a copy.", "Correct the list, then refresh"), ("You print a chart with its grey buttons.", "They cover a part of the chart.", "Hide the field buttons first")],
            [task("Easy", "Ready to print", "<p>Make a <strong>bar</strong> pivot chart with the title <strong>Income by boat</strong>. Choose <strong>Style 4</strong> and hide the field buttons.</p>", boats(["Boat"]), ["Pivot chart: Bar", "Pivot chart title: Income by boat", "Pivot chart style 4", "Pivot chart field buttons: off"], "<p>Click PivotChart, change the type to Bar and type the title in + Elements. The other two are above the chart.</p>",
                  [pc("chart", "", kind="bar", title="Income by boat", style=4, buttons=False)]),
             task("Medium", "The Heron trips", "<p>Which trips make the number for <strong>Heron</strong>? Show the rows behind it.</p>", boats(["Boat"], adv=["drill"]), ["Show Details of Sum of Income: Boat = Heron"], f"<p>Double-click {num(B['Heron'])}. Four trips are on the new sheet: 40 + 90 + 60 + 50.</p>", [pc("details", "", at={"Boat": "Heron"}, rows=4)])], (17, 18, 19, 20)),
]


def main():
    used = [(t["term"], t["say"]) for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items() if k != "Dashboard") and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:21]), "every approved card and Remember sentence is used once (Dashboard, 21 and 22 are in the project)"
    out = {"title": "Section 7 Notes: Expert Pivot Tables",
           "summary": "Notes for Excel Expert Section 7: groups, Show Values As, calculated fields, slicers, pivot chart styles, expand and collapse, and Show Details.",
           "concepts": CONCEPTS}
    (XC / "notes-7.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-7.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
