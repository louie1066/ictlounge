"""Data Analysis Advanced, Section 9 Save Time with Automation: content/data-course-3/section-9.json and notes-9.json. Run: python3 scripts/make_data_course3_section9.py
Key word cards, Remember boxes, findings and the project "The Monday Report Robot" were approved by Mark on 2 Jan 2027 (claude/data-analysis-advanced-section9-proposal.md).
The data is invented: trips.csv, and the folders months/, new/ and weeks/ (scripts/make_folders_csv.py), with mistakes on purpose.
Each lesson has its own db. Lesson 3 must not get weeks/, because its pattern */*.csv reads every folder. The AI answers in Lesson 5 are written by us, with typical mistakes."""
from data_course3_lib import card, concept, finish, gaps, has, learn, lesson, py, quiz, task, tf

T = {c["word"]: c for c in (
    card("Automation", "A script does a job that comes back again and again.", "The report of every Monday"),
    card("Pipeline", "Functions that work one after another. Each one uses the result of the one before.", "read, pick, top"),
    card("Default value", "The value that a function uses if you do not give one.", "def top(d, n=3)", "n=3"),
    card("main", "The usual name for the function that starts all the others.", 'main("2026-08")', "main"),
    card("Path", "Says where a file or a folder is.", 'Path("months")', "Path"),
    card("glob", "Finds all the files whose names fit a pattern. The star stands for any text.", 'folder.glob("*.csv")', "glob"),
    card("stem", "The name of a file without its ending.", "2026-07.csv gives 2026-07", "gives 2026-07"),
    card("concat", "Puts tables under each other. They go in as a list.", "pd.concat([a, b])", "concat"),
    card("ignore_index=True", "Gives the rows new numbers, from 0. Without it, each table keeps its old numbers.", "0, 1, 2 and not 0, 1, 0", "0, 1, 2"),
    card("Quiet error", "The code runs and gives a number, but the number is wrong.", "3,802 trips, but really 3,644", "really 3,644"),
    card("isin", "Gives True for each value that is on your list.", "s.isin(ok)", "isin"),
    card("raise", "Stops the code with your own message.", 'raise ValueError("no rows")', "raise"),
    card("try and except", "Python tries the first block. If that kind of error comes, it runs the second block and goes on.", "Skip one bad file, read the others"),
    card("write_text", "Saves text in a file. An old file with the same name is replaced.", "out.write_text(text)", "write_text"),
    card("to_csv", "Saves a table as a CSV file. Add index=False to leave out the row numbers.", 'n.to_csv("months.csv")', "to_csv"),
    card("savefig", "Saves a chart as a picture.", 'fig.savefig("months.png")', "savefig"),
    card("Scheduler", "A program that starts your script at a time that you choose.", "Every Monday at 8:00"),
    card("Prompt", "What you ask an AI to do.", "The columns, one sample row, and the answer you want"),
    card("Made-up tool", "A tool that an AI writes, but that does not exist.", "pd.read_folder", "read_folder"),
    card("Test table", "A tiny table. You can work out its answer in your head.", "10, empty, 20: the mean is 15"),
    card("assert", "Stops the code if something is not true.", "assert mean_min(small) == 15", "assert"),
    card("Second way", "Work out the same number in another way, and compare.", "All stations together: 21,303"),
)}
C = lambda *w: [T[x] for x in w]
REM = {
    1: ["One function does one job.", "Inside a function, use only the names in its brackets.", "Change the code in one place, not in five copies."],
    2: ["Put `sorted( )` around glob, because the order is not certain.", "Write months with two digits: 2026-09, not 2026-9.", "Count the rows before and after concat."],
    3: ["A number without an error message can still be wrong.", "Say what is wrong and in which file.", "Catch only the error that you expect. Never hide all errors.", "Do not guess a repair. Ask the person who sent the file."],
    4: ["Let the code write every number.", "Compare months per day, because they are not equally long.", "Save reports outside the data folder.", "Name the files that were skipped."],
    5: ["You are responsible for the answer, not the AI.", "Test the code on a tiny table first.", "Ask what each line does. If you cannot explain it, do not use it.", "Never paste names, addresses or other private data into a prompt."],
}


def code(*parts):
    """The parts as cells: "# Cell 1", "# Cell 2" and so on"""
    return "\n\n".join(f"# Cell {i}\n{p}" for i, p in enumerate(parts, 1))


MONTHS = "months/2026-07.csv months/2026-08.csv months/2026-09.csv months/2026-10.csv"
WEEKS = "weeks/2026-11-02.csv weeks/2026-11-09.csv weeks/2026-11-16.csv weeks/2026-11-23.csv"
DB3 = f"stations.csv new/2026-11.csv {MONTHS}"

PD = "import pandas as pd"
READ = PD + '''
def read(name):
    t = pd.read_csv(name)
    d = t["trip_date"]
    t["month"] = d.str[:7]
    return t'''
PICK = 'def pick(t, m):\n    return t[t["month"] == m]'
TOP = 'def top(d, n=3):\n    c = d["station"]\n    c = c.value_counts()\n    return c.head(n)'
MAIN = 'def main(m):\n    t = read("trips.csv")\n    d = pick(t, m)\n    print(m, len(d), "trips")\n    return top(d)'
PATH = PD + "\nfrom pathlib import Path"
LIST = 'folder = Path("months")\nfiles = folder.glob("*.csv")\nfiles = sorted(files)'
JOIN = 'parts = []\nfor p in files:\n    d = pd.read_csv(p)\n    d["file"] = p.name\n    parts.append(d)\nt = pd.concat(\n    parts, ignore_index=True\n)'
NAMES = 'f = "stations.csv"\nok = pd.read_csv(f)["name"]'
CHECK = '''def check(d):
    bad = []
    s = d["station"]
    if not s.isin(ok).all():
        bad.append("station")
    m = d["minutes"]
    if (m < 0).any():
        bad.append("minutes")
    if d.duplicated().any():
        bad.append("repeats")
    if bad:
        raise ValueError(bad)'''
NEW = 'd = pd.read_csv(\n    "new/2026-11.csv"\n)'
ALL = 'folder = Path(".")\nfiles = folder.glob("*/*.csv")\nfiles = sorted(files)'
TRY = '''parts = []
skipped = []
for p in files:
    d = pd.read_csv(p)
    try:
        check(d)
        parts.append(d)
    except ValueError as e:
        skipped.append(p.name)
        print(p.name, e)
print(len(parts), "files")'''
MON = PATH + "\n" + LIST + "\n" + JOIN + '\nd = t["trip_date"]\nt["month"] = d.str[:7]'
DAYS = "def days(m):\n    d = pd.Period(m)\n    return d.days_in_month"
REPORT = '''def report(t, m, last):
    n = t["month"]
    n = n.value_counts()
    a = n[m] / days(m)
    b = n[last] / days(last)
    c = a / b - 1
    s = pick(t, m)["station"]
    top = s.mode()[0]
    return "\\n".join([
        f"Report for {m}",
        f"Trips: {n[m]:,}",
        f"Per day: {a:.0f}",
        f"Change: {c:+.0%}",
        f"Busiest: {top}"
    ])'''
YOUR = "# Your code here"
RUNALL = "Click **Try it**, then press **Run all**."
BREAK = "Click **Try it**, then press **Run all**. The last cell stops, and it should."

# What the checks look at: every number that was printed or is on the last line
NUM = r'[float(x) for x in __import__("re").findall(r"-?\d+(?:\.\d+)?(?:e-?\d+)?", __import__("re").sub(r"(?<=\d),(?=\d{3}(?!\d))", "", _out + " " + str(_last)))]'


def near(label, fail, *values, tol=0.006):
    """Each value is among the numbers, give or take tol"""
    return py(label, " and ".join(f"any(abs(x - ({v})) <= {tol} for x in {NUM})" for v in values), fail)


def stops(call):
    """A test: this call stops with a ValueError"""
    return f"not __import__('unittest').TestCase().assertRaises(ValueError, {call})"


# ---------- Lesson 1 ----------

COPY = 't = read("trips.csv")\na = t[t["month"] == "2026-07"]\nprint("July:", len(a))\na = t[t["month"] == "2026-07"]\nprint("August:", len(a))'
SHARE = 'def share(d):\n    m = d["rider"] == "Member"\n    return m.mean()'
TWOM = 't = read("trips.csv")\na = pick(t, "2026-08")\nb = pick(t, "2026-10")\n'
MEANM = 'def main(m):\n    t = read("trips.csv")\n    d = pick(t, m)\n    return d["minutes"].mean()'
TWOPRINT = 'print(main("2026-07"))\nprint(main("2026-10"))'
OUTSIDE = 't = read("trips.csv")\nd = pick(t, "2026-07")\ndef count(x):\n    return len(d)\nprint(count(d))\ncount(pick(t, "2026-08"))'

