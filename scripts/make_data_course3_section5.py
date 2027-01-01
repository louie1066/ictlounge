"""Data Analysis Advanced, Section 5 Explore the Data: content/data-course-3/section-5.json and notes-5.json. Run: python3 scripts/make_data_course3_section5.py
Key word cards, Remember boxes and the project "The Strange August" were approved by Mark on 1 Jan 2027 (claude/data-analysis-advanced-section5-proposal.md).
trips.csv and weather.csv are those of Section 4. log.csv comes from scripts/make_log_csv.py.
15 August 2026 belongs to the project: lessons 1 to 6 and the notes never show it as the biggest day."""
from data_course3_lib import card, concept, finish, gaps, has, learn, lesson, py, quiz, task, tf

T = {c["word"]: c for c in (
    card("Exploration", "Looking at data with open questions, before you test or report anything.", "Do weekend trips take longer?"),
    card("Guess first", "Writing down what you expect before you run the code.", "“I think weekend trips are longer.”"),
    card("Split", "Working out the same number again for each group.", "Weekend trips, for each kind of rider"),
    card("Distribution", "Which values a column has, and how often each one comes up.", "Many short trips, a few long ones"),
    card("normalize=True", "Gives each value's share, not its count.", "p.value_counts(normalize=True)", "normalize=True"),
    card("quantile", "Gives the value that cuts off this share of the data, counted from the smallest.", "m.quantile(0.95) gives 61", "quantile"),
    card("pd.cut", "Puts numbers into groups. You choose the edges.", "pd.cut(m, [0, 15, 30, 60])", "pd.cut"),
    card("crosstab", "Counts the rows for each pair of values from two columns.", "pd.crosstab(a, b)", "crosstab"),
    card('normalize="index"', "Turns each row of a crosstab into shares that add up to 1.", "Hospital: 0.93 and 0.07"),
    card("corr", "Works out r, the correlation of two columns of numbers.", "trips.corr(temp) gives 0.79", "corr"),
    card("parse_dates", "Tells read_csv which columns hold dates.", 'parse_dates=["trip_date"]', "parse_dates"),
    card("Date index", "Dates as row labels. Then you can ask for a whole month or year.", 'day.loc["2026-07"]'),
    card("resample", "Groups the rows by day, week or month. Empty days are there too, with 0.", 't.resample("D").size()', "resample"),
    card("rolling", "Works with a window of rows that moves down the table.", "day.rolling(7).mean()", "rolling"),
    card("Usual value", "What you expect on a normal day, so that you can see what is odd.", "32 trips, but usually 86", "usually 86"),
    card("Log", "A list of what happened, and when.", "17 July, Market, locks repaired"),
    card("np.nan", "An empty value that you write yourself.", "np.where(bad, np.nan, m)", "np.nan"),
    card("Finding", "One sentence that says what you saw, how big it is, and what you compared it with.", "48% visitors at the weekend, 35% on weekdays"),
    card("Number format", "The part after the colon in an f-string. It says how a number looks.", 'f"{n:,}"', ":,"),
    card("Typed number", "A number that you type into your text by hand. It stays the same when the data changes.", 'print("5,808 trips")', "5,808"),
)}
C = lambda *w: [T[x] for x in w]
REM = {
    1: ["Write the question and your guess before the code.", "First check the rows, the dates and the gaps.", "When you find a difference, split it by another column. It may disappear."],
    2: ["For words, count the shares. For numbers, look at the quantiles and the groups.", "In pd.cut, the right edge belongs to the group: 15 is in the group 0 to 15.", "A number outside your edges becomes empty, without a warning. Count the gaps before and after."],
    3: ["Two columns of words: crosstab. Words and numbers: groupby. Two columns of numbers: corr.", "Before you read a share, ask: a part of what?", "A strong r does not say why. Split the data and look again."],
    4: ["groupby leaves out a day with no trips. resample shows it with 0.", "The first and the last week or month can be too short. Count the days before you compare.", "rolling follows the order of the rows, so sort by date first."],
    5: ["Ask where, when and who. Then look for a reason outside the data.", "If the value is wrong, make it empty and keep the row. If it is real, keep it and report it.", "Keep the old column, and say how many values you changed."],
    6: ["Let the code write the numbers in your sentence.", "Say what you do not know too.", "Press Run all before you share. The result must come from the cells in order."],
}

PD = "import pandas as pd\n"
HEAD = "# Cell 1\n" + PD
NP = HEAD + "import numpy as np\n"
TRIPS = HEAD + 'file = "trips.csv"\ntrips = pd.read_csv(file)\n'
TIME = HEAD + 't = pd.read_csv(\n    "trips.csv",\n    parse_dates=["trip_date"]\n)\nt = t.set_index("trip_date")\n'
C2, C3, C4, C5, C6, C7 = ("\n# Cell 2\n", "\n\n# Cell 3\n", "\n\n# Cell 4\n", "\n\n# Cell 5\n", "\n\n# Cell 6\n", "\n\n# Cell 7\n")
WEEKEND = 'd = pd.to_datetime(\n    trips["trip_date"]\n)\nday = d.dt.dayofweek\ntrips["weekend"] = day > 4'
VIS = 'rider = trips["rider"]\ntrips["visitor"] = (\n    rider == "Visitor"\n)'
TEMP = 'w = pd.read_csv("weather.csv")\nw = w.drop_duplicates()\nw = w.set_index("date")\ntemp = w["max_temp"]'
PERDAY = 'g = trips.groupby("trip_date")\nn = g.size()'
WEATHER = 'w = pd.read_csv(\n    "weather.csv",\n    parse_dates=["date"]\n)\nw = w.drop_duplicates()\nw = w.set_index("date")'
CLEAN = 'm = trips["minutes"]\nbad = m > 1200\ntrips["clean"] = np.where(\n    bad, np.nan, m\n)'
LOG = 'log = pd.read_csv("log.csv")'
FRAME = 'type(_last).__name__ == "DataFrame" and '
SERIES = 'type(_last).__name__ == "Series" and '
NUMS = '[float(x) for x in __import__("re").findall(r"\\d+(?:\\.\\d+)?", %s)]'
OUT_N, ALL_N = NUMS % '_out.replace(",", "")', NUMS % '(_out + " " + str(_last)).replace(",", "")'
RUNALL = "Click **Try it**, then press **Run all**."
YOUR = "# Your code here"

