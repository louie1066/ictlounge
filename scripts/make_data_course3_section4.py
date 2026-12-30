"""Data Analysis Advanced, Section 4 Group, Join and Reshape: content/data-course-3/section-4.json and notes-4.json. Run: python3 scripts/make_data_course3_section4.py
Key word cards, Remember boxes and the project "Trips Meet Weather" were approved by Mark on 31 Dec 2026 (claude/data-analysis-advanced-section4-proposal.md).
bikes.csv, weather.csv, docks.csv and targets.csv come from scripts/make_join_csv.py."""
from data_course3_lib import card, concept, finish, gaps, has, learn, lesson, py, quiz, task, tf

T = {c["word"]: c for c in (
    card("groupby", "Puts the rows with the same value into one group. You then get one answer for each group.", 'trips.groupby("rider")', "groupby"),
    card("size", "Counts the rows in each group.", "g.size()", "size"),
    card("reset_index", "Turns the row labels into a normal column.", 'n.reset_index(name="trips")', "reset_index"),
    card("agg", "Works out several answers for each group at once. It is short for “aggregate”.", 'g.agg(top=("minutes", "max"))', "agg"),
    card("Named summary", "Your name for the new column, then the old column and the tool.", 'top=("minutes", "max")'),
    card("Mean of a mask", "The share of True values. True counts as 1 and False as 0.", "0.13 means 13 percent", "13 percent"),
    card("merge", "Joins two tables. It puts the rows with the same key side by side.", 'a.merge(b, on="bike_id")', "merge"),
    card("left_on and right_on", "The names of the key when each table has its own name for it.", 'left_on="station"', "left_on"),
    card('how="left"', "Keeps every row of the first table, even with no match.", "Bike 75 has no repairs", "Bike 75"),
    card("Row check", "Comparing the number of rows you get with the number you expect.", "Before 100,000, after 112,327", "112,327"),
    card("indicator=True", "Adds a column called _merge. It says where each row comes from.", "both, left_only, right_only"),
    card("validate", "Stops the merge if a key is there more often than you allow.", 'validate="one_to_one"', "validate"),
    card("pivot_table", "Makes a table with one group down the side and another group along the top.", "Weekdays down, riders along the top"),
    card("index and columns", "index makes the rows, and columns makes the columns.", 'index="day", columns="rider"'),
    card("aggfunc", "The tool for each box of the table. Without it, you get the mean.", 'aggfunc="count"', "aggfunc"),
    card("Wide table", "A table with one kind of value spread over many columns.", "June, July, August"),
    card("Tidy table", "Each row is one record, and each column is one kind of fact.", "station, month, target"),
    card("melt", "Turns many columns into rows. id_vars names the columns that stay.", 'df.melt(id_vars="station")', "melt"),
    card("var_name and value_name", "Your names for the two new columns.", 'var_name="month"', "var_name"),
)}
C = lambda *w: [T[x] for x in w]
REM = {
    1: ["Look for the words “for each” in a question. They tell you to use groupby.", "size counts all the rows. count leaves out the missing values.", "A row with a missing value in the group column is left out, without a warning. Check that the groups add up to all the rows."],
    2: ["Show the number of rows next to every mean.", "If the mean is much higher than the median, look at the biggest value.", "For a share, make a mask first. Then take its mean."],
    3: ["A normal merge keeps only the rows that match in both tables.", 'Ask which list must be complete. Put this table first and write `how="left"`.', "Group first, then join. A small table is easier to check."],
    4: ["Count the rows before and after. Know which number you expect.", "The right number of rows can still be wrong. Look at the rows with no match too.", "Never add up a number that the merge repeats."],
    5: ["Always write aggfunc, so that everybody can see what the numbers are.", "An empty box shows NaN. Usually there are no rows for it.", "Compare fairly: check that each group has the same number of days."],
    6: ["Rows times month columns gives the new number of rows: 10 × 3 = 30.", "A tidy table is easy to group and to join. A wide table is easy to read.", 'With two keys, give merge a list: `on=["station", "month"]`.'],
}

PD = "import pandas as pd\n"
HEAD = "# Cell 1\n" + PD
TRIPS = HEAD + 'file = "trips.csv"\ntrips = pd.read_csv(file)\n'
JOBS = HEAD + 'file = "jobs_oct.csv"\njobs = pd.read_csv(file)\n'
FIX = HEAD + 'b = pd.read_csv("bikes.csv")\nr = pd.read_csv("repairs.csv")\n'
STA = 's = pd.read_csv(\n    "stations.csv"\n)\n'
TSTA = TRIPS + STA
DOCKS = HEAD + STA + 'd = pd.read_csv("docks.csv")\n'
TDOCKS = TRIPS + 'd = pd.read_csv("docks.csv")\n'
TG = HEAD + 'file = "targets.csv"\ntg = pd.read_csv(file)\n'
C2, C3, C4, C5, C6 = "\n# Cell 2\n", "\n\n# Cell 3\n", "\n\n# Cell 4\n", "\n\n# Cell 5\n", "\n\n# Cell 6\n"
G_RIDER, G_STATION = 'g = trips.groupby("rider")', 'g = trips.groupby("station")'
DATES = 'd = pd.to_datetime(\n    trips["trip_date"]\n)\ntrips["day"] = d.dt.day_name()\ntrips["month"] = d.dt.month\ntrips["year"] = d.dt.year'
COUNTS = G_STATION + '\nn = g.size().reset_index(\n    name="trips"\n)'
MONTHS = 'd = pd.to_datetime(\n    trips["trip_date"]\n)\nm = d.dt.month_name()\ntrips["month"] = m'
LONG = 'long = tg.melt(\n    id_vars="station",\n    var_name="month",\n    value_name="target"\n)'
ACT = TRIPS + 'file = "targets.csv"\ntg = pd.read_csv(file)\n' + C2 + MONTHS + C3 + 'new = trips[d.dt.year == 2026]\ng = new.groupby(\n    ["station", "month"]\n)\nact = g.size().reset_index(\n    name="trips"\n)' + C4 + LONG + '\nboth = long.merge(\n    act,\n    on=["station", "month"],\n    how="left"\n)'
FIXD = 'name = d["station"]\nname = name.str.replace(\n    "road", "Road"\n)\nd["station"] = name\nd = d.drop_duplicates(\n    subset="station",\n    keep="last"\n)'
SAFE = 'both = trips.merge(\n    d, on="station",\n    how="left",\n    validate="many_to_one"\n)'
FRAME = 'type(_last).__name__ == "DataFrame" and '
SERIES = 'type(_last).__name__ == "Series" and '
NEAR = "abs(float(%s) - %s) < 0.05"
RUNALL = "Click **Try it**, then press **Run all**."
YOUR = "# Your code here"

