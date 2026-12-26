"""Writes content/python-course-2/section-11.json: Python Course 2, Section 11 "Final Project" (the House Cup).

Run:  python3 scripts/make_python2_section11.py   (then python3 generate.py)
Edit the lessons here and run it again; do not hand-edit the JSON.
Diagrams come from scripts/make_python2_diagrams_s11.py. The step helpers are those of scripts/make_python2_section10.py.
One program grows through the section. Each part is a block below (LOAD, FIND, SAVE ...), so every lesson and the notes page show the same code.
Rules: correct quiz answer first (generate.py shuffles), True before False, code and pseudocode lines of 30 characters or fewer,
no fill gap next to a square bracket. "choice": two projects in a row, and passing one of them is enough (js/py-course.js).
"""
import json
import re
import sys
from pathlib import Path

from make_python2_section10 import (AR, MAX, T, all_lines, cheat, code_has, code_lacks, fill, has, img, lacks, learn, predict, pre, quiz,
                                    task, term, tf, trace, ul)

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "section-11.json"

DATA = ["Ana,Red,8", "Ben,Blue,6", "Cy,Green,9", "Dee,Red,4", "Eli,Blue,7"]
FILES = {"results.txt": DATA}


def files_test(name, kind, inputs, checks, rows=None):
    t = {"name": name, "kind": kind, "inputs": inputs, "checks": checks}
    if rows is not None:
        t["vfiles"] = {"results.txt": rows}
    return t


def file_has(name, text):
    shown = text.replace("\n", " then ")
    return {"type": "file_has", "name": name, "text": text, "label": f"{name} holds {shown}",
            "fail": f"{name} should hold {shown}. Look at the Files panel after you run your program."}


def call(fn, args, expect):
    shown = ", ".join(json.dumps(a) for a in args)
    return {"type": "call", "fn": fn, "args": args, "expect": expect, "label": f"{fn}({shown}) returns {expect}", "fail": "The function gave the wrong answer."}


def vf(step, files=None):
    step["vfiles"] = files or FILES
    return step


def table(head, rows):
    return ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


# ---------------------------------------------------------------- The parts of the House Cup program
TOP = ["FILE = \"results.txt\"", "houses = [\"Red\", \"Blue\",", "          \"Green\"]", "names = []", "teams = []", "pts = []"]
LOAD = ["def load():", "    f = open(FILE, \"r\")", "    for line in f:", "        rec = line.strip()", "        p = rec.split(\",\")",
        "        names.append(p[0])", "        teams.append(p[1])", "        pts.append(int(p[2]))", "    f.close()"]
GET_NAME = ["def get_name():", "    n = input(\"Name: \")", "    while n == \"\" or \",\" in n:", "        print(\"Invalid\")", "        n = input(\"Name: \")", "    return n"]
GET_HOUSE = ["def get_house():", "    h = input(\"House: \")", "    while h not in houses:", "        print(\"Invalid\")", "        h = input(\"House: \")", "    return h"]
GET_POINTS = ["def get_points():", "    while True:", "        p = input(\"Points: \")", "        if p.isdigit():", "            p = int(p)", "            if p <= 10:",
              "                return p", "        print(\"Invalid\")"]
ADD = ["def add():", "    names.append(get_name())", "    teams.append(get_house())", "    pts.append(get_points())", "    print(\"Added\")"]
FIND = ["def find():", "    who = input(\"Find: \")", "    found = False", "    for i in range(len(pts)):", "        if names[i] == who:", "            found = True",
        "            h = teams[i]", "            print(h, pts[i])", "    if not found:", "        print(\"Not found\")"]
HOUSE_TOTAL = ["def house_total(h):", "    t = 0", "    for i in range(len(pts)):", "        if teams[i] == h:", "            t = t + pts[i]", "    return t"]
TOTALS = ["def totals():", "    best = 0", "    for h in houses:", "        t = house_total(h)", "        print(h, t)", "        if t > best:", "            best = t",
          "    for h in houses:", "        t = house_total(h)", "        if t == best:", "            print(\"Winner\", h)"]
SWAP = ["def swap(a, i):", "    t = a[i]", "    a[i] = a[i + 1]", "    a[i + 1] = t"]
SORT = ["def sort_all():", "    n = len(pts) - 1", "    swapped = True", "    while swapped:", "        swapped = False", "        for i in range(n):", "            a = pts[i]",
        "            b = pts[i + 1]", "            if a < b:", "                swap(pts, i)", "                swap(names, i)", "                swap(teams, i)",
        "                swapped = True"]
SHOW = ["def show():", "    sort_all()", "    for i in range(len(pts)):", "        n = names[i]", "        p = pts[i]", "        print(i + 1, n, p)"]
SAVE = ["def save():", "    f = open(FILE, \"w\")", "    for i in range(len(pts)):", "        n = names[i]", "        h = teams[i]", "        p = pts[i]",
        "        rec = f\"{n},{h},{p}\"", "        f.write(rec + \"\\n\")", "    f.close()", "    print(\"Saved\")"]
MENU = ["def menu():", "    print(\"1 Add  2 Find\")", "    print(\"3 Totals  4 Table\")", "    print(\"5 Save  6 Quit\")"]
MAIN = ["load()", "choice = \"\"", "while choice != \"6\":", "    menu()", "    choice = input(\"Choice: \")", "    if choice == \"1\":", "        add()", "    elif choice == \"2\":",
        "        find()", "    elif choice == \"3\":", "        totals()", "    elif choice == \"4\":", "        show()", "    elif choice == \"5\":", "        save()",
        "    elif choice != \"6\":", "        print(\"Invalid\")", "print(\"Goodbye\")"]


def program(*parts):
    """Join the parts with an empty line between them."""
    out = []
    for p in parts:
        out += ([""] if out else []) + p
    return out


FULL = program(TOP, LOAD, GET_NAME, GET_HOUSE, GET_POINTS, ADD, FIND, HOUSE_TOTAL, TOTALS, SWAP, SORT, SHOW, SAVE, MENU, MAIN)

# ---------------------------------------------------------------- Lesson 1
STUB = {"add": "Add", "find": "Find", "totals": "Totals", "show": "Table", "save": "Save"}
STUBS = program(*[[f"def {k}():", f"    print(\"{v}: to do\")"] for k, v in STUB.items()])

