"""Writes content/python-course-2/section-9.json: Python Course 2, Section 9 "Data Analysis".

Run:  python3 scripts/make_python2_section9.py   (then python3 generate.py)
Edit the lessons here and run it again; do not hand-edit the JSON.
Diagrams come from scripts/make_python2_diagrams_s9.py.
Every lesson works on a data file such as weather.txt (lines like Mon,18) held as a virtual file ("vfiles"). Some rows are bad on purpose.
Skulpt notes: int("") and int("abc") give ValueError, f-strings with {x:<6}, {x:>4} and {x:.1f} work. No csv or json module, so split(",").
Rules: correct quiz answer first (generate.py shuffles), True before False, code lines of 31 characters or fewer.
"""
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "section-9.json"
MAX = 30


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


def predict(code, options, explain, vfiles=None):
    s = {"type": "quiz", "predict": True, "ask": "Predict what this program shows. Choose your answer, then run it to check.", "code": code}
    if vfiles:
        s["vfiles"] = vfiles
    s.update({"options": options, "answer": 0, "explain": explain})
    return s


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": explain}


def trace(ask, code, columns, rows, explain, given=1, html=None):
    s = {"type": "trace", "ask": ask}
    if html:
        s["html"] = html
    s["code"] = code
    s.update({"columns": columns, "rows": rows, "given": given, "explain": explain})
    return s


def task(title, html, starter, hint, solution, checks=None, tests=None, inputs=None, image=None, project=False, vfiles=None):
    s = {"type": "code", "title": title, "html": html}
    if project:
        s["project"] = True
    if image:
        s["image"] = image
    if vfiles:
        s["vfiles"] = vfiles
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


def learn(title, html, code=None, after=None, cheat=None, image=None, terms=None, remember=None, vfiles=None):
    s = {"type": "learn", "title": title, "html": html}
    if terms:
        s["terms"] = terms
    if remember:
        s["remember"] = remember
    if vfiles:
        s["vfiles"] = vfiles
    if code:
        s["code"] = code
    if after:
        s["after"] = after
    if cheat:
        s["cheat"] = cheat
    if image:
        s["image"] = image
    return s


def term(word, say, eg=None, mark=None):
    t = {"word": word, "say": say}
    if eg:
        t["eg"] = eg
    if mark:
        t["mark"] = mark
    return t


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def cheat(code, say):
    return {"code": code, "say": say}


def load(name="weather.txt"):
    """The loader used from lesson 2 on: parallel lists days and temps, bad rows skipped and counted."""
    return ["days = []", "temps = []", "skipped = 0", f"f = open(\"{name}\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")",
            "    try:", "        t = int(p[1])", "        days.append(p[0])", "        temps.append(t)", "    except ValueError:",
            "        skipped = skipped + 1", "f.close()"]


T = "<!--term-->"
CLEAN = {"weather.txt": ["Mon,18", "Tue,21", "Wed,19", "Thu,24", "Fri,16"]}
BAD = {"weather.txt": ["Mon,18", "Tue,", "Wed,abc", "Thu,24", "Fri,18"]}
COLDS = {"weather.txt": ["Mon,10", "Tue,", "Wed,17", "Thu,25", "Fri,12"]}
LOADER = ["days = []", "temps = []", "f = open(\"weather.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")",
          "    days.append(p[0])", "    temps.append(int(p[1]))", "f.close()"]

# ---------------------------------------------------------------- Lesson 1
L1 = {
    "id": "the-analysis-pipeline",
    "title": "The Analysis Pipeline",
    "summary": "Plan data analysis as four stages: load, clean, analyse and report. Load a data file into parallel arrays.",
    "steps": [
        learn("From data to facts",
              f"<p>A weather station saves a temperature for each day in a file. The file is just a long list of numbers. A program can turn it into facts, such as the average or the hottest day. That is <strong>data analysis</strong>.</p>{T}"
              f"<p>A good program does the job in stages, called a <strong>pipeline</strong>. There are four stages: load, clean, analyse and report.</p>{T}",
              code=["f = open(\"weather.txt\", \"r\")", "count = 0", "for line in f:", "    count = count + 1", "f.close()", "print(\"Readings:\", count)"],
              after=ul("The program shows <code>Readings: 5</code>.", "This is the <strong>load</strong> stage: open the file and read every line.",
                       "The other stages come later: clean, analyse and report."),
              cheat=[cheat("load  clean  analyse  report", "The four stages of an analysis program.")],
              image=img("data-pipeline", "The analysis pipeline: 1 Load the file, 2 Clean by skipping bad rows, 3 Analyse with totals and groups, 4 Report the results. The result of each stage feeds the next", 380),
              terms=[term("Data analysis", "Using a program to find useful facts in data.", eg="average, highest, count", mark="average"),
                     term("Pipeline", "Steps done in order, where the result of each step feeds the next: load, clean, analyse, report.", eg="load, clean, analyse, report", mark="load")],
              vfiles=CLEAN),
        quiz("Which list shows the stages of the analysis pipeline in the right order?",
             ["Load, clean, analyse, report", "Report, load, analyse, clean", "Analyse, load, report, clean", "Clean, report, load, analyse"],
             "You cannot clean data before you load it, or report results before you have worked them out. The order is load, clean, analyse, report."),
        learn("Load the file into parallel arrays",
              f"<p>Each line of <code>weather.txt</code> holds a day and a temperature, like <code>Mon,18</code>. The data exactly as it is in the file is called <strong>raw data</strong>.{T}</p>"
              "<p>The program loads it into two <strong>parallel arrays</strong>: <code>days</code> and <code>temps</code>. Place 3 in both lists is the same reading.</p>",
              code=LOADER + ["print(days)", "print(temps)"],
              after=ul("The program shows both lists: the days, then the temperatures as numbers.", "<code>split(\",\")</code> cuts a line into its two parts.",
                       "<code>int(p[1])</code> turns the temperature from text into a number, so it can be added up later."),
              cheat=[cheat("p = line.strip().split(\",\")", "Cut a line into its fields."), cheat("temps.append(int(p[1]))", "Add the number to the list.")],
              image=img("data-parallel-arrays", "The file weather.txt holds the lines Mon,18 and Tue,21 down to Fri,16. Loading it makes two parallel lists: days holds Mon, Tue, Wed, Thu, Fri and temps holds 18, 21, 19, 24, 16. The same place in each list belongs to the same reading", 450),
              terms=[term("Raw data", "Data exactly as it is in the file, before it has been checked.", eg="Mon,18", mark="Mon")],
              remember=["Plan the pipeline: load, clean, analyse, report.", "Load the file into parallel arrays first.", "Give each stage one job."],
              vfiles=CLEAN),
        predict(LOADER + ["print(days[3], temps[3])"],
                ["Thu 24", "Wed 19", "Fri 16", "24 Thu"],
                "Places in a list count from 0, so place 3 is the fourth reading. days[3] is Thu and temps[3] is 24.",
                vfiles=CLEAN),
        tf("The first stage of the analysis pipeline loads the data.", True, "Load comes first. The later stages need the data in the program."),
        fill("Complete the loader so it fills both lists from weather.txt.",
             ["days = []", "temps = []", "f = open(\"weather.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.[[split]](\",\")", "    days.append(p[0])",
              "    temps.append([[int]](p[1]))", "f.close()", "print(len(temps))"],
             ["strip", "str", "readline"],
             "split(\",\") cuts the line at the comma. int() turns the temperature into a number."),
        task("Spot the bug: the total that will not add up",
             "<p>This program loads <code>weather.txt</code> and should show <code>Readings: 5</code> and <code>Total: 98</code>. It crashes instead. Find the bug and fix it.</p>",
             ["days = []", "temps = []", "f = open(\"weather.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    days.append(p[0])",
              "    temps.append(p[1])", "f.close()", "total = 0", "for t in temps:", "    total = total + t", "n = len(temps)", "print(\"Readings:\", n)", "print(\"Total:\", total)"],
             "What kind of value is p[1]? Can you add text to a number?",
             ["days = []", "temps = []", "f = open(\"weather.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    days.append(p[0])",
              "    temps.append(int(p[1]))", "f.close()", "total = 0", "for t in temps:", "    total = total + t", "n = len(temps)", "print(\"Readings:\", n)", "print(\"Total:\", total)"],
             checks=[has("Readings: 5"), has("Total: 98")], vfiles=CLEAN),
        task("Your turn: the first and last reading",
             "<p><code>sun.txt</code> holds the hours of sunshine for each day, such as <code>Mon,6</code>. Load it into two lists, <code>days</code> and <code>temps</code>. Then show the first and last readings like this:</p>"
             + ul("<code>First: Mon 6</code>", "<code>Last: Thu 9</code>"),
             ["days = []", "temps = []", ""],
             "Load with a loop, as in the lesson. The last place is len(days) - 1.",
             ["days = []", "temps = []", "f = open(\"sun.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    days.append(p[0])",
              "    temps.append(int(p[1]))", "f.close()", "last = len(days) - 1", "d = days[0]", "t = temps[0]", "print(\"First:\", d, t)", "d = days[last]", "t = temps[last]",
              "print(\"Last:\", d, t)"],
             checks=[has("First: Mon 6"), has("Last: Thu 9"), code_has(r"open\(", "Opens the file", "Open sun.txt with open()."),
                     code_has(r"split\(", "Splits each line", "Use split(\",\") to cut each line into a day and a number.")],
             vfiles={"sun.txt": ["Mon,6", "Tue,8", "Wed,3", "Thu,9"]}),
    ]}