lessons = [
lesson("groupby", "groupby", "Get one answer for each group: trips for each rider, or minutes for each station.",
  learn("One answer for each group", """How many trips did members make, and how many did visitors make? You could filter twice. There is a shorter way.
@
The tool puts the rows into groups. Then you say what to work out for each group.
@""", C("groupby", "size"), image="groupby-split",
    code=TRIPS + C2 + G_RIDER + "\ng.size()", after=[RUNALL, "Members made 61,396 trips and visitors made 38,604.", "The line with `groupby` shows nothing by itself. It only makes the groups. `size()` then gives the answer."],
    cheat=[('g = trips.groupby("rider")', "One group for each rider."), ("g.size()", "The number of rows in each group.")]),
  learn("A mean for each group", """To work something out from one column, name the column after `g`. Then choose the tool: `mean`, `median`, `sum`, `min` or `max`.""",
    code=TRIPS + C2 + G_RIDER + '\ng["minutes"].mean()' + C3 + 'g["minutes"].median()', after=[RUNALL, "Visitors ride for 41.6 minutes on average. Members ride for only 15.3 minutes.", "The medians are 38 and 14 minutes. Members often ride to get somewhere. Visitors often ride for fun."],
    cheat=[('g["minutes"].mean()', "The mean of each group.")]),
  quiz("Which question needs groupby?", "How long is the mean trip at each station?", "How many trips are there in all?", "What is the longest trip of all?", "Which columns does the table have?", why="“At each station” means one answer for each group. The other questions need one answer for the whole table."),
  learn("size or count?", """There are two ways to count, and they can give different answers. `size()` counts rows. `count()` counts the values that are there in one column.""", image="size-and-count",
    code=TRIPS + C2 + G_RIDER + '\nprint(g.size())\nprint(g["minutes"].count())', after=[RUNALL, "For members, size gives 61,396 and count gives 61,086.", "The difference is the trips with no minutes. You met them in Section 3."],
    cheat=[('g["minutes"].count()', "Counts the values that are not missing.")]),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "2", "3", "1", "4", why="Group a has three rows, but one of them has no number. count leaves it out. size would give 3.",
    code=PD + 'k = ["a", "b", "a", "a"]\nn = [1, 2, None, 4]\ndf = pd.DataFrame(\n    {"k": k, "n": n}\n)\ng = df.groupby("k")\ng["n"].count()["a"]'),
  learn("Back to a normal table", """The result of `size()` is a Series. The station names are its row labels. To sort, join or save it, a normal table with two columns is easier.
@
`name="trips"` gives the column of numbers its name.""", C("reset_index"),
    code=TRIPS + C2 + COUNTS + "\nn" + C3 + 'n.sort_values(\n    "trips", ascending=False\n)', after=[RUNALL, "Cell 2 shows a table with the columns `station` and `trips`.", "Cell 3 sorts it. Harbour is the busiest station, with 21,842 trips."],
    cheat=[('n.reset_index(name="trips")', "A table with a column trips.")]),
  learn("The row that disappears", """In the workshop notebook, one job has no problem written down. What does groupby do with it?""",
    code=JOBS + C2 + 'g = jobs.groupby("problem")\nprint(g.size().sum())\nprint(len(jobs))' + C3 + 'g = jobs.groupby(\n    "problem", dropna=False\n)\ng.size()', after=[RUNALL, "The groups add up to 19, but the table has 20 rows. pandas left one job out, without a warning.", "In cell 3, `dropna=False` keeps it. It has its own group, NaN.", "There are many groups here because the text is still untidy. In a report, you clean the text first."],
    cheat=[("dropna=False", "In groupby: keep the gaps.")], remember=REM[1]),
  gaps("Count the trips at each station and make a normal table.", TRIPS + C2 + 'g = trips.[[groupby]]("station")\nn = g.[[size]]()\nn.[[reset_index]](name="trips")', ["count", "merge", "sort_values"], "groupby makes the groups, size counts the rows, and reset_index turns the labels into a column."),
  task("Your turn: trips at each station", "How many trips started at **each station**? Show the numbers on the last line, with `size()`.",
    TRIPS + C2 + YOUR, TRIPS + C2 + G_STATION + "\ng.size()", 'g = trips.groupby("station"), then g.size() on the last line.',
    py("Shows one number for each of the 10 stations", SERIES + 'len(_last) == 10 and int(_last["Harbour"]) == 21842 and int(_last.sum()) == 100000', 'Group by `"station"` and use `size()`.')),
  task("Your turn: the longest trip of each rider", "What is the longest trip of a member, and of a visitor? Show both on the last line.",
    TRIPS + C2 + G_RIDER, TRIPS + C2 + G_RIDER + '\ng["minutes"].max()', 'Name the column after g, then use max(): g["minutes"].max().',
    py("Shows 1433 for members and 1326 for visitors", SERIES + '_last.to_dict() == {"Member": 1433, "Visitor": 1326}', 'Write `g["minutes"].max()` on the last line.')),
  task("Spot the bug: some trips are lost", "This code should give the number of all trips, 100,000. It says 99,500, and there is no error. Fix cell 2.",
    TRIPS + C2 + G_RIDER + '\nn = g["minutes"].count()\nn.sum()', TRIPS + C2 + G_RIDER + "\nn = g.size()\nn.sum()", "count leaves out the trips with no minutes. Which tool counts every row?",
    py("The last line shows 100000", "int(_last) == 100000", "Use `g.size()`. It counts every row."), has("Counts with size", r"\.size\(", "Use `g.size()`.")),
  db="trips.csv.gz jobs_oct.csv"),

lesson("many-summaries-with-agg", "Many Summaries with agg", "Count, mean, median and maximum for every group, in one table.",
  learn("Several answers at once", """A mean alone does not say much. How many trips is it from? What is the biggest one? You can ask for all of this in one table.
@
In the brackets, you write one line for each new column. Each line has the same pattern.
@""", C("agg", "Named summary"), image="named-summary",
    code=TRIPS + C2 + G_STATION + '\ng.agg(\n    trips=("minutes", "size"),\n    mean=("minutes", "mean"),\n    top=("minutes", "max")\n)', after=[RUNALL, "One row for each station, with the columns that you named.", "Look at Market. Its longest trip is 1,433 minutes. That is almost a whole day."],
    cheat=[("g.agg(", "Starts several summaries."), ('top=("minutes", "max")', "A column top: the biggest value.")]),
  learn("Mean and median together", """The median is the value in the middle. A few very big values move the mean, but they hardly move the median.""",
    code=TRIPS + C2 + G_STATION + '\ng.agg(\n    mean=("minutes", "mean"),\n    mid=("minutes", "median"),\n    top=("minutes", "max")\n)', after=[RUNALL, "Market has a mean of 26.4 minutes, but a median of only 19.", "No other station has a trip of more than 274 minutes. Something strange happens at Market. You find the reason in Section 5."]),
  quiz("A station has a mean of 26 minutes and a median of 19. What should you look at next?", "The biggest values", "The names of the columns", "The smallest station", "The number of bikes", why="The mean is much higher than the median. A few very long trips can do this."),
  learn("What share is True?", """Which riders make long trips, of more than 60 minutes? First make a mask. The mean of a mask gives the share of True values.
@
A missing value counts as False in a mask. So take out the trips with no minutes first.""", C("Mean of a mask"),
    code=TRIPS + C2 + 'full = trips.dropna(\n    subset=["minutes"]\n)\nlong = full["minutes"] > 60\nfull["long"] = long' + C3 + 'g = full.groupby("rider")\ng["long"].mean() * 100', after=[RUNALL, "About 13 percent of the visitors' trips are longer than 60 minutes.", "For members it is only 0.02 percent. That is 2 trips in every 10,000."],
    cheat=[('g["long"].mean() * 100', "Percent of True in each group.")], remember=REM[2]),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "0.5", "2", "0.25", "0.75", why="The mask is True, False, False, True. The missing value counts as False. Two of four is 0.5.",
    code=PD + "s = pd.Series(\n    [70, 20, None, 90]\n)\n(s > 60).mean()"),
  gaps("Show the number of trips and the longest trip of each rider.", TRIPS + C2 + G_RIDER + '\ng.[[agg]](\n    n=("minutes", "[[size]]"),\n    top=("minutes", "[[max]]")\n)', ["count", "mean", "sum"], "agg takes one named summary for each column. size counts the rows, and max gives the biggest value."),
  task("Your turn: a table about riders", "Make one table for members and visitors, with three columns called `trips`, `mean` and `mid`. `trips` counts all the rows, and `mid` is the median. Show the table on the last line.",
    TRIPS + C2 + G_RIDER, TRIPS + C2 + G_RIDER + '\ng.agg(\n    trips=("minutes", "size"),\n    mean=("minutes", "mean"),\n    mid=("minutes", "median")\n)', 'Inside g.agg, write one line for each column, such as trips=("minutes", "size").',
    py("Has the columns trips, mean and mid", FRAME + 'list(_last.columns) == ["trips", "mean", "mid"]', "Use these three names, in this order."),
    py("The numbers are right", FRAME + 'int(_last.loc["Member", "trips"]) == 61396 and abs(_last.loc["Visitor", "mean"] - 41.65) < 0.05 and _last.loc["Member", "mid"] == 14', "Use `size`, `mean` and `median` on the column `minutes`.")),
  task("Your turn: shortest and longest", "For each station, show the shortest and the longest trip. Call the columns `low` and `top`.",
    TRIPS + C2 + G_STATION, TRIPS + C2 + G_STATION + '\ng.agg(\n    low=("minutes", "min"),\n    top=("minutes", "max")\n)', 'Two named summaries: one with "min" and one with "max".',
    py("Shows low and top for the 10 stations", FRAME + 'list(_last.columns) == ["low", "top"] and len(_last) == 10 and int(_last.loc["Market", "top"]) == 1433 and int(_last.loc["Harbour", "top"]) == 274', 'Use `low=("minutes", "min")` and `top=("minutes", "max")`.')),
  task("Spot the bug: a tool that does not exist", "This code should show the mean minutes of each station. It stops with an error. Press **Run all**, read the yellow box and fix cell 2.",
    TRIPS + C2 + G_STATION + '\ng.agg(\n    mean=("minutes", "avg")\n)', TRIPS + C2 + G_STATION + '\ng.agg(\n    mean=("minutes", "mean")\n)', "Excel says AVERAGE. What is the name of the tool in pandas?",
    py("Shows the mean for each station", FRAME + 'abs(_last.loc["Market", "mean"] - 26.37) < 0.05', 'The tool is called `"mean"`.')),
  db="trips.csv.gz"),

