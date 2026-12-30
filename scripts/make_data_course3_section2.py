"""Data Analysis Advanced, Section 2 Look, Select and Sort: content/data-course-3/section-2.json and notes-2.json. Run: python3 scripts/make_data_course3_section2.py
Key word cards, Remember boxes and the project "The Repair Workshop" were approved by Mark on 30 Dec 2026 (claude/data-analysis-advanced-section2-proposal.md)."""
from data_course3_lib import card, concept, finish, gaps, has, learn, lesson, py, quiz, task, tf

T = {c["word"]: c for c in (
    card("info", "Lists the columns, how many values are filled in, and the type of each column.", "trips.info()", "info"),
    card("describe", "Shows the mean, the median, the smallest and the biggest value of each number column.", "trips.describe()", "describe"),
    card("dtype", "The type of the values in a column.", "int64 is whole numbers, float64 is decimals, str is text", "int64"),
    card("Column list", "The names of the columns you want, in a second pair of square brackets. You get a smaller table.", 'df[["name", "bikes"]]', '["name", "bikes"]'),
    card("drop", "Gives you the table without the columns you name.", 'df.drop(columns="area")', "drop"),
    card("loc", "Chooses rows by label or with a mask. You can choose columns at the same time.", 'df.loc[big, "name"]', "loc"),
    card("iloc", "Chooses rows by position. The first position is 0.", "df.iloc[0]", "iloc"),
    card("& and |", "Join two masks. With `&`, both must be true. With `|`, at least one must be true.", "df[(a > 20) & (a < 35)]", "&"),
    card("sort_values", "Puts the rows in order by one column, smallest first.", 'df.sort_values("bikes")', "sort_values"),
    card("ascending=False", "Turns the order round, so the biggest comes first.", "ascending=False"),
    card("rank", "Gives each value its place. 1 is the smallest, unless you add ascending=False.", 'df["bikes"].rank()', "rank"),
    card("New column", "A column that you work out from other columns.", 'df["hours"] = df["min"] / 60', 'df["hours"]'),
    card("np.where", "Chooses one of two values for each row, like IF in Excel.", 'np.where(big, "Big", "Small")', "np.where"),
    card("copy", "Makes a second table. A change in one does not touch the other.", "new = df.copy()", "copy"),
)}
REM = {
    1: ["Start every new table with head, info and describe.", "If info shows fewer values than rows, some values are missing.", "The mean of an ID number means nothing."],
    2: ["One pair of brackets gives a Series. Two pairs give a table.", "The columns come in the order of your list.", "drop does not change the old table. Save the result under a name."],
    3: ["In loc, rows come first and columns second.", "`loc[0:2]` gives three rows, but `iloc[0:2]` gives two.", "Put round brackets around each test when you use `&` or `|`."],
    4: ["Sorting gives a new table. The old one keeps its order.", "The labels move with their rows, so `iloc[0]` is the top row after a sort. `loc[0]` is not always the top row.", "Empty values go to the end, in both directions."],
    5: ["A new column is in your table, not in the file.", "To change some rows, use loc with a mask.", "An empty value fails a test such as > 60, so np.where gives it the second value."],
}
PD = "import pandas as pd\n"
OPEN = '# Cell 1\nimport pandas as pd\nfile = "%s.csv"\n%s = pd.read_csv(file)\n'
TRIPS, ST, JOBS = OPEN % ("trips", "trips"), OPEN % ("stations", "df"), OPEN % ("repairs", "jobs")
NST, NTRIPS = (x.replace(PD, PD + "import numpy as np\n") for x in (ST, TRIPS))
C2, C3 = "\n# Cell 2\n", "\n\n# Cell 3\n"
READ = '__import__("pandas").read_csv'   # the checks open the file themselves, so the learner may use any names
S_, T_, J_ = (READ + f'("{f}.csv")' for f in ("stations", "trips", "repairs"))
FRAME = 'type(_last).__name__ == "DataFrame" and '
LONGEST = 'top = trips.sort_values(\n    "minutes", ascending=False\n)\n'
COST = '(_last["cost"] if _last.ndim == 2 else _last)'

