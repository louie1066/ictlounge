"""Builds content/excel-advanced/section-5.json (Excel Advanced, Section 5 Advanced Lookups). Run: python3 scripts/make_excel_advanced_section5.py
Diagrams: scripts/make_excel_advanced_diagrams.py 5. Notes: scripts/make_excel_advanced_notes5.py. Practice files: scripts/make_excel_advanced_practice.py 5.
Test the tasks with: node scripts/test_excel_tasks.js excel-advanced

Syllabus: Cambridge International AS & A Level IT (9626), section 8: INDEX, MATCH, LOOKUP, TRANSPOSE. All data and tasks are original. The key word cards (T)
and Remember sentences (REM) are as Mark approved them on 22 Dec 2026: do not reword them.
Microsoft support pages: MATCH type 1 is the default and needs an ascending list, -1 a descending one; LOOKUP gives #N/A below the smallest value; TRANSPOSE
needs only Enter in Microsoft 365. TRANSPOSE shows an empty cell as 0 in Excel (exceljet.net); LibreOffice leaves it empty, so it cannot test that."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import XC, img, sheet, col, balance, uses  # noqa: E402
from make_excel_advanced_section2 import grid, one, fn, down, filled, table  # noqa: E402


# ---------- Key word cards and Remember sentences, as approved (22 Dec 2026) ----------
TWO_WAY = "=INDEX(B2:D4,MATCH(F1,A2:A4,0),MATCH(F2,B1:D1,0))"
T = {
    "MATCH": ("Finds a value in a list and gives its position.", '=MATCH("Cove",A2:A4,0)', "MATCH"),
    "Position": ("How far along the list a value is. The first one is 1.", "Cove is 2nd in A2:A4, so 2", None),
    "Match type": ("The last part of MATCH. 0 means an exact match.", '=MATCH("Cove",A2:A4,0)', "0"),
    "Nearest match": ("Finds the largest value that is not bigger than yours.", "=MATCH(12,G1:G3,1)", None),
    "Ascending order": ("Sorted from smallest to largest, or A to Z.", "0, 5, 20", None),
    "INDEX": ("Gives the value at a position in a range.", "=INDEX(B2:D4,2,3)", "INDEX"),
    "Row number": ("How many rows down the range to go.", "the 2 in =INDEX(B2:D4,2,3)", None),
    "Column number": ("How many columns across the range to go.", "the 3 in =INDEX(B2:D4,2,3)", None),
    "INDEX with MATCH": ("MATCH finds the position and INDEX gets the value there.", "=INDEX(A2:A4,MATCH(31,D2:D4,0))", "MATCH(31,D2:D4,0)"),
    "Left lookup": ("A lookup whose answer is to the left of the column you search.", "search D, answer from A", None),
    "Two-way lookup": ("Finds the cell where a row and a column meet.", TWO_WAY, None),
    "LOOKUP": ("Finds the nearest match in one list and gives the answer from another.", "=LOOKUP(12,G1:G3,H1:H3)", "LOOKUP"),
    "Result range": ("The cells LOOKUP takes its answer from.", "H1:H3", None),
    "TRANSPOSE": ("Turns rows into columns and columns into rows.", "=TRANSPOSE(A1:B4)", "TRANSPOSE"),
    "Spill": ("When one formula fills several cells.", "A1:B4 fills 2 rows and 4 columns", None),
    "#SPILL!": ("The error shown when something is in the way of the answers.", "#SPILL!", None),
    "Lookup direction": ("Whether you search down a column, across a row, or both.", "down, across, both", None),
}


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


REM = [None,
       "MATCH gives a position, not the value itself.",
       "Count from the first cell of the range, not from row 1 of the sheet.",
       "End with 0 for an exact match. If you leave it out, Excel looks for the nearest match.",
       "Match type 1 needs a list sorted from smallest to largest.",
       "Match type -1 needs a list sorted from largest to smallest. It finds the smallest value that is not less than yours.",
       "INDEX takes the row number first, then the column number.",
       "For a range with one column, INDEX needs only the row number.",
       "#REF! means the position is outside the range.",
       "The INDEX range and the MATCH range must start and end on the same rows.",
       "VLOOKUP cannot look to the left. INDEX with MATCH can.",
       "Lock both ranges with $ before you fill down.",
       "A two-way lookup uses two MATCH functions: the first finds the row, the second finds the column.",
       "Leave the headings out of the INDEX range, and start each MATCH range level with it.",
       "LOOKUP needs its search list sorted from smallest to largest.",
       "LOOKUP has no exact match setting. If the value is missing, it uses the next smaller one with no warning.",
       "If the value is smaller than everything in the list, LOOKUP shows #N/A.",
       "Type TRANSPOSE in one cell and leave enough empty cells for the answers.",
       "TRANSPOSE updates when the original table changes. Paste Special &gt; Transpose makes a separate copy.",
       "An empty cell in the original table shows as 0 after TRANSPOSE.",
       "For one exact answer, use XLOOKUP, or INDEX with MATCH if your Excel does not have XLOOKUP.",
       "For a row and a column together, use INDEX with two MATCH functions.",
       "For bands such as prices or grades, use a nearest match and a sorted list."]


def rem(*n):
    return [REM[k] for k in n]


# ---------- "In Excel" and "Exam tip" boxes ----------
FX = "Formulas > Function Library > Lookup & Reference > "
MATCH_BOX = {"path": FX + "MATCH", "note": "The box calls the three parts <strong>Lookup_value</strong>, <strong>Lookup_array</strong> and <strong>Match_type</strong>."}
INDEX_BOX = {"path": FX + "INDEX", "note": "Excel first asks which kind of INDEX you want. Choose <strong>array,row_num,column_num</strong> and click <strong>OK</strong>."}
LOOKUP_BOX = {"path": FX + "LOOKUP", "note": "Excel first asks which kind of LOOKUP you want. Choose <strong>lookup_value,lookup_vector,result_vector</strong> and click <strong>OK</strong>."}
TRANSPOSE_BOX = {"path": FX + "TRANSPOSE", "win": "Ctrl + Shift + Enter",
                 "note": "In Microsoft 365, just press <strong>Enter</strong>. You need the shortcut only in <strong>older Excel</strong> (2019 and earlier): select all the empty cells for the answer first, type the formula, then press the three keys together."}
PASTE_BOX = {"path": "Home > Paste > Transpose", "note": "Copy the table first, then click an empty cell. <strong>Transpose</strong> is also a tick box in <strong>Paste Special</strong>. The copy does not follow later changes to the table."}
XL_BOX = {"path": FX + "XLOOKUP", "note": "XLOOKUP is in Microsoft 365, and in Excel 2021 and later. INDEX and MATCH work in every version."}
EXAM_LOCK = {"exam": True, "title": "Exam tip: show that it copies", "note": "\u201cReplicate\u201d means that one formula is copied to every row. Without <strong>$</strong> on both ranges, the first answer is right and later ones may be wrong."}
EXAM_TWO = {"exam": True, "title": "Exam tip: build it in parts", "note": "Test each <strong>MATCH</strong> in an empty cell first. When both numbers are right, put them inside <strong>INDEX</strong>."}
EXAM_WHY = {"exam": True, "title": "Exam tip: give a reason", "note": "If you are asked why INDEX with MATCH is better than VLOOKUP, say what it can do: it can answer from a column on the <strong>left</strong>, and it still works when someone inserts a column."}

KW = {"fill": True, "adv": ["f4"]}
H = ["A1", "B1", "C1", "D1", "E1", "F1", "G1"]
FILL = " Fill it down to the last row."
BOATS = table(["Route", "Foot", "Bike", "Car"], [["Bay", "6", "9", "24"], ["Cove", "8", "12", "31"], ["Reef", "11", "15", "40"]])
BW = {"A": 76, "B": 64, "C": 64, "D": 64}


def side(heads, rows, at="D"):
    """A second small table beside the first one: headings and rows from column `at`, row 1."""
    c0 = "ABCDEFGHI".index(at)
    return {f"{'ABCDEFGHI'[c0 + c]}{r}": v for r, row in enumerate([heads] + rows, 1) for c, v in enumerate(row) if v}


# ---------- The exam workbook (all made up) ----------
ROOMS = [("Nadia", "Tomb", 14, 18, 21), ("Oscar", "Submarine", 16, 20, 24), ("Priya", "Wizard", 12, 17, 19), ("Liam", "Vault", 15, 19, 23)]
DAYTYPES = ["Weekday", "Weekend", "Holiday"]
BANDS = [(2, 0), (4, 0.05), (6, 0.1)]
BOOK = [("E1", "Vault", "Weekend", 4), ("E2", "Tomb", "Holiday", 2), ("E3", "Attic", "Weekday", 5), ("E4", "Wizard", "Weekday", 7), ("E5", "Submarine", "Weekend", 3), ("E6", "Tomb", "Weekday", 6)]
B1, BN = 15, 14 + len(BOOK)          # first and last booking row
PT = BN + 3                          # where the turned table starts
NO = "No such room"
E_HEADS = {"A1": "Escape Room Bookings", "A3": "Host", "B3": "Room", "C3": DAYTYPES[0], "D3": DAYTYPES[1], "E3": DAYTYPES[2], "A9": "People from", "B9": "Discount",
           "A14": "Booking", "B14": "Room", "C14": "Day type", "D14": "People", "E14": "Price each", "F14": "Discount", "G14": "Host"}
E_FX = {"E": f'=IFERROR(INDEX($C$4:$E$7,MATCH(B{{r}},$B$4:$B$7,0),MATCH(C{{r}},$C$3:$E$3,0)),"{NO}")', "F": "=LOOKUP(D{r},$A$10:$A$12,$B$10:$B$12)",
        "G": f'=IFERROR(INDEX($A$4:$A$7,MATCH(B{{r}},$B$4:$B$7,0)),"{NO}")'}
E_TURN = "=TRANSPOSE(B3:E7)"
PRICE = [next((x[2 + DAYTYPES.index(d)] for x in ROOMS if x[1] == room), NO) for _, room, d, _ in BOOK]
DISC = [max(v for n, v in BANDS if n <= people) for *_, people in BOOK]
HOST = [next((x[0] for x in ROOMS if x[1] == room), NO) for _, room, _, _ in BOOK]
TURNED = [list(x) for x in zip(*([["Room", *DAYTYPES]] + [list(x[1:]) for x in ROOMS]))]


def rooms(part1=False, part2=False, last=True):
    """The Escape Room Bookings cells. part1, part2: with the formulas of each part. last: with the parts that only part 2 uses."""
    cells = {k: v for k, v in E_HEADS.items() if last or k != "G14"}
    for r, row in enumerate(ROOMS, 4):
        cells |= {f"{c}{r}": str(v) for c, v in zip("ABCDE", row)}
    for r, (n, v) in enumerate(BANDS, 10):
        cells |= {f"A{r}": str(n), f"B{r}": str(v)}
    for r, row in enumerate(BOOK, B1):
        cells |= {f"{c}{r}": str(v) for c, v in zip("ABCD", row)}
    if last:
        cells[f"A{PT - 1}"] = "Poster"
    if part1:
        cells |= filled("E", E_FX["E"], B1, BN) | filled("F", E_FX["F"], B1, BN)
    if part2:
        cells |= filled("G", E_FX["G"], B1, BN) | {f"A{PT}": E_TURN}
    return cells


E_BOLD = [*E_HEADS, f"A{PT - 1}"]
E_W = {"A": 100, "B": 92, "C": 84, "D": 84, "E": 108, "F": 78, "G": 108}
E_FMT = {k: {"nf": "percent", "dp": 0} for k in col("B", 10, 12) + col("F", B1, BN)}


def lessons():
    out = []

    # ---------- Lesson 1: MATCH, exact ----------
    race = ["Yara", "Milo", "Tess", "Omar", "Jude", "Lena"]
    out.append({
        "id": "match-find-the-position", "title": "MATCH: Find the Position",
        "summary": "Find out where a value is in a list, going down a column or across a row.",
        "steps": [
            {"type": "learn", "title": "Where is it in the list?",
             "html": "<p>This table shows boat prices. You know the route is <strong>Cove</strong>, and you want to know where it is in the list.</p><!--term--><!--term-->"
                     "<p>In <strong>B6</strong>, type <strong>=MATCH(\"Cove\",A2:A4,0)</strong>.</p>",
             "terms": [term("MATCH"), term("Position")],
             "image": img("match-position", "The formula =MATCH(\"Cove\",A2:A4,0) looks down A2:A4. Bay is 1, Cove is 2 and Reef is 3, so the answer is 2, even though Cove is in row 3 of the sheet"),
             "sheet": sheet(BOATS | {"A6": "Position"}, 4, 7, bold=H[:4] + ["A6"], widths=BW, target=["B6"], **KW),
             "excel": MATCH_BOX,
             "after": "<p>The answer is <strong>2</strong>. Cove is in row 3 of the sheet, but it is the second cell of A2:A4.</p>",
             "cheat": [{"code": '=MATCH("Cove",A2:A4,0)', "say": "The position of Cove in the list"}],
             "remember": rem(1, 2)},
            {"type": "learn", "title": "Do not forget the 0",
             "html": "<p>Abe is in this list, but the formula in <strong>D2</strong> cannot find him. The last part is missing.</p><!--term-->"
                     "<p>Change <strong>D2</strong> to <strong>=MATCH(C2,A2:A6,0)</strong>.</p>",
             "terms": [term("Match type")],
             "sheet": sheet(table(["Queue"], [["Sol"], ["Kit"], ["Bea"], ["Tia"], ["Abe"]]) | side(["Find", "Place"], [["Abe", "=MATCH(C2,A2:A6)"]], "C"), 4, 7, bold=["A1", "C1", "D1"], widths=BW, open=["D2"], target=["D2"], **KW),
             "after": "<p>Now it shows <strong>5</strong>. Without the 0, Excel expects a sorted list, and this list is not sorted.</p>",
             "remember": rem(3)},
            {"type": "quiz", "title": "Predict the result", "ask": 'A5:A9 holds Red, Blue, Green, Pink and Blue. What does =MATCH("Blue",A5:A9,0) show?',
             "options": ["2", "6", "5", "Blue"], "answer": 0, "explain": "Blue is the second cell of A5:A9. There are two Blues, and MATCH stops at the first one."},
            {"type": "learn", "title": "Across a row, and not found",
             "html": "<p>MATCH can search one row too. If the value is not there, it shows <strong>#N/A</strong>.</p>"
                     "<ol><li>In <strong>B6</strong>, type <strong>=MATCH(\"Car\",B1:D1,0)</strong>.</li><li>In <strong>B7</strong>, type <strong>=MATCH(\"Van\",B1:D1,0)</strong>.</li></ol>",
             "sheet": sheet(BOATS | {"A6": "Car", "A7": "Van"}, 4, 8, bold=H[:4] + ["A6", "A7"], widths=BW, target=["B6", "B7"], **KW),
             "after": "<p>Car is the <strong>third</strong> cell of B1:D1. There is no Van, so B7 shows <strong>#N/A</strong>. Capital letters do not matter: \u201ccar\u201d finds Car.</p>",
             "cheat": [{"code": '=MATCH("Car",B1:D1,0)', "say": "The position in a row of headings"}]},
            {"type": "fill", "ask": "Column C holds product codes, from C2 to C40. Find the position of the code in F1.",
             "code": ["=[[MATCH]]([[F1]],[[C2:C40]],[[0]])"], "extra": ["INDEX", "C1:C40", "2"],
             "explain": "Give the value, then the list, then 0 for an exact match."},
            {"type": "code", "title": "Your turn: the finish line",
             "html": "<p>Column A shows the runners in the order they finished. In <strong>D2:D4</strong>, use <strong>MATCH</strong> to show the place of each runner in column C. Lock the list, so that you can copy the formula down.</p>",
             "sheet": sheet(table(["Finished"], [[n] for n in race]) | side(["Runner", "Place"], [["Omar"], ["Yara"], ["Lena"]], "C"), 4, 8, bold=["A1", "C1", "D1"], widths=BW | {"A": 88, "C": 76}, target=col("D", 2, 4), **KW),
             "hint": "Search for C2 in $A$2:$A$7. End with 0.",
             "checks": [fn("D2", "MATCH"), uses("D2", "$A$2", "$A$7"), grid("D2:D4", one([4, 1, 6]))],
             "solution": down("D", "=MATCH(C{r},$A$2:$A$7,0)", 2, 4)},
            {"type": "code", "title": "Find the mistake: one place too many",
             "html": "<p>Film 1 in the chart is Orbit, but <strong>E2</strong> says that Orbit is number 2. Every answer is one too big. Fix <strong>E2:E4</strong>.</p>",
             "sheet": sheet(table(["Chart"], [["Orbit"], ["Rainfall"], ["The Kite"], ["Low Tide"]]) | side(["Film", "Number"], [["Orbit"], ["Low Tide"], ["Rainfall"]], "D") | filled("E", "=MATCH(D{r},$A$1:$A$5,0)", 2, 4), 5, 6, bold=["A1", "D1", "E1"],
                            widths={"A": 88, "B": 40, "C": 40, "D": 88, "E": 76}, open=col("E", 2, 4), target=col("E", 2, 4), **KW),
             "hint": "The range starts at the heading. Which cell holds the first film?",
             "checks": [fn("E2", "MATCH"), grid("E2:E4", one([1, 4, 2]))],
             "solution": down("E", "=MATCH(D{r},$A$2:$A$5,0)", 2, 4)},
        ]})

    # ---------- Lesson 2: MATCH, nearest ----------
    out.append({
        "id": "match-nearest-value", "title": "MATCH: The Nearest Value",
        "summary": "Use match types 1 and -1 to find the right band when the exact number is not in the list.",
        "steps": [
            {"type": "learn", "title": "Between two numbers",
             "html": "<p>A shop packs an order in box 1 from <strong>0</strong> kg, box 2 from <strong>5</strong> kg and box 3 from <strong>20</strong> kg. An order of 12 kg is not in the list, so you need the nearest number below it.</p><!--term--><!--term-->"
                     "<p>In <strong>D2</strong>, type <strong>=MATCH(C2,$A$2:$A$4,1)</strong>." + FILL + "</p>",
             "terms": [term("Nearest match"), term("Ascending order")],
             "image": img("match-nearest", "A number line with bands that start at 0, 5 and 20. The value 12 is between 5 and 20. The largest value that is not bigger than 12 is 5, which is in position 2"),
             "sheet": sheet(table(["From (kg)"], [["0"], ["5"], ["20"]]) | side(["Order (kg)", "Box"], [["12"], ["3"], ["26"]], "C"), 4, 5, bold=["A1", "C1", "D1"], widths={"A": 92, "B": 36, "C": 96, "D": 64}, target=col("D", 2, 4), **KW),
             "after": "<p>The boxes are <strong>2</strong>, <strong>1</strong> and <strong>3</strong>. For 12, the largest number that is not bigger is 5.</p>",
             "cheat": [{"code": "=MATCH(C2,$A$2:$A$4,1)", "say": "The nearest value that is not bigger, in a list sorted up"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "A2:A5 holds 0, 10, 20 and 50. What does =MATCH(20,A2:A5,1) show?",
             "options": ["3", "2", "20", "4"], "answer": 0, "explain": "20 is in the list, in position 3. A value on the edge belongs to the band that starts there."},
            {"type": "learn", "title": "Sort the list first",
             "html": "<p>This list goes from large to small. For 12, the answer should be the row with 5, but MATCH gives position 3, the row with 0.</p>"
                     "<p>Type the numbers in the right order: <strong>0</strong> in A2, <strong>5</strong> in A3 and <strong>20</strong> in A4.</p>",
             "sheet": sheet(table(["From (kg)"], [["20"], ["5"], ["0"]]) | side(["Order (kg)", "Position"], [["12", "=MATCH(C2,A2:A4,1)"]], "C"), 4, 5, bold=["A1", "C1", "D1"], widths={"A": 92, "B": 36, "C": 96, "D": 84}, open=col("A", 2, 4), target=col("A", 2, 4), **KW),
             "after": "<p>Now D2 shows <strong>2</strong>, and 5 is in position 2. In a list in the wrong order, Excel gives no warning. The answer is just wrong.</p>",
             "remember": rem(4)},
            {"type": "learn", "title": "The next one up",
             "html": "<p>Sometimes you need the nearest value <strong>above</strong>. A group of 33 needs a coach with at least 33 seats. The coaches are sorted from largest to smallest.</p>"
                     "<p>In <strong>D2</strong>, type <strong>=MATCH(C2,$A$2:$A$5,-1)</strong>." + FILL + "</p>",
             "sheet": sheet(table(["Seats"], [["60"], ["48"], ["35"], ["16"]]) | side(["Group", "Position"], [["33"], ["48"], ["12"]], "C"), 4, 6, bold=["A1", "C1", "D1"], widths={"A": 72, "B": 36, "C": 72, "D": 84}, target=col("D", 2, 4), **KW),
             "after": "<p>33 people get the coach in position <strong>3</strong>, with 35 seats. The group of 48 fits exactly, and 12 people get the smallest coach.</p>",
             "cheat": [{"code": "=MATCH(C2,$A$2:$A$5,-1)", "say": "The nearest value that is not smaller, in a list sorted down"}],
             "remember": rem(5)},
            {"type": "quiz", "ask": "A2:A5 holds 60, 45, 30 and 15. You want the smallest number that is at least 40. Which formula finds its position?",
             "options": ["=MATCH(40,A2:A5,-1)", "=MATCH(40,A2:A5,1)", "=MATCH(40,A2:A5,0)", "=MATCH(-1,A2:A5,40)"], "answer": 0, "explain": "The list is sorted from largest to smallest, and you want a value that is not less than 40. That is match type -1."},
            {"type": "fill", "ask": "Choose the match type for each job.",
             "code": ["Find the exact name: =MATCH(D2,A2:A9,[[0]])", "Find the price band, list sorted up: =MATCH(D2,B2:B9,[[1]])", "Find a big enough box, list sorted down: =MATCH(D2,C2:C9,[[-1]])"], "extra": ["2"],
             "explain": "0 is exact. 1 finds the nearest value below or equal. -1 finds the nearest value above or equal."},
            {"type": "code", "title": "Your turn: delivery zones",
             "html": "<p>A pizza shop has four delivery zones. Column A shows the distance in km where each zone starts, so zone 1 starts at 0 km.</p><p>In <strong>D2:D6</strong>, use <strong>MATCH</strong> to show the zone number for each distance.</p>",
             "sheet": sheet(table(["From (km)"], [["0"], ["3"], ["8"], ["15"]]) | side(["Distance", "Zone"], [["5.5"], ["3"], ["1.2"], ["21"], ["14.9"]], "C"), 4, 7, bold=["A1", "C1", "D1"], widths={"A": 92, "B": 36, "C": 84, "D": 64}, target=col("D", 2, 6), **KW),
             "hint": "The list is sorted from smallest to largest, so use match type 1. Lock $A$2:$A$5.",
             "checks": [fn("D2", "MATCH"), uses("D2", "$A$2", "$A$5"), grid("D2:D6", one([2, 2, 1, 4, 3]))],
             "solution": down("D", "=MATCH(C{r},$A$2:$A$5,1)", 2, 6)},
            {"type": "code", "title": "Find the mistake: no level found",
             "html": "<p>A game has levels that start at 0, 100, 250 and 600 points. Only Ravi gets a level. Fix <strong>E2:E4</strong>.</p>",
             "sheet": sheet(table(["From"], [["0"], ["100"], ["250"], ["600"]]) | side(["Player", "Points", "Level"], [["Ravi", "250"], ["Sara", "415"], ["Theo", "80"]], "C") | filled("E", "=MATCH(D{r},$A$2:$A$5,0)", 2, 4), 5, 6, bold=["A1", "C1", "D1", "E1"],
                            widths={"A": 64, "B": 32, "C": 72, "D": 72, "E": 72}, open=col("E", 2, 4), target=col("E", 2, 4), **KW),
             "hint": "415 is not in the list, so an exact match cannot find it. Change the last number.",
             "checks": [fn("E2", "MATCH"), grid("E2:E4", one([3, 3, 1]))],
             "solution": down("E", "=MATCH(D{r},$A$2:$A$5,1)", 2, 4)},
        ]})

    # ---------- Lesson 3: INDEX ----------
    out.append({
        "id": "index-value-by-position", "title": "INDEX: Get a Value by Position",
        "summary": "Give INDEX a row number and a column number, and it brings back the value in that place.",
        "steps": [
            {"type": "learn", "title": "Down, then across",
             "html": "<p>MATCH turns a value into a position. INDEX does the opposite job: it turns a position into a value.</p><!--term--><!--term--><!--term-->"
                     "<p>In <strong>B6</strong>, type <strong>=INDEX(B2:D4,2,3)</strong>.</p>",
             "terms": [term("INDEX"), term("Row number"), term("Column number")],
             "image": img("index-down-across", "The formula =INDEX(B2:D4,2,3). Inside the range B2:D4, go to the second row and the third column. The cell there is D3 and it holds 31"),
             "sheet": sheet(BOATS | {"A6": "Price"}, 4, 7, bold=H[:4] + ["A6"], widths=BW, target=["B6"], **KW),
             "excel": INDEX_BOX,
             "after": "<p>The answer is <strong>31</strong>. Count inside the range: B2:D4 starts at B2, so its second row is row 3 and its third column is column D.</p>",
             "cheat": [{"code": "=INDEX(B2:D4,2,3)", "say": "Row 2, column 3 of the range"}],
             "remember": rem(6)},
            {"type": "quiz", "title": "Predict the result", "ask": "B2:D2 holds 5, 6 and 7. B3:D3 holds 8, 9 and 10. What does =INDEX(B2:D3,2,1) show?",
             "options": ["8", "6", "9", "5"], "answer": 0, "explain": "Go to the second row first: 8, 9, 10. The first column of that row holds 8."},
            {"type": "learn", "title": "One column, one number",
             "html": "<p>A list has only one column, so you can leave the column number out. Here the position is in a cell.</p>"
                     "<ol><li>In <strong>D2</strong>, type <strong>=INDEX(A2:A7,C2)</strong>.</li><li>Change <strong>C2</strong> to another number from 1 to 6.</li></ol>",
             "sheet": sheet(table(["Ticket holder"], [["Aziz"], ["Bruna"], ["Chloe"], ["Dan"], ["Esra"], ["Finn"]]) | side(["Draw", "Winner"], [["4"]], "C"), 4, 8, bold=["A1", "C1", "D1"], widths={"A": 112, "B": 36, "C": 64, "D": 84}, open=["C2"], target=["D2", "C2"], **KW),
             "after": "<p>With 4, the winner is <strong>Dan</strong>. A new number gives a new winner at once.</p>",
             "cheat": [{"code": "=INDEX(A2:A7,C2)", "say": "The value at the position in C2"}],
             "remember": rem(7)},
            {"type": "learn", "title": "Outside the range",
             "html": "<p>This list has four names, but <strong>C2</strong> asks for number 6.</p><p>Change <strong>C2</strong> to <strong>4</strong>.</p>",
             "sheet": sheet(table(["Name"], [["Gita"], ["Hans"], ["Iris"], ["Joon"]]) | side(["Number", "Name"], [["6", "=INDEX(A2:A5,C2)"]], "C"), 4, 6, bold=["A1", "C1", "D1"], widths={"A": 84, "B": 36, "C": 76, "D": 84}, open=["C2"], target=["C2"], **KW),
             "after": "<p>Now it shows <strong>Joon</strong>. If you see #REF!, make the number smaller or the range bigger.</p>",
             "remember": rem(8)},
            {"type": "quiz", "ask": "What does =INDEX(A2:A9,9) show?",
             "options": ["#REF!", "The value in A9", "0", "#N/A"], "answer": 0, "explain": "A2:A9 has only eight cells. The value in A9 is in position 8, so position 9 is outside the range."},
            {"type": "fill", "ask": "Get the value in the 5th row and the 2nd column of B3:F20.",
             "code": ["=[[INDEX]]([[B3:F20]],[[5]],[[2]])"], "extra": ["MATCH", "A1:F20", "7"],
             "explain": "Range, row number, column number. Count from B3, the first cell of the range."},
            {"type": "code", "title": "Your turn: the school timetable",
             "html": "<p>The grid <strong>B2:D5</strong> shows four lessons on three days. Each row of the small table asks for one lesson by its row and column number.</p><p>In <strong>H2:H4</strong>, use <strong>INDEX</strong> to show the subject.</p>",
             "sheet": sheet(table(["Lesson", "Mon", "Tue", "Wed"], [["1", "Maths", "Art", "Music"], ["2", "Biology", "History", "Maths"], ["3", "French", "ICT", "PE"], ["4", "Drama", "Physics", "French"]]) | side(["Row", "Column", "Subject"], [["3", "2"], ["1", "3"], ["4", "1"]], "F"), 8, 6,
                            bold=["A1", "B1", "C1", "D1", "F1", "G1", "H1"], widths={"A": 68, "B": 72, "C": 72, "D": 72, "E": 24, "F": 52, "G": 76, "H": 80}, target=col("H", 2, 4), **KW),
             "hint": "Lock the grid: $B$2:$D$5. Then give the row number from F and the column number from G.",
             "checks": [fn("H2", "INDEX"), uses("H2", "$B$2", "$D$5"), grid("H2:H4", one(["ICT", "Music", "Drama"]))],
             "solution": down("H", "=INDEX($B$2:$D$5,F{r},G{r})", 2, 4)},
            {"type": "code", "title": "Find the mistake: the wrong seat",
             "html": "<p>Column F asks for a <strong>row</strong> and column G asks for a <strong>seat</strong> in a small theatre. The names in <strong>H2:H3</strong> are wrong. Fix the formulas.</p>",
             "sheet": sheet(table(["Row", "Seat 1", "Seat 2", "Seat 3"], [["1", "Kofi", "Lucy", "Mina"], ["2", "Nour", "Otis", "Pia"], ["3", "Quim", "Rae", "Sami"]]) | side(["Row", "Seat", "Name"], [["1", "3"], ["3", "2"]], "F") | filled("H", "=INDEX($B$2:$D$4,G{r},F{r})", 2, 3), 8, 5,
                            bold=["A1", "B1", "C1", "D1", "F1", "G1", "H1"], widths={"A": 52, "B": 68, "C": 68, "D": 68, "E": 24, "F": 52, "G": 56, "H": 76}, open=["H2", "H3"], target=["H2", "H3"], **KW),
             "hint": "Which number must come first in INDEX: the row or the column?",
             "checks": [fn("H2", "INDEX"), grid("H2:H3", one(["Mina", "Rae"]))],
             "solution": down("H", "=INDEX($B$2:$D$4,F{r},G{r})", 2, 3)},
        ]})

    # ---------- Lesson 4: INDEX with MATCH ----------
    club = table(["Name", "Town", "Card"], [["Amal", "Ely", "4417"], ["Boris", "Bath", "2096"], ["Carla", "Ely", "5530"], ["Dilip", "York", "3182"]])
    cw = {"A": 72, "B": 64, "C": 64, "D": 24, "E": 72, "F": 80, "G": 80}
    out.append({
        "id": "index-with-match", "title": "INDEX with MATCH",
        "summary": "Join the two functions to make a lookup that can answer from any column, even one on the left.",
        "steps": [
            {"type": "learn", "title": "Two steps first",
             "html": "<p>A club wants to know who owns a card. The card numbers are in column C, and the names are to the <strong>left</strong>, in column A.</p>"
                     "<ol><li>In <strong>F2</strong>, type <strong>=MATCH(E2,C2:C5,0)</strong> to find the position of the card.</li><li>In <strong>G2</strong>, type <strong>=INDEX(A2:A5,F2)</strong> to get the name in that position.</li></ol>",
             "sheet": sheet(club | side(["Card", "Position", "Name"], [["5530"]], "E"), 7, 6, bold=H[:3] + ["E1", "F1", "G1"], widths=cw, target=["F2", "G2"], **KW),
             "after": "<p>The card is in position <strong>3</strong>, and the third name is <strong>Carla</strong>.</p>"},
            {"type": "learn", "title": "Now in one formula",
             "html": "<p>Put MATCH where the row number goes. You do not need the extra column.</p><!--term--><!--term-->"
                     "<p>In <strong>F2</strong>, type <strong>=INDEX(A2:A5,MATCH(E2,C2:C5,0))</strong>.</p>",
             "terms": [term("INDEX with MATCH"), term("Left lookup")],
             "image": img("index-match-left", "MATCH searches the Card column for 5530 and finds it in position 3. INDEX then takes the third value of the Name column, which is Carla. The answer is to the left of the search column"),
             "sheet": sheet(club | side(["Card", "Name"], [["5530"]], "E"), 6, 6, bold=H[:3] + ["E1", "F1"], widths=cw, target=["F2"], **KW),
             "excel": EXAM_WHY,
             "after": "<p>Excel works out MATCH first and gets 3. Then INDEX takes the third name, <strong>Carla</strong>.</p>",
             "cheat": [{"code": "=INDEX(A2:A5,MATCH(E2,C2:C5,0))", "say": "Search column C, answer from column A"}],
             "remember": rem(10)},
            {"type": "learn", "title": "Lock both ranges",
             "html": "<p>This formula was filled down without $. The ranges moved, so the last cell shows an error.</p>"
                     "<p>Change <strong>F2</strong> to <strong>=INDEX($A$2:$A$5,MATCH(E2,$C$2:$C$5,0))</strong>." + FILL + "</p>",
             "sheet": sheet(club | side(["Card", "Name"], [["3182"], ["5530"], ["4417"]], "E") | {f"F{r}": f"=INDEX(A{r}:A{r + 3},MATCH(E{r},C{r}:C{r + 3},0))" for r in (2, 3, 4)}, 6, 6,
                            bold=H[:3] + ["E1", "F1"], widths=cw, open=col("F", 2, 4), target=col("F", 2, 4), **KW),
             "after": "<p>Now all three names are right. <strong>E2</strong> has no $, because each row looks up its own card.</p>",
             "excel": EXAM_LOCK, "remember": rem(11)},
            {"type": "learn", "title": "Keep the ranges level",
             "html": "<p>Card 2096 belongs to Boris, but <strong>F2</strong> shows Carla. The MATCH range starts at the heading in row 1, and the INDEX range starts in row 2.</p>"
                     "<p>In <strong>F2</strong>, change <strong>C1:C5</strong> to <strong>C2:C5</strong>.</p>",
             "sheet": sheet(club | side(["Card", "Name"], [["2096", "=INDEX(A2:A5,MATCH(E2,C1:C5,0))"]], "E"), 6, 6, bold=H[:3] + ["E1", "F1"], widths=cw, open=["F2"], target=["F2"], **KW),
             "after": "<p>Now it shows <strong>Boris</strong>. There was no error message before, so always check one answer by eye.</p>",
             "remember": rem(9)},
            {"type": "quiz", "ask": "Emails are in A2:A50 and student numbers are in D2:D50. Which formula finds the email for the number in G1?",
             "options": ["=INDEX(A2:A50,MATCH(G1,D2:D50,0))", "=INDEX(D2:D50,MATCH(G1,A2:A50,0))", "=MATCH(A2:A50,INDEX(G1,D2:D50,0))", "=VLOOKUP(G1,A2:D50,1,FALSE)"], "answer": 0, "explain": "INDEX gets the column with the answers. MATCH gets the column to search. VLOOKUP would search the emails for the number."},
            {"type": "fill", "ask": "Countries are in A2:A30 and capitals are in B2:B30. Find the country for the capital in E2, in a formula you can fill down.",
             "code": ["=INDEX([[$A$2:$A$30]],[[MATCH]](E2,[[$B$2:$B$30]],[[0]]))"], "extra": ["LOOKUP", "A2:A30", "1"],
             "explain": "The answers come from the countries. Search the capitals, and lock both ranges."},
            {"type": "code", "title": "Your turn: the lost property desk",
             "html": "<p>Each item in the store has a tag. In <strong>G2:G4</strong>, use <strong>INDEX</strong> with <strong>MATCH</strong> to show the <strong>item</strong> for each tag in column F. Lock both ranges.</p>",
             "sheet": sheet(table(["Item", "Found on", "Colour", "Tag"], [["Umbrella", "Bus 9", "Blue", "T81"], ["Scarf", "Tram 2", "Red", "T35"], ["Phone", "Bus 4", "Black", "T62"], ["Glove", "Bus 9", "Green", "T19"], ["Wallet", "Tram 1", "Brown", "T77"]]) | side(["Tag", "Item"], [["T19"], ["T81"], ["T62"]], "F"), 7, 7,
                            bold=H[:4] + ["F1", "G1"], widths={"A": 84, "B": 80, "C": 68, "D": 56, "E": 24, "F": 56, "G": 88}, target=col("G", 2, 4), **KW),
             "hint": "The answers are in $A$2:$A$6. The tags are in $D$2:$D$6.",
             "checks": [fn("G2", "INDEX"), fn("G2", "MATCH"), uses("G2", "$A$2", "$D$2"), grid("G2:G4", one(["Glove", "Umbrella", "Phone"]))],
             "solution": down("G", "=INDEX($A$2:$A$6,MATCH(F{r},$D$2:$D$6,0))", 2, 4)},
            {"type": "code", "title": "Find the mistake: the wrong teacher",
             "html": "<p>Column F should show the teacher of each room in column E. Some of the answers are wrong. Fix <strong>F2:F4</strong>.</p>",
             "sheet": sheet(table(["Teacher", "Subject", "Room"], [["Ms Reed", "Art", "R7"], ["Mr Sousa", "Maths", "R2"], ["Mrs Tan", "ICT", "R9"], ["Mr Udo", "Music", "R4"]]) | side(["Room", "Teacher"], [["R4"], ["R7"], ["R9"]], "E") | filled("F", "=INDEX($A$2:$A$5,MATCH(E{r},$C$2:$C$5))", 2, 4), 6, 6,
                            bold=H[:3] + ["E1", "F1"], widths={"A": 88, "B": 72, "C": 60, "D": 24, "E": 60, "F": 96}, open=col("F", 2, 4), target=col("F", 2, 4), **KW),
             "hint": "The rooms are not sorted. What must MATCH end with?",
             "checks": [fn("F2", "INDEX"), fn("F2", "MATCH"), grid("F2:F4", one(["Mr Udo", "Ms Reed", "Mrs Tan"]))],
             "solution": down("F", "=INDEX($A$2:$A$5,MATCH(E{r},$C$2:$C$5,0))", 2, 4)},
        ]})

    # ---------- Lesson 5: two-way lookup ----------
    ask = {"E1": "Route", "F1": "Cove", "E2": "Ticket", "F2": "Car", "E3": "Price"}
    aw = BW | {"E": 68, "F": 68}
    two = '=INDEX($B$2:$D$4,MATCH(F{r},$A$2:$A$4,0),MATCH(G{r},$B$1:$D$1,0))'
    out.append({
        "id": "two-way-lookup", "title": "Two-Way Lookup",
        "summary": "Find the cell where a row and a column meet, such as the price for one route and one ticket.",
        "steps": [
            {"type": "learn", "title": "Where they meet",
             "html": "<p>The price depends on the route <strong>and</strong> the ticket. You need one MATCH for the row and another for the column.</p><!--term-->"
                     f"<ol><li>In <strong>F3</strong>, type <strong>{TWO_WAY}</strong>.</li><li>Change <strong>F1</strong> to <strong>Reef</strong> and <strong>F2</strong> to <strong>Bike</strong>.</li></ol>",
             "terms": [term("Two-way lookup")],
             "image": img("two-way-lookup", "The first MATCH finds Cove in row 2 of the range. The second MATCH finds Car in column 3. INDEX takes the value where they meet, which is 31"),
             "sheet": sheet(BOATS | ask, 6, 5, bold=H[:4] + ["E1", "E2", "E3"], widths=aw, open=["F1", "F2"], target=["F3", "F1", "F2"], **KW),
             "excel": EXAM_TWO,
             "after": "<p>Cove by Car costs <strong>31</strong>, and Reef by Bike costs <strong>15</strong>. Excel works out both MATCH functions first, then INDEX goes down and across.</p>",
             "cheat": [{"code": TWO_WAY, "say": "Two-way lookup: the row first, then the column"}],
             "remember": rem(12)},
            {"type": "learn", "title": "Leave the headings out",
             "html": "<p>Here the INDEX range is <strong>A1:D4</strong>, with the headings in it. Cove by Car should cost 31, but <strong>F3</strong> shows 9, the price for Bay by Bike.</p>"
                     "<p>In <strong>F3</strong>, change <strong>A1:D4</strong> to <strong>B2:D4</strong>.</p>",
             "sheet": sheet(BOATS | ask | {"F3": TWO_WAY.replace("B2:D4", "A1:D4", 1)}, 6, 5, bold=H[:4] + ["E1", "E2", "E3"], widths=aw, open=["F3"], target=["F3"], **KW),
             "after": "<p>Now it shows <strong>31</strong>. A2:A4 starts in row 2, and B1:D1 starts in column B. The INDEX range must start there too, at B2.</p>",
             "remember": rem(13)},
            {"type": "quiz", "ask": "Marks are in B2:F30. Names are in A2:A30 and subjects are in B1:F1. Which formula finds the mark for the name in H1 and the subject in H2?",
             "options": ["=INDEX(B2:F30,MATCH(H1,A2:A30,0),MATCH(H2,B1:F1,0))", "=INDEX(B2:F30,MATCH(H2,B1:F1,0),MATCH(H1,A2:A30,0))", "=INDEX(A1:F30,MATCH(H1,A2:A30,0),MATCH(H2,B1:F1,0))", "=MATCH(B2:F30,INDEX(H1,A2:A30,0),INDEX(H2,B1:F1,0))"], "answer": 0,
             "explain": "The names give the row, so they come first. The subjects give the column. The INDEX range holds only the marks."},
            {"type": "learn", "title": "A list of questions",
             "html": "<p>With $ signs, one formula can answer a whole list.</p>"
                     f"<p>In <strong>H2</strong>, type <strong>{two.replace('{r}', '2')}</strong>." + FILL + "</p>",
             "sheet": sheet(BOATS | side(["Route", "Ticket", "Price"], [["Bay", "Car"], ["Reef", "Foot"], ["Cove", "Bike"]], "F"), 8, 5, bold=H[:4] + ["F1", "G1", "H1"], widths=BW | {"E": 24, "F": 64, "G": 64, "H": 64}, target=col("H", 2, 4), **KW),
             "after": "<p>The prices are <strong>24</strong>, <strong>11</strong> and <strong>12</strong>. All three ranges are locked. Only F2 and G2 change from row to row.</p>"},
            {"type": "fill", "ask": "Cities are in A2:A9, months are in B1:M1 and rainfall is in B2:M9. Find the rain for the city in P1 and the month in P2.",
             "code": ["=INDEX([[B2:M9]],MATCH([[P1]],[[A2:A9]],0),MATCH([[P2]],[[B1:M1]],0))"], "extra": ["A1:M9", "A1:A9"],
             "explain": "The city gives the row and the month gives the column. The rainfall range has no headings in it."},
            {"type": "code", "title": "Your turn: the print shop",
             "html": "<p>The price of a photo depends on its <strong>size</strong> and its <strong>finish</strong>. In <strong>H2:H5</strong>, use a two-way lookup to show the price for each order. Lock the ranges.</p>",
             "sheet": sheet(table(["Size", "Matt", "Gloss", "Canvas"], [["Small", "2", "3", "9"], ["Medium", "4", "6", "15"], ["Large", "7", "10", "22"], ["Poster", "12", "16", "38"]]) | side(["Size", "Finish", "Price"], [["Large", "Gloss"], ["Small", "Canvas"], ["Poster", "Matt"], ["Medium", "Gloss"]], "F"), 8, 6,
                            bold=H[:4] + ["F1", "G1", "H1"], widths={"A": 72, "B": 56, "C": 60, "D": 68, "E": 24, "F": 76, "G": 72, "H": 60}, target=col("H", 2, 5), **KW),
             "hint": "The prices are in $B$2:$D$5. Find the size in $A$2:$A$5 first, then the finish in $B$1:$D$1.",
             "checks": [fn("H2", "INDEX"), fn("H2", "MATCH"), uses("H2", "$B$2", "$D$5"), grid("H2:H5", one([10, 9, 12, 6]))],
             "solution": down("H", "=INDEX($B$2:$D$5,MATCH(F{r},$A$2:$A$5,0),MATCH(G{r},$B$1:$D$1,0))", 2, 5)},
            {"type": "code", "title": "Find the mistake: the cold weekend",
             "html": "<p><strong>G3</strong> should show the temperature for the town in G1 and the day in G2, but it shows an error. Fix the formula.</p>",
             "sheet": sheet(table(["Town", "Fri", "Sat", "Sun"], [["Hilltop", "4", "1", "2"], ["Marsh", "7", "5", "6"], ["Quay", "9", "8", "11"]]) | {"F1": "Town", "G1": "Quay", "F2": "Day", "G2": "Sat", "F3": "Degrees", "G3": "=INDEX(B2:D4,MATCH(G2,A2:A4,0),MATCH(G1,B1:D1,0))"}, 7, 5,
                            bold=H[:4] + ["F1", "F2", "F3"], widths={"A": 72, "B": 52, "C": 52, "D": 52, "E": 24, "F": 80, "G": 68}, open=["G3"], target=["G3"], **KW),
             "hint": "The first MATCH looks for the day in the list of towns.",
             "checks": [fn("G3", "INDEX"), fn("G3", "MATCH"), val("G3", 8, formula=True)],
             "solution": ["G3: =INDEX(B2:D4,MATCH(G1,A2:A4,0),MATCH(G2,B1:D1,0))"]},
        ]})

    # ---------- Lesson 6: LOOKUP ----------
    fruit = table(["Fruit", "Price"], [["Apple", "2"], ["Banana", "1"], ["Grape", "4"], ["Mango", "3"]])
    out.append({
        "id": "lookup-nearest-match", "title": "LOOKUP",
        "summary": "Use one short function for bands such as discounts and grades, and learn when not to trust it.",
        "steps": [
            {"type": "learn", "title": "One list to search, one to answer",
             "html": "<p>A shop gives a bigger discount when you buy more. The number you buy is almost never in the list, so you need the nearest match.</p><!--term--><!--term-->"
                     "<p>In <strong>E2</strong>, type <strong>=LOOKUP(D2,$A$2:$A$4,$B$2:$B$4)</strong>." + FILL + "</p>",
             "terms": [term("LOOKUP"), term("Result range")],
             "image": img("lookup-two-lists", "LOOKUP searches the list 1, 10, 50 for 24. The nearest value that is not bigger is 10. It gives the answer from the same place in the second list, which is 5%"),
             "sheet": sheet(table(["Buy from", "Discount"], [["1", "0"], ["10", "0.05"], ["50", "0.12"]]) | side(["You buy", "Discount"], [["24"], ["50"], ["3"]], "D"), 5, 5, bold=["A1", "B1", "D1", "E1"], widths={"A": 84, "B": 84, "C": 24, "D": 76, "E": 84}, target=col("E", 2, 4),
                            fmt={k: {"nf": "percent", "dp": 0} for k in col("B", 2, 4) + col("E", 2, 4)}, **KW),
             "excel": LOOKUP_BOX,
             "after": "<p>24 items get <strong>5%</strong>, 50 items get <strong>12%</strong> and 3 items get <strong>0%</strong>. There is no column number to count and no match type to type.</p>",
             "cheat": [{"code": "=LOOKUP(D2,$A$2:$A$4,$B$2:$B$4)", "say": "The nearest match, with the answer from the second list"}],
             "remember": rem(14)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2:A4 holds 0, 30 and 60. B2:B4 holds Free, Half and Full. What does =LOOKUP(59,A2:A4,B2:B4) show?",
             "options": ["Half", "Full", "Free", "#N/A"], "answer": 0, "explain": "The largest number that is not bigger than 59 is 30, and Half is beside it. 60 is nearer, but it is too big."},
            {"type": "learn", "title": "A wrong answer with no warning",
             "html": "<p>There is no Kiwi in this list. <strong>E2</strong> uses LOOKUP and shows a price anyway.</p>"
                     "<p>In <strong>E3</strong>, type <strong>=INDEX(B2:B5,MATCH(D3,A2:A5,0))</strong> and compare the two.</p>",
             "sheet": sheet(fruit | side(["Fruit", "Price"], [["Kiwi", "=LOOKUP(D2,A2:A5,B2:B5)"], ["Kiwi"]], "D"), 5, 6, bold=["A1", "B1", "D1", "E1"], widths={"A": 80, "B": 64, "C": 24, "D": 68, "E": 68}, target=["E3"], **KW),
             "after": "<p>LOOKUP shows <strong>4</strong>, the price of a Grape, because Grape comes just before Kiwi in the alphabet. INDEX with MATCH shows <strong>#N/A</strong>, which is the honest answer.</p>",
             "remember": rem(15)},
            {"type": "learn", "title": "Below the first number",
             "html": "<p>The first band in this list starts at 5. For 2 there is no band, so LOOKUP shows an error.</p><p>Change <strong>A2</strong> to <strong>0</strong>.</p>",
             "sheet": sheet(table(["Hours from", "Pass"], [["5", "Bronze"], ["10", "Silver"], ["25", "Gold"]]) | side(["Hours", "Pass"], [["2", "=LOOKUP(D2,A2:A4,B2:B4)"], ["12", "=LOOKUP(D3,A2:A4,B2:B4)"]], "D"), 5, 5, bold=["A1", "B1", "D1", "E1"], widths={"A": 92, "B": 72, "C": 24, "D": 64, "E": 72}, open=["A2"], target=["A2"], **KW),
             "after": "<p>Now 2 hours gives <strong>Bronze</strong>. Start a list of bands at the smallest value that anyone can type.</p>",
             "remember": rem(16)},
            {"type": "quiz", "ask": "Which job is safe for LOOKUP?",
             "options": ["Turning a mark into a grade from a sorted list", "Finding the price of an exact product code", "Finding a name in a list that is not sorted", "Checking if a username is in a list"], "answer": 0, "explain": "Grades are bands, and the list is sorted. The other jobs need an exact match."},
            {"type": "fill", "ask": "The lowest mark for each grade is in G2:G6, sorted up. The grades are in H2:H6. Find the grade for the mark in B2.",
             "code": ["=[[LOOKUP]]([[B2]],[[$G$2:$G$6]],[[$H$2:$H$6]])"], "extra": ["MATCH", "0", "TRUE"],
             "explain": "Value, list to search, list with the answers. LOOKUP has no fourth part for an exact match."},
            {"type": "code", "title": "Your turn: exam grades",
             "html": "<p>In <strong>F2:F6</strong>, use <strong>LOOKUP</strong> to show the grade for each mark.</p>",
             "sheet": sheet(table(["Mark from", "Grade"], [["0", "E"], ["40", "D"], ["55", "C"], ["70", "B"], ["85", "A"]]) | side(["Student", "Mark", "Grade"], [["Vera", "69"], ["Will", "85"], ["Xena", "40"], ["Yan", "12"], ["Zoe", "74"]], "D"), 6, 7, bold=["A1", "B1", "D1", "E1", "F1"],
                            widths={"A": 84, "B": 64, "C": 24, "D": 72, "E": 60, "F": 64}, target=col("F", 2, 6), **KW),
             "hint": "Search for E2 in $A$2:$A$6 and take the answer from $B$2:$B$6.",
             "checks": [fn("F2", "LOOKUP"), uses("F2", "$A$2", "$B$2"), grid("F2:F6", one(["C", "A", "D", "E", "B"]))],
             "solution": down("F", "=LOOKUP(E{r},$A$2:$A$6,$B$2:$B$6)", 2, 6)},
            {"type": "code", "title": "Find the mistake: free parking?",
             "html": "<p>A car park charges <strong>2</strong> from 0 hours, <strong>5</strong> from 3 hours and <strong>9</strong> from 6 hours. The formulas in column E are right, but the prices are wrong. Fix the table in <strong>A2:B4</strong>.</p>",
             "sheet": sheet(table(["Hours from", "Price"], [["6", "9"], ["3", "5"], ["0", "2"]]) | side(["Hours", "Price"], [["7"], ["4"], ["1"]], "D") | filled("E", "=LOOKUP(D{r},$A$2:$A$4,$B$2:$B$4)", 2, 4), 5, 5, bold=["A1", "B1", "D1", "E1"],
                            widths={"A": 92, "B": 60, "C": 24, "D": 64, "E": 60}, open=[f"{c}{r}" for r in (2, 3, 4) for c in "AB"], target=[f"{c}{r}" for r in (2, 3, 4) for c in "AB"], **KW),
             "hint": "LOOKUP needs the smallest number first. Move each price with its hours.",
             "checks": [val("A2", 0), val("A3", 3), val("A4", 6), grid("E2:E4", one([9, 5, 2]))],
             "solution": ["A2: 0", "B2: 2", "A3: 3", "B3: 5", "A4: 6", "B4: 9"]},
        ]})

    # ---------- Lesson 7: TRANSPOSE ----------
    sales = table(["Month", "Sales"], [["Jan", "120"], ["Feb", "95"], ["Mar", "140"]])
    tw = {"A": 68, "B": 60, "C": 24, "D": 72, "E": 60, "F": 60, "G": 60}
    out.append({
        "id": "transpose-turn-a-table-round", "title": "TRANSPOSE: Turn a Table Round",
        "summary": "Swap the rows and columns of a table with one formula that fills many cells.",
        "steps": [
            {"type": "learn", "title": "Rows become columns",
             "html": "<p>This table goes down the page. You want it to go across.</p><!--term--><!--term--><p>In <strong>D1</strong>, type <strong>=TRANSPOSE(A1:B4)</strong> and press Enter. Do not fill it.</p>",
             "terms": [term("TRANSPOSE"), term("Spill")],
             "image": img("transpose-spill", "The table A1:B4 has 4 rows and 2 columns. TRANSPOSE typed in one cell fills 2 rows and 4 columns: Month, Jan, Feb, Mar and Sales, 120, 95, 140"),
             "sheet": sheet(sales, 7, 5, bold=["A1", "B1"], widths=tw, target=["D1"], **KW),
             "excel": TRANSPOSE_BOX,
             "after": "<p>One formula fills <strong>D1:G2</strong>. Click <strong>E2</strong>: the formula bar shows the formula in grey, because it really lives in D1.</p>",
             "cheat": [{"code": "=TRANSPOSE(A1:B4)", "say": "The table with its rows and columns swapped"}],
             "remember": rem(17)},
            {"type": "learn", "title": "Something in the way",
             "html": "<p>The same formula shows an error here, because <strong>F2</strong> is not empty.</p><!--term--><p>Click <strong>F2</strong> and press Delete.</p>",
             "terms": [term("#SPILL!")],
             "sheet": sheet(sales | {"D1": "=TRANSPOSE(A1:B4)", "F2": "check"}, 7, 5, bold=["A1", "B1"], widths=tw | {"D": 80}, open=["F2"], target=["F2"], **KW),
             "after": "<p>The answers appear as soon as F2 is empty. You did not need to type the formula again.</p>"},
            {"type": "learn", "title": "It follows the table",
             "html": "<p>The turned table is still linked to the original.</p><p>Change <strong>B3</strong> to <strong>200</strong> and watch <strong>F2</strong>.</p>",
             "sheet": sheet(sales | {"D1": "=TRANSPOSE(A1:B4)"}, 7, 5, bold=["A1", "B1"], widths=tw, open=["B3"], target=["B3"], **KW),
             "excel": PASTE_BOX,
             "after": "<p>F2 changes to <strong>200</strong> too. To change a turned value, change it in the original table.</p>",
             "remember": rem(18)},
            {"type": "quiz", "ask": "A1:C5 has 5 rows and 3 columns. How many cells must be free for =TRANSPOSE(A1:C5)?",
             "options": ["3 rows and 5 columns", "5 rows and 3 columns", "1 row and 15 columns", "Only 1 cell"], "answer": 0, "explain": "Rows and columns swap, so 5 rows and 3 columns become 3 rows and 5 columns."},
            {"type": "learn", "title": "Empty cells",
             "html": "<p>Tuesday has no number yet. In <strong>D1</strong>, type <strong>=TRANSPOSE(A1:B4)</strong> and look at Tuesday.</p>",
             "sheet": sheet(table(["Day", "Visitors"], [["Mon", "34"], ["Tue", ""], ["Wed", "51"]]), 7, 5, bold=["A1", "B1"], widths=tw | {"B": 72, "D": 80}, open=["B3"], target=["D1", "B3"], **KW),
             "after": "<p>Tuesday shows <strong>0</strong>, but nobody has counted the visitors yet. Type a number in <strong>B3</strong> and the 0 changes.</p>",
             "remember": rem(19)},
            {"type": "fill", "ask": "Turn the table in B2:F3 round. Then complete the sentence about its size.",
             "code": ["=[[TRANSPOSE]]([[B2:F3]])", "The answer has [[5]] rows and [[2]] columns."], "extra": ["INDEX", "10"],
             "explain": "B2:F3 has 2 rows and 5 columns. TRANSPOSE swaps them."},
            {"type": "code", "title": "Your turn: tide times",
             "html": "<p>The table <strong>A1:E3</strong> is too wide for a phone. Type one formula in <strong>A5</strong> that turns it round, so that the days go down the page.</p>",
             "sheet": sheet(table(["Day", "Mon", "Tue", "Wed", "Thu"], [["High (m)", "4.1", "4.4", "4.6", "4.5"], ["Low (m)", "1.2", "0.9", "0.7", "0.8"]]), 5, 10, bold=["A1", "B1", "C1", "D1", "E1"], widths={"A": 84, "B": 76, "C": 72, "D": 60, "E": 60}, target=["A5"], **KW),
             "hint": "Choose the whole table, with its headings: A1:E3.",
             "checks": [fn("A5", "TRANSPOSE"), grid("A5:C9", [["Day", "High (m)", "Low (m)"], ["Mon", 4.1, 1.2], ["Tue", 4.4, 0.9], ["Wed", 4.6, 0.7], ["Thu", 4.5, 0.8]])],
             "solution": ["A5: =TRANSPOSE(A1:E3)"]},
            {"type": "code", "title": "Find the mistake: a table with no numbers",
             "html": "<p><strong>D1</strong> should show the whole team table turned round, with the names <strong>and</strong> the points. There are two problems: an error, and a range that is too small. Fix both.</p>",
             "sheet": sheet(table(["Team", "Points"], [["Hawks", "18"], ["Lynx", "22"], ["Otters", "15"]]) | {"D1": "=TRANSPOSE(A1:A4)", "G1": "old"}, 7, 5, bold=["A1", "B1"], widths=tw | {"D": 80, "E": 64, "F": 60, "G": 68}, open=["D1", "G1"], target=["D1", "G1"], **KW),
             "hint": "Delete the word that is in the way in G1. Then make the range two columns wide.",
             "checks": [fn("D1", "TRANSPOSE"), grid("D1:G2", [["Team", "Hawks", "Lynx", "Otters"], ["Points", 18, 22, 15]])],
             "solution": ["G1:", "D1: =TRANSPOSE(A1:B4)"]},
        ]})

    # ---------- Lesson 8: choosing a lookup ----------
    plants = table(["Code", "Plant", "Pot (cm)", "Price"], [["P40", "Fern", "12", "7"], ["P12", "Cactus", "9", "5"], ["P27", "Ivy", "14", "6"], ["P33", "Palm", "20", "18"]])
    pw = {"A": 60, "B": 72, "C": 76, "D": 60, "E": 24, "F": 64, "G": 84, "H": 84}
    gym = {"A1": "Member", "B1": "Card", "A2": "Alma", "B2": "71", "A3": "Bram", "B3": "38", "A4": "Cato", "B4": "55", "D1": "Visits from", "E1": "Badge", "D2": "0", "E2": "New", "D3": "10", "E3": "Regular", "D4": "40", "E4": "Star",
           "A6": "Class", "B6": "Adult", "C6": "Student", "A7": "Yoga", "B7": "9", "C7": "6", "A8": "Spin", "B8": "11", "C8": "8", "A9": "Boxing", "B9": "12", "C9": "7",
           "D6": "Card 38 is", "D7": "26 visits", "D8": "Spin, Student"}
    out.append({
        "id": "choosing-a-lookup", "title": "Choosing a Lookup",
        "summary": "Pick the right function for the job: an exact answer, a band, or a row and a column together.",
        "steps": [
            {"type": "learn", "title": "Three questions",
             "html": "<p>Before you type a lookup, ask yourself three questions.</p><!--term-->"
                     "<ol><li>Do I need the <strong>exact</strong> value, or the <strong>band</strong> it is in?</li><li>Do I search <strong>down</strong>, <strong>across</strong>, or <strong>both</strong>?</li><li>Is the answer to the <strong>left</strong> of the column I search?</li></ol>",
             "terms": [term("Lookup direction")],
             "image": img("choose-a-lookup", "Three jobs and the function for each. One exact answer: XLOOKUP, or INDEX with MATCH. A row and a column: INDEX with two MATCH functions. A band: LOOKUP, or MATCH with type 1"),
             "after": "<p>VLOOKUP and HLOOKUP still work, and many people use them. VLOOKUP searches down and HLOOKUP searches across.</p>"},
            {"type": "learn", "title": "One exact answer",
             "html": "<p>These two formulas do the same job.</p><ol><li>In <strong>G2</strong>, type <strong>=XLOOKUP(F2,A2:A5,B2:B5)</strong>.</li><li>In <strong>H2</strong>, type <strong>=INDEX(B2:B5,MATCH(F2,A2:A5,0))</strong>.</li></ol>",
             "sheet": sheet(plants | side(["Code", "XLOOKUP", "INDEX"], [["P27"]], "F"), 8, 6, bold=H[:4] + ["F1", "G1", "H1"], widths=pw, target=["G2", "H2"], **KW),
             "excel": XL_BOX,
             "after": "<p>Both show <strong>Ivy</strong>. XLOOKUP is shorter, and it uses an exact match unless you ask for something else.</p>",
             "remember": rem(20)},
            {"type": "learn", "title": "When someone adds a column",
             "html": "<p>This sheet had three columns. Then someone added the <strong>Pot</strong> column. VLOOKUP in <strong>G2</strong> still takes column 3, so it shows the size of the pot and not the price.</p>"
                     "<p>In <strong>G2</strong>, type <strong>=INDEX(D2:D5,MATCH(F2,A2:A5,0))</strong>.</p>",
             "sheet": sheet(plants | side(["Code", "Price"], [["P33", "=VLOOKUP(F2,A2:D5,3,FALSE)"]], "F"), 7, 6, bold=H[:4] + ["F1", "G1"], widths=pw, open=["G2"], target=["G2"], **KW),
             "after": "<p>The palm costs <strong>18</strong>. When a column is added, Excel changes D2:D5 in the formula by itself. It does not change a column number that you typed.</p>"},
            {"type": "quiz", "ask": "Bus fares depend on the starting town and on the town you travel to. The towns are down column A and across row 1. What do you use?",
             "options": ["INDEX with two MATCH functions", "LOOKUP with a result range", "VLOOKUP with TRUE at the end", "TRANSPOSE, then VLOOKUP"], "answer": 0, "explain": "You search down and across, so you need a two-way lookup.",
             "remember": rem(21)},
            {"type": "quiz", "ask": "A tax table shows the income where each rate starts, from 0 upwards. You need the rate for an income of 23 450. What do you use?",
             "options": ["LOOKUP with the sorted list", "MATCH with 0 at the end", "XLOOKUP with an exact match", "INDEX with two MATCH functions"], "answer": 0, "explain": "The income is not in the list, so you need the band that it is in. An exact match would show #N/A.",
             "remember": rem(22)},
            {"type": "fill", "ask": "Choose a function for each job.",
             "code": ["Find the position of a name: [[MATCH]]", "Get the 4th value in a list: [[INDEX]]", "Turn a mark into a grade: [[LOOKUP]]", "Turn a wide table into a long one: [[TRANSPOSE]]"], "extra": ["COUNTIF", "MAXIFS"],
             "explain": "MATCH gives a position, INDEX uses a position, LOOKUP finds a band and TRANSPOSE turns a table round."},
            {"type": "code", "title": "Your turn: the gym desk",
             "html": "<p>Choose the best lookup for each question. Use cell ranges, not typed answers.</p>"
                     "<ol><li>In <strong>E6</strong>, show the <strong>member</strong> who has card <strong>38</strong>.</li><li>In <strong>E7</strong>, show the <strong>badge</strong> for <strong>26</strong> visits.</li><li>In <strong>E8</strong>, show the price of <strong>Spin</strong> for a <strong>Student</strong>.</li></ol>",
             "sheet": sheet(gym, 5, 10, bold=["A1", "B1", "D1", "E1", "A6", "B6", "C6", "D6", "D7", "D8"], widths={"A": 72, "B": 60, "C": 72, "D": 112, "E": 80}, target=["E6", "E7", "E8"], **KW),
             "hint": "E6 is a left lookup: search B2:B4 and answer from A2:A4. E7 is a band. E8 needs a row and a column.",
             "checks": [val("E6", "Bram", formula=True), val("E7", "Regular", formula=True), val("E8", 8, formula=True), fn("E8", "INDEX")],
             "solution": ["E6: =INDEX(A2:A4,MATCH(38,B2:B4,0))", "E7: =LOOKUP(26,D2:D4,E2:E4)", 'E8: =INDEX(B7:C9,MATCH("Spin",A7:A9,0),MATCH("Student",B6:C6,0))']},
            {"type": "code", "title": "Find the mistake: the wrong price",
             "html": "<p>This sheet uses LOOKUP to find the exact price of each plant code. The codes are not sorted, so the answers are not safe. Change <strong>G2:G4</strong> to a lookup with an <strong>exact match</strong>.</p>",
             "sheet": sheet(plants | side(["Code", "Price"], [["P40"], ["P12"], ["P33"]], "F") | filled("G", "=LOOKUP(F{r},$A$2:$A$5,$D$2:$D$5)", 2, 4), 7, 6, bold=H[:4] + ["F1", "G1"], widths=pw, open=col("G", 2, 4), target=col("G", 2, 4), **KW),
             "hint": "Use INDEX with MATCH, or XLOOKUP. Search $A$2:$A$5 and answer from $D$2:$D$5.",
             "checks": [grid("G2:G4", one([7, 5, 18]))],
             "solution": down("G", "=INDEX($D$2:$D$5,MATCH(F{r},$A$2:$A$5,0))", 2, 4)},
        ]})

    # ---------- Lesson 9: quiz and exam task ----------
    out.append({
        "id": "advanced-lookups-exam-task", "title": "Quiz and Exam Task: Escape Room Bookings",
        "summary": "Check the whole section with a quiz, then find prices, discounts and hosts for an escape room business.",
        "steps": [
            {"type": "learn", "title": "Section 5 in a nutshell",
             "html": "<ul><li><strong>MATCH</strong> gives a position. Use <strong>0</strong> for an exact match, <strong>1</strong> for a band in a sorted list.</li><li><strong>INDEX</strong> gives the value at a position: row first, then column.</li>"
                     "<li><strong>INDEX with MATCH</strong> can answer from any column. With two MATCH functions it finds where a row and a column meet.</li><li><strong>LOOKUP</strong> is for bands. The list must be sorted.</li>"
                     "<li><strong>TRANSPOSE</strong> swaps rows and columns. It needs empty cells for its answers.</li></ul>"},
            {"type": "quiz", "ask": 'B3:B6 holds Tea, Milk, Juice and Water. What does =MATCH("Juice",B3:B6,0) show?',
             "options": ["3", "5", "Juice", "#N/A"], "answer": 0, "explain": "Juice is the third cell of B3:B6. MATCH gives the position in the range, not the row of the sheet."},
            {"type": "quiz", "ask": "Which formula gets the value in the 4th row and the 2nd column of C2:F20?",
             "options": ["=INDEX(C2:F20,4,2)", "=INDEX(C2:F20,2,4)", "=MATCH(4,C2:F20,2)", "=INDEX(4,2,C2:F20)"], "answer": 0, "explain": "The range comes first, then the row number and the column number."},
            {"type": "quiz", "ask": "Names are in A2:A9 and phone numbers are in C2:C9. You know the phone number and want the name. Which function cannot do this?",
             "options": ["VLOOKUP", "XLOOKUP", "INDEX with MATCH", "They can all do it"], "answer": 0, "explain": "The name is to the left of the phone number. VLOOKUP can only answer from the column it searches or from columns to the right of it."},
            {"type": "quiz", "ask": "A2:A4 holds 10, 20 and 30. What does =LOOKUP(8,A2:A4,B2:B4) show?",
             "options": ["#N/A", "The value in B2", "0", "8"], "answer": 0, "explain": "8 is smaller than everything in the list, so there is no band for it."},
            {"type": "quiz", "ask": "=TRANSPOSE(A1:F2) shows #SPILL!. What do you do?",
             "options": ["Clear the cells where the answers should go", "Fill the formula down and across", "Add 0 at the end of the formula", "Sort the table from A to Z"], "answer": 0, "explain": "Something is in the way. When the cells are empty, the answers appear."},
            {"type": "code", "title": "Exam task, part 1: prices and discounts",
             "html": "<p><strong>Escape Room Bookings.</strong> Prices are per person. The discount depends on the number of people.</p>"
                     f"<ol><li>In <strong>E{B1}:E{BN}</strong>, find the price for the room and the day type. If the room is not in the list, show <strong>{NO}</strong>. Use one formula that you can copy down.</li>"
                     f"<li>In <strong>F{B1}:F{BN}</strong>, use <strong>LOOKUP</strong> to find the discount for the number of people.</li></ol>",
             "sheet": sheet(rooms(last=False), 6, BN + 1, bold=[k for k in E_HEADS if k != "G14"], widths={k: v for k, v in E_W.items() if k != "G"}, target=col("E", B1, BN) + col("F", B1, BN), fmt=E_FMT, **KW),
             "hint": f"For column E, use INDEX on $C$4:$E$7 with one MATCH for B{B1} and one for C{B1}, all inside IFERROR. For column F, search $A$10:$A$12.",
             "checks": [fn(f"E{B1}", "INDEX"), fn(f"E{B1}", "MATCH"), uses(f"E{B1}", "$C$4", "$E$7"), grid(f"E{B1}:E{BN}", one(PRICE)), fn(f"F{B1}", "LOOKUP"), grid(f"F{B1}:F{BN}", one(DISC))],
             "solution": down("E", E_FX["E"], B1, BN) + down("F", E_FX["F"], B1, BN)},
            {"type": "code", "title": "Exam task, part 2: hosts and a poster",
             "html": f"<ol><li>In <strong>G{B1}:G{BN}</strong>, find the host of each room. If the room is not in the list, show <strong>{NO}</strong>.</li>"
                     f"<li>The poster needs the price table the other way round. In <strong>A{PT}</strong>, type one formula that turns <strong>B3:E7</strong> round.</li></ol>",
             "sheet": sheet(rooms(True), 7, PT + 4, bold=E_BOLD, widths=E_W, target=col("G", B1, BN) + [f"A{PT}"], fmt=E_FMT, **KW),
             "hint": "The host is to the left of the room, so use INDEX on $A$4:$A$7 with MATCH on $B$4:$B$7. For the poster, use TRANSPOSE and do not fill it.",
             "checks": [fn(f"G{B1}", "MATCH"), grid(f"G{B1}:G{BN}", one(HOST)), fn(f"A{PT}", "TRANSPOSE"), grid(f"A{PT}:E{PT + 3}", TURNED)],
             "solution": down("G", E_FX["G"], B1, BN) + [f"A{PT}: {E_TURN}"]},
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
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), ("every approved card and Remember sentence is used once", set(T) ^ set(used), set(REM[1:]) ^ set(said))
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-5.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-5.json", sum(len(x["steps"]) for x in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