lesson("join-with-merge", "Join with merge", "Put two tables side by side, so that you can ask a question that needs both.",
  learn("Two tables, one question", """Do red bikes need more repairs than blue ones? The colour is in **bikes.csv**. The repairs are in **repairs.csv**. Both tables have the column `bike_id`, so this is the **key**.
@""", C("merge"), image="merge-by-key",
    code=FIX + C2 + 'both = b.merge(\n    r, on="bike_id"\n)\nboth', after=[RUNALL, "The new table has 1,500 rows, one for each repair.", "Each repair now shows the colour of its bike. A bike with many repairs is in many rows."],
    cheat=[('b.merge(r, on="bike_id")', "Joins the tables b and r.")]),
  learn("A fair comparison", """Count the repairs for each colour. But wait: are there as many red bikes as blue bikes?""",
    code=FIX + C2 + 'both = b.merge(\n    r, on="bike_id"\n)\na = both["colour"]\na = a.value_counts()\na' + C3 + 'n = b["colour"]\nn = n.value_counts()\nn' + C4 + "a / n", after=[RUNALL, "Red bikes had 768 repairs and blue bikes 732.", "There are 123 red bikes and 122 blue bikes. So it is 6.2 repairs for each red bike and 6.0 for each blue one.", "This small gap can be luck. In Section 7 you learn how to test it."]),
  learn("Keep every bike", """1,500 rows: every repair is there. But is every **bike** there?
@""", C('how="left"'), image="inner-or-left",
    code=FIX + C2 + 'both = b.merge(\n    r, on="bike_id",\n    how="left"\n)\nlen(both)' + C3 + 'gap = both["repair_id"].isna()\nboth[gap]', after=[RUNALL, "Now there are 1,501 rows.", "The extra row is bike 75. It never had a repair, so a normal merge left it out.", "Its repair columns show NaN, which means: nothing found."],
    cheat=[('how="left"', "Keep all rows of the first table.")]),
  quiz("You need a list of every station with its number of trips, also a new station with no trips. What do you do?", 'Put the station table first and write how="left"', "Put the trips table first and use a normal merge", "Use a normal merge, in any order", "Delete the new station first", why='how="left" keeps every row of the first table. So the table that must be complete goes first.'),
  learn("Two names for one key", """In **trips.csv** the column is called `station`. In **stations.csv** it is called `name`. Tell merge both names.
@
First count the trips for each station. Then join this small table to the stations, and work out the trips for each bike.""", C("left_on and right_on"),
    code=TSTA + C2 + COUNTS + C3 + 'both = s.merge(\n    n,\n    left_on="name",\n    right_on="station",\n    how="left"\n)\nn = both["trips"]\nb = both["bikes"]\nboth["each"] = n / b' + C4 + 'both.sort_values(\n    "each", ascending=False\n)', after=[RUNALL, "Harbour has the most trips. But Park has the most trips **for each bike**: about 562. Harbour has about 546.", "Northgate is at the bottom, with NaN. It has no trips yet."],
    cheat=[('left_on="name"', "The key in the first table."), ('right_on="station"', "The key in the second table.")], remember=REM[3]),
  gaps("Join the bikes and the repairs, and keep every bike.", FIX + C2 + 'both = b.[[merge]](\n    r, [[on]]="bike_id",\n    how="[[left]]"\n)\nlen(both)', ["join", "by", "all"], 'merge joins the tables, on names the key, and how="left" keeps every row of the first table.'),
  task("Your turn: trips for each area", "Each station is in an area: Centre or Suburb. Join the trips to the stations, then count the trips for each `area`.",
    TSTA + C2 + YOUR, TSTA + C2 + 'both = trips.merge(\n    s,\n    left_on="station",\n    right_on="name"\n)\nboth["area"].value_counts()', 'trips.merge(s, left_on="station", right_on="name"), then both["area"].value_counts().',
    py("Shows the trips of the two areas", SERIES + 'len(_last) == 2 and int(_last.sum()) == 100000 and int(_last["Suburb"]) == 31062', 'Join with `left_on="station"` and `right_on="name"`. Then count `both["area"]`.')),
  task("Your turn: money for each colour", "How much money did the repairs of each colour cost? Join the tables, group by `colour` and add up the `cost`.",
    FIX + C2 + YOUR, FIX + C2 + 'both = b.merge(\n    r, on="bike_id"\n)\ng = both.groupby("colour")\ng["cost"].sum()', 'First merge on "bike_id". Then g = both.groupby("colour") and g["cost"].sum().',
    py("Shows the total cost for Blue and Red", SERIES + 'len(_last) == 2 and abs(_last.sum() - __import__("pandas").read_csv("repairs.csv")["cost"].sum()) < 0.05 and _last.index.tolist() == ["Blue", "Red"]', 'Merge first. Then group by `"colour"` and use `sum()` on `cost`.')),
  task("Spot the bug: one bike is missing", "This code should count the bikes in the joined table. The company has 245 bikes, but the code says 244. Fix cell 2.",
    FIX + C2 + 'both = b.merge(\n    r, on="bike_id"\n)\nboth["bike_id"].nunique()', FIX + C2 + 'both = b.merge(\n    r, on="bike_id",\n    how="left"\n)\nboth["bike_id"].nunique()', "One bike has no repair. Which word keeps every row of the first table?",
    py("The last line shows 245", "int(_last) == 245", 'Add `how="left"` to the merge.'), has("Still uses merge", r"\.merge\(", "Keep the merge and change how it works.")),
  db="trips.csv.gz bikes.csv repairs.csv stations.csv"),