lessons = [
lesson("one-function-for-each-job", "One Function for Each Job", "Build a small script from functions, so that next month only one word changes.",
  learn("The copy trap", """Every month, the manager wants the same numbers. You could copy last month's code and change the month. But a job that comes back is a job for a script.
@
Here somebody copied the code for July to count August.""", C("Automation"), image="copy-or-function",
    code=code(READ, COPY),
    after=[RUNALL, "It says 5,702 for both months. For July that is right.", "But one month in the copy was not changed, so \"August\" is July again. August really has 5,808 trips.", "Python gives no error message. It does what the code says."],
    cheat=[('d.str[:7]', "2026-07 from 2026-07-15.")]),
  learn("One function, one job", """Write the code once, as a function. Put the thing that changes, the month, in the brackets.
You made functions in Section 3. This one does only one job: it picks the trips of one month.""",
    code=code(READ, PICK, 't = read("trips.csv")\nprint(len(pick(t, "2026-07")))\nprint(len(pick(t, "2026-08")))'),
    after=[RUNALL, "Now July has 5,702 trips and August has 5,808.", "The month stands in only one place for each number."],
    cheat=[("def pick(t, m):", "Rows of month m in table t.")]),
  learn("A value you can leave out", """Most of the time you want the three busiest stations. Sometimes you want only one, or ten.
@""", C("Default value"),
    code=code(READ, PICK, TOP, 't = read("trips.csv")\nd = pick(t, "2026-08")\ntop(d)', "top(d, n=1)"),
    after=[RUNALL, "`top(d)` shows three stations, because n is 3 if you say nothing.", "`top(d, n=1)` shows only the busiest one."],
    cheat=[("def top(d, n=3):", "n is 3 if you give no n.")]),
  learn("One line starts everything", """Now put the functions together. `main` reads the file, picks the month and shows the top stations.
@
@""", C("Pipeline", "main"), image="pipeline",
    code=code(READ, PICK, TOP, MAIN, 'main("2026-08")', 'main("2026-10")'),
    after=[RUNALL, "One short line gives the whole answer for August.", "For October, only the month changes: 4,458 trips."],
    cheat=[('main("2026-08")', "Do every step for one month.")], remember=REM[1]),
  quiz("Why is one function better than five copies of the same code?", "You change the code in only one place", "The computer runs a function much faster", "A function can never have a mistake in it", "Python does not allow copies of code",
    why="With five copies you have to change five places, and it is easy to forget one."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "6", "3", "9", "An error",
    why="You give no n, so the function uses the default value 3. And 3 times 2 is 6.",
    code=code("def double(n=3):\n    return n * 2\ndouble()")),
  gaps("Write a function that gives the stations with the most trips. It shows 3 if you do not say how many.", code(READ, 'def top(d, [[n=3]]):\n    c = d["station"]\n    c = c.[[value_counts]]()\n    [[return]] c.head(n)\n\ntop(read("trips.csv"))'), ["print", "n==3", "sum"],
    "n=3 is the default value, value_counts counts each station, and return gives the result back."),
  task("Your turn: the share of members", "Did members make more of the trips in October than in August?\n- Cell 3 starts the function `share(d)`. Make it give back the share of trips by a **Member**.\n- Cell 4 prints it for August and for October.",
    code(READ, PICK, "def share(d):\n    " + YOUR + "\n    return 0", TWOM + "print(share(a), share(b))"), code(READ, PICK, SHARE, TWOM + "print(share(a), share(b))"), 'm = d["rider"] == "Member" gives True and False. The mean of that is the share.',
    near("Prints about 0.49 for August and 0.63 for October", "Compare `d[\"rider\"]` with `\"Member\"`, and give back the mean.", 0.49, 0.63),
    wrong=[code(READ, PICK, SHARE.replace('d["rider"]', 't["rider"]'), TWOM + "print(share(a), share(b))")]),
  task("Your turn: a main for minutes", "Write a function `main(m)` that gives back the **mean minutes** of the trips in month m. Use `read` and `pick`.\nCell 4 runs it for July and for October.",
    code(READ, PICK, "def main(m):\n    " + YOUR + "\n    return 0", TWOPRINT), code(READ, PICK, MEANM, TWOPRINT), 'Inside main: t = read("trips.csv"), then d = pick(t, m). Give back d["minutes"].mean().',
    near("Prints about 31.4 for July and 24.8 for October", "Pick the month `m` inside the function, then take the mean of `minutes`.", 31.4, 24.8, tol=0.06),
    wrong=[code(READ, PICK, MEANM.replace("mean()", "median()"), TWOPRINT)]),
  task("Spot the bug: 5,702 twice", "This code should count July, and then August. But it says 5,702 both times. Look inside the function `count`, and fix it.",
    code(READ, PICK, OUTSIDE), code(READ, PICK, OUTSIDE.replace("len(d)", "len(x)")), "Which name is in the brackets of count? The function should use only that one.",
    near("Shows 5,702 and then 5,808", "The function gets its table as `x`. Inside, it must use `x`, not `d`.", 5702, 5808)),
  db="trips.csv.gz"),
]

# ---------- Lesson 2 ----------

SMALLAB = 'a = pd.DataFrame({"n":[5, 7]})\nb = pd.DataFrame({"n":[2]})\npd.concat([a, b])'
HEADS = 'a = pd.DataFrame({\n    "station": ["Park"]\n})\nb = pd.DataFrame({\n    "Station": ["Beach"]\n})\npd.concat([a, b])'
WANT = 'folder = Path("months")\nwant = "2026-1*.csv"\nfiles = folder.glob(want)\nfor p in sorted(files):\n    print(p.name)'
HARB = 'h = t[t["station"]=="Harbour"]\nprint(len(h))\nh.groupby("file").size()'
LAST = "for p in files:\n    t = pd.read_csv(p)\nlen(t)"

