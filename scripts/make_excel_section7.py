"""Builds content/excel-course/section-7.json (Excel Basic, Section 7 Charts). Run: python3 scripts/make_excel_section7.py
Diagrams: scripts/make_excel_diagrams.py (section_7). Notes: scripts/make_excel_notes7.py. Practice files: scripts/make_excel_practice.py (section_7).

Key word cards and Remember boxes were approved by Mark on 21 Dec 2026 ("approve": a made-up week of weather for the project, the chart
engine as listed, the Mac route through the menus only, and no F11). Every Excel path and shortcut was checked against Microsoft's support
pages (21 Dec 2026): Create a chart from start to finish (select the data, Insert > Recommended Charts; Alt + F1 makes a chart at once,
but it might not be the best chart for the data), Create a chart with Recommended Charts (Insert > Recommended Charts, All Charts),
Add or remove titles in a chart (the + sign to the top right of the chart; Chart Design > Add Chart Element > Chart Title / Axis Titles;
pie and doughnut charts have no axes, so no axis titles), Use a screen reader to add a title, data labels, and a legend to a chart
(Chart Design > Add Chart Element; Legend; Data Labels). A chart made by Alt + F1 is usually a clustered column chart (Microsoft).
All the numbers in this section (books read, goals, a plant's height, the weather week) are made up.
Sheets with "charts": true show the Charts and Chart Design groups (js/excel-course.js, part 4d)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section5 import each  # noqa: E402
from make_excel_section6 import table, bold_head  # noqa: E402


def chart_check(label, fail, **kw):
    """The sheet's chart: kind (column, bar, line, pie, or a list), range, title / x / y (True or text to contain), legend, labels."""
    c = {"type": "chart", "label": label, "fail": fail}
    c.update(kw)
    return c


def value(cell, n, label, fail):
    return {"type": "value", "cell": cell, "is": n, "label": label, "fail": fail}


# Key word cards: (what it means, example, part of the example to highlight). Approved by Mark, 21 Dec 2026.
T = {
    "Chart": ("A picture of the numbers in a table.", "rainfall shown as bars", None),
    "Data range": ("The cells a chart is drawn from, headings included.", "A1:B7", None),
    "Series": ("One set of numbers drawn in a chart, usually one column.", "Rainfall", None),
    "Category": ("The label for each bar or point, usually from the first column.", "Mon, Tue, Wed", None),
    "Column chart": ("Upright bars that compare amounts.", "goals for each player", None),
    "Bar chart": ("Sideways bars, good for long labels.", "names of fruits", None),
    "Axis": ("The line along the side or the bottom, with a scale or labels.", "0, 5, 10, 15", None),
    "Line chart": ("Points joined by a line to show change over time.", "temperature each month", None),
    "Trend": ("The way numbers move over time: up, down or level.", "warmer until July", None),
    "Data point": ("One value on a chart, shown as a dot, bar or slice.", None, None),
    "Pie chart": ("A circle cut into slices that show parts of a whole.", "how you spend a day", None),
    "Slice": ("One part of a pie. A bigger value gets a bigger slice.", None, None),
    "Data labels": ("Numbers or percentages written on the chart.", "25%", None),
    "Chart type": ("The kind of chart: column, bar, line or pie.", None, None),
    "Recommended Charts": ("Charts Excel suggests for your data.", "Insert > Recommended Charts", None),
    "Change Chart Type": ("Switches a chart to another kind without starting again.", "Chart Design > Change Chart Type", None),
    "Chart title": ("The heading that says what the chart shows.", "Rainfall in March (mm)", None),
    "Axis title": ("A label that says what an axis means.", "Temperature (\u00b0C)", None),
    "Legend": ("The key that says which colour is which series.", "\u25a0 Rain \u25a0 Sun", None),
    "Chart Elements": ("The + button beside a chart, used to add titles and the legend.", "+", "+"),
}


def term(word):
    say, eg, mark = T[word]
    t = {"word": word, "say": say}
    if eg:
        t["eg"] = eg
        if mark:
            t["mark"] = mark
    return t


REM = {
    1: ["A chart shows the pattern, the highest and the lowest at a glance.",
        "Select the data and its headings before you make a chart.",
        "Change a number in the table and the chart changes too."],
    2: ["Column and bar charts compare separate things.",
        "To make one, go to Insert > Charts > Insert Column or Bar Chart. Alt + F1 makes a quick column chart.",
        "Choose a bar chart when the labels are long."],
    3: ["Use a line chart when the labels are times in order, such as days, months or years.",
        "Keep the times in order in the table, or the line will jump about.",
        "A line shows a trend more clearly than separate bars."],
    4: ["A pie chart shows one series only.",
        "Use a pie when the parts add up to a whole that means something.",
        "Keep to about 6 slices or fewer, because more are hard to read.",
        "Pie charts have no axes."],
    5: ["To compare things, use a column or bar chart. For change over time, use a line chart. For parts of a whole, use a pie chart.",
        "Recommended Charts is a good place to start, but you choose in the end.",
        "You can change the chart type later."],
    6: ["Every chart needs a title that says what it shows.",
        "Put units in the axis titles, like \u00b0C or mm.",
        "A legend matters when there is more than one series, or on a pie chart.",
        "Pie charts have no axes, so they have no axis titles."],
    7: ["\u201cWeather chart\u201d turns a weather table into a line chart and a column chart, each with a title and axis titles."],
}

# "In Excel" boxes (Microsoft 365 Excel for Windows; Mac where it is different)
INSERT_BOX = {"path": "Insert > Charts > Insert Column or Bar Chart", "win": "Alt + F1 makes a quick chart of the selected data",
              "note": "Select the data first, headings included. <strong>Alt + F1</strong> makes Excel's default chart, usually a column chart. "
                      "On a Mac, use the same buttons on the <strong>Insert</strong> tab."}
BAR_BOX = {"path": "Insert > Charts > Insert Column or Bar Chart > Clustered Bar",
           "note": "The same button holds column and bar charts: the top row of pictures is columns, and the row under it is bars."}
LINE_BOX = {"path": "Insert > Charts > Insert Line or Area Chart > Line",
            "note": "<strong>Line with Markers</strong> puts a dot on every data point, as the charts on this page do."}
PIE_BOX = {"path": "Insert > Charts > Insert Pie or Doughnut Chart > Pie",
           "note": "Select one column of labels and one column of numbers. If you select more number columns, a pie shows only the first one."}
LABELS_BOX = {"path": "Chart Design > Add Chart Element > Data Labels",
              "mouse": "Click the chart, click the <strong>+</strong> button at its top right, and tick <strong>Data Labels</strong>."}