lesson("check-a-merge", "Check a Merge", "Find the lost rows and the double rows, before they spoil your answer.",
  learn("It looks right", """The new list **docks.csv** says how many docks each station has. A dock is a place to park one bike. Join it to the stations. Ten stations have trips, so you expect ten rows.
@""", C("Row check"),
    code=DOCKS + C2 + "d" + C3 + 'both = s.merge(\n    d,\n    left_on="name",\n    right_on="station"\n)\nlen(both)' + C4 + 'both[["name", "docks"]]', after=[RUNALL, "Cell 3 shows 10. That looks right.", "Cell 4 shows that it is wrong. Harbour is there twice, with an old and a new number of docks.", "Station Road is missing. The list says “Station road”, with a small r."],
    cheat=[("len(both)", "The rows after a merge.")]),
  learn("Where does each row come from?", """To find the rows with no match, keep **all** the rows of both tables with `how="outer"`, and ask merge to mark them.
@""", C("indicator=True"), image="merge-marks",
    code=DOCKS + C2 + 'both = s.merge(\n    d,\n    left_on="name",\n    right_on="station",\n    how="outer",\n    indicator=True\n)\nboth["_merge"].value_counts()' + C3 + 'odd = both["_merge"] != "both"\nboth[odd][["name", "station"]]', after=[RUNALL, "10 rows are in both tables, 2 only in the left one and 1 only in the right one.", "Northgate is not in the dock list at all. “Station Road” and “Station road” are the same place, but the text is not the same."],
    cheat=[("indicator=True", "Adds the column _merge."), ('how="outer"', "Keeps all rows of both tables.")]),
  learn("Rows that multiply", """Now join all 100,000 trips to the same dock list. Before you run it: how many rows do you expect?""", image="rows-multiply",
    code=TDOCKS + C2 + 'both = trips.merge(\n    d, on="station"\n)\nprint(len(trips))\nprint(len(both))', after=[RUNALL, "100,000 trips became 112,327, and there is no error.", "Every Harbour trip is there twice, because the list has two Harbour rows.", "The trips from Station Road are lost at the same time, so the total does not even show the full damage."]),
  learn("A number that repeats", """After a merge of trips and stations, the number of bikes of a station is in every one of its rows. Do not add it up.""",
    code=TSTA + C2 + 'both = trips.merge(\n    s,\n    left_on="station",\n    right_on="name"\n)\nboth["bikes"].sum()' + C3 + 's["bikes"].sum()', after=[RUNALL, "Cell 2 says 2,740,925 bikes. The company has 255.", "Add up a number in the table where each thing is there only once. Here that is `s`."]),
  quiz("Before a merge, a table has 500 rows. After it, it has 530. What happened?", "Some keys are in the second table more than once", "30 rows had no match", "The second table has 530 rows", "pandas added empty rows for safety", why="A row is copied for every match. So extra rows mean that a key is repeated in the second table."),
  learn("Let pandas stop you", """You can tell merge what you expect. `"many_to_one"` means: many trips, but only **one** row for each station in the second table. If this is not true, the merge stops.
@
This example stops on purpose.""", C("validate"),
    code=TDOCKS + C2 + 'both = trips.merge(\n    d, on="station",\n    validate="many_to_one"\n)', after=[RUNALL + " It stops.", "Read the yellow box. The keys in the second table are not unique, which means: one of them is there twice.", "An error is much better than a wrong answer that looks right."],
    cheat=[('validate="one_to_one"', "Each key once in both tables."), ('validate="many_to_one"', "Each key once in the second.")], stops="ValueError"),
  learn("Repair the list, then join", """Repair the two mistakes first: give Station Road its capital R, and keep only the newest Harbour row. `keep="last"` keeps the later of two equal rows.""",
    code=TDOCKS + C2 + FIXD + C3 + SAFE + '\nprint(len(both))\ngap = both["docks"].isna()\nprint(gap.sum())', after=[RUNALL, "100,000 rows, and not one trip without docks.", "The row check and the check for gaps both pass."]),
  learn("Text on one side, numbers on the other", """A key must have the same type in both tables. Here somebody changed the bike numbers in one table into text.
This example stops on purpose.""",
    code=FIX + C2 + 'b["bike_id"] = (\n    b["bike_id"].astype(str)\n)\nb.merge(r, on="bike_id")', after=[RUNALL + " It stops.", "The text “75” and the number 75 are not the same key.", 'Change one of them with `astype`, for example `r["bike_id"].astype(str)`.'],
    remember=REM[4], stops="ValueError"),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "3", "2", "1", "4", why="The row with key 1 matches three rows, so it is there three times. The row with key 2 matches nothing and is left out.",
    code=PD + 'a = pd.DataFrame(\n    {"k": [1, 2]}\n)\nb = pd.DataFrame(\n    {"k": [1, 1, 1]}\n)\nlen(a.merge(b, on="k"))'),
  gaps("Keep every trip, and mark where each row comes from.", TDOCKS + C2 + 'both = trips.merge(\n    d, on="station",\n    how="[[left]]",\n    [[indicator]]=True\n)\nboth["_merge"].[[value_counts]]()', ["validate", "sum", "right"], 'how="left" keeps every trip, indicator=True adds the column _merge, and value_counts counts its words.'),
  task("Your turn: a safe merge", "The cell below repairs the dock list. Now join **every trip** to it, and save the result as `both`. The merge must stop if a station is in the list twice. Show the number of rows.",
    TDOCKS + C2 + FIXD + C3 + YOUR, TDOCKS + C2 + FIXD + C3 + SAFE + "\nlen(both)", 'trips.merge(d, on="station", how="left", validate="many_to_one")',
    py("both keeps all 100,000 trips, each with its docks", 'len(both) == 100000 and int(both["docks"].isna().sum()) == 0', 'Join with `how="left"` on `"station"`.'), has("Uses validate", r"validate\s*=", 'Add `validate="many_to_one"`.'), py("The last line shows 100000", "int(_last) == 100000", "Write `len(both)` on the last line.")),
  task("Your turn: who is not on the list?", "Which stations of **stations.csv** have no row in the dock list? Join with `how=\"left\"` and `indicator=True`. Show only the rows that are `left_only`.",
    DOCKS + C2 + YOUR, DOCKS + C2 + 'both = s.merge(\n    d,\n    left_on="name",\n    right_on="station",\n    how="left",\n    indicator=True\n)\nodd = both["_merge"] != "both"\nboth[odd]', 'After the merge: odd = both["_merge"] != "both", then both[odd].',
    py("Shows the two stations with no match", FRAME + 'sorted(_last["name"].tolist()) == ["Northgate", "Station Road"]', 'Keep the rows where `_merge` is not `"both"`.')),
  task("Spot the bug: 2,740,925 bikes", "This code should show how many bikes the company has. The answer is much too big. Fix cell 2, or add up in a better table.",
    TSTA + C2 + 'both = trips.merge(\n    s,\n    left_on="station",\n    right_on="name"\n)\nboth["bikes"].sum()', TSTA + C2 + 's["bikes"].sum()', "In which table is each station there only once?",
    py("The last line shows 255", "int(_last) == 255", 'Add up the column in the station table: `s["bikes"].sum()`.')),
  db="trips.csv.gz stations.csv docks.csv bikes.csv repairs.csv"),

