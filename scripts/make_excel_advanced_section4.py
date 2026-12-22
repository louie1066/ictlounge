"""Builds content/excel-advanced/section-4.json (Excel Advanced, Section 4 Smarter Decisions and Errors). Run: python3 scripts/make_excel_advanced_section4.py
Diagrams: scripts/make_excel_advanced_diagrams.py 4. Notes: scripts/make_excel_advanced_notes4.py. Practice files: scripts/make_excel_advanced_practice.py 4.
Test the tasks with: node scripts/test_excel_tasks.js excel-advanced

Syllabus: Cambridge International AS & A Level IT (9626), section 8: IFS, MAXIFS, MINIFS, MAXA, IFERROR, ISERROR. Formula-based conditional formatting is
an extra. All data and tasks are original. The key word cards (T) and Remember sentences (REM) are as Mark approved them on 22 Dec 2026: do not reword them.
Microsoft support pages: IFS shows #N/A when no test is true; MAXIFS gives 0 when no cell fits and #VALUE! when the ranges have different sizes; IFERROR
catches every kind of error, #NAME? too. Microsoft's MAXA page says two different things about text in a range, so no lesson depends on it."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import XC, img, sheet, col, balance, uses  # noqa: E402
from make_excel_advanced_section2 import grid, one, fn, down, filled, table  # noqa: E402


def rule(cells, formula, label, tries=(), **kw):
    """A formula rule: it must colour the same cells as this model formula, now and after each change in tries."""
    return chk("cond_format", cells, label, "Look again: {got}.", rule="formula", value=formula, **({"try": list(tries)} if tries else {}), **kw)


# ---------- Key word cards and Remember sentences, as approved (22 Dec 2026) ----------
T = {
    "IFS": ("Checks several tests in order and gives the answer for the first true one.", '=IFS(B2>=50,"Gold",B2>=30,"Silver")', "IFS"),
    "Pair": ("A test and the answer that goes with it.", 'B2>=50,"Gold"', None),
    "Catch-all": ("A last pair that gives an answer when no other test is true.", 'TRUE,"Bronze"', "TRUE"),
    "Band": ("A group of values that all get the same answer.", "30 to 49 is Silver", None),
    "MAXIFS": ("Finds the largest number in the rows that meet your conditions.", '=MAXIFS(C2:C9,B2:B9,"Junior")', "MAXIFS"),
    "MINIFS": ("Finds the smallest number in the rows that meet your conditions.", '=MINIFS(C2:C9,B2:B9,"Junior")', "MINIFS"),
    "Answer range": ("The cells that hold the numbers you want to find.", "C2:C9", None),
    "Logical value": ("TRUE or FALSE stored in a cell.", "TRUE", None),
    "MAXA": ("Finds the largest value and counts TRUE as 1 and FALSE as 0.", "=MAXA(B2:B9)", "MAXA"),
    "Error value": ("A code that Excel shows when a formula cannot give an answer.", "#DIV/0!", None),
    "IFERROR": ("Shows your own message or value in place of an error.", '=IFERROR(B2/C2,"No laps")', "IFERROR"),
    "Value if error": ("The part of IFERROR that shows when there is an error.", '"No laps"', None),
    "ISERROR": ("Checks for an error and gives TRUE or FALSE.", "=ISERROR(D2)", "ISERROR"),
    "Error check": ("ISERROR inside IF, so you choose both answers.", '=IF(ISERROR(D2),"Check","OK")', "ISERROR(D2)"),
    "Formula rule": ("A conditional formatting rule that uses your own formula.", "=C2>B2", None),
    "Top-left cell": ("The first cell of the range you select. You write the rule for this cell.", "A2 in A2:D9", "A2"),
    "Row rule": ("A formula rule that colours the whole row.", '=$D2="Late"', "$D"),
}


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


REM = [None,
       "IFS works in pairs: a test, then its answer.",
       "Excel stops at the first test that is true, so with &gt;= test the biggest number first.",
       "If no test is true, IFS shows #N/A.",
       "End with TRUE and an answer to catch everything that is left.",
       "An empty cell counts as 0 in a number test, so test for blank first.",
       "You can use AND or OR as a test inside IFS.",
       "MAXIFS and MINIFS start with the answer range, like SUMIFS.",
       "All the ranges must be the same size.",
       "If no row matches, the answer is 0, so check that a 0 is real.",
       "The syllabus says MAXIF and MINIF. In Excel, type MAXIFS and MINIFS.",
       "MAX ignores TRUE and FALSE in cells. MAXA counts them as 1 and 0.",
       "If a range holds only TRUE and FALSE, MAXA gives 1 when at least one cell is TRUE.",
       "IFERROR has two parts: the formula, then what to show if there is an error.",
       "IFERROR hides every error, even a misspelt function name. Get the formula working first.",
       "Show a message, not 0. A false 0 changes an average.",
       "ISERROR gives only TRUE or FALSE. Put it inside IF to show a message.",
       "IFERROR changes only the errors. IF with ISERROR lets you choose the other answer too.",
       "A formula rule starts with = and gives TRUE or FALSE. It does not need IF.",
       "Write the rule for the top-left cell. Excel adjusts it for the other cells.",
       "To colour the whole row, put $ before the column letter only: =$D2=\"Late\".",
       "To colour a whole row, select all the columns first.",
       "Put $ before the column letter only: $D2, not $D$2."]


def rem(*n):
    return [REM[k] for k in n]


# ---------- "In Excel" and "Exam tip" boxes ----------
IFS_BOX = {"path": "Formulas > Function Library > Logical > IFS",
           "note": "IFS is in Microsoft 365, and in Excel 2019 and later. Older versions show <strong>#NAME?</strong>, so use a nested IF there."}
MAXIFS_BOX = {"path": "Formulas > Function Library > More Functions > Statistical > MAXIFS",
              "note": "<strong>MINIFS</strong> is in the same list. Both are in Microsoft 365, and in Excel 2019 and later."}
MAXA_BOX = {"path": "Formulas > Function Library > More Functions > Statistical > MAXA",
            "note": "<strong>MINA</strong> and <strong>AVERAGEA</strong> are in the same list. They count TRUE as 1 and FALSE as 0 too."}
IFERROR_BOX = {"path": "Formulas > Function Library > Logical > IFERROR",
               "note": "The box calls the two parts <strong>Value</strong> and <strong>Value_if_error</strong>."}
ISERROR_BOX = {"path": "Formulas > Function Library > More Functions > Information > ISERROR",
               "note": "The same list has <strong>ISBLANK</strong>, <strong>ISNUMBER</strong> and <strong>ISTEXT</strong>. They also give TRUE or FALSE."}
RULE_BOX = {"path": "Home > Conditional Formatting > New Rule > Use a formula to determine which cells to format",
            "note": "Type the formula, click <strong>Format</strong>, choose a colour on the <strong>Fill</strong> tab, then click <strong>OK</strong>. On a Mac, first choose <strong>Classic</strong> in the <strong>Style</strong> box. "
                    "If you click a cell while you type the rule, Excel adds two $ signs. Take away the ones you do not need."}
MANAGE_BOX = {"path": "Home > Conditional Formatting > Manage Rules",
              "note": "Here you can read, change and delete rules. This page has no Manage Rules box, so clear a wrong rule and make a new one."}
EXAM_NAMES = {"exam": True, "title": "Exam tip: one letter matters", "note": "If a question says <strong>MAXIF</strong>, type <strong>MAXIFS</strong>. Excel shows <strong>#NAME?</strong> without the S."}
EXAM_ERR = {"exam": True, "title": "Exam tip: use the exact message", "note": "If the question gives a message, such as <strong>Not found</strong>, type it exactly, inside quotes."}

KW = {"fill": True, "adv": ["f4"]}
RULES = {"cond": True, "adv": ["f4", "rules"]}
H = ["A1", "B1", "C1", "D1", "E1", "F1"]
W = {"A": 96, "B": 96, "C": 104, "D": 104}
FILL = " Fill it down to the last row."

# ---------- The exam workbook (all made up): driver, group, laps, total time in seconds ----------
KARTS = [("Anya", "Junior", 12, 396), ("Ben", "Senior", 14, 420), ("Cleo", "Junior", 11, 385), ("Dev", "Senior", 0, 0), ("Eli", "Junior", 0, 0), ("Fay", "Senior", 13, 403), ("Gio", "Junior", 10, 400), ("Hana", "Senior", 12, 456)]
LAST = 3 + len(KARTS)
HD, JR, SR = LAST + 2, LAST + 3, LAST + 4   # the small results table: headings, Junior, Senior
K_HEADS = {"A1": "Kart Race Night", "A3": "Driver", "B3": "Group", "C3": "Laps", "D3": "Total time", "E3": "Average lap", "F3": "Award"}
K_SUM = {f"A{HD}": "Group", f"B{HD}": "Most laps", f"C{HD}": "Fastest average", f"A{JR}": "Junior", f"A{SR}": "Senior"}
K_ONE = {"E": '=IFERROR(D{r}/C{r},"No laps")', "F": '=IFS(E{r}="No laps","None",E{r}<=32,"Gold",E{r}<=36,"Silver",TRUE,"Finisher")'}
K_TWO = {"B": f"=MAXIFS($C$4:$C${LAST},$B$4:$B${LAST},A{{r}})", "C": f"=MINIFS($E$4:$E${LAST},$B$4:$B${LAST},A{{r}})"}
K_RULE = '=$E4="No laps"'
AVG = [t / n if n else "No laps" for _, _, n, t in KARTS]
AWARD = ["None" if a == "No laps" else "Gold" if a <= 32 else "Silver" if a <= 36 else "Finisher" for a in AVG]


def of(group, k):
    return [x[k] for x in [(*r, a) for r, a in zip(KARTS, AVG)] if x[1] == group and x[k] != "No laps"]


MOST, FAST = [max(of(g, 2)) for g in ("Junior", "Senior")], [min(of(g, 4)) for g in ("Junior", "Senior")]


def karts(one_=False, two_=False, small=True):
    """The Kart Race Night cells. one_, two_: with the formulas of part 1 and part 2. small: with the results table."""
    cells = dict(K_HEADS) | (K_SUM if small else {})
    for r, row in enumerate(KARTS, 4):
        cells |= {f"{c}{r}": str(v) for c, v in zip("ABCD", row)}
    if one_:
        for c, f in K_ONE.items():
            cells |= filled(c, f, 4, LAST)
    if two_:
        for c, f in K_TWO.items():
            cells |= filled(c, f, JR, SR)
    return cells


K_BOLD = [*K_HEADS, f"A{HD}", f"B{HD}", f"C{HD}"]
K_W = {"A": 132, "B": 96, "C": 136, "D": 96, "E": 108, "F": 88}
K_FMT = {k: {"nf": "number"} for k in col("E", 4, LAST) + [f"C{JR}", f"C{SR}"]}


def lessons():
    out = []

    # ---------- Lesson 1: IFS ----------
    medals = [["Ola", "62"], ["Pim", "35"], ["Quin", "18"]]
    m2 = '=IFS(B{r}>=50,"Gold",B{r}>=30,"Silver")'
    out.append({
        "id": "ifs-many-answers", "title": "IFS: Many Answers, One Function",
        "summary": "Choose between three or more answers without putting one IF inside another.",
        "steps": [
            {"type": "learn", "title": "Tests in a row",
             "html": "<p>A nested IF with many answers needs many brackets. IFS does the same job in one function.</p><!--term--><!--term-->"
                     "<p>In <strong>C2</strong>, type <strong>=IFS(B2&gt;=50,\"Gold\",B2&gt;=30,\"Silver\")</strong>." + FILL + "</p>",
             "terms": [term("IFS"), term("Pair")],
             "image": img("ifs-pairs", "The formula IFS split into three pairs. B2>=50 gives Gold, B2>=30 gives Silver and TRUE gives Bronze. Excel reads the pairs in order and stops at the first true test"),
             "sheet": sheet(table(["Name", "Points", "Medal"], medals), 3, 5, bold=H[:3], widths=W, target=col("C", 2, 4), **KW),
             "excel": IFS_BOX,
             "after": "<p>Ola gets <strong>Gold</strong> and Pim gets <strong>Silver</strong>. Quin shows <strong>#N/A</strong>, because 18 passes no test. You will fix that soon.</p>",
             "cheat": [{"code": '=IFS(B2>=50,"Gold",B2>=30,"Silver")', "say": "The answer of the first true test"}],
             "remember": rem(1)},
            {"type": "learn", "title": "The order matters",
             "html": "<p>Here the tests are in the wrong order. Ola has 62 points but gets Silver, because 62 is also more than 30.</p>"
                     "<p>Change <strong>C2</strong> so that it tests <strong>50</strong> first." + FILL + "</p>",
             "sheet": sheet(table(["Name", "Points", "Medal"], medals[:2] + [["Rosa", "50"]]) | filled("C", '=IFS(B{r}>=30,"Silver",B{r}>=50,"Gold")', 2, 4), 3, 5, bold=H[:3], widths=W, open=col("C", 2, 4), target=col("C", 2, 4), **KW),
             "after": "<p>Now Ola and Rosa get <strong>Gold</strong>. If you use &lt; or &lt;=, turn the order round and test the smallest number first.</p>",
             "remember": rem(2)},
            {"type": "quiz", "title": "Predict the result", "ask": 'B2 holds 45. What does =IFS(B2>=20,"Pass",B2>=40,"Merit") show?',
             "options": ["Pass", "Merit", "Pass, Merit", "#N/A"], "answer": 0, "explain": "45 passes the first test, so Excel stops there. It never reaches the test for Merit."},
            {"type": "learn", "title": "Catch everything else",
             "html": "<p>IF has a value for \u201cfalse\u201d. IFS does not, so it needs a last pair that is always true.</p><!--term-->"
                     "<p>In <strong>C2</strong>, add <strong>,TRUE,\"Bronze\"</strong> before the last bracket." + FILL + "</p>",
             "terms": [term("Catch-all")],
             "sheet": sheet(table(["Name", "Points", "Medal"], medals) | filled("C", m2, 2, 4), 3, 5, bold=H[:3], widths=W, open=col("C", 2, 4), target=col("C", 2, 4), **KW),
             "after": "<p>Quin now gets <strong>Bronze</strong>. The word TRUE has no quotes, because it is a value and not text.</p>",
             "cheat": [{"code": 'TRUE,"Bronze"', "say": "The last pair in IFS: everything else"}],
             "remember": rem(3, 4)},
            {"type": "fill", "ask": "A game gives 3 stars for 90 or more, 2 stars for 60 or more, and 1 star for any other score. Complete the formula.",
             "code": ["=[[IFS]](B2>=[[90]],3,B2>=[[60]],2,[[TRUE]],1)"], "extra": ["IF", "FALSE", "30"],
             "explain": "Test the biggest number first. TRUE catches every score below 60. The answers are numbers, so they have no quotes."},
            {"type": "code", "title": "Your turn: postage prices",
             "html": "<p>The price to post a parcel depends on its weight:</p><ul><li>up to <strong>1</strong> kg: 4</li><li>up to <strong>5</strong> kg: 9</li><li>anything heavier: 15</li></ul>"
                     "<p>In <strong>C2:C6</strong>, use <strong>IFS</strong> to show the price in dollars. Show a number, not text.</p>",
             "sheet": sheet(table(["Parcel", "Weight (kg)", "Price"], [["P1", "0.4"], ["P2", "1"], ["P3", "3.2"], ["P4", "5"], ["P5", "12"]]), 3, 7, bold=H[:3], widths=W | {"B": 116}, target=col("C", 2, 6), **KW),
             "hint": "Use <= this time, so test the smallest number first. Do not put the prices in quotes.",
             "checks": [fn("C2", "IFS"), grid("C2:C6", one([4, 4, 9, 9, 15]))],
             "solution": down("C", "=IFS(B{r}<=1,4,B{r}<=5,9,TRUE,15)", 2, 6)},
            {"type": "code", "title": "Find the mistake: only small shirts",
             "html": "<p>A shop gives a shirt size for each chest measurement: from <strong>80</strong> cm Small, from <strong>95</strong> cm Medium and from <strong>110</strong> cm Large. Anything under 80 is Kids.</p>"
                     "<p>No one gets Medium or Large. Fix <strong>C2:C5</strong>.</p>",
             "sheet": sheet(table(["Name", "Chest (cm)", "Size"], [["Tariq", "112"], ["Uma", "84"], ["Viktor", "97"], ["Wen", "71"]]) | filled("C", '=IFS(B{r}>=80,"Small",B{r}>=95,"Medium",B{r}>=110,"Large",TRUE,"Kids")', 2, 5), 3, 6, bold=H[:3],
                            widths=W | {"B": 108}, open=col("C", 2, 5), target=col("C", 2, 5), **KW),
             "hint": "112 is more than 80, so Excel stops at Small. Which test should come first?",
             "checks": [fn("C2", "IFS"), grid("C2:C5", one(["Large", "Small", "Medium", "Kids"]))],
             "solution": down("C", '=IFS(B{r}>=110,"Large",B{r}>=95,"Medium",B{r}>=80,"Small",TRUE,"Kids")', 2, 5)},
        ]})

    # ---------- Lesson 2: bands and blanks ----------
    heat = 'B{r}<5,"Cold",B{r}<15,"Cool",B{r}<25,"Warm",TRUE,"Hot")'
    out.append({
        "id": "ifs-bands-and-blanks", "title": "IFS with Bands and Blanks",
        "summary": "Sort numbers into bands, deal with empty cells, and test two things at once.",
        "steps": [
            {"type": "learn", "title": "Numbers in bands",
             "html": "<p>A weather site uses words for temperatures. Each word covers a band of numbers.</p><!--term-->"
                     "<p>In <strong>C2</strong>, type <strong>=IFS(B2&lt;5,\"Cold\",B2&lt;15,\"Cool\",B2&lt;25,\"Warm\",TRUE,\"Hot\")</strong>." + FILL + "</p>",
             "terms": [term("Band")],
             "image": img("ifs-bands", "A temperature line with four bands. Below 5 is Cold, 5 to below 15 is Cool, 15 to below 25 is Warm, and 25 or more is Hot"),
             "sheet": sheet(table(["City", "Degrees", "Word"], [["Oslo", "3"], ["Porto", "14"], ["Quito", "15"], ["Delhi", "31"]]), 3, 6, bold=H[:3], widths=W, target=col("C", 2, 5), **KW),
             "after": "<p>Porto is <strong>Cool</strong> and Quito is <strong>Warm</strong>, because 15 is not less than 15. You do not need to write \u201cfrom 5 to 15\u201d. If Excel reaches the second test, the number is already 5 or more.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": 'B2 holds 60. What does =IFS(B2<30,"Low",B2<60,"Medium",TRUE,"High") show?',
             "options": ["High", "Medium", "Low", "#N/A"], "answer": 0, "explain": "60 is not less than 60, so the second test is false. The catch-all gives High."},
            {"type": "learn", "title": "Empty cells",
             "html": "<p>Paris has sent no temperature, but the sheet says <strong>Cold</strong>. Excel read the empty cell as 0.</p>"
                     "<p>In <strong>C2</strong>, add <strong>B2=\"\",\"\",</strong> straight after <strong>=IFS(</strong>." + FILL + "</p>",
             "sheet": sheet(table(["City", "Degrees", "Word"], [["Lima", "19"], ["Paris", ""], ["Oslo", "0"]]) | filled("C", "=IFS(" + heat, 2, 4), 3, 5, bold=H[:3], widths=W, open=col("C", 2, 4), target=col("C", 2, 4), **KW),
             "after": "<p>Paris now shows nothing. Oslo still shows <strong>Cold</strong>, because a typed 0 is a real temperature.</p>",
             "cheat": [{"code": '=IFS(B2="","",B2<5,"Cold",TRUE,"OK")', "say": "Test for an empty cell first"}],
             "remember": rem(5)},
            {"type": "learn", "title": "Two things at once",
             "html": "<p>A theme park has three areas. The big ride is for people who are at least 12 years old <strong>and</strong> at least 150 cm tall. From the age of 6, everyone else can go on the small ride.</p>"
                     "<p>In <strong>C2</strong>, type <strong>=IFS(AND(A2&gt;=12,B2&gt;=150),\"Big ride\",A2&gt;=6,\"Small ride\",TRUE,\"Play area\")</strong>." + FILL + "</p>",
             "sheet": sheet(table(["Age", "Height (cm)", "Area"], [["14", "162"], ["13", "145"], ["8", "128"], ["4", "101"]]), 3, 6, bold=H[:3], widths={"A": 64, "B": 116, "C": 120}, target=col("C", 2, 5), **KW),
             "after": "<p>The 13-year-old is only 145 cm tall. AND is false, so Excel moves on to the next pair and shows <strong>Small ride</strong>.</p>",
             "cheat": [{"code": '=IFS(AND(A2>=12,B2>=150),"Yes",TRUE,"No")', "say": "AND as a test inside IFS"}],
             "remember": rem(6)},
            {"type": "quiz", "ask": "Which pair should come first when some cells in column B may be empty?",
             "options": ['B2="",""', 'TRUE,""', 'B2<10,"Low"', 'B2=0,""'], "answer": 0, "explain": "Test for an empty cell first. B2=0 would also hide a real 0, and TRUE first would stop every other test."},
            {"type": "fill", "ask": "A bus is free for people under 5 and for people of 65 or over. Under 18 pays 1, and everyone else pays 2. Complete the formula.",
             "code": ["=IFS([[OR]](A2<5,A2>=[[65]]),0,A2<[[18]],1,[[TRUE]],2)"], "extra": ["AND", "NOT", "FALSE"],
             "explain": "One of the two free groups is enough, so use OR. TRUE catches everyone from 18 to 64."},
            {"type": "code", "title": "Your turn: music exam results",
             "html": "<p>In <strong>C2:C7</strong>, use one <strong>IFS</strong> formula to show the result:</p><ul><li>no mark yet: show nothing (\"\")</li><li>85 or more: Distinction</li><li>65 or more: Merit</li><li>50 or more: Pass</li><li>anything else: Try again</li></ul>",
             "sheet": sheet(table(["Student", "Mark", "Result"], [["Alba", "91"], ["Bo", "64"], ["Cai", ""], ["Dina", "85"], ["Emre", "49"], ["Fleur", "70"]]), 3, 8, bold=H[:3], widths=W, target=col("C", 2, 7), **KW),
             "hint": "Start with the pair for an empty cell. Then test 85, 65 and 50, and end with TRUE.",
             "checks": [fn("C2", "IFS"), grid("C2:C7", one(["Distinction", "Pass", "", "Distinction", "Try again", "Merit"]))],
             "solution": down("C", '=IFS(B{r}="","",B{r}>=85,"Distinction",B{r}>=65,"Merit",B{r}>=50,"Pass",TRUE,"Try again")', 2, 7)},
            {"type": "code", "title": "Find the mistake: the empty tank",
             "html": "<p>A farm checks how full its water tanks are. An empty cell means that nobody has read the meter, so column C should show <strong>No reading</strong>. It shows Low.</p><p>Fix <strong>C2:C5</strong>.</p>",
             "sheet": sheet(table(["Tank", "Full (%)", "Level"], [["North", "12"], ["South", ""], ["East", "55"], ["West", "90"]]) | filled("C", '=IFS(B{r}<20,"Low",B{r}<80,"OK",TRUE,"Full",B{r}="","No reading")', 2, 5), 3, 6, bold=H[:3], widths=W, open=col("C", 2, 5), target=col("C", 2, 5), **KW),
             "hint": "The test for an empty cell is there, but Excel never reaches it.",
             "checks": [fn("C2", "IFS"), grid("C2:C5", one(["Low", "No reading", "OK", "Full"]))],
             "solution": down("C", '=IFS(B{r}="","No reading",B{r}<20,"Low",B{r}<80,"OK",TRUE,"Full")', 2, 5)},
        ]})

    # ---------- Lesson 3: MAXIFS and MINIFS ----------
    jumps = [["Aisha", "Junior", "412"], ["Bruno", "Senior", "538"], ["Carmen", "Junior", "437"], ["Deepak", "Senior", "561"], ["Ewa", "Junior", "405"]]
    runs = [["Aisha", "Junior", "71"], ["Bruno", "Senior", "58"], ["Carmen", "Junior", "66"], ["Deepak", "Senior", "62"], ["Ewa", "Junior", "69"]]
    out.append({
        "id": "maxifs-and-minifs", "title": "MAXIFS and MINIFS",
        "summary": "Find the largest or smallest number for one group, or for rows that meet two conditions.",
        "steps": [
            {"type": "learn", "title": "The best in one group",
             "html": "<p>MAX finds the longest jump of all. To find the longest <strong>Junior</strong> jump, Excel must look at the group too.</p><!--term--><!--term-->"
                     "<p>In <strong>C8</strong>, type <strong>=MAXIFS(C2:C6,B2:B6,\"Junior\")</strong>.</p>",
             "terms": [term("MAXIFS"), term("Answer range")],
             "image": img("maxifs-parts", "The formula MAXIFS(C2:C6,B2:B6,\"Junior\") with its three parts: the answer range C2:C6, the range to test B2:B6, and the condition Junior. The Junior rows are marked and the largest of them is 437"),
             "sheet": sheet(table(["Name", "Group", "Jump (cm)"], jumps) | {"A8": "Best Junior"}, 3, 9, bold=H[:3] + ["A8"], widths=W | {"A": 108}, target=["C8"], **KW),
             "excel": MAXIFS_BOX,
             "after": "<p>The answer is <strong>437</strong>, Carmen\u2019s jump. The Senior jumps are longer, but they do not count.</p>",
             "cheat": [{"code": '=MAXIFS(C2:C6,B2:B6,"Junior")', "say": "The largest number in the Junior rows"}],
             "remember": rem(7)},
            {"type": "learn", "title": "The smallest can be the best",
             "html": "<p>These are times for a 400 m run. The fastest runner has the <strong>smallest</strong> number.</p><!--term-->"
                     "<p>In <strong>C8</strong>, type <strong>=MINIFS(C2:C6,B2:B6,\"Senior\")</strong>.</p>",
             "terms": [term("MINIFS")],
             "sheet": sheet(table(["Name", "Group", "Seconds"], runs) | {"A8": "Best Senior"}, 3, 9, bold=H[:3] + ["A8"], widths=W | {"A": 108}, target=["C8"], **KW),
             "after": "<p>The answer is <strong>58</strong>, Bruno\u2019s time.</p>",
             "cheat": [{"code": '=MINIFS(C2:C6,B2:B6,"Senior")', "say": "The smallest number in the Senior rows"}],
             "excel": EXAM_NAMES, "remember": rem(10)},
            {"type": "learn", "title": "Ranges of different sizes",
             "html": "<p>This formula shows an error. The answer range has five rows, but the second range has only four.</p><p>In <strong>C8</strong>, change <strong>B2:B5</strong> to <strong>B2:B6</strong>.</p>",
             "sheet": sheet(table(["Name", "Group", "Jump (cm)"], jumps) | {"A8": "Best Senior", "C8": '=MAXIFS(C2:C6,B2:B5,"Senior")'}, 3, 9, bold=H[:3] + ["A8"], widths=W | {"A": 108}, open=["C8"], target=["C8"], **KW),
             "after": "<p>Now it shows <strong>561</strong>. Start and end every range on the same rows.</p>",
             "remember": rem(8)},
            {"type": "learn", "title": "Two conditions, or none that fit",
             "html": "<p>Add another range and condition to test two things.</p><ol><li>In <strong>D8</strong>, type <strong>=MAXIFS(D2:D6,B2:B6,\"Cat\",C2:C6,\"&lt;5\")</strong> to find the heaviest cat under 5 years old.</li>"
                     "<li>In <strong>D9</strong>, type <strong>=MAXIFS(D2:D6,B2:B6,\"Rabbit\")</strong>.</li></ol>",
             "sheet": sheet(table(["Pet", "Kind", "Age", "Weight (kg)"], [["Misty", "Cat", "3", "4"], ["Rex", "Dog", "4", "22"], ["Tom", "Cat", "9", "6"], ["Coco", "Cat", "2", "5"], ["Bella", "Dog", "7", "18"]]) | {"A8": "Young cat", "A9": "Rabbit"}, 4, 10, bold=H[:4] + ["A8", "A9"], widths={"A": 100, "B": 72, "C": 60, "D": 116}, target=["D8", "D9"], **KW),
             "after": "<p>D8 shows <strong>5</strong>, because Tom is too old to count. D9 shows <strong>0</strong>. No rabbit weighs 0 kg: there are no rabbits in the list.</p>",
             "cheat": [{"code": '=MAXIFS(D2:D6,B2:B6,"Cat",C2:C6,"<5")', "say": "Two conditions: both must be true"}],
             "remember": rem(9)},
            {"type": "quiz", "title": "Predict the result", "ask": 'C2:C4 holds 8, 15 and 11. B2:B4 holds Red, Blue and Red. What does =MAXIFS(C2:C4,B2:B4,"Red") show?',
             "options": ["11", "15", "8", "19"], "answer": 0, "explain": "The Red rows hold 8 and 11. The larger one is 11. The 15 is in a Blue row."},
            {"type": "fill", "ask": "Column B holds a town and column C holds a rent. Find the cheapest rent in Leeds.",
             "code": ["=[[MINIFS]]([[C2:C20]],[[B2:B20]],\"Leeds\")"], "extra": ["MAXIFS", "MIN", "B2:B10"],
             "explain": "The cheapest rent is the smallest number. The answer range, with the rents, comes first."},
            {"type": "code", "title": "Your turn: the tent shop",
             "html": "<p>Use <strong>MAXIFS</strong> or <strong>MINIFS</strong> each time.</p><ol><li>In <strong>D10</strong>, find the <strong>highest</strong> price of a <strong>Tent</strong>.</li><li>In <strong>D11</strong>, find the <strong>lowest</strong> price of a <strong>Tent</strong>.</li>"
                     "<li>In <strong>D12</strong>, find the <strong>lowest</strong> price of a <strong>Tent</strong> that sleeps <strong>4 or more</strong>.</li></ol>",
             "sheet": sheet(table(["Item", "Kind", "Sleeps", "Price"], [["Dome", "Tent", "2", "79"], ["Lodge", "Tent", "6", "240"], ["Cosy", "Bag", "1", "35"], ["Ridge", "Tent", "4", "149"], ["Arctic", "Bag", "1", "310"], ["Solo", "Tent", "1", "64"], ["Breeze", "Tent", "5", "165"]]) | {"A10": "Highest", "A11": "Lowest", "A12": "Lowest, 4+"}, 4, 13,
                            bold=H[:4] + ["A10", "A11", "A12"], widths={"A": 112, "B": 72, "C": 80, "D": 80}, target=["D10", "D11", "D12"], **KW),
             "hint": "The answer range is D2:D8 every time. For the last one, add C2:C8 and the condition \">=4\".",
             "checks": [fn("D10", "MAXIFS"), val("D10", 240, formula=True), fn("D11", "MINIFS"), val("D11", 64, formula=True), fn("D12", "MINIFS"), val("D12", 149, formula=True)],
             "solution": ['D10: =MAXIFS(D2:D8,B2:B8,"Tent")', 'D11: =MINIFS(D2:D8,B2:B8,"Tent")', 'D12: =MINIFS(D2:D8,B2:B8,"Tent",C2:C8,">=4")']},
            {"type": "code", "title": "Find the mistake: the best score is 0",
             "html": "<p><strong>C8</strong> should show the highest score of the <strong>Blue</strong> team, but it shows 0. There are Blue scores in the list.</p><p>Fix the formula in <strong>C8</strong>.</p>",
             "sheet": sheet(table(["Player", "Team", "Score"], [["Femi", "Blue", "31"], ["Greta", "Green", "47"], ["Hugo", "Blue", "38"], ["Ines", "Green", "29"], ["Jamal", "Blue", "22"]]) | {"A8": "Best Blue", "C8": '=MAXIFS(B2:B6,C2:C6,"Blue")'}, 3, 9, bold=H[:3] + ["A8"], widths=W, open=["C8"], target=["C8"], **KW),
             "hint": "Which range holds the numbers? That one must come first.",
             "checks": [fn("C8", "MAXIFS"), val("C8", 38, formula=True)],
             "solution": ['C8: =MAXIFS(C2:C6,B2:B6,"Blue")']},
        ]})

    # ---------- Lesson 4: MAXA ----------
    out.append({
        "id": "maxa", "title": "MAXA",
        "summary": "Work with TRUE and FALSE in cells, and find out if anything in a list is TRUE.",
        "steps": [
            {"type": "learn", "title": "MAX and MAXA",
             "html": "<p>Some lists hold TRUE and FALSE in place of numbers. A tick box in Excel, for example, stores one of them.</p><!--term--><!--term-->"
                     "<p>In <strong>B7</strong>, type <strong>=MAX(B2:B5)</strong>. In <strong>B8</strong>, type <strong>=MAXA(B2:B5)</strong>.</p>",
             "terms": [term("Logical value"), term("MAXA")],
             "image": img("max-and-maxa", "The same three cells, TRUE, FALSE and TRUE, read by two functions. MAX ignores them and gives 0. MAXA counts them as 1, 0 and 1 and gives 1"),
             "sheet": sheet(table(["Guest", "Arrived"], [["Kofi", "TRUE"], ["Lena", "FALSE"], ["Milo", "TRUE"], ["Nadia", "FALSE"]]) | {"A7": "MAX", "A8": "MAXA"}, 3, 9, bold=H[:2] + ["A7", "A8"], widths=W, target=["B7", "B8"], **KW),
             "excel": MAXA_BOX,
             "after": "<p>MAX shows <strong>0</strong>, because it finds no numbers. MAXA shows <strong>1</strong>, because TRUE counts as 1.</p>",
             "cheat": [{"code": "=MAXA(B2:B5)", "say": "The largest value, with TRUE as 1 and FALSE as 0"}],
             "remember": rem(11)},
            {"type": "quiz", "title": "Predict the result", "ask": "B2:B4 holds 4, 9 and TRUE. What does =MAXA(B2:B4) show?",
             "options": ["9", "1", "10", "TRUE"], "answer": 0, "explain": "TRUE counts as 1. The values are 4, 9 and 1, and the largest is 9."},
            {"type": "learn", "title": "Is anything TRUE?",
             "html": "<p>MAXA is a quick way to ask \u201cis there at least one?\u201d. Each cell here shows if a door is open.</p>"
                     "<p>In <strong>B7</strong>, type <strong>=IF(MAXA(B2:B5)=1,\"Door open\",\"All closed\")</strong>. Then change <strong>B4</strong> to <strong>FALSE</strong>.</p>",
             "sheet": sheet(table(["Door", "Open?"], [["Front", "FALSE"], ["Back", "FALSE"], ["Garage", "TRUE"], ["Side", "FALSE"]]) | {"A7": "Alarm"}, 3, 8, bold=H[:2] + ["A7"], widths=W | {"B": 108}, open=["B2", "B3", "B4", "B5", "B7"], target=["B7", "B4"], **KW),
             "after": "<p>With one open door you see <strong>Door open</strong>. When B4 is FALSE, every value is 0, so you see <strong>All closed</strong>.</p>",
             "cheat": [{"code": '=IF(MAXA(B2:B5)=1,"Yes","No")', "say": "Yes if at least one cell is TRUE"}],
             "remember": rem(12)},
            {"type": "quiz", "ask": "C2:C9 holds only FALSE. What do =MAX(C2:C9) and =MAXA(C2:C9) show?",
             "options": ["Both show 0", "MAX shows 0 and MAXA shows 1", "Both show FALSE", "MAX shows #N/A and MAXA shows 0"], "answer": 0, "explain": "MAX finds no numbers, so it shows 0. MAXA counts each FALSE as 0, so it shows 0 too."},
            {"type": "learn", "title": "When the two answers differ",
             "html": "<p>These cells should hold the part of a tank that is full, so each one is between 0 and 1. Somebody has typed <strong>TRUE</strong> in one of them.</p>"
                     "<p>In <strong>B6</strong>, type <strong>=MAX(B2:B4)</strong>. In <strong>B7</strong>, type <strong>=MAXA(B2:B4)</strong>.</p>",
             "sheet": sheet(table(["Tank", "Part full"], [["North", "0.4"], ["South", "TRUE"], ["East", "0.7"]]) | {"A6": "MAX", "A7": "MAXA"}, 3, 8, bold=H[:2] + ["A6", "A7"], widths=W, target=["B6", "B7"], **KW),
             "after": "<p>MAX shows <strong>0.7</strong> and MAXA shows <strong>1</strong>. For ordinary numbers, use MAX. Choose MAXA only when TRUE and FALSE should count.</p>"},
            {"type": "fill", "ask": "B2:B30 holds TRUE for each student who has paid. Show Yes if at least one student has paid.",
             "code": ["=IF([[MAXA]](B2:B30)=[[1]],\"[[Yes]]\",\"No\")"], "extra": ["MAX", "0", "TRUE"],
             "explain": "MAXA gives 1 when at least one cell is TRUE. MAX would ignore every TRUE."},
            {"type": "code", "title": "Your turn: leak sensors",
             "html": "<p>A museum has a leak sensor in each room. TRUE means that it found water.</p><ol><li>In <strong>E2:E5</strong>, use <strong>MAXA</strong> to show 1 if the sensor found water on any day, and 0 if it did not.</li>"
                     "<li>In <strong>F2:F5</strong>, use column E to show <strong>Check room</strong> or <strong>Dry</strong>.</li></ol>",
             "sheet": sheet(table(["Room", "Mon", "Tue", "Wed", "Any day", "Action"], [["Hall", "FALSE", "FALSE", "FALSE"], ["Library", "FALSE", "TRUE", "FALSE"], ["Cellar", "TRUE", "TRUE", "TRUE"], ["Studio", "FALSE", "FALSE", "FALSE"]]), 6, 6, bold=H, widths={"A": 76, "B": 68, "C": 68, "D": 68, "E": 84, "F": 108},
                            target=col("E", 2, 5) + col("F", 2, 5), **KW),
             "hint": "For the Hall, use MAXA on B2:D2. In column F, use IF to test whether E2 is 1.",
             "checks": [fn("E2", "MAXA"), grid("E2:E5", one([0, 1, 1, 0])), grid("F2:F5", one(["Dry", "Check room", "Check room", "Dry"]))],
             "solution": down("E", "=MAXA(B{r}:D{r})", 2, 5) + down("F", '=IF(E{r}=1,"Check room","Dry")', 2, 5)},
            {"type": "code", "title": "Find the mistake: nobody volunteers",
             "html": "<p>A club asks who can help at each event. Column E should say <strong>Yes</strong> if at least one person can help, but it always says No.</p><p>Fix <strong>E2:E4</strong>.</p>",
             "sheet": sheet(table(["Event", "Olga", "Piotr", "Rita", "Help?"], [["Fair", "TRUE", "FALSE", "TRUE"], ["Quiz", "FALSE", "FALSE", "FALSE"], ["Concert", "FALSE", "TRUE", "FALSE"]]) | filled("E", '=IF(MAX(B{r}:D{r})=1,"Yes","No")', 2, 4), 5, 5, bold=H[:5], widths={"A": 84, "B": 72, "C": 72, "D": 72, "E": 72}, open=col("E", 2, 4), target=col("E", 2, 4), **KW),
             "hint": "MAX ignores TRUE and FALSE. Which function counts them?",
             "checks": [fn("E2", "MAXA"), grid("E2:E4", one(["Yes", "No", "Yes"]))],
             "solution": down("E", '=IF(MAXA(B{r}:D{r})=1,"Yes","No")', 2, 4)},
        ]})

    # ---------- Lesson 5: IFERROR ----------
    bikes = [["Ava", "84", "4"], ["Basil", "0", "0"], ["Cora", "60", "5"]]
    prices = {"E1": "Code", "F1": "Price", "E2": "K1", "F2": "12", "E3": "K2", "F3": "20", "E4": "K3", "F4": "35"}
    out.append({
        "id": "iferror", "title": "IFERROR: Clear Messages",
        "summary": "Show a clear message in place of an error code, without hiding real mistakes.",
        "steps": [
            {"type": "learn", "title": "Errors that are not your fault",
             "html": "<p>A formula can be right and still show an error, because some data is missing.</p><!--term-->"
                     "<p>In <strong>D2</strong>, type <strong>=B2/C2</strong> to find the average length of a ride." + FILL + "</p>",
             "terms": [term("Error value")],
             "sheet": sheet(table(["Rider", "Total km", "Rides", "Average"], bikes), 4, 5, bold=H[:4], widths=W, target=col("D", 2, 4), **KW),
             "after": "<p>Basil has made no rides, so Excel tries to divide by 0 and shows <strong>#DIV/0!</strong>. The people who read the sheet may think that it is broken.</p>"},
            {"type": "learn", "title": "Your own message",
             "html": "<!--term--><!--term--><p>In <strong>D2</strong>, change the formula to <strong>=IFERROR(B2/C2,\"No rides\")</strong>." + FILL + "</p>",
             "terms": [term("IFERROR"), term("Value if error")],
             "image": img("iferror-two-paths", "The formula IFERROR(B2/C2,\"No rides\") has two paths. 84 divided by 4 works, so it shows 21. 0 divided by 0 gives an error, so it shows No rides"),
             "sheet": sheet(table(["Rider", "Total km", "Rides", "Average"], bikes) | filled("D", "=B{r}/C{r}", 2, 4), 4, 5, bold=H[:4], widths=W, open=col("D", 2, 4), target=col("D", 2, 4), **KW),
             "excel": IFERROR_BOX,
             "after": "<p>Basil shows <strong>No rides</strong>. Ava still shows <strong>21</strong>, because her formula has no error.</p>",
             "cheat": [{"code": '=IFERROR(B2/C2,"No rides")', "say": "The answer, or a message if there is an error"}],
             "remember": rem(13)},
            {"type": "quiz", "title": "Predict the result", "ask": 'B2 holds 30 and C2 holds 6. What does =IFERROR(B2/C2,"None") show?',
             "options": ["5", "None", "30", "TRUE"], "answer": 0, "explain": "30 divided by 6 works, so IFERROR shows the ordinary answer, 5."},
            {"type": "learn", "title": "Why 0 is a bad message",
             "html": "<p>This sheet shows 0 for a rider with no rides. The average in <strong>D6</strong> counts that 0, so it is too low.</p>"
                     "<p>In <strong>D2</strong>, change the last 0 to <strong>\"No rides\"</strong>. Fill it down to <strong>D4</strong> and watch D6.</p>",
             "sheet": sheet(table(["Rider", "Total km", "Rides", "Average"], bikes) | filled("D", "=IFERROR(B{r}/C{r},0)", 2, 4) | {"A6": "All riders", "D6": "=AVERAGE(D2:D4)"}, 4, 7, bold=H[:4] + ["A6"], widths=W, open=col("D", 2, 4), target=col("D", 2, 4), **KW),
             "after": "<p>The average goes from <strong>11</strong> to <strong>16.5</strong>. AVERAGE leaves out text, so it now uses only Ava and Cora.</p>",
             "remember": rem(15)},
            {"type": "learn", "title": "A message that hides a mistake",
             "html": "<p>The numbers are there, but B6 says <strong>No data</strong>. Take IFERROR away to see the real problem: in <strong>B6</strong>, type <strong>=SUMM(B2:B4)</strong>.</p><p>Then type <strong>=SUM(B2:B4)</strong>.</p>",
             "sheet": sheet(table(["Day", "Visitors"], [["Fri", "120"], ["Sat", "310"], ["Sun", "275"]]) | {"A6": "Total", "B6": '=IFERROR(SUMM(B2:B4),"No data")'}, 3, 7, bold=H[:2] + ["A6"], widths=W, open=["B6"], target=["B6"], **KW),
             "after": "<p>First you see <strong>#NAME?</strong>, because there is no function called SUMM. The right total is <strong>705</strong>. IFERROR hid a spelling mistake.</p>",
             "remember": rem(14)},
            {"type": "learn", "title": "A friendlier lookup",
             "html": "<p>A lookup shows #N/A when it cannot find a code. Put the whole lookup inside IFERROR.</p>"
                     "<p>In <strong>B2</strong>, type <strong>=IFERROR(VLOOKUP(A2,$E$2:$F$4,2,FALSE),\"Not found\")</strong>. Fill it down to <strong>B4</strong>.</p>",
             "sheet": sheet({"A1": "Code", "B1": "Price", "A2": "K3", "A3": "K9", "A4": "K1"} | prices, 6, 5, bold=["A1", "B1", "E1", "F1"], widths={"A": 64, "B": 96, "C": 40, "D": 40, "E": 64, "F": 64}, target=col("B", 2, 4), **KW),
             "excel": EXAM_ERR,
             "after": "<p>K3 costs <strong>35</strong> and K1 costs <strong>12</strong>. K9 is not in the table, so B3 shows <strong>Not found</strong>.</p>",
             "cheat": [{"code": '=IFERROR(VLOOKUP(A2,$E$2:$F$4,2,FALSE),"Not found")', "say": "A lookup with a clear message"}]},
            {"type": "fill", "ask": "Show the cost for each person. If nobody comes, show Nobody.",
             "code": ["=[[IFERROR]](B2[[/]]C2,[[\"Nobody\"]])"], "extra": ["ISERROR", "Nobody", "*"],
             "explain": "The sum comes first, then the message. The message is text, so it needs quotes."},
            {"type": "code", "title": "Your turn: the snack bar",
             "html": "<p>The price list is in <strong>F1:G5</strong>.</p><ol><li>In <strong>C2:C6</strong>, look up the price of each code. If the code is not in the list, show <strong>Not found</strong>.</li>"
                     "<li>In <strong>D2:D6</strong>, work out quantity \u00d7 price. If there is an error, show <strong>Check code</strong>.</li></ol>",
             "sheet": sheet(table(["Code", "Quantity", "Price", "Cost"], [["TEA", "3"], ["JUI", "2"], ["TEE", "4"], ["CAK", "5"], ["SUP", "1"]]) | {"F1": "Code", "G1": "Price", "F2": "TEA", "G2": "2", "F3": "JUI", "G3": "3", "F4": "CAK", "G4": "4", "F5": "SOU", "G5": "6"}, 7, 7,
                            bold=H[:4] + ["F1", "G1"], widths={"A": 64, "B": 88, "C": 92, "D": 104, "E": 32, "F": 64, "G": 64}, target=col("C", 2, 6) + col("D", 2, 6), **KW),
             "hint": "Put =VLOOKUP(A2,$F$2:$G$5,2,FALSE) inside IFERROR. In column D, text times a number gives an error, so IFERROR works there too.",
             "checks": [fn("C2", "IFERROR"), grid("C2:C6", one([2, 3, "Not found", 4, "Not found"])), fn("D2", "IFERROR"), grid("D2:D6", one([6, 6, "Check code", 20, "Check code"]))],
             "solution": down("C", '=IFERROR(VLOOKUP(A{r},$F$2:$G$5,2,FALSE),"Not found")', 2, 6) + down("D", '=IFERROR(B{r}*C{r},"Check code")', 2, 6)},
            {"type": "code", "title": "Find the mistake: no data anywhere",
             "html": "<p>Column E should show the average of each student\u2019s scores. Only Gus has no scores, but every row says <strong>No data</strong>.</p><p>Fix <strong>E2:E4</strong>. Keep the message for Gus.</p>",
             "sheet": sheet(table(["Student", "Test 1", "Test 2", "Test 3", "Average"], [["Faye", "7", "9", "8"], ["Gus", "", "", ""], ["Hiro", "6", "", "10"]]) | filled("E", '=IFERROR(AVERGE(B{r}:D{r}),"No data")', 2, 4), 5, 5, bold=H[:5], widths={"A": 84, "B": 72, "C": 72, "D": 72, "E": 88}, open=col("E", 2, 4), target=col("E", 2, 4), **KW),
             "hint": "Take IFERROR away for a moment and look at the error code. Then read the function name letter by letter.",
             "checks": [fn("E2", "IFERROR"), grid("E2:E4", one([8, "No data", 8]))],
             "solution": down("E", '=IFERROR(AVERAGE(B{r}:D{r}),"No data")', 2, 4)},
        ]})

    # ---------- Lesson 6: ISERROR ----------
    shares = [["Table 1", "48", "4"], ["Table 2", "35", "0"], ["Table 3", "60", "5"], ["Table 4", "27", ""]]
    out.append({
        "id": "iserror", "title": "ISERROR: Check for an Error",
        "summary": "Test a cell for an error, show one of two messages and count the problems.",
        "steps": [
            {"type": "learn", "title": "Is there an error?",
             "html": "<p>Four tables share a restaurant bill. Column D divides the bill by the number of people.</p><!--term-->"
                     "<p>In <strong>E2</strong>, type <strong>=ISERROR(D2)</strong>." + FILL + "</p>",
             "terms": [term("ISERROR")],
             "sheet": sheet(table(["Table", "Bill", "People", "Each", "Error?"], shares) | filled("D", "=B{r}/C{r}", 2, 5), 5, 6, bold=H[:5], widths={"A": 80, "B": 60, "C": 76, "D": 84, "E": 80}, target=col("E", 2, 5), **KW),
             "excel": ISERROR_BOX,
             "after": "<p>Rows 3 and 5 show <strong>TRUE</strong>. ISERROR does not change column D. It only answers the question.</p>",
             "cheat": [{"code": "=ISERROR(D2)", "say": "TRUE if D2 holds an error, FALSE if not"}],
             "remember": rem(16)},
            {"type": "quiz", "title": "Predict the result", "ask": "B2 holds the text ten. What does =ISERROR(B2*2) show?",
             "options": ["TRUE", "FALSE", "#VALUE!", "20"], "answer": 0, "explain": "Text times a number gives #VALUE!, which is an error. ISERROR shows TRUE and not the error itself."},
            {"type": "learn", "title": "Two messages",
             "html": "<!--term--><p>In <strong>E2</strong>, type <strong>=IF(ISERROR(D2),\"Count people\",\"Ready\")</strong>." + FILL + "</p>",
             "terms": [term("Error check")],
             "image": img("iferror-or-iserror", "IFERROR and IF with ISERROR side by side. When D2 is 12, IFERROR shows 12 and the error check shows OK. When D2 is an error, both show the word Check"),
             "sheet": sheet(table(["Table", "Bill", "People", "Each", "Message"], shares) | filled("D", "=B{r}/C{r}", 2, 5), 5, 6, bold=H[:5], widths={"A": 80, "B": 60, "C": 76, "D": 84, "E": 116}, target=col("E", 2, 5), **KW),
             "after": "<p>Tables 1 and 3 show <strong>Ready</strong>. With IFERROR you would see 12 there, not a word.</p>",
             "cheat": [{"code": '=IF(ISERROR(D2),"Check","OK")', "say": "One message for an error, another for no error"}],
             "remember": rem(17)},
            {"type": "learn", "title": "Count the errors",
             "html": "<p>In a long list, you may want to know how many errors there are. Column C already holds TRUE or FALSE.</p><p>In <strong>C8</strong>, type <strong>=COUNTIF(C2:C6,TRUE)</strong>.</p>",
             "sheet": sheet(table(["Typed", "Half of it", "Error?"], [["14"], ["8"], ["six"], ["20"], ["1O"]]) | filled("B", "=A{r}/2", 2, 6) | filled("C", "=ISERROR(B{r})", 2, 6) | {"A8": "Errors"}, 3, 9, bold=H[:3] + ["A8"], widths=W, target=["C8"], **KW),
             "after": "<p>There are <strong>2</strong> errors. <strong>six</strong> is a word, and the last one is a 1 with the letter O, not the number 10.</p>",
             "cheat": [{"code": "=COUNTIF(C2:C6,TRUE)", "say": "How many cells hold TRUE"}]},
            {"type": "quiz", "ask": "You want to see the answer when it works and the word None when it does not. What is the shortest way?",
             "options": ["IFERROR", "IF with ISERROR", "ISERROR", "IFS"], "answer": 0, "explain": "IFERROR shows the ordinary answer by itself. With IF and ISERROR you must write the sum twice."},
            {"type": "fill", "ask": "D2 holds a lookup. Show Missing if it gives an error, and Found if it does not.",
             "code": ["=[[IF]]([[ISERROR]](D2),[[\"Missing\"]],[[\"Found\"]])"], "extra": ["IFERROR", "TRUE"],
             "explain": "ISERROR is the test. The first answer shows when it is TRUE, so that is the message for an error."},
            {"type": "code", "title": "Your turn: spare parts",
             "html": "<p>Column B looks up each part in the stock list. Leave column B as it is.</p><ol><li>In <strong>C2:C6</strong>, show <strong>Order it</strong> if column B holds an error, and <strong>In stock</strong> if it does not. Use <strong>ISERROR</strong>.</li>"
                     "<li>In <strong>C8</strong>, count how many cells say <strong>Order it</strong>.</li></ol>",
             "sheet": sheet(table(["Part", "Shelf", "Action"], [["Belt"], ["Pump"], ["Valve"], ["Fan"], ["Chain"]]) | filled("B", "=VLOOKUP(A{r},$E$2:$F$4,2,FALSE)", 2, 6) | {"A8": "To order", "E1": "Stock", "F1": "Shelf", "E2": "Pump", "F2": "4", "E3": "Fan", "F3": "2", "E4": "Belt", "F4": "7"}, 6, 9,
                            bold=H[:3] + ["A8", "E1", "F1"], widths={"A": 84, "B": 72, "C": 92, "D": 32, "E": 68, "F": 64}, target=col("C", 2, 6) + ["C8"], **KW),
             "hint": "Put ISERROR(B2) inside IF as the test. For the total, use COUNTIF on C2:C6.",
             "checks": [fn("C2", "ISERROR"), grid("C2:C6", one(["In stock", "In stock", "Order it", "In stock", "Order it"])), fn("C8", "COUNTIF"), val("C8", 2, formula=True)],
             "solution": down("C", '=IF(ISERROR(B{r}),"Order it","In stock")', 2, 6) + ['C8: =COUNTIF(C2:C6,"Order it")']},
            {"type": "code", "title": "Find the mistake: the wrong way round",
             "html": "<p>Column D should say <strong>Fix</strong> only when column C holds an error. Look at rows 2 and 3.</p><p>Fix <strong>D2:D4</strong>. Keep <strong>ISERROR</strong> in the formula.</p>",
             "sheet": sheet(table(["Pages", "Days", "A day", "Note"], [["300", "10"], ["240", "0"], ["180", "12"]]) | filled("C", "=A{r}/B{r}", 2, 4) | filled("D", '=IF(ISERROR(C{r}),"OK","Fix")', 2, 4), 4, 5, bold=H[:4], widths={c: 80 for c in "ABCD"}, open=col("D", 2, 4), target=col("D", 2, 4), **KW),
             "hint": "ISERROR is TRUE when there is an error. Which answer does IF show for TRUE?",
             "checks": [fn("D2", "ISERROR"), grid("D2:D4", one(["OK", "Fix", "OK"]))],
             "solution": down("D", '=IF(ISERROR(C{r}),"Fix","OK")', 2, 4)},
        ]})

    # ---------- Lesson 7: formula rules ----------
    jobs = [["Paint", "Ada", "12", "Done"], ["Tiles", "Bill", "3", "Late"], ["Lights", "Ada", "8", "Open"], ["Doors", "Carl", "1", "Late"]]
    jt = table(["Job", "Worker", "Days left", "Status"], jobs)
    jw = {"A": 76, "B": 80, "C": 96, "D": 80}
    out.append({
        "id": "colour-cells-with-a-formula", "title": "Colour Cells with a Formula",
        "summary": "Write your own conditional formatting rule, compare two columns and colour a whole row.",
        "steps": [
            {"type": "learn", "title": "Your own rule",
             "html": "<p>Greater Than compares a cell with one number. A formula can compare it with <strong>another cell</strong>.</p><!--term--><!--term-->"
                     "<ol><li>Select <strong>C2:C5</strong>.</li><li>Click <strong>New Rule\u2026</strong> above the sheet.</li><li>Type <strong>=C2&gt;B2</strong>, keep the red colour and click <strong>OK</strong>.</li></ol>",
             "terms": [term("Formula rule"), term("Top-left cell")],
             "image": img("formula-rule-moves", "The rule =C2>B2 is written for C2. Excel uses =C3>B3 for C3 and =C4>B4 for C4. The two cells where the test is TRUE are red"),
             "sheet": sheet(table(["Room", "Budget", "Spent"], [["Kitchen", "900", "1150"], ["Hall", "200", "180"], ["Bedroom", "450", "450"], ["Garden", "300", "365"]]), 3, 6, bold=H[:3], widths=W, target=col("C", 2, 5), **RULES),
             "excel": RULE_BOX,
             "after": "<p><strong>1150</strong> and <strong>365</strong> turn red. You wrote the rule for C2, and Excel tested =C3&gt;B3, =C4&gt;B4 and =C5&gt;B5 by itself.</p>",
             "cheat": [{"code": "=C2>B2", "say": "A rule for C2:C5: colour the cell if it is more than column B"}],
             "remember": rem(18, 19)},
            {"type": "quiz", "ask": "You select B2:B20 and want to colour each number that is smaller than the number in column C. Which rule do you type?",
             "options": ["=B2<C2", '=IF(B2<C2,"Red")', "=B2:B20<C2:C20", "B2<C2"], "answer": 0, "explain": "Write the test for the top-left cell, B2. Start with =. The rule needs TRUE or FALSE, so leave out IF."},
            {"type": "learn", "title": "Colour the whole row",
             "html": "<p>Every cell in the row must look at the same column, so lock the column with $.</p><!--term-->"
                     "<ol><li>Select <strong>A2:D5</strong>.</li><li>Click <strong>New Rule\u2026</strong> and type <strong>=$D2=\"Late\"</strong>.</li><li>Choose a colour and click <strong>OK</strong>.</li></ol>",
             "terms": [term("Row rule")],
             "image": img("row-rule-dollar", "Two copies of a table. With =$D2=\"Late\" the whole Tiles row is red, because every cell looks at column D. With =D2=\"Late\" only the first cell is red, because the next cells look at columns E, F and G"),
             "sheet": sheet(jt, 4, 6, bold=H[:4], widths=jw, target=[k for c in "ABCD" for k in col(c, 2, 5)], **RULES),
             "after": "<p>The rows for <strong>Tiles</strong> and <strong>Doors</strong> are coloured. The row number has no $, so each row looks at its own status.</p>",
             "cheat": [{"code": '=$D2="Late"', "say": "A rule for A2:D5: colour the whole row"}],
             "remember": rem(20)},
            {"type": "learn", "title": "Use any test you know",
             "html": "<p>AND, OR and ISERROR work in a rule too, because they give TRUE or FALSE.</p>"
                     "<ol><li>Select <strong>A2:D5</strong> and make a <strong>yellow</strong> rule: <strong>=AND($B2=\"Ada\",$C2&lt;10)</strong>.</li><li>Select <strong>A2:D5</strong> again and make a <strong>red</strong> rule: <strong>=ISERROR($C2)</strong>.</li></ol>",
             "sheet": sheet(table(["Job", "Worker", "Days left", "Status"], jobs[:3] + [["Doors", "Carl", "=5/0", "Open"]]), 4, 6, bold=H[:4], widths=jw, target=[k for c in "ABCD" for k in col(c, 2, 5)], **RULES),
             "excel": MANAGE_BOX,
             "after": "<p>Only <strong>Lights</strong> is yellow: Ada has it, and 8 is less than 10. The <strong>Doors</strong> row is red, because C5 holds an error.</p>",
             "cheat": [{"code": "=ISERROR($C2)", "say": "A rule that colours rows with an error in column C"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select A2:C9 and type the rule =$B2>50. B4 holds 80. Which cells of row 4 are coloured?",
             "options": ["A4, B4 and C4", "Only B4", "Only A4", "None of them"], "answer": 0, "explain": "$B locks the column, so A4, B4 and C4 all test B4. 80 is more than 50, so all three are coloured."},
            {"type": "fill", "ask": "You select A2:E30. Colour each row where column E says No.",
             "code": ["=[[$E2]]=[[\"No\"]]"], "extra": ["$E$2", "E2", "E$2", "No"],
             "explain": "Lock the column and leave the row free. $E$2 would make every row look at E2."},
            {"type": "code", "title": "Your turn: tools on loan",
             "html": "<p>A garden club lends tools for <strong>14 days</strong>. Make one <strong>yellow</strong> rule for <strong>A2:D7</strong> that colours the <strong>whole row</strong> if the tool has been away for <strong>more than 14 days</strong> and its status is <strong>Out</strong>.</p>",
             "sheet": sheet(table(["Tool", "Member", "Days", "Status"], [["Mower", "Ines", "20", "Out"], ["Spade", "Jo", "14", "Out"], ["Rake", "Karl", "31", "Back"], ["Shears", "Lola", "15", "Out"], ["Hose", "Max", "6", "Out"], ["Ladder", "Nia", "9", "Back"]]), 4, 8, bold=H[:4], widths={"A": 80, "B": 84, "C": 64, "D": 76},
                            target=[k for c in "ABCD" for k in col(c, 2, 7)], **RULES),
             "hint": "Select A2:D7. Use AND with two tests, one for $C2 and one for $D2, and choose the yellow colours.",
             "checks": [rule("A2:D7", '=AND($C2>14,$D2="Out")', "A2:D7 has a formula rule that colours the late rows, and only those", [{"C3": "15"}, {"D2": "Back"}, {"C6": "40"}]), chk("cond_format", "A2:D7", "The rule uses the yellow colours", "Not yet: {got}.", rule="formula", value='=AND($C2>14,$D2="Out")', style="yellow")],
             "solution": ['Highlight A2:D7: formula =AND($C2>14,$D2="Out") (yellow)']},
            {"type": "code", "title": "Find the mistake: only one cell is red",
             "html": "<p>The rule on <strong>A2:C6</strong> is <strong>=C2=\"No\"</strong>. It should colour the <strong>whole row</strong> of each person who has not replied, but only the names turn red.</p>"
                     "<ol><li>Select <strong>A2:C6</strong> and clear the old rule (<strong>Clear Rules\u2026</strong>).</li><li>Make a new <strong>red</strong> rule that works.</li></ol>",
             "sheet": sheet(table(["Name", "Table", "Replied"], [["Otto", "4", "Yes"], ["Petra", "2", "No"], ["Raj", "4", "No"], ["Selma", "1", "Yes"], ["Theo", "3", "No"]]), 3, 7, bold=H[:3], widths=W, target=[k for c in "ABC" for k in col(c, 2, 6)],
                            cf=[{"range": "A2:C6", "op": "formula", "v": '=C2="No"', "style": "red"}], **RULES),
             "hint": "Column B looks at D2 and column C looks at E2. Lock the column in the rule.",
             "checks": [rule("A2:C6", '=$C2="No"', "A2:C6 has one red rule that colours the whole row for each No", [{"C2": "No"}, {"C6": "Yes"}], style="red", only=True)],
             "solution": ["Clear rules A2:C6", 'Highlight A2:C6: formula =$C2="No" (red)']},
        ]})

    # ---------- Lesson 8: more about whole rows (added after PR #849; uses the Row rule card of lesson 7) ----------
    stock = table(["Item", "Shelf", "Price", "Left"], [["Pens", "A1", "2", "24"], ["Glue", "A2", "3", "4"], ["Paper", "B1", "6", "11"], ["Rulers", "B2", "1", "2"], ["Tape", "B3", "2", "9"], ["Paint", "C1", "8", "0"], ["Chalk", "C2", "2", "15"], ["Clips", "C3", "1", "5"]])
    sw = {"A": 76, "B": 62, "C": 62, "D": 62}
    out.append({
        "id": "colour-a-whole-row", "title": "Colour a Whole Row",
        "summary": "Practise row rules: select the right cells, put the $ in the right place and keep the limit in a cell.",
        "steps": [
            {"type": "learn", "title": "One cell decides for the row",
             "html": "<p>In a wide table, a coloured row is easier to read than one coloured cell. This shop wants to see every item with <strong>fewer than 5</strong> left.</p>"
                     "<ol><li>Select <strong>A2:D9</strong>, all the data but not the headings.</li><li>Click <strong>New Rule\u2026</strong> above the sheet.</li><li>Type <strong>=$D2&lt;5</strong> and click <strong>OK</strong>.</li></ol>",
             "image": img("whole-row-rule", "The rule =$D2<5 on A2:D4. In row 3 every cell checks D3, which holds 4, so the whole row is red. The dollar sign locks column D and the row number is free to change"),
             "sheet": sheet(stock, 4, 10, bold=H[:4], widths=sw, target=[], **RULES),
             "after": "<p>The rows for Glue, Rulers and Paint turn red. Clips has exactly 5, so it stays white.</p>",
             "excel": RULE_BOX,
             "cheat": [{"code": "=$D2<5", "say": "A rule for A2:D9: colour the row when D is below 5"}],
             "remember": rem(21)},
            {"type": "learn", "title": "Without the dollar sign",
             "html": "<p>This rule is <strong>=D2&lt;5</strong>. In column A it checks D, but in column B it checks <strong>E</strong>, and in column C it checks <strong>F</strong>. Those cells are empty, and Excel counts empty as 0, so the wrong cells turn red.</p>"
                     "<ol><li>Open <strong>Clear Rules\u2026</strong> and choose <strong>From Entire Sheet</strong>.</li><li>Select <strong>A2:D9</strong> and make the rule <strong>=$D2&lt;5</strong>.</li></ol>",
             "sheet": sheet(stock, 4, 10, bold=H[:4], widths=sw, target=[], cf=[{"range": "A2:D9", "op": "formula", "v": "=D2<5", "style": "red"}], **RULES),
             "after": "<p>Now every cell in a row looks at column D. The row number has no dollar sign, so it can still change from row to row.</p>",
             "remember": rem(22)},
            {"type": "quiz", "title": "Predict the result", "ask": "The rule on A2:D9 is =$D$2<5, and D2 holds 24. Which rows are coloured?",
             "options": ["None", "Every row", "Only row 2", "The rows with less than 5 in D"], "answer": 0, "explain": "With both dollar signs, every cell checks D2. It holds 24, so the rule is FALSE everywhere."},
            {"type": "learn", "title": "Keep the limit in a cell",
             "html": "<p>Put the limit in a cell, so that people can change it without opening the rule. Here the limit is in <strong>B8</strong>.</p>"
                     "<ol><li>Select <strong>A2:C6</strong> and make a <strong>yellow</strong> rule: <strong>=$C2&gt;$B$8</strong>.</li><li>Change <strong>B8</strong> to <strong>40</strong>.</li></ol>",
             "sheet": sheet(table(["Runner", "Class", "Minutes"], [["Abel", "7A", "31"], ["Bibi", "7C", "48"], ["Cleo", "7A", "36"], ["Dario", "7B", "42"], ["Edda", "7C", "29"]]) | {"A8": "Limit", "B8": "35"}, 4, 9, bold=H[:3] + ["A8"], widths={"A": 76, "B": 66, "C": 84, "D": 60}, open=["B8"], target=["B8"], **RULES),
             "after": "<p>With 35, three rows are yellow. With 40, only Bibi and Dario are. The limit needs both dollar signs, because it is always in the same cell.</p>",
             "cheat": [{"code": "=$C2>$B$8", "say": "A row rule with its limit in B8"}]},
            {"type": "quiz", "ask": "You select A2:F30. The limit is in cell H1. Which rule colours each row where column F is above the limit?",
             "options": ["=$F2>$H$1", "=$F2>H1", "=$F$2>$H$1", "=F2>$H1"], "answer": 0, "explain": "Column F needs $ before the letter only. The limit stays in one cell, so it needs both dollar signs."},
            {"type": "fill", "ask": "You select A2:E50. Column E holds a mark. Complete the rules.",
             "code": ["Colour the row when the mark is below 40: =[[$E2]]<40", "Colour the row when the mark is below the limit in H1: =$E2<[[$H$1]]"], "extra": ["$E$2", "E2", "H1"],
             "explain": "Lock only the column for the mark. Lock the column and the row for a limit that stays in one cell."},
            {"type": "code", "title": "Your turn: water use",
             "html": "<p>Make one <strong>yellow</strong> rule for <strong>A2:C7</strong>. It should colour the <strong>whole row</strong> of each flat that used <strong>more litres than the limit in B9</strong>. The rule must still work when the limit changes.</p>",
             "sheet": sheet(table(["Flat", "People", "Litres"], [["1A", "2", "240"], ["1B", "4", "510"], ["2A", "1", "300"], ["2B", "3", "325"], ["3A", "5", "610"], ["3B", "2", "190"]]) | {"A9": "Limit", "B9": "300"}, 4, 10, bold=H[:3] + ["A9"], widths={"A": 66, "B": 76, "C": 76, "D": 60}, target=[k for c in "ABC" for k in col(c, 2, 7)], **RULES),
             "hint": "Compare $C2 with $B$9. Do not type 300 in the rule.",
             "checks": [rule("A2:C7", "=$C2>$B$9", "A2:C7 has a yellow rule that colours the rows above the limit, and only those", [{"B9": "550"}, {"C2": "420"}], style="yellow")],
             "solution": ["Highlight A2:C7: formula =$C2>$B$9 (yellow)"]},
            {"type": "code", "title": "Find the mistake: too much red",
             "html": "<p>Only the rows with <strong>more than 3</strong> days absent should be <strong>red</strong>. The rule is <strong>=C$2&gt;3</strong>, and its dollar sign is in the wrong place.</p>"
                     "<ol><li>Clear the old rule (<strong>Clear Rules\u2026</strong>).</li><li>Make the right <strong>red</strong> rule for <strong>A2:C7</strong>.</li></ol>",
             "sheet": sheet(table(["Name", "Class", "Days"], [["Finn", "8A", "4"], ["Gwen", "8B", "1"], ["Hari", "8A", "6"], ["Isla", "8C", "3"], ["Juan", "8B", "0"], ["Kate", "8C", "5"]]), 4, 8, bold=H[:3], widths={"A": 76, "B": 66, "C": 66, "D": 60}, target=[k for c in "ABC" for k in col(c, 2, 7)],
                            cf=[{"range": "A2:C7", "op": "formula", "v": "=C$2>3", "style": "red"}], **RULES),
             "hint": "The dollar sign must lock the column, not the row.",
             "checks": [rule("A2:C7", "=$C2>3", "A2:C7 has one red rule that colours the rows with more than 3 days, and only those", [{"C3": "7"}, {"C2": "2"}], style="red", only=True)],
             "solution": ["Clear rules A2:C7", "Highlight A2:C7: formula =$C2>3 (red)"]},
        ]})

    # ---------- Lesson 9: quiz and exam task ----------
    p1 = karts(small=False)
    out.append({
        "id": "smarter-decisions-exam-task", "title": "Quiz and Exam Task: Kart Race Night",
        "summary": "Check the whole section with a quiz, then work out averages, awards and best results for a kart race.",
        "steps": [
            {"type": "learn", "title": "Section 4 in a nutshell",
             "html": "<ul><li><strong>IFS</strong> gives the answer of the first true test. End with <strong>TRUE</strong>.</li><li><strong>MAXIFS</strong> and <strong>MINIFS</strong> find the largest and the smallest number in the rows that fit.</li>"
                     "<li><strong>MAXA</strong> counts TRUE as 1 and FALSE as 0.</li><li><strong>IFERROR</strong> shows a message in place of an error.</li><li><strong>ISERROR</strong> gives TRUE or FALSE. Use it inside IF.</li>"
                     "<li>A <strong>formula rule</strong> colours cells when your test is true. Use <strong>$</strong> before the column letter to colour a row.</li></ul>"},
            {"type": "quiz", "ask": 'B2 holds 12. What does =IFS(B2>50,"A",B2>20,"B") show?',
             "options": ["#N/A", "B", "FALSE", "0"], "answer": 0, "explain": "12 passes no test and there is no TRUE pair at the end, so IFS shows #N/A."},
            {"type": "quiz", "ask": "Which formula finds the lowest price of a red item? Prices are in C2:C9 and colours are in B2:B9.",
             "options": ['=MINIFS(C2:C9,B2:B9,"Red")', '=MINIFS(B2:B9,"Red",C2:C9)', '=MINIFS(B2:B9,C2:C9,"Red")', '=MINIF(C2:C9,B2:B9,"Red")'], "answer": 0, "explain": "The prices come first, then the range to test and the condition. Excel has no MINIF."},
            {"type": "quiz", "ask": "A2:A5 holds FALSE, TRUE, FALSE and FALSE. What does =MAXA(A2:A5) show?",
             "options": ["1", "0", "TRUE", "4"], "answer": 0, "explain": "TRUE counts as 1 and FALSE as 0, so the largest value is 1."},
            {"type": "quiz", "ask": "C2 holds #N/A. Which formula shows Missing?",
             "options": ['=IFERROR(C2,"Missing")', '=ISERROR(C2,"Missing")', '=IF(C2="#N/A","Missing","OK")', '=IF(ISERROR(C2),"OK","Missing")'], "answer": 0, "explain": "IFERROR shows its message for the error. ISERROR takes only one part, and the last formula has its answers the wrong way round."},
            {"type": "quiz", "ask": "You select A2:F40 to colour each row where column F is above 100. Which rule is right?",
             "options": ["=$F2>100", "=F$2>100", "=$F$2>100", "=F2>100"], "answer": 0, "explain": "The $ before F keeps every cell of the row on column F. The row number must be free to change."},
            {"type": "code", "title": "Exam task, part 1: averages and awards",
             "html": "<p><strong>Kart Race Night.</strong> Total time is in seconds. Two drivers did not complete a lap.</p>"
                     f"<ol><li>In <strong>E4:E{LAST}</strong>, work out the average lap: total time \u00f7 laps. If there is an error, show <strong>No laps</strong>.</li>"
                     f"<li>In <strong>F4:F{LAST}</strong>, use <strong>IFS</strong> to show the award:<ul><li>No laps: <strong>None</strong></li><li>32 seconds or less: <strong>Gold</strong></li><li>36 seconds or less: <strong>Silver</strong></li><li>any other time: <strong>Finisher</strong></li></ul></li></ol>",
             "sheet": sheet(p1, 6, LAST + 1, bold=list(K_HEADS), widths=K_W | {"C": 72}, target=col("E", 4, LAST) + col("F", 4, LAST), fmt={k: v for k, v in K_FMT.items() if k[0] == "E"}, **KW),
             "hint": "Column E is a division inside IFERROR. In column F, test E4=\"No laps\" first, then test 32 before 36, and end with TRUE.",
             "checks": [fn("E4", "IFERROR"), grid(f"E4:E{LAST}", one(AVG)), fn("F4", "IFS"), grid(f"F4:F{LAST}", one(AWARD))],
             "solution": down("E", K_ONE["E"], 4, LAST) + down("F", K_ONE["F"], 4, LAST)},
            {"type": "code", "title": "Exam task, part 2: best results",
             "html": f"<ol><li>In <strong>B{JR}:B{SR}</strong>, find the most laps for each group. Use one formula with absolute references and copy it down.</li>"
                     f"<li>In <strong>C{JR}:C{SR}</strong>, find the fastest average lap for each group. Use one formula and copy it down.</li>"
                     f"<li>Make a <strong>red</strong> rule for <strong>A4:F{LAST}</strong> that colours the whole row of each driver with no laps.</li></ol>",
             "sheet": sheet(karts(True), 6, SR + 1, bold=K_BOLD, widths=K_W, target=[f"B{JR}", f"B{SR}", f"C{JR}", f"C{SR}"], fmt=K_FMT, fill=True, **RULES),
             "hint": f"The condition is the group name in A{JR}, so type the cell and not the word. The fastest lap is the smallest number. For the rule, look at $E4 or $C4.",
             "checks": [fn(f"B{JR}", "MAXIFS"), uses(f"B{JR}", "$C$4", f"$C${LAST}"), grid(f"B{JR}:B{SR}", one(MOST)),
                        fn(f"C{JR}", "MINIFS"), grid(f"C{JR}:C{SR}", one(FAST)),
                        rule(f"A4:F{LAST}", K_RULE, f"A4:F{LAST} has a red rule that colours the rows with no laps, and only those", [{"C5": "0", "D5": "0"}, {"C7": "10", "D7": "350"}], style="red")],
             "solution": down("B", K_TWO["B"], JR, SR) + down("C", K_TWO["C"], JR, SR) + [f"Highlight A4:F{LAST}: formula {K_RULE} (red)"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do both parts of the exam task again in Excel.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>), then compare with the model answer.</li></ol>"},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    balance(data["lessons"])
    used = [t["word"] for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-4.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-4.json", sum(len(x["steps"]) for x in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
