"""Builds content/excel-expert/notes-8.json (Excel Expert, Section 8 notes). Run: python3 scripts/make_excel_expert_notes8.py  (after make_excel_expert_section8.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_expert_section8.py, and the lesson pictures. Its data (Hilltop Observatory, made-up star evenings) is
different from the lessons'. The page engine works out each practice solution (needs node) and must pass the checks written here, which use numbers worked out in Python."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_expert_section8 import (XC, T, REM, HIST_BOX, SERIES_BOX, TOTAL_BOX, FUNNEL_BOX, SUN_BOX, VERSION_BOX, chart, ec, plus, asks, right, one, bins, box, sums)  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-8.json").read_text(encoding="utf-8"))["lessons"]}
JS = """const R=process.argv[1]+'/';for(const [n,f] of [['ExcelExpertCharts','expert-charts'],['ExcelAdvanced','advanced']])globalThis[n]=require(R+'excel-'+f+'.js');const A=globalThis.ExcelAdvanced,E=globalThis.ExcelExpertCharts;require(R+'excel-course.js');
const i=JSON.parse(require('fs').readFileSync(0,'utf8')),d=A.solve(i.sheet,i.lines),s=d.sheets[0];console.log(JSON.stringify({cells:s.cells,lines:i.lines.filter(t=>E.parseLine(t)),bad:A.mark(i.checks,d).filter(m=>!m.ok)}))"""


def solve(sh, lines, checks):
    """The starter after its solution lines. Every check must pass."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js")], input=json.dumps({"sheet": sh, "lines": lines, "checks": checks}), capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr)
    got = json.loads(run.stdout)
    assert not got["bad"], got["bad"]
    first = sh.get("state", {}).get("expchart", [])
    now = [] if any(" of A" in t or " of B" in t for t in got["lines"]) else first   # a new chart takes the place of the old one
    out = {k: v for k, v in sh.items() if k not in ("open", "target", "state")} | {"cells": got["cells"]}
    return out | ({"state": {"expchart": now + got["lines"]}} if now + got["lines"] else {})


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} for w in words]


def task(level, title, text, starter, lines, explain, checks):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, checks), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    solve(example[2], [], example[4])   # the results that the text talks about
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


# ---------- Data: Hilltop Observatory ----------
AGES = [9, 14, 11, 35, 42, 8, 38, 27, 12, 51, 10, 33, 66, 13, 29, 40]
AB = bins(AGES, 15, 15, 60)
assert AB == [7, 2, 5, 1, 1] and sum(AB) == 16, AB
WAIT = [4, 7, 9, 12, 6, 15, 8, 11, 5, 18]
WB = bins(WAIT, 5, 5, 15)
assert WB == [2, 4, 3, 1], WB
CLEAR, CLOUD = [44, 52, 39, 60, 48, 57, 41], [12, 18, 9, 15, 21, 11, 14]
BC, BO = box(CLEAR), box(CLOUD)
assert (BC["q1"], BC["med"], BC["q3"]) == (41, 48, 57) and (BO["q1"], BO["med"], BO["q3"]) == (11, 14, 18) and not BC["out"] + BO["out"], (BC, BO)
NIGHTS = [["Clear", str(v)] for v in CLEAR] + [["Cloudy", str(v)] for v in CLOUD]
TALK = [30, 32, 29, 31, 33, 30, 95]
BT = box(TALK)
assert BT["out"] == [95] and BT["med"] == 31 and BT["mean"] == 40, BT
CASH = [["Start", "600"], ["Tickets", "900"], ["Shop", "250"], ["Repairs", "-700"], ["Power", "-150"], ["End", "900"]]
assert 600 + 900 + 250 - 700 - 150 == 900
MEMBERS = [["January", "120"], ["Joined", "45"], ["Left", "-25"], ["June", "140"], ["Joined later", "30"], ["Left later", "-10"], ["December", "160"]]
assert 120 + 45 - 25 == 140 and 140 + 30 - 10 == 160
SIGN = [["Saw the poster", "600"], ["Visited the page", "240"], ["Chose a night", "150"], ["Paid", "120"]]
assert [600 - 240, 240 - 150, 150 - 120] == [360, 90, 30] and 120 / 600 == 0.2
CLUB = [["Came to a talk", "80"], ["Joined the club", "20"], ["Asked for a form", "50"]]
SOLD = [["Tickets", "Evening", "Adult", "500"], ["", "", "Child", "300"], ["", "Day", "School", "200"], ["Shop", "Books", "Star maps", "150"], ["", "", "Guides", "100"], ["", "Gifts", "Posters", "50"]]
SH = ["Area", "Type", "Item", "Sales"]
assert (sums(SOLD, "Tickets"), sums(SOLD, "Shop"), sums(SOLD, "Tickets", "Evening"), sums(SOLD)) == (1000, 300, 800, 1300)
SKY = [["Planets", "Mars", "40"], ["", "Venus", "30"], ["", "Orion", "60"], ["", "The Plough", "20"]]
SW, NW, CW, FW = {"A": 62, "B": 72, "C": 84, "D": 56}, {"A": 70, "B": 74}, {"A": 104, "B": 84}, {"A": 132, "B": 62}
NEW = [("How old are the visitors?", "Histogram"), ("Which guide's talks vary more?", "Box and Whisker"), ("How did the cash change?", "Waterfall"), ("Where do sign-ups stop?", "Funnel")]
PICK = [("What is in each area and type?", "Sunburst"), ("Which month had most visitors?", "Column"), ("How long do people queue?", "Histogram")]

