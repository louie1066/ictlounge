"""Builds content/excel-course/notes-7.json (Excel Basic, Section 7 notes). Run: python3 scripts/make_excel_notes7.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" boxes from make_excel_section7.py. All numbers are made up.
Every practice sheet can make a chart ("charts": true). A solution is a locked sheet with its chart (generate.py, pc_sheet_solution).
Each practice task keeps the solution lines it was made from in OPS, and the build checks that the engine (js/excel-course.js) turns the
starter into exactly the solution's chart (see check_with_engine)."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section6 import table, bold_head  # noqa: E402
from make_excel_section7 import (T, REM, INSERT_BOX, LINE_BOX, PIE_BOX, ELEMENTS_BOX, sheet as lesson_sheet, ch, BOOKS, VISITS,  # noqa: E402
                                 DAY, RAIN, W2)

ROOT = Path(__file__).resolve().parent.parent
IMG = {
    "why": img("why-charts-help", "The same five numbers shown two ways. On the left, a table of how many books five pupils read: Ana 4, Ben 7, Cai 2, Dee 5 and Eli 6. On the right, a column chart of the same numbers, where Ben's tall column and Cai's short column stand out at once"),
    "series": img("series-and-categories", "A data range A1:B6 with its parts labelled. Column A holds the categories, the names Ana to Eli, which become the labels under the columns. Column B holds the series Books, which becomes the height of each column. The heading Books becomes the chart title"),
    "bar": img("column-vs-bar", "The same club numbers drawn twice. In the column chart the long club names under the columns are squashed and hard to read. In the bar chart the names Chess club, Football club, Art and craft club, Coding club and School choir sit at the left in full, with a sideways bar for each"),
    "line": img("line-chart-trend", "A line chart of a bean plant's height over six weeks: 2, 4, 7, 9, 12 and 14 centimetres. Each value is a dot, the dots are joined by a line, and an arrow along the line is labelled trend: going up"),
    "pie": img("pie-chart-day", "A pie chart of the 24 hours in a school day: Sleep 9 hours is the biggest slice, then School 7, Play 3, Homework 2, Meals 2 and Other 1. A legend under the pie says which colour is which activity"),
    "choose": img("choose-a-chart", "A decision diagram for choosing a chart. Comparing separate things leads to a column or bar chart. Change over time leads to a line chart. Parts of a whole leads to a pie chart. A small picture of each chart is beside its answer"),
    "elements": img("chart-elements", "A column chart of monthly rain with its parts labelled: the chart title Rain each month at the top, the vertical axis title Rain (mm) up the side, the horizontal axis title Month under the chart, and the plus button, Chart Elements, at the top right with a menu of tick boxes for Chart Title, Axis Titles, Legend and Data Labels"),
    "legend": img("chart-legend", "Two column charts. The first has two series, Goals in blue and Assists in orange, and a legend under it that names the colours. The second has one series and no legend, because its title already says what the columns are"),
}
OPS = {}   # practice title -> the solution lines it was made from (checked against the engine, not written to the JSON)


def terms(*words):
    return [{"term": w, "say": T[w][0]} for w in words]


def task(level, title, text, cells, cols, rows, ops, solution_chart, explain, start_chart=None, widths=None):
    """A practice task: the starter (with start_chart, if any) and a locked solution sheet with the chart the ops make."""
    OPS[title] = "\n".join(ops)
    starter = lesson_sheet(cells, cols, rows, widths=widths, chart=start_chart)
    sol = {"cells": cells, "cols": cols, "rows": rows, "fmt": bold_head(cols), "chart": solution_chart}
    if widths:
        sol["widths"] = widths
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": sol, "explain": explain}


FRUIT = table(["Fruit", "Sold"], [["Apple", 12], ["Pear", 7], ["Banana", 15], ["Plum", 5]])
BAKE = table(["Month", "Cakes", "Pies"], [["Jan", 14, 9], ["Feb", 11, 12], ["Mar", 16, 8]])
SPORT = table(["Sport", "Pupils"], [["Table tennis", 14], ["Basketball", 22], ["Swimming", 18], ["Gymnastics", 9]])
STEPS = table(["Day", "Steps"], [["Mon", 6200], ["Tue", 8100], ["Wed", 5400], ["Thu", 9000], ["Fri", 7300]])
TEMPS = table(["Month", "Temp (\u00b0C)"], [["Mar", 9], ["Apr", 12], ["May", 15], ["Jun", 18], ["Jul", 21]])
LUNCH = table(["Lunch", "Pupils"], [["Pasta", 11], ["Salad", 4], ["Curry", 8], ["Soup", 5]])
CLUB = table(["Term", "Members"], [["Autumn", 18], ["Spring", 24], ["Summer", 31]])
WT = {"A": 120, "B": 84}
WTEMP = {"A": 84, "B": 110}
WBAKE = {"A": 76, "B": 76, "C": 70}

CONCEPTS = [
    {"id": "making-a-chart", "lesson": "why-charts-help", "title": "Making a chart from a data range",
     "intro": "<p>A <strong>chart</strong> is a picture of the numbers in a table. It is drawn from a <strong>data range</strong>: select the numbers and their headings. "
              "Each column of numbers is a <strong>series</strong>, and the first column gives the <strong>categories</strong>, the labels.</p>",
     "terms": terms("Chart", "Data range", "Series", "Category"),
     "steps": ["Select the data, headings included: drag across it, or click one cell inside the table.",
               "Click Insert > Charts and choose a chart, or press Alt + F1 for a quick column chart.",
               "Check that every row of the table is in the chart, and that the labels are right.",
               "Change a number in the table: the chart changes too."],
     "images": [IMG["why"], IMG["series"]],
     "example": {"excel": INSERT_BOX, "title": "Books read",
                 "intro": "<p>Click A2 and click Column. Then change Cai's 2 in B4 to 9 and watch the chart.</p>",
                 "sheet": lesson_sheet(BOOKS, 2, 6, widths=W2),
                 "explain": ["Excel finds the whole table, A1:B6, from one cell.", "Books, the heading of the series, becomes the chart title.", "The chart changes as soon as a number changes."]},
     "mistakes": [{"wrong": "Leaving the headings out of the range", "why": "Excel calls the series Series1 and the title says Chart Title.", "right": "Select the headings too, such as A1:B6"},
                  {"wrong": "Missing the last row", "why": "The chart leaves out that row's data.", "right": "Check the range, or click one cell and let Excel find the table"},
                  {"wrong": "Selecting the total row too", "why": "The total is drawn as one more, very tall column.", "right": "Select only the rows you want to draw"}],
     "practice": [
         task("Easy", "Fruit sold", "<p>Make a <strong>column</strong> chart of <strong>A1:B5</strong>.</p>", FRUIT, 2, 5, ["Chart A1:B5: Column"],
              ch("column", "A1:B5", "Sold"), "<p>Click A2 and click Column. Banana's column is the tallest, and the title is the heading Sold.</p>", widths=W2),
         task("Medium", "Headings left out", "<p>This chart was made from <strong>A2:B5</strong>, so its title says Chart Title. Make it again from <strong>A1:B5</strong>, headings included.</p>",
              FRUIT, 2, 5, ["Chart A1:B5: Column"], ch("column", "A1:B5", "Sold"),
              "<p>Type A1:B5 in the Name Box, press Enter and click Column. With the headings in the range, Excel uses Sold as the title.</p>",
              start_chart=ch("column", "A2:B5", "Chart Title"), widths=W2),
         task("Challenge", "Two series", "<p>Make one <strong>column</strong> chart of the cakes and the pies, <strong>A1:C4</strong>.</p>", BAKE, 3, 4, ["Chart A1:C4: Column"],
              ch("column", "A1:C4", "Chart Title", legend=True),
              "<p>Click A2 and click Column. Each month gets two columns, and Excel adds a legend to say which colour is cakes and which is pies.</p>", widths=WBAKE),
     ],
     "remember": REM[1]},
    {"id": "column-bar-and-line", "lesson": "line-charts", "title": "Column, bar and line charts",
     "intro": "<p>A <strong>column chart</strong> has upright bars and a <strong>bar chart</strong> has sideways bars: both compare amounts, and bars suit long labels. "
              "The <strong>axes</strong> hold the labels and the scale. A <strong>line chart</strong> joins <strong>data points</strong> to show the <strong>trend</strong> over time.</p>",
     "terms": terms("Column chart", "Bar chart", "Axis", "Line chart", "Trend", "Data point"),
     "steps": ["To compare separate things, use a column chart, or a bar chart when the labels are long.",
               "For change over time, check that the times are in order in the table, then use a line chart.",
               "Insert > Charts: Insert Column or Bar Chart, or Insert Line or Area Chart.",
               "In a bar chart, the first row of the table is at the bottom."],
     "images": [IMG["bar"], IMG["line"]],
     "example": {"excel": LINE_BOX, "title": "Website visitors",
                 "intro": "<p>Click A2 and click Line. Then click Column, and Bar, to compare the same numbers.</p>",
                 "sheet": lesson_sheet(VISITS, 2, 7, widths=W2),
                 "explain": ["The line shows the trend: up, with a dip in March.", "The columns compare each month, but the trend is harder to see.", "The bar chart puts Jan at the bottom."]},
     "mistakes": [{"wrong": "A line chart of separate things, like favourite colours", "why": "The line suggests a change over time that is not there.", "right": "Use a column or bar chart"},
                  {"wrong": "Times out of order in the table", "why": "The line jumps about, because points are drawn in row order.", "right": "Sort the times into order first"},
                  {"wrong": "A column chart with long labels", "why": "The labels are cut short or squashed.", "right": "Change it to a bar chart"}],
     "practice": [
         task("Easy", "Long sport names", "<p>The sport names are long. Make a <strong>bar</strong> chart of <strong>A1:B5</strong>.</p>", SPORT, 2, 5, ["Chart A1:B5: Bar"],
              ch("bar", "A1:B5", "Pupils"), "<p>Click A2 and click Bar. The names sit at the left in full, and Table tennis, the first row, is at the bottom.</p>", widths=WT),
         task("Medium", "Steps each day", "<p>Show how the number of steps changed from Monday to Friday: a <strong>line</strong> chart of <strong>A1:B6</strong>.</p>", STEPS, 2, 6,
              ["Chart A1:B6: Line"], ch("line", "A1:B6", "Steps"), "<p>Click A2 and click Line. The line dips on Wednesday and peaks on Thursday.</p>", widths=W2),
         task("Challenge", "Wrong chart for the months", "<p>This column chart shows the temperature each month. Change it to the chart that shows <strong>change over time</strong>.</p>",
              TEMPS, 2, 6, ["Change chart type: Line"], ch("line", "A1:B6", "Temp (\u00b0C)"),
              "<p>Use Change Chart Type and choose Line. The months are times in order, so the line shows the warming trend.</p>",
              start_chart=ch("column", "A1:B6", "Temp (\u00b0C)"), widths=WTEMP),
     ],
     "remember": REM[2] + REM[3][:1]},
    {"id": "pie-and-choosing", "lesson": "choosing-the-right-chart", "title": "Pie charts, and choosing the right chart",
     "intro": "<p>A <strong>pie chart</strong> shows parts of a whole: each row is a <strong>slice</strong>, and <strong>data labels</strong> write the values on it. "
              "Choose the <strong>chart type</strong> by what the data shows. <strong>Recommended Charts</strong> suggests some, and <strong>Change Chart Type</strong> switches later.</p>",
     "terms": terms("Pie chart", "Slice", "Data labels", "Chart type", "Recommended Charts", "Change Chart Type"),
     "steps": ["Ask what the numbers show: comparing things, change over time, or parts of a whole.",
               "Compare: column or bar. Over time: line. Parts of a whole: pie, with about 6 slices or fewer.",
               "Insert > Recommended Charts shows charts that suit your data.",
               "To switch, click the chart and use Chart Design > Change Chart Type."],
     "images": [IMG["pie"], IMG["choose"]],
     "example": {"excel": PIE_BOX, "title": "A school day",
                 "intro": "<p>Click A2 and click Pie. Then click the + on the chart and tick Data Labels.</p>",
                 "sheet": lesson_sheet(DAY, 2, 7, widths=W2),
                 "explain": ["The six slices make the whole day: 24 hours.", "The legend names each slice.", "Data labels write the hours on the slices."]},
     "mistakes": [{"wrong": "A pie of numbers that are not parts of a whole", "why": "The slices suggest a whole that does not exist, like test scores.", "right": "Use a column or bar chart"},
                  {"wrong": "A pie with two columns of numbers", "why": "A pie shows the first series only, so the second is lost.", "right": "Make one pie for each series, or use a column chart"},
                  {"wrong": "Too many slices", "why": "Thin slices are hard to tell apart.", "right": "Keep to about 6 slices, or use a bar chart"}],
     "practice": [
         task("Easy", "Lunch choices", "<p>Make a <strong>pie</strong> chart of the lunch choices, <strong>A1:B5</strong>.</p>", LUNCH, 2, 5, ["Chart A1:B5: Pie"],
              ch("pie", "A1:B5", "Pupils", legend=True), "<p>Click A2 and click Pie. Pasta is the biggest slice, and the legend names each lunch.</p>", widths=W2),
         task("Medium", "Show the numbers", "<p>Turn on the <strong>data labels</strong> on this pie.</p>", LUNCH, 2, 5, ["Data labels: on"],
              ch("pie", "A1:B5", "Pupils", legend=True, labels=True), "<p>Click the + on the chart and tick Data Labels. Each slice now shows its number of pupils.</p>",
              start_chart=ch("pie", "A1:B5", "Pupils", legend=True), widths=W2),
         task("Challenge", "Pick the chart", "<p>The table shows how many members a club had each term. Choose the right chart type and make it from <strong>A1:B4</strong>.</p>",
              CLUB, 2, 4, ["Chart A1:B4: Line"], ch("line", "A1:B4", "Members"),
              "<p>The terms are times in order, so a line chart shows how the club grew. A column chart would work too, but a pie would not: the terms are not parts of a whole.</p>", widths=W2),
     ],
     "remember": REM[4][:2] + REM[5][:1]},
    {"id": "titles-and-legends", "lesson": "titles-axis-labels-and-legends", "title": "Titles, axis titles and legends",
     "intro": "<p>A <strong>chart title</strong> says what a chart shows, and an <strong>axis title</strong> says what an axis means, with its units. "
              "The <strong>legend</strong> is the key to the colours. Add them all with <strong>Chart Elements</strong>, the + beside a chart.</p>",
     "terms": terms("Chart title", "Axis title", "Legend", "Chart Elements"),
     "steps": ["Click the chart, then click the + beside it (Chart Elements).",
               "Tick Chart Title and Axis Titles, then click each title and type your own words.",
               "Put the units in the axis titles, such as Rain (mm).",
               "Keep the legend when there is more than one series or on a pie, and remove it for one series."],
     "images": [IMG["elements"], IMG["legend"]],
     "example": {"excel": ELEMENTS_BOX, "title": "Rain each month",
                 "intro": "<p>Click the + on the chart. Type a chart title, and tick the axis titles: Month and Rain (mm).</p>",
                 "sheet": lesson_sheet(RAIN, 2, 6, widths=W2, chart=ch("column", "A1:B6", "Rain (mm)")),
                 "explain": ["The title says what the chart shows.", "The vertical axis title gives the units, mm.", "One series needs no legend."]},
     "mistakes": [{"wrong": "Leaving the title as \u201cChart Title\u201d", "why": "Nobody can tell what the chart shows.", "right": "Type a title that says what and when, such as Rain each month"},
                  {"wrong": "Axis titles with no units", "why": "15 could be \u00b0C, mm or pupils.", "right": "Put the units in brackets, such as Temperature (\u00b0C)"},
                  {"wrong": "Removing the legend from a chart with two series", "why": "Nobody knows which colour is which.", "right": "Keep the legend whenever there is more than one series"}],
     "practice": [
         task("Easy", "A better title", "<p>Change the chart title to <strong>Fruit sold this week</strong>.</p>", FRUIT, 2, 5, ["Chart title: Fruit sold this week"],
              ch("column", "A1:B5", "Fruit sold this week"), "<p>Click the + on the chart, type Fruit sold this week in the Chart Title box and click OK.</p>",
              start_chart=ch("column", "A1:B5", "Sold"), widths=W2),
         task("Medium", "Units on the axis", "<p>Add the vertical axis title <strong>Temperature (\u00b0C)</strong>.</p>", TEMPS, 2, 6, ["Vertical axis title: Temperature (\u00b0C)"],
              ch("line", "A1:B6", "Temp (\u00b0C)", y="Temperature (\u00b0C)"), "<p>Click the +, tick Vertical axis title, type Temperature (\u00b0C) and click OK.</p>",
              start_chart=ch("line", "A1:B6", "Temp (\u00b0C)"), widths=WTEMP),
         task("Challenge", "One series, no legend", "<p>This chart has one series. Give it the title <strong>Books read</strong> and turn the <strong>legend</strong> off.</p>",
              BOOKS, 2, 6, ["Chart title: Books read", "Legend: off"], ch("column", "A1:B6", "Books read"),
              "<p>Type the title in Chart Elements and untick Legend. With one series, the legend only repeated the title.</p>",
              start_chart=ch("column", "A1:B6", "Chart Title", legend=True), widths=W2),
     ],
     "remember": REM[6][:3]},
]


def check_with_engine():
    """Applies each practice task's solution lines to its starter with js/excel-course.js, and checks the chart equals the solution's."""
    tasks = [{"title": p["title"], "op": OPS[p["title"]], "starter": p["starter"], "solution": p["solution"]} for c in CONCEPTS for p in c["practice"]]
    js = """
