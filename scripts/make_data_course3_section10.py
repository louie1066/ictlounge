"""Data Analysis Advanced, Section 10 Final Project: Where Should the New Station Go? content/data-course-3/section-10.json and notes-10.json. Run: python3 scripts/make_data_course3_section10.py
Words approved on 2 Jan 2027 (claude/data-analysis-advanced-section10-proposal.md). The data is invented: places.csv and van.csv (scripts/make_places_csv.py) and trips.csv. The last lesson has the certificate."""
from data_course3_lib import card, concept, finish, gaps, has, learn, lesson, py, quiz, task, tf   # noqa: F401

T = {c["word"]: c for c in (
    card("Candidate", "One of the possible answers that you choose from.", "Old Mill is one of five places"),
    card("Criteria", "The rules that a good answer must pass. Write them down before you look at the results.", "Room for at least 20 bikes", "at least 20 bikes"),
    card("Trial", "A small test before a big and expensive decision.", "A van with bikes for four weeks"),
    card("Baseline", "The number that you compare with.", "All trips in the city on the same day"),
    card("Assumption", "Something that you take as true, but have not tested.", "People use a station as they used the van"),
    card("Recommendation", "Your advice. It says what to do, and why.", "Build the new station at Old Mill", "Build"),
)}
C = lambda *w: [T[x] for x in w]
REM = {
    1: ["Write down the rules before you look at the results.", "Ask how the data was collected: where, when and by whom.", "A vote is not a trip. Measure what people do."],
    2: ["Clean first, then count.", "If groups were measured at different times, compare each one with a baseline.", "Look at the single days behind a mean."],
    3: ["Test the difference before you trust it.", "Work out an important number in a second way.", "A report has the answer first, then the evidence, the limits and the recommendation."],
}


def code(*parts):
    return "\n\n".join(f"# Cell {i}\n{p}" for i, p in enumerate(parts, 1))


RUNALL = "Click **Try it**, then press **Run all**."
NUM = r'[float(x) for x in __import__("re").findall(r"-?\d+(?:\.\d+)?(?:e-?\d+)?", __import__("re").sub(r"(?<=\d),(?=\d{3}(?!\d))", "", _out + " " + str(_last)))]'


def near(label, fail, *values, tol=0.006):
    return py(label, " and ".join(f"any(abs(x - ({v})) <= {tol} for x in {NUM})" for v in values), fail)


TXT = "__import__('pathlib').Path('report.txt').read_text()"
DB = "places.csv van.csv trips.csv.gz"

LOAD = 'import pandas as pd\np = pd.read_csv("places.csv")\nv = pd.read_csv("van.csv")\nt = pd.read_csv(\n    "trips.csv",\n    parse_dates=["trip_date"]\n)'
LOOK = 'print(len(v))\nprint(v["place"].nunique())\nprint(v.duplicated().sum())'
RULES = 'a = p["space"] >= 20\nb = p["metres"] >= 400\ngood = p[a & b]\ngood'
CLEAN = 'def clean(v):\n    v = v.drop_duplicates()\n    s = v["place"].str.strip()\n    v["place"] = s.str.title()\n    v["day"] = pd.to_datetime(\n        v["day"],\n        format="%d/%m/%Y"\n    )\n    return v'
USE = 'c = clean(v)\nprint(len(c))\nc["place"].value_counts()'
COUNT = 'g = c.groupby("place")\ns = g.agg(\n    hires=("day", "size"),\n    days=("day", "nunique")\n)\ns["a_day"] = (\n    s["hires"] / s["days"]\n)\ns.round(1)'
HIRES = 'keys = ["place", "day"]\nh = c.groupby(keys).size()\nh = h.reset_index(\n    name="hires"\n)'
CITY = 'n = t.groupby("trip_date")\nn = n.size()\nn = n.reset_index(name="city")'
SHARE = 'm = h.merge(\n    n, left_on="day",\n    right_on="trip_date",\n    validate="one_to_one"\n)\nm["share"] = (\n    m["hires"] / m["city"]\n)'
MEANS = 'g = m.groupby("place")\ng["share"].mean()'
TWO = 'q = m["place"]\nold = m[q == "Old Mill"]\nriv = m[q == "Riverside"]'
TEST = 'r = stats.ttest_ind(\n    old["share"],\n    riv["share"],\n    equal_var=False\n)\nr.pvalue'
LINE = 'line = stats.linregress(\n    old["city"], old["hires"]\n)\nx = n["city"].mean()\ny = line.slope * x\ny = y + line.intercept\nprint(x, y)'
BARS = 'import matplotlib.pyplot as plt\nok = [\n    "Old Mill", "Riverside",\n    "Stadium"\n]\nx = m[m["place"].isin(ok)]\ng = x.groupby("place")\ns = g["share"].mean() * 100\ns = s.sort_values()\ns.round(1)'
DRAW = 'fig, ax = plt.subplots()\nbars = ax.barh(s.index, s)\nax.bar_label(\n    bars, fmt="{:.1f}%"\n)\nax.set_title(\n    "Old Mill: biggest share"\n)\nax.set_xlabel(\n    "Share of city trips (%)"\n)\nax.set_xlim(0, 12)\nplt.show()'
REPORT = 'from pathlib import Path\na = old["share"].mean()\nb = riv["share"].mean()\ntext = "\\n".join([\n    "New station: Old Mill",\n    f"Share: {a:.1%}",\n    f"Riverside: {b:.1%}",\n    f"Trips a day: {y:.0f}"\n])\nout = Path("report.txt")\nout.write_text(text)\nprint(out.read_text())'
RSTART = REPORT.replace('    f"Share: {a:.1%}",\n    f"Riverside: {b:.1%}",\n    f"Trips a day: {y:.0f}"\n])\nout = Path("report.txt")\nout.write_text(text)\nprint(out.read_text())', '    # Two shares, trips a day\n])\n# Save it in report.txt')