# ---------------------------------------------------------------- Lesson 2
L2 = {
    "id": "skipping-bad-rows",
    "title": "Skipping Bad Rows",
    "summary": "Real data has mistakes. Use try and except to catch a ValueError, skip the bad row and count how many were skipped.",
    "steps": [
        learn("Data is not always clean",
              f"<p>Real data has mistakes. A sensor might break, so a day has no number, or a person types a word instead. A line that is missing a part or holds the wrong kind of data is a <strong>bad row</strong>.{T}</p>"
              "<p>This version of <code>weather.txt</code> has two bad rows. Look at what <code>split</code> gives for each line.</p>",
              code=["f = open(\"weather.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    print(p)", "f.close()"],
              after=ul("The program shows each line as a list of two parts.", "<code>Tue,</code> gives <code>['Tue', '']</code>: the number is missing.",
                       "<code>Wed,abc</code> gives <code>['Wed', 'abc']</code>: <code>abc</code> is not a number."),
              cheat=[cheat("print(p)", "Look at the parts of a line.")],
              image=img("data-bad-rows", "The file weather.txt has five rows. Mon,18, Thu,24 and Fri,18 are good. Tue, is a bad row because the number is missing. Wed,abc is a bad row because abc is not a number. A bad row is missing a part or holds the wrong kind of data", 470),
              terms=[term("Bad row", "A line that is missing a part or holds the wrong kind of data.", eg="Wed,abc", mark="abc")],
              vfiles=BAD),
        learn("Catch the ValueError",
              f"<p>If <code>int()</code> gets text that is not a number, such as <code>\"abc\"</code>, Python stops with a <strong>ValueError</strong>.{T}</p>"
              "<p>Put the risky line after <code>try:</code>. If it fails, Python runs the <code>except</code> part instead of stopping.</p>",
              code=["try:", "    n = int(\"abc\")", "    print(\"Number:\", n)", "except ValueError:", "    print(\"Not a number\")", "print(\"Done\")"],
              after=ul("The program shows <code>Not a number</code> and then <code>Done</code>.", "The line after the error inside <code>try</code> is skipped.",
                       "Change <code>\"abc\"</code> to <code>\"12\"</code> and it shows <code>Number: 12</code>."),
              cheat=[cheat("try:", "Start the part that might fail."), cheat("except ValueError:", "Run this if int() fails.")],
              image=img("data-try-except", "A flow of try and except. The program tries t = int(p[1]). If it works, it uses the number and adds it to the lists. If it gives a ValueError, the except part skips the row. Then the loop carries on with the next row", 430),
              terms=[term("ValueError", "The error int() gives when the text is not a number, such as \"abc\".", eg="int(\"abc\")", mark="abc")]),
        predict(["try:", "    n = int(\"12\")", "    print(\"Number\")", "except ValueError:", "    print(\"Bad\")", "print(\"Done\")"],
                ["Number, then Done", "Bad, then Done", "Number", "Bad"],
                "int(\"12\") works, so the except part is skipped. The program shows Number and then Done."),
        quiz("Which row makes int(p[1]) give a ValueError?",
             ["Tue,", "Mon,18", "Fri,16", "Thu,24"],
             "For Tue, the number is an empty string, and int(\"\") is a ValueError. The other rows hold real numbers."),
        learn("Skip the bad row and count it",
              f"<p>To <strong>skip</strong> a bad row is to leave it out and carry on with the next one.{T} Put the risky <code>int()</code> in <code>try</code>. Add to the lists only after it has worked.</p>"
              "<p>The good readings are kept. The bad rows are counted in <code>skipped</code>, so the report can say how many there were.</p>",
              code=["days = []", "temps = []", "skipped = 0", "f = open(\"weather.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")",
                    "    try:", "        t = int(p[1])", "        days.append(p[0])", "        temps.append(t)", "    except ValueError:",
                    "        skipped = skipped + 1", "f.close()", "print(len(temps), \"good rows\")", "print(skipped, \"skipped\")"],
              after=ul("The program shows <code>3 good rows</code> and <code>2 skipped</code>.",
                       "<code>days.append</code> comes after <code>int(p[1])</code>, so a bad row never reaches either list. The lists stay parallel."),
              cheat=[cheat("skipped = skipped + 1", "Count a bad row.")],
              image=img("data-skip-count", "Of the five rows, Mon,18 and Thu,24 and Fri,18 are good and go into the days and temps lists. The bad rows Tue, and Wed,abc are skipped, and the program adds 1 to a skipped counter each time, so skipped is 2", 440),
              terms=[term("Skip", "Leave a bad row out and carry on with the next one.", eg="skipped = skipped + 1", mark="skipped")],
              remember=["Check every row before you use it. <code>int()</code> on bad text gives a <code>ValueError</code>, so catch it with <code>try</code> and <code>except</code>.",
                        "Skip a bad row, and count how many you skipped."],
              vfiles=BAD),
        trace("Trace this loop. Leave a box empty when nothing changes there.",
              ["vals = [\"18\", \"x\", \"24\"]", "good = 0", "skipped = 0", "for v in vals:", "    try:", "        n = int(v)", "        good = good + 1",
               "    except ValueError:", "        skipped = skipped + 1", "print(good)", "print(skipped)"],
              ["v", "n", "good", "skipped", "OUTPUT"],
              [["", "", "0", "0", ""], ["18", "18", "1", None, None], ["x", None, None, "1", None], ["24", "24", "2", None, None], [None, None, None, None, "2"],
               [None, None, None, None, "1"]],
              "v takes each value in turn. 18 and 24 are numbers, so n changes and good goes up. x is not a number, so int(v) fails, n stays at 18 and skipped goes up. The program shows 2 then 1."),
        fill("Complete the program so it counts the bad values.",
             ["skipped = 0", "for s in [\"7\", \"x\", \"9\"]:", "    [[try]]:", "        n = int(s)", "    [[except]] ValueError:", "        skipped = skipped + 1", "print(skipped)"],
             ["catch", "if", "else"],
             "The risky line goes after try. except ValueError: runs when int() fails, and skipped goes up by one."),
        task("Spot the bug: the days do not match",
             "<p>This program loads the good rows and shows each day with its temperature. It should show <code>Mon 18</code>, <code>Thu 24</code> and <code>Fri 18</code>, but the days are wrong. Find the bug and fix it.</p>",
             ["days = []", "temps = []", "skipped = 0", "f = open(\"weather.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    days.append(p[0])",
              "    try:", "        t = int(p[1])", "        temps.append(t)", "    except ValueError:", "        skipped = skipped + 1", "f.close()", "for i in range(len(temps)):",
              "    print(days[i], temps[i])"],
             "Look at when each day is added. Does a bad row reach days?",
             ["days = []", "temps = []", "skipped = 0", "f = open(\"weather.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    try:",
              "        t = int(p[1])", "        days.append(p[0])", "        temps.append(t)", "    except ValueError:", "        skipped = skipped + 1", "f.close()",
              "for i in range(len(temps)):", "    print(days[i], temps[i])"],
             checks=[has("Mon 18"), has("Thu 24"), has("Fri 18"), lacks("Tue 24")], vfiles=BAD),
        task("Your turn: good rows and bad rows",
             "<p><code>rain.txt</code> holds the rainfall for each day, such as <code>Mon,5</code>, but some rows are bad. Write a program that counts the good rows and the bad rows, then shows:</p>"
             + ul("<code>Good: </code> and the number of good rows", "<code>Skipped: </code> and the number of bad rows"),
             ["good = 0", "skipped = 0", ""],
             "Loop through the file. Put int(p[1]) after try. Add 1 to good after it works, and 1 to skipped in the except part.",
             ["good = 0", "skipped = 0", "f = open(\"rain.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    try:", "        n = int(p[1])",
              "        good = good + 1", "    except ValueError:", "        skipped = skipped + 1", "f.close()", "print(\"Good:\", good)", "print(\"Skipped:\", skipped)"],
             checks=[has("Good: 3"), has("Skipped: 2"), code_has(r"\btry:", "Uses try", "Put the int() line after try:."),
                     code_has(r"except\s+ValueError", "Catches ValueError", "Use except ValueError: to catch the bad rows."),
                     code_lacks(r"\b3\b", "Counts the rows", "Count the rows with the program; do not type 3.")],
             vfiles={"rain.txt": ["Mon,5", "Tue,x", "Wed,0", "Thu,", "Fri,2"]}),
    ]}