const X = require(%s); const tasks = JSON.parse(require("fs").readFileSync(0, "utf8")); let bad = 0;
for (const t of tasks) {
  const st = { cells: X.normSheet(t.starter).cells, fmts: X.startFmts(t.starter), flt: null, chart: X.startChart(t.starter) };
  const ops = X.parseDataOps(t.op);
  if (ops.some(o => !o)) { bad++; console.log("UNKNOWN LINE", t.title); continue; }
  X.applyDataOps(st, ops);
  const want = X.startChart(t.solution), start = X.startChart(t.starter);
  if (JSON.stringify(st.chart) !== JSON.stringify(want)) { bad++; console.log("DIFFERENT FROM THE ENGINE", t.title, JSON.stringify(st.chart), JSON.stringify(want)); }
  else if (JSON.stringify(start) === JSON.stringify(want)) { bad++; console.log("STARTER SAME AS SOLUTION", t.title); }
  else { console.log("ok", t.title); }
}
process.exit(bad ? 1 : 0);""" % json.dumps(str(ROOT / "js" / "excel-course.js"))
    res = subprocess.run(["node", "-e", js], input=json.dumps(tasks), text=True, capture_output=True)
    print(res.stdout + res.stderr)
    if res.returncode:
        sys.exit("notes-7: a practice solution does not match the engine")


def main():
    check_with_engine()
    data = {"title": "Section 7 Notes: Charts",
            "summary": "Detailed notes for Excel Basic Section 7: making a chart from a data range, series and categories, column, bar, line and pie charts, "
                       "choosing the right chart, and chart titles, axis titles and legends, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-7.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-7.json", sum(len(c.get("practice", [])) for c in CONCEPTS), "practice tasks")


if __name__ == "__main__":
    main()
