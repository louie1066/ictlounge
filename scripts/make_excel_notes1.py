"""Builds content/excel-course/notes-1.json (Excel Basic, Section 1 notes). Run: python3 scripts/make_excel_notes1.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" boxes from make_excel_section1.py."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import T, REM, XC, img, ENTER, EDIT, WIDTH, SHOWF, NAMEBOX  # noqa: E402


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def sheet(cells, cols=3, rows=5, **kw):
    s = {"cells": cells, "cols": cols, "rows": rows}
    s.update(kw)
    return s


CONCEPTS = [
    {"id": "what-a-spreadsheet-is", "lesson": "what-a-spreadsheet-is", "title": "What a spreadsheet is",
     "intro": "<p>A spreadsheet is a table on a computer that can do the maths for you. You type words and numbers into a grid, and the spreadsheet can add them up, find averages and much more.</p>"
              "<p>The best part is that answers update by themselves. Change one number, and every total that uses it changes too.</p>",
     "terms": terms("Spreadsheet"),
     "steps": ["Type your words and numbers into the cells of the grid.",
               "Put a formula in a cell to work something out, such as a total. (You learn formulas in Section 2.)",
               "Change a number: every answer that uses it is worked out again straight away."],
     "images": [img("paper-vs-spreadsheet", "A shopping list written on paper with a total worked out by hand, beside the same list in a spreadsheet grid where the total cell works it out by itself")],
     "example": {"title": "A total that updates",
                 "intro": "<p>B5 adds up the three costs. Change any cost and watch B5.</p>",
                 "sheet": sheet({"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A4": "Paper", "B4": "3", "A5": "Total", "B5": "=B2+B3+B4"},
                                3, 6, open=["B2", "B3", "B4"], bold=["A1", "B1", "A5", "B5"], target=["B5"]),
                 "explain": ["The costs are typed numbers.", "B5 holds a formula, =B2+B3+B4, so it always shows the latest total.", "Nobody has to add it up again by hand."]},
     "mistakes": [{"wrong": "Total: 6 (typed in by hand)", "why": "A total you type yourself does not change when a cost changes, so it can soon be wrong.",
                   "right": "=B2+B3+B4"}],
     "practice": [
         {"level": "Easy", "title": "Change the price",
          "task": "<p>The ruler now costs 4. Change B3 to <strong>4</strong> and check the total in B5 shows <strong>9</strong>.</p>",
          "starter": sheet({"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A4": "Paper", "B4": "3", "A5": "Total", "B5": "=B2+B3+B4"},
                           3, 6, open=["B3"], bold=["A1", "B1", "A5", "B5"]),
          "solution": sheet({"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "4", "A4": "Paper", "B4": "3", "A5": "Total", "B5": "=B2+B3+B4"},
                            3, 6, bold=["A1", "B1", "A5", "B5"]),
          "explain": "<p>2 + 4 + 3 = 9. The total changes as soon as you press Enter.</p>"},
         {"level": "Medium", "title": "Add the missing item",
          "task": "<p>Add <strong>Glue</strong> costing <strong>5</strong> in row 4. The total in B5 already adds B2, B3 and B4, so it should show 8.</p>",
          "starter": sheet({"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A5": "Total", "B5": "=B2+B3+B4"}, 3, 6, bold=["A1", "B1", "A5", "B5"]),
          "solution": sheet({"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A4": "Glue", "B4": "5", "A5": "Total", "B5": "=B2+B3+B4"}, 3, 6, bold=["A1", "B1", "A5", "B5"]),
          "explain": "<p>Glue goes in A4 and its cost in B4. The total was waiting for B4, so it changes to 8.</p>"},
     ],
     "remember": REM[1]},
    {"id": "cells-rows-and-columns", "lesson": "cells-rows-and-columns", "title": "Cells, rows and columns",
     "intro": "<p>The grid is made of <strong>cells</strong>. Cells line up in <strong>rows</strong> that go across and <strong>columns</strong> that go down.</p>"
              "<p>Every cell has a name, its <strong>cell reference</strong>. It is the column letter and then the row number, like B3.</p>",
     "terms": terms("Cell", "Row", "Column", "Cell reference"),
     "steps": ["Find the column letter at the top of the cell's column.", "Find the row number at the left of the cell's row.",
               "Write the letter first and the number second, with no space: B3.", "Check the Name Box: it shows the reference of the cell you picked."],
     "images": [img("grid-labelled", "A grid with columns A to E across the top and rows 1 to 5 down the side. Column C is shaded and labelled column, row 2 is shaded and labelled row, and the cell where they meet is labelled C2")],
     "example": {"title": "Find the cells",
                 "intro": "<p>Click a few cells and look at the Name Box above the grid. Type <strong>D2</strong> in the Name Box and press Enter to jump there.</p>",
                 "sheet": sheet({"A1": "Fruit", "B1": "Price", "C1": "Stock", "A2": "Apples", "B2": "0.4", "C2": "30", "A3": "Pears", "B3": "0.5", "C3": "12"}, 4, 5, bold=["A1", "B1", "C1"]),
                 "explain": ["Pears is in A3: column A, row 3.", "The stock of apples, 30, is in C2.", "D2 is empty: the table stops at column C."]},
     "mistakes": [{"wrong": "3B", "why": "The number came first. A cell reference always starts with the column letter.", "right": "B3"},
                  {"wrong": "B 3", "why": "There is no space in a cell reference.", "right": "B3"}],
     "practice": [
         {"level": "Easy", "title": "Three colours",
          "task": "<p>Type <strong>Red</strong> in A1, <strong>Green</strong> in B2 and <strong>Blue</strong> in C3.</p>",
          "starter": sheet({}, 4, 4), "solution": sheet({"A1": "Red", "B2": "Green", "C3": "Blue"}, 4, 4),
          "explain": "<p>The three words make a line from the top left going down to the right, because the column and the row both go up by one each time.</p>"},
         {"level": "Medium", "title": "Days of the week",
          "task": "<p>Type <strong>Mon</strong>, <strong>Tue</strong> and <strong>Wed</strong> across row 1, in A1, B1 and C1. Then type <strong>Thu</strong> in A2.</p>",
          "starter": sheet({}, 4, 4), "solution": sheet({"A1": "Mon", "B1": "Tue", "C1": "Wed", "A2": "Thu"}, 4, 4),
          "explain": "<p>Across a row, the letter changes and the number stays the same: A1, B1, C1.</p>"},
         {"level": "Challenge", "title": "A times table",
          "task": "<p>Down column A, type the 3 times table: 3 in A1, 6 in A2, 9 in A3, 12 in A4 and 15 in A5.</p>",
          "starter": sheet({}, 3, 6), "solution": sheet({"A1": "3", "A2": "6", "A3": "9", "A4": "12", "A5": "15"}, 3, 6),
          "explain": "<p>Down a column, the letter stays the same and the number changes. Press Enter after each number to move down.</p>"},
     ],
     "remember": REM[2]},
    {"id": "the-excel-window", "lesson": "the-excel-window", "title": "The Excel window",
     "intro": "<p>Excel puts its tools around the grid. Learn these names and the rest of the course is easy to follow.</p>",
     "terms": terms("Ribbon", "Name Box", "Formula bar", "Sheet tab", "Workbook"),
     "steps": ["The ribbon is at the top. Click a tab, such as Home, to see its buttons.", "The Name Box is under the ribbon on the left. It shows the selected cell.",
               "The formula bar is next to the Name Box. It shows what is in the selected cell.", "The sheet tabs are at the bottom. A new workbook has one sheet, Sheet1.",
               "The whole file is a workbook, saved as an .xlsx file."],
     "images": [img("excel-window", "A drawing of the Excel window with labels: the ribbon with tabs across the top, the Name Box showing B3, the formula bar next to it, the grid of cells, and the sheet tab called Sheet1 at the bottom")],
     "example": {"title": "Result in the cell, formula in the bar",
                 "intro": "<p>Click D2. The cell shows the result, but the formula bar shows the formula. Then click <strong>Show formulas</strong>.</p>",
                 "sheet": sheet({"A1": "Name", "B1": "Test 1", "C1": "Test 2", "D1": "Total", "A2": "Ali", "B2": "7", "C2": "9", "D2": "=B2+C2"}, 4, 3, bold=["A1", "B1", "C1", "D1"], lock_all=True),
                 "excel": SHOWF,
                 "explain": ["D2 shows 16, the result.", "The formula bar shows =B2+C2, what is really in D2.", "Show formulas shows what is typed in every cell at once."]},
     "mistakes": [{"wrong": "Typing a cell reference into the cell to move there", "why": "That puts the text into the cell. To move, type the reference in the Name Box.",
                   "right": "Type E8 in the Name Box, then press Enter"}],
     "practice": [
         {"level": "Easy", "title": "Far away cell",
          "task": "<p>Use the Name Box to jump to <strong>E7</strong> and type <strong>Here</strong>.</p>",
          "starter": sheet({}, 5, 8), "solution": sheet({"E7": "Here"}, 5, 8),
          "explain": "<p>Type E7 in the Name Box and press Enter. The cell E7 is selected, ready for you to type.</p>"},
         {"level": "Medium", "title": "Read the formula bar",
          "task": "<p>Click each total in column C. In D2 and D3, type what the formula bar shows for C2 and C3, but leave out the = sign.</p>",
          "starter": sheet({"A1": "Item", "B1": "Cost", "C1": "Total", "A2": "Pens", "B2": "2", "C2": "=B2*3", "A3": "Pads", "B3": "4", "C3": "=B3*2"}, 4, 4, bold=["A1", "B1", "C1"]),
          "solution": sheet({"A1": "Item", "B1": "Cost", "C1": "Total", "A2": "Pens", "B2": "2", "C2": "=B2*3", "D2": "B2*3", "A3": "Pads", "B3": "4", "C3": "=B3*2", "D3": "B3*2"}, 4, 4, bold=["A1", "B1", "C1"]),
          "explain": "<p>C2 shows 6, but it holds the formula =B2*3. If you type the = sign, Excel works the formula out instead of showing it as text.</p>"},
     ],
     "remember": REM[3]},
    {"id": "typing-text-and-numbers", "lesson": "typing-text-and-numbers", "title": "Typing text and numbers",
     "intro": "<p>Click a cell, type, and press Enter. Excel lines up <strong>text</strong> on the left and <strong>numbers</strong> on the right, so you can see which is which.</p>"
              "<p>A number with letters, such as 12 kg, is text to Excel. It cannot be used in sums, so a total that uses it shows the error <strong>#VALUE!</strong>.</p>",
     "steps": ["Click the cell.", "Type the text or number.", "Press Enter to move down, or Tab to move right.",
               "Check numbers line up on the right. If one is on the left, it was typed as text.", "Put units in the heading, like Weight (kg), not in each cell."],
     "images": [img("text-vs-numbers", "Two columns of cells. In the first, the words Cat, Dog and Rabbit line up on the left. In the second, the numbers 4, 12 and 2 line up on the right, except 12 kg, which lines up on the left because it is text")],
     "example": {"title": "Spot the text",
                 "intro": "<p>One height is text. Find it, then type it again as a number and watch the total.</p>",
                 "sheet": sheet({"A1": "Name", "B1": "Height (cm)", "A2": "Ana", "B2": "150", "A3": "Ben", "B3": "162 cm", "A4": "Total", "B4": "=B2+B3"}, 3, 5,
                                open=["B2", "B3"], bold=["A1", "B1", "A4", "B4"], widths={"B": 110}),
                 "excel": ENTER,
                 "explain": ["162 cm lines up on the left: it is text.", "The total shows #VALUE! because it cannot add text.", "Typing just 162 fixes it: the total shows 312."]},
     "mistakes": [{"wrong": "12 kg", "why": "The letters make it text, so it cannot be added up.", "right": "12 (with kg in the heading)"},
                  {"wrong": "1O", "why": "A capital letter O instead of a zero turns the number into text.", "right": "10"}],
     "practice": [
         {"level": "Easy", "title": "Scores",
          "task": "<p>Type <strong>Score</strong> in A1, then the numbers <strong>8</strong>, <strong>5</strong> and <strong>9</strong> in A2, A3 and A4. Check they line up on the right.</p>",
          "starter": sheet({}, 3, 5), "solution": sheet({"A1": "Score", "A2": "8", "A3": "5", "A4": "9"}, 3, 5),
          "explain": "<p>The heading is text, so it lines up on the left. The scores are numbers, so they line up on the right.</p>"},
         {"level": "Medium", "title": "Fix the total",
          "task": "<p>The total in B4 shows #VALUE!. Fix the cell that was typed as text so the total shows <strong>7</strong>.</p>",
          "starter": sheet({"A1": "Day", "B1": "Km", "A2": "Mon", "B2": "3", "A3": "Tue", "B3": "4km", "A4": "Total", "B4": "=B2+B3"}, 3, 5, open=["B3"], bold=["A1", "B1", "A4", "B4"]),
          "solution": sheet({"A1": "Day", "B1": "Km", "A2": "Mon", "B2": "3", "A3": "Tue", "B3": "4", "A4": "Total", "B4": "=B2+B3"}, 3, 5, bold=["A1", "B1", "A4", "B4"]),
          "explain": "<p>4km is text. Typing just 4 makes it a number, and the total becomes 3 + 4 = 7.</p>"},
     ],
     "remember": REM[4]},
    {"id": "editing-and-deleting", "lesson": "editing-and-deleting", "title": "Editing and deleting",
     "intro": "<p>You can type over a cell, edit part of it, cancel what you are typing or clear it. You can also make a column wider so long entries fit.</p>",
     "steps": ["To replace a cell, click it and type.", "To change part of it, press F2 (Mac: Control + U) or double-click it.",
               "Press Enter to keep the change, or Esc to cancel it.", "To clear a cell, click it and press Delete.",
               "To make a column fit its entries, double-click the line on the right of its letter."],
     "images": [img("column-width", "The top of a sheet with column letters A and B. A pointer with two arrows sits on the line between A and B, showing where to drag or double-click to make column A wider")],
     "example": {"title": "Fix and fit",
                 "intro": "<p>Fix the spelling of Jupiter in A3 with F2 or a double-click. Then double-click the line between A and B to fit column A.</p>",
                 "sheet": sheet({"A1": "Planet", "B1": "Moons", "A2": "Saturn (the one with rings)", "B2": "274", "A3": "Jupitr", "B3": "95"}, 3, 4,
                                open=["A2", "A3", "B2", "B3"], bold=["A1", "B1"], widths={"A": 70}),
                 "excel": WIDTH,
                 "explain": ["F2 lets you change one letter without typing the whole word again.", "Double-clicking the column line makes column A as wide as its longest entry."]},
     "mistakes": [{"wrong": "Pressing Space to clear a cell", "why": "A space looks empty, but the cell still holds a space character. It can upset counts later.",
                   "right": "Press Delete"},
                  {"wrong": "Pressing Enter after a typing mistake", "why": "Enter saves the mistake into the cell.", "right": "Press Esc before Enter (or Ctrl + Z after)"}],
     "practice": [
         {"level": "Easy", "title": "Clear the extras",
          "task": "<p>Clear the two cells that say <strong>delete me</strong>.</p>",
          "starter": sheet({"A1": "Keep", "A2": "delete me", "B1": "delete me", "B2": "Keep"}, 3, 3, lock_all=False, open=["A2", "B1"]),
          "solution": sheet({"A1": "Keep", "B2": "Keep"}, 3, 3),
          "explain": "<p>Click each cell and press Delete. On a phone, tap the cell again, clear the text and press Done.</p>"},
         {"level": "Medium", "title": "New times",
          "task": "<p>The film times have changed. Change B2 to <strong>6</strong> and B3 to <strong>8</strong>, and change A3 to <strong>Late show</strong>.</p>",
          "starter": sheet({"A1": "Film", "B1": "Time", "A2": "Early show", "B2": "5", "A3": "Night show", "B3": "7"}, 3, 4, open=["A2", "A3", "B2", "B3"], bold=["A1", "B1"], widths={"A": 110}),
          "solution": sheet({"A1": "Film", "B1": "Time", "A2": "Early show", "B2": "6", "A3": "Late show", "B3": "8"}, 3, 4, bold=["A1", "B1"], widths={"A": 110}),
          "explain": "<p>Typing over a cell replaces everything in it, so you do not need to clear it first.</p>"},
     ],
     "remember": REM[5]},
]


def main():
    data = {"title": "Section 1 Notes: Meet the Spreadsheet",
            "summary": "Detailed notes for Excel Basic Section 1: what a spreadsheet is, cells, rows, columns and cell references, the Excel window, typing text and numbers, and editing cells, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-1.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-1.json", sum(len(c.get("practice", [])) for c in CONCEPTS), "practice tasks")


if __name__ == "__main__":
    main()
