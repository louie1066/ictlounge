"""Builds content/excel-advanced/section-8.json (Excel Advanced, Section 8 Exam Charts). Run: python3 scripts/make_excel_advanced_section8.py
Diagrams: scripts/make_excel_advanced_diagrams.py 8. Notes: scripts/make_excel_advanced_notes8.py. Practice files: scripts/make_excel_advanced_practice.py 8. Test the tasks with: node scripts/test_excel_tasks.js excel-advanced
The charts are drawn by js/excel-charts.js ("adv": ["charts"]).

Syllabus: Cambridge International AS & A Level IT (9626), 8.4 Graphs and charts: contiguous, non-contiguous and specified ranges, comparative and combination charts, titles, legends,
labels, axis maximum and minimum, intervals, a secondary axis and extracting a pie sector. All data and tasks are original. The key word cards (T) and Remember sentences (REM) are as
Mark approved them on 23 Dec 2026 (claude/excel-advanced-section8-proposal.md): do not reword them.
Microsoft support pages (checked 22 and 23 Dec 2026): separate ranges must form a rectangle; a pie chart uses one series; Combo > Secondary Axis; Format Axis has Minimum, Maximum and
Major unit; labels can hold the category name, the value and, for a pie, the percentage; a slice is pulled out by dragging it or with Pie Explosion."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_advanced_section1 import XC, img, sheet, balance  # noqa: E402
from make_excel_advanced_section2 import table  # noqa: E402

T = {
    "Separate ranges": ("Cells that are not next to each other. Hold Ctrl to select them together.", "A1:A6 and D1:D6", None),
    "Contiguous": ("Cells that are next to each other, in one block.", "A1:C6", None),
    "Non-contiguous": ("The exam word for separate ranges.", "A1:A6,D1:D6", ","),
    "Comparative chart": ("A chart that shows two or more series side by side.", "small and large drinks", None),
    "Clustered": ("The bars for each category stand next to each other in a small group.", "Clustered Column", "Clustered"),
    "Switch Row/Column": ("Swaps the categories and the series.", "Chart Design > Switch Row/Column", None),
    "Combination chart": ("Two chart types in one chart, such as columns and a line. Excel calls it a combo chart.", "sales and temperature", None),
    "Primary axis": ("The main number scale, on the left.", "0 to 500 ice creams", None),
    "Secondary axis": ("A second number scale, on the right.", "0 to 30 \u00b0C", None),
    "Scale": ("The numbers along an axis, from the lowest to the highest.", "0, 10, 20, 30, 40", None),
    "Axis minimum": ("The number where the axis starts.", "Minimum: 0", "0"),
    "Axis maximum": ("The number where the axis ends.", "Maximum: 40", "40"),
    "Interval": ("The gap between the numbers on an axis. Excel calls it the Major unit.", "Major unit: 10", "10"),
    "Category name": ("A label that says which slice or bar it is.", "Bus", None),
    "Value": ("A label that shows the number from the sheet.", "90", None),
    "Percentage": ("A label that shows a slice's share of the whole pie.", "45%", None),
    "Label position": ("Where the label sits, such as Inside End or Outside End.", "Outside End", None),
    "Sector": ("The exam word for a slice of a pie chart.", "Extract the Bus sector", "sector"),
    "Pie explosion": ("Excel's name for how far a slice is pulled out, as a percentage.", "20%", None),
}


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


REM = [None,
       "Select the first range, then hold Ctrl and select the next one.",
       "Each range must start and end on the same rows.",
       "Include the headings, so that the legend shows the right names.",
       "Do not select the columns in between. They would be drawn too.",
       "A comparative chart needs a legend, so people know what each colour means.",
       "Use columns or bars to compare amounts, and lines to compare changes over time.",
       "If the wrong things are grouped together, choose Switch Row/Column.",
       "Use a secondary axis when the two series have different units or very different sizes.",
       "Give both number axes a title with the unit, or nobody knows which scale to read.",
       "Put only one of the two series on the secondary axis.",
       "Excel chooses the scale for you until you type your own numbers.",
       "A column chart should start at 0. If it does not, small differences look big.",
       "If you set a maximum that is too low, the tallest columns are cut off.",
       "A scale that you typed stays the same when the data changes, so check it again.",
       "If each slice has its name on it, you do not need a legend.",
       "Percentages are only for pie and doughnut charts.",
       "Use only the labels that the question asks for. Too many are hard to read.",
       "Click the pie once to select all the slices. Click one slice again to select only that slice.",
       "Pulling out a slice does not change its value or its percentage."]


def rem(*n):
    return [REM[k] for k in n]


# ---------- "In Excel" and "Exam tip" boxes ----------
SELECT_BOX = {"path": "Insert > Charts", "mouse": "Drag over the first range. Hold Ctrl and drag over the next one.", "mac": "Hold Command, not Ctrl", "note": "You can also type both ranges in the Name Box with a comma between them, such as <strong>A1:A6,D1:D6</strong>. Then press Enter."}
DATA_BOX = {"path": "Chart Design > Select Data", "note": "The <strong>Chart data range</strong> box shows the cells that the chart uses. Select the right cells again and Excel changes the range."}
EXAM_RANGE = {"exam": True, "title": "Exam tip: read which columns", "note": "The question names the data to use. Find those columns first. Leave out totals and averages, unless the question asks for them."}
CLUSTER_BOX = {"path": "Insert > Insert Column or Bar Chart > Clustered Column", "note": "In the exam, a comparative chart can be a bar chart or a line chart. In Excel, <strong>Column</strong> is for upright bars and <strong>Bar</strong> is for sideways bars."}
SWITCH_BOX = {"path": "Chart Design > Switch Row/Column", "note": "Click the chart first, or you will not see the Chart Design tab."}
COMBO_BOX = {"path": "Insert > Recommended Charts > All Charts > Combo", "note": "To change a chart that you already have, choose <strong>Chart Design > Change Chart Type > Combo</strong>."}
TITLE_BOX = {"path": "Chart Design > Add Chart Element > Axis Titles > Secondary Vertical", "note": "The <strong>+</strong> button beside the chart adds axis titles too. Point to <strong>Axis Titles</strong> and click the small arrow."}
SCALE_BOX = {"mouse": "Double-click the numbers on the axis to open Format Axis.", "note": "Look under <strong>Axis Options</strong>. The minimum and maximum are in <strong>Bounds</strong>, and the interval is in <strong>Units > Major</strong>. <strong>Reset</strong> makes a number automatic again."}
LOG_BOX = {"mouse": "Double-click the numbers on the axis to open Format Axis.", "note": "<strong>Minor</strong> units add small marks between the main numbers. A <strong>logarithmic scale</strong> helps when some values are huge and others are tiny. You do not need either of them in this section."}
LABEL_BOX = {"path": "Chart Design > Add Chart Element > Data Labels > More Data Label Options", "note": "Tick what you want under <strong>Label Contains</strong>. Excel starts with <strong>Value</strong>, so untick it if you do not need it."}
LEADER_BOX = {"mouse": "Drag a label away from its slice.", "note": "Excel draws a thin <strong>leader line</strong> from the label to the slice, so people can see where it belongs."}
PULL_BOX = {"mouse": "Click the pie, then click one slice. Drag the slice away from the centre.", "note": "For an exact number, right-click the slice and choose <strong>Format Data Point</strong>. For one slice, Excel calls the slider <strong>Point Explosion</strong>. For the whole pie, it is <strong>Pie Explosion</strong>."}
EXAM_SECTOR = {"exam": True, "title": "Exam tip: only one sector", "note": "\u201cExtract the sector\u201d means that only that slice moves. If the whole pie comes apart, undo it. Then click the slice one more time before you drag."}
EXAM_SCALE = {"exam": True, "title": "Exam tip: type every number", "note": "Even if Excel already shows the right scale, type the minimum, the maximum and the interval that the question gives. Then they cannot change by themselves."}


# ---------- Sheets and checks ----------
def chart(cells, cols, rows, widths=None, state=None, head=1, **kw):
    """A sheet with the chart buttons and a bold heading row. state: the chart it starts with (see js/excel-charts.js)."""
    return sheet(cells, cols, rows, adv=["charts"], widths=widths or {}, **({"state": {"chart": state}} if state else {}),
                 **({"bold": [k for k in ("A1", *(f"{c}{head}" for c in "ABCDEFG")) if k in cells]} | kw))


def under(title, heads, rows):
    """A title in A1 and the table from row 3."""
    return {"A1": title} | {f"{k[0]}{int(k[1:]) + 2}": v for k, v in table(heads, rows).items()}


def ec(label, **kw):
    return fix({"type": "exam_chart", "cell": "A1", "label": label, "fail": "{got}."} | kw)


def names(rows):
    return [r[0] for r in rows]


# The exam task: a made-up season at a water park
MONTHS = [["April", "2100", "1650", 12], ["May", "2600", "2050", 16], ["June", "3100", "2700", 20], ["July", "3900", "4200", 23], ["August", "4150", "4650", 22], ["September", "2450", "1800", 18]]
MONTHS = [[m, a, c, f"=B{n}+C{n}", str(t)] for n, (m, a, c, t) in enumerate(MONTHS, 4)]
PARK_HEAD = ["Month", "Adults", "Children", "Total visitors", "Average temperature (\u00b0C)"]
PARK_W = {"A": 96, "B": 72, "C": 80, "D": 108, "E": 186}
INCOME = [["Caf\u00e9", "14", "18000"], ["Swim shop", "6", "12000"], ["Slide photos", "4", "6000"], ["Locker hire", "3", "4000"]]
INCOME_HEAD = ["Area", "Staff", "Income ($)"]
INCOME_W = {"A": 108, "B": 64, "C": 92}
TEMP = PARK_HEAD[4]


def lessons():
    out = []

    # ---------- Lesson 1: separate ranges ----------
    plants = [["Fern", "40", "6", "31"], ["Ivy", "25", "4", "18"], ["Rose", "60", "9", "47"], ["Lily", "30", "8", "12"], ["Mint", "50", "3", "39"]]
    ph = ["Plant", "In stock", "Price ($)", "Sold"]
    runs = [["Mon", "Rain", "3", "4"], ["Tue", "Sun", "5", "2"], ["Wed", "Cloud", "4", "6"], ["Thu", "Sun", "7", "3"], ["Fri", "Rain", "2", "5"]]
    rh = ["Day", "Weather", "Ana (km)", "Raj (km)"]
    films = [["Jump", "95", "120"], ["Star Dog", "110", "210"], ["The Cave", "88", "75"], ["Red Kite", "102", "160"]]
    fh = ["Film", "Minutes", "Tickets"]
    zoo = [["Lions", "2", "180", "9"], ["Seals", "3", "240", "14"], ["Owls", "1", "90", "4"], ["Apes", "2", "210", "11"], ["Total", "=SUM(B4:B7)", "=SUM(C4:C7)", "=SUM(D4:D7)"]]
    zh = ["Show", "Shows a day", "Visitors", "Staff"]
    out.append({
        "id": "charts-from-separate-ranges", "title": "Charts from Separate Ranges",
        "summary": "Choose only the columns you need, even when they are not next to each other.",
        "steps": [
            {"type": "learn", "title": "Pick the columns you need",
             "html": "<p>A garden shop wants a chart of the plants it <strong>sold</strong>. The names are in column A, but the sales are in column D.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Drag over <strong>A1:A6</strong>.</li><li>Hold <kbd>Ctrl</kbd> and drag over <strong>D1:D6</strong>. On a phone, tap <strong>+ Add Range</strong> between the two ranges.</li><li>Click <strong>Column</strong>.</li></ol>",
             "terms": [term("Separate ranges"), term("Contiguous"), term("Non-contiguous")],
             "image": img("separate-ranges", "A table with four columns. The Plant and Sold columns are green, because they are selected. The two columns in between are grey. An arrow goes to a column chart of the plants sold"),
             "sheet": chart(table(ph, plants), 5, 7, {"A": 72, "B": 80, "C": 80, "D": 64}),
             "excel": SELECT_BOX,
             "after": "<p>The chart shows only what you selected: one column for each plant, with the number sold. The stock and the prices are not there.</p>",
             "cheat": [{"code": "Hold Ctrl and drag", "say": "Select one more range"}, {"code": "A1:A6,D1:D6", "say": "Type this in the Name Box to select two ranges"}],
             "remember": rem(1, 4)},
            {"type": "quiz", "ask": "City names are in A1:A9 and rainfall is in F1:F9. Which selection makes a chart of the rainfall in each city?",
             "options": ["A1:A9 and F1:F9", "A1:F9", "F1:F9 only", "A1:A9 only"], "answer": 0, "explain": "You need the names and the rainfall, and nothing in between. A1:F9 would also draw columns B to E."},
            {"type": "learn", "title": "Same rows, with the headings",
             "html": "<p>Two friends ran every day. Look at the legend under the chart. Who is <strong>Series1</strong>?</p>"
                     "<ol><li>Click <strong>Select Data\u2026</strong> above the chart.</li><li>Both ranges start on row 4, so the headings are missing. Change them to <strong>A3:A8,C3:D8</strong>.</li><li>Click <strong>OK</strong> and read the legend again.</li></ol>",
             "sheet": chart(under("Running diary", rh, runs), 5, 9, {"A": 60, "B": 76, "C": 80, "D": 80}, {"src": "A4:A8,C4:D8", "type": "column", "title": "Kilometres each day", "legend": True}, head=3),
             "excel": DATA_BOX,
             "after": "<p>Now the legend says <strong>Ana (km)</strong> and <strong>Raj (km)</strong>. Row 3 has the names, so both ranges must start on row 3. They must both end on row 8 too.</p>",
             "remember": rem(2, 3)},
            {"type": "quiz", "title": "Predict the result", "ask": "You select A2:A7. You hold Ctrl and select C3:C7. What is the problem?",
             "options": ["The ranges start on different rows", "The ranges are in different columns", "Column B is missing", "Ctrl selects only one range"], "answer": 0, "explain": "The first range has six cells and the second has five. The names and the numbers would not match."},
            {"type": "fill", "ask": "Make a chart of column A and column E. The headings are in row 1 and the data ends in row 12.",
             "code": ["1. Drag over [[A1:A12]]", "2. Hold [[Ctrl]] and drag over [[E1:E12]]", "3. Choose [[Insert]] > Charts"], "extra": ["Shift", "E2:E12"],
             "explain": "Both ranges start on row 1, with the headings, and both end on row 12."},
            {"type": "code", "title": "Your turn: film tickets",
             "html": "<p>Make a <strong>column</strong> chart that shows the <strong>Tickets</strong> for each <strong>Film</strong>. Do not draw the minutes. Give the chart the title <strong>Tickets sold for each film</strong>.</p>",
             "sheet": chart(table(fh, films), 4, 6, {"A": 88, "B": 76, "C": 72}),
             "hint": "Select A1:A5, add C1:C5, then click Column. The title is in + Elements.",
             "checks": [ec("There is a column chart", kind="column"), ec("The chart draws only the Tickets", series=["Tickets"]), ec("The film names are along the axis", cats=names(films)), ec("The title is Tickets sold for each film", title="Tickets sold for each film")],
             "solution": ["Insert Column chart: A1:A5,C1:C5", "Give it the title: Tickets sold for each film"]},
            {"type": "code", "title": "Find the mistake: the zoo shows",
             "html": "<p>This chart should compare the <strong>Visitors</strong> at the four shows. But one bar is much too long, and there are bars that nobody asked for. Fix the data that the chart uses. Keep the <strong>bar</strong> chart.</p>",
             "sheet": chart(under("Zoo shows on Sunday", zh, zoo), 5, 9, {"A": 72, "B": 104, "C": 76, "D": 60}, {"src": "A3:D8", "type": "bar", "title": "Visitors at each show", "legend": True}, head=3),
             "hint": "Leave out the Total row and the columns for shows and staff. Use Select Data: two ranges with a comma between them.",
             "checks": [ec("The chart draws only the Visitors", series=["Visitors"]), ec("The Total row is not in the chart", cats=names(zoo[:4])), ec("It is still a bar chart", kind="bar", series=["Visitors"])],
             "solution": ["Chart data: A3:A7,C3:C7"]},
        ]})

    # ---------- Lesson 2: comparative charts ----------
    cafe = [["Tea", "24", "36"], ["Cocoa", "18", "42"], ["Juice", "30", "15"], ["Milk", "12", "9"]]
    ch = ["Drink", "Small", "Large"]
    towns = [["Jan", "4", "19"], ["Mar", "9", "21"], ["May", "16", "24"], ["Jul", "22", "27"], ["Sep", "17", "25"], ["Nov", "8", "21"]]
    th = ["Month", "Hill Top", "Sand Bay"]
    sport = [["Swimming", "34", "41"], ["Tennis", "22", "18"], ["Judo", "15", "27"], ["Rowing", "9", "12"]]
    sport_cells = table(["Club", "Last year", "This year"], sport)
    votes = [["Pizza", "12", "20"], ["Pasta", "9", "7"], ["Curry", "16", "11"], ["Salad", "5", "8"]]
    vh = ["Lunch", "Year 10", "Year 11"]
    out.append({
        "id": "comparative-charts", "title": "Comparative Charts",
        "summary": "Show two series side by side, and group the right things together.",
        "steps": [
            {"type": "learn", "title": "Two series, side by side",
             "html": "<p>A caf\u00e9 sells drinks in two sizes. Compare them in one chart.</p><!--term--><!--term-->"
                     "<ol><li>Drag over <strong>A1:C5</strong>.</li><li>Click <strong>Column</strong>.</li><li>Click <strong>+ Elements</strong> and type the title <strong>Drinks sold on Monday</strong>.</li></ol>",
             "terms": [term("Comparative chart"), term("Clustered")],
             "sheet": chart(table(ch, cafe), 4, 6, {"A": 72, "B": 68, "C": 68}),
             "excel": CLUSTER_BOX,
             "after": "<p>Each drink has two columns next to each other. The legend says which colour is <strong>Small</strong> and which is <strong>Large</strong>. You can see at once that large cocoa sells best.</p>",
             "cheat": [{"code": "Clustered Column", "say": "Upright bars, side by side"}, {"code": "Clustered Bar", "say": "Sideways bars, side by side"}],
             "remember": rem(5)},
            {"type": "learn", "title": "Compare changes with lines",
             "html": "<p>This table has the temperature in two towns during the year. Months go in order, so a <strong>comparative line chart</strong> is the best choice.</p>"
                     "<ol><li>Click cell <strong>A1</strong>, then click <strong>Line</strong>.</li><li>In which month are the two lines closest together?</li></ol>",
             "sheet": chart(table(th, towns), 4, 8, {"A": 72, "B": 80, "C": 84}),
             "after": "<p>The lines are closest in <strong>July</strong>: 22 and 27. Hill Top changes a lot during the year, but Sand Bay is warm all the time. Lines make this easy to see.</p>",
             "remember": rem(6)},
            {"type": "quiz", "ask": "You want to compare how the price of bread and the price of rice changed over ten years. Which chart is best?",
             "options": ["A comparative line chart", "A comparative bar chart", "Two pie charts", "One pie chart"], "answer": 0, "explain": "The prices change over time, so use lines. There are two series, one for bread and one for rice."},
            {"type": "learn", "title": "Group the right things",
             "html": "<p>This chart groups the drinks by <strong>size</strong>. You can compare tea with cocoa, but it is hard to compare small tea with large tea.</p><!--term-->"
                     "<p>Click <strong>Switch Row/Column</strong> above the chart. Click it again to go back.</p>",
             "terms": [term("Switch Row/Column")],
             "image": img("switch-row-column", "The same numbers in two charts. In the first chart, the groups are the drinks and the colours are the sizes. After Switch Row/Column, the groups are the sizes and the colours are the drinks"),
             "sheet": chart(table(ch, cafe), 4, 6, {"A": 72, "B": 68, "C": 68}, {"src": "A1:C5", "type": "column", "swap": True, "title": "Drinks sold on Monday", "legend": True}),
             "excel": SWITCH_BOX,
             "after": "<p>Before: two groups with four colours. After: four groups with two colours. The numbers are the same. Bars that you want to compare should stand <strong>next to each other</strong>.</p>",
             "remember": rem(7)},
            {"type": "quiz", "title": "Predict the result", "ask": "A clustered column chart has 5 cities along the axis and 2 colours in the legend. You click Switch Row/Column. What do you see?",
             "options": ["2 groups with 5 colours", "5 groups with 2 colours", "10 groups with 1 colour", "2 groups with 2 colours"], "answer": 0, "explain": "The categories and the series change places. The cities become the colours."},
            {"type": "fill", "ask": "Finish the sentences about a chart of boys and girls in four sports clubs.",
             "code": ["The [[categories]] are the four clubs.", "The two [[series]] are boys and girls.", "The [[legend]] shows which colour is which."], "extra": ["axis", "title"],
             "explain": "Each club has a group of two bars. Boys and girls are the two series."},
            {"type": "code", "title": "Your turn: the sports clubs",
             "html": "<p>Make a comparative <strong>bar</strong> chart (sideways bars) of the members <strong>last year</strong> and <strong>this year</strong>. There must be one group for each club. Add:</p>"
                     "<ul><li>the title <strong>Club members in two years</strong></li><li>the horizontal axis title <strong>Members</strong></li><li>the vertical axis title <strong>Club</strong></li><li>a legend</li></ul>",
             "sheet": chart(sport_cells, 4, 6, {"A": 88, "B": 80, "C": 80}),
             "hint": "Select A1:C5 and click Bar. In a bar chart the numbers are along the bottom, so Members is the horizontal title.",
             "checks": [ec("It is a bar chart", kind="bar"), ec("There is one group for each club, with a colour for each year", cats=names(sport), series=["Last year", "This year"]), ec("The title is Club members in two years", title="Club members in two years"),
                        ec("The axis titles are Members and Club", x="Members", y="Club"), ec("The legend is on", legend=True)],
             "solution": ["Insert Bar chart: A1:C5", "Give it the title: Club members in two years", "Horizontal title: Members", "Vertical title: Club"]},
            {"type": "code", "title": "Find the mistake: the lunch vote",
             "html": "<p>The cook wants to compare <strong>Year 10</strong> and <strong>Year 11</strong> for each lunch. Now the wrong things are grouped together, and nobody knows what the colours mean. Fix both problems.</p>",
             "sheet": chart(table(vh, votes), 4, 6, {"A": 72, "B": 72, "C": 72}, {"src": "A1:C5", "type": "column", "swap": True, "title": "Votes for lunch", "x": "Lunch", "y": "Votes", "legend": False}),
             "hint": "Use Switch Row/Column first. Then look in + Elements for the legend.",
             "checks": [ec("There is one group for each lunch, with a colour for each year", cats=names(votes), series=["Year 10", "Year 11"]), ec("The legend is on", legend=True, cats=names(votes))],
             "solution": ["Switch Row/Column", "Turn the legend on"]},
        ]})

    # ---------- Lesson 3: combination chart with a secondary axis ----------
    ice = [["Mon", "180", "18"], ["Tue", "240", "21"], ["Wed", "310", "24"], ["Thu", "430", "28"], ["Fri", "390", "27"]]
    ih = ["Day", "Ice creams", "Temperature"]
    river = [["Jan", "95", "2.6"], ["Feb", "80", "2.4"], ["Mar", "60", "1.9"], ["Apr", "35", "1.2"], ["May", "20", "0.8"], ["Jun", "45", "1.4"]]
    rvh = ["Month", "Rain (mm)", "River (m)"]
    game = [["Level 1", "9500", "3"], ["Level 2", "8200", "6"], ["Level 3", "5100", "11"], ["Level 4", "2600", "18"]]
    gh = ["Level", "Players", "Minutes"]
    out.append({
        "id": "combination-charts-and-secondary-axis", "title": "Combination Chart with a Secondary Axis",
        "summary": "Put columns and a line in one chart, each with its own scale.",
        "steps": [
            {"type": "learn", "title": "One scale is not enough",
             "html": "<p>Do people buy more ice cream on hot days? In this chart the temperature is so small that you can hardly see it.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>In <strong>Change Chart Type</strong>, choose <strong>Combo</strong>.</li><li>Ice creams: <strong>Clustered Column</strong>. Temperature: <strong>Line</strong>.</li><li>Tick <strong>Secondary Axis</strong> for Temperature. Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Combination chart"), term("Primary axis"), term("Secondary axis")],
             "image": img("two-number-scales", "A combination chart. Blue columns use the primary axis on the left, from 0 to 500 ice creams. An orange line uses the secondary axis on the right, from 0 to 30 degrees"),
             "sheet": chart(table(ih, ice), 4, 7, {"A": 60, "B": 88, "C": 100}, {"src": "A1:C6", "type": "column", "title": "Ice creams and temperature", "legend": True}),
             "excel": COMBO_BOX,
             "after": "<p>Now the line has its own scale on the right. The columns and the line go up and down together, so hot days do sell more ice cream.</p>",
             "cheat": [{"code": "Change Chart Type > Combo", "say": "Columns and a line in one chart"}, {"code": "\u2611 Secondary Axis", "say": "Give this series its own scale on the right"}],
             "remember": rem(8, 10)},
            {"type": "quiz", "ask": "Which two series need a secondary axis?",
             "options": ["Visitors (0 to 9000) and ticket price (5 to 12 dollars)", "Boys (0 to 30) and girls (0 to 30)", "Sales in May and sales in June", "Apples sold and pears sold"], "answer": 0, "explain": "Visitors and prices have different units and very different sizes. The other pairs can share one scale."},
            {"type": "learn", "title": "Say what each scale means",
             "html": "<p>Look at this chart. Is 20 on the right 20 degrees, or 20 ice creams?</p>"
                     "<ol><li>Click <strong>+ Elements</strong>.</li><li>Horizontal axis title: <strong>Day</strong>.</li><li>Primary vertical axis title: <strong>Ice creams sold</strong>.</li><li>Secondary vertical axis title: <strong>Temperature (\u00b0C)</strong>. Click <strong>OK</strong>.</li></ol>",
             "sheet": chart(table(ih, ice), 4, 7, {"A": 60, "B": 88, "C": 100}, {"src": "A1:C6", "type": "combo", "ser": [{"t": "column"}, {"t": "line", "a2": True}], "title": "Ice creams and temperature", "legend": True}),
             "excel": TITLE_BOX,
             "after": "<p>A combination chart usually has <strong>four</strong> titles: the chart title and three axis titles. Now everyone can read both scales.</p>",
             "remember": rem(9)},
            {"type": "quiz", "title": "Predict the result", "ask": "A combo chart shows sales in dollars and the number of staff. The staff line is flat at the bottom. What did the person forget?",
             "options": ["To tick Secondary Axis for Staff", "To add a chart title", "To select the headings", "To change the staff to columns"], "answer": 0, "explain": "The line uses the big scale for the sales. With its own axis on the right, you can see the line go up and down."},
            {"type": "fill", "ask": "A chart shows the rainfall in millimetres and the hours of sun for each month. Finish the plan.",
             "code": ["Rainfall: [[Clustered Column]], on the [[primary]] axis", "Sun: [[Line]], on the [[secondary]] axis", "Titles: Month, Rainfall (mm) and Sun (hours)"], "extra": ["Pie", "horizontal"],
             "explain": "Two chart types, two scales, and a title with the unit on each axis."},
            {"type": "code", "title": "Your turn: rain and the river",
             "html": "<p>Make a combination chart of the whole table.</p><ol><li><strong>Rain (mm)</strong>: columns on the primary axis.</li><li><strong>River (m)</strong>: a line on the secondary axis.</li><li>Chart title: <strong>Rain and river height</strong>.</li><li>Axis titles: <strong>Month</strong>, <strong>Rain (mm)</strong> on the left and <strong>River height (m)</strong> on the right.</li></ol>",
             "sheet": chart(table(rvh, river), 4, 8, {"A": 68, "B": 88, "C": 84}),
             "hint": "Select A1:C7 and click Combo. Tick Secondary Axis for River (m). The four titles are in + Elements.",
             "checks": [ec("Rain is columns on the primary axis", combo={"Rain (mm)": ["column", False]}), ec("River is a line on the secondary axis", combo={"River (m)": ["line", True]}), ec("The title is Rain and river height", title="Rain and river height"),
                        ec("The axis titles are Month, Rain (mm) and River height (m)", x="Month", y="Rain (mm)", y2="River height (m)")],
             "solution": ["Insert Combo chart: A1:C7", "Combo: Rain (mm) = Column, River (m) = Line (secondary axis)", "Give it the title: Rain and river height", "Horizontal title: Month", "Vertical title: Rain (mm)", "Secondary title: River height (m)"]},
            {"type": "code", "title": "Find the mistake: the wrong series moved",
             "html": "<p>This chart shows how many people play each level of a game, and how long the level takes. The report says: \u201cPlayers are <strong>columns</strong> on the <strong>left</strong> axis, and Minutes is a <strong>line</strong> on the <strong>right</strong> axis.\u201d Make the chart match the report. Then add the secondary axis title <strong>Minutes</strong>.</p>",
             "sheet": chart(table(gh, game), 4, 6, {"A": 76, "B": 76, "C": 76}, {"src": "A1:C5", "type": "combo", "ser": [{"t": "line", "a2": True}, {"t": "column"}], "title": "Players and time for each level", "x": "Level", "y": "Players", "legend": True}),
             "hint": "Click Combo\u2026 and change both series. Untick Secondary Axis for Players and tick it for Minutes.",
             "checks": [ec("Players is columns on the primary axis", combo={"Players": ["column", False]}), ec("Minutes is a line on the secondary axis", combo={"Minutes": ["line", True]}), ec("The secondary axis title is Minutes", y2="Minutes")],
             "solution": ["Combo: Players = Column, Minutes = Line (secondary axis)", "Secondary title: Minutes"]},
        ]})

    # ---------- Lesson 4: axis scale and intervals ----------
    books = [["Mon", "14"], ["Tue", "27"], ["Wed", "33"], ["Thu", "21"], ["Fri", "38"]]
    bh = ["Day", "Books"]
    bikes = [["North", "485"], ["South", "492"], ["East", "498"], ["West", "488"]]
    bkh = ["Shop", "Bikes"]
    steps_ = [["Mon", "6200"], ["Tue", "8100"], ["Wed", "5400"], ["Thu", "9300"], ["Fri", "7700"], ["Sat", "11800"]]
    sth = ["Day", "Steps"]
    pool = [["Mon", "120", "24"], ["Tue", "150", "25"], ["Wed", "90", "22"], ["Thu", "170", "27"], ["Fri", "210", "28"]]
    plh = ["Day", "Swimmers", "Water (\u00b0C)"]
    out.append({
        "id": "axis-scale-and-intervals", "title": "Axis Scale and Intervals",
        "summary": "Choose where an axis starts and ends, and the gap between its numbers.",
        "steps": [
            {"type": "learn", "title": "Set your own scale",
             "html": "<p>Exam questions often tell you the exact scale to use.</p><!--term--><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>Axis Scale\u2026</strong> above the chart.</li><li>Minimum: <strong>0</strong>. Maximum: <strong>40</strong>. Major unit: <strong>10</strong>.</li><li>Click <strong>OK</strong>. Then try a major unit of <strong>5</strong>.</li></ol>",
             "terms": [term("Scale"), term("Axis minimum"), term("Axis maximum"), term("Interval")],
             "sheet": chart(table(bh, books), 3, 7, {"A": 64, "B": 68}, {"src": "A1:B6", "type": "column", "title": "Library books each day", "x": "Day", "y": "Books"}),
             "excel": SCALE_BOX,
             "after": "<p>With an interval of 10 there are five numbers: 0, 10, 20, 30 and 40. With 5 there are nine. The columns stay the same height. Only the lines behind them change.</p>",
             "cheat": [{"code": "Minimum 0, Maximum 40", "say": "Where the axis starts and ends"}, {"code": "Major unit 10", "say": "The interval between the numbers"}],
             "remember": rem(11)},
            {"type": "quiz", "ask": "An axis goes from 0 to 60 with an interval of 20. Which numbers are on the axis?",
             "options": ["0, 20, 40, 60", "20, 40, 60, 80", "0, 10, 20, 30, 40, 50, 60", "0, 60"], "answer": 0, "explain": "Start at the minimum and add 20 each time, until you get to the maximum."},
            {"type": "learn", "title": "A scale can trick people",
             "html": "<p>\u201cEast sells far more bikes than North!\u201d Is that true? Look at the numbers on the axis.</p>"
                     "<ol><li>Read B2 and B4 in the sheet.</li><li>Click <strong>Axis Scale\u2026</strong>. Change the minimum to <strong>0</strong> and the maximum to <strong>600</strong>. Empty the <strong>Major unit</strong> box and click <strong>OK</strong>.</li></ol>",
             "image": img("start-at-zero", "The same two numbers, 485 and 498, in two charts. When the axis starts at 480, the second column looks more than three times as tall. When the axis starts at 0, the two columns look almost the same"),
             "sheet": chart(table(bkh, bikes), 3, 6, {"A": 72, "B": 68}, {"src": "A1:B5", "type": "column", "title": "Bikes sold", "x": "Shop", "y": "Bikes", "scale": {"y": [480, 500, 5]}}),
             "after": "<p>East sold 498 bikes and North sold 485. That is only 13 more. The first chart started at 480, so it showed only the tops of the columns. Excel sometimes does this by itself when the numbers are close together.</p>",
             "remember": rem(12)},
            {"type": "learn", "title": "New data, old scale",
             "html": "<p>This chart has a maximum of 40. On Friday, more people came and borrowed <strong>65</strong> books.</p>"
                     "<ol><li>Click <strong>B6</strong> and type <strong>65</strong>. Look at Friday's column.</li><li>Click <strong>Axis Scale\u2026</strong>, change the maximum to <strong>70</strong> and click <strong>OK</strong>.</li></ol>",
             "sheet": chart(table(bh, books), 3, 7, {"A": 64, "B": 68}, {"src": "A1:B6", "type": "column", "title": "Library books each day", "x": "Day", "y": "Books", "scale": {"y": [0, 40, 10]}}, open=["B6"], target=["B6"]),
             "excel": LOG_BOX,
             "after": "<p>First, the column stopped at 40, so it looked like 40 books. An automatic scale grows with the data. A scale that you typed does not.</p>",
             "remember": rem(13, 14)},
            {"type": "quiz", "title": "Predict the result", "ask": "The values are 12, 35 and 52. The axis maximum is 50. What happens to the column for 52?",
             "options": ["It is cut off at 50", "It goes over the title", "The axis grows to 60", "It disappears"], "answer": 0, "explain": "You typed the maximum, so Excel keeps it. The top of the column is cut off, and it looks like 50."},
            {"type": "fill", "ask": "The question says: \u201cThe axis starts at 0 and ends at 900, and the numbers go up in 150s.\u201d Fill in the Format Axis boxes.",
             "code": ["Minimum: [[0]]", "Maximum: [[900]]", "Major unit: [[150]]"], "extra": ["6", "1050"],
             "explain": "\u201cGo up in 150s\u201d is the interval. In Excel, that is the Major unit."},
            {"type": "code", "title": "Your turn: a week of steps",
             "html": "<p>Make a <strong>line</strong> chart of the steps for each day.</p><ol><li>Title: <strong>My steps this week</strong>. Axis titles: <strong>Day</strong> and <strong>Steps</strong>.</li><li>Scale: from <strong>0</strong> to <strong>12000</strong>, with an interval of <strong>3000</strong>.</li></ol>",
             "sheet": chart(table(sth, steps_), 3, 8, {"A": 64, "B": 72}),
             "hint": "Select A1:B7 and click Line. Titles are in + Elements. The scale is in Axis Scale.",
             "checks": [ec("It is a line chart of the steps", kind="line", series=["Steps"]), ec("The title is My steps this week", title="My steps this week"), ec("The axis titles are Day and Steps", x="Day", y="Steps"), ec("The scale goes from 0 to 12000 in steps of 3000", kind="line", scale={"y": [0, 12000, 3000]})],
             "solution": ["Insert Line chart: A1:B7", "Give it the title: My steps this week", "Horizontal title: Day", "Vertical title: Steps", "Primary scale: 0 to 12000, interval 3000"]},
            {"type": "code", "title": "Find the mistake: the swimming pool",
             "html": "<p>One column is cut off, and the left axis does not start at 0. The right axis has the wrong interval. Fix the scales:</p><ul><li><strong>Primary axis:</strong> 0 to 250, interval 50</li><li><strong>Secondary axis:</strong> 0 to 30, interval 6</li></ul>",
             "sheet": chart(table(plh, pool), 4, 7, {"A": 60, "B": 88, "C": 84}, {"src": "A1:C6", "type": "combo", "ser": [{"t": "column"}, {"t": "line", "a2": True}], "title": "Swimmers and water temperature", "x": "Day", "y": "Swimmers", "y2": "Water (\u00b0C)", "legend": True,
                                                                                    "scale": {"y": [50, 200, 50], "y2": [0, 30, 15]}}),
             "hint": "Axis Scale has one row of boxes for each axis.",
             "checks": [ec("The primary axis goes from 0 to 250 in steps of 50", scale={"y": [0, 250, 50]}), ec("The secondary axis goes from 0 to 30 in steps of 6", scale={"y2": [0, 30, 6]})],
             "solution": ["Primary scale: 0 to 250, interval 50", "Secondary scale: 0 to 30, interval 6"]},
        ]})

    # ---------- Lesson 5: labels ----------
    travel = [["Bus", "90"], ["Walk", "50"], ["Car", "40"], ["Bike", "20"]]
    tvh = ["Travel", "Students"]
    medals = [["Red", "14"], ["Blue", "9"], ["Green", "17"], ["Gold", "11"]]
    mh = ["House", "Medals"]
    phone = [["Games", "80"], ["Chat", "60"], ["Music", "40"], ["Maps", "20"]]
    pnh = ["App", "Minutes"]
    recycle = [["Paper", "120", "3"], ["Glass", "60", "2"], ["Metal", "36", "1"], ["Plastic", "84", "4"]]
    rch = ["Material", "Weight (kg)", "Bins"]
    out.append({
        "id": "chart-labels", "title": "Chart Labels",
        "summary": "Write names, values and percentages on a chart, and put them in the right place.",
        "steps": [
            {"type": "learn", "title": "Names and percentages on a pie",
             "html": "<p>How do 200 students get to school? Now you must look at the legend and guess the sizes.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>Labels\u2026</strong> above the chart. Tick <strong>Category name</strong> and <strong>Percentage</strong>, then click <strong>OK</strong>.</li><li>Click <strong>+ Elements</strong> and untick <strong>Legend</strong>.</li></ol>",
             "terms": [term("Category name"), term("Value"), term("Percentage")],
             "image": img("label-parts", "A pie chart with one slice for Bus. Three boxes show the labels that it can have: the category name Bus, the value 90 and the percentage 45%"),
             "sheet": chart(table(tvh, travel), 3, 6, {"A": 72, "B": 80}, {"src": "A1:B5", "type": "pie", "title": "How students get to school", "legend": True}),
             "excel": LABEL_BOX,
             "after": "<p>Excel works out the percentages for you. Bus is 90 out of 200 students, so it is <strong>45%</strong>. The names are on the slices now, so the legend is not needed.</p>",
             "cheat": [{"code": "Labels > Category name", "say": "Write the name on each slice"}, {"code": "Labels > Percentage", "say": "Write each slice's share of the pie"}],
             "remember": rem(15)},
            {"type": "quiz", "ask": "A pie chart has three slices: 30, 50 and 120. Which percentage label does the biggest slice show?",
             "options": ["60%", "120%", "50%", "40%"], "answer": 0, "explain": "The whole pie is 30 + 50 + 120 = 200. 120 out of 200 is 60%."},
            {"type": "learn", "title": "Values on columns",
             "html": "<p>Labels work on columns, bars and lines too.</p><!--term-->"
                     "<ol><li>Click <strong>Labels\u2026</strong> and tick <strong>Value</strong>. The Percentage box is grey. Why?</li><li>Label position: <strong>Outside End</strong>. Click <strong>OK</strong>.</li><li>Open <strong>Labels\u2026</strong> again and try <strong>Inside End</strong>.</li></ol>",
             "terms": [term("Label position")],
             "sheet": chart(table(mh, medals), 3, 6, {"A": 72, "B": 72}, {"src": "A1:B5", "type": "column", "title": "Medals on sports day", "x": "House", "y": "Medals"}),
             "excel": LEADER_BOX,
             "after": "<p><strong>Outside End</strong> puts the number above the column. <strong>Inside End</strong> puts it in the top of the column. Columns do not show parts of a whole, so Excel has no percentages for them.</p>",
             "remember": rem(16, 17)},
            {"type": "quiz", "title": "Predict the result", "ask": "Every slice of a pie has its category name and its value on it. The chart also has a legend. What can you take away?",
             "options": ["The legend", "The chart title", "The category names", "The values"], "answer": 0, "explain": "The legend only repeats the names. A chart with less on it is easier to read."},
            {"type": "fill", "ask": "The question says: \u201cLabel each sector with its name and its share of the whole.\u201d What do you do?",
             "code": ["1. Tick [[Category name]]", "2. Tick [[Percentage]]", "3. Untick [[Value]]", "4. Take away the [[legend]]"], "extra": ["Series name", "title"],
             "explain": "\u201cShare of the whole\u201d means the percentage. Excel ticks Value first, so untick it."},
            {"type": "code", "title": "Your turn: phone time",
             "html": "<p>Make a <strong>pie</strong> chart of the minutes for each app.</p><ol><li>Title: <strong>An evening on my phone</strong>.</li><li>Labels: <strong>category name</strong> and <strong>percentage</strong>, at the <strong>Outside End</strong>.</li><li>No legend.</li></ol>",
             "sheet": chart(table(pnh, phone), 3, 6, {"A": 72, "B": 76}),
             "hint": "Select A1:B5 and click Pie. Use Labels for the names and percentages, and + Elements for the title and the legend.",
             "checks": [ec("It is a pie chart of the four apps", kind="pie", cats=names(phone)), ec("The title is An evening on my phone", title="An evening on my phone"), ec("The labels show the category name and the percentage", labels=["name", "pct"]), ec("The labels are at the Outside End", labels=["name", "pct"], pos="out"), ec("There is no legend", kind="pie", legend=False)],
             "solution": ["Insert Pie chart: A1:B5", "Give it the title: An evening on my phone", "Labels: Category name, Percentage (Outside End)", "Turn the legend off"]},
            {"type": "code", "title": "Find the mistake: too many labels",
             "html": "<p>The task was: \u201cLabel each bar with its <strong>weight</strong>.\u201d But the labels repeat the names, and there is a legend with only one colour. Leave only the <strong>value</strong> on each bar, and take the legend away.</p>",
             "sheet": chart(table(rch, recycle), 4, 6, {"A": 80, "B": 96, "C": 56}, {"src": "A1:B5", "type": "bar", "title": "Recycling this month", "x": "Weight (kg)", "y": "Material", "legend": True, "lab": {"name": True, "value": True, "pos": "out"}}),
             "hint": "Open Labels and untick Category name. The legend is in + Elements.",
             "checks": [ec("The labels show only the value", labels=["value"]), ec("There is no legend", legend=False)],
             "solution": ["Labels: Value (Outside End)", "Turn the legend off"]},
        ]})

    # ---------- Lesson 6: pull out a pie sector ----------
    money = [["Food", "80"], ["Bus", "40"], ["Clothes", "50"], ["Savings", "30"]]
    mnh = ["Spent on", "Money ($)"]
    farm = [["Wheat", "45", "5"], ["Corn", "30", "4"], ["Beans", "15", "2"], ["Flowers", "10", "3"]]
    fah = ["Crop", "Fields", "Workers"]
    news = [["Sport", "36"], ["Music", "24"], ["Science", "12"], ["Travel", "8"]]
    nwh = ["Topic", "Stories"]
    out.append({
        "id": "pull-out-a-pie-sector", "title": "Pull Out a Pie Sector",
        "summary": "Move one slice out of a pie chart, so that everyone looks at it.",
        "steps": [
            {"type": "learn", "title": "Make one slice stand out",
             "html": "<p>Mia wants to show how much she <strong>saves</strong>. Pull that slice out of the pie.</p><!--term--><!--term-->"
                     "<ol><li>Click the pie once. All the slices are selected.</li><li>Click the <strong>Savings</strong> slice again. Now only that slice is selected.</li><li>Click <strong>Pull Out\u2026</strong>, type <strong>20</strong> and click <strong>OK</strong>.</li></ol>",
             "terms": [term("Sector"), term("Pie explosion")],
             "image": img("pull-out-one-sector", "Two pie charts. In the first one, only one green sector is pulled out. In the second one, every sector is pulled out, because the whole pie was selected"),
             "sheet": chart(table(mnh, money), 3, 6, {"A": 84, "B": 84}, {"src": "A1:B5", "type": "pie", "title": "Mia's money in March", "legend": False, "lab": {"name": True, "pct": True, "pos": "out"}}),
             "excel": PULL_BOX,
             "after": "<p>Savings is pulled out, and it still says <strong>15%</strong>. The pie looks a little smaller, because Excel needs space for the slice that moved.</p>",
             "cheat": [{"code": "Click the pie, then click the slice", "say": "Select one slice"}, {"code": "Pie explosion: 20%", "say": "Pull it out. 0% puts it back"}],
             "remember": rem(18, 19)},
            {"type": "quiz", "ask": "You want to pull out one slice, but the whole pie comes apart. Why?",
             "options": ["All the slices were selected", "The slice was too small", "The chart has no title", "The labels were on"], "answer": 0, "explain": "The first click selects the whole pie. Click the slice one more time to select only that slice."},
            {"type": "learn", "title": "Put it back together",
             "html": "<p>Here, someone pulled out every slice. Now nothing stands out.</p>"
                     "<ol><li>Click <strong>Pull Out\u2026</strong>. Leave <strong>All the slices</strong>, type <strong>0</strong> and click <strong>OK</strong>.</li><li>Open it again. Choose <strong>Food</strong> and type <strong>15</strong>.</li></ol>",
             "sheet": chart(table(mnh, money), 3, 6, {"A": 84, "B": 84}, {"src": "A1:B5", "type": "pie", "title": "Mia's money in March", "legend": False, "lab": {"name": True, "pct": True, "pos": "out"}, "out": {"0": 25, "1": 25, "2": 25, "3": 25}}),
             "excel": EXAM_SECTOR,
             "after": "<p>0% puts a slice back in the pie. Food is now the only slice that is pulled out, so people look at it first.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": "A slice shows 25%. You pull it out by 40%. Which percentage does its label show now?",
             "options": ["25%", "65%", "40%", "15%"], "answer": 0, "explain": "The 40% is only how far the slice moves. The data does not change, so the label still says 25%."},
            {"type": "fill", "ask": "Pull out only the slice for Tea.",
             "code": ["1. Click the [[pie]]", "2. Click the [[Tea slice]]", "3. [[Drag]] it away from the centre"], "extra": ["legend", "Delete"],
             "explain": "One click selects the pie. The next click selects one slice. Then only that slice moves."},
            {"type": "code", "title": "Your turn: the farm",
             "html": "<p>Make a <strong>pie</strong> chart of the number of <strong>Fields</strong> for each <strong>Crop</strong>.</p><ol><li>Title: <strong>Fields on the farm</strong>.</li><li>Labels: <strong>category name</strong> and <strong>value</strong>. No legend.</li><li>Extract the <strong>Flowers</strong> sector.</li></ol>",
             "sheet": chart(table(fah, farm), 4, 6, {"A": 76, "B": 64, "C": 76}),
             "hint": "Select A1:B5 and click Pie. In Pull Out, choose Flowers and type a number such as 20.",
             "checks": [ec("It is a pie chart of the fields", kind="pie", series=["Fields"], cats=names(farm)), ec("The title is Fields on the farm", title="Fields on the farm"), ec("The labels show the category name and the value", labels=["name", "value"]), ec("There is no legend", kind="pie", legend=False), ec("Only the Flowers sector is pulled out", out=["Flowers"])],
             "solution": ["Insert Pie chart: A1:B5", "Give it the title: Fields on the farm", "Labels: Category name, Value (Outside End)", "Turn the legend off", "Pull out Flowers: 20%"]},
            {"type": "code", "title": "Find the mistake: the wrong sector",
             "html": "<p>The editor of a school newspaper wants people to notice the stories about <strong>Science</strong>. But another sector is pulled out. Fix the chart, so that only Science is pulled out.</p>",
             "sheet": chart(table(nwh, news), 3, 6, {"A": 76, "B": 72}, {"src": "A1:B5", "type": "pie", "title": "Stories in our newspaper", "legend": False, "lab": {"name": True, "pct": True, "pos": "out"}, "out": {"1": 25}}),
             "hint": "Set the sector that is out now to 0%. Then pull out Science.",
             "checks": [ec("Only the Science sector is pulled out", out=["Science"])],
             "solution": ["Pull out Music: 0%", "Pull out Science: 25%"]},
        ]})

    # ---------- Lesson 7: quiz and exam task ----------
    park, area = under("Water Park Season", PARK_HEAD, MONTHS), under("Income for the season", INCOME_HEAD, INCOME)
    out.append({
        "id": "exam-charts-quiz-and-exam-task", "title": "Quiz and Exam Task: Water Park Season",
        "summary": "Check the whole section with a quiz, then draw three exam charts for a water park.",
        "steps": [
            {"type": "learn", "title": "Section 8 in a nutshell",
             "html": "<ul><li>Use <strong>separate ranges</strong> to draw only the columns you need. Start and end on the same rows.</li><li>A <strong>comparative chart</strong> shows two or more series side by side, with a legend.</li><li>A <strong>combination chart</strong> has columns and a line. A <strong>secondary axis</strong> gives the line its own scale.</li>"
                     "<li>The <strong>minimum</strong>, the <strong>maximum</strong> and the <strong>interval</strong> make the scale.</li><li><strong>Labels</strong> can show a name, a value or, on a pie, a percentage.</li><li>You can pull one <strong>sector</strong> out of a pie. Its value stays the same.</li></ul>"},
            {"type": "quiz", "ask": "Names are in B2:B20 and scores are in G2:G20. What do you type in the Name Box to select both?",
             "options": ["B2:B20,G2:G20", "B2:G20", "B2,G20", "B2:B20:G2:G20"], "answer": 0, "explain": "A comma goes between separate ranges. B2:G20 is one big block with every column from B to G."},
            {"type": "quiz", "ask": "A chart shows visitors in thousands and the price of a ticket in dollars. What makes it easy to read?",
             "options": ["The price as a line on a secondary axis", "Both series as columns on one axis", "Two pie charts", "A longer chart title"], "answer": 0, "explain": "The units and the sizes are very different. A line with its own scale is easy to see."},
            {"type": "quiz", "ask": "Which boxes do you fill in for \u201c0 to 80, going up in 20s\u201d?",
             "options": ["Minimum 0, maximum 80, major unit 20", "Minimum 0, maximum 20, major unit 80", "Minimum 20, maximum 80, major unit 0", "Minimum 0, maximum 80, major unit 4"], "answer": 0, "explain": "The interval is the gap between two numbers. Excel calls it the Major unit."},
            {"type": "quiz", "ask": "Why can a column chart that starts at 90 be misleading?",
             "options": ["Small differences look very big", "The columns have no colour", "The legend is missing", "The numbers in the sheet change"], "answer": 0, "explain": "You see only the tops of the columns. A column chart should start at 0."},
            {"type": "quiz", "ask": "Which chart can have percentages as its labels?",
             "options": ["A pie chart", "A line chart", "A comparative bar chart", "A combination chart"], "answer": 0, "explain": "A pie shows the parts of a whole, so Excel can work out the share of each slice."},
            {"type": "code", "title": "Exam task 1: adults and children",
             "html": "<p><strong>Water Park Season.</strong> A water park is open from April to September.</p>"
                     "<ol><li>Make a comparative <strong>column</strong> chart of the <strong>Adults</strong> and <strong>Children</strong> for each month.</li><li>Title: <strong>Adults and children each month</strong>. Axis titles: <strong>Month</strong> and <strong>Visitors</strong>. Show a legend.</li><li>Scale: from <strong>0</strong> to <strong>5000</strong>, with an interval of <strong>1000</strong>.</li></ol>",
             "sheet": chart(park, 6, 10, PARK_W, head=3),
             "hint": "Select A3:C9, because the three columns are next to each other. Do not include the title in A1.",
             "checks": [ec("It is a column chart of Adults and Children", kind="column", series=["Adults", "Children"]), ec("The six months are along the axis", cats=names(MONTHS)), ec("The title is Adults and children each month", title="Adults and children each month"),
                        ec("The axis titles are Month and Visitors", x="Month", y="Visitors"), ec("The legend is on", legend=True), ec("The scale goes from 0 to 5000 in steps of 1000", kind="column", series=["Adults", "Children"], scale={"y": [0, 5000, 1000]})],
             "solution": ["Insert Column chart: A3:C9", "Give it the title: Adults and children each month", "Horizontal title: Month", "Vertical title: Visitors", "Primary scale: 0 to 5000, interval 1000"]},
            {"type": "code", "title": "Exam task 2: visitors and temperature",
             "html": "<ol><li>Make a <strong>combination</strong> chart of the <strong>Month</strong>, the <strong>Total visitors</strong> and the <strong>Average temperature</strong>. Leave out the adults and the children.</li><li>Show the visitors as <strong>columns</strong>, and the temperature as a <strong>line</strong> on the <strong>secondary axis</strong>.</li>"
                     "<li>Primary axis: <strong>0</strong> to <strong>10000</strong>, interval <strong>2000</strong>. Secondary axis: <strong>0</strong> to <strong>25</strong>, interval <strong>5</strong>.</li><li>Title: <strong>Visitors and temperature</strong>. Axis titles: <strong>Month</strong>, <strong>Visitors</strong> and <strong>Temperature (\u00b0C)</strong>.</li></ol>",
             "sheet": chart(park, 6, 10, PARK_W, head=3),
             "hint": "Select A3:A9, then add D3:E9. Click Combo and tick Secondary Axis for the temperature.",
             "checks": [ec("The chart draws only the Total visitors and the temperature", series=["Total visitors", TEMP]), ec("Total visitors is columns on the primary axis", combo={"Total visitors": ["column", False]}), ec("The temperature is a line on the secondary axis", combo={TEMP: ["line", True]}),
                        ec("The primary axis goes from 0 to 10000 in steps of 2000", kind="combo", scale={"y": [0, 10000, 2000]}), ec("The secondary axis goes from 0 to 25 in steps of 5", scale={"y2": [0, 25, 5]}),
                        ec("The chart has its title and three axis titles", title="Visitors and temperature", x="Month", y="Visitors", y2="Temperature (\u00b0C)")],
             "solution": ["Insert Combo chart: A3:A9,D3:E9", f"Combo: Total visitors = Column, {TEMP} = Line (secondary axis)", "Primary scale: 0 to 10000, interval 2000", "Secondary scale: 0 to 25, interval 5",
                          "Give it the title: Visitors and temperature", "Horizontal title: Month", "Vertical title: Visitors", "Secondary title: Temperature (\u00b0C)"]},
            {"type": "code", "title": "Exam task 3: where the money comes from",
             "html": "<ol><li>Make a <strong>pie</strong> chart of the <strong>Income</strong> for each <strong>Area</strong>. Leave out the staff.</li><li>Title: <strong>Income for each area</strong>.</li><li>Label each sector with its <strong>category name</strong> and <strong>percentage</strong>. Do not show a legend.</li><li>Extract the <strong>Slide photos</strong> sector.</li></ol>",
             "sheet": chart(area, 4, 8, INCOME_W, head=3),
             "hint": "Select A3:A7, then add C3:C7. Use Labels, + Elements and Pull Out above the chart.",
             "checks": [ec("It is a pie chart of the income", kind="pie", series=["Income ($)"], cats=names(INCOME)), ec("The title is Income for each area", title="Income for each area"), ec("The labels show the category name and the percentage", labels=["name", "pct"]),
                        ec("There is no legend", kind="pie", legend=False), ec("Only the Slide photos sector is pulled out", out=["Slide photos"])],
             "solution": ["Insert Pie chart: A3:A7,C3:C7", "Give it the title: Income for each area", "Labels: Category name, Percentage (Outside End)", "Turn the legend off", "Pull out Slide photos: 20%"]},
            {"type": "code", "title": "Exam task 4: read the chart",
             "html": "<p>Use the chart to answer the questions.</p><ol><li>Which month had the <strong>most visitors</strong>? Type its name in <strong>B1</strong>.</li><li>Which month was the <strong>warmest</strong>? Type its name in <strong>B2</strong>.</li><li>Was the busiest month also the warmest month? Type <strong>Yes</strong> or <strong>No</strong> in <strong>B3</strong>.</li></ol>",
             "sheet": chart({"A1": "Most visitors", "A2": "Warmest", "A3": "Same month?"} | {f"{k[0]}{int(k[1:]) + 4}": v for k, v in table(PARK_HEAD, [[*r[:3], f"=B{n}+C{n}", r[4]] for n, r in enumerate(MONTHS, 6)]).items()}, 6, 12, PARK_W | {"A": 112},
                            {"src": "A5:A11,D5:E11", "type": "combo", "ser": [{"t": "column"}, {"t": "line", "a2": True}], "title": "Visitors and temperature", "x": "Month", "y": "Visitors", "y2": "Temperature (\u00b0C)", "legend": True, "scale": {"y": [0, 10000, 2000], "y2": [0, 25, 5]}},
                            head=5, target=["B1", "B2", "B3"], bold=["A1", "A2", "A3", "A5", "B5", "C5", "D5", "E5"]),
             "hint": "The columns use the scale on the left. The line uses the scale on the right.",
             "checks": [fix(chk("text", "B1", "B1 holds the month with the most visitors", "Look for the tallest column.", is_="August")), fix(chk("text", "B2", "B2 holds the warmest month", "Look for the highest point on the line.", is_="July")),
                        fix(chk("text", "B3", "B3 says if it is the same month", "Compare your two answers.", is_="No"))],
             "solution": ["B1: August", "B2: July", "B3: No"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the <strong>practice file</strong> below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do the exam task again in Excel.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>), then compare with the model answer.</li></ol>"},
        ]})
    return out


def main():
    data_ = {"lessons": lessons()}
    balance(data_["lessons"])
    used = [t["word"] for les in data_["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data_["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), ("every approved card and Remember sentence is used once", set(T) ^ set(used), set(REM[1:]) ^ set(said))
    for les in data_["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-8.json").write_text(json.dumps(data_, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-8.json", sum(len(x["steps"]) for x in data_["lessons"]), "steps")


if __name__ == "__main__":
    main()