CONCEPTS = [
    concept("histogram", "Histogram", "<p>A long list of numbers is hard to read. A histogram counts them in ranges, so you see the shape at once.</p>",
            ["Histogram", "Bin", "Bin width", "Number of bins", "Overflow bin", "Underflow bin"],
            ["Select one column of numbers, with its heading.", "Choose Insert > Insert Statistic Chart > Histogram.", "Double-click the horizontal axis to open Format Axis.", "Type a bin width, or choose the number of bins.", "Add an overflow bin and an underflow bin for tidy edges."], HIST_BOX,
            ("Hilltop Observatory", "<p>Hilltop Observatory has star evenings. The list shows the ages of 16 visitors. The bins are <strong>15</strong> wide.</p>", chart(["Age"], one(AGES), ["Histogram of A1:A17", "Bins: width 15, underflow 15, overflow 60", "The chart title is Many visitors are 15 or younger", "The data labels are on"], widths={"A": 60}),
             [f"{AB[0]} visitors are 15 or younger.", f"{AB[2]} visitors are older than 30 and up to 45.", "Only one visitor is older than 60."], [ec("", kind="hist", counts=AB)]),
            [("A histogram of the column with order numbers", "It counts the numbers of the orders, not the ages.", "Select the column that answers the question"), ("A bin width of 100 for ages", "Everybody is in one column.", "A smaller width, such as 10 or 15")],
            [task("Easy", "Waiting for the telescope", "<p>Make a histogram of the waiting times. Use a bin width of <strong>5</strong>, an underflow bin of <strong>5</strong> and an overflow bin of <strong>15</strong>.</p>", chart(["Minutes"], one(WAIT), widths={"A": 72}), ["Histogram of A1:A11", "Bins: width 5, underflow 5, overflow 15"],
                  f"<p>The columns show {', '.join(map(str, WB))}. Most people wait 5 to 10 minutes. The time of 15 minutes is in the bin 10 to 15.</p>", [ec("", kind="hist", counts=WB)]),
             task("Medium", "Four columns", "<p>Change the histogram of the ages: use <strong>4</strong> bins and no overflow or underflow bin. Add the horizontal axis title <strong>Age</strong>.</p>", chart(["Age"], one(AGES), ["Histogram of A1:A17", "Bins: width 2"], widths={"A": 60}), ["Bins: count 4", "The horizontal axis title is Age"],
                  "<p>In Format Axis, choose Number of bins and type 4. The first bin starts at 8, the smallest age.</p>", [ec("", kind="hist", bins={"count": 4, "under": None, "over": None}, x="Age")])], (1, 2, 3, 4)),
    concept("box-and-whisker", "Box and Whisker", "<p>This chart shows the middle, the spread and the unusual numbers of a list. It is best for comparing groups.</p>",
            ["Box and whisker chart", "Median", "Quartiles", "Box", "Whiskers", "Outlier", "Mean marker"],
            ["Put the group names in one column and the numbers in the next one.", "Select both columns and choose Insert > Insert Statistic Chart > Box and Whisker.", "Compare the lines in the boxes: they are the medians.", "Compare the length of the boxes: a long box means more spread.", "Look for dots, and check those numbers."], SERIES_BOX,
            ("Clear and cloudy nights", "<p>How many people come on clear nights and on cloudy nights? Click each box.</p>", chart(["Sky", "Visitors"], NIGHTS, ["Box and Whisker chart of A1:B15", "The chart title is Clear nights bring more people"], widths=NW),
             [f"The median is {BC['med']:.0f} on clear nights and {BO['med']:.0f} on cloudy nights.", f"The box for clear nights goes from {BC['q1']:.0f} to {BC['q3']:.0f}, so it is longer."], [ec("", kind="box", groups=["Clear", "Cloudy"], outliers=[])]),
            [("You delete every outlier.", "It can be a real number.", "Check it first, and keep it if it is right"), ("\"The line in the box is the average.\"", "The line is the median. The x is the average.", "Read the line and the x separately")],
            [task("Easy", "How long are the talks?", "<p>Make a box and whisker chart of the times. Give it the title <strong>Length of the talks</strong>.</p>", chart(["Minutes"], one(TALK), widths={"A": 72}), ["Box and Whisker chart of A1:A8", "The chart title is Length of the talks"],
                  f"<p>One talk took 95 minutes, so there is a dot. The mean is {BT['mean']:.0f}, but the median is only {BT['med']:.0f}.</p>", [ec("", kind="box", outliers=[95], title="Length of the talks")]),
             task("Medium", "Every night in the chart", "<p>Show the <strong>inner points</strong> and the <strong>mean line</strong>.</p>", chart(["Sky", "Visitors"], NIGHTS, ["Box and Whisker chart of A1:B15"], widths=NW), ["Inner points: on", "Mean line: on"], "<p>Both choices are in Format Data Series. The line joins the two x marks.</p>", [ec("", kind="box", show={"inner": True, "line": True})])], (5, 6, 7, 8)),
    concept("waterfall-chart", "Waterfall", "<p>A waterfall chart answers the question: \"How did we get from this total to that total?\"</p>",
            ["Waterfall chart", "Increase and Decrease", "Set as total", "Connector lines"],
            ["Type the start, every step and the end in one column.", "Use a minus sign for the amounts that go down.", "Select the names and the numbers and insert the chart.", "Set the first and the last column as totals.", "Set each subtotal in the middle as a total too."], TOTAL_BOX,
            ("A month of money", "<p>The observatory started with 600 and ended with 900. Start and End are totals.</p>", chart(["Item", "Amount"], CASH, ["Waterfall chart of A1:B7", "Set as total: Start, End", "The chart title is From 600 to 900 in one month"], widths=CW),
             ["Tickets and Shop go up: 600 + 900 + 250 = 1,750.", "Repairs and Power go down: 1,750 - 700 - 150 = 900."], [ec("", kind="fall", totals=["Start", "End"])]),
            [("The last column goes up to 1,800.", "End is not set as a total, so Excel adds it on top.", "Set End as a total"), ("Repairs is typed as 700.", "The chart goes up, but the money went out.", "Type -700")],
            [task("Easy", "Fix the end", "<p>The last column is wrong. Set <strong>Start</strong> and <strong>End</strong> as totals.</p>", chart(["Item", "Amount"], CASH, ["Waterfall chart of A1:B7"], widths=CW), ["Set as total: Start, End"], "<p>Now both columns start at 0, and End stops at 900.</p>", [ec("", kind="fall", totals=["Start", "End"])]),
             task("Medium", "A year of members", "<p>Make a waterfall chart of the members. <strong>January</strong>, <strong>June</strong> and <strong>December</strong> are totals.</p>", chart(["Month", "Members"], MEMBERS, widths=CW), ["Waterfall chart of A1:B8", "Set as total: January, June, December"], "<p>June is a subtotal in the middle: 120 + 45 - 25 = 140. The year ends with 160 members.</p>",
                  [ec("", kind="fall", n=7, totals=["January", "June", "December"])])], (9, 10, 11, 12)),
    concept("funnel-chart", "Funnel", "<p>In many processes, some people stop at each stage. A funnel chart shows where.</p>", ["Funnel chart", "Stage"],
            ["Type the stages in one column, from the first to the last.", "Type how many are left at each stage in the next column.", "Select both columns and insert the chart.", "Look for the biggest drop between two bars."], FUNNEL_BOX,
            ("From the poster to a ticket", "<p>How many people who saw the poster bought a ticket?</p>", chart(["Stage", "People"], SIGN, ["Funnel chart of A1:B5", "The chart title is 20% of the readers buy a ticket"], widths=FW),
             ["The biggest drop is after the poster: 600 - 240 = 360 people.", "120 of 600 people paid. That is 20%."], [ec("", kind="funnel", vals=[600, 240, 150, 120])]),
            [("A funnel of the sales of four shops", "The shops are not stages.", "A column chart or a bar chart"), ("The stages in A to Z order", "The bars follow the rows, so they jump in and out.", "The order in which things happen")],
            [task("Easy", "Your first funnel", "<p>Make a funnel chart of the four stages. Give it the title <strong>Star evening sign-ups</strong>.</p>", chart(["Stage", "People"], SIGN, widths=FW), ["Funnel chart of A1:B5", "The chart title is Star evening sign-ups"], "<p>Select A1:B5 and click Funnel. The title is in + Elements.</p>", [ec("", kind="funnel", n=4, title="Star evening sign-ups")]),
             task("Medium", "The right order", "<p>The rows are in the wrong order. Put them right, and make a funnel chart.</p>", chart(["Stage", "People"], CLUB, widths=FW, sort=True), ["Sort A2:B4 by B: Largest to Smallest", "Funnel chart of A1:B4"], "<p>People come to a talk (80), ask for a form (50) and join the club (20).</p>",
                  [ec("", kind="funnel", vals=[80, 50, 20], groups=["Came to a talk", "Asked for a form", "Joined the club"])])], (13, 14, 15)),
    concept("sunburst-chart", "Sunburst", "<p>A sunburst chart shows groups inside groups. Read it from the middle to the outside.</p>", ["Sunburst chart", "Hierarchy", "Ring"],
            ["Put the biggest groups in the first column.", "Put the smaller groups in the next columns, and the numbers on the right.", "Leave a cell empty if the group is the same as in the row above.", "Select all the columns and choose Insert > Insert Hierarchy Chart > Sunburst.", "Check that the inside ring has the right groups."], SUN_BOX,
            ("What the observatory sells", "<p>Click a part of the inside ring, and then a part of the middle ring.</p>", chart(SH, SOLD, ["Sunburst chart of A1:D7", "The chart title is Tickets bring in the most"], widths=SW),
             ["Tickets is 1,000 and Shop is 300.", "Evening is 800 of the 1,000 for Tickets."], [ec("", kind="sun", levels=3, sizes={"Tickets": 1000, "Shop": 300, "Tickets > Evening": 800})]),
            [("The items are in the first column.", "The items make the inside ring, and the groups are lost.", "Area first, item last"), ("Shop, shop and Shops in column A", "Two spellings make two groups.", "The same name every time, or empty cells")],
            [task("Easy", "Three rings", "<p>Make a sunburst chart of the list. Give it the title <strong>Our sales</strong>.</p>", chart(SH, SOLD, widths=SW), ["Sunburst chart of A1:D7", "The chart title is Our sales"], "<p>Select A1:D7. The chart has three rings and six items.</p>", [ec("", kind="sun", n=6, levels=3, title="Our sales")]),
             task("Medium", "Stars are not planets", "<p>The list shows what visitors want to see. Orion and The Plough are not planets! Type <strong>Stars</strong> in the right cell.</p>", plus(chart(["Group", "Name", "Votes"], SKY, ["Sunburst chart of A1:C5"], widths={"A": 72, "B": 88, "C": 56}), {}, ["A3", "A4", "A5"]), ["A4: Stars"],
                  "<p>Type it in A4. The empty cell A5 now means Stars too. Stars has 80 votes and Planets has 70.</p>", [ec("", kind="sun", groups=["Stars", "Planets"], sizes={"Stars": 80, "Planets": 70})])], (16, 17, 18, 19)),
    concept("choosing-an-expert-chart", "Choosing an Expert Chart", "<p>The question decides the chart. Sometimes the best answer is a simple column chart.</p>", ["Distribution", "Part of a whole"],
            ["Write down the question that the reader has.", "Is it about spread, change, stages or groups?", "Choose the chart for that kind of question.", "Do the numbers come from a pivot table? Copy them and paste the values first.", "Ask yourself: is a simple chart enough?"], VERSION_BOX,
            ("Four questions, four charts", "<p>Read the important words in each question.</p>", asks(NEW) | {"cells": asks(NEW)["cells"] | {f"B{k}": a for k, (_, a) in enumerate(NEW, 2)}},
             ["\"How old\" needs ranges.", "\"Vary more\" is about spread.", "\"Change\" goes step by step.", "\"Stop\" is about stages."], [fix(chk("text", "B5", "", "", is_="Funnel"))]),
            [("You choose the chart that looks best.", "It may not answer the question.", "Start with the question"), ("A box and whisker chart for one total from each shop", "There is no spread to show.", "A column chart")],
            [task("Easy", "Choose three", "<p>Choose the best chart for each question from the list in column B.</p>", asks(PICK), [f"B{k}: {a}" for k, (_, a) in enumerate(PICK, 2)], "<p>Groups inside groups need a sunburst. Months are separate things, so a column chart is enough. Times go in ranges.</p>", right(PICK, ["", "", ""])),
             task("Medium", "Answer the question", "<p>The question is: \"How did we get from 600 to 900?\" Make the right chart, and set its totals.</p>", chart(["Item", "Amount"], CASH, widths=CW), ["Waterfall chart of A1:B7", "Set as total: Start, End"], "<p>The question is about a change from one total to another, so use a waterfall chart.</p>", [ec("", kind="fall", totals=["Start", "End"])])], (20, 21, 22)),
]


def main():
    used = [(t["term"], t["say"]) for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:23]), "every approved card and Remember sentence is used once (23 and 24 are in the project)"
    out = {"title": "Section 8 Notes: Expert Charts",
           "summary": "Notes for Excel Expert Section 8: histograms, box and whisker, waterfall, funnel and sunburst charts, and how to choose the right one.",
           "concepts": CONCEPTS}
    (XC / "notes-8.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-8.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