# ---------------------------------------------------------------- Lesson 3
L3 = {
    "id": "totals-averages-and-extremes",
    "title": "Totals, Averages and Extremes",
    "summary": "Use the standard methods on loaded data: total, average, highest and lowest. Divide by the good readings only.",
    "steps": [
        learn("Total and average",
              "<p>Once the data is loaded, the standard methods from Section 5 work on the lists. A total adds up every reading. The average is the total divided by how many readings there are.</p>"
              "<p>Divide by <code>len(temps)</code>, the number of <strong>good</strong> readings. Do not use the number of lines in the file, because bad rows were skipped.</p>",
              code=["temps = [18, 24, 18]", "total = 0", "for t in temps:", "    total = total + t", "avg = total / len(temps)", "print(\"Total:\", total)", "print(\"Average:\", avg)"],
              after=ul("The program shows <code>Total: 60</code> and <code>Average: 20.0</code>.", "<code>/</code> always gives a decimal number, so the average is <code>20.0</code>."),
              cheat=[cheat("avg = total / len(temps)", "Total divided by the number of good readings.")],
              image=img("data-average", "The good readings are 18, 24 and 18. The total is 60. The average is the total divided by the number of good readings, 60 divided by 3, which is 20.0. It is not 60 divided by 5 lines, because two rows were skipped", 460)),
        quiz("A file has 5 lines and 2 are bad rows. The total of the good readings is 60. What is the average?",
             ["20, because 60 / 3", "12, because 60 / 5", "30, because 60 / 2", "3, because 5 - 2"],
             "Only 3 readings are good, so divide 60 by 3. Dividing by the 5 lines of the file would give the wrong answer."),
        learn("The highest reading and its day",
              "<p>To find the highest reading, loop through the list and keep the <strong>place</strong> of the highest so far. Keeping the place, not just the number, lets you find the matching day in the parallel list.</p>",
              code=["temps = [18, 24, 18]", "days = [\"Mon\", \"Thu\", \"Fri\"]", "best = 0", "for i in range(len(temps)):", "    if temps[i] > temps[best]:",
                    "        best = i", "d = days[best]", "t = temps[best]", "print(\"Hottest:\", d, t)"],
              after=ul("The program shows <code>Hottest: Thu 24</code>.", "<code>best</code> starts at place 0 and moves when a higher reading is found.",
                       "Change <code>&gt;</code> to <code>&lt;</code> and it finds the lowest."),
              cheat=[cheat("if temps[i] > temps[best]:", "Is this reading higher than the best so far?")],
              image=img("data-highest", "Three readings sit in places 0, 1 and 2 with the values 18, 24 and 18 and the days Mon, Thu and Fri. The program keeps the place of the highest in best, which is 1. Then days[best] gives Thu and temps[best] gives 24", 440),
              remember=["Divide by the number of good readings, not the number of lines.", "Keep the place of the highest so you can find its day.",
                        "Test with data whose answer you already know."]),
        trace("Trace the search for the highest reading. Leave a box empty when nothing changes there.",
              ["temps = [18, 24, 18]", "best = 0", "for i in range(3):", "    if temps[i] > temps[best]:", "        best = i", "print(best)"],
              ["i", "best", "OUTPUT"],
              [["", "0", ""], ["0", None, None], ["1", "1", None], ["2", None, None], [None, None, "1"]],
              "At place 0 the reading is compared with itself, so best stays 0. At place 1, 24 is higher than 18, so best becomes 1. At place 2, 18 is not higher than 24, so best stays 1. The program shows 1."),
        predict(["temps = [18, 24, 15]", "days = [\"Mon\", \"Tue\", \"Wed\"]", "low = 0", "for i in range(len(temps)):", "    if temps[i] < temps[low]:",
                 "        low = i", "print(days[low], temps[low])"],
                ["Wed 15", "Mon 18", "Tue 24", "15"],
                "This finds the lowest, because the test uses <. The lowest reading is 15, at place 2, which is Wed."),
        tf("The average is the total divided by the number of lines in the file.", False,
           "Divide by the number of good readings. Bad rows were skipped, so they are not part of the total."),
        fill("Complete the program so it shows the average.",
             ["temps = [10, 20, 30]", "total = 0", "for t in temps:", "    total = total + t", "avg = [[total]] / [[len]](temps)", "print(avg)"],
             ["sum", "temps", "max"],
             "The average is the total divided by len(temps), the number of readings."),
        task("Spot the bug: the average is too low",
             "<p>This program loads the good rows and shows their average. It should show <code>Average: 20.0</code>, but the answer is too low. Find the bug and fix it.</p>",
             load() + ["total = 0", "for t in temps:", "    total = total + t", "n = len(temps) + skipped", "avg = total / n", "print(\"Average:\", avg)"],
             "Which number should the total be divided by? Did the skipped rows add up?",
             load() + ["total = 0", "for t in temps:", "    total = total + t", "n = len(temps)", "avg = total / n", "print(\"Average:\", avg)"],
             checks=[has("Average: 20.0"), lacks("12.0")], vfiles=BAD),
        task("Your turn: the weather summary",
             "<p>The loading code is ready. Add the analysis. The file has bad rows. Show:</p>"
             + ul("<code>Average: </code> and the average of the good readings", "<code>Hottest: </code>, the day and its temperature, such as <code>Hottest: Mon 30</code>"),
             load() + ["# Add up the readings", "# Show the average", "# Show the hottest day", ""],
             "Add the readings in a loop and divide by len(temps). For the hottest day, keep the place in best.",
             load() + ["total = 0", "for t in temps:", "    total = total + t", "avg = total / len(temps)", "print(\"Average:\", avg)", "best = 0",
                       "for i in range(len(temps)):", "    if temps[i] > temps[best]:", "        best = i", "d = days[best]", "t = temps[best]", "print(\"Hottest:\", d, t)"],
             checks=[has("Average: 15.0"), has("Hottest: Wed 21"), code_lacks(r"\b21\b", "Finds the hottest day", "Find the hottest day with the program; do not type it.")],
             vfiles={"weather.txt": ["Mon,12", "Tue,", "Wed,21", "Thu,xx", "Fri,15", "Sat,12"]}),
    ]}

