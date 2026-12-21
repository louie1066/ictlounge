"""Builds content/excel-igcse/notes-3.json (Excel for IGCSE ICT, Section 3 notes). Run: python3 scripts/make_excel_igcse_notes3.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" / "Exam tip" boxes from make_excel_igcse_section3.py.
A notes practice solution is shown as a plain table of the cells."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_igcse_section2 import img, XC  # noqa: E402
from make_excel_igcse_section3 import (T, REM, INT_BOX, ROUND_BOX, COUNT_BOX, COUNTIF_BOX, EXAM_ROUND, EXAM_QUOTES,  # noqa: E402
                                       PENCILS, FRUIT, MARKS, SCORES, BOOKS, DRINKS)
from make_excel_section4 import HANDLE_BOX  # noqa: E402


def terms(*words):
    out = []
    for w in words:
        say, eg, mark = T[w]
        t = {"term": w, "say": say}
        if eg:
            t["eg"] = eg
        if mark:
            t["mark"] = mark
        out.append(t)
    return out


def sheet(cells, cols=3, rows=5, **kw):
    s = {"cells": cells, "cols": cols, "rows": rows}
    s.update(kw)
    return s


CLUBS = {"A1": "Club", "A2": "Chess", "A3": "Art", "A4": "Chess", "A5": "Drama", "A6": "Art", "A7": "Chess", "A8": "Chess", "D1": "Club", "E1": "Members"}

CONCEPTS = [
    {"id": "int-cutting-off-the-decimals", "lesson": "int-cutting-off-the-decimals", "title": "INT: cutting off the decimals",
     "intro": "<p>INT rounds a number <strong>down</strong> to a whole number. It drops the decimals and always goes down, so INT(8.9) is 8 and INT(-8.2) is -9.</p>"
              "<p>It is different from ROUND(number,0), which goes to the <strong>nearest</strong> whole number.</p>",
     "terms": terms("Integer", "INT"),
     "steps": ["Pick the cell for the answer.", "Type =INT( and the number, or click the cell that holds it.", "Close the bracket and press Enter.",
               "Use INT when only whole things count, such as full packs: divide first, then INT."],
     "images": [img("int-number-line", "Two number lines. 8.9 sits between 8 and 9 and INT moves it left to 8. -8.2 sits between -9 and -8 and INT moves it left to -9, because INT always goes down")],
     "excel": INT_BOX,
     "example": {"title": "Full packs of pencils",
                 "intro": "<p>100 pencils go into packs of 12. How many packs can you fill?</p>",
                 "sheet": sheet(PENCILS | {"B3": "=INT(B1/B2)"}, 3, 4, open=["B1"], target=["B3"]),
                 "explain": ["100 divided by 12 is 8.33.", "INT drops the .33 and shows 8.", "Change B1 to 120 and B3 shows 10."]},
     "mistakes": [{"wrong": "=ROUND(B1/B2,0) for full packs", "why": "ROUND goes to the nearest whole number. With 115 pencils it shows 10 packs, but only 9 are full.", "right": "=INT(B1/B2)"},
                  {"wrong": "INT(-8.2) is -8", "why": "INT always goes down. For a negative number, down means away from zero.", "right": "INT(-8.2) is -9"}],
     "practice": [
         {"level": "Easy", "title": "The whole part",
          "task": "<p>In <strong>B2</strong> type a formula with <strong>INT</strong> that shows the whole number part of <strong>B1</strong>.</p>",
          "starter": sheet({"A1": "Number", "B1": "7.8", "A2": "Whole part"}, 3, 3, open=["B2"]),
          "solution": sheet({"A1": "Number", "B1": "7.8", "A2": "Whole part", "B2": "=INT(B1)"}, 3, 3),
          "explain": "<p>=INT(B1) drops the .8 and shows 7. It does not round up to 8.</p>"},
         {"level": "Medium", "title": "Full boxes",
          "task": "<p>There are 50 sweets and each box holds 8. In <strong>B3</strong> show how many <strong>full</strong> boxes you can make.</p>",
          "starter": sheet({"A1": "Sweets", "B1": "50", "A2": "In a box", "B2": "8", "A3": "Full boxes"}, 3, 4, open=["B3"]),
          "solution": sheet({"A1": "Sweets", "B1": "50", "A2": "In a box", "B2": "8", "A3": "Full boxes", "B3": "=INT(B1/B2)"}, 3, 4),
          "explain": "<p>50 divided by 8 is 6.25. =INT(B1/B2) drops the .25 and shows 6 full boxes.</p>"},
     ],
     "remember": REM[1]},
    {"id": "round-choosing-the-decimal-places", "lesson": "round-choosing-the-decimal-places", "title": "ROUND: choosing the decimal places",
     "intro": "<p>ROUND(number, digits) keeps the number of decimal places you choose. A digit of 5 or more rounds up. ROUND changes the real value. "
              "The Decrease Decimal button only changes how the number looks.</p>"
              "<p>You can put a calculation inside ROUND, such as =ROUND(AVERAGE(B2:B5),1).</p>",
     "terms": terms("ROUND", "Digits", "Displayed value"),
     "steps": ["Type =ROUND( and the number, or click the cell that holds it.", "Type a comma and the digits: how many decimal places to keep.", "Close the bracket and press Enter.",
               "To round a calculation, put the whole calculation inside ROUND."],
     "images": [img("round-digits", "ROUND of 2.149 with digits 0 gives 2, with digits 1 gives 2.1 and with digits 2 gives 2.15. The digit after the last one you keep decides: 5 or more rounds up, 4 or less stays"),
                img("display-vs-real", "Two cells that both show 2.1. After Decrease Decimal the formula bar still holds 2.149, so a formula that multiplies the cell by 10 gives 21.49. After ROUND the cell holds 2.1, so the same formula gives 21")],
     "excel": ROUND_BOX,
     "example": {"title": "The price to pay",
                 "intro": "<p>1.2 kilos at 2.49 a kilo cost 2.988. The shop rounds it to two decimal places.</p>",
                 "sheet": sheet(FRUIT | {"B4": "=ROUND(B3,2)"}, 3, 5, open=["B1"], target=["B4"]),
                 "explain": ["B3 holds 2.988.", "The digit after the second decimal place is 8, so it rounds up.", "B4 holds 2.99. It is the real value, not just the look."]},
     "mistakes": [{"wrong": "=ROUND(B3,1) when two decimal places are asked for", "why": "Digits 1 keeps one decimal place, so 2.988 becomes 3.", "right": "=ROUND(B3,2)"},
                  {"wrong": "Pressing Decrease Decimal when a question says round", "why": "It only changes how the number looks. The real value stays the same.", "right": "Use the ROUND function"}],
     "practice": [
         {"level": "Easy", "title": "Round to 1 place",
          "task": "<p>In <strong>B2</strong> round the number in <strong>B1</strong> to <strong>1 decimal place</strong>.</p>",
          "starter": sheet({"A1": "Number", "B1": "3.456", "A2": "Rounded"}, 3, 3, open=["B2"]),
          "solution": sheet({"A1": "Number", "B1": "3.456", "A2": "Rounded", "B2": "=ROUND(B1,1)"}, 3, 3),
          "explain": "<p>=ROUND(B1,1) keeps one decimal place. The next digit is 5, so the 4 rounds up and the answer is 3.5.</p>"},
         {"level": "Medium", "title": "Round an average",
          "task": "<p>The average of the marks is in <strong>B7</strong>. In <strong>B8</strong> show the average of B2:B5 rounded to <strong>1 decimal place</strong> in one formula.</p>",
          "starter": sheet(MARKS | {"A7": "Average", "B7": "=AVERAGE(B2:B5)", "A8": "Rounded"}, 3, 9, open=["B8"]),
          "solution": sheet(MARKS | {"A7": "Average", "B7": "=AVERAGE(B2:B5)", "A8": "Rounded", "B8": "=ROUND(AVERAGE(B2:B5),1)"}, 3, 9),
          "explain": "<p>The average is 7.25. =ROUND(AVERAGE(B2:B5),1) rounds it to 7.3, because the digit after the 2 is 5.</p>"},
     ],
     "remember": REM[2]},
    {"id": "round-to-the-nearest-10-100-1000", "lesson": "round-to-the-nearest-10-100-1000", "title": "ROUND to the nearest 10, 100 or 1000",
     "intro": "<p>A minus number of digits rounds to the <strong>left</strong> of the decimal point. Digits -1 is the nearest 10, -2 the nearest 100 and -3 the nearest 1000.</p>",
     "terms": terms("Negative digits", "Place value"),
     "steps": ["Type =ROUND( and the number, or click the cell that holds it.", "Type a comma and a minus number: -1, -2 or -3.", "Close the bracket and press Enter.", "Check with place value: -2 keeps the hundreds."],
     "images": [img("round-negative-digits", "The number 4567 with its digits labelled thousands, hundreds, tens and ones, matching ROUND digits of -3, -2, -1 and 0. ROUND(4567,-1) gives 4570, ROUND(4567,-2) gives 4600 and ROUND(4567,-3) gives 5000")],
     "example": {"title": "The match crowd",
                 "intro": "<p>The crowd was 4567. Round it three ways.</p>",
                 "sheet": sheet({"A1": "Crowd", "B1": "4567", "A2": "Nearest 10", "B2": "=ROUND(B1,-1)", "A3": "Nearest 100", "B3": "=ROUND(B1,-2)", "A4": "Nearest 1000", "B4": "=ROUND(B1,-3)"}, 3, 5, open=["B1"], target=["B2", "B3", "B4"]),
                 "explain": ["Digits -1 rounds to the nearest 10: 4570.", "Digits -2 rounds to the nearest 100: 4600.", "Digits -3 rounds to the nearest 1000: 5000."]},
     "mistakes": [{"wrong": "=ROUND(B1,2) for the nearest 100", "why": "Digits 2 keeps two decimal places. It leaves a whole number alone.", "right": "=ROUND(B1,-2)"},
                  {"wrong": "ROUND(250,-2) is 200", "why": "A number exactly halfway goes up.", "right": "ROUND(250,-2) is 300"}],
     "practice": [
         {"level": "Easy", "title": "Nearest 1000",
          "task": "<p>In <strong>B2</strong> round the number in <strong>B1</strong> to the nearest <strong>1000</strong>.</p>",
          "starter": sheet({"A1": "Number", "B1": "6482", "A2": "Nearest 1000"}, 3, 3, open=["B2"]),
          "solution": sheet({"A1": "Number", "B1": "6482", "A2": "Nearest 1000", "B2": "=ROUND(B1,-3)"}, 3, 3),
          "explain": "<p>=ROUND(B1,-3) rounds to the nearest 1000. 6482 is closer to 6000 than to 7000, so the answer is 6000.</p>"},
         {"level": "Medium", "title": "Two ways",
          "task": "<p>In <strong>B2</strong> round <strong>B1</strong> to the nearest <strong>100</strong>. In <strong>B3</strong> round it to the nearest <strong>10</strong>.</p>",
          "starter": sheet({"A1": "Number", "B1": "7351", "A2": "Nearest 100", "A3": "Nearest 10"}, 3, 4, open=["B2", "B3"]),
          "solution": sheet({"A1": "Number", "B1": "7351", "A2": "Nearest 100", "B2": "=ROUND(B1,-2)", "A3": "Nearest 10", "B3": "=ROUND(B1,-1)"}, 3, 4),
          "explain": "<p>7351 is closer to 7400 than to 7300, so =ROUND(B1,-2) shows 7400. For the nearest 10 it is 7350, so =ROUND(B1,-1) shows 7350.</p>"},
     ],
     "remember": REM[3]},
    {"id": "count-and-counta-numbers-and-text", "lesson": "count-and-counta-numbers-and-text", "title": "COUNT and COUNTA: numbers and text",
     "intro": "<p>COUNT counts the cells that hold <strong>numbers</strong>. COUNTA counts every cell that is <strong>not blank</strong>, text included. "
              "Taking COUNT away from COUNTA leaves the text cells.</p>",
     "terms": terms("COUNT", "COUNTA", "Text", "Blank cell"),
     "steps": ["Select the cell for the answer.", "Type =COUNT( or =COUNTA( and drag over the range.", "Close the bracket and press Enter.",
               "To count only text, type =COUNTA(range)-COUNT(range), or =COUNTIF(range,\"*\")."],
     "images": [img("count-vs-counta", "A column of seven scores. Four are numbers, two say Absent and one is empty. COUNT counts the four numbers, COUNTA counts the four numbers and the two Absent cells, which is six, and neither counts the empty cell")],
     "excel": COUNT_BOX,
     "example": {"title": "Quiz scores with some absent",
                 "intro": "<p>Two pupils were absent and one cell is empty.</p>",
                 "sheet": sheet(SCORES | {"A10": "Numbers", "B10": "=COUNT(B2:B8)", "A11": "Not blank", "B11": "=COUNTA(B2:B8)", "A12": "Text cells", "B12": "=COUNTA(B2:B8)-COUNT(B2:B8)"},
                                3, 13, bold=["A1", "B1"], target=["B10", "B11", "B12"]),
                 "explain": ["COUNT shows 4: the numbers 8, 6, 9 and 7.", "COUNTA shows 6: the numbers and the two Absent cells.", "The empty cell B5 is not counted by either."]},
     "mistakes": [{"wrong": "=COUNT(A2:A6) to count names", "why": "COUNT only counts numbers, so a list of names gives 0.", "right": "=COUNTA(A2:A6)"},
                  {"wrong": "A cell with a space counted as blank", "why": "A space is something, so COUNTA counts it.", "right": "Clear the cell with the Delete key"}],
     "practice": [
         {"level": "Easy", "title": "Count the names",
          "task": "<p>In <strong>B8</strong> count the names in <strong>A2:A6</strong>.</p>",
          "starter": sheet({"A1": "Student", "A2": "Ali", "A3": "Bea", "A4": "Cy", "A5": "Dee", "A6": "Eli", "A8": "How many"}, 3, 9, open=["B8"]),
          "solution": sheet({"A1": "Student", "A2": "Ali", "A3": "Bea", "A4": "Cy", "A5": "Dee", "A6": "Eli", "A8": "How many", "B8": "=COUNTA(A2:A6)"}, 3, 9),
          "explain": "<p>Names are text, so use COUNTA. =COUNTA(A2:A6) shows 5.</p>"},
         {"level": "Medium", "title": "Count the text",
          "task": "<p>Some marks say <strong>n/a</strong>. In <strong>B9</strong> count the cells in B2:B7 that hold <strong>text</strong>.</p>",
          "starter": sheet({"A1": "Test", "B1": "Mark", "A2": "T1", "B2": "5", "A3": "T2", "B3": "n/a", "A4": "T3", "B4": "8", "A5": "T4", "B5": "n/a", "A6": "T5", "B6": "6", "A7": "T6", "A9": "Text cells"},
                           3, 10, open=["B9"]),
          "solution": sheet({"A1": "Test", "B1": "Mark", "A2": "T1", "B2": "5", "A3": "T2", "B3": "n/a", "A4": "T3", "B4": "8", "A5": "T4", "B5": "n/a", "A6": "T5", "B6": "6", "A7": "T6", "A9": "Text cells",
                             "B9": "=COUNTA(B2:B7)-COUNT(B2:B7)"}, 3, 10),
          "explain": "<p>COUNTA shows 5 (three marks and two n/a). COUNT shows 3. 5 minus 3 is 2, the two text cells. =COUNTIF(B2:B7,\"*\") also gives 2.</p>"},
     ],
     "remember": REM[4]},
    {"id": "countif-counting-what-you-choose", "lesson": "countif-counting-what-you-choose", "title": "COUNTIF: counting what you choose",
     "intro": "<p>COUNTIF(range, criteria) counts the cells that match a test. Text and comparisons go in quote marks. A cell reference needs none. "
              "Join a comparison to a cell with &amp;.</p>",
     "terms": terms("Criteria", "Comparison operator", "& (join)"),
     "steps": ["Type =COUNTIF( and drag over the range.", "Type a comma, then the criteria: text in quotes, a comparison in quotes, or a cell.",
               "To use a number from a cell in a comparison, join it on with &.", "Close the bracket and press Enter."],
     "images": [img("countif-two-parts", "The formula =COUNTIF(B2:B9,\"Fiction\") split into two parts: the range B2:B9, which is where to look, and the criteria \"Fiction\", which is what to count"),
                img("comparison-operators", "Six comparison operators for COUNTIF criteria: greater than, less than, greater than or equal to, less than or equal to, not equal to and equal to, each with an example in quote marks")],
     "excel": COUNTIF_BOX,
     "example": {"title": "A class library",
                 "intro": "<p>Count the fiction books and the long books.</p>",
                 "sheet": sheet(BOOKS | {"A11": "Fiction books", "B11": "=COUNTIF(B2:B9,\"Fiction\")", "A12": "200 pages or more", "B12": "=COUNTIF(C2:C9,\">=200\")"},
                                4, 13, bold=["A1", "B1", "C1"], target=["B11", "B12"]),
                 "explain": ["B11 shows 5: five books say Fiction.", "B12 shows 3: 210, 320 and 275 are 200 or more.", "Both criteria are in quote marks."]},
     "mistakes": [{"wrong": "=COUNTIF(C2:C9,>=200)", "why": "A comparison needs quote marks, or Excel shows an error.", "right": "=COUNTIF(C2:C9,\">=200\")"},
                  {"wrong": "=COUNTIF(C2:C9,200) for 200 or more", "why": "That counts only the books with exactly 200 pages.", "right": "=COUNTIF(C2:C9,\">=200\")"}],
     "practice": [
         {"level": "Easy", "title": "Count the fact books",
          "task": "<p>In <strong>B11</strong> count the books whose genre is <strong>Fact</strong>.</p>",
          "starter": sheet(BOOKS | {"A11": "Fact books"}, 4, 12, bold=["A1", "B1", "C1"], open=["B11"]),
          "solution": sheet(BOOKS | {"A11": "Fact books", "B11": "=COUNTIF(B2:B9,\"Fact\")"}, 4, 12, bold=["A1", "B1", "C1"]),
          "explain": "<p>=COUNTIF(B2:B9,\"Fact\") shows 3: Big Cat, Red Fox and Old Ship.</p>"},
         {"level": "Medium", "title": "Longer than a number in a cell",
          "task": "<p>The number of pages to beat is in <strong>B13</strong>. In <strong>B14</strong> count the books with <strong>more</strong> pages than that. Use the cell, and join it with &amp;.</p>",
          "starter": sheet(BOOKS | {"A13": "Pages above", "B13": "150", "A14": "Longer books"}, 4, 15, bold=["A1", "B1", "C1"], open=["B14"]),
          "solution": sheet(BOOKS | {"A13": "Pages above", "B13": "150", "A14": "Longer books", "B14": "=COUNTIF(C2:C9,\">\"&B13)"}, 4, 15, bold=["A1", "B1", "C1"]),
          "explain": "<p>=COUNTIF(C2:C9,\"&gt;\"&amp;B13) shows 4: 210, 320, 180 and 275. The 150 itself is not counted, because the test is more than.</p>"},
     ],
     "remember": REM[5]},
    {"id": "countif-with-names-and-dollar-signs", "lesson": "countif-with-names-and-dollar-signs", "title": "COUNTIF with names and $ signs",
     "intro": "<p>A named range works in COUNTIF like it does in SUM. When you copy a COUNTIF down, lock the range with $ signs, or use a name, so that the range does not slide. "
              "Leave the criteria cell without $ so that it moves down.</p>",
     "terms": terms("Locked range", "Criteria cell"),
     "steps": ["Type the first formula with the range locked: =COUNTIF($A$2:$A$9,D2).", "Press Enter, then select the cell again.", "Drag the fill handle down over the cells below.",
               "Or name the range and type =COUNTIF(Drinks,D2), then copy it down."],
     "images": [img("countif-lock-range", "Two columns of formulas copied down. Without dollar signs the range slides down from A2:A9 to A3:A10 and A4:A11 and misses cells. With dollar signs the range stays A2:A9 in every row while the criteria cell moves down from D2 to D4")],
     "excel": HANDLE_BOX,
     "example": {"title": "Orders for each drink",
                 "intro": "<p>One formula in E2, copied down to E4.</p>",
                 "sheet": sheet(DRINKS | {"D1": "Drink", "E1": "Orders", "D2": "Tea", "D3": "Juice", "D4": "Milk", "E2": "=COUNTIF($A$2:$A$9,D2)", "E3": "=COUNTIF($A$2:$A$9,D3)", "E4": "=COUNTIF($A$2:$A$9,D4)"},
                                5, 10, bold=["A1", "D1", "E1"], target=["E2", "E3", "E4"]),
                 "explain": ["$A$2:$A$9 stays the same in every row.", "D2 has no $, so it moves down to D3 and D4.", "The answers are 4, 3 and 1."]},
     "mistakes": [{"wrong": "=COUNTIF(A2:A9,D2) copied down", "why": "The range slides down to A3:A10 and A4:A11, and misses cells at the top.", "right": "=COUNTIF($A$2:$A$9,D2)"},
                  {"wrong": "=COUNTIF($A$2:$A$9,$D$2) copied down", "why": "The $ signs on D2 stop it moving, so every row counts the same drink.", "right": "=COUNTIF($A$2:$A$9,D2)"}],
     "practice": [
         {"level": "Easy", "title": "Count with a name",
          "task": "<p>The range <strong>A2:A8</strong> is named <strong>Clubs</strong>. In <strong>E2</strong> count the members of the club named in <strong>D2</strong>. Use the name.</p>",
          "starter": sheet(CLUBS | {"D2": "Chess"}, 5, 9, names=True, named={"Clubs": "A2:A8"}, bold=["A1", "D1", "E1"], open=["E2"]),
          "solution": sheet(CLUBS | {"D2": "Chess", "E2": "=COUNTIF(Clubs,D2)"}, 5, 9, bold=["A1", "D1", "E1"]),
          "explain": "<p>=COUNTIF(Clubs,D2) counts the cells in Clubs that say Chess. The answer is 4.</p>"},
         {"level": "Medium", "title": "Lock the range",
          "task": "<p>The formulas in <strong>E2</strong> and <strong>E3</strong> slide down, so E3 misses a cell. Retype both with the range <strong>A2:A8</strong> locked with $ signs.</p>",
          "starter": sheet(CLUBS | {"D2": "Art", "D3": "Chess", "E2": "=COUNTIF(A2:A8,D2)", "E3": "=COUNTIF(A3:A9,D3)"}, 5, 10, bold=["A1", "D1", "E1"], open=["E2", "E3"]),
          "solution": sheet(CLUBS | {"D2": "Art", "D3": "Chess", "E2": "=COUNTIF($A$2:$A$8,D2)", "E3": "=COUNTIF($A$2:$A$8,D3)"}, 5, 10, bold=["A1", "D1", "E1"]),
          "explain": "<p>With $ signs the range stays A2:A8 in every row. E2 shows 2 (Art) and E3 shows 4 (Chess). Before, E3 showed 3, because A3:A9 left out A2.</p>"},
     ],
     "remember": REM[6]},
]


def widen(sh):
    """A column gets a width when its text is longer than the default column fits, as in the lessons."""
    need = {}
    for k, v in sh["cells"].items():
        v = str(v)
        col = "".join(ch for ch in k if ch.isalpha())
        if not v.startswith("=") and not v.replace(".", "").isdigit() and len(v) > 7:
            need[col] = max(need.get(col, 0), min(180, 11 * len(v) + 14))
    if need and "widths" not in sh:
        sh["widths"] = need


def main():
    for c in CONCEPTS:
        widen(c["example"]["sheet"])
        for pr in c["practice"]:
            widen(pr["starter"])
            widen(pr["solution"])
    data = {"title": "Section 3 Notes: Rounding and Counting",
            "summary": "Detailed notes for Excel for IGCSE ICT Section 3: INT and ROUND, rounding to the nearest 10, 100 and 1000, COUNT and COUNTA, and COUNTIF with names and $ signs, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "notes-3.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-3.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