L1 = {
    "id": "plan-the-house-cup",
    "title": "Plan the House Cup",
    "summary": "Read the scenario, write your success criteria, split the work into jobs, then build a menu that runs from the first day.",
    "steps": [
        learn("Read the scenario",
              "<p>In this section you build <strong>one complete program</strong>. You add one part in each lesson.</p>"
              "<p><strong>Scenario.</strong> A school has three houses: Red, Blue and Green. Students win points for their house. The teacher needs a program that keeps the results and shows which house wins the House Cup.</p>"
              f"<p>First write the <strong>success criteria</strong>.{T} At the end you use the same list to check your work.</p>",
              after=ul("Keeps the results in a file", "Adds a new result and refuses wrong data", "Finds one student", "Shows the total for each house, and the winner",
                       "Shows a table with the most points first"),
              cheat=[cheat("Shows the winning house", "One success criterion: short, and easy to test.")],
              image=img("cup-criteria", "The House Cup scenario on the left: three houses, Red, Blue and Green, and students who win points. An arrow leads to the success criteria on the right: keeps results in a file, adds a result, finds a student, shows house totals and the winner, shows a sorted table", 430),
              terms=[term("Success criteria", "A list of what the program must do. You use it to check that you have finished.", eg="Shows the winning house", mark="Shows")]),
        learn("Split it into jobs",
              "<p>The program is too big to write in one go. Split it into small jobs. Each job becomes one procedure.</p>",
              after=ul("<code>load()</code> runs once, at the start.", "The menu calls <code>add()</code>, <code>find()</code>, <code>totals()</code>, <code>show()</code> and <code>save()</code>.",
                       "The data is in three parallel lists: <code>names</code>, <code>teams</code> and <code>pts</code>."),
              cheat=[cheat("names, teams, pts", "Three parallel lists. The same index is the same student.")],
              image=img("cup-structure", "A structure diagram for the House Cup. The top box splits into load, which runs once at the start, and the menu loop. The menu loop splits into five jobs: add, find, totals, show and save. Under them are the three parallel lists names, teams and pts", 430)),
        quiz("Which of these is a good success criterion for the House Cup?",
             ["Shows the total points for each house", "Is a good program", "Uses the variable t", "Is written quickly"],
             "You can test it: run the program and look for three totals. \"Is a good program\" cannot be tested."),
        learn("Use stubs",
              f"<p>A <strong>stub</strong> is a short procedure that only holds a place.{T} It lets you run and test the menu before the real jobs are written.</p>",
              code=["def add():", "    print(\"Add: to do\")", "", "def find():", "    print(\"Find: to do\")", "", "add()", "find()"],
              pseudo=["PROCEDURE Add()", "  OUTPUT \"Add: to do\"", "ENDPROCEDURE", "", "PROCEDURE Find()", "  OUTPUT \"Find: to do\"", "ENDPROCEDURE", "", "CALL Add()", "CALL Find()"],
              after=ul("Run it. It shows <code>Add: to do</code>, then <code>Find: to do</code>.", "Later you change what is inside each procedure. The calls stay the same."),
              cheat=[cheat("def add(): print(\"Add: to do\")", "A stub: replace the print with the real code later.")],
              image=img("cup-stubs", "On the first day every procedure is a stub: add, find, totals, show and save are all to do. After Lesson 3, add and show are done. After Lesson 5, all five are done. Lesson by lesson, each stub is replaced with real code, and the program runs the whole time", 400),
              terms=[term("Stub", "A short procedure that holds a place until you write the real code.", eg="print(\"Add: to do\")", mark="to do")]),
        learn("The main program",
              f"<p>The <strong>main program</strong> is the part that starts the work and calls the procedures.{T} Here it is a menu loop. It repeats until the user types <code>3</code>.</p>",
              code=["def add():", "    print(\"Add: to do\")", "", "choice = \"\"", "while choice != \"3\":", "    print(\"1 Add  3 Quit\")", "    choice = input(\"Choice: \")", "    if choice == \"1\":",
                    "        add()", "    elif choice != \"3\":", "        print(\"Invalid\")", "print(\"Goodbye\")"],
              pseudo=["REPEAT", "  OUTPUT \"1 Add  3 Quit\"", "  INPUT Choice", "  IF Choice = \"1\"", "    THEN", "      CALL Add()", "  ENDIF", "UNTIL Choice = \"3\"", "OUTPUT \"Goodbye\""],
              after=ul("Try <code>1</code>, then <code>8</code>, then <code>3</code>.", "<code>choice</code> starts as an empty string, so the loop runs the first time.",
                       "The choice is text, so compare it with <code>\"1\"</code>, not <code>1</code>.", "The pseudocode uses <code>REPEAT</code>, because the menu always shows at least once."),
              cheat=[cheat("while choice != \"6\":", "Show the menu again until the user quits.")],
              image=img("cup-main-flow", "A flowchart of the main program: load the file, show the menu, input the choice. If the choice is 6, show Goodbye and stop. If not, call one procedure and go back to the menu", 520),
              terms=[term("Main program", "The part that starts the work and calls the procedures.", eg="while choice != \"6\":", mark="while")],
              remember=["Write the success criteria before the code.", "Use stubs, so that the program runs from the first day."]),
        predict(["def load():", "    print(\"Load\")", "", "def show():", "    print(\"Table: to do\")", "", "load()", "for i in range(2):", "    show()"],
                ["Load, then Table: to do, then Table: to do", "Load, then Table: to do", "Table: to do, then Load", "Load, then Load, then Table: to do"],
                "load() is called once. show() is inside the loop, so it runs two times."),
        tf("A program with stubs cannot run until every procedure is finished.", False,
           "A stub is a real procedure. It only shows a message, so the program runs and you can test the menu."),
        fill("Complete the menu loop. It repeats until the user types 6.",
             ["choice = \"\"", "while choice [[!=]] \"6\":", "    choice = [[input]](\"Choice: \")", "    if choice == \"1\":", "        [[add]]()", "print(\"Goodbye\")"],
             ["==", "print", "int"],
             "The loop repeats while the choice is not \"6\". When it is \"1\", the main program calls add()."),
        task("Spot the bug: the menu that never opens",
             "<p>This program should call <code>add()</code> when the user types 1, and stop when the user types 6. It shows only <code>Goodbye</code>. Find the bug and fix it.</p><p>Submit types <code>1</code>, then <code>6</code>.</p>",
             ["def add():", "    print(\"Add: to do\")", "", "choice = \"\"", "while choice == \"6\":", "    choice = input(\"Choice: \")", "    if choice == \"1\":", "        add()", "print(\"Goodbye\")"],
             "What is in choice at the start? Is the condition of the while loop True then?",
             ["def add():", "    print(\"Add: to do\")", "", "choice = \"\"", "while choice != \"6\":", "    choice = input(\"Choice: \")", "    if choice == \"1\":", "        add()", "print(\"Goodbye\")"],
             checks=[has("Add: to do"), has("Goodbye")], inputs=["1", "6"]),
        task("Your turn: the House Cup menu",
             "<p>Build the first version of the House Cup. The procedure <code>menu()</code> and the stub <code>add()</code> are ready.</p>"
             + ul("Write four more stubs: <code>find()</code>, <code>totals()</code>, <code>show()</code> and <code>save()</code>. They show <code>Find: to do</code>, <code>Totals: to do</code>, <code>Table: to do</code> and <code>Save: to do</code>.",
                  "Write the main program: show the menu and ask <code>Choice: </code> until the choice is <code>6</code>.",
                  "1 calls <code>add()</code>, 2 <code>find()</code>, 3 <code>totals()</code>, 4 <code>show()</code> and 5 <code>save()</code>.",
                  "Any other choice shows <code>Invalid</code>. At the end show <code>Goodbye</code>."),
             program(MENU, STUBS[:2], ["# Write four more stubs", "", "# Write the menu loop", ""]),
             "Copy the add() stub four times and change the name and the text. In the loop, use elif for each choice. The last test is elif choice != \"6\".",
             program(MENU, STUBS, MAIN[1:]),
             tests=[files_test("Every choice", "normal", ["1", "2", "3", "4", "5", "6"],
                               [has("Add: to do"), has("Find: to do"), has("Totals: to do"), has("Table: to do"), has("Save: to do"), has("Goodbye"), lacks("Invalid")]),
                    files_test("Quit at once", "extreme", ["6"], [has("Goodbye"), lacks("to do"), lacks("Invalid")]),
                    files_test("Wrong choices", "abnormal", ["7", "add", "3", "6"], [has("Invalid"), has("Totals: to do"), has("Goodbye"), lacks("Add: to do")])]),
    ]}

# ---------------------------------------------------------------- Lesson 2
NO_RESULTS = ["def show():", "    if len(pts) == 0:", "        print(\"No results\")", "    for i in range(len(pts)):", "        n = names[i]", "        h = teams[i]", "        print(n, h, pts[i])"]