TAB = HIRES + "\n" + CITY + "\n" + SHARE
ST = "from scipy import stats\n" + TWO
LINE0 = LINE.replace("\nprint(x, y)", "")
SOL = {1: code(LOAD, LOOK), 2: code(LOAD, RULES), 3: code(LOAD, CLEAN, USE), 4: code(LOAD, CLEAN, "c = clean(v)\n" + COUNT), 5: code(LOAD, CLEAN, "c = clean(v)\n" + HIRES + "\n" + CITY, SHARE + "\n" + MEANS),
       6: code(LOAD, CLEAN, "c = clean(v)\n" + TAB, ST, TEST), 7: code(LOAD, CLEAN, "c = clean(v)\n" + TAB, ST, LINE), 8: code(LOAD, CLEAN, "c = clean(v)\n" + TAB, BARS, DRAW),
       9: code(LOAD, CLEAN, "c = clean(v)\n" + TAB, ST + "\n" + LINE0, REPORT)}
GIVEN = {1: code(LOAD, "# Step 1"), 2: code(LOAD, "# Step 2"), 3: code(LOAD, 'def clean(v):\n    # Your code here\n    return v', USE), 4: code(LOAD, CLEAN, "c = clean(v)\n# Step 4"), 5: code(LOAD, CLEAN, "c = clean(v)\n" + HIRES + "\n" + CITY, "# Step 5"),
         6: code(LOAD, CLEAN, "c = clean(v)\n" + TAB, ST, "# Step 6"), 7: code(LOAD, CLEAN, "c = clean(v)\n" + TAB, ST, "# Step 7"), 8: code(LOAD, CLEAN, "c = clean(v)\n" + TAB, BARS, "fig, ax = plt.subplots()\n# Step 8\nplt.show()"),
         9: code(LOAD, CLEAN, "c = clean(v)\n" + TAB, ST + "\n" + LINE0, RSTART)}


def wrong(k, *pairs):
    s = SOL[k]
    for a, b in pairs:
        assert a in s, (k, a)
        s = s.replace(a, b)
    return s


