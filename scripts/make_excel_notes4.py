"""Builds content/excel-course/notes-4.json (Excel Basic, Section 4 notes). Run: python3 scripts/make_excel_notes4.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" boxes from make_excel_section4.py.
Every sheet has "fill": true, so the Copy, Paste, Fill down and Fill right buttons are there on phones."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section4 import T, REM, COPY_BOX, HANDLE_BOX, FILL_BOX, F4_BOX, SHOP, SHOP_HEAD, TAX, TAX_HEAD, TAX_W  # noqa: E402

IMG = {
    "copy": img("copy-paste-formula", "The formula =B2*C2 in D2 is copied and pasted into D3. In D3 it has changed to =B3*C3, so it works out the total for row 3"),
    "handle": img("fill-handle", "The selected cell D2 has a small green square at its bottom-right corner. The mouse pointer is a plus sign on the square, and it is dragged down to D5. The formula is copied into D3, D4 and D5"),
    "downright": img("fill-down-and-right", "Two small sheets. On the left, a formula in D2 is filled down to D5. On the right, the total =SUM(B2:B3) in B4 is filled right to C4 and D4, where it becomes =SUM(C2:C3) and =SUM(D2:D3)"),
    "relative": img("relative-references", "The formula =B2*C2 in D2 is filled down. Arrows show it becoming =B3*C3 in D3, =B4*C4 in D4 and =B5*C5 in D5. Each row number goes up by one, the same as the row the formula is in"),
    "nodollar": img("copy-without-dollar", "C2 holds =B2*E2 and shows the right tax. When it is filled down, C3 becomes =B3*E3. E3 is empty, so C3 shows 0. The reference to the tax rate moved when it should have stayed on E2"),
    "absolute": img("absolute-reference", "C2 holds =B2*$E$2. It is filled down to C5. In every row the price reference moves (B3, B4, B5) but $E$2 stays the same, so every row uses the tax rate in E2"),
    "f4": img("f4-key", "In the formula =B2*E2 the reference E2 is selected. Pressing the F4 key once changes it to $E$2. Pressing F4 again gives other choices, so stop at $E$2"),
    "input": img("input-cell", "The tax rate 10% is in E2, the input cell. Arrows go from E2 to the four tax formulas in C2 to C5, which all use $E$2. Change E2 once and all four answers change"),
    "rate": img("exchange-rate", "A book costs 10 dollars. The exchange rate in E2 is 0.8, so the formula =B2*$E$2 shows 8 pounds. Every row uses the same rate in E2"),
}


def terms(*words):
    return [{"term": w, "say": T[w][0]} for w in words]


def sheet(cells, cols=4, rows=5, **kw):
    s = {"cells": cells, "cols": cols, "rows": rows, "fill": True}
    s.update(kw)
    return s


def col(letter, first, last, make):
    """Cells letter+first .. letter+last, each made by make(row)."""
    return {f"{letter}{r}": make(r) for r in range(first, last + 1)}


TAX_OK = {**TAX, **col("C", 2, 5, lambda r: f"=B{r}*$E$2")}
MARKS = {"A1": "Name", "B1": "Test 1", "C1": "Test 2", "D1": "Total", "A2": "Ana", "B2": "6", "C2": "8", "A3": "Ben", "B3": "7", "C3": "5",
         "A4": "Cai", "B4": "9", "C4": "9"}   # 14, 12, 18
FRUIT = {"A1": "Fruit", "B1": "Price", "C1": "Boxes", "D1": "Cost", "A2": "Apples", "B2": "3", "C2": "4", "A3": "Pears", "B3": "2", "C3": "6",
         "A4": "Plums", "B4": "5", "C4": "2", "A5": "Kiwis", "B5": "4", "C5": "3"}   # 12, 12, 10, 12
STEPS = {"B1": "Mon", "C1": "Tue", "D1": "Wed", "A2": "Walk", "B2": "20", "C2": "15", "D2": "30", "A3": "Run", "B3": "10", "C3": "25", "D3": "5", "A4": "Total"}   # 30, 40, 35

CONCEPTS = [
    {"id": "copy-and-paste-a-formula", "lesson": "copy-and-paste-a-formula", "title": "Copy and paste a formula",
     "intro": "<p>When every row needs the same kind of formula, type it once and <strong>copy</strong> it into the other rows. "
              "When you <strong>paste</strong> it, Excel changes the cell references so that each row uses its own cells.</p>"
              "<p>D2 holds =B2*C2. Pasted into D3, it becomes =B3*C3, because it moved down one row.</p>",
     "terms": terms("Copy and paste"),
     "steps": ["Click the cell with the formula.", "Press Ctrl + C to copy it. A moving dotted line appears round it.", "Click the cell where the copy goes.",
               "Press Ctrl + V to paste.", "Click the pasted cell and read the formula bar to check it."],
     "images": [IMG["copy"]],
     "example": {"excel": COPY_BOX, "title": "Paste a total",
                 "intro": "<p>Copy D2 and paste it into D3, D4 and D5. Then click each one and read its formula.</p>",
                 "sheet": sheet({**SHOP, "D2": "=B2*C2"}, bold=SHOP_HEAD, target=["D3", "D4", "D5"]),
                 "explain": ["D2 holds =B2*C2 and shows 10.", "Pasted into D3 it becomes =B3*C3 and shows 3.", "Each copy uses the cells on its own row."]},
     "mistakes": [{"wrong": "Typing =B2*C2 into every row", "why": "Every row then uses row 2, so every total is the same.", "right": "Copy D2 and paste it, so D3 gets =B3*C3"},
                  {"wrong": "Not checking the pasted formula", "why": "A copy can point at the wrong cells if the first formula was wrong.", "right": "Click a pasted cell and read the formula bar"}],
     "practice": [
         {"level": "Easy", "title": "Paste one total", "task": "<p>Copy <strong>D2</strong> and paste it into <strong>D3</strong>. D3 should show <strong>12</strong>.</p>",
          "starter": sheet({**MARKS, "D2": "=B2+C2"}, 4, 4, bold=["A1", "B1", "C1", "D1"]),
          "solution": sheet({**MARKS, "D2": "=B2+C2", "D3": "=B3+C3"}, 4, 4, bold=["A1", "B1", "C1", "D1"]),
          "explain": "<p>D3 holds =B3+C3: 7 + 5 = 12.</p>"},
         {"level": "Medium", "title": "Paste into two rows", "task": "<p>Copy <strong>D2</strong> and paste it into <strong>D3</strong> and <strong>D4</strong>. You should see <strong>12</strong> and <strong>18</strong>.</p>",
          "starter": sheet({**MARKS, "D2": "=B2+C2"}, 4, 4, bold=["A1", "B1", "C1", "D1"]),
          "solution": sheet({**MARKS, "D2": "=B2+C2", "D3": "=B3+C3", "D4": "=B4+C4"}, 4, 4, bold=["A1", "B1", "C1", "D1"]),
          "explain": "<p>D3 holds =B3+C3 and D4 holds =B4+C4. Each total uses its own row.</p>"},
         {"level": "Challenge", "title": "Fix the copied totals", "task": "<p>D3 and D4 both hold =B2+C2, so they show 14. Make each row add up its own marks. You should see <strong>14</strong>, <strong>12</strong> and <strong>18</strong>.</p>",
          "starter": sheet({**MARKS, "D2": "=B2+C2", "D3": "=B2+C2", "D4": "=B2+C2"}, 4, 4, bold=["A1", "B1", "C1", "D1"], open=["D3", "D4"]),
          "solution": sheet({**MARKS, "D2": "=B2+C2", "D3": "=B3+C3", "D4": "=B4+C4"}, 4, 4, bold=["A1", "B1", "C1", "D1"]),
          "explain": "<p>Copy D2 and paste it into D3 and D4. The pasted formulas move to rows 3 and 4.</p>"},
     ],
     "remember": REM[1]},
    {"id": "the-fill-handle", "lesson": "the-fill-handle", "title": "The fill handle, fill down and fill right",
     "intro": "<p>The <strong>fill handle</strong> is the small square at the bottom-right corner of the selected cell. Drag it down or across, "
              "and Excel copies the cell into every cell you drag over.</p>"
              "<p><strong>Fill down</strong> (Ctrl + D) copies the top cell into the cells below. <strong>Fill right</strong> (Ctrl + R) copies the left cell into the cells to its right.</p>",
     "terms": terms("Fill handle", "Fill down", "Fill right"),
     "steps": ["Click the cell with the formula.", "Point at the fill handle until the pointer turns into a thin plus sign.", "Drag down (or across) over the cells to fill, then let go.",
               "Or select the cell and the empty cells next to it, then press Ctrl + D (down) or Ctrl + R (right)."],
     "images": [IMG["handle"], IMG["downright"]],
     "example": {"excel": FILL_BOX, "title": "Fill a column and a row",
                 "intro": "<p>Fill D2 down to D5. On a phone, click D2 and use <strong>Fill down</strong>.</p>",
                 "sheet": sheet({**FRUIT, "D2": "=B2*C2"}, bold=["A1", "B1", "C1", "D1"], target=["D3", "D4", "D5"], widths={"A": 90}),
                 "explain": ["D2 holds =B2*C2.", "Filled down, D3 to D5 hold =B3*C3, =B4*C4 and =B5*C5.", "They show 12, 10 and 12."]},
     "mistakes": [{"wrong": "Dragging the middle of the cell", "why": "That moves the cell instead of copying it.", "right": "Drag the small square at the bottom-right corner"},
                  {"wrong": "Pressing Ctrl + D with only the empty cell selected", "why": "Ctrl + D copies from the top of the selection. With one cell selected, it copies the cell just above.",
                   "right": "Select the formula cell and the empty cells below it, then press Ctrl + D"}],
     "practice": [
         {"level": "Easy", "title": "Fill down", "task": "<p>Fill <strong>D2</strong> down to <strong>D5</strong>. You should see <strong>12</strong>, <strong>12</strong>, <strong>10</strong> and <strong>12</strong>.</p>",
          "starter": sheet({**FRUIT, "D2": "=B2*C2"}, bold=["A1", "B1", "C1", "D1"], widths={"A": 90}),
          "solution": sheet({**FRUIT, **col("D", 2, 5, lambda r: f"=B{r}*C{r}")}, bold=["A1", "B1", "C1", "D1"], widths={"A": 90}),
          "explain": "<p>Each copy uses its own row: =B3*C3, =B4*C4 and =B5*C5.</p>"},
         {"level": "Medium", "title": "Fill right", "task": "<p>B4 adds up Monday's minutes. Fill it right to <strong>D4</strong>. You should see <strong>30</strong>, <strong>40</strong> and <strong>35</strong>.</p>",
          "starter": sheet({**STEPS, "B4": "=SUM(B2:B3)"}, 4, 4, bold=["B1", "C1", "D1", "A4"]),
          "solution": sheet({**STEPS, "B4": "=SUM(B2:B3)", "C4": "=SUM(C2:C3)", "D4": "=SUM(D2:D3)"}, 4, 4, bold=["B1", "C1", "D1", "A4"]),
          "explain": "<p>Filled right, the letters move: =SUM(C2:C3) and =SUM(D2:D3).</p>"},
         {"level": "Challenge", "title": "Type it, then fill", "task": "<p>In <strong>D2</strong>, work out the cost of the apples: price times boxes. Then fill it down to D5.</p>",
          "starter": sheet(FRUIT, bold=["A1", "B1", "C1", "D1"], widths={"A": 90}),
          "solution": sheet({**FRUIT, **col("D", 2, 5, lambda r: f"=B{r}*C{r}")}, bold=["A1", "B1", "C1", "D1"], widths={"A": 90}),
          "explain": "<p>D2 is =B2*C2. After filling, D2 to D5 show 12, 12, 10 and 12.</p>"},
     ],
     "remember": REM[2]},
    {"id": "relative-references", "lesson": "relative-references", "title": "Relative references",
     "intro": "<p>A normal reference such as B2 is a <strong>relative reference</strong>. Excel remembers where B2 is compared to the formula, not the name B2. "
              "So when the formula moves, the reference moves with it.</p>"
              "<p>Copy a formula down one row and the row numbers go up by one. Copy it right one column and the letters move one column.</p>",
     "terms": terms("Relative reference"),
     "steps": ["Copied down one row: B2 becomes B3.", "Copied down two rows: B2 becomes B4.", "Copied right one column: B2 becomes C2.", "A range moves the same way: B2:B5 copied right becomes C2:C5."],
     "images": [IMG["relative"]],
     "example": {"title": "Follow the row numbers",
                 "intro": "<p>Click <strong>Show formulas</strong> and look down column D.</p>",
                 "sheet": sheet({**SHOP, **col("D", 2, 5, lambda r: f"=B{r}*C{r}")}, bold=SHOP_HEAD, lock_all=True),
                 "explain": ["Every formula has the same shape: price times quantity.", "Each one uses the row it is in.", "That is why one formula works for every row."]},
     "mistakes": [{"wrong": "Typing the first formula on the wrong row, then filling it down", "why": "Every copy is one row out too, and the last one may point at an empty row.", "right": "Check the first formula before you fill it"},
                  {"wrong": "Expecting =SUM(B2:B5) to stay the same when you copy it right", "why": "It is relative, so it becomes =SUM(C2:C5).", "right": "That is usually what you want for a total under each column"}],
     "practice": [
         {"level": "Easy", "title": "Copy a range right", "task": "<p>Copy <strong>B4</strong> into <strong>C4</strong>. C4 should show <strong>40</strong>.</p>",
          "starter": sheet({**STEPS, "B4": "=SUM(B2:B3)"}, 4, 4, bold=["B1", "C1", "D1", "A4"]),
          "solution": sheet({**STEPS, "B4": "=SUM(B2:B3)", "C4": "=SUM(C2:C3)"}, 4, 4, bold=["B1", "C1", "D1", "A4"]),
          "explain": "<p>C4 holds =SUM(C2:C3): 15 + 25 = 40.</p>"},
         {"level": "Medium", "title": "Fix the first formula", "task": "<p>D2 holds =B3*C3, one row out, and it was filled down. Fix D2 to D5 so each row uses its own row.</p>",
          "starter": sheet({**FRUIT, **col("D", 2, 5, lambda r: f"=B{r + 1}*C{r + 1}")}, 4, 6, bold=["A1", "B1", "C1", "D1"], open=["D2", "D3", "D4", "D5"], widths={"A": 90}),
          "solution": sheet({**FRUIT, **col("D", 2, 5, lambda r: f"=B{r}*C{r}")}, 4, 6, bold=["A1", "B1", "C1", "D1"], widths={"A": 90}),
          "explain": "<p>Type =B2*C2 in D2 and fill it down. You should see 12, 12, 10 and 12.</p>"},
         {"level": "Challenge", "title": "Points for each team", "task": "<p>A win is worth 3 points and a draw 1 point. In <strong>D2</strong>, work out the points, then fill down to D4.</p>",
          "starter": sheet({"A1": "Team", "B1": "Wins", "C1": "Draws", "D1": "Points", "A2": "Reds", "B2": "5", "C2": "2", "A3": "Blues", "B3": "3", "C3": "4", "A4": "Greens", "B4": "6", "C4": "0"},
                           4, 4, bold=["A1", "B1", "C1", "D1"]),
          "solution": sheet({"A1": "Team", "B1": "Wins", "C1": "Draws", "D1": "Points", "A2": "Reds", "B2": "5", "C2": "2", "A3": "Blues", "B3": "3", "C3": "4", "A4": "Greens", "B4": "6", "C4": "0",
                             **col("D", 2, 4, lambda r: f"=B{r}*3+C{r}")}, 4, 4, bold=["A1", "B1", "C1", "D1"]),
          "explain": "<p>D2 is =B2*3+C2. The teams have 17, 13 and 18 points.</p>"},
     ],
     "remember": REM[3]},
    {"id": "absolute-references", "lesson": "absolute-references", "title": "Absolute references",
     "intro": "<p>Sometimes every row must use the <strong>same</strong> cell, such as a tax rate. A relative reference would move when you copy it, "
              "and point at an empty cell that counts as 0.</p>"
              "<p>Put a <strong>$</strong> before the column letter and before the row number: <strong>$E$2</strong>. This is an <strong>absolute reference</strong>, and it stays the same wherever you copy it. In Excel, <strong>F4</strong> adds the $ signs for you.</p>",
     "terms": terms("Absolute reference", "Dollar sign ($)", "F4"),
     "steps": ["Type the first formula, such as =B2*E2.", "Click on E2 in the formula bar and press F4 (Mac: Command + T). It becomes $E$2.", "Press Enter.",
               "Fill the formula down. B2 moves to B3, B4 and so on, but $E$2 stays the same."],
     "images": [IMG["nodollar"], IMG["absolute"], IMG["f4"]],
     "example": {"excel": F4_BOX, "title": "Tax with $E$2",
                 "intro": "<p>Click C3, C4 and C5 and read each formula. Every row uses $E$2.</p>",
                 "sheet": sheet(TAX_OK, 5, 5, bold=TAX_HEAD, widths=TAX_W, lock_all=True),
                 "explain": ["C2 holds =B2*$E$2.", "In C5 it is =B5*$E$2: the price moved, the tax rate did not.", "The tax is 0.8, 1.2, 0.5 and 0.2."]},
     "mistakes": [{"wrong": "=B2*E2, filled down", "why": "E2 moves to E3, E4 and E5, which are empty, so the tax shows 0.", "right": "=B2*$E$2"},
                  {"wrong": "=$B$2*$E$2, filled down", "why": "The price is locked too, so every row uses the price in B2.", "right": "=B2*$E$2: lock only the cell every row shares"}],
     "practice": [
         {"level": "Easy", "title": "Add the $ signs", "task": "<p>Change <strong>C2</strong> to <strong>=B2*$E$2</strong>, then fill it down to C5. You should see <strong>0.8</strong>, <strong>1.2</strong>, <strong>0.5</strong> and <strong>0.2</strong>.</p>",
          "starter": sheet({**TAX, **col("C", 2, 5, lambda r: f"=B{r}*E{r}")}, 5, 5, bold=TAX_HEAD, widths=TAX_W, open=["C2", "C3", "C4", "C5"]),
          "solution": sheet(TAX_OK, 5, 5, bold=TAX_HEAD, widths=TAX_W),
          "explain": "<p>With $E$2, every row uses the tax rate in E2.</p>"},
         {"level": "Medium", "title": "A bonus for everyone", "task": "<p>The bonus is in E2. In <strong>C2</strong>, add the points and the bonus, then fill down to C4. You should see <strong>13</strong>, <strong>18</strong> and <strong>10</strong>.</p>",
          "starter": sheet({"A1": "Player", "B1": "Points", "C1": "Total", "E1": "Bonus", "E2": "3", "A2": "Ali", "B2": "10", "A3": "Bea", "B3": "15", "A4": "Cai", "B4": "7"}, 5, 4, bold=["A1", "B1", "C1", "E1"]),
          "solution": sheet({"A1": "Player", "B1": "Points", "C1": "Total", "E1": "Bonus", "E2": "3", "A2": "Ali", "B2": "10", "A3": "Bea", "B3": "15", "A4": "Cai", "B4": "7",
                             **col("C", 2, 4, lambda r: f"=B{r}+$E$2")}, 5, 4, bold=["A1", "B1", "C1", "E1"]),
          "explain": "<p>C2 is =B2+$E$2. The $ signs keep every copy on the bonus in E2.</p>"},
         {"level": "Challenge", "title": "Too many $ signs", "task": "<p>C2 holds =$B$2*$E$2, and it was filled down, so every row shows 0.8. Fix C2 to C5 so each row uses its own price.</p>",
          "starter": sheet({**TAX, **col("C", 2, 5, lambda r: "=$B$2*$E$2")}, 5, 5, bold=TAX_HEAD, widths=TAX_W, open=["C2", "C3", "C4", "C5"]),
          "solution": sheet(TAX_OK, 5, 5, bold=TAX_HEAD, widths=TAX_W),
          "explain": "<p>Only the tax rate is shared, so only E2 gets $ signs: =B2*$E$2. The price, B2, must move.</p>"},
     ],
     "remember": REM[4]},
    {"id": "when-to-use-dollar", "lesson": "when-to-use-dollar", "title": "When to use $",
     "intro": "<p>Keep a number that many formulas share, such as a tax rate, an exchange rate or the number of people, in its own <strong>input cell</strong>. "
              "Point every formula at it with $ signs. Then you change one cell and every answer updates.</p>"
              "<p>An <strong>exchange rate</strong> says how much of one currency you get for one unit of another. It changes every day, which is why it belongs in an input cell.</p>",
     "terms": terms("Input cell", "Exchange rate"),
     "steps": ["Ask: does every row need this number? If yes, put it in its own cell.", "Give it a label in the cell next to it or above it, such as Tax rate.",
               "In the first formula, use the input cell with $ signs, such as $E$2.", "Fill the formula down.", "To try another rate, change the input cell only."],
     "images": [IMG["input"], IMG["rate"]],
     "example": {"title": "Change the rate",
                 "intro": "<p>Change the tax rate in <strong>E2</strong> to <strong>20%</strong> and watch every tax change.</p>",
                 "sheet": sheet(TAX_OK, 5, 5, bold=TAX_HEAD, widths=TAX_W, open=["E2"], target=["E2"]),
                 "explain": ["Every formula in column C uses $E$2.", "At 20% the tax is 1.6, 2.4, 1 and 0.4.", "No formula had to be changed."]},
     "mistakes": [{"wrong": "=B2*0.8", "why": "The rate is typed into the formula, so changing the rate means changing every formula.", "right": "=B2*$E$2, with 0.8 in E2"},
                  {"wrong": "Putting the rate in a cell inside the table", "why": "Sorting or filling the table can move it or copy over it.", "right": "Keep the input cell to the side, with a label"}],
     "practice": [
         {"level": "Easy", "title": "What if?", "task": "<p>Change the tax rate in <strong>E2</strong> to <strong>5%</strong>. What does the book's tax become?</p>",
          "starter": sheet(TAX_OK, 5, 5, bold=TAX_HEAD, widths=TAX_W, open=["E2"]),
          "solution": sheet({**TAX_OK, "E2": "5%"}, 5, 5, bold=TAX_HEAD, widths=TAX_W),
          "explain": "<p>The book's tax becomes 0.4, which is 8 \u00d7 0.05. All four taxes change.</p>"},
         {"level": "Medium", "title": "Dollars to pounds", "task": "<p>The exchange rate is in E2. In <strong>C2</strong>, work out the price in pounds, then fill down to C4. You should see <strong>8</strong>, <strong>16</strong> and <strong>40</strong>.</p>",
          "starter": sheet({"A1": "Item", "B1": "Dollars", "C1": "Pounds", "E1": "Rate", "E2": "0.8", "A2": "Book", "B2": "10", "A3": "Game", "B3": "20", "A4": "Shoes", "B4": "50"},
                           5, 4, bold=["A1", "B1", "C1", "E1"], widths={"B": 90, "C": 90}),
          "solution": sheet({"A1": "Item", "B1": "Dollars", "C1": "Pounds", "E1": "Rate", "E2": "0.8", "A2": "Book", "B2": "10", "A3": "Game", "B3": "20", "A4": "Shoes", "B4": "50",
                             **col("C", 2, 4, lambda r: f"=B{r}*$E$2")}, 5, 4, bold=["A1", "B1", "C1", "E1"], widths={"B": 90, "C": 90}),
          "explain": "<p>C2 is =B2*$E$2. Change E2 and every price in pounds changes.</p>"},
         {"level": "Challenge", "title": "Move the rate out", "task": "<p>Every formula in column C has 0.9 typed into it. Put <strong>0.9</strong> in the input cell <strong>E2</strong>, then change C2 to C4 to use it.</p>",
          "starter": sheet({"A1": "Item", "B1": "Dollars", "C1": "Euros", "E1": "Rate", "A2": "Cap", "B2": "10", "A3": "Bag", "B3": "30", "A4": "Watch", "B4": "40",
                            **col("C", 2, 4, lambda r: f"=B{r}*0.9")}, 5, 4, bold=["A1", "B1", "C1", "E1"], open=["C2", "C3", "C4"], widths={"B": 90}),
          "solution": sheet({"A1": "Item", "B1": "Dollars", "C1": "Euros", "E1": "Rate", "E2": "0.9", "A2": "Cap", "B2": "10", "A3": "Bag", "B3": "30", "A4": "Watch", "B4": "40",
                             **col("C", 2, 4, lambda r: f"=B{r}*$E$2")}, 5, 4, bold=["A1", "B1", "C1", "E1"], widths={"B": 90}),
          "explain": "<p>The answers stay 9, 27 and 36, but now a new rate means changing one cell, not three formulas.</p>"},
     ],
     "remember": REM[5]},
]


def main():
    data = {"title": "Section 4 Notes: Copying Formulas",
            "summary": "Detailed notes for Excel Basic Section 4: copy and paste, the fill handle, fill down and fill right, relative references, absolute references with $, and input cells, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-4.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-4.json", sum(len(c.get("practice", [])) for c in CONCEPTS), "practice tasks")


if __name__ == "__main__":
    main()
