"""Data Analysis Advanced, Section 3 Clean with pandas: content/data-course-3/section-3.json and notes-3.json. Run: python3 scripts/make_data_course3_section3.py
Key word cards, Remember boxes and the project "Three Bad Exports" were approved by Mark on 30 Dec 2026 (claude/data-analysis-advanced-section3-proposal.md).
The files with mistakes come from scripts/make_clean_csv.py."""
from data_course3_lib import card, concept, finish, gaps, has, learn, lesson, py, quiz, task, tf

T = {c["word"]: c for c in (
    card("NaN", "How pandas shows a missing value. It is short for “not a number”.", "500 trips have NaN in minutes", "NaN"),
    card("isna", "Gives True for every missing value and False for the others.", 'df["cost"].isna()', "isna"),
    card("dropna", "Gives you the table without the rows that have a missing value.", 'df.dropna(subset=["cost"])', "dropna"),
    card("fillna", "Puts a value that you choose in the empty places.", 'p.fillna("not given")', "fillna"),
    card(".str", "Uses a text tool on every value in a column.", 'df["problem"].str.upper()', ".str"),
    card("str.strip", "Takes away the spaces at the start and the end.", "p.str.strip()", "strip"),
    card("str.lower", "Turns all the letters into small letters.", "p.str.lower()", "lower"),
    card("str.replace", "Changes one piece of text into another.", 'c.str.replace("£", "")', "replace"),
    card("astype", "Changes the type of a whole column.", 'df["bike_id"].astype(str)', "astype"),
    card("to_numeric", "Turns text into numbers. It stops if a value is not a number.", "pd.to_numeric(c)", "to_numeric"),
    card('errors="coerce"', "Makes a value empty if it cannot be changed. Without it, the code stops.", "“?” becomes NaN", "NaN"),
    card("to_datetime", "Turns text into real dates.", 'pd.to_datetime("2026-10-03")', "to_datetime"),
    card("format", "Tells pandas the order of the day, the month and the year in your text.", 'format="%d/%m/%Y"', "%d/%m/%Y"),
    card(".dt", "Takes one part out of every date, such as the year, the month or the weekday.", "d.dt.day_name()", ".dt"),
    card("duplicated", "Gives True for every row that is the same as an earlier row.", "df.duplicated().sum()", "duplicated"),
    card("drop_duplicates", "Gives you the table with only the first of the equal rows.", "df.drop_duplicates()", "drop_duplicates"),
    card("Cleaning function", "All your cleaning steps under one name. One line then cleans a whole table.", "new = clean(jobs)", "clean"),
)}
REM = {
    1: ["A missing value means “we do not know”. Zero is a real number.", "The mean and the median leave out missing values.", "Do not fill a gap with a guess. Leave the row out or write “not given”, and say how many there are."],
    2: ["Count the different values before and after you clean.", "Take out the spaces and change the letters first. Then count or compare.", "Save the result in the column. If you do not, the table stays as it was."],
    3: ["The sum of a text column joins the texts together, without an error.", "Take out signs such as £ before you use to_numeric.", 'Count the missing values before and after `errors="coerce"`. Then look at the values that you lost.'],
    4: ["03/10/2026 can be 3 October or 10 March. Always give the format.", "In the format, `%d` is the day, `%m` is the month and `%Y` is the year with four digits.", "Before you compare months, check that each month is in the data the same number of times."],
    5: ["Clean the text first. Then look for duplicates.", "Two rows can look almost the same and both be right. Check the ID.", "With subset, pandas compares only the columns that you name."],
    6: ["Start with a copy and end with return.", "“No error” does not mean “right”. Check the rows, the types and the missing values.", "Keep the raw table, so that you can go back and look."],
}
PD = "import pandas as pd\n"
OPEN = '# Cell 1\nimport pandas as pd\nfile = "%s.csv"\n%s = pd.read_csv(file)\n'
TRIPS, OCT, NOV = OPEN % ("trips", "trips"), OPEN % ("jobs_oct", "jobs"), OPEN % ("jobs_nov", "jobs")
NTRIPS = TRIPS.replace(PD, PD + "import numpy as np\n")
THREE = '# Cell 1\nimport pandas as pd\nh = pd.read_csv("harbour.csv")\nc = pd.read_csv("castle.csv")\nb = pd.read_csv("beach.csv")\n'
C2, C3, C4, C5 = "\n# Cell 2\n", "\n\n# Cell 3\n", "\n\n# Cell 4\n", "\n\n# Cell 5\n"
READ = '__import__("pandas").read_csv'   # the checks open the file themselves, so the learner may use any names
O_, N_, CA_, H_, B_ = (READ + f'("{f}.csv")' for f in ("jobs_oct", "jobs_nov", "castle", "harbour", "beach"))
FRAME = 'type(_last).__name__ == "DataFrame" and '
NEAR = "abs(float(_last) - %s) < 0.01"
TIDY = 'p = jobs["problem"]\np = p.str.strip()\np = p.str.lower()\njobs["problem"] = p'
NUM = 'c = jobs["cost"]\nc = c.str.replace("£", "")\nn = pd.to_numeric(\n    c, errors="coerce"\n)'
FMT = 'd = pd.to_datetime(\n    jobs["day"],\n    format="%d/%m/%Y"\n)'
TD = 'd = pd.to_datetime(\n    trips["trip_date"]\n)'
CLEAN = '''def clean(df):
    df = df.copy()
    p = df["problem"]
    p = p.str.strip()
    p = p.str.lower()
    df["problem"] = p
    c = df["cost"]
    c = c.str.replace("£", "")
    c = pd.to_numeric(
        c, errors="coerce"
    )
    df["cost"] = c
    d = pd.to_datetime(
        df["day"],
        format="%d/%m/%Y"
    )
    df["day"] = d
    df = df.drop_duplicates()
    return df'''
HELMET = '''def clean(df):
    df = df.copy()
    s = df["size"].str.strip()
    df["size"] = s.str.lower()
    p = df["price"]
    p = p.str.replace("£", "")
    p = pd.to_numeric(
        p, errors="coerce"
    )
    df["price"] = p
    d = pd.to_datetime(
        df["day"],
        format="%d/%m/%Y"
    )
    df["day"] = d
    df = df.drop_duplicates(
        subset="hire_id"
    )
    return df'''
RUNALL = "Click **Try it**, then press **Run all**."

