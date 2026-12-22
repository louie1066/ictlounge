"""Builds content/excel-advanced/notes-8.json (Excel Advanced, Section 8 notes). Run: python3 scripts/make_excel_advanced_notes8.py  (after make_excel_advanced_section8.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_advanced_section8.py, and the lesson pictures. Its data is different from the
lessons'. Each practice solution is worked out by the page engine (needs node), so the notes cannot disagree with the sheets."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import XC  # noqa: E402
from make_excel_advanced_notes1 import solve  # noqa: E402
from make_excel_advanced_section8 import T, REM, SELECT_BOX, SWITCH_BOX, COMBO_BOX, SCALE_BOX, LABEL_BOX, PULL_BOX, EXAM_RANGE, EXAM_SECTOR, EXAM_SCALE, TITLE_BOX, table, chart  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-8.json").read_text(encoding="utf-8"))["lessons"]}


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, {}), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]} | ({"excel": example[4]} if len(example) > 4 else {}),
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


BAKE = table(["Cake", "Price", "Eggs", "Sold"], [["Lemon", "4", "2", "22"], ["Carrot", "5", "3", "16"], ["Honey", "3", "1", "28"]])
BAKE_W = {"A": 72, "B": 60, "C": 60, "D": 60}
PETS = table(["Pet", "2 years ago", "Now"], [["Dogs", "14", "19"], ["Cats", "21", "17"], ["Rabbits", "6", "11"]])
PETS_W = {"A": 76, "B": 92, "C": 64}
BUS = table(["Month", "Riders", "Fare ($)"], [["Jan", "640", "2"], ["Feb", "610", "2"], ["Mar", "480", "3"], ["Apr", "350", "4"]])
BUS_W = {"A": 68, "B": 68, "C": 76}
LAPS = table(["Runner", "Laps"], [["Ada", "46"], ["Ben", "49"], ["Cy", "47"]])
LAPS_W = {"A": 76, "B": 60}
CLUBS = table(["Club", "Members"], [["Chess", "18"], ["Dance", "42"], ["Drama", "30"], ["Robots", "30"]])
CLUBS_W = {"A": 76, "B": 80}
PIE = {"src": "A1:B5", "type": "pie", "title": "Members of the clubs", "legend": True}

CONCEPTS = [
    concept("charts-from-separate-ranges", "Charts from separate ranges",
            "<p>A table often has more columns than you need. Select only the columns that the question asks for.</p>",
            ["Separate ranges", "Contiguous", "Non-contiguous"],
            ["Find the columns that the question names.", "Drag over the first range, with its heading.", "Hold Ctrl and drag over the next range. Use the same rows.", "Choose Insert > Charts and pick the chart type."],
            SELECT_BOX,
            ("Cakes sold", "<p>This chart uses <strong>A1:A4</strong> and <strong>D1:D4</strong>. Click <strong>Select Data\u2026</strong> to see the ranges.</p>", chart(BAKE, 5, 5, BAKE_W, {"src": "A1:A4,D1:D4", "type": "column", "title": "Cakes sold"}),
             ["The prices and the eggs are not in the chart.", "The heading Sold is in the range, so Excel knows the name of the series."], EXAM_RANGE),
            [("A1:D4", "The chart also draws the prices and the eggs.", "A1:A4,D1:D4"), ("A1:A4,D2:D4", "The ranges start on different rows, so the names and numbers do not match.", "A1:A4,D1:D4")],
            [task("Easy", "How many eggs?", "<p>Make a <strong>bar</strong> chart of the <strong>Eggs</strong> in each <strong>Cake</strong>. Give it the title <strong>Eggs in each cake</strong>.</p>", chart(BAKE, 5, 5, BAKE_W),
                  ["Insert Bar chart: A1:A4,C1:C4", "Give it the title: Eggs in each cake"], "<p>Select A1:A4, add C1:C4 and click Bar. You can also type A1:A4,C1:C4 in the Name Box.</p>")], (1, 2, 3, 4)),
    concept("comparative-charts", "Comparative charts",
            "<p>A comparative chart answers questions such as: which one is bigger, this year or last year?</p>",
            ["Comparative chart", "Clustered", "Switch Row/Column"],
            ["Select the names and two or more columns of numbers.", "Choose Clustered Column, Clustered Bar or Line.", "Look at the groups. Are the bars that you want to compare next to each other?", "If not, choose Switch Row/Column.", "Check that there is a legend."],
            SWITCH_BOX,
            ("Pets in our street", "<p>Click <strong>Switch Row/Column</strong> two times. Which chart is better for comparing dogs then and now?</p>", chart(PETS, 4, 5, PETS_W, {"src": "A1:C4", "type": "column", "title": "Pets in our street", "legend": True}),
             ["With the pets along the axis, the two years stand side by side.", "There are more dogs and rabbits now, but fewer cats."]),
            [("No legend", "Nobody knows which colour is which year.", "Add a legend"), ("Lines between dogs, cats and rabbits", "Pets do not change into each other. A line shows change over time.", "Use columns or bars")],
            [task("Medium", "A chart for the report", "<p>Make a comparative <strong>column</strong> chart of the pets. Add the title <strong>Pets then and now</strong> and the axis titles <strong>Pet</strong> and <strong>Number of pets</strong>.</p>", chart(PETS, 4, 5, PETS_W),
                  ["Insert Column chart: A1:C4", "Give it the title: Pets then and now", "Horizontal title: Pet", "Vertical title: Number of pets"], "<p>The three columns are next to each other, so select A1:C4. Excel adds the legend, because there are two series.</p>")], (5, 6, 7)),
    concept("combination-charts-and-secondary-axis", "Combination charts and the secondary axis",
            "<p>Sometimes two series have different units, such as people and dollars. Give each one its own scale.</p>",
            ["Combination chart", "Primary axis", "Secondary axis"],
            ["Select the names and the two series.", "Choose Combo.", "Make one series columns and the other series a line.", "Tick Secondary Axis for one of them, usually the line.", "Add a title to each axis, with the unit."],
            COMBO_BOX,
            ("Bus riders and fares", "<p>What happens to the riders when the fare goes up? Open <strong>Combo\u2026</strong> and untick Secondary Axis to see why the chart needs it.</p>", chart(BUS, 4, 6, BUS_W, {"src": "A1:C5", "type": "combo", "ser": [{"t": "column"}, {"t": "line", "a2": True}], "title": "Bus riders and fares", "x": "Month", "y": "Riders", "y2": "Fare ($)", "legend": True}),
             ["When the fare goes up, fewer people take the bus.", "Without the secondary axis, the fare is a flat line at the bottom."], TITLE_BOX),
            [("Both series on the secondary axis", "They share one scale again, so nothing is better.", "Move only one series"), ("Axis titles that say \u201cAxis Title\u201d", "The reader cannot tell which scale is which.", "Riders on the left, Fare ($) on the right")],
            [task("Medium", "Make it again", "<p>Make a combination chart of the table: <strong>Riders</strong> as columns, and <strong>Fare ($)</strong> as a line on the secondary axis. Add the title <strong>Riders and fares</strong> and three axis titles.</p>", chart(BUS, 4, 6, BUS_W),
                  ["Insert Combo chart: A1:C5", "Combo: Riders = Column, Fare ($) = Line (secondary axis)", "Give it the title: Riders and fares", "Horizontal title: Month", "Vertical title: Riders", "Secondary title: Fare ($)"], "<p>The secondary title is in + Elements only after you tick Secondary Axis.</p>")], (8, 9, 10)),
    concept("axis-scale-and-intervals", "Axis scale and intervals",
            "<p>The scale decides how a chart looks, so an exam question often gives you the numbers to use.</p>",
            ["Scale", "Axis minimum", "Axis maximum", "Interval"],
            ["Double-click the numbers on the axis.", "Type the minimum and the maximum.", "Type the interval in the Major unit box.", "Check that you can see every value."],
            SCALE_BOX,
            ("Laps in one hour", "<p>Ben looks much faster than Ada. Change the minimum to <strong>0</strong> and the major unit to <strong>10</strong>. Is he?</p>", chart(LAPS, 3, 5, LAPS_W, {"src": "A1:B4", "type": "column", "title": "Laps in one hour", "x": "Runner", "y": "Laps", "scale": {"y": [45, 50, 1]}}),
             ["The axis starts at 45, so you see only the tops of the columns.", "Ada ran 46 laps and Ben ran 49. That is a difference of 3."], EXAM_SCALE),
            [("Maximum: 48", "Ben's column is cut off, because he ran 49 laps.", "Maximum: 50 or more"), ("Major unit: 1 on a scale from 0 to 50", "There are 51 numbers on the axis, and nobody can read them.", "Major unit: 10")],
            [task("Easy", "A fair chart", "<p>Change the scale: from <strong>0</strong> to <strong>60</strong>, with an interval of <strong>15</strong>.</p>", chart(LAPS, 3, 5, LAPS_W, {"src": "A1:B4", "type": "column", "title": "Laps in one hour", "x": "Runner", "y": "Laps", "scale": {"y": [45, 50, 1]}}),
                  ["Primary scale: 0 to 60, interval 15"], "<p>The axis shows 0, 15, 30, 45 and 60. Now the three columns look almost the same.</p>")], (11, 12, 13, 14)),
    concept("chart-labels", "Chart labels",
            "<p>A label puts the name or the number on the chart, so the reader does not have to guess.</p>",
            ["Category name", "Value", "Percentage", "Label position"],
            ["Read what the question asks for: a name, a value or a percentage.", "Open the label options.", "Tick those boxes and untick the others.", "Choose the label position.", "Take the legend away if the names are on the slices."],
            LABEL_BOX,
            ("Four school clubs", "<p>Add the <strong>category name</strong> and the <strong>value</strong> to each slice. Then take the legend away.</p>", chart(CLUBS, 3, 6, CLUBS_W, PIE),
             ["There are 120 members in the four clubs.", "Dance has 42 members, so its percentage is 35%."]),
            [("A legend and category names", "The same names are there twice.", "Use one of them"), ("Percentages on a line chart", "The points are not parts of a whole, so Excel does not have this label.", "Use values")],
            [task("Medium", "Shares, not numbers", "<p>Show the <strong>category name</strong> and the <strong>percentage</strong> at the <strong>Inside End</strong>. Take the legend away.</p>", chart(CLUBS, 3, 6, CLUBS_W, PIE),
                  ["Labels: Category name, Percentage (Inside End)", "Turn the legend off"], "<p>The labels are Chess 15%, Dance 35%, Drama 25% and Robots 25%. Together they make 100%.</p>")], (15, 16, 17)),
    concept("pull-out-a-pie-sector", "Pull out a pie sector",
            "<p>A sector that is pulled out says: look at me. Use it for one sector only.</p>",
            ["Sector", "Pie explosion"],
            ["Click the pie. Every slice is selected.", "Click the slice that you want. Now only that slice is selected.", "Drag it away from the centre, or type a percentage.", "Check that no other slice moved."],
            PULL_BOX,
            ("Look at Chess", "<p>The smallest club needs more members. Change the percentage in <strong>Pull Out\u2026</strong> and watch the pie.</p>", chart(CLUBS, 3, 6, CLUBS_W, PIE | {"legend": False, "lab": {"name": True, "pct": True, "pos": "out"}, "out": {"0": 20}}),
             ["Chess is still 15% of the pie.", "The other slices stay together."], EXAM_SECTOR),
            [("Dragging after only one click", "The whole pie comes apart.", "Click the slice again, then drag"), ("Pulling out three slices", "The reader does not know where to look.", "Pull out one slice")],
            [task("Easy", "Look at Robots", "<p>Put Chess back in the pie. Then pull out only <strong>Robots</strong>.</p>", chart(CLUBS, 3, 6, CLUBS_W, PIE | {"legend": False, "lab": {"name": True, "pct": True, "pos": "out"}, "out": {"0": 20}}),
                  ["Pull out Chess: 0%", "Pull out Robots: 20%"], "<p>0% puts a slice back. Any number bigger than 0 pulls Robots out.</p>")], (18, 19)),
]


def main():
    used = [t["term"] for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted(T) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    out = {"title": "Section 8 Notes: Exam Charts",
           "summary": "Notes for Excel Advanced Section 8: separate ranges, comparative and combination charts, the secondary axis, axis scales, labels and pie sectors.",
           "concepts": CONCEPTS}
    (XC / "notes-8.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-8.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