L2 = {
    "id": "load-and-show-the-results",
    "title": "Load and Show the Results",
    "summary": "Read results.txt into three parallel lists when the program starts, then show every student.",
    "steps": [
        vf(learn("Look at the data file",
                 f"<p>The results are in a <strong>data file</strong> called <code>results.txt</code>.{T} Each line is one student: the name, the house and the points, with commas between them.</p>",
                 code=["f = open(\"results.txt\", \"r\")", "for line in f:", "    print(line.strip())", "f.close()"],
                 after=ul("Run it. It shows the five lines of the file.", "The first line is <code>Ana,Red,8</code>. Ana won 8 points for Red.", "Every line has the same three fields in the same order."),
                 cheat=[cheat("Ana,Red,8", "One record: name, house, points.")],
                 terms=[term("Data file", "A file that keeps the program's data when the program is closed.", eg="results.txt", mark=".txt")])),
        vf(learn("From one file to three lists",
                 "<p>The program reads the file <strong>once</strong>, at the start. It splits each line and puts each field in its own list.</p>",
                 code=["names = []", "teams = []", "pts = []", "f = open(\"results.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    names.append(p[0])",
                       "    teams.append(p[1])", "    pts.append(int(p[2]))", "f.close()", "print(names)", "print(teams)", "print(pts)"],
                 after=ul("<code>p[0]</code> is the name, <code>p[1]</code> is the house and <code>p[2]</code> is the points.", "Everything in a text file is text. <code>int()</code> changes the points to a number, so you can add them later.",
                          "Index 2 is Cy in <code>names</code>, Green in <code>teams</code> and 9 in <code>pts</code>."),
                 cheat=[cheat("pts.append(int(p[2]))", "Change the points to a number before you store them.")],
                 image=img("cup-file-lists", "The line Cy,Green,9 is split at its commas into three fields. Cy goes to the list names, Green goes to the list teams and 9 goes to the list pts. All three are stored at index 2", 440))),
        quiz("A line is split with p = rec.split(\",\"). What is in p[2] for the line Ben,Blue,6?",
             ["The text \"6\"", "The number 6", "The text \"Blue\"", "The text \"Ben\""],
             "Counting starts at 0, so p[2] is the third field. split() always gives text, so it is \"6\" until int() changes it."),
        trace("Trace this program. It adds up the points from two records. Leave a box empty when nothing changes there.",
              ["total = 0", "for r in [\"Ana,8\", \"Ben,6\"]:", "    p = r.split(\",\")", "    total = total + int(p[1])", "print(total)"],
              ["r", "total", "OUTPUT"], [["", "0", ""], ["Ana,8", "8", None], ["Ben,6", "14", None], [None, None, "14"]],
              "p[1] is the points. int() makes it a number, so the total goes from 0 to 8 to 14."),
        learn("Show every student",
              "<p>To show the results, use one loop and one index. The same index gives you the name, the house and the points of the same student.</p>",
              code=["names = [\"Ana\", \"Ben\"]", "teams = [\"Red\", \"Blue\"]", "pts = [8, 6]", "for i in range(len(pts)):", "    n = names[i]", "    h = teams[i]", "    print(n, h, pts[i])"],
              pseudo=["FOR I " + AR + " 1 TO 2", "  OUTPUT Names[I], Teams[I]", "  OUTPUT Pts[I]", "NEXT I"],
              after=ul("It shows <code>Ana Red 8</code>, then <code>Ben Blue 6</code>.", "If the file is empty, <code>len(pts)</code> is 0 and the loop does not run. Show a message, so the user knows why."),
              cheat=[cheat("for i in range(len(pts)):", "Go through all three lists with one index.")],
              remember=["Load the file once, at the start.", "The same index in each list belongs to the same student."]),
        predict(["names = [\"Ana\", \"Ben\", \"Cy\"]", "pts = [8, 6, 9]", "for i in range(len(pts)):", "    p = pts[i]", "    if p > 7:", "        print(names[i], p)"],
                ["Ana 8, then Cy 9", "Ana 8, then Ben 6, then Cy 9", "Cy 9", "Ben 6"],
                "The loop looks at every index. Only 8 and 9 are more than 7, so it shows Ana and Cy."),
        fill("Complete the code that stores one record in the three lists.",
             ["rec = \"Dee,Red,4\"", "p = rec.[[split]](\",\")", "names.append(p[0])", "teams.[[append]](p[1])", "pts.append([[int]](p[2]))"],
             ["str", "strip", "len"],
             "split() cuts the record at the commas, append() adds a field to a list, and int() changes the points to a number."),
        vf(task("Spot the bug: the total that crashes",
                "<p>This program should show <code>Total: 34</code>, all the points in the file. It stops with a <code>TypeError</code>. Find the bug and fix it.</p>",
                ["pts = []", "f = open(\"results.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    pts.append(p[2])", "f.close()", "total = 0", "for x in pts:",
                 "    total = total + x", "print(\"Total:\", total)"],
                "Python cannot add a number and text. Where should the text become a number?",
                ["pts = []", "f = open(\"results.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    pts.append(int(p[2]))", "f.close()", "total = 0", "for x in pts:",
                 "    total = total + x", "print(\"Total:\", total)"],
                checks=[has("Total: 34")])),
        vf(task("Your turn: load() and show()",
                "<p>Write two parts of the House Cup.</p>"
                + ul("<code>load()</code> reads <code>FILE</code> and fills the three lists. The points must be numbers.",
                     "<code>show()</code> shows one line for each student, such as <code>Ana Red 8</code>.",
                     "If there are no students, <code>show()</code> shows <code>No results</code>.")
                + "<p>The tests use different files, and one of them is empty.</p>",
                TOP + ["", "def load():", "    # read FILE into the lists", "    print(\"Load: to do\")", "", "def show():", "    # one line per student", "    print(\"Table: to do\")", "", "load()", "show()"],
                "In load(), open the file, loop through its lines, strip, split and append three times. In show(), test len(pts) == 0 first, then use one loop.",
                program(TOP, LOAD, NO_RESULTS, ["load()", "show()"]),
                tests=[files_test("Five students", "normal", [], [has("Ana Red 8"), has("Cy Green 9"), has("Eli Blue 7"), lacks("No results")]),
                       files_test("One student", "extreme", [], [has("Kit Green 0"), lacks("No results"), lacks("Ana")], rows=["Kit,Green,0"]),
                       files_test("An empty file", "extreme", [], [has("No results"), lacks("Ana")], rows=[])])),
    ]}

# ---------------------------------------------------------------- Lesson 3
L3 = {
    "id": "add-a-result-safely",
    "title": "Add a Result Safely",
    "summary": "Check the name, the house and the points before they go into the lists, so that wrong data never gets in.",
    "steps": [
        learn("Check the name",
              "<p>One wrong value can break the whole program. So check every input <strong>before</strong> you store it.</p>"
              "<p>A name must not be empty. It must not have a comma either, because the file uses commas between the fields.</p>",
              code=GET_NAME + ["", "print(\"Hello\", get_name())"],
              pseudo=["INPUT Name", "WHILE Name = \"\" DO", "  OUTPUT \"Invalid\"", "  INPUT Name", "ENDWHILE"],
              after=ul("Try an empty name, then <code>Fay,Lee</code>, then <code>Fay</code>.", "The function only returns a name that is safe to store.",
                       "The pseudocode shows the presence check. The Python also looks for a comma."),
              cheat=[cheat("while n == \"\" or \",\" in n:", "Ask again if the name is empty or has a comma.")],
              image=img("cup-checks", "Three inputs go through three checks before they are stored. The name must not be empty and must not have a comma. The house must be in the list houses. The points must be a whole number from 0 to 10. A wrong value shows Invalid and the program asks again", 440)),
        quiz("The program saves the name Fay,Lee without a check. What happens when it loads the line Fay,Lee,Green,3?",
             ["The fields move: p[1] is Lee, not Green", "Python removes the extra comma", "The student gets two houses", "Nothing changes, the line is correct"],
             "split(\",\") cuts at every comma, so there are four fields. p[2] is now Green, and int(\"Green\") stops the program with a ValueError."),
        learn("Check the house",
              "<p>There are only three houses. Keep them in a list and test if the answer is <code>in</code> the list.</p>",
              code=["houses = [\"Red\", \"Blue\",", "          \"Green\"]", ""] + GET_HOUSE + ["", "print(get_house())"],
              pseudo=["INPUT House", "WHILE House <> \"Red\" AND", "  House <> \"Blue\" AND", "  House <> \"Green\" DO", "  OUTPUT \"Invalid\"", "  INPUT House", "ENDWHILE"],
              after=ul("Try <code>Pink</code>, then <code>red</code>, then <code>Red</code>.", "<code>red</code> is refused, because Python sees small and capital letters as different.",
                       "If the school gets a fourth house, you only change the list."),
              cheat=[cheat("while h not in houses:", "Ask again until the house is in the list.")]),
        learn("Check the points",
              "<p>Points must be a whole number from 0 to 10. There are two checks: is it a whole number, and is it in the range?</p>",
              code=GET_POINTS + ["", "print(get_points())"],
              after=ul("Try <code>ten</code>, <code>-1</code> and <code>11</code>. Then try <code>10</code>.", "<code>isdigit()</code> is <code>False</code> for <code>ten</code> and for <code>-1</code>, so there is no crash and no negative number.",
                       "<code>return</code> ends the function, so it also ends the loop."),
              cheat=[cheat("if p.isdigit():", "True only when every character is a digit.")],
              image=img("cup-points-line", "A number line for the points. 0 to 10 is accepted. -1 and 11 are refused. 0 and 10 are extreme data, -1 and 11 are boundary data, 5 is normal data and the word ten is abnormal data", 380),
              remember=["Check every input before you store it.", "Do not allow a comma in a name, because the comma separates the fields."]),
        predict(["for t in [\"10\", \"11\", \"-1\"]:", "    ok = t.isdigit()", "    if ok and int(t) <= 10:", "        print(t, \"yes\")", "    else:", "        print(t, \"no\")"],
                ["10 yes, then 11 no, then -1 no", "10 yes, then 11 no, then -1 yes", "10 no, then 11 no, then -1 no", "10 yes, then 11 yes, then -1 no"],
                "10 is a whole number and not more than 10. 11 is too big. isdigit() is False for -1, because of the minus sign."),
        quiz("Points can be 0 to 10. Which value is boundary data that the program should refuse?",
             ["11", "10", "5", "ten"],
             "11 is just outside the range. 10 is extreme data and is accepted, 5 is normal and the word ten is abnormal."),
        fill("Complete the function that checks the house.",
             ["def get_house():", "    h = input(\"House: \")", "    while h [[not]] in houses:", "        print(\"Invalid\")", "        h = [[input]](\"House: \")", "    [[return]] h"],
             ["print", "is", "break"],
             "The loop repeats while the house is not in the list. It must ask again inside the loop, or it never ends. Then the function returns the house."),
        task("Spot the bug: nobody can get 10",
             "<p>A student can win 0 to 10 points, but this program does not accept 10. Find the bug and fix it.</p>",
             ["def get_points():", "    while True:", "        p = input(\"Points: \")", "        if p.isdigit():", "            p = int(p)", "            if p < 10:", "                return p", "        print(\"Invalid\")", "",
              "print(\"Stored:\", get_points())"],
             "Is 10 < 10 True or False?",
             GET_POINTS + ["", "print(\"Stored:\", get_points())"],
             tests=[files_test("10 points", "extreme", ["10"], [has("Stored: 10"), lacks("Invalid")]),
                    files_test("Just outside the range", "boundary", ["11", "9"], [has("Invalid"), has("Stored: 9")])]),
        task("Your turn: add()",
             "<p>Write the part that adds a student. <code>get_name()</code> is ready.</p>"
             + ul("<code>get_house()</code> asks <code>House: </code> until the house is in the list <code>houses</code>.",
                  "<code>get_points()</code> asks <code>Points: </code> until it gets a whole number from 0 to 10, and returns a number.",
                  "Both show <code>Invalid</code> for a wrong answer.",
                  "<code>add()</code> puts the three values in the three lists, then shows <code>Added</code>.")
             + "<p>The lines at the bottom show what is stored. Do not change them. <code>pts[i] + 0</code> only works if the points are a number.</p>",
             TOP[1:] + [""] + GET_NAME + ["", "# Write get_house()", "", "# Write get_points()", "", "def add():", "    print(\"Add: to do\")", "", "add()", "for i in range(len(pts)):", "    n = names[i]", "    h = teams[i]",
                                          "    print(n, h, pts[i] + 0)"],
             "Write the two functions first. In add(), append what each function returns: names.append(get_name()).",
             TOP[1:] + [""] + program(GET_NAME, GET_HOUSE, GET_POINTS, ADD, ["add()", "for i in range(len(pts)):", "    n = names[i]", "    h = teams[i]", "    print(n, h, pts[i] + 0)"]),
             tests=[files_test("A good result", "normal", ["Fay", "Green", "3"], [has("Added"), has("Fay Green 3"), lacks("Invalid")]),
                    files_test("Wrong data first", "abnormal", ["", "Gus", "Pink", "Blue", "ten", "7"], [has("Invalid"), has("Added"), has("Gus Blue 7")]),
                    files_test("0 points", "extreme", ["Hal", "Red", "0"], [has("Hal Red 0"), lacks("Invalid")]),
                    files_test("10 points", "extreme", ["Ivy", "Red", "10"], [has("Ivy Red 10"), lacks("Invalid")]),
                    files_test("Just outside 0 to 10", "boundary", ["Jon", "Green", "11", "-1", "9"], [has("Invalid"), has("Jon Green 9")])]),
    ]}

