"""Writes content/python-course-2/notes-9.json: the Section 9 notes page of Python Course 2 (Data Analysis).
Edit this script and run it again (python3 scripts/make_python2_notes9.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 30 characters or fewer, so they fit a 390px phone screen.
"vfiles" on an example, task or trace gives the virtual files it starts with, {"pets.txt": [lines]} (an empty {} = a write-only task).
The script writes the JSON only when:
- every code and pseudocode line is 30 characters or fewer,
- every trace matches a real Python run, with real files in a temporary folder (a file trace is checked after each write),
- every example and practice solution runs with real files and shows (or saves) what its task text promises (RUNS)."""
import builtins
import contextlib
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "python-course-2" / "notes-9.json"
SECTION = json.loads((ROOT / "content" / "python-course-2" / "section-9.json").read_text(encoding="utf-8"))
AR = "\u2190"   # pseudocode arrow
MAX = 30        # longest code or pseudocode line
TURN = "# Write the Python here"

# Diagram alt texts come from the Section 9 lessons, so the notes and the lessons never disagree
ALT = {}
HEIGHT = {}
LESSON_TERMS = {}
for les in SECTION["lessons"]:
    for st in les["steps"]:
        im = st.get("image")
        if im:
            ALT[im["src"].split("/")[-1]] = im["alt"]
            HEIGHT[im["src"].split("/")[-1]] = im.get("height", 450)
        for t in st.get("terms", []):
            LESSON_TERMS[t["word"]] = t


def img(src, caption):
    return {"src": f"python-course-2/{src}", "alt": ALT[src], "width": 640, "height": HEIGHT[src], "caption": caption}


def term(word, say, eg=None, mark=None):
    out = {"term": word, "say": say}
    if eg:
        out["eg"] = eg
    if mark:
        out["mark"] = mark
    return out


def old(word):
    """A key word card of a Section 9 lesson, reused on this page."""
    t = LESSON_TERMS[word]
    return term(t["word"], t["say"], t.get("eg"), t.get("mark"))


def task(level, title, text, starter, solution, pseudo=None, solution_pseudo=None, explain=None, vfiles=None):
    out = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution}
    if pseudo:
        out["pseudo"] = pseudo
    if solution_pseudo:
        out["solution_pseudo"] = solution_pseudo
    if explain:
        out["explain"] = explain
    if vfiles is not None:
        out["vfiles"] = vfiles
    return out


TRACES = []   # (concept id, trace, kind) checked against a real run


def trace(cid, ask, code, columns, rows, explain, given=1, pseudo=None, vfiles=None):
    out = {"ask": ask, "code": code}
    if pseudo:
        out["pseudo"] = pseudo
    if vfiles:
        out["vfiles"] = vfiles
    out.update({"columns": columns, "rows": rows, "given": given, "explain": explain})
    TRACES.append((cid, out))
    return out


FILETRACES = []   # a table of "what the file holds" after each write


def file_trace(cid, ask, code, rows, explain, vfiles=None):
    out = {"ask": ask, "code": code, "columns": ["n", "FILE holds"], "rows": rows, "given": 1, "explain": explain}
    if vfiles:
        out["vfiles"] = vfiles
    FILETRACES.append((cid, out))
    return out


RUNS = []   # (concept id, label, code lines, inputs, starting files, texts the output and files must hold)


def runs(cid, label, code, inputs, files, *want):
    RUNS.append((cid, label, code, inputs, files or {}, want))



concepts = []

# The Remember boxes are the lesson ones, so the notes and the lessons say the same thing
REM = {}
for les in SECTION["lessons"]:
    for st in les["steps"]:
        if st.get("remember"):
            REM[les["id"]] = st["remember"]