lesson("pivot-table", "pivot_table", "Make a table with one group down the side and another along the top.",
  learn("A grid with two groups", """You used PivotTables in Excel. pandas has them too. Here you want the number of trips for each weekday **and** each kind of rider.
First the code makes real dates and three new columns. Then comes the pivot table.
@
@""", C("pivot_table", "index and columns"), image="pivot-shape",
    code=TRIPS + C2 + DATES + C3 + 'p = trips.pivot_table(\n    index="day",\n    columns="rider",\n    values="trip_id",\n    aggfunc="count"\n)\np', after=[RUNALL, "`values` is the column to work with. To count trips, any column without gaps will do.", "Members ride most on Wednesday (9,997) and least on Sunday (6,608). Visitors ride most on Saturday (6,193).", "So the quiet Sunday from Section 3 is true only for members. The days are in ABC order."],
    cheat=[("trips.pivot_table(", "Starts a pivot table."), ('index="day"', "The rows of the pivot table."), ('columns="rider"', "Its columns.")]),
  learn("Choose the tool", """`aggfunc` says what goes into each box. You know the names already: `"count"`, `"sum"`, `"mean"`, `"max"`.
@
Now count the trips of each month, with the years along the top.""", C("aggfunc"),
    code=TRIPS + C2 + DATES + C3 + 'trips.pivot_table(\n    index="month",\n    columns="year",\n    values="trip_id",\n    aggfunc="count"\n)', after=[RUNALL, "The box for December 2026 shows NaN. There are no rows for it, because the data ends on 30 November.", "This is the “quiet December” from Section 3. Now you can see it at once."],
    cheat=[('aggfunc="count"', "Count the rows in each box.")]),
  learn("If you forget aggfunc", """Without `aggfunc`, pandas works out the **mean**. That is not always a good idea.""",
    code=TRIPS + C2 + 'trips.pivot_table(\n    index="rider",\n    values="trip_id"\n)', after=[RUNALL, "Members have 48,862.05. It looks like an answer, but what is it?", "It is the mean of the trip numbers. It means nothing at all."], remember=REM[5]),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "3.0", "6.0", "2.0", "4.0", why="There is no aggfunc, so each box holds the mean: (2 + 4) / 2 = 3.",
    code=PD + 'df = pd.DataFrame({\n    "k": ["a", "a", "b"],\n    "v": [2, 4, 10]\n})\np = df.pivot_table(\n    index="k", values="v"\n)\np.loc["a", "v"]'),
  quiz("A box of a pivot table shows NaN. What is the most likely reason?", "There are no rows for this box", "The total of this box is zero", "The box is too small for the number", "pandas has not finished yet", why="NaN means that there was nothing to work out. A count of zero rows gives an empty box here."),
  gaps("Show the mean minutes for each station and rider.", TRIPS + C2 + 'trips.pivot_table(\n    [[index]]="station",\n    [[columns]]="rider",\n    values="minutes",\n    [[aggfunc]]="mean"\n)', ["groupby", "rows", "tool"], "index gives the rows, columns gives the columns, and aggfunc says what to work out."),
  task("Your turn: the longest trips", "Make a pivot table of the **longest** trip, with one row for each `station` and one column for each `rider`.",
    TRIPS + C2 + YOUR, TRIPS + C2 + 'trips.pivot_table(\n    index="station",\n    columns="rider",\n    values="minutes",\n    aggfunc="max"\n)', 'index="station", columns="rider", values="minutes" and aggfunc="max".',
    py("Has 10 stations and two kinds of riders", FRAME + '_last.shape == (10, 2) and _last.columns.tolist() == ["Member", "Visitor"]', "Stations go in `index`, riders go in `columns`."), py("Shows the longest trips", FRAME + 'int(_last.loc["Market", "Member"]) == 1433 and int(_last.loc["Market", "Visitor"]) == 1326', 'Use `values="minutes"` and `aggfunc="max"`.')),
  task("Your turn: trips at each station in each year", "Count the trips with the stations down the side and the years along the top. The cell below already makes the column `year`.",
    TRIPS + C2 + DATES + C3 + YOUR, TRIPS + C2 + DATES + C3 + 'trips.pivot_table(\n    index="station",\n    columns="year",\n    values="trip_id",\n    aggfunc="count"\n)', 'index="station", columns="year", values="trip_id" and aggfunc="count".',
    py("Has 10 stations and two years", FRAME + "_last.shape == (10, 2) and _last.columns.tolist() == [2025, 2026]", 'Use `columns="year"`.'), py("The boxes add up to 100,000 trips", FRAME + "int(_last.sum().sum()) == 100000", 'Count with `aggfunc="count"`.')),
  task("Spot the bug: 48,862 trips?", "This code should count the trips of members and visitors. The numbers make no sense. Fix cell 2.",
    TRIPS + C2 + 'trips.pivot_table(\n    index="rider",\n    values="trip_id"\n)', TRIPS + C2 + 'trips.pivot_table(\n    index="rider",\n    values="trip_id",\n    aggfunc="count"\n)', "Which tool does pivot_table use if you do not say?",
    py("Shows 61396 members and 38604 visitors", FRAME + 'int(_last.loc["Member", "trip_id"]) == 61396 and int(_last.loc["Visitor", "trip_id"]) == 38604', 'Add `aggfunc="count"`.')),
  db="trips.csv.gz"),

lesson("tidy-data-melt", "Tidy Data: melt", "Turn a wide table into a tidy one, so that you can group it and join it.",
  learn("A table made for people", """The manager set targets: the trips that each station should have in June, July and August 2026. She typed them into **targets.csv**.
@
@""", C("Wide table", "Tidy table"), image="wide-and-tidy",
    code=TG + C2 + "tg", after=[RUNALL, "It is easy to read. But where is the column `month`? There is none: the months are spread over three column names.", "So you cannot filter by month, and you cannot join on it."]),
  learn("Make it tidy", """The station stays as it is. The three month columns become two new columns: the name of the month, and the target.
@
@""", C("melt", "var_name and value_name"), image="melt-counts",
    code=TG + C2 + LONG + "\nlong", after=[RUNALL, "10 stations and 3 months give 30 rows.", "Without `var_name` and `value_name`, the new columns are called `variable` and `value`."],
    cheat=[("tg.melt(", "Turns columns into rows."), ('id_vars="station"', "This column stays."), ('var_name="month"', "Name for the old headings."), ('value_name="target"', "Name for the numbers.")]),
  quiz("A table has 12 shops and the columns Q1, Q2, Q3 and Q4. How many rows does melt give, with the shop as id_vars?", "48", "16", "12", "4", why="Each shop gets one row for each of the four columns: 12 × 4 = 48."),
  learn("Now you can group", """With a column `month`, a question for each month is one short line.""",
    code=TG + C2 + LONG + C3 + 'g = long.groupby("month")\ng["target"].sum()', after=[RUNALL, "The targets of June add up to 5,250 trips, July to 5,600 and August to 5,750.", "The months are in ABC order."]),
  learn("Targets and real trips", """Did the stations reach their targets? Count the real trips of 2026 for each station and month. Then join the two tables.
Here the key has **two** columns, so give `on` a list.""",
    code=ACT + C5 + 'both["ok"] = (\n    both["trips"]\n    >= both["target"]\n)\nprint(len(both))\nboth["ok"].sum()' + C6 + 'name = both["station"]\nboth[name == "Hospital"]', after=[RUNALL, "14 of the 30 targets were reached.", "Hospital had exactly 250 trips in July, and its target was 250. With `>` in place of `>=`, you would count only 13."],
    cheat=[('on=["station", "month"]', "A key of two columns.")], remember=REM[6]),
  quiz("A station has a target of 250 and had exactly 250 trips. Which test says that it reached the target?", "trips >= target", "trips > target", "trips < target", "trips != target", why=">= means “more than or the same”. > would say no."),
  gaps("Make the targets tidy.", TG + C2 + 'long = tg.[[melt]](\n    [[id_vars]]="station",\n    [[var_name]]="month",\n    value_name="target"\n)\nlen(long)', ["merge", "index", "columns"], "melt turns the month columns into rows. id_vars stays, and var_name names the column of months."),
  task("Your turn: the highest target", "Make the targets tidy. Then show the **highest** target of each station.",
    TG + C2 + YOUR, TG + C2 + LONG + '\ng = long.groupby("station")\ng["target"].max()', 'First melt. Then long.groupby("station") and g["target"].max().',
    py("Shows one number for each of the 10 stations", SERIES + 'len(_last) == 10 and int(_last["Harbour"]) == 1400 and int(_last["Park"]) == 450 and int(_last.sum()) == 5800', 'Group the tidy table by `"station"` and use `max()`.'), has("Uses melt", r"\.melt\(", "Make the table tidy first.")),
  task("Your turn: the August targets", "The cells above make the table `both`. How many stations reached their target in **August**? Show the number.",
    ACT + C5 + YOUR, ACT + C5 + 'mo = both["month"]\naug = mo == "August"\nn = both["trips"]\nmet = n >= both["target"]\n(aug & met).sum()', 'Make two masks: one for August, and one with >=. Join them with & and use .sum().',
    py("The last line shows 4", "int(_last) == 4", "Count the rows where the month is August **and** trips reach the target.")),
  task("Spot the bug: one target is lost", "14 targets were reached, but this code says 13. Fix cell 5.",
    ACT + C5 + 'n = both["trips"]\nmet = n > both["target"]\nmet.sum()', ACT + C5 + 'n = both["trips"]\nmet = n >= both["target"]\nmet.sum()', "What if a station had exactly as many trips as its target?",
    py("The last line shows 14", "int(_last) == 14", "Use `>=` in place of `>`.")),
  db="trips.csv.gz targets.csv"),
]