lessons = [
lesson("find-and-fill-missing-values", "Find and Fill Missing Values", "Find the gaps in a table, and decide what to do with each one.",
  learn("Where are the gaps?", """In Section 2, `info()` told you that 500 trips have no minutes. Now you deal with them. First you need to find them.
@
The tool for this is a question with a yes or no answer: is this value missing?
@
The result is a mask, so `sum()` counts the gaps. If you use `isna()` on a whole table, `sum()` counts them in every column.""", [T["NaN"], T["isna"]], image="gaps-three-tools",
    code=TRIPS + C2 + "trips.isna().sum()" + C3 + 'gap = trips["minutes"].isna()\ntrips[gap]', after=[RUNALL, "Cell 2 shows one number for each column. Only `minutes` has gaps: 500.", "Cell 3 uses the mask to show those 500 rows. Every one of them has NaN in the last column."],
    cheat=[("trips.isna().sum()", "Counts the missing values in each column."), ('trips["minutes"].isna()', "A mask: True where the value is missing.")]),
  quiz('df["cost"].isna().sum() gives 3. What does this mean?', "3 costs are missing", "3 costs are zero", "3 costs are filled in", "The costs add up to 3", why="isna gives True for each missing value, and True counts as 1. So the sum counts the gaps."),
  learn("Is there a pattern?", """Before you fix a gap, ask **why** it is there. If all the gaps came from one station, maybe something is broken there. So count the gaps for each station.""",
    code=TRIPS + C2 + 'gap = trips["minutes"].isna()\nplace = trips["station"]\nplace[gap].value_counts()', after=[RUNALL, "The gaps come from all ten stations that have trips. Harbour has the most, 96, but it also has the most trips.", "There is no sign of one broken station. The gaps look like normal small mistakes."]),
  learn("Leave the rows out", """You want to know how long trips are. A trip without minutes cannot help you, so you can leave it out.
@
**subset** says which columns must be filled in. It takes a list. Without it, dropna takes out every row that has a gap **anywhere**.""", [T["dropna"]],
    code=TRIPS + C2 + 'full = trips.dropna(\n    subset=["minutes"]\n)\nprint(len(trips))\nprint(len(full))' + C3 + 'print(trips["minutes"].mean())\nprint(full["minutes"].mean())', after=[RUNALL, "The new table has 99,500 rows. The first table still has all 100,000.", "Both means are the same, about 25.5. pandas leaves out missing values by itself when it works out a mean."],
    cheat=[('df.dropna(subset=["cost"])', "Leaves out the rows with no cost.")]),
  tf("trips.dropna() takes rows out of the table trips itself.", False, "It gives you a new table. Save it under a name, such as full = trips.dropna(). The table trips stays as it was."),
  learn("Fill a gap with a word", """Meet a new table. The small workshop at Beach writes its repairs in a notebook, and somebody typed them into the file **jobs_oct.csv**. These jobs are not in repairs.csv.
The table has only 20 rows, but it is full of mistakes. You clean it in this section, step by step.
One job has no problem written down. You do not want to lose the job, so you fill the gap.
@""", [T["fillna"]],
    code=OCT + C2 + "jobs" + C3 + 'p = jobs["problem"]\njobs["problem"] = p.fillna(\n    "not given"\n)\njobs.loc[5:8]', after=[RUNALL, "Look at the whole table in cell 2. How many kinds of mistakes can you see?", "In cell 3, row 7 now says “not given”. This is honest: everybody can see that nobody wrote it down.", "The cost of row 12 is still missing. You filled only one column."],
    cheat=[('p.fillna("not given")', "Puts this text in every gap of the column p.")]),
  learn("Empty is not zero", """Why not fill a missing number with 0? Because 0 is a real number, and it changes your answers.
Here are three costs, and one of them is missing.""", image="empty-is-not-zero",
    code=PD + "cost = pd.Series(\n    [10, 20, None]\n)\nprint(cost.mean())\nprint(cost.fillna(0).mean())", after=["Click **Try it**, then press **Run**.", "Without the gap, the mean is 15. With a 0 in the gap, it is only 10. But no repair had a cost of 0!", "In Python code, you write a missing value as `None`. pandas shows it as NaN.", "In the big file, the same mistake moves the mean from 25.5 to 25.3 minutes. That is so small that nobody would notice it."]),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "6.0", "4.0", "12.0", "NaN", why="The mean leaves out the missing value: (4 + 8) / 2 = 6.", code=PD + "s = pd.Series([4, None, 8])\ns.mean()"),
  learn("Put the 500 trips right", """In Section 2, np.where called the 500 trips without minutes “Short”. That was wrong. Now you can repair it: first make the two groups, then give the missing ones their own label.""",
    code=NTRIPS + C2 + 'm = trips["minutes"]\ntrips["kind"] = np.where(\n    m > 60, "Long", "Short"\n)\ngap = m.isna()\nword = "Not known"\ntrips.loc[gap, "kind"] = word\ntrips["kind"].value_counts()', after=[RUNALL, "Now there are 94,424 short trips, 5,076 long trips and 500 that are not known.", "The order is important. np.where fills the whole column, so the line with `loc` must come after it."],
    remember=REM[1]),
  gaps("Leave out the jobs with no cost. Then count the gaps in the new table.", OCT + C2 + 'full = jobs.[[dropna]](\n    [[subset]]=["cost"]\n)\nfull["cost"].[[isna]]().sum()', ["fillna", "columns", "mean"], "dropna leaves out the rows with a gap in the columns of subset. After that, isna finds no gaps, so the sum is 0."),
  task("Your turn: gaps in the notebook", "How many values are missing in **each column** of the notebook? Show the numbers with one line of code.",
    OCT + C2 + "# Your code here", OCT + C2 + "jobs.isna().sum()", "jobs.isna() asks the question for the whole table. Add .sum() to count.",
    py("Shows 1 gap in problem, 1 gap in cost and none in the others", '_last.to_dict() == {"job": 0, "bike_id": 0, "problem": 1, "cost": 1, "day": 0}', "Write `jobs.isna().sum()` on the last line.")),
  task("Your turn: only the jobs with a cost", "For a report about money, a job with no cost is no help. Make a table called `full` **without the rows that have no cost**. Keep the job that has no problem written down. Show `full`.",
    OCT + C2 + "# Your code here", OCT + C2 + 'full = jobs.dropna(\n    subset=["cost"]\n)\nfull', 'full = jobs.dropna(subset=["cost"]), then full on the last line.',
    py("full has no gaps in cost", 'full["cost"].isna().sum() == 0', 'Use `dropna` with `subset=["cost"]`.'), py("full still has the job with no problem, so it has 19 rows", "len(full) == 19 and 107 in full[\"job\"].tolist()", "Without subset, dropna takes out every row with a gap. Name only the column `cost`."),
    py("The last line shows full", FRAME + "_last.equals(full)", "Write `full` alone on the last line."), wrong=[OCT + C2 + "full = jobs.dropna()\nfull"]),
  task("Spot the bug: the gap that stays", "This code should fill the gap in `problem`, so the last line should show 0. It shows 1. There is no error. Fix cell 2.",
    OCT + C2 + 'p = jobs["problem"]\np.fillna("not given")' + C3 + 'jobs["problem"].isna().sum()', OCT + C2 + 'p = jobs["problem"]\np = p.fillna("not given")\njobs["problem"] = p' + C3 + 'jobs["problem"].isna().sum()', 'fillna gives you a new column. Save it: jobs["problem"] = p.fillna("not given").',
    py("The table has no gap in problem now", 'jobs["problem"].isna().sum() == 0', 'Save the new column in the table: `jobs["problem"] = p.fillna("not given")`.'), py("The gap says “not given”", 'jobs.loc[7, "problem"] == "not given"', "Fill the gap with the text “not given”."), py("All 20 jobs are still there", "len(jobs) == 20", "Do not take out the row. Fill the gap.")),
  db="trips.csv.gz jobs_oct.csv"),

lesson("clean-text-with-str", "Clean Text with .str", "Turn twelve spellings into five, with one line for each kind of mistake.",
  learn("Twelve ways to write five problems", """How many flat tyres did the workshop repair in October? Count the problems and see.""",
    code=OCT + C2 + 'p = jobs["problem"]\np.value_counts()' + C3 + "p.unique()", after=[RUNALL, "Cell 2 shows 12 lines. “Flat tyre” is there several times, and pandas counts each spelling on its own.", "Some lines look the same, but they have a space at the start or the end. `unique()` shows each different value once, with quote marks, so you can see the spaces: `' Flat tyre'`.", "Some words are in capitals, some are in small letters."],
    cheat=[("p.unique()", "Shows each different value once."), ("p.nunique()", "Counts the different values.")]),
  learn("One tool for the whole column", """You know text tools from Python, such as `strip()` for a single text. A column is not a single text. To use a text tool on every value in it, write **.str** first.
@
Start with the spaces.
@""", [T[".str"], T["str.strip"]], image="strip-and-lower",
    code=OCT + C2 + 'p = jobs["problem"]\nprint(p.nunique())\np = p.str.strip()\nprint(p.nunique())' + C3 + "p.value_counts()", after=[RUNALL, "Without the spaces, 12 spellings become 9.", "strip does not touch the space **inside** “Flat tyre”. It looks only at the start and the end."],
    cheat=[("p.str.strip()", "Takes away spaces at the start and the end.")]),
  learn("The same letters", """For a computer, “Chain” and “chain” are two different words. So give all the words small letters.
@
Then save the clean column in the table.""", [T["str.lower"]],
    code=OCT + C2 + TIDY + "\np.value_counts()", after=[RUNALL, "Only 5 problems are left. There are 10 flat tyres. Before, only 5 of them were written “Flat tyre”.", "One job has no problem, so the numbers add up to 19, not 20. The `.str` tools leave a missing value as it is.", "`.str.upper()` gives capitals, and `.str.title()` gives Every Word a Capital."],
    cheat=[("p.str.lower()", "All small letters."), ("p.str.title()", "Every word starts with a capital.")]),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "2", "1", "3", "0", why="All the letters are small now, but “lock ” still has a space at the end. So there are two different values: “lock” and “lock ”.", code=PD + 's = pd.Series(\n    ["Lock", "LOCK", "lock "]\n)\ns.str.lower().nunique()'),
  learn("Take a sign out", """The costs have another problem: most of them start with £, and some do not. You can change a piece of text into another. If the new piece is empty, the old piece disappears.
@
`""` is an empty text: two quote marks with nothing between them.""", [T["str.replace"]],
    code=OCT + C2 + 'c = jobs["cost"]\nc.str.replace("£", "")', after=[RUNALL, "The pound signs are gone. But look at the end of the table: the type of this column is still **text**. You change that in the next lesson.", "Row 8 still says “?”. replace changed only the £.", "This tool is also good for spelling: `.str.replace(\"harbor\", \"harbour\")`."],
    cheat=[('c.str.replace("£", "")', "Takes out every £.")], remember=REM[2]),
  tf('After the line p.str.lower(), the table has small letters.', False, 'The line only shows a new column. To change the table, save it: jobs["problem"] = p.str.lower().'),
  gaps("Take the spaces away, then make all the letters small. Count the spellings.", OCT + C2 + 'p = jobs["problem"]\np = p.[[str]].[[strip]]()\np = p.str.[[lower]]()\np.nunique()', ["text", "replace", "count"], "Write .str before each text tool. After both steps, 5 different problems are left."),
  task("Your turn: how many of each problem?", "The workshop wants to order new parts. Clean the column `problem` and **save it in the table**. On the last line, count each problem with `value_counts()`.",
    OCT + C2 + 'p = jobs["problem"]', OCT + C2 + TIDY + "\np.value_counts()", 'p = p.str.strip(), then p = p.str.lower(), then jobs["problem"] = p. Count with p.value_counts().',
    py("The table has only 5 different problems", 'jobs["problem"].nunique() == 5', 'Use strip **and** lower, and save the result: `jobs["problem"] = p`.'), py("The last line counts them: 10 flat tyres, 3 brakes, 3 chains, 2 lights and 1 wheel", "sorted(_last.tolist()) == [1, 2, 3, 3, 10]", "Write `p.value_counts()` on the last line.")),
  task("Your turn: costs without the pound sign", "Make a new column called `price` in `jobs`: the cost **without the £**. Show `jobs` on the last line.",
    OCT + C2 + "# Your code here\n\njobs", OCT + C2 + 'c = jobs["cost"]\nc = c.str.replace("£", "")\njobs["price"] = c\njobs', 'c = jobs["cost"], then jobs["price"] = c.str.replace("£", "").',
    py("price has no pound signs", 'jobs["price"].str.contains("£").sum() == 0 and jobs.loc[0, "price"] == "12.50"', 'Use `.str.replace("£", "")` and save it as `jobs["price"]`.'), py("The column cost did not change", f'jobs["cost"].equals({O_}["cost"])', "Put the new texts in the column `price`, not in `cost`."), py("The last line shows jobs", FRAME + '"price" in _last.columns', "Write `jobs` alone on the last line.")),
  task("Spot the bug: strip does not work", "This code should take the spaces away and count the spellings. It stops with an error. Press **Run all**, read the yellow box and fix cell 2.",
    OCT + C2 + 'p = jobs["problem"]\np = p.strip()\np.nunique()', OCT + C2 + 'p = jobs["problem"]\np = p.str.strip()\np.nunique()', "p is a whole column, so the text tool needs .str first: p.str.strip().",
    py("Shows 9 spellings", "int(_last) == 9", "Write `.str` before strip: `p.str.strip()`.")),
  db="jobs_oct.csv"),