# ---------------------------------------------------------------- Lesson 4
L4 = {
    "id": "counting-groups",
    "title": "Counting Groups",
    "summary": "Sort readings into categories with if, elif and else. Keep one counter for each category.",
    "steps": [
        learn("One counter for each group",
              f"<p>Often you need to know how many readings are in each group, such as cold, mild and hot. Each group is a <strong>category</strong>.{T}</p>"
              "<p>Keep one counter for each category. Use <code>if</code>, <code>elif</code> and <code>else</code> so each reading adds to exactly one counter.</p>",
              code=["temps = [18, 24, 12, 25, 9]", "cold = 0", "mild = 0", "hot = 0", "for t in temps:", "    if t < 15:", "        cold = cold + 1",
                    "    elif t < 22:", "        mild = mild + 1", "    else:", "        hot = hot + 1", "print(cold, mild, hot)"],
              after=ul("The program shows <code>2 1 2</code>: two cold, one mild and two hot readings.", "Below 15 is cold. From 15 to 21 is mild. 22 and over is hot.",
                       "The boundary values matter: 15 is mild and 22 is hot."),
              cheat=[cheat("elif t < 22:", "Only checked if the first test failed.")],
              image=img("data-categories", "A number line with two limits, 15 and 22. A reading under 15 is cold and adds to the cold counter. A reading from 15 to 21 is mild and adds to the mild counter. A reading of 22 or more is hot and adds to the hot counter. Each category has its own counter, and if, elif and else send each reading one way only", 430),
              terms=[term("Category", "The group a reading belongs to, such as cold, mild or hot.", eg="cold, mild, hot", mark="cold")]),
        trace("Trace the counters. Leave a box empty when nothing changes there.",
              ["temps = [18, 24, 12]", "cold = 0", "mild = 0", "hot = 0", "for t in temps:", "    if t < 15:", "        cold = cold + 1", "    elif t < 22:",
               "        mild = mild + 1", "    else:", "        hot = hot + 1", "print(cold + mild + hot)"],
              ["t", "cold", "mild", "hot", "OUTPUT"],
              [["", "0", "0", "0", ""], ["18", None, "1", None, None], ["24", None, None, "1", None], ["12", "1", None, None, None], [None, None, None, None, "3"]],
              "18 is not under 15 but is under 22, so mild goes up. 24 is not under 22, so hot goes up. 12 is under 15, so cold goes up. The counters add up to 3, the number of readings."),
        predict(["temps = [15, 22, 14]", "cold = 0", "mild = 0", "hot = 0", "for t in temps:", "    if t < 15:", "        cold = cold + 1", "    elif t < 22:",
                 "        mild = mild + 1", "    else:", "        hot = hot + 1", "print(cold, mild, hot)"],
                ["1 1 1", "0 2 1", "2 0 1", "1 0 2"],
                "15 is not under 15, so it is mild. 22 is not under 22, so it is hot. 14 is cold. Each counter is 1."),
        quiz("Why use elif instead of a second if?",
             ["So each reading is counted in only one group", "So the program runs faster", "Because if can only be used once", "So the counters start at 0"],
             "With elif, Python skips the test when an earlier test was true. With a second if, one reading could be counted twice."),
        tf("The counters add up to the number of good readings.", True,
           "Every good reading goes into exactly one category, so cold + mild + hot equals len(temps)."),
        learn("Check the counters add up",
              "<p>A quick check catches many bugs. Add the counters together and compare with the number of good readings. If they do not match, a reading was counted twice or not at all.</p>",
              code=["temps = [18, 24, 12, 25, 9]", "cold = 2", "mild = 1", "hot = 2", "counted = cold + mild + hot", "print(\"Counted:\", counted)",
                    "print(\"Readings:\", len(temps))"],
              after=ul("The program shows <code>Counted: 5</code> and <code>Readings: 5</code>.", "They match, so every reading was counted once."),
              cheat=[cheat("cold + mild + hot", "Should equal len(temps).")],
              image=img("data-counters-add-up", "The cold counter is 0, the mild counter is 2 and the hot counter is 1. They add up to 3, which equals the number of good readings, len(temps). If the counters do not add up to the number of good readings, there is a bug", 420),
              remember=["Use one counter for each category.", "Use if / elif / else so each reading is counted once.", "The counters add up to the number of good readings."]),
        fill("Complete the program so each reading is counted once.",
             ["for t in temps:", "    if t < 15:", "        cold = cold + 1", "    [[elif]] t < 22:", "        mild = mild + 1", "    [[else]]:", "        hot = hot + 1"],
             ["if", "then", "while"],
             "elif makes the second test run only when the first was false. else catches everything left."),
        task("Spot the bug: a reading counted twice",
             "<p>This program counts the cold, mild and hot readings. For this file it should show <code>Cold: 2</code>, <code>Mild: 1</code> and <code>Hot: 1</code>, but the counters add up to too many. Find the bug and fix it.</p>",
             load() + ["cold = 0", "mild = 0", "hot = 0", "for t in temps:", "    if t < 15:", "        cold = cold + 1", "    if t < 22:", "        mild = mild + 1",
                       "    else:", "        hot = hot + 1", "print(\"Cold:\", cold)", "print(\"Mild:\", mild)", "print(\"Hot:\", hot)"],
             "A reading under 15 is also under 22. What stops the second test from running?",
             load() + ["cold = 0", "mild = 0", "hot = 0", "for t in temps:", "    if t < 15:", "        cold = cold + 1", "    elif t < 22:", "        mild = mild + 1",
                       "    else:", "        hot = hot + 1", "print(\"Cold:\", cold)", "print(\"Mild:\", mild)", "print(\"Hot:\", hot)"],
             checks=[has("Cold: 2"), has("Mild: 1"), has("Hot: 1")], vfiles=COLDS),
        task("Your turn: count the rainy days",
             "<p>The loading code for <code>rain.txt</code> is ready. Sort each day into one of three categories:</p>"
             + ul("<strong>dry</strong>: 0", "<strong>light</strong>: 1 to 5", "<strong>heavy</strong>: 6 or more")
             + "<p>Show <code>Dry: </code>, <code>Light: </code> and <code>Heavy: </code> with the three counts.</p>",
             load("rain.txt") + ["dry = 0", "light = 0", "heavy = 0", ""],
             "Loop through temps. Test for 0 first, then for under 6 with elif, then use else.",
             load("rain.txt") + ["dry = 0", "light = 0", "heavy = 0", "for t in temps:", "    if t == 0:", "        dry = dry + 1", "    elif t < 6:", "        light = light + 1",
                                 "    else:", "        heavy = heavy + 1", "print(\"Dry:\", dry)", "print(\"Light:\", light)", "print(\"Heavy:\", heavy)"],
             checks=[has("Dry: 2"), has("Light: 2"), has("Heavy: 1"), code_has(r"\belif\b", "Uses elif", "Use elif so each day is counted once.")],
             vfiles={"rain.txt": ["Mon,0", "Tue,3", "Wed,x", "Thu,8", "Fri,0", "Sat,", "Sun,5"]}),
    ]}