# ---------- Quiz and project ----------

W0 = HEAD + 't = pd.read_csv("trips.csv")\nw = pd.read_csv("weather.csv")'
W0 = W0.replace(PD, PD + "import numpy as np\n")
W2 = W0 + C2 + 'w = w.drop_duplicates()\ng = t.groupby("trip_date")\nday = g.size().reset_index(\n    name="trips"\n)\nprint(len(w), len(day))'
W3 = W2 + C3 + 'both = day.merge(\n    w,\n    left_on="trip_date",\n    right_on="date",\n    validate="one_to_one"\n)\nprint(len(both))\nprint(both["trips"].sum())'
W4 = W3 + C4 + 'wet = both["rain_mm"] > 0\nboth["kind"] = np.where(\n    wet, "Wet", "Dry"\n)\ng = both.groupby("kind")\ng.agg(\n    days=("trips", "size"),\n    total=("trips", "sum"),\n    mean=("trips", "mean")\n)'
W5 = W4 + C5 + 'keys = ["trip_date", "rider"]\ng = t.groupby(keys)\nn = g.size().reset_index(\n    name="trips"\n)\nwant = ["trip_date", "kind"]\nn = n.merge(\n    both[want], on="trip_date"\n)\nprint(len(n))'
W6 = W5 + C6 + 'p = n.pivot_table(\n    index="rider",\n    columns="kind",\n    values="trips",\n    aggfunc="mean"\n)\npart = p["Wet"] / p["Dry"]\np["fewer"] = (1 - part) * 100\np'
P = "Trips Meet Weather %d of 7: "

lessons.append(lesson("trips-meet-weather", "Quiz and Project: Trips Meet Weather", "Check what you know, then find out how much rain changes the number of trips.",
  learn("Section 4 in a nutshell", """- **Groups:** `groupby()` gives one answer for each group. `size()` counts rows, and `agg()` works out several answers.
- **Join:** `merge()` puts two tables side by side. `how="left"` keeps every row of the first one.
- **Check:** count the rows, look for gaps, and use `validate` and `indicator`.
- **Shape:** `pivot_table()` makes a grid, and `melt()` makes a wide table tidy.
First answer six quiz questions. Then do the project."""),
  quiz("Which code counts the rows of each station?", 'df.groupby("station").size()', 'df["station"].size()', 'df.merge("station")', "df.count().station", why="groupby makes one group for each station, and size counts the rows in each."),
  quiz('What does g.agg(top=("cost", "max")) make?', "A column top with the biggest cost of each group", "A column cost with the sum of each group", "A column max with all the costs", "A sorted copy of the table", why="In a named summary, you write your name, then the old column and the tool."),
  quiz('What does how="left" do in a merge?', "It keeps every row of the first table", "It keeps every row of the second table", "It keeps only the rows that match", "It puts the columns on the left", why="The first table is the left one. All its rows stay, even without a match."),
  quiz("A merge gives more rows than you expected. What do you look for first?", "A key that is in the second table more than once", "A column with a long name", "A missing value in the first table", "A table that is not sorted", why="Each extra match copies the row."),
  quiz("Which tool turns the columns Mon, Tue and Wed into rows?", "melt", "pivot_table", "groupby", "merge", why="melt turns many columns into rows. pivot_table goes the other way."),
  tf("A pivot table with no aggfunc counts the rows.", False, "Without aggfunc, pivot_table works out the mean."),
  task(P % 1 + "look at the weather (1 mark)", "The manager asks: **how much does rain change the number of trips, and is it the same for members and visitors?** A wet day is a day with more than 0 mm of rain.\nThe file **weather.csv** has the rain of every day. It is the table `w`.\n- Print the number of rows of `w`.\n- On the last line, show how many rows are duplicates.",
    W0 + C2 + "# Step 1", W0 + C2 + "print(len(w))\nw.duplicated().sum()", "print(len(w)), then w.duplicated().sum() on the last line.",
    py("Prints 706 rows and shows 7 duplicates (1 mark)", '"706" in _out and int(_last) == 7', "Print `len(w)`, and end with `w.duplicated().sum()`."), project=True),
  task(P % 2 + "one row for each day (1 mark)", "The week from 10 to 16 August 2026 is in the file twice.\n- Take the duplicates out of `w`.\n- Make a table called `day` with the number of trips on each day. Its columns are `trip_date` and `trips`.\n- Print the number of rows of both tables.",
    W0 + C2 + "# Step 2", W2, 'w = w.drop_duplicates(). Then group t by "trip_date", use size() and reset_index(name="trips").',
    py("w and day both have 699 rows (1 mark)", 'len(w) == 699 and len(day) == 699 and list(day.columns) == ["trip_date", "trips"] and "699" in _out', 'Use `w.drop_duplicates()`, then `groupby`, `size()` and `reset_index(name="trips")`.'), project=True),
  task(P % 3 + "join, and check (2 marks)", "Join `day` and `w` in a table called `both`. The date is called `trip_date` in one table and `date` in the other.\n- The merge must stop if a day is there twice.\n- Then print the number of rows and the total number of trips.",
    W2 + C3 + "# Step 3", W3, 'day.merge(w, left_on="trip_date", right_on="date", validate="one_to_one")',
    py("both has 699 rows and 100,000 trips (1 mark)", 'len(both) == 699 and int(both["trips"].sum()) == 100000 and "699" in _out and "100000" in _out', "Print `len(both)` and the sum of `trips`."), has("The merge checks itself with validate (1 mark)", r"validate\s*=", 'Add `validate="one_to_one"`.'), project=True),
  task(P % 4 + "wet and dry days (2 marks)", "In `both`, make a column `kind` with the word `Wet` or `Dry`. A wet day has `rain_mm` over 0.\nThen show one table for the two kinds, with the columns `days`, `total` and `mean`.",
    W3 + C4 + "# Step 4", W4, 'np.where(wet, "Wet", "Dry"), then group by "kind" and use agg with size, sum and mean.',
    py("Shows 480 dry days and 219 wet days (1 mark)", FRAME + 'int(_last.loc["Dry", "days"]) == 480 and int(_last.loc["Wet", "days"]) == 219', 'Make `kind` with `np.where`, then count the days with `"size"`.'), py("Shows the totals and the means (1 mark)", FRAME + 'int(_last.loc["Dry", "total"]) == 76398 and int(_last.loc["Wet", "total"]) == 23602 and abs(_last.loc["Wet", "mean"] - 107.8) < 0.1', 'Add `total` with `"sum"` and `mean` with `"mean"`, both of the column `trips`.'), project=True),
  task(P % 5 + "members and visitors (1 mark)", "Now count the trips for each day **and** rider. Call the table `n`, with a column `trips`. Then add the column `kind` from `both`, with a merge. Print the number of rows.",
    W4 + C5 + "# Step 5", W5, 'keys = ["trip_date", "rider"], then group t by keys. Merge n with both[["trip_date", "kind"]].',
    py("n has 1,398 rows with trips and kind (1 mark)", 'len(n) == 1398 and {"trip_date", "rider", "trips", "kind"} <= set(n.columns) and "1398" in _out', 'Group by the list `["trip_date", "rider"]`, then merge on `"trip_date"`.'), project=True),
  task(P % 6 + "how many percent fewer? (2 marks)", "Make a pivot table called `p` of the **mean** trips a day, with the riders down the side and `kind` along the top.\nThen add a column `fewer`: how many percent fewer trips a wet day has. Show `p`.",
    W5 + C6 + "# Step 6", W6, 'pivot_table with index="rider", columns="kind", values="trips", aggfunc="mean". fewer is (1 - p["Wet"] / p["Dry"]) * 100.',
    py("Shows the mean trips a day (1 mark)", FRAME + 'abs(_last.loc["Member", "Dry"] - 97.7) < 0.1 and abs(_last.loc["Visitor", "Wet"] - 41.6) < 0.1', 'Use `aggfunc="mean"` on the column `trips`.'), py("fewer is about 32 percent for both (1 mark)", FRAME + '"fewer" in _last.columns and all(31 < x < 33 for x in _last["fewer"])', 'Work out `(1 - p["Wet"] / p["Dry"]) * 100`.'), project=True),
  quiz("Trips Meet Weather, step 7 of 7 (1 mark). Which sentence can you send to the manager?", "A wet day has about 32% fewer trips than a dry day: 108, not 159. The fall is the same for members and visitors.",
    "A wet day has about 32% fewer trips than a dry day: 108, not 159. Only visitors stay at home. Members ride as usual.", "Wet days have 69% fewer trips than dry days: 23,602, not 76,398. The fall is the same for members and visitors.", "A wet day has about 32% fewer trips than a dry day: 108, not 159. Most of the fall comes from visitors.",
    why="Members also have 32 percent fewer trips. The totals are not a fair comparison, because there are 480 dry days and only 219 wet ones. Members lose more trips a day (32) than visitors (20), because they ride more.", project=True),
  learn("Well done!", "You joined the trips to the weather, checked the merge and compared fairly. Add up your marks: the project has 10.\nWhat if you had forgotten step 2? Then the merge would have 706 rows and 101,584 trips. The means change only a little, so nobody would notice without the row check. With `validate`, the merge stops.\nIn Section 5, you explore the data, and you find out what happened at Market."),
  db="trips.csv.gz weather.csv"))

