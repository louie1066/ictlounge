"""Builds content/powerpoint-igcse/section-4.json (PowerPoint for IGCSE ICT, Section 4 Charts for the Exam). Run: python3 scripts/make_powerpoint_igcse_section4.py

Tasks are as in Section 1. Bar and stacked charts, data files, axis titles and the scale: see part 4 at the top of js/powerpoint-igcse.js.
All data and tasks are original. Approved cards, Remember sentences, exam task and plan: claude/powerpoint-igcse-section4-proposal.md.
Checked on 25 Dec 2026. Cambridge 0417 syllabus 2026-2028, section 16, and mark schemes: "vertical bar chart", both axis titles, minimum, maximum and increments, "100% accurate". Microsoft support: Insert > Chart, Chart Design > Add Chart Element >
Axis Titles, no axis titles on a pie, Format Axis > Axis Options with Minimum, Maximum, Major unit and Reset, and a lot of data goes from Excel to PowerPoint by copy and paste. Right-click the axis > Format Axis: Microsoft community answer.
Lessons 5 to 8, checked on 25 Dec 2026. Microsoft support: Chart Elements > Data Labels, Format Data Labels > Label Contains, "Explode or expand a pie chart" (double-click the slice and drag it; Format Data Series > Pie Explosion with a percentage).
Microsoft Learn, DataLabel.Separator: the usual separator is "either a comma or a newline, depending on the data label". Not found there: the name Point Explosion, and Outside End for each kind of chart.
Not found on a Microsoft page, so in claude/powerpoint-igcse-checks-for-mark.md: columns copied with Ctrl paste side by side in the grid of the chart."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_diagrams import ALT  # noqa: E402
from make_powerpoint_igcse_section1 import PC, lines  # noqa: E402
from make_powerpoint_igcse_section2 import same, saved, SAVE_IN, two  # noqa: E402
from make_powerpoint_igcse_section3 import only, rows  # noqa: E402
from make_powerpoint_section1 import chk, deck, first, slide  # noqa: E402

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
    "Legend": "The key that says which colour is which series.",
    "Category labels": "The names along the category axis. All of them must show in full.",
    "Outside End": "The place for a data label just past the end of a column, or just outside a pie.",
    "Sector": "The exam word for a slice of a pie chart.",
    "Sector labels": "The words and numbers on or beside the sectors, such as a name and a percentage.",
    "Extract a sector": "To pull one sector away from the rest of the pie.",
    "Point Explosion": "PowerPoint's name for how far one sector is pulled out, as a percentage.",
    "Split word": "A word that is cut in two at the end of a line.",
    "Fully visible": "Nothing is cut off or hidden. Mark schemes use these words.",
}
REM = {
    1: ["If the exam says vertical bar chart, choose Column.", "Choose Bar only for sideways bars."],
    2: ["Read which rows and columns the task asks for.", "Use only those, and include their headings."],
    3: ["Type each title exactly as it is in the task, with the same capital letters.", "Then check which axis it is on."],
    4: ["Type the minimum, the maximum and the Major unit.", "The maximum must not be lower than your biggest number."],
    5: ["A legend tells people what the colours mean.", "But if the task says no legend, leave it out."],
    6: ["Show only the labels that the task asks for.", "To pull out one sector, click the pie, then click that sector again."],
    7: ["Put the chart on the side that the task names.", "It must not cover any words, and every label must be fully visible."],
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

LABELS = {"mouse": "click the chart, then the <strong>+</strong> button beside it. Point at <strong>Data Labels</strong> and click the small arrow.", "note": "Choose <strong>Outside End</strong> to put the numbers above the columns. <strong>Legend</strong> is in the same list: take the tick away, or click its arrow for <strong>Right</strong>, <strong>Top</strong>, <strong>Left</strong> or <strong>Bottom</strong>. "
          "On the slides here, <strong>Data Labels</strong> and <strong>Legend</strong> are buttons."}
SECTORS = {"mouse": "right-click a data label, then click <strong>Format Data Labels</strong>.", "note": "Under <strong>Label Contains</strong>, tick <strong>Category Name</strong> and <strong>Percentage</strong>, and take the tick away from <strong>Value</strong>. Under <strong>Label Position</strong>, choose <strong>Outside End</strong>. PowerPoint starts with Best Fit."}
PULL = {"mouse": "click the pie, then double-click the sector and drag it away from the middle.", "note": "For an exact number, right-click the sector and choose <strong>Format Data Point</strong>. <strong>Point Explosion</strong> moves one sector. If you see <strong>Pie Explosion</strong>, the whole pie is selected, and all the sectors move."}
BESIDE = {"path": "Home > Layout > Two Content", "note": "Click the chart picture in the empty box, so that the chart goes straight into its place. You can also copy a chart from Excel, click the empty box and paste. Then compare the edges of the chart with the words."}
TIP_LEGEND = {"exam": True, "title": "Exam tip: do what the task says", "note": "Some tasks ask for a legend, and others say <strong>do not display a legend</strong>, even for a chart with two series. Follow the task, also when you would do it another way."}
TIP_ONE = {"exam": True, "title": "Exam tip: only one sector", "note": "The task may give you the name of the sector, or say <strong>the largest sector</strong>. Then find the biggest number yourself. All the others stay together."}
TIP_SEE = {"exam": True, "title": "Exam tip: look before you save", "note": "A chart can be correct and still lose a mark, because a label is cut off or a bullet is covered. Look at the finished slide in the slide show too."}
TIP_TICK = {"exam": True, "title": "Exam tip: tick off each part", "note": "Tick off every part of the question: type, data, titles, labels, legend, scale, place. Each one can be a mark."}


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
JUICE = first("Green Glass Juice Bar", "What we sell")
GLASSES = [["Juice", "Morning", "Afternoon"], ["Orange", "38", "20"], ["Apple", "24", "28"], ["Mango", "31", "22"]]
ONEDAY = [["Juice", "Glasses"], ["Orange", "38"], ["Apple", "24"], ["Mango", "31"]]
CINEMA = first("Star Lane Cinema", "The snack bar")
SNACKS = [["Snack", "Sold"], ["Popcorn", "180"], ["Nachos", "100"], ["Ice cream", "80"], ["Sweets", "40"]]
DRINKS = [["Drink", "Sold"], ["Water", "120"], ["Lemonade", "90"], ["Cocoa", "60"], ["Tea", "30"]]
BOWL = first("Silver Lane Bowling Club", "Come and play")
GAMES = [["Day", "Games"], ["Friday", "42"], ["Saturday", "65"], ["Sunday", "53"]]
AGES = [["Age", "Members"], ["Under 12", "30"], ["12 to 17", "50"], ["Adults", "20"]]
NP = {"lab": "percent", "lc": "np"}   # name and percentage


def beside(title, *points, side="right", pics=()):   # Two Content with the bullets on one side
    return {"layout": "two", "title": title, "body2" if side == "right" else "body": list(points), **({"pics": list(pics)} if pics else {})}


# The exam task, as Mark approved it
FLIGHTS = [["Day", "Visitors", "Morning flights", "Evening flights", "Passengers"], ["Thursday", "1450", "18", "12", "96"], ["Friday", "2100", "24", "20", "141"], ["Saturday", "5300", "42", "35", "246"], ["Sunday", "4650", "38", "27", "208"]]
TRAVEL = [["Travel", "Saturday", "Sunday"], ["Car", "2120", "1674"], ["Bus", "1325", "1395"], ["Train", "1060", "930"], ["Bicycle", "530", "372"], ["On foot", "265", "279"]]
FILES = [{"name": "balloon-flights.csv", "rows": FLIGHTS}, {"name": "visitors-travel.csv", "rows": TRAVEL}]
CLOUD = [first("Cloud Nine Balloon Festival", "Four days of balloons"), beside("When we fly", "First flight at sunrise", "Last flight before dark", "No flights in strong wind"), beside("Getting here", "Take the free bus", "Bring your bicycle", "The car park fills up early", side="left"),
         slide("What to bring", "A warm coat", "Good shoes", "A camera"), slide("See you there", "Gates open one hour before the first flight")]
FLY, WAY = cols(FLIGHTS, 0, 2, 3), cols(TRAVEL, 0, 1)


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

    # ---------- Lesson 5 ----------
    LEG = [*TOOLS, "ctitles", "clabels", "clegend"]
    out.append({
        "id": "data-labels-and-the-legend", "title": "Data Labels and the Legend",
        "summary": "Put the numbers above the columns, and decide if the chart needs a legend.",
        "steps": [
            {"type": "learn", "title": "Where do the numbers go?",
             "html": "<p>Data labels show the number of each column. A task often says where they go, such as <strong>above the columns</strong>.</p><!--term--><p>Do not mix them up with the names under the chart:</p><!--term-->",
             "terms": [term("Outside End"), term("Category labels")], "image": img("labels-and-legend"), "powerpoint": LABELS,
             "after": "<p>A stacked chart has no Outside End, because the next series sits on top.</p><p>Does the task ask for decimal places or a currency sign? In PowerPoint, right-click the numbers, click <strong>Format Axis</strong> or <strong>Format Data Labels</strong>, and open <strong>Number</strong>.</p>",
             "cheat": [{"code": "Data Labels > Outside End", "say": "Numbers above the columns"}, {"code": "Data Labels > Inside End", "say": "Numbers inside, at the top of the columns"}]},
            {"type": "quiz", "ask": "A task says: display the data values above the columns. Which place do you choose?",
             "options": ["Outside End", "Inside End", "Center", "Top"],
             "answer": 0, "explain": "Outside End is just past the end of each column. Top is a place for the legend, not for data labels."},
            {"type": "learn", "title": "Who is which colour?",
             "html": "<p>This chart has two colours. Without help, nobody knows what they mean.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the chart. Then click <strong>Legend</strong> and choose <strong>Bottom</strong>.</li><li>Click <strong>Data Labels</strong>, tick <strong>Value</strong> and choose <strong>Outside End</strong>. Click <strong>OK</strong>.</li>"
                     "<li>Open <strong>Data Labels</strong> again and choose <strong>Inside End</strong>. What is different?</li><li>Try the legend at the <strong>Right</strong> too. Do the names of the juices still fit?</li></ol>",
             "terms": [term("Legend")], "deck": deck(only("Morning or afternoon?", chart("column", GLASSES, title="Glasses of juice on Monday", leg=False)), tools=LEG, at=1),
             "after": "<p>With one series, all the columns have the same colour. Then a legend adds nothing.</p>",
             "cheat": [{"code": "Chart Elements > Legend", "say": "On or off, and its place: Right, Top, Left or Bottom"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "Somebody clicks Legend and chooses None. What do people no longer know?",
             "deck": deck(only("Morning or afternoon?", chart("column", GLASSES, title="Glasses of juice on Monday", lab="value"))),
             "options": ["Which colour is the morning", "How many glasses of apple juice there were", "Which juices there are", "What the chart is about"],
             "answer": 0, "explain": "The numbers are above the columns, the names are under them, and the title is on top. Only the legend says which colour is the morning."},
            {"type": "quiz", "ask": "The task says: do not display a legend. Your chart has two series. What do you do?",
             "options": ["Leave the legend out", "Show the legend, because it helps", "Make the legend very small", "Delete one series"],
             "answer": 0, "explain": "In the exam, you do what the task says. A legend would lose the mark."},
            {"type": "fill", "ask": "Complete the sentences about labels.",
             "code": ["Numbers above a column:", "Outside [[End]].", "Two series need a [[legend]].", "It says which [[colour]]", "is which series."],
             "extra": ["title", "Center"], "explain": "Read the task again: it can also say that there is no legend."},
            {"type": "code", "title": "Find the mistakes: a legend too many",
             "html": "<p>The task was: display the data values <strong>above the columns</strong>. <strong>Do not</strong> display a legend.</p><p>The numbers are inside the columns, and there is a legend. Put both right.</p>",
             "deck": deck(JUICE, only("What people drink", chart("column", ONEDAY, title="Glasses of juice on Monday", lab="value", lp="in")), tools=LEG, at=2), "powerpoint": TIP_LEGEND,
             "hint": "Click the chart. Then click Data Labels and choose Outside End. Click Legend and choose None.",
             "checks": [plot("The values are above the columns", 2, labels="v", place="out"), plot("There is no legend", 2, legend=False), plot("The chart, its numbers and its title are the same", 2, kind="column", cells=ONEDAY, title="Glasses of juice on Monday")],
             "solution": lines([JUICE, only("What people drink")], "[Change Chart 1, slide 2: Labels Outside End, Legend off]")},
            {"type": "code", "title": "Your turn: two series",
             "html": "<p>Work on the chart on slide 2.</p><ol><li>Show the <strong>values above the columns</strong>.</li><li>Show a <strong>legend</strong> at the <strong>bottom</strong>.</li><li>Value axis title: <strong>Glasses</strong></li><li>Save the file as <strong>juice</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(JUICE, only("Morning or afternoon?", chart("column", GLASSES, title="Glasses of juice on Monday", leg=False)), tools=LEG, save=SAVE_IN, at=2),
             "hint": "Click the chart. Use Data Labels, then Legend, then Axis Titles. The numbers are beside the chart, so Glasses goes in the second box.",
             "checks": [plot("The values are above the columns", 2, labels="v", place="out"), plot("There is a legend at the bottom", 2, legend="b"), plot("The title of the value axis is exact", 2, val="Glasses"), plot("The numbers are the same", 2, kind="column", cells=GLASSES), saved("juice")],
             "solution": lines([JUICE, only("Morning or afternoon?")], "[Change Chart 1, slide 2: Data Labels Value, Labels Outside End, Legend Bottom, Value axis title Glasses]", "[Save as juice in Paper 2]")},
        ]})

    # ---------- Lesson 6 ----------
    PIE = [*TOOLS, "clabels", "clegend", "cpull"]
    NAME, SOLD = "What people buy", "Snacks sold on Saturday"
    out.append({
        "id": "pie-charts-for-the-exam", "title": "Pie Charts for the Exam",
        "summary": "Show names and percentages outside the pie, take the legend away, and pull out one sector.",
        "steps": [
            {"type": "learn", "title": "Labels in place of a legend",
             "html": "<p>In the exam, a slice has another name.</p><!--term--><!--term--><p>When each sector has its name beside it, you do not need a legend. That is why many tasks say: show the names and percentages, and no legend.</p>",
             "terms": [term("Sector"), term("Sector labels")], "image": img("pie-in-three-steps"), "powerpoint": SECTORS,
             "after": "<p>Will the slide be printed in black and white? Then two sectors can look the same. In PowerPoint, right-click a sector and choose <strong>Format Data Point</strong> &gt; <strong>Fill</strong> &gt; <strong>Pattern fill</strong>.</p>",
             "cheat": [{"code": "Format Data Labels > Label Contains", "say": "Tick Category Name and Percentage"}, {"code": "Label Position > Outside End", "say": "Put the labels outside the sectors"}]},
            {"type": "quiz", "ask": "A task says: display only the category name and the percentage as sector labels. What do you tick?",
             "options": ["Category Name and Percentage", "Category Name and Value", "Only Percentage", "Category Name, Value and Percentage"],
             "answer": 0, "explain": "The word only is important. A tick at Value adds the number of snacks, and the task does not want it."},
            {"type": "learn", "title": "Pull out one sector",
             "html": "<p>To show people the most important part, you can move one sector.</p><!--term--><!--term-->"
                     "<p>Try it:</p><ol><li>Click the pie. Then click <strong>Data Labels</strong>: tick <strong>Category Name</strong> and <strong>Percentage</strong>, and choose <strong>Outside End</strong>. Click <strong>OK</strong>.</li><li>Click <strong>Legend</strong>, then <strong>None</strong>.</li>"
                     "<li>Click the sector <strong>Popcorn</strong>. It gets a dark edge. Drag it a little to the right.</li><li>Click <strong>Point Explosion</strong>. How many percent is it? Type <strong>15</strong> and click <strong>OK</strong>.</li></ol>",
             "terms": [term("Extract a sector"), term("Point Explosion")], "deck": deck(only(NAME, chart("pie", SNACKS, title=SOLD)), tools=PIE, at=1), "powerpoint": PULL,
             "after": "<p>Is the sector too small for your finger? Choose its name in the <strong>Point Explosion</strong> box.</p>",
             "cheat": [{"code": "Click the pie, click the sector, drag", "say": "Pull out one sector"}, {"code": "Format Data Point > Point Explosion", "say": "Type how far it is pulled out"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "The task says: extract only the largest sector. Which sector must move?",
             "deck": deck(only("What people drink", chart("pie", DRINKS, title="Drinks sold on Sunday", leg=False, **NP))),
             "options": ["Water", "Lemonade", "Cocoa", "Tea"],
             "answer": 0, "explain": "Water has the highest percentage: 40%. The others stay together."},
            {"type": "fill", "ask": "Complete the sentences about pie charts.",
             "code": ["A slice is a [[sector]].", "Names and percentages go", "[[outside]] the pie.", "Then you need no [[legend]]."],
             "extra": ["axis", "inside"], "explain": "The names beside the sectors do the job of the legend."},
            {"type": "code", "title": "Find the mistake: a pie in pieces",
             "html": "<p>The task was: extract <strong>only the largest sector</strong>.</p><p>Somebody dragged the whole pie, so all the sectors are pulled apart. Put it right.</p>",
             "deck": deck(CINEMA, only(NAME, chart("pie", SNACKS, title=SOLD, leg=False, ex=[20, 20, 20, 20], **NP)), tools=PIE, at=2), "powerpoint": TIP_ONE,
             "hint": "Click the pie, then Point Explosion, then All to 0%. Now find the largest sector: Popcorn. Open Point Explosion again, choose Popcorn and type 15.",
             "checks": [plot("Only the largest sector is pulled out", 2, pull="Popcorn"), plot("The labels, the numbers and the title are the same", 2, kind="pie", cells=SNACKS, title=SOLD, labels="np", place="out")],
             "solution": lines([CINEMA, only(NAME)], "[Change Chart 1, slide 2: Pull out all sectors by 0%, Pull out Popcorn by 15%]")},
            {"type": "code", "title": "Your turn: a pie for the exam",
             "html": "<p>Work on the chart on slide 2.</p><ol><li>Show only the <strong>name</strong> of each drink and the <strong>percentage</strong> as sector labels.</li><li>Put the labels <strong>outside</strong> the sectors.</li><li>Do <strong>not</strong> display a legend.</li><li>Extract only the sector <strong>Cocoa</strong>.</li>"
                     "<li>Save the file as <strong>cinema</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(CINEMA, only("What people drink", chart("pie", DRINKS, title="Drinks sold on Sunday", lab="value")), tools=PIE, save=SAVE_IN, at=2),
             "hint": "Click the pie. In Data Labels, take the tick away from Value, tick Category Name and Percentage, and choose Outside End. Then use Legend and Point Explosion. Any number from 5% to 30% is fine.",
             "checks": [plot("The labels show only the name and the percentage", 2, labels="np"), plot("The labels are outside the sectors", 2, labels="np", place="out"), plot("There is no legend", 2, legend=False), plot("Only Cocoa is pulled out", 2, pull="Cocoa"), plot("The numbers are the same", 2, kind="pie", cells=DRINKS), saved("cinema")],
             "solution": lines([CINEMA, only("What people drink")], "[Change Chart 1, slide 2: Data Labels Category Name + Percentage, Labels Outside End, Legend off, Pull out Cocoa by 15%]", "[Save as cinema in Paper 2]")},
        ]})

    # ---------- Lesson 7 ----------
    HALF = [*TOOLS, "ctitles", "clabels", "clegend", "cpull", "exact"]
    WEEK = ("We open at five", "Shoes are free", "Bring your friends")
    onfri = lambda x, y, **kw: chart("column", GAMES, x=x, y=y, w=14.39, title="Games in one weekend", lab="value", leg=False, **kw)   # noqa: E731
    pages = chk("layout", "Slide 2 has the layout Two Content", "Slide 2 should have the layout Two Content. It has {got}.", slide=2, is_="two")
    tidy = lambda n: chk("tidy", f"Slide {n}: the chart covers no words", "{got}.", slide=n)   # noqa: E731
    out.append({
        "id": "place-the-chart-beside-the-bullets", "title": "Place the Chart Beside the Bullets",
        "summary": "Put a chart to the left or right of the bullets, and check that everything can be seen.",
        "steps": [
            {"type": "learn", "title": "Two boxes, one chart",
             "html": "<p>Most exam charts share a slide with bullets. The layout <strong>Two Content</strong> has a box for each of them.</p><p>Before you go on, look at the slide as the examiner does.</p><!--term--><!--term-->",
             "terms": [term("Fully visible"), term("Split word")], "image": img("chart-mark-check"), "powerpoint": BESIDE,
             "after": "<p>PowerPoint does not cut a word in two when there is enough room. If a word is split, make the box wider or the text a little smaller.</p>",
             "cheat": [{"code": "Home > Layout > Two Content", "say": "Bullets on one side, a chart on the other"}]},
            {"type": "quiz", "ask": "The task says: place the chart to the left of the bullets. Where do the bullets go?",
             "options": ["In the right box", "In the left box", "Under the chart", "On the next slide"],
             "answer": 0, "explain": "The chart is on the left, so the bullets are on the right."},
            {"type": "learn", "title": "Make room, then add the chart",
             "html": "<p>The bullets on this slide use the whole width. Give the chart a box of its own.</p><p>Try it:</p><ol><li>Click <strong>Layout</strong> and choose <strong>Two Content</strong>. The bullets go to the left box.</li><li>Click <strong>Chart</strong>, then <strong>Clustered Column</strong>. The chart goes into the empty box.</li>"
                     "<li>Click the chart and drag it over the bullets. This is what you do not want.</li><li>Click <strong>Undo</strong>. The chart is back in its place.</li></ol>",
             "deck": deck(slide("Friday is bowling night", *WEEK), tools=[*HALF, "layout"], at=1),
             "after": "<p>A chart in half a slide is smaller, so its words have less room. If a label is cut off, make the chart a little wider or move the legend.</p>",
             "cheat": [{"code": "Size & Position", "say": "Type the exact place, if the task gives it"}], "remember": REM[7]},
            {"type": "quiz", "title": "Which mark is lost?", "ask": "The task said: a vertical bar chart to the left of the bullets, with values above the columns and no legend. Which mark is lost?",
             "deck": deck(beside("Friday is bowling night", *WEEK, side="left", pics=[onfri(17.14, 5.07)])),
             "options": ["The chart is to the left of the bullets", "The values are above the columns", "There is no legend", "The chart covers no words"],
             "answer": 0, "explain": "The chart is on the right of the bullets. The rest is as in the task."},
            {"type": "fill", "ask": "Complete the four checks.",
             "code": ["The correct [[side]].", "It covers no [[words]].", "No word is [[split]].", "All labels are fully", "[[visible]]."],
             "extra": ["theme", "bold"], "explain": "Do these checks for every slide with a chart."},
            {"type": "code", "title": "Find the mistake: the wrong side",
             "html": "<p>The task was: place the chart <strong>to the left of the bullets</strong>. It must not cover any words.</p><p>Now the chart is on the wrong side and covers the bullets. Move it. Do not change its size.</p>",
             "deck": deck(BOWL, beside("Friday is bowling night", *WEEK, pics=[onfri(18.5, 6.6, box="body")]), tools=HALF, at=2), "powerpoint": TIP_SEE,
             "hint": "Drag the chart to the empty space on the left. Or click Size & Position and type 2.33 for the horizontal position and 5.07 for the vertical position.",
             "checks": [plot("The chart is on the left", 2, side="left"), tidy(2), chk("exact", "The chart still has its size", "The chart {got}.", slide=2, of={"kind": "chart"}, w=14.39, h=12.09), same(BOWL, beside("Friday is bowling night", *WEEK))],
             "solution": lines([BOWL, beside("Friday is bowling night", *WEEK)], "[Change Chart 1, slide 2: 2.33 cm from the left, 5.07 cm from the top]")},
            {"type": "code", "title": "Your turn: a pie on the right",
             "html": "<p>Use the data in <strong>members.csv</strong>.</p><ol><li>Slide 2: choose the layout <strong>Two Content</strong>.</li><li>Create a <strong>pie chart</strong> of the members in each age group. Place it <strong>to the right of the bullets</strong>.</li><li>Chart title: <strong>Our members</strong></li>"
                     "<li>Sector labels: only the <strong>age group</strong> and the <strong>percentage</strong>, <strong>outside</strong> the sectors. No legend.</li><li>Save the file as <strong>bowling</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(BOWL, slide("Who plays here?", "Young and old", "New players every week"), tools=[*HALF, "layout"], sheets=[{"name": "members.csv", "rows": AGES}], save=SAVE_IN, at=2),
             "hint": "Do the steps in this order: Layout, Chart, Open data file, Copy, Paste in A1. Delete the row that is left from the sample. Then use Chart Title, Data Labels and Legend.",
             "checks": [pages, plot("It is a pie chart of the three age groups", 2, kind="pie", cells=AGES), plot("The chart title is exact", 2, title="Our members"), plot("The labels show the name and the percentage, outside", 2, labels="np", place="out"), plot("There is no legend", 2, legend=False),
                        plot("The chart is on the right, and all its labels are fully visible", 2, side="right", full=True), tidy(2), saved("bowling")],
             "solution": lines([BOWL, two("Who plays here?", ["Young and old", "New players every week"], [])], "[Insert Pie Chart on slide 2]", "[Data file members.csv: copy columns A and B]", f"[Fill in Chart 1, slide 2: {rows(AGES)}]",
                               "[Change Chart 1, slide 2: Title Our members, Data Labels Category Name + Percentage, Labels Outside End, Legend off]", "[Save as bowling in Paper 2]")},
        ]})

    # ---------- Lesson 8 ----------
    out.append({
        "id": "section-4-quiz-and-exam-task", "title": "Section 4 Quiz and Exam Task",
        "summary": "Check what you know, then do an exam-style task: two charts for a balloon festival.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first seven lessons of this section. Now you can:</p><ul><li>choose the right kind of chart for the words of the exam</li><li>take only the data that the task asks for</li><li>type a chart title and both axis titles</li><li>set the minimum, the maximum and the increments of an axis</li>"
                     "<li>show the right labels in the right place, with or without a legend</li><li>pull out one sector of a pie</li><li>place a chart beside the bullets</li></ul><p>This lesson has a short quiz and an exam-style task. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "The exam asks for a vertical bar chart that compares two series. Which chart is it in PowerPoint?",
             "options": ["Clustered Column", "Clustered Bar", "Stacked Column", "Pie"],
             "answer": 0, "explain": "Vertical bars are columns, and clustered puts the two series side by side."},
            {"type": "quiz", "ask": "Which chart shows two series and also the total of each category?",
             "options": ["Stacked Column", "Clustered Column", "Pie", "Clustered Bar"],
             "answer": 0, "explain": "The parts are on top of each other, so the full column is the total."},
            {"type": "quiz", "ask": "You need columns A and D of a .csv file. What do you do in Excel?",
             "options": ["Select A, hold Ctrl and select D", "Select A, hold Shift and select D", "Select the whole file", "Type the numbers of D again"],
             "answer": 0, "explain": "Shift would also select B and C. Ctrl selects separate blocks."},
            {"type": "quiz", "ask": "An axis goes from 0 to 48 in increments of 8. Which number do you type for the Major unit?",
             "options": ["8", "48", "6", "0"],
             "answer": 0, "explain": "The Major unit is the gap between two numbers on the axis: the increment."},
            {"type": "quiz", "ask": "The biggest number in your data is 65. A maximum of 60 is fine.", "options": ["True", "False"], "answer": 1,
             "explain": "False. The column of 65 would be cut off at the top."},
            {"type": "quiz", "ask": "A pie chart can have a chart title, but no axis titles.", "options": ["True", "False"], "answer": 0,
             "explain": "True. A pie chart has no axes, so there is nothing to give an axis title to."},
            {"type": "quiz", "ask": "You click a pie once and drag. In PowerPoint, all the sectors move apart. What did you forget?",
             "options": ["To click the one sector again first", "To take the legend away", "To add data labels", "To choose Outside End"],
             "answer": 0, "explain": "The first click selects the whole pie. The second click selects one sector."},
            {"type": "quiz", "title": "Which mark is lost?", "ask": "The task said: the value axis from 0 to 80 in increments of 20, the axis titles Day and Games, values above the columns and no legend. Look at the finished slide. Which mark is lost?",
             "deck": deck(only("Friday is bowling night", chart("column", GAMES, title="Games in one weekend", lab="value", leg=False, ct="Day", vt="Games", mn=0, mx=80, mu=10))),
             "options": ["The increments of the axis", "The axis titles", "The place of the values", "The legend"],
             "answer": 0, "explain": "The axis goes from 0 to 80, but in steps of 10. The Major unit should be 20."},
            {"type": "fill", "ask": "Complete the list to tick off in the exam.",
             "code": ["The type and the [[data]],", "all the [[titles]],", "labels and legend,", "the [[scale]] of the axis,", "and the place."],
             "extra": ["theme", "pictures"], "explain": "Each part of the question can be a mark."},
            {"type": "code", "project": True, "title": "Exam task: Cloud Nine Balloon Festival",
             "html": "<p>You are helping a balloon festival to finish its slides. The five slides are already imported. The numbers are in <strong>balloon-flights.csv</strong> and <strong>visitors-travel.csv</strong>. You will find both under the grid of a chart.</p>"
                     "<ol><li>Slide 2: use <strong>balloon-flights.csv</strong> to create a vertical bar chart. It compares the <strong>morning flights</strong> and the <strong>evening flights</strong> on each day. Use no other data.</li><li>Chart title: <strong>Balloon flights each day</strong></li><li>Value axis title: <strong>Number of Flights</strong>. Category axis title: <strong>Day</strong>.</li>"
                     "<li>Show the values above the columns, and show a legend.</li><li>Value axis: minimum <strong>0</strong>, maximum <strong>48</strong>, increments of <strong>8</strong>.</li><li>Put the chart to the <strong>left</strong> of the bullets. It must not cover any words.</li>"
                     "<li>Slide 3: use <strong>visitors-travel.csv</strong> to create a pie chart of the visitors on <strong>Saturday</strong> only.</li><li>Chart title: <strong>How visitors came on Saturday</strong></li><li>Show only the kind of travel and the percentage as sector labels. Put them outside the sectors. Do not display a legend.</li><li>Extract only the largest sector.</li>"
                     "<li>Put the chart to the <strong>right</strong> of the bullets. It must not cover any words.</li><li>Save as <strong>balloon-festival</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "powerpoint": TIP_TICK,
             "deck": deck(*CLOUD, tools=[*TOOLS, "ctitles", "cscale", "clabels", "clegend", "cpull", "exact"], sheets=FILES, save=SAVE_IN, at=2),
             "hint": "Start with Chart > Clustered Column on slide 2. In balloon-flights.csv, click A, C and D. After Paste, delete the column that is left from the sample. For slide 3, click A and B in visitors-travel.csv. Save at the end: if you change something after saving, save it again.",
             "checks": [plot("Slide 2: a vertical bar chart with the right data", 2, kind="column", cells=FLY), plot("Slide 2: the chart title is exact", 2, title="Balloon flights each day"), plot("Slide 2: both axis titles are exact, and on the right axes", 2, cat="Day", val="Number of Flights"),
                        plot("Slide 2: the values are above the columns, with a legend", 2, labels="v", place="out", legend=True), plot("Slide 2: the value axis goes from 0 to 48", 2, min=0, max=48), plot("Slide 2: the increments are 8", 2, unit=8), plot("Slide 2: the chart is on the left, and every day shows in full", 2, side="left", full=True), tidy(2),
                        plot("Slide 3: a pie chart of the visitors on Saturday", 3, kind="pie", cells=WAY), plot("Slide 3: the chart title is exact", 3, title="How visitors came on Saturday"), plot("Slide 3: the labels show only the kind of travel and the percentage", 3, labels="np"), plot("Slide 3: the labels are outside, and there is no legend", 3, place="out", legend=False),
                        plot("Slide 3: only the largest sector is pulled out", 3, pull="Car"), plot("Slide 3: the chart is on the right, and all its labels are fully visible", 3, side="right", full=True), tidy(3), same(*CLOUD), saved("balloon-festival")],
             "solution": lines(CLOUD, "[Insert Clustered Column Chart on slide 2]", "[Data file balloon-flights.csv: copy columns A, C and D]", f"[Fill in Chart 1, slide 2: {rows(FLY)}]",
                               "[Change Chart 1, slide 2: Title Balloon flights each day, Category axis title Day, Value axis title Number of Flights, Data Labels Value, Labels Outside End, Legend Bottom, Scale 0 to 48 in steps of 8]",
                               "[Insert Pie Chart on slide 3]", "[Data file visitors-travel.csv: copy columns A and B]", f"[Fill in Chart 1, slide 3: {rows(WAY)}]",
                               "[Change Chart 1, slide 3: Title How visitors came on Saturday, Data Labels Category Name + Percentage, Labels Outside End, Legend off, Pull out Car by 15%]", "[Save as balloon-festival in Paper 2]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same task in the real program.</p>"
                     "<ol><li>Download the practice file and both .csv files. Open the practice file in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Open <strong>balloon-flights.csv</strong> in Excel. Select column A, hold <kbd>Ctrl</kbd> and select columns C and D. Copy them.</li>"
                     "<li>On slide 2, click the chart picture in the empty box, choose <strong>Clustered Column</strong>, click the first cell of the grid and paste. Delete the sample data that is left.</li><li>Use <strong>Add Chart Element</strong> for the titles, labels and legend, and <strong>Format Axis</strong> for the scale.</li>"
                     "<li>Do the same for the pie on slide 3. Click the pie, then the sector <strong>Car</strong>, and drag it out.</li><li>Run the slide show and look at both charts. Then save the file as <strong>balloon-festival-finished</strong>.</li></ol>",
             "after": "<p>Compare your slides with the model answer. You can click its charts and open every box to see the settings.</p>"},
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
