"""Builds content/excel-expert/section-4.json (Excel Expert, Section 4 Formulas That Are Easy to Read). Run: python3 scripts/make_excel_expert_section4.py
Diagrams: scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert. Engine: js/excel-functions.js.
Notes page: make_excel_expert_notes4.py. Practice files: make_excel_expert_practice.py 4.

All data is original (a made-up picture framing shop, and Oak Lane Furniture Repairs). The key word cards (T) and Remember sentences (REM) are as Mark approved
them on 23 Dec 2026 (claude/excel-expert-section4-proposal.md): do not reword them.
TODAY and NOW give a fixed date on our pages, Wed 17 Mar 2027, 10:30 (see js/excel-functions.js), so that the answers never change.
Checked on 23 Dec 2026. Microsoft support: SWITCH (default, #N/A, first match, versions), LET (names, order, scope, last part), LAMBDA (#CALC!, #VALUE!, versions,
test in a cell first, then Name Manager; Mac: Formulas > Define Name), NOW (only changes at a calculation), WORKDAY, NETWORKDAYS, and the shortcuts Ctrl + ; (also on a Mac)
for the date, Ctrl + Shift + ; for the time (Mac: Command + ;). exceljet.net and trumpexcel.com: SWITCH is exact and ignores capitals. w3schools.com:
NETWORKDAYS counts both dates. ionos.com: WORKDAY does not count the start. ibm.com: format the WORKDAY number as a date."""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import sheet, balance  # noqa: E402
from make_excel_advanced_section2 import fn, table, down, filled  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "SWITCH": ("Compares one value with a list and gives the matching answer.", '=SWITCH(B2,"S","Small","L","Large")', "SWITCH"),
    "Expression": ("The first part: the value to check.", '=SWITCH(B2,"S","Small","L","Large")', "B2"),
    "Value and result": ("A pair: what to look for, then what to show.", '=SWITCH(B2,"S","Small","L","Large")', '"S","Small"'),
    "Default": ("The last part: what to show when nothing matches.", '"Check"', None),
    "LET": ("Gives names to parts of a formula.", "=LET(area,B2*C2,area*0.02)", "LET"),
    "Name": ("A word you choose for one part.", "=LET(area,B2*C2,area*0.02)", "area"),
    "Name value": ("What the name stands for.", "=LET(area,B2*C2,area*0.02)", "B2*C2"),
    "Calculation": ("The last part: the answer to show.", "=LET(area,B2*C2,area*0.02)", "area*0.02"),
    "LAMBDA": ("Makes your own function.", "=LAMBDA(width,height,width*height)", "LAMBDA"),
    "Parameter": ("A name for a value that you will give the function.", "=LAMBDA(width,height,width*height)", "width"),
    "Call": ("Runs the function with real values, in brackets at the end.", "(40,50)", None),
    "#CALC!": ("The error you see when a LAMBDA in a cell has no call.", "Add (40,50)", None),
    "Named function": ("A LAMBDA saved with a name, so you can use it in any cell.", "=FRAMEPRICE(B2,C2)", "FRAMEPRICE"),
    "Name Manager": ("The box where you add, change or delete names.", "Formulas > Name Manager", None),
    "Refers to": ("The box where the LAMBDA goes.", "=LAMBDA(width,height,width*height*0.02)", None),
    "Comment": ("A note that tells people what the function does.", "Price from width and height in cm", None),
    "TODAY": ("Gives today's date.", "=TODAY()", "TODAY"),
    "NOW": ("Gives today's date and the time.", "=NOW()", "NOW"),
    "Recalculate": ("Excel works out the formulas again.", "Press F9", None),
    "Date stamp": ("A typed date that never changes.", "Ctrl + ;", None),
    "Working day": ("Monday to Friday, but not a holiday.", "Wed 17 Mar 2027", None),
    "WORKDAY": ("Gives the date a number of working days later.", "=WORKDAY(B2,5)", "WORKDAY"),
    "NETWORKDAYS": ("Counts the working days from one date to another.", "=NETWORKDAYS(B2,C2)", "NETWORKDAYS"),
    "Holidays": ("The last part: a list of dates to leave out.", "=WORKDAY(B2,5,$F$2:$F$3)", "$F$2:$F$3"),
}
REM = [None,
       "SWITCH finds exact matches only. Use IFS for tests such as \"more than 50\".",
       "Capital letters do not matter: \"s\" matches \"S\".",
       "Add a default, so you never see #N/A.",
       "SWITCH stops at the first match.",
       "In LET, write each name first, then its value. The calculation goes last.",
       "A name works only inside its own LET.",
       "A name must start with a letter and must not look like a cell. Use tax, not tax1.",
       "If you use the same sum twice, give it a name. You then change it in one place only.",
       "The calculation is always the last part of a LAMBDA.",
       "Give one value for each parameter, in the same order.",
       "Too many or too few values give #VALUE!.",
       "LAMBDA needs Microsoft 365, Excel 2024 or Excel for the web.",
       "Test the LAMBDA in a cell first. Then save it in the Name Manager.",
       "When you save it, leave out the call at the end.",
       "To change the function everywhere, edit it once in the Name Manager.",
       "A named function works only in the workbook where you saved it.",
       "TODAY and NOW need empty brackets.",
       "TODAY and NOW change when Excel recalculates or you open the file. NOW is not a ticking clock.",
       "For a date that must not change, such as an order date, type it or press Ctrl + ;.",
       "Put TODAY in one cell, and use that cell in your other formulas.",
       "WORKDAY starts counting on the next working day. NETWORKDAYS counts the first and last days too.",
       "If WORKDAY shows a number such as 46463, change the format to Date.",
       "Excel does not know your holidays. List them in cells, and use $ signs before you copy the formula.",
       "Choose clear names. A good formula tells the reader what it does."]


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt, w=640, h=480):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": w, "height": h}


# ---------- "In Excel" boxes ----------
SWITCH_BOX = {"path": "Formulas > Logical > SWITCH", "note": "You need Excel 2019 or newer, Microsoft 365 or Excel for the web."}
DEFAULT_BOX = {"mouse": "Click the cell with #N/A. The warning sign beside it says <strong>Value Not Available</strong>.", "note": "A good default is a word such as <strong>Check</strong>. Then people see at once that a code is wrong."}
NUM_BOX = {"mouse": "A result can be text, a number, a cell or another formula.", "note": "Put text in quotation marks. Do not put them around numbers."}
IFS_BOX = {"path": "Formulas > Logical > IFS", "note": "You may see <strong>=SWITCH(TRUE,B2&gt;50,\"Large\",\"Small\")</strong> in other people's files. It works, but IFS is easier to read."}
LET_BOX = {"win": "Alt + Enter for a new line", "mac": "Control + Option + Return", "note": "Put each name on its own line in the formula bar. Excel does not mind, and people can read it better. LET needs Microsoft 365, Excel 2021, Excel 2024 or Excel for the web."}
RULE_BOX = {"note": "Excel does not accept <strong>c</strong> and <strong>r</strong> as names, because it uses them for column and row. Choose real words.", "mouse": "Excel does not mind capital letters: Area and area are the same name."}
TWO_BOX = {"mouse": "Click the edge of the formula bar and drag it down to see more lines.", "note": "A name can use the names before it, but not the names after it."}
LAMBDA_BOX = {"mouse": "Type the LAMBDA in a cell, with the values in brackets at the end.", "note": "In older versions, such as Excel 2021, a LAMBDA shows <strong>#NAME?</strong>."}
PARTS_BOX = {"note": "A LAMBDA can have up to 253 parameters. Two or three are enough for most jobs.", "mouse": "Do not use a full stop in the name of a parameter."}
DEFINE_BOX = {"path": "Formulas > Defined Names > Define Name", "win": "Ctrl + F3 opens the Name Manager", "note": "In real Excel, <strong>Scope</strong> shows Workbook. Leave it like that, so that every sheet can use the function."}
EDIT_BOX = {"path": "Formulas > Name Manager > Edit", "note": "On a Mac, use Formulas > <strong>Define Name</strong> to add or change a name."}
MOVE_BOX = {"mouse": "Do you want the function in another workbook too? Open the Name Manager, copy the text in Refers to, and make the name again there.", "note": "If you type a named function with a wrong name, you see <strong>#NAME?</strong>."}
TODAY_BOX = {"path": "Formulas > Date & Time > TODAY", "note": "Excel takes the date and the time from your computer. If the clock of the computer is wrong, the answer is wrong too."}
F9_BOX = {"path": "Formulas > Calculation > Calculate Now", "win": "F9", "mac": "F9, or Fn + F9", "note": "Excel also calculates again when you change a cell, so NOW gets the new time then too."}
STAMP_BOX = {"win": "Ctrl + ; for the date, Ctrl + Shift + ; for the time", "mac": "Control + ; for the date, Command + ; for the time", "note": "The shortcut types the date for you. It is not a formula, so it stays the same."}
WORK_BOX = {"path": "Formulas > Date & Time > WORKDAY", "note": "To count back, use a minus number: <strong>=WORKDAY(B2,-5)</strong> gives the date five working days earlier."}
FORMAT_BOX = {"path": "Home > Number > Short Date", "win": "Ctrl + 1 for more formats", "mac": "Command + 1 for more formats", "note": "The number is not a mistake. Excel stores every date as a number."}
WEEKEND_BOX = {"note": "Is your weekend not Saturday and Sunday? Use <strong>WORKDAY.INTL</strong> and <strong>NETWORKDAYS.INTL</strong>. They have one more part that says which days are the weekend. For example, 7 means Friday and Saturday: <strong>=WORKDAY.INTL(B2,5,7)</strong>.", "path": "Formulas > Date & Time"}
BEYOND = "<p><span class=\"xl-beyond\">Beyond the exam</span> {}</p>"
CLOCK = "<p><strong>On this page, the date never changes:</strong> it is always Wednesday 17 March 2027. In your own Excel, you see the real date.</p>"
RECAP = "<p>New to dates in Excel? See <a href=\"../excel-advanced/how-excel-stores-dates.html\">How Excel Stores Dates</a> in Excel Advanced first.</p>"


# ---------- Sheets and checks ----------
NAMED = {"names": True, "adv": ["functions", "arrays"]}
DATES = {"adv": ["dates", "clock", "arrays"]}


def grid(cells, cols, rows, widths, **kw):
    heads = [k for k in cells if k[1:] == "1" and not cells[k].startswith("=")]
    return sheet(cells, cols, rows, widths=widths, **({"adv": ["arrays"], "bold": heads, "fill": True} | kw))