RECOMMEND_BOX = {"path": "Insert > Recommended Charts",
                 "note": "Excel looks at your data and shows a few charts that suit it. Click one to see a preview. "
                         "<strong>All Charts</strong> shows every kind. Click <strong>OK</strong> to insert it."}
CHANGE_BOX = {"path": "Chart Design > Change Chart Type",
              "note": "Click the chart first: the <strong>Chart Design</strong> tab only shows while a chart is selected. Pick a new kind and click <strong>OK</strong>. "
                      "The data stays the same."}
ELEMENTS_BOX = {"path": "Chart Design > Add Chart Element > Chart Title",
                "mouse": "Click the chart, then click the <strong>+</strong> button (Chart Elements) at its top right. Tick <strong>Chart Title</strong>, "
                         "<strong>Axis Titles</strong> or <strong>Legend</strong>.",
                "note": "Then click a title on the chart and type your own words in place of \u201cChart Title\u201d or \u201cAxis Title\u201d."}
AXIS_BOX = {"path": "Chart Design > Add Chart Element > Axis Titles > Primary Vertical",
            "note": "<strong>Primary Horizontal</strong> is the title under the chart, and <strong>Primary Vertical</strong> is the title up the side. "
                    "Pie charts have no axes, so they have no axis titles."}

HOW_CHART = ("<p>On this page, the <strong>Charts</strong> buttons above the sheet make a chart: <strong>Column</strong>, <strong>Bar</strong>, "
             "<strong>Line</strong> and <strong>Pie</strong>. Select the data first: drag across it, or type a range such as <strong>A1:B6</strong> "
             "in the Name Box and press <kbd>Enter</kbd>. The chart appears under the sheet.</p>")
HOW_ELEMENTS = ("<p>On this page, click the <strong>+</strong> on the chart (or <strong>+ Elements</strong> above the sheet) to open Chart Elements. "
                "Tick an element, type its words, then click <strong>OK</strong>.</p>")


def sheet(cells, cols, rows, fmt_=None, open_=(), target=(), widths=None, chart=None):
    s = {"cells": cells, "cols": cols, "rows": rows, "charts": True}
    s["fmt"] = fmt_ if fmt_ is not None else bold_head(cols)
    if open_:
        s["open"] = list(open_)
    if target:
        s["target"] = list(target)
    if widths:
        s["widths"] = widths
    if chart:
        s["chart"] = chart
    return s


def ch(type_, range_, title, x=None, y=None, legend=False, labels=False):
    return {"type": type_, "range": range_, "title": title, "x": x, "y": y, "legend": legend, "labels": labels}


BOOKS = table(["Name", "Books"], [["Ana", 4], ["Ben", 7], ["Cai", 2], ["Dee", 5], ["Eli", 6]])
PETS = table(["Pet", "Votes"], [["Dog", 9], ["Cat", 7], ["Fish", 3], ["Rabbit", 4]])
GOALS = table(["Player", "Goals"], [["Ana", 6], ["Ben", 3], ["Cai", 8], ["Dee", 5]])
GOALS2 = table(["Player", "Goals", "Assists"], [["Ana", 6, 4], ["Ben", 3, 6], ["Cai", 8, 2], ["Dee", 5, 5]])
CLUBS = table(["Club", "Pupils"], [["Chess club", 12], ["Football club", 25], ["Art and craft club", 18], ["Coding club", 15], ["School choir", 21]])
PLANT = table(["Week", "Height (cm)"], [["Week 1", 2], ["Week 2", 4], ["Week 3", 7], ["Week 4", 9], ["Week 5", 12], ["Week 6", 14]])
VISITS = table(["Month", "Visitors"], [["Jan", 120], ["Feb", 150], ["Mar", 140], ["Apr", 190], ["May", 230], ["Jun", 260]])
DAY = table(["Activity", "Hours"], [["Sleep", 9], ["School", 7], ["Homework", 2], ["Play", 3], ["Meals", 2], ["Other", 1]])
TRIP = table(["Trip", "Votes"], [["Zoo", 12], ["Museum", 5], ["Beach", 9], ["Park", 4]])
COLOURS = table(["Colour", "Pupils"], [["Blue", 9], ["Red", 6], ["Green", 4], ["Purple", 7]])
MONEY = table(["Spent on", "Pocket money"], [["Snacks", 4], ["Games", 6], ["Saving", 8], ["Gifts", 2]])
RAIN = table(["Month", "Rain (mm)"], [["Jan", 78], ["Feb", 55], ["Mar", 61], ["Apr", 42], ["May", 48]])
WEATHER = table(["Day", "Max temp (\u00b0C)", "Rain (mm)"], [["Mon", 14, 2], ["Tue", 16, 0], ["Wed", 15, 5], ["Thu", 11, 12], ["Fri", 12, 8], ["Sat", 17, 1], ["Sun", 19, 0]])
W2 = {"A": 84, "B": 96}
WCLUB = {"A": 150, "B": 84}
WPLANT = {"A": 84, "B": 116}
WMONEY = {"A": 96, "B": 124}
WWEATHER = {"A": 64, "B": 132, "C": 100}


