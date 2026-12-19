"""Writes content/python-course-2/notes-5.json: the Section 5 notes page of Python Course 2 (1D Arrays and the Standard Methods).
Edit this script and run it again (python3 scripts/make_python2_notes5.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 32 characters or fewer (practice boxes are narrower than lesson boxes), so they fit a 390px phone screen.
Pseudocode arrays start at index 1 (ARRAY[1:5]); Python lists start at 0. append, sum, max and min are Python only (the explain points say so)."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "notes-5.json"


def img(src, alt, caption=None, height=480):
    out = {"src": f"python-course-2/{src}", "alt": alt, "width": 640, "height": height}
    if caption:
        out["caption"] = caption
    return out


def term(word, say, eg=None, mark=None):
    out = {"term": word, "say": say}
    if eg:
        out["eg"] = eg
    if mark:
        out["mark"] = mark
    return out


def task(level, title, text, starter, solution, pseudo=None, solution_pseudo=None, explain=None):
    out = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution}
    if pseudo:
        out["pseudo"] = pseudo
    if solution_pseudo:
        out["solution_pseudo"] = solution_pseudo
    if explain:
        out["explain"] = explain
    return out


TURN = "# Write the Python here"

concepts = []

# 1. Arrays and indexes ----------------------------------------------------------------------
concepts.append({
    "id": "arrays-and-indexes",
    "lesson": "arrays-and-indexes",
    "title": "Arrays and indexes",
    "intro": "<p>An <strong>array</strong> stores many values under one name, like a row of numbered boxes. In Python it is called a <strong>list</strong>. "
             "Each value is an <strong>element</strong>, and you reach it with its <strong>index</strong>.</p>",
    "terms": [
        term("Array", "A data structure that stores many values of the same type under one name.", eg="steps = [6200, 8100]", mark="steps"),
        term("List", "Python's name for an array. It is written in square brackets, with commas between the values.", eg="[6200, 8100]", mark="["),
        term("Element", "One value stored in an array.", eg="steps[3]", mark="steps[3]"),
        term("Index", "The position number of an element. Python starts at 0.", eg="steps[0]", mark="0"),
        term("ARRAY", "The pseudocode word for declaring an array, its size and its data type.", eg="ARRAY[1:5] OF INTEGER", mark="ARRAY"),
        term("Bounds", "The first and last index of a pseudocode array, such as 1 and 5.", eg="ARRAY[1:5]", mark="1:5"),
        term("IndexError", "The error you get when you ask for an index past the end of a string or list."),
    ],
    "steps": [
        "Make a list with square brackets and commas: <code>steps = [6200, 8100, 4500]</code>.",
        "Get one element with its index in square brackets. <code>steps[0]</code> is the first one.",
        "Python indexes start at 0, so the last index is the length minus 1.",
        "<code>len(steps)</code> tells you how many elements there are.",
        "Change one element by giving it a new value: <code>steps[2] = 5000</code>. The others stay the same.",
        "An index past the end, such as <code>steps[3]</code> here, gives an <strong>IndexError</strong>.",
        "Pseudocode declares an array with its bounds: <code>ARRAY[1:5] OF INTEGER</code>. Its first element is at index 1.",
    ],
    "images": [
        img("array-boxes.svg", "A list called steps drawn as a row of five boxes holding 6200, 8100, 4500, 9300 and 7000. Each box is one element. Under each box is its "
            "index, 0 to 4", "One name, five elements.", height=420),
        img("array-index-0-1.svg", "The same five values with two rows of numbers. Pseudocode numbers them 1 to 5 above the boxes. Python numbers them 0 to 4 below. "
            "The value 4500 is steps[2] in Python and Steps[3] in pseudocode", "Python starts at 0. Exam pseudocode often starts at 1.", height=450),
        img("array-change.svg", "Before: the list holds 6200, 8100, 4500, 9300, 7000. The line steps[2] = 5000 puts 5000 in the box with index 2. After: the list holds "
            "6200, 8100, 5000, 9300, 7000. Only that one box changed", "Only the element at index 2 changes.", height=470),
    ],
    "example": {
        "title": "a step counter",
        "intro": "<p>Click <strong>Try it</strong>. Watch which value each index gives.</p>",
        "code": ["steps = [6200, 8100, 4500]", 'print("First:", steps[0])', 'print("Days:", len(steps))', "last = len(steps) - 1", 'print("Last:", steps[last])',
                 "steps[2] = 5000", "print(steps)"],
        "pseudo": ["DECLARE Steps :", "    ARRAY[1:3] OF INTEGER", "Steps[1] ← 6200", "Steps[2] ← 8100", "Steps[3] ← 4500", 'OUTPUT "First: ", Steps[1]',
                   'OUTPUT "Last: ", Steps[3]', "Steps[3] ← 5000"],
        "explain": [
            "<code>steps[0]</code> is the first element, because Python starts at 0.",
            "The last index is <code>len(steps) - 1</code>, which is 2 here.",
            "In the pseudocode the same three values sit at indexes 1, 2 and 3.",
        ],
    },
    "mistakes": [
        {"wrong": "print(steps[3])",
         "why": "There are 3 elements, so the indexes are 0, 1 and 2. Index 3 gives an IndexError.",
         "right": "print(steps[2])"},
        {"wrong": "last = steps[len(steps)]",
         "why": "The length is one more than the last index, so this is past the end.",
         "right": "last = steps[len(steps) - 1]"},
    ],
    "practice": [
        task("Easy", "Pick the element",
             "<p>Turn this pseudocode into Python with a list. Remember that Python starts at 0. It should output <code>fish</code>.</p>",
             [TURN, ""],
             ['pets = ["cat", "dog",', '        "fish", "frog"]', "print(pets[2])"],
             pseudo=["DECLARE Pets :", "    ARRAY[1:4] OF STRING", 'Pets[1] ← "cat"', 'Pets[2] ← "dog"', 'Pets[3] ← "fish"', 'Pets[4] ← "frog"', "OUTPUT Pets[3]"],
             explain="<p>A long list can go over two lines. Python keeps reading until the closing bracket.</p>"),
        task("Medium", "Change a score",
             "<p>A list holds 5 quiz scores: <code>[7, 9, 4, 8, 6]</code>. The third score was marked wrong and should be 10. Change it, then output "
             "the list and <code>Scores: 5</code>.</p>",
             ["scores = [7, 9, 4, 8, 6]", ""],
             ["scores = [7, 9, 4, 8, 6]", "scores[2] = 10", "print(scores)", 'print("Scores:", len(scores))'],
             solution_pseudo=["DECLARE Scores :", "    ARRAY[1:5] OF INTEGER", "// Scores holds 7, 9, 4, 8, 6", "Scores[3] ← 10", "FOR I ← 1 TO 5",
                              "  OUTPUT Scores[I]", "NEXT I"],
             explain="<p>The third score is at index 2 in Python and index 3 in pseudocode.</p>"),
        task("Challenge", "Pick a position",
             "<p>The list is <code>[12, 30, 45, 18, 27]</code>. Ask for a position from 1 to 5 and output the value there (position 1 is the first). "
             "Any other position outputs <code>No such position</code>. Test it: 1 gives 12, 5 gives 27 and 6 gives the message.</p>",
             ["nums = [12, 30, 45, 18, 27]", ""],
             ["nums = [12, 30, 45, 18, 27]", 'pos = int(input("Position: "))', "if 1 <= pos <= len(nums):", "    print(nums[pos - 1])", "else:",
              '    print("No such position")'],
             solution_pseudo=["INPUT Pos", "IF Pos >= 1 AND Pos <= 5", "  THEN", "    OUTPUT Nums[Pos]", "  ELSE", '    OUTPUT "No such position"', "ENDIF"],
             explain="<p>People count from 1 but Python counts from 0, so the index is <code>pos - 1</code>. Pseudocode arrays start at 1, "
                     "so it can use <code>Pos</code> as it is.</p>"),
    ],
    "remember": [
        "Python list indexes start at <code>0</code>. Exam pseudocode arrays often start at <code>1</code>.",
        "The last index is the length minus 1.",
        "<code>steps[2] = 5000</code> changes one element and leaves the rest alone.",
    ],
})

# 2. Filling and looping ---------------------------------------------------------------------
concepts.append({
    "id": "filling-and-looping",
    "lesson": "filling-and-looping",
    "title": "Filling and looping through arrays",
    "intro": "<p>Most lists are filled while the program runs. Start with an <strong>empty list</strong> and add to the end with <code>append()</code>. "
             "Then a loop can visit every element, either by index or by value.</p>",
    "terms": [
        term("Empty list", "A list with nothing in it yet.", eg="names = []", mark="[]"),
        term("append()", "Adds a value to the end of a list, so the list grows by one.", eg="times.append(8)", mark="append"),
    ],
    "steps": [
        "Start with an empty list: <code>times = []</code>.",
        "<code>times.append(8)</code> puts 8 on the end. Each append makes the list one longer.",
        "To fill it from the user, put <code>input()</code> and <code>append()</code> inside a <code>for</code> loop.",
        "<code>for i in range(len(times)):</code> visits every <strong>index</strong>. Use it when you need the position.",
        "<code>for t in times:</code> visits every <strong>value</strong>. It is shorter when you only need the values.",
        "Pseudocode arrays have a fixed size, so it fills them with <code>FOR I ← 1 TO 3</code> and <code>INPUT Names[I]</code>. There is no append.",
    ],
    "images": [
        img("array-append.svg", "Four steps. times starts as an empty list. times.append(8) gives a list holding 8. append(15) adds 15 on the end, and append(22) adds "
            "22 on the end, so the list grows by one each time", "Each append adds one element to the end.", height=470),
        img("array-loop-index.svg", "A list of bus times 8, 15, 22 and 29 with indexes 0 to 3. len(buses) is 4, so the loop variable i takes the values 0, 1, 2 and 3. "
            "A table shows each i and the value buses[i]: 8, 15, 22 and 29", "range(len(buses)) gives every index.", height=480),
        img("array-fill-input.svg", "Three times round a loop. The user types Ana, then Raj, then Lee. Each name goes on the end of the list, so Ana gets index 0, "
            "Raj index 1 and Lee index 2", "Each input goes on the end of the list.", height=440),
    ],
    "example": {
        "title": "a guest list",
        "intro": "<p>Click <strong>Try it</strong>. Type three names, such as <code>Ana</code>, <code>Raj</code> and <code>Lee</code>.</p>",
        "code": ["names = []", "for i in range(3):", '    name = input("Guest: ")', "    names.append(name)", "for i in range(len(names)):",
                 "    print(i + 1, names[i])"],
        "pseudo": ["DECLARE Names :", "    ARRAY[1:3] OF STRING", "FOR I ← 1 TO 3", '  OUTPUT "Guest: "', "  INPUT Names[I]", "NEXT I", "FOR I ← 1 TO 3",
                   '  OUTPUT I, " ", Names[I]', "NEXT I"],
        "explain": [
            "The list starts empty and grows by one each time round the first loop.",
            "The second loop uses indexes 0, 1 and 2, and prints <code>i + 1</code> so people see 1, 2 and 3.",
            "Pseudocode uses a fixed-size array and puts each input straight into <code>Names[I]</code>.",
        ],
    },
    "mistakes": [
        {"wrong": 'names = []\nnames[0] = "Ana"',
         "why": "The list is empty, so there is no index 0 yet (IndexError). Use append to add a value.",
         "right": 'names = []\nnames.append("Ana")'},
        {"wrong": "for i in range(names):",
         "why": "<code>range()</code> needs a number, not a list (TypeError).",
         "right": "for i in range(len(names)):"},
    ],
    "practice": [
        task("Easy", "Loop by value",
             "<p>Turn this pseudocode into Python with a list. Use <code>for c in colours:</code> to print each colour.</p>",
             [TURN, ""],
             ['colours = ["red", "green",', '           "blue"]', "for c in colours:", "    print(c)"],
             pseudo=["DECLARE Colours :", "    ARRAY[1:3] OF STRING", "// red, green and blue", "FOR I ← 1 TO 3", "  OUTPUT Colours[I]", "NEXT I"]),
        task("Medium", "Five temperatures",
             "<p>Start with an empty list. Ask for 5 temperatures (whole numbers) and append each one. Then output the list. "
             "Test it: 20, 22, 19, 25 and 21 give <code>[20, 22, 19, 25, 21]</code>.</p>",
             ["temps = []", ""],
             ["temps = []", "for i in range(5):", '    t = int(input("Temp: "))', "    temps.append(t)", "print(temps)"],
             solution_pseudo=["DECLARE Temps :", "    ARRAY[1:5] OF INTEGER", "FOR I ← 1 TO 5", "  INPUT Temps[I]", "NEXT I"]),
        task("Challenge", "Numbered list",
             "<p>Ask how many items are on a shopping list. Ask for each item and append it. Then output each item with its number, such as "
             "<code>1. milk</code>. Test it with 2, milk and bread.</p>",
             ["items = []", ""],
             ["items = []", 'n = int(input("How many? "))', "for i in range(n):", '    item = input("Item: ")', "    items.append(item)", "for i in range(len(items)):",
              "    num = i + 1", '    print(f"{num}. {items[i]}")'],
             solution_pseudo=["INPUT N", "FOR I ← 1 TO N", "  INPUT Items[I]", "NEXT I", "FOR I ← 1 TO N", '  OUTPUT I, ". ", Items[I]', "NEXT I"],
             explain="<p>The number typed decides how long the list gets, so the second loop uses <code>len(items)</code>. Pseudocode would declare the array "
                     "big enough first.</p>"),
    ],
    "remember": [
        "<code>append</code> adds a value to the end of a list.",
        "<code>for i in range(len(x))</code> visits every index.",
        "<code>for v in x</code> visits every value.",
    ],
})

# 3. Totalling and counting ------------------------------------------------------------------
concepts.append({
    "id": "totalling-and-counting",
    "lesson": "totalling-and-counting",
    "title": "Totalling and counting",
    "intro": "<p>Two jobs come up in almost every program that uses arrays. <strong>Totalling</strong> adds every value to a running total. "
             "<strong>Counting</strong> adds 1 each time a value matches a rule.</p>",
    "terms": [
        term("Totalling", "Adding each value to a running total, one at a time.", eg="total = total + s", mark="total + s"),
        term("Counting", "Adding 1 to a counter each time something happens.", eg="count = count + 1", mark="+ 1"),
        term("Counter", "A variable that goes up by 1 each time something matches."),
        term("sum()", "A Python routine that adds up every value in a list. Pseudocode has no sum, so it uses a loop.", eg="sum(sales)", mark="sum"),
    ],
    "steps": [
        "Set the total to 0 <strong>before</strong> the loop.",
        "Inside the loop, add each value: <code>total = total + s</code>.",
        "Show the total <strong>after</strong> the loop, when every value has been added.",
        "For counting, set a counter to 0 before the loop.",
        "Inside the loop, test each value. If it matches, add 1: <code>count = count + 1</code>.",
        "Python's <code>sum(sales)</code> gives the total in one step. Exam answers still use the loop, because pseudocode has no sum.",
    ],
    "images": [
        img("array-total-trace.svg", "The sales list 4, 7, 3 and 6. A table follows total: it starts at 0, then becomes 4, 11, 14 and finally 20 as each value is added. "
            "The program shows Total: 20", "The total grows by each value in turn.", height=440),
        img("array-count.svg", "The rule is s is at least 5. The sales 4, 7, 3 and 6 are checked in turn. 7 and 6 pass, so count goes 0, 1, 1, 2. "
            "The program shows Big sales: 2", "The counter only goes up when the rule is true.", height=420),
    ],
    "example": {
        "title": "a cake sale",
        "intro": "<p>Click <strong>Try it</strong>. One loop works out the total and counts the big sales.</p>",
        "code": ["sales = [4, 7, 3, 6]", "total = 0", "count = 0", "for s in sales:", "    total = total + s", "    if s >= 5:", "        count = count + 1",
                 'print("Total:", total)', 'print("Big sales:", count)'],
        "pseudo": ["Total ← 0", "Count ← 0", "FOR I ← 1 TO 4", "  Total ← Total + Sales[I]", "  IF Sales[I] >= 5", "    THEN", "      Count ← Count + 1", "  ENDIF",
                   "NEXT I", 'OUTPUT "Total: ", Total', 'OUTPUT "Big sales: ", Count'],
        "explain": [
            "One loop does both jobs: it adds every value and counts the big ones.",
            "The total adds the value. The counter adds 1.",
            "Both answers are shown after the loop.",
        ],
    },
    "mistakes": [
        {"wrong": "for s in sales:\n    total = 0\n    total = total + s",
         "why": "The total goes back to 0 every time round, so only the last value is kept.",
         "right": "total = 0\nfor s in sales:\n    total = total + s"},
        {"wrong": "    count = count + s",
         "why": "This adds the value, which is totalling. Counting adds 1.",
         "right": "    count = count + 1"},
    ],
    "practice": [
        task("Easy", "Rainfall total",
             "<p>Turn this pseudocode into Python. It should output <code>Total: 28</code>.</p>",
             [TURN, ""],
             ["rain = [3, 0, 12, 5, 8]", "total = 0", "for r in rain:", "    total = total + r", 'print("Total:", total)'],
             pseudo=["DECLARE Rain :", "    ARRAY[1:5] OF INTEGER", "// Rain holds 3, 0, 12, 5, 8", "Total ← 0", "FOR I ← 1 TO 5", "  Total ← Total + Rain[I]",
                     "NEXT I", 'OUTPUT "Total: ", Total']),
        task("Medium", "Count the passes",
             "<p>A pass is 50 or more. Count the passes in <code>[45, 72, 50, 38, 91, 66]</code> and output <code>Passes: 4</code>.</p>",
             ["marks = [45, 72, 50, 38, 91, 66]", ""],
             ["marks = [45, 72, 50, 38, 91, 66]", "count = 0", "for m in marks:", "    if m >= 50:", "        count = count + 1", 'print("Passes:", count)'],
             solution_pseudo=["Count ← 0", "FOR I ← 1 TO 6", "  IF Marks[I] >= 50", "    THEN", "      Count ← Count + 1", "  ENDIF", "NEXT I",
                              'OUTPUT "Passes: ", Count']),
        task("Challenge", "Fill, then total",
             "<p>Ask for 4 prices and append them to a list. Then output the total with 2 decimal places, and how many prices were over $5. "
             "Test it: 2.50, 6, 7.25 and 1 give <code>Total: $16.75</code> and <code>Over $5: 2</code>.</p>",
             ["prices = []", ""],
             ["prices = []", "for i in range(4):", '    p = float(input("Price: "))', "    prices.append(p)", "total = 0", "count = 0", "for p in prices:",
              "    total = total + p", "    if p > 5:", "        count = count + 1", 'print(f"Total: ${total:.2f}")', 'print("Over $5:", count)'],
             solution_pseudo=["Total ← 0", "Count ← 0", "FOR I ← 1 TO 4", "  INPUT Prices[I]", "  Total ← Total + Prices[I]", "  IF Prices[I] > 5", "    THEN",
                              "      Count ← Count + 1", "  ENDIF", "NEXT I", 'OUTPUT "Total: ", Total', 'OUTPUT "Over $5: ", Count'],
             explain="<p>You could use <code>sum(prices)</code> for the total, but the loop does the counting too.</p>"),
    ],
    "remember": [
        "Set the total or counter to <code>0</code> before the loop.",
        "Totalling adds the value. Counting adds <code>1</code>.",
        "Show the answer after the loop, not inside it.",
    ],
})

# 4. Highest and lowest ----------------------------------------------------------------------
concepts.append({
    "id": "maximum-and-minimum",
    "lesson": "maximum-and-minimum",
    "title": "Finding the highest and lowest",
    "intro": "<p>To find the <strong>maximum</strong>, walk along the array and keep the highest value seen so far. The <strong>minimum</strong> works the same way "
             "with the lowest value.</p>",
    "terms": [
        term("Maximum", "The largest value in a set of data.", eg="if t > highest:", mark=">"),
        term("Minimum", "The smallest value in a set of data.", eg="if t < lowest:", mark="<"),
        term("max()", "A Python routine that gives the largest value in a list.", eg="max(temps)", mark="max"),
        term("min()", "A Python routine that gives the smallest value in a list.", eg="min(temps)", mark="min"),
    ],
    "steps": [
        "Start <code>top</code> at the <strong>first</strong> element, <code>temps[0]</code>.",
        "Loop through the values. If a value is bigger than <code>top</code>, it becomes the new <code>top</code>.",
        "For the lowest, use the same code with <code>&lt;</code>.",
        "Do not start at 0. If every value is below 0, the answer would be 0, which is not in the list.",
        "To know <strong>where</strong> the highest value is, keep its index instead.",
        "Python's <code>max()</code> and <code>min()</code> do this in one step. Exam answers use the loop.",
    ],
    "images": [
        img("array-max-walk.svg", "Temperatures 21, 25, 19, 28 and 23. highest starts at the first value, 21. It changes to 25, stays 25 for 19, changes to 28, and stays "
            "28 for 23. The rule is: if t is bigger than highest, highest becomes t", "Keep the highest so far.", height=440),
        img("array-max-min.svg", "Two panels side by side. To find the highest, start from temps[0] and use if t > top. To find the lowest, use the same code with a "
            "less-than sign. For 21, 25, 19, 28, 23 the highest is 28 and the lowest is 19", "The lowest is the same code with &lt;.", height=440),
        img("array-max-start-zero.svg", "Night temperatures -3, -7, -1 and -5. Starting highest at 0 gives the wrong answer 0, because every value is below 0 and 0 is not "
            "in the list. Starting at night[0] gives the right answer, -1", "Start from the first element, not 0.", height=420),
    ],
    "example": {
        "title": "hottest and coldest",
        "intro": "<p>Click <strong>Try it</strong>. One loop finds both the highest and the lowest.</p>",
        "code": ["temps = [21, 25, 19, 28, 23]", "top = temps[0]", "low = temps[0]", "for t in temps:", "    if t > top:", "        top = t", "    if t < low:",
                 "        low = t", 'print("Highest:", top)', 'print("Lowest:", low)'],
        "pseudo": ["Top ← Temps[1]", "Low ← Temps[1]", "FOR I ← 2 TO 5", "  IF Temps[I] > Top", "    THEN", "      Top ← Temps[I]", "  ENDIF", "  IF Temps[I] < Low",
                   "    THEN", "      Low ← Temps[I]", "  ENDIF", "NEXT I", 'OUTPUT "Highest: ", Top', 'OUTPUT "Lowest: ", Low'],
        "explain": [
            "Both start at the first value, so the answer is always a real value from the list.",
            "Only a bigger value changes <code>top</code>. Only a smaller one changes <code>low</code>.",
            "The pseudocode loop starts at 2, because element 1 is already used.",
        ],
    },
    "mistakes": [
        {"wrong": "top = 0",
         "why": "If every value is below 0, the answer stays 0, which is not in the list.",
         "right": "top = temps[0]"},
        {"wrong": "    if t < top:",
         "why": "This keeps the lowest value, not the highest.",
         "right": "    if t > top:"},
    ],
    "practice": [
        task("Easy", "Fastest time",
             "<p>Turn this pseudocode into Python. The lowest time is the fastest. It should output <code>Fastest: 12.4</code>.</p>",
             [TURN, ""],
             ["times = [13.1, 12.8, 12.4, 13.5]", "fast = times[0]", "for t in times:", "    if t < fast:", "        fast = t", 'print("Fastest:", fast)'],
             pseudo=["// 13.1, 12.8, 12.4, 13.5", "Fast ← Times[1]", "FOR I ← 2 TO 4", "  IF Times[I] < Fast", "    THEN", "      Fast ← Times[I]", "  ENDIF",
                     "NEXT I", 'OUTPUT "Fastest: ", Fast']),
        task("Medium", "Cold nights",
             "<p>The list is <code>[-3, -7, -1, -5]</code>. Output the highest and the lowest. Test it: the highest is -1 and the lowest is -7.</p>",
             ["night = [-3, -7, -1, -5]", ""],
             ["night = [-3, -7, -1, -5]", "top = night[0]", "low = night[0]", "for t in night:", "    if t > top:", "        top = t", "    if t < low:",
              "        low = t", 'print("Highest:", top)', 'print("Lowest:", low)'],
             solution_pseudo=["Top ← Night[1]", "Low ← Night[1]", "FOR I ← 2 TO 4", "  IF Night[I] > Top", "    THEN", "      Top ← Night[I]", "  ENDIF",
                              "  IF Night[I] < Low", "    THEN", "      Low ← Night[I]", "  ENDIF", "NEXT I"],
             explain="<p>Starting at 0 would give a highest of 0. Starting at <code>night[0]</code> gives -1.</p>"),
        task("Challenge", "Best day",
             "<p>Ask for the steps walked on 5 days and append them to a list. Output the highest and which day it was (day 1 is the first). "
             "Test it: 6200, 8100, 4500, 9300 and 7000 give <code>Best: 9300</code> and <code>Day: 4</code>.</p>",
             ["steps = []", ""],
             ["steps = []", "for i in range(5):", '    s = int(input("Steps: "))', "    steps.append(s)", "best = 0", "for i in range(len(steps)):",
              "    if steps[i] > steps[best]:", "        best = i", 'print("Best:", steps[best])', 'print("Day:", best + 1)'],
             solution_pseudo=["Best ← 1", "FOR I ← 2 TO 5", "  IF Steps[I] > Steps[Best]", "    THEN", "      Best ← I", "  ENDIF", "NEXT I",
                              'OUTPUT "Best: ", Steps[Best]', 'OUTPUT "Day: ", Best'],
             explain="<p>Keeping the index, not the value, tells you both the value and where it is. Pseudocode indexes start at 1, so <code>Best</code> is "
                     "already the day number.</p>"),
    ],
    "remember": [
        "Start the highest or lowest from the first element, not from 0.",
        "Use <code>&gt;</code> for the highest and <code>&lt;</code> for the lowest.",
        "Keep the index if you need to know where the value is.",
    ],
})

# 5. Averages --------------------------------------------------------------------------------
concepts.append({
    "id": "averages",
    "lesson": "averages",
    "title": "Working out an average",
    "intro": "<p>An <strong>average</strong> is the total divided by how many values there are. Work out the total first, then divide once, after the loop.</p>",
    "terms": [
        term("Average", "The total of the values divided by how many values there are.", eg="total / len(times)", mark="/"),
        term("ROUND", "Rounds a number to a set number of decimal places.", eg="ROUND(3.456, 2)", mark="ROUND"),
        term("ZeroDivisionError", "The error you get when a program divides by 0, for example the average of an empty list.", eg="total / 0", mark="/ 0"),
    ],
    "steps": [
        "Work out the total with a loop (or <code>sum()</code>).",
        "Find how many values there are. For a whole list, that is <code>len()</code>.",
        "Divide <strong>after</strong> the loop: <code>avg = total / len(times)</code>.",
        "<code>round(avg, 1)</code> shows 1 decimal place. Pseudocode uses <code>ROUND(Avg, 1)</code>.",
        "If the list could be empty, check the count is more than 0 before you divide. Dividing by 0 gives a ZeroDivisionError.",
        "For the average of some values only, total and count just those values, then divide that total by that count.",
    ],
    "images": [
        img("array-average.svg", "Four reaction times 310, 280, 295 and 315 are added to make a total of 1200. The total is divided by how many there are, 4, to give "
            "the average 300.0", "Total, then divide by how many.", height=400),
        img("array-divide-zero.svg", "A flowchart. If the length of times is more than 0, work out total divided by length. If not, show No times yet. Without the check, "
            "an empty list causes a ZeroDivisionError", "Check before you divide.", height=420),
    ],
    "example": {
        "title": "reaction times",
        "intro": "<p>Click <strong>Try it</strong>. The loop adds the times, then the program divides once.</p>",
        "code": ["times = [310, 280, 295, 317]", "total = 0", "for t in times:", "    total = total + t", "avg = total / len(times)",
                 'print("Average:", round(avg, 1))'],
        "pseudo": ["Total ← 0", "FOR I ← 1 TO 4", "  Total ← Total + Times[I]", "NEXT I", "Avg ← Total / 4", "Avg ← ROUND(Avg, 1)", 'OUTPUT "Average: ", Avg'],
        "explain": [
            "The loop only adds. The divide happens once, after the loop.",
            "<code>len(times)</code> is 4, so the average is 1202 / 4 = 300.5.",
            "Using <code>len()</code> means the code still works if you add more times.",
        ],
    },
    "mistakes": [
        {"wrong": "for t in times:\n    total = total + t\n    avg = total / 4",
         "why": "The divide is inside the loop, so it works out a wrong average each time round.",
         "right": "for t in times:\n    total = total + t\navg = total / 4"},
        {"wrong": "avg = total / count",
         "why": "If <code>count</code> is 0, this crashes with a ZeroDivisionError.",
         "right": "if count > 0:\n    avg = total / count"},
    ],
    "practice": [
        task("Easy", "Average score",
             "<p>Turn this pseudocode into Python. It should output <code>Average: 8.0</code>.</p>",
             [TURN, ""],
             ["scores = [6, 9, 7, 10]", "total = 0", "for s in scores:", "    total = total + s", 'print("Average:", total / 4)'],
             pseudo=["// Scores holds 6, 9, 7, 10", "Total ← 0", "FOR I ← 1 TO 4", "  Total ← Total + Scores[I]", "NEXT I", 'OUTPUT "Average: ", Total / 4']),
        task("Medium", "Rounded average",
             "<p>Ask for 3 test marks and append them to a list. Output the average rounded to 1 decimal place. "
             "Test it: 70, 65 and 80 give <code>Average: 71.7</code>.</p>",
             ["marks = []", ""],
             ["marks = []", "for i in range(3):", '    m = int(input("Mark: "))', "    marks.append(m)", "avg = sum(marks) / len(marks)",
              'print("Average:", round(avg, 1))'],
             solution_pseudo=["Total ← 0", "FOR I ← 1 TO 3", "  INPUT Marks[I]", "  Total ← Total + Marks[I]", "NEXT I", "Avg ← Total / 3",
                              "Avg ← ROUND(Avg, 1)", 'OUTPUT "Average: ", Avg']),
        task("Challenge", "Average of the passes",
             "<p>Find the average of only the marks that are 50 or more in <code>[45, 72, 50, 38, 91]</code>. If no marks pass, output <code>No passes</code>. "
             "Test it: the answer is <code>Average: 71.0</code>. Then change the list to <code>[20, 30]</code> to see the message.</p>",
             ["marks = [45, 72, 50, 38, 91]", ""],
             ["marks = [45, 72, 50, 38, 91]", "total = 0", "count = 0", "for m in marks:", "    if m >= 50:", "        total = total + m", "        count = count + 1",
              "if count > 0:", "    avg = total / count", '    print("Average:", avg)', "else:", '    print("No passes")'],
             solution_pseudo=["Total ← 0", "Count ← 0", "FOR I ← 1 TO 5", "  IF Marks[I] >= 50", "    THEN", "      Total ← Total + Marks[I]",
                              "      Count ← Count + 1", "  ENDIF", "NEXT I", "IF Count > 0", "  THEN", "    Avg ← Total / Count", '    OUTPUT "Average: ", Avg', "  ELSE",
                              '    OUTPUT "No passes"', "ENDIF"],
             explain="<p>Only the passes are totalled and counted, so divide by <code>count</code>, not by <code>len(marks)</code>.</p>"),
    ],
    "remember": [
        "Average = total divided by how many values.",
        "Check that the count is more than 0 before you divide.",
        "<code>round(avg, 1)</code> shows 1 decimal place.",
    ],
})

# 6. Parallel arrays -------------------------------------------------------------------------
concepts.append({
    "id": "parallel-arrays",
    "lesson": "parallel-arrays",
    "title": "Parallel arrays",
    "intro": "<p><strong>Parallel arrays</strong> are two or more lists where the same index belongs to the same item. <code>names[1]</code> and "
             "<code>jumps[1]</code> are the same person.</p>",
    "terms": [
        term("Parallel arrays", "Two or more arrays where the same index belongs to the same item.", eg="names[1]  jumps[1]", mark="[1]"),
    ],
    "steps": [
        "Make one list for each kind of data, such as names and jumps.",
        "Keep them in the same order, so index 0 is the first person in both lists.",
        "Loop by index with <code>range(len(names))</code>, so you can use the same <code>i</code> in both lists.",
        "To find the winner, find the <strong>index</strong> of the best value first.",
        "Then use that same index in the other list to get the name.",
        "When you add an item, append to <strong>both</strong> lists, so they stay the same length.",
    ],
    "images": [
        img("parallel-arrays.svg", "Two lists lined up. names holds Ava, Ben and Cai. jumps holds 3.4, 4.1 and 3.8. A dashed frame goes round index 1 in both lists: "
            "names[1] is Ben and jumps[1] is 4.1, so they belong to the same person", "The same index means the same person.", height=420),
        img("parallel-winner.svg", "Step 1: look through jumps and find where the biggest value, 4.1, is. It is index 1, so best is 1. Step 2: use the same index in "
            "names. names[1] is Ben, so the winner is Ben", "Find the index first, then use it in the other list.", height=450),
    ],
    "example": {
        "title": "the long jump",
        "intro": "<p>Click <strong>Try it</strong>. The program lists every jump, then names the winner.</p>",
        "code": ['names = ["Ava", "Ben", "Cai"]', "jumps = [3.4, 4.1, 3.8]", "best = 0", "for i in range(len(jumps)):", "    if jumps[i] > jumps[best]:",
                 "        best = i", "for i in range(len(names)):", "    print(names[i], jumps[i])", 'print("Winner:", names[best])'],
        "pseudo": ["Best ← 1", "FOR I ← 2 TO 3", "  IF Jumps[I] > Jumps[Best]", "    THEN", "      Best ← I", "  ENDIF", "NEXT I", 'OUTPUT "Winner: ", Names[Best]'],
        "explain": [
            "The first loop finds the index of the longest jump. It is 1.",
            "<code>names[1]</code> is Ben, so Ben is the winner.",
            "The second loop uses one index for both lists, so each name is printed with its own jump.",
        ],
    },
    "mistakes": [
        {"wrong": 'print("Winner:", jumps[best])',
         "why": "This shows the jump, not the person. Use the index in the names list.",
         "right": 'print("Winner:", names[best])'},
        {"wrong": 'names.append("Dev")',
         "why": "Only one list grew, so the lists are out of step. Dev has no jump.",
         "right": 'names.append("Dev")\njumps.append(3.9)'},
    ],
    "practice": [
        task("Easy", "Name and age",
             "<p>Turn this pseudocode into Python with two lists. It should output <code>Zoe 13</code>, <code>Sam 12</code> and <code>Li 14</code>.</p>",
             [TURN, ""],
             ['names = ["Zoe", "Sam", "Li"]', "ages = [13, 12, 14]", "for i in range(len(names)):", "    print(names[i], ages[i])"],
             pseudo=["// Names: Zoe, Sam, Li", "// Ages: 13, 12, 14", "FOR I ← 1 TO 3", '  OUTPUT Names[I], " ", Ages[I]', "NEXT I"]),
        task("Medium", "Cheapest item",
             "<p><code>items</code> holds pen, ruler and glue. <code>prices</code> holds 1.20, 0.80 and 1.50. Output the name of the cheapest item. "
             "Test it: <code>Cheapest: ruler</code>.</p>",
             ['items = ["pen", "ruler", "glue"]', "prices = [1.20, 0.80, 1.50]", ""],
             ['items = ["pen", "ruler", "glue"]', "prices = [1.20, 0.80, 1.50]", "low = 0", "for i in range(len(prices)):", "    if prices[i] < prices[low]:",
              "        low = i", 'print("Cheapest:", items[low])'],
             solution_pseudo=["Low ← 1", "FOR I ← 2 TO 3", "  IF Prices[I] < Prices[Low]", "    THEN", "      Low ← I", "  ENDIF", "NEXT I",
                              'OUTPUT "Cheapest: ", Items[Low]']),
        task("Challenge", "Team scores",
             "<p>Ask for 3 players: a name, then a score. Append each to its own list. Output each player with their score, then the top scorer. "
             "Test it: Ana 12, Raj 18 and Lee 9 give <code>Top: Raj</code>.</p>",
             ["names = []", "scores = []", ""],
             ["names = []", "scores = []", "for i in range(3):", '    n = input("Name: ")', '    s = int(input("Score: "))', "    names.append(n)", "    scores.append(s)",
              "top = 0", "for i in range(len(scores)):", "    if scores[i] > scores[top]:", "        top = i", "for i in range(len(names)):",
              "    print(names[i], scores[i])", 'print("Top:", names[top])'],
             explain="<p>Both appends happen in the same loop, so the lists always stay in step.</p>"),
    ],
    "remember": [
        "In parallel arrays, the same index means the same item.",
        "Add to both lists together so they stay the same length.",
        "Find the index first, then use it in the other list.",
    ],
})

# 7. Putting it together ---------------------------------------------------------------------
concepts.append({
    "id": "array-program",
    "lesson": "arrays-quiz-and-project",
    "title": "Putting it together: an array program",
    "intro": "<p>Real programs mix these jobs: fill the arrays, then total, count, find the highest and work out an average. The <strong>class grade calculator</strong> "
             "at the end of Section 5 is built this way. Here is a smaller one: a plant growth tracker.</p>",
    "steps": [
        "Plan the parts first: get the data, show each item, then show the results.",
        "Use parallel arrays when each item has more than one piece of data.",
        "Fill the arrays in one loop, with a validation check for each input.",
        "Total, count and find the highest in one more loop.",
        "Divide for the average after the loop, and only if the count is more than 0.",
        "Test it with normal data first, then with boundary and abnormal data.",
    ],
    "images": [
        img("grade-calculator-plan.svg", "A structure diagram for the class grade calculator. It splits into three parts: get the marks (ask for each mark and check it is "
            "0 to 100), show each student (name, mark and the grade from the grade function), and show the class results (average, top student and how many passed). "
            "Names and marks are parallel arrays", "Plan the parts first: get the data, show it, then the results.", height=470),
    ],
    "example": {
        "title": "a plant growth tracker",
        "intro": "<p>Click <strong>Try it</strong>. Type <code>12</code>, then <code>250</code> (too tall), then <code>8</code> and <code>30</code>.</p>",
        "code": ['plants = ["Bean", "Pea", "Corn"]', "cm = []", "for p in plants:", "    print(p)", "    while True:", '        h = int(input("cm: "))',
                 "        if 0 <= h <= 200:", "            break", '        print("0 to 200 only")', "    cm.append(h)", "total = 0", "tall = 0",
                 "for i in range(len(cm)):", "    total = total + cm[i]", "    if cm[i] > cm[tall]:", "        tall = i", "avg = total / len(cm)",
                 'print("Average:", round(avg, 1))', 'print("Tallest:", plants[tall])'],
        "pseudo": ["// Plants holds Bean, Pea, Corn", "Total ← 0", "Tall ← 1", "FOR I ← 1 TO 3", "  REPEAT", "    INPUT H", "  UNTIL H >= 0 AND H <= 200",
                   "  Cm[I] ← H", "  Total ← Total + H", "  IF H > Cm[Tall]", "    THEN", "      Tall ← I", "  ENDIF", "NEXT I", "Avg ← Total / 3",
                   "Avg ← ROUND(Avg, 1)", 'OUTPUT "Average: ", Avg', 'OUTPUT "Tallest: ", Plants[Tall]'],
        "explain": [
            "<code>plants</code> and <code>cm</code> are parallel arrays: <code>cm[2]</code> is the Corn's height.",
            "Each height has a range check, so 250 is rejected and asked again.",
            "One loop does the total and finds the tallest. The average comes after it.",
        ],
    },
    "mistakes": [
        {"wrong": "avg = total / 3",
         "why": "If you add a plant, 3 is wrong. Use the length of the list.",
         "right": "avg = total / len(cm)"},
        {"wrong": 'print("Tallest:", cm[tall])',
         "why": "This shows the height, not the plant.",
         "right": 'print("Tallest:", plants[tall])'},
    ],
    "practice": [
        task("Easy", "Weekly total",
             "<p>Turn this pseudocode into Python. It should output <code>Total: 130</code> and <code>Average: 26.0</code>.</p>",
             [TURN, ""],
             ["mins = [20, 35, 0, 45, 30]", "total = 0", "for m in mins:", "    total = total + m", 'print("Total:", total)', 'print("Average:", total / 5)'],
             pseudo=["// Mins holds 20, 35, 0, 45, 30", "Total ← 0", "FOR I ← 1 TO 5", "  Total ← Total + Mins[I]", "NEXT I", 'OUTPUT "Total: ", Total',
                     'OUTPUT "Average: ", Total / 5']),
        task("Medium", "Above average",
             "<p>For <code>[12, 18, 9, 21]</code>, work out the average, then count how many values are above it. "
             "Test it: <code>Average: 15.0</code> and <code>Above: 2</code>.</p>",
             ["nums = [12, 18, 9, 21]", ""],
             ["nums = [12, 18, 9, 21]", "avg = sum(nums) / len(nums)", "count = 0", "for n in nums:", "    if n > avg:", "        count = count + 1",
              'print("Average:", avg)', 'print("Above:", count)'],
             solution_pseudo=["Total ← 0", "FOR I ← 1 TO 4", "  Total ← Total + Nums[I]", "NEXT I", "Avg ← Total / 4", "Count ← 0", "FOR I ← 1 TO 4",
                              "  IF Nums[I] > Avg", "    THEN", "      Count ← Count + 1", "  ENDIF", "NEXT I", 'OUTPUT "Average: ", Avg', 'OUTPUT "Above: ", Count'],
             explain="<p>You need the average before you can count, so this takes two passes. In Python, <code>sum()</code> does the first one.</p>"),
        task("Challenge", "Sports day",
             "<p>Ask for 3 runners: a name, then a time in seconds. Keep asking for the time until it is 1 to 60. Use parallel arrays. Output the average time "
             "to 1 decimal place and the fastest runner. Test it: Ana 14.2, Raj 0 then 13.5, Lee 15.1 give <code>Average: 14.3</code> and "
             "<code>Fastest: Raj</code>.</p>",
             ["names = []", "times = []", ""],
             ["names = []", "times = []", "for i in range(3):", '    n = input("Name: ")', "    names.append(n)", "    while True:", '        text = input("Time: ")',
              "        t = float(text)", "        if 1 <= t <= 60:", "            break", '        print("1 to 60 only")', "    times.append(t)", "fast = 0",
              "for i in range(len(times)):", "    if times[i] < times[fast]:", "        fast = i", "avg = sum(times) / len(times)", 'print("Average:", round(avg, 1))',
              'print("Fastest:", names[fast])'],
             explain="<p>The check loop sits inside the loop for each runner, so a bad time is asked again before the next runner.</p>"),
    ],
    "remember": [
        "A list of names and a list of marks can be parallel arrays.",
        "Total, count, highest and average can all be done in one loop.",
        "Plan the parts first, then write them one at a time.",
    ],
})

notes = {
    "title": "Section 5 Notes: 1D Arrays and the Standard Methods",
    "summary": "Detailed notes for Section 5 of Python for Real Projects: arrays, elements and indexes, filling and looping through arrays, totalling and counting, "
               "finding the highest and lowest, averages and parallel arrays, with Python beside Cambridge pseudocode and practice tasks.",
    "concepts": concepts,
}


# Line length check: every code and pseudocode line fits a 390px phone (32 characters in a practice box)
def lines_of(c):
    ex = c.get("example", {})
    yield from ex.get("code", []) + ex.get("pseudo", [])
    for t in c.get("practice", []):
        yield from t["starter"] + t["solution"] + t.get("pseudo", []) + t.get("solution_pseudo", [])
    for m in c.get("mistakes", []):
        yield from m["wrong"].split("\n") + m["right"].split("\n")


long = [(c["id"], l) for c in concepts for l in lines_of(c) if len(l) > 32]
for cid, l in long:
    print(f"Too long ({len(l)}) in {cid}: {l}")

OUT.write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(concepts)} concepts)")