# ---------------------------------------------------------------- Lesson 4
THREE = ["houses = [\"Red\", \"Blue\",", "          \"Green\"]"]
L4 = {
    "id": "find-a-student-find-the-winner",
    "title": "Find a Student, Find the Winner",
    "summary": "Search for one student, add up the points of each house, and find the winner, even when two houses have the same total.",
    "steps": [
        learn("Find a student",
              "<p>Use a linear search. Look at each name in turn. The flag <code>found</code> remembers if the name was there.</p>",
              code=["names = [\"Ana\", \"Ben\", \"Cy\"]", "teams = [\"Red\", \"Blue\", \"Red\"]", "pts = [8, 6, 9]", ""] + FIND + ["", "find()"],
              pseudo=["INPUT Who", "Found " + AR + " FALSE", "FOR I " + AR + " 1 TO 3", "  IF Names[I] = Who", "    THEN", "      Found " + AR + " TRUE", "      OUTPUT Teams[I], Pts[I]", "  ENDIF", "NEXT I",
                      "IF Found = FALSE", "  THEN", "    OUTPUT \"Not found\"", "ENDIF"],
              after=ul("Try <code>Cy</code>. It shows <code>Red 9</code>. Then run it again and try <code>Zoe</code>.", "The test for <code>Not found</code> is <strong>after</strong> the loop. Only then has the program looked at every name.",
                       "The search does not stop at the first match, so it shows two students with the same name."),
              cheat=[cheat("if not found:", "After the loop: the name was not in the list.")],
              image=img("cup-search", "A linear search for Cy in the list Ana, Ben, Cy. Index 0 is not Cy, index 1 is not Cy, index 2 is Cy, so found becomes True. The same index gives Red and 9 from the other two lists", 400)),
        quiz("Where should the program show \"Not found\"?",
             ["After the loop, if the flag is still False", "Inside the loop, in an else", "Before the loop starts", "Each time a name does not match"],
             "Inside the loop, the message shows for every name that does not match. After the loop, the program knows that it has looked at all the names."),
        learn("The total for one house",
              f"<p>To find the winner you need a <strong>group total</strong> for each house.{T} Go through all the students, but only add the points when the house matches.</p>",
              code=["teams = [\"Red\", \"Blue\", \"Red\"]", "pts = [8, 6, 4]", ""] + HOUSE_TOTAL + ["", "print(house_total(\"Red\"))", "print(house_total(\"Blue\"))"],
              pseudo=["T " + AR + " 0", "FOR I " + AR + " 1 TO 3", "  IF Teams[I] = \"Red\"", "    THEN", "      T " + AR + " T + Pts[I]", "  ENDIF", "NEXT I", "OUTPUT T"],
              after=ul("Red has 8 and 4, so it shows <code>12</code>. Blue shows <code>6</code>.", "One function works for every house, because the house is a parameter."),
              cheat=[cheat("if teams[i] == h: t = t + pts[i]", "Add the points only when the house matches.")],
              image=img("cup-group-total", "Five students with their houses and points: Ana Red 8, Ben Blue 6, Cy Green 9, Dee Red 4, Eli Blue 7. The two Red rows are marked and add up to 12", 420),
              terms=[term("Group total", "The total for one group only, not for everybody.", eg="Red 12", mark="12")]),
        trace("Trace the group total for Red. Leave a box empty when nothing changes there.",
              ["teams = [\"Red\", \"Blue\", \"Red\"]", "pts = [8, 6, 4]", "t = 0", "for i in range(3):", "    if teams[i] == \"Red\":", "        t = t + pts[i]", "print(t)"],
              ["i", "t", "OUTPUT"], [["", "0", ""], ["0", "8", None], ["1", None, None], ["2", "12", None], [None, None, "12"]],
              "At i = 1 the house is Blue, so t does not change. At i = 2 the house is Red again, so 4 is added."),
        learn("The winner, and a tie",
              f"<p>Two houses can have the same best total. This is a <strong>tie</strong>.{T} Then both houses win.</p>"
              "<p>Use two loops. The first loop finds the best total. The second loop shows <strong>every</strong> house with that total.</p>",
              code=THREE + ["sums = [12, 13, 13]", "best = 0", "for t in sums:", "    if t > best:", "        best = t", "for i in range(3):", "    if sums[i] == best:", "        h = houses[i]", "        print(\"Winner\", h)"],
              pseudo=["Best " + AR + " 0", "FOR I " + AR + " 1 TO 3", "  IF Sums[I] > Best", "    THEN", "      Best " + AR + " Sums[I]", "  ENDIF", "NEXT I", "FOR I " + AR + " 1 TO 3", "  IF Sums[I] = Best", "    THEN",
                      "      OUTPUT Houses[I]", "  ENDIF", "NEXT I"],
              after=ul("It shows <code>Winner Blue</code> and <code>Winner Green</code>.", "Change the last 13 to 9 and run it again. Now only Blue wins."),
              cheat=[cheat("if t == best: print(\"Winner\", h)", "In a second loop, so that a tie shows every winner.")],
              image=img("cup-tie", "Three bars show the house totals: Red 12, Blue 13 and Green 13. Loop 1 finds the best total, 13. Loop 2 shows every house with 13, so Blue and Green both win", 430),
              terms=[term("Tie", "Two or more have the same best total.", eg="Blue 13, Green 13", mark="13")],
              remember=["A search needs a \"Not found\" answer.", "Check for a tie before you name one winner."]),
        quiz("Why does the program need two loops to show the winner?",
             ["It must know the best total before it can compare each house with it", "One loop can only go round three times", "Python does not allow an if in the first loop", "The second loop sorts the houses"],
             "In the first loop the best total can still change. When the loop ends, best is final, so the second loop can find every house that has it."),
        predict(["best = 0", "win = \"\"", "for t in [8, 5, 8]:", "    if t > best:", "        best = t", "        win = win + \"*\"", "print(best, win)"],
                ["8 *", "8 **", "5 *", "8 ***"],
                "The first 8 is more than 0. The second 8 is not more than 8, so the if is False. One loop with > misses the tie."),
        fill("Complete the function that finds the total for one house.",
             ["def house_total(h):", "    t = [[0]]", "    for i in range(len(pts)):", "        if teams[i] [[==]] h:", "            t = t + pts[i]", "    [[return]] t"],
             ["1", "=", "print"],
             "The total starts at 0. == compares the house with the parameter h. return gives the answer back after the loop."),
        task("Spot the bug: the totals that grow",
             "<p>This program should show <code>Red 12</code>, <code>Blue 13</code> and <code>Green 9</code>. The last two are too big. Find the bug and fix it.</p>",
             ["houses = [\"Red\", \"Blue\",", "          \"Green\"]", "teams = [\"Red\", \"Blue\",", "         \"Green\", \"Red\",", "         \"Blue\"]", "pts = [8, 6, 9, 4, 7]", "t = 0", "for h in houses:", "    for i in range(5):", "        if teams[i] == h:", "            t = t + pts[i]", "    print(h, t)"],
             "The total must start again for each house. Where should t = 0 be?",
             ["houses = [\"Red\", \"Blue\",", "          \"Green\"]", "teams = [\"Red\", \"Blue\",", "         \"Green\", \"Red\",", "         \"Blue\"]", "pts = [8, 6, 9, 4, 7]", "for h in houses:", "    t = 0", "    for i in range(5):", "        if teams[i] == h:", "            t = t + pts[i]", "    print(h, t)"],
             checks=[has("Red 12"), has("Blue 13"), has("Green 9")]),
        vf(task("Your turn: house_total() and totals()",
                "<p><code>load()</code> is ready. Write two more parts.</p>"
                + ul("<code>house_total(h)</code> <strong>returns</strong> the total points of one house.",
                     "<code>totals()</code> shows each house with its total, such as <code>Red 12</code>.",
                     "Then it shows the winner, such as <code>Winner Blue</code>. In a tie it shows one line for each winner."),
                program(TOP, LOAD, ["def house_total(h):", "    # add the points of h", "    return 0"], ["def totals():", "    # show each total", "    # then every winner", "    print(\"Totals: to do\")"], ["load()", "totals()"]),
                "In totals(), use for h in houses two times. The first loop shows the total and finds the best one. The second loop shows the winners.",
                program(TOP, LOAD, HOUSE_TOTAL, TOTALS, ["load()", "totals()"]),
                tests=[files_test("Blue wins", "normal", [], [call("house_total", ["Red"], 12), has("Red 12"), has("Blue 13"), has("Green 9"), has("Winner Blue"), lacks("Winner Red")]),
                       files_test("A tie", "normal", [], [call("house_total", ["Green"], 5), has("Winner Red"), has("Winner Blue"), lacks("Winner Green")], rows=["Ana,Red,8", "Ben,Blue,8", "Cy,Green,5"]),
                       files_test("Only one house has results", "extreme", [], [call("house_total", ["Red"], 0), has("Green 10"), has("Red 0"), has("Winner Green"), lacks("Winner Blue")], rows=["Kit,Green,10"])])),
    ]}