lessons = [
lesson("plan-an-exploration", "Plan an Exploration", "Ask an open question, write your guess, check the data and then split what you find.",
  learn("Look before you report", """You have 100,000 bike trips and no fixed question yet. What is going on in them?
@
@
Before the first question, check the data itself: how many rows, which dates, and where the gaps are.""", C("Exploration", "Guess first"), image="guess-then-check",
    code=TRIPS + C2 + 'print(len(trips))\nd = trips["trip_date"]\nprint(d.min())\nprint(d.max())\nm = trips["minutes"]\nprint(m.isna().sum())',
    after=[RUNALL, "There are 100,000 trips, from 1 January 2025 to 30 November 2026.", "500 trips have no minutes. Remember this when you work with minutes."],
    cheat=[("len(trips)", "The number of rows."), ('d.min()', "The first date.")]),
  learn("A question and a guess", """Question: do weekend trips take longer than weekday trips? Write your guess first, then run the code.
`dt.dayofweek` gives the day as a number: Monday is 0 and Sunday is 6. So a number over 4 means Saturday or Sunday.""",
    code=TRIPS + C2 + WEEKEND + C3 + 'g = trips.groupby("weekend")\ng["minutes"].mean()',
    after=[RUNALL, "`False` means Monday to Friday. The mean trip there is 24.6 minutes.", "`True` means the weekend, with 28.0 minutes. The guess looks right. But wait."],
    cheat=[("d.dt.dayofweek", "Monday 0 to Sunday 6."), ('trips["weekend"] = day > 4', "True at weekends.")]),
  learn("Split it", """A difference between two groups can hide something. So split it by another column: the kind of rider.
@""", C("Split"), image="split-vanishes",
    code=TRIPS + C2 + WEEKEND + C3 + 'keys = ["weekend", "rider"]\ng = trips.groupby(keys)\ng["minutes"].mean()',
    after=[RUNALL, "Members ride for 15.3 minutes on weekdays and at the weekend.", "Visitors ride for 41.6 minutes on weekdays and 41.8 at the weekend.", "Nobody rides longer at the weekend. The difference is gone."],
    cheat=[('trips.groupby(keys)', "One group for each pair.")]),
  learn("So why the gap?", """Visitors ride much longer than members. So maybe there are more visitors at the weekend. Make a mask for visitors and take its mean: this is their share.""",
    code=TRIPS + C2 + WEEKEND + "\n" + VIS + C3 + 'g = trips.groupby("weekend")\ng["visitor"].mean()',
    after=[RUNALL, "On weekdays, 35% of the trips are by visitors. At the weekend it is 48%.", "Only the mix of riders changes. This is why the mean trip looks longer."],
    cheat=[('g["visitor"].mean()', "The share of visitors.")], remember=REM[1]),
  quiz("You think that weekend trips are longer. What do you do first?", "Write down your guess, then run the code", "Run the code, then decide what you expected", "Send your guess to the manager as a finding", "Delete the trips that do not fit your guess",
    why="A guess that you write after seeing the numbers is not a guess. Writing it first shows you when you were wrong."),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "0", "1", "3", "8", why="3 August 2026 is a Monday, and dayofweek counts Monday as 0.",
    code=PD + 's = pd.Series(\n    ["2026-08-03"]\n)\nd = pd.to_datetime(s)\nd.dt.dayofweek[0]'),
  gaps("Work out the mean minutes for each weekend group and rider.", TRIPS + C2 + WEEKEND + C3 + 'keys = ["weekend", "rider"]\ng = trips.[[groupby]](keys)\ng["[[minutes]]"].[[mean]]()', ["size", "rider_id", "merge"], "groupby takes a list of two columns. Then choose the column and the tool."),
  task("Your turn: check the data", "How many trips have no minutes? Print the number of rows first. On the last line, show how many minutes are missing.",
    TRIPS + C2 + YOUR, TRIPS + C2 + 'print(len(trips))\ntrips["minutes"].isna().sum()', 'print(len(trips)), then trips["minutes"].isna().sum() on the last line.',
    py("Prints the rows and shows 500 gaps", '"100000" in _out.replace(",", "") and int(_last) == 500', 'Print `len(trips)`, and end with `trips["minutes"].isna().sum()`.')),
  task("Your turn: split the median", "Do the **median** minutes tell the same story? The cells above make the column `weekend`. Group by `weekend` and `rider` and show the median.",
    TRIPS + C2 + WEEKEND + C3 + YOUR, TRIPS + C2 + WEEKEND + C3 + 'keys = ["weekend", "rider"]\ng = trips.groupby(keys)\ng["minutes"].median()', 'Use the list ["weekend", "rider"] in groupby, then g["minutes"].median().',
    py("Shows the four medians", SERIES + 'len(_last) == 4 and sorted(_last.tolist()) == [14.0, 14.0, 38.0, 38.0]', 'Group by both `"weekend"` and `"rider"`, then use `median()` on `minutes`.')),
  task("Spot the bug: a short weekend", "This code should count the weekend trips: Saturday **and** Sunday. It counts far too few. Fix cell 2.",
    TRIPS + C2 + 'd = pd.to_datetime(\n    trips["trip_date"]\n)\nday = d.dt.dayofweek\ntrips["weekend"] = day > 5\ntrips["weekend"].sum()', TRIPS + C2 + WEEKEND + '\ntrips["weekend"].sum()', "Saturday is day 5. Is 5 bigger than 5?",
    py("The last line shows 25575", "int(_last) == 25575", "Saturday is 5 and Sunday is 6. Use `day > 4`.")),
  db="trips.csv.gz"),

lesson("one-column-at-a-time", "One Column at a Time", "Look at the shape of one column: shares for words, and quantiles and groups for numbers.",
  learn("What is in one column?", """A mean hides the shape. Look at the whole column instead.
@
@
Start with a column of words: the station. What share of the trips start at each one?""", C("Distribution", "normalize=True"),
    code=TRIPS + C2 + 's = trips["station"]\ns.value_counts(normalize=True)',
    after=[RUNALL, "Harbour has 0.218 of all trips. That is 22 percent.", "All the shares together add up to 1."],
    cheat=[("value_counts(normalize=True)", "The share of each value.")]),
  learn("Where do most values lie?", """For a column of numbers, a few values tell you a lot. The quantile 0.5 is the median.
@""", C("quantile"), image="minutes-shape",
    code=TRIPS + C2 + 'm = trips["minutes"]\nm.quantile(\n    [0.05, 0.5, 0.95]\n)',
    after=[RUNALL, "About 90 percent of the trips take from 8 to 61 minutes.", "The middle trip takes 19 minutes."],
    cheat=[("m.quantile(0.95)", "95% of the values are lower."), ("m.quantile(0.5)", "The median.")]),
  learn("Make your own groups", """You can also sort the minutes into groups. You choose the edges: 0, 15, 30, 60 and 1500 minutes.
@
`sort=False` keeps the groups in the order of the edges. The label `(0, 15]` means over 0, and up to 15.""", C("pd.cut"), image="cut-edges",
    code=TRIPS + C2 + 'm = trips["minutes"]\nedges = [0, 15, 30, 60, 1500]\ng = pd.cut(m, edges)\ng.value_counts(sort=False)',
    after=[RUNALL, "37,265 trips take up to 15 minutes, 33,814 up to 30, 23,345 up to 60 and 5,076 are longer.", "Together they are 99,500. The other 500 trips have no minutes."],
    cheat=[("pd.cut(m, edges)", "A group for each value."), ("value_counts(sort=False)", "Keep the order of groups.")]),
  learn("An edge that is too low", """What if the last edge is 240? A value past it does not get a group. pandas makes it empty and does not warn you.""",
    code=TRIPS + C2 + 'm = trips["minutes"]\nedges = [0, 15, 30, 60, 240]\ng = pd.cut(m, edges)\nprint(m.isna().sum())\nprint(g.isna().sum())',
    after=[RUNALL, "Before: 500 gaps. After: 515 gaps.", "The 15 longest trips disappeared from the groups without a warning."],
    cheat=[("g.isna().sum()", "Count the gaps afterwards.")], remember=REM[2]),
  quiz("You use pd.cut(m, [0, 15, 30]). Where does a trip of 15 minutes go?", "In the group from 0 to 15", "In the group from 15 to 30", "In both of the two groups", "In no group, so it is empty",
    why="The right edge belongs to the group. So 15 is in (0, 15]."),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "1", "0", "2", "3", why="70 is past the last edge, 60, so it becomes empty. The other three values get a group.",
    code=PD + 'm = pd.Series(\n    [5, 15, 16, 70]\n)\ng = pd.cut(m, [0, 15, 60])\ng.isna().sum()'),
  gaps("Show the share of each station and the value that 95% of the minutes are below.", TRIPS + C2 + 's = trips["station"]\nprint(s.value_counts(\n    [[normalize]]=True\n))\nm = trips["minutes"]\nm.[[quantile]]([[0.95]])', ["95", "share", "mean"], "normalize=True gives shares, and quantile takes a number from 0 to 1."),
  task("Your turn: members or visitors?", "What share of the trips are by members, and what share by visitors? Show both shares on the last line.",
    TRIPS + C2 + YOUR, TRIPS + C2 + 'r = trips["rider"]\nr.value_counts(normalize=True)', 'value_counts(normalize=True) on trips["rider"].',
    py("Shows the two shares", SERIES + 'len(_last) == 2 and abs(float(_last["Member"]) - 0.61396) < 0.001 and abs(float(_last["Visitor"]) - 0.38604) < 0.001', 'Use `value_counts(normalize=True)` on the column `rider`.')),
  task("Your turn: the middle half", "The middle half of the trips lies between two values. Show the quantiles 0.25, 0.5 and 0.75 of the minutes.",
    TRIPS + C2 + YOUR, TRIPS + C2 + 'trips["minutes"].quantile(\n    [0.25, 0.5, 0.75]\n)', "Give quantile a list: [0.25, 0.5, 0.75].",
    py("Shows 13, 19 and 33", SERIES + 'sorted(_last.tolist()) == [13.0, 19.0, 33.0]', 'Use `trips["minutes"].quantile([0.25, 0.5, 0.75])`.')),
  task("Spot the bug: 5,076 trips are lost", "Each trip with minutes should get a group: 99,500 trips. This code finds only 94,424. Fix cell 2.",
    TRIPS + C2 + 'm = trips["minutes"]\ng = pd.cut(m, [0, 15, 30, 60])\ng.count()', TRIPS + C2 + 'm = trips["minutes"]\ng = pd.cut(\n    m, [0, 15, 30, 60, 1500]\n)\ng.count()', "What happens to a trip that is longer than the last edge?",
    py("The last line shows 99500", "int(_last) == 99500", "Add a last edge that is higher than every trip, such as 1500.")),
  db="trips.csv.gz"),

