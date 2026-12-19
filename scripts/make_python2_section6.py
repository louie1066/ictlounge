"""Writes content/python-course-2/section-6.json: Python Course 2, Section 6 "Linear Search, Bubble Sort and Trace Tables".

Run:  python3 scripts/make_python2_section6.py   (then python3 generate.py)
Edit the lessons here and run it again; do not hand-edit the JSON.
Diagrams come from scripts/make_python2_diagrams.py (search_sort_diagrams).
"trace" steps (engine item F): rows give the right value of every cell, "" = leave empty, None = shown blank with no box.
Rules: correct quiz answer first (generate.py shuffles), True before False, code and pseudocode lines under about 34 characters.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "section-6.json"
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




def trace(ask, code, columns, rows, explain, given=1, pseudo=None, html=None):
    s = {"type": "trace", "ask": ask}
    if html:
        s["html"] = html
    s["code"] = code
    if pseudo:
        s["pseudo"] = pseudo
    s.update({"columns": columns, "rows": rows, "given": given, "explain": explain})
    return s


def swap3(a, b, ind="        "):
    """The three lines of a swap with temp, indented."""
    return [f"{ind}temp = {a}", f"{ind}{a} = {b}", f"{ind}{b} = temp"]


def bubble(name, sign=">", ind=""):
    """A full bubble sort of list name, ascending (>) or descending (<)."""
    return [f"{ind}swapped = True", f"{ind}while swapped:", f"{ind}    swapped = False",
            f"{ind}    for i in range(len({name}) - 1):", f"{ind}        if {name}[i] {sign} {name}[i + 1]:",
            *swap3(f"{name}[i]", f"{name}[i + 1]", ind + "            "), f"{ind}            swapped = True"]


ITEMS = ["items = [\"hat\", \"glove\",", "         \"scarf\", \"bag\", \"cap\"]"]

# ---------------------------------------------------------------- Lesson 1
L1 = {
    "id": "linear-search",
    "title": "Linear Search",
    "summary": "Find a value in a list by checking each element in turn, from the start.",
    "steps": [
        {"type": "learn", "title": "Check every item in turn",
         "html": "<p>The school lost property box has a list of items. Someone asks: is my scarf in there?</p><!--term--><p>The loop visits every index. The <code>if</code> compares each element with the item you want.</p>",
         "terms": [{"word": "Linear search", "say": "A search that checks each element in order, from the first, until it finds the value or reaches the end.", "eg": "if items[i] == want:", "mark": "=="}],
         "code": ITEMS + ["want = \"scarf\"", "for i in range(len(items)):", "    if items[i] == want:", "        print(\"Found at\", i)"],
         "pseudo": ["FOR I " + AR + " 1 TO 5", "  IF Items[I] = Want", "    THEN", "      OUTPUT \"Found at \", I", "  ENDIF", "NEXT I"],
         "after": "<ul><li>The program shows <code>Found at 2</code>.</li><li>Index 2 is the third item, because Python counts from 0.</li><li>Pseudocode uses one <code>=</code> to compare. Python uses <code>==</code>.</li></ul>",
         "cheat": [{"code": "if items[i] == want:", "say": "Compare each element with the value you are looking for."}],
         "image": img("search-linear-walk", "A list of five items: hat, glove, scarf, bag and cap, with indexes 0 to 4. A linear search for scarf starts at index 0 and checks each item in turn. Hat and glove do not match. Scarf, the third item checked, matches, so the search finds it at index 2. Bag and cap are never checked", 460)},
        quiz("A linear search looks for \"cap\" in the lost property list. How many items does it check?", ["5", "1", "4", "2"],
             "cap is the last item, so the search checks hat, glove, scarf, bag and then cap: 5 checks."),
        {"type": "learn", "title": "Search for what the user types",
         "html": "<p>A search is more useful when the user says what to look for. <code>input</code> gives the value to find.</p><p>A linear search works on any list. The list does not need to be in order.</p>",
         "remember": ["A linear search checks every element, one at a time, from the start.",
                      "Compare the element with the value you want.",
                      "The list does not need to be sorted."],
         "code": ITEMS + ["want = input(\"Lost item: \")", "for i in range(len(items)):", "    if items[i] == want:", "        print(\"It is in the box\")"],
         "pseudo": ["INPUT Want", "FOR I " + AR + " 1 TO 5", "  IF Items[I] = Want", "    THEN", "      OUTPUT \"It is in the box\"", "  ENDIF", "NEXT I"],
         "after": "<ul><li>Try <code>bag</code>: the program shows <code>It is in the box</code>.</li><li>Try <code>coat</code>: the program shows nothing at all. You will fix that in the next lesson.</li><li><code>Bag</code> with a capital B is not found, because <code>==</code> checks every letter exactly.</li></ul>",
         "cheat": [{"code": "want = input(\"Lost item: \")", "say": "Ask the user what to search for."}]},
        predict(["nums = [4, 9, 2, 9, 5]", "for i in range(len(nums)):", "    if nums[i] == 9:", "        print(i)"],
                ["1, then 3", "1", "3", "9, then 9"],
                "The loop does not stop at the first 9. It prints the index of every match: 1 and 3.",
                pseudo=["FOR I " + AR + " 1 TO 5", "  IF Nums[I] = 9", "    THEN", "      OUTPUT I", "  ENDIF", "NEXT I"]),
        tf("A linear search only works if the list is sorted.", False,
           "A linear search checks every element in turn, so the order does not matter."),
        fill("Complete the search for Omar in the list of names.",
             ["names = [\"Ana\", \"Omar\", \"Li\"]", "for i in [[range]](len(names)):", "    if names[i] [[==]] \"Omar\":", "        print(\"Found at\", i)"],
             ["=", "len", "in"],
             "range(len(names)) gives every index. Two equals signs (==) compare. One = would try to change the value, which is not allowed in an if."),
        task("Spot the bug: the search that finds nothing",
             "<p>This program should show <code>Found at 3</code>. But it shows nothing. Find the bug and fix it.</p>",
             ["pets = [\"cat\", \"dog\", \"fish\",", "        \"rabbit\"]", "want = \"rabbit\"", "for i in range(len(pets)):", "    if pets[i] == \"want\":", "        print(\"Found at\", i)"],
             "\"want\" in quote marks is the word want, not the variable. Which item is the program really looking for?",
             ["pets = [\"cat\", \"dog\", \"fish\",", "        \"rabbit\"]", "want = \"rabbit\"", "for i in range(len(pets)):", "    if pets[i] == want:", "        print(\"Found at\", i)"],
             checks=[has("Found at 3")]),
        task("Your turn: find the track",
             "<p>A playlist is stored in a list called <code>songs</code>. Write a program that:</p><ul><li>asks <code>Song: </code> and stores the answer</li><li>searches the list with a loop</li><li>shows <code>Track </code> and the track number when it finds the song</li></ul><p>Track numbers start at 1, so the track number is the index + 1.</p>",
             ["songs = [\"Neon Rain\", \"Tidal\",", "         \"Firefly\",", "         \"Echo Park\"]", "# Ask for a song, then search", ""],
             "Use for i in range(len(songs)): and if songs[i] == want:. Show i + 1, not i.",
             ["songs = [\"Neon Rain\", \"Tidal\",", "         \"Firefly\",", "         \"Echo Park\"]", "want = input(\"Song: \")", "for i in range(len(songs)):", "    if songs[i] == want:", "        print(\"Track\", i + 1)"],
             inputs=["Firefly"],
             checks=[has("Track 3"), lacks("Track 2"), code_has(r"for\s+\w+\s+in", "Uses a loop", "Search the list with a for loop."),
                     code_has(r"==", "Compares with ==", "Compare each song with == .")]),
    ]}

# ---------------------------------------------------------------- Lesson 2
LOCK = ["lockers = [12, 31, 7, 25, 18]"]
L2 = {
    "id": "found-or-not-found",
    "title": "Found or Not Found",
    "summary": "Use a found flag to say when a value is missing, stop as soon as it is found, and search parallel arrays.",
    "steps": [
        {"type": "learn", "title": "What if it is not there?",
         "html": "<p>The last search showed nothing when the item was missing. The user is left guessing.</p><!--term--><p>Set <code>found = False</code> before the loop. If the search finds a match, set it to <code>True</code>. After the loop, check the flag.</p>",
         "terms": [{"word": "Flag", "say": "A True or False variable that records whether something has happened.", "eg": "found = False", "mark": "found"}],
         "code": LOCK + ["want = 40", "found = False", "for i in range(len(lockers)):", "    if lockers[i] == want:", "        found = True", "if found:", "    print(\"Locker in use\")", "else:", "    print(\"Free locker\")"],
         "pseudo": ["Found " + AR + " FALSE", "FOR I " + AR + " 1 TO 5", "  IF Lockers[I] = Want", "    THEN", "      Found " + AR + " TRUE", "  ENDIF", "NEXT I", "IF Found = TRUE", "  THEN", "    OUTPUT \"Locker in use\"", "  ELSE", "    OUTPUT \"Free locker\"", "ENDIF"],
         "after": "<ul><li>The program shows <code>Free locker</code>, because 40 is not in the list.</li><li>Change <code>want</code> to 25 and it shows <code>Locker in use</code>.</li><li>The message comes after the loop, so it is shown only once.</li></ul>",
         "cheat": [{"code": "found = False", "say": "A flag: set it before the loop."}, {"code": "if found:", "say": "After the loop, check whether the search found it."}],
         "image": img("search-found-flag", "Before the loop, found = False. When the search finds a match, it sets found = True. After the loop, if found is True the program says Locker in use; otherwise it says Free locker. A flag is True or False, like a light switch", 460)},
        quiz("Why is found = False set before the loop, not inside it?",
             ["Inside the loop it would be reset to False on every check", "Python needs every variable at the top", "False is faster than True", "So the loop runs one extra time"],
             "Before the loop, found starts as False once. Inside the loop, a match could be found and then wiped out by the next time round."),
        {"type": "learn", "title": "Stop when you find it",
         "html": "<p>A <code>for</code> loop always checks every element, even after it has found a match. In a long list, that wastes time.</p><p>A <code>while</code> loop can stop early. It keeps going only while there are elements left <strong>and</strong> nothing has been found.</p>",
         "code": ["kids = [\"Ali\", \"Bea\", \"Cy\", \"Di\"]", "want = \"Bea\"", "found = False", "n = len(kids)", "i = 0", "while i < n and not found:", "    if kids[i] == want:", "        found = True", "    else:", "        i = i + 1", "if found:", "    print(\"Found at\", i)", "else:", "    print(\"Not found\")"],
         "pseudo": ["Found " + AR + " FALSE", "I " + AR + " 1", "WHILE I <= 4 AND NOT Found DO", "  IF Kids[I] = Want", "    THEN", "      Found " + AR + " TRUE", "    ELSE", "      I " + AR + " I + 1", "  ENDIF", "ENDWHILE"],
         "after": "<ul><li>The program shows <code>Found at 1</code>.</li><li><code>i</code> only goes up when there is no match, so it still holds the position when the loop stops.</li><li>Cy and Di are never checked.</li><li><code>n = len(kids)</code> stores the length, so the loop test stays short.</li></ul>",
         "cheat": [{"code": "while i < n and not found:", "say": "Search until the end of the list (n is its length) or until it is found."}],
         "image": img("search-stop-early", "Searching for 8 in the list 6, 2, 8, 2, 5, 9. A for loop checks all 6 items. A while loop with the condition i < n and not found, where n is the length of the list, stops after 3 checks, as soon as it finds the 8 at index 2. The last three items are not checked", 470)},
        predict(["nums = [6, 2, 8, 2]", "n = len(nums)", "i = 0", "found = False", "while i < n and not found:", "    if nums[i] == 2:", "        found = True", "    else:", "        i = i + 1", "print(i)"],
                ["1", "3", "2", "4"],
                "nums[0] is 6, so i becomes 1. nums[1] is 2, so found becomes True and the loop stops with i still 1. The second 2 is never reached."),
        {"type": "learn", "title": "Search parallel arrays",
         "html": "<p>The school office keeps two parallel arrays: <code>names</code> and <code>lockers</code>. To find Max's locker, search <code>names</code> first. Then use the same index in <code>lockers</code>.</p><p>Here <code>pos</code> starts at -1. No list has an index of -1 from a search, so -1 means not found.</p>",
         "remember": ["Set <code>found = False</code> before the loop.",
                      "Stop when the item is found or the list ends.",
                      "Keep the index so you know where it was found."],
         "code": ["names = [\"Ivy\", \"Max\", \"Noor\"]", "lockers = [14, 9, 27]", "want = \"Max\"", "pos = -1", "for i in range(len(names)):", "    if names[i] == want:", "        pos = i", "if pos == -1:", "    print(\"No locker\")", "else:", "    print(\"Locker\", lockers[pos])"],
         "pseudo": ["Pos " + AR + " -1", "FOR I " + AR + " 1 TO 3", "  IF Names[I] = Want", "    THEN", "      Pos " + AR + " I", "  ENDIF", "NEXT I"],
         "after": "<ul><li>The program shows <code>Locker 9</code>.</li><li><code>pos</code> does two jobs: it says whether the name was found, and where.</li><li>Change <code>want</code> to <code>Zed</code> and the program shows <code>No locker</code>.</li></ul>",
         "cheat": [{"code": "pos = -1", "say": "Start the position at -1, which means not found yet."}, {"code": "lockers[pos]", "say": "Use the index from one list in its parallel list."}],
         "image": img("search-parallel", "Two parallel arrays: names holds Ivy, Max and Noor, and lockers holds 14, 9 and 27, with indexes 0 to 2. Searching names for Max gives pos = 1. The same index in lockers gives 9. If there is no match, pos stays -1, which means not found", 450)},
        quiz("After the search loop, pos is still -1. What does that mean?",
             ["The value was not in the list", "The value was the last element", "The value was the first element", "The list was empty"],
             "pos only changes when a match is found. If it is still -1, nothing matched."),
        fill("Complete the program so it says whether 7 is in the list.",
             ["nums = [3, 7, 5]", "found = [[False]]", "for n in nums:", "    if n == 7:", "        found = [[True]]", "if [[found]]:", "    print(\"Yes\")"],
             ["0", "None", "n"],
             "The flag starts as False. A match sets it to True. After the loop, if found: checks the flag. The program shows Yes."),
        task("Spot the bug: the code that gets lost",
             "<p>This program should show <code>Code found</code>, because 4417 is in the list. But it shows <code>Not found</code>. Find the bug and fix it.</p>",
             ["codes = [2081, 4417, 3350]", "want = 4417", "for c in codes:", "    found = False", "    if c == want:", "        found = True", "if found:", "    print(\"Code found\")", "else:", "    print(\"Not found\")"],
             "Where is found set to False? Trace the loop: what happens to found when c is 3350?",
             ["codes = [2081, 4417, 3350]", "want = 4417", "found = False", "for c in codes:", "    if c == want:", "        found = True", "if found:", "    print(\"Code found\")", "else:", "    print(\"Not found\")"],
             checks=[has("Code found"), lacks("Not found")]),
        task("Your turn: is the book in?",
             "<p>A small library has a list of <code>titles</code>. Write a program that:</p><ul><li>asks <code>Book: </code> and stores the answer</li><li>searches the list for it</li><li>shows <code>Shelf </code> and its shelf number (the index + 1) if it is there</li><li>shows <code>Not in the library</code> if it is not</li></ul><p>Submit runs two tests: one book that is there, and one that is not.</p>",
             ["titles = [\"Holes\", \"Wonder\",", "          \"Coraline\",", "          \"Matilda\"]", "# Ask, search, show the result", ""],
             "Use pos = -1 or a found flag before the loop. After the loop, use if and else to show one message.",
             ["titles = [\"Holes\", \"Wonder\",", "          \"Coraline\",", "          \"Matilda\"]", "want = input(\"Book: \")", "pos = -1", "for i in range(len(titles)):", "    if titles[i] == want:", "        pos = i", "if pos == -1:", "    print(\"Not in the library\")", "else:", "    print(\"Shelf\", pos + 1)"],
             checks=[code_has(r"for\s+\w+\s+in|while\s", "Uses a loop", "Search the list with a loop.")],
             tests=[{"name": "A book that is there", "inputs": ["Coraline"], "checks": [has("Shelf 3"), lacks("Not in the library")]},
                    {"name": "A book that is not there", "inputs": ["Dracula"], "checks": [has("Not in the library"), lacks("Shelf")]}]),
    ]}

# ---------------------------------------------------------------- Lesson 3
SUM = ["total = 0", "for n in [4, 7, 2]:", "    total = total + n", "print(total)"]
DOWN = ["x = 10", "while x > 4:", "    x = x - 3", "    print(x)"]
L3 = {
    "id": "trace-tables",
    "title": "Trace Tables",
    "summary": "Dry run a program by hand and record every value in a trace table, just like in the exam.",
    "steps": [
        {"type": "learn", "title": "Run it on paper",
         "html": "<p>Exam questions often ask what a program does without a computer to run it. You work through it by hand.</p><!--term--><!--term--><p>Read one line at a time. Each time a variable gets a new value, write it in a new row.</p>",
         "terms": [{"word": "Dry run", "say": "Working through a program by hand, one line at a time, without a computer.", "eg": "total = total + n", "mark": "total + n"},
                   {"word": "Trace table", "say": "A table that records the value of each variable, and the output, during a dry run.", "eg": "n | total | OUTPUT", "mark": "OUTPUT"}],
         "code": SUM,
         "pseudo": ["Total " + AR + " 0", "FOR I " + AR + " 1 TO 3", "  Total " + AR + " Total + Nums[I]", "NEXT I", "OUTPUT Total"],
         "after": "<ul><li>The program shows <code>13</code>.</li><li>The pseudocode keeps the three numbers in an array called <code>Nums</code>.</li><li>In the table, <code>total</code> goes 0, 4, 11, 13.</li><li>The last row holds the output.</li></ul>",
         "cheat": [{"code": "n | total | OUTPUT", "say": "A trace table: one column per variable, plus OUTPUT."}],
         "image": img("trace-table-parts", "A program that adds 4, 7 and 2 to a total beside its trace table. The table has a column for n, a column for total and an OUTPUT column. The rows read: total 0; n 4, total 4; n 7, total 11; n 2, total 13; output 13. One column for each variable, an OUTPUT column for what is printed, and a new row each time a value changes", 460)},
        {"type": "learn", "title": "Only write what changes",
         "html": "<p>Exam trace tables only show a value when it changes. An empty box means nothing changed in that column.</p><p>Watch the loop test too. When it is False, the loop stops and there are no more rows.</p>",
         "remember": ["Add a new row each time a value changes.",
                      "Only write a value when it changes.",
                      "Put printed values in the OUTPUT column."],
         "code": DOWN,
         "pseudo": ["X " + AR + " 10", "WHILE X > 4 DO", "  X " + AR + " X - 3", "  OUTPUT X", "ENDWHILE"],
         "after": "<ul><li>The program shows <code>7</code>, then <code>4</code>.</li><li>When <code>x</code> is 4, the test <code>4 &gt; 4</code> is False, so the loop stops.</li><li>Do not copy old values down into empty boxes.</li></ul>",
         "image": img("trace-only-changes", "A loop that starts with x = 10 and takes 3 away while x is more than 4, printing x each time. Its trace table has the rows: x 10; x 7, output 7; x 4, output 4. Then 4 > 4 is False, so the loop stops. An empty box means nothing changed in that column; do not copy the old value down", 450)},
        quiz("In a trace table, where do you write what the program prints?",
             ["In the OUTPUT column", "In the column of the variable that is printed", "Under the table", "Nowhere: output is not traced"],
             "Every trace table has an OUTPUT column. Printed values go there, in the row where they are printed."),
        trace("Fill in the trace table for this program. The first row is done for you.",
              ["total = 0", "for n in [3, 5, 4]:", "    total = total + n", "print(total)"],
              ["n", "total", "OUTPUT"],
              [["", "0", ""], ["3", "3", None], ["5", "8", None], ["4", "12", None], [None, None, "12"]],
              "n takes each value in turn: 3, 5, 4. total grows 0, 3, 8, 12. print runs once, after the loop, so 12 is the only output.",
              html="<p>Type a value in each box. Click a box and type, or press Enter to jump to the next box.</p>"),
        predict(["a = 3", "b = 5", "a = a + b", "b = a - b", "print(a, b)"],
                ["8 3", "8 5", "3 5", "8 -2"],
                "Trace it. a becomes 3 + 5 = 8. Then b becomes 8 - 5 = 3, using the new a. The program shows 8 3.",
                pseudo=["A " + AR + " 3", "B " + AR + " 5", "A " + AR + " A + B", "B " + AR + " A - B", "OUTPUT A, B"]),
        trace("Trace this loop. Leave a box empty when nothing changes there.",
              ["y = 1", "while y < 20:", "    y = y * 3", "    print(y)"],
              ["y", "OUTPUT"],
              [["1", ""], ["3", "3"], ["9", "9"], ["27", "27"]],
              "y goes 1, 3, 9, 27. Each new y is printed straight away. When y is 27, 27 < 20 is False, so the loop stops.",
              pseudo=["Y " + AR + " 1", "WHILE Y < 20 DO", "  Y " + AR + " Y * 3", "  OUTPUT Y", "ENDWHILE"]),
        tf("A dry run is done by hand, without running the program.", True,
           "Dry run means working through the code on paper, line by line. A trace table is where you record it."),
        task("Spot the bug: the total that forgets",
             "<p>This program should show <code>Total: 12</code>. It shows <code>Total: 4</code>. Dry run it in your head, or on paper, to find the bug. Then fix it.</p>",
             ["nums = [5, 3, 4]", "for n in nums:", "    total = 0", "    total = total + n", "print(\"Total:\", total)"],
             "Trace total. What happens to it at the start of every time round the loop?",
             ["nums = [5, 3, 4]", "total = 0", "for n in nums:", "    total = total + n", "print(\"Total:\", total)"],
             checks=[has("Total 12")]),
        task("Your turn: match the trace",
             "<p>Here is a trace table for a program that keeps a running score from a list of points.</p><table class=\"lesson-table\"><thead><tr><th scope=\"col\">p</th><th scope=\"col\">score</th><th scope=\"col\">OUTPUT</th></tr></thead><tbody><tr><td></td><td>0</td><td></td></tr><tr><td>3</td><td>3</td><td>Score: 3</td></tr><tr><td>5</td><td>8</td><td>Score: 8</td></tr><tr><td>2</td><td>10</td><td>Score: 10</td></tr><tr><td>6</td><td>16</td><td>Score: 16</td></tr></tbody></table><p>Write the program that makes this trace. Use the list <code>points = [3, 5, 2, 6]</code>.</p>",
             ["points = [3, 5, 2, 6]", "# Keep a running score", ""],
             "Set score = 0 before the loop. Inside the loop, add p to score, then print it.",
             ["points = [3, 5, 2, 6]", "score = 0", "for p in points:", "    score = score + p", "    print(\"Score:\", score)"],
             checks=[has("Score 3"), has("Score 8"), has("Score 10"), has("Score 16"),
                     code_has(r"for\s+\w+\s+in", "Uses a loop", "Use a for loop over points.")]),
    ]}

# ---------------------------------------------------------------- Lesson 4
RACE = "t = [58, 52, 61, 49]"
PASS = ["for i in range(len(t) - 1):", "    if t[i] > t[i + 1]:", *swap3("t[i]", "t[i + 1]")]
L4 = {
    "id": "swapping-and-one-pass",
    "title": "Swapping and One Pass",
    "summary": "Swap two values safely with a temporary variable, then compare neighbours in one pass through a list.",
    "steps": [
        {"type": "learn", "title": "Swap two values",
         "html": "<p>Sorting means putting values in order. Every sort needs one small job: making two values change places.</p><!--term--><!--term--><p>Copy <code>a</code> into <code>temp</code> first. Then <code>a</code> can take <code>b</code>'s value, and <code>b</code> takes the old <code>a</code> from <code>temp</code>.</p>",
         "terms": [{"word": "Swap", "say": "Two values change places.", "eg": "a, b = b, a", "mark": "b, a"},
                   {"word": "Temporary variable", "say": "A variable that holds a value for a short time, so it is not lost during a swap.", "eg": "temp = a", "mark": "temp"}],
         "code": ["a = 12", "b = 9", *swap3("a", "b", ""), "print(a, b)"],
         "pseudo": ["Temp " + AR + " A", "A " + AR + " B", "B " + AR + " Temp"],
         "after": "<ul><li>The program shows <code>9 12</code>.</li><li>The three lines always go in this order: save, copy, restore.</li></ul>",
         "cheat": [{"code": "temp = a", "say": "Swap, step 1: save a in temp."}, {"code": "a = b", "say": "Swap, step 2: copy b into a."}, {"code": "b = temp", "say": "Swap, step 3: put the old a into b."}],
         "image": img("swap-temp", "Swapping a = 12 and b = 9 in three steps. temp = a copies 12 into temp. a = b puts 9 in a. b = temp puts 12 in b. Now a is 9 and b is 12: they have changed places", 470)},
        {"type": "learn", "title": "Why you need temp",
         "html": "<p>Without <code>temp</code>, the first line overwrites <code>a</code>. Its old value is gone before it can be copied.</p><p>Python also has a one-line swap: <code>a, b = b, a</code>. Exam pseudocode has no such line, so learn the temp version too.</p>",
         "code": ["a = 12", "b = 9", "a = b", "b = a", "print(a, b)"],
         "after": "<ul><li>The program shows <code>9 9</code>. The 12 is lost.</li><li>Change the two middle lines to <code>a, b = b, a</code> and it shows <code>9 12</code>.</li></ul>",
         "cheat": [{"code": "a, b = b, a", "say": "Python's one-line swap."}],
         "image": img("swap-wrong", "Trying to swap a = 12 and b = 9 without a temporary variable. a = b makes a 9. b = a then copies that 9 into b, so both are 9. The 12 was overwritten before it was copied. The Python shortcut a, b = b, a does swap them", 460)},
        predict(["x = [5, 8, 1]", "temp = x[0]", "x[0] = x[2]", "x[2] = temp", "print(x)"],
                ["[1, 8, 5]", "[5, 8, 1]", "[1, 8, 1]", "[5, 8, 5]"],
                "temp holds 5. x[0] becomes 1. x[2] gets the 5 back from temp. The first and last elements have swapped.",
                pseudo=["Temp " + AR + " X[1]", "X[1] " + AR + " X[3]", "X[3] " + AR + " Temp"]),
        {"type": "learn", "title": "Compare neighbours: one pass",
         "html": "<p>A list holds race times in seconds. To sort them, compare each element with the one next to it. If they are in the wrong order, swap them.</p><!--term--><p>The loop stops one before the end, because <code>t[i + 1]</code> must still be inside the list.</p>",
         "terms": [{"word": "Pass", "say": "One trip through the list, comparing each pair of neighbours.", "eg": "for i in range(len(t) - 1):", "mark": "len(t) - 1"}],
         "remember": ["A swap needs a temp variable, or Python's <code>a, b = b, a</code>.",
                      "Compare neighbours: <code>x[i]</code> and <code>x[i + 1]</code>.",
                      "After one pass, the largest value is at the end."],
         "code": [RACE, *PASS, "print(t)"],
         "pseudo": ["FOR I " + AR + " 1 TO 3", "  IF T[I] > T[I + 1]", "    THEN", "      Temp " + AR + " T[I]", "      T[I] " + AR + " T[I + 1]", "      T[I + 1] " + AR + " Temp", "  ENDIF", "NEXT I"],
         "after": "<ul><li>The program shows <code>[52, 58, 49, 61]</code>.</li><li>The list is not sorted yet, but the largest time, 61, has moved to the end.</li><li>The list has 4 elements, so there are 3 pairs to compare.</li></ul>",
         "cheat": [{"code": "for i in range(len(t) - 1):", "say": "One pass: visit every pair of neighbours."}, {"code": "if t[i] > t[i + 1]:", "say": "Wrong order? Then swap them."}],
         "image": img("bubble-one-pass", "One pass of a bubble sort on the race times 58, 52, 61, 49. At i = 0, 58 and 52 are compared and swapped. At i = 1, 58 and 61 are already in order. At i = 2, 61 and 49 are swapped. After the pass the list is 52, 58, 49, 61: the largest value has bubbled to the end", 450)},
        quiz("Why does the loop use range(len(t) - 1) and not range(len(t))?",
             ["So t[i + 1] never goes past the end of the list", "So the last element is never moved", "To make the loop run faster", "Because indexes start at 1"],
             "On the last time round, i + 1 must still be a real index. With range(len(t)), t[i + 1] would give an IndexError."),
        trace("Trace one pass on this list. Fill in i, temp and each element that changes.",
              ["t = [2, 6, 3]", *PASS],
              ["i", "temp", "t[0]", "t[1]", "t[2]"],
              [["", "", "2", "6", "3"], ["0", "", "", "", ""], ["1", "6", "", "3", "6"]],
              "When i is 0, 2 > 6 is False, so nothing else changes. When i is 1, 6 > 3 is True: temp holds 6, t[1] becomes 3 and t[2] becomes 6.",
              pseudo=["FOR I " + AR + " 1 TO 2", "  IF T[I] > T[I + 1]", "    THEN", "      Temp " + AR + " T[I]", "      T[I] " + AR + " T[I + 1]", "      T[I + 1] " + AR + " Temp", "  ENDIF", "NEXT I"]),
        fill("Complete one pass that swaps neighbours in the wrong order.",
             ["for i in range(len(t) - 1):", "    if t[i] [[>]] t[i + 1]:", "        [[temp]] = t[i]", "        t[i] = t[i + 1]", "        t[i + 1] = [[temp]]"],
             ["<", "t", "i"],
             "The if swaps when t[i] is bigger than the next one. temp saves t[i] first, then gives it back to t[i + 1]."),
        task("Spot the bug: the times that copy themselves",
             "<p>This pass should show <code>[52, 58, 49, 61]</code>. But some times appear twice and others vanish. Find the bug and fix it.</p>",
             [RACE, "for i in range(len(t) - 1):", "    if t[i] > t[i + 1]:", "        t[i] = t[i + 1]", "        t[i + 1] = t[i]", "print(t)"],
             "The swap has no temporary variable, so the first line overwrites t[i]. Add temp, or use t[i], t[i + 1] = t[i + 1], t[i].",
             [RACE, *PASS, "print(t)"],
             checks=[has("[52, 58, 49, 61]")]),
        task("Your turn: smallest to the end",
             "<p>A list holds the heights of four plants in cm. Write <strong>one pass</strong> that moves the <strong>smallest</strong> height to the end.</p><ul><li>Compare each pair of neighbours.</li><li>Swap them when the first is <strong>smaller</strong> than the second.</li><li>Print the list after the pass.</li></ul><p>Submit looks for <code>[162, 150, 171, 148]</code>.</p>",
             ["h = [150, 162, 148, 171]", "# One pass: smallest to end", ""],
             "Copy the pass from this lesson, but use < instead of > in the if.",
             ["h = [150, 162, 148, 171]", "for i in range(len(h) - 1):", "    if h[i] < h[i + 1]:", *swap3("h[i]", "h[i + 1]"), "print(h)"],
             checks=[has("[162, 150, 171, 148]"), code_has(r"<", "Compares with <", "Swap when the first is smaller: use <."),
                     code_lacks(r"\bsort", "Does not use sort()", "Write the pass yourself, without sort() or sorted().")]),
    ]}

# ---------------------------------------------------------------- Lesson 5
L5 = {
    "id": "bubble-sort",
    "title": "Bubble Sort",
    "summary": "Repeat passes until no swaps are made, use a swapped flag, and sort in ascending or descending order.",
    "steps": [
        {"type": "learn", "title": "Keep going until it is sorted",
         "html": "<p>One pass moves the largest value to the end. The rest of the list may still be out of order, so do another pass, and another.</p><!--term--><p>The <code>swapped</code> flag records whether a pass made any swap. A pass with no swaps means the list is sorted, so the loop stops.</p>",
         "terms": [{"word": "Bubble sort", "say": "A sort that swaps neighbours in the wrong order, pass after pass, until a pass makes no swaps.", "eg": "while swapped:", "mark": "swapped"}],
         "code": ["s = [7, 3, 9, 2]", *bubble("s"), "print(s)"],
         "pseudo": ["REPEAT", "  Swapped " + AR + " FALSE", "  FOR I " + AR + " 1 TO 3", "    IF S[I] > S[I + 1]", "      THEN", "        Temp " + AR + " S[I]", "        S[I] " + AR + " S[I + 1]", "        S[I + 1] " + AR + " Temp", "        Swapped " + AR + " TRUE", "    ENDIF", "  NEXT I", "UNTIL NOT Swapped"],
         "after": "<ul><li>The program shows <code>[2, 3, 7, 9]</code>.</li><li><code>swapped = True</code> at the top makes the first pass happen.</li><li>Pseudocode often uses <code>REPEAT ... UNTIL</code>, which always runs at least once.</li></ul>",
         "cheat": [{"code": "while swapped:", "say": "Repeat passes until one makes no swaps."}, {"code": "swapped = False", "say": "At the start of each pass: no swaps yet."}, {"code": "swapped = True", "say": "Inside the if: this pass made a swap."}],
         "image": img("bubble-passes", "A bubble sort on 7, 3, 9, 2. Pass 1 makes 2 swaps and gives 3, 7, 2, 9. Pass 2 makes 1 swap and gives 3, 2, 7, 9. Pass 3 makes 1 swap and gives 2, 3, 7, 9. Pass 4 makes no swaps, so the sort stops. swapped is set to False at the start of each pass", 470)},
        {"type": "learn", "title": "Watch each pass",
         "html": "<p>Add a <code>print</code> at the end of each pass to see the list change. The values bubble towards their places, like bubbles rising in water.</p>",
         "code": ["s = [7, 3, 9, 2]", *bubble("s"), "    print(s)"],
         "after": "<ul><li>The program shows four lists. The last two are the same.</li><li>Pass 4 makes no swaps. Only then does the program know the list is sorted.</li></ul>"},
        quiz("Pass 3 already sorted the list. Why does the program still do pass 4?",
             ["It only knows the list is sorted after a pass with no swaps", "Bubble sort always does 4 passes", "Pass 3 made a mistake", "The last element still needs a swap"],
             "Pass 3 made a swap, so swapped was True. The program has to do one more pass to find out that nothing else needs to move."),
        predict(["s = [1, 2, 4, 3]", "passes = 0", "swapped = True", "while swapped:", "    swapped = False", "    passes = passes + 1",
                 "    for i in range(len(s) - 1):", "        if s[i] > s[i + 1]:", *swap3("s[i]", "s[i + 1]", "            "), "            swapped = True", "print(passes)"],
                ["2", "1", "3", "4"],
                "Pass 1 swaps 4 and 3, so the list is sorted, but swapped is True. Pass 2 makes no swaps, so the loop stops after 2 passes."),
        {"type": "learn", "title": "Ascending or descending",
         "html": "<p>So far every sort put the smallest value first.</p><!--term--><!--term--><p>To sort the other way, change one sign: swap when <code>s[i] &lt; s[i + 1]</code>.</p>",
         "terms": [{"word": "Ascending", "say": "In order from smallest to largest (or A to Z).", "eg": "[56, 73, 81]", "mark": "56"},
                   {"word": "Descending", "say": "In order from largest to smallest (or Z to A).", "eg": "[81, 73, 56]", "mark": "81"}],
         "remember": ["Keep doing passes while swaps happen.",
                      "Set <code>swapped = False</code> at the start of each pass.",
                      "Use <code>&gt;</code> for ascending and <code>&lt;</code> for descending."],
         "code": ["s = [56, 81, 73]", *bubble("s", "<"), "print(s)"],
         "after": "<ul><li>The program shows <code>[81, 73, 56]</code>.</li><li>A leaderboard is sorted in descending order: the top score comes first.</li></ul>",
         "cheat": [{"code": "if s[i] < s[i + 1]:", "say": "Swap when smaller: sorts in descending order."}],
         "image": img("bubble-asc-desc", "Ascending order is smallest first: 56, 73, 81, made by swapping when s[i] > s[i + 1]. Descending order is largest first: 81, 73, 56, made by swapping when s[i] < s[i + 1]. Only the comparison sign changes", 470)},
        tf("To sort from largest to smallest, change > to < in the if.", True,
           "Swapping when s[i] < s[i + 1] moves bigger values to the front, which gives descending order."),
        fill("Complete the bubble sort.",
             ["s = [4, 1, 3]", "swapped = True", "while [[swapped]]:", "    swapped = [[False]]", "    for i in range(len(s) - 1):", "        if s[i] > s[i + 1]:", *swap3("s[i]", "s[i + 1]", "            "), "            swapped = [[True]]", "print(s)"],
             ["found", "0", "not"],
             "The loop runs while swapped is True. Each pass starts with False. Any swap sets it back to True, so another pass happens."),
        task("Spot the bug: the sort that gives up",
             "<p>This bubble sort should show <code>[2, 3, 7, 9]</code>. It stops after one pass and shows <code>[3, 7, 2, 9]</code>. Find the bug and fix it.</p>",
             ["s = [7, 3, 9, 2]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(len(s) - 1):", "        if s[i] > s[i + 1]:", *swap3("s[i]", "s[i + 1]", "            "), "print(s)"],
             "Which line tells the while loop that this pass made a swap? It is missing.",
             ["s = [7, 3, 9, 2]", *bubble("s"), "print(s)"],
             checks=[has("[2, 3, 7, 9]")]),
        task("Your turn: spelling words A to Z",
             "<p>Python can compare words with <code>&gt;</code> and <code>&lt;</code>: <code>\"fig\" &gt; \"apple\"</code> is True, because f comes after a. Use a bubble sort to put the spelling words in the list <code>w</code> in alphabetical order.</p><ul><li>Write the bubble sort yourself (no <code>sort()</code> or <code>sorted()</code>).</li><li>Print the list at the end.</li></ul><p>Submit looks for <code>['apple', 'fig', 'kiwi', 'pear']</code>.</p>",
             ["w = [\"pear\", \"fig\",", "     \"apple\", \"kiwi\"]", "# Bubble sort, then print", ""],
             "Use the same bubble sort as the lesson, with w in place of s. Ascending order uses >.",
             ["w = [\"pear\", \"fig\",", "     \"apple\", \"kiwi\"]", *bubble("w"), "print(w)"],
             checks=[has("['apple', 'fig', 'kiwi', 'pear']"), code_has(r"swapped", "Uses a swapped flag", "Use a swapped flag to know when to stop."),
                     code_lacks(r"\bsort", "Does not use sort()", "Write the sort yourself, without sort() or sorted().")]),
    ]}

# ---------------------------------------------------------------- Lesson 6
CODES = ["nums = [42, 17, 35, 17]", "want = 35", "n = len(nums)", "i = 0", "found = False"]
STOP = ["while i < n and not found:", "    if nums[i] == want:", "        found = True", "    else:", "        i = i + 1"]
L6 = {
    "id": "tracing-search-and-sort",
    "title": "Tracing Search and Sort",
    "summary": "Dry run a linear search and a bubble sort in exam-style trace tables, one line at a time.",
    "steps": [
        {"type": "learn", "title": "Tracing a search",
         "html": "<p>Exam questions often give you a search with a <code>while</code> loop and ask you to complete a trace table.</p><p>Go round the loop one time at a time. Check the loop test first, then the <code>if</code>, then write down whatever changed.</p>",
         "code": CODES + STOP + ["print(i)"],
         "pseudo": ["WHILE I <= 4 AND NOT Found DO", "  IF Nums[I] = Want", "    THEN", "      Found " + AR + " TRUE", "    ELSE", "      I " + AR + " I + 1", "  ENDIF", "ENDWHILE", "OUTPUT I"],
         "after": "<ul><li>The program shows <code>2</code>, the index where 35 is.</li><li>In the trace, <code>i</code> goes 0, 1, 2. Then <code>found</code> becomes True and the loop test is False.</li><li>The second 17 is never checked.</li></ul>",
         "cheat": [{"code": "i | found | OUTPUT", "say": "Trace a search: the index, the flag and the output."}]},
        trace("Trace the search. The first row is done for you.",
              CODES + STOP + ["print(i)"],
              ["i", "found", "OUTPUT"],
              [["0", "False", ""], ["1", "", ""], ["2", "", ""], ["", "True", ""], ["", "", "2"]],
              "42 and 17 do not match, so i goes up to 1, then 2. nums[2] is 35, so found becomes True and i stays 2. The loop test is now False, so the program prints 2."),
        predict(["nums = [8, 3, 5, 3]", "n = len(nums)", "i = 0", "found = False", "while i < n and not found:", "    if nums[i] == 5:", "        found = True", "    else:", "        i = i + 1", "print(i + 1, \"checks\")"],
                ["3 checks", "4 checks", "2 checks", "1 checks"],
                "The search checks 8, then 3, then 5. It stops at index 2, so i + 1 is 3."),
        {"type": "learn", "title": "Tracing a sort",
         "html": "<p>A sort trace has a column for each element of the list. After each swap, write the elements that changed.</p><p>Columns for <code>swapped</code> and <code>temp</code> follow the same rule: only write them when they change.</p>",
         "remember": ["Trace one line at a time and never skip ahead.",
                      "In a sort trace, write the list after each swap.",
                      "Check the final row against the program's output."],
         "code": ["s = [5, 1, 3]", "for i in range(len(s) - 1):", "    if s[i] > s[i + 1]:", *swap3("s[i]", "s[i + 1]"), "    print(s)"],
         "after": "<ul><li>The program shows <code>[1, 5, 3]</code>, then <code>[1, 3, 5]</code>.</li><li>Each printed list matches one row of the trace table.</li></ul>",
         "cheat": [{"code": "i | s[0] | s[1] | s[2]", "say": "Trace a sort: one column per element."}],
         "image": img("trace-sort-example", "One pass of a bubble sort on 5, 1, 3 traced in a table with columns i, s[0], s[1] and s[2]. The first row holds 5, 1, 3. When i is 0, s[0] becomes 1 and s[1] becomes 5. When i is 1, s[1] becomes 3 and s[2] becomes 5. Write the elements that change after each swap. The result is 1, 3, 5", 470)},
        trace("Trace the whole bubble sort. Leave a box empty when that value does not change.",
              ["s = [3, 1, 2]", *bubble("s")],
              ["swapped", "i", "temp", "s[0]", "s[1]", "s[2]"],
              [["True", "", "", "3", "1", "2"], ["False", None, None, None, None, None],
               ["True", "0", "3", "1", "3", ""], ["", "1", "", "", "2", "3"],
               ["False", None, None, None, None, None], ["", "0", None, None, None, None], ["", "1", None, None, None, None]],
              "Pass 1: 3 > 1, so temp is 3 and s[0], s[1] become 1, 3. Then 3 > 2: temp is 3 again (no change), and s[1], s[2] become 2, 3. swapped is already True. Pass 2 makes no swaps, so swapped stays False and the loop ends.",
              given=2),
        quiz("A bubble sort pass makes no swaps. What happens next?",
             ["The sort stops, because the list is sorted", "It starts the same pass again", "It swaps the first two values", "It does one more pass to be safe"],
             "No swaps means swapped stays False, so the while loop ends. Every pair is already in order."),
        fill("Complete the search that stops as soon as it finds the value.",
             ["while i < n and [[not]] found:", "    if nums[i] == want:", "        found = [[True]]", "    else:", "        i = [[i + 1]]"],
             ["or", "False", "i - 1"],
             "The loop keeps going while there are elements left and nothing is found. A match sets found to True. No match moves i on by one."),
        task("Spot the bug: one step too far",
             "<p>This search should show <code>Found at 2</code>. It shows <code>Found at 3</code>. Trace it to find the bug, then fix it.</p>",
             CODES + ["while i < n and not found:", "    if nums[i] == want:", "        found = True", "    i = i + 1", "print(\"Found at\", i)"],
             "Trace i. When the match is found, does i still go up by one? It should only go up when there is no match.",
             CODES + STOP + ["print(\"Found at\", i)"],
             checks=[has("Found at 2"), lacks("Found at 3")]),
        task("Your turn: count the swaps",
             "<p>Add a counter to a bubble sort to see how much work it does.</p><ul><li>Sort the list <code>s</code> into ascending order with a bubble sort.</li><li>Count every swap in a variable called <code>swaps</code>.</li><li>After the sort, show the list, then <code>Swaps: </code> and the count.</li></ul><p>Trace it on paper first if you want to check your answer. Submit looks for <code>[1, 2, 4, 5]</code> and <code>Swaps: 4</code>.</p>",
             ["s = [5, 1, 4, 2]", "swaps = 0", "# Sort and count the swaps", ""],
             "Use the bubble sort from this section. Inside the if, after the swap, add 1 to swaps.",
             ["s = [5, 1, 4, 2]", "swaps = 0", *bubble("s"), "            swaps = swaps + 1", "print(s)", "print(\"Swaps:\", swaps)"],
             checks=[has("[1, 2, 4, 5]"), has("Swaps 4"), code_lacks(r"\bsort", "Does not use sort()", "Write the sort yourself, without sort() or sorted().")]),
    ]}

# ---------------------------------------------------------------- Lesson 7
TEAMS = ["team = [\"Lions\", \"Comets\",", "        \"Owls\", \"Foxes\"]", "pts = [9, 15, 4, 12]"]
SORT_PTS = ["swapped = True", "while swapped:", "    swapped = False", "    for i in range(len(pts) - 1):", "        if pts[i] < pts[i + 1]:", *swap3("pts[i]", "pts[i + 1]", "            ")]
SWAP_TEAM = swap3("team[i]", "team[i + 1]", "            ")
SHOW = ["for i in range(len(team)):", "    print(i + 1, team[i], pts[i])"]
PROJECT_SOLUTION = TEAMS + SORT_PTS + SWAP_TEAM + ["            swapped = True"] + SHOW + [
    "want = input(\"Team: \")", "pos = -1", "for i in range(len(team)):", "    if team[i] == want:", "        pos = i",
    "if pos == -1:", "    print(\"Not found\")", "else:", "    print(\"Place:\", pos + 1)"]

L7 = {
    "id": "search-sort-quiz-and-project",
    "title": "Section 6 Quiz and Project",
    "summary": "Check what you know about searching, swapping, bubble sort and trace tables. Then build the sports leaderboard.",
    "steps": [
        {"type": "learn", "title": "Section 6 review",
         "html": "<p>Time to check what you have learned in Section 6.</p><ol><li>Answer four quiz questions.</li><li>Complete a trace table and a program with gaps.</li><li>See how the leaderboard fits together.</li><li>Find a bug.</li><li>Build the section project: the sports leaderboard.</li></ol><p>If you get stuck, go back to the lesson and read it again.</p>",
         "cheat": [{"code": "search  swap  sort  trace", "say": "The four skills from Section 6."}]},
        quiz("A linear search looks for a value that is not in a list of 8 elements. How many elements does it check?",
             ["8", "1", "4", "0"],
             "The value is never found, so the search has to check every element before it can say not found."),
        tf("A bubble sort is always finished after one pass.", False,
           "One pass only moves the largest value to the end. The sort keeps doing passes until a pass makes no swaps."),
        predict(["x = [4, 1, 3]", "temp = x[0]", "x[0] = x[1]", "x[1] = temp", "print(x)"],
                ["[1, 4, 3]", "[1, 1, 3]", "[4, 1, 3]", "[3, 1, 4]"],
                "temp saves 4. x[0] becomes 1, then x[1] gets the 4 back. The first two elements have swapped."),
        quiz("Which line swaps the values of a and b in Python?",
             ["a, b = b, a", "a = b", "a = b and b = a", "swap(a, b)"],
             "a, b = b, a swaps them in one line. a = b on its own loses the old value of a. Python has no built-in swap function."),
        trace("Trace this search. It does not stop at the first match.",
              ["names = [\"Kim\", \"Leo\", \"Kim\"]", "pos = -1", "for i in range(len(names)):", "    if names[i] == \"Kim\":", "        pos = i", "print(pos)"],
              ["i", "pos", "OUTPUT"],
              [["", "-1", ""], ["0", "0", ""], ["1", "", ""], ["2", "2", ""], ["", "", "2"]],
              "Kim is at index 0, so pos becomes 0. Leo does not match. Kim is at index 2 too, so pos becomes 2. A for loop checks every element, so this search finds the last match."),
        fill("Sort the leaderboard: complete the swap of both parallel arrays.",
             ["if pts[i] [[<]] pts[i + 1]:", "    t = pts[i]", "    pts[i] = pts[i + 1]", "    pts[i + 1] = t", "    t = [[team]][i]", "    team[i] = team[i + 1]", "    team[i + 1] = [[t]]"],
             [">", "pts", "temp"],
             "< sorts in descending order, so the most points come first. The same swap is done on team, so each name stays with its points."),
        {"type": "learn", "title": "How the leaderboard fits together",
         "html": "<p>The leaderboard keeps two parallel arrays: <code>team</code> and <code>pts</code>. When the sort swaps two points, it must swap the two team names at the same indexes too.</p><p>Once the lists are sorted, index 0 is first place. So a linear search for a team gives its place: the index + 1.</p>",
         "remember": ["When sorting parallel arrays, swap both lists together.",
                      "Sort first, then the index shows the place.",
                      "Plan the parts, then build and test one at a time."],
         "code": ["team = [\"Lions\", \"Comets\"]", "pts = [9, 15]", "if pts[0] < pts[1]:", *swap3("pts[0]", "pts[1]", "    "), *swap3("team[0]", "team[1]", "    "), "print(team, pts)"],
         "after": "<p>The program shows <code>['Comets', 'Lions'] [15, 9]</code>. Comets and their 15 points moved together.</p>",
         "cheat": [{"code": "temp = team[i]", "say": "Sorting parallel arrays: swap the other list too."}],
         "image": img("parallel-swap", "Parallel arrays team (Lions, Comets, Owls, Foxes) and pts (9, 15, 4, 12). For a descending sort, 9 is less than 15, so index 0 and index 1 are swapped in both lists, giving Comets 15 then Lions 9. If only pts were swapped, Lions would get Comets' points", 470)},
        task("Spot the bug: the wrong winners",
             "<p>This leaderboard should show <code>1 Comets 15</code> at the top. It shows <code>1 Lions 15</code>. The points are in order, but the team names are wrong. Find the bug and fix it.</p>",
             TEAMS + SORT_PTS + ["            swapped = True"] + SHOW,
             "The sort swaps pts, but what happens to team? Add a second swap for team[i] and team[i + 1].",
             TEAMS + SORT_PTS + SWAP_TEAM + ["            swapped = True"] + SHOW,
             checks=[has("1 Comets 15"), has("2 Foxes 12"), has("4 Owls 4")]),
        task("Project: the sports leaderboard",
             "<p>Build the leaderboard for a school sports league. The <code>team</code> and <code>pts</code> lists are in the code.</p><ul><li>Sort both lists with a bubble sort, so the most points come first. Swap the team names too.</li><li>Show each place, team and points, for example <code>1 Comets 15</code>.</li><li>Ask <code>Team: </code> and search for that team.</li><li>Show <code>Place: </code> and its place (the index + 1), or <code>Not found</code> if the team is not in the league.</li></ul><p>Submit runs three tests. Read the table to see which kind of test data each one uses.</p><p><strong>Extra challenge:</strong> make the search work even if the user types <code>foxes</code> in small letters.</p>",
             TEAMS + ["# Sort: most points first", "# Show each place", "# Ask for a team and search", ""],
             "Work in order. Copy the bubble sort, use < and add the swap of team. Then a for loop shows each place. Last, the search from Lesson 2 with pos = -1.",
             PROJECT_SOLUTION, project=True,
             image=img("leaderboard-plan", "A structure diagram for the sports leaderboard. It splits into three parts: sort (most points first, swapping the team names too), show (each place, such as 1 Comets 15) and search (ask for a team and show its place). Team and points are parallel arrays. The program uses a bubble sort, then a linear search", 450),
             checks=[code_lacks(r"\bsort", "Does not use sort()", "Write the bubble sort yourself, without sort() or sorted()."),
                     code_has(r"team\[i\s*\+\s*1\]", "Swaps the team names too", "Swap team[i] and team[i + 1] when you swap the points.")],
             tests=[{"name": "A team in the middle", "kind": "normal", "inputs": ["Foxes"],
                     "checks": [has("1 Comets 15"), has("2 Foxes 12"), has("3 Lions 9"), has("4 Owls 4"), has("Place 2")]},
                    {"name": "The top team", "kind": "extreme", "inputs": ["Comets"],
                     "checks": [has("1 Comets 15"), has("Place 1"), lacks("Not found")]},
                    {"name": "A team not in the league", "kind": "abnormal", "inputs": ["Bears"],
                     "checks": [has("Not found"), lacks("Place")]}]),
    ]}

SECTION = {"lessons": [L1, L2, L3, L4, L5, L6, L7]}

if __name__ == "__main__":
    OUT.write_text(json.dumps(SECTION, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(len(l["steps"]) for l in SECTION["lessons"])
    print("wrote", OUT, "-", len(SECTION["lessons"]), "lessons,", n, "steps")