# ---------------------------------------------------------------- Lesson 5
L5 = {
    "id": "sort-and-save",
    "title": "Sort and Save",
    "summary": "Sort three lists together with a bubble sort, most points first, then save the results back to the file.",
    "steps": [
        learn("Swap in all three lists",
              "<p>The table shows the most points first, so the lists must be sorted. But the three lists belong together. If you swap two items in one list, swap the same two in the others.</p>"
              "<p>A small procedure does the swap for any list.</p>",
              code=SWAP + ["", "names = [\"Ben\", \"Cy\"]", "pts = [6, 9]", "swap(pts, 0)", "swap(names, 0)", "print(names)", "print(pts)"],
              after=ul("It shows <code>['Cy', 'Ben']</code> and <code>[9, 6]</code>. Cy still has 9 points.", "<code>a</code> is the list and <code>i</code> is the index of the first item.",
                       "A procedure can change the items of a list that you give it."),
              cheat=[cheat("swap(pts, i)", "Swap item i with the next one. Do it in every list.")],
              image=img("cup-swap-three", "Before the swap: Ben, Blue, 6 at index 0 and Cy, Green, 9 at index 1. The same two items are swapped in names, teams and pts. After the swap Cy, Green, 9 is at index 0 and Ben, Blue, 6 is at index 1", 440)),
        quiz("A program sorts pts but does not swap the names. What is wrong with the table?",
             ["The points are next to the wrong names", "The points are not sorted", "Some names are lost", "The program stops with an error"],
             "The points move and the names stay. Every name is still there, but it is beside the points of another student. There is no error message, so this is a logic error."),
        learn("Sort the results",
              "<p>This is the bubble sort from Section 6. It goes round until a whole pass makes no swap.</p>",
              code=["names = [\"Ana\", \"Ben\", \"Cy\"]", "teams = [\"Red\", \"Blue\", \"Red\"]", "pts = [6, 8, 9]", ""] + SWAP + [""] + SORT + ["", "sort_all()", "print(names)", "print(pts)"],
              pseudo=["REPEAT", "  Swapped " + AR + " FALSE", "  FOR I " + AR + " 1 TO 2", "    IF Pts[I] < Pts[I + 1]", "      THEN", "        Temp " + AR + " Pts[I]", "        Pts[I] " + AR + " Pts[I + 1]", "        Pts[I + 1] " + AR + " Temp",
                      "        Swapped " + AR + " TRUE", "    ENDIF", "  NEXT I", "UNTIL Swapped = FALSE"],
              after=ul("It shows <code>['Cy', 'Ben', 'Ana']</code> and <code>[9, 8, 6]</code>.", "<code>a &lt; b</code> puts the biggest first. For the smallest first, use <code>&gt;</code>.",
                       "The pseudocode shows the swap for one list. The names and the houses are swapped in the same way."),
              cheat=[cheat("if a < b: swap", "Most points first. Use > for the smallest first.")]),
        trace("Trace one pass of the sort. The first row shows the list at the start. Leave a box empty when nothing changes there.",
              ["pts = [6, 8, 9]", "for i in range(2):", "    if pts[i] < pts[i + 1]:", "        t = pts[i]", "        pts[i] = pts[i + 1]", "        pts[i + 1] = t", "print(pts[0])"],
              ["i", "pts[0]", "pts[1]", "pts[2]", "OUTPUT"], [["", "6", "8", "9", ""], ["0", "8", "6", None, None], ["1", None, "9", "6", None], [None, None, None, None, "8"]],
              "After one pass the smallest number, 6, is at the end. The list is 8, 9, 6. It needs one more pass with a swap, and then a pass with no swaps."),
        vf(learn("Save the results",
                 "<p>The lists are lost when the program closes. To keep the results, write every student back to the file.</p>",
                 code=["names = [\"Cy\", \"Ana\"]", "teams = [\"Green\", \"Red\"]", "pts = [9, 8]", "FILE = \"results.txt\"", ""] + SAVE + ["", "save()"],
                 after=ul("Run it and look at the Files panel. The file now has two lines.", "<code>\"w\"</code> removes the old lines first, so always write <strong>all</strong> the students.",
                          "The f-string builds a line in the same form that <code>load()</code> reads: name, house, points."),
                 cheat=[cheat("rec = f\"{n},{h},{p}\"", "Build one record with commas, ready for the file.")],
                 image=img("cup-save", "The lists are in the computer's memory and are lost when the program closes. save() writes them to results.txt, one line for each student. The next time the program starts, load() reads the file into the lists again", 420),
                 remember=["When you swap in one list, swap in all of them.", "Nothing is kept until you save."])),
        predict(["n = \"Fay\"", "h = \"Green\"", "p = 3", "rec = f\"{n},{h},{p}\"", "print(rec)"],
                ["Fay,Green,3", "Fay Green 3", "n,h,p", "{Fay},{Green},{3}"],
                "The f-string puts each value in place of its braces and keeps the commas."),
        tf("When a user adds a student, results.txt changes at once.", False,
           "add() only changes the lists. The file changes when save() writes the lists to it."),
        fill("Complete the code that saves every record.",
             ["f = open(FILE, [[\"w\"]])", "for i in range(len(pts)):", "    n = names[i]", "    p = pts[i]", "    rec = f\"{n},{p}\"", "    f.[[write]](rec + [[\"\\n\"]])", "f.close()"],
             ["\"r\"", "read", "\",\""],
             "\"w\" opens the file for writing, write() puts one record in it, and \"\\n\" ends the line."),
        task("Spot the bug: the wrong student wins",
             "<p>Cy has 9 points, so the first line should be <code>Cy 9</code> and the last line <code>Ben 6</code>. The points are in order, but the names are wrong. Find the bug and fix it.</p>",
             ["names = [\"Ben\", \"Ana\", \"Cy\"]", "pts = [6, 8, 9]", ""] + SWAP + ["", "for k in range(2):", "    for i in range(2):", "        j = i + 1", "        if pts[i] < pts[j]:", "            swap(pts, i)", "for i in range(3):", "    print(names[i], pts[i])"],
             "Which list is swapped? Which list is not?",
             ["names = [\"Ben\", \"Ana\", \"Cy\"]", "pts = [6, 8, 9]", ""] + SWAP + ["", "for k in range(2):", "    for i in range(2):", "        j = i + 1", "        if pts[i] < pts[j]:", "            swap(pts, i)", "            swap(names, i)", "for i in range(3):",
                                                                                  "    print(names[i], pts[i])"],
             checks=[has("Cy 9"), has("Ana 8"), has("Ben 6")]),
        vf(task("Your turn: sort_all() and save()",
                "<p><code>load()</code>, <code>swap()</code> and <code>show()</code> are ready. Write two more parts.</p>"
                + ul("<code>sort_all()</code> sorts the three lists with a bubble sort, most points first. Do not use <code>sort()</code> or <code>sorted()</code>.",
                     "<code>save()</code> writes every student to <code>FILE</code>, one line each, such as <code>Cy,Green,9</code>. Then it shows <code>Saved</code>.")
                + "<p>The tests look at the table and at the file.</p>",
                program(TOP, LOAD, SWAP, ["def sort_all():", "    # most points first", "    print(\"Sort: to do\")"], SHOW,
                        ["def save():", "    # write every student", "    print(\"Save: to do\")"], ["load()", "show()", "save()"]),
                "For the sort, use the swapped flag and call swap() for pts, names and teams. In save(), open with \"w\" and build each record with an f-string.",
                program(TOP, LOAD, SWAP, SORT, SHOW, SAVE, ["load()", "show()", "save()"]),
                checks=[code_lacks(r"\.sort\(|\bsorted\(", "Does not use sort() or sorted()", "Write the bubble sort yourself, without sort() or sorted().")],
                tests=[files_test("Five students", "normal", [], [has("1 Cy 9"), has("2 Ana 8"), has("5 Dee 4"), has("Saved"), file_has("results.txt", "Cy,Green,9\nAna,Red,8"), file_has("results.txt", "Dee,Red,4")]),
                       files_test("Already in order", "normal", [], [has("1 Ivy 10"), has("2 Kit 3"), file_has("results.txt", "Ivy,Red,10\nKit,Green,3")], rows=["Ivy,Red,10", "Kit,Green,3"]),
                       files_test("Smallest first", "extreme", [], [has("1 Cat 10"), has("3 Al 0"), file_has("results.txt", "Cat,Blue,10\nBo,Green,5\nAl,Red,0")], rows=["Al,Red,0", "Bo,Green,5", "Cat,Blue,10"]),
                       files_test("The same points", "normal", [], [has("1 Ana 5"), has("2 Ben 5"), has("Saved")], rows=["Ana,Red,5", "Ben,Blue,5"])])),
    ]}

