"""Builds content/powerpoint-igcse/section-4.json (PowerPoint for IGCSE ICT, Section 4 Charts for the Exam, lessons 1 to 4). Run: python3 scripts/make_powerpoint_igcse_section4.py

Tasks are as in Section 1. Bar and stacked charts, data files, axis titles and the scale: see part 4 at the top of js/powerpoint-igcse.js.
All data and tasks are original. Approved cards, Remember sentences, exam task and plan: claude/powerpoint-igcse-section4-proposal.md.
Checked on 25 Dec 2026. Cambridge 0417 syllabus 2026-2028, section 16, and mark schemes: "vertical bar chart", both axis titles, minimum, maximum and increments, "100% accurate". Microsoft support: Insert > Chart, Chart Design > Add Chart Element >
Axis Titles, no axis titles on a pie, Format Axis > Axis Options with Minimum, Maximum, Major unit and Reset, and a lot of data goes from Excel to PowerPoint by copy and paste. Right-click the axis > Format Axis: Microsoft community answer.
Not found on a Microsoft page, so in claude/powerpoint-igcse-checks-for-mark.md: columns copied with Ctrl paste side by side in the grid of the chart."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_diagrams import ALT  # noqa: E402
from make_powerpoint_igcse_section1 import PC, lines  # noqa: E402
from make_powerpoint_igcse_section2 import saved, SAVE_IN  # noqa: E402
from make_powerpoint_igcse_section3 import only, rows  # noqa: E402
from make_powerpoint_section1 import chk, deck, first  # noqa: E402

BASIC, ADVANCED = "../powerpoint-course/", "../excel-advanced/"

# Key word cards and Remember boxes, as Mark approved them (25 Dec 2026)
T = {
    "Bar chart": "Sideways bars, good for long labels.",
    "Vertical bar chart": "The exam's name for a column chart.",
    "Comparative chart": "A chart that shows two or more series side by side. PowerPoint calls it Clustered.",
    "Stacked chart": "A chart that puts the series on top of each other, so that you also see the total.",
    "Data file": "A file with the numbers for your chart. Its name often ends in .csv.",
    "Data range": "The cells a chart is drawn from, headings included.",
    "Contiguous data": "Cells that are next to each other, in one block.",
    "Non-contiguous data": "Cells that are not next to each other. Hold Ctrl to select them together.",
    "Axis": "The line along the side or the bottom, with a scale or labels.",
    "Category axis": "The axis with the names, such as days or places.",
    "Value axis": "The axis with the numbers.",
    "Axis title": "A label that says what an axis means.",
    "Chart Elements": "The + button beside a chart, used to add titles, labels and the legend.",
    "Scale": "The numbers along an axis, from the lowest to the highest.",
    "Axis minimum": "The number where the axis starts.",
    "Axis maximum": "The number where the axis ends.",
    "Increment": "The gap between the numbers on an axis. PowerPoint calls it the Major unit.",
}
REM = {
    1: ["If the exam says vertical bar chart, choose Column.", "Choose Bar only for sideways bars."],
    2: ["Read which rows and columns the task asks for.", "Use only those, and include their headings."],
    3: ["Type each title exactly as it is in the task, with the same capital letters.", "Then check which axis it is on."],
    4: ["Type the minimum, the maximum and the Major unit.", "The maximum must not be lower than your biggest number."],
}

# "In PowerPoint" and "Exam tip" boxes
KIND = {"path": "Insert > Chart > Column", "note": "The first chart in the list is <strong>Clustered Column</strong>. <strong>Stacked Column</strong> is next to it. Sideways bars have their own name in the list: <strong>Bar</strong>. Do you have the wrong chart already? Use <strong>Chart Design</strong> &gt; <strong>Change Chart Type</strong>."}
FILE = {"mouse": "open the .csv file in Excel, copy the cells, then paste them in the grid of the chart.", "note": "Select the first column with its heading. Hold <kbd>Ctrl</kbd> and select the next one. Copy them. In PowerPoint, click the first cell of the grid and paste. Then delete the sample rows and columns that are left. "
        "You can also make the chart in Excel and copy it to the slide."}
AXT = {"path": "Chart Design > Add Chart Element > Axis Titles", "note": "Choose <strong>Primary Horizontal</strong> or <strong>Primary Vertical</strong>. Then click the title on the chart and type. <strong>Axis Titles</strong> is also in the <strong>+</strong> button beside the chart. On the slides here, it has its own button."}
SCALE = {"mouse": "right-click the numbers of the value axis, then click <strong>Format Axis</strong>.", "note": "Open <strong>Axis Options</strong>. Type the <strong>Minimum</strong> and the <strong>Maximum</strong>, then the <strong>Major</strong> unit. <strong>Reset</strong> beside a number makes it automatic again. On the slides here, <strong>Format Axis</strong> is a button."}
TIP_KIND = {"exam": True, "title": "Exam tip: vertical bar chart", "note": "The exam writes <strong>vertical bar chart</strong>, because its bars go up. In PowerPoint, that is a <strong>column</strong> chart. A chart with sideways bars is not what the task asks for."}
TIP_ONLY = {"exam": True, "title": "Exam tip: the word only", "note": "Look for the word <strong>only</strong> in the task. One column too many, or one row too many, can lose the mark for the chart."}
TIP_EXACT = {"exam": True, "title": "Exam tip: 100% accurate", "note": "Mark schemes often say that a title must be <strong>100% accurate</strong>. Check the spelling, the spaces and every capital letter."}
TIP_SCALE = {"exam": True, "title": "Exam tip: type all three numbers", "note": "PowerPoint chooses a scale by itself, and it can look nearly right. Open the box and type the minimum, the maximum and the increment that the task gives you."}


def term(word):
    return {"word": word, "say": T[word]}


def img(name):
    return {"src": f"powerpoint-igcse/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def chart(kind, data, x=2.33, y=5.07, w=29.21, h=12.09, **kw):
    return {"chart": kind, "id": 1, "x": x, "y": y, "w": w, "h": h, "data": data, **kw}


def plot(label, n, **kw):
    return {**chk("plot", label, "{got}.", slide=n), **kw}


def cols(data, *keep, rows_=None):   # what the learner copies from a data file
    return [[r[c] for c in keep] for i, r in enumerate(data) if rows_ is None or i in rows_]


TOOLS = ["charts"]

# Decks (all made up)
WAVE = first("Radio Wave 6", "The school radio station")
SHOWS = [["Show", "School days", "Weekend"], ["Music", "45", "30"], ["News", "25", "20"], ["Sport", "35", "50"]]
TEAM = [["Presenter", "Hours"], ["Ana", "12"], ["Bo", "18"], ["Carla", "9"]]
FERRY = first("Green Island Ferry", "What we carry in summer")
TRIPS = [["Month", "Cars", "Buses", "Visitors", "Lorries"], ["May", "120", "14", "2400", "30"], ["June", "180", "22", "3900", "34"], ["July", "260", "31", "6100", "41"], ["August", "310", "35", "7200", "38"]]
SHEET = [{"name": "ferry.csv", "rows": TRIPS}]
LIBRARY = first("Mill Road Library", "What people borrow")
LOANS = [["Month", "Loans"], ["January", "64"], ["February", "52"], ["March", "71"]]
SKATE = first("Rink Street Skate Hire", "Our busiest days")
HIRES = [["Day", "Skates", "Helmets"], ["Friday", "28", "20"], ["Saturday", "46", "41"], ["Sunday", "39", "30"]]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "bar-column-stacked-or-pie", "title": "Bar, Column, Stacked or Pie?",
        "summary": "Learn the exam's names for charts, and choose the right kind in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "Two names for one chart",
             "html": "<p>The exam and PowerPoint do not use the same name for the most common chart. This can cost you marks.</p><!--term--><!--term--><p>So a <strong>vertical bar chart</strong> in the exam is a <strong>column chart</strong> in PowerPoint. Its bars go up.</p>",
             "terms": [term("Vertical bar chart"), term("Bar chart")], "image": img("chart-types-exam"), "powerpoint": KIND,
             "after": f"<p>Is it your first chart in PowerPoint? Look at <a href=\"{BASIC}make-a-column-chart.html\">Make a Column Chart</a> in PowerPoint Basic.</p>",
             "cheat": [{"code": "Vertical bar chart", "say": "In PowerPoint: Insert > Chart > Column"}, {"code": "Chart Design > Change Chart Type", "say": "Choose another kind of chart"}]},
            {"type": "quiz", "ask": "A task says: Create a vertical bar chart. What do you choose in PowerPoint?",
             "options": ["Column", "Bar", "Pie", "Line"],
             "answer": 0, "explain": "Vertical means up and down. PowerPoint calls upright bars Column. Bar makes sideways bars."},
            {"type": "learn", "title": "Side by side, or one on top of the other",
             "html": "<p>This chart has two series: school days and weekend. There are two good ways to show them.</p><!--term--><!--term-->"
                     "<p>Try it:</p><ol><li>Click the chart. Then click <strong>Change Chart Type</strong>.</li><li>Choose <strong>Stacked Column</strong>. Now you see all the listeners of each show together.</li><li>Choose <strong>Clustered Bar</strong>. The bars are sideways.</li><li>Go back to <strong>Clustered Column</strong>.</li></ol>",
             "terms": [term("Comparative chart"), term("Stacked chart")], "deck": deck(only("Who listens to us?", chart("column", SHOWS, title="Listeners for each show")), tools=TOOLS, at=1),
             "after": "<p>In a bar chart, the first category is at the bottom. PowerPoint does that too.</p>",
             "cheat": [{"code": "Clustered Column", "say": "Series side by side: easy to compare"}, {"code": "Stacked Column", "say": "Series on top of each other: shows the total"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "In this stacked chart, Sport has 35 listeners on school days and 50 at the weekend. What does the full height of the Sport column show?",
             "deck": deck(only("Who listens to us?", chart("stack", SHOWS, title="Listeners for each show"))),
             "options": ["85 listeners in total", "50 listeners at the weekend", "35 listeners on school days", "15 more listeners at the weekend"],
             "answer": 0, "explain": "The parts are on top of each other, so the full column is the total: 35 + 50 = 85."},
            {"type": "quiz", "ask": "Which task needs a pie chart?",
             "options": ["Show how one hour of radio is shared between music, news and adverts", "Compare the listeners of two shows in each month", "Show the total of two series for each day", "Compare the number of songs in five shows"],
             "answer": 0, "explain": "One hour is one whole, and the slices are its parts. The other tasks compare amounts, so columns are better."},
            {"type": "fill", "ask": "Complete the sentences about chart types.",
             "code": ["Vertical bar chart: choose", "[[Column]].", "Series side by side:", "a [[clustered]] chart.", "Series on top of each other:", "a [[stacked]] chart."],
             "extra": ["Bar", "pie"], "explain": "The exam also says comparative for a chart with series side by side."},
            {"type": "code", "title": "Find the mistake: bars that lie down",
             "html": "<p>The task was: create a <strong>vertical bar chart</strong> to compare school days and weekend for each show.</p><p>Someone clicked <strong>Bar</strong>. Put it right. Do not change the numbers or the title.</p>",
             "deck": deck(WAVE, only("Who listens to us?", chart("bar", SHOWS, title="Listeners for each show")), tools=TOOLS, at=2), "powerpoint": TIP_KIND,
             "hint": "Click the chart, then Change Chart Type. Vertical bars are called Column. The two series must be side by side, so choose Clustered.",
             "checks": [plot("It is a vertical bar chart with the series side by side", 2, kind="column"), plot("The numbers and the title are the same", 2, cells=SHOWS, title="Listeners for each show")],
             "solution": lines([WAVE, only("Who listens to us?")], "[Change Chart 1, slide 2: Type Clustered Column]")},
            {"type": "code", "title": "Your turn: two charts to change",
             "html": "<p>Both charts have the right numbers but the wrong type.</p><ol><li>Slide 2: the chart must show the <strong>total</strong> listeners of each show, with school days and weekend as the parts of each upright column.</li>"
                     "<li>Slide 3: the task says \u201ccreate a <strong>vertical bar chart</strong> of the hours of each presenter\u201d.</li><li>Save the file as <strong>radio</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(WAVE, only("All our listeners", chart("column", SHOWS, title="Listeners for each show")), only("Hours on air", chart("pie", TEAM, title="Hours on air this month")), tools=TOOLS, save=SAVE_IN, at=2),
             "hint": "Slide 2: parts on top of each other are called Stacked, and upright bars are called Column. Slide 3: a vertical bar chart is a Clustered Column chart.",
             "checks": [plot("Slide 2: a stacked column chart", 2, kind="stack", cells=SHOWS), plot("Slide 3: a vertical bar chart", 3, kind="column", cells=TEAM), saved("radio")],
             "solution": lines([WAVE, only("All our listeners"), only("Hours on air")], "[Change Chart 1, slide 2: Type Stacked Column]", "[Change Chart 1, slide 3: Type Clustered Column]", "[Save as radio in Paper 2]")},
        ]})

    # ---------- Lesson 2 ----------
    cars = cols(TRIPS, 0, 1, 4)
    summer = cols(TRIPS, 0, 1, 2, rows_=(0, 2, 3, 4))
    out.append({
        "id": "choose-the-right-data", "title": "Choose the Right Data",
        "summary": "Take only the rows and columns that the task asks for, and paste them into your chart.",
        "steps": [
            {"type": "learn", "title": "More data than you need",
             "html": "<p>In the exam you do not type the numbers of a chart. You get them in a file.</p><!--term--><p>The file often has more columns than the task needs. That is a test: can you find the right ones?</p><!--term-->",
             "terms": [term("Data file"), term("Data range")], "image": img("data-file-to-chart"), "powerpoint": FILE,
             "cheat": [{"code": ".csv", "say": "A data file. Open it in Excel"}, {"code": "Ctrl + click and drag", "say": "In Excel: select cells that are not next to each other"}]},
            {"type": "quiz", "ask": "A file has these columns: A Month, B Cars, C Buses, D Visitors, E Lorries. The task: show the cars and the lorries for each month. Which columns do you copy?",
             "options": ["A, B and E", "B and E", "A, B, C and E", "A and B"],
             "answer": 0, "explain": "You need the names of the months too. Without column A, the chart does not know what each column shows."},
            {"type": "learn", "title": "Pick, copy, paste",
             "html": "<p>Cells for a chart can be in one block or in separate blocks. The syllabus has a word for each.</p><!--term--><!--term-->"
                     "<p>Try it. Show the <strong>cars</strong> and the <strong>lorries</strong> for each month:</p><ol><li>Click <strong>Chart</strong>, then <strong>Clustered Column</strong>.</li><li>Under the grid, click <strong>Open data file</strong>. Click the letters <strong>A</strong>, <strong>B</strong> and <strong>E</strong>.</li>"
                     "<li>Click <strong>Copy</strong>, then <strong>Paste in A1</strong>.</li><li>Series 3 is still there from the sample. Click a cell in its column, then <strong>Delete Column</strong>.</li></ol>",
             "terms": [term("Contiguous data"), term("Non-contiguous data")], "deck": deck(only("On the ferry"), tools=TOOLS, sheets=SHEET, at=1),
             "after": "<p>Here you click the letters one after the other. In Excel, hold <kbd>Ctrl</kbd> for the second block. Does the task ask for some of the rows? Click a row number to leave that row out.</p>",
             "cheat": [{"code": "Copy, then paste in the first cell", "say": "Put the data into the grid of the chart"}, {"code": "Delete Row, Delete Column", "say": "Take away the sample numbers that are left"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "Yusuf pasted his two columns over the sample. Then he closed the grid. What must he still do?",
             "deck": deck(only("On the ferry", chart("column", [["Month", "Cars", "Buses", "Series 3"], ["May", "120", "14", "2"], ["June", "180", "22", "2"], ["July", "260", "31", "3"], ["August", "310", "35", "5"]], title="Cars and buses"))),
             "options": ["Delete the column Series 3", "Delete the row August", "Paste the numbers again", "Change the chart to a pie"],
             "answer": 0, "explain": "Series 3 comes from the sample. It has nothing to do with the ferry, so the chart is not correct yet."},
            {"type": "fill", "ask": "Complete the sentences about the data for a chart.",
             "code": ["Copy the [[headings]] too.", "Cells in one block are", "[[contiguous]].", "In Excel, hold [[Ctrl]] to", "select separate blocks."],
             "extra": ["Shift", "totals"], "explain": "The headings become the names in the legend."},
            {"type": "code", "title": "Find the mistake: tiny columns",
             "html": "<p>The task was: show <strong>only the cars and the lorries</strong> for each month. This chart has one series too many. Its numbers are so big that you cannot see the others well.</p><p>Take the wrong series away.</p>",
             "deck": deck(FERRY, only("On the ferry", chart("column", cols(TRIPS, 0, 1, 3, 4), title="Cars and lorries on the ferry")), tools=TOOLS, sheets=SHEET, at=2), "powerpoint": TIP_ONLY,
             "hint": "Look at the legend: which name is not in the task? Click the chart, then Edit Data. Click a cell in that column, then Delete Column.",
             "checks": [plot("The chart has only the cars and the lorries for each month", 2, cells=cars), plot("It is still a vertical bar chart", 2, kind="column")],
             "solution": lines([FERRY, only("On the ferry")], "[Change Chart 1, slide 2: Delete column C]")},
            {"type": "code", "title": "Your turn: only the summer",
             "html": "<p>Use the data in <strong>ferry.csv</strong>.</p><ol><li>Slide 2: create a <strong>vertical bar chart</strong> that compares the <strong>cars</strong> and the <strong>buses</strong>. Use <strong>only June, July and August</strong>.</li><li>Save the file as <strong>ferry</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(FERRY, only("Cars and buses in summer"), tools=TOOLS, sheets=SHEET, save=SAVE_IN, at=2),
             "hint": "Click Chart, then Clustered Column. Open the data file: click A, B and C, and click the number 2 to leave out May. Copy and paste. Then delete the row and the column that are left from the sample.",
             "checks": [plot("It is a vertical bar chart", 2, kind="column"), plot("It has only the cars and the buses, for June, July and August", 2, cells=summer), saved("ferry")],
             "solution": lines([FERRY, only("Cars and buses in summer")], "[Insert Clustered Column Chart on slide 2]", "[Data file ferry.csv: copy columns A, B and C, rows 1, 3, 4 and 5]", f"[Fill in Chart 1, slide 2: {rows(summer)}]", "[Save as ferry in Paper 2]")},
        ]})

    # ---------- Lesson 3 ----------
    good = {"title": "Library loans in spring", "ct": "Month", "vt": "Number of Loans"}
    out.append({
        "id": "chart-title-and-axis-titles", "title": "Chart Title and Axis Titles",
        "summary": "Give a chart its title and a title for each axis, typed exactly as in the task.",
        "steps": [
            {"type": "learn", "title": "Names on one side, numbers on the other",
             "html": "<p>A column chart has two lines that everything stands on.</p><!--term--><!--term--><!--term--><p>In a column chart, the names are at the bottom and the numbers are at the side.</p>",
             "terms": [term("Axis"), term("Category axis"), term("Value axis")], "image": img("chart-parts-exam"),
             "after": "<p>A pie chart has no axes. So it can have a chart title, but no axis titles.</p>",
             "cheat": [{"code": "Category axis", "say": "The names, such as days or places"}, {"code": "Value axis", "say": "The numbers"}]},
            {"type": "quiz", "ask": "A column chart shows the number of books that people borrowed in each month. Which axis gets the title Number of Books?",
             "options": ["The value axis", "The category axis", "Both axes", "No axis: it goes in the legend"],
             "answer": 0, "explain": "The numbers are on the value axis. The months are on the category axis."},
            {"type": "learn", "title": "Three titles to type",
             "html": "<p>A task can ask for three titles: one for the chart and one for each axis.</p><!--term--><!--term-->"
                     "<p>Try it:</p><ol><li>Click the chart. Then click <strong>Chart Title</strong>, type <strong>Books in spring</strong> and click <strong>OK</strong>.</li><li>Click <strong>Axis Titles</strong>. Under the chart are the months, so type <strong>Month</strong> in the first box.</li>"
                     "<li>Beside the chart are the numbers, so type <strong>Books</strong> in the second box. Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Axis title"), term("Chart Elements")], "deck": deck(only("What people borrow", chart("column", LOANS, leg=False)), tools=[*TOOLS, "ctitles"], at=1), "powerpoint": AXT,
             "cheat": [{"code": "Add Chart Element > Axis Titles", "say": "Primary Horizontal is under the chart, Primary Vertical is beside it"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "This is a bar chart, so its bars are sideways. Where is the category axis now?",
             "deck": deck(only("What people borrow", chart("bar", LOANS, leg=False, title="Books in spring"))),
             "options": ["On the left side", "At the bottom", "At the top", "It is gone"],
             "answer": 0, "explain": "The names January, February and March are on the left. The numbers are at the bottom. So read the task: it says category or value, not left or bottom."},
            {"type": "fill", "ask": "Complete the sentences about titles.",
             "code": ["The names are on the", "[[category]] axis.", "The numbers are on the", "[[value]] axis.", "Copy every capital", "[[letter]] of a title."],
             "extra": ["legend", "number"], "explain": "Look at the names and the numbers on the chart before you type an axis title."},
            {"type": "code", "title": "Find the mistakes: two titles changed places",
             "html": "<p>The task was:</p><ul><li>Chart title: <strong>Library loans in spring</strong></li><li>Category axis title: <strong>Month</strong></li><li>Value axis title: <strong>Number of Loans</strong></li></ul><p>The two axis titles are on the wrong axes, and one letter in the chart title is wrong. Put it right.</p>",
             "deck": deck(LIBRARY, only("What people borrow", chart("column", LOANS, leg=False, title="Library loans in Spring", ct="Number of Loans", vt="Month")), tools=[*TOOLS, "ctitles"], at=2), "powerpoint": TIP_EXACT,
             "hint": "Click the chart, then Axis Titles. The months are under the chart, so Month goes in the first box. Then click Chart Title and compare each letter with the task.",
             "checks": [plot("The axis titles are on the right axes, and they are exact", 2, cat=good["ct"], val=good["vt"]), plot("The chart title is exact", 2, title=good["title"]), plot("The numbers are the same", 2, kind="column", cells=LOANS)],
             "solution": lines([LIBRARY, only("What people borrow")], "[Change Chart 1, slide 2: Title Library loans in spring, Category axis title Month, Value axis title Number of Loans]")},
            {"type": "code", "title": "Your turn: name everything",
             "html": "<p>Work on the chart on slide 2.</p><ol><li>Chart title: <strong>Visitors to the Reading Room</strong></li><li>Category axis title: <strong>Day of the Week</strong></li><li>Value axis title: <strong>Visitors</strong></li><li>Save the file as <strong>library</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(LIBRARY, only("Our quiet room", chart("column", [["Day", "Visitors"], ["Monday", "18"], ["Wednesday", "31"], ["Friday", "24"]], leg=False)), tools=[*TOOLS, "ctitles"], save=SAVE_IN, at=2),
             "hint": "Click the chart. Use Chart Title for the first one and Axis Titles for the other two. The names of the days are under the chart.",
             "checks": [plot("The chart title is exact", 2, title="Visitors to the Reading Room"), plot("The title of the category axis is exact", 2, cat="Day of the Week"), plot("The title of the value axis is exact", 2, val="Visitors"), saved("library")],
             "solution": lines([LIBRARY, only("Our quiet room")], "[Change Chart 1, slide 2: Title Visitors to the Reading Room, Category axis title Day of the Week, Value axis title Visitors]", "[Save as library in Paper 2]")},
        ]})

    # ---------- Lesson 4 ----------
    AX = [*TOOLS, "ctitles", "cscale"]
    out.append({
        "id": "axis-scale", "title": "Axis Scale: Minimum, Maximum and Increments",
        "summary": "Set where the value axis starts, where it ends, and the steps between its numbers.",
        "steps": [
            {"type": "learn", "title": "You choose the numbers",
             "html": "<p>PowerPoint chooses the numbers on the value axis for you. But the exam can ask for other ones.</p><!--term--><p>Three numbers decide the whole scale:</p><!--term--><!--term--><!--term-->",
             "terms": [term("Scale"), term("Axis minimum"), term("Axis maximum"), term("Increment")], "image": img("axis-scale-exam"),
             "cheat": [{"code": "Minimum, Maximum", "say": "Where the axis starts and ends"}, {"code": "Major unit", "say": "The increment: the gap between the numbers"}]},
            {"type": "quiz", "ask": "An axis has the minimum 0, the maximum 80 and increments of 20. Which numbers do you see on it?",
             "options": ["0, 20, 40, 60, 80", "20, 40, 60, 80, 100", "0, 80", "0, 10, 20, 30, 40"],
             "answer": 0, "explain": "Start at 0 and add 20 each time, until you are at 80."},
            {"type": "learn", "title": "Format the axis",
             "html": "<p>Try it:</p><ol><li>Click the chart. Then click <strong>Format Axis</strong>.</li><li>Type Minimum <strong>0</strong>, Maximum <strong>60</strong> and Major unit <strong>15</strong>. Click <strong>OK</strong>.</li><li>Open <strong>Format Axis</strong> again. Type the Minimum <strong>25</strong>. What happens to the Friday columns?</li>"
                     "<li>Open it once more and click <strong>Reset</strong>.</li></ol>",
             "deck": deck(only("Three busy days", chart("column", HIRES, title="What we hired out")), tools=AX, at=1), "powerpoint": SCALE,
             "after": f"<p>With a minimum of 25, Saturday looks many times busier than Friday. That is not true. A scale that does not start at 0 makes small differences look big. In the exam, type the numbers that the task gives you.</p><p>A chart can also have a second value axis, on the right. You can learn that in <a href=\"{ADVANCED}combination-charts-and-secondary-axis.html\">Excel Advanced</a>.</p>",
             "cheat": [{"code": "Right-click the value axis > Format Axis", "say": "Type the minimum, the maximum and the major unit"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "Why is there no column for the helmets on Friday?",
             "deck": deck(only("Three busy days", chart("column", HIRES, title="What we hired out", mn=20, mx=50, mu=10))),
             "options": ["Its number is 20, and the axis starts at 20", "Nobody typed a number for it", "The axis ends too low", "The legend covers it"],
             "answer": 0, "explain": "A column starts at the minimum. The number is 20 and the minimum is 20 too, so the column has no height."},
            {"type": "fill", "ask": "Complete the sentences about the scale.",
             "code": ["The axis starts at the", "[[minimum]].", "It ends at the [[maximum]].", "The exam says increments.", "PowerPoint says", "[[Major unit]]."],
             "extra": ["legend", "Series"], "explain": "The maximum must not be lower than the biggest number in your data."},
            {"type": "code", "title": "Find the mistake: columns without a top",
             "html": "<p>On Saturday, people hired 46 pairs of skates and 41 helmets. But this chart stops at 40, so the tops of both columns are cut off.</p><p>The task was: minimum <strong>0</strong>, maximum <strong>50</strong>, increments of <strong>10</strong>.</p>",
             "deck": deck(SKATE, only("Three busy days", chart("column", HIRES, title="What we hired out", mn=0, mx=40, mu=10)), tools=AX, at=2), "powerpoint": TIP_SCALE,
             "hint": "Click the chart, then Format Axis. Change the Maximum to 50. The other two numbers are right.",
             "checks": [plot("The value axis goes from 0 to 50", 2, min=0, max=50), plot("It goes up in steps of 10", 2, unit=10), plot("The chart and its numbers are the same", 2, kind="column", cells=HIRES)],
             "solution": lines([SKATE, only("Three busy days")], "[Change Chart 1, slide 2: Scale 0 to 50 in steps of 10]")},
            {"type": "code", "title": "Your turn: titles and scale",
             "html": "<p>Work on the chart on slide 2.</p><ol><li>Chart title: <strong>Skate hire in one weekend</strong></li><li>Category axis title: <strong>Day</strong></li><li>Value axis title: <strong>Number of Hires</strong></li><li>Value axis: minimum <strong>0</strong>, maximum <strong>54</strong>, increments of <strong>9</strong>.</li>"
                     "<li>Save the file as <strong>skate-hire</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(SKATE, only("Three busy days", chart("column", HIRES)), tools=AX, save=SAVE_IN, at=2),
             "hint": "Click the chart. Use Chart Title, then Axis Titles, then Format Axis. In Format Axis, type all three numbers. Save at the end.",
             "checks": [plot("The chart title is exact", 2, title="Skate hire in one weekend"), plot("Both axis titles are exact, and on the right axes", 2, cat="Day", val="Number of Hires"), plot("The value axis goes from 0 to 54", 2, min=0, max=54), plot("The increments are 9", 2, unit=9), saved("skate-hire")],
             "solution": lines([SKATE, only("Three busy days")], "[Change Chart 1, slide 2: Title Skate hire in one weekend, Category axis title Day, Value axis title Number of Hires, Scale 0 to 54 in steps of 9]", "[Save as skate-hire in Paper 2]")},
        ]})
    return out


POS = [2, 0, 3, 1, 0, 2, 1, 3]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-4.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-4.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