# ---------- Notes ----------

START = "Click **Try it** and press **Run all**. "
notes = {"title": "Section 4 notes: Group, Join and Reshape",
 "summary": "Step-by-step notes for Section 4: groupby, agg, merge, checking a merge, pivot_table and melt in pandas, with diagrams, examples, common mistakes and practice tasks.",
 "concepts": [
  concept("groups", "groupby", "Groups", "**groupby** puts equal values into one group, so that you get one answer for each.", C("groupby", "size", "reset_index"),
    ["Find the words “for each” in your question. The word after them is the column to group by.", "Make the groups with `df.groupby(...)`.", "Count with `size()`, or name a column and a tool.", "Check that the groups add up to all the rows.", "Use `reset_index` if you need a normal table."], ["groupby-split", "size-and-count"],
    ("trips for each station", START + "Then change “station” into “rider”.", TRIPS + C2 + COUNTS + '\nn.sort_values(\n    "trips", ascending=False\n)', ["Harbour is first, with 21,842 trips.", "reset_index makes the column trips, so that you can sort by it."]),
    [('df.groupby["rider"]', "groupby needs round brackets.", 'df.groupby("rider")'), ('g["minutes"].count()', "To count all rows, this is too small if there are gaps.", "g.size()"), ('df.groupby("Rider")', "The capital letter is different.", 'df.groupby("rider")')], REM[1],
    ("Easy", "Repairs for each problem", "How many repairs were there for each `problem`? Use repairs.csv.", HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + YOUR, HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + 'r.groupby("problem").size()', ["One row for each kind of problem.", "The numbers add up to 1,500."]),
    ("Medium", "Money for each problem", "Which kind of repair cost the most money **in all**? Sum the column `cost` for each problem, and sort.", HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + YOUR, HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + 'g = r.groupby("problem")\ntotal = g["cost"].sum()\ntotal.sort_values(\n    ascending=False\n)', ["The first row is the answer.", "A Series needs no column name in sort_values."]), db="trips.csv.gz repairs.csv"),
  concept("summaries", "many-summaries-with-agg", "Many summaries", "**agg** makes one column for each question, all in one table.", C("agg", "Named summary", "Mean of a mask"),
    ["Make the groups.", "Write one named summary for each column that you want.", "Always include the number of rows.", "Compare the mean with the median.", "For a share, make a mask column first, then take its mean."], ["named-summary"],
    ("four answers for each rider", START + "Then add a fifth line with `low=(\"minutes\", \"min\")`.", TRIPS + C2 + G_RIDER + '\ng.agg(\n    trips=("minutes", "size"),\n    mean=("minutes", "mean"),\n    mid=("minutes", "median"),\n    top=("minutes", "max")\n)', ["Visitors ride much longer than members.", "Both kinds of riders have a few very long trips."]),
    [('g.agg(top="max")', "A named summary needs the column and the tool in brackets.", 'g.agg(\n    top=("minutes", "max")\n)'), ('("minutes", "average")', "There is no tool with this name.", '("minutes", "mean")'), ('g["station"].mean()', "A column of text has no mean.", 'g["minutes"].mean()')], REM[2],
    ("Easy", "Costs of repairs", "For each `problem` in repairs.csv, show the number of repairs `n` and the mean cost `mean`.", HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + YOUR, HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + 'g = r.groupby("problem")\ng.agg(\n    n=("cost", "size"),\n    mean=("cost", "mean")\n)', ["Two columns, made by your two lines.", "n shows how many repairs are behind each mean."]),
    ("Medium", "Short trips", "What percentage of each station's trips is **under 10 minutes**? Leave out the trips with no minutes first.", TRIPS + C2 + YOUR, TRIPS + C2 + 'full = trips.dropna(\n    subset=["minutes"]\n)\nshort = full["minutes"] < 10\nfull["short"] = short\ng = full.groupby("station")\ng["short"].mean() * 100', ["The mean of True and False is the share of True.", "Times 100 gives percent."]), db="trips.csv.gz repairs.csv"),
  concept("merge", "join-with-merge", "Join tables", "**merge** puts the rows of two tables side by side where the key is the same.", C("merge", "left_on and right_on", 'how="left"'),
    ["Find the column that both tables share: the key.", "Decide which table must keep all its rows, and put it first.", "Write `on`, or `left_on` and `right_on`.", "Add `how=\"left\"` if the first table must be complete.", "Check the number of rows."], ["merge-by-key", "inner-or-left"],
    ("repairs with their colours", START + "Then take away `how=\"left\"` and compare the number of rows.", FIX + C2 + 'both = b.merge(\n    r, on="bike_id",\n    how="left"\n)\nprint(len(both))\nboth.head()', ["1,501 rows with how=\"left\", and 1,500 without.", "The difference is bike 75."]),
    [("b.merge(r, on=bike_id)", "The name of the key needs quote marks.", 'b.merge(r, on="bike_id")'), ('s.merge(t, on="station")', "The station table calls it name. Give both names.", 's.merge(\n    t,\n    left_on="name",\n    right_on="station"\n)'), ('how="Left"', "The word must be in small letters.", 'how="left"')], REM[3],
    ("Easy", "New bikes, old bikes", "Join the repairs to the bikes. How many repairs did the bikes bought **in 2024 or later** have? Compare the text of `bought` with `\"2024\"`.", FIX + C2 + YOUR, FIX + C2 + 'both = b.merge(\n    r, on="bike_id"\n)\nnew = both["bought"] >= "2024"\nnew.sum()', ["Dates written year first can be compared as text.", "The mask counts each repair of a newer bike."]),
    ("Medium", "Trips for each colour", "How many trips were made on red bikes and on blue bikes?", TRIPS + 'b = pd.read_csv("bikes.csv")' + C2 + YOUR, TRIPS + 'b = pd.read_csv("bikes.csv")' + C2 + 'both = trips.merge(\n    b, on="bike_id"\n)\nboth["colour"].value_counts()', ["Every trip finds its bike.", "The two numbers add up to 100,000."]), db="bikes.csv repairs.csv trips.csv.gz"),
  concept("check-merge", "check-a-merge", "Check a merge", "A merge can lose rows or copy them without any error. Always check.", C("Row check", "indicator=True", "validate"),
    ["Write down the rows that you expect.", "Join, then count the rows with `len`.", "Look for rows with no match: `indicator=True`.", "Add `validate`, so that a repeated key stops the code.", "Do not add up a number that the merge repeats."], ["rows-multiply", "merge-marks"],
    ("find the rows with no match", START, DOCKS + C2 + 'both = s.merge(\n    d,\n    left_on="name",\n    right_on="station",\n    how="outer",\n    indicator=True\n)\nodd = both["_merge"] != "both"\nboth[odd]', ["Three rows: Northgate, Station Road and Station road.", "Each of them is in only one of the tables."]),
    [("validate=one_to_one", "The words need quote marks.", 'validate="one_to_one"'), ('both["merge"]', "The new column starts with a low line.", 'both["_merge"]'), ('both["bikes"].sum()', "After a merge with trips, each station is there many times.", 's["bikes"].sum()')], REM[4],
    ("Easy", "Is the key unique?", "Before a merge, check the dock list: how many `station` names are there twice?", HEAD + 'd = pd.read_csv("docks.csv")' + C2 + YOUR, HEAD + 'd = pd.read_csv("docks.csv")' + C2 + 'name = d["station"]\nname.duplicated().sum()', ["1: Harbour.", "“Station road” is not a repeat, but it will not match “Station Road”."]),
    ("Challenge", "Old checks", "In the repaired dock list, which stations were checked **before 2026**? Join them to the stations and show the names.", DOCKS + C2 + FIXD + C3 + YOUR, DOCKS + C2 + FIXD + C3 + 'both = s.merge(\n    d,\n    left_on="name",\n    right_on="station"\n)\nold = both["checked"] < "2026"\nboth[old][["name", "checked"]]', ["No rows. The only old date was the old Harbour row.", "An empty table can be the right answer."]), db="stations.csv docks.csv"),
  concept("pivot", "pivot-table", "Pivot tables", "**pivot_table** puts one group down the side and another along the top.", C("pivot_table", "index and columns", "aggfunc"),
    ["Choose the rows: `index`.", "Choose the columns: `columns`.", "Choose what to work with: `values`.", "Say how: `aggfunc`.", "Check the empty boxes and the totals."], ["pivot-shape"],
    ("weekdays and riders", START + "Then change count into mean and think: does it make sense?", TRIPS + C2 + DATES + C3 + 'trips.pivot_table(\n    index="day",\n    columns="rider",\n    values="trip_id",\n    aggfunc="count"\n)', ["Each box is the number of trips.", "Sunday is quiet for members, not for visitors."]),
    [('aggfunc=count', "The name of the tool needs quote marks.", 'aggfunc="count"'), ('values="trip_id"', "With no aggfunc, you get the mean of the trip numbers.", 'values="trip_id",\naggfunc="count"'), ('column="rider"', "The word is columns, with s.", 'columns="rider"')], REM[5],
    ("Easy", "Repairs by colour and problem", "Join bikes and repairs. Count the repairs with `problem` down the side and `colour` along the top.", FIX + C2 + YOUR, FIX + C2 + 'both = b.merge(\n    r, on="bike_id"\n)\nboth.pivot_table(\n    index="problem",\n    columns="colour",\n    values="repair_id",\n    aggfunc="count"\n)', ["One row for each problem, one column for each colour.", "All boxes add up to 1,500."]),
    ("Medium", "Mean cost", "Make the same table with the **mean cost** of a repair.", FIX + C2 + YOUR, FIX + C2 + 'both = b.merge(\n    r, on="bike_id"\n)\nboth.pivot_table(\n    index="problem",\n    columns="colour",\n    values="cost",\n    aggfunc="mean"\n)', ["The colour makes little difference.", "Check the number of repairs too, before you say more."]), db="trips.csv.gz bikes.csv repairs.csv"),
  concept("melt", "tidy-data-melt", "Tidy data", "In a tidy table, each row is one record and each column is one kind of fact. **melt** gets you there.", C("Wide table", "Tidy table", "melt", "var_name and value_name"),
    ["Find the columns that hold the same kind of value.", "Name the columns that stay in `id_vars`.", "Name the two new columns with `var_name` and `value_name`.", "Check the number of rows: rows times melted columns.", "Now group, filter or join."], ["wide-and-tidy", "melt-counts"],
    ("from wide to tidy", START, TG + C2 + LONG + "\nprint(len(long))\nlong.tail()", ["30 rows.", "The last rows are the August targets."]),
    [("tg.melt()", "Without id_vars, the station names are melted too.", 'tg.melt(\n    id_vars="station"\n)'), ('id_vars="Station"', "The capital letter is different.", 'id_vars="station"'), ('long["June"]', "After melt, June is a value, not a column.", 'long[\n    long["month"] == "June"\n]')], REM[6],
    ("Easy", "Total for each station", "What is the total target of each station for the three months?", TG + C2 + YOUR, TG + C2 + LONG + '\ng = long.groupby("station")\ng["target"].sum()', ["Harbour has the biggest total, 3,900.", "In the wide table, you would have had to add three columns."]),
    ("Medium", "A tidy test table", "Make this small table tidy, with the columns `name`, `test` and `mark`.", PD + 'm = pd.DataFrame({\n    "name": ["Ann", "Ben"],\n    "test1": [7, 5],\n    "test2": [9, 6]\n})', PD + 'm = pd.DataFrame({\n    "name": ["Ann", "Ben"],\n    "test1": [7, 5],\n    "test2": [9, 6]\n})\nm.melt(\n    id_vars="name",\n    var_name="test",\n    value_name="mark"\n)', ["2 names times 2 tests gives 4 rows."]), db="targets.csv"),
 ]}

finish(4, lessons, notes)