# ---------------------------------------------------------------- Lesson 6
BAD_FIND = ["def find():", "    who = input(\"Find: \")", "    for i in range(len(pts)):", "        if names[i] == who:", "            h = teams[i]", "            print(h, pts[i])", "        else:", "            print(\"Not found\")"]
BAD_SAVE = SAVE[:2] + ["    k = len(pts) - 1", "    for i in range(k):"] + SAVE[3:]
BUGGY = program(TOP, LOAD, GET_NAME, GET_HOUSE, GET_POINTS, ADD, BAD_FIND, HOUSE_TOTAL, TOTALS, SWAP, SORT, SHOW, BAD_SAVE, MENU, MAIN)

L6 = {
    "id": "test-the-whole-program",
    "title": "Test the Whole Program",
    "summary": "Put all the parts together, test them with a plan, and fix two bugs that only show when the whole program runs.",
    "steps": [
        learn("Two kinds of testing",
              f"<p>You tested each part when you wrote it. This is <strong>iterative testing</strong>.{T}</p>"
              f"<p>Now all the parts are in one program. Test the whole program from start to end. This is <strong>final testing</strong>.{T} It finds bugs that hide between the parts.</p>",
              after=ul("Iterative testing: does <code>add()</code> work?", "Final testing: if I add a student, save, quit and start again, is the student still there?"),
              cheat=[cheat("Add, save, quit, open again", "A final test: it uses several parts one after the other.")],
              image=img("cup-testing", "Iterative testing is a loop: write one part, test it, fix it, then write the next part. Final testing comes after it: all the parts together, tested from start to end with the success criteria", 420),
              terms=[term("Iterative testing", "Testing each part while you build, fixing it, then testing again.", eg="Test add() before you write find()", mark="Test add()"),
                     term("Final testing", "Testing the whole program when all the parts are together.", eg="Add, save, quit, open again", mark="open again")]),
        learn("The test plan",
              "<p>Write the plan before you test. Each test says what you do and what you expect.</p>"
              + table(["Test", "What you do", "What you expect"],
                      [["1", "3", "Red 12, Blue 13, Green 9, Winner Blue"], ["2", "2, then Cy", "Green 9"], ["3", "2, then Zoe", "Not found, one time"], ["4", "4", "Cy is first, Dee is last"],
                       ["5", "1, then Fay, Green, 11, 3", "Invalid, then Added"], ["6", "5, then 6. Start again, then 4", "Fay is still in the table"], ["7", "9", "Invalid, and the menu shows again"]]),
              after=ul("Test 6 uses four parts: add, save, load and show.", "If a test fails, fix one bug. Then run <strong>all</strong> the tests again, because a fix can break something else."),
              cheat=[cheat("test, fix, test again", "After every fix, run the old tests too.")],
              remember=["Test each part when you build it, then test the whole program.", "After you fix a bug, run the old tests again."]),
        quiz("Which test shows that save() and load() work together?",
             ["Add a student, save, quit, start again and look for the student", "Type a wrong choice in the menu", "Search for a student who is not there", "Show the table two times"],
             "The student must go to the file and come back from it. Only a new start of the program calls load() again."),
        quiz("You fix a bug in find(). What do you do next?",
             ["Run all the tests again", "Delete the test plan", "Test only add()", "Nothing, the program is finished"],
             "A fix can change something that worked before. Run the test that failed, and then the others."),
        tf("If every part works on its own, the whole program must work.", False,
           "Two parts can each work and still not fit. For example, save() could write the points first while load() expects the name first."),
        fill("Complete this test plan code. It checks the totals and shows Pass or Fail.",
             ["expected = 12", "actual = 8 + 4", "if actual [[==]] expected:", "    print(\"[[Pass]]\")", "[[else]]:", "    print(\"Fail\")"],
             ["=", "Stop", "for"],
             "A test compares the actual result with the expected result. When they are the same, the test passes."),
        task("Spot the bug: the tie that got lost",
             "<p>Test: Red has 8 and Blue has 8. The program should show <code>Winner Red</code> <strong>and</strong> <code>Winner Blue</code>. It shows only one. Find the bug and fix it.</p>",
             ["houses = [\"Red\", \"Blue\"]", "sums = [8, 8]", "best = 0", "win = \"\"", "for i in range(2):", "    if sums[i] > best:", "        best = sums[i]", "        win = houses[i]", "print(\"Winner\", win)"],
             "One variable can hold only one winner. Find the best total first. Then use a second loop to show every house with that total.",
             ["houses = [\"Red\", \"Blue\"]", "sums = [8, 8]", "best = 0", "for i in range(2):", "    if sums[i] > best:", "        best = sums[i]", "for i in range(2):", "    if sums[i] == best:", "        h = houses[i]", "        print(\"Winner\", h)"],
             checks=[has("Winner Red"), has("Winner Blue")]),
        vf(task("Your turn: the whole House Cup",
                "<p>Here is the whole program. All the parts are together, but it has <strong>two bugs</strong>. No error message shows them.</p>"
                + ul("Test 3 fails: a search for one student shows <code>Not found</code> too many times.", "Test 6 fails: after a save, one student is missing from the file.")
                + "<p>Run the program and use the menu to see each problem. Fix <code>find()</code> first, then <code>save()</code>.</p>",
                BUGGY,
                "In find(), use a flag and show Not found after the loop. In save(), count how many times the loop goes round for five students.",
                FULL,
                tests=[files_test("Find Cy", "normal", ["2", "Cy", "6"], [has("Green 9"), lacks("Not found"), has("Goodbye")]),
                       files_test("Find Zoe", "abnormal", ["2", "Zoe", "6"], [has("Not found"), lacks("Not found Not found")]),
                       files_test("Totals and table", "normal", ["3", "4", "6"], [has("Red 12"), has("Winner Blue"), has("1 Cy 9"), has("5 Dee 4")]),
                       files_test("Add and save", "normal", ["1", "Fay", "Green", "11", "3", "5", "6"], [has("Invalid"), has("Added"), has("Saved"), file_has("results.txt", "Eli,Blue,7\nFay,Green,3")]),
                       files_test("A new winner", "extreme", ["1", "Hal", "Green", "10", "3", "6"], [has("Green 19"), has("Winner Green"), lacks("Winner Blue")])])),
        vf(learn("Your House Cup is finished",
                 "<p>Well done! This is the finished program. Go back to your success criteria from Lesson 1. Does the program do each one?</p>",
                 code=FULL,
                 after=ul("Use it as a model for your final project in the next lesson.",
                          "<strong>Challenge 1:</strong> nobody has points yet. The program says that all three houses win. Show <code>No points yet</code> instead.",
                          "<strong>Challenge 2:</strong> the user quits but did not save. Show a warning first."),
                 cheat=[cheat("load(), then the menu loop", "The order of the finished main program.")])),
    ]}