lesson("two-columns-together", "Two Columns Together", "Compare two columns with crosstab, groupby and corr, and check what a strong r really shows.",
  learn("Two columns of words", """Is the mix of riders the same at every station? Both columns hold words, so count each pair.
@""", C("crosstab"),
    code=TRIPS + C2 + 'pd.crosstab(\n    trips["station"],\n    trips["rider"]\n)',
    after=[RUNALL, "Hospital has 4,302 member trips and only 342 visitor trips.", "Counts are hard to compare, because the stations are not the same size."],
    cheat=[("pd.crosstab(a, b)", "Counts pairs from a and b.")]),
  learn("A part of what?", """Shares are easier to compare. What share of each station's trips are by members?
@""", C('normalize="index"'), image="counts-to-shares",
    code=TRIPS + C2 + 'pd.crosstab(\n    trips["station"],\n    trips["rider"],\n    normalize="index"\n)',
    after=[RUNALL, "At Hospital, 93 percent of the trips are by members. At Harbour it is 45 percent.", "Each row adds up to 1. So read it across."],
    cheat=[('normalize="index"', "Shares of each row.")]),
  learn("Two columns of numbers", """Do more people ride on warm days? Both are numbers, so use correlation. You met it in Data Analysis Intermediate: **r** is a number from -1 to 1. Near 0 means no straight-line link.
@
corr matches the two columns by their row labels. Here the label is the date.""", C("corr"),
    code=TRIPS + C2 + TEMP + C3 + PERDAY + C4 + 'print(round(n.corr(temp), 2))\nrain = w["rain_mm"]\nprint(round(n.corr(rain), 2))',
    after=[RUNALL, "Trips and temperature: r is 0.79. More trips on warm days.", "Trips and rain: r is -0.35. Fewer trips on days with more rain."],
    cheat=[("a.corr(b)", "r for two columns.")]),
  learn("Strong, but why?", """The typical (median) trip is also longer on warm days. Do people ride further when it is warm? Split the riders and look again. A pivot table makes one column of daily medians for each rider.""", image="r-within-groups",
    code=TRIPS + C2 + TEMP + C3 + 'g = trips.groupby("trip_date")\nmid = g["minutes"].median()\nr = mid.corr(temp)\nprint(round(r, 2))' + C4 + 'p = trips.pivot_table(\n    index="trip_date",\n    columns="rider",\n    values="minutes",\n    aggfunc="median"\n)\na = p["Member"].corr(temp)\nb = p["Visitor"].corr(temp)\nprint(round(a, 2))\nprint(round(b, 2))',
    after=[RUNALL, "For all riders together, r is 0.77.", "For members alone it is -0.09, and for visitors alone -0.07. Almost no link.", "So neither group rides longer on warm days. Warm days bring more visitors, and visitors ride longer. It is the same pattern as in Lesson 1."],
    cheat=[("p[\"Member\"].corr(temp)", "r for members only.")], remember=REM[3]),
  quiz("r between trips and rain is -0.35. What does this tell you?", "Days with more rain tend to have fewer trips", "Rain is the only reason for a day with few trips", "Rain makes 35 percent of all the trips disappear", "Rain and the number of trips have no link at all",
    why="r is below zero, so as one goes up, the other tends to go down. It does not say why, and it is not a percentage."),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "0.75", "0.6", "3.0", "1.0", why="Row x has 4 values, and 3 of them are p. 3 of 4 is 0.75.",
    code=PD + 'a = pd.Series(\n    ["x", "x", "x", "x", "y"])\nb = pd.Series(\n    ["p", "p", "p", "q", "q"])\nt = pd.crosstab(\n    a, b, normalize="index"\n)\nt.loc["x", "p"]'),
  gaps("Show the shares of each rider at each station.", TRIPS + C2 + 'pd.[[crosstab]](\n    trips["station"],\n    trips["rider"],\n    [[normalize]]="[[index]]"\n)', ["columns", "merge", "share"], 'normalize="index" turns each row into shares.'),
  task("Your turn: counts for each pair", "Make a table that counts the trips for each **station** (rows) and **rider** (columns).",
    TRIPS + C2 + YOUR, TRIPS + C2 + 'pd.crosstab(\n    trips["station"],\n    trips["rider"]\n)', 'pd.crosstab(trips["station"], trips["rider"]).',
    py("Shows 10 stations and 2 kinds of riders", FRAME + '_last.shape == (10, 2) and int(_last.loc["Hospital", "Visitor"]) == 342 and int(_last.loc["Harbour", "Member"]) == 9758', "Use `pd.crosstab` with the station first and the rider second.")),
  task("Your turn: visitors and temperature", "How strong is r between the number of **visitor** trips on each day and the temperature? The cells above make `temp`. Show r on the last line.",
    TRIPS + C2 + TEMP + C3 + YOUR, TRIPS + C2 + TEMP + C3 + 'r = trips["rider"]\none = trips[r == "Visitor"]\ng = one.groupby("trip_date")\ng.size().corr(temp)', 'Keep the visitor trips, count them per day with groupby and size, then use corr(temp).',
    py("The last line shows r, about 0.88", "abs(float(_last) - 0.885) < 0.006", 'Count the visitor trips for each `trip_date`, then use `.corr(temp)`.')),
  task("Spot the bug: the wrong way round", "The question is: of the trips at **each station**, what share are by members? This code answers a different question. Fix cell 2.",
    TRIPS + C2 + 'pd.crosstab(\n    trips["station"],\n    trips["rider"],\n    normalize="columns"\n)', TRIPS + C2 + 'pd.crosstab(\n    trips["station"],\n    trips["rider"],\n    normalize="index"\n)', "Which way should the shares add up to 1?",
    py("Each station's row adds up to 1", FRAME + 'abs(float(_last.loc["Hospital", "Member"]) - 0.9264) < 0.001 and abs(float(_last.loc["Harbour", "Member"]) - 0.4468) < 0.001', 'Use `normalize="index"`.')),
  db="trips.csv.gz weather.csv"),