lessons += [
lesson("read-a-folder-of-files", "Read a Whole Folder of Files", "Find all the files in a folder, and put them together in one table.",
  learn("Find the files", """Often the data does not come in one big file. The bike company saves one file for each month, in the folder `months`. Python can find them all.
@
@
@""", C("Path", "glob", "stem"), image="path-parts",
    code=code(PATH, LIST + "\nfor p in files:\n    print(p.name, p.stem)"),
    after=[RUNALL, "There are four files, from July to October 2026.", "`name` is the whole name of the file. `stem` is the name without `.csv`.", "glob can give the files in any order, so put `sorted( )` around it."],
    cheat=[("from pathlib import Path", "Get the tool Path."), ('Path("months")', "The folder months."), ('sorted(folder.glob("*.csv"))', "All CSV files, in order."), ("p.name, p.stem", "2026-07.csv and 2026-07.")]),
  learn("Two digits for the month", """`sorted` puts file names in order as text, one sign after the other. Look what that does to the months.""",
    code=code('sorted(["2026-9", "2026-10"])', 'sorted(["2026-09", "2026-10"])'),
    after=[RUNALL, "In the first cell, 2026-10 comes before 2026-9. The sign 1 comes before the sign 9.", "With two digits for every month, the order is right."],
    cheat=[('sorted(["b", "a"])', "A list in order.")]),
  learn("One table under the other", """Try it with two tiny tables first.
@
@""", C("concat", "ignore_index=True"),
    code=code(PD, SMALLAB, "pd.concat(\n    [a, b], ignore_index=True\n)"),
    after=[RUNALL, "The first result has the row numbers 0, 1, 0. The number 0 is there twice.", "The second result has 0, 1, 2."],
    cheat=[("pd.concat([a, b])", "Table b under table a."), ("ignore_index=True", "New row numbers, from 0.")]),
  learn("The whole folder", """Now read each file in a loop, and put each table in the list `parts`. Then make one table from the list.
The column `file` says where each row comes from.""", image="folder-to-table",
    code=code(PATH, LIST, JOIN, 't.groupby("file").size()', "n = [len(d) for d in parts]\nprint(n)\nprint(sum(n), len(t))"),
    after=[RUNALL, "5,702 + 5,808 + 5,335 + 4,458 = 21,303 rows, and the new table has 21,303 rows. Nothing is lost.", "The big file trips.csv has the same number of trips for these four months."],
    cheat=[("parts.append(d)", "Put table d in the list."), ('d["file"] = p.name', "Say where the rows come from.")]),
  learn("Two headers", """What if one file has the header `station` and the next one has `Station`? For Python, these are two different names.""", image="two-headers",
    code=code(PD, HEADS),
    after=[RUNALL, "concat makes two columns, with gaps. There is no error message.", "So look at the columns after concat too, not only at the number of rows."],
    cheat=[("t.columns", "The names of the columns.")], remember=REM[2]),
  quiz("You put three files together. They have 100, 200 and 50 rows. How many rows should the new table have?", "350", "200", "100", "3",
    why="concat puts the tables under each other, so the rows add up: 100 + 200 + 50 = 350."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "2026-07", "2026-07.csv", "months", ".csv",
    why="stem is the name of the file without the folder and without the ending.",
    code=code('from pathlib import Path\np = Path("months/2026-07.csv")\nprint(p.stem)')),
  gaps("Read every file in the folder, and make one table.", code(PATH, 'folder = Path("months")\nfiles = folder.[[glob]]("*.csv")\nfiles = sorted(files)\nparts = []\nfor p in files:\n    d = pd.read_csv(p)\n    parts.[[append]](d)\nt = pd.[[concat]](parts)\nlen(t)'), ["merge", "stem", "add"],
    "glob finds the files, append puts each table in the list, and concat makes one table."),
  task("Your turn: only October", "Change the pattern in `want`, so that it finds only the files of the months **10, 11 and 12**. Print their names.\nIn our folder that is only October. Do not write the whole file name: the script should still work in December.",
    code(PATH, WANT.replace("2026-1*.csv", "*.csv")), code(PATH, WANT), "The names that you want start with 2026-1. The star stands for the rest.",
    py("Prints only 2026-10.csv", '_out.split() == ["2026-10.csv"]', "The pattern must fit only the names that start with `2026-1`."),
    has("Uses a star in the pattern", r'2026-1\*', "Write `2026-1*.csv`. Then it also finds November and December."),
    wrong=[code(PATH, WANT.replace("2026-1*.csv", "2026-10.csv"))]),
  task("Your turn: the mean of each file", "How long was a trip in each month? Show the mean of `minutes` for each **file**, rounded to 1 decimal.",
    code(PATH, LIST, JOIN, YOUR), code(PATH, LIST, JOIN, 'g = t.groupby("file")\ng["minutes"].mean().round(1)'), 'Group t by "file". Then take the mean of "minutes" and round it.',
    py("Shows four means, from July to October", '[round(float(x), 1) for x in _last] == [31.4, 28.5, 26.8, 24.8]', "Use `t.groupby(\"file\")`, then `[\"minutes\"].mean().round(1)` on the last line."),
    wrong=[code(PATH, LIST, JOIN, 'g = t.groupby("station")\ng["minutes"].mean().round(1)')]),
  task("Your turn: Harbour in all files", "Count the trips from **Harbour**.\n- Print the number in all four files together.\n- Then show the number for each file.",
    code(PATH, LIST, JOIN, YOUR), code(PATH, LIST, JOIN, HARB), 'h = t[t["station"]=="Harbour"]. Then len(h), and h.groupby("file").size().',
    near("Prints 5,068 trips", "Take only the rows with the station `Harbour`, and print how many there are.", 5068),
    py("Shows the number for each file", "len(_last) == 4 and int(sum(_last)) == 5068", "Write `h.groupby(\"file\").size()` on the last line.")),
  task("Spot the bug: only one month", "This code should count the trips in all four files. It says 4,458, and that is only October. Fix it.",
    code(PATH, LIST, LAST), code(PATH, LIST, "parts = []\nfor p in files:\n    d = pd.read_csv(p)\n    parts.append(d)\nt = pd.concat(parts)\nlen(t)"), "In each round of the loop, t is replaced. Keep every table in a list, then use pd.concat.",
    near("Shows 21,303 rows", "Put each table in a list with `append`. After the loop, use `pd.concat`.", 21303)),
  db=MONTHS),
]

# ---------- Lesson 3 ----------

STOP = 's = d["station"]\nfine = s.isin(ok)\nprint((~fine).sum())\nif not fine.all():\n    raise ValueError(\n        "wrong station name"\n    )'
COLW = 'want = [\n    "trip_id", "station",\n    "bike_id", "rider",\n    "trip_date", "minutes"\n]'
COLF = COLW + '\ndef columns(d):\n    c = list(d.columns)\n    if c != want:\n        raise ValueError(c)\n    return "fine"'
LONGT = 'def check(d):\n    m = d["minutes"]\n    n = (m > 720).sum()\n    if n > 0:\n        raise ValueError(\n            f"{n} long trips"\n        )'
LOOK = LIST + '\nfor p in files:\n    d = pd.read_csv(p)\n    try:\n        check(d)\n        print(p.name, "fine")\n    except ValueError as e:\n        print(p.name, e)'
HIDE = "parts = []\nfor p in files:\n    d = pd.read_csv(p)\n    try:\n        chek(d)\n        parts.append(d)\n    except Exception:\n        pass\nlen(parts)"
SHOWN = HIDE.replace("except Exception:\n        pass", "except ValueError as e:\n        print(p.name, e)").replace("chek", "check")

lessons += [
lesson("checks-that-stop-bad-data", "Checks That Stop Bad Data", "Let your code look for mistakes in a file, say what is wrong, and skip a bad file.",
  learn("A number without an error", """The file for November has arrived. Count the trips, and look at the shortest one.
@""", C("Quiet error"), image="quiet-error",
    code=code(PATH, NEW + '\nprint(len(d))\nd["minutes"].min()', 's = d["station"]\ns.value_counts()'),
    after=[RUNALL, "There are 3,802 rows, and the shortest trip has -58 minutes. That is impossible.", "The list of stations has \"Harbour\", but also \"Harbor\" with 61 trips.", "And one day is in the file twice: without the 158 repeated rows there are 3,644 trips.", "Python gave no error message for any of this."],
    cheat=[('d["minutes"].min()', "The smallest value.")]),
  learn("Stop with your own message", """You do not want to look at every new file yourself. Let the code do it. The file stations.csv has the right names.
@
@
`~` turns True into False and False into True. So `(~fine).sum()` counts the names that are not on the list.""", C("isin", "raise"),
    code=code(PD, NAMES, NEW, STOP), stops="ValueError",
    after=[BREAK, "61 rows have a wrong station name.", "The yellow box shows your own message. Code below it does not run, so no wrong number goes into a report."],
    cheat=[("s.isin(ok)", "True if the name is in ok."), ("(~fine).sum()", "How many are not fine."), ('raise ValueError("no rows")', "Stop with a message.")]),
  learn("All the checks in one function", """Put three checks in one function. It does not stop at the first problem. It writes each problem in the list `bad`, and stops at the end if the list is not empty.""",
    code=code(PD, NAMES, CHECK, NEW + "\ncheck(d)"), stops="ValueError",
    after=[BREAK, "The message names all three problems in one run: station, minutes and repeats.", "You can send that to the person who made the file."],
    cheat=[("(m < 0).any()", "Is one value below 0?"), ("d.duplicated().any()", "Is one row there twice?")]),
  learn("A file that passes", """A good check also lets good files through. Try it on October.""",
    code=code(PD, NAMES, CHECK, 'd = pd.read_csv(\n    "months/2026-10.csv"\n)\ncheck(d)\nprint("The file is fine")'),
    after=[RUNALL, "Nothing stops, so the last line runs.", "Always test a check with a good file and with a bad file."],
    cheat=[("s.isin(ok).all()", "Are all the names right?")]),
  learn("Skip one bad file", """One bad file should not stop the work on all the others.
@
The pattern in cell 4 has two stars. The first one stands for any folder. So it finds the four good months and the bad November.""", C("try and except"), image="try-except",
    code=code(PATH, NAMES, CHECK, ALL, TRY, "print(skipped)\nt = pd.concat(parts)\nlen(t)"),
    after=[RUNALL, "The code uses 4 files and skips 1. It says which one, and why.", "`except ValueError as e` keeps the message in `e`, so that you can print it.", "The table has 21,303 rows, all from good files."],
    cheat=[("except ValueError as e:", "Catch only a ValueError."), ("skipped.append(p.name)", "Remember the bad file.")], remember=REM[3]),
  quiz("The file says that a trip took -58 minutes. What should you do?", "Ask the person who sent the file", "Take away the minus and use 58 minutes", "Put 0 minutes there and go on with it", "Use it, because Python gave no error",
    why="You do not know what really happened. A guess can be wrong, and nobody will notice."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "1", "2", "3", "True",
    why="Park and Beach are on the list, and Prak is not. ~ turns this around, so the sum counts 1 wrong name.",
    code=code(PD, 's = pd.Series(\n    ["Park", "Prak", "Beach"]\n)\ngood = ["Park", "Beach"]\nfine = s.isin(good)\nprint((~fine).sum())')),
  gaps("Skip a file that does not pass the check, and go on with the others.", code(PATH, NAMES, CHECK, ALL, "for p in files:\n    d = pd.read_csv(p)\n    [[try]]:\n        [[check]](d)\n        print(p.name, \"fine\")\n    [[except]] ValueError as e:\n        print(p.name, e)"), ["raise", "if", "else"],
    "Python tries the check. If a ValueError comes, it runs the except block and goes on with the next file."),
  task("Your turn: the right columns", "Write a function `columns(d)` that checks the header of a table.\n- If the names are not the same as the list `want`, it **stops with a ValueError**.\n- If they are the same, it gives back the text `\"fine\"`.\nCell 3 tries it on the file of November.",
    code(PATH, COLW + "\ndef columns(d):\n    c = list(d.columns)\n    " + YOUR, NEW + "\nprint(columns(d))"), code(PATH, COLF, NEW + "\nprint(columns(d))"), 'if c != want: raise ValueError(c). After that, return "fine".',
    py("Says fine for November", '"fine" in _out and columns(d) == "fine"', "After the `if`, write `return \"fine\"`."),
    py("Stops if a header is wrong: Rider, not rider", stops('columns, d.rename(columns={"rider": "Rider"})'), "Write `if c != want:` and under it `raise ValueError(c)`."),
    wrong=[code(PATH, COLW + '\ndef columns(d):\n    return "fine"', NEW + "\nprint(columns(d))"), code(PATH, COLF.replace("raise ValueError(c)", "print(c)"), NEW + "\nprint(columns(d))")]),
  task("Your turn: very long trips", "A trip of more than 12 hours (**720 minutes**) is strange. Maybe somebody forgot to bring the bike back.\nWrite `check(d)`. If a table has trips of more than 720 minutes, it stops with a ValueError that says **how many** there are. Cell 3 tries it on the four months.",
    code(PATH, 'def check(d):\n    m = d["minutes"]\n    ' + YOUR, LOOK), code(PATH, LONGT, LOOK), 'n = (m > 720).sum(). If n > 0, then raise ValueError(f"{n} long trips").',
    py("July stops, with 14 in the message", '__import__("re").search(r"2026-07\\.csv[^\\n]*\\b14\\b", _out) is not None', "Count with `(m > 720).sum()`, and put the number in the message with an f-string."),
    py("The other three months are fine", 'all(f"2026-{m}.csv fine" in _out for m in ("08", "09", "10"))', "Use `raise` only if there is at least one long trip."),
    wrong=[code(PATH, LONGT.replace("720", "60"), LOOK), code(PATH, LONGT.replace("if n > 0", "if n >= 0"), LOOK)]),
  task("Spot the bug: 0 files", "This code says that 0 files are good, and it does not say why. `except Exception` catches **every** error, also a typing mistake in the code, and `pass` means: do nothing.\n- Catch only a `ValueError`, and print the name of the file and the message.\n- Then run it. Now you can see the typing mistake. Fix it too.",
    code(PATH, NAMES, CHECK, ALL, HIDE), code(PATH, NAMES, CHECK, ALL, SHOWN), "Write except ValueError as e: and print(p.name, e). Then read the yellow box: which name does Python not know?",
    near("Shows 4 good files", "Look at the name of the function: it is `check`, not `chek`.", 4),
    has("Catches only a ValueError", r"except\s+ValueError", "Write `except ValueError as e:`, not `except Exception:`."),
    py("Names the file that was skipped", '"2026-11.csv" in _out', "In the except block, write `print(p.name, e)`."),
    wrong=[code(PATH, NAMES, CHECK, ALL, HIDE.replace("chek", "check"))]),
  db=DB3),
]