# 1. The analysis pipeline -------------------------------------------------------------------
C = "the-analysis-pipeline"
WEATHER = {"weather.txt": ["Mon,18", "Tue,21", "Wed,19", "Thu,24", "Fri,16"]}
SUN = {"sun.txt": ["Mon,6", "Tue,8", "Wed,3", "Thu,9"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "The analysis pipeline",
    "intro": "<p><strong>Data analysis</strong> turns a file full of readings into useful facts, such as the average or the hottest day. "
             "Every analysis program follows the same four stages: load, clean, analyse, report.</p>",
    "terms": [
        old("Data analysis"),
        old("Pipeline"),
        old("Raw data"),
        term("Stage", "One step of the pipeline with one job, such as load or clean.", eg="# Stage 1: load", mark="Stage 1"),
        term("Clean data", "Data after the bad rows have been taken out. Only clean data is analysed.", eg="temps = [18, 24, 18]", mark="temps"),
    ],
    "steps": [
        "<strong>Load</strong>: read each line of the file into arrays (lists).",
        "<strong>Clean</strong>: check every reading and leave out the bad ones (part 2).",
        "<strong>Analyse</strong>: work out totals, averages, the highest and the lowest (parts 3 and 4).",
        "<strong>Report</strong>: show the results in a tidy way, with headings and bar charts (parts 5 and 6).",
        "Each line of <code>weather.txt</code> is a record, such as <code>Mon,18</code>: a day, a comma, then a temperature.",
        "<code>p = rec.split(\",\")</code> cuts the record into fields. <code>p[0]</code> is the day and <code>p[1]</code> is the temperature as text.",
        "Load the fields into parallel arrays: <code>days</code> and <code>temps</code>. The same index belongs to the same day.",
    ],
    "images": [
        img("data-pipeline.svg", "Load, clean, analyse, report."),
        img("data-parallel-arrays.svg", "Each record goes into two parallel arrays."),
    ],
    "example": {
        "title": "load the weather",
        "intro": "<p>Click <strong>Try it</strong>. The Files panel holds <code>weather.txt</code>. Then add a line, such as <code>Sat,20</code>, and run it again.</p>",
        "code": ["days = []", "temps = []", 'f = open("weather.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")',
                 "    days.append(p[0])", "    temps.append(int(p[1]))", "f.close()", "print(days)", "print(temps)"],
        "pseudo": ["Count " + AR + " 0", 'File ' + AR + ' "weather.txt"', "OPENFILE File FOR READ", "WHILE NOT EOF(File)", "  READFILE File, Rec",
                   "  Count " + AR + " Count + 1", "  // Split Rec at the comma", "  Days[Count] " + AR + " Field1", "  Temps[Count] " + AR + " Field2",
                   "ENDWHILE", "CLOSEFILE File"],
        "vfiles": WEATHER,
        "explain": [
            "The program shows <code>['Mon', 'Tue', 'Wed', 'Thu', 'Fri']</code> and <code>[18, 21, 19, 24, 16]</code>.",
            "This is the load stage. The other stages use the two arrays, not the file.",
            "Pseudocode has no <code>split</code>, so it uses <code>Field1</code> and <code>Field2</code> for the two parts of the record.",
        ],
    },
    "mistakes": [
        {"wrong": "temps.append(p[1])",
         "why": "p[1] is text. The analyse stage cannot add or compare text as numbers.",
         "right": "temps.append(int(p[1]))"},
        {"wrong": "days.append(p[1])",
         "why": "Indexes start at 0. The day is the first field, p[0].",
         "right": "days.append(p[0])"},
    ],
    "practice": [
        task("Easy", "Count the readings",
             "<p>Open <code>sun.txt</code> and count its lines. It should show <code>Readings: 4</code>.</p>",
             [TURN, ""],
             ["count = 0", 'f = open("sun.txt", "r")', "for line in f:", "    count = count + 1", "f.close()", 'print("Readings:", count)'],
             solution_pseudo=["Count " + AR + " 0", 'OPENFILE "sun.txt" FOR READ', 'WHILE NOT EOF("sun.txt")', '  READFILE "sun.txt", Rec',
                              "  Count " + AR + " Count + 1", "ENDWHILE", 'CLOSEFILE "sun.txt"', 'OUTPUT "Readings: ", Count'],
             explain="<p>Each time round the loop is one line, so the counter goes up by 1.</p>",
             vfiles=SUN),
        task("Medium", "Load the sunshine",
             "<p><code>sun.txt</code> holds the hours of sunshine for each day, such as <code>Mon,6</code>. Load it into <code>days</code> and <code>hours</code> "
             "and show both. It should show <code>['Mon', 'Tue', 'Wed', 'Thu']</code> and <code>[6, 8, 3, 9]</code>.</p>",
             [TURN, ""],
             ["days = []", "hours = []", 'f = open("sun.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")',
              "    days.append(p[0])", "    hours.append(int(p[1]))", "f.close()", "print(days)", "print(hours)"],
             explain="<p>The same pattern as the example: strip, split, then add each field to its own array.</p>",
             vfiles=SUN),
        task("Challenge", "Two stages",
             "<p>Load <code>sun.txt</code> into <code>hours</code> (stage 1). Then, in a separate loop over <code>hours</code>, add them up (stage 2). "
             "Show <code>Total sun: 26</code>.</p>",
             [TURN, ""],
             ["# Stage 1: load", "hours = []", 'f = open("sun.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")',
              "    hours.append(int(p[1]))", "f.close()", "# Stage 2: analyse", "total = 0", "for h in hours:", "    total = total + h",
              'print("Total sun:", total)'],
             explain="<p>Keeping the stages apart means you can test the load on its own before you add the maths.</p>",
             vfiles=SUN),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], WEATHER, "['Mon', 'Tue', 'Wed', 'Thu', 'Fri']", "[18, 21, 19, 24, 16]")
runs(C, "count", cp["practice"][0]["solution"], [], SUN, "Readings: 4")
runs(C, "load sun", cp["practice"][1]["solution"], [], SUN, "['Mon', 'Tue', 'Wed', 'Thu']", "[6, 8, 3, 9]")
runs(C, "two stages", cp["practice"][2]["solution"], [], SUN, "Total sun: 26")

# 2. Skipping bad rows -----------------------------------------------------------------------
C = "skipping-bad-rows"
BADW = {"weather.txt": ["Mon,18", "Tue,", "Wed,abc", "Thu,24", "Fri,18"]}
RAIN = {"rain.txt": ["Mon,5", "Tue,x", "Wed,0", "Thu,", "Fri,2"]}
SALES = {"sales.txt": ["Mon,3", "Tue,x", "Wed,5", "Thu,", "Fri,2"]}
SKIP_CODE = ["days = []", "temps = []", "skipped = 0", 'f = open("weather.txt", "r")', "for line in f:", "    rec = line.strip()",
             '    p = rec.split(",")', "    try:", "        t = int(p[1])", "        days.append(p[0])", "        temps.append(t)",
             "    except ValueError:", "        skipped = skipped + 1", "f.close()", 'print(len(temps), "good rows")', 'print(skipped, "skipped")']
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Skipping bad rows",
    "intro": "<p>Real files have mistakes: a missing reading, or a word where a number should be. "
             "The clean stage checks every row, skips the bad ones and counts them, so the analysis only uses good data.</p>",
    "terms": [
        old("Bad row"),
        old("ValueError"),
        old("Skip"),
        term("Empty field", "A field with nothing in it. Tue, splits into Tue and an empty string.", eg='p = ["Tue", ""]', mark='""'),
        term("Skipped count", "A counter of the bad rows left out, so the report can say how many there were.", eg="skipped = skipped + 1", mark="skipped"),
    ],
    "steps": [
        "<code>Tue,</code> has an empty field: <code>p[1]</code> is <code>\"\"</code>.",
        "<code>Wed,abc</code> has the wrong kind of data: <code>p[1]</code> is <code>\"abc\"</code>.",
        "<code>int(\"\")</code> and <code>int(\"abc\")</code> both stop the program with a <code>ValueError</code>.",
        "Put the risky lines under <code>try:</code>. If <code>int()</code> fails, Python jumps to <code>except ValueError:</code>.",
        "In <code>except</code>, add 1 to <code>skipped</code>. The loop then carries on with the next line.",
        "Append to the arrays only inside <code>try</code>, after <code>int()</code> worked, so bad rows never reach them.",
        "Pseudocode has no <code>try</code>. The notes show the Python only for this part.",
    ],
    "images": [
        img("data-bad-rows.svg", "Two kinds of bad row."),
        img("data-try-except.svg", "except runs when int() fails."),
        img("data-skip-count.svg", "Skip the row and count it."),
    ],
    "example": {
        "title": "skip and count",
        "intro": "<p>Click <strong>Try it</strong>. Then fix <code>Tue,</code> in the Files panel to <code>Tue,20</code> and run it again.</p>",
        "code": SKIP_CODE,
        "vfiles": BADW,
        "explain": [
            "The program shows <code>3 good rows</code> and <code>2 skipped</code>.",
            "After the fix it shows <code>4 good rows</code> and <code>1 skipped</code>.",
            "The program never crashes, whatever is in the file.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "temps.append(int(p[1]))",
         "why": "Outside try, a bad row stops the program with a ValueError.",
         "right": "    t = int(p[1])"},
        {"wrong": "except:",
         "why": "A bare except hides every error, even typing mistakes. Name the error you expect.",
         "right": "except ValueError:"},
    ],
    "practice": [
        task("Easy", "Is it a number?",
             "<p>Ask <code>Reading: </code>. If it is a whole number, show <code>OK</code>. If not, show <code>Bad row</code>. "
             "Test it: <code>12</code> shows <code>OK</code>. <code>abc</code> shows <code>Bad row</code>.</p>",
             [TURN, ""],
             ['s = input("Reading: ")', "try:", "    n = int(s)", '    print("OK")', "except ValueError:", '    print("Bad row")'],
             explain="<p>If <code>int(s)</code> fails, the <code>print(\"OK\")</code> line never runs.</p>"),
        task("Medium", "Rain readings",
             "<p><code>rain.txt</code> holds the rain in mm for each day. Load the good readings into <code>rain</code> and count the bad rows. "
             "It should show <code>3 good rows</code> and <code>2 skipped</code>.</p>",
             [TURN, ""],
             ["rain = []", "skipped = 0", 'f = open("rain.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")',
              "    try:", "        rain.append(int(p[1]))", "    except ValueError:", "        skipped = skipped + 1", "f.close()",
              'print(len(rain), "good rows")', 'print(skipped, "skipped")'],
             explain="<p><code>0</code> is a good reading: a dry day. Only <code>x</code> and the empty field are bad.</p>",
             vfiles=RAIN),
        task("Challenge", "Total the good rows",
             "<p><code>sales.txt</code> holds the cakes sold each day. Add up the good rows and count the bad ones. "
             "Show <code>Total: 10</code> and <code>Skipped: 2</code>.</p>",
             [TURN, ""],
             ["total = 0", "skipped = 0", 'f = open("sales.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")',
              "    try:", "        n = int(p[1])", "        total = total + n", "    except ValueError:", "        skipped = skipped + 1", "f.close()",
              'print("Total:", total)', 'print("Skipped:", skipped)'],
             explain="<p>Add inside <code>try</code>, after <code>int()</code> worked. A bad row adds nothing.</p>",
             vfiles=SALES),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "Trace the program. The first row is done for you. Write the value of rec and skipped each time round the loop, then the output.",
    SKIP_CODE,
    ["rec", "skipped", "OUTPUT"],
    [["", "0", ""], ["Mon,18", "", ""], ["Tue,", "1", ""], ["Wed,abc", "2", ""], ["Thu,24", "", ""], ["Fri,18", "", ""],
     ["", "", "3 good rows"], ["", "", "2 skipped"]],
    "Tue, has an empty field and Wed,abc is not a number, so int() fails on both and skipped goes up to 2. The other 3 rows reach temps.",
    vfiles=BADW))