lesson("time-resample-and-rolling", "Time: resample and rolling", "Use real dates to follow days, weeks and months, without losing the empty days.",
  learn("Dates as row labels", """To follow time, pandas needs real dates. Tell it when you open the file. Then make the dates the row labels.
@
@""", C("parse_dates", "Date index"),
    code=TIME + C2 + 'len(t.loc["2026-07"])',
    after=[RUNALL, "July 2026 had 5,702 trips. `len` counts them.", "With real dates as labels, `loc` takes a whole month."],
    cheat=[("parse_dates=[", "Columns that hold dates."), ('t.set_index("trip_date")', "Dates as row labels."), ('t.loc["2026-07"]', "All rows of July 2026.")]),
  learn("Dates that are only text", """resample works only when the row labels are real dates. This code skips that step.
This example stops on purpose.""",
    code=TRIPS + C2 + 'trips.resample("D").size()',
    after=[RUNALL + " It stops.", "Read the yellow box. Use `parse_dates`, then `set_index`, as above."], stops="TypeError"),
  learn("Days, weeks and months", """Group the rows by a time step. `"D"` means days, `"W"` means weeks and `"MS"` means months.
@
The label of a week is its last day, a Sunday.""", C("resample"),
    code=TIME + C2 + 't.resample("W").size().tail(3)',
    after=[RUNALL, "The last week has 86 trips, and the week before 801.", "That is not a crash. The data ends on a Monday, so this week has one day."],
    cheat=[('t.resample("D").size()', "Trips on each day."), ('t.resample("W")', "Weeks."), ('t.resample("MS")', "Months.")]),
  learn("The days that are not there", """Lighthouse was closed for building work. Count its days in two ways.""", image="empty-days",
    code=TIME + C2 + 's = t["station"]\none = t[s == "Lighthouse"]\ng = one.groupby("trip_date")\nprint(len(g.size()))' + C3 + 'r = one.resample("D")\ndays = r.size()\nprint(len(days))\nprint((days == 0).sum())',
    after=[RUNALL, "groupby finds 657 days, and resample 699.", "The 42 missing days are 13 April to 24 May 2026, when the station was closed.", "resample shows them with 0."],
    cheat=[('one.resample("D")', "Also the days with 0.")]),
  learn("Did it come back?", """After the work, did people ride from Lighthouse again? Compare June to November in both years. Then check the other stations, so you know that it is not the whole city.""",
    code=TIME + C2 + 's = t["station"]\none = t[s == "Lighthouse"]\na = "2026-06", "2026-11"\nb = "2025-06", "2025-11"\nnew = one.loc[a[0]:a[1]]\nold = one.loc[b[0]:b[1]]\nprint(len(new), len(old))' + C3 + 'rest = t[s != "Lighthouse"]\nx = rest.loc[a[0]:a[1]]\ny = rest.loc[b[0]:b[1]]\nprint(len(x) / len(y) - 1)',
    after=[RUNALL, "From June to November 2026, Lighthouse had 2,116 trips. A year before, it had 3,000. That is 29 percent fewer.", "The other stations together had 3 percent more."],
    cheat=[('one.loc[a[0]:a[1]]', "June to November 2026.")]),
  learn("A smoother line", """The number of trips jumps from day to day. A mean of the last 7 days makes it calmer.
@
For the first 6 days there are not 7 days yet, so the result is empty.""", C("rolling"), image="rolling-window",
    code=TIME + C2 + 'day = t.resample("D").size()\ny = day.loc["2025"]\nr = y.rolling(7).mean()\nr.head(7)' + C3 + 'y.sort_values(\n    ascending=False\n).head(1)' + C4 + 'r.sort_values(\n    ascending=False\n).head(1)',
    after=[RUNALL, "The first 6 values are NaN.", "In 2025, the top day was 28 July, with 263 trips.", "The best 7 days ended on 21 July, with 205 trips a day."],
    cheat=[("day.rolling(7).mean()", "Mean of 7 rows at a time.")]),
  learn("A month that sticks out", """`resample` also works with `agg`. Look at the mean and the median of the minutes for each month of 2026.""",
    code=TIME + C2 + 'y = t.loc["2026"]\nm = y["minutes"]\nr = m.resample("MS")\nr.agg(["mean", "median"])',
    after=[RUNALL, "In July 2026, the mean trip jumps to 31.4 minutes, but the median stays at 23.", "Something is odd in July. You find out what in the next lesson."],
    cheat=[('m.resample("MS")', "Minutes for each month.")], remember=REM[4]),
  quiz("A station was closed for one week. What does resample(\"D\").size() show for those days?", "A 0 for each of the days", "Nothing: the days are left out", "NaN for each of the days", "The usual number of trips",
    why="resample keeps every day in the range. A day with no rows has the count 0."),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "4.0", "6.0", "3.0", "2.0", why="The window holds the last 3 rows: 2, 4 and 6 for position 2. Their mean is 4.",
    code=PD + 's = pd.Series(\n    [2, 4, 6, 8]\n)\ns.rolling(3).mean()[2]'),
  gaps("Open the file with real dates and count the trips of each month.", HEAD + 't = pd.read_csv(\n    "trips.csv",\n    [[parse_dates]]=["trip_date"]\n)\nt = t.[[set_index]]("trip_date")\nt.[[resample]]("MS").size()', ["dates", "groupby", "rolling"], "parse_dates reads real dates, set_index makes them labels, and resample groups by month."),
  task("Your turn: the months of 2025", "Show the number of trips in **each month of 2025**. Open the file as in the lesson.",
    TIME + C2 + YOUR, TIME + C2 + 'm = t.resample("MS").size()\nm.loc["2025"]', 'Use t.resample("MS").size(), then .loc["2025"].',
    py("Shows the 12 months of 2025", SERIES + 'len(_last) == 12 and int(_last.sum()) == 51500 and int(_last.iloc[0]) == 2771', 'Count with `resample("MS").size()`, then keep 2025 with `.loc["2025"]`.')),
  task("Your turn: the closed days", "On how many days did Lighthouse have **no** trips? The cell above makes the table `one` with its trips. Show the number.",
    TIME + C2 + 's = t["station"]\none = t[s == "Lighthouse"]' + C3 + YOUR, TIME + C2 + 's = t["station"]\none = t[s == "Lighthouse"]' + C3 + 'd = one.resample("D").size()\n(d == 0).sum()', 'Count per day with resample("D"), then count the zeros with (d == 0).sum().',
    py("The last line shows 42", "int(_last) == 42", 'Use `resample("D").size()` on `one`, then count the days that are 0.')),
  task("Spot the bug: the window is in the wrong order", "This code should show the mean of the 7 days that ended on 21 July 2025: about 205. It shows a different number. Fix cell 2.",
    TIME + C2 + 'day = t.resample("D").size()\ny = day.loc["2025"]\ns = y.sort_values(\n    ascending=False\n)\nr = s.rolling(7).mean()\nr.loc["2025-07-21"]', TIME + C2 + 'day = t.resample("D").size()\ny = day.loc["2025"]\nr = y.rolling(7).mean()\nr.loc["2025-07-21"]', "rolling follows the order of the rows. In which order are they here?",
    py("The last line shows about 205", "abs(float(_last) - 204.57) < 0.05", "Do not sort by size. Use `rolling` on the days in date order.")),
  db="trips.csv.gz"),

