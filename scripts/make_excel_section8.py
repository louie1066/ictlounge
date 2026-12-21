"""Builds content/excel-course/section-8.json (Excel Basic, Section 8 Simple Decisions). Run: python3 scripts/make_excel_section8.py
Diagrams: scripts/make_excel_diagrams.py (section_8). Notes: scripts/make_excel_notes8.py. Practice files: scripts/make_excel_practice.py (section_8).

Key word cards, Remember boxes, the "Stock checker" project and the conditional formatting engine were approved by Mark on 21 Dec 2026
("Approve"). Every Excel path was checked against Microsoft's support pages (21 Dec 2026): SUMIF function (SUMIF(range, criteria,
[sum_range]); leave out sum_range to add the tested cells; criteria with signs go in double quotes), Excel functions by category (IF is
Logical, COUNTIF is Statistical, SUMIF is Math and trigonometry), Use conditional formatting to highlight information (Home >
Conditional Formatting > Highlight Cells Rules: Greater Than, Less Than, Equal To; type the value, pick the format, OK), and
Home > Conditional Formatting > Clear Rules > Clear Rules from Selected Cells / from Entire Sheet. All the numbers in this section are made up.
Sheets with "cond": true show the Conditional Formatting group (js/excel-course.js, part 4e); "fill": true shows Fill down for IF formulas."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section6 import table, bold_head  # noqa: E402


def chk(kind, cell, label, fail, **kw):
    c = {"type": kind, "cell": cell, "label": label, "fail": fail}
    c.update(kw)
    return c


def value(cell, n, label=None, fail=None):
    """The cell shows n (a number, text, or True / False) and holds a formula."""
    shown = "TRUE" if n is True else "FALSE" if n is False else str(n)
    c = chk("value", cell, label or f"{cell} shows {shown}", fail or f"{cell} should show {shown}, from a formula. It shows {{got}}.", formula=True)
    c["is"] = n
    return c


def uses(cell, name):
    return chk("uses_function", cell, f"{cell} uses {name}", f"Use the {name} function in {cell}.", name=name)


def refs(cell, allow=()):
    return chk("uses_refs", cell, f"{cell} uses a cell reference, not the number typed in",
               f"{cell} should use a cell reference, such as B2, for the number it tests.", allow=list(allow))


def cond(cell, rule, val, label, fail, style=None, only=False):
    c = chk("cond_format", cell, label, fail, rule=rule, value=val)
    if style:
        c["style"] = style
    if only:
        c["only"] = True
    return c


# Key word cards: (what it means, example, part of the example to highlight). Approved by Mark, 21 Dec 2026.
T = {
    "Comparison": ("A test that checks two values and gives TRUE or FALSE.", "=B2>10", ">"),
    "TRUE and FALSE": ("The only two answers a comparison can give.", "=5>3 gives TRUE", "TRUE"),
    "Equal to (=)": ("Checks that two values are the same. 5=5 is TRUE and 5=6 is FALSE.", "=B2=50", "="),
    "Greater than (>)": ("Checks that the left value is bigger than the right. 6&gt;5 is TRUE and 5&gt;5 is FALSE.", "=B2>50", ">"),
    "Less than (<)": ("Checks that the left value is smaller than the right. 4&lt;5 is TRUE and 5&lt;5 is FALSE.", "=B2<50", "<"),
    "Greater than or equal to (>=)": ("Checks that the left value is bigger than the right, or the same. 5&gt;=5 is TRUE.", "=B2>=50", ">="),
    "Less than or equal to (<=)": ("Checks that the left value is smaller than the right, or the same. 5&lt;=5 is TRUE.", "=B2<=50", "<="),
    "Not equal to (<>)": ("Checks that two values are different. 5&lt;&gt;6 is TRUE and 5&lt;&gt;5 is FALSE.", '=A2<>"Art"', "<>"),
    "IF function": ("Shows one of two answers, depending on a test.", '=IF(B2>=50,"Pass","Try again")', "IF"),
    "Logical test": ("The comparison inside IF.", "B2>=50", None),
    "Value if true / Value if false": ("What IF shows when the test is TRUE, or when it is FALSE.", '"Pass" / "Try again"', None),
    "COUNTIF": ("Counts the cells in a range that meet a condition.", '=COUNTIF(C2:C9,"Pass")', "COUNTIF"),
    "Criteria": ("The condition that COUNTIF or SUMIF looks for.", '">=50" or "Pass"', None),
    "SUMIF": ("Adds up only the numbers that meet a condition.", '=SUMIF(B2:B9,"Snacks",C2:C9)', "SUMIF"),
    "Sum range": ("The cells SUMIF adds when they are not the cells it tests.", "C2:C9", None),
    "Conditional formatting": ("Formatting that appears only when a cell meets a rule.", "a red fill when stock is below 5", None),
    "Rule": ("The test Excel uses to decide which cells to colour.", "Less Than 5", None),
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
    1: ["A comparison always gives TRUE or FALSE.",
        "= means equal to, &lt; means less than and &gt; means greater than. Add = to include the number itself: &lt;= and &gt;=.",
        "&lt;&gt; means \u201cnot equal to\u201d.",
        "Put text in quotes: =A2=\"Pens\". Capital letters do not matter."],
    2: ["IF has three parts: =IF(test, value if true, value if false).",
        "Commas separate the three parts.",
        "Text answers go in quotes. Numbers do not.",
        "Fill an IF down to test every row."],
    3: ["=COUNTIF(range, criteria) counts cells. It does not add them up.",
        "Put a comparison in quotes: \"&gt;=50\".",
        "Text criteria ignore capitals, so \"pass\" finds \"Pass\"."],
    4: ["=SUMIF(range, criteria, sum range) tests one column and adds up another.",
        "The two ranges must be the same size and start on the same row.",
        "Leave out the sum range to add the tested cells themselves: =SUMIF(C2:C9,\"&gt;10\").",
        "COUNTIF answers \u201chow many?\u201d SUMIF answers \u201chow much?\u201d"],
    5: ["Home &gt; Conditional Formatting &gt; Highlight Cells Rules &gt; Greater Than, Less Than or Equal To.",
        "The colour changes by itself when a number changes.",
        "To remove it: Home &gt; Conditional Formatting &gt; Clear Rules &gt; Clear Rules from Selected Cells.",
        "Use one or two colours so the important cells stand out."],
    6: ["\u201cStock checker\u201d uses IF, COUNTIF, SUMIF and a Less Than rule to show which items to order."],
}

# "In Excel" boxes (Microsoft 365 Excel for Windows; Mac where it is different)
IF_BOX = {"path": "Formulas > Function Library > Logical > IF",
          "note": "Most people just type <strong>=IF(</strong> in the cell. As you type, Excel shows the three parts under the cell: "
                  "<strong>logical_test</strong>, <strong>value_if_true</strong> and <strong>value_if_false</strong>. It is the same on a Mac."}
COUNTIF_BOX = {"path": "Formulas > Function Library > More Functions > Statistical > COUNTIF",
               "note": "Or type <strong>=COUNTIF(</strong> in the cell. Excel shows the two parts under the cell: <strong>range</strong> and <strong>criteria</strong>."}
SUMIF_BOX = {"path": "Formulas > Function Library > Math & Trig > SUMIF",
             "note": "Or type <strong>=SUMIF(</strong> in the cell. Excel shows <strong>range</strong>, <strong>criteria</strong> and <strong>[sum_range]</strong>. "
                     "The square brackets mean you can leave that part out."}
CF_BOX = {"path": "Home > Conditional Formatting > Highlight Cells Rules > Less Than",
          "note": "Select the cells first. In the box, type the value on the left, pick the colours in the list on the right, and click <strong>OK</strong>. "
                  "On a Mac, the path is the same on the <strong>Home</strong> tab."}
CLEAR_BOX = {"path": "Home > Conditional Formatting > Clear Rules > Clear Rules from Selected Cells",
             "note": "<strong>Clear Rules from Entire Sheet</strong> removes every rule on the sheet. Clearing a rule leaves the numbers and text as they were."}

HOW_CF = ("<p>On this page, the <strong>Conditional Formatting</strong> buttons above the sheet work like Excel's Highlight Cells Rules: "
          "<strong>Greater Than</strong>, <strong>Less Than</strong> and <strong>Equal To</strong>. Select the cells first: drag across them, "
          "or type a range such as <strong>B2:B7</strong> in the Name Box and press <kbd>Enter</kbd>.</p>")
HOW_FILL = "<p>Then fill it down: select the cell and the cells under it and click <strong>Fill down</strong> (or press <kbd>Ctrl</kbd> + <kbd>D</kbd>).</p>"


def sheet(cells, cols, rows, open_=(), target=(), widths=None, fill=False, cond_=False, cf=None, fmt_=None):
    s = {"cells": cells, "cols": cols, "rows": rows, "fmt": fmt_ if fmt_ is not None else bold_head(cols)}
    if fill:
        s["fill"] = True
    if cond_:
        s["cond"] = True
    if cf:
        s["cf"] = cf
    if open_:
        s["open"] = list(open_)
    if target:
        s["target"] = list(target)
    if widths:
        s["widths"] = widths
    return s


def rule(range_, op, v, style="red"):
    return {"range": range_, "op": op, "v": v, "style": style}


def col(letter, r1, r2):
    return [f"{letter}{r}" for r in range(r1, r2 + 1)]


def fill_col(letter, r1, r2, f):
    """{"C2": f with row 2, ...}: the same formula filled down, written with {r} for the row."""
    return {f"{letter}{r}": f.format(r=r) for r in range(r1, r2 + 1)}


def lines(cells):
    return [f"{k}: {v}" for k, v in cells.items()]


def predict(cells, cols, rows):
    return {"cells": cells, "cols": cols, "rows": rows, "fmt": bold_head(cols)}


SCORES = table(["Name", "Score"], [["Ana", 72], ["Ben", 45], ["Cai", 50], ["Dee", 38], ["Eli", 91]])
CLUBS = table(["Name", "Club"], [["Zara", "Art"], ["Leo", "Chess"], ["Amir", "Music"], ["Ella", "Art"], ["Kofi", "Chess"]])
PRICES = table(["Item", "Price"], [["Book", 12], ["Pen", 2], ["Bag", 25], ["Ruler", 1.5], ["Cap", 10]])
STOCK = table(["Item", "Stock"], [["Pens", 24], ["Rulers", 3], ["Glue", 0], ["Tape", 8], ["Paper", 4]])
ORDERS = table(["Name", "Order ($)"], [["Ana", 45], ["Ben", 22], ["Cai", 30], ["Dee", 18]])
RESULTS = table(["Name", "Score", "Result"], [["Ana", 72, "Pass"], ["Ben", 45, "Try again"], ["Cai", 50, "Pass"], ["Dee", 38, "Try again"], ["Eli", 91, "Pass"]])
SIGNUPS = table(["Name", "Club", "Age"], [["Zara", "Chess", 11], ["Leo", "Art", 13], ["Amir", "Chess", 12], ["Ella", "Music", 10], ["Kofi", "Chess", 14], ["Mia", "Art", 12]])
SALES = table(["Item", "Type", "Sold"], [["Crisps", "Snacks", 12], ["Juice", "Drinks", 8], ["Apples", "Snacks", 15], ["Water", "Drinks", 10], ["Cookies", "Snacks", 9]])
SPEND = table(["Item", "Who", "Cost ($)"], [["Comic", "Ana", 4], ["Snack", "Ben", 2], ["Game", "Ana", 15], ["Book", "Ben", 8], ["Pens", "Ana", 3]])
SHELF = table(["Item", "Stock"], [["Pens", 24], ["Rulers", 3], ["Glue sticks", 0], ["Tape", 8], ["Paper", 4], ["Folders", 12]])
TEST = table(["Name", "Score"], [["Ana", 72], ["Ben", 85], ["Cai", 50], ["Dee", 93], ["Eli", 64], ["Fay", 81]])
SHOP = table(["Item", "Type", "Stock", "Status"], [["Pens", "Stationery", 24], ["Rulers", "Stationery", 3], ["Glue sticks", "Stationery", 0],
                                                  ["Crisps", "Snacks", 4], ["Apples", "Snacks", 15], ["Juice", "Snacks", 8]])
W2 = {"A": 84, "B": 96}
W3 = {"A": 76, "B": 70, "C": 100}
WSIGN = {"A": 76, "B": 76, "C": 60}
WSALES = {"A": 84, "B": 76, "C": 76}
WSHELF = {"A": 110, "B": 76}
WSHOP = {"A": 86, "B": 84, "C": 58, "D": 76}
SCORE_FORM = fill_col("C", 2, 6, "=B{r}>=50")
IF_FORM = fill_col("C", 2, 6, '=IF(B{r}>=50,"Pass","Try again")')
STOCK_IF = fill_col("C", 2, 6, '=IF(B{r}<5,"Reorder","OK")')


def means(sign, pos, answer, others, explain):
    """A quiz step: what does this comparison sign mean?"""
    return {"type": "quiz", "title": f"What does {sign} mean?", "ask": f"In the formula =A2{sign}B2, what does {sign} mean?",
            "options": [answer, *others], "answer": 0, "explain": explain, "pos": pos}


def lessons():
    out = []

    # ---------- Lesson 1: Comparisons ----------
    out.append({
        "id": "comparisons", "title": "Comparisons",
        "summary": "Ask Excel a question about two values with = < > <= >= and <>, and read its answer: TRUE or FALSE.",
        "steps": [
            {"type": "learn", "title": "TRUE or FALSE",
             "html": "<p>A <strong>comparison</strong> asks a question about two values, such as \u201cis B2 50 or more?\u201d. "
                     "Like every formula, it starts with <strong>=</strong>.</p><!--term-->"
                     "<p>Excel answers with <strong>TRUE</strong> (yes) or <strong>FALSE</strong> (no). Each sign asks a different question:</p>"
                     "<ul><li><strong>=</strong> equal to: are both values the same? =B2=50 is TRUE only when B2 is exactly 50.</li>"
                     "<li><strong>&gt;</strong> greater than: is the left value bigger? =B2&gt;50 is TRUE for 51, but not for 50.</li>"
                     "<li><strong>&lt;</strong> less than: is the left value smaller? =B2&lt;50 is TRUE for 49, but not for 50.</li>"
                     "<li><strong>&gt;=</strong> greater than or equal to: is it bigger or the same? =B2&gt;=50 is TRUE for 50 and 51.</li>"
                     "<li><strong>&lt;=</strong> less than or equal to: is it smaller or the same? =B2&lt;=50 is TRUE for 50 and 49.</li></ul><!--term-->"
                     "<p>The first <strong>=</strong> starts the formula. A sign after it asks the question. In <strong>&gt;=</strong> and <strong>&lt;=</strong>, type the <strong>=</strong> second.</p>"
                     "<p>A pass is 50 or more, so C2 holds <strong>=B2&gt;=50</strong>, and the cells under it test each row.</p>"
                     "<p>Try it: change Ben's score in <strong>B3</strong> from 45 to <strong>55</strong>. Watch C3.</p>",
             "terms": [term("Comparison"), term("TRUE and FALSE")],
             "image": img("comparison-signs", "The six comparison signs with what they mean: = equal to, <> not equal to, > greater than, < less than, >= greater than or equal to, and <= less than or equal to. Beside them, the formula =B2>=50 with B2 holding 72 gives TRUE, and with B2 holding 45 gives FALSE"),
             "sheet": sheet({**SCORES, "C1": "50 or more?", **SCORE_FORM}, 3, 6, open_=col("B", 2, 6), target=["B3"], widths={"A": 70, "B": 70, "C": 110}),
             "after": "<p>C3 changed from FALSE to TRUE as soon as the score changed. The answer always follows the numbers.</p>",
             "cheat": [{"code": "=B2>=50", "say": "TRUE when B2 is 50 or more, FALSE when it is not"},
                       {"code": "= > < >= <=", "say": "Equal, greater, less, greater or equal, less or equal"}]},
            means("=", 3, "Is equal to", ["Is not equal to", "Is greater than", "Is less than"],
                  "= asks whether the two values are the same."),
            means(">", 0, "Is greater than", ["Is less than", "Is greater than or equal to", "Is equal to"],
                  "> asks whether the left value is bigger than the right one. If they are the same, the answer is FALSE."),
            means("<", 2, "Is less than", ["Is greater than", "Is less than or equal to", "Is not equal to"],
                  "< asks whether the left value is smaller than the right one. If they are the same, the answer is FALSE."),
            means(">=", 1, "Is greater than or equal to", ["Is greater than", "Is less than or equal to", "Is not equal to"],
                  ">= is TRUE when the left value is bigger than the right one, or the same."),
            means("<=", 3, "Is less than or equal to", ["Is less than", "Is greater than or equal to", "Is equal to"],
                  "<= is TRUE when the left value is smaller than the right one, or the same."),
            {"type": "quiz", "ask": "What does =12>8 show?",
             "options": ["TRUE", "FALSE", "12", "4"],
             "answer": 0, "explain": "12 is greater than 8, so the answer to the question is yes: TRUE."},
            {"type": "learn", "title": "Not equal to, and text",
             "html": "<p>The sign <strong>&lt;&gt;</strong> means <strong>not equal to</strong>. It gives TRUE when the two values are different.</p><!--term-->"
                     "<p>You can compare text too. Put the text in quotes, such as <strong>=B2&lt;&gt;\"Art\"</strong>. Capital letters do not matter, so Art, art and ART are all the same.</p>"
                     "<p>Try it: change Leo's club in <strong>B3</strong> to <strong>art</strong>, in small letters. Watch C3.</p>",
             "terms": [term("Not equal to (<>)")],
             "image": img("not-equal-text", "A small table of pupils and their clubs, with =B2<>\"Art\" in column C. Zara's Art gives FALSE, Leo's Chess gives TRUE. A note says that capital letters do not matter, so art in small letters equals Art"),
             "sheet": sheet({**CLUBS, "C1": "Not Art?", **fill_col("C", 2, 6, '=B{r}<>"Art"')}, 3, 6, open_=col("B", 2, 6), target=["B3"], widths={"A": 70, "B": 76, "C": 90}),
             "after": "<p>C3 is now FALSE: art is equal to Art, because capital letters do not matter.</p>",
             "cheat": [{"code": "<>", "say": "Not equal to"}, {"code": "=A2=\"Pens\"", "say": "Compare text: put it in quotes"}],
             "remember": REM[1]},
            means("<>", 1, "Is not equal to", ["Is equal to", "Is the same as or bigger than", "Is greater than"],
                  "<> is TRUE when the two values are different, and FALSE when they are the same."),
            {"type": "quiz", "title": "Predict the result",
             "ask": "B2 holds 40. What does =B2<=40 show?",
             "sheet": predict({"A1": "Value", "A2": "40", "B1": "Formula", "B2": "=A2<=40"}, 2, 2),
             "options": ["TRUE", "FALSE", "40", "#VALUE!"],
             "answer": 0, "explain": "<= means less than or equal to. 40 is equal to 40, so the answer is TRUE. With < alone it would be FALSE."},
            {"type": "fill", "ask": "Complete the sentences about comparisons.",
             "code": ["<> means not [[equal]] to.", "=5>=5 gives [[TRUE]]."],
             "extra": ["FALSE", "more"],
             "explain": "<> is not equal to. >= includes the number itself, so 5 >= 5 is TRUE."},
            {"type": "code", "title": "Find the mistake: Cai has 50",
             "html": "<p>A pass is <strong>50 or more</strong>. But column C uses <strong>=B2&gt;50</strong>, so Cai's score of exactly 50 shows FALSE.</p>"
                     "<p>Change <strong>C2</strong> to use <strong>&gt;=</strong>, then fill it down to C6. You should see TRUE for Ana, Cai and Eli.</p>" + HOW_FILL,
             "sheet": sheet({**SCORES, "C1": "50 or more?", **fill_col("C", 2, 6, "=B{r}>50")}, 3, 6, open_=col("C", 2, 6), target=col("C", 2, 6),
                            widths={"A": 70, "B": 70, "C": 110}, fill=True),
             "hint": "Type =B2>=50 in C2. Then select C2:C6 and click Fill down.",
             "checks": [value("C4", True, "C4 shows TRUE for Cai's 50", "Cai has 50, which is a pass. C4 shows {got}: use >= so 50 counts."),
                        value("C2", True), value("C3", False), value("C6", True), refs("C6", [50])],
             "solution": lines(SCORE_FORM)},
            {"type": "code", "title": "Your turn: over $10?",
             "html": "<p>Which items cost <strong>more than $10</strong>?</p>"
                     "<ul><li>In <strong>C2</strong>, type a comparison that shows TRUE when the price in B2 is greater than 10.</li>"
                     "<li>Fill it down to <strong>C6</strong>.</li></ul>"
                     "<p>You should see TRUE for the book and the bag. The cap costs exactly $10, so it is not more than 10.</p>",
             "sheet": sheet({**PRICES, "C1": "Over $10?"}, 3, 6, target=col("C", 2, 6), widths={"A": 70, "B": 70, "C": 96}, fill=True),
             "hint": "Type =B2>10 in C2, then select C2:C6 and click Fill down.",
             "checks": [value("C2", True), value("C3", False), value("C4", True), value("C6", False, fail="The cap costs exactly 10, which is not more than 10. C6 shows {got}."), refs("C2", [10])],
             "solution": lines(fill_col("C", 2, 6, "=B{r}>10"))},
        ]})

    # ---------- Lesson 2: IF ----------
    out.append({
        "id": "the-if-function", "title": "IF: Pass or Try Again",
        "summary": "Use IF to show one answer when a test is TRUE and another when it is FALSE, such as Pass or Try again, and fill it down a table.",
        "steps": [
            {"type": "learn", "title": "Two answers from one test",
             "html": "<p>TRUE and FALSE are useful, but words are clearer. The <strong>IF function</strong> shows one answer when a test is TRUE, and another when it is FALSE.</p><!--term-->"
                     "<p>The test inside IF is the <strong>logical test</strong>. It is a comparison, such as <strong>B2&gt;=50</strong>.</p><!--term-->"
                     "<p>C2 holds <strong>=IF(B2&gt;=50,\"Pass\",\"Try again\")</strong>. Read it as: if B2 is 50 or more, show Pass; if not, show Try again.</p>"
                     "<p>Try it: change Ben's score in <strong>B3</strong> to <strong>60</strong>.</p>",
             "terms": [term("IF function"), term("Logical test")],
             "image": img("if-flow", "A flow diagram of =IF(B2>=50,\"Pass\",\"Try again\"). The score in B2 goes into a diamond that asks: is B2 50 or more? The TRUE arrow leads to Pass and the FALSE arrow leads to Try again"),
             "sheet": sheet({**SCORES, "C1": "Result", **IF_FORM}, 3, 6, open_=col("B", 2, 6), target=["B3"], widths={"A": 70, "B": 70, "C": 100}),
             "after": "<p>Ben's result changed to Pass. IF looks at the test again every time the score changes.</p>",
             "excel": IF_BOX,
             "cheat": [{"code": "=IF(B2>=50,\"Pass\",\"Try again\")", "say": "Pass if B2 is 50 or more, Try again if not"}]},
            {"type": "quiz", "ask": "B2 holds 49. What does =IF(B2>=50,\"Pass\",\"Try again\") show?",
             "options": ["Try again", "Pass", "FALSE", "49"],
             "answer": 0, "explain": "49 is not 50 or more, so the test is FALSE and IF shows its third part: Try again."},
            {"type": "learn", "title": "Three parts, split by commas",
             "html": "<p>IF has three parts inside its brackets, split by commas:</p>"
                     "<ol><li>the <strong>logical test</strong>, such as B2&lt;5</li><li>the <strong>value if true</strong>, such as \"Reorder\"</li>"
                     "<li>the <strong>value if false</strong>, such as \"OK\"</li></ol><!--term-->"
                     "<p>Text answers go in quotes. Numbers do not: <strong>=IF(B2&gt;=30,0,5)</strong> shows the number 0 or 5.</p>"
                     "<p>Try it: in <strong>C2</strong>, type <strong>=IF(B2&lt;5,\"Reorder\",\"OK\")</strong>.</p>" + HOW_FILL,
             "terms": [term("Value if true / Value if false")],
             "image": img("if-parts", "The formula =IF(B2<5,\"Reorder\",\"OK\") with its three parts labelled: B2<5 is the logical test, \"Reorder\" is the value if true and \"OK\" is the value if false. The two commas between the parts are circled"),
             "sheet": sheet({**STOCK, "C1": "Status"}, 3, 6, target=col("C", 2, 6), widths={"A": 70, "B": 70, "C": 90}, fill=True),
             "after": "<p>Rulers, Glue and Paper show Reorder: each has fewer than 5 left. Pens and Tape show OK.</p>",
             "excel": IF_BOX,
             "cheat": [{"code": "=IF(test,yes,no)", "say": "Three parts, split by commas"}, {"code": "\"Reorder\"", "say": "Text answers go in quotes; numbers do not"}],
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B2 holds 10. What does C2 show?",
             "sheet": predict({"A1": "Item", "B1": "Size", "C1": "Big?", "A2": "Box", "B2": "10", "C2": '=IF(B2>10,"Big","Small")'}, 3, 2),
             "options": ["Small", "Big", "FALSE", "10"],
             "answer": 0, "explain": "10 is not greater than 10, so the test is FALSE and IF shows the third part: Small. With >= it would show Big."},
            {"type": "fill", "ask": "Complete the sentences about IF.",
             "code": ["IF has [[three]] parts, split by commas.", "Text answers go inside [[quotes]]."],
             "extra": ["two", "brackets"],
             "explain": "The three parts are the test, the value if true and the value if false. Text answers need quotes, numbers do not."},
            {"type": "code", "title": "Find the mistake: #NAME?",
             "html": "<p>Every cell in column C shows <strong>#NAME?</strong>. The formula is <strong>=IF(B2&lt;5,Reorder,OK)</strong>: the words have no quotes, so Excel looks for something called Reorder and cannot find it.</p>"
                     "<p>Put the words in quotes in <strong>C2</strong>, then fill it down to C6.</p>",
             "sheet": sheet({**STOCK, "C1": "Status", **fill_col("C", 2, 6, "=IF(B{r}<5,Reorder,OK)")}, 3, 6, open_=col("C", 2, 6), target=col("C", 2, 6),
                            widths={"A": 70, "B": 70, "C": 90}, fill=True),
             "hint": "Type =IF(B2<5,\"Reorder\",\"OK\") in C2. Then select C2:C6 and click Fill down.",
             "checks": [value("C2", "OK"), value("C3", "Reorder"), value("C4", "Reorder"), value("C6", "Reorder"), uses("C6", "IF")],
             "solution": lines(STOCK_IF)},
            {"type": "code", "title": "Your turn: free delivery",
             "html": "<p>An online shop gives free delivery on orders of <strong>$30 or more</strong>. Other orders pay <strong>$5</strong>.</p>"
                     "<ul><li>In <strong>C2</strong>, use IF to show the number <strong>0</strong> when B2 is 30 or more, and <strong>5</strong> when it is not.</li>"
                     "<li>Fill it down to <strong>C5</strong>.</li></ul>"
                     "<p>These answers are numbers, so they need no quotes. You should see 0, 5, 0 and 5.</p>",
             "sheet": sheet({**ORDERS, "C1": "Delivery ($)"}, 3, 5, target=col("C", 2, 5), widths={"A": 70, "B": 90, "C": 100}, fill=True),
             "hint": "Type =IF(B2>=30,0,5) in C2, then select C2:C5 and click Fill down.",
             "checks": [value("C2", 0, fail="C2 should show the number 0 (no quotes round numbers). It shows {got}."), value("C3", 5, fail="C3 should show the number 5 (no quotes round numbers). It shows {got}."),
                        value("C4", 0, fail="Cai's order is exactly $30, which gets free delivery. C4 should show 0. It shows {got}."), value("C5", 5), uses("C2", "IF")],
             "solution": lines(fill_col("C", 2, 5, "=IF(B{r}>=30,0,5)"))},
        ]})

    # ---------- Lesson 3: COUNTIF ----------
    rc = {**RESULTS, "A8": "Passed", "B8": '=COUNTIF(C2:C6,"Pass")'}
    out.append({
        "id": "countif", "title": "COUNTIF: How Many Passed?",
        "summary": "Count only the cells that meet a condition with COUNTIF: the passes, the scores of 50 or more, or one club's members.",
        "steps": [
            {"type": "learn", "title": "Count the cells that match",
             "html": "<p><strong>COUNTIF</strong> counts the cells in a range that meet a condition. It needs two parts: the range to look in, and what to look for.</p><!--term-->"
                     "<p>What to look for is the <strong>criteria</strong>. Here it is the word \"Pass\", in quotes.</p><!--term-->"
                     "<p>B8 holds <strong>=COUNTIF(C2:C6,\"Pass\")</strong>, which shows 3.</p>"
                     "<p>Try it: change Ben's result in <strong>C3</strong> to <strong>Pass</strong>. Watch B8.</p>",
             "terms": [term("COUNTIF"), term("Criteria")],
             "image": img("countif-count", "A results table with Pass or Try again in column C. The three Pass cells are ticked, and an arrow leads from them to =COUNTIF(C2:C6,\"Pass\"), which shows 3"),
             "sheet": sheet(rc, 3, 8, open_=col("C", 2, 6), target=["C3"], widths=W3, fmt_={**bold_head(3), "A8": {"b": True}}),
             "after": "<p>B8 changed from 3 to 4 by itself: COUNTIF counts again whenever a cell in the range changes.</p>",
             "excel": COUNTIF_BOX,
             "cheat": [{"code": "=COUNTIF(C2:C6,\"Pass\")", "say": "How many cells in C2:C6 say Pass"}]},
            {"type": "quiz", "ask": "What does COUNTIF give you?",
             "options": ["How many cells meet the condition", "The total of the numbers that meet the condition", "The biggest value in the range", "TRUE or FALSE"],
             "answer": 0, "explain": "COUNTIF counts cells. To add up numbers that meet a condition, use SUMIF."},
            {"type": "learn", "title": "Count with a comparison",
             "html": "<p>The criteria can be a comparison too. Put the whole comparison in quotes: <strong>\"&gt;=50\"</strong>.</p>"
                     "<p>B9 holds <strong>=COUNTIF(B2:B6,\"&gt;=50\")</strong>: how many scores are 50 or more.</p>"
                     "<p>Text criteria ignore capitals, so \"pass\" also finds Pass.</p>"
                     "<p>Try it: in <strong>B10</strong>, count the scores <strong>under 50</strong>. You should see 2.</p>",
             "image": img("countif-criteria", "Four COUNTIF criteria and what each one counts. \"Pass\" counts cells that say Pass. \">=50\" counts numbers of 50 or more. \"<>Art\" counts cells that do not say Art. The number 10 counts cells equal to 10. The signs and words are inside quotes"),
             "sheet": sheet({**rc, "A9": "50 or more", "B9": '=COUNTIF(B2:B6,">=50")', "A10": "Under 50"}, 3, 10, target=["B10"], widths=W3,
                            fmt_={**bold_head(3), "A8": {"b": True}, "A9": {"b": True}, "A10": {"b": True}}),
             "after": "<p>=COUNTIF(B2:B6,\"&lt;50\") shows 2: Ben and Dee.</p>",
             "cheat": [{"code": "=COUNTIF(B2:B6,\">=50\")", "say": "How many numbers in B2:B6 are 50 or more"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =COUNTIF(B2:B6,\">50\") show?",
             "sheet": predict(SCORES, 2, 6),
             "options": ["2", "3", "5", "163"],
             "answer": 0, "explain": "Only 72 and 91 are greater than 50. Cai's 50 is not greater than 50, so the count is 2."},
            {"type": "fill", "ask": "Complete the sentences about COUNTIF.",
             "code": ["=COUNTIF(range, [[criteria]])", "COUNTIF [[counts]] cells. It does not add them up."],
             "extra": ["total", "adds"],
             "explain": "COUNTIF needs a range and criteria, and it gives how many cells match."},
            {"type": "code", "title": "Find the mistake: everyone passed?",
             "html": "<p>B8 should show how many pupils passed. It holds <strong>=COUNTA(C2:C6)</strong>, which counts every cell that is not empty, so it shows 5.</p>"
                     "<p>Change B8 to count only the cells that say <strong>Pass</strong>. You should see 3.</p>",
             "sheet": sheet({**RESULTS, "A8": "Passed", "B8": "=COUNTA(C2:C6)"}, 3, 8, open_=["B8"], target=["B8"], widths=W3, fmt_={**bold_head(3), "A8": {"b": True}}),
             "hint": "Type =COUNTIF(C2:C6,\"Pass\") in B8.",
             "checks": [value("B8", 3), uses("B8", "COUNTIF")],
             "solution": ['B8: =COUNTIF(C2:C6,"Pass")']},
            {"type": "code", "title": "Your turn: club sign-ups",
             "html": "<p>Six pupils signed up for a club.</p>"
                     "<ul><li>In <strong>B9</strong>, count how many chose <strong>Chess</strong>.</li>"
                     "<li>In <strong>B10</strong>, count how many are <strong>12 or older</strong>.</li></ul>"
                     "<p>You should see 3 and 4.</p>",
             "sheet": sheet({**SIGNUPS, "A9": "Chess", "A10": "12 or older"}, 3, 10, target=["B9", "B10"], widths={"A": 96, "B": 76, "C": 60},
                            fmt_={**bold_head(3), "A9": {"b": True}, "A10": {"b": True}}),
             "hint": "B9: =COUNTIF(B2:B7,\"Chess\"). B10: =COUNTIF(C2:C7,\">=12\").",
             "checks": [value("B9", 3), uses("B9", "COUNTIF"), value("B10", 4, fail="B10 should show 4: the ages 13, 12, 14 and 12. It shows {got}. Use \">=12\" so 12 counts."), uses("B10", "COUNTIF")],
             "solution": ['B9: =COUNTIF(B2:B7,"Chess")', 'B10: =COUNTIF(C2:C7,">=12")']},
        ]})

    # ---------- Lesson 4: SUMIF ----------
    sc = {**SALES, "A8": "Snacks", "C8": '=SUMIF(B2:B6,"Snacks",C2:C6)'}
    sfmt = {**bold_head(3), "A8": {"b": True}, "A9": {"b": True}, "A10": {"b": True}}
    out.append({
        "id": "sumif", "title": "SUMIF: Totals for One Group",
        "summary": "Add up only the numbers that meet a condition with SUMIF: the snacks sold, one person's spending, or the big sales.",
        "steps": [
            {"type": "learn", "title": "Add up one group",
             "html": "<p><strong>SUMIF</strong> adds up only the numbers that meet a condition. A snack bar wants the total number of snacks sold, not drinks.</p><!--term-->"
                     "<p>C8 holds <strong>=SUMIF(B2:B6,\"Snacks\",C2:C6)</strong>. It has three parts:</p>"
                     "<ol><li>the range to test: B2:B6, the types</li><li>the criteria: \"Snacks\"</li>"
                     "<li>the <strong>sum range</strong>: C2:C6, the numbers to add</li></ol><!--term-->"
                     "<p>Try it: change Water's type in <strong>B5</strong> to <strong>Snacks</strong>. Watch C8.</p>",
             "terms": [term("SUMIF"), term("Sum range")],
             "image": img("sumif-total", "A sales table with the types Snacks and Drinks in column B and the number sold in column C. The Snacks rows are shaded. Arrows from their numbers, 12, 15 and 9, lead to =SUMIF(B2:B6,\"Snacks\",C2:C6), which shows 36"),
             "sheet": sheet(sc, 3, 8, open_=col("B", 2, 6), target=["B5"], widths=WSALES, fmt_=sfmt),
             "after": "<p>C8 went from 36 to 46: Water's 10 is now counted as a snack.</p>",
             "excel": SUMIF_BOX,
             "cheat": [{"code": "=SUMIF(B2:B6,\"Snacks\",C2:C6)", "say": "Add the numbers in C2:C6 where B2:B6 says Snacks"}]},
            {"type": "quiz", "ask": "Which function adds up only the numbers that meet a condition?",
             "options": ["SUMIF", "COUNTIF", "SUM", "IF"],
             "answer": 0, "explain": "SUMIF adds up the numbers that match. COUNTIF only counts how many match, and SUM adds everything."},
            {"type": "learn", "title": "Two ways to use SUMIF",
             "html": "<p>When the numbers you test are the numbers you add, leave out the sum range. C9 holds <strong>=SUMIF(C2:C6,\"&gt;10\")</strong>: "
                     "it adds the sales of more than 10.</p>"
                     "<p>When you test one column and add another, give all three parts. The two ranges must be the same size and start on the same row, so each type lines up with its number.</p>"
                     "<p>Try it: in <strong>C10</strong>, add up the <strong>Drinks</strong> sold. You should see 18.</p>",
             "image": img("countif-vs-sumif", "The same sales table used twice. =COUNTIF(B2:B6,\"Snacks\") answers how many: 3 rows. =SUMIF(B2:B6,\"Snacks\",C2:C6) answers how much: 36 sold"),
             "sheet": sheet({**sc, "A9": "Over 10", "C9": '=SUMIF(C2:C6,">10")', "A10": "Drinks"}, 3, 10, target=["C10"], widths=WSALES, fmt_=sfmt),
             "after": "<p>=SUMIF(B2:B6,\"Drinks\",C2:C6) adds Juice's 8 and Water's 10: 18.</p>",
             "cheat": [{"code": "=SUMIF(C2:C6,\">10\")", "say": "Add the numbers in C2:C6 that are more than 10"}],
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =SUMIF(C2:C6,\">=10\") show?",
             "sheet": predict(SALES, 3, 6),
             "options": ["37", "27", "3", "54"],
             "answer": 0, "explain": "The numbers of 10 or more are 12, 15 and 10. Together they make 37. With \">10\" Water's 10 would be left out: 27."},
            {"type": "fill", "ask": "Complete the sentences about COUNTIF and SUMIF.",
             "code": ["COUNTIF answers how [[many]]?", "SUMIF answers how [[much]]?"],
             "extra": ["long", "often"],
             "explain": "COUNTIF counts the cells that match. SUMIF adds up their numbers."},
            {"type": "code", "title": "Find the mistake: 0 snacks",
             "html": "<p>C8 should add up the snacks sold, but it shows 0. It holds <strong>=SUMIF(C2:C6,\"Snacks\",B2:B6)</strong>: "
                     "the ranges are the wrong way round, so it looks for the word Snacks among the numbers.</p>"
                     "<p>Fix C8 so it tests the types and adds the numbers sold. You should see 36.</p>",
             "sheet": sheet({**SALES, "A8": "Snacks", "C8": '=SUMIF(C2:C6,"Snacks",B2:B6)'}, 3, 8, open_=["C8"], target=["C8"], widths=WSALES, fmt_=sfmt),
             "hint": "The range to test comes first: =SUMIF(B2:B6,\"Snacks\",C2:C6).",
             "checks": [value("C8", 36), uses("C8", "SUMIF")],
             "solution": ['C8: =SUMIF(B2:B6,"Snacks",C2:C6)']},
            {"type": "code", "title": "Your turn: who spent what?",
             "html": "<p>Ana and Ben share a list of things they bought.</p>"
                     "<ul><li>In <strong>C8</strong>, add up what <strong>Ana</strong> spent.</li>"
                     "<li>In <strong>C9</strong>, add up the costs of <strong>more than $5</strong>.</li></ul>"
                     "<p>You should see 22 and 23.</p>",
             "sheet": sheet({**SPEND, "A8": "Ana spent", "A9": "Over $5"}, 3, 9, target=["C8", "C9"], widths={"A": 90, "B": 60, "C": 80},
                            fmt_={**bold_head(3), "A8": {"b": True}, "A9": {"b": True}}),
             "hint": "C8: =SUMIF(B2:B6,\"Ana\",C2:C6). C9: =SUMIF(C2:C6,\">5\").",
             "checks": [value("C8", 22), uses("C8", "SUMIF"), value("C9", 23, fail="C9 should show 23: the game, $15, and the book, $8. It shows {got}."), uses("C9", "SUMIF")],
             "solution": ['C8: =SUMIF(B2:B6,"Ana",C2:C6)', 'C9: =SUMIF(C2:C6,">5")']},
        ]})

    # ---------- Lesson 5: Conditional formatting ----------
    out.append({
        "id": "conditional-formatting", "title": "Conditional Formatting",
        "summary": "Colour the cells that need attention, such as stock that is running low, with Highlight Cells Rules, and clear a rule you no longer need.",
        "steps": [
            {"type": "learn", "title": "Colour the cells that need attention",
             "html": "<p><strong>Conditional formatting</strong> colours a cell only when it meets a rule. It makes the important cells stand out, such as items that are running low.</p><!--term-->"
                     "<p>A <strong>rule</strong> is the test Excel uses to decide which cells to colour, such as Less Than 5. The colour changes by itself when a number changes.</p><!--term-->"
                     + HOW_CF +
                     "<p>Try it: select <strong>B2:B7</strong>, click <strong>Less Than</strong>, type <strong>5</strong> and click <strong>OK</strong>. "
                     "Then change Tape's stock in <strong>B5</strong> to <strong>2</strong>.</p>",
             "terms": [term("Conditional formatting"), term("Rule")],
             "image": img("highlight-cells-rules", "The Home tab with the Conditional Formatting menu open at Highlight Cells Rules, which lists Greater Than, Less Than and Equal To. Beside it, the Less Than box says Format cells that are LESS THAN 5 with Light Red Fill with Dark Red Text. Under it, a stock column where 3, 0 and 4 are coloured light red"),
             "sheet": sheet(SHELF, 2, 7, open_=col("B", 2, 7), target=col("B", 2, 7), widths=WSHELF, cond_=True),
             "after": "<p>Rulers, Glue sticks and Paper turned red. When Tape dropped to 2, it turned red too, with no extra clicks.</p>",
             "excel": CF_BOX,
             "cheat": [{"code": "Home > Conditional Formatting", "say": "Highlight Cells Rules: Greater Than, Less Than, Equal To"}]},
            {"type": "quiz", "ask": "B5 has a Less Than 5 rule. You change B5 from 8 to 2. What happens?",
             "options": ["B5 turns red at once", "Nothing, until you make the rule again", "Excel deletes the rule", "B5 changes back to 8"],
             "answer": 0, "explain": "The rule checks the cell every time it changes. 2 is less than 5, so B5 turns red at once."},
            {"type": "learn", "title": "Equal To, and clearing a rule",
             "html": "<p><strong>Equal To</strong> works with words too. Here a rule already colours <strong>Try again</strong> yellow.</p>"
                     "<p>Select only the data, not the heading. Excel counts any text as greater than any number, so a Greater Than rule would colour a heading too.</p>"
                     "<p>Use one or two colours, so the important cells still stand out.</p>"
                     "<p>Try it: select <strong>C2:C6</strong>, click <strong>Equal To</strong>, type <strong>Pass</strong>, pick the <strong>green</strong> colours and click <strong>OK</strong>. "
                     "Then open <strong>Clear Rules</strong> and choose <strong>From Selected Cells</strong>.</p>",
             "image": img("equal-to-and-clear", "A results column with an Equal To rule: Pass cells green and Try again cells yellow. Beside it, the Clear Rules menu with Clear Rules from Selected Cells and Clear Rules from Entire Sheet. A warning note shows a heading turned red by a Greater Than rule, because text counts as greater than any number"),
             "sheet": sheet(RESULTS, 3, 6, target=col("C", 2, 6), widths=W3, cond_=True, cf=[rule("C2:C6", "eq", "Try again", "yellow")]),
             "after": "<p>Clear Rules took the colours away, but the words in the cells stayed the same.</p>",
             "excel": CLEAR_BOX,
             "cheat": [{"code": "Clear Rules > From Selected Cells", "say": "Remove the rules from the selected cells"}],
             "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B2:B6 has a Greater Than 50 rule. How many cells are coloured?",
             "sheet": predict(SCORES, 2, 6),
             "options": ["2", "3", "5", "0"],
             "answer": 0, "explain": "Only 72 and 91 are greater than 50. Cai's 50 is equal to 50, not greater, so it is not coloured."},
            {"type": "fill", "ask": "Complete the sentences about conditional formatting.",
             "code": ["Home > Conditional [[Formatting]] > Highlight Cells Rules", "The colour changes by [[itself]] when a number changes."],
             "extra": ["Styles", "hand"],
             "explain": "Highlight Cells Rules is in the Conditional Formatting menu on the Home tab. The rule checks the cells whenever they change."},
            {"type": "code", "title": "Find the mistake: the wrong items are red",
             "html": "<p>The shop wants to see the items that are running low. But the rule on <strong>B2:B7</strong> is <strong>Greater Than 5</strong>, so it colours the full shelves.</p>"
                     "<ul><li>Clear the rule from <strong>B2:B7</strong>.</li><li>Add a <strong>Less Than 5</strong> rule to B2:B7.</li></ul>",
             "sheet": sheet(SHELF, 2, 7, target=col("B", 2, 7), widths=WSHELF, cond_=True, cf=[rule("B2:B7", "gt", 5)]),
             "hint": "Select B2:B7. Open Clear Rules and choose From Selected Cells. Then click Less Than, type 5 and click OK.",
             "checks": [cond("B2:B7", "lt", 5, "B2:B7 has a Less Than 5 rule, and no other rule",
                             "B2:B7 needs a Less Than 5 rule and nothing else. Now {got}.", only=True)],
             "solution": ["Clear rules B2:B7", "Highlight B2:B7: less than 5 (red)"]},
            {"type": "code", "title": "Your turn: top scores in green",
             "html": "<p>Show the scores of <strong>more than 80</strong> in green.</p>"
                     "<ul><li>Select <strong>B2:B7</strong>.</li><li>Add a <strong>Greater Than 80</strong> rule with <strong>Green Fill with Dark Green Text</strong>.</li></ul>"
                     "<p>You should see 85, 93 and 81 turn green.</p>",
             "sheet": sheet(TEST, 2, 7, target=col("B", 2, 7), widths=W2, cond_=True),
             "hint": "Type B2:B7 in the Name Box and press Enter. Click Greater Than, type 80, pick the green colours and click OK.",
             "checks": [cond("B2:B7", "gt", 80, "B2:B7 has a Greater Than 80 rule", "Add a Greater Than 80 rule to B2:B7. Now {got}."),
                        cond("B2:B7", "gt", 80, "The rule uses the green colours", "Pick Green Fill with Dark Green Text. Now {got}.", style="green")],
             "solution": ["Highlight B2:B7: greater than 80 (green)"]},
        ]})

    # ---------- Lesson 6: Quiz and project ----------
    proj = {**SHOP, "A9": "To reorder", "A10": "Snacks in stock"}
    proj_sol = {**fill_col("D", 2, 7, '=IF(C{r}<5,"Reorder","OK")'), "C9": '=COUNTIF(D2:D7,"Reorder")', "C10": '=SUMIF(B2:B7,"Snacks",C2:C7)'}
    out.append({
        "id": "section-8-quiz-and-project", "title": "Quiz and Project: Stock Checker",
        "summary": "Check what you learned in Section 8, then build a stock checker for a school shop with IF, COUNTIF, SUMIF and a Less Than rule, first here and then in Excel.",
        "steps": [
            {"type": "learn", "title": "Section 8 in a nutshell",
             "html": "<ul><li>A <strong>comparison</strong> such as =B2&gt;=50 gives <strong>TRUE</strong> or <strong>FALSE</strong>. &lt;&gt; means not equal to.</li>"
                     "<li><strong>IF</strong> shows one answer when its test is TRUE and another when it is FALSE: =IF(B2&gt;=50,\"Pass\",\"Try again\").</li>"
                     "<li><strong>COUNTIF</strong> counts the cells that meet the criteria. <strong>SUMIF</strong> adds up their numbers.</li>"
                     "<li><strong>Conditional formatting</strong> colours the cells that meet a rule, and the colours change by themselves.</li></ul>"
                     "<p>The project is a <strong>stock checker</strong> for a made-up school shop. It shows which items to order, how many there are, and the snacks left.</p>",
             "image": img("stock-checker", "The finished stock checker: a table of six items with their type, stock and status. Rulers, Glue sticks and Crisps show Reorder, and their stock numbers 3, 0 and 4 are coloured light red. Under the table, To reorder shows 3 and Snacks in stock shows 27")},
            {"type": "quiz", "ask": "What does =7<>7 show?",
             "options": ["FALSE", "TRUE", "7", "0"],
             "answer": 0, "explain": "<> asks whether the two values are different. 7 and 7 are the same, so the answer is FALSE."},
            {"type": "quiz", "ask": "Which sign means \u201cnot equal to\u201d in Excel?",
             "options": ["<>", "=<", "><", ">="],
             "answer": 0, "explain": "<> means not equal to. >= means greater than or equal to."},
            {"type": "quiz", "ask": "In =IF(B2>=50,\"Pass\",\"Try again\"), which part is the logical test?",
             "options": ["B2>=50", "\"Pass\"", "\"Try again\"", "The brackets"],
             "answer": 0, "explain": "The logical test is the comparison, B2>=50. \"Pass\" is the value if true and \"Try again\" is the value if false."},
            {"type": "quiz", "ask": "Which formula counts the cells in C2:C9 that say Pass?",
             "options": ["=COUNTIF(C2:C9,\"Pass\")", "=SUMIF(C2:C9,\"Pass\")", "=COUNT(C2:C9)", "=IF(C2:C9,\"Pass\")"],
             "answer": 0, "explain": "COUNTIF counts the cells that match. COUNT only counts cells that hold numbers."},
            {"type": "quiz", "ask": "B2:B9 holds the types and C2:C9 the numbers sold. Which formula adds up the snacks sold?",
             "options": ["=SUMIF(B2:B9,\"Snacks\",C2:C9)", "=SUMIF(C2:C9,\"Snacks\",B2:B9)", "=COUNTIF(B2:B9,\"Snacks\")", "=SUM(C2:C9)"],
             "answer": 0, "explain": "The range to test comes first, then the criteria, then the sum range: the numbers to add."},
            {"type": "quiz", "ask": "COUNTIF adds up the numbers that meet a condition.",
             "options": ["True", "False"], "answer": 1,
             "explain": "False. COUNTIF counts how many cells meet the condition. SUMIF adds up their numbers."},
            {"type": "quiz", "ask": "Where is Highlight Cells Rules in Excel?",
             "options": ["Home > Conditional Formatting", "Insert > Charts", "Data > Sort & Filter", "Formulas > Logical"],
             "answer": 0, "explain": "Highlight Cells Rules is in the Conditional Formatting menu on the Home tab."},
            {"type": "quiz", "ask": "A Less Than 5 rule is on B2:B7. Which cells does it colour?",
             "options": ["The cells in B2:B7 that are below 5", "The cells in B2:B7 that are above 5", "Every cell in B2:B7", "Only B2"],
             "answer": 0, "explain": "A rule colours only the cells that meet it: here the ones below 5."},
            {"type": "fill", "ask": "Complete the sentences about IF.",
             "code": ["The comparison inside IF is the logical [[test]].", "Text answers go in [[quotes]], and numbers do not."],
             "extra": ["range", "brackets"],
             "explain": "The logical test decides which answer IF shows. Text answers need quotes."},
            {"type": "fill", "ask": "Complete the sentences about COUNTIF, SUMIF and rules.",
             "code": ["[[SUMIF]] adds up only the numbers that meet a condition.", "A [[rule]] decides which cells conditional formatting colours."],
             "extra": ["COUNT", "chart"],
             "explain": "SUMIF adds up the numbers that match. A rule, such as Less Than 5, decides which cells are coloured."},
            {"type": "code", "project": True, "title": "Project: Stock checker",
             "html": "<p>This school shop needs to know what to order. Build a stock checker.</p>"
                     "<ul><li>In <strong>D2</strong>, use IF to show <strong>Reorder</strong> when the stock in C2 is less than 5, and <strong>OK</strong> when it is not. Fill it down to <strong>D7</strong>.</li>"
                     "<li>In <strong>C9</strong>, use COUNTIF to count the Reorder cells in D2:D7.</li>"
                     "<li>In <strong>C10</strong>, use SUMIF to add up the stock of the <strong>Snacks</strong>.</li>"
                     "<li>Add a <strong>Less Than 5</strong> rule to <strong>C2:C7</strong>, with the light red colours.</li></ul>"
                     "<p>You should see Reorder for Rulers, Glue sticks and Crisps, then 3 and 27.</p>",
             "sheet": sheet(proj, 4, 10, target=col("D", 2, 7) + ["C9", "C10"], widths=WSHOP, fill=True, cond_=True,
                            fmt_={**bold_head(4), "A9": {"b": True}, "A10": {"b": True}}),
             "hint": "D2: =IF(C2<5,\"Reorder\",\"OK\"), then fill down to D7. C9: =COUNTIF(D2:D7,\"Reorder\"). C10: =SUMIF(B2:B7,\"Snacks\",C2:C7). "
                     "Then select C2:C7, click Less Than, type 5 and click OK.",
             "checks": [value("D3", "Reorder", "D2:D7 shows Reorder for Rulers", "D3 should show Reorder: Rulers has 3. It shows {got}."),
                        value("D7", "OK", "D7 shows OK for Juice", "D7 should show OK: Juice has 8. It shows {got}. Did you fill the IF down to D7?"),
                        uses("D2", "IF"), value("C9", 3), uses("C9", "COUNTIF"), value("C10", 27), uses("C10", "SUMIF"),
                        cond("C2:C7", "lt", 5, "C2:C7 has a Less Than 5 rule", "Add a Less Than 5 rule to C2:C7. Now {got}.", style="red")],
             "solution": lines(proj_sol) + ["Highlight C2:C7: less than 5 (red)"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and build the stock checker in the real program.</p>"
                     "<ol><li>Download the practice file and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click <strong>D2</strong> and type <strong>=IF(C2&lt;5,\"Reorder\",\"OK\")</strong>. Press <kbd>Enter</kbd>.</li>"
                     "<li>Click D2 again and double-click the small square at its bottom right corner (the fill handle) to fill it down to D7.</li>"
                     "<li>In <strong>C9</strong>, type <strong>=COUNTIF(D2:D7,\"Reorder\")</strong>. In <strong>C10</strong>, type <strong>=SUMIF(B2:B7,\"Snacks\",C2:C7)</strong>.</li>"
                     "<li>Select <strong>C2:C7</strong>. Click <strong>Home &gt; Conditional Formatting &gt; Highlight Cells Rules &gt; Less Than</strong>. "
                     "Type <strong>5</strong>, keep <strong>Light Red Fill with Dark Red Text</strong> and click <strong>OK</strong>.</li>"
                     "<li>Change the stock of Juice to <strong>2</strong>: D7 says Reorder, C9 says 4 and C7 turns red. Then change it back to 8.</li>"
                     "<li>Save your work with <kbd>Ctrl</kbd> + <kbd>S</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>Then open the model answer to compare.</p>",
             "excel": {"path": "Home > Conditional Formatting > Highlight Cells Rules",
                       "note": "In Excel the box for the value can also take a cell, such as =$F$1, so the reorder level can live in its own cell. This page takes a typed value only."},
             "remember": REM[6]},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    import sys
    sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
    from make_excel_section1 import balance_first
    balance_first(data["lessons"], 8)
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-8.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-8.json", sum(len(les["steps"]) for les in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