runs(C, "example", SKIP_CODE, [], BADW, "3 good rows", "2 skipped")
runs(C, "number 12", cp["practice"][0]["solution"], ["12"], {}, "OK")
runs(C, "number abc", cp["practice"][0]["solution"], ["abc"], {}, "Bad row")
runs(C, "rain", cp["practice"][1]["solution"], [], RAIN, "3 good rows", "2 skipped")
runs(C, "sales", cp["practice"][2]["solution"], [], SALES, "Total: 10", "Skipped: 2")

# 3. Totals, averages and extremes -----------------------------------------------------------
C = "totals-averages-and-extremes"
RANGEW = {"weather.txt": ["Mon,12", "Tue,", "Wed,21", "Thu,xx", "Fri,15", "Sat,12"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Totals, averages and extremes",
    "intro": "<p>The analyse stage works on the clean arrays. Three standard jobs come up again and again: "
             "the total, the average, and the highest or lowest reading with its day.</p>",
    "terms": [
        term("Range", "The highest minus the lowest. It shows how spread out the readings are.", eg="rng = top - low", mark="top - low"),
        term("Hand check", "Working out the answer yourself, so you can test that the program is right.", eg="18 + 24 + 18 = 60", mark="60"),
    ],
    "steps": [
        "Total: start at 0 and add each reading in a loop.",
        "Average: divide the total by <code>len(temps)</code>, the number of good readings. Do not divide by the number of lines in the file.",
        "Highest: keep <code>best</code>, the index of the highest so far. Start at 0, the first reading.",
        "If <code>temps[i] &gt; temps[best]</code>, the new reading is higher, so <code>best = i</code>.",
        "<code>days[best]</code> is the day of the highest reading, because the arrays are parallel.",
        "Lowest: the same, with <code>&lt;</code> in place of <code>&gt;</code>.",
        "Test with a small file and do a hand check: work out the answer yourself first.",
    ],
    "images": [
        img("data-average.svg", "Divide by the good readings only."),
        img("data-highest.svg", "best holds the index of the highest."),
    ],
    "example": {
        "title": "average and hottest",
        "intro": "<p>Click <strong>Try it</strong>. Do a hand check: (18 + 24 + 18) / 3 = 20. Then change 24 to 30 and run it again.</p>",
        "code": ["temps = [18, 24, 18]", 'days = ["Mon", "Thu", "Fri"]', "total = 0", "best = 0", "for i in range(len(temps)):",
                 "    total = total + temps[i]", "    if temps[i] > temps[best]:", "        best = i", "avg = total / len(temps)",
                 'print("Average:", avg)', 'print("Hottest:", days[best])'],
        "pseudo": ["Total " + AR + " 0", "Best " + AR + " 1", "FOR I " + AR + " 1 TO 3", "  Total " + AR + " Total + Temps[I]",
                   "  IF Temps[I] > Temps[Best]", "    THEN", "      Best " + AR + " I", "  ENDIF", "NEXT I", "Avg " + AR + " Total / 3",
                   'OUTPUT "Average: ", Avg', 'OUTPUT "Hottest: ", Days[Best]'],
        "explain": [
            "The program shows <code>Average: 20.0</code> and <code>Hottest: Thu</code>.",
            "One loop does two jobs: it adds to the total and checks for a new highest.",
            "Pseudocode arrays usually start at 1, so <code>Best</code> starts at 1.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "avg = total / 5",
         "why": "5 is the number of lines. Bad rows were skipped, so divide by the good readings.",
         "right": "avg = total / len(temps)"},
        {"wrong": "if temps[i] > best:",
         "why": "best is a position, not a reading. Compare with the reading at that position.",
         "right": "if temps[i] > temps[best]:"},
    ],
    "practice": [
        task("Easy", "Average sunshine",
             "<p>Find the average of the hours in <code>hours</code>. It should show <code>Average: 6.0</code>.</p>",
             ["hours = [6, 8, 4]", TURN, ""],
             ["hours = [6, 8, 4]", "total = 0", "for h in hours:", "    total = total + h", "avg = total / len(hours)", 'print("Average:", avg)'],
             solution_pseudo=["Total " + AR + " 0", "FOR I " + AR + " 1 TO 3", "  Total " + AR + " Total + Hours[I]", "NEXT I",
                              "Avg " + AR + " Total / 3", 'OUTPUT "Average: ", Avg'],
             explain="<p>Hand check: 6 + 8 + 4 = 18, and 18 / 3 = 6.</p>"),
        task("Medium", "Coldest day",
             "<p>Find the lowest temperature and its day. It should show <code>Coldest: Tue 9</code>.</p>",
             ["temps = [18, 9, 21]", 'days = ["Mon", "Tue", "Wed"]', TURN, ""],
             ["temps = [18, 9, 21]", 'days = ["Mon", "Tue", "Wed"]', "low = 0", "for i in range(len(temps)):",
              "    if temps[i] < temps[low]:", "        low = i", "d = days[low]", "t = temps[low]", 'print("Coldest:", d, t)'],
             explain="<p>The same as the highest, but with <code>&lt;</code>. <code>low</code> is a position, so it picks the day too.</p>"),
        task("Challenge", "The range",
             "<p>Load the good readings from <code>weather.txt</code>, skipping the bad rows. Show <code>Highest: 21</code>, <code>Lowest: 12</code> and "
             "<code>Range: 9</code>. You can use <code>max()</code> and <code>min()</code>.</p>",
             [TURN, ""],
             ["temps = []", "skipped = 0", 'f = open("weather.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")', "    try:",
              "        t = int(p[1])", "        temps.append(t)", "    except ValueError:", "        skipped = skipped + 1", "f.close()", "top = max(temps)", "low = min(temps)",
              'print("Highest:", top)', 'print("Lowest:", low)', 'print("Range:", top - low)'],
             explain="<p>Hand check: the good readings are 12, 21, 15 and 12, so 21 - 12 = 9.</p>",
             vfiles=RANGEW),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "Trace the program. The first row is done for you. Write the value of i and best each time they change, then the output.",
    ["temps = [18, 24, 12, 24]", 'days = ["A", "B", "C", "D"]', "best = 0", "for i in range(4):", "    if temps[i] > temps[best]:",
     "        best = i", "print(days[best], temps[best])"],
    ["i", "best", "OUTPUT"],
    [["0", "0", ""], ["1", "1", ""], ["2", "", ""], ["3", "", ""], ["", "", "B 24"]],
    "24 beats 18, so best becomes 1. 12 is lower, and the second 24 is not higher than 24, so best stays 1 and the program shows the first hottest day, B.",
    pseudo=None))
runs(C, "example", cp["example"]["code"], [], {}, "Average: 20.0", "Hottest: Thu")
runs(C, "average", cp["practice"][0]["solution"], [], {}, "Average: 6.0")
runs(C, "coldest", cp["practice"][1]["solution"], [], {}, "Coldest: Tue 9")
runs(C, "range", cp["practice"][2]["solution"], [], RANGEW, "Highest: 21", "Lowest: 12", "Range: 9")

# 4. Counting groups -------------------------------------------------------------------------
C = "counting-groups"
RAIN2 = {"rain.txt": ["Mon,0", "Tue,3", "Wed,x", "Thu,8", "Fri,0", "Sat,", "Sun,5"]}
SHOP = {"sales.txt": ["Mon,12", "Tue,55", "Wed,x", "Thu,30", "Fri,48", "Sat,70"]}
COUNT_CODE = ["temps = [18, 24, 12, 25, 9]", "cold = 0", "mild = 0", "hot = 0", "for t in temps:", "    if t < 15:", "        cold = cold + 1",
              "    elif t < 22:", "        mild = mild + 1", "    else:", "        hot = hot + 1", "print(cold, mild, hot)"]
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Counting groups",
    "intro": "<p>Sometimes the question is not \"what is the average?\" but \"how many of each kind?\". "
             "Each reading goes into one category, and each category has its own counter.</p>",
    "terms": [
        old("Category"),
        term("Frequency", "How many readings fall in one category.", eg="Cold: 2", mark="2"),
    ],
    "steps": [
        "Choose the categories and their limits: cold is below 15, mild is below 22, hot is the rest.",
        "Make one counter for each category and set each one to 0.",
        "Loop through the readings. Use <code>if</code>, <code>elif</code> and <code>else</code>, so each reading goes into exactly one category.",
        "The order matters: check the lowest limit first. A reading of 12 is also below 22, but <code>elif</code> is skipped once <code>if</code> is true.",
        "Check the limits: 15 is not below 15, so it is mild.",
        "At the end, the counters must add up to the number of good readings. If they do not, a reading was missed or counted twice.",
        "Pseudocode puts an <code>IF</code> inside the <code>ELSE</code>, or uses <code>CASE OF</code>.",
    ],
    "images": [
        img("data-categories.svg", "Each reading goes into one category."),
        img("data-counters-add-up.svg", "The counters add up to the readings."),
    ],
    "example": {
        "title": "cold, mild or hot",
        "intro": "<p>Click <strong>Try it</strong>. Then add 15 to the list and predict which counter goes up.</p>",
        "code": COUNT_CODE,
        "pseudo": ["FOR I " + AR + " 1 TO 5", "  T " + AR + " Temps[I]", "  IF T < 15", "    THEN", "      Cold " + AR + " Cold + 1", "    ELSE",
                   "      IF T < 22", "        THEN", "          Mild " + AR + " Mild + 1", "        ELSE", "          Hot " + AR + " Hot + 1",
                   "      ENDIF", "  ENDIF", "NEXT I"],
        "explain": [
            "The program shows <code>2 1 2</code>: 12 and 9 are cold, 18 is mild, 24 and 25 are hot.",
            "2 + 1 + 2 = 5, the number of readings, so nothing was missed.",
            "With 15 added, <code>mild</code> goes up to 2.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "if t < 22:",
         "why": "Two ifs count a cold reading twice, because 12 is below 15 and below 22. Use elif.",
         "right": "elif t < 22:"},
        {"wrong": "if t <= 15:",
         "why": "Cold is below 15, so 15 must be mild. Check each limit with a test.",
         "right": "if t < 15:"},
    ],
    "practice": [
        task("Easy", "Pass or fail",
             "<p>A pass is 50 or more. Count the passes and fails in <code>marks</code>. It should show <code>Pass: 3</code> and <code>Fail: 2</code>.</p>",
             ["marks = [45, 72, 38, 90, 50]", TURN, ""],
             ["marks = [45, 72, 38, 90, 50]", "ok = 0", "bad = 0", "for m in marks:", "    if m >= 50:", "        ok = ok + 1", "    else:",
              "        bad = bad + 1", 'print("Pass:", ok)', 'print("Fail:", bad)'],
             solution_pseudo=["FOR I " + AR + " 1 TO 5", "  IF Marks[I] >= 50", "    THEN", "      Ok " + AR + " Ok + 1", "    ELSE",
                              "      Bad " + AR + " Bad + 1", "  ENDIF", "NEXT I"],
             explain="<p>50 is a pass, so the test is <code>&gt;= 50</code>. Hand check: 72, 90 and 50 pass.</p>"),
        task("Medium", "Dry or wet",
             "<p>Load <code>rain.txt</code>, skipping bad rows. A day with 0 mm is dry, any more is wet. "
             "Show <code>Dry: 2</code>, <code>Wet: 3</code> and <code>Skipped: 2</code>.</p>",
             [TURN, ""],
             ["dry = 0", "wet = 0", "skipped = 0", 'f = open("rain.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")',
              "    try:", "        mm = int(p[1])", "        if mm == 0:", "            dry = dry + 1", "        else:", "            wet = wet + 1",
              "    except ValueError:", "        skipped = skipped + 1", "f.close()", 'print("Dry:", dry)', 'print("Wet:", wet)',
              'print("Skipped:", skipped)'],
             explain="<p>Count inside <code>try</code>, after <code>int()</code> worked. 2 + 3 + 2 = 7, the number of lines.</p>",
             vfiles=RAIN2),
        task("Challenge", "Three groups add up",
             "<p>Load <code>sales.txt</code>, skipping bad rows. Under 20 is low, under 50 is mid, the rest is high. "
             "Show <code>Low: 1</code>, <code>Mid: 2</code>, <code>High: 2</code>, then <code>Counted: 5</code> and <code>Good rows: 5</code>.</p>",
             [TURN, ""],
             ["sales = []", "skipped = 0", 'f = open("sales.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")', "    try:",
              "        s = int(p[1])", "        sales.append(s)", "    except ValueError:", "        skipped = skipped + 1", "f.close()", "low = 0", "mid = 0", "high = 0",
              "for s in sales:", "    if s < 20:", "        low = low + 1", "    elif s < 50:", "        mid = mid + 1", "    else:",
              "        high = high + 1", 'print("Low:", low)', 'print("Mid:", mid)', 'print("High:", high)', "counted = low + mid + high",
              'print("Counted:", counted)', 'n = len(sales)', 'print("Good rows:", n)'],
             explain="<p>Load and clean first, then count. The last two lines prove that every good reading was counted once.</p>",
             vfiles=SHOP),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "Trace the program. The first row is done for you. Write the value of t, and the counter that changes, each time round the loop.",
    COUNT_CODE,
    ["t", "cold", "mild", "hot", "OUTPUT"],
    [["", "0", "0", "0", ""], ["18", "", "1", "", ""], ["24", "", "", "1", ""], ["12", "1", "", "", ""], ["25", "", "", "2", ""],
     ["9", "2", "", "", ""], ["", "", "", "", "2 1 2"]],
    "Each reading changes exactly one counter. 18 is mild, 24 and 25 are hot, 12 and 9 are cold. 2 + 1 + 2 = 5 readings.",
    pseudo=None))