lesson("outliers-and-odd-days", "Outliers and Odd Days", "Find the odd values, look for the reason and decide what to do with them.",
  learn("The fence finds too much", """In Data Analysis Intermediate, you met the **fence**. First take the middle half of the values: it goes from Q1 (quantile 0.25) to Q3 (quantile 0.75). The fence is Q3 plus 1.5 times the width of this middle half. A value past it is an **outlier**: far from the others.""", image="fence-or-list",
    code=TRIPS + C2 + 'm = trips["minutes"]\nq1 = m.quantile(0.25)\nq3 = m.quantile(0.75)\nfence = q3 + 1.5 * (q3 - q1)\nfence' + C3 + 'out = trips[m > fence]\nprint(len(out))\nout["rider"].value_counts()',
    after=[RUNALL, "The fence is 63 minutes, and 4,184 trips are above it.", "4,174 of them are by visitors, and nearly all are normal long rides.", "So the fence alone does not find the problem."],
    cheat=[("fence = q3 + 1.5 * (q3 - q1)", "The upper fence.")]),
  learn("Sort and look", """A sorted list is often better. Put the longest trips at the top and read down the list.""",
    code=TRIPS + C2 + 'top = trips.sort_values(\n    "minutes", ascending=False\n)\ncols = [\n    "station", "rider",\n    "trip_date", "minutes"\n]\ntop[cols].head(16)',
    after=[RUNALL, "14 trips take from 1,215 to 1,433 minutes.", "Then there is nothing until 274. This gap is the clue."],
    cheat=[("ascending=False", "Biggest first.")]),
  learn("Where, when and who?", """Look at the odd trips as a group. Where did they start? When? With which bikes and which riders?""",
    code=TRIPS + C2 + 'odd = trips[\n    trips["minutes"] > 1200\n]\nprint(len(odd))\nprint(odd["station"].unique())\nprint(odd["trip_date"].min())\nprint(odd["trip_date"].max())\nb = odd["bike_id"]\nprint(b.nunique())\nodd["rider"].value_counts()',
    after=[RUNALL, "All 14 start at Market, from 6 to 16 July 2026.", "They use 14 different bikes, and there are both kinds of riders.", "The bike and the rider change. The station does not."],
    cheat=[('odd["station"].unique()', "Which stations are there.")]),
  learn("Look for the reason", """The data cannot tell you why. Look outside it. The station team keeps a list of what happened.
@""", C("Log"),
    code=TRIPS + C2 + LOG + '\ns = log["station"]\nlog[s == "Market"]',
    after=[RUNALL, "From 6 July, the locks did not close. Bikes were back, but the computer did not know it.", "The locks were repaired on 17 July."],
    cheat=[('log[s == "Market"]', "Notes about Market.")]),
  learn("The trips are real, the minutes are wrong", """The rides happened, so keep the rows. Only the minutes are wrong, so make them empty, in a new column.
@""", C("np.nan"),
    code=NP + 'trips = pd.read_csv(\n    "trips.csv"\n)\n' + C2 + CLEAN + C3 + 's = trips["station"]\nmk = s == "Market"\nx = trips[mk]\nprint(len(x))\nprint(x["minutes"].mean())\nprint(x["clean"].mean())\nprint(x["minutes"].median())\nprint(x["clean"].median())',
    after=[RUNALL, "Market still has 10,200 trips.", "Its mean goes from 26.4 to 24.6 minutes. Its median stays at 19.", "Say what you did: 14 values made empty, because the locks did not close."],
    cheat=[("np.where(bad, np.nan, m)", "Empty where bad is True.")]),
  learn("Odd days: what is usual?", """A day can be odd too. To see it, you need to know what is usual.
@
Here the usual value is the mean of 7 days: the day itself and the 6 days before it. A day is odd if it has less than 60 percent of that.""", C("Usual value"),
    code=TIME + C2 + WEATHER + C3 + 'day = t.resample("D").size()\nusual = day.rolling(7).mean()\nodd = day < usual * 0.6\nbad = odd.loc["2025"]\nprint(bad.sum())' + C4 + 'dates = bad[bad].index\nrain = w.loc[dates, "rain_mm"]\nprint((rain > 0).sum())\ny = w.loc["2025"]\nwet = y["rain_mm"] > 0\nprint(wet.sum())',
    after=[RUNALL, "In 2025, 12 days had fewer than 60 percent of the usual trips.", "It rained or snowed on all 12. In the whole year, that happened on 112 of 365 days."],
    cheat=[("usual = day.rolling(7).mean()", "The usual value."), ("day < usual * 0.6", "Odd days.")]),
  learn("The quietest day", """Which day was the quietest in 2025? Compare it with the usual value, then read the log.""",
    code=TIME + C2 + LOG + C3 + 'day = t.resample("D").size()\nusual = day.rolling(7).mean()\nquiet = day.loc["2025"]\nquiet.sort_values().head(1)' + C4 + 'usual.loc["2025-01-14"]' + C5 + 'd = log["date"]\nlog[d == "2025-01-14"]',
    after=[RUNALL, "14 January had 32 trips. Usual was 86.", "The log says snow. Now the number has a reason."],
    remember=REM[5]),
  quiz("A value is far from all the others. What do you do first?", "Ask where, when and who, then look for a reason", "Delete the row, so that the mean is right again", "Put the median in its place and say nothing", "Keep it, because big values are always true",
    why="A strange value can be a mistake or a real event. Find out which, before you change anything."),
  quiz("Predict: which number will this code show? Choose, then run it to check.", "15.0", "410.0", "10.0", "nan", why="1200 is over 1000, so it becomes empty. The mean of 10 and 20 is 15.",
    code=PD + 'import numpy as np\nm = pd.Series([10, 20, 1200])\nc = pd.Series(np.where(\n    m > 1000, np.nan, m\n))\nc.mean()'),
  gaps("Make the wrong minutes empty in a new column.", NP + 'trips = pd.read_csv(\n    "trips.csv"\n)\n' + C2 + 'm = trips["minutes"]\nbad = m > 1200\ntrips["clean"] = np.[[where]](\n    bad, np.[[nan]], m\n)\ntrips["clean"].[[count]]()', ["size", "zero", "drop"], "np.where picks the empty value where bad is True, and the old value everywhere else."),
  task("Your turn: who has the long trips?", "Which stations have the most trips above 63 minutes? Show the number for each station.",
    TRIPS + C2 + YOUR, TRIPS + C2 + 'long = trips[\n    trips["minutes"] > 63\n]\nlong["station"].value_counts()', 'Keep the trips with minutes > 63, then use value_counts() on "station".',
    py("Shows the numbers for the 10 stations", SERIES + 'len(_last) == 10 and int(_last.sum()) == 4184 and int(_last["Harbour"]) == 1327', 'Filter with `trips["minutes"] > 63`, then count the stations.')),
  task("Your turn: clean the Market trips", "Make a new column `clean`: the same as `minutes`, but empty for the trips over 1,200 minutes. Keep the column `minutes`. On the last line, show the mean of `clean` at Market.",
    NP + 'trips = pd.read_csv(\n    "trips.csv"\n)\n' + C2 + YOUR, NP + 'trips = pd.read_csv(\n    "trips.csv"\n)\n' + C2 + CLEAN + '\ns = trips["station"]\nmk = s == "Market"\ntrips[mk]["clean"].mean()', 'np.where(bad, np.nan, trips["minutes"]), then the mean of the Market rows.',
    py("clean has 14 more gaps, and minutes is unchanged", '"clean" in trips.columns and int(trips["clean"].count()) == 99486 and len(trips) == 100000 and trips["minutes"].max() == 1433', "Make the new column `clean` with `np.where`, and keep `minutes` as it is."),
    py("The last line shows about 24.6", "abs(float(_last) - 24.58) < 0.05", 'Take the Market rows and use `["clean"].mean()`.')),
  task("Spot the bug: 14 trips are gone", "Market had 10,200 trips, and it should still have them all after cleaning. This code takes the odd trips out, and rows are lost. Make the wrong minutes **empty** instead.",
    NP + 'trips = pd.read_csv(\n    "trips.csv"\n)\n' + C2 + 'm = trips["minutes"]\ntrips = trips[~(m > 1200)]\ns = trips["station"]\nmk = s == "Market"\nmk.sum()', NP + 'trips = pd.read_csv(\n    "trips.csv"\n)\n' + C2 + CLEAN + '\ns = trips["station"]\nmk = s == "Market"\nmk.sum()', "Keep every row. Change only the values that are wrong.",
    py("Market keeps 10,200 trips", "int(_last) == 10200 and len(trips) == 100000", "Do not remove rows."),
    py("The 14 wrong values are empty", "any(int(trips[c].count()) == 99486 for c in trips.columns)", "Use `np.where(bad, np.nan, m)` for the wrong values."), wrong=[NP + 'trips = pd.read_csv(\n    "trips.csv"\n)\n' + C2 + 's = trips["station"]\nmk = s == "Market"\nmk.sum()']),
  db="trips.csv.gz weather.csv log.csv"),