def lessons():
    out = []

    # ---------- Lesson 1: Why charts help ----------
    out.append({
        "id": "why-charts-help", "title": "Why Charts Help",
        "summary": "See why a chart is easier to read than a table of numbers, make your first chart from a data range, and watch it change when a number changes.",
        "steps": [
            {"type": "learn", "title": "A picture of the numbers",
             "html": "<p>A table of numbers is hard to read quickly. A <strong>chart</strong> turns the numbers into a picture, so you can see the biggest and the smallest at a glance.</p><!--term-->"
                     "<p>A chart is drawn from a block of cells called the <strong>data range</strong>. Include the headings in the range: Excel uses them as labels.</p><!--term-->"
                     + HOW_CHART +
                     "<p>Try it: type <strong>A1:B6</strong> in the Name Box and press <kbd>Enter</kbd>. Then click <strong>Column</strong>.</p>",
             "terms": [term("Chart"), term("Data range")],
             "image": img("why-charts-help", "The same five numbers shown two ways. On the left, a table of how many books five pupils read: Ana 4, Ben 7, Cai 2, Dee 5 and Eli 6. On the right, a column chart of the same numbers, where Ben's tall column and Cai's short column stand out at once"),
             "sheet": sheet(BOOKS, 2, 6, widths=W2, target=["A1", "B6"]),
             "after": "<p>Ben's column is the tallest and Cai's is the shortest. You can see that without reading a single number.</p>",
             "excel": INSERT_BOX,
             "cheat": [{"code": "Insert > Charts", "say": "Make a column, bar, line or pie chart of the selected data"}, {"code": "Alt + F1", "say": "A quick column chart"}]},
            {"type": "quiz", "ask": "What should the data range of a chart include?",
             "options": ["The numbers and their headings", "The numbers without any headings", "The headings and the totals only", "Every filled cell on the whole sheet"],
             "answer": 0, "explain": "Include the headings: Excel uses them as the labels and the chart title. Leave out empty rows and totals you do not want to draw."},
            {"type": "learn", "title": "Series and categories",
             "html": "<p>Excel reads a data range in two parts:</p>"
                     "<ul><li>Each column of numbers is a <strong>series</strong>: one set of numbers drawn in the chart. Here the series is <strong>Books</strong>.</li>"
                     "<li>The first column gives the <strong>categories</strong>: the label under each column, here the names.</li></ul><!--term--><!--term-->"
                     "<p>A chart is linked to its cells. Change a number and the chart changes at once.</p>"
                     "<p>Try it: click <strong>B4</strong>, type <strong>9</strong> and press <kbd>Enter</kbd>. Watch Cai's column.</p>",
             "terms": [term("Series"), term("Category")],
             "image": img("series-and-categories", "A data range A1:B6 with its parts labelled. Column A holds the categories, the names Ana to Eli, which become the labels under the columns. Column B holds the series Books, which becomes the height of each column. The heading Books becomes the chart title"),
             "sheet": sheet(BOOKS, 2, 6, widths=W2, open_=["B2", "B3", "B4", "B5", "B6"], target=["B4"], chart=ch("column", "A1:B6", "Books")),
             "after": "<p>Cai's column grew from 2 to 9, and the scale at the side changed to fit. You never have to draw the chart again.</p>",
             "cheat": [{"code": "Series", "say": "One column of numbers in a chart"}, {"code": "Category", "say": "The labels, usually the first column"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "You make a column chart of A1:B6. How many columns does the chart have?",
             "sheet": {"cells": BOOKS, "cols": 2, "rows": 6, "fmt": bold_head(2)},
             "options": ["5", "6", "2", "10"],
             "answer": 0, "explain": "Row 1 holds the headings, so there are five rows of data: one column for each name, Ana to Eli."},
            {"type": "fill", "ask": "Complete the sentences about charts.",
             "code": ["The cells a chart is drawn from are its data [[range]].", "Each column of numbers is one [[series]]."],
             "extra": ["total", "formula"],
             "explain": "The data range is the block of cells, headings included. Each column of numbers in it is a series."},
            {"type": "code", "title": "Find the mistake: Eli is missing",
             "html": "<p>Someone made this chart from <strong>A1:B5</strong>, so it stops at Dee. Eli's 6 books are not in the chart.</p>"
                     "<p>Make a new <strong>column</strong> chart from the whole table, <strong>A1:B6</strong>. The new chart takes the place of the old one.</p>",
             "sheet": sheet(BOOKS, 2, 6, widths=W2, chart=ch("column", "A1:B5", "Books")),
             "hint": "Type A1:B6 in the Name Box and press Enter, then click Column.",
             "checks": [chart_check("The chart is a column chart drawn from A1:B6", "Make a column chart of A1:B6. Now {got}.", kind="column", range="A1:B6")],
             "solution": ["Chart A1:B6: Column"]},
            {"type": "code", "title": "Your turn: the class pet vote",
             "html": "<p>A class voted for a class pet.</p>"
                     "<ul><li>Make a <strong>column</strong> chart of the whole table, <strong>A1:B5</strong>, headings included.</li></ul>"
                     "<p>You should see that Dog won.</p>",
             "sheet": sheet(PETS, 2, 5, widths=W2),
             "hint": "Click any cell in the table, such as A2, then click Column. Excel finds the whole table.",
             "checks": [chart_check("There is a column chart drawn from A1:B5", "Make a column chart of A1:B5. Now {got}.", kind="column", range="A1:B5")],
             "solution": ["Chart A1:B5: Column"]},
        ]})

    # ---------- Lesson 2: Column and bar charts ----------
    out.append({
        "id": "column-and-bar-charts", "title": "Column and Bar Charts",
        "summary": "Compare amounts with upright columns or sideways bars, read the axes, and use a bar chart when the labels are long.",
        "steps": [
            {"type": "learn", "title": "Columns compare amounts",
             "html": "<p>A <strong>column chart</strong> has upright bars. Each bar's height shows an amount, so it is easy to compare things such as goals, votes or sales.</p><!--term-->"
                     "<p>A chart has two <strong>axes</strong> (one axis, two axes):</p>"
                     "<ul><li>The <strong>horizontal axis</strong> along the bottom shows the categories, here the players.</li>"
                     "<li>The <strong>vertical axis</strong> up the side shows the scale, here 0 to 8 goals.</li></ul><!--term-->"
                     "<p>Try it: click <strong>A2</strong> and click <strong>Column</strong>. Clicking one cell is enough: Excel finds the whole table, as it does for sorting.</p>",
             "terms": [term("Column chart"), term("Axis")],
             "image": img("chart-axes", "A column chart of goals for four players, Ana 6, Ben 3, Cai 8 and Dee 5. The horizontal axis along the bottom is labelled with the player names, and the vertical axis up the side has a scale from 0 to 8 goals"),
             "sheet": sheet(GOALS, 2, 5, widths=W2, target=["A2"]),
             "after": "<p>The scale on the vertical axis starts at 0, so the heights are fair to compare: Cai's 8 goals is a little less than three times Ben's 3.</p>",
             "excel": INSERT_BOX,
             "cheat": [{"code": "Column", "say": "Upright bars that compare amounts"}]},
            {"type": "quiz", "ask": "Which part of a column chart shows the scale of numbers?",
             "options": ["The vertical axis", "The horizontal axis", "The chart title", "The data range"],
             "answer": 0, "explain": "The vertical axis runs up the side with the numbers. The horizontal axis along the bottom holds the labels."},
            {"type": "learn", "title": "Bars for long labels",
             "html": "<p>A <strong>bar chart</strong> is a column chart turned on its side. The labels sit at the left, where there is room for long words, so a bar chart suits long labels like club names.</p><!--term-->"
                     "<p>Notice one Excel habit: a bar chart puts the <strong>first</strong> row of the table at the <strong>bottom</strong>.</p>"
                     "<p>Try it: click <strong>A2</strong> and click <strong>Bar</strong>. Then click <strong>Column</strong> to compare.</p>",
             "terms": [term("Bar chart")],
             "image": img("column-vs-bar", "The same club numbers drawn twice. In the column chart the long club names under the columns are squashed and hard to read. In the bar chart the names Chess club, Football club, Art and craft club, Coding club and School choir sit at the left in full, with a sideways bar for each"),
             "sheet": sheet(CLUBS, 2, 6, widths=WCLUB, target=["A2"]),
             "after": "<p>In the bar chart every club name fits. Chess club, the first row, is at the bottom.</p>",
             "excel": BAR_BOX,
             "cheat": [{"code": "Bar", "say": "Sideways bars, good for long labels"}],
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "You make a bar chart of this table. Which day's bar is at the top of the chart?",
             "sheet": {"cells": table(["Day", "Steps"], [["Mon", 5200], ["Tue", 7100], ["Wed", 6400]]), "cols": 2, "rows": 4, "fmt": bold_head(2)},
             "options": ["Wed", "Mon", "Tue", "The day with the most steps"],
             "answer": 0, "explain": "A bar chart puts the first row of the table at the bottom, so Mon is at the bottom and Wed, the last row, is at the top."},
            {"type": "fill", "ask": "Complete the sentences about column and bar charts.",
             "code": ["A [[bar]] chart has sideways bars.", "Alt + [[F1]] makes a quick column chart."],
             "extra": ["line", "F4"],
             "explain": "Bar charts are sideways and columns are upright. Alt + F1 makes Excel's default chart, usually a column chart."},
            {"type": "code", "title": "Find the mistake: squashed labels",
             "html": "<p>This column chart has long club names, and they are cut short under the columns.</p>"
                     "<p>Change the chart to a <strong>bar</strong> chart, so the names have room. Use <strong>Change Chart Type</strong> above the sheet.</p>",
             "sheet": sheet(CLUBS, 2, 6, widths=WCLUB, chart=ch("column", "A1:B6", "Pupils")),
             "hint": "Open the Change Chart Type list above the sheet and choose Bar.",
             "checks": [chart_check("The chart of A1:B6 is a bar chart", "Change the chart to a bar chart. Now {got}.", kind="bar", range="A1:B6")],
             "solution": ["Change chart type: Bar"]},
            {"type": "code", "title": "Your turn: goals and assists",
             "html": "<p>This table has two columns of numbers: <strong>Goals</strong> and <strong>Assists</strong>.</p>"
                     "<ul><li>Make a <strong>column</strong> chart of the whole table, <strong>A1:C5</strong>.</li></ul>"
                     "<p>Each player gets two columns side by side, and Excel adds a <strong>legend</strong> to say which colour is which.</p>",
             "sheet": sheet(GOALS2, 3, 5, widths={"A": 84, "B": 76, "C": 84}),
             "hint": "Click A2, then click Column. Excel uses the whole table, A1:C5.",
             "checks": [chart_check("There is a column chart drawn from A1:C5", "Make a column chart of A1:C5. Now {got}.", kind="column", range="A1:C5"),
                        chart_check("The chart has a legend", "The chart should have a legend. Now {got}.", legend=True)],
             "solution": ["Chart A1:C5: Column"]},
        ]})

    # ---------- Lesson 3: Line charts for change over time ----------
    out.append({
        "id": "line-charts", "title": "Line Charts for Change Over Time",
        "summary": "Show how something changes over days, weeks or months with a line chart, spot the trend, and keep the times in order.",
        "steps": [
            {"type": "learn", "title": "A line shows change",
             "html": "<p>A <strong>line chart</strong> marks each value with a dot and joins the dots with a line. It is the best chart for something that changes over time.</p><!--term-->"
                     "<p>Each dot is one <strong>data point</strong>: one value from the table.</p><!--term-->"
                     "<p>Try it: select <strong>A1:B7</strong> and click <strong>Line</strong>. The table shows how tall a bean plant grew each week.</p>",
             "terms": [term("Line chart"), term("Data point")],
             "image": img("line-chart-trend", "A line chart of a bean plant's height over six weeks: 2, 4, 7, 9, 12 and 14 centimetres. Each value is a dot, the dots are joined by a line, and an arrow along the line is labelled trend: going up"),
             "sheet": sheet(PLANT, 2, 7, widths=WPLANT, target=["A1", "B7"]),
             "after": "<p>Six data points, joined by a line that climbs from left to right: the plant grew every week.</p>",
             "excel": LINE_BOX,
             "cheat": [{"code": "Line", "say": "Points joined by a line: change over time"}]},
            {"type": "quiz", "ask": "Which chart best shows how a town's temperature changed each month?",
             "options": ["A line chart", "A pie chart", "A bar chart with no title", "No chart: a table is clearer"],
             "answer": 0, "explain": "Months are times in order, and a line shows the change from one month to the next."},
            {"type": "learn", "title": "The trend",
             "html": "<p>The <strong>trend</strong> is the way the numbers move over time: up, down or level. A line makes the trend easy to see, even when it goes down for a while.</p><!--term-->"
                     "<p>The times must be <strong>in order</strong> in the table: Jan, Feb, Mar, not Mar, Jan, Feb. Excel draws the points in the order of the rows, so mixed-up times make the line jump about.</p>"
                     "<p>Try it: the visitors to a school website dipped in March. Change <strong>B4</strong> to <strong>100</strong> and watch the dip get deeper.</p>",
             "terms": [term("Trend")],
             "image": img("line-order-mistake", "Two line charts of the same six months of visitors. In the first the months are in order, Jan to Jun, and the line climbs steadily. In the second the table has the months mixed up, Mar, Jan, Jun, Feb, May, Apr, so the line jumps up and down and shows no clear trend"),
             "sheet": sheet(VISITS, 2, 7, widths=W2, open_=["B2", "B3", "B4", "B5", "B6", "B7"], target=["B4"], chart=ch("line", "A1:B7", "Visitors")),
             "after": "<p>The line dips in March, then the trend is up again until June.</p>",
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "You make a line chart of this table, where the months are in a mixed-up order. What does the line do?",
             "sheet": {"cells": table(["Month", "Sales"], [["Mar", 30], ["Jan", 10], ["Feb", 20]]), "cols": 2, "rows": 4, "fmt": bold_head(2)},
             "options": ["It goes down, then up, in the order Mar, Jan, Feb", "It goes up steadily from Jan to Mar", "Excel puts the months in order first", "It shows a straight flat line"],
             "answer": 0, "explain": "Excel draws the points in the order of the rows: 30, then 10, then 20. Sort the months into order first, and the line goes up steadily."},
            {"type": "fill", "ask": "Complete the sentences about line charts.",
             "code": ["The way numbers move over time is the [[trend]].", "Keep the times in [[order]] in the table."],
             "extra": ["legend", "bold"],
             "explain": "The trend is up, down or level. Excel draws points in row order, so the times must be in order."},
            {"type": "code", "title": "Find the mistake: weeks are missing",
             "html": "<p>Someone made this line chart from <strong>B1:B7</strong> only. With no labels, the horizontal axis just says 1 to 6, not the weeks.</p>"
                     "<p>Make a new <strong>line</strong> chart from <strong>A1:B7</strong>, so the weeks are the labels.</p>",
             "sheet": sheet(PLANT, 2, 7, widths=WPLANT, chart=ch("line", "B1:B7", "Height (cm)")),
             "hint": "Type A1:B7 in the Name Box and press Enter, then click Line.",
             "checks": [chart_check("The chart is a line chart drawn from A1:B7", "Make a line chart of A1:B7. Now {got}.", kind="line", range="A1:B7")],
             "solution": ["Chart A1:B7: Line"]},
            {"type": "code", "title": "Your turn: website visitors",
             "html": "<p>Show how the number of visitors changed from January to June.</p>"
                     "<ul><li>Make a <strong>line</strong> chart of <strong>A1:B7</strong>.</li></ul>",
             "sheet": sheet(VISITS, 2, 7, widths=W2),
             "hint": "Click A2, then click Line.",
             "checks": [chart_check("There is a line chart drawn from A1:B7", "Make a line chart of A1:B7. Now {got}.", kind="line", range="A1:B7")],
             "solution": ["Chart A1:B7: Line"]},
        ]})

    # ---------- Lesson 4: Pie charts for parts of a whole ----------
    out.append({
        "id": "pie-charts", "title": "Pie Charts for Parts of a Whole",
        "summary": "Show how a whole is shared out with a pie chart, add data labels, and learn when a pie is the wrong choice.",
        "steps": [
            {"type": "learn", "title": "Slices of a whole",
             "html": "<p>A <strong>pie chart</strong> is a circle cut into slices. Together the slices make the whole, so a pie shows how something is shared out, like the 24 hours of a day.</p><!--term-->"
                     "<p>Each row of the table is one <strong>slice</strong>. A bigger value gets a bigger slice. A pie has a legend that says which colour is which slice.</p><!--term-->"
                     "<p>Try it: click <strong>A2</strong> and click <strong>Pie</strong>.</p>",
             "terms": [term("Pie chart"), term("Slice")],
             "image": img("pie-chart-day", "A pie chart of the 24 hours in a school day: Sleep 9 hours is the biggest slice, then School 7, Play 3, Homework 2, Meals 2 and Other 1. A legend under the pie says which colour is which activity"),
             "sheet": sheet(DAY, 2, 7, widths=W2, target=["A2"]),
             "after": "<p>Sleep and School together fill well over half of the pie. The legend under it names each slice.</p>",
             "excel": PIE_BOX,
             "cheat": [{"code": "Pie", "say": "Slices that show parts of a whole"}]},
            {"type": "quiz", "ask": "A pie chart's slices together show what?",
             "options": ["The whole", "The trend over time", "The biggest value only", "The vertical axis"],
             "answer": 0, "explain": "A pie is the whole, and each slice is one part of it."},
            {"type": "learn", "title": "Data labels, and one series",
             "html": "<p>It is hard to judge a slice by eye. <strong>Data labels</strong> write each number on the chart.</p><!--term-->"
                     "<p>A pie shows <strong>one series</strong> only. If the data range has two columns of numbers, Excel draws a pie of the first one.</p>"
                     "<p>Keep to about 6 slices or fewer. With more, the slices get thin and hard to tell apart.</p>"
                     + HOW_ELEMENTS +
                     "<p>Try it: click the <strong>+</strong> on the chart, tick <strong>Data Labels</strong> and click <strong>OK</strong>.</p>",
             "terms": [term("Data labels")],
             "image": img("pie-too-many-slices", "Two pie charts. The first has four slices with data labels, 12, 9, 5 and 4, and is easy to read. The second has twelve thin slices in similar colours, which are hard to tell apart"),
             "sheet": sheet(TRIP, 2, 5, widths=W2, chart=ch("pie", "A1:B5", "Votes", legend=True)),
             "after": "<p>Each slice now shows its number of votes: Zoo 12 is the biggest part of the 30 votes.</p>",
             "excel": LABELS_BOX,
             "cheat": [{"code": "+ > Data Labels", "say": "Write each value on the chart"}],
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "You make a pie chart of A1:C4. How many pies does Excel draw?",
             "sheet": {"cells": table(["Fruit", "Class A", "Class B"], [["Apple", 8, 5], ["Pear", 3, 6], ["Plum", 4, 4]]), "cols": 3, "rows": 4, "fmt": bold_head(3)},
             "options": ["One pie, of Class A", "Two pies, one for each class", "One pie, of Class B", "None: Excel shows an error"],
             "answer": 0, "explain": "A pie chart shows one series only, the first column of numbers: Class A."},
            {"type": "fill", "ask": "Complete the sentences about pie charts.",
             "code": ["A pie chart shows [[one]] series only.", "Data [[labels]] write each value on the chart."],
             "extra": ["every", "titles"],
             "explain": "A pie draws the first column of numbers. Data labels write each value on its slice."},
            {"type": "code", "title": "Find the mistake: which slice is which?",
             "html": "<p>This pie has no legend and no labels, so nobody can tell which colour is which activity.</p>"
                     "<p>Turn the <strong>legend</strong> on.</p>",
             "sheet": sheet(DAY, 2, 7, widths=W2, chart=ch("pie", "A1:B7", "Hours", legend=False)),
             "hint": "Click the + on the chart, tick Legend and click OK.",
             "checks": [chart_check("The pie chart has a legend", "Turn the legend on. Now {got}.", kind="pie", legend=True)],
             "solution": ["Legend: on"]},
            {"type": "code", "title": "Your turn: the class trip vote",
             "html": "<p>Make a pie chart of the class trip vote.</p>"
                     "<ul><li>Make a <strong>pie</strong> chart of <strong>A1:B5</strong>.</li>"
                     "<li>Turn on the <strong>data labels</strong>, so each slice shows its votes.</li></ul>",
             "sheet": sheet(TRIP, 2, 5, widths=W2),
             "hint": "Click A2 and click Pie. Then click the + on the chart, tick Data Labels and click OK.",
             "checks": [chart_check("There is a pie chart drawn from A1:B5", "Make a pie chart of A1:B5. Now {got}.", kind="pie", range="A1:B5"),
                        chart_check("The data labels are on", "Turn the data labels on. Now {got}.", labels=True)],
             "solution": ["Chart A1:B5: Pie", "Data labels: on"]},
        ]})

    # ---------- Lesson 5: Choosing the right chart ----------
    out.append({
        "id": "choosing-the-right-chart", "title": "Choosing the Right Chart",
        "summary": "Pick a column, bar, line or pie chart by asking what the data shows, try Recommended Charts, and change the chart type without starting again.",
        "steps": [
            {"type": "learn", "title": "Ask what the data shows",
             "html": "<p>The <strong>chart type</strong> is the kind of chart. Choose it by asking what the numbers show:</p><!--term-->"
                     "<ul><li><strong>Comparing</strong> separate things, like goals for each player: a column or bar chart.</li>"
                     "<li><strong>Change over time</strong>, like height each week: a line chart.</li>"
                     "<li><strong>Parts of a whole</strong>, like the hours of a day: a pie chart.</li></ul>"
                     "<p>Excel can help. <strong>Recommended Charts</strong> looks at your data and suggests charts that suit it. It is a good start, but you choose in the end.</p><!--term-->"
                     "<p>Try it: these are the pupils' favourite colours. Which type fits? Try <strong>Column</strong>, then <strong>Line</strong>.</p>",
             "terms": [term("Chart type"), term("Recommended Charts")],
             "image": img("choose-a-chart", "A decision diagram for choosing a chart. Comparing separate things leads to a column or bar chart. Change over time leads to a line chart. Parts of a whole leads to a pie chart. A small picture of each chart is beside its answer"),
             "sheet": sheet(COLOURS, 2, 5, widths=W2, target=["A2"]),
             "after": "<p>The colours are separate things, so columns fit. A line joining Blue to Red to Green makes no sense, because there is no time order.</p>",
             "excel": RECOMMEND_BOX,
             "cheat": [{"code": "Insert > Recommended Charts", "say": "Charts that suit the selected data"}]},
            {"type": "quiz", "ask": "Which chart type fits the number of pupils in each club?",
             "options": ["A column or bar chart", "A line chart", "A pie chart of one club", "No chart at all"],
             "answer": 0, "explain": "The clubs are separate things to compare, so a column or bar chart fits."},
            {"type": "learn", "title": "Change Chart Type",
             "html": "<p>If you picked the wrong type, you do not need to start again. <strong>Change Chart Type</strong> switches the chart to another kind. "
                     "The data, the title and the legend stay.</p><!--term-->"
                     "<p>One thing changes when you switch to a pie: a pie has no axes, so its axis titles go.</p>"
                     "<p>Try it: this chart of pocket money is a line chart, but the money is shared out. Use <strong>Change Chart Type</strong> above the sheet to make it a <strong>Pie</strong>.</p>",
             "terms": [term("Change Chart Type")],
             "image": img("change-chart-type", "The Chart Design tab with the Change Chart Type button. An arrow shows a line chart of pocket money turning into a pie chart of the same numbers, Snacks 4, Games 6, Saving 8 and Gifts 2"),
             "sheet": sheet(MONEY, 2, 5, widths=WMONEY, chart=ch("line", "A1:B5", "Pocket money")),
             "after": "<p>Now each slice is a share of the pocket money: Saving is the biggest part.</p>",
             "excel": CHANGE_BOX,
             "cheat": [{"code": "Chart Design > Change Chart Type", "say": "Switch to another kind of chart, keeping the data"}],
             "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "A line chart has the vertical axis title Pounds. You use Change Chart Type to make it a pie. What happens to the axis title?",
             "options": ["It goes, because a pie has no axes", "It moves to the top of the pie", "It becomes the legend", "Excel will not let you change to a pie"],
             "answer": 0, "explain": "A pie has no axes, so it cannot have axis titles. The chart title and the data stay."},
            {"type": "fill", "ask": "Complete the sentences about choosing a chart.",
             "code": ["For change over time, use a [[line]] chart.", "For parts of a whole, use a [[pie]] chart."],
             "extra": ["column", "bar"],
             "explain": "A line shows change over time, and a pie shows how a whole is shared out."},
            {"type": "code", "title": "Find the mistake: a line with no time",
             "html": "<p>This line chart joins the favourite colours with a line, as if they changed over time. They are separate things.</p>"
                     "<p>Change the chart to a <strong>column</strong> chart.</p>",
             "sheet": sheet(COLOURS, 2, 5, widths=W2, chart=ch("line", "A1:B5", "Pupils")),
             "hint": "Open the Change Chart Type list above the sheet and choose Column.",
             "checks": [chart_check("The chart of A1:B5 is a column chart", "Change the chart to a column chart. Now {got}.", kind="column", range="A1:B5")],
             "solution": ["Change chart type: Column"]},
            {"type": "code", "title": "Your turn: pick the chart",
             "html": "<p>This table shows how Kai shares out his pocket money each week. The parts add up to the whole.</p>"
                     "<ul><li>Choose the right <strong>chart type</strong> and make a chart of <strong>A1:B5</strong>.</li></ul>",
             "sheet": sheet(MONEY, 2, 5, widths=WMONEY),
             "hint": "The parts add up to a whole, so use a pie. Click A2 and click Pie.",
             "checks": [chart_check("There is a pie chart drawn from A1:B5: the parts of a whole", "Choose the chart for parts of a whole. Now {got}.", kind="pie", range="A1:B5")],
             "solution": ["Chart A1:B5: Pie"]},
        ]})

    # ---------- Lesson 6: Titles, axis labels and legends ----------
    out.append({
        "id": "titles-axis-labels-and-legends", "title": "Titles, Axis Labels and Legends",
        "summary": "Give a chart a clear title, label its axes with units, and decide when it needs a legend, using Chart Elements.",
        "steps": [
            {"type": "learn", "title": "Say what the chart shows",
             "html": "<p>A chart with no words is a puzzle. Three elements explain it:</p>"
                     "<ul><li>The <strong>chart title</strong> at the top says what the chart shows.</li>"
                     "<li>An <strong>axis title</strong> says what an axis means. Put the units in it, like <strong>mm</strong> or <strong>\u00b0C</strong>.</li></ul><!--term--><!--term-->"
                     "<p>You add them with <strong>Chart Elements</strong>, the <strong>+</strong> button beside a chart.</p><!--term-->" + HOW_ELEMENTS +
                     "<p>Try it: open Chart Elements. Type the chart title <strong>Rain each month</strong>, tick the vertical axis title and type <strong>Rain (mm)</strong>.</p>",
             "terms": [term("Chart title"), term("Axis title"), term("Chart Elements")],
             "image": img("chart-elements", "A column chart of monthly rain with its parts labelled: the chart title Rain each month at the top, the vertical axis title Rain (mm) up the side, the horizontal axis title Month under the chart, and the plus button, Chart Elements, at the top right with a menu of tick boxes for Chart Title, Axis Titles, Legend and Data Labels"),
             "sheet": sheet(RAIN, 2, 6, widths=W2, chart=ch("column", "A1:B6", "Rain (mm)")),
             "after": "<p>Now anyone can tell what the columns mean and what the numbers measure.</p>",
             "excel": ELEMENTS_BOX,
             "cheat": [{"code": "+ (Chart Elements)", "say": "Add or remove the chart title, axis titles, legend and data labels"}]},
            {"type": "quiz", "ask": "Where do the units, such as mm or \u00b0C, go on a chart?",
             "options": ["In the axis title", "In every cell of the table", "In the legend only", "Nowhere: charts have no units"],
             "answer": 0, "explain": "The axis title says what the numbers on that axis measure, so the units go there, such as Rain (mm)."},
            {"type": "learn", "title": "The legend",
             "html": "<p>The <strong>legend</strong> is the key to the colours. It matters when there is more than one series, or on a pie, where each slice has its own colour.</p><!--term-->"
                     "<p>With one series the colours tell nothing, so Excel leaves the legend off and uses the series name as the title.</p>"
                     "<p>Try it: this chart has two series, Goals and Assists. Open Chart Elements and untick <strong>Legend</strong>. Can you still tell which column is which? Then press Undo.</p>",
             "terms": [term("Legend")],
             "image": img("chart-legend", "Two column charts. The first has two series, Goals in blue and Assists in orange, and a legend under it that names the colours. The second has one series and no legend, because its title already says what the columns are"),
             "sheet": sheet(GOALS2, 3, 5, widths={"A": 84, "B": 76, "C": 84}, chart=ch("column", "A1:C5", "Goals and assists", legend=True)),
             "after": "<p>Without the legend, nobody knows that blue is goals and orange is assists.</p>",
             "excel": AXIS_BOX,
             "cheat": [{"code": "+ > Legend", "say": "The key to the colours"}],
             "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "You make a column chart of A1:B6, which has one series called Rain (mm). What does Excel use as the chart title?",
             "sheet": {"cells": RAIN, "cols": 2, "rows": 6, "fmt": bold_head(2)},
             "options": ["Rain (mm)", "Chart Title", "Month", "Nothing: there is no title"],
             "answer": 0, "explain": "With one series, Excel uses the series name, the heading in B1, as the title. Change it to something clearer, like Rain each month."},
            {"type": "fill", "ask": "Complete the sentences about chart elements.",
             "code": ["The [[legend]] says which colour is which series.", "The + button beside a chart opens Chart [[Elements]]."],
             "extra": ["axis", "Styles"],
             "explain": "The legend is the key to the colours. The + button is Chart Elements, where you add titles and the legend."},
            {"type": "code", "title": "Find the mistake: \u201cChart Title\u201d",
             "html": "<p>This chart of goals and assists still says <strong>Chart Title</strong> at the top, and its axes have no titles.</p>"
                     "<ul><li>Change the chart title to <strong>Goals and assists</strong>.</li>"
                     "<li>Add the horizontal axis title <strong>Player</strong> and the vertical axis title <strong>Number</strong>.</li></ul>",
             "sheet": sheet(GOALS2, 3, 5, widths={"A": 84, "B": 76, "C": 84}, chart=ch("column", "A1:C5", "Chart Title", legend=True)),
             "hint": "Click the + on the chart. Type the chart title, tick both axis titles and type Player and Number. Then click OK.",
             "checks": [chart_check("The chart title says Goals and assists", "Change the chart title. Now {got}.", title="goals and assists"),
                        chart_check("The horizontal axis title says Player", "Add the horizontal axis title Player. Now {got}.", x="player"),
                        chart_check("The vertical axis title says Number", "Add the vertical axis title Number. Now {got}.", y="number")],
             "solution": ["Chart title: Goals and assists", "Horizontal axis title: Player", "Vertical axis title: Number"]},
            {"type": "code", "title": "Your turn: a clear rain chart",
             "html": "<p>Make a chart that anyone can read.</p>"
                     "<ul><li>Make a <strong>column</strong> chart of <strong>A1:B6</strong>.</li>"
                     "<li>Give it the title <strong>Rain each month</strong>.</li>"
                     "<li>Add the vertical axis title <strong>Rain (mm)</strong>.</li></ul>",
             "sheet": sheet(RAIN, 2, 6, widths=W2),
             "hint": "Click A2 and click Column. Then click the + on the chart, type the title, tick Vertical axis title, type Rain (mm) and click OK.",
             "checks": [chart_check("There is a column chart drawn from A1:B6", "Make a column chart of A1:B6. Now {got}.", kind="column", range="A1:B6"),
                        chart_check("The chart title says Rain each month", "Give the chart the title Rain each month. Now {got}.", title="rain each month"),
                        chart_check("The vertical axis title has the units, mm", "Add the vertical axis title Rain (mm). Now {got}.", y="mm")],
             "solution": ["Chart A1:B6: Column", "Chart title: Rain each month", "Vertical axis title: Rain (mm)"]},
        ]})

    # ---------- Lesson 7: Quiz and project ----------
    out.append({
        "id": "section-7-quiz-and-project", "title": "Quiz and Project: Weather Chart",
        "summary": "Check what you learned in Section 7, then turn a week of weather into a clear line chart with a title and axis titles, first here and then in Excel.",
        "steps": [
            {"type": "learn", "title": "Section 7 in a nutshell",
             "html": "<ul><li>A <strong>chart</strong> is a picture of the numbers. Select the <strong>data range</strong>, headings included, then choose a chart.</li>"
                     "<li>Each column of numbers is a <strong>series</strong>, and the first column gives the <strong>categories</strong>.</li>"
                     "<li><strong>Column</strong> and <strong>bar</strong> charts compare things. A <strong>line</strong> chart shows change over time. A <strong>pie</strong> chart shows parts of a whole.</li>"
                     "<li><strong>Change Chart Type</strong> switches the kind of chart, keeping the data.</li>"
                     "<li>Use <strong>Chart Elements</strong> (+) to add a chart title, axis titles with units, a legend and data labels.</li></ul>"
                     "<p>The project is a <strong>weather chart</strong>: a week of made-up weather, with the highest temperature and the rain each day.</p>",
             "image": img("weather-chart", "A weather table for one week, with the day, the highest temperature in \u00b0C and the rain each day, and the line chart made from it. The chart has the title Temperature this week, the horizontal axis title Day and the vertical axis title Temperature (\u00b0C), and the line rises to 19 degrees on Sunday")},
            {"type": "quiz", "ask": "What should you select before you make a chart?",
             "options": ["The data and its headings", "Only the chart title", "An empty cell", "The whole sheet"],
             "answer": 0, "explain": "Select the data range, headings included. Excel uses the headings as labels and titles."},
            {"type": "quiz", "ask": "Which chart is best for the height of a plant each week?",
             "options": ["A line chart", "A pie chart", "A bar chart", "A chart without axes"],
             "answer": 0, "explain": "Weeks are times in order, so a line chart shows how the height changed."},
            {"type": "quiz", "ask": "Which chart is best for how a class shared out 30 votes between four trips?",
             "options": ["A pie chart", "A line chart", "A chart with two series", "A filter"],
             "answer": 0, "explain": "The votes are parts of a whole, 30 votes, so a pie chart fits. A column chart would work too, but a line would not."},
            {"type": "quiz", "ask": "When is a bar chart better than a column chart?",
             "options": ["When the labels are long", "When the numbers change over time", "When there is only one number", "When the data has no headings"],
             "answer": 0, "explain": "Bars are sideways, so the labels sit at the left with room for long words."},
            {"type": "quiz", "ask": "Which shortcut makes a quick chart of the selected data in Excel for Windows?",
             "options": ["Alt + F1", "Ctrl + C", "Ctrl + Shift + L", "Alt + ="],
             "answer": 0, "explain": "Alt + F1 makes Excel's default chart, usually a column chart. Alt + = is AutoSum, and Ctrl + Shift + L is the filter."},
            {"type": "quiz", "ask": "A pie chart can have axis titles.",
             "options": ["True", "False"], "answer": 1,
             "explain": "False. A pie has no axes, so it has no axis titles. Use the chart title and the legend or data labels instead."},
            {"type": "quiz", "ask": "Your chart still says \u201cChart Title\u201d at the top. What should you do?",
             "options": ["Type a title that says what the chart shows", "Delete the chart and start again", "Change the chart type", "Turn on the filter"],
             "answer": 0, "explain": "Click the title, or use Chart Elements, and type words that say what the chart shows."},
            {"type": "quiz", "ask": "You change a number in the table that a chart is drawn from. What happens to the chart?",
             "options": ["It changes at once", "Nothing, until you make it again", "It is deleted", "It moves"],
             "answer": 0, "explain": "A chart is linked to its cells, so it changes as soon as a number changes."},
            {"type": "fill", "ask": "Complete the sentences about choosing a chart.",
             "code": ["A [[column]] chart has upright bars.", "A pie chart shows parts of a [[whole]]."],
             "extra": ["line", "trend"],
             "explain": "Column charts have upright bars that compare amounts. A pie's slices are the parts of a whole."},
            {"type": "fill", "ask": "Complete the sentences about chart elements.",
             "code": ["Put the units in the [[axis]] title.", "The [[legend]] says which colour is which series."],
             "extra": ["chart", "range"],
             "explain": "An axis title such as Temperature (\u00b0C) gives the units. The legend is the key to the colours."},
            {"type": "code", "project": True, "title": "Project: Weather chart",
             "html": "<p>This is a week of weather. Show how the <strong>highest temperature</strong> changed during the week.</p>"
                     "<ul><li>Make a <strong>line</strong> chart of the days and the temperatures, <strong>A1:B8</strong>. Leave the rain out.</li>"
                     "<li>Change the chart title to <strong>Temperature this week</strong>.</li>"
                     "<li>Add the horizontal axis title <strong>Day</strong> and the vertical axis title <strong>Temperature (\u00b0C)</strong>. "
                     "If you cannot type \u00b0, type Temperature (C).</li></ul>"
                     "<p>You should see the line dip on Thursday and rise to 19 on Sunday.</p>",
             "sheet": sheet(WEATHER, 3, 8, widths=WWEATHER),
             "hint": "Type A1:B8 in the Name Box and press Enter, then click Line. Click the + on the chart, type the title, tick both axis titles, type Day and Temperature (\u00b0C), then click OK.",
             "checks": [chart_check("There is a line chart of A1:B8: the days and the temperatures", "Make a line chart of A1:B8. Now {got}.", kind="line", range="A1:B8"),
                        chart_check("The chart title says Temperature this week", "Change the chart title to Temperature this week. Now {got}.", title="temperature this week"),
                        chart_check("The horizontal axis title says Day", "Add the horizontal axis title Day. Now {got}.", x="day"),
                        chart_check("The vertical axis title says Temperature", "Add the vertical axis title Temperature (\u00b0C). Now {got}.", y="temperature")],
             "solution": ["Chart A1:B8: Line", "Chart title: Temperature this week", "Horizontal axis title: Day", "Vertical axis title: Temperature (\u00b0C)"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and make the weather charts in the real program. In Excel you can also chart the rain, next to the temperature chart.</p>"
                     "<ol><li>Download the practice file and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Select <strong>A1:B8</strong>. Click <strong>Insert &gt; Charts &gt; Insert Line or Area Chart</strong> and pick <strong>Line with Markers</strong>.</li>"
                     "<li>Click the chart title and type <strong>Temperature this week</strong>.</li>"
                     "<li>Click the <strong>+</strong> beside the chart and tick <strong>Axis Titles</strong>. Click each \u201cAxis Title\u201d and type <strong>Day</strong> and <strong>Temperature (\u00b0C)</strong>.</li>"
                     "<li>Now chart the rain. Select <strong>A1:A8</strong>, hold <kbd>Ctrl</kbd> (on a Mac, <kbd>Command</kbd>) and select <strong>C1:C8</strong>. "
                     "Click <strong>Insert &gt; Charts &gt; Insert Column or Bar Chart</strong> and pick <strong>Clustered Column</strong>.</li>"
                     "<li>Give the rain chart the title <strong>Rain this week</strong> and the axis titles <strong>Day</strong> and <strong>Rain (mm)</strong>.</li>"
                     "<li>Drag each chart by its edge so it does not cover the table. Save your work with <kbd>Ctrl</kbd> + <kbd>S</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>Then open the model answer to compare.</p>",
             "excel": {"path": "Insert > Charts", "win": "Alt + F1 makes a quick chart of the selected data",
                       "note": "On this page a sheet holds one chart, but in Excel a sheet can hold as many charts as you like."},
             "remember": REM[7]},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    import sys
    sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
    from make_excel_section1 import balance_first
    balance_first(data["lessons"], 7)
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-7.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-7.json", sum(len(les["steps"]) for les in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