lessons = [
lesson("head-info-describe", "head, info and describe", "Get to know a new table in one minute, before you trust any answer from it.",
  learn("Look before you ask", """Someone sends you a file. You did not make it, so you do not know what is in it. Are there empty cells? Is each number really a number?
Good analysts look first, in three ways: `head()`, `info()` and `describe()`. You already know `head()`. It shows the first five rows. `tail()` shows the last five.""", image="look-first",
    code=TRIPS + C2 + "trips.head()" + C3 + "trips.tail(3)", after=["Click **Try it**, then press **Run all**.", "The trips start on 1 January 2025. Each row is one trip.", "Cell 3 shows the last three rows. The number in the brackets says how many you want."],
    cheat=[("trips.tail(3)", "Shows the last 3 rows. tail() shows 5.")]),
  learn("What is in each column?", """The first rows look fine. But there are 100,000 of them, and you cannot read them all. Ask pandas for a list of the columns.
@
“Non-null” means filled in. Compare this number with the number of rows.""", [T["info"]],
    code=TRIPS + C2 + "trips.info()", after=["Click **Try it**, then press **Run all**.", "The line RangeIndex says that there are 100,000 rows.", "Five columns are full. The column `minutes` has only 99,500 values, so **500 trips have no minutes**.", "You did not see this in the first rows. In Section 3, you learn what to do with empty values."],
    cheat=[("trips.info()", "Lists the columns, the filled-in values and the types.")]),
  quiz("info() says that a table has 1,500 rows. The column cost is “1480 non-null”. What does this tell you?", "20 costs are missing", "20 costs are zero", "1,480 costs are missing", "The table has 1,480 rows", why="1,500 rows minus 1,480 filled-in values leaves 20 empty ones. A zero is a value, so it would count as filled in."),
  learn("Each column has a type", """The last column of `info()` is the type. pandas calls it the **dtype**, short for data type.
@
The type decides what you can do. You can add up numbers, but you cannot add up text.""", [T["dtype"]],
    code=TRIPS + C2 + "trips.dtypes", after=["Click **Try it**, then press **Run all**. `dtypes` shows only the types. It has no brackets.", "`trip_date` is text here (str). To pandas, it is not a real date yet.", "The minutes are whole numbers in the file. They are float64 because of the empty values: a normal whole-number column cannot hold an empty value."],
    cheat=[("trips.dtypes", "Shows the type of each column. No brackets.")]),
  quiz("The column price has the type str. What is the problem?", "The prices are text, so you cannot do maths with them", "The prices are too big", "The prices are missing", "The prices are in the wrong order", why="str is text. This often happens when a file has values such as “12 euros”. You learn to fix it in Section 3."),
  learn("A summary of the numbers", """How long is a normal trip? How long is the longest? One word answers these questions for every column of numbers.
@
You know these numbers from Data Analysis Intermediate. The row **50%** is the median. **std** is the standard deviation, and **25%** and **75%** are the quartiles.""", [T["describe"]],
    code=TRIPS + C2 + "trips.describe()", after=["Click **Try it**, then press **Run all**. Look at the column `minutes`.", "The mean is about 25.5 minutes and the median is 19. A few very long trips pull the mean up.", "The longest trip took 1,433 minutes. That is almost 24 hours! Is it a mistake, or did something happen?", "The mean of `bike_id` is about 122.6. This number is useless. A bike’s number is only its name."],
    cheat=[("trips.describe()", "Shows count, mean, min, median and max.")], remember=REM[1]),
  quiz("Which row of describe() shows the median?", "50%", "mean", "std", "count", why="Half of the values are below the median and half are above it, so it is the 50% row."),
  tf("If a table has columns of text and columns of numbers, describe() shows the mean of the text columns too.", False, "Text has no mean. In a table like this, describe() uses only the columns of numbers."),
  gaps("First look at the types and the missing values. Then get the mean and the median.", "trips.[[info]]()\ntrips.[[describe]]()", ["shape", "head", "mean"], "info lists the columns with their types and filled-in values. describe works out the numbers.")
    | {"code": [*TRIPS.strip("\n").split("\n"), "", "# Cell 2", "trips.[[info]]()", "", "# Cell 3", "trips.[[describe]]()"]},
  task("Your turn: a table you do not know", "The company has a table of its stations, **stations.csv**. Get to know it.\n- Cell 2: show the columns and their types with `info`.\n- Cell 3: show the summary of the numbers with `describe`.",
    ST + "\n# Cell 2\n# Columns and types\n\n# Cell 3\n# Summary", ST + C2 + "df.info()" + C3 + "df.describe()", "df.info() goes in cell 2, and df.describe() goes in cell 3.",
    py("Lists the columns with their types", '"11 non-null" in _out and "Dtype" in _out', "Write `df.info()` in cell 2."),
    py("The last cell shows the summary", FRAME + '"50%" in _last.index and _last["bikes"]["max"] == 40', "Write `df.describe()` on the last line of cell 3.")),
  task("Your turn: only the minutes", "The manager does not need the mean of the bike numbers. Show the summary of **one column**, `minutes`.",
    TRIPS + C2 + "trips.describe()", TRIPS + C2 + 'trips["minutes"].describe()', 'First take out the column: trips["minutes"]. Then add .describe().',
    py("Shows the summary of the minutes only", '_last.ndim == 1 and _last["50%"] == 19 and _last["max"] == 1433', 'Take out the column first: `trips["minutes"].describe()`.')),
  task("Spot the bug: a strange answer", "This page should list the columns and their types. It runs without an error, but the answer starts with “bound method”. Press **Run all** to see it. Then fix cell 2.",
    ST + C2 + "df.info", ST + C2 + "df.info()", "info does a job, so it needs brackets at the end: df.info().",
    py("Lists the columns with their types", '"11 non-null" in _out', "Without brackets, Python shows you what info **is**. With brackets, info does its job: `df.info()`.")),
  db="trips.csv.gz stations.csv"),

lesson("choose-columns", "Choose Columns", "Keep the columns you need and leave out the rest.",
  learn("One column or a smaller table", """A big table is hard to read. Most questions need only two or three columns.
You know how to take out one column: `df["bikes"]` gives a Series. For more than one column, you write a **list** of names inside the square brackets.
@
So there are two pairs of brackets. The outside pair means “choose from the table”. The inside pair is a normal Python list.""", [T["Column list"]], image="choose-columns",
    code=ST + C2 + 'df["bikes"]' + C3 + 'df[["name", "bikes"]]', after=["Click **Try it**, then press **Run all**.", "Cell 2 shows one Series. The line under it says only “11 rows”.", "Cell 3 shows a table with 11 rows and 2 columns."],
    cheat=[('df[["name", "bikes"]]', "Keeps these columns, as a table.")]),
  quiz('What does df[["bikes"]] give you, with two pairs of brackets and one name?', "A table with one column", "A Series", "An error", "The number of bikes", why="Two pairs of brackets always give a table, even if the list has only one name."),
  learn("Your list, your order", """The columns come in the order of **your** list, not in the order of the file. You can also give the list a name. This keeps your lines short.""",
    code=TRIPS + C2 + 'want = ["station", "minutes"]\ntrips[want]' + C3 + "trips.shape", after=["Click **Try it**, then press **Run all**.", "Cell 2 shows 100,000 rows and 2 columns. You leave out columns, not rows.", "Cell 3 shows that `trips` still has 6 columns. Choosing does not delete anything.", "Change the order of the two names in `want` and run it again."],
    cheat=[('want = ["station", "minutes"]', "A list of names. Use it with trips[want].")]),
  quiz('Which column comes first in df[["area", "name"]]?', "area", "name", "The first column of the file", "It is different each time", why="The columns come in the order of your list."),
  learn("Leave a column out", """What if you want everything **except** one column? Then a list of all the others is a lot of typing. Use **drop**.
@
For more than one column, give drop a list.""", [T["drop"]],
    code=ST + C2 + 'df.drop(columns="area")' + C3 + 'out = ["area", "opened"]\nsmall = df.drop(columns=out)\nsmall' + "\n\n# Cell 4\ndf.shape", after=["Click **Try it**, then press **Run all**.", "Cell 2 shows the table without `area`.", "Cell 3 leaves out two columns and saves the new table as `small`.", "Cell 4 shows that `df` still has all 5 columns."],
    cheat=[('df.drop(columns="area")', "Gives the table without this column.")], remember=REM[2]),
  tf('You run df.drop(columns="area"). After that, df has no column area.', False, "drop gives you a new table and leaves df as it is. To keep the result, give it a name: small = df.drop(columns=\"area\")."),
  quiz("A table has 40 columns. You need all of them except notes. What is the shortest way?", 'df.drop(columns="notes")', "Write a list of 39 names", 'df["notes"]', "Delete the column in the file", why="drop needs only the name of the column that you do not want. Your raw file should stay as it is."),
  gaps("Leave out the opening date and check the size of the new table.", ST + C2 + 'small = df.[[drop]](\n    [[columns]]="opened"\n)\nsmall.[[shape]]', ["remove", "rows", "info"], "drop leaves out the column that you name after columns=. The new table has 11 rows and 4 columns."),
  task("Your turn: when and how long?", "Someone wants to study the dates and the minutes of the trips. Make a table called `small` with only the columns `trip_date` and `minutes`, in this order. Show it.",
    TRIPS + C2 + "# Your code here", TRIPS + C2 + 'want = [\n    "trip_date", "minutes"\n]\nsmall = trips[want]\nsmall', 'want = ["trip_date", "minutes"], then small = trips[want], then small on the last line.',
    py("small has the columns trip_date and minutes, in this order", 'list(small.columns) == ["trip_date", "minutes"]', 'Write a list with the two names: `["trip_date", "minutes"]`.'),
    py("small still has all 100,000 trips", "len(small) == 100000", "Choose columns only. Keep all the rows."), py("The last line shows small", FRAME + "_last.equals(small)", "Write `small` alone on the last line.")),
  task("Your turn: without the ID numbers", "ID numbers are not useful in a report. Make a table called `clean` from `trips`, **without** the columns `trip_id` and `bike_id`. Show it.",
    TRIPS + C2 + "# Your code here", TRIPS + C2 + 'out = ["trip_id", "bike_id"]\nclean = trips.drop(\n    columns=out\n)\nclean', 'out = ["trip_id", "bike_id"], then clean = trips.drop(columns=out).',
    py("clean has the other four columns", 'list(clean.columns) == ["station", "rider", "trip_date", "minutes"]', "Give drop a list with both names: `trips.drop(columns=out)`."), py("The last line shows clean", FRAME + "_last.equals(clean)", "Write `clean` alone on the last line."),
    py("trips still has all its columns", "trips.shape == (100000, 6)", "Save the result as `clean`, and leave `trips` as it is.")),
  task("Spot the bug: count the brackets", "This code should show the name and the bikes of each station, but it stops with an error. Press **Run all**, read the yellow box and fix cell 2.",
    ST + C2 + 'df["name", "bikes"]', ST + C2 + 'df[["name", "bikes"]]', 'Two columns need a list, and a list has its own square brackets: df[["name", "bikes"]].',
    py("Shows a table with name and bikes", FRAME + 'list(_last.columns) == ["name", "bikes"] and len(_last) == 11', 'Use two pairs of square brackets: `df[["name", "bikes"]]`.')),
  db="stations.csv trips.csv.gz"),

lesson("choose-rows-with-loc", "Choose Rows with loc", "Choose rows and columns in one step, and join two questions.",
  learn("Rows and columns in one step", """You know masks. `df[big]` keeps the whole rows where the mask is True. Often you need less: only the **names** of the big stations.
@
Inside the brackets, the rows come first. Then there is a comma, and then the columns.""", [T["loc"]], image="loc-rows-columns",
    code=ST + C2 + 'big = df["bikes"] > 25\ndf.loc[big, "name"]' + C3 + 'want = ["name", "bikes"]\ndf.loc[big, want]', after=["Click **Try it**, then press **Run all**.", "Four stations have more than 25 bikes: Harbour, University, Station Road and Beach.", "One column name gives a Series. A list of names gives a table, as in the last lesson."],
    cheat=[('df.loc[big, "name"]', "Rows where big is True, and only the column name.")]),
  quiz("You want the areas of the stations in the mask big. Which code is right?", 'df.loc[big, "area"]', 'df.loc["area", big]', 'df["area", big]', 'df.loc(big, "area")', why="loc has square brackets. The rows come first and the columns second."),
  learn("Label or position?", """You can also choose rows without a mask. `loc` looks for the **label** of a row, the number on the left. **iloc** counts the **position**, from 0. The i stands for “integer”, a whole number.
@
In a new table, labels and positions are the same. But there is one trap. With a colon, `loc` **includes** the last label. `iloc` **stops before** the last position, like a Python list.""", [T["iloc"]], image="loc-or-iloc",
    code=ST + C2 + "df.iloc[0]" + C3 + "df.loc[0:2]\n\n# Cell 4\ndf.iloc[0:2]", after=["Click **Try it**, then press **Run all**.", "Cell 2 shows the first row, Harbour, from top to bottom.", "Cell 3 gives three rows, with the labels 0, 1 and 2.", "Cell 4 gives only two rows, at the positions 0 and 1."],
    cheat=[("df.iloc[0]", "The row at the first position."), ("df.loc[0:2]", "The rows with the labels 0, 1 and 2."), ("df.iloc[0:2]", "The rows at the positions 0 and 1.")]),
  quiz("Predict: how many rows will this code show? Choose, then run it to check.", "3", "4", "2", "11", why="iloc stops before position 4, so you get the positions 1, 2 and 3: Castle, Market and Park.", code=ST + "df.iloc[1:4]"),
  learn("Two questions at once", """Which stations are in the suburbs **and** have more than 20 bikes? That is two questions, so you need two masks. Then you join them.
@
The sign `|` is called a pipe. You often find it near the Enter key or the left Shift key. On a phone, look on the second page of symbols.""", [T["& and |"]], image="two-masks",
    code=ST + C2 + 'sub = df["area"] == "Suburb"\nbig = df["bikes"] > 20\ndf.loc[sub & big, "name"]' + C3 + 'df.loc[sub | big, "name"]', after=["Click **Try it**, then press **Run all**.", "Cell 2: only University and Lighthouse pass **both** tests.", "Cell 3: nine stations pass **at least one** of the tests.", "`&` gives you fewer rows or the same number. `|` gives you more or the same number."],
    cheat=[("sub & big", "True where both masks are True."), ("sub | big", "True where at least one mask is True.")]),
  learn("Brackets around each test", """You can also write both tests on one line. Then each test needs its own **round brackets**. Without them, Python works out the `&` first, before it compares anything, and stops with an error.
The words `and` and `or` do not work with masks. They want one True or False, not a whole column.""",
    code=ST + C2 + 'a = df["bikes"]\ndf[(a > 20) & (a < 35)]', after=["Click **Try it**, then press **Run all**.", "Four stations have between 21 and 34 bikes.", "Take the round brackets away and run it again. Read the yellow box, then put them back."],
    cheat=[("(a > 20) & (a < 35)", "Two tests on one line, each in round brackets.")], remember=REM[3]),
  tf("You join two masks with |. A row that passes both tests stays in the table.", True, "With |, at least one test must be true. If both are true, that is fine too."),
  learn("Who makes the long trips?", """Now use it on the big file. There are 5,076 trips of more than 60 minutes. Are they by members or by visitors?""",
    code=TRIPS + C2 + 'long = trips["minutes"] > 60\nwho = trips["rider"]\nv = who == "Visitor"\nprint((long & v).sum())\nprint((long & ~v).sum())', after=["Click **Try it**, then press **Run all**.", "5,065 of the long trips are by visitors, and only 11 are by members.", "The sign `~` means “not”. It turns every True into False and every False into True, so `~v` means “not a visitor”."],
    cheat=[("~v", "Not: turns True into False, and False into True.")]),
  gaps("Show the names of the small stations in the centre.", ST + C2 + 'mid = df["area"] == "Centre"\nlow = df["bikes"] [[<]] 25\ndf.[[loc]][mid [[&]] low, "[[name]]"]', ["iloc", "|", ">", "row"], "Both tests must be true, so you need &. Castle and Museum pass both tests."),
  task("Your turn: suburb stations with few bikes", "Which stations in the **Suburb** have **fewer than 15** bikes? Show the columns `name` and `bikes` of these stations.\n- Make two masks and join them.\n- Use `loc` to choose the rows and the columns.",
    ST + C2 + 'sub = df["area"] == "Suburb"', ST + C2 + 'sub = df["area"] == "Suburb"\nlow = df["bikes"] < 15\nwant = ["name", "bikes"]\ndf.loc[sub & low, want]', 'low = df["bikes"] < 15 is the second mask. Then df.loc[sub & low, ["name", "bikes"]].',
    py("Shows the rows of Park and Northgate", 'sorted(_last["name"]) == ["Northgate", "Park"]', "Fewer than 15 means `< 15`. Join the masks with `&`."), py("Shows only the columns name and bikes", FRAME + 'sorted(_last.columns) == ["bikes", "name"]', 'Put a list after the comma: `["name", "bikes"]`.'),
    wrong=[ST + C2 + 'sub = df["area"] == "Suburb"\nlow = df["bikes"] <= 15\ndf.loc[sub & low, ["name", "bikes"]]']),
  task("Your turn: the trips that never end", "Some trips took more than **1,200 minutes**. That is 20 hours! Where did they start?\n- Show the columns `station`, `trip_date` and `minutes` of these trips.\n- Look at the stations and the dates. What do you notice?",
    TRIPS + C2 + 'want = [\n    "station", "trip_date",\n    "minutes"\n]', TRIPS + C2 + 'want = [\n    "station", "trip_date",\n    "minutes"\n]\nlong = trips["minutes"] > 1200\ntrips.loc[long, want]', 'long = trips["minutes"] > 1200 makes the mask. Then trips.loc[long, want].',
    py("Shows the 14 trips of more than 1,200 minutes", FRAME + 'len(_last) == 14 and _last["minutes"].min() > 1200', 'Make the mask `trips["minutes"] > 1200` and put it first in `loc`.'), py("Shows only the three columns", 'sorted(_last.columns) == ["minutes", "station", "trip_date"]', "Put `want` after the comma: `trips.loc[long, want]`.")),
  quiz("What do the 14 very long trips have in common?", "All of them are from Market, in July 2026", "All of them are by visitors", "All of them are on the same day", "All of them are with the same bike", why="This is a clue, not an answer yet. A broken lock at one station could make trips look very long. You look for the reason in Section 5."),
  task("Spot the bug: the missing brackets", "This code should show the stations with more than 20 and fewer than 35 bikes. It stops with an error. Press **Run all**, read the yellow box and fix cell 2.",
    ST + C2 + 'a = df["bikes"]\ndf[a > 20 & a < 35]', ST + C2 + 'a = df["bikes"]\ndf[(a > 20) & (a < 35)]', "Put round brackets around each test: (a > 20) & (a < 35).",
    py("Shows the four stations", 'sorted(_last["name"]) == ["Beach", "Lighthouse", "Market", "University"]', "Each test needs its own round brackets: `(a > 20) & (a < 35)`.")),
  db="stations.csv trips.csv.gz"),

lesson("sort-and-rank", "Sort and Rank", "Put rows in order, find the top five, and give each value its place.",
  learn("Put the rows in order", """Which station has the fewest bikes? In a table with 11 rows you can look for it. In a big table, you sort.
@
Look at the labels on the left after the sort. They are not 0, 1, 2 any more. Each row keeps its own label and takes it to its new place.""", [T["sort_values"]], image="sort-keeps-labels",
    code=ST + C2 + 'df.sort_values("bikes")' + C3 + "df.head(3)", after=["Click **Try it**, then press **Run all**.", "Northgate has the fewest bikes, 10. Its label is still 10 too, because it was the last row of the file.", "Cell 3 shows that `df` did not change. Harbour is still at the top."],
    cheat=[('df.sort_values("bikes")', "Sorts by this column, smallest first.")]),
  tf('After df.sort_values("bikes"), the table df is in a new order.', False, 'Sorting gives a new table. To keep it, save it under a name: low = df.sort_values("bikes").'),
  learn("The biggest first", """For a “top three”, you want the biggest values first. In everyday English, “ascending” means going up. So switch it off.
@
Then `head(3)` gives you the top three.""", [T["ascending=False"]],
    code=ST + C2 + 'top = df.sort_values(\n    "bikes", ascending=False\n)\ntop.head(3)', after=["Click **Try it**, then press **Run all**.", "Harbour has 40 bikes, Station Road has 35 and University has 30.", "The long line is split into three. Inside round brackets, Python lets you start a new line."],
    cheat=[("ascending=False", "Inside sort_values: biggest first."), ("top.head(3)", "After the sort: the top three rows.")]),
  learn("The top row is iloc[0]", """After a sort, labels and positions are **different**. Now you see why pandas has both `loc` and `iloc`.
- `iloc[0]` is the row at the top.
- `loc[0]` is the row with the label 0, wherever it is now.""",
    code=ST + '\n# Cell 2\nlow = df.sort_values("bikes")\nlow.iloc[0]' + C3 + "low.loc[0]", after=["Click **Try it**, then press **Run all**.", "Cell 2 shows Northgate, the station with the fewest bikes. It is at the top.", "Cell 3 shows Harbour. It has the label 0, but it is at the bottom of the sorted table."],
    cheat=[("low.iloc[0]", "The top row of a sorted table.")]),
  quiz("You sort a table with the biggest value first and save it as top. How do you get the row with the biggest value?", "top.iloc[0]", "top.loc[0]", "top[0]", "top.iloc[1]", why="The biggest value is in the top row now, and positions start at 0. loc[0] looks for the old label 0."),
  learn("Where do empty values go?", """500 trips have no minutes. pandas cannot say if an empty value is big or small. So it puts them all at the end.""",
    code=TRIPS + C2 + 'want = ["station", "minutes"]\nt = trips[want]\nt.sort_values("minutes")' + C3 + 't.sort_values(\n    "minutes", ascending=False\n)', after=["Click **Try it**, then press **Run all**.", "Look at the last rows of both tables. They say **NaN**. It means “not a number”, and pandas uses it for an empty value.", "The shortest trips took 3 minutes. The longest took 1,433 minutes."], remember=REM[4]),
  learn("What place is it?", """Sorting moves the rows. Sometimes you want the rows to stay where they are, and only know the **place** of each value: first, second, third.
@
What if two values are the same? Then they share. If they would be 2nd and 3rd, each of them gets 2.5. With `method="min"`, both get 2, as in many sports.""", [T["rank"]], image="rank-ties",
    code='# Cell 1\nimport pandas as pd\nn = ["A", "B", "C", "D"]\nhires = pd.Series(\n    [90, 120, 90, 60], index=n\n)\n\n# Cell 2\nhires.rank(ascending=False)\n\n# Cell 3\nhires.rank(\n    ascending=False,\n    method="min"\n)', after=["Click **Try it**, then press **Run all**.", "B has the most hires, so it is number 1.", "A and C both have 90 hires. In cell 2 they share the place 2.5. In cell 3 both are number 2.", "D is number 4 in both cells. Nobody is number 3."],
    cheat=[("hires.rank(ascending=False)", "Gives each value its place. The biggest is 1."), ('method="min"', "Inside rank: equal values get the better place.")]),
  quiz("Predict: which places will this code show, from top to bottom? Choose, then run it to check.", "1.5, 3.0, 1.5", "1.0, 3.0, 2.0", "1.0, 2.0, 1.0", "2.5, 1.0, 2.5", why="The two values of 50 share the first two places, and the middle of 1 and 2 is 1.5. The 30 is third.", code=PD + "s = pd.Series([50, 30, 50])\ns.rank(ascending=False)"),
  gaps("Show the three stations with the most bikes.", ST + C2 + 'top = df.[[sort_values]](\n    "bikes", ascending=[[False]]\n)\ntop.[[head]](3)', ["rank", "True", "tail"], "ascending=False puts the biggest first. After that, head(3) shows the top three rows."),
  task("Your turn: the three smallest stations", "The company wants to send more bikes to its small stations. Show the **three stations with the fewest bikes**, with the smallest first.",
    ST + C2 + "# Your code here", ST + C2 + 'low = df.sort_values("bikes")\nlow.head(3)', 'low = df.sort_values("bikes"), then low.head(3). Smallest first is the normal order.',
    py("Shows Northgate, Park and Hospital, in this order", FRAME + '_last["name"].tolist() == ["Northgate", "Park", "Hospital"]', 'Sort by `"bikes"` and show the first 3 rows. You do not need `ascending=False` here.')),
  task("Your turn: the five longest trips", "Show the **five longest trips** in the big file, with the longest first.",
    TRIPS + C2 + "# Your code here", TRIPS + C2 + LONGEST + "top.head(5)", 'Sort by "minutes" with ascending=False. Then show head(5).',
    py("Shows five trips, from 1,433 minutes down", FRAME + '_last["minutes"].tolist() == [1433, 1405, 1402, 1396, 1385]', 'Use `trips.sort_values("minutes", ascending=False)` and then `head(5)`.')),
  task("Spot the bug: the wrong station", "This code should show the station with the **fewest** bikes. There is no error, but the answer is Harbour, and Harbour has the most bikes. Fix the last line.",
    ST + '\n# Cell 2\nlow = df.sort_values("bikes")\nlow.loc[0]', ST + '\n# Cell 2\nlow = df.sort_values("bikes")\nlow.iloc[0]', "loc[0] looks for the label 0. You want the top row, so use the position: low.iloc[0].",
    py("Shows the row of Northgate", '_last["name"] == "Northgate"', "Use the position of the top row: `low.iloc[0]`."), has("Takes the top row of the sorted table", r"iloc|head", "Use `iloc[0]`, so it still works when the data changes.")),
  db="stations.csv trips.csv.gz"),

lesson("make-new-columns", "Make New Columns", "Work out new columns, put rows into groups, and keep your first table safe.",
  learn("A column that you work out", """The file has minutes, but the manager wants hours. In Excel, you would write a formula and copy it down. In pandas, you write the name of the new column on the left and the sum on the right.
@
It is array maths: one sum for all 100,000 rows.""", [T["New column"]], image="new-column",
    code=TRIPS + C2 + 'm = trips["minutes"]\ntrips["hours"] = m / 60\ntrips.head()', after=["Click **Try it**, then press **Run all**.", "The new column `hours` is on the right.", "If the name is already in the table, pandas **replaces** the old column. So choose a new name if you want to keep both.", "The file trips.csv does not change."],
    cheat=[('trips["hours"] = m / 60', "Makes a new column, or replaces an old one.")]),
  learn("Each part of the total", """How much of the whole does each station have? Divide each value by the total and multiply by 100. That is its share in percent.""",
    code=ST + C2 + 'total = df["bikes"].sum()\npart = df["bikes"] / total\ndf["share"] = part * 100\ndf[["name", "bikes", "share"]]' + C3 + 'df["share"].sum()', after=["Click **Try it**, then press **Run all**.", "Harbour has about 15.7 percent of all the bikes.", "Cell 3 checks the work. All the shares together must be 100, or very close to it.", "Add `.round(1)` after `(part * 100)` to get one decimal place."],
    cheat=[("part = df[\"bikes\"] / total", "Each value divided by the total."), ("(part * 100).round(1)", "Percent, with one decimal place.")]),
  quiz('The table already has a column called hours. What does df["hours"] = df["min"] / 60 do?', "It replaces the old column hours", "It makes a second column hours", "It stops with an error", "It does nothing", why="pandas does not ask first. If you need the old values, choose another name for the new column."),
  learn("Two groups with np.where", """Is a station big or small? You want a word for each row, and a mask can choose it.
@
It has three parts: the mask, the value for True, and the value for False. It comes from NumPy, so import NumPy in cell 1.""", [T["np.where"]],
    code=NST + C2 + 'big = df["bikes"] > 25\ndf["size"] = np.where(\n    big, "Big", "Small"\n)\ndf[["name", "bikes", "size"]]' + C3 + 'df["size"].value_counts()', after=["Click **Try it**, then press **Run all**.", "Every row has a word now. Four stations are big and seven are small.", "Change 25 to 20 in cell 2 and run all the cells again."],
    cheat=[('np.where(big, "Big", "Small")', "The first word for True, the second for False.")]),
  learn("A mistake that nobody sees", """Now do the same with the trips. Is a trip long or short? This code runs without an error. But the answer is **wrong**. Can you see why?""", image="where-chooses",
    code=NTRIPS + C2 + 'long = trips["minutes"] > 60\ntrips["kind"] = np.where(\n    long, "Long", "Short"\n)\ntrips["kind"].value_counts()', after=["Click **Try it**, then press **Run all**. It says 5,076 long trips and 94,924 short trips.", "Together that is 100,000. But 500 trips have no minutes!", "An empty value is not more than 60, so the mask says False. Then np.where calls the trip “Short”. In fact, nobody knows how long it was.", "`info()` told you about the 500 empty values. That is why you look first. In Section 3, you learn how to deal with them."]),
  quiz('temp has one empty value. What does np.where(temp > 25, "Hot", "Cool") give for it?', "Cool", "Hot", "An empty value", "An error", why="An empty value fails the test, so it gets the second value. Check for empty values before you make groups."),
  learn("Change a copy, not the first table", """You want to try something: what if every station gets 5 more bikes? Your first table should stay as it is. You need a second table.
@
Be careful: `new = df` does **not** make a second table. It gives the same table a second name.""", [T["copy"]], image="copy-or-same",
    code=ST + C2 + 'new = df.copy()\nnew["bikes"] = df["bikes"] + 5\nprint(new["bikes"].sum())\nprint(df["bikes"].sum())', after=["Click **Try it**, then press **Run all**.", "The copy has 310 bikes. The first table still has 255.", "Now take away `.copy()`, so that the line is `new = df`. Press **Run all** again. Both numbers are 310, because there is only one table."],
    cheat=[("new = df.copy()", "Makes a second table that you can change.")]),
  learn("Change only some rows", """Only Park gets new bikes. You know how to **choose** rows with `loc`. You can also **change** them with it: write the new value after an equals sign.""",
    code=ST + C2 + 'new = df.copy()\npark = new["name"] == "Park"\nnew.loc[park, "bikes"] = 20\nnew.head()', after=["Click **Try it**, then press **Run all**. Park has 20 bikes now, and the other stations did not change.", "Always do this in one step, with `loc`.", 'Do not write `new[park]["bikes"] = 20`. It changes a table that nobody keeps, so nothing happens. pandas gives you a warning.'],
    cheat=[('new.loc[park, "bikes"] = 20', "Changes this column in the chosen rows only.")], remember=REM[5]),
  tf("You make a new column in trips. The file trips.csv has the new column too.", False, "The new column is only in the table in memory. The file stays the same, unless your code saves over it."),
  gaps("Give each station a label: “Big” for more than 25 bikes, “Small” for the others.", NST + C2 + 'big = [[df]]["bikes"] > 25\ndf["size"] = np.[[where]](\n    big, "Big", "[[Small]]"\n)', ["np", "mask", "True"], "np.where needs the mask, the value for True and the value for False, in this order."),
  task("Your turn: enough stands?", "Every station needs **5 more stands than it has bikes**, so that people can always bring a bike back.\n- Make a new column called `stands` in `df`.\n- Show `df` on the last line.",
    ST + C2 + "# Your new column here\n\ndf", ST + C2 + 'df["stands"] = df["bikes"] + 5\n\ndf', 'The new column goes on the left: df["stands"] = df["bikes"] + 5.',
    py("df has a column stands, with 5 more than bikes", f'df["stands"].tolist() == ({S_}["bikes"] + 5).tolist()', 'Write `df["stands"] = df["bikes"] + 5`.'), py("The other columns did not change", f'df[list({S_}.columns)].equals({S_})', "Put the sum in the new column `stands`, not in `bikes`."), py("The last line shows df", FRAME + '"stands" in _last.columns', "Write `df` alone on the last line.")),
  task("Your turn: which stations need a visit?", "The manager wants to visit every station with **fewer than 20** bikes.\n- Make a new column called `plan`, with “Visit” for these stations and “OK” for the others.\n- On the last line, count both words with `value_counts()`.",
    NST + C2 + 'few = df["bikes"] < 20', NST + C2 + 'few = df["bikes"] < 20\ndf["plan"] = np.where(\n    few, "Visit", "OK"\n)\ndf["plan"].value_counts()', 'df["plan"] = np.where(few, "Visit", "OK"). Then df["plan"].value_counts() on the last line.',
    py("plan says Visit for the four small stations", 'df.loc[df["plan"] == "Visit", "name"].tolist() == ["Park", "Museum", "Hospital", "Northgate"]', "The mask comes first, then the word for True: `np.where(few, \"Visit\", \"OK\")`."),
    py("plan says OK for the others", '(df["plan"] == "OK").sum() == 7', "The third part of np.where is the word for all the other rows: `\"OK\"`."), py("The last line counts both words", '_last.to_dict() == {"OK": 7, "Visit": 4}', 'Write `df["plan"].value_counts()` on the last line.')),
  task("Spot the bug: the plan that changed the data", "This code tries out a plan with 10 more bikes at each station (`+= 10` means “add 10 to the old value”). The last line should show the bikes that we have **now**, 255. But it shows 365. Fix cell 2.",
    ST + C2 + 'plan = df\nplan["bikes"] += 10' + C3 + 'df["bikes"].sum()', ST + C2 + 'plan = df.copy()\nplan["bikes"] += 10' + C3 + 'df["bikes"].sum()', "plan = df gives the same table a second name. Use df.copy() to make a second table.",
    py("The last line shows 255", "int(_last) == 255", "Make a second table: `plan = df.copy()`."), py("plan has 10 more bikes at each station", 'int(plan["bikes"].sum()) == 365', "Keep the line that adds 10 to the bikes in `plan`.")),
  db="trips.csv.gz stations.csv"),

lesson("repair-workshop", "Quiz and Project: The Repair Workshop", "Check what you know, then find out where the repair money goes.",
  learn("Section 2 in a nutshell", """- **Look first:** `head()` shows rows, `info()` shows types and missing values, and `describe()` shows the numbers.
- **Columns:** two pairs of brackets keep the columns in your list. `drop` leaves columns out.
- **Rows:** `loc` uses labels or a mask, and `iloc` uses positions. Join masks with `&` and `|`.
- **Order:** `sort_values` sorts the rows, and `rank` gives each value its place.
- **New columns:** work them out, or choose a value with `np.where`. Use `copy()` to keep your first table safe.
First answer six quiz questions. Then do the project."""),
  quiz("Which one tells you that a column has missing values?", "df.info()", "df.head()", "df.shape", "df.sort_values()", why="info shows how many values are filled in. If this is fewer than the number of rows, some are missing."),
  quiz("Which code gives a table with the columns name and area?", 'df[["name", "area"]]', 'df["name", "area"]', 'df["name"]["area"]', 'df.drop(columns=["name", "area"])', why="Two columns need a list inside the square brackets. drop would leave these two columns out."),
  quiz("A table has the labels 0, 1, 2, 3 and 4. How many rows does df.loc[1:3] give?", "3", "2", "4", "1", why="loc includes the last label, so you get 1, 2 and 3."),
  quiz("You want the trips by members that took more than 30 minutes. Which mask is right?", '(who == "Member") & (m > 30)', '(who == "Member") | (m > 30)', 'who == "Member" & m > 30', '(who == "Member") and (m > 30)', why="Both tests must be true, so you need &. Each test has its own round brackets."),
  quiz("top is sorted with the biggest value first. Which code shows the five biggest?", "top.head(5)", "top.tail(5)", "top.loc[5]", "top.rank(5)", why="The biggest values are at the top now, so you need the first five rows."),
  tf("new = df makes a second table that you can change safely.", False, "It is the same table with a second name. Use df.copy() to make a second table."),
  task("The Repair Workshop 1 of 7: look at the table (1 mark)", "The workshop manager asks: **do a few big repairs use a lot of our money?** A big repair costs more than 40. The answer is in **repairs.csv**. You have not seen this table before, so look at it first.\n- Open the file as a DataFrame called `jobs`.\n- Use `info`. How many rows are there? Is anything missing?",
    PD + "\n# Open repairs.csv", JOBS + "\n# Step 1\njobs.info()", 'jobs = pd.read_csv("repairs.csv"), then jobs.info().',
    py("jobs holds the file", f"jobs.equals({J_})", 'Write `jobs = pd.read_csv("repairs.csv")`.'), py("Lists the columns, with 1,500 filled-in values each", '_out.count("1500 non-null") == 5', "Write `jobs.info()`, with brackets."), project=True),
  task("The Repair Workshop 2 of 7: describe the cost (1 mark)", "The table is complete: 1,500 rows, 5 columns, and nothing is missing. What does a repair cost?\n- Show the summary of the column `cost`.\n- Find the mean, the median and the highest cost.",
    JOBS + C2 + "# Step 2", JOBS + C2 + 'jobs["cost"].describe()', 'jobs["cost"] takes out the column. Add .describe() at the end.',
    py("Shows the summary of the cost", f'abs({COST}["50%"] - 16.11) < 0.001 and abs({COST}["max"] - 71.41) < 0.001', 'Write `jobs["cost"].describe()` on the last line.'), project=True),
  task("The Repair Workshop 3 of 7: a smaller table (1 mark)", "A normal repair costs about 16, but the highest cost is 71.41. To study this, you do not need every column. Make a table called `bills` with only the bike, the problem and the cost: `bike_id`, `problem` and `cost`. Show it.",
    JOBS + C2 + "# Step 3", JOBS + C2 + 'want = ["bike_id", "problem",\n        "cost"]\nbills = jobs[want]\nbills', "Put the three names in a list called want. Then bills = jobs[want].",
    py("bills has the three columns and all the rows", 'sorted(bills.columns) == ["bike_id", "cost", "problem"] and len(bills) == 1500', "Choose the columns with a list of the three names. Keep all the rows."), py("The last line shows bills", FRAME + "_last.equals(bills)", "Write `bills` alone on the last line."), project=True),
  task("The Repair Workshop 4 of 7: the most expensive repairs (2 marks)", "Show the **five most expensive repairs**, with the highest cost first. What is the problem in each of them?",
    JOBS + C2 + "# Step 4", JOBS + C2 + 'top = jobs.sort_values(\n    "cost", ascending=False\n)\ntop.head(5)', 'Sort by "cost" with ascending=False. Then show head(5).',
    py("Shows five repairs, from 71.41 down to 69.18", FRAME + '_last["cost"].tolist() == [71.41, 70.47, 69.83, 69.37, 69.18]', 'Sort with `jobs.sort_values("cost", ascending=False)`, then use `head(5)`.'), project=True),
  task("The Repair Workshop 5 of 7: count the big repairs (2 marks)", "All five are wheels. But a big repair is every repair that costs **more than 40**.\n- Make a mask called `big`, and print how many big repairs there are.\n- Use `loc` to take out the `problem` of the big repairs. On the last line, count each problem with `value_counts()`.",
    JOBS + C2 + "# Step 5", JOBS + C2 + 'big = jobs["cost"] > 40\nprint(big.sum())\nwhy = jobs.loc[big, "problem"]\nwhy.value_counts()', 'big = jobs["cost"] > 40 is the mask. print(big.sum()) counts. Then why = jobs.loc[big, "problem"] and why.value_counts().',
    py("big is True for the repairs that cost more than 40", f'big.tolist() == ({J_}["cost"] > 40).tolist()', 'Write `big = jobs["cost"] > 40`.'), py("Prints the number of big repairs", '"113" in _out', "Print the sum of the mask: `print(big.sum())`."),
    py("The last line counts the problems of the big repairs", '_last.to_dict() == {"Wheel": 69, "Lock": 44}', 'Take out the problems with `jobs.loc[big, "problem"]`, then use `value_counts()`.'), project=True),
  task("The Repair Workshop 6 of 7: how much of the money? (2 marks)", "There are 113 big repairs: 69 wheels and 44 locks. How much of the money did they use?\n- Make a new column called `share`: each repair’s part of the total cost, in **percent**.\n- On the last line, add up the shares of the big repairs.",
    JOBS + C2 + 'big = jobs["cost"] > 40\ntotal = jobs["cost"].sum()', JOBS + C2 + 'big = jobs["cost"] > 40\ntotal = jobs["cost"].sum()\npart = jobs["cost"] / total\njobs["share"] = part * 100\njobs.loc[big, "share"].sum()', 'part = jobs["cost"] / total, then jobs["share"] = part * 100. Add up the big ones: jobs.loc[big, "share"].sum().',
    py("share is the percentage of each repair, and all of them make 100", f'abs(jobs["share"].sum() - 100) < 1 and ((jobs["share"] - {J_}["cost"] / {J_}["cost"].sum() * 100).abs() < 0.006).all()', "Divide each cost by the total and multiply by 100."),
    py("The last line shows the share of the big repairs", "abs(float(_last) - 19.6) < 0.15", 'Choose the big repairs and add up their shares: `jobs.loc[big, "share"].sum()`.'), project=True),
  quiz("The Repair Workshop, step 7 of 7 (1 mark). Which sentence can you send to the manager?", "Only 113 of 1,500 repairs cost more than 40, but they used about 20% of the money. Most of them were wheels.", "Only 113 of 1,500 repairs cost more than 40, but they used about 20% of the money. Most of them were locks.",
    "Only 113 of 1,500 repairs cost more than 40, but they used most of the money. Most of them were wheels.", "Big repairs used about 20% of the money, so 20% of all repairs are big.", why="113 of 1,500 is about 8 percent of the repairs, and they used 19.6 percent of the money. 69 of the 113 were wheels.", project=True),
  learn("Well done!", "You opened a table that you had never seen, looked at it, and answered the manager’s question with a clear sentence. Add up your marks: the project has 10.\nThe answer is useful, too. If the workshop finds stronger wheels, it can save real money.\nIn Section 3, you learn to clean data: empty values, untidy text, wrong types and dates. Then you can put the 500 trips without minutes right."),
  db="repairs.csv"),
]