runs(C, "example", COUNT_CODE, [], {}, "2 1 2")
runs(C, "pass fail", cp["practice"][0]["solution"], [], {}, "Pass: 3", "Fail: 2")
runs(C, "dry wet", cp["practice"][1]["solution"], [], RAIN2, "Dry: 2", "Wet: 3", "Skipped: 2")
runs(C, "groups", cp["practice"][2]["solution"], [], SHOP, "Low: 1", "Mid: 2", "High: 2", "Counted: 5", "Good rows: 5")

# 5. A tidy report ---------------------------------------------------------------------------
C = "a-tidy-report"
SUNBAD = {"sun.txt": ["Mon,6", "Tue,", "Wed,8", "Thu,x", "Fri,10"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "A tidy report",
    "intro": "<p>The report stage shows the results so a reader understands them at a glance: a heading, then the results, lined up in columns. "
             "An <strong>f-string</strong> puts values straight into the text.</p>",
    "terms": [
        old("Report"),
        old("f-string"),
        term("Width", "The number of spaces a value fills. A short value is padded with spaces.", eg='f"{day:<6}"', mark="6"),
        term("Alignment", "&lt; lines values up on the left. &gt; lines them up on the right, which suits numbers.", eg='f"{t:>4}"', mark=">"),
    ],
    "steps": [
        "Start with a heading and a line under it, such as <code>WEATHER REPORT</code>.",
        "<code>f\"{day}: {t}\"</code> swaps <code>{day}</code> and <code>{t}</code> for their values. Do not forget the <code>f</code>.",
        "<code>{day:&lt;6}</code> fills 6 spaces, with the day on the left.",
        "<code>{t:&gt;4}</code> fills 4 spaces, with the number on the right, so units line up under units.",
        "<code>{avg:.1f}</code> shows the number with 1 decimal place.",
        "Give the column headings the same widths as the values below them.",
        "Pseudocode has no f-strings. Use <code>OUTPUT</code> with commas between the parts.",
    ],
    "images": [
        img("data-fstring-report.svg", "An f-string puts values into the text."),
        img("data-columns.svg", "Width and alignment line up the columns."),
        img("data-report-layout.svg", "Heading first, then the results."),
    ],
    "example": {
        "title": "a weather table",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>&lt;6</code> to <code>&lt;9</code> and see the numbers move.</p>",
        "code": ['days = ["Mon", "Thu", "Fri"]', "temps = [18, 24, 9]", 'print("Day   Temp")', "for i in range(3):",
                 "    d = days[i]", "    t = temps[i]", '    print(f"{d:<6}{t:>4}")', "avg = sum(temps) / 3", 'print(f"Average: {avg:.1f}")'],
        "pseudo": ['OUTPUT "Day   Temp"', "FOR I " + AR + " 1 TO 3", '  OUTPUT Days[I], Temps[I]', "NEXT I", "Avg " + AR + " (18 + 24 + 9) / 3",
                   'OUTPUT "Average: ", Avg'],
        "explain": [
            "Each row has the day on the left and the temperature lined up on the right, under <code>Temp</code>.",
            "The last line shows <code>Average: 17.0</code>.",
            "Changing 6 to 9 moves the numbers 3 spaces to the right, away from the heading. Headings and values need the same widths.",
        ],
    },
    "mistakes": [
        {"wrong": 'print("{d}: {t}")',
         "why": "Without the f, Python shows the braces and the names, not the values.",
         "right": 'print(f"{d}: {t}")'},
        {"wrong": 'print(f"{avg:.1f")',
         "why": "Every { needs its }. The format goes inside the braces.",
         "right": 'print(f"{avg:.1f}")'},
    ],
    "practice": [
        task("Easy", "One f-string",
             "<p>Use one f-string to show <code>Ana scored 30 points</code>.</p>",
             ['n = "Ana"', "s = 30", TURN, ""],
             ['n = "Ana"', "s = 30", 'msg = f"{n} scored {s} points"', "print(msg)"],
             explain="<p>Each name in braces is swapped for its value. The spaces around the braces stay as they are.</p>"),
        task("Medium", "Line up the table",
             "<p>Show each name with <code>:&lt;6</code> and each score with <code>:&gt;4</code>. "
             "The first line should be <code>Ana     30</code> and the last <code>Lee    100</code>.</p>",
             ['names = ["Ana", "Raj", "Lee"]', "pts = [30, 7, 100]", TURN, ""],
             ['names = ["Ana", "Raj", "Lee"]', "pts = [30, 7, 100]", "for i in range(3):", "    n = names[i]", "    s = pts[i]", '    print(f"{n:<6}{s:>4}")'],
             explain="<p>Right alignment puts the units of 30, 7 and 100 under each other.</p>"),
        task("Challenge", "Sunshine report",
             "<p>Load <code>sun.txt</code>, skipping bad rows. Show <code>SUN REPORT</code>, then <code>Good rows: 3</code>, <code>Skipped: 2</code> "
             "and <code>Average: 8.0</code> (1 decimal place).</p>",
             [TURN, ""],
             ["hours = []", "skipped = 0", 'f = open("sun.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")',
              "    try:", "        h = int(p[1])", "        hours.append(h)", "    except ValueError:", "        skipped = skipped + 1", "f.close()",
              "avg = sum(hours) / len(hours)", 'print("SUN REPORT")', 'print("----------")', 'n = len(hours)', 'print(f"Good rows: {n}")',
              'print(f"Skipped: {skipped}")', 'print(f"Average: {avg:.1f}")'],
             explain="<p>Hand check: (6 + 8 + 10) / 3 = 8. The report says how many rows were skipped, so the reader can trust it.</p>",
             vfiles=SUNBAD),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], {}, "Day   Temp\nMon     18\nThu     24\nFri      9", "Average: 17.0")
runs(C, "one f-string", cp["practice"][0]["solution"], [], {}, "Ana scored 30 points")
runs(C, "table", cp["practice"][1]["solution"], [], {}, "Ana     30\nRaj      7\nLee    100")
runs(C, "sun report", cp["practice"][2]["solution"], [], SUNBAD, "SUN REPORT", "Good rows: 3", "Skipped: 2", "Average: 8.0")

# 6. Text bar charts -------------------------------------------------------------------------
C = "text-bar-charts"
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Text bar charts",
    "intro": "<p>A bar chart shows the size of each reading at a glance. In a text program, a bar is a row of characters, "
             "made by multiplying a string by a number.</p>",
    "terms": [
        old("Text bar chart"),
        term("String repetition", "* with a string and a whole number repeats the string.", eg='"#" * 3', mark="* 3"),
        term("Scale", "Divide big numbers so the bars fit on the screen.", eg="n = int(s / 10)", mark="/ 10"),
    ],
    "steps": [
        "<code>\"#\" * 5</code> gives <code>#####</code>. The number must be a whole number (an int).",
        "Make one bar for each reading, in a loop.",
        "Put a label before each bar, lined up with a width: <code>f\"{day:&lt;5}{bar}\"</code>.",
        "A reading of 120 makes a bar too long for a phone. Scale it: divide by 10 first.",
        "<code>s / 10</code> gives a decimal, such as 4.5, so turn it into an int: <code>int(s / 10)</code>.",
        "Show the real value after the bar, so the reader knows what one <code>#</code> stands for.",
        "Pseudocode has no string repetition. It uses a loop that adds one <code>#</code> at a time.",
    ],
    "images": [
        img("data-bar-repeat.svg", "A bar is a character times a number."),
        img("data-bar-label.svg", "The label goes before the bar."),
        img("data-bar-scale.svg", "Scale big numbers down."),
    ],
    "example": {
        "title": "a labelled chart",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>\"#\"</code> to <code>\"*\"</code> and run it again.</p>",
        "code": ['days = ["Mon", "Tue", "Wed"]', "cakes = [3, 5, 2]", "for i in range(3):", "    bar = \"#\" * cakes[i]",
                 "    d = days[i]", '    print(f"{d:<5}{bar}")'],
        "pseudo": ["FOR I " + AR + " 1 TO 3", '  Bar ' + AR + ' ""', "  FOR J " + AR + " 1 TO Cakes[I]", '    Bar ' + AR + ' Bar & "#"', "  NEXT J",
                   '  OUTPUT Days[I], " ", Bar', "NEXT I"],
        "explain": [
            "The chart shows <code>Mon  ###</code>, <code>Tue  #####</code> and <code>Wed  ##</code>.",
            "The labels all fill 5 spaces, so the bars start in the same column.",
            "The pseudocode builds each bar one character at a time with <code>&amp;</code>.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": '"#" + 5',
         "why": "+ cannot join text and a number, so this gives a TypeError. Use *.",
         "right": '"#" * 5'},
        {"wrong": "n = s / 10",
         "why": "s / 10 is a decimal, such as 4.5, and a string cannot be repeated 4.5 times.",
         "right": "n = int(s / 10)"},
    ],
    "practice": [
        task("Easy", "A row of stars",
             "<p>Ask <code>Stars: </code> and show that many <code>*</code> on one line. Test it: <code>4</code> shows <code>****</code>.</p>",
             [TURN, ""],
             ['n = int(input("Stars: "))', 'print("*" * n)'],
             explain="<p><code>input()</code> gives text, so <code>int()</code> turns it into a number first.</p>"),
        task("Medium", "Label the bars",
             "<p>Show a bar of <code>#</code> for each person's votes, with the name before it in 5 spaces. "
             "It should show <code>Ana  ####</code>, <code>Raj  ##</code> and <code>Lee  #####</code>.</p>",
             ['names = ["Ana", "Raj", "Lee"]', "votes = [4, 2, 5]", TURN, ""],
             ['names = ["Ana", "Raj", "Lee"]', "votes = [4, 2, 5]", "for i in range(3):", '    bar = "#" * votes[i]', "    n = names[i]",
              '    print(f"{n:<5}{bar}")'],
             explain="<p>The same index picks the name and its votes, because the lists are parallel.</p>"),
        task("Challenge", "Chart from the file",
             "<p>Load <code>sales.txt</code>, skipping bad rows. Show a labelled bar for each good row, then the skipped count. "
             "It should show <code>Mon  ###</code>, <code>Wed  #####</code>, <code>Fri  ##</code> and <code>Skipped: 2</code>.</p>",
             [TURN, ""],
             ["skipped = 0", 'f = open("sales.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")', "    try:",
              "        n = int(p[1])", '        bar = "#" * n', "        d = p[0]", '        print(f"{d:<5}{bar}")', "    except ValueError:",
              "        skipped = skipped + 1", "f.close()", 'print("Skipped:", skipped)'],
             explain="<p>A bad row has no number, so it gets no bar. It is counted instead.</p>",
             vfiles=SALES),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "Trace the program. The first row is done for you. Write the values of s and n, and the line it shows, each time round the loop.",
    ["sales = [120, 45, 80]", "for s in sales:", "    n = int(s / 10)", '    print("#" * n, s)'],
    ["s", "n", "OUTPUT"],
    [["120", "12", "############ 120"], ["45", "4", "#### 45"], ["80", "8", "######## 80"]],
    "Each sale is divided by 10 and turned into an int, so 45 gives 4, not 4.5. The bar has n characters, then the real value.",
    pseudo=None))
