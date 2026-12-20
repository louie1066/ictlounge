"""Builds content/excel-course/notes-3.json (Excel Basic, Section 3 notes). Run: python3 scripts/make_excel_notes3.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" boxes from make_excel_section3.py."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section3 import T, REM, AUTOCOMPLETE, AUTOSUM, DRAG, AVG_BOX, MINMAX_BOX, COUNT_BOX, PLAYERS  # noqa: E402

IMG = {
    "long": img("long-formula-vs-function", "Two formulas that give the same total. The long way is =B2+B3+B4+B5+B6+B7+B8+B9. With the SUM function it is just =SUM(B2:B9), which is shorter and clearer"),
    "parts": img("parts-of-a-function", "The function =SUM(B2:B5) split into parts: the equals sign, the name SUM, an opening bracket, the argument B2:B5 that says what it works on, and a closing bracket"),
    "sum": img("sum-a-range", "A column of cake sales in B2 to B5 is outlined in blue. The formula =SUM(B2:B5) in B6 adds them up: 12 plus 9 plus 15 plus 11 makes 47"),
    "auto": img("autosum-steps", "The Home tab of the ribbon with the AutoSum button, then a column of numbers with a dotted line round them and =SUM(B1:B4) in the cell below. Click the cell under the numbers, click AutoSum, check the dotted line and press Enter. The shortcut is Alt plus equals"),
    "name": img("name-error", "Two formulas side by side. =SUMM(B2:B5) has one M too many, so Excel shows #NAME?. =SUM(B2:B5) has the right name and shows the total, 47"),
    "ranges": img("ranges", "Two ranges. B2:B5 is shaded down column B and covers B2, B3, B4 and B5. B2:D2 is shaded along row 2 and covers B2, C2 and D2. A range is written as the first cell, a colon, then the last cell"),
    "avg": img("average", "Four bars for the scores 8, 6, 9 and 5 with a dashed line across at 7, the average. =AVERAGE(B2:B5) adds the scores to make 28 and divides by 4 to get 7"),
    "minmax": img("min-and-max", "A list of five numbers in B2 to B6: 12, 9, 15, 7 and 11. The biggest, 15, is marked green and =MAX(B2:B6) shows it. The smallest, 7, is marked amber and =MIN(B2:B6) shows it"),
    "count": img("count-and-counta", "A list of four cells in B2 to B5: the number 12, the word absent, the number 15 and an empty cell. =COUNT(B2:B5) counts only the two numbers and shows 2. =COUNTA(B2:B5) counts every cell that is not empty and shows 3"),
}


def terms(*words):
    return [{"term": w, "say": T[w][0]} for w in words]


def sheet(cells, cols=3, rows=5, **kw):
    s = {"cells": cells, "cols": cols, "rows": rows}
    s.update(kw)
    return s


CAKES = {"A1": "Day", "B1": "Cakes", "A2": "Mon", "B2": "12", "A3": "Tue", "B3": "9", "A4": "Wed", "B4": "15", "A5": "Thu", "B5": "11", "A6": "Total"}
ROLL = {"A1": "Name", "B1": "Score", "A2": "Ana", "B2": "12", "A3": "Ben", "B3": "absent", "A4": "Cara", "B4": "15", "A5": "Dev"}
BOLD3 = ["A1", "B1"]

CONCEPTS = [
    {"id": "what-a-function-is", "lesson": "what-a-function-is", "title": "What a function is",
     "intro": "<p>A <strong>function</strong> is a ready-made formula with a name. Instead of typing every cell, you give the function a group of cells and it does the work.</p>"
              "<p>Every function is written the same way: the name, an opening bracket, the <strong>argument</strong> (what it works on) and a closing bracket.</p>",
     "terms": terms("Function", "Argument"),
     "steps": ["Start with =, as in every formula.", "Type the name of the function, such as SUM.", "Type an opening bracket.", "Type what it works on, such as B2:B5.", "Type a closing bracket and press Enter."],
     "images": [IMG["long"], IMG["parts"]],
     "example": {"excel": AUTOCOMPLETE, "title": "The long way and SUM",
                 "intro": "<p>Click B6 and B7 and compare the two formulas.</p>",
                 "sheet": sheet({"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A4": "Paper", "B4": "3", "A5": "Glue", "B5": "4", "A6": "Long way", "B6": "=B2+B3+B4+B5", "A7": "With SUM", "B7": "=SUM(B2:B5)"},
                                3, 7, lock_all=True, bold=BOLD3, widths={"A": 90}),
                 "explain": ["Both formulas show 10.", "=SUM(B2:B5) has a name (SUM), brackets and an argument (B2:B5).", "A long list would need a very long formula the long way."]},
     "mistakes": [{"wrong": "SUM(B2:B5)", "why": "There is no equals sign, so Excel shows it as text.", "right": "=SUM(B2:B5)"},
                  {"wrong": "=SUM(B2:B5", "why": "A bracket is not closed. Every ( needs a ).", "right": "=SUM(B2:B5)"}],
     "practice": [
         {"level": "Easy", "title": "Add three colours", "task": "<p>In <strong>B4</strong>, add up the numbers in B1 to B3 with the SUM function.</p>",
          "starter": sheet({"A1": "Red", "B1": "4", "A2": "Blue", "B2": "6", "A3": "Green", "B3": "5", "A4": "Total"}, 3, 4),
          "solution": sheet({"A1": "Red", "B1": "4", "A2": "Blue", "B2": "6", "A3": "Green", "B3": "5", "A4": "Total", "B4": "=SUM(B1:B3)"}, 3, 4),
          "explain": "<p>=SUM(B1:B3) shows 15.</p>"},
         {"level": "Medium", "title": "Add the equals sign", "task": "<p>B4 shows the words SUM(B1:B3) instead of <strong>10</strong>. Fix it.</p>",
          "starter": sheet({"A1": "Pens", "B1": "3", "A2": "Rulers", "B2": "5", "A3": "Glue", "B3": "2", "A4": "Total", "B4": "SUM(B1:B3)"}, 3, 4, open=["B4"]),
          "solution": sheet({"A1": "Pens", "B1": "3", "A2": "Rulers", "B2": "5", "A3": "Glue", "B3": "2", "A4": "Total", "B4": "=SUM(B1:B3)"}, 3, 4),
          "explain": "<p>A function is part of a formula, so it needs the = at the start.</p>"},
         {"level": "Challenge", "title": "Make the formula shorter", "task": "<p>B6 adds five cells the long way. Replace it with a formula that uses SUM. It should still show <strong>30</strong>.</p>",
          "starter": sheet({"A1": "A", "B1": "2", "A2": "B", "B2": "4", "A3": "C", "B3": "6", "A4": "D", "B4": "8", "A5": "E", "B5": "10", "A6": "Total", "B6": "=B1+B2+B3+B4+B5"}, 3, 6, open=["B6"]),
          "solution": sheet({"A1": "A", "B1": "2", "A2": "B", "B2": "4", "A3": "C", "B3": "6", "A4": "D", "B4": "8", "A5": "E", "B5": "10", "A6": "Total", "B6": "=SUM(B1:B5)"}, 3, 6),
          "explain": "<p>=SUM(B1:B5) also shows 30. It is shorter, and easier to check.</p>"},
     ],
     "remember": REM[1]},
    {"id": "sum-and-autosum", "lesson": "sum-and-autosum", "title": "SUM and AutoSum",
     "intro": "<p>The function <strong>SUM</strong> adds up all the numbers in the cells you give it. The <strong>AutoSum</strong> button types it for you.</p>"
              "<p>If you spell the name wrongly, Excel does not know it and shows <strong>#NAME?</strong>.</p>",
     "terms": terms("SUM", "AutoSum", "#NAME?"),
     "steps": ["Click the empty cell under the numbers.", "Click AutoSum (or press Alt + =).", "Check that the moving dotted line goes round the right cells.", "Press Enter."],
     "images": [IMG["sum"], IMG["auto"], IMG["name"]],
     "example": {"excel": AUTOSUM, "title": "A bake sale total",
                 "intro": "<p>Change the number of cakes on a day and watch the total.</p>",
                 "sheet": sheet({**CAKES, "B6": "=SUM(B2:B5)"}, 3, 6, open=["B2", "B3", "B4", "B5"], bold=["A1", "B1", "A6"], target=["B6"]),
                 "explain": ["B6 holds =SUM(B2:B5).", "It shows 47, which is 12 + 9 + 15 + 11.", "The total follows the numbers when they change."]},
     "mistakes": [{"wrong": "=SUMM(B2:B5)", "why": "The function name has a spelling mistake, so Excel shows #NAME?.", "right": "=SUM(B2:B5)"},
                  {"wrong": "=SUM(B2:B4) for a list that goes down to B5", "why": "The range stops too soon, so the last number is left out.", "right": "=SUM(B2:B5)"}],
     "practice": [
         {"level": "Easy", "title": "Total the tickets", "task": "<p>In <strong>B5</strong>, add up the tickets sold in B2 to B4 with SUM.</p>",
          "starter": sheet({"A1": "Day", "B1": "Tickets", "A2": "Mon", "B2": "6", "A3": "Tue", "B3": "4", "A4": "Wed", "B4": "9", "A5": "Total"}, 3, 5),
          "solution": sheet({"A1": "Day", "B1": "Tickets", "A2": "Mon", "B2": "6", "A3": "Tue", "B3": "4", "A4": "Wed", "B4": "9", "A5": "Total", "B5": "=SUM(B2:B4)"}, 3, 5),
          "explain": "<p>=SUM(B2:B4) shows 19.</p>"},
         {"level": "Medium", "title": "Fix the spelling", "task": "<p>B5 shows <strong>#NAME?</strong>. Fix the formula so that it shows <strong>24</strong>.</p>",
          "starter": sheet({"A1": "Day", "B1": "Books", "A2": "Mon", "B2": "7", "A3": "Tue", "B3": "9", "A4": "Wed", "B4": "8", "A5": "Total", "B5": "=SUN(B2:B4)"}, 3, 5, open=["B5"]),
          "solution": sheet({"A1": "Day", "B1": "Books", "A2": "Mon", "B2": "7", "A3": "Tue", "B3": "9", "A4": "Wed", "B4": "8", "A5": "Total", "B5": "=SUM(B2:B4)"}, 3, 5),
          "explain": "<p>SUN is not a function name. SUM is.</p>"},
         {"level": "Challenge", "title": "Two totals", "task": "<p>In <strong>B5</strong>, add up the apples. In <strong>C5</strong>, add up the pears.</p>",
          "starter": sheet({"A1": "Day", "B1": "Apples", "C1": "Pears", "A2": "Mon", "B2": "4", "C2": "3", "A3": "Tue", "B3": "6", "C3": "5", "A4": "Wed", "B4": "5", "C4": "2", "A5": "Total"}, 3, 5),
          "solution": sheet({"A1": "Day", "B1": "Apples", "C1": "Pears", "A2": "Mon", "B2": "4", "C2": "3", "A3": "Tue", "B3": "6", "C3": "5", "A4": "Wed", "B4": "5", "C4": "2", "A5": "Total", "B5": "=SUM(B2:B4)", "C5": "=SUM(C2:C4)"}, 3, 5),
          "explain": "<p>B5 shows 15 and C5 shows 10. Each total uses its own column.</p>"},
     ],
     "remember": REM[2]},
    {"id": "ranges", "lesson": "ranges", "title": "Ranges like B2:B8",
     "intro": "<p>A <strong>range</strong> is a group of cells next to each other. You write it as the first cell, a colon and the last cell. The colon means \u201cto\u201d.</p>"
              "<p>A range can go down a column, like B2:B8, or along a row, like B2:E2.</p>",
     "terms": terms("Range"),
     "steps": ["Find the first cell of the group.", "Find the last cell of the group.", "Write them with a colon between, such as B2:B8.", "Check that the range covers every number you want."],
     "images": [IMG["ranges"]],
     "example": {"excel": DRAG, "title": "Ranges along a row",
                 "intro": "<p>Click E2 and E3 to see the ranges.</p>",
                 "sheet": sheet({"A1": "Day", "B1": "Mon", "C1": "Tue", "D1": "Wed", "E1": "Total", "A2": "Steps", "B2": "6", "C2": "8", "D2": "7", "E2": "=SUM(B2:D2)", "A3": "Minutes", "B3": "20", "C3": "30", "D3": "25", "E3": "=SUM(B3:D3)"},
                                5, 3, lock_all=True, bold=["A1", "B1", "C1", "D1", "E1"], widths={"A": 80, "B": 56, "C": 56, "D": 56, "E": 64}),
                 "explain": ["B2:D2 is B2, C2 and D2.", "E2 shows 21 and E3 shows 75.", "B2:B8 would cover 7 cells, in rows 2 to 8."]},
     "mistakes": [{"wrong": "=SUM(B2-B5)", "why": "A minus sign takes away. A range uses a colon.", "right": "=SUM(B2:B5)"},
                  {"wrong": "=SUM(B2:B4) for a list down to B5", "why": "The range stops too soon, so B5 is missed.", "right": "=SUM(B2:B5)"}],
     "practice": [
         {"level": "Easy", "title": "Books read", "task": "<p>In <strong>B6</strong>, add up the books read in B2 to B5.</p>",
          "starter": sheet({"A1": "Month", "B1": "Books", "A2": "Jan", "B2": "3", "A3": "Feb", "B3": "5", "A4": "Mar", "B4": "4", "A5": "Apr", "B5": "6", "A6": "Total"}, 3, 6),
          "solution": sheet({"A1": "Month", "B1": "Books", "A2": "Jan", "B2": "3", "A3": "Feb", "B3": "5", "A4": "Mar", "B4": "4", "A5": "Apr", "B5": "6", "A6": "Total", "B6": "=SUM(B2:B5)"}, 3, 6),
          "explain": "<p>=SUM(B2:B5) shows 18.</p>"},
         {"level": "Medium", "title": "Along the row", "task": "<p>In <strong>E1</strong>, add up the numbers in B1 to D1.</p>",
          "starter": sheet({"A1": "Steps", "B1": "4", "C1": "9", "D1": "6"}, 5, 2, widths={"A": 70, "B": 52, "C": 52, "D": 52, "E": 60}),
          "solution": sheet({"A1": "Steps", "B1": "4", "C1": "9", "D1": "6", "E1": "=SUM(B1:D1)"}, 5, 2, widths={"A": 70, "B": 52, "C": 52, "D": 52, "E": 60}),
          "explain": "<p>=SUM(B1:D1) shows 19. The range runs along row 1.</p>"},
         {"level": "Challenge", "title": "Stretch the range", "task": "<p>B7 should add all five numbers, <strong>35</strong>. The range stops too soon. Fix it.</p>",
          "starter": sheet({"A1": "Game", "B1": "Goals", "A2": "1", "B2": "3", "A3": "2", "B3": "5", "A4": "3", "B4": "7", "A5": "4", "B5": "9", "A6": "5", "B6": "11", "A7": "Total", "B7": "=SUM(B2:B5)"}, 3, 7, open=["B7"]),
          "solution": sheet({"A1": "Game", "B1": "Goals", "A2": "1", "B2": "3", "A3": "2", "B3": "5", "A4": "3", "B4": "7", "A5": "4", "B5": "9", "A6": "5", "B6": "11", "A7": "Total", "B7": "=SUM(B2:B6)"}, 3, 7),
          "explain": "<p>B2:B6 covers all five games. The old range ended at B5, so it left out the 11.</p>"},
     ],
     "remember": REM[3]},
    {"id": "average", "lesson": "average", "title": "AVERAGE",
     "intro": "<p>The <strong>average</strong> is the total divided by how many numbers there are. The function AVERAGE does both steps for you.</p>"
              "<p>AVERAGE skips empty cells and words, but it counts a typed 0.</p>",
     "terms": terms("Average"),
     "steps": ["Click the cell for the answer.", "Type =AVERAGE( and drag across the numbers, or type the range.", "Type a closing bracket and press Enter.", "Check the answer is between your smallest and biggest number."],
     "images": [IMG["avg"]],
     "example": {"excel": AVG_BOX, "title": "Empty or zero?",
                 "intro": "<p>Type a number in B4 and watch the first average.</p>",
                 "sheet": sheet({"A1": "Test", "B1": "Empty", "C1": "Zero", "A2": "Test 1", "B2": "8", "C2": "8", "A3": "Test 2", "B3": "6", "C3": "6", "A4": "Test 3", "C4": "0", "A5": "Test 4", "B5": "10", "C5": "10", "A6": "Average", "B6": "=AVERAGE(B2:B5)", "C6": "=AVERAGE(C2:C5)"},
                                3, 6, open=["B4", "C4"], bold=["A1", "B1", "C1", "A6", "B6", "C6"], target=["B6", "C6"], widths={"A": 80, "B": 80, "C": 80}),
                 "explain": ["The empty cell is skipped: 24 \u00f7 3 = 8.", "The typed 0 is counted: 24 \u00f7 4 = 6.", "Leave a cell empty if a score is missing."]},
     "mistakes": [{"wrong": "=B2+B3+B4+B5/4", "why": "Only B5 is divided by 4, because dividing comes before adding.", "right": "=AVERAGE(B2:B5)"},
                  {"wrong": "Typing 0 for a missing score", "why": "AVERAGE counts the 0, so the average comes out too low.", "right": "Leave the cell empty"}],
     "practice": [
         {"level": "Easy", "title": "Goals in three matches", "task": "<p>In <strong>B5</strong>, find the average number of goals.</p>",
          "starter": sheet({"A1": "Match", "B1": "Goals", "A2": "1", "B2": "2", "A3": "2", "B3": "4", "A4": "3", "B4": "3", "A5": "Average"}, 3, 5),
          "solution": sheet({"A1": "Match", "B1": "Goals", "A2": "1", "B2": "2", "A3": "2", "B3": "4", "A4": "3", "B4": "3", "A5": "Average", "B5": "=AVERAGE(B2:B4)"}, 3, 5),
          "explain": "<p>=AVERAGE(B2:B4) shows 3, because 9 \u00f7 3 = 3.</p>"},
         {"level": "Medium", "title": "Total or average?", "task": "<p>B6 should show the average temperature, but it shows the total. Fix it so that it shows <strong>12</strong>.</p>",
          "starter": sheet({"A1": "Day", "B1": "Temp", "A2": "Mon", "B2": "10", "A3": "Tue", "B3": "12", "A4": "Wed", "B4": "14", "A5": "Thu", "B5": "12", "A6": "Average", "B6": "=SUM(B2:B5)"}, 3, 6, open=["B6"]),
          "solution": sheet({"A1": "Day", "B1": "Temp", "A2": "Mon", "B2": "10", "A3": "Tue", "B3": "12", "A4": "Wed", "B4": "14", "A5": "Thu", "B5": "12", "A6": "Average", "B6": "=AVERAGE(B2:B5)"}, 3, 6),
          "explain": "<p>SUM gives 48. AVERAGE gives 48 \u00f7 4 = 12.</p>"},
         {"level": "Challenge", "title": "The missing score", "task": "<p>Ben missed the third test, so his cell is empty. In <strong>B6</strong>, find the average of the scores that exist.</p>",
          "starter": sheet({"A1": "Test", "B1": "Score", "A2": "Test 1", "B2": "9", "A3": "Test 2", "B3": "7", "A4": "Test 3", "A5": "Test 4", "B5": "8", "A6": "Average"}, 3, 6),
          "solution": sheet({"A1": "Test", "B1": "Score", "A2": "Test 1", "B2": "9", "A3": "Test 2", "B3": "7", "A4": "Test 3", "A5": "Test 4", "B5": "8", "A6": "Average", "B6": "=AVERAGE(B2:B5)"}, 3, 6),
          "explain": "<p>AVERAGE skips the empty cell: 24 \u00f7 3 = 8.</p>"},
     ],
     "remember": REM[4]},
    {"id": "min-and-max", "lesson": "min-and-max", "title": "MIN and MAX",
     "intro": "<p><strong>MIN</strong> finds the smallest number in a group. That is the <strong>minimum</strong>. <strong>MAX</strong> finds the biggest. That is the <strong>maximum</strong>.</p>"
              "<p>Give them a range. Like AVERAGE, they skip empty cells and words.</p>",
     "terms": terms("Minimum", "Maximum"),
     "steps": ["Click the cell for the answer.", "Type =MAX( or =MIN(.", "Drag across the numbers, or type the range.", "Type a closing bracket and press Enter."],
     "images": [IMG["minmax"]],
     "example": {"excel": MINMAX_BOX, "title": "Highest and lowest",
                 "intro": "<p>Click B7 and B8 to see the formulas.</p>",
                 "sheet": sheet({**PLAYERS, "A7": "Highest", "B7": "=MAX(B2:B6)", "A8": "Lowest", "B8": "=MIN(B2:B6)"}, 3, 8, lock_all=True, bold=["A1", "B1", "A7", "B7", "A8", "B8"]),
                 "explain": ["MAX shows 15, the biggest number.", "MIN shows 7, the smallest number.", "Change a number in your own sheet and both answers can change."]},
     "mistakes": [{"wrong": "=MAX(B2:B6) for the lowest score", "why": "MAX finds the biggest. Use MIN for the smallest.", "right": "=MIN(B2:B6)"},
                  {"wrong": "=MIN(B2)", "why": "With one cell, MIN just gives back that cell. Give it the whole range.", "right": "=MIN(B2:B6)"}],
     "practice": [
         {"level": "Easy", "title": "The tallest", "task": "<p>In <strong>B5</strong>, find the tallest height.</p>",
          "starter": sheet({"A1": "Child", "B1": "Height", "A2": "Ali", "B2": "140", "A3": "Bea", "B3": "152", "A4": "Cai", "B4": "148", "A5": "Tallest"}, 3, 5),
          "solution": sheet({"A1": "Child", "B1": "Height", "A2": "Ali", "B2": "140", "A3": "Bea", "B3": "152", "A4": "Cai", "B4": "148", "A5": "Tallest", "B5": "=MAX(B2:B4)"}, 3, 5),
          "explain": "<p>=MAX(B2:B4) shows 152.</p>"},
         {"level": "Medium", "title": "Cheapest and dearest", "task": "<p>In <strong>B6</strong>, find the cheapest price. In <strong>B7</strong>, find the dearest.</p>",
          "starter": sheet({"A1": "Item", "B1": "Price", "A2": "Pen", "B2": "3", "A3": "Book", "B3": "9", "A4": "Bag", "B4": "15", "A5": "Cap", "B5": "6", "A6": "Cheapest", "A7": "Dearest"}, 3, 7),
          "solution": sheet({"A1": "Item", "B1": "Price", "A2": "Pen", "B2": "3", "A3": "Book", "B3": "9", "A4": "Bag", "B4": "15", "A5": "Cap", "B5": "6", "A6": "Cheapest", "B6": "=MIN(B2:B5)", "A7": "Dearest", "B7": "=MAX(B2:B5)"}, 3, 7),
          "explain": "<p>MIN shows 3 and MAX shows 15.</p>"},
         {"level": "Challenge", "title": "The temperature gap", "task": "<p>In <strong>B7</strong>, work out how far the highest temperature is above the lowest. Use MAX and MIN in one formula.</p>",
          "starter": sheet({"A1": "Day", "B1": "Temp", "A2": "Mon", "B2": "9", "A3": "Tue", "B3": "14", "A4": "Wed", "B4": "11", "A5": "Thu", "B5": "6", "A6": "Fri", "B6": "12", "A7": "Gap"}, 3, 7),
          "solution": sheet({"A1": "Day", "B1": "Temp", "A2": "Mon", "B2": "9", "A3": "Tue", "B3": "14", "A4": "Wed", "B4": "11", "A5": "Thu", "B5": "6", "A6": "Fri", "B6": "12", "A7": "Gap", "B7": "=MAX(B2:B6)-MIN(B2:B6)"}, 3, 7),
          "explain": "<p>=MAX(B2:B6)-MIN(B2:B6) shows 8, because 14 - 6 = 8. A function can be part of a longer formula.</p>"},
     ],
     "remember": REM[5]},
    {"id": "count-and-counta", "lesson": "count-and-counta", "title": "COUNT and COUNTA",
     "intro": "<p>Use <strong>COUNT</strong> to count the cells that hold numbers, and <strong>COUNTA</strong> to count every cell that is not empty.</p>"
              "<p>A word is not a number, so COUNT skips it and COUNTA counts it.</p>",
     "terms": terms("COUNT", "COUNTA"),
     "steps": ["Decide what you are counting: numbers, or anything that is there.", "Use COUNT for numbers and COUNTA for anything.", "Give the function the range.", "Press Enter."],
     "images": [IMG["count"]],
     "example": {"excel": COUNT_BOX, "title": "Scores and names",
                 "intro": "<p>Type a number in B3 or B5 and watch the counts.</p>",
                 "sheet": sheet({**ROLL, "A7": "Scores", "B7": "=COUNT(B2:B5)", "A8": "Not empty", "B8": "=COUNTA(B2:B5)", "A9": "Names", "B9": "=COUNTA(A2:A5)"}, 3, 9,
                                open=["B3", "B5"], bold=["A1", "B1", "A7", "A8", "A9"], target=["B7", "B8", "B9"], widths={"A": 90}),
                 "explain": ["COUNT shows 2: only 12 and 15 are numbers.", "COUNTA shows 3 for the scores: 12, absent and 15.", "COUNTA shows 4 for the names."]},
     "mistakes": [{"wrong": "=COUNT(A2:A5) for names", "why": "COUNT only counts numbers, so a list of words gives 0.", "right": "=COUNTA(A2:A5)"},
                  {"wrong": "=COUNTA(B2:B5) for how many scores, when one says absent", "why": "COUNTA also counts the word absent.", "right": "=COUNT(B2:B5)"}],
     "practice": [
         {"level": "Easy", "title": "How many marks?", "task": "<p>One pupil has no mark yet. In <strong>B6</strong>, count how many marks there are.</p>",
          "starter": sheet({"A1": "Pupil", "B1": "Mark", "A2": "Ali", "B2": "6", "A3": "Bea", "B3": "8", "A4": "Cai", "A5": "Dee", "B5": "9", "A6": "Marks"}, 3, 6),
          "solution": sheet({"A1": "Pupil", "B1": "Mark", "A2": "Ali", "B2": "6", "A3": "Bea", "B3": "8", "A4": "Cai", "A5": "Dee", "B5": "9", "A6": "Marks", "B6": "=COUNT(B2:B5)"}, 3, 6),
          "explain": "<p>=COUNT(B2:B5) shows 3. The empty cell is not counted.</p>"},
         {"level": "Medium", "title": "How many names?", "task": "<p>In <strong>B7</strong>, count how many names are in the list.</p>",
          "starter": sheet({"A1": "Name", "A2": "Ana", "A3": "Ben", "A4": "Cara", "A5": "Dev", "A6": "Eva", "A7": "Names"}, 3, 7),
          "solution": sheet({"A1": "Name", "A2": "Ana", "A3": "Ben", "A4": "Cara", "A5": "Dev", "A6": "Eva", "A7": "Names", "B7": "=COUNTA(A2:A6)"}, 3, 7),
          "explain": "<p>Names are words, so use COUNTA. It shows 5.</p>"},
         {"level": "Challenge", "title": "Who took the test?", "task": "<p>Two pupils were away, and their cells say <strong>absent</strong>. In <strong>B8</strong>, count how many scores there are. In <strong>B9</strong>, count how many pupils are on the list.</p>",
          "starter": sheet({"A1": "Pupil", "B1": "Score", "A2": "Ali", "B2": "7", "A3": "Bea", "B3": "absent", "A4": "Cai", "B4": "9", "A5": "Dee", "B5": "absent", "A6": "Eli", "B6": "8", "A8": "Scores", "A9": "Pupils"}, 3, 9),
          "solution": sheet({"A1": "Pupil", "B1": "Score", "A2": "Ali", "B2": "7", "A3": "Bea", "B3": "absent", "A4": "Cai", "B4": "9", "A5": "Dee", "B5": "absent", "A6": "Eli", "B6": "8", "A8": "Scores", "B8": "=COUNT(B2:B6)", "A9": "Pupils", "B9": "=COUNTA(A2:A6)"}, 3, 9),
          "explain": "<p>COUNT shows 3 because only three cells are numbers. COUNTA shows 5 names.</p>"},
     ],
     "remember": REM[6]},
]


def main():
    data = {"title": "Section 3 Notes: Functions",
            "summary": "Detailed notes for Excel Basic Section 3: what a function is, SUM and AutoSum, ranges, AVERAGE, MIN and MAX, and COUNT and COUNTA, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-3.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-3.json", sum(len(c.get("practice", [])) for c in CONCEPTS), "practice tasks")


if __name__ == "__main__":
    main()
