"""Builds content/excel-advanced/section-2.json (Excel Advanced, Section 2 Working with Text). Run: python3 scripts/make_excel_advanced_section2.py
Diagrams: scripts/make_excel_advanced_diagrams.py. Notes: scripts/make_excel_advanced_notes2.py. Practice files: scripts/make_excel_advanced_practice.py 2.
Test the tasks with: node scripts/test_excel_tasks.js excel-advanced

Syllabus: Cambridge International AS & A Level IT (9626), section 8: take characters out of text (LEFT, RIGHT, MID, FIND), take a number out of text, join text.
LEN and TRIM are extra. All data and tasks are original. The key word cards (T) and Remember sentences (REM) are as Mark approved them on 22 Dec 2026: do not
reword them. Every formula result in the text was worked out by the page engine and by LibreOffice (22 Dec 2026).
Microsoft support pages: FIND is case-sensitive, has no wildcards, and gives #VALUE! when the text is not there."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import XC, img, sheet, col, balance  # noqa: E402


# ---------- Checks ----------
def grid(cells, rows, label=None):
    """Every cell holds a formula and shows exactly this text or number: an extra space or a wrong capital letter fails."""
    return fix(chk("values", cells, label or f"{cells} holds formulas with the right answers", "{got}.", is_=rows, formula=True, exact=True))


def one(vals):
    return [[v] for v in vals]


def fn(cell, name):
    return chk("uses_function", cell, f"{cell} uses {name}", f"{cell} should use {name}. It shows {{got}}.", name=name)


def down(letter, formula, a, b):
    """Solution lines or cells for a formula copied down: {r} is the row."""
    return [f"{letter}{r}: {formula.replace('{r}', str(r))}" for r in range(a, b + 1)]


def filled(letter, formula, a, b):
    return {f"{letter}{r}": formula.replace("{r}", str(r)) for r in range(a, b + 1)}


def table(heads, rows):
    """{"A1": heads[0], ...} with the rows under the headings."""
    return {f"{'ABCDEFGHI'[c]}{r}": v for r, row in enumerate([heads] + rows, 1) for c, v in enumerate(row) if v}


# ---------- Key word cards and Remember sentences, as approved (22 Dec 2026) ----------
T = {
    "Character": ("One letter, digit, space or symbol.", "TR-08 has 5 characters", None),
    "LEFT": ("Takes characters from the start of the text.", "=LEFT(A2,2)", "LEFT"),
    "RIGHT": ("Takes characters from the end of the text.", "=RIGHT(A2,1)", "RIGHT"),
    "MID": ("Takes characters from inside the text.", "=MID(A2,4,3)", "MID"),
    "Start position": ("The number of the first character that MID takes.", "=MID(A2,4,3)", "4"),
    "FIND": ("Tells you the position of a character or word in the text.", '=FIND("-",A2)', "FIND"),
    "Case-sensitive": ("Capital and small letters count as different.", "\u201cA\u201d is not \u201ca\u201d", None),
    "Separator": ("A character that splits text into parts, such as a space or a dash.", "the space in Ana Silva", None),
    "Function inside a function": ("The inner function works first and gives its answer to the outer one.", '=LEFT(A2,FIND(" ",A2)-1)', 'FIND(" ",A2)'),
    "Concatenate": ("To join pieces of text together. In Excel, use &amp;.", "=A2&B2", "&"),
    "Text in quotes": ("Words, spaces or symbols you add to a formula yourself.", '=A2&" "&B2', '" "'),
    "LEN": ("Counts the characters in a cell, including spaces.", "=LEN(A2)", "LEN"),
    "TRIM": ("Removes extra spaces and leaves one space between words.", "=TRIM(A2)", "TRIM"),
    "Extra space": ("A space that should not be there. It is often hard to see.", "\u201cRed \u201d is not \u201cRed\u201d", None),
    "Text number": ("Digits that Excel treats as text, so SUM leaves them out.", "\u201c0450\u201d", None),
    "VALUE": ("Turns digits stored as text into a real number.", '=VALUE("0450") gives 450', "VALUE"),
}


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


REM = [None,
       "Spaces, dashes and symbols all count as characters.",
       "LEFT counts from the start. RIGHT counts from the end.",
       "If you leave out the number, LEFT and RIGHT take one character.",
       "MID needs three things: the text, where to start and how many characters.",
       "The first character is number 1, not 0.",
       "FIND gives a position, which is a number. It does not give the text.",
       "FIND shows the first match only.",
       "If the text is not there, FIND shows #VALUE!. Check your capital letters.",
       "To take the first word, find the space and subtract 1.",
       "To take what comes after the space, start at the space plus 1.",
       "Use FIND when the parts have different lengths.",
       "&amp; does not add a space. Add one yourself with \" \".",
       "Put quotes round text you type, but not round cell references.",
       "A joined number loses its format: $4.50 becomes 4.5.",
       "If a lookup cannot find a word you can see, check for extra spaces.",
       "TRIM never removes the single spaces between words.",
       "To remove the first 3 characters: =RIGHT(A2,LEN(A2)-3).",
       "LEFT, RIGHT and MID always give text, even when you see digits.",
       "Use VALUE before you add up numbers taken from text.",
       "Take out the digits first: VALUE(\"25 kg\") shows #VALUE!."]


def rem(*n):
    return [REM[k] for k in n]


# ---------- "In Excel" and "Exam tip" boxes ----------
TEXT_BOX = {"path": "Formulas > Function Library > Text",
            "note": "This menu lists every text function. Choose one and Excel opens a box with a space for each part. You can also type the formula yourself, as on this page."}
MID_BOX = {"path": "Formulas > Function Library > Text > MID",
           "note": "The box calls the three parts <strong>Text</strong>, <strong>Start_num</strong> and <strong>Num_chars</strong>. They are in the same order as in the formula."}
FIND_BOX = {"path": "Formulas > Function Library > Text > FIND",
            "note": "Excel also has <strong>SEARCH</strong>. It works like FIND, but capital and small letters count as the same."}
JOIN_BOX = {"path": "Formulas > Function Library > Text > CONCAT",
            "note": "The function <strong>CONCAT</strong> joins text too: <strong>=CONCAT(A2,\" \",B2)</strong>. Older files may use <strong>CONCATENATE</strong>. On this page, use <strong>&amp;</strong>, which works in every version of Excel."}
TRIM_BOX = {"path": "Formulas > Function Library > Text > TRIM",
            "note": "Text copied from a web page can hold a special kind of space that TRIM does not remove. If TRIM seems to do nothing, delete that space by hand."}
VALUE_BOX = {"path": "Formulas > Function Library > Text > VALUE",
             "note": "Look at the cell for a clue. Excel puts text on the <strong>left</strong> of a cell and numbers on the <strong>right</strong>, unless someone has changed the alignment."}
EXAM_FIND = {"exam": True, "title": "Exam tip: look at every row",
             "note": "Before you choose a function, look down the whole column. If each part always has the same number of characters, LEFT, RIGHT and MID are enough. If the length changes, you need FIND as well."}
EXAM_VALUE = {"exam": True, "title": "Exam tip: is it a real number?",
              "note": "If a question asks you to extract a number and then use it in a calculation, put VALUE round your formula. Then check that SUM does not show 0."}

# ---------- Data (all made up) ----------
TREES = table(["Tree tag", "Tree", "Side"], [["OAK-17-N"], ["ELM-04-S"], ["ASH-29-N"], ["FIR-11-E"]])
BIKES = table(["Bike code", "Type", "Size"], [["MTB-27-RED"], ["BMX-20-BLUE"], ["CTY-28-GREEN"]])
MAILS = table(["Email", "Position of @"], [["mia@club.example"], ["omar@club.example"], ["jo@club.example"]])
NAMES = [("Ana", "Silva"), ("Mohammed", "Khan"), ("Li", "Wong"), ("Chloe", "Martin")]
FULLN = table(["Full name", "First name", "Surname"], [[f"{a} {b}"] for a, b in NAMES])
SPLITN = table(["First name", "Surname", "Full name"], [[a, b] for a, b in NAMES])

# The exam workbook: (code, customer as typed)
PARCELS = [("LIS-0450-X", "  Ana Silva"), ("OSL-1200-S", "Erik  Berg "), ("CAI-0085-X", "Mona   Farid"), ("LIM-2300-S", " Luis Vega"), ("OSL-0640-X", "Ingrid Dahl  "),
           ("LIS-0975-S", "Rui  Costa"), ("CAI-1510-S", " Omar  Nasser "), ("LIM-0305-X", "Rosa Quispe ")]
CLEAN = [" ".join(n.split()) for _, n in PARCELS]
LAST = 3 + len(PARCELS)
P_HEADS = {"A1": "Parcel Depot", "A3": "Code", "B3": "Customer", "C3": "City", "D3": "Weight (g)", "E3": "Service", "F3": "Clean name", "G3": "First name", "H3": "Surname", "I3": "Label", f"A{LAST + 1}": "Total"}
P_ONE = {"C": "=LEFT(A{r},3)", "D": "=VALUE(MID(A{r},5,4))", "E": "=RIGHT(A{r},1)"}
P_TWO = {"F": "=TRIM(B{r})", "G": '=LEFT(F{r},FIND(" ",F{r})-1)', "H": '=MID(F{r},FIND(" ",F{r})+1,50)', "I": '=H{r}&", "&G{r}&" ("&C{r}&")"'}
P_TOTAL = {f"D{LAST + 1}": f"=SUM(D4:D{LAST})"}
WEIGHTS = [int(c[4:8]) for c, _ in PARCELS]


def parcels(one_=False, two_=False):
    """The Parcel Depot cells. one_, two_: with the formulas of part 1 and part 2. Part 1 alone leaves out the part 2 headings."""
    cells = dict(P_HEADS)
    for r, (code, name) in enumerate(PARCELS, 4):
        cells |= {f"A{r}": code, f"B{r}": name}
    for on, part in ((one_, P_ONE), (two_, P_TWO)):
        if on:
            for c, f in part.items():
                cells |= filled(c, f, 4, LAST)
    return cells | (P_TOTAL if one_ else {})


P_BOLD = [k for k in P_HEADS]
P_W = {"A": 112, "B": 128, "C": 60, "D": 88, "E": 72, "F": 120, "G": 92, "H": 84, "I": 152}


def lessons():
    out = []
    kw = {"fill": True, "adv": ["f4"]}
    h3 = ["A1", "B1", "C1"]

    # ---------- Lesson 1: LEFT and RIGHT ----------
    trees = sheet(TREES, 4, 6, bold=h3, widths={"A": 104}, target=col("B", 2, 5) + col("C", 2, 5), **kw)
    out.append({
        "id": "left-and-right", "title": "LEFT and RIGHT",
        "summary": "Take characters from the start or the end of a piece of text, such as the first three letters of a code.",
        "steps": [
            {"type": "learn", "title": "Codes hold more than one fact",
             "html": "<p>A park gives every tree a tag, such as <strong>OAK-17-N</strong>. One short code holds three facts: the kind of tree (OAK), its number (17) and its side of the park (N for north).</p>"
                     "<p>To sort or count the trees by kind, you need each fact in its <strong>own cell</strong>. Excel has functions that take text apart. They work by counting characters.</p><!--term-->",
             "terms": [term("Character")],
             "image": img("text-code-positions", "The code OAK-17-N in eight numbered boxes, one for each character. LEFT with 3 takes OAK from the start, and RIGHT with 1 takes N from the end"),
             "remember": rem(1)},
            {"type": "quiz", "ask": "How many characters are in the text BUS 7A?",
             "options": ["6", "5", "4", "2"], "answer": 0, "explain": "There are 3 letters, 1 space, 1 digit and 1 more letter. The space counts too."},
            {"type": "learn", "title": "From the start or from the end",
             "html": "<p>Both functions need two things: the text, and how many characters to take.</p><!--term--><!--term-->"
                     "<p>In <strong>B2</strong>, type <strong>=LEFT(A2,3)</strong>. In <strong>C2</strong>, type <strong>=RIGHT(A2,1)</strong>. Then fill each one down to row 5.</p>",
             "terms": [term("LEFT"), term("RIGHT")],
             "sheet": trees, "excel": TEXT_BOX,
             "after": "<p>Row 2 shows <strong>OAK</strong> and <strong>N</strong>. The tag in A2 has not changed: the functions copy characters out of it.</p>",
             "cheat": [{"code": "=LEFT(A2,3)", "say": "The first 3 characters of A2"}, {"code": "=RIGHT(A2,1)", "say": "The last character of A2"}],
             "remember": rem(2)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2 holds PINE-24. What does =RIGHT(A2,2) show?",
             "options": ["24", "42", "PI", "-2"], "answer": 0, "explain": "RIGHT takes the last 2 characters. It counts from the end, but the characters stay in the same order, so you see 24 and not 42."},
            {"type": "learn", "title": "Leave out the number",
             "html": "<p>The number of characters is optional. <strong>=LEFT(A2)</strong> gives the first character only. This is handy for <strong>initials</strong>.</p>"
                     "<p>Try it in <strong>B2</strong>, then fill down.</p>",
             "sheet": sheet(table(["Name", "Initial"], [["Yusuf"], ["Greta"], ["Hana"]]), 3, 5, bold=h3, target=col("B", 2, 4), **kw),
             "after": "<p>The initials are Y, G and H.</p>",
             "cheat": [{"code": "=LEFT(A2)", "say": "The first character only"}],
             "remember": rem(3)},
            {"type": "fill", "ask": "A2 holds FERRY-08-W. Complete the formulas.",
             "code": ["The word FERRY: =[[LEFT]](A2,[[5]])", "The letter W: =[[RIGHT]](A2,[[1]])"], "extra": ["3", "2"],
             "explain": "FERRY is the first 5 characters. W is the last character, so count 1 from the end."},
            {"type": "code", "title": "Your turn: locker tags",
             "html": "<p>A sports centre has lockers with tags such as <strong>BLUE-204-T</strong>. Every colour has <strong>4</strong> letters. The last letter is T for top or B for bottom.</p>"
                     "<ol><li>In <strong>B2:B5</strong>, show the colour.</li><li>In <strong>C2:C5</strong>, show the last letter.</li></ol>",
             "sheet": sheet(table(["Locker", "Colour", "Row"], [["BLUE-204-T"], ["PINK-117-B"], ["GOLD-009-T"], ["GREY-350-B"]]), 4, 6, bold=h3, widths={"A": 112}, target=col("B", 2, 5) + col("C", 2, 5), **kw),
             "hint": "The colour is at the start, so use LEFT with 4. The last letter is at the end, so use RIGHT with 1. Then fill down.",
             "checks": [fn("B2", "LEFT"), grid("B2:B5", one(["BLUE", "PINK", "GOLD", "GREY"])), fn("C2", "RIGHT"), grid("C2:C5", one(["T", "B", "T", "B"]))],
             "solution": down("B", "=LEFT(A{r},4)", 2, 5) + down("C", "=RIGHT(A{r},1)", 2, 5)},
            {"type": "code", "title": "Find the mistake: the wrong end",
             "html": "<p>A museum puts the <strong>year</strong> at the end of each code. Column B should show the year, such as <strong>1931</strong>, but it shows part of the name.</p>"
                     "<p>Fix <strong>B2</strong>, then copy it down to <strong>B5</strong>.</p>",
             "sheet": sheet(table(["Item code", "Year"], [["VASE1931"], ["COIN1878"], ["MAP1902"], ["CLOCK1865"]]) | filled("B", "=LEFT(A{r},4)", 2, 5), 3, 6, bold=h3, widths={"A": 112}, open=col("B", 2, 5), target=col("B", 2, 5), **kw),
             "hint": "The year is the last 4 characters. Which function counts from the end?",
             "checks": [fn("B2", "RIGHT"), grid("B2:B5", one(["1931", "1878", "1902", "1865"]))],
             "solution": down("B", "=RIGHT(A{r},4)", 2, 5)},
        ]})

    # ---------- Lesson 2: MID ----------
    out.append({
        "id": "mid-take-the-middle", "title": "MID: Take the Middle",
        "summary": "Take characters from inside a piece of text by saying where to start and how many to take.",
        "steps": [
            {"type": "learn", "title": "Start here, take this many",
             "html": "<p>LEFT and RIGHT cannot reach the middle of a code. In <strong>MTB-27-RED</strong>, the wheel size 27 is inside the text.</p><!--term--><!--term-->"
                     "<p>Count along the code: M is 1, T is 2, B is 3, the dash is 4, and the size starts at <strong>5</strong>. It has <strong>2</strong> digits. In <strong>C2</strong>, type <strong>=MID(A2,5,2)</strong> and fill down.</p>",
             "terms": [term("MID"), term("Start position")],
             "image": img("mid-start-and-count", "The bike code MTB-27-RED in ten numbered boxes. The formula =MID(A2,5,2) starts at box 5 and takes 2 characters, which are 2 and 7"),
             "sheet": sheet(BIKES, 4, 5, bold=h3, widths={"A": 124}, target=col("C", 2, 4), **kw), "excel": MID_BOX,
             "after": "<p>The sizes are 27, 20 and 28.</p>",
             "cheat": [{"code": "=MID(A2,5,2)", "say": "Start at character 5 and take 2"}],
             "remember": rem(4)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2 holds PLANET. What does =MID(A2,3,2) show?",
             "options": ["AN", "LA", "NE", "ANE"], "answer": 0, "explain": "P is 1, L is 2 and A is 3. Start at A and take 2 characters: AN."},
            {"type": "learn", "title": "To the end of the text",
             "html": "<p>The bike colours have different lengths: RED, BLUE and GREEN. How many characters should MID take?</p>"
                     "<p>Here is a useful trick. If you ask for <strong>too many</strong> characters, MID stops at the end of the text. So choose a big number, such as 50. In <strong>B2</strong>, type <strong>=MID(A2,8,50)</strong> and fill down.</p>",
             "sheet": sheet(BIKES | {"B1": "Colour"}, 4, 5, bold=h3, widths={"A": 124}, target=col("B", 2, 4), **kw),
             "after": "<p>You get RED, BLUE and GREEN, with no spaces added at the end.</p>",
             "cheat": [{"code": "=MID(A2,8,50)", "say": "From character 8 to the end"}],
             "remember": rem(5)},
            {"type": "quiz", "ask": "Which formula gives the same answer as =LEFT(A2,3)?",
             "options": ["=MID(A2,1,3)", "=MID(A2,0,3)", "=MID(A2,3,1)", "=MID(A2,3)"], "answer": 0, "explain": "The first character is number 1. A start of 0 gives #VALUE!, and MID always needs all three parts."},
            {"type": "fill", "ask": "A2 holds GATE-B12-LATE. Complete the formula that shows B12.",
             "code": ["=[[MID]](A2,[[6]],[[3]])", "The 6 is the [[start position]]."], "extra": ["5", "12"],
             "explain": "GATE is characters 1 to 4 and the dash is 5, so B12 starts at 6. It has 3 characters."},
            {"type": "code", "title": "Your turn: club cards",
             "html": "<p>A school gives each club member a card code, such as <strong>7B-ART-04</strong>. The three letters in the middle are the club.</p>"
                     "<p>In <strong>B2:B5</strong>, show the <strong>club</strong>.</p>",
             "sheet": sheet(table(["Card code", "Club"], [["7B-ART-04"], ["9A-SKI-31"], ["8C-ART-12"], ["7D-ZOO-26"]]), 3, 6, bold=h3, widths={"A": 112}, target=col("B", 2, 5), **kw),
             "hint": "Count along 7B-ART-04. The dash is character 3, so where does A start? The club always has 3 letters.",
             "checks": [fn("B2", "MID"), grid("B2:B5", one(["ART", "SKI", "ART", "ZOO"]))],
             "solution": down("B", "=MID(A{r},4,3)", 2, 5)},
            {"type": "code", "title": "Find the mistake: one place too early",
             "html": "<p>A music shop puts the year inside each code. Column B should show the year, such as <strong>1998</strong>, but every answer starts with a dash.</p><p>Fix <strong>B2:B5</strong>.</p>",
             "sheet": sheet(table(["Disc code", "Year"], [["CD-1998-JZ"], ["LP-1974-RK"], ["CD-2011-PO"], ["LP-1969-FK"]]) | filled("B", "=MID(A{r},3,4)", 2, 5), 3, 6, bold=h3, widths={"A": 112}, open=col("B", 2, 5), target=col("B", 2, 5), **kw),
             "hint": "Character 3 is the dash. The year starts one place later.",
             "checks": [fn("B2", "MID"), grid("B2:B5", one(["1998", "1974", "2011", "1969"]))],
             "solution": down("B", "=MID(A{r},4,4)", 2, 5)},
        ]})

    # ---------- Lesson 3: FIND ----------
    out.append({
        "id": "find-where-is-it", "title": "FIND: Where Is It?",
        "summary": "Find the position of a character inside a piece of text, and fix the #VALUE! error that appears when it is not there.",
        "steps": [
            {"type": "learn", "title": "Let Excel do the counting",
             "html": "<p>Counting characters by hand is slow, and the answer can change from row to row. In these email addresses the <strong>@</strong> is in a different place each time.</p><!--term-->"
                     "<p>First say what to look for, in quotes. Then say where to look. In <strong>B2</strong>, type <strong>=FIND(\"@\",A2)</strong> and fill down.</p>",
             "terms": [term("FIND")],
             "sheet": sheet(MAILS, 3, 5, bold=h3, widths={"A": 164, "B": 112}, target=col("B", 2, 4), **kw), "excel": FIND_BOX,
             "after": "<p>The answers are 4, 5 and 3. In <strong>mia@club.example</strong>, the @ is the 4th character.</p>",
             "cheat": [{"code": "=FIND(\"@\",A2)", "say": "The position of the first @ in A2"}],
             "remember": rem(6, 7)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2 holds banana. What does =FIND(\"a\",A2) show?",
             "options": ["2", "3", "a", "6"], "answer": 0, "explain": "There are three letters a, but FIND shows the position of the first one. That is character 2."},
            {"type": "learn", "title": "When FIND finds nothing",
             "html": "<p>FIND is very exact about capital letters.</p><!--term-->"
                     "<p>If it cannot find a match, it shows <strong>#VALUE!</strong>. Look at <strong>B3</strong> below. The formula looks for a small <strong>k</strong>, but the text has a capital <strong>K</strong>. Change A3 to <strong>8 kg</strong> and watch the error go.</p>",
             "terms": [term("Case-sensitive")],
             "image": img("find-gives-a-position", "The text 12 kg in five numbered boxes. FIND of a space gives 3 and FIND of a small k gives 4. FIND of a capital K gives the error #VALUE! because capital and small letters are different"),
             "sheet": sheet(table(["Weight", "Position of k"], [["12 kg"], ["8 KG"], ["150 kg"]]) | filled("B", '=FIND("k",A{r})', 2, 4), 3, 5, bold=h3, widths={"B": 112}, open=["A3"], target=["A3"], adv=["f4"]),
             "after": "<p>B3 now shows 3, because the k is the third character of 8 kg.</p>",
             "remember": rem(8)},
            {"type": "quiz", "ask": "A2 holds Sunset. What does =FIND(\"s\",A2) show?",
             "options": ["4", "1", "6", "#VALUE!"], "answer": 0, "explain": "The first letter is a capital S, so it does not match a small s. The first small s is character 4."},
            {"type": "fill", "ask": "A2 holds photo.png. Complete the formula and the sentences.",
             "code": ["=[[FIND]]([[\".\"]],A2)", "The formula shows [[6]].", "FIND is [[case-sensitive]]."], "extra": ["5", ".png"],
             "explain": "The word photo has 5 characters, so the full stop is number 6. The text you look for goes in quotes."},
            {"type": "code", "title": "Your turn: where is the slash?",
             "html": "<p>A zoo writes the animal and its home with a slash between them, such as <strong>Lion/Grassland</strong>.</p><p>In <strong>B2:B5</strong>, show the <strong>position of the slash</strong>.</p>",
             "sheet": sheet(table(["Animal/Home", "Slash at"], [["Lion/Grassland"], ["Penguin/Ice"], ["Bat/Cave"], ["Octopus/Sea"]]), 3, 6, bold=h3, widths={"A": 136}, target=col("B", 2, 5), **kw),
             "hint": "Put the slash in quotes as the first part of FIND: \"/\". The second part is the cell to look in.",
             "checks": [fn("B2", "FIND"), grid("B2:B5", one([5, 8, 4, 8]))],
             "solution": down("B", '=FIND("/",A{r})', 2, 5)},
            {"type": "code", "title": "Find the mistake: the wrong capital",
             "html": "<p>This list of rooms should show where the word <strong>Room</strong> starts. Every answer is <strong>#VALUE!</strong>.</p><p>Fix <strong>B2:B4</strong>.</p>",
             "sheet": sheet(table(["Place", "Room starts at"], [["Blue Room 4"], ["Garden Room 1"], ["Sky Room 12"]]) | filled("B", '=FIND("room",A{r})', 2, 4), 3, 5, bold=h3, widths={"A": 124, "B": 128}, open=col("B", 2, 4), target=col("B", 2, 4), **kw),
             "hint": "Look at the first letter of Room in column A. The formula must match it exactly.",
             "checks": [fn("B2", "FIND"), grid("B2:B4", one([6, 8, 5]))],
             "solution": down("B", '=FIND("Room",A{r})', 2, 4)},
        ]})

    # ---------- Lesson 4: Split at a space or dash ----------
    fullw = {"A": 144, "B": 100}
    out.append({
        "id": "split-text-at-a-space-or-dash", "title": "Split Text at a Space or Dash",
        "summary": "Put FIND inside LEFT or MID to split names and codes, even when every row has a different length.",
        "steps": [
            {"type": "learn", "title": "The first word",
             "html": "<p>You want the first name from <strong>Ana Silva</strong> and from <strong>Mohammed Khan</strong>. One has 3 letters and the other has 8, so <strong>=LEFT(A2,3)</strong> cannot work for both.</p><!--term-->"
                     "<p>But the first name always stops just before the space. So find the space, then subtract 1.</p><!--term-->"
                     "<p>In <strong>B2</strong>, type <strong>=LEFT(A2,FIND(\" \",A2)-1)</strong> and fill down.</p>",
             "terms": [term("Separator"), term("Function inside a function")],
             "image": img("split-at-the-space", "The name Ana Silva in nine numbered boxes with the space at number 4. LEFT takes 4 minus 1, which is 3 characters: Ana. MID starts at 4 plus 1, which is 5: Silva"),
             "sheet": sheet(FULLN, 4, 6, bold=h3, widths=fullw, target=col("B", 2, 5), **kw),
             "after": "<p>For Ana Silva, FIND gives 4. Then 4 \u2212 1 = 3, so LEFT takes 3 characters: <strong>Ana</strong>.</p>",
             "cheat": [{"code": "=LEFT(A2,FIND(\" \",A2)-1)", "say": "Everything before the first space"}],
             "remember": rem(9)},
            {"type": "quiz", "ask": "Someone types =LEFT(A2,FIND(\"-\",A2)) and A2 holds TEA-GREEN. What does it show?",
             "options": ["TEA-", "TEA", "TE", "GREEN"], "answer": 0, "explain": "The dash is character 4, so LEFT takes 4 characters and the dash is one of them. Subtract 1 to leave it out."},
            {"type": "learn", "title": "The rest of the text",
             "html": "<p>The surname starts one character <strong>after</strong> the space, so add 1. Use MID with a big number to go to the end.</p>"
                     "<p>In <strong>C2</strong>, type <strong>=MID(A2,FIND(\" \",A2)+1,50)</strong> and fill down.</p>",
             "sheet": sheet(FULLN | filled("B", '=LEFT(A{r},FIND(" ",A{r})-1)', 2, 5), 4, 6, bold=h3, widths=fullw, target=col("C", 2, 5), **kw),
             "after": "<p>For Ana Silva, 4 + 1 = 5, so MID starts at the S of <strong>Silva</strong>.</p>",
             "cheat": [{"code": "=MID(A2,FIND(\" \",A2)+1,50)", "say": "Everything after the first space"}],
             "remember": rem(10)},
            {"type": "quiz", "ask": "Which list needs FIND to take out the first part?",
             "options": ["Red-01, Green-02, Blue-03", "RD-01, GR-02, BL-03", "A-101, B-102, C-103", "X1-red, X2-green, X3-blue"], "answer": 0, "explain": "Red, Green and Blue have different lengths. In the other lists the first part always has the same number of characters, so LEFT is enough."},
            {"type": "learn", "title": "Fixed or changing?",
             "html": "<p>Always look at the whole column before you start.</p><ul><li><strong>Same length in every row:</strong> count once and use LEFT, RIGHT or MID.</li><li><strong>Different lengths:</strong> find the separator with FIND.</li></ul>",
             "excel": EXAM_FIND, "remember": rem(11)},
            {"type": "fill", "ask": "A2 holds Tokyo/Japan. Complete the two formulas.",
             "code": ["Tokyo: =[[LEFT]](A2,FIND(\"/\",A2)[[-1]])", "Japan: =[[MID]](A2,FIND(\"/\",A2)[[+1]],50)"], "extra": ["+2", "RIGHT"],
             "explain": "Subtract 1 to stop before the slash. Add 1 to start after it."},
            {"type": "code", "title": "Your turn: city and country",
             "html": "<p>A travel club writes the city and the country with a dash between them.</p><ol><li>In <strong>B2:B5</strong>, show the city.</li><li>In <strong>C2:C5</strong>, show the country.</li></ol>",
             "sheet": sheet(table(["Trip", "City", "Country"], [["Lima-Peru"], ["Cairo-Egypt"], ["Oslo-Norway"], ["Santiago-Chile"]]), 4, 6, bold=h3, widths={"A": 128}, target=col("B", 2, 5) + col("C", 2, 5), **kw),
             "hint": "Find the dash with FIND(\"-\",A2). For the city, use LEFT and subtract 1. For the country, use MID, add 1 and take 50.",
             "checks": [fn("B2", "FIND"), grid("B2:B5", one(["Lima", "Cairo", "Oslo", "Santiago"])), fn("C2", "FIND"), grid("C2:C5", one(["Peru", "Egypt", "Norway", "Chile"]))],
             "solution": down("B", '=LEFT(A{r},FIND("-",A{r})-1)', 2, 5) + down("C", '=MID(A{r},FIND("-",A{r})+1,50)', 2, 5)},
            {"type": "code", "title": "Find the mistake: the extra @",
             "html": "<p>Column B should show the part of each email address before the @, such as <strong>mia</strong>. It shows the @ as well.</p><p>Fix <strong>B2:B4</strong>.</p>",
             "sheet": sheet(MAILS | {"B1": "User name"} | filled("B", '=LEFT(A{r},FIND("@",A{r}))', 2, 4), 3, 5, bold=h3, widths={"A": 164, "B": 96}, open=col("B", 2, 4), target=col("B", 2, 4), **kw),
             "hint": "FIND gives the position of the @. You want one character fewer.",
             "checks": [fn("B2", "FIND"), grid("B2:B4", one(["mia", "omar", "jo"]))],
             "solution": down("B", '=LEFT(A{r},FIND("@",A{r})-1)', 2, 4)},
        ]})

    # ---------- Lesson 5: Join text ----------
    menu = table(["Drink", "Price", "Sign"], [["Lemonade", "4.5"], ["Iced tea", "3"], ["Smoothie", "6.25"]])
    price = {"fmt": {f"B{r}": {"nf": "currency"} for r in (2, 3, 4)}}
    out.append({
        "id": "join-text-with-and", "title": "Join Text with &",
        "summary": "Join cells, words and spaces into one piece of text, such as a full name or a price label.",
        "steps": [
            {"type": "learn", "title": "Put the pieces together",
             "html": "<p>You can take text apart. Now do the opposite.</p><!--term-->"
                     "<p>Click <strong>C2</strong> and type <strong>=A2&amp;B2</strong>. What is missing?</p>",
             "terms": [term("Concatenate")],
             "sheet": sheet(SPLITN, 4, 6, bold=h3, widths={"A": 100, "C": 136}, target=col("C", 2, 5), **kw),
             "after": "<p>C2 shows <strong>AnaSilva</strong>. The &amp; joins exactly what you give it and nothing more, so there is no space.</p>",
             "cheat": [{"code": "=A2&B2", "say": "Joins A2 and B2 with nothing between them"}]},
            {"type": "learn", "title": "Add your own text",
             "html": "<p>To add a space, a dash or a word, type it in the formula inside <strong>quotes</strong>.</p><!--term-->"
                     "<p>In <strong>C2</strong>, type <strong>=A2&amp;\" \"&amp;B2</strong>. There is one space between the quotes. Then fill down.</p>",
             "terms": [term("Text in quotes")],
             "image": img("join-text-parts", "The formula =A2&\" \"&B2 joins three parts: Ana from A2, a space in quotes, and Silva from B2. The result is Ana Silva"),
             "sheet": sheet(SPLITN, 4, 6, bold=h3, widths={"A": 100, "C": 136}, target=col("C", 2, 5), **kw), "excel": JOIN_BOX,
             "after": "<p>Now C2 shows <strong>Ana Silva</strong>.</p>",
             "cheat": [{"code": "=A2&\" \"&B2", "say": "Joins A2 and B2 with a space between them"}],
             "remember": rem(12, 13)},
            {"type": "quiz", "ask": "A2 holds Kofi and B2 holds Mensah. Which formula shows Mensah, Kofi?",
             "options": ["=B2&\", \"&A2", "=B2&, &A2", "=\"B2\"&\", \"&\"A2\"", "=B2&A2&\", \""], "answer": 0, "explain": "The comma and the space are text, so they go in quotes. The cell references do not. In the last answer the comma is at the end."},
            {"type": "learn", "title": "Joining a number",
             "html": "<p>You can join numbers too, but the format stays behind. The price in <strong>B2</strong> looks like <strong>$4.50</strong>. The cell really holds the number <strong>4.5</strong>, and that is what &amp; uses.</p>"
                     "<p>In <strong>C2</strong>, type <strong>=A2&amp;\": $\"&amp;B2</strong> and fill down.</p>",
             "sheet": sheet(menu, 4, 5, bold=h3, widths={"A": 92, "C": 136}, target=col("C", 2, 4), **kw) | price,
             "after": "<p>C2 shows <strong>Lemonade: $4.5</strong>. You typed the $ yourself, and the last 0 has gone. The answer is now text, so keep the price in its own cell for calculations.</p>",
             "remember": rem(14)},
            {"type": "quiz", "title": "Predict the result", "ask": "B5 holds the formula =SUM(B2:B4), which gives 12. What does =\"Total: \"&B5 show?",
             "options": ["Total: 12", "Total: B5", "Total: =SUM(B2:B4)", "#VALUE!"], "answer": 0, "explain": "The & uses the result of the formula in B5. B5 is not in quotes, so Excel looks in the cell."},
            {"type": "fill", "ask": "A2 holds 14 and B2 holds June. Complete the formula that shows 14-June.",
             "code": ["=A2[[&]][[\"-\"]]&[[B2]]"], "extra": ["+", "\"B2\"", "-"],
             "explain": "The dash is text, so it needs quotes. There is an & on each side of it."},
            {"type": "code", "title": "Your turn: user names",
             "html": "<p>A library makes a user name for each reader: the first name, a <strong>full stop</strong>, then the surname. Ana Silva gets <strong>Ana.Silva</strong>.</p><p>Make the user names in <strong>C2:C5</strong>.</p>",
             "sheet": sheet(SPLITN | {"C1": "User name"}, 4, 6, bold=h3, widths={"A": 100, "C": 136}, target=col("C", 2, 5), **kw),
             "hint": "Join three parts: A2, then \".\" in quotes, then B2.",
             "checks": [grid("C2:C5", one([f"{a}.{b}" for a, b in NAMES]))],
             "solution": down("C", '=A{r}&"."&B{r}', 2, 5)},
            {"type": "code", "title": "Find the mistake: quotes in the wrong place",
             "html": "<p>Column C should show a seat such as <strong>Row F, seat 12</strong>. Instead, every row shows the same words.</p><p>Fix <strong>C2:C4</strong>. Keep the words, the comma and the spaces the same.</p>",
             "sheet": sheet(table(["Row", "Seat", "Ticket says"], [["F", "12"], ["B", "7"], ["K", "31"]]) | filled("C", '="Row "&"A{r}"&", seat "&"B{r}"', 2, 4), 4, 5, bold=h3, widths={"A": 60, "B": 60, "C": 160}, open=col("C", 2, 4), target=col("C", 2, 4), **kw),
             "hint": "Cell references must not be in quotes. Take the quotes off A2 and B2 only.",
             "checks": [grid("C2:C4", one(["Row F, seat 12", "Row B, seat 7", "Row K, seat 31"]))],
             "solution": down("C", '="Row "&A{r}&", seat "&B{r}', 2, 4)},
        ]})

    # ---------- Lesson 6: LEN and TRIM ----------
    paint = {"A1": "Colour", "B1": "Characters", "C1": "Is it Red?", "A2": "Red", "A3": "Red ", "A4": " Red"} | filled("B", "=LEN(A{r})", 2, 4) | filled("C", '=A{r}="Red"', 2, 4)
    messy = table(["Typed", "Clean", "Characters"], [["  Green tea"], ["Mint  tea "], ["Black   tea"], [" Iced tea  "]])
    prices = {"E1": "Fruit", "F1": "Price", "E2": "Mango", "F2": "3", "E3": "Kiwi", "F3": "1", "E4": "Papaya", "F4": "5"}
    out.append({
        "id": "len-and-trim", "title": "LEN and TRIM",
        "summary": "Extra skills: count the characters in a cell, find spaces you cannot see and remove them.",
        "steps": [
            {"type": "learn", "title": "Count with LEN",
             "html": "<p>This lesson goes a little further than the syllabus. These two functions fix problems you will meet with real data.</p><!--term--><!--term-->"
                     "<p>All three cells in column A seem to say Red. Look at <strong>B2:B4</strong> and <strong>C2:C4</strong> to see the difference.</p>",
             "terms": [term("LEN"), term("Extra space")],
             "sheet": sheet(paint, 4, 5, bold=h3, widths={"B": 92, "C": 92}, open=["A3", "A4"], target=["A3", "A4"], adv=["f4"]),
             "after": "<p>Two of the cells have 4 characters, not 3. Each has a space that is hard to see, so Excel says it is not the same as Red. Type <strong>Red</strong> again in A3 and A4 to fix them.</p>",
             "cheat": [{"code": "=LEN(A2)", "say": "How many characters are in A2"}],
             "remember": rem(15)},
            {"type": "quiz", "title": "Predict the result", "ask": "What does =LEN(\"Room 12\") show?",
             "options": ["7", "6", "2", "12"], "answer": 0, "explain": "There are 4 letters, 1 space and 2 digits. That makes 7."},
            {"type": "learn", "title": "Clean with TRIM",
             "html": "<p>You do not have to retype the text. One function removes the extra spaces for you.</p><!--term-->"
                     "<p>In <strong>B2</strong>, type <strong>=TRIM(A2)</strong>. In <strong>C2</strong>, type <strong>=LEN(B2)</strong> to check it. Fill both down.</p>",
             "terms": [term("TRIM")],
             "image": img("trim-extra-spaces", "Before TRIM the text has two spaces at the start, two in the middle and one at the end, 12 characters in all. After TRIM it is Mint tea with one space in the middle, 8 characters"),
             "sheet": sheet(messy, 4, 6, bold=h3, widths={"A": 116, "B": 104, "C": 92}, target=col("B", 2, 5) + col("C", 2, 5), **kw), "excel": TRIM_BOX,
             "after": "<p>B2 shows <strong>Green tea</strong> and C2 shows 9: eight letters and one space.</p>",
             "cheat": [{"code": "=TRIM(A2)", "say": "A2 without the extra spaces"}],
             "remember": rem(16)},
            {"type": "quiz", "ask": "A2 holds New   York with three spaces in the middle. What does =LEN(TRIM(A2)) show?",
             "options": ["8", "7", "10", "9"], "answer": 0, "explain": "TRIM leaves one space between the words. New York is 7 letters and 1 space."},
            {"type": "learn", "title": "Everything except the start",
             "html": "<p>LEN can also help RIGHT. Every shelf code here starts with 3 characters that you do not need, such as <strong>NO:</strong>. The rest has a different length each time.</p>"
                     "<p>The rest has <strong>LEN \u2212 3</strong> characters. In <strong>B2</strong>, type <strong>=RIGHT(A2,LEN(A2)-3)</strong> and fill down.</p>",
             "sheet": sheet(table(["Shelf", "Code"], [["NO:7"], ["NO:512"], ["NO:40B"]]), 3, 5, bold=h3, target=col("B", 2, 4), **kw),
             "after": "<p>The codes are 7, 512 and 40B.</p>",
             "cheat": [{"code": "=RIGHT(A2,LEN(A2)-3)", "say": "A2 without its first 3 characters"}],
             "remember": rem(17)},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["[[LEN]] counts characters.", "[[TRIM]] removes extra spaces.", "Between two words, TRIM leaves [[one space]]."], "extra": ["FIND", "no space"],
             "explain": "LEN tells you there is a problem. TRIM fixes it, and it keeps the words apart."},
            {"type": "code", "title": "Your turn: tidy the guest list",
             "html": "<p>Guests typed their own names, and some have extra spaces.</p><ol><li>In <strong>B2:B5</strong>, show each name without the extra spaces.</li><li>In <strong>C2:C5</strong>, count the characters in the <strong>clean</strong> name.</li></ol>",
             "sheet": sheet(table(["Typed", "Clean name", "Characters"], [[" Tom Reed"], ["Aisha  Bello"], ["Kenji Mori  "], ["  Eva   Novak "]]), 4, 6, bold=h3, widths={"A": 120, "B": 112, "C": 92}, target=col("B", 2, 5) + col("C", 2, 5), **kw),
             "hint": "Use TRIM on column A. Then use LEN on column B, not on column A.",
             "checks": [fn("B2", "TRIM"), grid("B2:B5", one(["Tom Reed", "Aisha Bello", "Kenji Mori", "Eva Novak"])), fn("C2", "LEN"), grid("C2:C5", one([8, 11, 10, 9]))],
             "solution": down("B", "=TRIM(A{r})", 2, 5) + down("C", "=LEN(B{r})", 2, 5)},
            {"type": "code", "title": "Find the mistake: the lookup that fails",
             "html": "<p>The price list on the right has every fruit, but two of the lookups show <strong>#N/A</strong>. The words in column A have extra spaces.</p>"
                     "<p>Fix the formulas in <strong>B2:B4</strong>, so that they work with any extra spaces. Do not change column A.</p>",
             "sheet": sheet(table(["Order", "Price"], [["Kiwi"], ["Mango "], [" Papaya"]]) | prices | filled("B", "=VLOOKUP(A{r},$E$2:$F$4,2,FALSE)", 2, 4), 6, 5, bold=h3 + ["E1", "F1"], widths={"C": 40, "D": 40}, open=col("B", 2, 4), target=col("B", 2, 4), **kw),
             "hint": "The first part of VLOOKUP is the word to look for. Use TRIM(A2) in place of A2.",
             "checks": [fn("B2", "TRIM"), grid("B2:B4", one([1, 3, 5]))],
             "solution": down("B", "=VLOOKUP(TRIM(A{r}),$E$2:$F$4,2,FALSE)", 2, 4)},
        ]})

    # ---------- Lesson 7: VALUE ----------
    jars = table(["Jar code", "Grams"], [["JAM-0340"], ["TEA-0125"], ["NUT-0900"]]) | {"A5": "Total"}
    sacks = table(["Sack", "Kilograms"], [["12 kg"], ["5 kg"], ["100 kg"]]) | {"A5": "Total"}
    out.append({
        "id": "pull-a-number-out-of-text", "title": "Pull a Number out of Text",
        "summary": "Take digits out of a code and turn them into a real number that SUM can use.",
        "steps": [
            {"type": "learn", "title": "Digits that are not numbers",
             "html": "<p>Each jar code ends with its weight in grams. RIGHT takes the last 4 characters, and column B looks fine. But look at the total in <strong>B5</strong>.</p><!--term-->",
             "terms": [term("Text number")],
             "sheet": sheet(jars | filled("B", "=RIGHT(A{r},4)", 2, 4) | {"B5": "=SUM(B2:B4)"}, 3, 6, bold=["A1", "B1", "A5"], widths={"A": 100}, adv=["f4"]),
             "after": "<p>The total is <strong>0</strong>. There are two more clues that these are text: they sit on the <strong>left</strong> of the cell, and they still have a 0 at the front.</p>",
             "remember": rem(18)},
            {"type": "quiz", "ask": "B2 and B3 hold =LEFT(A2,2) and =LEFT(A3,2). They show 15 and 20. What does =SUM(B2:B3) show?",
             "options": ["0", "35", "1520", "#VALUE!"], "answer": 0, "explain": "LEFT gives text, and SUM leaves out text in a range. There are no real numbers to add, so the answer is 0."},
            {"type": "learn", "title": "Make it a real number",
             "html": "<p>Wrap one more function round the outside.</p><!--term-->"
                     "<p>In <strong>B2</strong>, type <strong>=VALUE(RIGHT(A2,4))</strong> and fill down to B4. Watch the total change.</p>",
             "terms": [term("VALUE")],
             "image": img("text-to-number", "The code JAM-0340 goes through RIGHT, which gives 0340 as text on the left of the cell. Then VALUE turns it into the number 340 on the right of the cell, and SUM can use it"),
             "sheet": sheet(jars | filled("B", "=RIGHT(A{r},4)", 2, 4) | {"B5": "=SUM(B2:B4)"}, 3, 6, bold=["A1", "B1", "A5"], widths={"A": 100}, open=col("B", 2, 4), target=col("B", 2, 4), **kw),
             "excel": VALUE_BOX,
             "after": "<p>The weights are now 340, 125 and 900, and the total is <strong>1365</strong>.</p>",
             "cheat": [{"code": "=VALUE(RIGHT(A2,4))", "say": "The last 4 characters as a real number"}],
             "remember": rem(19)},
            {"type": "quiz", "ask": "A2 holds BOX-0072. Which formula gives the number 72?",
             "options": ["=VALUE(RIGHT(A2,4))", "=RIGHT(VALUE(A2),4)", "=VALUE(A2)", "=RIGHT(A2,4)"], "answer": 0, "explain": "Take out the digits first, then turn them into a number. VALUE cannot read the letters in BOX, and RIGHT alone gives the text 0072."},
            {"type": "learn", "title": "Digits with a unit",
             "html": "<p>VALUE works only when the text looks like a number. It cannot read <strong>25 kg</strong>. So split the text at the space first, and use VALUE on the digits.</p>"
                     "<p>The number of digits changes here, so you need FIND. In <strong>B2</strong>, type <strong>=VALUE(LEFT(A2,FIND(\" \",A2)-1))</strong> and fill down to B4.</p>",
             "sheet": sheet(sacks | {"B5": "=SUM(B2:B4)"}, 3, 6, bold=["A1", "B1", "A5"], widths={"B": 92}, target=col("B", 2, 4), **kw),
             "excel": EXAM_VALUE,
             "after": "<p>Excel works from the inside out: FIND, then LEFT, then VALUE. The total is <strong>117</strong>.</p>",
             "cheat": [{"code": "=VALUE(LEFT(A2,FIND(\" \",A2)-1))", "say": "The number before the space"}],
             "remember": rem(20)},
            {"type": "fill", "ask": "A2 holds RUN-0815. Complete the formula that gives the number 815.",
             "code": ["=[[VALUE]]([[RIGHT]](A2,[[4]]))", "Without the outer function, the answer is [[text]]."], "extra": ["LEN", "8"],
             "explain": "RIGHT takes 0815, which is text. VALUE turns it into the number 815."},
            {"type": "code", "title": "Your turn: ride tickets",
             "html": "<p>Each ticket code has the price in cents in the middle, such as <strong>FUN-0250-A</strong>.</p><ol><li>In <strong>B2:B5</strong>, show the price as a <strong>real number</strong>.</li><li>In <strong>B6</strong>, add up the prices.</li></ol>",
             "sheet": sheet(table(["Ticket", "Cents"], [["FUN-0250-A"], ["FUN-0175-C"], ["FUN-1000-A"], ["FUN-0325-C"]]) | {"A6": "Total"}, 3, 7, bold=["A1", "B1", "A6"], widths={"A": 116}, target=col("B", 2, 6), **kw),
             "hint": "The price starts at character 5 and has 4 digits, so use MID. Put VALUE round the outside.",
             "checks": [fn("B2", "MID"), grid("B2:B5", one([250, 175, 1000, 325])), fn("B6", "SUM"), val("B6", 1750, formula=True)],
             "solution": down("B", "=VALUE(MID(A{r},5,4))", 2, 5) + ["B6: =SUM(B2:B5)"]},
            {"type": "code", "title": "Find the mistake: a total of 0",
             "html": "<p>A swimmer writes the minutes in words, such as <strong>45 minutes</strong>. Column B takes out the digits, but the total in <strong>B5</strong> is 0.</p><p>Fix <strong>B2:B4</strong>. The total should be <strong>155</strong>.</p>",
             "sheet": sheet(table(["Swim", "Minutes"], [["45 minutes"], ["5 minutes"], ["105 minutes"]]) | {"A5": "Total", "B5": "=SUM(B2:B4)"} | filled("B", '=LEFT(A{r},FIND(" ",A{r})-1)', 2, 4), 3, 6, bold=["A1", "B1", "A5"], widths={"A": 112}, open=col("B", 2, 4), target=col("B", 2, 4), **kw),
             "hint": "The formulas take out the right digits, but the answers are text. Put VALUE( ) round each formula.",
             "checks": [fn("B2", "VALUE"), grid("B2:B4", one([45, 5, 105])), val("B5", 155, formula=True)],
             "solution": down("B", '=VALUE(LEFT(A{r},FIND(" ",A{r})-1))', 2, 4)},
        ]})

    # ---------- Lesson 8: Quiz and exam task ----------
    first, sur = [n.split()[0] for n in CLEAN], [n.split()[1] for n in CLEAN]
    p1 = {k: v for k, v in parcels().items() if k[0] in "ABCDE"}
    p1w = {k: v for k, v in P_W.items() if k in "ABCDE"}
    lab = [f"{s}, {f} ({c[:3]})" for (c, _), f, s in zip(PARCELS, first, sur)]
    rng = f"4:{{}}{LAST}"
    out.append({
        "id": "working-with-text-exam-task", "title": "Quiz and Exam Task: Parcel Depot",
        "summary": "Check the whole section with a quiz, then split codes, tidy names and make labels for a parcel depot.",
        "steps": [
            {"type": "learn", "title": "Section 2 in a nutshell",
             "html": "<ul><li><strong>LEFT</strong>, <strong>RIGHT</strong> and <strong>MID</strong> take characters out of text.</li><li><strong>FIND</strong> gives a position. Use it when the parts have different lengths.</li>"
                     "<li><strong>&amp;</strong> joins text. Add your own spaces in quotes.</li><li><strong>LEN</strong> counts characters and <strong>TRIM</strong> removes extra spaces.</li><li><strong>VALUE</strong> turns digits into a real number.</li></ul>"},
            {"type": "quiz", "ask": "A2 holds ROOM-214-EAST. Which formula shows 214?",
             "options": ["=MID(A2,6,3)", "=MID(A2,5,3)", "=MID(A2,3,6)", "=RIGHT(A2,3)"], "answer": 0, "explain": "ROOM is 1 to 4 and the dash is 5, so 214 starts at 6. It has 3 characters."},
            {"type": "quiz", "ask": "A2 holds Maria Lopez. What does =FIND(\" \",A2) show?",
             "options": ["6", "5", "Maria", "Lopez"], "answer": 0, "explain": "Maria has 5 letters, so the space is character 6. FIND gives a position, not text."},
            {"type": "quiz", "ask": "Which formula shows the first word in A2, whatever its length?",
             "options": ["=LEFT(A2,FIND(\" \",A2)-1)", "=LEFT(A2,FIND(\" \",A2)+1)", "=FIND(LEFT(A2),\" \")", "=RIGHT(A2,FIND(\" \",A2)-1)"], "answer": 0, "explain": "The first word stops one character before the space, so subtract 1 and take that many from the left."},
            {"type": "quiz", "ask": "A2 holds the number 9 and B2 holds the text pm. What does =A2&\" \"&B2 show?",
             "options": ["9 pm", "9pm", "A2 B2", "#VALUE!"], "answer": 0, "explain": "The & can join a number and text. The space comes from the quotes."},
            {"type": "quiz", "ask": "A column of weights came from MID, and its SUM is 0. What should you do?",
             "options": ["Put VALUE round each MID formula", "Put TRIM round each MID formula", "Change SUM to COUNT", "Make the column wider"], "answer": 0, "explain": "MID gives text, so SUM finds no numbers. VALUE turns each answer into a real number."},
            {"type": "code", "title": "Exam task, part 1: split the codes",
             "html": "<p><strong>Parcel Depot.</strong> A code such as <strong>LIS-0450-X</strong> holds the city (LIS), the weight in grams (0450) and the service (X for express, S for standard).</p>"
                     f"<ol><li>In <strong>C4:C{LAST}</strong>, extract the city.</li><li>In <strong>D4:D{LAST}</strong>, extract the weight as a <strong>real number</strong>.</li><li>In <strong>E4:E{LAST}</strong>, extract the service.</li><li>In <strong>D{LAST + 1}</strong>, add up the weights.</li></ol>",
             "sheet": sheet(p1, 5, LAST + 2, bold=[k for k in P_BOLD if k[0] in "ABCDE"], widths=p1w, target=col("C", 4, LAST) + col("D", 4, LAST + 1) + col("E", 4, LAST), **kw),
             "hint": "Every code has the same shape, so you do not need FIND. The weight starts at character 5 and has 4 digits. Put VALUE round it.",
             "checks": [fn("C4", "LEFT"), grid("C" + rng.format("C"), one([c[:3] for c, _ in PARCELS])), fn("D4", "MID"), grid("D" + rng.format("D"), one(WEIGHTS)),
                        fn("E4", "RIGHT"), grid("E" + rng.format("E"), one([c[-1] for c, _ in PARCELS])), val(f"D{LAST + 1}", sum(WEIGHTS), formula=True)],
             "solution": [x for c, f in P_ONE.items() for x in down(c, f, 4, LAST)] + [f"{k}: {v}" for k, v in P_TOTAL.items()]},
            {"type": "code", "title": "Exam task, part 2: names and labels",
             "html": f"<p>The codes are split. Now make a label for each parcel. The customer names have extra spaces.</p><ol><li>In <strong>F4:F{LAST}</strong>, show each customer name without the extra spaces.</li>"
                     f"<li>In <strong>G4:G{LAST}</strong>, extract the first name from column F.</li><li>In <strong>H4:H{LAST}</strong>, extract the surname from column F.</li>"
                     f"<li>In <strong>I4:I{LAST}</strong>, make a label like this: <strong>Silva, Ana (LIS)</strong>.</li></ol>",
             "sheet": sheet(parcels(True), 9, LAST + 2, bold=P_BOLD, widths=P_W, target=[k for c in "FGHI" for k in col(c, 4, LAST)], **kw),
             "hint": "Names have different lengths, so use FIND(\" \",F4). The label joins the surname, a comma and a space, the first name, a space and an open bracket, the city, and a close bracket.",
             "checks": [fn("F4", "TRIM"), grid("F" + rng.format("F"), one(CLEAN)), fn("G4", "FIND"), grid("G" + rng.format("G"), one(first)), fn("H4", "FIND"), grid("H" + rng.format("H"), one(sur)), grid("I" + rng.format("I"), one(lab))],
             "solution": [x for c, f in P_TWO.items() for x in down(c, f, 4, LAST)]},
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
    (XC / "section-2.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-2.json", sum(len(x["steps"]) for x in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