lesson("change-data-types", "Change Data Types", "Turn text into numbers, and numbers that are only names into text.",
  learn("A sum that goes wrong", """How much did the October repairs cost? Take the sum of the column `cost` and see.""", image="text-or-number-sum",
    code=OCT + C2 + 'jobs["cost"].sum()' + C3 + "jobs.dtypes", after=[RUNALL, "This is not a total! pandas joined all the texts into one long text: £12.50£24.00£11.00 and so on.", "Cell 3 tells you why. The type of `cost` is str, so the column is text. A plus sign between two texts joins them.", "There is **no error**. That is why you check the types first."],
    cheat=[("jobs.dtypes", "The type of each column. str is text.")]),
  quiz("Predict: what will this code show? Choose, then run it to check.", "'23'", "5", "6", "An error", why="The quote marks make them texts. The sum of texts joins them: 2 and 3 become 23.", code=PD + 's = pd.Series(["2", "3"])\ns.sum()'),
  learn("Turn text into numbers", """You already took out the £. Now change the type.
@
This example stops with an error, and that is a good thing. pandas found a value that is not a number.""", [T["to_numeric"]],
    code=OCT + C2 + 'c = jobs["cost"]\nc = c.str.replace("£", "")\npd.to_numeric(c)', after=[RUNALL + " It stops.", "Read the last line of the yellow box: the problem is the text “?” at position 8.", "Somebody wrote a question mark because they did not know the cost. So this is really a missing value."], stops="ValueError"),
  learn("Make the bad values empty", """You can tell pandas what to do with a value that is not a number.
@
“Coerce” means “force”. pandas forces every value to become a number, and if that is not possible, the value becomes NaN.""", [T['errors="coerce"']],
    code=OCT + C2 + NUM + "\njobs[\"cost\"] = n\njobs[\"cost\"].sum()" + C3 + "n.isna().sum()", after=[RUNALL, "Now you get a real total: 314.0.", "Two costs are missing now. One was missing before, and the other one was the “?”.", "Some rows are still in the table twice, so 314 is not the final answer. You deal with that in Lesson 5."],
    cheat=[("pd.to_numeric(c)", "Text to numbers. Stops at a value that is not a number."), ('errors="coerce"', "Inside to_numeric: such a value becomes NaN.")]),
  learn("What did you lose?", """`errors="coerce"` is useful, but it is also dangerous. It never complains. Look what happens if you forget to take out the £ first.""", image="pound-sign-first",
    code=OCT + C2 + 'bad = pd.to_numeric(\n    jobs["cost"],\n    errors="coerce"\n)\nbad.isna().sum()' + C3 + NUM + "\nn.isna().sum()" + C4 + "jobs[n.isna()]", after=[RUNALL, "Cell 2 does it in the wrong order: **18 of the 20 costs** are empty, because “£12.50” is not a number. There is no error and no warning.", "Cell 3 does it in the right order: only 2 are empty.", "Cell 4 shows the old values of these two rows. This is the best check: look at what you lost."],
    cheat=[("jobs[n.isna()]", "Shows the raw rows whose number is missing.")], remember=REM[3]),
  quiz('A column had 1 missing value. After to_numeric with errors="coerce" it has 6. What happened?', "Five texts were not numbers, so they are empty now", "Five rows were taken out", "Five numbers were zero", "The file has five new rows", why="coerce makes a value empty if it is not a number. Look at the five old values before you go on."),
  learn("A number that is only a name", """In Section 2, describe() showed the mean of the bike numbers. That mean is useless, because a bike number is only a name. You can tell pandas so.
@
`str` is the type for text. `float` is the type for decimal numbers, and `int` is the type for whole numbers.""", [T["astype"]],
    code=TRIPS + C2 + 'b = trips["bike_id"]\nb = b.astype(str)\ntrips["bike_id"] = b\ntrips.describe()', after=[RUNALL, "describe() leaves out `bike_id` now, because it is text.", "`astype` is strict. `astype(int)` stops with an error if a value is missing, because a normal whole-number column cannot hold a gap."],
    cheat=[("b.astype(str)", "Changes the column to text."), ("n.astype(int)", "To whole numbers. No gaps allowed.")]),
  gaps("Take out the £ and turn the costs into numbers. A value that is not a number becomes empty.", OCT + C2 + 'c = jobs["cost"]\nc = c.str.[[replace]]("£", "")\nn = pd.[[to_numeric]](\n    c, errors="[[coerce]]"\n)\nn.dtype', ["strip", "astype", "missing"], "First take out the sign, then change the type. The new type is float64, a decimal number."),
  task("Your turn: the mean cost of a job", "What does a job cost on average? Turn the column `cost` into numbers, **save it in `jobs`**, and show the mean on the last line. Do not worry about the double rows yet.",
    OCT + C2 + 'c = jobs["cost"]', OCT + C2 + NUM + '\njobs["cost"] = n\njobs["cost"].mean()', 'Take out the £, use pd.to_numeric with errors="coerce", save it as jobs["cost"], then use .mean().',
    py("cost is a column of numbers with 2 gaps", 'jobs["cost"].dtype.kind == "f" and jobs["cost"].isna().sum() == 2', 'Take out the £ first. Then use `pd.to_numeric` with `errors="coerce"` and save the result.'), py("The last line shows the mean, about 17.44", NEAR % "17.4444", 'Write `jobs["cost"].mean()` on the last line. Do not fill the gaps with 0.'),
    wrong=[OCT + C2 + NUM + '\njobs["cost"] = n.fillna(0)\njobs["cost"].mean()']),
  task("Your turn: job numbers are names", "The job numbers are names too. Change **both** `job` and `bike_id` to text and save them in the table. Show the types with `jobs.dtypes` on the last line.",
    OCT + C2 + 'j = jobs["job"]\nb = jobs["bike_id"]\n\njobs.dtypes', OCT + C2 + 'j = jobs["job"]\nb = jobs["bike_id"]\njobs["job"] = j.astype(str)\njobs["bike_id"] = (\n    b.astype(str)\n)\njobs.dtypes', 'jobs["job"] = j.astype(str), and the same for bike_id.',
    py("job is text", 'jobs["job"].tolist()[0] == "101"', 'Write `jobs["job"] = j.astype(str)`.'), py("bike_id is text", 'jobs["bike_id"].tolist()[0] == "12"', 'Save `b.astype(str)` as `jobs["bike_id"]`.'), py("The last line shows the types", '_last.index.tolist() == ["job", "bike_id", "problem", "cost", "day"]', "Write `jobs.dtypes` on the last line, without brackets.")),
  task("Spot the bug: only 30.5?", "The total of the costs should be 314.0. This code says 30.5, and there is no error. Find the missing step in cell 2.",
    OCT + C2 + 'c = jobs["cost"]\nn = pd.to_numeric(\n    c, errors="coerce"\n)\nn.sum()', OCT + C2 + NUM + "\nn.sum()", 'Before to_numeric, take out the sign: c = c.str.replace("£", "").',
    py("The last line shows 314.0", NEAR % "314", 'The £ makes the costs empty. Take it out first: `c = c.str.replace("£", "")`.')),
  db="jobs_oct.csv trips.csv.gz"),