# ---------------------------------------------------------------- Lesson 7: the final quiz and one project from a choice of two
A_FILES = {"animals.txt": ["Rex,Dog,12", "Mimi,Cat,40", "Bun,Rabbit,5", "Leo,Cat,8"]}
B_FILES = {"members.txt": ["Ana,7A,5", "Ben,7B,9", "Cy,8A,4", "Dee,7A,6"]}


def loader(name, lists):
    a, b, c = lists
    return ["def load():", "    f = open(FILE, \"r\")", "    for line in f:", "        rec = line.strip()", "        p = rec.split(\",\")", f"        {a}.append(p[0])", f"        {b}.append(p[1])", f"        {c}.append(int(p[2]))", "    f.close()"]


def ask_list(fn, prompt, values):
    return [f"def {fn}():", f"    x = input(\"{prompt}: \")", f"    while x not in {values}:", "        print(\"Invalid\")", f"        x = input(\"{prompt}: \")", "    return x"]


def ask_num(fn, prompt, top):
    return [f"def {fn}():", "    while True:", f"        x = input(\"{prompt}: \")", "        if x.isdigit():", "            x = int(x)", f"            if x <= {top}:", "                return x", "        print(\"Invalid\")"]


def saver(lists):
    a, b, c = lists
    return ["def save():", "    f = open(FILE, \"w\")", f"    for i in range(len({c})):", f"        x = {a}[i]", f"        y = {b}[i]", f"        z = {c}[i]", "        rec = f\"{x},{y},{z}\"", "        f.write(rec + \"\\n\")", "    f.close()",
            "    print(\"Saved\")"]


def main5(menu1, menu2, second, third):
    return ["load()", "choice = \"\"", "while choice != \"5\":", f"    print(\"{menu1}\")", f"    print(\"{menu2}\")", "    print(\"5 Quit\")", "    choice = input(\"Choice: \")", "    if choice == \"1\":", "        add()", "    elif choice == \"2\":", f"        {second}()",
            "    elif choice == \"3\":", f"        {third}()", "    elif choice == \"4\":", "        save()", "    elif choice != \"5\":", "        print(\"Invalid\")", "print(\"Goodbye\")"]


SHELTER = program(
    ["FILE = \"animals.txt\"", "kinds = [\"Cat\", \"Dog\",", "         \"Rabbit\"]", "names = []", "types = []", "days = []"], loader("animals", ("names", "types", "days")), GET_NAME, ask_list("get_kind", "Kind", "kinds"),
    ask_num("get_days", "Days", 365), ["def add():", "    names.append(get_name())", "    types.append(get_kind())", "    days.append(get_days())", "    print(\"Added\")"],
    ["def count():", "    for k in kinds:", "        c = 0", "        for t in types:", "            if t == k:", "                c = c + 1", "        print(k, c)"],
    ["def longest():", "    best = 0", "    for d in days:", "        if d > best:", "            best = d", "    for i in range(len(days)):", "        if days[i] == best:", "            n = names[i]", "            print(n, best)"],
    saver(("names", "types", "days")), main5("1 Add  2 Count", "3 Longest  4 Save", "count", "longest"))
SWAPS = program(
    ["FILE = \"members.txt\"", "rooms = [\"7A\", \"7B\", \"8A\"]", "names = []", "forms = []", "nums = []"], loader("members", ("names", "forms", "nums")), GET_NAME, ask_list("get_form", "Class", "rooms"), ask_num("get_books", "Books", 100),
    ["def add():", "    names.append(get_name())", "    forms.append(get_form())", "    nums.append(get_books())", "    print(\"Added\")"],
    ["def class_total(c):", "    t = 0", "    for i in range(len(nums)):", "        if forms[i] == c:", "            t = t + nums[i]", "    return t"],
    ["def totals():", "    for c in rooms:", "        t = class_total(c)", "        print(c, t)"],
    ["def top():", "    best = 0", "    for c in rooms:", "        t = class_total(c)", "        if t > best:", "            best = t", "    for c in rooms:", "        t = class_total(c)", "        if t == best:", "            print(\"Top\", c)"],
    saver(("names", "forms", "nums")), main5("1 Add  2 Totals", "3 Top  4 Save", "totals", "top"))

PLAN_ALT = "Two final projects side by side. Animal Shelter: animals.txt, kinds Cat, Dog and Rabbit, days 0 to 365, menu Add, Count, Longest, Save, Quit. Book Swap Club: members.txt, classes 7A, 7B and 8A, books 0 to 100, menu Add, Totals, Top, Save, Quit. Both use the same plan: load, menu loop, checks, lists and a file"
STARTER = ["# 1 Success criteria:", "# 2 The file name and lists", "# 3 load()", "# 4 The checks and add()", "# 5 The other jobs", "# 6 save()", "# 7 The main program", ""]
PROJECT_CHECKS = [code_has(r"^def ", "Uses at least 5 procedures or functions", "Split the program into at least 5 procedures or functions with def.", n=5), code_has(r"\bwhile\b", "Uses a while loop", "Use a while loop for the menu.")]


def choice(step, optional=False):
    step["choice"] = True
    if optional:
        step["optional"] = True
    return step


