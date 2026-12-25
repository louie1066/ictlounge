"""Builds content/excel-expert/section-10.json (Excel Expert, Section 10 Practice Exams and Certificate). Run: python3 scripts/make_excel_expert_section10.py
PR 10a: lesson 1 and Practice Exam A. PR 10b adds Practice Exam B, the final quiz and the certificate (cards and sentences are ready in T and REM; set LAST to 12).
Diagrams: section_10() in scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert, and the pages with
scripts/test_excel_expert_section10_browser.py. Engine: js/excel-exam.js (timer, task list, marks).

All data is original (Fern Hill Chess Club, Second Page Bookshop, both made up). The key word cards (T), Remember sentences (REM) and exam tasks are as Mark approved them on 25 Dec 2026
(claude/excel-expert-section10-proposal.md): do not reword them. A task never names the tool, because the real exam does not.
Checked on 25 Dec 2026: Certiport's tutorial for the Microsoft 365 Apps exams (5 to 8 projects with 1 to 7 tasks each, Mark for Review, Restart Project, Exam Summary, go back until you finish,
the final file is marked and not the method, enter text exactly as written, a timer that you can hide). Microsoft: the four areas and their weights, the scale of 1 to 1,000, 50 minutes for MO-210
and Excel Expert 2019. Syracuse University (a test centre): 50 minutes for Excel Expert (Microsoft 365 Apps). University of St Andrews (a test centre): 700 to pass."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import fix  # noqa: E402
from make_excel_advanced_section1 import balance  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"
LAST = 8   # the last Remember sentence used so far

T = {
    "Performance-based exam": ("You do real jobs in Excel. You do not only choose answers.", "Make a chart, fix a formula"),
    "Project": ("A small workbook with a short story and some tasks.", "Second Page Bookshop: the stock list"),
    "Task": ("One job inside a project.", "Show only the crime books"),
    "Exam area": ("A group of skills. Each area is a part of the whole exam.", "Manage and format data: 30-35%"),
    "Mark for review": ("A flag on a task that you want to look at again.", "Skip it now, come back later"),
    "Restart project": ("Puts the project back to the start. All your work in that project is lost.", "Use it only when you are stuck"),
    "Scaled score": ("A score from 1 to 1,000. It is not the same as a percentage.", "700 is not always 70%"),
    "Practice exam": ("A test for learning. It shows what to study next.", "14 of 20 here is a good sign"),
}
REM = [None,
       "Read the whole task first. Look for the cell, the name and the exact text.",
       "The task says what you need, not which tool to use. Choose the tool yourself.",
       "Type names and titles exactly as the task shows them.",
       "If a task takes more than two minutes, leave it and come back.",
       "Do only what the task asks. Extra changes can break another task.",
       "Check the exam provider's page before you book. Rules and prices can change.",
       "Use the first practice exam to find your weak areas, not to get a high mark.",
       "After the exam, do every wrong task again without looking at the answer.",
       "Do Exam B on another day, with the timer on.",
       "Finish the easy tasks first. Every task here gives the same mark.",
       "Our certificate shows that you finished this course. It is not a Microsoft certificate.",
       "Use a new tool in your own work this week, so that you do not forget it."]
AREAS = [{"id": "workbook", "name": "Workbook options and settings"}, {"id": "data", "name": "Manage and format data"},
         {"id": "formulas", "name": "Formulas and macros"}, {"id": "charts", "name": "Charts and tables"}]
STUDY = {les["id"]: les["title"] for n in range(1, 10) for les in json.loads((XC / f"section-{n}.json").read_text(encoding="utf-8"))["lessons"]}
STUDY |= {"../excel-advanced/remove-duplicates": "Remove Duplicates", "../excel-igcse/validation-rules-and-test-plans": "Validation Rules and Test Plans"}   # taught in the older courses


def term(word):
    say, eg = T[word]
    return {"word": word, "say": say, "eg": eg}


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": 640, "height": 480}


def q(ask, options, explain, **kw):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain} | kw


# ---------- Sheets and checks ----------
def grid(rows, first=1):
    return {f"{'ABCDEFGH'[k]}{r}": str(v) for r, row in enumerate(rows, first) for k, v in enumerate(row) if v not in (None, "")}


def S(rows, w, height=None, **kw):
    """A sheet: rows of values, the column widths, and options. Row 1 is bold, as headings are."""
    cells = grid(rows)
    return {"cells": cells, "cols": len(w), "rows": height or len(rows) + 2, "widths": dict(zip("ABCDEFGH", w)), "bold": [k for k in cells if k[1:] == "1"]} | kw


def rng(col, a, b):
    return [f"{col}{r}" for r in range(a, b + 1)]


def col(*v):
    return [[x] for x in v]


def c(what, cell, label, fail="{got}.", **kw):
    return fix({"type": what, "cell": cell, "label": label, "fail": fail} | kw)


def num(cell, n, label, fail=None, **kw):
    return c("value", cell, label, fail or f"{cell} should show {n}. It shows {{got}}.", is_=n, **kw)


# ---------- Lesson 1 ----------
def lesson1():
    names = [["Player", "Games", "Won"], ["Ada", 10, 7], ["Bo", 8, 2], ["Cy", 5, 4]]
    return {
        "id": "how-the-exam-works", "title": "How the Exam Works", "summary": "See what the MO-211 exam looks like, how the time and the score work, and how to read a task.",
        "steps": [
            {"type": "learn", "title": "An exam inside Excel", "html": "<p>MO-211 is Microsoft's Excel Expert exam. A company called <strong>Certiport</strong> runs it in test centres. You have 50 minutes.</p><!--term-->", "terms": [term("Performance-based exam")],
             "image": img("exam-screen", "The exam screen. At the top is a workbook. Under it is a panel with the time left, three task tabs and the text of the task"),
             "after": "<p>The exam looks at your file at the end. It does not matter which way you did the task: a button, a shortcut and a menu are all fine.</p><p>You do not need to take the exam. The practice exams are also a good test of this course.</p>"},
            {"type": "learn", "title": "Projects and tasks", "html": "<p>The exam is cut into small parts.</p><!--term--><!--term-->", "terms": [term("Project"), term("Task")],
             "after": "<p>The real exam has 5 to 8 projects. Each project has 1 to 7 tasks. Our practice exams have 5 projects with 4 tasks each.</p>"},
            q("How does the exam check a task?", ["It looks at the finished file", "It counts your clicks", "It watches which buttons you press", "It asks you to explain your answer"], "Only the result counts. You can use any way that works in Excel."),
            {"type": "learn", "title": "Four exam areas", "html": "<p>Microsoft tells you which skills are in the exam, and how much of the exam they are.</p><!--term-->", "terms": [term("Exam area")],
             "image": img("four-exam-areas", "Four bars. Workbook options 10 to 15 percent, data 30 to 35 percent, formulas and macros 25 to 30 percent, charts and tables 25 to 30 percent"),
             "after": "<p>Our practice exams use almost the same parts. The result page shows your marks for each area.</p>"},
            q("You have one evening left to study. Which area is the biggest part of the exam?", ["Manage and format data", "Workbook options and settings", "Formulas and macros", "Charts and tables"], "Data is 30-35% of the exam. Think of Flash Fill, number formats, subtotals and colour rules."),
            {"type": "learn", "title": "Read before you click", "html": "<p>A small mistake can cost a mark: the wrong cell, or one wrong letter in a title. The task tells you all you need.</p>",
             "image": img("read-the-task", "A task text with three marked parts: the cells D2 to D4, the title Games lost, and the word only"),
             "after": "<p>Text that you must type is in quotation marks in the real exam. Here it is in <strong>bold</strong>. Do not type the quotation marks.</p>", "remember": rem(1, 3)},
            {"type": "code", "title": "Your turn: read the task", "html": "<p>This is a sheet of Fern Hill Chess Club.</p><p>In <strong>D1</strong>, add the heading <strong>Games lost</strong>. In <strong>D2:D4</strong>, work out how many games each player lost. Use formulas.</p>",
             "sheet": S(names, [84, 74, 64, 108], target=["D1", "D2", "D3", "D4"], fill=True), "hint": "Games lost = games - games won. For Ada, that is B2-C2.",
             "checks": [c("text", "D1", "D1 has the right heading", "D1 should say Games lost. It has {got}. Copy the words exactly.", is_="Games lost"), num("D2", 3, "D2 works out the games that Ada lost", formula=True), num("D3", 6, "D3 works out the games that Bo lost", formula=True), num("D4", 1, "D4 works out the games that Cy lost", formula=True)],
             "solution": ["D1: Games lost", "D2: =B2-C2", "D3: =B3-C3", "D4: =B4-C4"]},
            {"type": "learn", "title": "Which tool do I need?", "html": "<p>A task in the exam usually does not name the tool. It does not say \"Use a slicer\". It says: \"Let people filter the pivot table with buttons\".</p><p>So ask yourself: <strong>What must the sheet look like at the end?</strong> Then choose the tool.</p>",
             "after": "<p>Do not make the sheet prettier than the task asks. If you sort a list or delete a row, a later task may not work.</p>", "remember": rem(2, 5)},
            {"type": "fill", "ask": "Choose the tool for each task.", "code": ["Let people filter with buttons:", "  [[Slicer]]", "Add the sheets of three shops:", "  [[Consolidate]]", "Copy a pattern from one example:", "  [[Flash Fill]]", "Compare two sets of inputs:", "  [[Scenario Manager]]"], "extra": ["Goal Seek", "Watch Window"],
             "explain": "Goal Seek finds one input for a result that you want. The Watch Window shows cells that are far away."},
            {"type": "learn", "title": "Skip, mark and come back", "html": "<p>50 minutes go fast. Do not lose ten of them on one hard task.</p><!--term--><!--term-->", "terms": [term("Mark for review"), term("Restart project")],
             "image": img("mark-and-come-back", "Four tasks in a row. Task 2 has a flag. An arrow goes on to tasks 3 and 4, and then back to task 2"),
             "after": "<p>After the last project you see a summary of all the tasks. You can open any task again until you press <strong>Finish Exam</strong>.</p>", "remember": rem(4)},
            q("You are at task 6, and you do not know what to do. 30 minutes are left. What is best?", ["Mark it for review and go to the next task", "Try different buttons until something works", "Restart the project", "Finish the exam"], "The other tasks may be easy. Restart project would also delete your good answers in this project."),
            {"type": "learn", "title": "Your score", "html": "<p>You see your score at the end of the exam.</p><!--term-->", "terms": [term("Scaled score")],
             "after": "<p>Test centres say that you need 700 to pass. Microsoft says that the pass score depends on the exam, so read the newest rules.</p>", "remember": rem(6)},
            q("A friend got a score of 700. What do you know?", ["The score is 700 on a scale of 1 to 1,000", "Exactly 70% of the answers were right", "700 tasks were right", "30 tasks were wrong"], "A scaled score is not a percentage. The exam does not tell you how many tasks were right."),
            {"type": "learn", "title": "How our practice exams work", "html": "<!--term--><ul><li>There are 20 tasks. Each one gives 1 mark. Our goal is 14 of 20.</li><li>Press <strong>Submit</strong> when a task is ready. The page does not say if it is right.</li><li>Open <strong>All tasks</strong> to jump to any task.</li><li>The timer stops when you close the page. You can also turn it off.</li><li>At the end, press <strong>Finish the exam</strong>. Then you see your marks and what to study.</li></ul>", "terms": [term("Practice exam")],
             "after": "<p>Our practice exams are not real exam questions, and 14 of 20 is our own goal. It does not promise that you pass the real exam. Each task here has its own small sheet, so one mistake does not spoil the next task.</p>"},
        ]}


# ---------- Practice Exam A: Second Page Bookshop (all made up) ----------
A_PROJECTS = ["Stock list", "Two shops, one team", "Orders", "Money", "Sales report"]
AUTHORS = ["Rosa Lindgren", "Tomas Vega", "Mina Okafor", "Pavel Novotny", "Greta Holt"]
BOOKS = [["Book", "Copies"], ["The Salt Road", 3], ["Moth Winter", 14], ["Nine Bridges", 8], ["Paper Moons", 1], ["Low Tide", 22], ["The Clock Garden", 6]]
KINDS = [["Book", "Kind", "Copies"], ["The Salt Road", "Crime", 3], ["Moth Winter", "Travel", 2], ["Nine Bridges", "Crime", 8], ["Paper Moons", "Crime", 1], ["Low Tide", "Travel", 22], ["Hollow Lane", "Crime", 4]]
SPENT = [4, 7, 12, 9, 15, 22, 6, 11, 18, 8, 13, 27, 9, 16, 5, 14, 10, 19, 12, 34]
SALES = [["Date", "Shop", "Kind", "Sales"]] + [[d, s, k, n] for d, s, k, n in (
    ("12/01/2026", "Bridge St", "Crime", 120), ("26/01/2026", "Market Sq", "Travel", 80), ("09/02/2026", "Bridge St", "Children", 150), ("23/02/2026", "Market Sq", "Crime", 90),
    ("09/03/2026", "Bridge St", "Travel", 60), ("23/03/2026", "Market Sq", "Children", 140), ("06/04/2026", "Bridge St", "Crime", 110), ("20/04/2026", "Market Sq", "Travel", 70),
    ("11/05/2026", "Bridge St", "Children", 130), ("25/05/2026", "Market Sq", "Crime", 100), ("08/06/2026", "Bridge St", "Travel", 90), ("22/06/2026", "Market Sq", "Children", 160))]
MACRO = ["Sub PriceHeadings()", '    Range("A1:C1").Select', "    Selection.Font.Bold = True", '    Range("D1").Value = "Old price"', "End Sub"]
total = lambda **w: sum(r[3] for r in SALES[1:] if all(r[{"shop": 1, "kind": 2}[k]] == v for k, v in w.items()))
PAY = 9600 * (0.08 / 12) / (1 - (1 + 0.08 / 12) ** -36)
assert (round(PAY, 2), round(PAY * 36 - 9600, 2)) == (300.83, 1229.85) and total(shop="Market Sq") == 640 and total(kind="Children") == 580 and round(580 / total() * 100, 1) == 44.6, "as in the approved exam"
assert [sum(lo < n <= hi for n in SPENT) for lo, hi in ((0, 5), (5, 10), (10, 15), (15, 20), (20, 25), (25, 99))] == [2, 6, 6, 3, 1, 2]


def pivot(state=None, **kw):
    return S(SALES, [98, 88, 82, 62, 40], adv=["pivot", "slicer", "drill"], **({"state": {"pivot": state}} if state else {}), **kw)


def source(name, rows):
    return {"name": name, "cells": grid(rows), "bold": ["A1", "B1"], "widths": {"A": 90, "B": 74, "C": 60}}


def tasks_a():
    """(project, area, study lesson, title, text, step parts)"""
    orders = [["Order", "Customer", "Copies"], [3101, "Ivy Marsh", 2], [3102, "Omar Said", 1], [3101, "Ivy Marsh", 2], [3103, "Ivy Marsh", 4], [3104, "Lena Fox", 1], [3103, "I. Marsh", 4]]
    allof = lambda rows: list(grid(rows))
    spent = [["Spent"], *col(*SPENT)]
    month = [["Item", "Amount"], ["Money in March", 1800], ["Sales", 4180], ["Books", -2395], ["Wages", -1450], ["Money in April", 2135]]
    events = [["Event", "Bridge St", "Market Sq"], ["Story time", 12, 9], ["Book club", 8, 11], ["Author talk", 30, 25]]
    return [
        (1, "data", "fill-series", "Shelf numbers", "<p><strong>Second Page Bookshop</strong> has two shops. In this project you prepare its stock list.</p><p>Number the shelves from 210 to 280 in steps of 10. The first number is in <strong>A2</strong>. The others go under it.</p>",
         {"sheet": S([["Shelf"], [210]], [90, 90], 10, adv=["series", "flash", "codes"], target=["A2"]), "solution": ["Fill series A2: Columns, Linear, step 10, stop 280"],
          "checks": [c("values", "A2:A9", "A2:A9 goes from 210 to 280 in steps of 10", is_=col(*range(210, 281, 10)))]}),
        (1, "data", "flash-fill", "Names for the labels", "<p>Write every author like <strong>R. Lindgren</strong>, from one example. The short names go in <strong>B2:B6</strong>.</p>",
         {"sheet": S([["Author", "Label"], *col(*AUTHORS)], [124, 116], adv=["series", "flash", "codes"], target=["B2"]), "solution": ["B2: R. Lindgren", "Flash fill B2"],
          "checks": [c("values", "B2:B6", "B2:B6 has every author with one letter, a full stop, a space and the last name", exact=True, is_=col(*[f"{a[0]}. {a.split()[1]}" for a in AUTHORS]))]}),
        (1, "data", "custom-number-formats", "Boxes and copies", "<p>Show box 4 as <strong>Box 004</strong>, and 0 copies as <strong>Sold out</strong>. Keep the numbers.</p><p>Do this for all the boxes in <strong>A2:A5</strong> and all the copies in <strong>B2:B5</strong>.</p>",
         {"sheet": S([["Box", "Copies"], [4, 18], [11, 0], [27, 6], [103, 0]], [104, 104, 50], adv=["series", "flash", "codes"]), "solution": ['Format A2:A5: Custom "Box "000', 'Format B2:B5: Custom 0;-0;"Sold out"'],
          "checks": [c("shown", "A2:A5", "The boxes look like Box 004", is_=col("Box 004", "Box 011", "Box 027", "Box 103")), c("shown", "B2:B5", "0 copies looks like Sold out, and the other numbers have not changed", is_=col("18", "Sold out", "6", "Sold out")),
                     c("values", "A2:B5", "The cells still hold numbers", is_=[[4, 18], [11, 0], [27, 6], [103, 0]])]}),
        (1, "data", "manage-colour-rules", "The wrong colour", "<p>Books under 5 copies must be red, not yellow. Do not make a new rule. Books with 5 to 9 copies stay yellow.</p>",
         {"sheet": S(BOOKS, [142, 74, 50], adv=["manage"], cond=True, sort=False, cf=[{"range": "B2:B7", "op": "lt", "v": 10, "style": "yellow"}, {"range": "B2:B7", "op": "lt", "v": 5, "style": "red"}]), "solution": ["Rule 1: move down"],
          "checks": [c("rules", "A1", "There are still two rules, and the rule for under 5 is first", is_=[{"range": "B2:B7", "op": "lt", "v": 5, "style": "red"}, {"range": "B2:B7", "op": "lt", "v": 10, "style": "yellow"}]),
                     c("coloured", "B2:B7", "3 and 1 are red, and 8 and 6 are yellow", is_=["red", "", "yellow", "red", "", "yellow"])]}),
        (2, "workbook", "links-to-other-workbooks", "The cost of the books", "<p>The two shops, <strong>Bridge St</strong> and <strong>Market Sq</strong>, work with the same files.</p><p>Bring the March total from <strong>Suppliers.xlsx</strong> into <strong>B3</strong>. It must update by itself. Work out the profit in <strong>B4</strong>.</p>",
         {"sheet": S([["March", "Amount"], ["Sales", 4180], ["Book costs"], ["Profit"]], [104, 92, 60], adv=["links"], links={"open": True}, target=["B3", "B4"],
                     other={"name": "[Suppliers.xlsx]March", "tab": "Bookshop.xlsx", "cols": 2, "rows": 5, "cells": grid([["Supplier", "Amount"], ["Northgate Books", 1260], ["Fern Press", 745], ["Harbour Maps", 390], ["Total", 2395]]), "bold": ["A1", "B1", "A5", "B5"], "widths": {"A": 134, "B": 84}}),
          "solution": ["B3: =[Suppliers.xlsx]March!$B$5", "B4: =B2-B3"],
          "checks": [c("uses_link", "B3", "B3 has a link to the total in Suppliers.xlsx", ref="[Suppliers.xlsx]March!B5"), num("B4", 1785, "B4 works out the profit, 1785", formula=True)]}),
        (2, "workbook", "ranges-that-others-can-edit", "Plans for two shops", "<p>Each shop can change only its own column, with its own password. The rest of the sheet is locked.</p><ul><li>Range <strong>Bridge</strong>: B2:B4, password <strong>bridge1</strong></li><li>Range <strong>Market</strong>: C2:C4, password <strong>market1</strong></li><li>Sheet password: <strong>owner1</strong></li></ul>",
         {"sheet": S(events, [94, 80, 84, 40], adv=["ranges"], open=allof(events), words=["bridge1", "market1", "owner1"]), "solution": ["Edit range B2:B4 as Bridge (bridge1)", "Edit range C2:C4 as Market (market1)", "Protect sheet (owner1)"],
          "checks": [c("edit_ranges", "A1", "Bridge can edit B2:B4, and Market can edit C2:C4", is_=[{"title": "Bridge", "box": "B2:B4", "pw": "bridge1"}, {"title": "Market", "box": "C2:C4", "pw": "market1"}]), c("sheet_password", "A1", "The sheet is protected with owner1", is_="owner1")]}),
        (2, "workbook", "calculation-options", "Three new numbers", "<p>Excel must work out answers only when you ask. Type three new numbers, then ask.</p><p>The new numbers sold are: Cards <strong>26</strong>, Bags <strong>18</strong>, Pens <strong>40</strong>. At the end, column D must be up to date.</p>",
         {"sheet": S([["Item", "Sold", "Price", "Income"], ["Cards", 20, 3, "=B2*C2"], ["Bags", 14, 6, "=B3*C3"], ["Pens", 35, 2, "=B4*C4"]], [72, 60, 60, 76], adv=["calc"], open=rng("B", 2, 4), target=rng("B", 2, 4)), "solution": ["Calculation manual", "B2: 26", "B3: 18", "B4: 40", "Calculate now"],
          "checks": [c("calc_mode", "A1", "Excel works out answers only when you ask", is_="manual"), c("values", "B2:B4", "The new numbers are in B2:B4", is_=col(26, 18, 40)), c("calculated", "D2:D4", "Column D shows the new answers", is_=col(78, 108, 80))]}),
        (2, "formulas", "consolidate", "One list for both shops", "<p>Add the lists of both shops. The kinds are not in the same order. The lists are on the sheets <strong>Bridge</strong> and <strong>Market</strong>.</p><p>Put the new list, with its headings, in <strong>A1</strong>.</p>",
         {"sheet": S([["", ""]], [94, 80, 60], 8, adv=["consol"], sources=[source("Bridge", [["Kind", "Copies"], ["Crime", 42], ["Travel", 18], ["Children", 55]]), source("Market", [["Kind", "Copies"], ["Travel", 24], ["Cooking", 31], ["Crime", 29]])]),
          "solution": ["Consolidate to A1: Sum of Bridge!A1:B4, Market!A1:B4; top row, left column"],
          "checks": [c("consolidated", "A1", "Every kind has the copies of both shops", cols=["Copies"], rows={"Crime": [71], "Travel": [42], "Children": [55], "Cooking": [31]})]}),
        (3, "data", "../excel-advanced/remove-duplicates", "Orders that came twice", "<p>People order books on the website. Some orders were saved two times.</p><p>Keep each order number once. Keep the first row of every order.</p>",
         {"sheet": S(orders, [66, 96, 66, 40], adv=["dups"]), "solution": ["Remove duplicates A1:C7 by A"],
          "checks": [c("values", "A2:C7", "Four orders are left, and each one is the first in the list", exact=True, is_=[[3101, "Ivy Marsh", 2], [3102, "Omar Said", 1], [3103, "Ivy Marsh", 4], [3104, "Lena Fox", 1], ["", "", ""], ["", "", ""]])]}),
        (3, "data", "../excel-igcse/validation-rules-and-test-plans", "No strange numbers", "<p>Copies can only be a whole number from 1 to 20. Excel must stop every other number in <strong>B2:B5</strong>.</p>",
         {"sheet": S([["Order", "Copies"], [3105], [3106], [3107], [3108]], [84, 84, 60], valid=True, dv=[], target=rng("B", 2, 5)), "solution": ["Validate B2:B5: whole number between 1 and 20"],
          "checks": [c("validation", "B2:B5", "B2:B5 takes only whole numbers from 1 to 20", "Check the rule on B2:B5: {got}.", is_={"type": "whole", "op": "between", "a": 1, "b": 20})]}),
        (3, "formulas", "filter-with-two-conditions", "Books to order again", "<p>In <strong>E2</strong>, write one formula that lists crime books with fewer than 5 copies. Show only the names of the books.</p>",
         {"sheet": S(KINDS, [112, 62, 62, 24, 118], adv=["arrays"], target=["E2"]), "solution": ['E2: =FILTER(A2:A7,(B2:B7="Crime")*(C2:C7<5),"None")'],
          "checks": [c("uses_function", "E2", "E2 has one formula that picks the books", "E2 should use FILTER. It shows {got}.", name="FILTER"), c("values", "E2:E4", "The list has The Salt Road, Paper Moons and Hollow Lane", is_=col("The Salt Road", "Paper Moons", "Hollow Lane"))]}),
        (3, "formulas", "workday-and-networkdays", "When does it arrive?", "<p>In <strong>D2:D4</strong>, work out the day each order arrives, without weekends and two holidays. The number of working days is in column C. Show the answers as dates.</p>",
         {"sheet": S([["Order", "Sent", "Days", "Arrives", "", "Holidays"], [3101, "29/3/2027", 4, "", "", "2/4/2027"], [3102, "31/3/2027", 2, "", "", "5/4/2027"], [3103, "1/4/2027", 5]], [58, 92, 50, 98, 18, 92], adv=["dates", "arrays"], fill=True, target=rng("D", 2, 4)),
          "solution": [f"D{r}: =WORKDAY(B{r},C{r},$F$2:$F$3)" for r in (2, 3, 4)] + ["Format D2:D4: Short date"],
          "checks": [c("uses_function", "D2", "D2 counts working days with a formula", "D2 should use WORKDAY. It shows {got}.", name="WORKDAY"), c("shown", "D2:D4", "The dates are 6, 6 and 12 April 2027", is_=col("06/04/2027", "06/04/2027", "12/04/2027"))]}),
        (4, "formulas", "pmt-loan-payments", "A loan for new shelves", "<p>The shop wants new shelves. Can it pay for them?</p><p>Loan 9,600 at 8% for 3 years: monthly payment in <strong>B4</strong> and total interest in <strong>B5</strong>. Show both as positive numbers.</p>",
         {"sheet": S([["Loan", 9600], ["Yearly rate", "8%"], ["Years", 3], ["Monthly payment"], ["Total interest"]], [142, 92, 40], adv=["f4", "arrays"], bold=[], target=["B4", "B5"]), "solution": ["B4: =PMT(B2/12,B3*12,-B1)", "B5: =B4*B3*12-B1"],
          "checks": [num("B4", 300.83, "B4 works out the monthly payment, 300.83", formula=True, tol=0.006), num("B5", 1229.85, "B5 works out the total interest, 1229.85", formula=True, tol=0.006)]}),
        (4, "formulas", "evaluate-formula", "Too good to be true", "<p>One profit an hour is wrong. Find it and correct it. Profit an hour is sales minus costs, divided by the hours.</p>",
         {"sheet": S([["Shop", "Sales", "Costs", "Hours", "An hour"], ["Bridge St", 5200, 3400, 150, "=(B2-C2)/D2"], ["Market Sq", 4600, 3250, 135, "=B3-C3/D3"], ["Station", 3900, 2940, 120, "=(B4-C4)/D4"]], [88, 62, 62, 62, 84], adv=["trace", "steps", "errors"], open=rng("E", 2, 4), fmt={f"E{r}": {"nf": "number", "dp": 2} for r in (2, 3, 4)}),
          "solution": ["E3: =(B3-C3)/D3"], "checks": [num("E3", 10, "E3 works out the right profit an hour, 10", formula=True), num("E2", 12, "E2 has not changed", formula=True), num("E4", 8, "E4 has not changed", formula=True)]}),
        (4, "formulas", "edit-the-code", "A macro with old words", "<p>Change the macro <strong>PriceHeadings</strong>: <strong>A1:D1</strong> is bold, and D1 says <strong>New price</strong>.</p>",
         {"vba": {"start": MACRO}, "solution": [MACRO[0], MACRO[1].replace("C1", "D1"), MACRO[2], MACRO[3].replace("Old", "New"), MACRO[4]],
          "checks": [{"type": "vba_whole", "name": "PriceHeadings", "label": "The macro PriceHeadings is complete, from Sub to End Sub", "fail": "The code is not complete."},
                     {"type": "vba_has", "label": "The macro makes A1:D1 bold", "fail": "The code should make A1:D1 bold. Look at the line with A1:C1.", "any": [r'Range\("A1:D1"\)\.Select\n(.*\n)*?Selection\.Font\.Bold = True$', r'Range\("A1:D1"\)\.Font\.Bold = True$']},
                     {"type": "vba_has", "label": "D1 says New price", "fail": 'The text in D1 should be "New price", in double quotes.', "re": r'Range\("D1"\)\.(Value|FormulaR1C1) = "New price"$'}]}),
        (4, "charts", "histogram", "What people spend", "<p>Column A shows how much 20 customers spent. Make a chart that shows how many customers spent up to 5, 5 to 10, and so on, and over 25.</p><p>The chart title is <strong>Money spent in one visit</strong>.</p>",
         {"sheet": S(spent, [84, 60], 22, adv=["expcharts"], open=allof(spent)), "solution": ["Histogram of A1:A21", "Bins: width 5, underflow 5, overflow 25", "The chart title is Money spent in one visit"],
          "checks": [c("expert_chart", "A1", "The chart counts all 20 customers", kind="hist", n=20), c("expert_chart", "A1", "The columns show 2, 6, 6, 3, 1, 2", counts=[2, 6, 6, 3, 1, 2]), c("expert_chart", "A1", "The title is Money spent in one visit", title="Money spent in one visit")]}),
        (5, "charts", "group-dates-and-numbers", "Sales by quarter", "<p>The owner wants a short report about the first half of 2026.</p><p>Make a pivot table from <strong>A1:D13</strong>. It shows the total sales for each quarter, with the quarters in rows. Do not show months.</p>",
         {"sheet": pivot(), "solution": ["Pivot table from A1:D13", "Pivot rows: Date", "Pivot values: Sum of Sales", "Group Date by Quarters"],
          "checks": [c("pivot_group", "A1", "The dates are grouped by quarters only", field="Date", is_=["Quarters"]), c("pivot_cell", "A1", "Quarter 1 has sales of 640", at={"Date": "Qtr1"}, val="Sum of Sales", is_=640), c("pivot_cell", "A1", "Quarter 2 has sales of 660", at={"Date": "Qtr2"}, val="Sum of Sales", is_=660)]}),
        (5, "charts", "value-field-settings", "Parts of the whole", "<p>Show each kind as a part of all sales. Call it <strong>Share</strong>.</p><p>The pivot table has the sales two times. Change only the second one, <strong>Sum of Sales2</strong>.</p>",
         {"sheet": pivot({"from": "A1:D13", "rows": ["Kind"], "values": ["Sum of Sales", "Sum of Sales"]}), "solution": ["Show Sum of Sales2 as % of Grand Total", "Pivot value name Sum of Sales2: Share"],
          "checks": [c("pivot_as", "A1", "The second value shows the part of all sales", val="Sum of Sales2", is_="% of Grand Total"), c("pivot_name", "A1", "Its name is Share", val="Sum of Sales2", is_="Share"), c("pivot_cell", "A1", "The first value still shows the sales: 580 for Children", at={"Kind": "Children"}, val="Sum of Sales", is_=580)]}),
        (5, "charts", "slicers", "One shop at a time", "<p>Add buttons for <strong>Shop</strong> to the pivot table. Show <strong>Market Sq</strong> only.</p>",
         {"sheet": pivot({"from": "A1:D13", "rows": ["Kind"], "values": ["Sum of Sales"]}), "solution": ["Slicer Shop", "Slicer Shop shows Market Sq"],
          "checks": [c("pivot_slicer", "A1", "There are buttons for Shop, and only Market Sq is on", field="Shop", is_=["Market Sq"]), c("pivot_cell", "A1", "The grand total is 640", at={}, val="Sum of Sales", is_=640)]}),
        (5, "charts", "waterfall-chart", "From March to April", "<p>Make a chart that shows how 1,800 became 2,135, with a total at both ends. Use <strong>A1:B6</strong>.</p><p>The chart title is <strong>From March to April</strong>.</p>",
         {"sheet": S(month, [128, 80, 40], adv=["expcharts"], open=allof(month)), "solution": ["Waterfall chart of A1:B6", "Set as total: Money in March, Money in April", "The chart title is From March to April"],
          "checks": [c("expert_chart", "A1", "The chart shows the 5 steps from March to April", kind="fall", n=5), c("expert_chart", "A1", "The first and the last column are totals", totals=["Money in March", "Money in April"]), c("expert_chart", "A1", "The title is From March to April", title="From March to April")]}),
    ]


def exam(id_, title, letter, summary, projects, tasks, start, result):
    steps, seen = [], {}
    for p, area, study, name, html, parts in tasks:
        seen[p] = seen.get(p, 0) + 1
        steps.append({"type": "code", "title": f"Project {p}, task {seen[p]}: {name}", "html": html, "exam": {"project": p, "task": seen[p], "area": area, "study": study, "study_title": STUDY[study]}} | parts)
    assert len(steps) == 20 and set(seen.values()) == {4}
    return {"id": id_, "title": title, "summary": summary, "exam": {"minutes": 50, "goal": 14, "areas": AREAS, "projects": projects}, "steps": [start, *steps, result]}


def lesson2():
    ts = tasks_a()
    count = {a["id"]: sum(t[1] == a["id"] for t in ts) for a in AREAS}
    assert count == {"workbook": 3, "data": 6, "formulas": 6, "charts": 5}, count
    return exam("practice-exam-a", "Practice Exam A: Second Page Bookshop", "A", "Do 20 tasks for a bookshop with two shops, with a timer if you like. Then see your marks for each exam area.", A_PROJECTS, ts,
                {"type": "learn", "title": "Before you start", "exam_part": "start",
                 "html": "<p>This exam has 5 projects with 4 tasks each. You need about 50 minutes and a quiet place.</p><ul><li>Press <strong>Submit</strong> after each task. You see your marks at the end.</li><li>Press <strong>Mark for review</strong> if you want to look at a task again.</li><li>Do not know a task? Press <strong>Continue</strong> and come back later.</li></ul><p>The shop, the people and the numbers are made up.</p>", "remember": rem(7)},
                {"type": "learn", "title": "Your exam", "exam_part": "result", "html": "", "remember": rem(8)})


def main():
    data = {"lessons": [lesson1(), lesson2()]}
    balance(data["lessons"])
    used = [t["word"] for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:LAST + 1]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
            assert not (st["type"] != "learn" and st.get("remember")), "a Remember box only shows on a learn step"
    (XC / "section-10.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-10.json", sum(len(x["steps"]) for x in data["lessons"]), "steps", sum(s["type"] == "code" for x in data["lessons"] for s in x["steps"]), "tasks", len(used), "cards", len(said), "remember")


if __name__ == "__main__":
    main()