# ---------- Lesson 4 ----------

FAIR = 'n = t["month"].value_counts()\na = n["2026-10"]\nb = n["2026-09"]\nprint(f"{a / b - 1:+.0%}")\na = a / days("2026-10")\nb = b / days("2026-09")\nprint(f"{a:.0f} and {b:.0f}")\nprint(f"{a / b - 1:+.0%}")'
RD = PICK + "\n" + DAYS
R1 = 'text = report(\n    t, "2026-10", "2026-09"\n)\n'
SAVE = 'out = Path("report.txt")\nout.write_text(text)\nprint(out.read_text())'
EACH = 'last = "2026-07"\nfor p in files[1:]:\n    m = p.stem\n    text = report(t, m, last)\n    out = Path(f"{m}.txt")\n    out.write_text(text)\n    print(text)\n    print()\n    last = m'
CSV = 'g = t.groupby("month")\nn = g.size()\nn = n.reset_index(\n    name="trips"\n)\nn.to_csv(\n    "months.csv", index=False\n)\npd.read_csv("months.csv")'
FIG = 'import matplotlib.pyplot as plt\nfig, ax = plt.subplots()\nax.bar(n["month"], n["trips"])\nax.set_title(\n    "Fewer trips in October"\n)\nax.set_ylabel("Trips")\nfig.savefig("months.png")\nplt.show()'
VIS = 'def visitors(t, m):\n    r = pick(t, m)["rider"]\n    v = r == "Visitor"\n    x = v.mean()\n    s = f"Visitors: {x:.0%}"\n    return s'
VOUT = 'out = Path("visitors.txt")\nout.write_text(\n    visitors(t, "2026-10")\n)\nprint(out.read_text())'
OCT = 'd = pick(t, "2026-10")\ng = d.groupby("station")\nn = g.size().reset_index(\n    name="trips"\n)\nn.to_csv(\n    "october.csv", index=False\n)\npd.read_csv("october.csv")'
SRC = PATH + '\nsrc = Path("months")\nwant = "*.csv"'
OWN = 'def main():\n    parts = []\n    for p in src.glob(want):\n        d = pd.read_csv(p)\n        parts.append(d)\n    t = pd.concat(parts)\n    t.to_csv(\n        "months/all.csv",\n        index=False\n    )\n    print(len(t))'
TXT = lambda name: f"__import__('pathlib').Path('{name}').read_text()"