def shows(cells, rows, label):
    return fix(chk("values", cells, label, "{got}.", is_=[[v] for v in rows]))


def looks(cells, rows, label):
    return fix(chk("shown", cells, label, "{got}.", is_=[[v] for v in rows]))


def makes(name, tests, label):
    return chk("named_function", "A1", label, "{got}.", name=name, tests=tests)


def at(letter, a, b):
    return [f"{letter}{r}" for r in range(a, b + 1)]


def nice(x):
    x = round(x, 2)
    return int(x) if x == int(x) else x


# ---------- Data (all made up) ----------
FRAMES = [["811", "40", "50"], ["812", "30", "40"], ["813", "60", "80"], ["814", "50", "70"], ["815", "20", "30"]]
SIZE = [(int(w), int(h)) for _, w, h in FRAMES]
AREA = [w * h for w, h in SIZE]
assert AREA == [2000, 1200, 4800, 3500, 600]
FH = ["Order", "Width", "Height"]
WF = {"A": 62, "B": 64, "C": 66, "D": 74, "E": 70, "F": 70}


def price(rate):
    return [nice(a * rate) for a in AREA]


def off(p, over, part):
    return nice(p * part) if p > over else nice(p)


DAY1 = date(1899, 12, 30)
TODAY = date(2027, 3, 17)
FREE = [date(2027, 3, 26), date(2027, 3, 29)]


def serial(d):
    return (d - DAY1).days


def dmy(d):
    return f"{d.day}/{d.month}/{d.year}"


def full(d):
    return d.strftime("%d/%m/%Y")


def works(d, free=()):
    return d.weekday() < 5 and d not in free


def workday(d, n, free=()):
    while n:
        d += timedelta(1)
        n -= works(d, free)
    return d


def network(a, b, free=()):
    return sum(works(a + timedelta(k), free) for k in range((b - a).days + 1))


# Project: Oak Lane Furniture Repairs (approved 23 Dec 2026)
JOB_HEAD = ["Job", "Customer", "Code", "Start", "Days", "Hours", "Materials"]
JOBS = [["701", "Adeyemi", "C", "1/3/2027", "5", "4", "18"], ["702", "Bruno", "T", "3/3/2027", "8", "9", "35"], ["703", "Costa", "B", "8/3/2027", "10", "12", "60"], ["704", "Duval", "C", "9/3/2027", "6", "3", "12"],
        ["705", "Eriksen", "T", "12/3/2027", "10", "8", "40"], ["706", "Fraser", "D", "15/3/2027", "4", "5", "20"], ["707", "Gupta", "B", "16/3/2027", "12", "10", "75"], ["708", "Hughes", "C", "17/3/2027", "7", "6", "25"]]
STARTS = [date(2027, 3, int(j[3].split("/")[0])) for j in JOBS]
ITEM = {"C": "Chair", "T": "Table", "B": "Bookcase"}
ITEMS = [ITEM.get(j[2], "Check") for j in JOBS]
PRICES = [off(int(j[5]) * 25 + int(j[6]), 250, 0.9) for j in JOBS]
DUE = [workday(s, int(j[4]), FREE) for s, j in zip(STARTS, JOBS)]


def left(today):
    return ["Passed" if d < today else network(today, d, FREE) for d in DUE]


assert PRICES == [118, 234, 324, 87, 240, 145, 292.5, 175] and sum(PRICES) == 1615.5
assert [d.strftime("%d/%m") for d in DUE] == ["08/03", "15/03", "22/03", "17/03", "30/03", "19/03", "05/04", "30/03"]
assert left(TODAY) == ["Passed", "Passed", 4, 1, 8, 3, 12, 8]
LATER = date(2027, 3, 22)
assert left(LATER) == ["Passed", "Passed", 1, "Passed", 5, "Passed", 9, 5]
ITEM_F = '=SWITCH(C{r},"C","Chair","T","Table","B","Bookcase","Check")'
DESK_F = '=SWITCH(C{r},"C","Chair","T","Table","B","Bookcase","D","Desk","Check")'
LET_F = "=LET(total,F2*25+G2,IF(total>250,total*0.9,total))"
REPAIR = "=LAMBDA(hours,materials,LET(total,hours*25+materials,IF(total>250,total*0.9,total)))"
PRICE_F, DUE_F = "=REPAIRPRICE(F{r},G{r})", "=WORKDAY(D{r},E{r},$L$4:$L$5)"
LEFT_F = '=IF(J{r}<$L$2,"Passed",NETWORKDAYS($L$2,J{r},$L$4:$L$5))'
SIDE = {"L1": "Today", "L2": dmy(TODAY), "L3": "Holidays", "L4": dmy(FREE[0]), "L5": dmy(FREE[1])}
WJ = {"A": 46, "B": 80, "C": 50, "D": 92, "E": 48, "F": 54, "G": 80, "H": 82, "I": 74, "J": 92, "K": 76, "L": 92}
JOB_FMT = {f"J{r}": {"nf": "shortdate"} for r in range(2, 10)}


def jobs(extra, target, cols=12, **kw):
    return grid(table(JOB_HEAD, JOBS) | extra, cols, 11, WJ, target=target, **({"adv": ["dates", "arrays"]} | kw))