lesson("write-down-what-you-found", "Write Down What You Found", "Turn your numbers into a clear sentence that the code writes, and say what you do not know.",
  learn("A sentence, not a number", """“28.0” tells nobody anything. Write a sentence with the number, what it compares with and what you saw.
@""", C("Finding"), image="finding-parts",
    code=TRIPS + C2 + WEEKEND + "\n" + VIS + C3 + 'g = trips.groupby("weekend")\ng["minutes"].mean()' + C4 + 'g["visitor"].mean()',
    after=[RUNALL, "Trips take 28.0 minutes at the weekend and 24.6 on weekdays.", "Visitors make 48% of the weekend trips and 35% of the weekday trips."],
    cheat=[('g["visitor"].mean()', "Share of visitors.")]),
  learn("Let the code write the numbers", """An f-string puts values into text. After a colon you can say how the number should look: `.1f` means one decimal, `.0%` means a percent with no decimals, and `,` puts a comma between the thousands.
@""", C("Number format"),
    code=TRIPS + C2 + WEEKEND + "\n" + VIS + C3 + 'g = trips.groupby("weekend")\nm = g["minutes"].mean()\nv = g["visitor"].mean()\na = m.loc[True]\nb = m.loc[False]\np = v.loc[True]\nq = v.loc[False]' + C4 + 'print(\n    f"Weekend: {a:.1f} min, "\n    f"weekdays: {b:.1f} min."\n)\nprint(\n    f"Visitors: {p:.0%} "\n    f"at weekends, {q:.0%} "\n    "on weekdays."\n)',
    after=[RUNALL, "The code writes 28.0 and 24.6 minutes, and 48% and 35% visitors.", "If the data changes, the sentence changes with it."],
    cheat=[('f"{a:.1f}"', "One decimal."), ('f"{p:.0%}"', "A percent."), ('f"{n:,}"', "Thousands with commas.")]),
  learn("A typed number does not move", """What if you type the number yourself? It looks the same today. Then the data changes, and the sentence is wrong.
@""", C("Typed number"),
    code=TRIPS + C2 + 's = trips["station"]\nmk = s == "Market"\nn = len(trips[mk])\nprint("Trips: 100,000")\nprint(f"Trips: {n:,}")',
    after=[RUNALL, "The code now looks only at Market. The typed line still says 100,000.", "The f-string says 10,200."],
    cheat=[('print(f"Trips: {n:,}")', "The code writes the number.")]),
  learn("What you do not know", """Say what the data cannot tell you. There are more visitors at the weekend, but the data does not say why. A finding with its limits is a good finding.
Before you send it, press **Run all**. Then every number comes from the cells in order.""",
    code=TRIPS + C2 + VIS + C3 + 's = trips["visitor"].mean()\nprint(f"Visitors: {s:.0%}.")\nprint("We do not know why.")',
    after=[RUNALL, "It says 39% visitors, and that the reason is not known."],
    remember=REM[6]),
  quiz("Which sentence is a good finding?", "48% of weekend trips are by visitors, and 35% on weekdays", "Weekends are very different from the other days of the week", "There are lots of visitors, which is a very interesting fact", "The data shows that people simply love riding at weekends",
    why="It says what was seen, how big it is and what it was compared with."),
  quiz("Predict: which text will this code show? Choose, then run it to check.", "48%", "47%", "0.48", "0%", why=".0% multiplies by 100, rounds to no decimals and adds the percent sign.",
    code='p = 0.478\nprint(f"{p:.0%}")'),
  gaps("Write each number with the right format.", 'a = 27.964\np = 0.478\nn = 100000\nprint(f"{a:[[.1f]]} minutes")\nprint(f"{p:[[.0%]]} visitors")\nprint(f"{n:[[,]]} trips")', [".0f", "%", ";"], ".1f gives one decimal, .0% a percent and , commas between the thousands."),
  task("Your turn: the weekend share", "Print one sentence with the share of visitors at the weekend, as a percent with no decimals. The cells above make `g`. Let the code write the number.",
    TRIPS + C2 + WEEKEND + "\n" + VIS + '\ng = trips.groupby("weekend")' + C3 + YOUR, TRIPS + C2 + WEEKEND + "\n" + VIS + '\ng = trips.groupby("weekend")' + C3 + 'p = g["visitor"].mean()[True]\nprint(f"Visitors: {p:.0%}.")', 'p = g["visitor"].mean()[True], then print an f-string with {p:.0%}.',
    py("Prints 48%", '"48%" in _out', "Print the share of visitors at the weekend, which is 48%."), has("The code writes the number", r"\{[^{}]*:\.0%\}", "Put the number in an f-string with `:.0%`.")),
  task("Your turn: a finding about Harbour", "What share of **all** trips start at Harbour? Print one sentence with the word Harbour and the share as a percent with no decimals.",
    TRIPS + C2 + YOUR, TRIPS + C2 + 's = trips["station"]\np = (s == "Harbour").mean()\nprint(f"Harbour: {p:.0%}")', '(trips["station"] == "Harbour").mean() is the share. Print it with {p:.0%}.',
    py("Prints a sentence with Harbour and 22%", '"Harbour" in _out and "22%" in _out', "The sentence needs the word Harbour and the share, 22%."), has("The code writes the number", r"\{[^{}]*:\.0%\}", "Put the number in an f-string with `:.0%`.")),
  task("Spot the bug: the wrong station's number", "The code looks at Market, but the sentence still has the number for Harbour. Fix the print line so that the code writes the number.",
    TRIPS + C2 + 's = trips["station"]\nmk = s == "Market"\nn = len(trips[mk])\nprint("Market: 21,842 trips")', TRIPS + C2 + 's = trips["station"]\nmk = s == "Market"\nn = len(trips[mk])\nprint(f"Market: {n:,} trips")', "Which variable holds the number of Market trips?",
    py("Prints 10,200 for Market", '"10,200" in _out', "Print the number of Market trips, with a comma."), has("The code writes the number", r"\{[^{}]+:,\}", "Use an f-string with `:,` after the variable.")),
  db="trips.csv.gz"),
]

# ---------- Quiz and project ----------

CELL1 = HEAD + 't = pd.read_csv(\n    "trips.csv",\n    parse_dates=["trip_date"]\n)\nt = t.set_index("trip_date")'
P1 = CELL1 + C2 + 'n = t.resample("MS").size()\nold = n.loc["2025-08-01"]\nnew = n.loc["2026-08-01"]\nprint(old, new)\n(new - old) / old * 100'
P2 = P1 + C3 + 'day = t.resample("D").size()\naug = day.loc["2026-08"]\naug.sort_values(\n    ascending=False\n).head(3)'
P3 = P2 + C4 + 'a = t.loc["2026-08"]\ntop = a.index == "2026-08-15"\nv = a["rider"] == "Visitor"\nprint(v[top].mean())\nprint(v[~top].mean())\na[top]["station"].nunique()'
P4 = P3 + C5 + 'log = pd.read_csv("log.csv")\nd = log["date"]\nlog[d >= "2026-08-01"]'
P4 = P4.replace('log[d >= "2026-08-01"]', 'aug_log = d.str.startswith(\n    "2026-08"\n)\nlog[aug_log]')
P5 = P4 + C6 + 'last = day.loc["2025-08"]\nf = aug.index == "2026-08-15"\nrest = aug[~f]\nprint(len(last), len(rest))\nprint(last.mean())\nprint(rest.mean())'
P6 = P5 + C7 + 'w = pd.read_csv(\n    "weather.csv",\n    parse_dates=["date"]\n)\nw = w.drop_duplicates()\nw = w.set_index("date")\nw["wet"] = w["rain_mm"] > 0\nm = w.resample("MS").agg(\n    wet=("wet", "sum"),\n    temp=("max_temp", "mean")\n)\nm.loc[["2025-08", "2026-08"]]'
S = "The Strange August %d of 7: "