L7 = {
    "id": "final-quiz-and-project",
    "title": "Final Quiz and Project",
    "summary": "Answer 12 questions from the whole course, build one project of your choice, and print your certificate.",
    "certificate": True,
    "certificate_text": "and built a complete Python program with a menu, checks, lists and a file.",
    "steps": [
        learn("The last lesson",
              "<p>You have built a complete program. Now show what you know.</p>",
              after=ul("First answer 12 questions. They come from every section of the course.", "Then choose <strong>one</strong> of two projects and build it on your own.", "At the end you can print your certificate."),
              cheat=[cheat("plan, build, test", "The three steps of every project.")]),
        quiz("What do you do in the analysis stage?", ["Find out what the program must do", "Write the Python code", "Test the program", "Draw the flowchart"],
             "Analysis comes first. You find out what the program must do. Then you design it, code it and test it."),
        quiz("word = \"PYTHON\". What is word[1:3]?", ["YT", "PY", "YTH", "PYT"], "Counting starts at 0, so index 1 is Y. The slice stops before index 3, so it takes Y and T."),
        quiz("Which check makes sure that a password has at least 8 characters?", ["A length check", "A range check", "A type check", "A presence check"], "A length check counts the characters. A range check looks at the size of a number."),
        tf("A function returns a value to the place that called it.", True, "A function uses return to give a value back. A procedure does a job and gives no value back."),
        predict(["nums = [4, 9, 2]", "big = nums[0]", "for n in nums:", "    if n > big:", "        big = n", "print(big)"], ["9", "4", "2", "15"], "big starts at 4. 9 is more than 4, so big becomes 9. 2 is not more than 9."),
        quiz("A bubble sort finishes when", ["a whole pass makes no swaps", "it makes the first swap", "the first item is the biggest", "it has looked at the list one time"], "If a pass makes no swaps, every pair is in order, so the list is sorted."),
        quiz("grid = [[1, 2, 3], [4, 5, 6]]. What is grid[1][0]?", ["4", "2", "1", "5"], "The first index is the row and the second is the column. Row 1 is 4, 5, 6, and column 0 of it is 4."),
        quiz("Which mode adds new lines to the end of a file and keeps the old ones?", ["\"a\"", "\"w\"", "\"r\"", "\"n\""], "\"a\" means append. \"w\" removes the old lines, and \"r\" only reads."),
        quiz("A program reads the row Tue,abc and must not crash at int(\"abc\"). What do you use?", ["try and except ValueError", "a bubble sort", "a for loop", "strip()"], "int(\"abc\") gives a ValueError. try and except catch it, so the program can skip the row."),
        quiz("A program runs to the end but shows the wrong total. What kind of error is it?", ["A logic error", "A syntax error", "A runtime error", "An index error"], "There is no error message and the answer is wrong. That is a logic error."),
        tf("In a program with parallel lists, you can sort one list and leave the others.", False, "The same index must belong to the same person in every list. When you swap in one list, swap in all of them."),
        quiz("Two teams have the same best score. What should the program show?", ["Both teams", "The first team only", "The last team only", "No team"], "This is a tie. Find the best score first, and then show every team that has it."),
        learn("Choose your project",
              "<p>Choose <strong>one</strong> project. Both have the same number of jobs. You can do the other one later.</p>",
              after=ul("<strong>Animal Shelter:</strong> keep a list of animals. Which animal has waited the longest?", "<strong>Book Swap Club:</strong> keep a list of members. Which class swapped the most books?",
                       "The Animal Shelter is the next step. For the Book Swap Club, press <strong>Continue</strong> to go past it.", "Write your success criteria as comments first. Use the House Cup as your model."),
              cheat=[cheat("load, menu, add, count, save", "The jobs of the final project.")],
              image=img("cup-projects", PLAN_ALT, 480)),
        choice(vf(task("Project A: Animal Shelter",
                       "<p><strong>Scenario.</strong> An animal shelter wants to know which animals have waited the longest for a new home. <code>animals.txt</code> has one animal on each line: name, kind and days, such as <code>Rex,Dog,12</code>.</p>"
                       "<p>The program loads the file. Then it shows a menu and asks <code>Choice: </code> until the user quits.</p>"
                       + ul("<strong>1 Add</strong> asks <code>Name: </code> (not empty, no comma), <code>Kind: </code> (Cat, Dog or Rabbit) and <code>Days: </code> (a whole number from 0 to 365). It shows <code>Invalid</code> for a wrong answer and asks again. At the end it shows <code>Added</code>.",
                            "<strong>2 Count</strong> shows how many animals there are of each kind, such as <code>Cat 2</code>.",
                            "<strong>3 Longest</strong> shows the animal with the most days, such as <code>Mimi 40</code>. In a tie it shows every one of them.",
                            "<strong>4 Save</strong> writes all the animals to the file and shows <code>Saved</code>.",
                            "<strong>5 Quit</strong> shows <code>Goodbye</code>. Any other choice shows <code>Invalid</code>.")
                       + "<p>If you chose the Book Swap Club, press <strong>Continue</strong>.</p>",
                       STARTER, "Start with the House Cup code from the last lesson. Change the file name, the list of kinds and the limit for the days. count() is a loop inside a loop.", SHELTER, project=True, checks=PROJECT_CHECKS,
                       tests=[files_test("Count and longest", "normal", ["2", "3", "5"], [has("Cat 2"), has("Dog 1"), has("Rabbit 1"), has("Mimi 40"), lacks("Rex 12"), has("Goodbye")]),
                              files_test("Add and save", "normal", ["1", "Kiki", "Dog", "90", "3", "4", "5"], [has("Added"), has("Kiki 90"), has("Saved"), {**file_has("animals.txt", "Leo,Cat,8\nKiki,Dog,90")}]),
                              files_test("Wrong data", "abnormal", ["8", "1", "", "Bo", "Fish", "Cat", "many", "3", "2", "5"], [has("Invalid"), has("Added"), has("Cat 3")]),
                              files_test("Just outside 0 to 365", "boundary", ["1", "Bo", "Cat", "366", "365", "3", "5"], [has("Invalid"), has("Bo 365")]),
                              {**files_test("A tie", "extreme", ["3", "5"], [has("Al 7"), has("Bo 7"), lacks("Cy 2")]), "vfiles": {"animals.txt": ["Al,Cat,7", "Bo,Dog,7", "Cy,Cat,2"]}}]), A_FILES), optional=True),
        choice(vf(task("Project B: Book Swap Club",
                       "<p><strong>Scenario.</strong> Students swap books at a club. The class that swaps the most books wins a prize. <code>members.txt</code> has one member on each line: name, class and books, such as <code>Ana,7A,5</code>.</p>"
                       "<p>The program loads the file. Then it shows a menu and asks <code>Choice: </code> until the user quits.</p>"
                       + ul("<strong>1 Add</strong> asks <code>Name: </code> (not empty, no comma), <code>Class: </code> (7A, 7B or 8A) and <code>Books: </code> (a whole number from 0 to 100). It shows <code>Invalid</code> for a wrong answer and asks again. At the end it shows <code>Added</code>.",
                            "<strong>2 Totals</strong> shows the books of each class, such as <code>7A 11</code>.",
                            "<strong>3 Top</strong> shows the class with the most books, such as <code>Top 7A</code>. In a tie it shows every one of them.",
                            "<strong>4 Save</strong> writes all the members to the file and shows <code>Saved</code>.",
                            "<strong>5 Quit</strong> shows <code>Goodbye</code>. Any other choice shows <code>Invalid</code>.")
                       + "<p>If you finished the Animal Shelter, press <strong>Continue</strong>.</p>",
                       STARTER, "Start with the House Cup code from the last lesson. Change the file name, the list of classes and the limit for the books. totals() and top() both use a function for the total of one class.", SWAPS, project=True, checks=PROJECT_CHECKS,
                       tests=[files_test("Totals and top class", "normal", ["2", "3", "5"], [has("7A 11"), has("7B 9"), has("8A 4"), has("Top 7A"), lacks("Top 7B"), has("Goodbye")]),
                              files_test("Add and save", "normal", ["1", "Eve", "8A", "20", "3", "4", "5"], [has("Added"), has("Top 8A"), has("Saved"), file_has("members.txt", "Dee,7A,6\nEve,8A,20")]),
                              files_test("Wrong data", "abnormal", ["9", "1", "", "Eve", "9Z", "7B", "lots", "1", "2", "5"], [has("Invalid"), has("Added"), has("7B 10")]),
                              files_test("Just outside 0 to 100", "boundary", ["1", "Eve", "8A", "101", "100", "2", "5"], [has("Invalid"), has("8A 104")]),
                              {**files_test("A tie", "extreme", ["3", "5"], [has("Top 7A"), has("Top 8A"), lacks("Top 7B")]), "vfiles": {"members.txt": ["Ana,7A,5", "Ben,7B,1", "Cy,8A,5"]}}]), B_FILES)),
        learn("What next?",
              "<p>Well done! You finished Python Intermediate. You can plan a program, check its data, store it, search it, sort it and test it.</p>",
              after=ul("Learn how programs keep thousands of records in <a href=\"../sql-course/index.html\">SQL Basic</a>.", "Write your own programs in the <a href=\"../tools/python-editor.html\">Python Editor</a>.",
                       "Press <strong>Finish lesson</strong> to print your certificate."),
              cheat=[cheat("SQL", "The language of databases: a good next step after files.")]),
    ]}

SECTION = {"lessons": [L1, L2, L3, L4, L5, L6, L7]}

if __name__ == "__main__":
    bad = []
    for les in SECTION["lessons"]:
        for st in les["steps"]:
            for line in all_lines(st):
                plain = line.replace("[[", "").replace("]]", "") if st["type"] == "fill" else line
                if len(plain) > MAX:
                    bad.append(f"Too long ({len(plain)}) in {les['id']}: {plain}")
            if st["type"] == "learn" and (st.get("html", "") + st.get("after", "")).count(T) != len(st.get("terms", [])):
                bad.append(f"Key word markers do not match the cards in {les['id']}: {st['title']}")
            if st["type"] == "learn" and not st.get("cheat"):
                bad.append(f"No cheat entry in {les['id']}: {st['title']}")
            if st["type"] == "fill":
                bad += [f"Fill gap next to a square bracket in {les['id']}: {line}" for line in st["code"] if re.search(r"\[\[\[|\]\]\]|[\[\]]\[\[|\]\][\[\]]", line)]
    if bad:
        sys.exit("\n".join(bad) + "\nsection-11.json not written")
    OUT.write_text(json.dumps(SECTION, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", OUT, "-", len(SECTION["lessons"]), "lessons,", sum(len(les["steps"]) for les in SECTION["lessons"]), "steps,",
          sum(len(st.get("terms", [])) for les in SECTION["lessons"] for st in les["steps"]), "key word cards")