# ---------------------------------------------------------------- Lesson 5
L5 = {
    "id": "a-tidy-report",
    "title": "A Tidy Report",
    "summary": "Show results in a report with headings. Use f-strings to put values into text and line up the columns.",
    "steps": [
        learn("Headings and f-strings",
              f"<p>The results of an analysis go in a <strong>report</strong>: tidy output with headings that sums up the results.{T}</p>"
              f"<p>An <strong>f-string</strong> makes this easy. It starts with <code>f</code>, and each name in <code>{{ }}</code> is replaced by its value.{T}</p>",
              code=["day = \"Thu\"", "t = 24", "print(\"Weather Report\")", "print(\"--------------\")", "print(f\"{day}: {t} degrees\")"],
              after=ul("The program shows the heading, a line of dashes and <code>Thu: 24 degrees</code>.",
                       "No <code>str()</code> or <code>+</code> is needed. The f-string turns the number into text for you."),
              cheat=[cheat("print(f\"{day}: {t}\")", "Put values into text.")],
              image=img("data-fstring-report", "The f-string f\"{day}: {t} degrees\" has two slots, day and t. The slots are filled with the values Thu and 24, so the program shows Thu: 24 degrees. An f-string starts with f and each name goes in curly brackets", 420),
              terms=[term("Report", "Tidy output with headings that sums up the results of the analysis.", eg="WEATHER REPORT", mark="REPORT"),
                     term("f-string", "A string that starts with f. Each name in { } is replaced by its value.", eg="f\"{day}: {t}\"", mark="{day}")]),
        predict(["day = \"Mon\"", "t = 18", "print(f\"{day} is {t}\")"],
                ["Mon is 18", "day is t", "{day} is {t}", "Mon is t"],
                "The f in front means the names in { } are replaced by their values: Mon and 18."),
        learn("Line up the columns",
              "<p>A report looks better when the columns line up. Add a width after a colon inside the <code>{ }</code>.</p>"
              + ul("<code>{day:&lt;6}</code> puts the text on the left in a space 6 wide.", "<code>{t:&gt;4}</code> puts the number on the right in a space 4 wide."),
              code=["days = [\"Mon\", \"Thu\", \"Fri\"]", "temps = [18, 24, 9]", "for i in range(3):", "    day = days[i]", "    t = temps[i]", "    print(f\"{day:<6}{t:>4}\")"],
              after=ul("The days line up on the left and the numbers line up on the right.", "Numbers look best aligned on the right, so the units line up."),
              cheat=[cheat("f\"{day:<6}{t:>4}\"", "Left in 6, right in 4.")],
              image=img("data-columns", "The f-string f\"{day:<6}{t:>4}\" gives each day a space 6 characters wide, with the text on the left, and each temperature a space 4 characters wide, with the number on the right. The rows Mon 18, Thu 24 and Fri 9 line up in straight columns", 450)),
        quiz("What does {t:>4} do in an f-string?",
             ["Puts t on the right in a space 4 wide", "Puts t on the left in a space 4 wide", "Shows t four times", "Adds 4 to t"],
             "After the colon, > means align right and 4 is the width. < would align left."),
        tf("An f-string starts with the letter f before the opening quote.", True, "Without the f, Python shows the curly brackets as plain text."),
        learn("Build the whole report",
              "<p>A report has a heading first, then the results, one on each line. Work the results out first, then print them in order.</p>"
              "<p>Use <code>{avg:.1f}</code> to show a number with one decimal place.</p>",
              code=["temps = [18, 24, 18]", "total = 0", "for t in temps:", "    total = total + t", "avg = total / len(temps)", "print(\"WEATHER REPORT\")", "print(\"--------------\")",
                    "print(\"Readings:\", len(temps))", "print(f\"Average: {avg:.1f}\")"],
              after=ul("The report shows the heading, the dashes, <code>Readings: 3</code> and <code>Average: 20.0</code>.",
                       "<code>.1f</code> means one number after the decimal point."),
              cheat=[cheat("f\"{avg:.1f}\"", "A decimal number with 1 place.")],
              image=img("data-report-layout", "A tidy report has a heading, WEATHER REPORT, and a line of dashes first. Then come the results, one on each line: Readings: 3, Skipped: 2 and Average: 20.0. Each result line is made with an f-string", 440),
              remember=["Show headings first, then the results.", "An f-string puts values straight into text.", "Width and alignment line up the columns."]),
        fill("Complete the f-string so it shows Fri was 18.",
             ["day = \"Fri\"", "t = 18", "print([[f]]\"{day} was {[[t]]}\")"],
             ["str", "format", "d"],
             "The f in front turns on the { } slots. The second slot needs the name t."),
        task("Spot the bug: the slots are shown as text",
             "<p>This report should show <code>Thu: 24</code>. It shows the curly brackets instead. Find the bug and fix it.</p>",
             ["day = \"Thu\"", "t = 24", "print(\"Weather Report\")", "print(\"{day}: {t}\")"],
             "What must come before the opening quote of an f-string?",
             ["day = \"Thu\"", "t = 24", "print(\"Weather Report\")", "print(f\"{day}: {t}\")"],
             checks=[has("Thu: 24"), lacks("{")]),
        task("Your turn: the sunshine report",
             "<p>The loading code for <code>sun.txt</code> is ready. It skips the bad rows. Print a report with:</p>"
             + ul("the heading <code>Sunshine report</code>", "one line for each good day, such as <code>Mon    6</code>, made with an f-string with the day on the left and the hours on the right",
                  "<code>Average: </code> with one decimal place", "<code>Skipped: </code> and the number of bad rows"),
             load("sun.txt") + ["# Work out the average", "# Print the report", ""],
             "Total the readings, then divide by len(temps). Print the heading, then a loop with f\"{d:<5}{h:>3}\". Use {avg:.1f} for the average.",
             load("sun.txt") + ["total = 0", "for t in temps:", "    total = total + t", "avg = total / len(temps)", "print(\"Sunshine report\")",
                                "for i in range(len(temps)):", "    d = days[i]", "    h = temps[i]", "    print(f\"{d:<5}{h:>3}\")", "print(f\"Average: {avg:.1f}\")",
                                "print(f\"Skipped: {skipped}\")"],
             checks=[has("Sunshine report"), has("Mon 6"), has("Wed 8"), has("Fri 10"), has("Average: 8.0"), has("Skipped: 2"),
                     code_has(r"\bf\"", "Uses an f-string", "Use an f-string, such as f\"{d:<5}{h:>3}\".")],
             vfiles={"sun.txt": ["Mon,6", "Tue,", "Wed,8", "Thu,x", "Fri,10"]}),
    ]}