lesson("work-with-dates", "Work with Dates", "Turn text into real dates, and ask for the month or the weekday.",
  learn("From text to real dates", """In trips.csv, the dates look fine: 2025-01-01. But the type is str. pandas does not know that they are dates, so it cannot tell you the weekday or count the days between two of them.
@""", [T["to_datetime"]],
    code=TRIPS + C2 + TD + '\ntrips["trip_date"] = d\ntrips.dtypes' + C3 + "(d.max() - d.min()).days", after=[RUNALL, "The type of `trip_date` is datetime64 now. This is a real date.", "Cell 3 takes one date away from another. There are 698 days between the first and the last trip.", "These dates have the year first, then the month and the day. pandas always understands this order."],
    cheat=[('pd.to_datetime(df["day"])', "Text to real dates. Good for year-first text."), ("(d.max() - d.min()).days", "Days between the first and the last date.")]),
  learn("Day first or month first?", """The notebook writes dates in another way: 03/10/2026. In some countries this means 3 October. In others it means 10 March. pandas cannot know, so **you** must say it.
@
Each part has a letter with a percent sign: `%d` for the day, `%m` for the month and `%Y` for the year with four digits. The slashes are the same as in your text.""", [T["format"]], image="day-or-month-first",
    code=PD + '\n# Cell 2\npd.to_datetime("03/10/2026")' + C3 + 'pd.to_datetime(\n    "03/10/2026",\n    format="%d/%m/%Y"\n)', after=[RUNALL, "Without a format, pandas says 2026-03-10. That is 10 March, and it is wrong for our workshop.", "With the format, it says 2026-10-03: 3 October. Now it is right.", "pandas did not warn you in cell 2. It only guessed."],
    cheat=[('format="%d/%m/%Y"', "Day/month/year, such as 03/10/2026.")]),
  learn("A guess that looks fine", """Is it so bad if you forget the format? Look at the first eight jobs. All of them are from October.""",
    code=OCT + C2 + 'few = jobs["day"].head(8)\npd.to_datetime(few)' + C3 + FMT + "\nd.head(8)", after=[RUNALL, "Cell 2 gives dates from March to October. No error, no warning, but seven of the eight dates are in the wrong month!", "Only 10/10/2026 is right, because the day and the month are the same.", "Cell 3 has the right format. All eight dates are in October."]),
  quiz("Your text has dates such as 31.12.2026. Which format is right?", 'format="%d.%m.%Y"', 'format="%m.%d.%Y"', 'format="%d/%m/%Y"', 'format="%Y.%m.%d"', why="The day comes first, then the month and the year. The dots must be in the format too."),
  learn("Take a date apart", """On which weekday do people ride most? A real date knows its weekday.
@
It works like `.str`, but for dates.""", [T[".dt"]], image="date-parts",
    code=TRIPS + C2 + TD + "\nday = d.dt.day_name()\nday.value_counts()", after=[RUNALL, "Wednesday has the most trips, 15,397. Sunday has the fewest, 12,648.", "The bikes are busier on working days. Many people ride to work or to school.", "`d.dt.year`, `d.dt.month` and `d.dt.day` give numbers, and they have no brackets. `day_name()` does a job, so it needs brackets."],
    cheat=[("d.dt.day_name()", "The weekday, such as Saturday."), ("d.dt.month", "The month as a number, 1 to 12."), ("d.dt.year", "The year, such as 2026.")]),
  learn("The quiet December", """Which month is the quietest? Count the trips for each month.""",
    code=TRIPS + C2 + TD + "\nd.dt.month.value_counts()" + C3 + "dec = d.dt.month == 12\nd[dec].dt.year.value_counts()", after=[RUNALL, "Month 12 has only 3,078 trips. All the others have more than 5,000. Is December so cold?", "Cell 3 shows the reason. The data ends on 30 November 2026, so it has only **one** December, but **two** of every other month.", "The count is right, but the comparison is not fair."], remember=REM[4]),
  quiz("April has 8,532 trips in two years. December has 3,078 trips in one year. Which comparison is fair?", "About 4,266 trips in one April, and 3,078 in one December", "8,532 trips in April, and 3,078 in December", "4,266 trips in one April, and 1,539 in one December", "You cannot compare two months", why="Divide by the number of times that each month is in the data: 8,532 / 2 = 4,266 and 3,078 / 1 = 3,078."),
  gaps("Turn the day into a real date. Then get the weekday.", OCT + C2 + 'd = pd.[[to_datetime]](\n    jobs["day"],\n    [[format]]="%d/%m/%Y"\n)\nd.[[dt]].day_name()', ["to_numeric", "order", "str"], "to_datetime needs the format, because the day comes first in this file. After that, .dt gives you parts of the date."),
  task("Your turn: real dates in the notebook", "Turn the column `day` into real dates and **save it in `jobs`**. On the last line, count the jobs for each weekday.",
    OCT + C2 + "# Your code here", OCT + C2 + FMT + '\njobs["day"] = d\nd.dt.day_name().value_counts()', 'Use pd.to_datetime with format="%d/%m/%Y". Save it as jobs["day"]. Then d.dt.day_name().value_counts().',
    py("day holds real dates, all in October", '(jobs["day"].dt.month == 10).all()', 'Give the format `"%d/%m/%Y"` and save the result as `jobs["day"]`.'), py("The last line counts the weekdays, with 5 jobs on a Wednesday", '_last.to_dict() == {"Wednesday": 5, "Monday": 4, "Tuesday": 4, "Friday": 4, "Saturday": 3}', "Write `d.dt.day_name().value_counts()` on the last line.")),
  task("Your turn: the trips of August 2026", "How many trips were there in **August 2026**? The file has two Augusts, so you need two masks: one for the month and one for the year. Show the number on the last line.",
    TRIPS + C2 + TD, TRIPS + C2 + TD + "\naug = d.dt.month == 8\nnow = d.dt.year == 2026\n(aug & now).sum()", "aug = d.dt.month == 8 and now = d.dt.year == 2026. Join them with & and count with .sum().",
    py("The last line shows 5808", "int(_last) == 5808", "Join both masks with `&`. Then count: `(aug & now).sum()`."), wrong=[TRIPS + C2 + TD + "\naug = d.dt.month == 8\naug.sum()"]),
  task("Spot the bug: the date that stops the code", "This code should show the last day in the notebook. It stops at 13/10/2026. Press **Run all**, read the yellow box and fix cell 2.",
    OCT + C2 + 'd = pd.to_datetime(\n    jobs["day"]\n)\nd.max()', OCT + C2 + FMT + "\nd.max()", 'pandas thinks that the month comes first, and there is no month 13. Add format="%d/%m/%Y".',
    py("The last line shows 27 October 2026", 'str(_last)[:10] == "2026-10-27"', 'Tell pandas the order: `format="%d/%m/%Y"`.')),
  db="trips.csv.gz jobs_oct.csv"),

