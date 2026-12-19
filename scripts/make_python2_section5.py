"""Writes content/python-course-2/section-5.json: Python Course 2, Section 5 "1D Arrays and the Standard Methods".

Run:  python3 scripts/make_python2_section5.py   (then python3 generate.py)
Edit the lessons here and run it again; do not hand-edit the JSON.
Diagrams come from scripts/make_python2_diagrams.py (array_diagrams).
Rules: correct quiz answer first (generate.py shuffles), True before False, code and pseudocode lines under about 34 characters.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "section-5.json"
AR = "\u2190"   # pseudocode arrow


def img(name, alt, h):
    return {"src": f"python-course-2/{name}.svg", "alt": alt, "width": 640, "height": h}


def has(text):
    return {"type": "output_has", "text": text, "label": f"Shows {text}", "fail": f"The program should show {text}."}


def lacks(text):
    return {"type": "output_lacks", "text": text, "label": f"Does not show {text}", "fail": f"The program should not show {text} here."}


def code_has(pattern, label, fail, n=1):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n > 1:
        c["min"] = n
    return c


def code_lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


def tf(ask, true, explain):
    return {"type": "quiz", "ask": "True or False: " + ask, "options": ["True", "False"], "answer": 0 if true else 1, "explain": explain}


def quiz(ask, options, explain):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain}


def predict(code, options, explain, pseudo=None):
    s = {"type": "quiz", "predict": True, "ask": "Predict what this program shows. Choose your answer, then run it to check.", "code": code}
    if pseudo:
        s["pseudo"] = pseudo
    s.update({"options": options, "answer": 0, "explain": explain})
    return s


def fill(ask, code, extra, explain, pseudo=None):
    s = {"type": "fill", "ask": ask, "code": code}
    if pseudo:
        s["pseudo"] = pseudo
    s.update({"extra": extra, "explain": explain})
    return s


def task(title, html, starter, hint, solution, checks=None, tests=None, inputs=None, image=None, project=False):
    s = {"type": "code", "title": title, "html": html}
    if project:
        s["project"] = True
    if image:
        s["image"] = image
    s["starter"] = starter
    s["hint"] = hint
    if inputs is not None:
        s["inputs"] = inputs
    if checks is not None:
        s["checks"] = checks
    if tests is not None:
        s["tests"] = tests
    s["solution"] = solution
    return s


STEPS = ["steps = [6200, 8100, 4500,", "         9300, 7000]"]

# ---------------------------------------------------------------- Lesson 1
L1 = {
    "id": "arrays-and-indexes",
    "title": "Arrays and Indexes",
    "summary": "Store many values under one name. Read and change each value using its index.",
    "steps": [
        {"type": "learn", "title": "Many values, one name",
         "html": "<p>A step counter records your steps every day. You could make seven variables: <code>mon</code>, <code>tue</code>, <code>wed</code> and so on. That gets messy fast.</p><!--term--><p>Python calls an array a <strong>list</strong>. You write the values inside square brackets, with commas between them.</p>",
         "terms": [{"word": "Array", "say": "A data structure that stores many values of the same type under one name.", "eg": "steps = [6200, 8100]", "mark": "steps"}],
         "code": STEPS + ["print(steps)"],
         "pseudo": ["DECLARE Steps :", "    ARRAY[1:5] OF INTEGER", f"Steps[1] {AR} 6200", f"Steps[2] {AR} 8100", "// and so on"],
         "after": "<ul><li>The program shows the whole list: <code>[6200, 8100, 4500, 9300, 7000]</code>.</li><li>A long list can go over two lines. Python waits for the closing <code>]</code>.</li><li>Exam pseudocode writes the DECLARE line on one line. Here it is split so it fits on a phone.</li><li>A Python list can mix types, but an exam array holds one type only, such as INTEGER.</li></ul>",
         "cheat": [{"code": "steps = [6200, 8100, 4500]", "say": "Make a list with three values."}],
         "image": img("array-boxes", "A list called steps drawn as a row of five boxes holding 6200, 8100, 4500, 9300 and 7000. Each box is one element. Under each box is its index, 0 to 4", 420)},
        {"type": "learn", "title": "Elements and indexes",
         "html": "<p>Each value in the list sits in its own box.</p><!--term--><p>To get one value, write the list name and the index in square brackets.</p><!--term--><p>Python starts counting at 0, so the first element is <code>steps[0]</code>.</p>",
         "terms": [{"word": "Element", "say": "One value stored in an array.", "eg": "steps[3]", "mark": "steps[3]"},
                   {"word": "Index", "say": "The position number of an element. Python starts at 0.", "eg": "steps[0]", "mark": "0"}],
         "code": STEPS + ["print(steps[0])", "print(steps[3])"],
         "pseudo": ["OUTPUT Steps[1]", "OUTPUT Steps[4]"],
         "after": "<ul><li>The program shows <code>6200</code>, then <code>9300</code>.</li><li><code>steps[3]</code> is the fourth element, because counting starts at 0.</li><li>Exam pseudocode arrays usually start at 1, so the same element is <code>Steps[4]</code>.</li></ul>",
         "cheat": [{"code": "steps[0]", "say": "The first element of the list."}],
         "image": img("array-index-0-1", "The same five values with two rows of numbers. Pseudocode numbers them 1 to 5 above the boxes. Python numbers them 0 to 4 below. The value 4500 is steps[2] in Python and Steps[3] in pseudocode", 450)},
        quiz("In Python, what is the index of the first element in a list?", ["0", "1", "-1", "It depends on the list"],
             "Python lists always start at index 0. Exam pseudocode arrays often start at 1."),
        {"type": "learn", "title": "How many elements?",
         "html": "<p><code>len()</code> tells you how many elements a list has. You used it for strings in Section 2. It works the same way for lists.</p><p>The last index is always one less than the length.</p>",
         "code": STEPS + ["print(len(steps))", "last = len(steps) - 1", "print(steps[last])"],
         "after": "<ul><li>The program shows <code>5</code>, then <code>7000</code>.</li><li>The list has 5 elements, so the last index is 4.</li><li><code>steps[5]</code> would give an <code>IndexError</code>, because there is no box with index 5.</li><li>In an exam you are told the size of the array, such as <code>ARRAY[1:5]</code>.</li></ul>",
         "cheat": [{"code": "len(steps)", "say": "How many elements the list has."},
                   {"code": "steps[len(steps) - 1]", "say": "The last element."}]},
        {"type": "learn", "title": "Change one element",
         "html": "<p>You can put a new value into one box. Write the list name, the index and <code>=</code>, like a normal variable.</p><p>The other elements stay the same.</p>",
         "remember": ["Python list indexes start at <code>0</code>. Exam pseudocode arrays often start at <code>1</code>.",
                      "The last index is the length minus 1.",
                      "<code>steps[2] = 5000</code> changes one element and leaves the rest alone."],
         "code": STEPS + ["steps[2] = 5000", "print(steps)"],
         "pseudo": [f"Steps[3] {AR} 5000"],
         "after": "<ul><li>The program shows <code>[6200, 8100, 5000, 9300, 7000]</code>.</li><li>The old value, 4500, is gone.</li></ul>",
         "cheat": [{"code": "steps[2] = 5000", "say": "Put a new value into the element with index 2."}],
         "image": img("array-change", "Before: the list holds 6200, 8100, 4500, 9300, 7000. The line steps[2] = 5000 puts 5000 in the box with index 2. After: the list holds 6200, 8100, 5000, 9300, 7000. Only that one box changed", 470)},
        predict(["marks = [12, 15, 9, 20]", "marks[1] = 18", "print(marks[1] + marks[3])"],
                ["38", "35", "27", "21"],
                "marks[1] becomes 18. marks[3] is the fourth element, 20. So 18 + 20 is 38.",
                pseudo=[f"Marks[2] {AR} 18", "OUTPUT Marks[2] + Marks[4]"]),
        tf("In Cambridge pseudocode, arrays often start at index 1.", True,
           "Exam arrays are often declared like ARRAY[1:5], so the first element is at index 1. Python lists start at 0."),
        fill("Show how many days there are, then change the last day to Thu.",
             ["days = [\"Mon\", \"Tue\", \"Wed\"]", "print([[len]](days))", "days[2] [[=]] \"Thu\"", "print(days)"],
             ["size", "==", "print"],
             "len(days) gives 3. One = puts a new value into days[2]. Two equals signs (==) only compare."),
        task("Spot the bug: the missing box",
             "<p>This program should show <code>Last: 6</code>. But it crashes. Click <strong>Run</strong> and read the error. Then find the bug and fix it.</p>",
             ["scores = [7, 4, 9, 6]", "print(\"Last:\", scores[4])"],
             "The list has 4 elements, so the indexes are 0, 1, 2 and 3. Which index is the last one?",
             ["scores = [7, 4, 9, 6]", "print(\"Last:\", scores[3])"],
             checks=[has("Last 6")]),
        task("Your turn: snack list",
             "<p>Write a program that:</p><ul><li>makes a list called <code>snacks</code> holding <code>\"crisps\"</code>, <code>\"apple\"</code> and <code>\"cookie\"</code>, in that order</li><li>prints the second snack</li><li>changes the first snack to <code>\"banana\"</code></li><li>prints the whole list</li></ul><p>Submit looks for <code>apple</code> and for the list <code>['banana', 'apple', 'cookie']</code>.</p>",
             ["# Snack list", "snacks = []", ""],
             "The second snack has index 1. Change the first one with snacks[0] = \"banana\".",
             ["snacks = [\"crisps\", \"apple\",", "          \"cookie\"]", "print(snacks[1])", "snacks[0] = \"banana\"", "print(snacks)"],
             checks=[has("apple"), has("['banana', 'apple', 'cookie']"),
                     code_has(r"snacks\[0\]\s*=", "Changes snacks[0]", "Change the first snack with snacks[0] = ...")]),
    ]}

# ---------------------------------------------------------------- Lesson 2
BUSES = "buses = [8, 15, 22, 29]"
L2 = {
    "id": "filling-and-looping",
    "title": "Filling and Looping Through Arrays",
    "summary": "Add values with append, fill a list from input, and visit every element with a loop.",
    "steps": [
        {"type": "learn", "title": "Start empty, then append",
         "html": "<p>Often you do not know the values when you write the program. Start with an empty list, <code>[]</code>, and add values as they arrive.</p><p><code>append</code> puts a new value on the end of the list.</p>",
         "code": ["times = []", "times.append(8)", "times.append(15)", "times.append(22)", "print(times)"],
         "pseudo": [f"Times[1] {AR} 8", f"Times[2] {AR} 15", f"Times[3] {AR} 22"],
         "after": "<ul><li>The program shows <code>[8, 15, 22]</code>.</li><li>Exam arrays have a fixed size, so pseudocode puts each value in by its index instead.</li></ul>",
         "cheat": [{"code": "times = []", "say": "Make an empty list."}, {"code": "times.append(8)", "say": "Add 8 to the end of the list."}],
         "image": img("array-append", "Four steps. times starts as an empty list. times.append(8) gives a list holding 8. append(15) adds 15 on the end, and append(22) adds 22 on the end, so the list grows by one each time", 470)},
        {"type": "learn", "title": "Loop through every index",
         "html": "<p>A bus stop has a list of times, in minutes past the hour. To visit every element, loop through every index.</p><p><code>range(len(buses))</code> gives 0, 1, 2 and 3: exactly the indexes of a list with 4 elements.</p>",
         "code": [BUSES, "for i in range(len(buses)):", "    print(i, buses[i])"],
         "pseudo": ["FOR I " + AR + " 1 TO 4", "  OUTPUT I, Buses[I]", "NEXT I"],
         "after": "<ul><li>The program shows <code>0 8</code>, <code>1 15</code>, <code>2 22</code> and <code>3 29</code>.</li><li>Each time round the loop, <code>i</code> is the index and <code>buses[i]</code> is the value.</li><li>The pseudocode loop runs from 1 to 4, because the array starts at 1.</li></ul>",
         "cheat": [{"code": "for i in range(len(buses)):", "say": "Loop through every index of the list."}],
         "image": img("array-loop-index", "A list of bus times 8, 15, 22 and 29 with indexes 0 to 3. len(buses) is 4, so the loop variable i takes the values 0, 1, 2 and 3. A table shows each i and the value buses[i]: 8, 15, 22 and 29", 480)},
        {"type": "learn", "title": "Loop through every value",
         "html": "<p>If you only need the values, not the indexes, there is a shorter loop. <code>for t in buses</code> gives you each value in turn.</p>",
         "code": [BUSES, "for t in buses:", "    print(t, \"minutes past\")"],
         "after": "<ul><li>The program shows <code>8 minutes past</code>, then 15, 22 and 29.</li><li>Use this loop when you do not need the index.</li><li>Exam pseudocode always uses the index loop: <code>FOR I " + AR + " 1 TO 4</code>.</li></ul>",
         "cheat": [{"code": "for t in buses:", "say": "Loop through every value of the list."}]},
        quiz("Which loop gives you the index of each element as well as its value?",
             ["for i in range(len(buses)):", "for t in buses:", "while buses:", "for buses in range(4):"],
             "range(len(buses)) gives every index, so buses[i] gives the value. for t in buses gives the values only."),
        {"type": "learn", "title": "Fill a list from input",
         "html": "<p>Put <code>input</code> and <code>append</code> inside a loop. Each time round, the user types one value and it goes on the end of the list.</p>",
         "remember": ["<code>append</code> adds a value to the end of a list.",
                      "<code>for i in range(len(x))</code> visits every index.",
                      "<code>for v in x</code> visits every value."],
         "code": ["names = []", "for i in range(3):", "    name = input(\"Name: \")", "    names.append(name)", "print(names)"],
         "pseudo": ["FOR I " + AR + " 1 TO 3", "  OUTPUT \"Name: \"", "  INPUT Names[I]", "NEXT I"],
         "after": "<ul><li>Type three names when the program asks. It shows them all in a list at the end.</li><li>To store numbers, use <code>int(input(...))</code> before you append.</li></ul>",
         "cheat": [{"code": "names.append(name)", "say": "Add what the user typed to the list."}],
         "image": img("array-fill-input", "Three times round a loop. The user types Ana, then Raj, then Lee. Each name goes on the end of the list, so Ana gets index 0, Raj index 1 and Lee index 2", 440)},
        predict(["nums = [3, 5, 2]", "for i in range(len(nums)):", "    nums[i] = nums[i] * 10", "print(nums)"],
                ["[30, 50, 20]", "[3, 5, 2]", "[10, 10, 10]", "30, then 50, then 20"],
                "The loop visits each index and changes the value in that box to 10 times bigger. print is after the loop, so the list is shown once."),
        fill("Complete the program that stores three lap times typed by the user.",
             ["laps = []", "for i in [[range]](3):", "    t = int(input(\"Time: \"))", "    laps.[[append]](t)", "print(laps)"],
             ["len", "add", "insert"],
             "range(3) runs the loop three times. append puts each time on the end of laps."),
        task("Spot the bug: the city that goes missing",
             "<p>This program should show all three cities. But <code>Rome</code> never appears. Find the bug and fix it.</p>",
             ["cities = [\"Lima\", \"Oslo\", \"Rome\"]", "for i in range(len(cities) - 1):", "    print(cities[i])"],
             "range(len(cities) - 1) gives 0 and 1 only. range(len(cities)) already stops before the length.",
             ["cities = [\"Lima\", \"Oslo\", \"Rome\"]", "for i in range(len(cities)):", "    print(cities[i])"],
             checks=[has("Lima"), has("Oslo"), has("Rome")]),
        task("Your turn: bus times",
             "<p>Write a program that:</p><ul><li>starts with an empty list called <code>times</code></li><li>asks for 4 bus times with the prompt <code>Time: </code>, and appends each one as a whole number</li><li>then uses a second loop to show each time as <code>Bus at 7</code></li></ul><p>Submit types <code>7</code>, <code>19</code>, <code>31</code> and <code>43</code>.</p>",
             ["# Bus times", "times = []", ""],
             "Use one for loop with range(4) to ask and append. Then use for t in times: to print each time.",
             ["times = []", "for i in range(4):", "    t = int(input(\"Time: \"))", "    times.append(t)", "for t in times:", "    print(\"Bus at\", t)"],
             inputs=["7", "19", "31", "43"],
             checks=[has("Bus at 7"), has("Bus at 19"), has("Bus at 31"), has("Bus at 43"),
                     code_has(r"\.append\(", "Uses append", "Add each time to the list with append."),
                     code_has(r"^\s*for\b", "Uses two loops", "Use one loop to fill the list and a second loop to show it.", n=2)]),
    ]}

# ---------------------------------------------------------------- Lesson 3
SALES = "sales = [4, 7, 3, 6]"
L3 = {
    "id": "totalling-and-counting",
    "title": "Totalling and Counting",
    "summary": "Add up every value in a list, and count the values that match a rule.",
    "steps": [
        {"type": "learn", "title": "Totalling",
         "html": "<p>A school tuck shop records how many drinks it sells each break.</p><!--term--><p>Set the total to 0 before the loop. Inside the loop, add each value. After the loop, show the answer.</p>",
         "terms": [{"word": "Totalling", "say": "Adding each value to a running total, one at a time.", "eg": "total = total + s", "mark": "total + s"}],
         "code": [SALES, "total = 0", "for s in sales:", "    total = total + s", "print(\"Total:\", total)"],
         "pseudo": [f"Total {AR} 0", "FOR I " + AR + " 1 TO 4", f"  Total {AR} Total + Sales[I]", "NEXT I", "OUTPUT \"Total: \", Total"],
         "after": "<ul><li>The program shows <code>Total: 20</code>.</li><li>The table in the picture follows <code>total</code> each time round the loop.</li></ul>",
         "cheat": [{"code": "total = total + s", "say": "Add the next value to the running total."}],
         "image": img("array-total-trace", "The sales list 4, 7, 3 and 6. A table follows total: it starts at 0, then becomes 4, 11, 14 and finally 20 as each value is added. The program shows Total: 20", 440)},
        predict(["cups = [2, 5, 1]", "total = 0", "for c in cups:", "    total = total + c", "    print(total)"],
                ["2, then 7, then 8", "8", "2, then 5, then 1", "8, then 8, then 8"],
                "print is inside the loop, so it runs three times. It shows the running total each time: 2, then 2 + 5 = 7, then 7 + 1 = 8."),
        {"type": "learn", "title": "A Python shortcut: sum",
         "html": "<p>Python has a library routine that adds up a list for you: <code>sum</code>.</p>",
         "code": [SALES, "print(sum(sales))"],
         "after": "<ul><li>The program shows <code>20</code>.</li><li>Exam questions ask you to write the loop yourself, so learn the loop method first.</li></ul>",
         "cheat": [{"code": "sum(sales)", "say": "Add up every value in a list."}]},
        {"type": "learn", "title": "Counting",
         "html": "<p>The shop wants to know how many breaks were busy, with 5 or more drinks sold.</p><!--term--><p>The counter starts at 0. It only goes up when the <code>if</code> test is True.</p>",
         "terms": [{"word": "Counting", "say": "Adding 1 to a counter each time something happens.", "eg": "count = count + 1", "mark": "+ 1"}],
         "remember": ["Set the total or counter to <code>0</code> before the loop.",
                      "Totalling adds the value. Counting adds <code>1</code>.",
                      "Show the answer after the loop, not inside it."],
         "code": [SALES, "count = 0", "for s in sales:", "    if s >= 5:", "        count = count + 1", "print(\"Big sales:\", count)"],
         "pseudo": [f"Count {AR} 0", "FOR I " + AR + " 1 TO 4", "  IF Sales[I] >= 5", "    THEN", f"      Count {AR} Count + 1", "  ENDIF", "NEXT I", "OUTPUT \"Big sales: \", Count"],
         "after": "<ul><li>The program shows <code>Big sales: 2</code>.</li><li>7 and 6 pass the test. 4 and 3 do not.</li></ul>",
         "cheat": [{"code": "count = count + 1", "say": "Add 1 to the counter."}],
         "image": img("array-count", "The rule is s is at least 5. The sales 4, 7, 3 and 6 are checked in turn. 7 and 6 pass, so count goes 0, 1, 1, 2. The program shows Big sales: 2", 420)},
        quiz("Where should the line total = 0 go?", ["Before the loop", "Inside the loop", "After the loop", "It is not needed"],
             "If total = 0 is inside the loop, the total is wiped every time round. Set it once, before the loop starts."),
        tf("Counting adds the value of each element to the counter.", False,
           "That is totalling. Counting adds 1 each time the rule is True."),
        fill("Complete the program that counts the passes (10 or more).",
             ["marks = [12, 18, 9, 15]", "passes = [[0]]", "for m in marks:", "    if m >= 10:", "        passes = passes [[+]] 1", "print(passes)"],
             ["m", "-", "10"],
             "The counter starts at 0 and goes up by 1 for each mark of 10 or more. The program shows 3."),
        task("Spot the bug: the total that forgets",
             "<p>This program should show <code>Total: 20</code>. But it shows <code>Total: 6</code>. Find the bug and fix it.</p>",
             [SALES, "for s in sales:", "    total = 0", "    total = total + s", "print(\"Total:\", total)"],
             "total = 0 runs every time round the loop, so the total is wiped each time. Move it to before the loop.",
             [SALES, "total = 0", "for s in sales:", "    total = total + s", "print(\"Total:\", total)"],
             checks=[has("Total 20"), lacks("Total 6")]),
        task("Your turn: tuck shop report",
             "<p>The list <code>sales</code> is already in the code. Use <strong>one loop</strong> to work out:</p><ul><li>the total of all the sales</li><li>how many sales were <strong>over 5</strong></li></ul><p>Then show <code>Total: </code> and the total, and <code>Over 5: </code> and the count. Do not use <code>sum</code>.</p>",
             ["sales = [3, 8, 5, 12, 2, 9]", "# Work out the total and count", ""],
             "Start total and count at 0. In the loop, add s to total. Then use if s > 5: to add 1 to count.",
             ["sales = [3, 8, 5, 12, 2, 9]", "total = 0", "count = 0", "for s in sales:", "    total = total + s", "    if s > 5:", "        count = count + 1", "print(\"Total:\", total)", "print(\"Over 5:\", count)"],
             checks=[has("Total 39"), has("Over 5 3"),
                     code_has(r"^\s*for\b", "Uses a loop", "Use a for loop to visit every sale."),
                     code_lacks(r"\bsum\s*\(", "Does not use sum", "Work out the total with a loop, not sum().")]),
    ]}

# ---------------------------------------------------------------- Lesson 4
TEMPS = "temps = [21, 25, 19, 28, 23]"
L4 = {
    "id": "maximum-and-minimum",
    "title": "Finding the Highest and Lowest",
    "summary": "Find the largest and smallest values in a list, and where they are.",
    "steps": [
        {"type": "learn", "title": "Keep the highest so far",
         "html": "<p>A weather station records the top temperature each day. Which day was hottest?</p><!--term--><p>Start with the first element as the highest so far. Then look at each value. If it beats the highest so far, it becomes the new highest.</p>",
         "terms": [{"word": "Maximum", "say": "The largest value in a set of data.", "eg": "if t > highest:", "mark": ">"}],
         "code": [TEMPS, "highest = temps[0]", "for t in temps:", "    if t > highest:", "        highest = t", "print(\"Hottest:\", highest)"],
         "pseudo": [f"Highest {AR} Temps[1]", "FOR I " + AR + " 2 TO 5", "  IF Temps[I] > Highest", "    THEN", f"      Highest {AR} Temps[I]", "  ENDIF", "NEXT I", "OUTPUT \"Hottest: \", Highest"],
         "after": "<ul><li>The program shows <code>Hottest: 28</code>.</li><li>The pseudocode loop starts at 2, because element 1 is already the highest so far.</li></ul>",
         "cheat": [{"code": "if t > highest: highest = t", "say": "Keep the biggest value seen so far."}],
         "image": img("array-max-walk", "Temperatures 21, 25, 19, 28 and 23. highest starts at the first value, 21. It changes to 25, stays 25 for 19, changes to 28, and stays 28 for 23. The rule is: if t is bigger than highest, highest becomes t", 440)},
        {"type": "learn", "title": "The lowest works the same way",
         "html": "<p>To find the coldest day, change one thing: the <code>&gt;</code> sign becomes <code>&lt;</code>.</p><!--term--><p>Python also has the shortcuts <code>max(temps)</code> and <code>min(temps)</code>. Exam questions ask you to write the loop.</p>",
         "terms": [{"word": "Minimum", "say": "The smallest value in a set of data.", "eg": "if t < lowest:", "mark": "<"}],
         "code": [TEMPS, "lowest = temps[0]", "for t in temps:", "    if t < lowest:", "        lowest = t", "print(\"Coldest:\", lowest)"],
         "pseudo": [f"Lowest {AR} Temps[1]", "FOR I " + AR + " 2 TO 5", "  IF Temps[I] < Lowest", "    THEN", f"      Lowest {AR} Temps[I]", "  ENDIF", "NEXT I"],
         "after": "<ul><li>The program shows <code>Coldest: 19</code>.</li></ul>",
         "cheat": [{"code": "if t < lowest: lowest = t", "say": "Keep the smallest value seen so far."}, {"code": "max(temps)  min(temps)", "say": "Python shortcuts for the highest and lowest."}],
         "image": img("array-max-min", "Two panels side by side. To find the highest, start from temps[0] and use if t > top. To find the lowest, use the same code with a less-than sign. For 21, 25, 19, 28, 23 the highest is 28 and the lowest is 19", 440)},
        predict(["nums = [4, 9, 2, 7]", "big = nums[0]", "for n in nums:", "    if n > big:", "        big = n", "        print(big)"],
                ["9", "4, then 9", "9, then 7", "4, then 9, then 2, then 7"],
                "print is inside the if, so it only runs when big changes. big starts at 4. Only 9 beats it. 7 does not beat 9, so nothing else is shown."),
        {"type": "learn", "title": "Why start from the first element?",
         "html": "<p>It is tempting to start the highest at 0. Look what happens with night temperatures below zero.</p>",
         "code": ["night = [-3, -7, -1, -5]", "highest = 0", "for t in night:", "    if t > highest:", "        highest = t", "print(highest)"],
         "after": "<ul><li>The program shows <code>0</code>. That is wrong: no night was 0 degrees.</li><li>No value beats 0, so <code>highest</code> never changes.</li><li>Change the second line to <code>highest = night[0]</code> and run it again. Now it shows <code>-1</code>.</li></ul>",
         "cheat": [{"code": "highest = night[0]", "say": "Start from the first element, never from 0."}],
         "image": img("array-max-start-zero", "Night temperatures -3, -7, -1 and -5. Starting highest at 0 gives the wrong answer 0, because every value is below 0 and 0 is not in the list. Starting at night[0] gives the right answer, -1", 420)},
        {"type": "learn", "title": "Which day? Keep the position",
         "html": "<p>Sometimes you need to know <strong>where</strong> the highest value is, not just what it is. Keep the index of the best element instead of its value.</p>",
         "remember": ["Start the highest or lowest from the first element, not from 0.",
                      "Use <code>&gt;</code> for the highest and <code>&lt;</code> for the lowest.",
                      "Keep the index if you need to know where the value is."],
         "code": [TEMPS, "pos = 0", "for i in range(len(temps)):", "    if temps[i] > temps[pos]:", "        pos = i", "print(\"Day\", pos + 1, temps[pos])"],
         "after": "<ul><li>The program shows <code>Day 4 28</code>.</li><li><code>pos</code> is the index, 3. People count days from 1, so the program shows <code>pos + 1</code>.</li></ul>",
         "cheat": [{"code": "if temps[i] > temps[pos]: pos = i", "say": "Keep the index of the biggest value."}]},
        quiz("Why should highest start as temps[0] and not as 0?",
             ["So it still works when every value is below 0", "Because 0 is not a number", "So the loop runs faster", "Because lists cannot hold 0"],
             "If every value is negative, none of them beats 0, and the answer is wrong. temps[0] is always a real value from the list."),
        fill("Complete the program that finds the fastest (lowest) lap time.",
             ["times = [52, 47, 58, 45]", "best = times[0]", "for t in times:", "    if t [[<]] best:", "        best = [[t]]", "print(\"Fastest:\", best)"],
             [">", "times", "0"],
             "The fastest time is the lowest, so use <. When t is lower, it becomes the new best. The program shows Fastest: 45."),
        task("Spot the bug: the free price",
             "<p>This program should show <code>Cheapest: 8</code>. But it shows <code>Cheapest: 0</code>. Find the bug and fix it.</p>",
             ["prices = [12, 8, 15, 10]", "lowest = 0", "for p in prices:", "    if p < lowest:", "        lowest = p", "print(\"Cheapest:\", lowest)"],
             "No price is below 0, so lowest never changes. Where should lowest start?",
             ["prices = [12, 8, 15, 10]", "lowest = prices[0]", "for p in prices:", "    if p < lowest:", "        lowest = p", "print(\"Cheapest:\", lowest)"],
             checks=[has("Cheapest 8"), lacks("Cheapest 0")]),
        task("Your turn: rainfall",
             "<p>The list <code>rain</code> holds the rainfall in mm for 7 days. Use loops (not <code>max</code> or <code>min</code>) to show:</p><ul><li><code>Wettest: </code> and the highest value</li><li><code>Driest: </code> and the lowest value</li><li><code>Wettest day: </code> and the day number of the highest value, counting days from 1</li></ul>",
             ["rain = [12, 0, 7, 25, 3, 18, 9]", "# Find the wettest and driest", ""],
             "Keep pos, the index of the highest. Start it at 0 and use if rain[i] > rain[pos]: pos = i. The day number is pos + 1.",
             ["rain = [12, 0, 7, 25, 3, 18, 9]", "pos = 0", "low = rain[0]", "for i in range(len(rain)):", "    if rain[i] > rain[pos]:", "        pos = i", "    if rain[i] < low:", "        low = rain[i]", "print(\"Wettest:\", rain[pos])", "print(\"Driest:\", low)", "print(\"Wettest day:\", pos + 1)"],
             checks=[has("Wettest 25"), has("Driest 0"), has("Wettest day 4"),
                     code_lacks(r"\b(max|min)\s*\(", "Does not use max or min", "Find the values with a loop, not max() or min().")]),
    ]}

# ---------------------------------------------------------------- Lesson 5
L5 = {
    "id": "averages",
    "title": "Working Out an Average",
    "summary": "Work out the average of a list, round it, and make sure the program never divides by zero.",
    "steps": [
        {"type": "learn", "title": "Total, then divide",
         "html": "<p>A reaction game measures how fast you click, in milliseconds. One try can be lucky, so the game shows your average.</p><!--term--><p>First total the values with a loop. Then divide by how many values there are.</p>",
         "terms": [{"word": "Average", "say": "The total of the values divided by how many values there are.", "eg": "total / len(times)", "mark": "/"}],
         "code": ["times = [310, 280, 295, 315]", "total = 0", "for t in times:", "    total = total + t", "average = total / len(times)", "print(\"Average:\", average)"],
         "pseudo": [f"Total {AR} 0", "FOR I " + AR + " 1 TO 4", f"  Total {AR} Total + Times[I]", "NEXT I", f"Average {AR} Total / 4", "OUTPUT \"Average: \", Average"],
         "after": "<ul><li>The program shows <code>Average: 300.0</code>.</li><li><code>/</code> always gives a decimal answer, so Python shows <code>.0</code>.</li><li>Use <code>len(times)</code>, not 4. Then the code still works if the list gets longer.</li></ul>",
         "cheat": [{"code": "average = total / len(times)", "say": "The total divided by how many values."}],
         "image": img("array-average", "Four reaction times 310, 280, 295 and 315 are added to make a total of 1200. The total is divided by how many there are, 4, to give the average 300.0", 400)},
        predict(["scores = [6, 8, 7]", "print(sum(scores) / len(scores))"],
                ["7.0", "7", "21", "3"],
                "sum(scores) is 21 and len(scores) is 3. 21 / 3 is 7.0. The / sign always gives a decimal."),
        {"type": "learn", "title": "Round the answer",
         "html": "<p>Many averages have lots of decimal places. <code>round(value, 1)</code> keeps 1 decimal place. You met <code>round</code> in Section 1.</p>",
         "code": ["times = [12, 15, 14]", "avg = sum(times) / len(times)", "print(avg)", "print(round(avg, 1))"],
         "pseudo": [f"Avg {AR} ROUND(Avg, 1)"],
         "after": "<ul><li>The program shows <code>13.666666666666666</code>, then <code>13.7</code>.</li><li>Round when you show the answer. Keep the full value for any more working out.</li></ul>",
         "cheat": [{"code": "round(avg, 1)", "say": "Round to 1 decimal place."}]},
        {"type": "learn", "title": "Never divide by zero",
         "html": "<p>What if no one has played yet? The list is empty, so <code>len(times)</code> is 0. Dividing by 0 crashes the program with a <code>ZeroDivisionError</code>.</p><p>Check that the list has something in it first.</p>",
         "remember": ["Average = total divided by how many values.",
                      "Check that the count is more than 0 before you divide.",
                      "<code>round(avg, 1)</code> shows 1 decimal place."],
         "code": ["times = []", "if len(times) > 0:", "    print(sum(times) / len(times))", "else:", "    print(\"No times yet\")"],
         "pseudo": ["IF Count > 0", "  THEN", "    OUTPUT Total / Count", "  ELSE", "    OUTPUT \"No times yet\"", "ENDIF"],
         "after": "<ul><li>The program shows <code>No times yet</code>.</li><li>Put some numbers in the list and run it again.</li></ul>",
         "cheat": [{"code": "if len(times) > 0:", "say": "Only divide when the list is not empty."}],
         "image": img("array-divide-zero", "A flowchart. If the length of times is more than 0, work out total divided by length. If not, show No times yet. Without the check, an empty list causes a ZeroDivisionError", 420)},
        {"type": "learn", "title": "Average of some values only",
         "html": "<p>Sometimes you only want the average of the values that pass a test. Use totalling <strong>and</strong> counting in the same loop. Then divide the total by the count.</p>",
         "code": ["marks = [14, 6, 18, 10]", "total = 0", "count = 0", "for m in marks:", "    if m >= 10:", "        total = total + m", "        count = count + 1", "print(total / count)"],
         "after": "<ul><li>Only 14, 18 and 10 pass. Their total is 42 and the count is 3.</li><li>The program shows <code>14.0</code>.</li><li>Do not use <code>len(marks)</code> here. That counts the 6 as well.</li></ul>",
         "cheat": [{"code": "total / count", "say": "Average of only the values you counted."}]},
        quiz("A program works out total / len(times). When does it crash?",
             ["When the list is empty", "When the total is 0", "When a time is negative", "When the list has one value"],
             "An empty list has length 0, and you cannot divide by 0. A total of 0 is fine: 0 divided by a number is 0."),
        tf("The average of [2, 4, 9] is 5.0.", True,
           "The total is 2 + 4 + 9, which is 15. There are 3 values. 15 / 3 is 5.0."),
        fill("Complete the program that shows the average height to 1 decimal place.",
             ["heights = [150, 162, 148]", "total = [[sum]](heights)", "avg = total [[/]] len(heights)", "print(round(avg, 1))"],
             ["len", "//", "max"],
             "sum adds up the heights to 460. / divides by 3 to give 153.333..., and round shows 153.3. // would cut off the decimals."),
        task("Spot the bug: the wrong count",
             "<p>This program should show <code>Average: 43.0</code>. But the answer is far too big. Find the bug and fix it.</p>",
             ["laps = [40, 44, 42, 46]", "total = 0", "for t in laps:", "    total = total + t", "print(\"Average:\", total / 3)"],
             "How many laps are in the list? Use len(laps) so the code is always right.",
             ["laps = [40, 44, 42, 46]", "total = 0", "for t in laps:", "    total = total + t", "avg = total / len(laps)", "print(\"Average:\", avg)"],
             checks=[has("Average 43.0")]),
        task("Your turn: reaction game",
             "<p>Write a program that:</p><ul><li>asks for 3 reaction times with the prompt <code>Time: </code> and stores them in a list</li><li>shows <code>Average: </code> and the average, rounded to 1 decimal place</li><li>shows <code>Best: </code> and the fastest (lowest) time</li></ul><p>Submit runs two tests. Read the table to see the times it types.</p>",
             ["# Reaction game", "times = []", ""],
             "Fill the list with a loop and append. Then total it, divide by len(times) and round to 1 place. Find the lowest with a second loop, starting from times[0].",
             ["times = []", "for i in range(3):", "    t = int(input(\"Time: \"))", "    times.append(t)", "total = 0", "best = times[0]", "for t in times:", "    total = total + t", "    if t < best:", "        best = t", "avg = total / len(times)", "print(\"Average:\", round(avg, 1))", "print(\"Best:\", best)"],
             tests=[{"name": "Three times", "kind": "normal", "inputs": ["300", "280", "310"], "checks": [has("Average 296.7"), has("Best 280")]},
                    {"name": "Fast player", "kind": "normal", "inputs": ["250", "262", "241"], "checks": [has("Average 251.0"), has("Best 241")]}]),
    ]}

# ---------------------------------------------------------------- Lesson 6
NAMES = "names = [\"Ava\", \"Ben\", \"Cai\"]"
JUMPS = "jumps = [3.4, 4.1, 3.8]"
L6 = {
    "id": "parallel-arrays",
    "title": "Parallel Arrays",
    "summary": "Keep related data in two lists that share an index, such as names and scores.",
    "steps": [
        {"type": "learn", "title": "Two lists, one index",
         "html": "<p>At sports day, each student does a long jump. You need to store the names <strong>and</strong> the distances, in metres.</p><!--term--><p>Exam questions often use parallel arrays, so this is worth learning well.</p>",
         "terms": [{"word": "Parallel arrays", "say": "Two or more arrays where the same index belongs to the same item.", "eg": "names[1]  jumps[1]", "mark": "[1]"}],
         "code": [NAMES, JUMPS, "for i in range(len(names)):", "    print(names[i], jumps[i])"],
         "pseudo": ["FOR I " + AR + " 1 TO 3", "  OUTPUT Names[I], Jumps[I]", "NEXT I"],
         "after": "<ul><li>The program shows <code>Ava 3.4</code>, <code>Ben 4.1</code> and <code>Cai 3.8</code>.</li><li>One index, <code>i</code>, picks the same student from both lists.</li></ul>",
         "cheat": [{"code": "names[i], jumps[i]", "say": "Use the same index to get matching values."}],
         "image": img("parallel-arrays", "Two lists lined up. names holds Ava, Ben and Cai. jumps holds 3.4, 4.1 and 3.8. A dashed frame goes round index 1 in both lists: names[1] is Ben and jumps[1] is 4.1, so they belong to the same person", 420)},
        predict(["pets = [\"cat\", \"dog\", \"fish\"]", "ages = [4, 7, 1]", "print(pets[1], ages[1])"],
                ["dog 7", "cat 4", "dog 4", "fish 1"],
                "Index 1 is the second element in both lists: dog in pets and 7 in ages."),
        {"type": "learn", "title": "Find the winner's name",
         "html": "<p>Who jumped furthest? First find the <strong>index</strong> of the biggest jump, as in Lesson 4. Then use that index in the names list.</p>",
         "code": [NAMES, JUMPS, "best = 0", "for i in range(len(jumps)):", "    if jumps[i] > jumps[best]:", "        best = i", "print(\"Winner:\", names[best])"],
         "pseudo": [f"Best {AR} 1", "FOR I " + AR + " 2 TO 3", "  IF Jumps[I] > Jumps[Best]", "    THEN", f"      Best {AR} I", "  ENDIF", "NEXT I", "OUTPUT \"Winner: \", Names[Best]"],
         "after": "<ul><li>The program shows <code>Winner: Ben</code>.</li><li><code>best</code> is an index, 1, not a distance.</li></ul>",
         "cheat": [{"code": "names[best]", "say": "Look up the name at the winning index."}],
         "image": img("parallel-winner", "Step 1: look through jumps and find where the biggest value, 4.1, is. It is index 1, so best is 1. Step 2: use the same index in names. names[1] is Ben, so the winner is Ben", 450)},
        {"type": "learn", "title": "Keep the lists in step",
         "html": "<p>Parallel arrays only work if they stay lined up. When you add a student, add their jump too. When you change one, change the other at the same index.</p>",
         "remember": ["In parallel arrays, the same index means the same item.",
                      "Add to both lists together so they stay the same length.",
                      "Find the index first, then use it in the other list."],
         "code": [NAMES, JUMPS, "names.append(\"Dee\")", "jumps.append(3.9)", "print(len(names), len(jumps))"],
         "pseudo": ["DECLARE Names :", "    ARRAY[1:4] OF STRING", "DECLARE Jumps :", "    ARRAY[1:4] OF REAL"],
         "after": "<ul><li>The program shows <code>4 4</code>. Both lists are the same length, so they still line up.</li><li>In pseudocode, declare both arrays with the same size.</li></ul>",
         "cheat": [{"code": "names.append(\"Dee\")  jumps.append(3.9)", "say": "Add to both lists so they stay lined up."}]},
        quiz("names[2] is \"Cai\". Which value is Cai's jump?", ["jumps[2]", "jumps[3]", "jumps[1]", "names[3]"],
             "In parallel arrays, the same index belongs to the same person. Cai is index 2, so Cai's jump is jumps[2]."),
        tf("In parallel arrays, the values for one item share the same index.", True,
           "That is what makes them parallel. names[0] and jumps[0] belong to the same student."),
        fill("Complete the program that shows the most played song.",
             ["songs = [\"Rise\", \"Glow\", \"Drift\"]", "plays = [120, 340, 95]", "top = 0", "for i in range(len(plays)):", "    if plays[i] > plays[top]:", "        top = [[i]]", "print(\"Top song:\", [[songs]][top])"],
             ["plays", "top", "0"],
             "top keeps the index of the most plays, which ends as 1. songs[1] is Glow, so the program shows Top song: Glow."),
        task("Spot the bug: the jump that is out of step",
             "<p>This program should show each name with its jump: <code>Ava 3.4</code>, <code>Ben 4.1</code>, <code>Cai 3.8</code>. But the pairs are wrong and it crashes. Find the bug and fix it.</p>",
             [NAMES, JUMPS, "for i in range(len(names)):", "    print(names[i], jumps[i + 1])"],
             "Both lists must use the same index. jumps[i + 1] is one box ahead of names[i].",
             [NAMES, JUMPS, "for i in range(len(names)):", "    print(names[i], jumps[i])"],
             checks=[has("Ava 3.4"), has("Ben 4.1"), has("Cai 3.8")]),
        task("Your turn: stationery stock",
             "<p>A school shop has two parallel arrays: <code>items</code> and <code>stock</code>. Write a loop that shows each item with its stock, for example <code>pen 14</code>.</p><p>Then, for every item with <strong>less than 5</strong> in stock, show <code>Restock: </code> and the item name.</p>",
             ["items = [\"pen\", \"ruler\", \"glue\",", "         \"tape\"]", "stock = [14, 3, 0, 8]", "# Show stock, then what to restock", ""],
             "Loop with for i in range(len(items)):. Print items[i] and stock[i]. Then use if stock[i] < 5: to print the restock line.",
             ["items = [\"pen\", \"ruler\", \"glue\",", "         \"tape\"]", "stock = [14, 3, 0, 8]", "for i in range(len(items)):", "    print(items[i], stock[i])", "for i in range(len(items)):", "    if stock[i] < 5:", "        print(\"Restock:\", items[i])"],
             checks=[has("pen 14"), has("tape 8"), has("Restock ruler"), has("Restock glue"), lacks("Restock pen"), lacks("Restock tape")]),
    ]}

# ---------------------------------------------------------------- Lesson 7
GRADE_FN = ["def grade(mark):", "    if mark >= 70:", "        return \"A\"", "    elif mark >= 50:", "        return \"B\"", "    return \"C\""]
PROJECT_SOLUTION = [
    "names = [\"Zara\", \"Omar\", \"Lily\",", "         \"Kofi\", \"Mei\"]", "marks = []", "",
    *GRADE_FN, "",
    "for n in names:", "    ask = \"Mark for \" + n + \": \"", "    m = int(input(ask))", "    while m < 0 or m > 100:",
    "        print(\"Enter 0 to 100\")", "        m = int(input(ask))", "    marks.append(m)", "",
    "total = 0", "best = 0", "passed = 0", "for i in range(len(marks)):", "    m = marks[i]",
    "    print(names[i], m, grade(m))", "    total = total + m", "    if m > marks[best]:", "        best = i",
    "    if m >= 50:", "        passed = passed + 1", "",
    "avg = round(total / len(marks), 1)", "print(\"Class average:\", avg)", "print(\"Top:\", names[best])", "print(\"Passed:\", passed)"]

L7 = {
    "id": "arrays-quiz-and-project",
    "title": "Section 5 Quiz and Project",
    "summary": "Check what you know about arrays, totals, counts, highest, lowest and averages. Then build the class grade calculator.",
    "steps": [
        {"type": "learn", "title": "Section 5 review",
         "html": "<p>Time to check what you have learned in Section 5.</p><ol><li>Answer five quiz questions.</li><li>Complete two programs by filling in the gaps.</li><li>See how the grade calculator fits together.</li><li>Find a bug.</li><li>Build the section project: the class grade calculator.</li></ol><p>If you get stuck, go back to the lesson and read it again.</p>",
         "cheat": [{"code": "total  count  max  min  average", "say": "The standard methods you can run on any array."}]},
        quiz("A list holds 6 values. What is the index of its last element?", ["5", "6", "1", "0"],
             "Python starts counting at 0, so 6 values have the indexes 0 to 5. The last index is the length minus 1."),
        tf("The line total = 0 should go inside the loop.", False,
           "Set total = 0 once, before the loop. Inside the loop it would wipe the total every time round."),
        predict(["vals = [5, 2, 8]", "t = 0", "c = 0", "for v in vals:", "    t = t + v", "    if v > 4:", "        c = c + 1", "print(t, c)"],
                ["15 2", "15 3", "8 2", "15 1"],
                "t is the total: 5 + 2 + 8 is 15. c counts the values over 4: 5 and 8, so 2."),
        quiz("A list called marks holds 5 marks and total is their sum. Which line works out the average?",
             ["avg = total / len(marks)", "avg = total // len(marks)", "avg = len(marks) / total", "avg = total / 4"],
             "Divide the total by how many values there are. // would cut off the decimals, and 4 is the wrong count."),
        quiz("Which line starts a search for the lowest value in the list nums?",
             ["low = nums[0]", "low = 0", "low = len(nums)", "low = nums"],
             "Start from the first element. Starting from 0 gives a wrong answer when every value is above 0."),
        fill("Complete the program that shows the average age.",
             ["ages = [13, 15, 14]", "total = 0", "for a in ages:", "    total = [[total]] + a", "print(total / [[len]](ages))"],
             ["a", "sum", "count"],
             "Each age is added to the running total, which ends as 42. len(ages) is 3, so the program shows 14.0."),
        fill("Complete the program that finds the youngest age.",
             ["ages = [13, 15, 12, 14]", "low = ages[0]", "for a in ages:", "    if a [[<]] low:", "        low = [[a]]", "print(low)"],
             [">", "0", "ages"],
             "low starts at the first age. Any age lower than low replaces it. The program shows 12."),
        {"type": "learn", "title": "How the grade calculator fits together",
         "html": "<p>The grade calculator uses two parallel arrays: <code>names</code> and <code>marks</code>. A small function turns a mark into a grade.</p><ul><li>70 or more is an A.</li><li>50 to 69 is a B.</li><li>Below 50 is a C.</li></ul>",
         "remember": ["A list of names and a list of marks can be parallel arrays.",
                      "Total, count, highest and average can all be done in one loop.",
                      "Plan the parts first, then write them one at a time."],
         "code": GRADE_FN + ["", "print(grade(81))", "print(grade(50))", "print(grade(42))"],
         "pseudo": ["FUNCTION Grade(M : INTEGER)", "    RETURNS STRING", "  IF M >= 70", "    THEN", "      RETURN \"A\"", "  ENDIF", "  IF M >= 50", "    THEN", "      RETURN \"B\"", "  ENDIF", "  RETURN \"C\"", "ENDFUNCTION"],
         "after": "<p>The program shows <code>A</code>, <code>B</code> and <code>C</code>. A mark of exactly 50 is a B, so the test uses <code>&gt;=</code>.</p>",
         "cheat": [{"code": "return \"A\"", "say": "A function that turns a mark into a grade."}],
         "image": img("grade-calculator-plan", "A structure diagram for the class grade calculator. It splits into three parts: get the marks (ask for each mark and check it is 0 to 100), show each student (name, mark and the grade from the grade function), and show the class results (average, top student and how many passed). Names and marks are parallel arrays", 470)},
        task("Spot the bug: the top student crash",
             "<p>This program should show <code>Top: Omar</code>. But it crashes with an <code>IndexError</code>. Find the bug and fix it.</p>",
             ["names = [\"Zara\", \"Omar\", \"Lily\"]", "marks = [64, 81, 57]", "best = 0", "for i in range(len(marks)):", "    if marks[i] > marks[best]:", "        best = marks[i]", "print(\"Top:\", names[best])"],
             "best should hold an index, but the program stores a mark in it. Then names[81] does not exist.",
             ["names = [\"Zara\", \"Omar\", \"Lily\"]", "marks = [64, 81, 57]", "best = 0", "for i in range(len(marks)):", "    if marks[i] > marks[best]:", "        best = i", "print(\"Top:\", names[best])"],
             checks=[has("Top Omar")]),
        task("Project: the class grade calculator",
             "<p>Build the class grade calculator for five students. The <code>names</code> list is in the code.</p><ul><li>Write a function <code>grade(mark)</code> that returns <code>\"A\"</code> for 70 or more, <code>\"B\"</code> for 50 to 69 and <code>\"C\"</code> below 50.</li><li>For each name, ask for a mark with the prompt <code>Mark for Zara: </code> (using the student's name) and store it in a list called <code>marks</code>.</li><li>If a mark is below 0 or above 100, show <code>Enter 0 to 100</code> and ask again.</li><li>Show each student's name, mark and grade, for example <code>Zara 64 B</code>.</li><li>Then show <code>Class average: </code> (rounded to 1 decimal place), <code>Top: </code> and the top student's name, and <code>Passed: </code> and how many marks were 50 or more.</li></ul><p>Submit runs three tests. Read the table to see which kind of test data each one uses.</p><p><strong>Extra challenge:</strong> also show the lowest mark and who got it.</p>",
             ["names = [\"Zara\", \"Omar\", \"Lily\",", "         \"Kofi\", \"Mei\"]", "marks = []", "# grade function", "# Ask for each mark (0 to 100)", "# Show each student", "# Average, top and passed", ""],
             "Work in order. Write grade first. Then a for loop over names that asks, validates with a while loop and appends. Then one loop over the indexes that prints each student and keeps the total, the best index and the pass count.",
             PROJECT_SOLUTION, project=True,
             image=img("grade-calculator-plan", "A structure diagram for the class grade calculator. It splits into three parts: get the marks (ask for each mark and check it is 0 to 100), show each student (name, mark and the grade from the grade function), and show the class results (average, top student and how many passed). Names and marks are parallel arrays", 470),
             checks=[code_has(r"def\s+grade\s*\(", "Defines grade(mark)", "Write a function called grade.")],
             tests=[{"name": "A normal class", "kind": "normal", "inputs": ["64", "81", "57", "42", "90"],
                     "checks": [has("Zara 64 B"), has("Omar 81 A"), has("Kofi 42 C"), has("Class average 66.8"), has("Top Mei"), has("Passed 4")]},
                    {"name": "Marks on the grade lines", "kind": "boundary", "inputs": ["70", "69", "50", "49", "0"],
                     "checks": [has("Zara 70 A"), has("Omar 69 B"), has("Lily 50 B"), has("Kofi 49 C"), has("Mei 0 C"), has("Class average 47.6"), has("Passed 3")]},
                    {"name": "Marks out of range", "kind": "abnormal", "inputs": ["101", "64", "-5", "81", "57", "42", "90"],
                     "checks": [has("Enter 0 to 100"), has("Omar 81 A"), has("Class average 66.8"), lacks("101")]}]),
    ]}

SECTION = {"lessons": [L1, L2, L3, L4, L5, L6, L7]}

if __name__ == "__main__":
    OUT.write_text(json.dumps(SECTION, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(len(l["steps"]) for l in SECTION["lessons"])
    print("wrote", OUT, "-", len(SECTION["lessons"]), "lessons,", n, "steps")