lessons += [
lesson("make-the-monthly-report", "Make the Monthly Report", "Let your code write the numbers in a report, and save the text, the table and the chart.",
  learn("A fair comparison", """The manager asks: how much did the trips fall in October? Be careful. October has 31 days, and September has only 30.
`pd.Period(m).days_in_month` knows how many days a month has. In an f-string, `:+.0%` gives a percent with a plus or a minus.""", image="fair-comparison",
    code=code(MON, DAYS, FAIR),
    after=[RUNALL, "October has 16 percent fewer trips than September.", "But per day it is 144 trips and not 178. That is **19 percent fewer**, and it is the fair number."],
    cheat=[('pd.Period("2026-10")', "A month."), ('f"{c:+.0%}"', "A percent with + or -.")]),
  learn("The code writes the text", """Nobody should type numbers into a report. The function `report` works them all out and puts them in the text.
`"\\n".join([...])` makes one text from a list, with each part on a new line. `mode()[0]` gives the value that comes most often, so here the busiest station.""", image="report-page",
    code=code(MON, RD, REPORT, R1 + "print(text)"),
    after=[RUNALL, "October: 4,458 trips, 144 per day, 19 percent fewer than in September.", "If the data changes, run the code again. Every number is then right again."],
    cheat=[('"\\n".join(["a", "b"])', "Each part on a new line."), ("s.mode()[0]", "The most common value.")]),
  learn("Save the report", """So far, the report is only on your screen. Save it in a file.
@
Save it **outside** the folder `months`. If not, the next run could read your own file as data.""", C("write_text"), image="save-outside",
    code=code(MON, RD, REPORT, R1 + SAVE),
    after=[RUNALL, "`read_text` reads the file again, so you can see that it is right.", "Under the cell it says: Your code saved report.txt. Click **Download it** to keep the file."],
    cheat=[("out.write_text(text)", "Save text in the file."), ("out.read_text()", "Read it again.")]),
  learn("Three reports in one loop", """Now a report for each month, with one loop. The first month has no month before it, so `files[1:]` starts with August.""",
    code=code(MON, RD, REPORT, EACH),
    after=[RUNALL, "You get three files: 2026-08.txt, 2026-09.txt and 2026-10.txt.", "`last` always holds the month before. At the end of each round, this month becomes the last one."],
    cheat=[("files[1:]", "All the files but the first."), ('Path(f"{m}.txt")', "A file name with the month.")]),
  learn("Save a table and a chart", """A report can have more than text.
@
@""", C("to_csv", "savefig"),
    code=code(MON, CSV, FIG),
    after=[RUNALL, "months.csv opens in Excel or Google Sheets. months.png fits in a letter or on a slide.", "Without `index=False`, the file gets one more column, with the row numbers."],
    cheat=[('n.to_csv("m.csv", index=False)', "Save a table."), ('fig.savefig("months.png")', "Save a chart.")]),
  learn("Let the computer start it", """Your script now does the work. But somebody still has to start it.
@
This does not work on this page. On your own computer, you save your code as a `.py` file, and the scheduler starts it. Windows has one, and it is called Task Scheduler.
A script that runs alone needs good checks, because nobody is watching. And its report must say which files it skipped.""", C("Scheduler"), remember=REM[4]),
  quiz("February has 28 days and had 2,800 trips. March has 31 days and had 3,100 trips. What is true?", "Both months had 100 trips a day", "March was busier on a normal day", "February was busier on a normal day", "You cannot compare the two months",
    why="2,800 / 28 = 100 and 3,100 / 31 = 100. March has more trips only because it is longer."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "-20%", "-0.2", "+20%", "-20.0%",
    why="80 / 100 - 1 is -0.2. The format :+.0% writes it as a percent, with its sign and no decimals.",
    code=code('c = 80 / 100 - 1\nprint(f"{c:+.0%}")')),
  gaps("Save one line of text in a file, and read it again.", code("from pathlib import Path", 'n = 4458\nout = [[Path]]("note.txt")\nout.[[write_text]](\n    f"Trips: {n:,}"\n)\nprint(out.[[read_text]]())'), ["glob", "to_csv", "savefig"],
    "Path says where the file is, write_text saves the text, and read_text reads it again."),
  task("Your turn: a line about visitors", "Who rides in October?\n- Write `visitors(t, m)`. It gives back a text with the share of trips by a **Visitor** in month m, as a percent: `Visitors: ...%`\n- Cell 4 saves the line for October in **visitors.txt**.",
    code(MON, PICK, "def visitors(t, m):\n    " + YOUR + '\n    return "Visitors: ?"', VOUT), code(MON, PICK, VIS, VOUT), 'Take pick(t, m)["rider"] and compare it with "Visitor". The mean is the share. Then f"Visitors: {x:.0%}".',
    py("visitors.txt says 37%", f"'37%' in {TXT('visitors.txt')}", "Work out the share with the mean, and write it with `{x:.0%}`."),
    py("It works for other months too", 'visitors(t, "2026-08") != visitors(t, "2026-10")', "Use `m` in the function, not one fixed month, and do not type the number."),
    wrong=[code(MON, PICK, VIS.replace('"Visitor"', '"Member"'), VOUT), code(MON, PICK, 'def visitors(t, m):\n    return "Visitors: 37%"', VOUT)]),
  task("Your turn: October's stations", "Somebody wants the numbers of October in a spreadsheet.\n- Count the trips of each **station** in October 2026.\n- Save the table as **october.csv**, without row numbers, with the columns `station` and `trips`.",
    code(MON, PICK, YOUR), code(MON, PICK, OCT), 'Group pick(t, "2026-10") by "station". Then size().reset_index(name="trips") and to_csv with index=False.',
    py("october.csv has the columns station and trips", 'list(pd.read_csv("october.csv").columns) == ["station", "trips"]', "Use `reset_index(name=\"trips\")`, and `index=False` in `to_csv`."),
    py("The ten stations have 4,458 trips together", 'len(pd.read_csv("october.csv")) == 10 and pd.read_csv("october.csv")["trips"].sum() == 4458', "Take only October, and count with `groupby(\"station\").size()`."),
    wrong=[code(MON, PICK, OCT.replace(', index=False', '')), code(MON, PICK, OCT.replace('pick(t, "2026-10")', "t"))]),
  task("Spot the bug: twice as many trips", "`main` reads the folder and saves all the trips in one file. The first run says 21,303, and the second run says 42,606. Nothing new has come in! Look where the file is saved, and fix it.",
    code(SRC, OWN, "main()\nmain()"), code(SRC, OWN.replace("months/all.csv", "all.csv"), "main()\nmain()"), "In the second run, glob also finds all.csv. Save it outside the folder months.",
    py("Says 21,303 both times", '_out.split() == ["21303", "21303"]', "Save the file as `all.csv`, not in the folder `months`."),
    py("The file all.csv is saved", 'len(pd.read_csv("all.csv")) == 21303', "Keep `to_csv`, but with the name `all.csv`.")),
  db=MONTHS),
]

# ---------- Lesson 5 ----------

SMALL = 'small = pd.DataFrame({\n    "minutes": [10, None, 20]\n})'
AIM = 'def mean_min(d):\n    m = d["minutes"].fillna(0)\n    return m.mean()'
WK = 'def weekend(d):\n    t = pd.to_datetime(\n        d["trip_date"]\n    )\n    w = t.dt.dayofweek > 5\n    return w.sum()'
FOUR = 'four = pd.DataFrame({\n    "trip_date": [\n        "2026-10-02",\n        "2026-10-03",\n        "2026-10-04",\n        "2026-10-05"\n    ]\n})'
SECOND = 'g = t.groupby("station")\na = g["minutes"].count()\nb = g.size()\nprint(a.sum(), b.sum())\nprint(len(t))'
GROW = "def growth(old, new):\n    return (new - old) / new"
BUSY = 'def busiest(d):\n    n = d["station"]\n    n = n.value_counts()\n    return n.index[-1]'
ABB = 'x = pd.DataFrame({\n    "station": ["A", "B", "B"]\n})\nprint(busiest(x))\nbusiest(t)'

lessons += [
lesson("check-code-from-ai", "Use AI to Write Code, Then Check It", "Ask an AI for code in a clear way, and find its mistakes before they reach your report.",
  learn("Ask in a clear way", """An AI chatbot can write code for you, and it is fast. But it does not know your file. So tell it.
@
A good prompt for our data:
- "I have a pandas table t with the columns station, rider, trip_date and minutes."
- "One row is: Park, Member, 2026-10-03, 14."
- "Some minutes are empty."
- "Write a function that gives the mean minutes."
**On this page there is no AI.** We wrote the "AI answers" in this lesson ourselves, with mistakes that AIs typically make.""", C("Prompt")),
  learn("A tool that does not exist", """You ask for code that reads a whole folder. The answer is short and looks very good.
@""", C("Made-up tool"),
    code=code(PD, 't = pd.read_folder("months")'), stops="AttributeError",
    after=[BREAK, "pandas has no `read_folder`. The AI made up a name that sounds right.", "This mistake is easy to find, because the code stops."],
    cheat=[("pd.read_folder", "Does not exist. Use glob.")]),
  learn("It runs, but it is wrong", """Other mistakes do not stop the code. Here the AI should work out the mean minutes. It fills the empty minutes with 0.
@""", C("Test table"), image="test-table",
    code=code(MON, AIM, 'print(mean_min(t))\nprint(t["minutes"].mean())', SMALL + "\nmean_min(small)"),
    after=[RUNALL, "In the big table it says 27.9 minutes, and the right number is 28.1. You would not notice that.", "In the tiny table you see it at once: it says 10, and the mean of 10 and 20 is 15.", "Empty is not zero. An empty cell means that we do not know."],
    cheat=[('pd.DataFrame({"n": [1, None]})', "A tiny table with a gap.")]),
  learn("Let Python compare", """You do not have to compare the numbers yourself each time.
@""", C("assert"),
    code=code(PD, AIM, SMALL + '\nassert mean_min(small) == 15\nprint("The test passed")'), stops="AssertionError",
    after=[BREAK, "The function gives 10, so the test is not true.", "Now delete `.fillna(0)` in cell 2, and press **Run all** again. The test passes."],
    cheat=[("assert mean_min(small) == 15", "Stop if it is not 15.")]),
  learn("Which days are the weekend?", """You ask for the number of trips at the weekend. `dayofweek` is 0 for Monday and 6 for Sunday. The AI writes `dayofweek > 5`.
Make a test table with four days that you can look up in a calendar: Friday, Saturday, Sunday and Monday.""", image="weekend-days",
    code=code(MON, WK, FOUR + "\nprint(weekend(four))\nweekend(t)", WK.replace("> 5", ">= 5"), "assert weekend(four) == 2\nweekend(t)"),
    after=[RUNALL, "Two of the four days are at the weekend, but the AI's function finds only 1. It forgets Saturday.", "With `>= 5` the test passes. The weekends have 5,451 trips, not 2,529."],
    cheat=[("t.dt.dayofweek >= 5", "Saturday and Sunday.")]),
  learn("Work it out again", """Is there another way to get the same number? Then use it.
@
Here the AI counts the trips of each station with `count`. You do it again with `size`, and add up all the stations.""", C("Second way"),
    code=code(MON, SECOND),
    after=[RUNALL, "count gives 21,204, but size gives 21,303. The table has 21,303 rows, so size is right.", "count leaves out empty cells. So 99 trips have no minutes."],
    cheat=[("g.size()", "All the rows of each group."), ('g["minutes"].count()', "Only the filled cells.")], remember=REM[5]),
  quiz("An AI gives you code. It runs without an error. What do you do now?", "Test it on a tiny table that you can check", "Put the number in your report straight away", "Ask the AI if it is sure, and then trust it", "Run it again, to see the same number twice",
    why="Code can run and still be wrong. A tiny table shows it, because you know the right answer."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "2 3", "3 3", "2 2", "3 2",
    why="count leaves out the empty cell, so it gives 2. size counts all the rows, so it gives 3.",
    code=code(PD, "s = pd.Series([10, None, 20])\nprint(s.count(), s.size)")),
  gaps("Test a function with a tiny table before you use it.", code(PD, 'def mean_min(d):\n    return d["minutes"].[[mean]]()', 'small = pd.[[DataFrame]]({\n    "minutes": [10, None, 20]\n})\n[[assert]] mean_min(small) == 15\nprint("The test passed")'), ["sum", "raise", "print"],
    "The mean leaves out the empty value: (10 + 20) / 2 = 15. assert stops the code if that is not true."),
  task("Your turn: repair the AI's function", "An AI wrote `growth(old, new)`. It should say how much a number grew, as a share of the **old** number. But look: from 100 to 150 it says 0.33, and the right answer is **0.5**.\n- Repair the function.\n- In cell 2, write an `assert` for 100 and 150. Then show the growth from September (5,335 trips) to October (4,458 trips).",
    code(GROW, "print(growth(100, 150))\ngrowth(5335, 4458)"), code(GROW.replace("/ new", "/ old"), "assert growth(100, 150) == 0.5\ngrowth(5335, 4458)"), "You compare with the old number, so divide by old.",
    py("growth is right for 100 and 150, and for 20 and 10", "growth(100, 150) == 0.5 and growth(20, 10) == -0.5", "Divide by `old`, not by `new`."),
    near("Shows about -0.16", "Write `growth(5335, 4458)` on the last line.", -0.1644),
    has("Has a test with assert", r"^assert\s+growth\s*\(", "Write `assert growth(100, 150) == 0.5`."),
    wrong=[code(GROW.replace("/ new", "/ old"), "print(growth(100, 150))\ngrowth(5335, 4458)")]),
  task("Spot the bug: the busiest station?", "An AI wrote `busiest(d)`. It says that Hospital is the busiest station. Test it on the tiny table `x`: B is there twice, so the answer should be B. Fix the function.",
    code(MON, BUSY, ABB), code(MON, BUSY.replace("[-1]", "[0]"), ABB), "value_counts puts the biggest number first. Which place is that in a list?",
    py("Gives B for the tiny table, and Harbour for all the trips", 'busiest(x) == "B" and busiest(t) == "Harbour"', "The first place in a list is `[0]`. `[-1]` is the last one.")),
  db=MONTHS),
]