lesson("drop-duplicates", "Drop Duplicates", "Find rows that are in the table twice, even if they do not look the same.",
  learn("The same job twice", """A row that is in the table more than once by mistake is a **duplicate**. You know them from Excel and SQL. They make every total too big.
@
The first of the equal rows gets False. Only the later ones get True.""", [T["duplicated"]],
    code=OCT + C2 + "again = jobs.duplicated()\nagain.sum()" + C3 + "jobs[again]", after=[RUNALL, "pandas finds one duplicate: job 105, in row 5.", "But look at the table in Lesson 1 again. Job 110 is there twice too, and so is job 115. Why does pandas not find them?"],
    cheat=[("jobs.duplicated().sum()", "Counts the rows that repeat an earlier row.")]),
  learn("Clean first, then look", """In one row, job 110 says “Chain”. In the next row it says “chain ”, with a space. For you it is the same job. For pandas the rows are different, because **every** column must be the same.
So clean the text first.""", image="hidden-duplicate",
    code=OCT + C2 + TIDY + C3 + "again = jobs.duplicated()\nprint(again.sum())\njobs[again]", after=[RUNALL, "Now pandas finds **three** duplicates: jobs 105, 110 and 115.", "Cleaning the text did not take any rows out. It only made the hidden duplicates easy to see."]),
  quiz("Two rows are the same, but one says “Brakes” and the other says “brakes”. What does duplicated() say?", "Both rows are different, so it gives False", "The second row is a duplicate, so it gives True", "It gives True for both rows", "It stops with an error", why="Capital letters count. Clean the text first, and then the two rows are equal."),
  learn("Take the extra rows out", """You found them. Now take them out.
@""", [T["drop_duplicates"]],
    code=OCT + C2 + TIDY + C3 + "one = jobs.drop_duplicates()\nprint(len(jobs))\nprint(len(one))\none", after=[RUNALL, "20 rows become 17. These are the real jobs.", "Look at the labels on the left. 5, 11 and 17 are gone. The other rows keep their old labels.", "To count the labels from 0 again, add `.reset_index(drop=True)`."],
    cheat=[("one = jobs.drop_duplicates()", "Keeps the first of the equal rows."), ("one.reset_index(drop=True)", "New labels: 0, 1, 2 and so on.")]),
  tf("drop_duplicates() takes out both of the two equal rows.", False, "It keeps the first one and takes out the later ones. The job really happened, so one row must stay."),
  learn("The same, or not the same?", """You do not have to compare every column. With **subset**, you say which columns to compare. Be careful: the wrong columns take out rows that are right.
Bike 140 had a flat tyre on 5 October, and another one on 26 October. Those are two real jobs.""", image="same-or-not",
    code=OCT + C2 + TIDY + C3 + 'two = ["bike_id", "problem"]\nfew = jobs.drop_duplicates(\n    subset=two\n)\nlen(few)' + C4 + 'one = jobs.drop_duplicates(\n    subset="job"\n)\nlen(one)', after=[RUNALL, "Cell 3 compares only the bike and the problem. 15 rows are left, so **two real jobs are lost**: the second repair of bike 87 and of bike 140.", "Cell 4 compares the job number. Every job has its own number, so this is safe: 17 rows are left."],
    cheat=[('drop_duplicates(subset="job")', "One row for each job number.")], remember=REM[5]),
  quiz("You want to be sure that each trip is in trips.csv only once. Which subset is right?", 'subset="trip_id"', 'subset="station"', 'subset="bike_id"', 'subset="trip_date"', why="Every trip has its own trip_id. Many trips share a station, a bike or a date."),
  gaps("Keep one row for each job. Then count the rows.", OCT + C2 + 'one = jobs.[[drop_duplicates]](\n    [[subset]]="job"\n)\n[[len]](one)', ["duplicated", "columns", "sum"], "drop_duplicates with subset=\"job\" keeps the first row of each job number. 17 rows are left."),
  task("Your turn: how many real jobs?", "Do it from the start. Clean the column `problem`, then make a table called `one` **without duplicates**. Show `one` on the last line.",
    OCT + C2 + 'p = jobs["problem"]', OCT + C2 + TIDY + "\none = jobs.drop_duplicates()\none", 'Use strip and lower, save jobs["problem"] = p, then one = jobs.drop_duplicates().',
    py("one has each of the 17 jobs once", 'len(one) == 17 and one["job"].is_unique', "Clean the text first. Then use `jobs.drop_duplicates()`."), py("The text in one is clean", 'one["problem"].nunique() == 5', 'Use strip and lower, and save the result in `jobs["problem"]`.'), py("The last line shows one", FRAME + "_last.equals(one)", "Write `one` alone on the last line.")),
  task("Your turn: check the big file", "Is any trip in **trips.csv** twice? Count the rows with a `trip_id` that was there before. Show the number on the last line.",
    TRIPS + C2 + "# Your code here", TRIPS + C2 + 'again = trips.duplicated(\n    subset="trip_id"\n)\nagain.sum()', 'again = trips.duplicated(subset="trip_id"), then again.sum(). Do not worry if the answer is 0.',
    py("The last line shows 0", "type(_last).__name__ != \"DataFrame\" and _last is not None and int(_last) == 0", "Count the True values: `again.sum()`."), has("Looks for duplicates", r"\.duplicated\(", 'Use `trips.duplicated(subset="trip_id")`.')),
  quiz("The answer was 0. Was this check a waste of time?", "No. Now you know that no trip is counted twice", "Yes. A check must find a mistake", "Yes. Big files never have duplicates", "No. pandas took out the duplicates", why="A check that finds nothing is good news. You can trust your totals more now."),
  task("Spot the bug: 19 jobs?", "There are 17 real jobs, but this code says 19. The steps are in the wrong order. Fix cell 2.",
    OCT + C2 + "jobs = jobs.drop_duplicates()\n" + TIDY + "\nlen(jobs)", OCT + C2 + TIDY + "\njobs = jobs.drop_duplicates()\nlen(jobs)", "Clean the text first. Move the line with drop_duplicates down, below the line that saves the clean text.",
    py("The last line shows 17", "int(_last) == 17", "First clean the text, then drop the duplicates.")),
  db="jobs_oct.csv trips.csv.gz"),