lessons.append(lesson("the-strange-august", "Quiz and Project: The Strange August", "Check what you know, then test a manager's claim about August 2026.",
  learn("Section 5 in a nutshell", """- **Plan:** write the question and your guess, check the data, and split what you find.
- **One and two columns:** shares, quantiles and `pd.cut`; `crosstab` and `corr`.
- **Time:** `resample` for days, weeks and months, and `rolling` for a calmer line.
- **Odd values:** look at where, when and who, then find a reason outside the data.
- **Report:** let the code write the numbers, and say what you do not know.
First answer six quiz questions. Then do the project."""),
  quiz("You find a difference between two groups. What do you check next?", "Whether it stays when you split by another column", "Whether it gets bigger when you sort the table", "Whether the column names are written in capitals", "Whether the file is bigger than the last one",
    why="A difference can come from the mix of another group, such as more visitors at weekends."),
  quiz("Which code gives each station's share of the trips?", 't["station"].value_counts(normalize=True)', 't["station"].value_counts(ascending=True)', 't["station"].quantile(0.5, normalize=True)', 'pd.cut(t["station"], [0, 15, 30, 60, 1500])',
    why="normalize=True turns counts into shares."),
  quiz("You want r for the trips per day and the temperature. Which tool do you use?", "corr", "crosstab", "resample", "rolling", why="corr works out r for two columns of numbers."),
  quiz("A station was closed for some days. Which tool shows those days with 0?", "resample", "groupby", "sort_values", "value_counts", why="resample keeps every day. groupby leaves out a day with no trips."),
  quiz("The fence marks thousands of long trips. What do you do?", "Sort them and look at the biggest ones", "Delete all of them, so that the mean is right", "Change each of them to the median trip", "Stop, because the data cannot be used",
    why="The fence alone does not find the problem. Sorting shows where the real odd values are."),
  tf("A number that you typed by hand in a sentence changes when the data changes.", False, "A typed number stays the same. Let the code write it."),
  task(S % 1 + "two Augusts (2 marks)", "The manager says: **“August 2026 had 6% more trips than August 2025. The new posters work!”** Is that right?\nOpen **trips.csv** with real dates. How many trips did each of the two Augusts have, and how many percent more is that?\n- Print both numbers.\n- On the last line, show how many percent more August 2026 had.",
    HEAD + C2 + "# Step 1", P1, 'Use parse_dates and set_index. Then resample("MS").size() and loc for each August.',
    py("Prints the trips of both Augusts (1 mark)", '"5493" in _out.replace(",", "") and "5808" in _out.replace(",", "")', "Print the trips of August 2025 and of August 2026."), py("The last line shows about 5.7 percent (1 mark)", "abs(float(_last) - 5.73) < 0.1", "Work out `(new - old) / old * 100` and put it on the last line."), project=True),
  task(S % 2 + "the busiest days (1 mark)", "Count the trips of each day. Show the **three busiest days of August 2026** on the last line.",
    P1 + C3 + "# Step 2", P2, 'resample("D").size(), then .loc["2026-08"], sort_values(ascending=False) and head(3).',
    py("Shows the three biggest days (1 mark)", 'sorted(int(x) for x in (_last.select_dtypes("number").values.ravel() if _last.ndim == 2 else _last.values)) == [249, 266, 437]', "Sort the days of August 2026 from biggest to smallest and keep three."), project=True),
  task(S % 3 + "who and where? (2 marks)", "Who rode on the top day, and where?\n- Print the share of visitors on the top day.\n- Print their share on the other days of August 2026.\n- On the last line, show the number of stations used on the top day.",
    P2 + C4 + "# Step 3", P3, 'Take t.loc["2026-08"]. Make a mask for the top day and one for visitors, and take means. Use nunique() for stations.',
    py("Prints both shares of visitors (1 mark)", f'any(abs(x - 0.7) < 0.006 or abs(x - 70) < 0.6 for x in {OUT_N}) and any(abs(x - 0.497) < 0.006 or abs(x - 49.7) < 0.6 for x in {OUT_N})', "Print the mean of the visitor mask, on the top day and on the other days."), py("The last line shows 10 stations (1 mark)", "int(_last) == 10", "Count the different stations of the top day with `nunique()`."), project=True),
  task(S % 4 + "the log (1 mark)", "Open **log.csv**. Show the notes of August 2026 on the last line.",
    P3 + C5 + "# Step 4", P4, 'Read log.csv, then keep the rows where date starts with "2026-08".',
    py("Shows the two notes of August 2026 (1 mark)", 'len(_last) == 2 and "City festival" in str(_last.values) and "New posters" in str(_last.values)', "Keep only the rows of August 2026. There are two of them."), project=True),
  task(S % 5 + "compare fairly (2 marks)", "Work out the **mean trips a day** in both Augusts, **without the festival day**. Print the number of days and the two means.",
    P4 + C6 + "# Step 5", P5, 'Take day.loc["2025-08"] and the days of August 2026 except the festival day. Use len() and mean().',
    py("August 2025 has 177.2 trips a day (1 mark)", f'any(abs(x - 177.19) < 0.06 for x in {ALL_N})', "Print the mean of the days of August 2025."), py("August 2026 without the festival day has 179.0 (1 mark)", f'any(abs(x - 179.03) < 0.06 for x in {ALL_N})', "Leave out 15 August 2026, then print the mean."), project=True),
  task(S % 6 + "the weather (1 mark)", "Was the weather different? Call the weather table `w`, with each day only once. Count the wet days and work out the mean temperature for both Augusts. A wet day has `rain_mm` over 0.",
    P5 + C7 + "# Step 6", P6, 'Read weather.csv with parse_dates and drop_duplicates(). Then resample("MS") and agg.',
    py("w has each day once", "len(w) == 699", "The file has one week twice. With it, August 2026 has 38 rows and 17 wet days. Use `w.drop_duplicates()`."),
    py("Shows 13 and 14 wet days and the temperatures (1 mark)", f'all(any(x == n for x in {ALL_N}) for n in (13, 14)) and all(any(abs(x - n) < 0.06 for x in {ALL_N}) for n in (21.45, 21.26))', "Show the wet days and the mean `max_temp` of both Augusts. If August 2026 shows 38 rows or 17 wet days, take the duplicates out first."), project=True,
    wrong=[P6.replace("w = w.drop_duplicates()\n", "")]),
  quiz("The Strange August, step 7 of 7 (1 mark). Which sentence can you send to the manager?", "August 2026 had 6% more trips, but most of the extra trips came on the festival day. Without it, both months had about 178 trips a day.",
    "August 2026 had 6% more trips. The new posters brought more riders on every day of the month, not only on the festival day.",
    "August 2026 was worse than August 2025. Without the festival day it had only 5,371 trips, and the year before it had 5,493.",
    "The 437 trips on 15 August must be a mistake. Without them, nothing in August 2026 was different from the year before.",
    why="Without the festival day, the two months differ by only 2 trips a day. The totals 5,371 and 5,493 are not a fair comparison, because one has 30 days and the other 31. And 437 is not a mistake: all ten stations were busy, and the log names the festival.", project=True),
  learn("Well done!", "You checked a claim, split the numbers, compared fairly and looked for the reason outside the data. Add up your marks: the project has 10.\nWhat we still do not know: perhaps some people came to the festival because of a poster. The data cannot tell us.\nIn Section 6, you draw charts, so that others can see what you found."),
  db="trips.csv.gz weather.csv log.csv"))

# ---------- Notes ----------