def lessons():
    out = []

    # ---------- Lesson 1: SWITCH ----------
    codes = [["801", "S"], ["802", "L"], ["803", "M"], ["804", "s"], ["805", "X"]]
    W1 = {"A": 62, "B": 58, "C": 84, "D": 70, "E": 70}
    size3 = '=SWITCH(B{r},"S","Small","M","Medium","L","Large")'
    glass = [["811", "Plain"], ["812", "Matt"], ["813", "Museum"], ["814", "Plain"], ["815", "Matt"]]
    cost = {"Plain": 8, "Matt": 14, "Museum": 30}
    wood = [["821", "OA"], ["822", "PI"], ["823", "WA"], ["824", "OA"], ["825", "BE"], ["826", "PI"]]
    wname = {"OA": "Oak", "PI": "Pine", "WA": "Walnut"}
    send = [["831", "Post", "24"], ["832", "Van", "96"], ["833", "Shop", "40"], ["834", "Post", "70"], ["835", "Van", "38"]]
    fee = {"Post": 6, "Van": 15}
    out.append({
        "id": "switch-function", "title": "SWITCH",
        "summary": "Turn codes into words or prices with one short formula, and show a clear word when a code is wrong.",
        "steps": [
            {"type": "learn", "title": "From codes to words",
             "html": "<p>A picture framing shop writes a short code for the size of each frame: S, M or L. The customer wants to read a word. You could put one IF inside another IF, but that is hard to read. SWITCH is made for this job.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>In <strong>C2</strong>, type <strong>=SWITCH(B2,\"S\",\"Small\",\"M\",\"Medium\",\"L\",\"Large\")</strong> and press <kbd>Enter</kbd>.</li><li>Fill the formula down to <strong>C6</strong>.</li><li>Look at order 804. The code is a small s.</li></ol>",
             "terms": [term("SWITCH"), term("Expression"), term("Value and result")],
             "image": img("switch-matches-a-code", "The code M goes into SWITCH. SWITCH goes down a list: S gives Small, M gives Medium, L gives Large. M matches, so the answer is Medium"),
             "sheet": grid(table(["Order", "Code", "Size"], codes), 5, 8, W1, target=at("C", 2, 6)),
             "excel": SWITCH_BOX,
             "after": "<p>Read the formula as a list: look at B2. If it is S, show Small. If it is M, show Medium. If it is L, show Large. Order 805 shows <strong>#N/A</strong>. The next step puts that right.</p>",
             "cheat": [{"code": "=SWITCH(B2,\"S\",\"Small\",\"L\",\"Large\")", "say": "Shows the word that goes with the code in B2"}],
             "remember": rem(2)},
            {"type": "learn", "title": "When nothing matches",
             "html": "<p>Order 805 has the code X. X is not in the list, so SWITCH has no answer.</p><!--term-->"
                     "<ol><li>Click <strong>C2</strong>. Add <strong>,\"Check\"</strong> before the last bracket.</li><li>Fill the formula down to C6 again.</li><li>Look at C6. Now everybody can see that this order needs a check.</li></ol>",
             "terms": [term("Default")],
             "image": img("switch-default", "Without a default, the code X gives #N/A. With the default Check at the end, the code X gives Check"),
             "sheet": grid(table(["Order", "Code", "Size"], codes) | filled("C", size3, 2, 6), 5, 8, W1, open=at("C", 2, 6), target=["C2"]),
             "excel": DEFAULT_BOX,
             "after": "<p>The default stands alone at the end. It has no value in front of it, because it is for everything else.</p>",
             "cheat": [{"code": "=SWITCH(B2,\"S\",\"Small\",\"Check\")", "say": "Small for S, and Check for everything else"}],
             "remember": rem(3)},
            {"type": "quiz", "ask": "=SWITCH(B2,\"A\",\"Adult\",\"C\",\"Child\",\"Ask\") is in C2. What is \"Ask\"?",
             "options": ["What to show for every other code", "The value that goes with Child", "The name of the function", "A code to look for"], "answer": 0, "explain": "The last part has no partner, so it is the default. It shows when B2 is not A and not C."},
            {"type": "learn", "title": "Results can be numbers",
             "html": "<p>The price of a frame depends on the kind of glass. SWITCH can give a number, and you can calculate with it.</p>"
                     "<ol><li>In <strong>C2</strong>, type <strong>=SWITCH(B2,\"Plain\",8,\"Matt\",14,\"Museum\",30,0)</strong> and fill it down to C6.</li><li>Now change C2 to <strong>=SWITCH(B2,\"Plain\",8,\"Plain\",99,\"Matt\",14,\"Museum\",30,0)</strong>. Plain is there two times. Which price do you see?</li></ol>",
             "image": img("switch-first-match", "A list with Plain 8, Plain 99 and Matt 14. SWITCH stops at the first Plain and gives 8. It never gets to 99"),
             "sheet": grid(table(["Order", "Glass", "Price"], glass), 5, 8, W1 | {"B": 78, "C": 70}, target=at("C", 2, 6)),
             "excel": NUM_BOX,
             "after": "<p>C2 still shows <strong>8</strong>. SWITCH found the first Plain and did not look any further.</p>",
             "remember": rem(4)},
            {"type": "learn", "title": "SWITCH or IFS?",
             "html": "<p>Here are two different questions about the same frames.</p><ul><li><strong>Which code is it?</strong> The code is exactly P or V. Use SWITCH.</li><li><strong>How wide is it?</strong> \"More than 50\" is not one exact value. Use IFS.</li></ul>"
                     "<ol><li>D2 to D6 use IFS already. Click <strong>D2</strong> and read the formula.</li><li>In <strong>E2</strong>, type <strong>=SWITCH(C2,\"P\",\"Post\",\"V\",\"Van\",\"Check\")</strong> and fill it down.</li></ol>",
             "image": img("switch-or-ifs", "Two questions. Is it exactly this code? Use SWITCH. Is it more or less than a number? Use IFS"),
             "sheet": grid(table(["Order", "Width", "Send"], [["811", "40", "P"], ["812", "30", "P"], ["813", "60", "V"], ["814", "70", "V"], ["815", "20", "P"]]) | {"D1": "Box", "E1": "How"} | filled("D", '=IFS(B{r}>50,"Large",B{r}>25,"Medium",TRUE,"Small")', 2, 6), 5, 8, WF, target=at("E", 2, 6)),
             "excel": IFS_BOX,
             "after": "<p>With SWITCH, you write C2 only once. With IFS, you write B2 again in every test.</p>",
             "remember": rem(1)},
            {"type": "quiz", "title": "Predict the result", "ask": "B2 holds the number 3. What does =SWITCH(B2,1,\"Gold\",2,\"Silver\",\"No medal\") show?",
             "options": ["No medal", "Silver", "#N/A", "Gold"], "answer": 0, "explain": "3 is not in the list, so SWITCH shows the default."},
            {"type": "fill", "ask": "B2 holds a day code: Sa or Su. Fill in the gaps.",
             "code": ["=[[SWITCH]]([[B2]],", "\"Sa\",[[\"Saturday\"]],", "[[\"Su\"]],\"Sunday\",", "[[\"Weekday\"]])"], "extra": ["\"Sa\"", "IFS"],
             "explain": "First the cell to check, then the pairs, and the default at the end."},
            {"type": "code", "title": "Your turn: the wood",
             "html": "<p>The shop uses three kinds of wood: <strong>OA</strong> is Oak, <strong>PI</strong> is Pine and <strong>WA</strong> is Walnut.</p><p>In <strong>C2</strong>, show the name of the wood. For any other code, show <strong>Ask</strong>. Fill the formula down to C7.</p>",
             "sheet": grid(table(["Order", "Code", "Wood"], wood), 4, 9, W1, target=at("C", 2, 7)),
             "hint": "Start with =SWITCH(B2, and then write the pairs, such as \"OA\",\"Oak\".",
             "checks": [fn("C2", "SWITCH"), shows("C2:C7", [wname.get(c, "Ask") for _, c in wood], "Every order shows the right wood, and order 825 shows Ask")],
             "solution": down("C", '=SWITCH(B{r},"OA","Oak","PI","Pine","WA","Walnut","Ask")', 2, 7)},
            {"type": "code", "title": "Your turn: add the delivery",
             "html": "<p>Post costs <strong>6</strong> and the van costs <strong>15</strong>. If customers come to the shop, delivery costs <strong>0</strong>.</p><p>In <strong>D2</strong>, work out the total: the price <strong>plus</strong> the delivery. Use SWITCH for the delivery, and fill the formula down to D6.</p>",
             "sheet": grid(table(["Order", "How", "Price", "Total"], send), 5, 8, {"A": 62, "B": 62, "C": 62, "D": 66, "E": 50}, target=at("D", 2, 6)),
             "hint": "=C2+SWITCH(B2, ... ). Shop does not need a pair if the default is 0.",
             "checks": [fn("D2", "SWITCH"), shows("D2:D6", [int(p) + fee.get(h, 0) for _, h, p in send], "Every total has the right delivery price")],
             "solution": down("D", '=C{r}+SWITCH(B{r},"Post",6,"Van",15,0)', 2, 6)},
            {"type": "code", "title": "Find the mistake: Medium is missing",
             "html": "<p>Order 803 has the code M, but it shows a strange answer. The person who wrote the formula forgot one part. Fix <strong>C2</strong> and fill it down to C6.</p>",
             "sheet": grid(table(["Order", "Code", "Size"], codes) | filled("C", '=SWITCH(B{r},"S","Small","M","L","Large","Check")', 2, 6), 5, 8, W1, open=at("C", 2, 6), target=["C2"]),
             "hint": "Read the pairs. What goes with \"M\"?",
             "checks": [fn("C2", "SWITCH"), shows("C2:C6", ["Small", "Large", "Medium", "Small", "Check"], "The sizes are Small, Large, Medium, Small and Check")],
             "solution": down("C", '=SWITCH(B{r},"S","Small","M","Medium","L","Large","Check")', 2, 6)},
        ]})

    # ---------- Lesson 2: LET ----------
    p2 = price(0.02)
    long2 = "=IF(B{r}*C{r}*0.02>50,B{r}*C{r}*0.02*0.9,B{r}*C{r}*0.02)"
    two = [nice(a * 0.01 + (w + h) * 0.2) for a, (w, h) in zip(AREA, SIZE)]
    assert p2 == [40, 24, 96, 70, 12] and two == [38, 26, 76, 59, 16]
    prints = [["841", "10", "3"], ["842", "4", "5"], ["843", "20", "4"], ["844", "2", "8"], ["845", "15", "2"]]
    ptot = [int(n) * int(p) for _, n, p in prints]
    out.append({
        "id": "let-function", "title": "LET",
        "summary": "Give names to the parts of a formula, so that it is shorter, easier to read and quicker to change.",
        "steps": [
            {"type": "learn", "title": "A name for one part",
             "html": "<p>The price of a frame is its area multiplied by 0.02. The formula =B2*C2*0.02 works, but it does not say what B2*C2 is. LET gives that part a name.</p><!--term--><!--term--><!--term--><!--term-->"
                     "<ol><li>In <strong>D2</strong>, type <strong>=LET(area,B2*C2,area*0.02)</strong> and press <kbd>Enter</kbd>.</li><li>Fill the formula down to <strong>D6</strong>.</li></ol>",
             "terms": [term("LET"), term("Name"), term("Name value"), term("Calculation")],
             "image": img("let-three-parts", "The formula =LET(area,B2*C2,area*0.02) in three parts: the name area, its value B2*C2, and the calculation area*0.02"),
             "sheet": grid(table(FH + ["Price"], FRAMES), 5, 8, WF, target=at("D", 2, 6)),
             "excel": LET_BOX,
             "after": "<p>Read it aloud: let area be B2 times C2, then show area times 0.02. Do not put the name in quotation marks.</p>",
             "cheat": [{"code": "=LET(area,B2*C2,area*0.02)", "say": "Calls B2*C2 area, then multiplies it by 0.02"}],
             "remember": rem(5)},
            {"type": "learn", "title": "Write it once",
             "html": "<p>If a frame costs more than 50, the customer gets 10% off. Look at <strong>D2</strong>: the same sum, B2*C2*0.02, is there <strong>three</strong> times.</p>"
                     "<ol><li>In <strong>E2</strong>, type <strong>=LET(price,B2*C2*0.02,IF(price&gt;50,price*0.9,price))</strong> and fill it down to E6.</li><li>Compare columns D and E. The answers are the same.</li><li>The price goes up to <strong>0.03</strong>. Change it in <strong>E2</strong>. How many places do you need to change?</li></ol>",
             "image": img("let-write-it-once", "Without LET, B2*C2*0.02 is in the formula three times. With LET, it is there once and has the name price"),
             "sheet": grid(table(FH + ["Long", "LET"], FRAMES) | filled("D", long2, 2, 6), 6, 8, WF, target=at("E", 2, 6)),
             "excel": TWO_BOX,
             "after": "<p>In E2 you change one number. In D2 you would need to change three, and it is easy to forget one.</p>",
             "cheat": [{"code": "=LET(price,B2*C2*0.02,IF(price>50,price*0.9,price))", "say": "Works out the price once and uses it three times"}],
             "remember": rem(8)},
            {"type": "quiz", "ask": "What is the calculation in =LET(hours,C2-B2,hours*15)?",
             "options": ["hours*15", "C2-B2", "hours", "15"], "answer": 0, "explain": "The calculation is always the last part. C2-B2 is the value of the name hours."},
            {"type": "learn", "title": "Good names and bad names",
             "html": "<p>Some names do not work. Try three of them.</p>"
                     "<ol><li>In <strong>D2</strong>, type <strong>=LET(tax1,B2*0.2,B2+tax1)</strong> and press <kbd>Enter</kbd>. Read the message under the sheet. TAX1 is a real cell, far to the right!</li><li>Change <strong>tax1</strong> to <strong>tax</strong> in both places. Now it works.</li><li>In <strong>D3</strong>, type <strong>=LET(tax,B3*0.2,B3+tax)+tax</strong>. The last tax is outside the brackets.</li></ol>",
             "image": img("let-good-names", "Good names: area, price, tax, total_cost. Names that do not work: tax1 looks like a cell, 2nd starts with a number, unit price has a space"),
             "sheet": grid(table(["Order", "Price"], [["811", "40"], ["812", "25"], ["813", "90"]]) | {"D1": "With tax"}, 5, 6, WF, target=["D2", "D3"]),
             "excel": RULE_BOX,
             "after": "<p>D2 shows <strong>48</strong>. D3 shows <strong>#NAME?</strong>, because after the last bracket Excel does not know the name tax any more.</p>",
             "remember": rem(6, 7)},
            {"type": "learn", "title": "Two names",
             "html": "<p>A frame needs glass and wood. The glass depends on the area. The wood depends on all four sides.</p>"
                     "<ol><li>In <strong>D2</strong>, type<br><strong>=LET(glass,B2*C2*0.01,wood,(B2+C2)*0.2,glass+wood)</strong></li><li>Fill it down to D6.</li></ol>",
             "image": img("let-two-names", "A LET formula on three lines. Line 1: glass is B2*C2*0.01. Line 2: wood is (B2+C2)*0.2. Line 3: show glass+wood"),
             "sheet": grid(table(FH + ["Cost"], FRAMES), 5, 8, WF, target=at("D", 2, 6)),
             "after": "<p>For order 811, the glass costs 20 and the wood costs 18, so D2 shows <strong>38</strong>. The end of the formula, <strong>glass+wood</strong>, tells you the idea at once.</p>",
             "cheat": [{"code": "=LET(glass,B2*C2*0.01,wood,(B2+C2)*0.2,glass+wood)", "say": "Two names, each with its value, then the calculation"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "What does =LET(a,4,b,a+1,a*b) show?",
             "options": ["20", "4", "5", "#NAME?"], "answer": 0, "explain": "a is 4. b is a+1, so b is 5. The calculation is 4 × 5 = 20."},
            {"type": "fill", "ask": "B2 holds the price and C2 the number of frames. Orders over 200 get 5% off. Fill in the gaps.",
             "code": ["=LET([[total]],[[B2*C2]],", "IF(total>[[200]],", "total*0.95,[[total]]))"], "extra": ["\"total\"", "C2"],
             "explain": "First the name and its value, then the calculation. Names have no quotation marks."},
            {"type": "code", "title": "Your turn: the border",
             "html": "<p>A frame has a card border of 5 cm on every side. The card must be 10 cm wider and 10 cm higher than the picture.</p><p>In <strong>D2</strong>, work out the area of the card with LET. Use the names <strong>wide</strong> and <strong>high</strong>. Fill it down to D6.</p>",
             "sheet": grid(table(FH + ["Card"], FRAMES), 5, 8, WF, target=at("D", 2, 6)),
             "hint": "wide is B2+10 and high is C2+10. The calculation is wide*high.",
             "checks": [fn("D2", "LET"), shows("D2:D6", [(w + 10) * (h + 10) for w, h in SIZE], "Every order has the right area")],
             "solution": down("D", "=LET(wide,B{r}+10,high,C{r}+10,wide*high)", 2, 6)},
            {"type": "code", "title": "Your turn: prints with a discount",
             "html": "<p>The shop also sells prints. If an order costs <strong>more than 25</strong>, the customer pays <strong>4 less</strong>.</p><p>In <strong>D2</strong>, work out what each customer pays. Write B2*C2 only <strong>once</strong>. Fill the formula down to D6.</p>",
             "sheet": grid(table(["Order", "Prints", "Each", "To pay"], prints), 5, 8, WF, target=at("D", 2, 6)),
             "hint": "Give B2*C2 the name total. Then use IF: is total more than 25?",
             "checks": [fn("D2", "LET"), shows("D2:D6", [t - 4 if t > 25 else t for t in ptot], "Every customer pays the right price")],
             "solution": down("D", "=LET(total,B{r}*C{r},IF(total>25,total-4,total))", 2, 6)},
            {"type": "code", "title": "Find the mistake: the wrong order",
             "html": "<p>D2 should show the area multiplied by 0.02, but it shows <strong>#NAME?</strong>. A name is used <strong>before</strong> it gets its value. Fix <strong>D2</strong>: it should show 40.</p>",
             "sheet": grid(table(FH + ["Price"], FRAMES[:1]) | {"D2": "=LET(price,area*0.02,area,B2*C2,price)"}, 5, 5, WF, open=["D2"], target=["D2"]),
             "hint": "Put area and its value first. Then price can use it.",
             "checks": [fn("D2", "LET"), val("D2", 40, True)],
             "solution": ["D2: =LET(area,B2*C2,price,area*0.02,price)"]},
        ]})

    # ---------- Lesson 3: LAMBDA ----------
    W3 = {"A": 74, "B": 90, "C": 66, "D": 74, "E": 60}
    out.append({
        "id": "lambda-function", "title": "LAMBDA",
        "summary": "Write your own function, test it with real values, and fix the #CALC! and #VALUE! errors.",
        "steps": [
            {"type": "learn", "title": "Your own function",
             "html": BEYOND.format("LAMBDA is not in the list of MO-211 exam topics. At work, it saves a lot of copying.")
                     + "<p>SUM and MAX came with Excel. With LAMBDA, you make a function that Excel does not have. It is like a small machine: you put values in, and one answer comes out.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>In <strong>B2</strong>, type <strong>=LAMBDA(width,height,width*height)(40,50)</strong> and press <kbd>Enter</kbd>.</li><li>Change <strong>(40,50)</strong> to <strong>(30,40)</strong>. The machine is the same, but the values are new.</li></ol>",
             "terms": [term("LAMBDA"), term("Parameter"), term("Call")],
             "image": img("lambda-machine", "A machine called LAMBDA. The values 40 and 50 go in as width and height. The machine works out width*height, and 2000 comes out"),
             "sheet": grid({"A1": "Test", "A2": "Area"}, 4, 5, W3, fill=False, target=["B2"]),
             "excel": LAMBDA_BOX,
             "after": "<p>Excel puts 40 in the place of width and 50 in the place of height. The answer is <strong>2000</strong>. With the new values, it is <strong>1200</strong>.</p>",
             "cheat": [{"code": "=LAMBDA(width,height,width*height)(40,50)", "say": "Makes a function and runs it with 40 and 50"}],
             "remember": rem(9, 12)},
            {"type": "learn", "title": "Do not forget the call",
             "html": "<p>What happens when you make the machine, but put nothing in?</p><!--term-->"
                     "<ol><li>In <strong>D2</strong>, type <strong>=LAMBDA(width,height,width*height)</strong> with no call. You see an error.</li><li>Add <strong>(B2,C2)</strong> at the end. A call can use cells too.</li><li>Fill the formula down to <strong>D6</strong>.</li></ol>",
             "terms": [term("#CALC!")],
             "image": img("lambda-needs-a-call", "Without a call, the LAMBDA shows #CALC!. With the call (40,50) at the end, it shows 2000"),
             "sheet": grid(table(FH + ["Area"], FRAMES), 5, 8, WF, target=at("D", 2, 6)),
             "after": "<p>When you copy the formula, B2 and C2 change, but the LAMBDA stays the same.</p>",
             "cheat": [{"code": "=LAMBDA(width,height,width*height)(B2,C2)", "say": "Runs the function with the values in two cells"}]},
            {"type": "quiz", "ask": "Which part of =LAMBDA(price,price*1.2)(50) is the parameter?",
             "options": ["price, the first part", "50", "price*1.2", "LAMBDA"], "answer": 0, "explain": "The parameter is the name price. 50 is the value that you give it, and price*1.2 is the calculation."},
            {"type": "learn", "title": "The right values in the right order",
             "html": "<p>This function works out how much bigger a frame is than its picture.</p>"
                     "<ol><li>In <strong>B2</strong>, type <strong>=LAMBDA(frame,picture,frame-picture)(50,40)</strong>.</li><li>In <strong>B3</strong>, type it again, but with <strong>(40,50)</strong> at the end.</li><li>In <strong>B4</strong>, type it again, with only <strong>(50)</strong> at the end.</li></ol>",
             "image": img("lambda-order-matters", "The first value goes to the first parameter and the second value to the second. (50,40) gives 10. (40,50) gives -10. (50) gives #VALUE!"),
             "sheet": grid({"A1": "Values", "B1": "Answer", "A2": "50, 40", "A3": "40, 50", "A4": "only 50"}, 4, 6, W3, fill=False, target=["B2", "B3", "B4"]),
             "excel": PARTS_BOX,
             "after": "<p>B2 shows <strong>10</strong>. B3 shows <strong>-10</strong>: Excel does not know that you mixed up the values. B4 shows <strong>#VALUE!</strong>, because picture has no value.</p>",
             "remember": rem(10, 11)},
            {"type": "learn", "title": "LET inside LAMBDA",
             "html": "<p>Put the two ideas together. The price rule from the last lesson becomes a function: area times 0.02, with 10% off when the price is over 50.</p>"
                     "<ol><li>In <strong>D2</strong>, type<br><strong>=LAMBDA(width,height,LET(price,width*height*0.02,IF(price&gt;50,price*0.9,price)))(B2,C2)</strong></li><li>Fill it down to D6. Which two orders get 10% off?</li></ol>",
             "image": img("let-inside-lambda", "A LAMBDA with a LET inside. LAMBDA names the values that come from outside: width and height. LET names a step on the way: price"),
             "sheet": grid(table(FH + ["Price"], FRAMES), 5, 8, WF, target=at("D", 2, 6)),
             "after": "<p>Orders 813 and 814 get 10% off: <strong>86.4</strong> and <strong>63</strong>. This formula is long. In the next lesson, you save it once and give it a short name.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": "What does =LAMBDA(a,b,a*10+b)(3,4) show?",
             "options": ["34", "43", "70", "#CALC!"], "answer": 0, "explain": "a is 3 and b is 4, so 3 × 10 + 4 = 34. The call is there, so there is no #CALC!."},
            {"type": "fill", "ask": "Make a function that takes 15% off a price. Test it with 80. Fill in the gaps.",
             "code": ["=[[LAMBDA]]([[price]],", "[[price*0.85]])", "([[80]])"], "extra": ["80*0.85", "LET"],
             "explain": "The parameter first, then the calculation, and the call in its own brackets at the end."},
            {"type": "code", "title": "Your turn: the outside of the frame",
             "html": "<p>The wood of a frame goes on both sides of the picture. The outside width is the <strong>size</strong> plus <strong>two times</strong> the <strong>wood</strong>.</p><p>In <strong>D2</strong>, write a LAMBDA with two parameters, <strong>size</strong> and <strong>wood</strong>. Call it with B2 and C2, and fill it down to D5.</p>",
             "sheet": grid(table(["Order", "Size", "Wood", "Outside"], [["851", "40", "3"], ["852", "30", "5"], ["853", "60", "4"], ["854", "25", "2"]]), 5, 7, WF, target=at("D", 2, 5)),
             "hint": "The calculation is size+wood*2. The call is (B2,C2).",
             "checks": [fn("D2", "LAMBDA"), shows("D2:D5", [46, 40, 68, 29], "The outside sizes are 46, 40, 68 and 29")],
             "solution": down("D", "=LAMBDA(size,wood,size+wood*2)(B{r},C{r})", 2, 5)},
            {"type": "code", "title": "Your turn: from inches to centimetres",
             "html": "<p>Some customers measure their pictures in inches. One inch is 2.54 cm.</p><p>In <strong>B2</strong>, write a LAMBDA with <strong>one</strong> parameter, <strong>inches</strong>. Call it with A2 and fill it down to B5.</p>",
             "sheet": grid(table(["Inches", "Cm"], [["10"], ["20"], ["50"], ["8"]]), 4, 7, W3, target=at("B", 2, 5)),
             "hint": "=LAMBDA(inches, the calculation )(A2)",
             "checks": [fn("B2", "LAMBDA"), shows("B2:B5", [25.4, 50.8, 127, 20.32], "The sizes are 25.4, 50.8, 127 and 20.32 cm")],
             "solution": down("B", "=LAMBDA(inches,inches*2.54)(A{r})", 2, 5)},
            {"type": "code", "title": "Find the mistake: #VALUE!",
             "html": "<p>This function adds up all four sides of a frame, but it shows <strong>#VALUE!</strong>. Fix <strong>D2</strong> and fill it down to D6.</p>",
             "sheet": grid(table(FH + ["Sides"], FRAMES) | filled("D", "=LAMBDA(width,height,(width+height)*2)(B{r})", 2, 6), 5, 8, WF, open=at("D", 2, 6), target=["D2"]),
             "hint": "Count the parameters. Then count the values in the call.",
             "checks": [fn("D2", "LAMBDA"), shows("D2:D6", [(w + h) * 2 for w, h in SIZE], "Every order shows the length of its four sides")],
             "solution": down("D", "=LAMBDA(width,height,(width+height)*2)(B{r},C{r})", 2, 6)},
        ]})

    # ---------- Lesson 4: Name Your Own Function ----------
    FP = "=LAMBDA(width,height,width*height*0.02)"
    W4 = WF | {"D": 84}
    out.append({
        "id": "name-your-own-function", "title": "Name Your Own Function",
        "summary": "Save a LAMBDA in the Name Manager, use it like SUM in any cell, and change it everywhere at once.",
        "steps": [
            {"type": "learn", "title": "Give it a name",
             "html": BEYOND.format("Named functions are not in the list of MO-211 exam topics. They are very useful in a big workbook.")
                     + "<p>D2 has a LAMBDA that works. Now you save it, so that nobody has to type it again.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>Define Name</strong>.</li><li>Name: <strong>FRAMEPRICE</strong>. Comment: <strong>Price from width and height in cm</strong>.</li><li>Refers to: delete what is there and type <strong>=LAMBDA(width,height,width*height*0.02)</strong>. Leave out the call. Click <strong>OK</strong>.</li><li>In <strong>E2</strong>, type <strong>=FRAMEPRICE(B2,C2)</strong> and fill it down to E6.</li></ol>",
             "terms": [term("Named function"), term("Refers to"), term("Comment")],
             "image": img("save-a-function", "The New Name box. Name: FRAMEPRICE. Comment: Price from width and height in cm. Refers to: the LAMBDA with no call at the end"),
             "sheet": grid(table(FH + ["Test", "Price"], FRAMES) | {"D2": FP + "(B2,C2)"}, 6, 8, W4 | {"D": 64, "E": 74}, target=at("E", 2, 6), **NAMED),
             "excel": DEFINE_BOX,
             "after": "<p>FRAMEPRICE now works like SUM. In real Excel, it even shows in the list while you type its name, with your comment beside it. Capital letters make it easy to see, but you can choose small letters too.</p>",
             "cheat": [{"code": "=FRAMEPRICE(B2,C2)", "say": "Your own function, saved in the Name Manager"}],
             "remember": rem(13, 14)},
            {"type": "learn", "title": "Change it once",
             "html": "<p>Wood costs more this year. The price goes from 0.02 to <strong>0.03</strong>. There are five formulas on this sheet, and you do not need to change any of them.</p><!--term-->"
                     "<ol><li>Click <strong>Name Manager</strong>.</li><li>Click <strong>Edit</strong> beside FRAMEPRICE.</li><li>In Refers to, change <strong>0.02</strong> to <strong>0.03</strong>. Click <strong>OK</strong> and look at column D.</li></ol>",
             "terms": [term("Name Manager")],
             "image": img("change-it-once", "One change in the Name Manager, from 0.02 to 0.03. Arrows go to five cells, and all of them show the new price"),
             "sheet": grid(table(FH + ["Price"], FRAMES) | filled("D", "=FRAMEPRICE(B{r},C{r})", 2, 6), 5, 8, W4, named={"FRAMEPRICE": FP + "\nPrice from width and height in cm"}, **NAMED),
             "excel": EDIT_BOX,
             "after": "<p>All five prices changed at once. Order 811 went from 40 to <strong>60</strong>.</p>",
             "remember": rem(15)},
            {"type": "quiz", "ask": "You typed =LAMBDA(a,b,a+b)(2,3) in a cell to test it. What do you put in Refers to?",
             "options": ["=LAMBDA(a,b,a+b)", "=LAMBDA(a,b,a+b)(2,3)", "=LAMBDA", "(2,3)"], "answer": 0, "explain": "Leave out the call. You give the values later, each time you use the function."},
            {"type": "learn", "title": "Fill a whole column",
             "html": "<p>Your own function can spill too. Do you remember this from Section 3?</p>"
                     "<ol><li>In <strong>D2</strong>, type <strong>=FRAMEPRICE(B2:B6,C2:C6)</strong> and press <kbd>Enter</kbd>. Do not fill it down.</li><li>In <strong>F2</strong>, type <strong>=SUM(FRAMEPRICE(B2:B6,C2:C6))</strong>.</li></ol>",
             "image": img("own-function-spills", "One formula, =FRAMEPRICE(B2:B6,C2:C6), fills five cells with 40, 24, 96, 70 and 12"),
             "sheet": grid(table(FH + ["Price"], FRAMES) | {"F1": "Total"}, 6, 8, W4 | {"E": 24}, named={"FRAMEPRICE": FP}, target=["D2", "F2"], **NAMED),
             "excel": MOVE_BOX,
             "after": f"<p>The total is <strong>{sum(p2)}</strong>. You can put your function inside SUM, IF or any other function.</p>",
             "remember": rem(16)},
            {"type": "quiz", "ask": "=FRAMEPRICE(B2,C2) shows #NAME? in a new workbook. Why?",
             "options": ["The function is saved in another workbook", "The call is missing", "B2 and C2 are empty", "The formula needs F9"], "answer": 0, "explain": "A named function lives in one workbook. In the new one, Excel does not know the name."},
            {"type": "fill", "ask": "Put the steps in the right order.",
             "code": ["1. Write the LAMBDA in a cell and [[test]] it with real values.", "2. Copy it, but leave out the [[call]].", "3. Click Formulas > [[Define Name]].", "4. Paste the LAMBDA in [[Refers to]] and click OK."], "extra": ["Fill Down", "Comment"],
             "explain": "A test in a cell shows you mistakes at once. In the Name Manager, you do not see the answer."},
            {"type": "code", "title": "Your turn: the glass",
             "html": "<p>Glass costs the <strong>area multiplied by 0.01, plus 5</strong> for cutting.</p><ol><li>Make a named function called <strong>GLASSPRICE</strong>. It has two parameters: <strong>width</strong> and <strong>height</strong>.</li><li>Use it in <strong>D2</strong> with B2 and C2, and fill it down to D6.</li></ol>",
             "sheet": grid(table(FH + ["Glass"], FRAMES), 5, 8, W4, target=at("D", 2, 6), **NAMED),
             "hint": "Refers to is =LAMBDA(width,height,width*height*0.01+5). Test it in an empty cell first if you like.",
             "checks": [makes("GLASSPRICE", [[[40, 50], 25], [[10, 10], 6]], "GLASSPRICE gives the right price"), fn("D2", "GLASSPRICE"), shows("D2:D6", [nice(a * 0.01 + 5) for a in AREA], "Every order has the right glass price")],
             "solution": ["Define GLASSPRICE: =LAMBDA(width,height,width*height*0.01+5)", *down("D", "=GLASSPRICE(B{r},C{r})", 2, 6)]},
            {"type": "code", "title": "Your turn: a new tax rate",
             "html": "<p>The function <strong>WITHTAX</strong> adds 10% tax to a price. The tax is now <strong>15%</strong>.</p><p>Change the function in the <strong>Name Manager</strong>. Do not change the formulas in column C.</p>",
             "sheet": grid(table(["Order", "Price", "With tax"], [["811", "40"], ["812", "24"], ["813", "96"], ["814", "70"]]) | filled("C", "=WITHTAX(B{r})", 2, 5), 5, 7, W4 | {"C": 78}, named={"WITHTAX": "=LAMBDA(price,price*1.1)\nAdds the tax to a price"}, **NAMED),
             "hint": "Click Name Manager, then Edit. 10% tax is 1.1. What is 15% tax?",
             "checks": [makes("WITHTAX", [[[100], 115], [[20], 23]], "WITHTAX adds 15%"), fn("C2", "WITHTAX"), shows("C2:C5", [nice(p * 1.15) for p in (40, 24, 96, 70)], "Every price in column C has 15% tax")],
             "solution": ["Define WITHTAX: =LAMBDA(price,price*1.15)"]},
            {"type": "code", "title": "Find the mistake: too cheap",
             "html": "<p><strong>POSTPRICE</strong> should be <strong>3, plus 2 for each kilo</strong>. A parcel of 4 kilos should cost 11, but the sheet shows 9. Find the mistake in the <strong>Name Manager</strong> and fix it there.</p>",
             "sheet": grid(table(["Order", "Kilos", "Post"], [["811", "4"], ["812", "1"], ["813", "6"]]) | filled("C", "=POSTPRICE(B{r})", 2, 4), 5, 6, W4, named={"POSTPRICE": "=LAMBDA(kilos,3+2+kilos)\nPrice of the post from the weight in kilos"}, **NAMED),
             "hint": "Read the calculation: 3+2+kilos. Which sign should be different?",
             "checks": [makes("POSTPRICE", [[[4], 11], [[10], 23]], "POSTPRICE gives 11 for 4 kilos"), shows("C2:C4", [11, 5, 15], "The post costs 11, 5 and 15")],
             "solution": ["Define POSTPRICE: =LAMBDA(kilos,3+2*kilos)"]},
        ]})

    # ---------- Lesson 5: TODAY and NOW ----------
    W5 = {"A": 84, "B": 124, "C": 80, "D": 24, "E": 100, "F": 60}
    W5b = {"A": 62, "B": 98, "C": 80, "D": 24, "E": 98}
    pick = [["811", "19/3/2027"], ["812", "24/3/2027"], ["813", "2/4/2027"], ["814", "17/3/2027"]]
    away = [(date(int(d.split("/")[2]), int(d.split("/")[1]), int(d.split("/")[0])) - TODAY).days for _, d in pick]
    assert away == [2, 7, 16, 0]
    loans = [["Ana", "1/3/2027"], ["Ben", "10/3/2027"], ["Chloe", "15/2/2027"], ["Dev", "16/3/2027"]]
    out_days = [(TODAY - date(2027, m, d)).days for d, m in ((1, 3), (10, 3), (15, 2), (16, 3))]
    out.append({
        "id": "today-and-now", "title": "TODAY and NOW",
        "summary": "Use today's date in your formulas, know when it changes, and type a date that must stay the same.",
        "steps": [
            {"type": "learn", "title": "What day is it?",
             "html": "<p>Two functions read the clock of your computer.</p><!--term--><!--term-->" + CLOCK +
                     "<ol><li>In <strong>B1</strong>, type <strong>=TODAY()</strong> and press <kbd>Enter</kbd>.</li><li>In <strong>B2</strong>, type <strong>=NOW()</strong>.</li><li>In <strong>B3</strong>, type <strong>=TODAY()+7</strong> for the date one week from now.</li></ol>",
             "terms": [term("TODAY"), term("NOW")],
             "image": img("today-or-now", "TODAY gives the date only: 17/03/2027. NOW gives the date and the time: 17/03/2027 10:30"),
             "sheet": grid({"A1": "Today", "A2": "Now", "A3": "Next week"}, 3, 5, W5, fill=False, target=["B1", "B2", "B3"], bold=[], **DATES),
             "excel": TODAY_BOX,
             "after": "<p>There is nothing between the brackets, because these functions need nothing from you. Without the brackets, you see #NAME?.</p>" + RECAP,
             "cheat": [{"code": "=TODAY()", "say": "The date today"}, {"code": "=NOW()", "say": "The date and the time now"}],
             "remember": rem(17)},
            {"type": "learn", "title": "When do they change?",
             "html": "<p>NOW shows the time of the last calculation. It does not tick like a clock.</p><!--term-->"
                     "<ol><li>Look at the time in <strong>B2</strong>. Wait a few seconds. Nothing happens.</li><li>Click <strong>Calculate Now</strong> or press <kbd>F9</kbd>. On this page, the clock then goes on by 5 minutes.</li><li>Look at <strong>B1</strong>. The day is still the same, so TODAY does not change.</li></ol>",
             "terms": [term("Recalculate")],
             "image": img("now-is-not-a-clock", "NOW shows 10:30 and stays like that. After F9 it shows 10:35. The same file, opened the next day, shows a new date"),
             "sheet": grid({"A1": "Today", "A2": "Now", "B1": "=TODAY()", "B2": "=NOW()"}, 3, 5, W5, fill=False, bold=[], fmt={"B1": {"nf": "shortdate"}, "B2": {"nf": "custom", "code": "dd/mm/yyyy hh:mm"}}, adv=["dates", "calc", "clock", "arrays"]),
             "excel": F9_BOX,
             "after": "<p>If you open the file tomorrow, both cells show tomorrow's date. That is good for a report, but bad for an order date.</p>",
             "remember": rem(18)},
            {"type": "quiz", "ask": "You open a workbook with =NOW() at 9:00 and read it for an hour. You change nothing. What time does the cell show at 10:00?",
             "options": ["9:00", "10:00", "0:00", "#NAME?"], "answer": 0, "explain": "NOW changes only when Excel calculates. You changed nothing, so it still shows the time when the file was opened."},
            {"type": "learn", "title": "How many days to go?",
             "html": "<p>Customers want to know when their frames are ready. The date minus today gives the number of days.</p>"
                     "<ol><li>In <strong>E2</strong>, type <strong>=TODAY()</strong>.</li><li>In <strong>C2</strong>, type <strong>=B2-$E$2</strong>. The $ signs keep E2 in its place.</li><li>Fill it down to C5.</li><li>Now type <strong>20/3/2027</strong> in E2 to see how the sheet will look on that day.</li></ol>",
             "image": img("today-in-one-cell", "TODAY is in one cell, E2. Three formulas use $E$2. To try another day, you change only E2"),
             "sheet": grid(table(["Order", "Ready on", "Days"], pick) | {"E1": "Today"}, 5, 7, W5b, target=["E2", *at("C", 2, 5)], **DATES),
             "after": "<p>On 17 March, the answers are 2, 7, 16 and 0. On 20 March, two of them are below 0: those frames are ready. With TODAY() in every formula, you could not try another day so easily.</p>",
             "cheat": [{"code": "=B2-$E$2", "say": "The days from today (E2) to the date in B2"}],
             "remember": rem(20)},
            {"type": "learn", "title": "A date that must stay",
             "html": "<p>Somebody typed =TODAY() as the <strong>order date</strong>. Today it looks fine. Tomorrow it will be wrong!</p><!--term-->"
                     "<ol><li>Click <strong>B2</strong> and look at the formula bar. It holds a formula.</li><li>Type the date <strong>17/3/2027</strong> in B2 and press <kbd>Enter</kbd>.</li><li>Click B2 again. The formula is gone, so the date stays.</li></ol>",
             "terms": [term("Date stamp")],
             "image": img("stamp-or-formula", "An order on 17 March. With =TODAY(), the sheet shows 18 March the next day, which is wrong. With a typed date, it still shows 17 March"),
             "sheet": grid({"A1": "Order", "B1": "Ordered", "A2": "816", "B2": "=TODAY()"}, 3, 5, W5, fill=False, open=["B2"], target=["B2"], fmt={"B2": {"nf": "shortdate"}}, **DATES),
             "excel": STAMP_BOX,
             "after": "<p>Ask yourself: should this date move with the calendar? If yes, use TODAY. If no, type it.</p>",
             "remember": rem(19)},
            {"type": "quiz", "ask": "Which cell needs =TODAY() and not a typed date?",
             "options": ["The date at the top of a daily stock report", "The date on a bill", "The birthday of a customer", "The day when a parcel was sent"], "answer": 0, "explain": "The report should always show the current day. The other dates happened once, and they must not change."},
            {"type": "fill", "ask": "E2 holds today's date. Fill in the gaps.",
             "code": ["Today's date in E2: =[[TODAY()]]", "Days until the date in B2: =[[B2-$E$2]]", "The date in 30 days: =[[$E$2+30]]", "The date and the time: =[[NOW()]]"], "extra": ["$E$2-B2", "TODAY"],
             "explain": "The later date goes first, so that the answer is not below 0."},
            {"type": "code", "title": "Your turn: how long ago?",
             "html": "<p>Four people borrowed a sample frame.</p><ol><li>In <strong>E2</strong>, show today's date with a function.</li><li>In <strong>C2</strong>, work out how many days ago each person took a frame. Use E2 with $ signs, and fill it down to C5.</li></ol>",
             "sheet": grid(table(["Name", "Taken", "Days"], loans) | {"E1": "Today"}, 5, 7, W5b, target=["E2", *at("C", 2, 5)], **DATES),
             "hint": "Today is the later date, so it goes first: $E$2-B2.",
             "checks": [fn("E2", "TODAY"), chk("absolute_ref", "C2", "C2 uses $E$2", "C2 should use $E$2, with two $ signs. It shows {got}.", ref="E2"), shows("C2:C5", out_days, "The days are 16, 7, 30 and 1")],
             "solution": ["E2: =TODAY()", *down("C", "=$E$2-B{r}", 2, 5)]},
            {"type": "code", "title": "Your turn: who is late?",
             "html": "<p>A frame must come back after <strong>14 days</strong>. Today is in E2.</p><p>In <strong>C2</strong>, show <strong>Late</strong> if the person has had the frame for <strong>more than 14 days</strong>. If not, show <strong>OK</strong>. Fill it down to C5.</p>",
             "sheet": grid(table(["Name", "Taken", "Late?"], loans) | {"E1": "Today", "E2": "=TODAY()"}, 5, 7, W5b, target=at("C", 2, 5), fmt={"E2": {"nf": "shortdate"}}, **DATES),
             "hint": "Use IF. The test is $E$2-B2>14.",
             "checks": [shows("C2:C5", ["Late" if d > 14 else "OK" for d in out_days], "Ana and Chloe are late"), chk("absolute_ref", "C2", "C2 uses $E$2", "C2 should use $E$2, with two $ signs. It shows {got}.", ref="E2")],
             "solution": down("C", '=IF($E$2-B{r}>14,"Late","OK")', 2, 5)},
            {"type": "code", "title": "Find the mistake: the moving bill",
             "html": "<p>This bill was sent on <strong>17 March 2027</strong>. The customer has 30 days to pay. The date in <strong>B2</strong> will move every day, so the customer never has to pay! Fix it.</p>",
             "sheet": grid({"A1": "Bill", "B1": "901", "A2": "Sent", "B2": "=TODAY()", "A3": "Pay before", "B3": "=B2+30"}, 3, 5, W5 | {"A": 94}, fill=False, open=["B2"], target=["B2"], bold=["A1", "A2", "A3"], fmt={"B2": {"nf": "shortdate"}, "B3": {"nf": "shortdate"}}, **DATES),
             "hint": "Type the date in B2, in place of the formula.",
             "checks": [chk("no_formulas", "B2", "B2 holds a typed date, not a formula", "B2 still holds a formula. Type the date 17/3/2027."), looks("B2:B3", ["17/03/2027", "16/04/2027"], "The bill was sent on 17/03/2027, and the last day to pay is 16/04/2027")],
             "solution": ["B2: 17/3/2027"]},
        ]})

    # ---------- Lesson 6: WORKDAY and NETWORKDAYS ----------
    W6 = {"A": 58, "B": 96, "C": 56, "D": 96, "E": 24, "F": 98}
    begin = [["811", "15/3/2027", "3"], ["812", "17/3/2027", "3"], ["813", "18/3/2027", "5"], ["814", "19/3/2027", "10"]]
    bd = [date(2027, 3, d) for d in (15, 17, 18, 19)]
    ready = [workday(d, int(b[2])) for d, b in zip(bd, begin)]
    readyh = [workday(d, int(b[2]), FREE) for d, b in zip(bd, begin)]
    assert [d.day for d in ready] == [18, 22, 25, 2] and [d.day for d in readyh] == [18, 22, 25, 6]
    span = [["Ana", "15/3/2027", "19/3/2027"], ["Ben", "17/3/2027", "17/3/2027"], ["Chloe", "12/3/2027", "15/3/2027"], ["Dev", "22/3/2027", "31/3/2027"]]
    sd = [(date(2027, 3, a), date(2027, 3, b)) for a, b in ((15, 19), (17, 17), (12, 15), (22, 31))]
    nets, neth = [network(a, b) for a, b in sd], [network(a, b, FREE) for a, b in sd]
    assert nets == [5, 1, 2, 8] and neth == [5, 1, 2, 6]
    WN = {"A": 66, "B": 96, "C": 96, "D": 60, "E": 24, "F": 98}
    DD = {"adv": ["dates", "arrays"]}
    FMTD = {k: {"nf": "shortdate"} for k in at("D", 2, 5)}
    paper = [["861", "18/3/2027", "4"], ["862", "22/3/2027", "5"], ["863", "24/3/2027", "3"]]
    pdue = [workday(date(2027, 3, d), int(p[2]), FREE) for d, p in zip((18, 22, 24), paper)]
    shift = [["Ela", "1/3/2027", "31/3/2027"], ["Finn", "8/3/2027", "26/3/2027"], ["Gia", "25/3/2027", "30/3/2027"]]
    sdays = [network(date(2027, 3, a), date(2027, 3, b), FREE) for a, b in ((1, 31), (8, 26), (25, 30))]
    assert sdays == [21, 14, 2]
    out.append({
        "id": "workday-and-networkdays", "title": "WORKDAY and NETWORKDAYS",
        "summary": "Find a date that is some working days away, count working days, and leave out weekends and holidays.",
        "steps": [
            {"type": "learn", "title": "Three working days later",
             "html": "<p>A frame takes 3 days to make, but nobody works at the weekend. B2+3 counts Saturday and Sunday too. WORKDAY leaves them out.</p><!--term--><!--term-->"
                     "<ol><li>In <strong>D2</strong>, type <strong>=WORKDAY(B2,C2)</strong> and fill it down to D5.</li><li>You see numbers such as 46464. Do not worry!</li><li>Select <strong>D2:D5</strong>. In the <strong>Number format</strong> list, choose <strong>Short date</strong>.</li></ol>",
             "terms": [term("Working day"), term("WORKDAY")],
             "image": img("workday-jumps-the-weekend", "A calendar from Wednesday 17 to Monday 22 March. Thursday is day 1, Friday is day 2. Saturday and Sunday are left out. Monday is day 3"),
             "sheet": grid(table(["Order", "Start", "Days", "Ready"], begin), 5, 7, W6, target=at("D", 2, 5), **DD),
             "excel": FORMAT_BOX,
             "after": "<p>Order 812 starts on Wednesday 17 March. Three working days later is Monday <strong>22/03/2027</strong>, not Saturday 20 March.</p>",
             "cheat": [{"code": "=WORKDAY(B2,5)", "say": "The date five working days after B2"}],
             "remember": rem(22)},
            {"type": "quiz", "ask": "Today is Friday. What does =WORKDAY(today,1) give?",
             "options": ["Monday", "Saturday", "Friday", "Tuesday"], "answer": 0, "explain": "The next working day after Friday is Monday. The start date itself is not counted."},
            {"type": "learn", "title": "Count the working days",
             "html": "<p>Now the other way round: you know both dates, and you want the number of working days between them.</p><!--term-->"
                     "<ol><li>In <strong>D2</strong>, type <strong>=NETWORKDAYS(B2,C2)</strong> and fill it down to D5.</li><li>Look at Ben. He works on one day only, and Excel counts it.</li><li>Look at Chloe. She starts on a Friday and stops on the next Monday.</li></ol>",
             "terms": [term("NETWORKDAYS")],
             "image": img("workday-or-networkdays", "The week from Monday to Friday. WORKDAY from Monday with 4 gives Friday: Monday is not counted. NETWORKDAYS from Monday to Friday gives 5: both days are counted"),
             "sheet": grid(table(["Name", "From", "To", "Days"], span), 5, 7, WN, target=at("D", 2, 5), **DD),
             "excel": {"path": "Formulas > Date & Time > NETWORKDAYS", "note": BEYOND.format("The exam asks about WORKDAY. NETWORKDAYS is its partner, and you will need it at work.").replace("<p>", "").replace("</p>", "")},
             "after": "<p>Ana works from Monday to Friday: <strong>5</strong> days. C2-B2 would give 4, because it leaves out the first day.</p>",
             "cheat": [{"code": "=NETWORKDAYS(B2,C2)", "say": "Counts the working days from B2 to C2, with both dates"}],
             "remember": rem(21)},
            {"type": "learn", "title": "Leave out the holidays",
             "html": "<p>The shop is closed on Friday 26 and Monday 29 March. Excel does not know that, so you tell it.</p><!--term-->"
                     "<ol><li>Look at the dates in <strong>F2</strong> and <strong>F3</strong>. These are the holidays.</li><li>Change <strong>D2</strong> to <strong>=WORKDAY(B2,C2,$F$2:$F$3)</strong>. Tip: type F2:F3 and add the $ signs.</li><li>Fill it down to D5. Which order is ready later now?</li></ol>",
             "terms": [term("Holidays")],
             "image": img("list-your-holidays", "A calendar with the weekend and two holidays, 26 and 29 March, crossed out. The holidays are in the cells F2 and F3, and the formula uses $F$2:$F$3"),
             "sheet": grid(table(["Order", "Start", "Days", "Ready"], begin) | {"F1": "Holidays", "F2": dmy(FREE[0]), "F3": dmy(FREE[1])} | filled("D", "=WORKDAY(B{r},C{r})", 2, 5), 6, 7, W6, open=at("D", 2, 5), target=["D2"], fmt=FMTD, **DD),
             "excel": WEEKEND_BOX,
             "after": "<p>Order 814 moved from 02/04/2027 to <strong>06/04/2027</strong>. The holidays go in the third place in NETWORKDAYS too.</p>",
             "cheat": [{"code": "=WORKDAY(B2,C2,$F$2:$F$3)", "say": "Leaves out weekends and the holidays in F2 and F3"}],
             "remember": rem(23)},
            {"type": "quiz", "title": "Predict the result", "ask": "B2 is a Monday and C2 is the Friday of the same week. The Wednesday is a holiday, and its date is in F2. What does =NETWORKDAYS(B2,C2,F2) show?",
             "options": ["4", "5", "3", "#VALUE!"], "answer": 0, "explain": "Monday to Friday is 5 days with both ends. Take away the holiday, and 4 are left."},
            {"type": "fill", "ask": "The start date is in B2, and the holidays are in F2 and F3. Fill in the gaps.",
             "code": ["The date 10 working days after B2: =[[WORKDAY]](B2,10,$F$2:$F$3)", "The working days from B2 to C2: =[[NETWORKDAYS]](B2,C2,[[$F$2:$F$3]])", "The date 2 working days before B2: =WORKDAY(B2,[[-2]])"], "extra": ["F2:F3", "2"],
             "explain": "WORKDAY gives a date. NETWORKDAYS gives a number of days."},
            {"type": "code", "title": "Your turn: when does the paper come?",
             "html": "<p>The shop orders new paper. The holidays are in <strong>F2</strong> and <strong>F3</strong>.</p><ol><li>In <strong>D2</strong>, find the date when each order comes. Column C has the working days. Leave out the holidays.</li><li>Fill it down to D4, and show the answers as <strong>short dates</strong>.</li></ol>",
             "sheet": grid(table(["Order", "Ordered", "Days", "Comes"], paper) | {"F1": "Holidays", "F2": dmy(FREE[0]), "F3": dmy(FREE[1])}, 6, 6, W6, target=at("D", 2, 4), **DD),
             "hint": "Use WORKDAY with three parts. Put $ signs in $F$2:$F$3. Then choose Short date from the Number format list.",
             "checks": [fn("D2", "WORKDAY"), shows("D2:D4", [serial(d) for d in pdue], "Every order has the right date") | {"show": "dd/mm/yyyy"}, looks("D2:D4", [full(d) for d in pdue], "The answers look like dates")],
             "solution": [*down("D", "=WORKDAY(B{r},C{r},$F$2:$F$3)", 2, 4), "Format D2:D4: Short date"]},
            {"type": "code", "title": "Your turn: how many days did they work?",
             "html": "<p>Three people help in the shop in March. They do not work at weekends or on the two holidays.</p><p>In <strong>D2</strong>, count the days for each person, and fill the formula down to D4.</p>",
             "sheet": grid(table(["Name", "From", "To", "Days"], shift) | {"F1": "Holidays", "F2": dmy(FREE[0]), "F3": dmy(FREE[1])}, 6, 6, WN, target=at("D", 2, 4), **DD),
             "hint": "NETWORKDAYS has the same three parts: start, end, holidays.",
             "checks": [fn("D2", "NETWORKDAYS"), shows("D2:D4", sdays, "The days are 21, 14 and 2")],
             "solution": down("D", "=NETWORKDAYS(B{r},C{r},$F$2:$F$3)", 2, 4)},
            {"type": "code", "title": "Find the mistake: the holidays move",
             "html": "<p>The first date is right, but the other three are wrong. The formula was filled down, and the holidays moved with it. Fix <strong>D2</strong> and fill it down to D5.</p>",
             "sheet": grid(table(["Order", "Start", "Days", "Ready"], [["871", "22/3/2027", "5"], ["872", "23/3/2027", "5"], ["873", "24/3/2027", "5"], ["874", "25/3/2027", "5"]]) | {"F1": "Holidays", "F2": dmy(FREE[0]), "F3": dmy(FREE[1])} | {f"D{r}": f"=WORKDAY(B{r},C{r},F{r}:F{r + 1})" for r in range(2, 6)}, 6, 7, W6, open=at("D", 2, 5), target=["D2"], fmt=FMTD, **DD),
             "hint": "Click D3 and look at the last part. It should still be F2:F3.",
             "checks": [chk("uses_ref", "D2", "D2 uses $F$2:$F$3", "{got}.", refs=["$F$2", "$F$3"]), shows("D2:D5", [serial(workday(date(2027, 3, d), 5, FREE)) for d in (22, 23, 24, 25)], "All four dates leave out both holidays") | {"show": "dd/mm/yyyy"}],
             "solution": down("D", "=WORKDAY(B{r},C{r},$F$2:$F$3)", 2, 5)},
        ]})

    # ---------- Lesson 7: Quiz and project ----------
    rp = {"REPAIRPRICE": REPAIR + "\nPrice from hours and materials, with 10% off over 250"}
    item, pr, due, lf = filled("H", ITEM_F, 2, 9) | {"H1": "Item"}, filled("I", PRICE_F, 2, 9) | {"I1": "Price"}, filled("J", DUE_F, 2, 9) | {"J1": "Due"}, filled("K", LEFT_F, 2, 9) | {"K1": "Days left"}
    out.append({
        "id": "oak-lane-furniture-repairs", "title": "Quiz and Project: Oak Lane Furniture Repairs",
        "summary": "Check the whole section with a quiz, then build a job list for a furniture shop with your own price function.",
        "steps": [
            {"type": "learn", "title": "Section 4 in a nutshell",
             "html": "<ul><li><strong>SWITCH</strong> turns a code into an answer. The default is for everything else.</li><li><strong>LET</strong> gives names to parts of a formula.</li><li><strong>LAMBDA</strong> makes your own function. Save it in the <strong>Name Manager</strong> to use it everywhere.</li>"
                     "<li><strong>TODAY</strong> and <strong>NOW</strong> change when Excel calculates. A typed date does not.</li><li><strong>WORKDAY</strong> gives a date, and <strong>NETWORKDAYS</strong> counts days. Both leave out weekends and your list of holidays.</li></ul>",
             "remember": rem(24)},
            {"type": "quiz", "ask": "Which question can SWITCH answer best?",
             "options": ["Which country goes with the code FR?", "Is the price more than 100?", "Is the date before today?", "How many names are in the list?"], "answer": 0, "explain": "FR is one exact value. For more than and before, use IF or IFS."},
            {"type": "quiz", "ask": "Why does Excel not accept =LET(q1,B2,q2,C2,q1+q2)?",
             "options": ["q1 and q2 look like cells", "The names are too short", "LET can have only one name", "There is no call at the end"], "answer": 0, "explain": "Q1 and Q2 are real cells. Names such as first and second work well."},
            {"type": "quiz", "ask": "A cell with a LAMBDA shows #CALC!. What is missing?",
             "options": ["The values in brackets at the end", "The default", "The name of the function", "The $ signs"], "answer": 0, "explain": "The function is there, but nobody called it. Add the values, such as (40,50)."},
            {"type": "quiz", "title": "Predict the result", "ask": "ADDPOST is =LAMBDA(price,price+6). What does =ADDPOST(ADDPOST(10)) show?",
             "options": ["22", "16", "26", "#VALUE!"], "answer": 0, "explain": "The inside works first: 10 + 6 = 16. Then 16 + 6 = 22."},
            {"type": "quiz", "ask": "A shop writes =TODAY() on every bill as the date of sale. What goes wrong?",
             "options": ["Old bills show a new date each day", "The bill shows the time too", "The bill shows #NAME?", "Nothing, this is the best way"], "answer": 0, "explain": "TODAY changes with the calendar. The date of sale must be typed, or made with Ctrl + ;."},
            {"type": "quiz", "ask": "A job starts on Monday and takes until Friday of the same week. Which formula gives 5?",
             "options": ["=NETWORKDAYS(Monday,Friday)", "=Friday-Monday", "=WORKDAY(Monday,5)", "=WORKDAY(Monday,Friday)"], "answer": 0, "explain": "NETWORKDAYS counts both ends. Friday minus Monday is 4, and WORKDAY gives a date."},
            {"type": "code", "title": "Project, part 1: what is it?",
             "html": "<p><strong>Oak Lane Furniture Repairs.</strong> The shop writes a code for each job: <strong>C</strong> is Chair, <strong>T</strong> is Table and <strong>B</strong> is Bookcase.</p><p>In <strong>H2</strong>, show the item. For any other code, show <strong>Check</strong>. Fill the formula down to H9.</p>",
             "sheet": jobs({"H1": "Item"}, at("H", 2, 9), cols=8),
             "hint": "=SWITCH(C2, three pairs, and the default.",
             "checks": [fn("H2", "SWITCH"), shows("H2:H9", ITEMS, "Every job shows its item, and job 706 shows Check")],
             "solution": down("H", ITEM_F, 2, 9)},
            {"type": "code", "title": "Project, part 2: the price of one job",
             "html": "<p>One hour of work costs <strong>25</strong>. The customer also pays for the materials. If the total is <strong>more than 250</strong>, the customer gets <strong>10% off</strong>.</p><p>In <strong>I2</strong>, work out the price of job 701 with <strong>LET</strong>. Use the name <strong>total</strong>.</p>",
             "sheet": jobs({"H1": "Item", "I1": "Price"} | item, ["I2"], cols=9),
             "hint": "total is F2*25+G2. The calculation is an IF. For 10% off, multiply by 0.9.",
             "checks": [fn("I2", "LET"), val("I2", 118, True)],
             "solution": [f"I2: {LET_F}"]},
            {"type": "code", "title": "Project, part 3: test your own function",
             "html": "<p>Now make a function from the same rule. It has two parameters: <strong>hours</strong> and <strong>materials</strong>.</p><p>In <strong>I2</strong>, write the <strong>LAMBDA</strong> and test it with <strong>12</strong> hours and <strong>60</strong> of materials. The answer should be 324.</p>",
             "sheet": jobs({"H1": "Item", "I1": "Test"} | item, ["I2"], cols=9),
             "hint": "Start with =LAMBDA(hours,materials,LET(total,hours*25+materials, ... and end with (12,60).",
             "checks": [fn("I2", "LAMBDA"), val("I2", 324, True)],
             "solution": [f"I2: {REPAIR}(12,60)"]},
            {"type": "code", "title": "Project, part 4: save it and use it",
             "html": "<p>Your test in <strong>I2</strong> works.</p><ol><li>Save the function with the name <strong>REPAIRPRICE</strong>. Leave out the call (12,60).</li><li>In <strong>I2</strong>, use it with the hours and the materials of job 701. Fill it down to I9.</li><li>In <strong>I11</strong>, add up all the prices.</li></ol>",
             "sheet": jobs({"H1": "Item", "I1": "Price", "H11": "Total", "I2": REPAIR + "(12,60)"} | item, [*at("I", 2, 9), "I11"], cols=9, open=["I2"], names=True, adv=["dates", "functions", "arrays"]),
             "hint": "Copy the LAMBDA from the formula bar before you click Define Name. The formula in I2 is =REPAIRPRICE(F2,G2).",
             "checks": [makes("REPAIRPRICE", [[[4, 18], 118], [[12, 60], 324], [[10, 0], 250]], "REPAIRPRICE gives the right price"), fn("I2", "REPAIRPRICE"), shows("I2:I9", PRICES, "Every job has the right price"), val("I11", 1615.5, True)],
             "solution": [f"Define REPAIRPRICE: {REPAIR}", *down("I", PRICE_F, 2, 9), "I11: =SUM(I2:I9)"]},
            {"type": "code", "title": "Project, part 5: when is it ready?",
             "html": "<p>Column E has the number of <strong>working days</strong> for each job. The shop is closed at weekends and on the two holidays in <strong>L4</strong> and <strong>L5</strong>.</p><p>In <strong>J2</strong>, find the date when the job is ready. Fill it down to J9, and show <strong>short dates</strong>.</p>",
             "sheet": jobs(item | pr | {"J1": "Due"} | SIDE, at("J", 2, 9), named=rp, names=True, adv=["dates", "functions", "arrays"], bold=[*[f"{c}1" for c in "ABCDEFGHIJL"], "L3"]),
             "hint": "=WORKDAY(start, days, holidays). Lock the holidays with $ signs.",
             "checks": [fn("J2", "WORKDAY"), shows("J2:J9", [serial(d) for d in DUE], "Every job has the right date") | {"show": "dd/mm/yyyy"}, looks("J2:J9", [full(d) for d in DUE], "The answers look like dates")],
             "solution": [*down("J", DUE_F, 2, 9), "Format J2:J9: Short date"]},
            {"type": "code", "title": "Project, part 6: how many days are left?",
             "html": "<p>Today is in <strong>L2</strong>. It is a typed date, so your answers will match ours.</p><p>In <strong>K2</strong>, count the working days from today to the due date. Leave out the holidays. If the due date is <strong>before</strong> today, show <strong>Passed</strong>. Fill it down to K9.</p>",
             "sheet": jobs(item | pr | due | {"K1": "Days left"} | SIDE, at("K", 2, 9), named=rp, names=True, fmt=JOB_FMT, adv=["dates", "functions", "arrays"], bold=[*[f"{c}1" for c in "ABCDEFGHIJKL"], "L3"]),
             "hint": "Start with =IF(J2<$L$2,\"Passed\", and then use NETWORKDAYS.",
             "checks": [fn("K2", "NETWORKDAYS"), shows("K2:K9", left(TODAY), "Jobs 701 and 702 show Passed, and the other jobs show the days left")],
             "solution": down("K", LEFT_F, 2, 9)},
            {"type": "code", "title": "Project, part 7: some changes",
             "html": "<p>All your formulas are on this sheet. Two things change.</p><ol><li>The shop now repairs <strong>desks</strong> too. Add <strong>D</strong> and <strong>Desk</strong> to the formula in <strong>H2</strong>, and fill it down to H9. Keep the default.</li><li>It is now <strong>Monday 22 March 2027</strong>. Change the date in <strong>L2</strong>. Look at the last column.</li></ol>",
             "sheet": jobs(item | pr | due | lf | SIDE, ["H2", "L2"], open=[*at("H", 2, 9), "L2"], named=rp, names=True, fmt=JOB_FMT, adv=["dates", "functions", "arrays"], bold=[*[f"{c}1" for c in "ABCDEFGHIJKL"], "L3"]),
             "hint": "Put \"D\",\"Desk\", in front of \"Check\". Type the date as 22/3/2027.",
             "checks": [shows("H2:H9", ["Desk" if i == "Check" else i for i in ITEMS], "Job 706 is a Desk"), chk("uses_function", "H9", "H9 uses SWITCH", "Fill the formula down to H9.", name="SWITCH"), shows("K2:K9", left(LATER), "Four jobs show Passed, and the others show fewer days")],
             "solution": [*down("H", DESK_F, 2, 9), "L2: 22/3/2027"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do the whole project again in Excel. You need Microsoft 365, Excel 2024 or Excel for the web.</li>"
                     "<li>Save your file and compare it with the model answer.</li></ol>"},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    balance(data["lessons"])
    used = [(t["word"], t["say"]) for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(said) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-4.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-4.json", sum(len(x["steps"]) for x in data["lessons"]), "steps", sum(s["type"] == "code" for x in data["lessons"] for s in x["steps"]), "tasks")


if __name__ == "__main__":
    main()
