"""Builds content/excel-igcse/section-5.json (Excel for IGCSE ICT, Section 5 Decisions). Run: python3 scripts/make_excel_igcse_section5.py
Diagrams: scripts/make_excel_igcse_diagrams.py. Notes: scripts/make_excel_igcse_notes5.py. Practice files: scripts/make_excel_igcse_practice.py.

All data and tasks are original (no booklet text or files): the Reading Challenge table (lessons 1-5) and the Bike Hire exam task (lesson 6).
The engine (js/excel-course.js) gained AND, OR and NOT in this section. IF and nested IF already worked.
Key word cards and Remember lines were approved by Mark on 22 Dec 2026.
Checked in LibreOffice: the AND, OR, NOT, blank and "" text results. 10<=B2<=19 is only said not to work (LibreOffice and Excel differ on what it gives)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section2 import val, refs  # noqa: E402
from make_excel_section3 import fn  # noqa: E402
from make_excel_igcse_section1 import balance  # noqa: E402
from make_excel_igcse_section2 import img, widen, XC  # noqa: E402

T = {
    "IF function": ("Shows one of two answers, depending on a test.", '=IF(B2>=10,"Award","Keep going")', "IF"),
    "Logical test": ("The question IF asks.", "B2>=10", None),
    "Value if true": ("What shows when the test is true.", '"Award"', None),
    "Value if false": ("What shows when the test is false.", '"Keep going"', None),
    "Nested IF": ("An IF inside another IF, for three or more answers.", '=IF(B2>=20,"Gold",IF(B2>=10,"Silver","Keep going"))', None),
    "Order of tests": ("Excel stops at the first test that is true.", ">=20 before >=10", None),
    "AND": ("True only when every test is true.", '=AND(B2>=10,C2="Yes")', "AND"),
    "Between two numbers": ("Two tests joined with AND.", "AND(B2>=10,B2<=19)", "AND"),
    "OR": ("True when at least one test is true.", '=OR(B2>=20,C2="Yes")', "OR"),
    "NOT": ("Turns true into false, and false into true.", '=NOT(C2="Yes")', "NOT"),
    "Blank test": ("Checks if a cell is empty.", 'B2=""', None),
    "Blank answer": ("\"\" makes IF show nothing.", '=IF(B2="","",IF(B2>=10,"Award","Keep going"))', '""'),
}


def term(word):
    say, eg, mark = T[word]
    t = {"word": word, "say": say, "eg": eg}
    if mark:
        t["mark"] = mark
    return t


REM = {
    1: ["IF has three parts: test, value if true, value if false.",
        "Text answers go in quotes. Numbers do not."],
    2: ["With >=, test the biggest number first.",
        "Three answers need two IFs.",
        "Every IF needs its own closing bracket."],
    3: ["AND goes inside IF as the logical test.",
        "Separate the tests with commas.",
        "To test \"between\", use AND. 10<=B2<=19 does not work."],
    4: ["AND needs all the tests. OR needs only one.",
        "NOT(C2=\"Yes\") gives the same result as C2<>\"Yes\"."],
    5: ["An empty cell counts as 0 in a number test, so it can get the wrong answer.",
        "Test for blank first.",
        "A formula that shows \"\" holds text, and Excel treats text as bigger than any number."],
    6: ["Section 5 uses IF, nested IF, AND, OR, NOT and \"\"."],
}


def rem(n, a=0, b=None):
    """Remember boxes are raw HTML."""
    return [x.replace("<", "&lt;").replace(">", "&gt;") for x in REM[n][a:b]]


IF_BOX = {"path": "Formulas > Logical > IF",
          "note": "Or type <strong>=IF(</strong> in the cell. Excel shows <strong>logical_test</strong>, <strong>value_if_true</strong> and <strong>value_if_false</strong> under the cell."}
LOGIC_BOX = {"path": "Formulas > Logical",
             "note": "<strong>AND</strong>, <strong>OR</strong> and <strong>NOT</strong> are in this list. You can also type them inside IF."}
EXAM_TEXT = {"exam": True, "title": "Exam tip: copy the answers exactly",
             "note": "Spell each answer as the question spells it, and put text in quote marks. <strong>\"Awards\"</strong> is not <strong>\"Award\"</strong>."}
EXAM_ORDER = {"exam": True, "title": "Exam tip: test the edge numbers",
              "note": "If the rule says <strong>10 or more</strong>, use <strong>&gt;=10</strong>, not <strong>&gt;10</strong>. Check a row that holds exactly 10."}
EXAM_AND = {"exam": True, "title": "Exam tip: look for and / or",
            "note": "\"Both\" or \"and\" in the question means <strong>AND</strong>. \"Either\" or \"or\" means <strong>OR</strong>."}
EXAM_TASK = {"exam": True, "title": "Exam tip: fill, then check",
             "note": "Write the formula in the first row, fill it down, then check at least two rows by hand. Look hard at rows with empty cells."}

DATA = [("Ana", "24", "Yes"), ("Ben", "12", "No"), ("Cal", "7", "Yes"), ("Dot", "20", "No"), ("Eve", "10", "Yes"), ("Fay", "3", "No")]
GAPS = [("Ana", "24"), ("Ben", ""), ("Cal", "7"), ("Dot", "20"), ("Eve", ""), ("Fay", "10")]


def table(rows, head):
    c = {f"{'ABC'[i]}1": h for i, h in enumerate(head)}
    for r, row in enumerate(rows, 2):
        for i, v in enumerate(row):
            if v:
                c[f"{'ABC'[i]}{r}"] = v
    return c


READ = table(DATA, ("Name", "Books", "Form returned"))
GAP = table(GAPS, ("Name", "Books"))


def sheet(extra, open_=(), data=READ, cols=4, **kw):
    head = [f"{'ABCD'[i]}1" for i in range(cols)]
    sh = {"cells": data | {"D1": "Result"} | extra, "cols": cols, "rows": 8, "bold": head, "open": list(open_), "target": list(open_), "widths": {"C": 130, "D": 120}}
    sh.update(kw)
    return sh


def gap(extra, open_=(), **kw):
    sh = {"cells": GAP | {"C1": "Result"} | extra, "cols": 3, "rows": 8, "bold": ["A1", "B1", "C1"], "open": list(open_), "target": list(open_), "widths": {"C": 130}}
    sh.update(kw)
    return sh


def col(letter, formula, first=2, last=7):
    """The same formula on every row; {r} is the row number."""
    return {f"{letter}{r}": formula.format(r=r) for r in range(first, last + 1)}


def cells(letter, first=2, last=7):
    return [f"{letter}{r}" for r in range(first, last + 1)]


def filled(letter, formula, first=2, last=7):
    """Solution lines for a formula filled down: the references move with the row."""
    return [f"{letter}{r}: " + re.sub(r"\b([ABCD])2\b" if first == 2 else r"\b([ABCD])4\b", lambda m: f"{m[1]}{r}", formula) for r in range(first, last + 1)]


def vals(letter, answers, first=2):
    return [val(f"{letter}{r}", a, formula=True, label=f"{letter}{r} shows {a if a != '' else 'nothing'}",
                fail=f"{letter}{r} should show {a if a != '' else 'nothing'}. It shows {{got}}.") for r, a in enumerate(answers, first)]


def quiz(ask, options, explain, **kw):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain} | kw


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": explain}


def code(title, html, sh, hint, checks, solution, **kw):
    return {"type": "code", "title": title, "html": html, "sheet": sh, "hint": hint, "checks": checks, "solution": solution} | kw


FILL = " Then fill it down to row 7: select D2 to D7 and use <strong>Fill down</strong>."


def lessons():
    out = []

    # 1. IF recap
    f1 = '=IF(B{r}>=10,"Award","Keep going")'
    out.append({"id": "if-recap-two-answers", "title": "IF Recap: Two Answers",
                "summary": "Recap the IF function: a test, a value if true and a value if false.",
                "steps": [
                    {"type": "learn", "title": "A formula that decides",
                     "html": "<p>A school has a Reading Challenge. A pupil who has read <strong>10 books or more</strong> gets an award.</p>"
                             "<p>The <strong>IF function</strong> shows one of two answers.</p><!--term-->"
                             "<p>First it asks a question, called the <strong>logical test</strong>.</p><!--term-->"
                             "<p>If the answer is true, it shows the <strong>value if true</strong>.</p><!--term-->"
                             "<p>If not, it shows the <strong>value if false</strong>.</p><!--term-->"
                             "<p>Try it: change <strong>B4</strong> from 7 to 15. Watch <strong>D4</strong>.</p>",
                     "terms": [term("IF function"), term("Logical test"), term("Value if true"), term("Value if false")],
                     "image": img("if-three-parts", "The formula IF B2 is 10 or more, Award, Keep going, split into three parts: the logical test, the value if true and the value if false"),
                     "excel": IF_BOX,
                     "sheet": sheet(col("D", f1), ["B4"]),
                     "after": "<p>Ana has 24 books, so D2 shows <strong>Award</strong>. Cal has 7, so D4 shows <strong>Keep going</strong>.</p>",
                     "cheat": [{"code": f1.format(r=2), "say": "Show Award for 10 or more books, else Keep going"}],
                     "remember": rem(1)},
                    quiz('B2 holds 10. What does =IF(B2>=10,"Award","Keep going") show?', ["Award", "Keep going", "TRUE", "10"],
                         "The test 10>=10 is true, because >= includes the number itself.", title="Predict the result"),
                    fill("Complete the sentences about IF.", ["The question IF asks is the [[logical test]].", "Text answers go inside [[quotes]].", "IF has [[three]] parts."],
                         ["two", "brackets"], "IF has a test, a value if true and a value if false. Text needs quote marks."),
                    code("Your turn: book badges",
                         "<p>A pupil who has read <strong>20 books or more</strong> is a <strong>Star</strong>. Everyone else shows <strong>Reader</strong>.</p><p>Type the formula in <strong>D2</strong>." + FILL + "</p>",
                         sheet({}, cells("D"), fill=True),
                         'D2 is =IF(B2>=20,"Star","Reader"). Then fill down to D7.',
                         vals("D", ["Star", "Reader", "Reader", "Star", "Reader", "Reader"]) + [fn("D2", "IF"), refs("D2", 1, allow=[20])],
                         filled('D', '=IF(B2>=20,"Star","Reader")'), excel=EXAM_TEXT),
                    code("Find the mistake: missing quotes",
                         "<p><strong>D2</strong> should show <strong>Award</strong>. It shows <strong>#NAME?</strong>.</p><p>Retype the formula in D2.</p>",
                         sheet({"D2": "=IF(B2>=10,Award,Keep)"}, ["D2"]),
                         'Text needs quote marks: =IF(B2>=10,"Award","Keep going").',
                         vals("D", ["Award"]) + [fn("D2", "IF")], ['D2: =IF(B2>=10,"Award","Keep going")']),
                ]})

    # 2. Nested IF
    f2 = '=IF(B{r}>=20,"Gold",IF(B{r}>=10,"Silver","Keep going"))'
    out.append({"id": "nested-if-three-answers", "title": "Nested IF: Three Answers",
                "summary": "Put one IF inside another to give three or more answers, and get the order of the tests right.",
                "steps": [
                    {"type": "learn", "title": "An IF inside an IF",
                     "html": "<p>The challenge now has three levels: <strong>Gold</strong> for 20 books or more, <strong>Silver</strong> for 10 or more, and <strong>Keep going</strong> for the rest.</p>"
                             "<p>One IF gives only two answers. A <strong>nested IF</strong> puts a second IF where the value if false goes.</p><!--term-->"
                             "<p>The <strong>order of tests</strong> matters. Excel stops at the first true test.</p><!--term-->"
                             "<p>Try it: change <strong>B3</strong> from 12 to 25. Watch <strong>D3</strong>.</p>",
                     "terms": [term("Nested IF"), term("Order of tests")],
                     "image": img("nested-if-flow", "A flow diagram. Is B2 20 or more? Yes gives Gold. No leads to a second question: is B2 10 or more? Yes gives Silver, no gives Keep going"),
                     "excel": IF_BOX,
                     "sheet": sheet(col("D", f2), ["B3"]),
                     "after": "<p>Ana (24) is Gold, Ben (12) is Silver and Cal (7) is Keep going. The two <strong>)</strong> at the end close the two IFs.</p>",
                     "cheat": [{"code": f2.format(r=2), "say": "Gold for 20+, Silver for 10+, else Keep going"}],
                     "remember": rem(2)},
                    quiz('B2 holds 20. What does =IF(B2>=10,"Silver",IF(B2>=20,"Gold","Keep going")) show?', ["Silver", "Gold", "Keep going", "SilverGold"],
                         "The first test, 20>=10, is true, so Excel stops there. Gold can never show. Test the biggest number first.", title="Predict the result"),
                    fill("Complete the sentences about nested IF.", ["With >=, test the [[biggest]] number first.", "Three answers need [[two]] IFs.", "Every IF needs its own closing [[bracket]]."],
                         ["smallest", "three"], "Excel stops at the first true test, and each IF is closed with its own bracket."),
                    code("Your turn: reading medals",
                         "<p>Show <strong>Top</strong> for <strong>15 books or more</strong>, <strong>Good</strong> for <strong>8 or more</strong>, and <strong>Start</strong> for the rest.</p><p>Type the formula in <strong>D2</strong>." + FILL + "</p>",
                         sheet({}, cells("D"), fill=True),
                         'Test 15 first: =IF(B2>=15,"Top",IF(B2>=8,"Good","Start")).',
                         vals("D", ["Top", "Good", "Start", "Top", "Good", "Start"]) + [fn("D2", "IF")],
                         filled('D', '=IF(B2>=15,"Top",IF(B2>=8,"Good","Start"))'), excel=EXAM_ORDER),
                    code("Find the mistake: the wrong order",
                         "<p>Ana has read 24 books, so <strong>D2</strong> should show <strong>Gold</strong>. It shows Silver.</p><p>Retype the formula in D2.</p>",
                         sheet({"D2": '=IF(B2>=10,"Silver",IF(B2>=20,"Gold","Keep going"))'}, ["D2"]),
                         "Put the test for 20 first.", vals("D", ["Gold"]) + [fn("D2", "IF")],
                         ['D2: =IF(B2>=20,"Gold",IF(B2>=10,"Silver","Keep going"))']),
                ]})

    # 3. AND
    f3 = '=IF(AND(B{r}>=10,C{r}="Yes"),"Prize","No prize")'
    out.append({"id": "and-inside-if", "title": "AND Inside IF",
                "summary": "Use AND when every test must be true, including a test for a number between two limits.",
                "steps": [
                    {"type": "learn", "title": "Both must be true",
                     "html": "<p>A prize goes to pupils who have read 10 books or more <strong>and</strong> returned their form.</p>"
                             "<p><strong>AND</strong> is true only when every test is true. It goes inside IF as the logical test.</p><!--term-->"
                             "<p>Try it: change <strong>C3</strong> from No to Yes. Watch <strong>D3</strong>.</p>",
                     "terms": [term("AND")],
                     "image": img("and-both-true", "Two tests, 10 books or more and form returned. Only when both are true does AND give true and the pupil gets a prize. One false test is enough to give no prize"),
                     "excel": LOGIC_BOX,
                     "sheet": sheet(col("D", f3), ["C3"]),
                     "after": "<p>Ben has 12 books but no form, so D3 shows <strong>No prize</strong>.</p>",
                     "cheat": [{"code": f3.format(r=2), "say": "Prize only if both tests are true"}],
                     "remember": rem(3, 0, 2)},
                    quiz('B4 holds 7 and C4 holds Yes. What does =AND(B4>=10,C4="Yes") show?', ["FALSE", "TRUE", "Yes", "7"],
                         "7>=10 is false. AND needs every test to be true.", title="Predict the result"),
                    {"type": "learn", "title": "Between two numbers",
                     "html": "<p>The library wants pupils who have read <strong>between 10 and 19</strong> books. That is two tests on the same cell, joined with AND.</p><!--term-->",
                     "terms": [term("Between two numbers")],
                     "sheet": sheet(col("D", '=IF(AND(B{r}>=10,B{r}<=19),"Yes","No")'), lock_all=True),
                     "after": "<p>Ben (12) and Eve (10) show Yes. Ana (24) and Dot (20) are too high.</p>",
                     "cheat": [{"code": "=AND(B2>=10,B2<=19)", "say": "True for a number from 10 to 19"}],
                     "remember": rem(3, 2)},
                    fill("Complete the sentences about AND.", ["AND is true only when [[every]] test is true.", "AND goes inside IF as the [[logical test]].", "Separate the tests with [[commas]]."],
                         ["one", "value if true"], "AND joins tests with commas, and IF uses the result as its test."),
                    code("Your turn: reading club",
                         "<p>A pupil can <strong>Join</strong> the club with <strong>5 books or more</strong> and a returned form. Everyone else shows <strong>Wait</strong>.</p><p>Type the formula in <strong>D2</strong>." + FILL + "</p>",
                         sheet({}, cells("D"), fill=True),
                         'D2 is =IF(AND(B2>=5,C2="Yes"),"Join","Wait").',
                         vals("D", ["Join", "Wait", "Join", "Wait", "Join", "Wait"]) + [fn("D2", "IF"), fn("D2", "AND")],
                         filled('D', '=IF(AND(B2>=5,C2="Yes"),"Join","Wait")'), excel=EXAM_AND),
                    code("Find the mistake: between",
                         "<p>Ben has read 12 books, so <strong>D3</strong> should show <strong>Yes</strong> (between 10 and 19). It shows No.</p><p>Retype the formula in D3 with AND.</p>",
                         sheet({"D3": '=IF(10<=B3<=19,"Yes","No")'}, ["D3"]),
                         'Use =IF(AND(B3>=10,B3<=19),"Yes","No").', vals("D", ["Yes"], 3) + [fn("D3", "AND")],
                         ['D3: =IF(AND(B3>=10,B3<=19),"Yes","No")']),
                ]})

    # 4. OR and NOT
    f4 = '=IF(OR(B{r}>=20,C{r}="Yes"),"Invite","No")'
    out.append({"id": "or-and-not-inside-if", "title": "OR and NOT Inside IF",
                "summary": "Use OR when one true test is enough, and NOT to turn a test round.",
                "steps": [
                    {"type": "learn", "title": "One is enough",
                     "html": "<p>A party invite goes to pupils who have read 20 books or more <strong>or</strong> returned their form.</p>"
                             "<p><strong>OR</strong> is true when at least one test is true.</p><!--term-->"
                             "<p>Try it: change <strong>C3</strong> from No to Yes. Watch <strong>D3</strong>.</p>",
                     "terms": [term("OR")],
                     "image": img("or-and-not", "A table of two tests. AND is true only when both are true. OR is true when at least one is true. NOT turns true into false and false into true"),
                     "excel": LOGIC_BOX,
                     "sheet": sheet(col("D", f4), ["C3"]),
                     "after": "<p>Dot has no form but has 20 books, so D5 shows <strong>Invite</strong>.</p>",
                     "cheat": [{"code": f4.format(r=2), "say": "Invite if either test is true"}],
                     "remember": rem(4, 0, 1)},
                    {"type": "learn", "title": "NOT: turn it round",
                     "html": "<p>Who still needs a reminder? Anyone whose form is <strong>not</strong> Yes.</p>"
                             "<p><strong>NOT</strong> turns true into false, and false into true.</p><!--term-->",
                     "terms": [term("NOT")],
                     "sheet": sheet(col("D", '=IF(NOT(C{r}="Yes"),"Remind","")'), lock_all=True),
                     "after": "<p>Ben, Dot and Fay show <strong>Remind</strong>. The <strong>\"\"</strong> shows nothing for the others.</p>",
                     "cheat": [{"code": '=NOT(C2="Yes")', "say": "True when the cell is not Yes"}],
                     "remember": rem(4, 1)},
                    quiz('B3 holds 12 and C3 holds No. What does =OR(B3>=20,C3="Yes") show?', ["FALSE", "TRUE", "No", "12"],
                         "Both tests are false, so OR is false.", title="Predict the result"),
                    fill("Complete the sentences.", ["[[AND]] needs all the tests to be true.", "[[OR]] needs only one.", "[[NOT]] turns true into false."],
                         ["IF", "SUM"], "AND means all, OR means at least one, NOT means the opposite."),
                    code("Your turn: help list",
                         "<p>Show <strong>Help</strong> for pupils with <strong>fewer than 5 books</strong> or <strong>no form</strong> (form is No). Everyone else shows <strong>OK</strong>.</p><p>Type the formula in <strong>D2</strong>." + FILL + "</p>",
                         sheet({}, cells("D"), fill=True),
                         'D2 is =IF(OR(B2<5,C2="No"),"Help","OK").',
                         vals("D", ["OK", "Help", "OK", "Help", "OK", "Help"]) + [fn("D2", "IF"), fn("D2", "OR")],
                         filled('D', '=IF(OR(B2<5,C2="No"),"Help","OK")'), excel=EXAM_AND),
                    code("Find the mistake: too strict",
                         "<p>Dot has 20 books, so she should get an <strong>Invite</strong> (20 books <strong>or</strong> a form). <strong>D5</strong> shows No.</p><p>Retype the formula in D5.</p>",
                         sheet({"D5": '=IF(AND(B5>=20,C5="Yes"),"Invite","No")'}, ["D5"]),
                         "Change AND to OR.", vals("D", ["Invite"], 5) + [fn("D5", "OR")],
                         ['D5: =IF(OR(B5>=20,C5="Yes"),"Invite","No")']),
                ]})

    # 5. Empty cells
    f5 = '=IF(B{r}="","",IF(B{r}>=10,"Award","Keep going"))'
    out.append({"id": "empty-cells-in-if", "title": "Empty Cells in IF",
                "summary": "Test for a blank cell first, so IF does not give an answer for missing data.",
                "steps": [
                    {"type": "learn", "title": "A blank looks like 0",
                     "html": "<p>Ben and Eve have not handed in their reading lists, so their cells are <strong>empty</strong>. A simple IF still says Keep going, as if they had read 0 books.</p>"
                             "<p>A <strong>blank test</strong> checks for an empty cell.</p><!--term-->"
                             "<p>A <strong>blank answer</strong> makes IF show nothing.</p><!--term-->"
                             "<p>Try it: type <strong>15</strong> in <strong>B3</strong>. Watch <strong>C3</strong>.</p>",
                     "terms": [term("Blank test"), term("Blank answer")],
                     "image": img("blank-test-first", "A flow diagram. Is B2 empty? Yes shows nothing. No leads to the question: is B2 10 or more? Yes gives Award, no gives Keep going"),
                     "excel": IF_BOX,
                     "sheet": gap(col("C", f5), ["B3"]),
                     "after": "<p>C3 and C6 show nothing until a number is typed.</p>",
                     "cheat": [{"code": f5.format(r=2), "say": "Show nothing for a blank, else judge the number"}],
                     "remember": rem(5, 0, 2)},
                    quiz('B3 is empty. What does =IF(B3>=10,"Award","Keep going") show?', ["Keep going", "Award", "Nothing", "#VALUE!"],
                         "An empty cell counts as 0 in a number test, and 0>=10 is false.", title="Predict the result"),
                    {"type": "learn", "title": "\"\" is text",
                     "html": "<p>A formula that shows <strong>\"\"</strong> holds <strong>text</strong>, even though the cell looks empty. Excel treats text as bigger than any number.</p>"
                             "<p>So a test such as <strong>C3&gt;=10</strong> on that cell is <strong>true</strong>. Look at <strong>B3</strong> and <strong>C3</strong> below.</p>",
                     "sheet": {"cells": {"A1": "Name", "B1": "Looks empty", "C1": "10 or more?", "A3": "Ben", "B3": '=""', "C3": "=B3>=10"}, "cols": 3, "rows": 4,
                               "bold": ["A1", "B1", "C1"], "open": [], "target": [], "lock_all": True, "widths": {"B": 130}},
                     "after": "<p>If another formula reads a cell like this, test for <strong>\"\"</strong> first.</p>",
                     "remember": rem(5, 2)},
                    fill("Complete the sentences about blanks.", ["An empty cell counts as [[0]] in a number test.", "Test for [[blank]] first.", "\"\" is treated as [[text]]."],
                         ["1", "a number"], "Check for a blank before testing the number."),
                    code("Your turn: stars with gaps",
                         "<p>Show nothing for a blank. Show <strong>Star</strong> for <strong>20 books or more</strong>, else <strong>Reader</strong>.</p><p>Type the formula in <strong>C2</strong>, then fill it down to row 7.</p>",
                         gap({}, cells("C"), fill=True),
                         'C2 is =IF(B2="","",IF(B2>=20,"Star","Reader")).',
                         vals("C", ["Star", "", "Reader", "Star", "", "Reader"]) + [fn("C2", "IF")],
                         filled('C', '=IF(B2="","",IF(B2>=20,"Star","Reader"))'), excel=EXAM_ORDER),
                    code("Find the mistake: no blank test",
                         "<p>Ben has no number, so <strong>C3</strong> should show nothing. It shows Keep going.</p><p>Retype the formula in C3.</p>",
                         gap({"C3": '=IF(B3>=10,"Award","Keep going")'}, ["C3"]),
                         "Test for blank first.", vals("C", [""], 3) + [fn("C3", "IF")],
                         ['C3: =IF(B3="","",IF(B3>=10,"Award","Keep going"))']),
                ]})

    # 6. Quiz and exam task
    bikes = {"A1": "Bike Hire", "A3": "Name", "B3": "Hours", "C3": "Age", "D3": "Member", "E3": "Hire", "F3": "Deposit", "G3": "Lock", "H3": "Helmet"}
    for r, row in enumerate(BIKES, 4):
        for i, v in enumerate(row):
            if v:
                bikes[f"{'ABCD'[i]}{r}"] = v
    targets = [f"{c}{r}" for c in "EFGH" for r in range(4, 10)]
    checks = []
    # a few telling rows per column (and one near the bottom, so the fill down is checked), to keep the list short on a phone
    keep = {"E": (4, 5, 6, 7, 9), "F": (4, 5, 6, 9), "G": (4, 5, 8), "H": (4, 6, 9)}
    for letter, answers in ANSWERS.items():
        checks += [c for c in vals(letter, answers, 4) if int(c["cell"][1:]) in keep[letter]]
    checks += [fn("E4", "IF"), fn("F4", "OR"), fn("G4", "AND"), fn("H4", "NOT")]
    out.append({"id": "section-5-quiz-and-exam-task", "title": "Quiz and Exam Task: Bike Hire",
                "summary": "Check what you know about IF, nested IF, AND, OR, NOT and blank cells, then try an exam-style task about a bike hire shop.",
                "steps": [
                    quiz("Which part of =IF(B2>=10,\"Award\",\"Keep going\") is the logical test?", ["B2>=10", "\"Award\"", "\"Keep going\"", "IF"], "The logical test is the question IF asks."),
                    quiz("Which formula is true only when B2 is 10 or more and C2 is Yes?", ['=AND(B2>=10,C2="Yes")', '=OR(B2>=10,C2="Yes")', '=NOT(B2>=10,C2="Yes")', '=AND(B2>10,C2="Yes")'],
                         "AND needs both tests, and >= includes 10."),
                    quiz("C2 holds No. What does =NOT(C2=\"Yes\") show?", ["TRUE", "FALSE", "Yes", "#NAME?"], "C2=\"Yes\" is false, and NOT turns false into true."),
                    quiz("Which test is true when B2 is empty?", ['B2=""', "B2>0", "B2=\" \"", "B2<>\"\""], "Two quote marks with nothing between them mean empty."),
                    quiz('B2 holds 5. What does =IF(B2>=8,"Day",IF(B2>=4,"Half","Short")) show?', ["Half", "Day", "Short", "FALSE"], "5>=8 is false, then 5>=4 is true."),
                    {"type": "learn", "title": "Read the task first",
                     "html": "<p>A bike hire shop keeps each rider's <strong>hours</strong> (B4:B9), <strong>age</strong> (C4:C9) and whether they are a <strong>member</strong> (D4:D9). One number of hours is missing.</p>"
                             "<p>Write each formula in row 4, then fill it down to row 9:</p>"
                             "<ol><li><strong>E (Hire):</strong> nothing if Hours is blank. Otherwise <strong>Day</strong> for 5 hours or more, <strong>Half day</strong> for 2 or more, else <strong>Short</strong>.</li>"
                             "<li><strong>F (Deposit):</strong> <strong>No deposit</strong> if the rider is 18 or older <strong>or</strong> is a member, else <strong>Deposit</strong>.</li>"
                             "<li><strong>G (Lock):</strong> <strong>Free lock</strong> if Hours is 5 or more <strong>and</strong> the rider is a member, else nothing.</li>"
                             "<li><strong>H (Helmet):</strong> use <strong>NOT</strong>. Show <strong>Helmet</strong> if the rider is <strong>not</strong> 16 or older, else nothing.</li></ol>",
                     "excel": EXAM_AND},
                    code("Exam task: Bike Hire", "<p>Do the steps above. Submit checks some rows in each column.</p>",
                         {"cells": bikes, "cols": 8, "rows": 10, "fill": True, "bold": ["A1", "A3", "B3", "C3", "D3", "E3", "F3", "G3", "H3"],
                          "open": targets, "target": targets, "widths": {"E": 90, "F": 100, "G": 90, "H": 80}},
                         'E4 is =IF(B4="","",IF(B4>=5,"Day",IF(B4>=2,"Half day","Short"))). F4 uses OR, G4 uses AND and H4 uses NOT.',
                         checks, [x for k, v in FORMULAS.items() for x in filled(k, v, 4, 9)], excel=EXAM_TASK),
                    {"type": "learn", "title": "Now try it in Excel", "practice": True,
                     "html": "<p>Open Excel and try the exam task in the real program.</p>"
                             "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                             "<li>Type the row 4 formulas, then drag the fill handle down to row 9.</li>"
                             "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save when you finish (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                             "<p>The practice file has the data and the steps. Then open the model answer to compare.</p>",
                     "remember": rem(6)},
                ]})
    return out


BIKES = [("Kim", "6", "17", "Yes"), ("Leo", "3", "20", "No"), ("Mia", "1", "12", "No"), ("Noa", "", "15", "Yes"), ("Omar", "5", "25", "Yes"), ("Pia", "2", "14", "No")]
FORMULAS = {"E": '=IF(B4="","",IF(B4>=5,"Day",IF(B4>=2,"Half day","Short")))',
            "F": '=IF(OR(C4>=18,D4="Yes"),"No deposit","Deposit")',
            "G": '=IF(AND(B4>=5,D4="Yes"),"Free lock","")',
            "H": '=IF(NOT(C4>=16),"Helmet","")'}
ANSWERS = {"E": ["Day", "Half day", "Short", "", "Day", "Half day"],
           "F": ["No deposit", "No deposit", "Deposit", "No deposit", "No deposit", "Deposit"],
           "G": ["Free lock", "", "", "", "Free lock", ""],
           "H": ["", "", "Helmet", "Helmet", "", "Helmet"]}


def main():
    data = {"lessons": lessons()}
    widen(data["lessons"])
    balance(data["lessons"])
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-5.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-5.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