lesson("turn-your-steps-into-a-function", "Turn Your Steps into a Function", "Put all your cleaning steps under one name, and use them again next month.",
  learn("Write it once", """Next month there is a new notebook, with the same kinds of mistakes. You do not want to write all the steps again.
You know **functions** from Python Basic. `def` gives some steps a name, and `return` sends the result back. Start with a small one, for text.""",
    code=OCT + C2 + "def tidy(p):\n    p = p.str.strip()\n    p = p.str.lower()\n    return p" + C3 + 'new = tidy(jobs["problem"])\nnew.value_counts()', after=[RUNALL, "Cell 2 only teaches Python the word `tidy`. It shows nothing.", "Cell 3 uses it. The column goes in, and the clean column comes back.", "It works for any column of text."],
    cheat=[("def tidy(p):", "Starts a function. p is what goes in."), ("return p", "Sends the result back.")]),
  learn("All the steps in one place", """Now put everything from this section into one function: text, numbers, dates and duplicates.
@
It starts with a **copy**, so the raw table does not change. It ends with **return**.""", [T["Cleaning function"]], image="cleaning-function",
    code=OCT + C2 + CLEAN + C3 + "new = clean(jobs)\nnew", after=[RUNALL, "One short line cleans the whole table.", "The steps are the ones that you know. Only the name is different: inside the function, the table is called `df`.", "The duplicates come last, because the text must be clean first."],
    cheat=[("new = clean(jobs)", "Runs all the steps on the table jobs.")]),
  quiz("You forget the last line, return df. What is new after new = clean(jobs)?", "None, so it is empty", "The clean table", "The raw table", "A copy of the function", why="Without return, a function gives back None. The clean table disappears when the function ends."),
  learn("Check the result", """A cleaning function is a machine. Before you trust it, test it. Compare the raw table with the clean one.""",
    code=OCT + C2 + CLEAN + C3 + "new = clean(jobs)\nprint(len(jobs), len(new))\nnew.isna().sum()" + C4 + "new.dtypes" + C5 + 'new["cost"].sum()', after=[RUNALL, "**Rows:** 20 became 17. That is right, because three were duplicates.", "**Missing values:** 1 problem and 2 costs. You know all of them.", "**Types:** cost is a number, and day is a real date.", "The total is 273.5. With the duplicates it was 314, so the first answer was too high by more than 40."],
    cheat=[("print(len(jobs), len(new))", "Rows before and after.")]),
  learn("The same function, next month", """Here is the notebook of November, **jobs_nov.csv**. The function is exactly the same. Only the file name is new.""",
    code=NOV + C2 + CLEAN + C3 + "new = clean(jobs)\nprint(len(jobs), len(new))\nnew.isna().sum()" + C4 + 'gap = new["cost"].isna()\nrows = new[gap].index\njobs.loc[rows]', after=[RUNALL, "12 rows become 10, and there is no error. But two costs are missing. Cell 4 looks them up in the **raw** table.", "Job 127 really has no cost. But job 122 says “**free**”. That is not missing. It means 0!", "The function made a mistake that nobody planned. You found it because you kept the raw table and looked."],
    cheat=[("rows = new[gap].index", "The labels of the rows with a gap."), ("jobs.loc[rows]", "The same rows in the raw table.")], remember=REM[6]),
  quiz("The cost of job 122 is “free”. What is the right number?", "0, because we know that it cost nothing", "NaN, because it is not a number", "The mean of the other costs", "It is best to take the job out", why="“Free” is an answer: the cost is 0. A gap would mean that we do not know."),
  gaps("Finish the function. It must not change the raw table, and it must give the result back.", OCT + C2 + '[[def]] one_each(df):\n    df = df.[[copy]]()\n    df = df.drop_duplicates(\n        subset="job"\n    )\n    [[return]] df' + C3 + "len(one_each(jobs))", ["print", "head", "function"], "def starts a function, copy keeps the raw table safe, and return sends the result back."),
  task("Your turn: free means 0", "Repair the function. Before the costs become numbers, change the text `free` into `0`.\n- Add **one line** to the function.\n- On the last line, show the mean cost of the November jobs.",
    NOV + C2 + CLEAN + C3 + 'new = clean(jobs)\nnew["cost"].mean()', NOV + C2 + CLEAN.replace('    c = pd.to', '    c = c.str.replace(\n        "free", "0"\n    )\n    c = pd.to') + C3 + 'new = clean(jobs)\nnew["cost"].mean()', 'After the line that takes out the £, add: c = c.str.replace("free", "0").',
    py("Job 122 has a cost of 0", 'float(new.loc[new["job"] == 122, "cost"].iloc[0]) == 0', 'Add `c = c.str.replace("free", "0")` before `pd.to_numeric`.'), py("Job 127 still has no cost", 'new.loc[new["job"] == 127, "cost"].isna().all()', "Do not fill the gap of job 127. Nobody knows this cost."), py("The last line shows the mean, about 17.78", NEAR % "17.7778", 'Write `new["cost"].mean()` on the last line.'),
    wrong=[NOV + C2 + CLEAN.replace('    df["cost"] = c\n', '    df["cost"] = c.fillna(0)\n') + C3 + 'new = clean(jobs)\nnew["cost"].mean()']),
  task("Your turn: a function for money", "Write a small function called `money`. A column of text with £ signs goes in, and a column of numbers comes back. A value that is not a number becomes empty.\nThen use it: show the sum of `money(jobs[\"cost\"])` for October.",
    OCT + C2 + "def money(c):\n    # Your steps here\n    return c" + C3 + 'money(jobs["cost"]).sum()', OCT + C2 + 'def money(c):\n    c = c.str.replace("£", "")\n    c = pd.to_numeric(\n        c, errors="coerce"\n    )\n    return c' + C3 + 'money(jobs["cost"]).sum()', 'Inside the function: c = c.str.replace("£", ""), then c = pd.to_numeric(c, errors="coerce"). End with return c.',
    py("money turns “£3.50” into 3.5 and “2” into 2", 'money(__import__("pandas").Series(["£3.50", "2"])).tolist() == [3.5, 2.0]', "Take out the £, then use `pd.to_numeric`."), py("money makes “?” empty", 'money(__import__("pandas").Series(["£1", "?"])).isna().tolist() == [False, True]', 'Use `errors="coerce"` inside `pd.to_numeric`.'), py("The last line shows 314.0", NEAR % "314", 'Write `money(jobs["cost"]).sum()` on the last line.')),
  task("Spot the bug: the function gives nothing", "This function should give back a table with 17 rows. The code stops with an error in cell 3. Press **Run all**, read the yellow box and fix the function.",
    OCT + C2 + 'def one_each(df):\n    df = df.copy()\n    df = df.drop_duplicates(\n        subset="job"\n    )' + C3 + "new = one_each(jobs)\nnew.head(3)", OCT + C2 + 'def one_each(df):\n    df = df.copy()\n    df = df.drop_duplicates(\n        subset="job"\n    )\n    return df' + C3 + "new = one_each(jobs)\nnew.head(3)", "The function never sends its result back. Add the line return df at the end, with four spaces in front.",
    py("new has 17 rows", "len(new) == 17", "End the function with `return df`."), py("The last line shows the first 3 rows", FRAME + "len(_last) == 3", "Keep `new.head(3)` on the last line.")),
  db="jobs_oct.csv jobs_nov.csv"),

lesson("three-bad-exports", "Quiz and Project: Three Bad Exports", "Check what you know, then clean three files with one function and find the best station.",
  learn("Section 3 in a nutshell", """- **Missing values:** `isna()` finds them, `dropna()` leaves the rows out, and `fillna()` fills the gaps.
- **Text:** `.str.strip()`, `.str.lower()` and `.str.replace()` work on a whole column.
- **Types:** `pd.to_numeric()` makes numbers, and `astype()` changes the type of a column.
- **Dates:** `pd.to_datetime()` with a `format` makes real dates. `.dt` takes them apart.
- **Duplicates:** clean first, then use `drop_duplicates()`.
- **Function:** put the steps under one name, and check what comes out.
First answer six quiz questions. Then do the project."""),
  quiz("Which code counts the missing values in every column?", "df.isna().sum()", "df.dropna().sum()", "df.fillna(0)", "df.duplicated().sum()", why="isna asks the question for every value, and sum counts the True answers in each column."),
  quiz("Which code takes the spaces away at the start and the end of every name?", 'df["name"].str.strip()', 'df["name"].strip()', 'df["name"].str.lower()', 'df.strip("name")', why="A text tool on a whole column needs .str first. strip takes away the spaces at both ends."),
  quiz('What does errors="coerce" do with the text “ten”?', "It makes the value empty", "It turns it into 10", "It turns it into 0", "It stops with an error", why="pandas does not read number words. “ten” is not a number for it, so the value becomes NaN."),
  quiz('A file says 05/06/2026 for 5 June. Which code reads it correctly?', 'pd.to_datetime(day, format="%d/%m/%Y")', "pd.to_datetime(day)", 'pd.to_datetime(day, format="%m/%d/%Y")', "pd.to_numeric(day)", why="The day comes first in this file, so the format starts with %d. Without a format, pandas would guess 6 May."),
  quiz("Why do you clean the text before you look for duplicates?", "Rows that differ only in a space or a capital letter are not equal", "Clean text is shorter, so the code is faster", "drop_duplicates works only with small letters", "The dates must be text", why="pandas compares the exact text. Hidden duplicates show only when the text is the same."),
  tf("If your cleaning function runs without an error, the clean table is right.", False, "“free” became empty without an error. Always check the rows, the types and the missing values, and look at the raw data."),
  task("Three Bad Exports 1 of 7: look at the files (1 mark)", "Saltmarsh Bikes hires out helmets at three stations. A helmet costs £3 for half a day and £5 for a full day. The manager asks: **which station made the most money from helmets in October?**\nEach station sent its own file, and all three files have problems. Start with Castle, the file with the most rows.\n- Use `info` on the Castle table, `c`.\n- Which column has a gap? What is the type of the price?",
    THREE + C2 + "# Step 1", THREE + C2 + "c.info()", "The table of Castle is called c. Write c.info().",
    py("Lists the columns of the Castle file", '"134 entries" in _out and "133 non-null" in _out', "Write `c.info()`, with brackets."), project=True),
  task("Three Bad Exports 2 of 7: count the spellings (1 mark)", "Castle has 134 rows. One price is missing, and the prices are text. Now look at Harbour, the table `h`. There are only three sizes: small, medium and large. In how many ways does the file write them?\n- On the last line, count each spelling with `value_counts()`.",
    THREE + C2 + "# Step 2", THREE + C2 + 'h["size"].value_counts()', 'h["size"] takes out the column. Add .value_counts().',
    py("Shows the 15 spellings of Harbour", "len(_last) == 15 and int(_last.sum()) == 118", 'Write `h["size"].value_counts()` on the last line. Do not clean the text yet.'), project=True),
  task("Three Bad Exports 3 of 7: hires that come twice (1 mark)", "15 spellings for three sizes! Now back to Castle. Every hire has its own number, `hire_id`. How many rows in `c` have a hire number that was there **before**?\n- Show the number on the last line.",
    THREE + C2 + "# Step 3", THREE + C2 + 'again = c.duplicated(\n    subset="hire_id"\n)\nagain.sum()', 'again = c.duplicated(subset="hire_id"), then again.sum().',
    py("The last line shows 38", "int(_last) == 38", 'Compare only the hire number: `c.duplicated(subset="hire_id")`. Then use `sum()`.'), project=True, wrong=[THREE + C2 + "c.duplicated().sum()"]),
  task("Three Bad Exports 4 of 7: one function for all the files (3 marks)", """38 hires are in the Castle file twice. Two computer systems sent them, and each system writes in its own way. So `c.duplicated()` without subset finds 0.
Write a function called `clean`. It must do four jobs:
- `size`: no spaces at the ends, and small letters
- `price`: numbers. A value that is not a number becomes empty
- `day`: real dates. The day comes first, such as 03/10/2026
- each `hire_id` only once
Then test it on Castle in cell 3.""",
    THREE + C2 + "# Step 4\ndef clean(df):\n    df = df.copy()\n    # Your steps here\n\n    return df" + C3 + "new = clean(c)\nnew.info()", THREE + C2 + HELMET + C3 + "new = clean(c)\nnew.info()", 'Use the function of Lesson 6. Change problem to size and cost to price, and use drop_duplicates(subset="hire_id").',
    py("size has only small, medium and large (1 mark)", f'set(clean({H_})["size"]) == {{"small", "medium", "large"}}', "Use `.str.strip()` and `.str.lower()`, and save the result in `df[\"size\"]`."),
    py("price holds numbers, and day holds real dates in October (1 mark)", f'clean({H_})["price"].sum() == 446 and (clean({H_})["day"].dt.month == 10).all()', 'Take out the £, then use `pd.to_numeric` with `errors="coerce"`. For the dates, use `format="%d/%m/%Y"`.'),
    py("Each hire is there only once: 96 rows for Castle (1 mark)", f"len(clean({CA_})) == 96", 'Use `df.drop_duplicates(subset="hire_id")`, and end with `return df`.'), py("The raw table c did not change", f"c.equals({CA_})", "Start the function with `df = df.copy()`."), project=True,
    wrong=[THREE + C2 + HELMET.replace('(\n        subset="hire_id"\n    )', "()").replace('s.str.lower()', "s") + C3 + "new = clean(c)\nnew.info()"]),
  task("Three Bad Exports 5 of 7: hires and money (2 marks)", "Your function works: Castle has 96 real hires. The function is in cell 2 now, so you can use it for **all three** files.\n- For each file, print the number of hires and the sum of the prices.\n- Use the order Harbour, Castle, Beach.\n- A loop is short: `for df in [h, c, b]:`",
    THREE + C2 + HELMET + C3 + "# Step 5", THREE + C2 + HELMET + C3 + 'for df in [h, c, b]:\n    new = clean(df)\n    money = new["price"].sum()\n    print(len(new), money)', 'Inside the loop: new = clean(df), then print(len(new), new["price"].sum()).',
    py("Prints the number of hires: 118, 96 and 84 (1 mark)", 'all(x in _out for x in ("118", "96", "84"))', "Print `len(new)` for each clean table."), py("Prints the money: 446, 373 and 293 (1 mark)", 'all(x in _out for x in ("446", "373", "293"))', 'Print `new["price"].sum()` for each clean table.'), project=True),
  task("Three Bad Exports 6 of 7: what is missing? (1 mark)", "Harbour made £446, Castle £373 and Beach £293. But some prices are missing, so the real numbers are a little higher.\n- For each **clean** table, print how many prices are missing. Use the same order.",
    THREE + C2 + HELMET + C3 + "# Step 6", THREE + C2 + HELMET + C3 + 'for df in [h, c, b]:\n    new = clean(df)\n    gap = new["price"].isna()\n    print(gap.sum())', 'Inside the loop: gap = new["price"].isna(), then print(gap.sum()).',
    py("Prints 2, 1 and 7", '__import__("re").findall(r"\\d+", _out)[-3:] == ["2", "1", "7"]', "Print the sum of the mask for Harbour, Castle and Beach, in this order."), project=True),
  quiz("Three Bad Exports, step 7 of 7 (1 mark). Without cleaning, the prices in the Castle file add up to £511. Which sentence can you send to the manager?", "Harbour made the most, at least £446. Castle seemed to have £511, but 38 of its hires were in the file twice. In all, 10 prices are missing.",
    "Castle made the most, £511. Harbour was second, with £446.", "Harbour made the most, at least £446. Castle seemed to have £511, but 38 of its prices were missing.", "Ten prices are missing, so nobody can say which station made the most.",
    why="Even if every missing price is £5, Castle has £378 and Beach has £328. Harbour is still first with £446.", project=True),
  learn("Well done!", "You cleaned three bad files with one function, and you found the right answer. Without cleaning, you would have told the manager the wrong station! Add up your marks: the project has 10.\nLook at the sentence again. It says “at least”, and it says how many prices are missing. That makes it honest.\nIn Section 4, you put rows into groups, join two tables and change the shape of a table."),
  db="harbour.csv castle.csv beach.csv"),
]