# ---------------------------------------------------------------- Lesson 6
L6 = {
    "id": "text-bar-charts",
    "title": "Text Bar Charts",
    "summary": "Draw a bar chart with text. Repeat a character to make a bar, put a label before it and scale big numbers down.",
    "steps": [
        learn("Repeat a character",
              f"<p>A chart makes numbers easy to compare at a glance. A <strong>text bar chart</strong> draws each bar with a repeated character.{T}</p>"
              "<p>In Python, multiplying a string by a number repeats it.</p>",
              code=["print(\"#\" * 5)", "print(\"#\" * 2)", "print(\"-\" * 10)"],
              after=ul("The program shows a bar of 5 hashes, a bar of 2 hashes and a line of 10 dashes.", "The number says how many times to repeat the text."),
              cheat=[cheat("\"#\" * n", "A bar n characters long.")],
              image=img("data-bar-repeat", "Multiplying a string by a number repeats it. \"#\" * 5 makes five hash characters, \"-\" * 10 makes ten dashes and \"ab\" * 3 makes ababab. The number says how many times to repeat. This is how a text bar chart draws a bar", 420),
              terms=[term("Text bar chart", "A chart made of repeated characters, such as ##### for 5.", eg="#####", mark="#")]),
        predict(["n = 3", "print(\"*\" * n)"],
                ["***", "3", "* * *", "*3"],
                "\"*\" * n repeats the star 3 times, with no spaces between them."),
        learn("A label before the bar",
              "<p>A chart needs labels, so you know which bar is which. Print the label first, then the bar. An f-string with a width keeps the bars starting in the same column.</p>",
              code=["days = [\"Mon\", \"Thu\", \"Fri\"]", "temps = [18, 24, 18]", "for i in range(3):", "    day = days[i]", "    bar = \"#\" * temps[i]", "    print(f\"{day:<5}{bar}\")"],
              after=ul("Each line has the day, then a bar as long as the temperature.", "Thu has the longest bar because 24 is the highest."),
              cheat=[cheat("f\"{day:<5}{bar}\"", "Label, then bar.")],
              image=img("data-bar-label", "A text bar chart has one line for each reading. Each line starts with a label, the day, then the bar. Mon has a bar of 18 hashes, Thu has 24 and Fri has 18. The code makes the bar with \"#\" * t and prints the label and the bar with an f-string", 420)),
        quiz("Which expression makes a bar 7 characters long?",
             ["\"#\" * 7", "\"#\" + 7", "\"#\" * \"7\"", "7 # \"#\""],
             "Multiplying a string by a number repeats it. Adding a number to a string is an error."),
        learn("Scale big numbers down",
              "<p>A bar for 120 would be 120 characters long, far too wide for the screen. <strong>Scale</strong> the numbers down first. Divide every value by the same number, and the bars keep their shape.</p>"
              "<p>Use <code>int()</code> to make the answer a whole number of characters.</p>",
              code=["sales = [120, 45, 80]", "for s in sales:", "    n = int(s / 10)", "    print(\"#\" * n, s)"],
              after=ul("120 gets 12 hashes, 45 gets 4 and 80 gets 8.", "One hash stands for 10, so say so on the chart if it is not obvious."),
              cheat=[cheat("n = int(s / 10)", "Scale down by 10.")],
              image=img("data-bar-scale", "Big numbers make bars too long, so the program scales them down. Dividing by 10, the value 120 gets 12 hash characters, 45 gets 4 and 80 gets 8. One hash stands for 10. Every value is divided by the same number so the bars keep their shape", 450),
              remember=["A bar is a character times a number: <code>\"#\" * 5</code>.", "Scale big numbers down so the bars fit.", "Put the label before the bar."]),
        tf("Scaling divides every value by the same number, so the bars keep their shape.", True,
           "If every value is divided by the same number, the bars stay in proportion to each other."),
        fill("Complete the program so it draws a bar for each number, scaled down by 3.",
             ["temps = [9, 3, 6]", "for t in temps:", "    n = int([[t]] / 3)", "    print([[\"#\"]] * n)"],
             ["int", "n", "+"],
             "t / 3 scales the number down. \"#\" * n repeats the hash n times."),
        task("Spot the bug: the bars are far too long",
             "<p>This program should draw one hash for every 10, so <code>80</code> has 8 hashes. It draws a hash for every single unit. Find the bug and fix it.</p>",
             ["sales = [120, 45, 80]", "for s in sales:", "    n = s", "    print(\"#\" * n, s)"],
             "How many hashes should 80 get? What must you do to s first?",
             ["sales = [120, 45, 80]", "for s in sales:", "    n = int(s / 10)", "    print(\"#\" * n, s)"],
             checks=[has("######## 80"), lacks("#############")]),
        task("Your turn: the sales chart",
             "<p>The loading code for <code>sales.txt</code> is ready. It skips the bad rows. Draw a bar chart with one line for each good day: the day as a label, then a bar with one <code>#</code> for each sale.</p>",
             load("sales.txt") + ["# Draw one bar for each day", ""],
             "Loop with range(len(temps)). Make bar = \"#\" * temps[i] and print the label then the bar.",
             load("sales.txt") + ["for i in range(len(temps)):", "    d = days[i]", "    bar = \"#\" * temps[i]", "    print(f\"{d:<5}{bar}\")"],
             checks=[has("Mon ### Wed ##### Fri ##"), lacks("Tue"), lacks("Thu"), code_has(r"\"#\"\s*\*", "Repeats a character", "Make each bar with \"#\" * a number.")],
             vfiles={"sales.txt": ["Mon,3", "Tue,x", "Wed,5", "Thu,", "Fri,2"]}),
    ]}