runs(C, "example", cp["example"]["code"], [], {}, "Mon  ###\nTue  #####\nWed  ##")
runs(C, "stars", cp["practice"][0]["solution"], ["4"], {}, "****")
runs(C, "votes", cp["practice"][1]["solution"], [], {}, "Ana  ####\nRaj  ##\nLee  #####")
runs(C, "chart file", cp["practice"][2]["solution"], [], SALES, "Mon  ###\nWed  #####\nFri  ##", "Skipped: 2")

# 7. The weather analyser --------------------------------------------------------------------
C = "data-analysis-quiz-and-project"
ALLBAD = {"weather.txt": ["Mon,", "Tue,x"]}
RAIN3 = {"rain.txt": ["Mon,4", "Tue,x", "Wed,9", "Thu,", "Fri,2"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "The weather analyser",
    "intro": "<p>The project puts every stage together: load and clean the file, analyse the good readings, and show a tidy report with a bar chart. "
             "Build and test one stage at a time.</p>",
    "steps": [
        "Plan the stages first: load and clean, analyse, report.",
        "Load and clean in one loop: good readings go into <code>days</code> and <code>temps</code>, bad rows add 1 to <code>skipped</code>.",
        "Before you divide, check <code>len(temps) == 0</code>. A file with only bad rows would give a <code>ZeroDivisionError</code>.",
        "Analyse: the average, and the index of the hottest day.",
        "Report: a heading, the counts, the average to 1 decimal place, then a bar for each day.",
        "Test with four files: normal data, only bad rows, one reading, and readings right on the category limits.",
        "Hand check every result against the file before you trust it.",
    ],
    "images": [
        img("data-project-plan.svg", "The stages of the weather analyser."),
    ],
    "example": {
        "title": "the analyser",
        "intro": "<p>Click <strong>Try it</strong>. Then delete every good row in the Files panel and run it again.</p>",
        "code": ["days = []", "temps = []", "skipped = 0", 'f = open("weather.txt", "r")', "for line in f:", "    rec = line.strip()",
                 '    p = rec.split(",")', "    try:", "        t = int(p[1])", "        days.append(p[0])", "        temps.append(t)",
                 "    except ValueError:", "        skipped = skipped + 1", "f.close()", 'print("WEATHER REPORT")', 'print(f"Skipped: {skipped}")',
                 "if len(temps) == 0:", '    print("No good readings")', "else:", "    n = len(temps)", "    a = sum(temps) / n", '    print(f"Average: {a:.1f}")',
                 "    for i in range(n):", '        bar = "#" * temps[i]', "        d = days[i]", '        print(f"{d:<5}{bar}")'],
        "vfiles": BADW,
        "explain": [
            "The report shows <code>Skipped: 2</code>, <code>Average: 20.0</code> and a bar for Mon, Thu and Fri.",
            "With only bad rows, it shows <code>No good readings</code> and does not crash.",
            "The analyse and report lines are under <code>else</code>, so they only run when there is data.",
        ],
    },
    "mistakes": [
        {"wrong": "avg = total / len(temps)",
         "why": "With no good readings, len(temps) is 0, and dividing by 0 crashes the program. Check first.",
         "right": "if len(temps) == 0:"},
        {"wrong": 'print("Skipped:", 0)',
         "why": "Never type a result into the code. Show the variable, so the report is true for any file.",
         "right": 'print("Skipped:", skipped)'},
    ],
    "practice": [
        task("Easy", "No good readings",
             "<p>If <code>temps</code> is empty, show <code>No good readings</code>. If not, show the average. Test it with "
             "<code>[]</code>, then with <code>[10, 20]</code> (it should show <code>15.0</code>).</p>",
             ["temps = []", TURN, ""],
             ["temps = []", "if len(temps) == 0:", '    print("No good readings")', "else:", "    n = len(temps)", "    print(sum(temps) / n)"],
             solution_pseudo=["IF Count = 0", "  THEN", '    OUTPUT "No good readings"', "  ELSE", "    OUTPUT Total / Count", "ENDIF"],
             explain="<p>The check comes before the divide, so the program can never divide by 0.</p>"),
        task("Medium", "Rain total and average",
             "<p>Load <code>rain.txt</code>, skipping bad rows. Show <code>Total: 15</code> and <code>Average: 5.0</code>. "
             "If there are no good readings, show <code>No good readings</code> instead.</p>",
             [TURN, ""],
             ["rain = []", "skipped = 0", 'f = open("rain.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")', "    try:",
              "        rain.append(int(p[1]))", "    except ValueError:", "        skipped = skipped + 1", "f.close()", "if len(rain) == 0:",
              '    print("No good readings")', "else:", "    total = sum(rain)", "    a = total / len(rain)", '    print("Total:", total)',
              '    print(f"Average: {a:.1f}")'],
             explain="<p>Test it twice: with the file as it is, then with only bad rows in it. Hand check: 4 + 9 + 2 = 15, and 15 / 3 = 5.</p>",
             vfiles=RAIN3),
        task("Challenge", "Rain analyser",
             "<p>Load <code>rain.txt</code>, skipping and counting bad rows. Show <code>RAIN REPORT</code>, <code>Skipped: 2</code>, "
             "<code>Wettest: Wed 9</code>, then a labelled bar for each good day, such as <code>Mon  ####</code>.</p>",
             [TURN, ""],
             ["days = []", "rain = []", "skipped = 0", 'f = open("rain.txt", "r")', "for line in f:", "    rec = line.strip()", '    p = rec.split(",")',
              "    try:", "        mm = int(p[1])", "        days.append(p[0])", "        rain.append(mm)", "    except ValueError:",
              "        skipped = skipped + 1", "f.close()", 'print("RAIN REPORT")', 'print("Skipped:", skipped)', "if len(rain) > 0:", "    top = 0",
              "    for i in range(len(rain)):", "        w = rain[i]", "        if w > rain[top]:", "            top = i", "    d = days[top]", "    w = rain[top]", '    print("Wettest:", d, w)',
              "    for i in range(len(rain)):", '        bar = "#" * rain[i]', "        d = days[i]", '        print(f"{d:<5}{bar}")'],
             explain="<p>All four stages in one program. Build the load first, test it, then add the analysis and the report.</p>",
             vfiles=RAIN3),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], BADW, "Skipped: 2", "Average: 20.0", "Mon  ##################\nThu  ########################\nFri  ##################")
runs(C, "example only bad", cp["example"]["code"], [], ALLBAD, "Skipped: 2", "No good readings")
runs(C, "no readings empty", cp["practice"][0]["solution"], [], {}, "No good readings")
runs(C, "no readings 10 20", [l.replace("temps = []", "temps = [10, 20]") if l == "temps = []" else l for l in cp["practice"][0]["solution"]], [], {}, "15.0")
runs(C, "rain total", cp["practice"][1]["solution"], [], RAIN3, "Total: 15", "Average: 5.0")
runs(C, "rain total only bad", cp["practice"][1]["solution"], [], {"rain.txt": ["Mon,", "Tue,x"]}, "No good readings")
runs(C, "rain analyser", cp["practice"][2]["solution"], [], RAIN3, "RAIN REPORT", "Skipped: 2", "Wettest: Wed 9", "Mon  ####\nWed  #########\nFri  ##")
runs(C, "rain analyser only bad", cp["practice"][2]["solution"], [], {"rain.txt": ["Mon,", "Tue,x"]}, "Skipped: 2")

notes = {
    "title": "Section 9 Notes: Data Analysis",
    "summary": "Detailed notes for Section 9 of Python for Real Projects: the analysis pipeline, skipping bad rows, totals, averages and extremes, "
               "counting groups, tidy reports with f-strings and text bar charts, with Python beside Cambridge pseudocode, "
               "trace tables to fill in and practice tasks.",
    "concepts": concepts,
}


# ---- checks ----------------------------------------------------------------------------------
def lines_of(c):
    ex = c.get("example", {})
    yield from ex.get("code", []) + ex.get("pseudo", [])
    for t in c.get("practice", []):
        yield from t["starter"] + t["solution"] + t.get("pseudo", []) + t.get("solution_pseudo", [])
    for m in c.get("mistakes", []):
        yield from [m["wrong"], m["right"]]
    for tr in c.get("trace", []):
        yield from tr["code"] + tr.get("pseudo", [])


problems = [f"Too long ({len(l)}) in {c['id']}: {l}" for c in concepts for l in lines_of(c) if len(l) > MAX]
for c in concepts:
    for t in c.get("terms", []):
        if t.get("mark") and t["mark"] not in (t.get("eg") or ""):
            problems.append(f"Key word card {t['term']} in {c['id']}: mark {t['mark']!r} is not in its example")
    for t in c["practice"]:
        if t["starter"][-1] != "":
            problems.append(f"Starter of {t['title']} in {c['id']} should end with an empty line")


class Sandbox:
    """A temporary folder with real files; programs run inside it with typed inputs."""

    def __init__(self, files):
        self.files = files

    def __enter__(self):
        self.old_cwd = os.getcwd()
        self.dir = tempfile.TemporaryDirectory()
        os.chdir(self.dir.name)
        for name, lines in self.files.items():
            Path(name).write_text("".join(l + "\n" for l in lines), encoding="utf-8")
        return self

    def dump(self):
        return "".join(f"[{p.name}]{p.read_text(encoding='utf-8')}" for p in sorted(Path(".").iterdir()) if p.is_file())

    def __exit__(self, *exc):
        os.chdir(self.old_cwd)
        self.dir.cleanup()


def run(code, inputs, files):
    """Run code with typed inputs and real files; return what it prints plus the files after the run as [name]text."""
    feed = iter(inputs)
    buf = io.StringIO()
    old_input = builtins.input
    builtins.input = lambda prompt="": next(feed)
    try:
        with Sandbox(files) as sb, contextlib.redirect_stdout(buf):
            exec(compile("\n".join(code), "<run>", "exec"), {})
            after = sb.dump()
    finally:
        builtins.input = old_input
    return buf.getvalue() + "\n" + after


def check_trace(cid, tr):
    """Run the trace's code under sys.settrace with its real files and compare every column with the table."""
    cols = tr["columns"]
    hist = {c: [] for c in cols if c != "OUTPUT"}

    def val(names, c):
        m = re.fullmatch(r"(\w+)((?:\[\d+\])+)", c)
        if m:
            if m.group(1) not in names:
                return None
            v = names[m.group(1)]
            for k in re.findall(r"\d+", m.group(2)):
                v = v[int(k)]
            return v
        return names.get(c)

    def note(names):
        for c in hist:
            v = val(names, c)
            if v is not None and (not hist[c] or hist[c][-1] != v):
                hist[c].append(v)

    def tracer(frame, event, arg):
        if frame.f_code.co_filename == "<trace>":
            note(frame.f_locals)
        return tracer

    buf, g = io.StringIO(), {}
    with Sandbox(tr.get("vfiles", {})):
        sys.settrace(tracer)
        with contextlib.redirect_stdout(buf):
            exec(compile("\n".join(tr["code"]), "<trace>", "exec"), g)
        sys.settrace(None)
    note(g)
    want = {c: [str(v) for v in h] for c, h in hist.items()}
    want["OUTPUT"] = [l.strip() for l in buf.getvalue().splitlines()]
    bad = []
    for k, c in enumerate(cols):
        got = [r[k] for r in tr["rows"] if r[k]]
        if got != want[c]:
            bad.append(f"Trace mismatch in {cid}, column {c}: table {got}, Python {want[c]}")
    return bad


def check_file_trace(cid, tr):
    """Run the code with a real file, take a snapshot of the file after open and after every write, and compare with the table."""
    snaps = []
    real_open = builtins.open

    class Spy:
        def __init__(self, f, name):
            self.f, self.name = f, name

        def snap(self):
            self.f.flush()
            with real_open(self.name, encoding="utf-8") as r:
                snaps.append(", ".join(l.strip() for l in r.read().splitlines()) or "empty")

        def write(self, s):
            self.f.write(s)
            self.snap()

        def close(self):
            self.f.close()

        def __getattr__(self, k):
            return getattr(self.f, k)

    def spy_open(name, mode="r", *a, **k):
        f = real_open(name, mode, *a, **k)
        if "w" not in mode and "a" not in mode:
            return f
        s = Spy(f, name)
        if "w" in mode:
            s.snap()
        return s

    with Sandbox(tr.get("vfiles", {})):
        builtins.open = spy_open
        try:
            exec(compile("\n".join(tr["code"]), "<ft>", "exec"), {})
        finally:
            builtins.open = real_open
    got = [r[1] for r in tr["rows"]]
    return [] if got == snaps else [f"File trace mismatch in {cid}: table {got}, Python {snaps}"]


for cid, tr in TRACES:
    problems += check_trace(cid, tr)
for cid, tr in FILETRACES:
    problems += check_file_trace(cid, tr)
for cid, label, code, inputs, files, want in RUNS:
    try:
        got = run(code, inputs, files)
    except Exception as e:   # noqa: BLE001 - report any crash as a problem
        problems.append(f"Run crashed in {cid}, {label}: {e!r}")
        continue
    problems += [f"Run in {cid}, {label}: output lacks {w!r}; got {got!r}" for w in want if w not in got]

if problems:
    print("\n".join(problems))
    sys.exit("notes-9.json not written")
OUT.write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(concepts)} concepts, {len(TRACES) + len(FILETRACES)} traces, {len(RUNS)} runs, "
      f"{sum(len(c.get('terms', [])) for c in concepts)} key word cards)")