S = "Final Project %d of 10: "
PRE = code(LOAD, CLEAN, "c = clean(v)\n" + TAB)
lessons = [
lesson("plan-and-load", "Plan and Load", "Turn the manager's question into a plan with clear rules, and take a first look at the data.",
  learn("The question", """It is December 2026. The manager writes: "In spring we open **one** new station. There are five places. **Where should it go?** Please tell me by Friday, and show me why."
@
This is your final project. It has **20 marks**: 5 in this lesson, 8 in the next and 7 in the third. After that comes the final quiz with your certificate.
You have three files:
- **places.csv**: the five places, with the votes from a survey.
- **van.csv**: every hire from a trial.
- **trips.csv**: all the trips from the ten stations.""", C("Candidate"), image="station-plan"),
  learn("The rules and the trial", """The manager gives you three rules:
- There is room for at least **20 bikes**.
- The nearest station is at least **400 metres** away. If not, the new station only takes its riders.
- We expect at least **12 trips a day** on an average day.
@
The company also did a trial. A van with bikes stood at each place for **four weeks**, one place after the other.
@""", C("Criteria", "Trial"), image="van-timeline",
    code=code(LOAD, 'd = pd.to_datetime(\n    v["day"],\n    format="%d/%m/%Y"\n)\ng = d.groupby(v["place"])\ng.agg(["min", "max"])'),
    after=[RUNALL, "Riverside had the van from 29 June to 26 July. Old Mill had it from 19 October to 15 November.", "There are seven names, not five. You repair that in the next lesson."], remember=REM[1]),
  quiz("In a survey, 412 people voted for Stadium. That is more than for any other place. What does it tell you?", "These people like the idea, but maybe they will not ride", "Stadium will have the most trips of all five places", "Stadium passes all of the three rules of the manager", "The other four places will have no riders in the spring",
    why="A vote costs nothing. The trial shows what people really do."),
  quiz("The van was at Riverside in July, and at Old Mill in late autumn. Why is this important?", "More people ride in July, so the hires are not fair to compare", "The van was at Riverside for more days than at Old Mill", "Old Mill must be the worse place, because it came last", "The dates do not matter if you have cleaned the data well",
    why="In summer, the whole city rides more. A place that had the van in July gets more hires for this reason alone."),
  gaps("Open the file of the trips, with real dates.", code("import pandas as pd\nt = pd.[[read_csv]](\n    \"trips.csv\",\n    [[parse_dates]]=[\"trip_date\"]\n)\nt[\"trip_date\"].[[max]]()"), ["to_csv", "format", "tail"], "parse_dates makes real dates of the text. The last trip was on 30 November 2026."),
  task(S % 1 + "a first look (2 marks)", "Look at the trial in `v` before you use it. Print:\n- the number of rows,\n- how many **different** place names there are,\n- how many rows are there twice.",
    GIVEN[1], SOL[1], 'len(v), v["place"].nunique() and v.duplicated().sum().',
    near("Prints 1,812 rows (1 mark)", "Use `len(v)`.", 1812), near("Prints 7 names and 17 repeated rows (1 mark)", "Use `nunique()` on the column `place`, and `duplicated().sum()` on `v`.", 7, 17), project=True,
    wrong=[wrong(1, ("nunique", "count"))]),
  task(S % 2 + "two of the rules (3 marks)", "Which places pass the first two rules? Use the table `p`.\n- `space` is the room for bikes: at least **20**.\n- `metres` is the way to the nearest station: at least **400**.\nSave the rows that pass **both** rules in `good`, and show it.",
    GIVEN[2], SOL[2], 'a = p["space"] >= 20, b = p["metres"] >= 400, then good = p[a & b].',
    py("good has no place without enough room (1 mark)", '(good["space"] >= 20).all() and len(good) > 0', "Use `p[\"space\"] >= 20`."), py("good has no place close to a station (1 mark)", '(good["metres"] >= 400).all() and len(good) > 0', "Use `p[\"metres\"] >= 400`."),
    py("good has all the places that pass (1 mark)", 'sorted(good["place"]) == ["Old Mill", "Riverside", "Stadium"]', "Use `&` between the two rules. Three places pass."), project=True,
    wrong=[wrong(2, ("a & b", "a | b")), wrong(2, ("a & b", "a")), wrong(2, ("a & b", "b"))]),
  learn("Three are left", """Hill Street has room for only 12 bikes, and Library is only 180 metres from Market. So they are out, whatever the trial says.
**Riverside, Stadium and Old Mill** are left. The third rule needs the trial. That is the next lesson.""", image="three-rules"),
  db=DB),
lesson("clean-join-and-explore", "Clean, Join and Explore", "Clean the trial data, count the hires, and make the comparison fair.",
  learn("Look at the names", """You found seven place names for five places. Here they are.""",
    code=code(LOAD, 'v["place"].unique()'), after=[RUNALL, "Old Mill is there three times: once right, once with small letters, and once with a space at the end.", "If you count now, Old Mill loses 100 of its 348 hires."]),
  task(S % 3 + "clean the trial (3 marks)", "Write `clean(v)`. It gives back a table where:\n- no row is there twice,\n- each place has **one** name, such as `Old Mill`,\n- `day` is a real date. In the file, 05/07/2026 is 5 **July**.\nCell 3 uses it.",
    GIVEN[3], SOL[3], 'v.drop_duplicates(), then .str.strip() and .str.title(), then pd.to_datetime with format="%d/%m/%Y".',
    py("The repeated rows are gone: 1,795 rows are left (1 mark)", "len(clean(v)) == 1795", "Use `v = v.drop_duplicates()`."), py("There are five names (1 mark)", 'sorted(clean(v)["place"].unique()) == ["Hill Street", "Library", "Old Mill", "Riverside", "Stadium"]', "Use `.str.strip()` and then `.str.title()`."),
    py("day is a real date, from 29 June to 15 November (1 mark)", '[str(x)[:10] for x in (clean(v)["day"].min(), clean(v)["day"].max())] == ["2026-06-29", "2026-11-15"]', "Use `pd.to_datetime` with `format=\"%d/%m/%Y\"`."), project=True,
    wrong=[wrong(3, ("    v = v.drop_duplicates()\n", "")), wrong(3, (".str.strip()", "")), wrong(3, ("s.str.title()", "s")), wrong(3, ("v.drop_duplicates()", 'v.drop_duplicates(\n        subset=["day", "minutes"]\n    )'))]),
  task(S % 4 + "hires a day (2 marks)", "For each place, show:\n- `hires`: the number of hires,\n- `days`: the number of different days,\n- `a_day`: the hires for each day.\nDid the van stand at each place for the same number of days?",
    GIVEN[4], SOL[4], 'g = c.groupby("place"), then g.agg(hires=("day", "size"), days=("day", "nunique")).',
    near("Shows the hires, such as 395 for Riverside and 348 for Old Mill (1 mark)", "Count the rows of each place in the clean table `c`.", 395, 348, 305), near("Shows 28 days, and about 14.1 and 12.4 hires a day (1 mark)", "Divide the hires by the number of different days.", 28, 14.1, 12.4, tol=0.051), project=True,
    wrong=[wrong(4, ("c = clean(v)", "c = v")), wrong(4, ('"nunique"', '"count"'))]),
  learn("Is July fair?", """28 days for each place: good. And Riverside is in front of Old Mill, 14.1 to 12.4. Is the answer Riverside?
Look at the whole city first. How many trips a day did the ten stations have in those weeks?
@
The van hires are not in trips.csv. So this baseline does not change if the van has a good day.""", C("Baseline"), image="fair-share",
    code=code(LOAD, 'n = t.groupby("trip_date")\nn = n.size()\na = n["2026-06-29":]\nb = n["2026-10-19":]\na = a.head(28)\nb = b.head(28)\nprint(round(a.mean()))\nprint(round(b.mean()))'),
    after=[RUNALL, "While the van was at Riverside, the city had 186 trips a day. At the time of Old Mill, it had only 124.", "So Old Mill had nearly as many hires in a much quieter time."]),
  task(S % 5 + "a fair share (3 marks)", "`h` has the hires for each place and day. `n` has all the trips in the city for each day.\n- Join them on the day. In `h` it is called `day`, and in `n` it is called `trip_date`.\n- Add the column `share`: `hires` divided by `city`.\n- Show the mean of `share` for each place.\nCall the joined table `m`.",
    GIVEN[5], SOL[5], 'h.merge(n, left_on="day", right_on="trip_date"). Then m["share"] = m["hires"] / m["city"], and groupby("place").',
    py("m has 140 rows: 5 places with 28 days (1 mark)", "len(m) == 140 and m[\"city\"].notna().all()", "Join `h` with `n`: `left_on=\"day\"` and `right_on=\"trip_date\"`."), py("The column share is right (1 mark)", 'abs(m["share"] - m["hires"] / m["city"]).max() < 1e-9', "Write `m[\"share\"] = m[\"hires\"] / m[\"city\"]`."),
    near("Shows the mean share, such as 0.100 for Old Mill and 0.076 for Riverside (1 mark)", "Group `m` by `place`, and take the mean of `share`.", 0.09986, 0.07612, tol=0.0006), project=True,
    wrong=[wrong(5, ('m["hires"] / m["city"]', 'm["city"] / m["hires"]')), wrong(5, ("c = clean(v)", 'c = v.copy()\nc["day"] = pd.to_datetime(\n    c["day"], format="%d/%m/%Y"\n)'))]),
  learn("The days behind a mean", """Old Mill had 10.0% of the city's trips, Riverside 7.6% and Stadium 6.6%. Library has even more, 11.1%, but it broke a rule.
Before you go on, look at the days with the most hires at Stadium.""", image="match-days",
    code=code(LOAD, CLEAN, "c = clean(v)\n" + TAB, 's = m[m["place"]=="Stadium"]\nw = ["day", "hires"]\nd = s[w].nlargest(3, "hires")\nprint(d)\nusual = s[s["hires"] < 40]\nprint(usual["hires"].mean())\nprint(usual["share"].mean())'),
    after=[RUNALL, "46 and 41 hires on two Saturdays, 12 September and 29 August. The third-best day has only 14.", "The station team says: these were match days.", "On its usual days, Stadium has only 8.4 hires and 4.7% of the trips. Two match days do not fill a station for a year."], remember=REM[2]),
  quiz("Riverside had 14.1 hires a day, and Old Mill only 12.4. Why is Old Mill still in front?", "Old Mill had a bigger part of the trips in a quiet time of the year", "Old Mill had the van for more days than Riverside had it in July", "The hires of Riverside are wrong, because a day was there twice", "Old Mill is further away from the next station than Riverside is",
    why="14.1 of about 186 trips is less than 12.4 of about 124 trips. The repeated day is already gone."),
  db=DB),
lesson("test-predict-and-report", "Test, Predict and Report", "Test if the gap is real, predict the trips of a normal day, and write the report.",
  learn("Could it be chance?", """Old Mill is in front: 10.0% and 7.6%. But these are only 28 days each. With a **t-test** you find out how easily chance alone makes such a gap.
The null hypothesis says: both places have the same share."""),
  task(S % 6 + "test the gap (2 marks)", "`old` has the 28 days of Old Mill, and `riv` has the 28 days of Riverside.\nCompare their column `share` with a t-test. Show the **p-value**.",
    GIVEN[6], SOL[6], 'stats.ttest_ind(old["share"], riv["share"], equal_var=False), then .pvalue.',
    py("The test compares the shares, and shows p, about 0.00015 (2 marks)", f"any(abs(x - 0.00015046) < 0.00001 for x in {NUM})", "Use the column `share` of both tables, and `equal_var=False`. Show `r.pvalue`."), project=True,
    wrong=[wrong(6, ('old["share"]', 'old["hires"]'), ('riv["share"]', 'riv["hires"]'))]),
  quiz("p is about 0.00015. What do you write?", "If both places had the same share, such a gap would be very rare", "It is 99.985 percent certain that Old Mill is the best place to choose", "Old Mill will have 0.00015 more trips on each day than Riverside has", "The gap is so small that it is not important for the company at all",
    why="A p-value says how rare the gap is if there is no real difference. It is not the chance that you are right."),
  learn("The same test with the hires", """What if you forget the baseline? Test the hires a day, not the shares.""",
    code=code(LOAD, CLEAN, "c = clean(v)\n" + TAB, ST, TEST.replace("share", "hires")),
    after=[RUNALL, "p is 0.16: not proven. And Riverside is in front.", "The season hides the real difference. No test can repair an unfair comparison."]),
  task(S % 7 + "a normal day (2 marks)", "The third rule: at least 12 trips on an average day. Predict them for Old Mill.\n- Draw the best line with `linregress`: the trips in the city (`city`) go in, and the `hires` come out.\n- Work out the mean of `n[\"city\"]`: an average day in the city.\n- Print the prediction for this day.",
    GIVEN[7], SOL[7], 'line = stats.linregress(old["city"], old["hires"]). Then line.slope * x + line.intercept.',
    near("Prints the average day, about 143 trips in the city (1 mark)", "Use `n[\"city\"].mean()`, with all the days.", 143.06, tol=0.6), near("Prints the prediction, about 14.3 trips (1 mark)", "Put the average day into the line: slope times x, plus the intercept.", 14.32, tol=0.06), project=True,
    wrong=[wrong(7, ('old["city"], old["hires"]', 'old["hires"], old["city"]')), wrong(7, ('old["city"], old["hires"]', 'riv["city"], riv["hires"]')), wrong(7, ('n["city"].mean()', 'old["city"].mean()'))]),
  learn("A second way", """Check an important number in a second way. Old Mill has 10.0% of the trips, and an average day has 143.""", image="second-way",
    code=code(LOAD, CLEAN, "c = clean(v)\n" + TAB, ST, 'x = n["city"].mean()\nfor d in [old, riv]:\n    a = d["share"].mean() * x\n    print(round(a, 1))\nc = old["city"]\nprint(c.min(), c.max())'),
    after=[RUNALL, "Old Mill: 14.3 trips, the same as with the line. Riverside: 10.9, and that is under the limit of 12.", "The days at Old Mill had 71 to 183 trips in the city. 143 is inside, so the line may be used."]),
  task(S % 8 + "one chart (1 mark)", "Make a bar chart for the manager. `s` holds the share of each place in percent.\n- One bar for each place.\n- A title that says what you found.\n- A label for the axis with the numbers.",
    GIVEN[8], SOL[8], "ax.barh(s.index, s), ax.set_title and ax.set_xlabel.",
    py("The chart has three bars with the right shares", "sorted(round(float(max(b.get_width(), b.get_height())), 1) for b in _charts[-1].axes[0].patches) == [6.6, 7.6, 10.0]", "Use `ax.barh(s.index, s)`."), py("It has a title and a label (1 mark, with the bars)", "(lambda a: bool(a.get_title() and (a.get_xlabel() or a.get_ylabel())))(_charts[-1].axes[0])", "Use `ax.set_title(...)` and `ax.set_xlabel(...)`."), project=True,
    wrong=[wrong(8, ('ax.set_title(\n    "Old Mill: biggest share"\n)\n', ""))]),
  task(S % 9 + "the report (1 mark)", "Let the code write the numbers.\n- Add three lines to the report: the share of Old Mill, the share of Riverside, and the trips a day.\n- Show the shares with 1 decimal place, such as 10.0%.\n- Save the text in **report.txt**, and print the file.\n`a` and `b` are the shares, and `y` is your prediction.",
    GIVEN[9], SOL[9], 'f"Share: {a:.1%}" gives 10.0%. Then out = Path("report.txt") and out.write_text(text).',
    py("report.txt has Old Mill, 10.0%, 7.6% and 14 (1 mark)", f"all(x in {TXT} for x in ('Old Mill', '10.0%', '7.6%', '14'))", "Use `{a:.1%}`, `{b:.1%}` and `{y:.0f}` in f-strings, and save with `write_text`."), project=True,
    wrong=[wrong(9, ("out.write_text(text)\nprint(out.read_text())", "print(text)")), wrong(9, ("{b:.1%}", "{a:.1%}"))]),
  quiz("Final Project 10 of 10 (1 mark). Which text do you send to the manager?",
    "Build it at Old Mill. It had 10.0% of the city's trips in the trial, and Riverside had 7.6%. We expect about 14 trips a day. The van was there only in autumn, so count again after three months.",
    "Build it at Riverside. It had 14.1 hires a day in the trial, and Old Mill had only 12.4. We expect about 14 trips a day. The van was there only in July, so count again after three months.",
    "Build it at Library. It had 581 hires in the trial, more than any other place, and 11.1% of the city's trips. We expect about 16 trips a day. Market is near, so people can use both stations.",
    "Build it at Stadium. It had 412 votes in the survey, more than any other place, and 46 hires on its best day. We expect many trips a day. There is room for 40 bikes, so it can also grow later.",
    why="Riverside had the van in July, when the whole city rides more, and it is under 12 trips on an average day. Library is only 180 metres from Market. Stadium has votes and two match days, but few hires on the other days.", project=True),
  learn("A model report", """A good report gives a clear recommendation. It also says what you have not tested.
@
@
**To:** the manager. **About:** the new station
**Answer.** Build it at **Old Mill**.
**Evidence.**
- Room for 26 bikes, and 700 metres from Lighthouse.
- In the trial, it had 10.0% of the city's trips on the same days. Riverside had 7.6%, and Stadium 6.6%. Chance alone would very rarely make such a gap to Riverside (p < 0.001).
- We expect about 14 trips on an average day. The limit is 12.
**Limits.**
- The van was at each place only once, for four weeks. Old Mill had it in autumn. We did not see it in summer.
- We do not know how many of these riders would use Lighthouse without the van.
**Recommendation.** Open with 20 bikes, and count again after three months.
Now add up your marks: the final project has **20**. 16 or more is excellent. With 10 or more, you can be proud. With fewer, look at the lessons again and try once more.
The data is made up. **The truth in the files:** we gave Old Mill 10% of the trips, and Riverside 7.5%. So your answer is right.""", C("Recommendation", "Assumption"), remember=REM[3], image="manager-report"),
  db=DB),
]
final = lesson("final-quiz-and-certificate", "Final Quiz, Certificate and What Next", "Show what you have learned, print your certificate and choose your next course.",
  learn("What you can do now", """You started with a list of raindrops. Now you can:
- open, clean and join files with pandas
- explore data, and draw charts that are easy to read
- test if a difference is real, and make a simple prediction
- let a script do the work, and stop bad data
Twelve questions are left, and one piece of code. Good luck!"""),
  quiz("rain holds 30 numbers. What does (rain > 5).mean() give you?", "The share of days with more than 5 mm", "The mean rain of the days with more than 5 mm", "The number of days that had more than 5 mm", "The mean rain of all 30 days, without the 5",
    why="A mask has True and False. They count as 1 and 0, so the mean is a share."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "3 2", "2 2", "3 3", "2 3", why="loc uses the labels, and the last one counts too: 0, 1 and 2. iloc uses positions, and stops before 2.",
    code=code("import pandas as pd", 's = pd.DataFrame({\n    "n": [5, 6, 7, 8]\n})\na = s.loc[0:2]\nb = s.iloc[0:2]\nprint(len(a), len(b))')),
  quiz("A column has the texts 12, 15 and unknown. You use pd.to_numeric with errors=\"coerce\". What happens to unknown?", "It becomes a missing value (NaN)", "It becomes the number 0", "The code stops with an error", "It stays in the column as text",
    why="coerce turns everything that is not a number into NaN. Count these values, and look at them."),
  quiz("You merge 500 trips with a table of 10 stations. The result has 560 rows. What is the most likely reason?", "A station is in the second table twice", "60 trips have no station in the table", "The merge has added the header rows", "pandas has sorted the trips by station",
    why="Each trip of that station then finds two partners. validate=\"many_to_one\" stops this."),
  quiz("g.size() says 99 more than g[\"minutes\"].count(). What does it mean?", "99 rows have no minutes", "99 rows are there twice", "There are 99 groups", "99 trips took 0 minutes", why="size counts all the rows. count leaves out the missing values."),
  quiz("One day has five times as many trips as usual. What do you do first?", "Find out what happened on that day", "Delete the day from the table", "Put in the mean of the other days", "Leave it, and say nothing about it",
    why="It can be a mistake or real news, such as a festival. Only then you can decide."),
  quiz("A bar chart starts at 90 and not at 0. What is the problem?", "Small differences look very big", "The bars have the wrong colours", "The chart needs a legend now", "The numbers are in wrong order", why="We compare the lengths of bars. So they must start at 0."),
  quiz("A test gives p = 0.40. What do you say?", "We have not proven a difference", "We have proven that there is no difference", "The difference is 40 percent", "There is a 40 percent chance that we are right", why="A big p-value means: chance alone can easily make this gap. A real difference can still be there."),
  quiz("You compare 20 places with the same test. One has p = 0.04. What do you think?", "With 20 tests, one such result is normal by chance", "This place is really different from all the others", "The other 19 tests must have a mistake in the code", "The test works only with two places, so p is zero",
    why="On average, 1 of 20 tests gives p < 0.05 by chance alone. Use a smaller limit: 0.05 / 20."),
  quiz("A model has an error of 2 on the training days and 15 on the test days. What is wrong?", "It has learned the training days by heart", "It has too few inputs to learn anything", "The test days were too easy for it", "Nothing, because 2 is a small error", why="That is overfitting. New days are like the test days."),
  quiz("In the evening, you predict the trips of tomorrow. Which input can you not use?", "The trips of tomorrow morning", "The trips of today", "The day of the week", "The weather forecast", why="You do not have it yet. That is a data leak."),
  quiz("A script reads 12 files and skips 2 bad ones. What must the report say?", "Which 2 files were skipped, and why", "That all 12 files were read", "Nothing, as 10 files are enough", "The mean of the 2 skipped files", why="Without this line, the reader thinks that the numbers are complete."),
  gaps("One last piece of code: the mean trips a day on wet and dry days. Complete it.", code('import pandas as pd\nt = pd.read_csv("trips.csv")\nw = pd.read_csv("weather.csv")', 'n = t.[[groupby]]("trip_date")\nn = n.size()\nn = n.reset_index(\n    name="trips"\n)\nm = n.[[merge]](\n    w, left_on="trip_date",\n    [[right_on]]="date"\n)\nm["wet"] = m["rain_mm"] > 0\ng = m.groupby("wet")\ng["trips"].mean().round(1)'), ["concat", "index", "melt"],
    "Count, join, compare. That is most of the work of an analyst."),
  learn("What next?", """You have finished Data Analysis Advanced. Here are some ideas:
- [Python Intermediate](../python-course-2/index.html): write longer programs, with files and functions.
- [SQL Basic](../sql-course/index.html): more practice with databases, and how to change data.
- [Data Analysis Intermediate](../data-course-2/index.html): look again at the statistics.
**Data Analysis Expert**, with Power BI, is planned.
You can also use pandas on your own computer. Install Python, then type `pip install pandas`.
Keep going with your own data: your steps, your music, your team. Ask one good question, and answer it honestly."""),
  db="trips.csv.gz weather.csv")
