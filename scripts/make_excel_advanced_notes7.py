"""Builds content/excel-advanced/notes-7.json (Excel Advanced, Section 7 notes). Run: python3 scripts/make_excel_advanced_notes7.py  (after make_excel_advanced_section7.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_advanced_section7.py, and the lesson pictures. Its data is different from the
lessons'. Each practice solution is worked out by the page engine (needs node), so the notes cannot disagree with the sheets."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import XC  # noqa: E402
from make_excel_advanced_notes1 import solve  # noqa: E402
from make_excel_advanced_section7 import T, REM, SUM_BOX, SUB_BOX, GROUP_BOX, PIVOT_BOX, WIDE_BOX, VALUE_BOX, CHART_BOX, EXAM_SORT, EXAM_LEVEL, EXAM_CHART, FRESH_BOX, table, data, below, subs, bold_totals, pivot  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-7.json").read_text(encoding="utf-8"))["lessons"]}


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows=None):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows or {}), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]} | ({"excel": example[4]} if len(example) > 4 else {}),
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


BOOKS = [["Atlas", "Used", "6"], ["Comic", "New", "4"], ["Diary", "Used", "3"], ["Novel", "Used", "9"]]
LAPS = [["Ana", "Blue", "12"], ["Raj", "Green", "15"], ["Eve", "Blue", "18"], ["Tom", "Green", "9"]]
PIES = [["Apple", "Sat", "7"], ["Cherry", "Sat", "5"], ["Apple", "Sun", "9"], ["Cherry", "Sun", "4"], ["Plum", "Sun", "6"]]
PIES_W = {"A": 76, "B": 60, "C": 60}
TOY = [["Kite", "Shop", "8"], ["Kite", "Web", "3"], ["Yo-yo", "Shop", "6"], ["Yo-yo", "Web", "11"], ["Puzzle", "Web", "5"]]
TAXI = [["Ben", "City", "10"], ["Ben", "Airport", "42"], ["Sia", "City", "14"], ["Sia", "City", "12"], ["Ben", "City", "8"]]
JUMP = [["Kim", "Try 1", "3"], ["Kim", "Try 2", "4"], ["Leo", "Try 1", "5"], ["Leo", "Try 2", "2"]]
gc, gs, gt = subs(["Room", "Item", "Cost"], [["Hall", "Lamp", "40"], ["Hall", "Rug", "60"], ["Study", "Desk", "90"]], 0, [2])

CONCEPTS = [
    concept("the-subtotal-function", "The SUBTOTAL function",
            "<p>SUBTOTAL does the same jobs as SUM, AVERAGE and COUNT, but it follows the filter.</p>",
            ["SUBTOTAL", "Function number", "Hidden row"],
            ["Put the formula above the list, so that a filter never hides it.", "Choose the function number: 9 for a total, 1 for an average, 3 to count text.", "Type the range of the column.", "Filter the list and watch the answer change."],
            SUM_BOX,
            ("Second-hand books", "<p>Filter column B to show only <strong>Used</strong>. Watch B1 and B2.</p>", data(below({"A1": "SUM", "B1": "=SUM(C5:C8)", "A2": "SUBTOTAL", "B2": "=SUBTOTAL(9,C5:C8)"}, ["Book", "Type", "Price"], BOOKS), 4, 9, [], {"A": 92, "B": 84, "C": 68}, head=4, sort=True, filter={"box": "A4:C8"}),
             ["SUM stays at 22, because it adds the hidden row too.", "SUBTOTAL changes to 18: 6 + 3 + 9."]),
            [("=SUBTOTAL(C5:C8)", "The function number is missing.", "=SUBTOTAL(9,C5:C8)"), ("=SUBTOTAL(2,A5:A8) to count names", "2 counts only numbers, so it shows 0.", "=SUBTOTAL(3,A5:A8)")],
            [task("Easy", "The swimmers", "<p>In <strong>B1</strong>, work out the average number of laps for the rows that show. Then filter the list to show only the <strong>Blue</strong> team.</p>", data(below({"A1": "Average"}, ["Name", "Team", "Laps"], LAPS), 4, 9, [], {"A": 84, "B": 76, "C": 60}, head=4, sort=True, target=["B1"]),
                  ["B1: =SUBTOTAL(1,C5:C8)", "Filter A4:C8 by B: Blue"], "<p>1 is AVERAGE. With the filter on, B1 shows <strong>15</strong>, the average of 12 and 18.</p>")], (1, 2, 3, 4)),
    concept("add-subtotals-to-a-list", "Add subtotals to a list",
            "<p>The Subtotal box adds a total under each group. It works only when the list is sorted by the group.</p>",
            ["Subtotal", "Grand total", "At each change in"],
            ["Sort the list by the group column.", "Click a cell in the list and open Data > Outline > Subtotal.", "Choose the group column in At each change in.", "Choose the function, and tick the columns to total."],
            SUB_BOX,
            ("Pies at a weekend market", "<p>Sort by <strong>Pie</strong>. Then add the total <strong>Sold</strong> for each pie.</p>", data(table(["Pie", "Day", "Sold"], PIES), 4, 11, ["outline", "subt"], {"A": 108, "B": 60, "C": 64}, sort=True),
             ["Apple has 16, Cherry has 9 and Plum has 6.", "The grand total is 31."], EXAM_SORT),
            [("Subtotals on a list that is not sorted", "The same pie can get two or three subtotals.", "Sort by the group column first"), ("Typing the totals in new rows", "The totals do not change when the data changes.", "Let the Subtotal box write the formulas")],
            [task("Medium", "The average pie", "<p>Show the <strong>average</strong> number sold for each <strong>Day</strong>. The days must be in order from A to Z.</p>", data(table(["Pie", "Day", "Sold"], PIES), 4, 10, ["outline", "subt"], {"A": 76, "B": 108, "C": 76}, sort=True),
                  ["Sort A2:C6 by B: A to Z", "Subtotal A1:C6 at each change in B: Average of C"], "<p>Sort by Day first. At each change in: Day. Use function: Average.</p>", {"C4": "6"})], (5, 6, 7)),
    concept("groups-and-outlines", "Groups and outlines",
            "<p>Groups hide the details, so that a reader sees the totals first.</p>",
            ["Group", "Outline", "Outline level"],
            ["Select the detail rows, but not the total row.", "Choose Data > Outline > Group.", "Click the \u2212 button to close a group and the + button to open it.", "Click 1, 2 or 3 to change every group at once."],
            GROUP_BOX,
            ("New things for two rooms", "<p>Click <strong>1</strong>, <strong>2</strong> and <strong>3</strong> at the top left of the sheet.</p>", data(gc, 4, 8, ["outline", "subt"], {"A": 104, "B": 68, "C": 64}, sort=True, bold=bold_totals(gc, gt), state=gs),
             ["Level 2 shows Hall Total (100), Study Total (90) and the grand total (190).", "The totals stay the same when the rows are hidden."], EXAM_LEVEL),
            [("Grouping the total row with the details", "The total disappears when you close the group.", "Group only the rows above the total"), ("Deleting rows to make a list shorter", "The data is gone and the totals change.", "Group the rows and close the group")],
            [task("Easy", "A packed lunch", "<p>Group the rows with the food, then close the group. Only the heading and the total should show.</p>", data(table(["Food", "Cost"], [["Bread", "2"], ["Cheese", "3"], ["Fruit", "1"], ["Total", "=SUM(B2:B4)"]]), 3, 7, ["outline"], {"A": 80, "B": 60}, bold=["A1", "B1", "A5"]),
                  ["Group rows 2:4", "Show level 1"], "<p>Select A2:A4 and click Group. The total row stays out of the group. Then click 1, or the \u2212 button.</p>")], (8, 9, 10)),
    concept("your-first-pivot-table", "Your first pivot table",
            "<p>A pivot table answers questions such as: how much for each one? It makes a new table, and your list stays as it is.</p>",
            ["Pivot table", "Source data", "PivotTable Fields", "Values area"],
            ["Check the list: a heading on every column, and no empty rows.", "Click a cell in the list and choose Insert > PivotTable.", "Check the range and click OK.", "Tick the field for the groups.", "Tick the field with the numbers."],
            PIVOT_BOX,
            ("The toy shop", "<p>Make a pivot table with the total <strong>Sold</strong> for each <strong>Toy</strong>.</p>", pivot(table(["Toy", "Place", "Sold"], TOY), 4, 7, {"A": 76, "B": 68, "C": 60}),
             ["Kite has 11, Puzzle has 5 and Yo-yo has 17.", "The names are in order from A to Z, even though the list is not sorted."]),
            [("A list with an empty heading", "Excel says that the field name is not valid.", "Type a heading for every column"), ("Typing a new number over a total", "Excel does not let you change it.", "Change the list, then refresh")],
            [task("Easy", "Shop or web?", "<p>Make a pivot table that shows the total <strong>Sold</strong> for each <strong>Place</strong>.</p>", pivot(table(["Toy", "Place", "Sold"], TOY), 4, 7, {"A": 76, "B": 68, "C": 60}),
                  ["Pivot table from A1:C6", "Pivot rows: Place", "Pivot values: Sum of Sold"], "<p>Tick Place and Sold. The shop sold 14 toys and the website sold 19.</p>")], (11, 12, 13, 14)),
    concept("pivot-table-rows-and-columns", "Rows and columns",
            "<p>With a field in Rows and a field in Columns, you can compare two things at once.</p>",
            ["Rows area", "Columns area", "Pivot"],
            ["Put the field with the most different values in Rows.", "Put the other field in Columns.", "Put the numbers in Values.", "Is the table hard to read? Swap the two fields."],
            WIDE_BOX,
            ("Toys and places", "<p>Add <strong>Place</strong> to Columns. Then try it in Rows, under Toy.</p>", pivot(table(["Toy", "Place", "Sold"], TOY), 4, 7, {"A": 76, "B": 68, "C": 60}, {"from": "A1:C6", "rows": ["Toy"], "values": ["Sum of Sold"]}),
             ["In Columns, Shop and Web are beside each other, so they are easy to compare.", "In Rows, each toy has its places under it."]),
            [("20 cities in Columns", "The table is too wide for the screen.", "Cities in Rows"), ("Animal above Zone in Rows", "Each animal becomes a group with one zone in it.", "Zone first, then Animal")],
            [task("Medium", "The taxi drivers", "<p>Make a pivot table with one row for each <strong>Driver</strong>, one column for each <strong>Trip</strong>, and the total <strong>Fare</strong>.</p>", pivot(table(["Driver", "Trip", "Fare"], TAXI), 4, 7, {"A": 72, "B": 80, "C": 60}),
                  ["Pivot table from A1:C6", "Pivot rows: Driver", "Pivot columns: Trip", "Pivot values: Sum of Fare"], "<p>Sia has an empty cell under Airport, because she has no airport trips in the list.</p>")], (15, 16, 17)),
    concept("filter-calculate-and-refresh", "Filter, calculate and refresh",
            "<p>Choose which records count, choose the calculation, and make sure that the numbers are up to date.</p>",
            ["Filters area", "Value Field Settings", "Refresh"],
            ["Put a field in Filters and choose the items to show.", "Open Value Field Settings to choose Average, Count, Max or Min.", "Refresh after the list changes.", "Use Change Data Source when there are new rows under the list."],
            VALUE_BOX,
            ("Taxi fares", "<p>Change <strong>Sum of Fare</strong> to <strong>Average</strong>. Then put <strong>Trip</strong> in Filters and show only <strong>City</strong>.</p>", pivot(table(["Driver", "Trip", "Fare"], TAXI), 4, 7, {"A": 72, "B": 80, "C": 60}, {"from": "A1:C6", "rows": ["Driver"], "values": ["Sum of Fare"]}),
             ["Ben's average is 20 with the airport trip and 9 without it.", "With the filter on, the grand total is 11: the average of four city trips."], FRESH_BOX),
            [("Count of Fare when you want a total", "There is text in the Fare column.", "Fix the text, refresh, then choose Sum"), ("Clicking Refresh for new rows under the list", "The pivot table still reads the old range.", "Change Data Source")],
            [task("Medium", "One more trip", "<p>There is a new trip in row 6, but the pivot table does not show it. Make the pivot table use the whole list.</p>", pivot(table(["Driver", "Trip", "Fare"], TAXI), 4, 7, {"A": 72, "B": 80, "C": 60}, {"from": "A1:C5", "rows": ["Driver"], "values": ["Sum of Fare"]}),
                  ["Pivot source A1:C6"], "<p>Click Change Data Source and type A1:C6. Ben's total changes from 52 to 60.</p>"),
             task("Challenge", "The longest city trip", "<p>Show the <strong>highest</strong> fare for each driver, for <strong>City</strong> trips only.</p>", pivot(table(["Driver", "Trip", "Fare"], TAXI), 4, 7, {"A": 72, "B": 80, "C": 60}),
                  ["Pivot table from A1:C6", "Pivot rows: Driver", "Pivot values: Max of Fare", "Pivot filters: Trip", "Show only Trip: City"], "<p>Max finds the highest number. Ben's highest city fare is 10 and Sia's is 14. The grand total is 14, because it is the highest of them all.</p>")], (18, 19, 20, 21)),
    concept("pivot-charts", "Pivot charts",
            "<p>A pivot chart draws the pivot table. Move a field and the picture changes.</p>",
            ["Pivot chart", "Axis (Categories)", "Legend (Series)"],
            ["Build the pivot table first.", "Click a cell in it and choose PivotChart.", "Choose the chart type.", "Add a chart title and axis titles.", "Swap Rows and Columns if the chart does not answer your question."],
            CHART_BOX,
            ("The long jump", "<p>Swap <strong>Name</strong> and <strong>Try</strong>. Which chart shows who won each try?</p>", pivot(table(["Name", "Try", "Metres"], JUMP), 4, 6, {"A": 68, "B": 64, "C": 72}, {"from": "A1:C5", "rows": ["Name"], "cols": ["Try"], "values": ["Sum of Metres"], "chart": {"type": "column", "title": "Long jump results"}}),
             ["With Try in Rows, the two people are beside each other for each try.", "Leo won the first try and Kim won the second."], EXAM_CHART),
            [("Looking for the grand total in the chart", "A pivot chart does not draw totals.", "Read the total in the pivot table"), ("Choosing a scatter chart", "Excel cannot make one from a pivot table.", "Choose a column, bar, line or pie chart")],
            [task("Medium", "The jump chart", "<p>Make a pivot table with <strong>Try</strong> in Rows, <strong>Name</strong> in Columns and <strong>Metres</strong> in Values. Draw a <strong>bar</strong> chart with the title <strong>Who jumped further?</strong></p>", pivot(table(["Name", "Try", "Metres"], JUMP), 4, 6, {"A": 68, "B": 64, "C": 72}),
                  ["Pivot table from A1:C5", "Pivot rows: Try", "Pivot columns: Name", "Pivot values: Sum of Metres", "Pivot chart: Bar", "Pivot chart title: Who jumped further?"], "<p>Build the table, click PivotChart, change the type to Bar, then type the title in + Elements.</p>")], (22, 23, 24)),
]


def main():
    used = [t["term"] for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted(T) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    out = {"title": "Section 7 Notes: Summarising Data",
           "summary": "Notes for Excel Advanced Section 7: SUBTOTAL, subtotals and groups, then pivot tables, filters, averages, Refresh and pivot charts.",
           "concepts": CONCEPTS}
    (XC / "notes-7.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-7.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
