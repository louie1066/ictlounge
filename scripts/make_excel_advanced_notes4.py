"""Builds content/excel-advanced/notes-4.json (Excel Advanced, Section 4 notes). Run: python3 scripts/make_excel_advanced_notes4.py  (after make_excel_advanced_section4.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_advanced_section4.py, and the lesson pictures. Its data is different from the
lessons'. Each practice solution is worked out by the page engine (needs node), so the notes cannot disagree with the sheets."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import XC, col  # noqa: E402
from make_excel_advanced_notes1 import solve  # noqa: E402
from make_excel_advanced_section4 import T, REM, IFS_BOX, MAXIFS_BOX, MAXA_BOX, IFERROR_BOX, ISERROR_BOX, RULE_BOX, MANAGE_BOX, table, filled, down  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-4.json").read_text(encoding="utf-8"))["lessons"]}
BLANK_BOX = {"exam": True, "title": "Exam tip: read the edges", "note": "\u201c50 or more\u201d is <strong>&gt;=50</strong>, but \u201cmore than 50\u201d is <strong>&gt;50</strong>. Check the row that holds exactly 50."}


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


def sh(heads, rows, target, extra=None, **kw):
    cells = table(heads, rows) | (extra or {})
    n = max(int(k[1:]) for k in cells)
    return {"cells": cells, "cols": len(heads) + (len(heads) < 4), "rows": n + 1, "bold": [f"{'ABCDE'[i]}1" for i in range(len(heads))], "fill": True, "adv": ["f4"], "target": target,
            "widths": {c: 100 for c in "ABCDE"[:len(heads)]}} | kw


def ex(heads, rows, lines, shows, extra=None, **kw):
    """A finished example sheet."""
    return solve(sh(heads, rows, [], extra, **kw), lines, shows)


RULES = {"cond": True, "adv": ["f4", "rules"]}

CONCEPTS = [
    concept("ifs-many-answers", "IFS: many answers, one function",
            "<p>IFS replaces a long nested IF. You write pairs: a test, then the answer for that test.</p>",
            ["IFS", "Pair", "Catch-all"],
            ["Write down every answer that you need.", "Put the tests in order: with &gt;=, start with the biggest number.", "Type each test with its answer after it.", "End with TRUE and the last answer.", "Count: each test must have an answer."],
            IFS_BOX,
            ("Coffee cups", "<p>A caf\u00e9 names each cup by its size in ml.</p>", ex(["Size (ml)", "Name"], [["450"], ["350"], ["200"]], down("B", '=IFS(A{r}>=400,"Large",A{r}>=300,"Medium",TRUE,"Small")', 2, 4), {"B2": "Large", "B3": "Medium", "B4": "Small"}),
             ["450 passes the first test, so Excel stops there.", "200 fails both tests, so TRUE gives Small."]),
            [('=IFS(B2>=50,"Pass","Fail")', "The last answer has no test in front of it.", '=IFS(B2>=50,"Pass",TRUE,"Fail")'), ('=IFS(B2>=10,"C",B2>=20,"B")', "20 is also more than 10, so nobody gets B.", '=IFS(B2>=20,"B",B2>=10,"C")')],
            [task("Easy", "Reading badges", "<p>In <strong>B2:B5</strong>, show <strong>Star</strong> for 20 books or more, <strong>Fan</strong> for 10 or more, and <strong>Starter</strong> for fewer.</p>",
                  sh(["Books", "Badge"], [["10"], ["26"], ["4"], ["19"]], col("B", 2, 5)), down("B", '=IFS(A{r}>=20,"Star",A{r}>=10,"Fan",TRUE,"Starter")', 2, 5),
                  "<p>10 is exactly 10, so it gets Fan.</p>", {"B2": "Fan", "B3": "Star", "B4": "Starter", "B5": "Fan"})], (1, 2, 3, 4)),
    concept("ifs-bands-and-blanks", "IFS with bands and blanks",
            "<p>Use IFS to sort numbers into bands. Look after the empty cells first.</p>",
            ["Band"],
            ["Draw the bands on a number line.", "If a cell may be empty, start with a test for \"\".", "Write one test for the edge of each band.", "Use AND or OR when one test is not enough.", "Try the numbers on the edges."],
            BLANK_BOX,
            ("Battery levels", "<p>One phone has not been checked yet.</p>", ex(["Battery (%)", "Action"], [["8"], [""], ["74"]], down("B", '=IFS(A{r}="","Not checked",A{r}<20,"Charge now",A{r}<50,"Charge soon",TRUE,"Fine")', 2, 4), {"B2": "Charge now", "B3": "Not checked", "B4": "Fine"}),
             ["The test for an empty cell comes first, so row 3 is right.", "74 fails every test, so TRUE gives Fine."]),
            [('=IFS(5<=B2<15,"Cool",TRUE,"Other")', "Excel cannot read two signs like this.", '=IFS(AND(B2>=5,B2<15),"Cool",TRUE,"Other")'), ('=IFS(B2<5,"Low",B2="","Empty")', "An empty cell counts as 0, so it is Low before Excel reaches the second test.", '=IFS(B2="","Empty",B2<5,"Low")')],
            [task("Medium", "Museum tickets", "<p>People under <strong>6</strong> go in free. A <strong>student</strong> of any other age pays 5. Everyone else pays 9. In <strong>C2:C5</strong>, show <strong>0</strong>, <strong>5</strong> or <strong>9</strong>.</p>",
                  sh(["Age", "Student?", "Price"], [["4", "No"], ["15", "Yes"], ["41", "No"], ["22", "Yes"]], col("C", 2, 5)), down("C", '=IFS(A{r}<6,0,B{r}="Yes",5,TRUE,9)', 2, 5),
                  "<p>A test in IFS can look at any column. Here the first test uses the age and the second uses column B.</p>", {"C2": "0", "C3": "5", "C4": "9", "C5": "5"})], (5, 6)),
    concept("maxifs-and-minifs", "MAXIFS and MINIFS",
            "<p>These functions look only at the rows that meet your conditions. Then they give the largest or the smallest number.</p>",
            ["MAXIFS", "MINIFS", "Answer range"],
            ["Type the answer range first: the numbers you want to find.", "Type the range to test, then the condition.", "Add another range and condition if you need them.", "Check that all the ranges start and end on the same rows.", "If the answer is 0, look for a spelling mistake in the condition."],
            MAXIFS_BOX,
            ("Flats to rent", "<p>The condition is in A7, so the formula uses the cell and not the word.</p>", ex(["Town", "Rent"], [["York", "720"], ["Bath", "980"], ["York", "655"], ["Bath", "890"]], ["B7: =MINIFS(B2:B5,A2:A5,A7)", "B8: =MAXIFS(B2:B5,A2:A5,A8)"], {"B7": "655", "B8": "980"}, {"A7": "York", "A8": "Bath"}),
             ["B7 finds the lowest rent in York.", "B8 finds the highest rent in Bath."]),
            [('=MAXIFS(A2:A9,"York",B2:B9)', "The parts are in the wrong order.", '=MAXIFS(B2:B9,A2:A9,"York")'), ('=MAXIF(B2:B9,A2:A9,"York")', "Excel has no function with this name, so it shows #NAME?.", '=MAXIFS(B2:B9,A2:A9,"York")')],
            [task("Challenge", "Cheap and quick", "<p>In <strong>C8</strong>, find the lowest price of a <strong>Train</strong> ticket. In <strong>C9</strong>, find the lowest price of a trip that takes <strong>less than 3</strong> hours.</p>",
                  sh(["Travel by", "Hours", "Price"], [["Bus", "5", "18"], ["Train", "2", "44"], ["Train", "4", "29"], ["Plane", "1", "85"], ["Bus", "6", "14"]], ["C8", "C9"], {"A8": "Train", "A9": "Quick"}), ['C8: =MINIFS(C2:C6,A2:A6,"Train")', 'C9: =MINIFS(C2:C6,B2:B6,"<3")'],
                  "<p>The Train tickets cost 44 and 29. The trips under 3 hours cost 44 and 85.</p>", {"C8": "29", "C9": "44"})], (7, 8, 9, 10)),
    concept("maxa", "MAXA",
            "<p>MAXA works like MAX, but it also counts TRUE and FALSE. Use it to find out if anything in a list is TRUE.</p>",
            ["Logical value", "MAXA"],
            ["Check what the cells hold: numbers, or TRUE and FALSE.", "For ordinary numbers, use MAX.", "For TRUE and FALSE, use MAXA.", "Put MAXA inside IF to show words in place of 1 and 0."],
            MAXA_BOX,
            ("Homework in?", "<p>TRUE means that the student has handed in the work.</p>", ex(["Student", "Handed in"], [["Yusuf", "FALSE"], ["Zara", "TRUE"]], ["B5: =MAX(B2:B3)", "B6: =MAXA(B2:B3)"], {"B5": "0", "B6": "1"}, {"A5": "MAX", "A6": "MAXA"}),
             ["MAX ignores both cells.", "MAXA counts TRUE as 1, so you know that someone has handed in the work."]),
            [("=MAX(B2:B9)=1 to look for TRUE", "MAX ignores TRUE, so this is always FALSE.", "=MAXA(B2:B9)=1"), ('Typing "TRUE" with quotes in a formula', "In quotes it is text, not a logical value.", "TRUE")],
            [task("Medium", "Free seats", "<p>TRUE means that a seat is free. In <strong>D2:D4</strong>, show <strong>Book now</strong> if at least one seat in the row is free, and <strong>Full</strong> if not.</p>",
                  sh(["Row", "Seat 1", "Seat 2", "Message"], [["A", "FALSE", "FALSE"], ["B", "TRUE", "FALSE"], ["C", "TRUE", "TRUE"]], col("D", 2, 4)), down("D", '=IF(MAXA(B{r}:C{r})=1,"Book now","Full")', 2, 4),
                  "<p>In row C both seats are free, but the largest value is still 1.</p>", {"D2": "Full", "D3": "Book now", "D4": "Book now"})], (11, 12)),
    concept("iferror", "IFERROR: clear messages",
            "<p>IFERROR shows the ordinary answer when a formula works, and your own message when it does not.</p>",
            ["Error value", "IFERROR", "Value if error"],
            ["Write the formula without IFERROR and test it.", "Find out why each error appears.", "If the error comes from missing data, put the formula inside IFERROR.", "Add a comma and a short message in quotes."],
            IFERROR_BOX,
            ("Goals in each game", "<p>One player has not played yet.</p>", ex(["Player", "Goals", "Games", "Average"], [["Ivo", "9", "6"], ["June", "0", "0"]], down("D", '=IFERROR(B{r}/C{r},"Not played")', 2, 3), {"D2": "1.5", "D3": "Not played"}),
             ["9 divided by 6 works, so the answer shows.", "0 divided by 0 gives #DIV/0!, so the message shows."]),
            [("=IFERROR(B2/C2,No data)", "Text needs quotes.", '=IFERROR(B2/C2,"No data")'), ('=IFERROR("No data",B2/C2)', "The message is first, so it always shows.", '=IFERROR(B2/C2,"No data")')],
            [task("Medium", "Bus numbers", "<p>In <strong>B2:B4</strong>, look up the bus for each stop in <strong>D1:E4</strong>. If the stop is not there, show <strong>No bus</strong>.</p>",
                  {"cells": {"A1": "Stop", "B1": "Bus", "A2": "Pier", "A3": "Zoo", "A4": "Mill", "D1": "Stop", "E1": "Bus", "D2": "Mill", "E2": "7", "D3": "Pier", "E3": "12", "D4": "Park", "E4": "3"}, "cols": 5, "rows": 5, "bold": ["A1", "B1", "D1", "E1"], "fill": True, "adv": ["f4"],
                   "target": col("B", 2, 4), "widths": {"A": 72, "B": 84, "C": 32, "D": 72, "E": 60}}, down("B", '=IFERROR(VLOOKUP(A{r},$D$2:$E$4,2,FALSE),"No bus")', 2, 4),
                  "<p>Zoo is not in the list. The lookup gives #N/A, so IFERROR shows the message.</p>", {"B2": "12", "B3": "No bus", "B4": "7"})], (13, 14, 15)),
    concept("iserror", "ISERROR: check for an error",
            "<p>ISERROR asks one question: does this cell or formula give an error? The answer is TRUE or FALSE.</p>",
            ["ISERROR", "Error check"],
            ["Type =ISERROR( and the cell to check.", "To show words, put it inside IF.", "Write the message for an error first, because ISERROR is TRUE then.", "To count errors, use COUNTIF on the TRUE and FALSE column."],
            ISERROR_BOX,
            ("Typed numbers", "<p>Column B doubles each number. One of them was typed as a word.</p>", ex(["Typed", "Double", "Message"], [["25"], ["ten"]], down("B", "=A{r}*2", 2, 3) + down("C", '=IF(ISERROR(B{r}),"Type digits","Thank you")', 2, 3), {"B3": "#VALUE!", "C2": "Thank you", "C3": "Type digits"}),
             ["Row 2 has no error, so the second message shows.", "A word times 2 gives #VALUE!, so the first message shows."]),
            [('=ISERROR(D2,"Check")', "ISERROR takes only one part.", '=IF(ISERROR(D2),"Check","OK")'), ('=IF(D2="#N/A","Check","OK")', "An error is not text, so the formula shows the error too.", '=IF(ISERROR(D2),"Check","OK")')],
            [task("Medium", "Speed checks", "<p>Column C works out km \u00f7 hours. In <strong>D2:D4</strong>, show <strong>Add hours</strong> if C holds an error, and <strong>Complete</strong> if it does not.</p>",
                  sh(["Km", "Hours", "Speed", "Note"], [["120", "2"], ["90", ""], ["210", "3"]], col("D", 2, 4), filled("C", "=A{r}/B{r}", 2, 4)), down("D", '=IF(ISERROR(C{r}),"Add hours","Complete")', 2, 4),
                  "<p>An empty cell counts as 0, and Excel cannot divide by 0.</p>", {"D2": "Complete", "D3": "Add hours", "D4": "Complete"})], (16, 17)),
    concept("colour-cells-with-a-formula", "Colour cells with a formula",
            "<p>A formula rule can compare cells with each other and can colour a whole row.</p>",
            ["Formula rule", "Top-left cell", "Row rule"],
            ["Select all the cells that the rule may colour.", "Open New Rule and choose the formula option.", "Write a test for the top-left cell. Start with =.", "To colour whole rows, put $ before the column letter.", "Choose a colour, then check one row that should change and one that should not."],
            RULE_BOX,
            ("Low stock", "<p>The rule on A2:C4 is =$B2&lt;$C2. It colours each row where the stock is below the minimum.</p>", ex(["Item", "Stock", "Minimum"], [["Pens", "40", "25"], ["Glue", "6", "10"], ["Tape", "9", "9"]], ["Highlight A2:C4: formula =$B2<$C2 (red)"], {"B3": "6"}, **RULES),
             ["Glue has 6 and needs 10, so the whole row is red.", "Tape has exactly 9, and 9 is not less than 9."]),
            [('=IF($D2="Late","Red")', "The rule needs TRUE or FALSE. The colour comes from the Format button.", '=$D2="Late"'), ('=$D$2="Late"', "Every row looks at D2, so all the rows change together.", '=$D2="Late"')],
            [task("Challenge", "Overdue bills", "<p>Make one <strong>red</strong> rule for <strong>A2:C5</strong>. Colour the whole row if the bill is over <strong>100</strong> and it is not paid (<strong>No</strong>).</p>",
                  sh(["Name", "Bill", "Paid?"], [["Abel", "140", "Yes"], ["Bea", "215", "No"], ["Chen", "60", "No"], ["Dora", "101", "No"]], [f"{c}{r}" for r in range(2, 6) for c in "ABC"], **RULES), ['Highlight A2:C5: formula =AND($B2>100,$C2="No") (red)'],
                  "<p>The rule is <strong>=AND($B2&gt;100,$C2=\"No\")</strong>. Bea and Dora are red.</p>", {"B3": "215"})], (18, 19, 20)),
    concept("colour-a-whole-row", "Colour a whole row",
            "<p>One cell can decide the colour of its whole row. You need one dollar sign, before the column letter.</p>",
            ["Row rule"],
            ["Select every column of the data, without the headings.", "Find the column that decides the colour.", "Write the test with $ before that letter, such as =$D2&lt;5.", "For a limit in one cell, use both dollar signs, such as $B$8.", "Change one value and check that its row changes."],
            MANAGE_BOX,
            ("Savings goal", "<p>The goal is in B6. The rows of the people who have reached it are green.</p>",
             ex(["Name", "Saved"], [["Ali", "80"], ["Bea", "45"], ["Cal", "60"]], ["Highlight A2:B4: formula =$B2>=$B$6 (green)"], {"B6": "60"}, {"A6": "Goal", "B6": "60"}, **RULES),
             ["The rule on A2:B4 is =$B2&gt;=$B$6.", "Cal has exactly 60, and &gt;= includes 60."]),
            [("=$B2>=$B6", "The goal moves down with each row, to empty cells.", "=$B2>=$B$6"), ("Selecting only column B", "The rule can colour only the cells you selected.", "Select A2:B4")],
            [task("Challenge", "Hot and dry days", "<p>Colour the whole row <strong>red</strong> when the temperature is <strong>more than 30</strong> and the rain is <strong>0</strong>. Use one rule for <strong>A2:C6</strong>.</p>",
                  sh(["Day", "Degrees", "Rain"], [["Mon", "32", "0"], ["Tue", "33", "4"], ["Wed", "28", "0"], ["Thu", "31", "0"], ["Fri", "30", "0"]], [f"{c}{r}" for r in range(2, 7) for c in "ABC"], **RULES), ["Highlight A2:C6: formula =AND($B2>30,$C2=0) (red)"],
                  "<p>The rule is <strong>=AND($B2&gt;30,$C2=0)</strong>. Monday and Thursday pass both tests.</p>", {"B2": "32"})], (21, 22)),
]


def main():
    data = {"title": "Section 4 Notes: Smarter Decisions and Errors",
            "summary": "Notes for Excel Advanced Section 4: IFS, MAXIFS, MINIFS, MAXA, IFERROR, ISERROR and conditional formatting with a formula, with examples, common mistakes and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-4.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-4.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