# ---------------------------------------------------------------- Lesson 7
ANALYSER = load() + [
    "print(\"WEATHER REPORT\")", "print(\"Readings:\", len(temps))", "print(\"Skipped:\", skipped)",
    "total = 0", "best = 0", "cold = 0", "mild = 0", "hot = 0",
    "for i in range(len(temps)):", "    t = temps[i]", "    total = total + t", "    if t > temps[best]:", "        best = i",
    "    if t < 15:", "        cold = cold + 1", "    elif t < 22:", "        mild = mild + 1", "    else:", "        hot = hot + 1",
    "if len(temps) == 0:", "    print(\"No good readings\")", "else:", "    avg = total / len(temps)", "    print(\"Average:\", avg)",
    "    d = days[best]", "    t = temps[best]", "    print(\"Hottest:\", d, t)", "    print(\"Cold:\", cold)", "    print(\"Mild:\", mild)", "    print(\"Hot:\", hot)",
    "print(\"CHART\")", "for i in range(len(temps)):", "    t = temps[i]", "    bar = \"#\" * int(t / 3)", "    d = days[i]", "    print(f\"{d:<5}{bar}\")"]
L7 = {
    "id": "data-analysis-quiz-and-project",
    "title": "Section 9 Quiz and Project",
    "summary": "Check what you know about analysing data. Then build the weather data analyser: load, skip bad rows, average, hottest day, group counts, report and bar chart.",
    "steps": [
        learn("Section 9 check",
              "<p>Time to check what you have learned in Section 9.</p><ol><li>Answer some quiz questions.</li><li>Complete a program with gaps.</li>"
              "<li>See how the weather data analyser fits together.</li><li>Find a bug.</li><li>Build the section project: the weather data analyser.</li></ol>"
              "<p>If you get stuck, go back to the lesson and read it again.</p>",
              cheat=[cheat("load  clean  analyse  report", "The four stages of an analysis program.")]),
        quiz("A file has 6 lines and 1 is a bad row. The 5 good readings total 100. What is the average?",
             ["20, because 100 / 5", "16.7, because 100 / 6", "100, because that is the total", "5, because 6 - 1"],
             "Only 5 readings are good, so the average is 100 / 5 = 20. Never divide by the lines that were skipped."),
        quiz("Which error does int(\"abc\") give?",
             ["ValueError", "NameError", "IndexError", "TypeError"],
             "int() raises a ValueError when the text is not a number. That is the error to catch with except."),
        tf("A bad row should be left out of the total and the average.", True, "A bad row holds no real reading, so it must not change the results. Count it, then skip it."),
        predict(["temps = [10, 15, 22, 30]", "cold = 0", "mild = 0", "hot = 0", "for t in temps:", "    if t < 15:", "        cold = cold + 1", "    elif t < 22:",
                 "        mild = mild + 1", "    else:", "        hot = hot + 1", "print(cold, mild, hot)"],
                ["1 1 2", "1 2 1", "2 1 1", "0 2 2"],
                "10 is cold. 15 is mild, because it is not under 15. 22 and 30 are both hot. So the counters are 1, 1 and 2."),
        fill("Complete the program so it skips the bad value and draws a bar for the others.",
             ["vals = [\"4\", \"oops\", \"6\"]", "for s in vals:", "    try:", "        n = int(s)", "        print([[\"#\"]] * n)", "    except [[ValueError]]:", "        print(\"skip\")"],
             ["IndexError", "\"*\"", "NameError"],
             "The hash is repeated n times. int(\"oops\") gives a ValueError, so except ValueError: catches it."),
        learn("How the analyser fits together",
              "<p>The project follows the four stages of the pipeline. <strong>Load</strong> the file and <strong>clean</strong> it in one loop. <strong>Analyse</strong> the good readings: the average, the hottest day and the group counts. <strong>Report</strong> the results, then draw the bar chart.</p>"
              "<p>If there are no good readings, there is nothing to average. Say so, and do not divide by zero.</p>",
              code=["temps = []", "total = 0", "if len(temps) == 0:", "    print(\"No good readings\")", "else:", "    print(total / len(temps))"],
              after=ul("The program shows <code>No good readings</code>.", "The check keeps the program from dividing by 0, which would crash it."),
              cheat=[cheat("if len(temps) == 0:", "Check there is something to analyse.")],
              image=img("data-project-plan", "The plan for the weather analyser: load weather.txt, clean by skipping and counting bad rows, analyse with the average, the hottest day and group counts, then report with printed results and a text bar chart. The report shows WEATHER REPORT, Readings, Skipped, Average, Hottest, Cold, Mild, Hot and a CHART with one bar for each day. Build one stage at a time", 560),
              remember=["Build and test one stage at a time.", "Check the totals against the file by hand.", "Skip bad rows, but say how many you skipped."]),
        task("Spot the bug: the wrong hottest day",
             "<p>This program should show <code>Hottest: Thu 24</code>, but it shows a different day. Find the bug and fix it.</p>",
             load() + ["best = 0", "for i in range(len(temps)):", "    if temps[i] > best:", "        best = i", "d = days[best]", "t = temps[best]", "print(\"Hottest:\", d, t)"],
             "best holds a place. What is the test comparing a reading with?",
             load() + ["best = 0", "for i in range(len(temps)):", "    if temps[i] > temps[best]:", "        best = i", "d = days[best]", "t = temps[best]", "print(\"Hottest:\", d, t)"],
             checks=[has("Hottest: Thu 24"), lacks("Fri 18")], vfiles=BAD),
        task("Project: the weather data analyser",
             "<p>Build a program that analyses <code>weather.txt</code>. Each line is a day and a temperature, such as <code>Mon,18</code>. Some rows are bad. Your program must show a report like this:</p>"
             "<pre>WEATHER REPORT\nReadings: 3\nSkipped: 2\nAverage: 20.0\nHottest: Thu 24\nCold: 0\nMild: 2\nHot: 1\nCHART\nMon  ######\nThu  ########\nFri  ######</pre>"
             + ul("load the good rows into <code>days</code> and <code>temps</code>, skip the bad rows and count them",
                  "<strong>cold</strong> is under 15, <strong>mild</strong> is 15 to 21 and <strong>hot</strong> is 22 or more",
                  "the chart has one line for each good day, with a bar of one <code>#</code> for every 3 degrees, using <code>int(t / 3)</code>",
                  "if there are no good readings, show <code>No good readings</code> and do not show an average or a hottest day")
             + "<p>The tests use different files, including one with only bad rows.</p>",
             ["# Load, skip the bad rows", "# Show readings and skipped", "# Total, hottest and groups", "# Show the results", "# Draw the chart", ""],
             "Work one stage at a time. Load with try and except. Use one loop for the total, the best place and the three counters. Check len(temps) before you divide.",
             ANALYSER, project=True,
             image=img("data-project-plan", "The plan for the weather analyser: load weather.txt, clean by skipping and counting bad rows, analyse with the average, the hottest day and group counts, then report with printed results and a text bar chart. The report shows WEATHER REPORT, Readings, Skipped, Average, Hottest, Cold, Mild, Hot and a CHART with one bar for each day. Build one stage at a time", 560),
             checks=[code_has(r"\btry:", "Uses try", "Use try and except to skip the bad rows."),
                     code_has(r"except\s+ValueError", "Catches ValueError", "Catch the bad rows with except ValueError:.")],
             tests=[{"name": "Two bad rows", "kind": "normal", "vfiles": BAD,
                     "checks": [has("WEATHER REPORT"), has("Readings: 3"), has("Skipped: 2"), has("Average: 20.0"), has("Hottest: Thu 24"), has("Cold: 0"), has("Mild: 2"),
                                has("Hot: 1"), has("Mon ###### Thu ######## Fri ######"), lacks("Fri #######")]},
                     {"name": "Only bad rows", "kind": "abnormal", "vfiles": {"weather.txt": ["Mon,", "Tue,x", "Wed,abc"]},
                      "checks": [has("Readings: 0"), has("Skipped: 3"), has("No good readings"), lacks("Average"), lacks("Hottest")]},
                     {"name": "One reading", "kind": "extreme", "vfiles": {"weather.txt": ["Mon,30", "Tue,"]},
                      "checks": [has("Readings: 1"), has("Skipped: 1"), has("Average: 30.0"), has("Hottest: Mon 30"), has("Cold: 0"), has("Mild: 0"), has("Hot: 1"),
                                 has("Mon ##########"), lacks("###########")]},
                     {"name": "Readings on the limits", "kind": "boundary", "vfiles": {"weather.txt": ["Mon,15", "Tue,22", "Wed,14", "Thu,21"]},
                      "checks": [has("Skipped: 0"), has("Average: 18.0"), has("Hottest: Tue 22"), has("Cold: 1"), has("Mild: 2"), has("Hot: 1"),
                                 has("Mon ##### Tue ####### Wed #### Thu #######")]}],
             vfiles=BAD),
    ]}

SECTION = {"lessons": [L1, L2, L3, L4, L5, L6, L7]}


def all_lines(step):
    for k in ("code", "pseudo", "starter", "solution"):
        yield from step.get(k, [])


if __name__ == "__main__":
    long = [(l["id"], line) for l in SECTION["lessons"] for st in l["steps"] for line in all_lines(st) if len(line.replace("[[", "").replace("]]", "")) > MAX]
    for lid, line in long:
        print(f"Too long ({len(line)}) in {lid}: {line}")
    terms_ok = [(l["id"], st["title"]) for l in SECTION["lessons"] for st in l["steps"] if st["type"] == "learn" and
                (st.get("html", "") + st.get("after", "")).count(T) != len(st.get("terms", []))]
    for lid, title in terms_ok:
        print(f"Key word markers do not match the cards in {lid}: {title}")
    if long or terms_ok:
        sys.exit("section-9.json not written")
    OUT.write_text(json.dumps(SECTION, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(len(l["steps"]) for l in SECTION["lessons"])
    k = sum(len(st.get("terms", [])) for l in SECTION["lessons"] for st in l["steps"])
    print("wrote", OUT, "-", len(SECTION["lessons"]), "lessons,", n, "steps,", k, "key word cards")