START = "Click **Try it** and press **Run all**. "
notes = {"title": "Section 5 notes: Explore the Data",
 "summary": "Step-by-step notes for Section 5: plan an exploration, one and two columns, resample and rolling, outliers and findings in pandas, with diagrams, examples, common mistakes and practice tasks.",
 "concepts": [
  concept("plan", "plan-an-exploration", "Plan an exploration", "Look at data with an open question. Write your guess first, and **split** every difference that you find.", C("Exploration", "Guess first", "Split"),
    ["Write the question and your guess.", "Check the rows, the dates and the gaps.", "Work out the numbers for the groups.", "Split them by another column.", "Say what changed, and what stayed."], ["guess-then-check", "split-vanishes"],
    ("weekdays and weekends", START + "Then add `\"station\"` to the list of keys and look.", TRIPS + C2 + WEEKEND + C3 + 'keys = ["weekend", "rider"]\ng = trips.groupby(keys)\ng["minutes"].mean()', ["The riders ride as long at the weekend as on weekdays.", "Only the mix of riders changes."]),
    [('day > 5', "This counts only Sunday.", "day > 4"), ('groupby("weekend", "rider")', "Put two keys in a list.", 'groupby(\n    ["weekend", "rider"]\n)'), ('d.dt.dayofweek()', "dayofweek has no brackets.", "d.dt.dayofweek")], REM[1],
    ("Easy", "The first and last date", "What are the first and last dates of the trips?", TRIPS + C2 + YOUR, TRIPS + C2 + 'd = trips["trip_date"]\nprint(d.min())\nprint(d.max())', ["Dates written year first sort in the right order.", "So min and max work on the text."]),
    ("Medium", "Trips at the weekend", "What share of the trips are made at the weekend?", TRIPS + C2 + YOUR, TRIPS + C2 + WEEKEND + '\ntrips["weekend"].mean()', ["The mean of True and False is the share of True.", "About a quarter of all trips."]), db="trips.csv.gz"),
  concept("one-column", "one-column-at-a-time", "One column", "Look at the **distribution** of one column: which values it has, and how often.", C("Distribution", "normalize=True", "quantile", "pd.cut"),
    ["For words, use value_counts with normalize=True.", "For numbers, look at the quantiles.", "Choose edges for groups with pd.cut.", "Check the last edge.", "Count the gaps before and after."], ["minutes-shape", "cut-edges"],
    ("groups of minutes", START + "Then change the edges and watch the counts.", TRIPS + C2 + 'm = trips["minutes"]\nedges = [0, 15, 30, 60, 1500]\nnames = [\n    "short", "medium",\n    "long", "very long"\n]\ng = pd.cut(\n    m, edges, labels=names\n)\ng.value_counts(sort=False)', ["labels gives each group a name.", "Four groups need five edges and four labels."]),
    [("quantile(95)", "quantile needs a share from 0 to 1.", "quantile(0.95)"), ("pd.cut(m, [0, 30, 15])", "Write the edges from small to big.", "pd.cut(m, [0, 15, 30])"), ('labels=["a", "b"]', "Three groups need three labels.", 'labels=["a", "b", "c"]')], REM[2],
    ("Easy", "Longest 1 percent", "Which value do 99 percent of the trips stay below?", TRIPS + C2 + YOUR, TRIPS + C2 + 'm = trips["minutes"]\nm.quantile(0.99)', ["99 percent is 0.99.", "The few trips above it are the longest."]),
    ("Medium", "Share of bikes", "What share of the trips did each of the top 5 bikes make?", TRIPS + C2 + YOUR, TRIPS + C2 + 'b = trips["bike_id"]\ns = b.value_counts(\n    normalize=True\n)\ns.head()', ["value_counts sorts from big to small.", "With 245 bikes, each share is small."]), db="trips.csv.gz"),
  concept("two-columns", "two-columns-together", "Two columns", "Choose the tool by the kind of the two columns: **crosstab**, **groupby** or **corr**.", C("crosstab", 'normalize="index"', "corr"),
    ["Ask what kind each column is.", "Words and words: crosstab.", "Words and numbers: groupby.", "Numbers and numbers: corr.", "Split a strong r and look again."], ["counts-to-shares", "r-within-groups"],
    ("stations and riders", START + "Then take away `normalize` and compare.", TRIPS + C2 + 'pd.crosstab(\n    trips["station"],\n    trips["rider"],\n    normalize="index"\n)', ["Each row adds up to 1.", "Hospital has the biggest share of members."]),
    [("crosstab(a, b)", "crosstab belongs to pandas: write pd.", "pd.crosstab(a, b)"), ("t.corr()", "corr needs numbers. Choose number columns.", "t.corr(\n    numeric_only=True\n)"), ('normalize="rows"', "The word for rows is index.", 'normalize="index"')], REM[3],
    ("Easy", "Repairs and cost", "Each repair has a `problem` and a `cost`. Which tool shows the mean cost for each problem?", HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + YOUR, HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + 'g = r.groupby("problem")\ng["cost"].mean()', ["Words and numbers: groupby.", "One mean for each problem."]),
    ("Challenge", "Rain and visitors", "Find r between the number of **visitor** trips per day and the rain.", TRIPS + C2 + TEMP + C3 + YOUR, TRIPS + C2 + TEMP + C3 + 'r = trips["rider"]\none = trips[r == "Visitor"]\ng = one.groupby("trip_date")\ng.size().corr(w["rain_mm"])', ["corr matches the days by date.", "r is below zero: rain goes with fewer visitors."]), db="trips.csv.gz weather.csv repairs.csv"),
  concept("time", "time-resample-and-rolling", "Follow time", "With real dates as row labels, **resample** groups by time and **rolling** makes a moving window.", C("parse_dates", "Date index", "resample", "rolling"),
    ["Open the file with parse_dates.", "Make the dates the row labels.", "Choose the step: D, W or MS.", "Check whether the first and last step are full.", "Sort by date before rolling."], ["empty-days", "rolling-window"],
    ("trips each month", START + "Then change `MS` into `W` and look at the ends.", TIME + C2 + 't.resample("MS").size()', ["One row for each month.", "The label is the first day of the month."]),
    [('resample("M")', "pandas does not know this word. Use MS.", 'resample("MS")'), ('resample("D")', "Without real dates as labels, this stops.", 't.set_index("trip_date")'), ("rolling(7)", "A window needs a tool.", "rolling(7).mean()")], REM[4],
    ("Easy", "Trips in one month", "How many trips were made in March 2025?", TIME + C2 + YOUR, TIME + C2 + 'len(t.loc["2025-03"])', ["loc takes a whole month.", "Write the year and the month."]),
    ("Medium", "Weekly at Park", "Count the trips of Park for each week of 2025. Show the first five weeks.", TIME + C2 + YOUR, TIME + C2 + 'one = t[\n    t["station"] == "Park"\n]\nw = one.resample("W").size()\nw.loc["2025"].head()', ["Each label is a Sunday.", "The first week has only 5 days, because the year starts on a Wednesday."]), db="trips.csv.gz"),
  concept("outliers", "outliers-and-odd-days", "Odd values", "An odd value can be a mistake or a real event. Ask **where, when and who**, then look for the reason.", C("Usual value", "Log", "np.nan"),
    ["Sort and look at the top.", "Ask where, when and who.", "Read the log, or ask a person.", "Wrong value: make it empty. Real: keep it.", "Say how many you changed."], ["fence-or-list"],
    ("the longest trips", START + "Then change 1200 into 63 and look at the number.", TRIPS + C2 + 'odd = trips[\n    trips["minutes"] > 1200\n]\nodd["station"].value_counts()', ["All odd trips start at Market.", "This tells you where to look."]),
    [("trips[m <= 1200]", "This takes rows out, also the empty ones.", 'np.where(bad, np.nan, m)'), ("m[bad] = 0", "Zero is not the same as empty.", "np.where(\n    bad, np.nan, m\n)"), ("np.nan()", "nan is not a function.", "np.nan")], REM[5],
    ("Easy", "Read the log", "Show all the notes about Lighthouse.", HEAD + LOG + C2 + YOUR, HEAD + LOG + C2 + 's = log["station"]\nlog[s == "Lighthouse"]', ["Two notes: closed and open again.", "The dates match the gap in the data."]),
    ("Medium", "The middle trip", "Make the odd minutes empty. Then show the median and the mean of all trips.", NP + 'trips = pd.read_csv(\n    "trips.csv"\n)\n' + C2 + YOUR, NP + 'trips = pd.read_csv(\n    "trips.csv"\n)\n' + C2 + CLEAN + '\nc = trips["clean"]\nprint(c.median())\nprint(c.mean())', ["The median does not move: it stays at 19.", "The mean moves a little, to 25.3."]), db="trips.csv.gz log.csv"),
  concept("findings", "write-down-what-you-found", "Write findings", "A **finding** says what you saw, how big it is, and what you compared it with.", C("Finding", "Number format", "Typed number"),
    ["Write what you saw.", "Add how big it is.", "Add what you compared it with.", "Let the code write the numbers.", "Say what you do not know."], ["finding-parts"],
    ("a finding from code", START + "Then change `Market` into `Park`.", TRIPS + C2 + 's = trips["station"]\nmk = s == "Market"\np = mk.mean()\nn = mk.sum()\nprint(\n    f"Market: {n:,} trips, "\n    f"{p:.0%} of all."\n)', ["The code writes both numbers.", "The sentence changes with the station."]),
    [('"{n:,} trips"', "Without the f, the braces stay as text.", 'f"{n:,} trips"'), ('f"{p:.0}%"', "The percent sign goes inside the braces.", 'f"{p:.0%}"'), ('print("48%")', "A typed number does not move.", 'print(f"{p:.0%}")')], REM[6],
    ("Easy", "A number with commas", "Print the number of all trips with a comma.", TRIPS + C2 + YOUR, TRIPS + C2 + 'print(f"{len(trips):,} trips")', ["The format goes after the colon.", "It shows 100,000."]),
    ("Medium", "A finding about repairs", "Print the share of repairs that are about `Chain`.", HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + YOUR, HEAD + 'r = pd.read_csv("repairs.csv")' + C2 + 'x = r["problem"] == "Chain"\np = x.mean()\nprint(f"Chain: {p:.0%}")', ["The mean of a mask is a share.", "The code writes the number."]), db="trips.csv.gz repairs.csv"),
 ]}

finish(5, lessons, notes)