final |= {"certificate": True, "certificate_text": "with a 20-mark project, and can clean, explore and chart data with Python, test an idea, make a simple prediction and report it honestly."}
lessons.append(final)

START = "Click **Try it** and press **Run all**. "
YOUR = "# Your code here"
CC = code(LOAD, CLEAN, "c = clean(v)")
ADD = lambda base, last: base + f"\n\n# Cell {base.count('# Cell') + 1}\n{last}"
notes = {"title": "Section 10 notes: Final Project",
 "summary": "Notes for the final project: rules before results, a clean table, a fair comparison with a baseline, a test, a prediction and a short report, with examples, common mistakes and practice tasks.",
 "concepts": [
  concept("plan", "plan-and-load", "Plan with rules", "Write the **criteria** before you see the results. Then nobody can choose the rules that fit a favourite place.", C("Candidate", "Criteria", "Trial"),
    ["Write the question in one sentence.", "Write the rules with numbers.", "Ask how each file was made.", "Take out the candidates that break a rule."], ["three-rules"],
    ("the places by votes", START, code(LOAD, 'w = ["place", "votes"]\np[w].sort_values(\n    "votes", ascending=False\n)'), ["Stadium has the most votes, but votes are not one of the rules."]),
    [('p[a and b]', "For columns, use & and not and.", "p[a & b]"), ("The place I like is best.", "Rules come first.", "Room for 20 bikes or more")], REM[1],
    ("Easy", "Close to a station", "Show the places that are less than 600 metres from a station.", code(LOAD, YOUR), code(LOAD, 'p[p["metres"] < 600]'), ["Library and Hill Street."]),
    ("Medium", "Votes in percent", "Which share of all the votes did each place get? Show it in percent, with 1 decimal place.", code(LOAD, YOUR), code(LOAD, 'a = p["votes"]\np["part"] = a / a.sum() * 100\np[["place", "part"]].round(1)'), ["Stadium has 33.4 percent, and Old Mill 12.5 percent."]), db=DB),
  concept("fair", "clean-join-and-explore", "Clean, join, compare", "The van was at each place at a different time. Compare the hires with a **baseline**: all trips of the same day.", C("Baseline"),
    ["Clean names, dates and repeated rows.", "Count the hires of each place and day.", "Join the trips in the city on the day.", "Divide, and take the mean of each place."], ["fair-share"],
    ("two shops", START + "Then change 400 into 100.", code('def part(sales, people):\n    return sales / people', 'print(part(20, 400))\nprint(part(12, 100))'), ["The first shop sells more, but 5% of its visitors buy. In the second shop it is 12%."]),
    [("v.groupby(\"place\").size()", "The names are not clean yet.", "clean(v)"), ('pd.to_datetime(v["day"])', "pandas must guess the order. Say it yourself.", 'format="%d/%m/%Y"')], REM[2],
    ("Easy", "Members in the trial", "Which share of the hires was by members? Use the clean table `c`.", ADD(CC, YOUR), ADD(CC, 'r = c["rider"]\n(r == "Member").mean()'), ["About 61 percent."]),
    ("Medium", "The middle day", "Show the **median** of the hires a day for each place. Which place changes most, compared with the mean?", ADD(CC, HIRES + "\n" + YOUR), ADD(CC, HIRES + '\ng = h.groupby("place")\ng["hires"].median()'), ["Stadium: the median does not care about the two match days."]),
    ("Challenge", "Weekends", "Is Old Mill a place for the weekend? Show the mean share on weekdays and at weekends.", ADD(PRE, YOUR), ADD(PRE, 'q = m["place"]\nold = m[q == "Old Mill"]\nd = old["day"].dt.dayofweek\nk = d > 4\nold.groupby(k)["share"].mean()'), ["True is the weekend. There are only 8 weekend days, so be careful."]), db=DB),
  concept("report", "test-predict-and-report", "Test, predict, report", "Test the gap, predict a normal day, and check the number in a second way. Then write the **recommendation**, and say which **assumption** is behind it.", C("Assumption", "Recommendation"),
    ["Compare the shares with a t-test.", "Draw a line, and use it only inside your data.", "Work out the number in a second way.", "Write the answer first, then evidence and limits."], ["manager-report"],
    ("Riverside on a normal day", START, ADD(PRE, ST + "\n" + LINE.replace("old[", "riv[")), ["About 10.9 trips: under the limit of 12."]),
    [("p = 0.0002, so it is certain", "p is not the chance that you are right.", "Such a gap is rare by chance"), ("Riverside had more hires.", "It had the van in July.", "Old Mill had a bigger share")], REM[3],
    ("Easy", "How big is the gap?", "Show the 95% confidence interval of the gap between Old Mill and Riverside. Use `share`.", ADD(ADD(PRE, ST), YOUR), ADD(ADD(PRE, ST), TEST.replace("r.pvalue", "ci = r.confidence_interval()\nprint(ci.low, ci.high)")), ["From about 1.2 to 3.5 percentage points. Zero is not inside."]),
    ("Medium", "Old Mill and Stadium", "Is the gap between Old Mill and Stadium proven? Use all 28 days.", ADD(ADD(PRE, ST), YOUR), ADD(ADD(PRE, ST), 'sta = m[q == "Stadium"]\n' + TEST.replace('riv["share"]', 'sta["share"]')), ["p is about 0.03. The two match days make the share of Stadium jump up and down."]),
    ("Challenge", "A busy summer day", "How many trips do you expect at Old Mill if the city has 180 trips? And why is 300 not a good question?", ADD(ADD(PRE, ST), YOUR), ADD(ADD(PRE, ST), LINE.replace('n["city"].mean()', "180")), ["About 18 trips. 300 is far outside the days of the trial (71 to 183)."]), db=DB),
 ]}

finish(10, lessons, notes)