C = lambda *w: [T[x] for x in w]
notes = {"title": "Section 2 notes: Look, Select and Sort",
 "summary": "Step-by-step notes for Section 2: head, info and describe, choosing columns and rows, loc and iloc, sorting, ranking and new columns in pandas, with diagrams, examples, common mistakes and practice tasks.",
 "concepts": [
  concept("look-first", "head-info-describe", "Look at a new table", "Before you ask a question, find out what is in the table: some rows, the types, the missing values and the size of the numbers.", C("info", "describe", "dtype"),
    ["Open the file and look at some rows with `head()`.", "Use `info()`. Compare the filled-in values with the number of rows.", "Check the types. A number that has the type str is text.", "Use `describe()`. Compare the mean with the median (50%), and look at the min and the max.", "Leave out the ID columns. Their mean says nothing."], ["look-first"],
    ("the first minute with a table", "Click **Try it** and press **Run all**. Then change stations to trips in cell 1, and run it again.", ST + C2 + "df.info()" + C3 + "df.describe()", ["Cell 2: 11 rows, and every column has 11 values. Nothing is missing.", "Cell 3: the stations have between 10 and 40 bikes, with a median of 22."]),
    [("df.info", "Without brackets, info does not do its job.", "df.info()"), ("df.dtypes()", "dtypes is a fact about the table, so it has no brackets.", "df.dtypes"), ("The mean bike_id is 122.6", "An ID is a name, not an amount.", "Describe only real amounts")], REM[1],
    ("Easy", "The last rows", "Show the last 4 rows of the stations. Which station opened last?", ST + C2 + "# Your code here", ST + C2 + "df.tail(4)", ["Northgate is in the last row. It opened on 1 December 2026."]),
    ("Medium", "Only the bikes", "Show the summary of the column `bikes` only. What is the median?", ST + C2 + "# Your code here", ST + C2 + 'df["bikes"].describe()', ["The row 50% is the median: 22 bikes.", "The mean is about 23.2."]),
    ("Challenge", "How many are missing?", "Work out how many trips have no minutes, with one short sum. `count()` gives the number of filled-in values of a column, and `len(trips)` gives the number of rows.", TRIPS + C2 + "# Your code here", TRIPS + C2 + 'm = trips["minutes"]\nlen(trips) - m.count()', ["100,000 rows minus 99,500 values leaves 500."]), db="stations.csv trips.csv.gz"),
  concept("columns", "choose-columns", "Choose columns", "Keep the columns that your question needs. Write a list of the ones you want, or drop the ones you do not want.", C("Column list", "drop"),
    ["For one column, write its name in one pair of brackets. You get a Series.", "For more columns, write a list of names, so there are two pairs of brackets. You get a table.", "If you want almost all the columns, use `drop(columns=...)`.", "Save the new table under a new name."], ["choose-columns"],
    ("two ways to a smaller table", "Click **Try it** and press **Run all**. Then change the order of the names in cell 2.", ST + C2 + 'df[["name", "area"]]' + C3 + 'df.drop(columns="opened")', ["Cell 2 keeps two columns, in the order of the list.", "Cell 3 keeps every column except `opened`."]),
    [('df["name", "bikes"]', "Two names need a list with its own brackets.", 'df[["name", "bikes"]]'), ('df.drop("area")', "Without columns=, pandas looks for a row called area.", 'df.drop(columns="area")'), ('df.drop(columns="area")\ndf', "The result is not saved, so df still has the column.", 'df = df.drop(columns="area")\ndf')], REM[2],
    ("Easy", "Name and opening date", "Show only the columns `name` and `opened` of the stations.", ST + C2 + "# Your code here", ST + C2 + 'df[["name", "opened"]]', ["Two pairs of brackets, because it is a list of names."]),
    ("Medium", "Four columns less", "Make a table of trips without `trip_id`, `bike_id`, `rider` and `trip_date`. Use `drop`. Then show its shape.", TRIPS + C2 + "# Your code here", TRIPS + C2 + 'out = ["trip_id", "bike_id",\n       "rider", "trip_date"]\nsmall = trips.drop(\n    columns=out\n)\nsmall.shape', ["(100000, 2): the columns `station` and `minutes` are left.", "A list with these two names would be shorter here. Choose the way with less typing."]), db="stations.csv trips.csv.gz"),
  concept("rows", "choose-rows-with-loc", "Choose rows", "Use **loc** with a mask or with labels, and **iloc** with positions. Join two masks to ask two questions at once.", C("loc", "iloc", "& and |"),
    ["Write each question as a mask, and give it a name.", "Join the masks: `&` for both, `|` for at least one.", "Write `df.loc[mask, columns]`. The rows come first.", "For the first or the last rows by position, use `iloc`."], ["loc-rows-columns", "loc-or-iloc", "two-masks"],
    ("stations in the centre with many bikes", "Click **Try it** and press **Run all**. Then change `&` to `|`.", ST + C2 + 'mid = df["area"] == "Centre"\nbig = df["bikes"] > 25\ndf.loc[mid & big, "name"]', ["Harbour, Station Road and Beach pass both tests.", "With `|`, seven stations pass at least one test."]),
    [("df[a > 20 & a < 35]", "Python works out & first.", "df[(a > 20) & (a < 35)]"), ("df[mid and big]", "The word and wants one True or False, not a column.", "df[mid & big]"), ('df.loc["name", big]', "The rows must come first.", 'df.loc[big, "name"]'), ("df.loc(big)", "loc has square brackets.", "df.loc[big]")], REM[3],
    ("Easy", "The last station", "Show the last row of the stations with `iloc`. As in a list, the position -1 is the last one.", ST + C2 + "# Your code here", ST + C2 + "df.iloc[-1]", ["Northgate. The position -1 always gives the last row."]),
    ("Medium", "Very small or very big", "Show the whole rows of the stations with fewer than 15 **or** more than 30 bikes.", ST + C2 + 'a = df["bikes"]', ST + C2 + 'a = df["bikes"]\ndf[(a < 15) | (a > 30)]', ["Harbour, Park, Station Road and Northgate.", "With `&` you would get no rows, because no number is both under 15 and over 30."]),
    ("Challenge", "Long trips from the Beach", "How many trips from **Beach** by **visitors** took more than 60 minutes? Join three masks.", TRIPS + C2 + "# Your code here", TRIPS + C2 + 'place = trips["station"]\nwho = trips["rider"]\nb = place == "Beach"\nv = who == "Visitor"\nm = trips["minutes"] > 60\n(b & v & m).sum()', ["You can join more than two masks.", "The sum counts the rows where all three are True: 626."]), db="stations.csv trips.csv.gz"),
  concept("sorting", "sort-and-rank", "Sort and rank", "**sort_values** puts the rows in order. **rank** leaves the rows where they are and gives each value its place.", C("sort_values", "ascending=False", "rank"),
    ["Choose the column that decides the order.", "For the biggest first, add `ascending=False`.", "Save the sorted table under a new name.", "Use `head()` for the top rows, or `iloc[0]` for the top row.", "If you need places and not a new order, use `rank`."], ["sort-keeps-labels", "rank-ties"],
    ("the top three stations", "Click **Try it** and press **Run all**. Then take away `ascending=False`.", ST + C2 + 'top = df.sort_values(\n    "bikes", ascending=False\n)\ntop.head(3)', ["Harbour, Station Road and University.", "Without `ascending=False`, you get the three smallest stations."]),
    [('df.sort_values("bikes")\ndf.head(3)', "The sorted table is not saved, so df has the old order.", 'top = df.sort_values("bikes")\ntop.head(3)'), ("top.loc[0]", "This is the row with the label 0, not the top row.", "top.iloc[0]"), ("ascending=false", "Python writes False with a capital F.", "ascending=False")], REM[4],
    ("Easy", "From A to Z", "Sort the stations by their name. Text goes from A to Z.", ST + C2 + "# Your code here", ST + C2 + 'df.sort_values("name")', ["Beach is first and University is last."]),
    ("Medium", "Area first, then bikes", "Sort the stations by area, and inside each area by bikes. Give `sort_values` a list of the two columns.", ST + C2 + "# Your code here", ST + C2 + 'by = ["area", "bikes"]\ndf.sort_values(by)', ["All the stations in the centre come first.", "Inside each area, the smallest number of bikes comes first."]),
    ("Challenge", "A column with the place", "Make a new column `place` with the rank of each station by its bikes. The station with the most bikes is number 1. Then sort by `place`.", ST + C2 + "# Your code here", ST + C2 + 'b = df["bikes"]\ndf["place"] = b.rank(\n    ascending=False\n)\ndf.sort_values("place")', ["Harbour is 1.0 and Northgate is 11.0.", "rank gives decimals, because equal values can share a place, such as 2.5."]), db="stations.csv"),
  concept("new-columns", "make-new-columns", "New columns and copies", "Work out a **new column** from the old ones, or let **np.where** choose a value for each row. Use **copy** before you try something out.", C("New column", "np.where", "copy"),
    ["Write the new name on the left and the sum on the right.", "For two groups, make a mask and use `np.where(mask, yes, no)`.", "Check for empty values first. They get the second value.", "To change some rows, write `df.loc[mask, column] = value`.", "To try something out, work on `df.copy()`."], ["new-column", "where-chooses", "copy-or-same"],
    ("a share and a label", "Click **Try it** and press **Run all**. Then change 10 to 5.", NST + C2 + 'b = df["bikes"]\npart = b / b.sum()\ndf["share"] = part * 100\nbig = df["share"] > 10\ndf["size"] = np.where(\n    big, "Big", "Small"\n)\ndf[["name", "share", "size"]]', ["Each share is a part of all 255 bikes.", "Four stations have more than 10 percent of the bikes."]),
    [("new = df", "This is the same table with a second name.", "new = df.copy()"), ('df[big]["bikes"] = 0', "This changes a table that nobody keeps.", 'df.loc[big, "bikes"] = 0'), ('np.where(big, "Big")', "np.where needs a value for False too.", 'np.where(big, "Big", "Small")')], REM[5],
    ("Easy", "Half of the bikes", "Half of the bikes at each station will be electric. Make a new column `half` with half of the bikes, and show the table.", ST + C2 + "# Your code here", ST + C2 + 'df["half"] = df["bikes"] / 2\ndf', ["Market gets 12.5. A half bike is not possible, so a real plan must round the numbers."]),
    ("Medium", "Weather for a picnic", "In rain.csv, make a new column `picnic` with “Yes” for the days with 0 mm of rain and “No” for the others. Count both.", NST.replace("stations", "rain") + C2 + "# Your code here", NST.replace("stations", "rain") + C2 + 'dry = df["rain_mm"] == 0\ndf["picnic"] = np.where(\n    dry, "Yes", "No"\n)\ndf["picnic"].value_counts()', ["17 days are dry and 14 days have rain."]),
    ("Challenge", "A new plan for the suburbs", "Make a copy of the stations. In the copy, give every station in the **Suburb** 8 more bikes. How many bikes are there in the copy, and how many in the first table?", ST + C2 + "# Your code here", ST + C2 + 'new = df.copy()\nsub = new["area"] == "Suburb"\nnew.loc[sub, "bikes"] += 8\nprint(new["bikes"].sum())\nprint(df["bikes"].sum())', ["`+= 8` means “add 8 to the old value”.", "The copy has 295 bikes: 5 stations times 8 is 40 more. The first table still has 255."]), db="stations.csv rain.csv"),
 ]}

if __name__ == "__main__":
    finish(2, lessons, notes)