# ---------- Quiz and project ----------

P1 = PATH + '\nfolder = Path("weeks")\nfiles = folder.glob("*.csv")\nfiles = sorted(files)\n' + NAMES
LOAD = 'def load(p):\n    d = pd.read_csv(p)\n    d = d.drop_duplicates()\n    d["week"] = p.stem\n    return d'
CHK = '''def check(d):
    s = d["station"]
    if not s.isin(ok).all():
        raise ValueError(
            "station name"
        )
    n = d["trip_date"]
    n = n.nunique()
    if n != 7:
        raise ValueError(
            f"{n} days, not 7"
        )'''
LOOP = '''good = []
skipped = []
for p in files:
    d = load(p)
    try:
        check(d)
        good.append(d)
    except ValueError as e:
        skipped.append(p.name)
        print(p.name, e)
t = pd.concat(good)'''
REP = '''def report(t, skipped):
    g = t.groupby("week")
    n = g.size()
    a = n.iloc[-1]
    c = a / n.iloc[-2] - 1
    w = n.index[-1]
    d = t[t["week"] == w]
    top = d["station"].mode()
    return "\\n".join([
        f"Week of {w}",
        f"Trips: {a:,}",
        f"Change: {c:+.0%}",
        f"Busiest: {top[0]}",
        f"Skipped: {skipped}"
    ])'''
REPSTART = REP.replace("c = a / n.iloc[-2] - 1", "c = 0  # the change").replace('top = d["station"].mode()', 'top = ["?"]  # the busiest')
SAVER = 'out = Path("report.txt")\nout.write_text(\n    report(t, skipped)\n)\nprint(out.read_text())'
ROWS = "for p in files:\n    d = pd.read_csv(p)\n    print(p.name, len(d))"
TRYLOAD = "for p in files:\n    d = load(p)\n    print(p.name, len(d))"
ONE = 'check(load(files[0]))\nprint("The file is fine")'
ENDS = "\nprint(skipped)\nlen(t)"
SOL = {1: code(P1, ROWS), 2: code(P1, LOAD, TRYLOAD), 3: code(P1, LOAD, CHK, ONE), 4: code(P1, LOAD, CHK, LOOP + ENDS), 5: code(P1, LOAD, CHK, LOOP, REP, SAVER)}
GIVEN = {
    1: code(P1, "# Step 1"),
    2: code(P1, "# Step 2\ndef load(p):\n    d = pd.read_csv(p)\n    # Your lines here\n    return d", TRYLOAD),
    3: code(P1, LOAD, "# Step 3\ndef check(d):\n    # Your lines here\n    return None", ONE),
    4: code(P1, LOAD, CHK, "# Step 4\ngood = []\nskipped = []\nfor p in files:\n    d = load(p)\n    # Your lines here\n"),
    5: code(P1, LOAD, CHK, LOOP, "# Step 5\n" + REPSTART, 'out = Path("report.txt")\nprint(report(t, skipped))'),
}


def wrong(k, *pairs):
    s = SOL[k]
    for a, b in pairs:
        assert a in s, (k, a)
        s = s.replace(a, b)
    return s