C = lambda *w: [T[x] for x in w]
START = "Click **Try it** and press **Run all**. "
YOUR = "# Your code here"
notes = {"title": "Section 3 notes: Clean with pandas",
 "summary": "Step-by-step notes for Section 3: missing values, text with .str, data types, dates, duplicates and a cleaning function in pandas, with diagrams, examples, common mistakes and practice tasks.",
 "concepts": [
  concept("missing-values", "find-and-fill-missing-values", "Missing values", "Find the gaps first. Then decide: leave the row out, fill the gap with a word, or keep it and say so.", C("NaN", "isna", "dropna", "fillna"),
    ["Count the gaps in each column with `df.isna().sum()`.", "Look for a pattern. Do the gaps come from one place or one day?", "If the row is no help without the value, use `dropna` with `subset`.", "If you want to keep the row, use `fillna` with a clear text such as “not given”.", "Say in your report how many values were missing."], ["gaps-three-tools", "empty-is-not-zero"],
    ("two ways to deal with a gap", START + "Compare the two tables.", OCT + C2 + 'jobs.dropna(\n    subset=["cost"]\n).tail(9)' + C3 + 'p = jobs["problem"]\njobs["problem"] = p.fillna(\n    "not given"\n)\njobs.head(9)', ["Cell 2 leaves out job 111, which has no cost.", "Cell 3 keeps job 107 and says that its problem is not given."]),
    [('p.fillna("not given")', "The new column is not saved.", 'p = p.fillna("not given")'), ("cost.fillna(0)", "The mean gets too small. 0 is a real cost.", "cost.mean()"), ("jobs.dropna()", "Without subset, a gap in any column takes the row out.", 'jobs.dropna(\n    subset=["cost"]\n)')], REM[1],
    ("Easy", "Rows with a gap", "Show only the row of the notebook that has no `problem`.", OCT + C2 + YOUR, OCT + C2 + 'gap = jobs["problem"].isna()\njobs[gap]', ["Job 107 of bike 118.", "The mask chooses the rows, as in Section 2."]),
    ("Medium", "Gaps in percent", "What percentage of the trips has no minutes? The mean of a mask gives the part that is True.", TRIPS + C2 + YOUR, TRIPS + C2 + 'gap = trips["minutes"].isna()\ngap.mean() * 100', ["0.5 percent: 500 of 100,000 trips.", "True counts as 1 and False as 0, so the mean is the part of the rows that is True."]), db="jobs_oct.csv trips.csv.gz"),
  concept("clean-text", "clean-text-with-str", "Clean text", "Write **.str** to use a text tool on a whole column. Count the different values before and after.", C(".str", "str.strip", "str.lower", "str.replace"),
    ["Count the spellings with `value_counts()` or `nunique()`.", "Take the spaces away with `.str.strip()`.", "Make all the letters small with `.str.lower()`.", "Change or take out pieces with `.str.replace()`.", "Save the column in the table, and count again."], ["strip-and-lower"],
    ("from 12 spellings to 5", START + "Then take away the line with strip and run it again.", OCT + C2 + 'p = jobs["problem"]\nprint(p.nunique())\np = p.str.strip()\np = p.str.lower()\nprint(p.nunique())\njobs["problem"] = p', ["Before: 12 different texts. After: 5.", "Without strip, more than 5 are left, because the spaces still make a difference."]),
    [("p.strip()", "p is a column, not one text.", "p.str.strip()"), ("p.str.lower", "Without brackets, the tool does not do its job.", "p.str.lower()"), ('c.replace("£", "")', "Without .str, pandas changes only values that are exactly “£”.", 'c.str.replace("£", "")')], REM[2],
    ("Easy", "In capitals", "Show the column `problem` in capital letters, without spaces at the ends.", OCT + C2 + YOUR, OCT + C2 + 'p = jobs["problem"]\np = p.str.strip()\np.str.upper()', ["Row 11 says CHAIN now, without the space.", "The missing value in row 7 stays NaN."]),
    ("Medium", "Find a word", "How many jobs are about a tyre? `.str.contains(\"tyre\")` gives True if the word is in the text. Make the letters small first.", OCT + C2 + YOUR, OCT + C2 + 'p = jobs["problem"]\np = p.str.lower()\np.str.contains("tyre").sum()', ["10 rows. The duplicates are still in this table.", "You do not need strip here, because contains looks inside the text."]), db="jobs_oct.csv"),
  concept("types", "change-data-types", "Change the type", "**to_numeric** makes numbers from text. **astype** changes the type of a column that has no problems.", C("astype", "to_numeric", 'errors="coerce"'),
    ["Check the types with `df.dtypes`.", "Take out signs such as £, % or a space.", "Use `pd.to_numeric`. If it stops, read which value is the problem.", 'If this value really means “not known”, use `errors="coerce"`.', "Count the gaps, and look at the raw values that you lost."], ["text-or-number-sum", "pound-sign-first"],
    ("from text to a total", START + "Then take away the line with replace and look at the numbers again.", OCT + C2 + NUM + "\nprint(n.isna().sum())\nn.sum()", ["2 costs are missing and the total is 314.0.", "Without replace, 18 costs are missing and the total is only 30.5."]),
    [("cost.sum()", "If cost is text, sum joins the texts.", "pd.to_numeric(cost).sum()"), ("n.astype(int)", "This stops if a value is missing.", "n.dropna().astype(int)"), ("n.fillna(0)", "A cost that nobody knows is not 0.", "n.isna().sum()")], REM[3],
    ("Easy", "Decimals to whole numbers", "Turn this column into whole numbers with `astype(int)`. What happens to 2.9?", PD + "s = pd.Series([1.2, 2.9])", PD + "s = pd.Series([1.2, 2.9])\ns.astype(int)", ["2.9 becomes 2. astype(int) cuts off the decimals. It does not round.", "To round first, write `s.round().astype(int)`."]),
    ("Medium", "Percent signs", "Turn this column into numbers and show the mean.", PD + 's = pd.Series(\n    ["20%", "35%", "n/a"]\n)', PD + 's = pd.Series(\n    ["20%", "35%", "n/a"]\n)\ns = s.str.replace("%", "")\nn = pd.to_numeric(\n    s, errors="coerce"\n)\nn.mean()', ["27.5: the mean of 20 and 35.", "“n/a” means “not available”, so it is right to make it empty."]), db="jobs_oct.csv"),
  concept("dates", "work-with-dates", "Dates", "Turn text into real dates with **to_datetime**, and always say the order. Then **.dt** gives you the parts.", C("to_datetime", "format", ".dt"),
    ["Look at some dates. Which part goes above 12? That is the day.", "Write the format with `%d`, `%m` and `%Y`, and the same signs as in the text.", "Check the first and the last date with `min()` and `max()`.", "Take the parts with `.dt.year`, `.dt.month` or `.dt.day_name()`.", "Before you compare months, check how often each month is in the data."], ["day-or-month-first", "date-parts"],
    ("real dates for the notebook", START + "Then take away the line with format and read the yellow box.", OCT + C2 + FMT + "\nprint(d.min())\nprint(d.max())" + C3 + "d.dt.day_name()", ["The first job is from 3 October and the last from 27 October. That fits.", "`print` also shows the time, 00:00:00, because a pandas date always has one."]),
    [('format="%d/%m/%y"', "Small y is a year with two digits, such as 26.", 'format="%d/%m/%Y"'), ("d.dt.month()", "month is a part of the date, so it has no brackets.", "d.dt.month"), ('jobs["day"].dt.month', "The column is still text. Change it first.", "d.dt.month")], REM[4],
    ("Easy", "Trips in each year", "How many trips are there in each year?", TRIPS + C2 + TD, TRIPS + C2 + TD + "\nd.dt.year.value_counts()", ["51,500 in 2025 and 48,500 in 2026.", "Is that fair? No: 2026 has only 11 months in this file."]),
    ("Medium", "Days between two dates", "How many days are there from 3 October 2026 to 25 December 2026? Take one date away from the other and use `.days`.", PD + 'a = "2026-10-03"\nb = "2026-12-25"', PD + 'a = "2026-10-03"\nb = "2026-12-25"\na = pd.to_datetime(a)\nb = pd.to_datetime(b)\n(b - a).days', ["83 days.", "With text, `b - a` stops with an error."]),
    ("Challenge", "Weekend trips", "How many trips are on a **Saturday or Sunday**? `.isin([...])` gives True if a value is in your list.", TRIPS + C2 + TD, TRIPS + C2 + TD + '\nday = d.dt.day_name()\nend = ["Saturday", "Sunday"]\nday.isin(end).sum()', ["25,575 trips: 12,927 on Saturdays and 12,648 on Sundays.", "isin is shorter than two masks with `|`."]), db="jobs_oct.csv trips.csv.gz"),
  concept("duplicates", "drop-duplicates", "Duplicates", "Clean the text first. Then find the rows that repeat, look at them, and keep only the first.", C("duplicated", "drop_duplicates"),
    ["Clean the text, so that equal rows are really equal.", "Count the duplicates with `duplicated().sum()`.", "Look at them before you take them out.", "If every record has an ID, compare the ID with `subset`.", "Use `drop_duplicates()`, and count the rows before and after."], ["hidden-duplicate", "same-or-not"],
    ("all the rows of a duplicate", START + "With `keep=False`, every row of the group gets True, also the first one.", OCT + C2 + 'both = jobs.duplicated(\n    subset="job", keep=False\n)\njobs[both]', ["Six rows: jobs 105, 110 and 115, two rows each.", "Side by side, you can see the difference: a space or a small letter."]),
    [("jobs.drop_duplicates()\nlen(jobs)", "The new table is not saved.", "one = jobs.drop_duplicates()\nlen(one)"), ('subset="bike_id"', "One bike can have many jobs.", 'subset="job"'), ("drop first, clean later", "The hidden duplicates stay.", "clean first, drop later")], REM[5],
    ("Easy", "Keep the last", "Sometimes the later row is the better one. Keep the **last** row of each job with `keep=\"last\"`, and show the table.", OCT + C2 + YOUR, OCT + C2 + 'jobs.drop_duplicates(\n    subset="job", keep="last"\n)', ["17 rows. Row 11 stays and row 10 is gone."]),
    ("Medium", "How many bikes?", "How many **different** bikes are in the October notebook? Use drop_duplicates or nunique.", OCT + C2 + YOUR, OCT + C2 + 'jobs["bike_id"].nunique()', ["13 bikes. Bikes 12, 33, 87 and 140 had two jobs.", "`len(jobs.drop_duplicates(subset=\"bike_id\"))` gives the same number."]), db="jobs_oct.csv"),
  concept("cleaning-function", "turn-your-steps-into-a-function", "A cleaning function", "Put the steps under one name. Then every new file needs only one line, and every file gets the same steps.", C("Cleaning function"),
    ["Write the steps in normal cells first, and check each one.", "Put them under `def clean(df):`, with four spaces in front of each line.", "Start with `df = df.copy()`, and end with `return df`.", "Test it: rows, types and missing values.", "With a new file, look at the raw values that became empty."], ["cleaning-function"],
    ("one function, two months", START + "The loop runs the same function on both files.", '# Cell 1\nimport pandas as pd\nf = "jobs_%s.csv"\na = pd.read_csv(f % "oct")\nb = pd.read_csv(f % "nov")\n' + C2 + CLEAN + C3 + "for t in [a, b]:\n    new = clean(t)\n    print(len(t), len(new))\n    print(new[\"cost\"].sum())", ["October: 20 rows become 17, and the total is 273.5.", "November: 12 rows become 10, and the total is 160.0."]),
    [("def clean(df)", "The colon is missing.", "def clean(df):"), ("clean(jobs)\njobs", "The function gives back a new table. jobs is still raw.", "new = clean(jobs)\nnew"), ("print(df)", "print only shows the table. return gives it back.", "return df")], REM[6],
    ("Easy", "A function for names", "Write a function `tidy` that takes the spaces away and gives every word a capital letter with `.str.title()`. Test it on this column.", '# Cell 1\nimport pandas as pd\ns = pd.Series(\n    [" harbour", "PARK "]\n)\n\n# Cell 2\n' + YOUR, '# Cell 1\nimport pandas as pd\ns = pd.Series(\n    [" harbour", "PARK "]\n)\n\n# Cell 2\ndef tidy(p):\n    p = p.str.strip()\n    return p.str.title()\n\ntidy(s)', ["Harbour and Park.", "You can write a tool on the same line as return."]),
    ("Medium", "Before and after", "Write a function `check` that prints two numbers for a table: the number of rows, and the number of missing values in the **whole** table. `df.isna().sum().sum()` adds up all the columns.", OCT + C2 + YOUR, OCT + C2 + "def check(df):\n    print(len(df))\n    gaps = df.isna().sum()\n    print(gaps.sum())\n\ncheck(jobs)", ["20 rows and 2 missing values.", "This function only prints, so it needs no return."]),
    ("Challenge", "Which problem costs most?", "Clean the October notebook with the function. Then show the three most expensive jobs, with the highest cost first.", OCT + C2 + CLEAN + C3 + YOUR, OCT + C2 + CLEAN + C3 + 'new = clean(jobs)\ntop = new.sort_values(\n    "cost", ascending=False\n)\ntop.head(3)', ["A wheel for 55.0, brakes for 26.5 and brakes for 25.0.", "With text, the order would be wrong: “9.00” would come before “55.00”."]), db="jobs_oct.csv jobs_nov.csv"),
 ]}

if __name__ == "__main__":
    finish(3, lessons, notes)
