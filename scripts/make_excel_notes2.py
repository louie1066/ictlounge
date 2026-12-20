"""Builds content/excel-course/notes-2.json (Excel Basic, Section 2 notes). Run: python3 scripts/make_excel_notes2.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" boxes from make_excel_section2.py."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section2 import T, REM, POINT, RECALC, FIXIT, TYPE_FORMULA  # noqa: E402


def terms(*words):
    return [{"term": w, "say": T[w][0]} for w in words]


def sheet(cells, cols=3, rows=5, **kw):
    s = {"cells": cells, "cols": cols, "rows": rows}
    s.update(kw)
    return s


BIKE = {"A1": "Saved per week", "B1": "6", "A2": "Weeks", "B2": "10", "A3": "Total saved", "B3": "=B1*B2", "A4": "Bike price", "B4": "200", "A5": "Still needed", "B5": "=B4-B3"}

CONCEPTS = [
    {"id": "every-formula-starts-with-equals", "lesson": "every-formula-starts-with-equals", "title": "Every formula starts with =",
     "intro": "<p>A <strong>formula</strong> is a sum that Excel works out for you. To tell Excel you are typing a formula, always start with the equals sign.</p>"
              "<p>The cell then shows the <strong>result</strong>, and the formula bar shows the formula you typed.</p>",
     "terms": terms("Formula", "Result"),
     "steps": ["Click the cell where you want the answer.", "Type = and then your sum, such as 2+3.", "Press Enter. The cell shows the result, 5.",
               "Click the cell again to see the formula, =2+3, in the formula bar."],
     "images": [img("formula-and-result", "A cell showing the result 5 with the formula bar above it showing =2+3, and an arrow from the formula bar to the cell labelled Excel works it out")],
     "example": {"excel": TYPE_FORMULA, "title": "Formulas and results",
                 "intro": "<p>Click each cell and compare the cell with the formula bar.</p>",
                 "sheet": sheet({"A1": "=2+3", "A2": "=10-4", "A3": "=3+3+3"}, 3, 4, lock_all=True),
                 "explain": ["A1 shows 5, but holds =2+3.", "A2 shows 6, but holds =10-4.", "Show formulas shows every formula at once."]},
     "mistakes": [{"wrong": "2+3", "why": "There is no equals sign, so Excel treats it as text and shows 2+3.", "right": "=2+3"},
                  {"wrong": " =2+3 (a space first)", "why": "A space before the = also makes Excel treat the cell as text.", "right": "=2+3"}],
     "practice": [
         {"level": "Easy", "title": "Your first formula", "task": "<p>In <strong>A1</strong>, type a formula that adds 9 and 6.</p>",
          "starter": sheet({}, 3, 3), "solution": sheet({"A1": "=9+6"}, 3, 3),
          "explain": "<p>The formula is =9+6 and the cell shows 15.</p>"},
         {"level": "Medium", "title": "Add the equals sign", "task": "<p>A2 should show <strong>5</strong>, but it shows 12-7. Fix it.</p>",
          "starter": sheet({"A1": "Sums", "A2": "12-7"}, 3, 3, open=["A2"], bold=["A1"]), "solution": sheet({"A1": "Sums", "A2": "=12-7"}, 3, 3, bold=["A1"]),
          "explain": "<p>Without = Excel shows the text. With =12-7 it works out 5.</p>"},
         {"level": "Challenge", "title": "Two ways to 100", "task": "<p>In <strong>A1</strong>, make a formula that adds 60 and 40. In <strong>A2</strong>, make a formula that takes 50 away from 150. Both should show <strong>100</strong>.</p>",
          "starter": sheet({}, 3, 3), "solution": sheet({"A1": "=60+40", "A2": "=150-50"}, 3, 3),
          "explain": "<p>=60+40 and =150-50 both give 100. Different sums can have the same result.</p>"},
     ],
     "remember": REM[1]},
    {"id": "add-subtract-multiply-divide", "lesson": "add-subtract-multiply-divide", "title": "Add, subtract, multiply and divide",
     "intro": "<p>A sign that tells Excel what to do with numbers is an <strong>operator</strong>. Four of them do everyday maths: + - * and /.</p>"
              "<p>Excel does not understand \u00d7 or \u00f7. Use the asterisk * to multiply and the forward slash / to divide.</p>",
     "terms": terms("Operator"),
     "steps": ["Start the formula with =.", "Type the first number, then a sign: + - * or /.", "Type the next number.", "Press Enter to see the result."],
     "images": [img("four-operators", "Four boxes, one for each sign. The plus sign adds and =8+2 shows 10. The minus sign takes away and =8-2 shows 6. The asterisk multiplies and =8*2 shows 16. The forward slash divides and =8/2 shows 4")],
     "example": {"title": "The four signs",
                 "intro": "<p>Click each cell in column B to see its formula.</p>",
                 "sheet": sheet({"A1": "Add", "B1": "=8+2", "A2": "Subtract", "B2": "=8-2", "A3": "Multiply", "B3": "=8*2", "A4": "Divide", "B4": "=8/2"}, 3, 5, lock_all=True, bold=["A1", "A2", "A3", "A4"], widths={"A": 90}),
                 "explain": ["Add is +. Subtract is -.", "Multiply is the asterisk *.", "Divide is the forward slash /."]},
     "mistakes": [{"wrong": "=3x4", "why": "The letter x is not a multiply sign in Excel.", "right": "=3*4"},
                  {"wrong": "=12\u00f74", "why": "Excel does not understand \u00f7.", "right": "=12/4"}],
     "practice": [
         {"level": "Easy", "title": "Times table", "task": "<p>In <strong>A1</strong>, type a formula that multiplies 7 by 8.</p>",
          "starter": sheet({}, 3, 3), "solution": sheet({"A1": "=7*8"}, 3, 3), "explain": "<p>=7*8 shows 56.</p>"},
         {"level": "Medium", "title": "The cinema", "task": "<p>3 tickets cost 8 each. B1 adds the numbers, but it should <strong>multiply</strong> them. Fix it so it shows <strong>24</strong>.</p>",
          "starter": sheet({"A1": "3 tickets at 8", "B1": "=3+8"}, 3, 3, open=["B1"], widths={"A": 130}), "solution": sheet({"A1": "3 tickets at 8", "B1": "=3*8"}, 3, 3, widths={"A": 130}),
          "explain": "<p>3 tickets at 8 each is 3 \u00d7 8, so the formula is =3*8.</p>"},
         {"level": "Challenge", "title": "Sweets", "task": "<p>In <strong>B1</strong>, share 56 sweets between 7 friends. In <strong>B2</strong>, work out 56 sweets and 14 more.</p>",
          "starter": sheet({"A1": "56 shared by 7", "A2": "56 and 14 more"}, 3, 3, widths={"A": 130}), "solution": sheet({"A1": "56 shared by 7", "B1": "=56/7", "A2": "56 and 14 more", "B2": "=56+14"}, 3, 3, widths={"A": 130}),
          "explain": "<p>=56/7 shows 8 and =56+14 shows 70.</p>"},
     ],
     "remember": REM[2]},
    {"id": "use-cell-references", "lesson": "use-cell-references", "title": "Use cell references, not typed numbers",
     "intro": "<p>A formula can use the numbers in other cells by pointing at them with <strong>cell references</strong> such as B2.</p>"
              "<p>That way the answer always matches the numbers in the cells. Change a number and the answer changes too.</p>",
     "steps": ["Type your numbers in cells, with labels beside them.", "Click the cell for the answer and type =.", "Click the first cell, type a sign, then click the next cell.", "Press Enter."],
     "images": [img("typed-vs-reference", "Two formulas side by side. =3+4 uses typed numbers, so when the bus fare changes from 3 to 5 the answer stays 7. =B2+B3 uses cell references, so the answer changes to 9")],
     "example": {"excel": POINT, "title": "A total that follows the numbers",
                 "intro": "<p>Change the bus fare or the lunch price and watch the total.</p>",
                 "sheet": sheet({"A1": "Item", "B1": "Cost", "A2": "Bus", "B2": "3", "A3": "Lunch", "B3": "4", "A4": "Total", "B4": "=B2+B3"}, 3, 5, open=["B2", "B3"], bold=["A1", "B1", "A4", "B4"], target=["B4"]),
                 "explain": ["B4 holds =B2+B3.", "It uses whatever B2 and B3 hold right now.", "You never edit the formula when a price changes."]},
     "mistakes": [{"wrong": "=3+4", "why": "The numbers are typed into the formula, so it stays 7 even if the costs change.", "right": "=B2+B3"},
                  {"wrong": "=B2+B4 (the wrong cell)", "why": "It is easy to type the wrong reference. Clicking the cell is safer.", "right": "=B2+B3"}],
     "practice": [
         {"level": "Easy", "title": "How many children?", "task": "<p>In <strong>B3</strong>, add the boys in B1 and the girls in B2. Use cell references.</p>",
          "starter": sheet({"A1": "Boys", "B1": "11", "A2": "Girls", "B2": "14", "A3": "Everyone"}, 3, 4), "solution": sheet({"A1": "Boys", "B1": "11", "A2": "Girls", "B2": "14", "A3": "Everyone", "B3": "=B1+B2"}, 3, 4),
          "explain": "<p>=B1+B2 shows 25. If a number changes, the total changes too.</p>"},
         {"level": "Medium", "title": "Area of a rectangle", "task": "<p>In <strong>B3</strong>, multiply the width by the height. Use cell references.</p>",
          "starter": sheet({"A1": "Width", "B1": "6", "A2": "Height", "B2": "4", "A3": "Area"}, 3, 4), "solution": sheet({"A1": "Width", "B1": "6", "A2": "Height", "B2": "4", "A3": "Area", "B3": "=B1*B2"}, 3, 4),
          "explain": "<p>=B1*B2 shows 24. Change the width and the area follows.</p>"},
         {"level": "Challenge", "title": "Fix the typed numbers", "task": "<p>The price is now 6. Change <strong>B1</strong> to 6, then rewrite <strong>B3</strong> so it uses cell references. It should show <strong>18</strong>.</p>",
          "starter": sheet({"A1": "Price", "B1": "5", "A2": "Number", "B2": "3", "A3": "Total", "B3": "=5*3"}, 3, 4, open=["B1", "B3"]), "solution": sheet({"A1": "Price", "B1": "6", "A2": "Number", "B2": "3", "A3": "Total", "B3": "=B1*B2"}, 3, 4),
          "explain": "<p>=B1*B2 gives 6 \u00d7 3 = 18, and it will keep working if a number changes again.</p>"},
     ],
     "remember": REM[3]},
    {"id": "order-of-operations-and-brackets", "lesson": "order-of-operations-and-brackets", "title": "Order of operations and brackets",
     "intro": "<p>Excel works out a formula in a set order, the same as maths lessons: brackets, then powers, then * and /, then + and -.</p>"
              "<p>When two signs are on the same step, Excel goes from left to right. Use <strong>brackets</strong> to make Excel do a part first.</p>",
     "terms": terms("Order of operations", "Brackets"),
     "steps": ["Look for brackets. Excel works out what is inside them first.", "Next come powers, such as 2^3.", "Then multiplying and dividing, left to right.", "Last, adding and taking away, left to right."],
     "images": [img("order-of-operations", "Four numbered steps showing the order Excel works in: 1 brackets, 2 powers with the ^ sign, 3 multiply and divide with * and /, 4 add and subtract with + and -. Signs on the same step go left to right")],
     "example": {"title": "Same numbers, different order",
                 "intro": "<p>Click each cell to see its formula.</p>",
                 "sheet": sheet({"A1": "=2+3*4", "A2": "=(2+3)*4", "A3": "=2^3", "A4": "=10-4-3"}, 3, 5, lock_all=True),
                 "explain": ["=2+3*4 shows 14: 3*4 is done first.", "=(2+3)*4 shows 20: the brackets are done first.", "=2^3 shows 8: 2 \u00d7 2 \u00d7 2.", "=10-4-3 shows 3: left to right."]},
     "mistakes": [{"wrong": "=B1+B2/2 (for an average)", "why": "The division is done first, so only B2 is halved.", "right": "=(B1+B2)/2"},
                  {"wrong": "=(B1+B2*2", "why": "Every ( needs a ). Excel will not let you finish the formula.", "right": "=(B1+B2)*2"}],
     "practice": [
         {"level": "Easy", "title": "Eleven and twenty-one", "task": "<p>In <strong>A1</strong>, type <strong>=5+2*3</strong>. In <strong>B1</strong>, type <strong>=(5+2)*3</strong>. Compare the results.</p>",
          "starter": sheet({}, 3, 3), "solution": sheet({"A1": "=5+2*3", "B1": "=(5+2)*3"}, 3, 3),
          "explain": "<p>A1 shows 11 because multiplying comes first. B1 shows 21 because the brackets come first.</p>"},
         {"level": "Medium", "title": "Fix the average", "task": "<p>B4 should show the average of the three scores. It shows 19. Fix it so it shows <strong>9</strong>.</p>",
          "starter": sheet({"A1": "Test 1", "B1": "6", "A2": "Test 2", "B2": "9", "A3": "Test 3", "B3": "12", "A4": "Average", "B4": "=B1+B2+B3/3"}, 3, 5, open=["B4"]),
          "solution": sheet({"A1": "Test 1", "B1": "6", "A2": "Test 2", "B2": "9", "A3": "Test 3", "B3": "12", "A4": "Average", "B4": "=(B1+B2+B3)/3"}, 3, 5),
          "explain": "<p>Brackets make Excel add all three scores first. Then it divides by 3.</p>"},
         {"level": "Challenge", "title": "Shirts and hats", "task": "<p>In <strong>B5</strong>, work out the total cost of the shirts and the hats. Use cell references. Do you need brackets?</p>",
          "starter": sheet({"A1": "Shirt price", "B1": "12", "A2": "Shirts", "B2": "3", "A3": "Hat price", "B3": "7", "A4": "Hats", "B4": "2", "A5": "Total"}, 3, 6),
          "solution": sheet({"A1": "Shirt price", "B1": "12", "A2": "Shirts", "B2": "3", "A3": "Hat price", "B3": "7", "A4": "Hats", "B4": "2", "A5": "Total", "B5": "=B1*B2+B3*B4"}, 3, 6),
          "explain": "<p>=B1*B2+B3*B4 shows 50. You do not need brackets, because both multiplications happen before the adding.</p>"},
     ],
     "remember": REM[4]},
    {"id": "what-if", "lesson": "what-if", "title": "What if? Change a number",
     "intro": "<p>The numbers you type are <strong>inputs</strong>. Formulas use them to work out the answers.</p>"
              "<p>When you change an input, Excel <strong>recalculates</strong> every formula that uses it. That lets you ask \u201cwhat if?\u201d as many times as you like.</p>",
     "terms": terms("Input", "Recalculate"),
     "steps": ["Type your inputs once, with labels.", "Write formulas that use the inputs.", "Change an input and press Enter.", "Look at the answers: they have already updated."],
     "images": [img("inputs-and-answers", "Three boxes in a row joined by arrows: inputs you type (saved each week and weeks), formulas that work out the answers, and results (total saved and still needed). A note says change an input and the results change")],
     "example": {"excel": RECALC, "title": "Saving for a bike",
                 "intro": "<p>Change the amount saved each week, or the number of weeks.</p>",
                 "sheet": sheet(BIKE, 3, 6, open=["B1", "B2", "B4"], bold=["A3", "B3", "A5", "B5"], target=["B3", "B5"], widths={"A": 130}),
                 "explain": ["B1, B2 and B4 are inputs.", "B3 and B5 are formulas.", "When the bike money still needed reaches 0, you can buy the bike."]},
     "mistakes": [{"wrong": "Typing 60 in B3 as the total", "why": "A typed total never changes, so it is soon wrong.", "right": "=B1*B2"},
                  {"wrong": "Editing the formula to test a new number", "why": "Change the input cell instead. The formula stays the same.", "right": "Type the new number in B1"}],
     "practice": [
         {"level": "Easy", "title": "Save more", "task": "<p>Change <strong>B1</strong> to <strong>9</strong> and see what happens to the total saved.</p>",
          "starter": sheet(BIKE, 3, 6, open=["B1"], widths={"A": 130}), "solution": sheet({**BIKE, "B1": "9"}, 3, 6, widths={"A": 130}),
          "explain": "<p>9 \u00d7 10 = 90, so B3 shows 90 and B5 shows 110.</p>"},
         {"level": "Medium", "title": "How many weeks?", "task": "<p>The bike costs 150 and you save 5 a week. Change <strong>B2</strong> until <strong>B5</strong> shows <strong>0</strong>.</p>",
          "starter": sheet({**BIKE, "B1": "5", "B4": "150"}, 3, 6, open=["B2"], widths={"A": 130}), "solution": sheet({**BIKE, "B1": "5", "B2": "30", "B4": "150"}, 3, 6, widths={"A": 130}),
          "explain": "<p>150 \u00f7 5 = 30 weeks.</p>"},
         {"level": "Challenge", "title": "Write the formulas", "task": "<p>Only the inputs are typed. In <strong>B3</strong>, multiply the amount saved each week by the weeks. In <strong>B5</strong>, take the total saved away from the bike price.</p>",
          "starter": sheet({"A1": "Saved per week", "B1": "6", "A2": "Weeks", "B2": "10", "A3": "Total saved", "A4": "Bike price", "B4": "200", "A5": "Still needed"}, 3, 6, widths={"A": 130}),
          "solution": sheet(BIKE, 3, 6, widths={"A": 130}),
          "explain": "<p>B3 is =B1*B2 and B5 is =B4-B3. Now you can ask \u201cwhat if?\u201d by changing B1 or B2.</p>"},
     ],
     "remember": REM[5]},
    {"id": "common-errors", "lesson": "common-errors", "title": "Common errors",
     "intro": "<p>When a formula cannot give an answer, the cell shows an <strong>error value</strong> that starts with #. It is Excel telling you where to look.</p>"
              "<p>A cell can also show the formula itself instead of the result. That means Excel is treating it as text.</p>",
     "terms": terms("Error value", "#DIV/0!", "#VALUE!"),
     "steps": ["Click the cell with the error and read its formula in the formula bar.", "Check each cell the formula uses: is one empty, zero or a word?", "Fix the number, word or formula.", "Press Enter and check the result."],
     "images": [img("error-values", "Two cells that show errors. The first holds =10/0 and shows #DIV/0! because it divides by zero. The second holds =A1*2 where A1 says apples, and shows #VALUE! because it does maths with text")],
     "example": {"excel": FIXIT, "title": "Two errors",
                 "intro": "<p>Click B3 and B5 and read their formulas.</p>",
                 "sheet": sheet({"A1": "Sweets", "B1": "20", "A2": "Friends", "B2": "0", "A3": "Each gets", "B3": "=B1/B2", "A4": "Name", "B4": "apples", "A5": "Double", "B5": "=B4*2"}, 3, 6, lock_all=True, widths={"A": 90}),
                 "explain": ["B3 divides by B2, which is 0, so it shows #DIV/0!.", "B5 multiplies the word apples by 2, so it shows #VALUE!."]},
     "mistakes": [{"wrong": "Leaving a number you divide by empty", "why": "An empty cell counts as zero, so the formula shows #DIV/0!.", "right": "Type the number"},
                  {"wrong": "Typing six instead of 6", "why": "A word is text, not a number, so maths with it shows #VALUE!.", "right": "Type 6"}],
     "practice": [
         {"level": "Easy", "title": "Share the pizza", "task": "<p>B3 shows #DIV/0! because nobody is in B2. There are <strong>4</strong> people. Fix it.</p>",
          "starter": sheet({"A1": "Slices", "B1": "12", "A2": "People", "A3": "Each", "B3": "=B1/B2"}, 3, 4, open=["B2"]), "solution": sheet({"A1": "Slices", "B1": "12", "A2": "People", "B2": "4", "A3": "Each", "B3": "=B1/B2"}, 3, 4),
          "explain": "<p>With 4 in B2, B3 shows 12 \u00f7 4 = 3 slices each.</p>"},
         {"level": "Medium", "title": "Ten packs", "task": "<p>B3 shows #VALUE!. Fix B1 so the total is <strong>80</strong>.</p>",
          "starter": sheet({"A1": "Packs", "B1": "ten", "A2": "Cards in a pack", "B2": "8", "A3": "Total", "B3": "=B1*B2"}, 3, 4, open=["B1"], widths={"A": 130}),
          "solution": sheet({"A1": "Packs", "B1": "10", "A2": "Cards in a pack", "B2": "8", "A3": "Total", "B3": "=B1*B2"}, 3, 4, widths={"A": 130}),
          "explain": "<p>The word ten is text. The number 10 can be used in a sum.</p>"},
         {"level": "Challenge", "title": "A formula that shows as text", "task": "<p>B3 shows its formula instead of <strong>15</strong>. Type the formula again.</p>",
          "starter": sheet({"A1": "Red", "B1": "7", "A2": "Blue", "B2": "8", "A3": "Both", "B3": " =B1+B2"}, 3, 4, open=["B3"]), "solution": sheet({"A1": "Red", "B1": "7", "A2": "Blue", "B2": "8", "A3": "Both", "B3": "=B1+B2"}, 3, 4),
          "explain": "<p>A space before the = made Excel treat the cell as text.</p>"},
     ],
     "remember": REM[6]},
]


def main():
    data = {"title": "Section 2 Notes: Your First Formulas",
            "summary": "Detailed notes for Excel Basic Section 2: formulas, the four operators, cell references, the order of operations and brackets, what-if changes and common errors, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-2.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-2.json", sum(len(c.get("practice", [])) for c in CONCEPTS), "practice tasks")


if __name__ == "__main__":
    main()