S = "The Monday Report Robot %d of 6: "
REPTXT = TXT("report.txt")
lessons.append(lesson("the-monday-report-robot", "Quiz and Project: The Monday Report Robot", "Check what you know, then build a script that answers the manager every Monday.",
  learn("Section 9 in a nutshell", """- **Functions:** one function for each job, and `main` starts them all.
- **Folders:** `glob` finds the files, and `concat` makes one table.
- **Checks:** `raise` stops bad data. With `try` and `except` you skip a bad file and name it.
- **Reports:** the code writes every number, and saves the report outside the data folder.
- **AI:** test its code on a tiny table, and with `assert`.
First answer six quiz questions. Then do the project."""),
  quiz("A function uses the name d, but d is not in its brackets. What can happen?", "It uses an old table, and gives no error", "Python puts d in the brackets for you", "The function becomes faster than before", "It always stops with an error message",
    why="If there is a d outside the function, Python uses that one. The number can be wrong, and you see no error."),
  quiz("Your script puts 12 files together with concat. What do you check first?", "The rows of all the files add up to the new table", "The new table has exactly 12 rows, one for each file", "The first file has more rows than the last file has", "The names of the files all have the same length",
    why="concat keeps every row. If the numbers do not add up, a file is missing or was read twice."),
  quiz("What is wrong with except Exception: pass?", "It hides every error, also your own mistakes", "It stops the whole script at the first error", "It works only with files that end in .csv", "It deletes the files that have a mistake",
    why="A typing mistake is also an exception. With pass, nobody sees it. Catch only the error that you expect."),
  quiz("A report says: 3 of 12 files were skipped. Why is this line important?", "The reader knows that some data is missing", "The reader can see how fast the script was", "It makes the report look longer and better", "The script needs the line to find the files",
    why="Without the line, the reader thinks that the numbers are complete."),
  quiz("Which of these must you never put in a prompt?", "The names and addresses of your customers", "The names of the columns in your table", "A sample row that you made up yourself", "The answer that you want the code to give",
    why="Private data does not belong in a prompt. Column names and a made-up row are enough."),
  tf("If code from an AI runs without an error, its answer is right.", False, "It can run and still be wrong. Test it on a tiny table where you know the answer."),
  task(S % 1 + "read the folder (1 mark)", "It is **Monday 30 November 2026, 8:00**. Each Monday, the folder `weeks` gets a new file with the trips of the week before. The manager asks: **\"Did we have more trips last week than the week before?\"** Build a script that answers this every Monday.\nThe name of each file is the Monday on which the week starts. Cell 1 finds the files, and `ok` holds the right station names.\nPrint the name and the number of rows of each file.",
    GIVEN[1], SOL[1], "for p in files: read the file with pd.read_csv(p), then print(p.name, len(d)).",
    near("Prints 854, 655, 1,011 and 1,043 rows (1 mark)", "Read each file in a loop, and print `len(d)`.", 854, 655, 1011, 1043),
    project=True, wrong=[wrong(1, ("print(p.name, len(d))", "print(p.name)"))]),
  task(S % 2 + "load a file (2 marks)", "1,043 trips looks like a rise. But is the file clean?\nFinish `load(p)`. It reads one file, and then:\n- drops the rows that are there twice,\n- adds the column `week` with the name of the file, without `.csv`.\nCell 3 shows the rows again. Look at the last file.",
    GIVEN[2], SOL[2], 'd = d.drop_duplicates(), then d["week"] = p.stem.',
    py("The files have 854, 655, 1,011 and 801 rows (1 mark)", "[len(load(p)) for p in files] == [854, 655, 1011, 801]", "Write `d = d.drop_duplicates()`, with nothing in the brackets."),
    py("The column week says 2026-11-02 for the first file (1 mark)", 'list(load(files[0])["week"].unique()) == ["2026-11-02"]', "Write `d[\"week\"] = p.stem`."),
    project=True, wrong=[wrong(2, ("    d = d.drop_duplicates()\n", "")), wrong(2, ("drop_duplicates()", 'drop_duplicates(\n        subset="station"\n    )')), wrong(2, ('    d["week"] = p.stem\n', ""))]),
  task(S % 3 + "check a file (2 marks)", "Write `check(d)`. It stops with a **ValueError** and a clear message:\n- if a station name is not in `ok`,\n- if the file does not have **7 different days**.\nCell 4 tries it on the first file, which is fine.",
    GIVEN[3], SOL[3], 'if not d["station"].isin(ok).all(): raise ValueError("station name"). For the days, use d["trip_date"].nunique().',
    py("Good files pass", "check(load(files[0])) is None and check(load(files[2])) is None", "The files of 2 and 16 November are fine, so `check` must not stop there."),
    py("A wrong station name stops it (1 mark)", stops('check, load(files[0]).replace("Harbour", "Harbor")'), "Use `isin(ok).all()`, and `raise ValueError(...)` if it is not true."),
    py("A missing day stops it (1 mark)", stops("check, load(files[1])"), "Count the different days with `nunique()`, and `raise ValueError(...)` if there are not 7."),
    project=True, wrong=[wrong(3, ("if n != 7", "if n == 99")), wrong(3, ("raise ValueError(\n            f\"{n} days, not 7\"\n        )", 'print("days")')), wrong(3, ("not s.isin(ok).all()", "False")), wrong(3, (".nunique()", ".count()"))]),
  task(S % 4 + "all the files (2 marks)", "Now use `load` and `check` on **all** the files.\n- Put each good table in the list `good`.\n- If `check` stops, put the **name** of the file in the list `skipped`, and print the message.\n- After the loop, make one table `t` from the good ones.\nPrint `skipped`, and show the number of rows of `t`.",
    GIVEN[4], SOL[4], "In the loop: try: check(d), then good.append(d). except ValueError as e: skipped.append(p.name). After the loop: t = pd.concat(good).",
    py("The file of 9 November is skipped, and the other three are good (1 mark)", 'skipped == ["2026-11-09.csv"] and len(good) == 3', "Write `check(d)` first and `good.append(d)` after it, both in the `try` block."),
    py("t has 2,666 rows (1 mark)", "len(t) == 2666", "After the loop, write `t = pd.concat(good)`."),
    project=True, wrong=[wrong(4, ("        check(d)\n        good.append(d)", "        good.append(d)\n        check(d)")), wrong(4, ("        check(d)\n        good", "        chek(d)\n        good"), ("except ValueError as e", "except Exception as e"), ("t = pd.concat(good)", "t = []")),
      wrong(4, ("    d = load(p)", '    d = pd.read_csv(p)\n    d["week"] = p.stem'))]),
  task(S % 5 + "write the report (2 marks)", "The start of `report` is ready. `n` holds the trips of each good week, and the last week is `n.iloc[-1]`. Fill in:\n- `c`: the change from the week before, as a share,\n- `top`: the busiest station of the last week (`mode()` gives it).\nThen save the report as **report.txt** in cell 6, and print the file.",
    GIVEN[5], SOL[5], 'c = a / n.iloc[-2] - 1 and top = d["station"].mode(). Then out.write_text(report(t, skipped)) and print(out.read_text()).',
    py("The report says 801 trips, -21% and Harbour (1 mark)", f"all(x in {REPTXT} for x in ('801', '-21%', 'Harbour')) and '1,043' not in {REPTXT}", "The change is `a / n.iloc[-2] - 1`. The busiest station is the `mode()` of `d[\"station\"]`."),
    py("report.txt is saved, and names the skipped file (1 mark)", f"'2026-11-09.csv' in {REPTXT}", "Save it with `out.write_text(report(t, skipped))`. Keep the line `Skipped` in the report."),
    project=True, wrong=[wrong(5, ("a / n.iloc[-2]", "n.iloc[-2] / a")), wrong(5, ("    d = d.drop_duplicates()\n", "")), wrong(5, ("{skipped}", "none")), wrong(5, ("iloc[-2]", "iloc[0]")), wrong(5, (SAVER, "print(report(t, skipped))"))]),
  quiz("The Monday Report Robot, step 6 of 6 (1 mark). Choose the sentence for the manager.",
    "No. We had 801 trips last week, 21 percent fewer than the week before. One day is missing in the file of 9 November, so please send that file again.",
    "Yes. We had 1,043 trips last week, 3 percent more than the week before. One day is missing in the file of 9 November, so please send that file again.",
    "No. We had 801 trips last week, 21 percent fewer than the week before. The robot read all four files, and it found no problems in any of them.",
    "No. We had 801 trips last week, 21 percent fewer than the week before. This happened because it was colder, so the trips will come back in spring.",
    why="1,043 counts Friday and Saturday twice. To say that there were no problems hides the skipped file. And it was colder (a mean high of 7 degrees, not 10), but one week does not prove the cause.",
    project=True),
  learn("Well done!", """Your robot answers the manager every Monday. Add up your marks: the project has 10.
**Why may we drop the repeated rows, but not repair the missing Saturday?** Each trip has its own number, so two equal rows are one trip. But nobody can know the trips of a missing day.
**What the robot still cannot do:** it compares with the last *good* week. If the file of 16 November were bad, it would compare with 2 November and say -6%, without a warning. A better robot also checks the date.
The data is made up. **The truth in the files:** we cut them from the big file trips.csv. Then we put in every mistake on purpose.
In Section 10, you use all of this to choose a place for the new station.""".replace("*good*", "good")),
  db=f"stations.csv {WEEKS}"))

# ---------- Notes ----------

START = "Click **Try it** and press **Run all**. "
ALLDB = f"trips.csv.gz stations.csv new/2026-11.csv {MONTHS} {WEEKS}"   # one page gives all its files to Python, so every example here sees the same folders
LINE1 = 'n = {"Park": 120, "Beach": 80}'
notes = {"title": "Section 9 notes: Save Time with Automation",
 "summary": "Step-by-step notes for Section 9: functions and main, reading a folder of files with glob and concat, checks with raise and try, saving reports, and testing code from an AI, with diagrams, examples, common mistakes and practice tasks.",
 "concepts": [
  concept("functions", "one-function-for-each-job", "One function for each job", "Write code once, as a **function**. Then **main** starts all the functions, one after another.", C("Automation", "Pipeline", "Default value", "main"),
    ["Find the part that changes, such as the month.", "Put it in the brackets of a function.", "Give each job its own function.", "Let main call them in order.", "Run main for each month."], ["copy-or-function", "pipeline"],
    ("a tiny pipeline", START + "Then change 100 into 50.", code("def read():\n    return [120, 80, 200]\ndef big(n, limit=100):\n    return [x for x in n if x > limit]".replace("    return [x for x in n if x > limit]", "    r = [x for x in n\n         if x > limit]\n    return r"), "def main():\n    n = read()\n    return big(n)\nmain()"), ["`read` gives the numbers, and `big` keeps those above the limit.", "The limit is 100 if you do not give one."]),
    [("main", "Without brackets, the function does not run.", 'main("2026-08")'), ("def top(n=3, d):", "Values with = come last.", "def top(d, n=3):"), ("def count(x):\n    return len(d)", "d is not in the brackets, so this counts the wrong table.", "def count(x):\n    return len(x)")], REM[1],
    ("Easy", "Ten stations", "Show the number of trips of all ten stations in October 2026. Use `top`.", code(READ, PICK, TOP, YOUR), code(READ, PICK, TOP, 't = read("trips.csv")\ntop(pick(t, "2026-10"), n=10)'), ["`n=10` replaces the default value 3."]),
    ("Medium", "The longest trip", "Write `longest(m)`. It gives back the minutes of the longest trip in month m. Try it on October 2026.", code(READ, PICK, YOUR), code(READ, PICK, 'def longest(m):\n    t = read("trips.csv")\n    d = pick(t, m)\n    return d["minutes"].max()\nlongest("2026-10")'), ["The month is in the brackets, so the function works for every month."]),
    ("Medium", "Another year", "Use `main` for October 2025. What changes in the code?", code(READ, PICK, TOP, MAIN, YOUR), code(READ, PICK, TOP, MAIN, 'main("2025-10")'), ["Only the text in the brackets changes."]), db=ALLDB),
  concept("folders", "read-a-folder-of-files", "A folder of files", "**glob** finds the files, a loop reads them, and **concat** makes one table.", C("Path", "glob", "stem", "concat", "ignore_index=True"),
    ["Import Path.", "Find the files with glob, inside sorted( ).", "Read each file in a loop, and append it to a list.", "Use pd.concat on the list.", "Compare the number of rows."], ["path-parts", "folder-to-table", "two-headers"],
    ("count the rows of each file", START, code(PATH, LIST + "\nfor p in files:\n    print(p.stem, len(pd.read_csv(p)))".replace("print(p.stem, len(pd.read_csv(p)))", "d = pd.read_csv(p)\n    print(p.stem, len(d))")), ["`stem` gives the month, and `len` gives the rows."]),
    [("pd.concat(a, b)", "The tables go in as a list.", "pd.concat([a, b])"), ("parts = parts.append(d)", "append changes the list and gives nothing back.", "parts.append(d)"), ('pd.read_csv("months/*.csv")', "read_csv opens one file at a time.", 'folder.glob("*.csv")')], REM[2],
    ("Easy", "Three tables", "Put the tables `a`, `b` and `a` again under each other, with new row numbers.", code(PD, 'a = pd.DataFrame({"n": [1]})\nb = pd.DataFrame({"n": [2]})\n' + YOUR), code(PD, 'a = pd.DataFrame({"n": [1]})\nb = pd.DataFrame({"n": [2]})\npd.concat(\n    [a, b, a],\n    ignore_index=True\n)'), ["The list can hold as many tables as you like."]),
    ("Medium", "The weeks", "How many rows do all the files in the folder `weeks` have together?", code(PATH, YOUR), code(PATH, 'folder = Path("weeks")\nparts = []\nfor p in folder.glob("*.csv"):\n    d = pd.read_csv(p)\n    parts.append(d)\nlen(pd.concat(parts))'), ["854 + 655 + 1,011 + 1,043 = 3,563 rows."]),
    ("Medium", "The busiest month", "Which file has the most trips? Show its name.", code(PATH, LIST, JOIN, YOUR), code(PATH, LIST, JOIN, 'n = t["file"].value_counts()\nn.index[0]'), ["`value_counts` puts the biggest number first."]), db=ALLDB),
  concept("checks", "checks-that-stop-bad-data", "Checks", "A file can be wrong without any error message. Let your code check it, and **raise** an error with a clear message.", C("Quiet error", "isin", "raise", "try and except"),
    ["Write down what must be true.", "Check it in a function.", "Use raise if it is not true.", "Put the check in a try block.", "Catch only that error, and name the file."], ["quiet-error", "try-except"],
    ("check three numbers", START + "Then change -5 into 5.", code("def check(n):\n    if n < 0:\n        raise ValueError(\n            \"below 0\"\n        )", "for n in [12, -5, 30]:\n    try:\n        check(n)\n        print(n, \"fine\")\n    except ValueError as e:\n        print(n, e)"), ["-5 does not pass, but the loop goes on to 30."]),
    [('raise "no rows"', "raise needs a kind of error.", 'raise ValueError("no rows")'), ('s.isin("Park")', "isin needs a list.", 's.isin(["Park"])'), ("except Exception:\n    pass", "This hides every mistake.", "except ValueError as e:\n    print(e)")], REM[3],
    ("Easy", "How many names?", "How many rows in the November file have a station name that is not in `ok`?", code(PD, NAMES, NEW, YOUR), code(PD, NAMES, NEW, '(~d["station"].isin(ok)).sum()'), ["61 rows. `~` turns True and False around."]),
    ("Medium", "Empty files", "Write `check(d)`. It stops with the message \"no rows\" if a table is empty. Try it on October, and print \"fine\".", code(PD, YOUR), code(PD, 'def check(d):\n    if len(d) == 0:\n        raise ValueError(\n            "no rows"\n        )\nd = pd.read_csv(\n    "months/2026-10.csv"\n)\ncheck(d)\nprint("fine")'), ["A table without rows has the length 0."]), db=ALLDB),
  concept("reports", "make-the-monthly-report", "Reports", "Let the code write every number, and save the report in a file.", C("write_text", "to_csv", "savefig", "Scheduler"),
    ["Work out the numbers.", "Compare per day if the months are not equally long.", "Put the numbers in a text with f-strings.", "Save it outside the data folder.", "Read the file again to check it."], ["fair-comparison", "report-page", "save-outside"],
    ("a report from two numbers", START + "Then change a number, and run it again.", code("from pathlib import Path\n" + LINE1, 'lines = []\nfor k in n:\n    s = f"{k}: {n[k]}"\n    lines.append(s)\ntext = "\\n".join(lines)\nout = Path("small.txt")\nout.write_text(text)\nprint(out.read_text())'), ["Each station gets one line.", "Under the cell, a link lets you download small.txt."]),
    [("out.write_text(5)", "write_text needs text.", 'out.write_text(f"{5}")'), ('n.to_csv("n.csv")', "This also saves the row numbers.", 'n.to_csv("n.csv", index=False)'), ('Path("months/report.txt")', "Keep reports out of the data folder.", 'Path("report.txt")')], REM[4],
    ("Easy", "Trips per day", "How many trips a day were there in August 2026? Use `days`, and round to a whole number.", code(MON, DAYS, YOUR), code(MON, DAYS, 'n = (t["month"] == "2026-08").sum()\nround(n / days("2026-08"))'.replace('n = (t["month"] == "2026-08").sum()', 'd = t[t["month"] == "2026-08"]\nn = len(d)')), ["5,808 trips in 31 days are about 187 a day."]),
    ("Medium", "A file for Harbour", "Save all the trips from Harbour in harbour_trips.csv, without row numbers. Then show how many rows the file has.", code(MON, YOUR), code(MON, 'h = t[t["station"]=="Harbour"]\nf = "harbour_trips.csv"\nh.to_csv(f, index=False)\nlen(pd.read_csv(f))'), ["5,068 rows, as in Lesson 2."]), db=ALLDB),
  concept("ai", "check-code-from-ai", "Check code from an AI", "An AI can write code fast, but it can be wrong. Test it on a **test table** where you know the answer.", C("Prompt", "Made-up tool", "Test table", "assert", "Second way"),
    ["Tell the AI your columns, one row and the answer you want.", "Read the code, and ask what each line does.", "Test it on a tiny table.", "Write the test with assert.", "Work out the number in a second way."], ["test-table", "weekend-days"],
    ("test a function", START + "Then change 15 into 16, to see a test that fails.", code("def mean(n):\n    return sum(n) / len(n)", 'assert mean([10, 20]) == 15\nassert mean([4]) == 4\nprint("Both tests passed")'), ["If a test is not true, the code stops there."]),
    [("assert mean(n) = 15", "To compare, use two equal signs.", "assert mean(n) == 15"), ("t.dt.dayofweek > 5", "This is only Sunday.", "t.dt.dayofweek >= 5"), ('d["minutes"].fillna(0).mean()', "Empty is not zero.", 'd["minutes"].mean()')], REM[5],
    ("Easy", "Test the biggest", "Write an `assert` that checks if `big([3, 9, 4])` is 9. Then print \"ok\".", code("def big(n):\n    return max(n)", YOUR), code("def big(n):\n    return max(n)", 'assert big([3, 9, 4]) == 9\nprint("ok")'), ["You know the answer before you run the code."]),
    ("Medium", "An AI's share", "An AI wrote this function for the share of members. Test it on the tiny table: 1 of 2 riders is a member, so the share is 0.5. Repair it.", code(PD, 'def share(d):\n    m = d["rider"] == "Member"\n    return m.sum()', 'x = pd.DataFrame({"rider": [\n    "Member", "Visitor"\n]})\nshare(x)'), code(PD, 'def share(d):\n    m = d["rider"] == "Member"\n    return m.mean()', 'x = pd.DataFrame({"rider": [\n    "Member", "Visitor"\n]})\nassert share(x) == 0.5\nshare(x)'), ["The sum counts the members. The mean gives the share."]), db=ALLDB),
 ]}

finish(9, lessons, notes)
