"""Data Analysis Advanced, Section 6 Charts with Matplotlib: content/data-course-3/section-6.json and notes-6.json. Run: python3 scripts/make_data_course3_section6.py
Key word cards, Remember boxes and the project "One Page, Four Charts" were approved by Mark on 1 Jan 2027 (claude/data-analysis-advanced-section6-proposal.md).
trips.csv and weather.csv are those of Sections 4 and 5. Needs matplotlib 3.10.8, as on the page (scripts/make_python_engine.py).
A check looks at the chart itself: _charts holds the figures in order, so _charts[-1].axes[0] is the last chart."""
from data_course3_lib import card, concept, finish, gaps, has, learn, lesson, py, quiz, task, tf

T = {c["word"]: c for c in (
    card("Matplotlib", "The Python library that draws charts.", "import matplotlib.pyplot as plt", "matplotlib"),
    card("Figure", "The whole picture. It can hold one chart or many.", "fig, ax = plt.subplots()", "fig"),
    card("Axes", "One chart inside the figure. You draw on it.", "ax.plot(month, n)", "ax"),
    card("plt.show()", "Shows the finished chart.", "The last line of the drawing"),
    card("barh", "Draws bars that go to the right, so long names fit beside them.", "ax.barh(names, trips)", "barh"),
    card("bins", "The edges of the groups in a histogram. You choose them.", "bins=range(0, 95, 5)", "bins"),
    card("Legend", "A small box that says what each colour or line means. It uses the labels that you give.", 'label="Day", then ax.legend()', "ax.legend()"),
    card("autofmt_xdate", "Turns the dates under a chart, so that they do not cover each other.", "fig.autofmt_xdate()", "autofmt_xdate"),
    card("scatter", "Draws one dot for each row, from two columns of numbers.", "ax.scatter(temp, trips)", "scatter"),
    card("Marker", "The shape of a dot.", 'marker="x"'),
    card("alpha", "How solid a colour is, from 0 (invisible) to 1. Where dots overlap, the colour gets darker.", "alpha=0.5"),
    card("Colour bar", "A scale beside the chart. It shows which colour stands for which number.", "Yellow: a little rain. Dark purple: a lot"),
    card("Small multiples", "Many small charts of the same kind, with the same scale.", "One chart for each station"),
    card("axs.flat", "Gives you the charts of a figure one by one, for a loop.", "zip(axs.flat, names)", "axs.flat"),
    card("sharey", "Gives all the charts the same scale at the side.", "sharey=True"),
    card("figsize", "The width and the height of the figure, in inches.", "figsize=(4.8, 8)"),
    card("set_title", "Writes the title. Use it to say what you found.", 'ax.set_title("Harbour is far ahead")', "set_title"),
    card("bar_label", "Writes the number at the end of each bar.", "ax.bar_label(bars)", "bar_label"),
    card("Highlight", "One strong colour for the bar you talk about, and grey for the others.", "Harbour navy, the others grey"),
    card("Contrast ratio", "How different two colours are in brightness, from 1 (the same) to 21 (black on white).", "Grey on white: 3.9. Yellow on white: 1.1"),
)}
C = lambda *w: [T[x] for x in w]
REM = {
    1: ["Make the figure, draw on ax, then show it. Keep all three in one cell.", "Write what both axes show.", "A line chart may start above zero, but then say so. `ax.set_ylim(0)` starts it at zero."],
    2: ["Groups: bars. Time: a line. The shape of one column: a histogram.", "Sort the bars, so that the longest is easy to find.", "In a histogram, 15 belongs to the group that starts at 15. In pd.cut, it belongs to the group that ends at 15.", "Values outside the bins disappear without a warning. Count them."],
    3: ["Use two markers as well as two colours, so that everyone can tell the groups apart.", "A few groups: colours and a legend. A number: a colour bar.", "A pattern in the dots does not say why."],
    4: ["Use the same scale in every chart, or you cannot compare them.", "With one scale, a small station looks flat. That is honest.", '`layout="constrained"` stops the charts covering each other.'],
    5: ["The title says what you found. The labels say what the numbers are.", "Bars start at zero.", "Use 3 or more contrast for bars, lines and dots, and 4.5 or more for text.", "Do not use colour alone to say something."],
}

PD, PLT = "import pandas as pd\n", "import matplotlib.pyplot as plt\n"
CELL1 = "# Cell 1\n" + PD + PLT + 't = pd.read_csv(\n    "trips.csv",\n    parse_dates=["trip_date"]\n)\nt = t.set_index("trip_date")\n'
C2, C3, C4, C5 = ("\n# Cell 2\n", "\n\n# Cell 3\n", "\n\n# Cell 4\n", "\n\n# Cell 5\n")
FIG, SHOW = "fig, ax = plt.subplots()\n", "\nplt.show()"
Y25 = 'y = t.loc["2025"]\nn = y.resample("MS").size()\nmonth = n.index.month\n'
STATIONS = 's = t["station"]\ns = s.value_counts()\ns = s.sort_values()\n'
WEATHER = 'w = pd.read_csv(\n    "weather.csv",\n    parse_dates=["date"]\n)\nw = w.drop_duplicates()\nw = w.set_index("date")'
DAYS = 'day = t.resample("D").size()\nd = pd.DataFrame({\n    "trips": day,\n    "temp": w["max_temp"],\n    "rain": w["rain_mm"]\n})'
FRAME = CELL1 + C2 + WEATHER + C3 + DAYS
LABELS = '\nax.set_xlabel("Temperature")\nax.set_ylabel("Trips a day")'
WETDRY = 'wet = d[d["rain"] > 0]\ndry = d[d["rain"] == 0]\n'
DRYDOTS = 'ax.scatter(\n    dry["temp"], dry["trips"],\n    color="chocolate",\n    alpha=0.5, label="Dry"\n)\n'
WETDOTS = 'ax.scatter(\n    wet["temp"], wet["trips"],\n    color="navy",\n    marker="x", label="Wet"\n)'
Y26 = 'y = t.loc["2026"]\ng = y.groupby("station")\nn = g.resample("MS").size()\n'
LOOP = "pairs = zip(axs.flat, names)\nfor ax, name in pairs:\n    s = n[name]\n    ax.plot(s.index.month, s)\n    ax.set_title(name)\nfor ax in axs.flat:\n    ax.set_ylim(0)"   # zero comes after all the lines: inside the first loop, the first chart would fix the top for all, and Harbour would be cut off
YOUR = "# Your code here"
RUNALL = "Click **Try it**, then press **Run all**."

# What the checks look at
A = "_charts[-1].axes[0]"
LABELLED = py("Both axes have a label", f"bool({A}.get_xlabel() and {A}.get_ylabel())", "Use `ax.set_xlabel` and `ax.set_ylabel`, in the cell that makes the chart.")
ZERO = py("The chart starts at zero", f"{A}.get_ylim()[0] == 0", "Write `ax.set_ylim(0)` after the line that draws.")
LINE_Y = f"[int(v) for v in {A}.lines[0].get_ydata()]"
BARS = f"[int(p.get_width()) for p in {A}.patches]"
LEGEND = py("There is a legend with two labels", f"len({A}.get_legend().get_texts()) == 2", "Give each group a `label`, then write `ax.legend()`.")
SAME = "len({tuple(round(float(v), 2) for v in a.get_ylim()) for a in _charts[-1].axes}) == 1"
WHOLE = py("No line is cut off at the top", "all(max(x.get_ydata()) <= a.get_ylim()[1] for a in _charts[-1].axes for x in a.lines)", "Write `ax.set_ylim(0)` **after** the loop that draws, in a loop of its own.")
RATIO = ('(lambda c: 1.05 / (0.05 + sum(k * (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4) for k, v in zip((0.2126, 0.7152, 0.0722), '
         '__import__("matplotlib.colors").colors.to_rgb(c)))))')   # the contrast ratio of a colour on white

lessons = [
lesson("your-first-plot", "Your First Plot", "Draw your first line chart in Python, name its axes and decide where it starts.",
  learn("From numbers to a picture", """In Section 5 you counted trips and wrote down findings. Now you draw them, so that others can see what you see.
@
Here are the trips of each month of 2025, as a table first.""", C("Matplotlib"),
    code=CELL1 + C2 + 'y = t.loc["2025"]\ny.resample("MS").size()',
    after=[RUNALL + " The first time, your browser gets Matplotlib too (about 5 MB).", "There are 12 numbers. Which month is the highest? You have to read them all.", "A chart shows it at once."],
    cheat=[("matplotlib.pyplot as plt", "Import the chart library.")]),
  learn("Make it, draw it, show it", """A chart needs three steps: make an empty picture, draw on it, and show it.
@
@
@
`n.index.month` turns the dates into the numbers 1 to 12.""", C("Figure", "Axes", "plt.show()"), image="figure-and-axes",
    code=CELL1 + C2 + Y25 + FIG + "ax.plot(month, n)" + SHOW,
    after=[RUNALL, "The chart comes under cell 2. The line goes up to July and then down again.", "**Save this chart** under the chart saves it as a picture."],
    cheat=[("fig, ax = plt.subplots()", "An empty figure with one chart."), ("ax.plot(month, n)", "Draw a line."), ("plt.show()", "Show the chart.")]),
  learn("Say what the numbers are", """Your chart has numbers at the side, but what do they count? A reader cannot know. Write a label for both axes: x is the one below, and y is the one at the side.""",
    code=CELL1 + C2 + Y25 + FIG + 'ax.plot(month, n)\nax.set_xlabel("Month of 2025")\nax.set_ylabel("Trips")' + SHOW,
    after=[RUNALL, "Now everybody can read it: trips in each month of 2025.", "Look at the lowest number at the side. It is not zero."],
    cheat=[('ax.set_xlabel("Month")', "The label below."), ('ax.set_ylabel("Trips")', "The label at the side.")]),
  learn("Does it start at zero?", """Matplotlib chose where the side starts: just below the lowest month. So February looks almost empty. Start at zero and look again.""", image="zero-or-not",
    code=CELL1 + C2 + Y25 + FIG + 'ax.plot(month, n)\nax.set_ylim(0)\nax.set_xlabel("Month of 2025")\nax.set_ylabel("Trips")' + SHOW + "\nprint(n.min(), n.max())",
    after=[RUNALL, "February had 2,768 trips and July had 5,959. So February had nearly half of July's trips.", "With zero, the chart shows that too."],
    cheat=[("ax.set_ylim(0)", "Start the side at zero.")], remember=REM[1]),
  quiz("What is the difference between fig and ax?", "fig is the whole picture, and ax is one chart in it", "fig is one line in the chart, and ax is its colour", "fig is the table of numbers, and ax is the picture", "fig is the label below, and ax is the one at the side",
    why="One figure can hold many charts. You draw on ax."),
  quiz("Predict: which number will this code show under the chart? Choose, then run it to check.", "2", "1", "3", "6", why="Each ax.plot draws one line on the same chart. Here there are two, each with three points.",
    code=PLT + "x = [1, 2, 3]\n" + FIG + "ax.plot(x, [4, 5, 6])\nax.plot(x, [6, 5, 4])\nlen(ax.lines)"),
  gaps("Draw the months as a line that starts at zero.", CELL1 + C2 + Y25 + "fig, ax = plt.[[subplots]]()\nax.[[plot]](month, n)\nax.[[set_ylim]](0)\nplt.show()", ["figure", "set_xlabel", "draw"], "subplots makes the figure and the chart, plot draws the line, and set_ylim(0) starts at zero."),
  task("Your turn: the months of 2026", "Draw a line with the trips of **each month of 2026**. Start at zero, and label both axes. The data ends on 30 November 2026, so there are 11 months.",
    CELL1 + C2 + YOUR, CELL1 + C2 + Y25.replace("2025", "2026") + FIG + 'ax.plot(month, n)\nax.set_ylim(0)\nax.set_xlabel("Month of 2026")\nax.set_ylabel("Trips")' + SHOW, 'Use t.loc["2026"] and the same lines as in the lesson.',
    py("The line has the 11 months of 2026", LINE_Y + " == [2756, 2680, 3517, 4185, 5206, 5209, 5702, 5808, 5335, 4458, 3644]", 'Count with `resample("MS").size()` and draw with `ax.plot`.'), ZERO, LABELLED),
  task("Your turn: one station", "Draw the trips of **Park** in each month of **2025**, from zero and with both labels.",
    CELL1 + C2 + YOUR, CELL1 + C2 + 'p = t[t["station"] == "Park"]\ny = p.loc["2025"]\nn = y.resample("MS").size()\n' + FIG + 'ax.plot(n.index.month, n)\nax.set_ylim(0)\nax.set_xlabel("Month of 2025")\nax.set_ylabel("Park trips")' + SHOW, 'First keep the rows where station is "Park". Then go on as in the lesson.',
    py("The line has the 12 months of Park", LINE_Y + " == [177, 161, 200, 276, 334, 383, 395, 419, 347, 275, 214, 171]", 'Keep the rows of Park, then the year 2025, then count each month.'), ZERO, LABELLED),
  task("Spot the bug: the labels come too late", "The labels in cell 3 never appear. When the chart is shown, it is **finished**. Fix the code, so that the chart has both labels.",
    CELL1 + C2 + Y25 + FIG + "ax.plot(month, n)\nax.set_ylim(0)" + SHOW + C3 + 'ax.set_xlabel("Month of 2025")\nax.set_ylabel("Trips")', CELL1 + C2 + Y25 + FIG + 'ax.plot(month, n)\nax.set_ylim(0)\nax.set_xlabel("Month of 2025")\nax.set_ylabel("Trips")' + SHOW + C3 + "print(n.max())", "Move the two label lines into cell 2. Where must plt.show() be? You can leave cell 3 empty.",
    py("The line is still there", LINE_Y + "[:2] == [2771, 2768]", "Keep the line that draws the months."), LABELLED),
  db="trips.csv.gz"),

lesson("bars-lines-and-histograms", "Bars, Lines and Histograms", "Choose the chart that fits your question: groups, time or the shape of one column.",
  learn("Groups: bars", """Which chart do you need? Ask what you want to show. You know these charts from Data Analysis Basic. Now you make them with code.
@
Stations are groups, so draw bars. The first row goes to the bottom. So sort from small to big, and the longest bar is at the top.""", C("barh"), image="which-chart",
    code=CELL1 + C2 + STATIONS + FIG + 'ax.barh(s.index, s)\nax.set_xlabel("Trips")' + SHOW,
    after=[RUNALL, "Harbour has 21,842 trips, about twice as many as University with 10,975.", "Hospital has the fewest: 4,644."],
    cheat=[("ax.barh(s.index, s)", "Bars to the right."), ("s.sort_values()", "Small to big: longest on top.")]),
  learn("Time: a line", """Days come one after the other, so draw a line. Here are two lines: each day in thin grey, and the mean of 7 days in navy. It is `rolling` from Section 5, now as a picture.
@
@""", C("Legend", "autofmt_xdate"),
    code=CELL1 + C2 + 'day = t.resample("D").size()\nday = day.loc["2025"]\nr = day.rolling(7).mean()' + C3 + FIG + 'ax.plot(\n    day, color="grey",\n    linewidth=0.7, label="Day"\n)\nax.plot(\n    r, color="navy",\n    label="Mean of 7 days"\n)\nax.set_ylim(0)\nax.set_ylabel("Trips")\nax.legend()\nfig.autofmt_xdate()' + SHOW,
    after=[RUNALL, "The grey line jumps up and down. The navy line shows the year: low in winter, high in summer.", "`ax.plot(day)` takes the dates from the row labels."],
    cheat=[('label="Day"', "The name for the legend."), ("ax.legend()", "Show the legend."), ("linewidth=0.7", "A thin line."), ("fig.autofmt_xdate()", "Turn the dates.")]),
  learn("The shape of one column: a histogram", """How long do trips take? A histogram sorts the minutes into groups and draws a bar for each group.
@
`range(0, 95, 5)` gives the edges 0, 5, 10 and so on, up to 90.""", C("bins"),
    code=CELL1 + C2 + 'm = t["minutes"]\n' + FIG + 'ax.hist(\n    m, bins=range(0, 95, 5),\n    edgecolor="white"\n)\nax.set_xlabel("Minutes")\nax.set_ylabel("Trips")' + SHOW + "\nprint((m > 90).sum())",
    after=[RUNALL, "The tallest bar is 10 to 14 minutes, with 22,869 trips.", "728 trips took over 90 minutes. They are not in the chart, and Matplotlib does not tell you. So the code counts them."],
    cheat=[("ax.hist(m, bins=edges)", "A histogram."), ("range(0, 95, 5)", "0, 5, 10 and so on, to 90."), ('edgecolor="white"', "A white line around each bar.")]),
  learn("Where does 15 go?", """A value can lie exactly on an edge. A histogram and `pd.cut` do not put it in the same group. Look at four trips: 5, 15, 15 and 20 minutes.""", image="edge-of-a-bin",
    code="# Cell 1\n" + PD + PLT + "m = pd.Series([5, 15, 15, 20])\nedges = [0, 15, 30]\n" + C2 + FIG + 'ax.hist(\n    m, bins=edges,\n    edgecolor="white"\n)\nax.set_xlabel("Minutes")\nax.set_ylabel("Trips")' + SHOW + C3 + "g = pd.cut(m, edges)\ng.value_counts(sort=False)",
    after=[RUNALL, "In the histogram, the left bar has 1 trip and the right bar has 3. Both trips of 15 minutes are in the right bar.", "With `pd.cut`, 3 trips are in the left group and 1 in the right one.", "So the numbers of a histogram and of `pd.cut` can differ. Both are correct."],
    remember=REM[2]),
  quiz("You want to show how the trips at Harbour changed during the year. Which chart do you draw?", "A line, because months follow each other", "A histogram, because months are a column", "Bars sorted by size, so the best is on top", "A scatter chart, with a dot for each trip",
    why="Time goes from left to right, and a line shows how it goes up and down. Sorting by size would mix up the months."),
  quiz("Predict: how high is the second bar? Choose, then run it to check.", "3.0", "1.0", "2.0", "4.0", why="10 belongs to the group that starts at 10. So 10, 10 and 12 are in the second bar.",
    code=PLT + FIG + "ax.hist(\n    [5, 10, 10, 12],\n    bins=[0, 10, 20]\n)\nbar = ax.patches[1]\nfloat(bar.get_height())"),
  gaps("Draw the stations as sorted bars.", CELL1 + C2 + 's = t["station"]\ns = s.value_counts()\ns = s.[[sort_values]]()\n' + FIG + 'ax.[[barh]](s.index, s)\nax.[[set_xlabel]]("Trips")\nplt.show()', ["hist", "sort_index", "set_title"], "sort_values puts the longest bar on top, barh draws the bars, and set_xlabel names the numbers below."),
  task("Your turn: where do members start?", "Draw bars to the right with the number of **member** trips at each station, for all the data. Put the longest bar at the top, and write a label below.",
    CELL1 + C2 + YOUR, CELL1 + C2 + 'm = t[t["rider"] == "Member"]\ns = m["station"]\ns = s.value_counts()\ns = s.sort_values()\n' + FIG + 'ax.barh(s.index, s)\nax.set_xlabel("Member trips")' + SHOW, "Keep the member rows, then value_counts() and sort_values().",
    py("The bars are the member trips of the ten stations", f"len({A}.patches) == 10 and sum({BARS}) == 61396 and max({BARS}) == 9758", 'Keep the rows where `rider` is `"Member"`, count the stations and draw with `ax.barh`.'),
    py("The longest bar is at the top", f"{BARS} == sorted({BARS})", "Use `sort_values()` before you draw."), py("There is a label below", f"bool({A}.get_xlabel())", "Use `ax.set_xlabel`.")),
  task("Your turn: how long do members ride?", "Draw a histogram of the **minutes of members**, in groups of 5 from 0 to 60. Label both axes. Under the chart, print how many member trips took over 60 minutes.",
    CELL1 + C2 + YOUR, CELL1 + C2 + 'r = t["rider"]\nm = t[r == "Member"]\nm = m["minutes"]\n' + FIG + 'ax.hist(\n    m, bins=range(0, 65, 5),\n    edgecolor="white"\n)\nax.set_xlabel("Minutes")\nax.set_ylabel("Member trips")' + SHOW + "\nprint((m > 60).sum())", "range(0, 65, 5) gives the edges 0 to 60. Count with (m > 60).sum().",
    py("12 groups of 5 minutes, for members", f"[int(p.get_height()) for p in {A}.patches][:4] == [144, 10059, 22439, 16018] and len({A}.patches) == 12", 'Keep the member rows, and use `bins=range(0, 65, 5)`.'), LABELLED,
    py("Prints the trips over 60 minutes: 11", '"11" in _out.split()', "Print `(m > 60).sum()`, where `m` holds the minutes of members.")),
  task("Spot the bug: which bar is the longest?", "In this chart, it is hard to see which station comes second. The bars are in the order of the alphabet. Fix the code, so that the longest bar is at the top and the shortest at the bottom.",
    CELL1 + C2 + 's = t["station"]\ns = s.value_counts()\ns = s.sort_index()\n' + FIG + 'ax.barh(s.index, s)\nax.set_xlabel("Trips")' + SHOW, CELL1 + C2 + STATIONS + FIG + 'ax.barh(s.index, s)\nax.set_xlabel("Trips")' + SHOW, "sort_index sorts the names. You want to sort the numbers.",
    py("The ten bars are in order, with Harbour at the top", f"{BARS} == [4644, 6743, 8081, 8700, 9515, 9567, 9733, 10200, 10975, 21842]", "Use `s.sort_values()`. The last row is drawn at the top."), wrong=[CELL1 + C2 + STATIONS.replace("values()\n", "values(\n    ascending=False\n)\n") + FIG + 'ax.barh(s.index, s)' + SHOW]),
  db="trips.csv.gz"),

lesson("scatter-plots-with-a-third-column", "Scatter Plots with a Third Column", "Show two columns as dots, then add a third one with colours, shapes or a colour bar.",
  learn("One dot for each day", """In Section 5, `corr` gave r = 0.79 for trips and temperature. Now look at the 699 days themselves. The table `d` has one row for each day.
@
@""", C("scatter", "alpha"),
    code=FRAME + C4 + FIG + 'ax.scatter(\n    d["temp"], d["trips"],\n    alpha=0.5\n)' + LABELS + SHOW,
    after=[RUNALL, "The dots go up to the right: more trips on warm days. But it is one wide cloud.", "One dot is alone at the top, with 437 trips. It is 15 August 2026, the day of the festival in Section 5."],
    cheat=[('ax.scatter(a, b)', "A dot for each row."), ("alpha=0.5", "Half see-through.")]),
  learn("Two groups, two colours, two shapes", """Why is the cloud so wide? Perhaps because of the rain. Split the days into wet and dry, and draw each group in its own colour.
@
Some people cannot tell some colours apart. So give each group its own shape too.""", C("Marker"), image="colour-and-shape",
    code=FRAME + C4 + WETDRY + "print(len(dry), len(wet))\n" + FIG + DRYDOTS + WETDOTS + LABELS + "\nax.legend()" + SHOW,
    after=[RUNALL, "Now you see two bands: 480 dry days, and 219 wet days below them.", "Both bands go up with the temperature."],
    cheat=[('marker="x"', "Draw an x, not a dot."), ('color="navy"', "One colour for all. Write color, not colour.")]),
  learn("Check what you see", """Your eyes can be wrong, so check with numbers. Take the days with 20 to 24 degrees. How many trips were there on a dry day, and how many on a wet one?""",
    code=FRAME + C4 + 'ok = d["temp"].between(20, 24)\nx = d[ok]\nrain = x["rain"] > 0\nn = x["trips"]\nprint(n[~rain].mean())\nprint(n[rain].mean())',
    after=[RUNALL, "At the same temperature, a dry day has about 214 trips and a wet day about 142.", "So the two bands are real. They do not come from the temperature."],
    cheat=[('s.between(20, 24)', "True from 20 to 24.")]),
  learn("A number as a colour", """Wet or dry are two groups. But how much rain fell is a number. For a number, use a scale of colours. Here are only the wet days.
@
`c=` takes one number for each dot, and `cmap` chooses the colours. Here yellow means a little rain and dark purple means a lot.""", C("Colour bar"), image="groups-or-number",
    code=FRAME + C4 + 'wet = d[d["rain"] > 0]\n' + FIG + 'dots = ax.scatter(\n    wet["temp"], wet["trips"],\n    c=wet["rain"],\n    cmap="viridis_r",\n    edgecolor="grey"\n)\nfig.colorbar(\n    dots, label="Rain (mm)"\n)' + LABELS + SHOW + C5 + 'x = wet[wet["temp"] >= 20]\nlow = x[x["rain"] < 5]\nhigh = x[x["rain"] >= 10]\nprint(low["trips"].mean())\nprint(high["trips"].mean())\nprint(len(high))',
    after=[RUNALL, "From 20 degrees, days with under 5 mm of rain have about 155 trips. Days with 10 mm or more have about 137.", "But only 12 days had that much rain. So we say: this is a hint, not a finding."],
    cheat=[('c=wet["rain"]', "One number for each dot."), ('cmap="viridis_r"', "Yellow is low, purple is high."), ('fig.colorbar(dots)', "The scale beside the chart.")], remember=REM[3]),
  quiz("Why do you give the two groups different markers, and not only different colours?", "So that people who cannot tell the colours apart can read it", "So that Matplotlib can work out the mean of each group", "So that the chart starts at zero on both of its sides", "So that the dots of one group never cover the others",
    why="Colour alone does not work for everyone, or on a black-and-white print. A second sign, such as the shape, does."),
  quiz("Predict: how many dots will this code draw? Choose, then run it to check.", "2", "4", "1", "3", why="Only two of the days have rain over 0, and each row gives one dot.",
    code=PD + PLT + 'd = pd.DataFrame({\n    "temp": [5, 12, 20, 25],\n    "trips": [60, 90, 80, 99],\n    "rain": [0, 3, 8, 0]\n})\nwet = d[d["rain"] > 0]\n' + FIG + 'ax.scatter(\n    wet["temp"], wet["trips"]\n)\nlen(wet)'),
  gaps("Draw the wet days, with the rain as a colour and a scale beside the chart.", FRAME + C4 + 'wet = d[d["rain"] > 0]\n' + FIG + 'dots = ax.[[scatter]](\n    wet["temp"], wet["trips"],\n    [[c]]=wet["rain"]\n)\nfig.[[colorbar]](dots)\nplt.show()', ["legend", "color", "plot"], "c takes one number for each dot. color takes one colour name. A colour bar explains the numbers."),
  task("Your turn: members and the temperature", "Do **members** ride more on warm days too? Draw one dot for each day: the temperature below, and the number of **member** trips at the side. Use `alpha=0.5` and label both axes.",
    CELL1 + C2 + WEATHER + C3 + YOUR, CELL1 + C2 + WEATHER + C3 + 'm = t[t["rider"] == "Member"]\nn = m.resample("D").size()\n' + FIG + 'ax.scatter(\n    w["max_temp"], n,\n    alpha=0.5\n)\nax.set_xlabel("Temperature")\nax.set_ylabel("Member trips")' + SHOW, 'Keep the member rows and count with resample("D").size(). Then ax.scatter(w["max_temp"], n).',
    py("699 dots, with the temperature below and member trips at the side", f"len({A}.collections[0].get_offsets()) == 699 and round(float({A}.collections[0].get_offsets()[:, 1].sum())) == 61396", "Count the member trips of each day. Put the temperature first and the trips second."),
    py("The dots are see-through", f"{A}.collections[0].get_alpha() == 0.5", "Add `alpha=0.5` in `ax.scatter`."), LABELLED),
  task("Your turn: weekend or weekday?", "Cells 1 to 3 make the table `d`, and cell 4 splits it into `end` (Saturday and Sunday) and `week`. Draw both groups in one scatter chart. Give each group its own **colour**, **marker** and **label**, and add a legend and both axis labels.",
    FRAME + C4 + 'sat = d.index.dayofweek > 4\nend = d[sat]\nweek = d[~sat]\n' + YOUR, FRAME + C4 + 'sat = d.index.dayofweek > 4\nend = d[sat]\nweek = d[~sat]\n' + FIG + 'ax.scatter(\n    week["temp"],\n    week["trips"],\n    color="chocolate",\n    alpha=0.5,\n    label="Weekday"\n)\nax.scatter(\n    end["temp"], end["trips"],\n    color="navy",\n    marker="x",\n    label="Weekend"\n)' + LABELS + "\nax.legend()" + SHOW, "Copy the two ax.scatter parts of the lesson. Use week and end, not dry and wet.",
    py("Both groups are in one chart: 499 and 200 days", f"sorted(len(c.get_offsets()) for c in {A}.collections) == [200, 499]", "Use `ax.scatter` twice before `plt.show()`: once for `week` and once for `end`."),
    py("The groups have two colours", f"len({{tuple(c.get_facecolor()[0][:3]) if len(c.get_facecolor()) else tuple(c.get_edgecolor()[0][:3]) for c in {A}.collections}}) == 2", "Give each group its own `color`."),
    py("The groups have two markers", f"len({{len(c.get_paths()[0].vertices) for c in {A}.collections}}) == 2", 'Give one group another marker, such as `marker="x"`.'), LEGEND, LABELLED),
  task("Spot the bug: an empty legend", "Run the code. The page says that there is nothing to put in the legend. Fix the code, so that the legend says which colour is dry and which is wet.",
    FRAME + C4 + WETDRY + FIG + DRYDOTS.replace(', label="Dry"', "") + WETDOTS.replace(', label="Wet"', "") + LABELS + "\nax.legend()" + SHOW, FRAME + C4 + WETDRY + FIG + DRYDOTS + WETDOTS + LABELS + "\nax.legend()" + SHOW, "ax.legend() uses the label of each group. Do they have one?",
    py("Both groups are still there", f"sorted(len(c.get_offsets()) for c in {A}.collections) == [219, 480]", "Keep both `ax.scatter` parts."), LEGEND),
  db="trips.csv.gz weather.csv"),

lesson("small-multiples", "Small Multiples", "Draw one small chart for each group, all with the same scale, in one loop.",
  learn("Too many lines", """How did the ten stations do in 2026? You can put ten lines in one chart. Try to follow Museum.
@
A **loop** does the same lines for each name in a list. You know it from Python Basic.""", C("Small multiples"),
    code=CELL1 + C2 + Y26 + 'names = y["station"].unique()\nnames = sorted(names)\n' + FIG + "for name in names:\n    s = n[name]\n    ax.plot(\n        s.index.month, s,\n        label=name\n    )\nax.set_ylim(0)\nax.legend(fontsize=7)" + SHOW,
    after=[RUNALL, "Ten lines in ten colours. Many lines cross, and the legend covers part of the chart.", "You see that Harbour is high. The rest is hard to read."],
    cheat=[("for name in names:", "Do this for each name.")]),
  learn("Four charts, one loop", """Give each station its own small chart. `plt.subplots(2, 2)` makes 2 rows with 2 charts. Now `axs` holds four charts.
@
@
`zip` goes through two lists together: the first chart and the first name, then the second chart and the second name.
Start at zero **after** all the lines are drawn, in a short loop of its own. If you do it too early, the first chart decides the top for all, and a taller line is cut off.""", C("axs.flat", "sharey"), image="axs-and-names",
    code=CELL1 + C2 + Y26 + 'names = [\n    "Beach", "Castle",\n    "Lighthouse", "Market"\n]\nfig, axs = plt.subplots(\n    2, 2, sharey=True,\n    layout="constrained"\n)\n' + LOOP + SHOW,
    after=[RUNALL, "Lighthouse falls to 143 trips in April and 119 in May. It was closed for building work.", "In the same months, the other three go up."],
    cheat=[("plt.subplots(2, 2)", "2 rows with 2 charts."), ("zip(axs.flat, names)", "Each chart with a name."), ("sharey=True", "One scale for all.")]),
  learn("The same scale, or not?", """What happens without the same scale? Compare Harbour, the biggest station, with Hospital, the smallest.""", image="same-scale",
    code=CELL1 + C2 + Y26 + 'names = [\n    "Harbour", "Hospital"\n]\nsame = False\nfig, axs = plt.subplots(\n    1, 2, sharey=same,\n    layout="constrained"\n)\n' + LOOP + SHOW,
    after=[RUNALL, "The two stations look about the same size. Now read the numbers at the side: Harbour goes up to about 1,500, and Hospital to about 250.", "Change `same = False` to `same = True` and run cell 2 again. Hospital is now a low, flat line. That is the truth."],
    cheat=[('layout="constrained"', "Charts do not cover each other.")]),
  learn("All ten stations", """Ten charts need more room. Make the figure taller: 5 rows with 2 charts.
@""", C("figsize"),
    code=CELL1 + C2 + Y26 + 'names = y["station"].unique()\nnames = sorted(names)\nfig, axs = plt.subplots(\n    5, 2, figsize=(4.8, 8),\n    sharex=True, sharey=True,\n    layout="constrained"\n)\n' + LOOP + SHOW,
    after=[RUNALL, "Now you can find Museum at once. Only Lighthouse has the hole in spring.", "`sharex=True` writes the months only under the last row."],
    cheat=[("figsize=(4.8, 8)", "4.8 wide and 8 high."), ("sharex=True", "One scale below.")], remember=REM[4]),
  quiz("Two small charts have different scales at the side. What can go wrong?", "A small station can look as busy as a big one", "Matplotlib shows an error and draws nothing", "The two charts always cover each other", "The names of the stations are in the wrong place",
    why="People compare the height of the lines, not the numbers at the side. So use sharey=True."),
  quiz("Predict: which number will this code show under the charts? Choose, then run it to check.", "6", "2", "3", "5", why="2 rows with 3 charts make 6 charts.",
    code=PLT + "fig, axs = plt.subplots(2, 3)\nlen(axs.flat)"),
  gaps("Draw a chart for each name, all with the same scale.", CELL1 + C2 + Y26 + 'names = ["Beach", "Park"]\nfig, axs = plt.subplots(\n    1, 2, [[sharey]]=True\n)\npairs = zip([[axs.flat]], names)\nfor ax, name in pairs:\n    s = n[name]\n    ax.plot(s.index.month, s)\n    ax.[[set_title]](name)\nplt.show()', ["figsize", "fig", "legend"], "sharey gives one scale, axs.flat gives the charts one by one, and set_title writes the name."),
  task("Your turn: four more stations", "Cell 2 counts the trips of 2026 for each station and month, as `n`. Draw four small charts, for **Harbour, University, Museum and Park**. Use the same scale, start at zero, and write the name as the title of each chart.",
    CELL1 + C2 + Y26.rstrip("\n") + C3 + YOUR, CELL1 + C2 + Y26.rstrip("\n") + C3 + 'names = [\n    "Harbour", "University",\n    "Museum", "Park"\n]\nfig, axs = plt.subplots(\n    2, 2, sharey=True,\n    layout="constrained"\n)\n' + LOOP + SHOW, "Use the code of the lesson with four other names.",
    py("Four charts with the right lines and names", '{a.get_title(): int(a.lines[0].get_ydata()[7]) for a in _charts[-1].axes} == {"Harbour": 1477, "University": 547, "Museum": 443, "Park": 464}', "Each chart needs one line with the 11 months, and the station as its title."),
    py("All four have the same scale, from zero", SAME + f" and {A}.get_ylim()[0] == 0", "Use `sharey=True`, and start each chart at zero with `ax.set_ylim(0)`."), WHOLE,
    wrong=[CELL1 + C2 + Y26 + 'names = [\n    "Museum", "Park",\n    "University", "Harbour"\n]\nfig, axs = plt.subplots(\n    2, 2, sharey=True\n)\n' + LOOP.replace("\nfor ax in axs.flat:", "") + SHOW]),
  task("Your turn: members and visitors", "Draw **two** charts, one below the other (2 rows, 1 column): the trips of each month of 2025 for **Member** and for **Visitor**. Use the same scale, start at zero, and write the kind of rider as the title.",
    CELL1 + C2 + YOUR, CELL1 + C2 + 'y = t.loc["2025"]\ng = y.groupby("rider")\nn = g.resample("MS").size()\nnames = ["Member", "Visitor"]\nfig, axs = plt.subplots(\n    2, 1, sharey=True,\n    layout="constrained"\n)\n' + LOOP + SHOW, 'Group by "rider", not by "station". Then plt.subplots(2, 1, sharey=True).',
    py("Two charts, for Member and Visitor", '{a.get_title(): int(a.lines[0].get_ydata()[6]) for a in _charts[-1].axes} == {"Member": 3094, "Visitor": 2865}', "Each chart needs one line with the 12 months of 2025, and `Member` or `Visitor` as its title."),
    py("One chart is below the other", "_charts[-1].axes[0].get_position().y0 > _charts[-1].axes[1].get_position().y1 - 0.01", "Use `plt.subplots(2, 1)`: 2 rows and 1 column."),
    py("Both have the same scale, from zero", SAME + f" and {A}.get_ylim()[0] == 0", "Use `sharey=True`, and start each chart at zero with `ax.set_ylim(0)`."), WHOLE),
  task("Spot the bug: two stations of the same size?", "In this picture, University and Hospital look about the same. But University has more than twice as many trips. Fix the code, so that you can compare the two charts.",
    CELL1 + C2 + Y26 + 'names = [\n    "University", "Hospital"\n]\nfig, axs = plt.subplots(\n    1, 2,\n    layout="constrained"\n)\n' + LOOP + SHOW, CELL1 + C2 + Y26 + 'names = [\n    "University", "Hospital"\n]\nfig, axs = plt.subplots(\n    1, 2, sharey=True,\n    layout="constrained"\n)\n' + LOOP + SHOW, "Look at the numbers at the side of each chart. Are they the same?",
    py("Both charts are still there", "[a.get_title() for a in _charts[-1].axes] == [\"University\", \"Hospital\"]", "Keep the two charts with their titles."), py("Both have the same scale", SAME, "Use `sharey=True` in `plt.subplots`."), WHOLE),
  db="trips.csv.gz"),

lesson("labels-colour-and-contrast", "Labels, Colour and Contrast", "Make a chart that says what you found, that everybody can read, and that does not mislead.",
  learn("Say it in the title", """“Trips at each station” says what the chart holds. A better title says what you **found**. Then the reader knows where to look.
@
@""", C("set_title", "bar_label"),
    code=CELL1 + C2 + STATIONS + FIG + 'bars = ax.barh(s.index, s)\nax.bar_label(\n    bars, fmt="{:,.0f}",\n    padding=3\n)\nax.set_xlim(0, 27000)\nax.set_xlabel("Trips")\nax.set_title(\n    "Harbour is about twice\\n"\n    "as busy as the next one"\n)' + SHOW,
    after=[RUNALL, "The title is the finding. The numbers show how big it is.", "`\\n` in a text starts a new line. `ax.set_xlim(0, 27000)` makes room for the numbers."],
    cheat=[('ax.set_title("...")', "Write the title."), ("ax.bar_label(bars)", "A number for each bar."), ('fmt="{:,.0f}"', "Commas and no decimals."), ("ax.set_xlim(0, 27000)", "Where the bottom starts, ends.")]),
  learn("One strong colour", """The title talks about Harbour. So make Harbour stand out.
@
Give `color` a list with one colour for each bar. `["grey"] * 9` makes a list with nine times grey. The last bar is at the top.""", C("Highlight"),
    code=CELL1 + C2 + STATIONS + 'c = ["grey"] * 9 + ["navy"]\n' + FIG + 'bars = ax.barh(\n    s.index, s, color=c\n)\nax.bar_label(\n    bars, fmt="{:,.0f}",\n    padding=3\n)\nax.set_xlim(0, 27000)\nax.set_xlabel("Trips")\nax.set_title(\n    "Harbour is about twice\\n"\n    "as busy as the next one"\n)' + SHOW,
    after=[RUNALL, "Your eye goes to Harbour first.", "The bar also has its number and its place at the top. So the chart works without colour too."],
    cheat=[('["grey"] * 9 + ["navy"]', "Nine grey, the last one navy.")]),
  learn("Can everybody see it?", """A pale colour on white is hard to see, above all in sunlight or with weak eyes.
@
For bars, lines and dots, use 3 or more. For text, use 4.5 or more. Our [Accessible Colour Finder](../tools/accessible-colour-finder.html) measures it for you.
With two lines, do not use colour alone. `linestyle="--"` makes one of them a broken line.""", C("Contrast ratio"), image="contrast",
    code="# Cell 1\n" + PLT + "names = [\n    \"yellow\", \"silver\",\n    \"grey\", \"navy\"\n]\n" + FIG + 'ax.barh(\n    names, [1, 1, 1, 1],\n    color=names\n)' + SHOW + C2 + FIG + 'x = [1, 2, 3]\nax.plot(\n    x, [4, 6, 5],\n    color="navy", label="A"\n)\nax.plot(\n    x, [3, 4, 6],\n    color="chocolate",\n    linestyle="--", label="B"\n)\nax.legend()' + SHOW,
    after=[RUNALL, "Yellow (1.1) and silver (1.8) are hard to see on white. Grey (3.9) and navy (16.0) are clear.", "In the second chart, line B is another colour **and** a broken line."],
    cheat=[('linestyle="--"', "A broken line.")]),
  learn("The cut axis", """In Section 5, the manager said that the posters worked, because August 2026 had more trips. Here is a chart that “proves” it. Look at the side: where does it start?""", image="cut-axis",
    code=CELL1 + C2 + 'n = t.resample("MS").size()\na = n.loc["2025-08-01"]\nb = n.loc["2026-08-01"]\nyears = ["2025", "2026"]\n' + FIG + 'ax.bar(years, [a, b])\nax.set_ylim(5400, 5900)\nax.set_ylabel("August trips")' + SHOW + "\nprint((b - a) / a * 100)",
    after=[RUNALL, "The second bar looks 4.4 times as tall. The real difference is 5.7 percent.", "Change the line to `ax.set_ylim(0)` and run cell 2 again. Now the bars are almost the same."],
    cheat=[("ax.bar(names, values)", "Bars that stand up.")], remember=REM[5]),
  quiz("Which title is the best for a chart of the stations?", "Harbour is twice as busy as the next station", "A bar chart that was made with Matplotlib", "The number of trips for each station, 2025-2026", "Interesting facts about our ten bike stations",
    why="It says what the reader should see. The label below the chart can say that the numbers are trips."),
  quiz("Predict: how many times as tall will the second bar look, if the axis starts at 5400? Choose, then run it to check.", "4.4", "1.1", "5.7", "2.0", why="From 5400, the first bar is 93 high and the second one is 408 high. 408 / 93 is 4.4.",
    code="a = 5493\nb = 5808\nstart = 5400\nx = (b - start) / (a - start)\nround(x, 1)"),
  gaps("Highlight the top bar and write the numbers.", CELL1 + C2 + STATIONS + 'c = ["grey"] * [[9]] + ["navy"]\n' + FIG + 'bars = ax.barh(\n    s.index, s, [[color]]=c\n)\nax.[[bar_label]](bars)\nplt.show()', ["10", "label", "colour"], "Ten stations: nine grey bars and one navy bar. bar_label writes the numbers."),
  task("Your turn: the quietest station", "Now the story is about **Hospital**, the quietest station. Draw the ten stations as sorted bars. Highlight only Hospital, write the number at each bar, and use the title to say what you found.",
    CELL1 + C2 + STATIONS + YOUR, CELL1 + C2 + STATIONS + 'c = ["navy"] + ["grey"] * 9\n' + FIG + 'bars = ax.barh(\n    s.index, s, color=c\n)\nax.bar_label(\n    bars, fmt="{:,.0f}",\n    padding=3\n)\nax.set_xlim(0, 27000)\nax.set_xlabel("Trips")\nax.set_title(\n    "Hospital is the quietest"\n)' + SHOW, "Hospital is the first bar. So the list of colours starts with the strong one.",
    py("The ten bars are sorted", f"{BARS} == [4644, 6743, 8081, 8700, 9515, 9567, 9733, 10200, 10975, 21842]", "Draw `s` with `ax.barh`."),
    py("Only Hospital has its own colour", f"len({{p.get_facecolor() for p in {A}.patches[1:]}}) == 1 and {A}.patches[0].get_facecolor() != {A}.patches[1].get_facecolor()", 'Use the list `["navy"] + ["grey"] * 9`.'),
    py("Each bar has its number", f"len({A}.texts) == 10", "Use `ax.bar_label(bars)`."), py("The title names Hospital", f'"hospital" in {A}.get_title().lower()', "Write a title with the word Hospital.")),
  task("Your turn: a chart for everybody", "Yellow and silver lines are hard to see. Choose **two clear colours** (contrast 3 or more on white). Make one of the lines a **broken line**, so that the chart also works without colour.",
    CELL1 + C2 + 'y = t.loc["2025"]\ng = y.groupby("rider")\nn = g.resample("MS").size()\na = n["Member"]\nb = n["Visitor"]\n' + FIG + 'ax.plot(\n    a.index.month, a,\n    color="yellow",\n    label="Member"\n)\nax.plot(\n    b.index.month, b,\n    color="silver",\n    label="Visitor"\n)\nax.set_ylim(0)\nax.set_xlabel("Month of 2025")\nax.set_ylabel("Trips")\nax.legend()' + SHOW,
    CELL1 + C2 + 'y = t.loc["2025"]\ng = y.groupby("rider")\nn = g.resample("MS").size()\na = n["Member"]\nb = n["Visitor"]\n' + FIG + 'ax.plot(\n    a.index.month, a,\n    color="navy",\n    label="Member"\n)\nax.plot(\n    b.index.month, b,\n    color="chocolate",\n    linestyle="--",\n    label="Visitor"\n)\nax.set_ylim(0)\nax.set_xlabel("Month of 2025")\nax.set_ylabel("Trips")\nax.legend()' + SHOW, 'Try "navy" and "chocolate", and add linestyle="--" to one of them.',
    py("Two lines in two colours", f"len({A}.lines) == 2 and {A}.lines[0].get_color() != {A}.lines[1].get_color()", "Keep both lines, and give each one its own colour."),
    py("Both colours have a contrast of 3 or more", f"all({RATIO}(x.get_color()) >= 3 for x in {A}.lines)", "One colour is still too pale. Try `navy`, `grey`, `chocolate` or `darkgreen`."),
    py("The lines have two styles", f"len({{x.get_linestyle() for x in {A}.lines}}) == 2", 'Add `linestyle="--"` to one line.')),
  task("Spot the bug: a chart that misleads", "This chart makes it look as if Market has several times as many trips as Beach. Fix it, so that the bars show the real difference.",
    CELL1 + C2 + 's = t["station"]\nn = s.value_counts()\nnames = ["Beach", "Market"]\n' + FIG + 'ax.bar(names, n[names])\nax.set_ylim(9400, 10300)\nax.set_ylabel("Trips")' + SHOW, CELL1 + C2 + 's = t["station"]\nn = s.value_counts()\nnames = ["Beach", "Market"]\n' + FIG + 'ax.bar(names, n[names])\nax.set_ylim(0)\nax.set_ylabel("Trips")' + SHOW, "Where must bars start?",
    py("The two bars are still there", f"[int(p.get_height()) for p in {A}.patches] == [9567, 10200]", "Keep the bars for Beach and Market."), ZERO),
  db="trips.csv.gz"),
]

# ---------- Quiz and project ----------

P1 = CELL1 + C2 + WEATHER + C3 + 'r = t["rider"]\nv = t[r == "Visitor"]\nv = v.loc["2025"]\nprint(len(v))'
TEST = "\n\n" + FIG + "%s(ax)\nplt.show()"
P2 = P1 + C4 + 'def months(ax):\n    r = v.resample("MS")\n    n = r.size()\n    ax.plot(n.index.month, n)\n    ax.set_ylim(0)\n    ax.set_xlabel("Month")\n    ax.set_ylabel("Trips")\n    ax.set_title(\n        "Busiest: June-August"\n    )' + TEST % "months"
P3 = P2 + C5 + 'def stations(ax):\n    s = v["station"]\n    s = s.value_counts()\n    s = s.sort_values()\n    c = ["grey"] * 9\n    c = c + ["navy"]\n    ax.barh(\n        s.index, s, color=c\n    )\n    ax.set_xlabel("Trips")\n    ax.set_title(\n        "Harbour is far ahead"\n    )' + TEST % "stations"
P4 = P3 + "\n\n# Cell 6\n" + 'def minutes(ax):\n    b = range(0, 130, 10)\n    ax.hist(\n        v["minutes"], bins=b,\n        edgecolor="white"\n    )\n    ax.set_xlabel("Minutes")\n    ax.set_ylabel("Trips")\n    ax.set_title(\n        "Often 30-39 minutes"\n    )' + TEST % "minutes"
SPLIT = 'day = v.resample("D")\nd = pd.DataFrame({\n    "n": day.size(),\n    "temp": w["max_temp"],\n    "rain": w["rain_mm"]\n})\nd = d.loc["2025"]\nwet = d[d["rain"] > 0]\ndry = d[d["rain"] == 0]'
P5 = P4 + "\n\n# Cell 7\n" + SPLIT + '\n\ndef weather(ax):\n    ax.scatter(\n        dry["temp"], dry["n"],\n        color="chocolate",\n        alpha=0.5, label="Dry"\n    )\n    ax.scatter(\n        wet["temp"], wet["n"],\n        color="navy",\n        marker="x",\n        label="Wet"\n    )\n    ax.legend()\n    ax.set_xlabel("Degrees")\n    ax.set_ylabel("Trips")\n    ax.set_title(\n        "Best: warm, dry days"\n    )' + TEST % "weather"
P6 = P5 + "\n\n# Cell 8\n" + 'fig, axs = plt.subplots(\n    4, 1, figsize=(4.8, 14),\n    layout="constrained"\n)\nmonths(axs[0])\nstations(axs[1])\nminutes(axs[2])\nweather(axs[3])\nplt.show()'
S = "One Page, Four Charts %d of 7: "
NAMED = "all(a.get_xlabel() and (a.get_title() or a.get_title('left')) for a in _charts[-1].axes)"
TITLED = py("It has a title and a label below", NAMED, "Use `ax.set_title` and `ax.set_xlabel` in your function.")
PARTS = "def line(ax):\n    x = [1, 2, 3]\n    ax.plot(x, [2, 5, 4])\n    ax.set_title(\"A line\")\n\ndef bars(ax):\n    names = [\"A\", \"B\"]\n    ax.barh(names, [3, 7])\n    ax.set_title(\"Bars\")"

lessons.append(lesson("one-page-four-charts", "Quiz and Project: One Page, Four Charts", "Check what you know, then answer a manager's question with four charts on one page.",
  learn("Section 6 in a nutshell", """- **Make, draw, show:** `plt.subplots()`, then draw on `ax`, then `plt.show()`, all in one cell.
- **Choose the chart:** bars for groups, a line for time, a histogram for the shape of one column, and dots for two columns of numbers.
- **A third column:** colours and markers for groups, and a colour bar for a number.
- **Small multiples:** one small chart for each group, all with the same scale.
- **Honest and clear:** the title says what you found, bars start at zero, and the colours have enough contrast.
First answer six quiz questions. Then learn one last trick and do the project."""),
  quiz("You have the number of repairs for six kinds of problems. Which chart do you draw?", "Sorted bars, with one bar for each problem", "A line that goes from problem to problem", "A histogram with a bin for each problem", "A scatter chart with a dot for each repair",
    why="Six kinds of problems are six groups. Groups need bars."),
  quiz("A chart has dry and wet days. How does everybody see which is which?", "Two colours, two markers and a legend", "Two shades of yellow and a long title", "One colour and a scale that starts at zero", "Two colours and no legend, to save space",
    why="The marker helps people who cannot tell the colours apart, and the legend says what each one means."),
  quiz("You draw a histogram with bins from 0 to 90. What happens to a trip of 120 minutes?", "It is not in the chart, and there is no warning", "It goes into the last bar, with the longest trips", "Matplotlib makes one more bar for it by itself", "The code stops and shows you an error message",
    why="Values outside the bins disappear. Count them and say so."),
  quiz("Ten small charts show ten stations. What do they need?", "The same scale at the side", "Ten different bright colours", "A legend in each of the charts", "A different kind of chart each",
    why="With sharey=True you can compare the charts. Each one has its own title, so it needs no legend."),
  quiz("Which title says what you found?", "Most visitor trips take 20 to 50 minutes", "Histogram of the column minutes", "Visitor trips in 2025, in minutes", "Chart number 3 of the report",
    why="A good title is a finding. The others only say what the chart holds."),
  tf("Bars may start at 5,000 when all the values are above 5,000.", False, "People compare how long the bars are. If bars do not start at zero, a small difference looks huge."),
  learn("A chart as a function", """In the project, four charts go on one page. You will draw each chart twice: first alone, to check it, and then on the page. Do not write the code twice. Put it in a **function** that gets `ax`, the place to draw.
You made functions in Section 3. This one needs no `return`, because it only draws.""", image="charts-as-functions",
    code="# Cell 1\n" + PLT + "\n" + PARTS + C2 + FIG + "line(ax)\nplt.show()" + C3 + "fig, axs = plt.subplots(\n    2, 1, layout=\"constrained\"\n)\nline(axs[0])\nbars(axs[1])\nplt.show()",
    after=[RUNALL, "Cell 2 draws the line alone. Cell 3 draws the line and the bars on one page.", "With one column of charts, `axs[0]` is the chart at the top."],
    cheat=[("def line(ax):", "A function that draws on ax."), ("line(axs[0])", "Draw it in the top chart.")]),
  task(S % 1 + "the visitors of 2025 (1 mark)", "The manager says: **“Next year I can pay one guide to help our visitors: at one station, for three months in a row. Where and when? Show me on one page.”**\nUse the **visitor** trips of **2025**, the last full year.\n- Open **trips.csv** with real dates as row labels, and **weather.csv** with each day only once. Call the weather table `w`.\n- Keep the visitor trips of 2025 in a table `v`.\n- Print how many there are.",
    "# Cell 1\n" + PD + PLT + "# Step 1", P1, 'Open both files with parse_dates. Keep the rows where rider is "Visitor", then v.loc["2025"], and print len(v).',
    py("Prints the number of visitor trips in 2025 (1 mark)", '"19420" in _out.replace(",", "")', "Keep the visitor rows, then the year 2025, and print `len(v)`."),
    py("The tables are called v and w, and w has each day once", "len(v) == 19420 and len(w) == 699", "Name the visitor trips `v` and the weather `w`. Use `w.drop_duplicates()`: the file has one week twice."), project=True),
  task(S % 2 + "when? (2 marks)", "Chart 1 shows **when** visitors come. Write a function `months(ax)` that draws a **line** with the trips of each month, **from zero**. Give it a label below and a title that says what you found. Then draw it.",
    P1 + C4 + "# Step 2", P2, 'Inside the function: v.resample("MS").size(), ax.plot, ax.set_ylim(0), the labels and the title.',
    py("The line has the 12 months (1 mark)", f"len({A}.lines) == 1 and {LINE_Y} == [550, 622, 888, 1449, 2057, 2770, 2865, 2698, 2140, 1518, 1159, 704]", "Count the trips of `v` for each month, and draw one line."),
    py("It starts at zero, with a title and a label below (1 mark)", f"{A}.get_ylim()[0] == 0 and {NAMED}", "Use `ax.set_ylim(0)`, `ax.set_title` and `ax.set_xlabel`."),
    py("The function is called months", "callable(months)", "Start with `def months(ax):`."), project=True, wrong=[P2.replace("    ax.set_ylim(0)\n", "")]),
  task(S % 3 + "where? (2 marks)", "Chart 2 shows **where** they start. Write a function `stations(ax)` that draws the ten stations as **sorted bars** to the right, with the longest at the top. **Highlight** the top one. Add a label below and a title.",
    P2 + C5 + "# Step 3", P3, 'value_counts(), sort_values(), then ax.barh with a list of colours: nine times grey and one navy.',
    py("The ten bars are sorted, with Harbour at the top (1 mark)", f"{BARS} == [177, 741, 1027, 1572, 1654, 1740, 1848, 2166, 2400, 6095]", "Count the stations of `v`, and use `sort_values()` before you draw."),
    py("Only the top bar has its own colour (1 mark)", f"len({{p.get_facecolor() for p in {A}.patches[:9]}}) == 1 and {A}.patches[9].get_facecolor() != {A}.patches[0].get_facecolor()", "Give `color` a list: nine grey, then one strong colour."), TITLED,
    py("The function is called stations", "callable(stations)", "Start with `def stations(ax):`."), project=True, wrong=[P3.replace("    s = s.sort_values()\n", ""), P3.replace(", color=c", "")]),
  task(S % 4 + "how long? (1 mark)", "Chart 3 shows **how long** they ride. Write a function `minutes(ax)` that draws a **histogram** of the minutes, in groups of 10 from 0 to **120**. Add a label below and a title.",
    P3 + "\n\n# Cell 6\n# Step 4", P4, "range(0, 130, 10) gives the edges 0, 10, 20 and so on, up to 120.",
    py("12 groups of 10 minutes (1 mark)", f"[int(p.get_height()) for p in {A}.patches] == [8, 1056, 4244, 5071, 3796, 2417, 1325, 656, 366, 190, 95, 50]", "Use `ax.hist` with `bins=range(0, 130, 10)`."), TITLED,
    py("The function is called minutes", "callable(minutes)", "Start with `def minutes(ax):`."), project=True, wrong=[P4.replace("130, 10", "140, 20")]),
  task(S % 5 + "which days? (2 marks)", "Chart 4 shows **which days** are busy. The start of cell 7 makes two tables, `dry` and `wet`, with a row for each day of 2025: `temp`, and `n` for the visitor trips.\nWrite a function `weather(ax)` that draws both as **dots**: temperature below, trips at the side. Use two **colours**, two **markers** and a **legend**. Add a label below and a title.",
    P4 + "\n\n# Cell 7\n" + SPLIT + "\n\n# Step 5", P5, "Two times ax.scatter in one function, each with its own color, marker and label. Then ax.legend().",
    py("Both groups are there: 253 dry and 112 wet days (1 mark)", f"sorted(len(c.get_offsets()) for c in {A}.collections) == [112, 253]", "Draw `dry` and `wet`, each with its own `ax.scatter`."),
    py("Two markers and a legend (1 mark)", f"len({{len(c.get_paths()[0].vertices) for c in {A}.collections}}) == 2 and len({A}.get_legend().get_texts()) == 2", 'Give one group `marker="x"`, give both a `label`, and add `ax.legend()`.'), TITLED,
    py("The function is called weather", "callable(weather)", "Start with `def weather(ax):`."), project=True, wrong=[P5.replace('        marker="x",\n', ""), P5.replace("    ax.legend()\n", "")]),
  task(S % 6 + "one page (1 mark)", "Put the four charts on **one page**, below each other: months, stations, minutes, weather. Make the figure tall enough, such as `figsize=(4.8, 14)`.\nCheck each title. Does it say what you found?",
    P5 + "\n\n# Cell 8\n# Step 6", P6, 'plt.subplots(4, 1, figsize=(4.8, 14), layout="constrained"), then months(axs[0]) and so on.',
    py("One figure holds the four charts, in this order (1 mark)", "[len(x) for x in (_charts[-1].axes[0].lines, _charts[-1].axes[1].patches, _charts[-1].axes[2].patches, _charts[-1].axes[3].collections)] == [1, 10, 12, 2] and len(_charts[-1].axes) == 4", "Use `plt.subplots(4, 1)`, then call each function with its own chart, from `axs[0]` to `axs[3]`."),
    py("Each chart has a title and a label below", NAMED, "Put `ax.set_title` and `ax.set_xlabel` in each of the four functions."), project=True, wrong=[P6.replace("weather(axs[3])\n", "")]),
  quiz("One Page, Four Charts, step 7 of 7 (1 mark). Look at your page. Which sentence can you send to the manager?", "Put the guide at Harbour from June to August. 31% of visitor trips started there, and 43% came in these three months.",
    "Put the guide at Harbour for three months in winter. Most visitor trips started there, and each month was about the same.",
    "Put the guide at Beach from June to August. Visitors come on warm days, and on warm days most of them start at the beach.",
    "Put the guide at Harbour from June to August. The charts show that warm weather makes each visitor ride for longer.",
    why="31 percent is not most, and July has five times as many visitor trips as January. Beach has fewer than half of Harbour's trips. Chart 4 counts trips, not minutes, and Section 5 showed that visitors do not ride longer on warm days.", project=True),
  learn("Well done!", "You answered a real question with one page of charts. Add up your marks: the project has 10.\n**What we still do not know:** a trip is not a question for a guide, so we do not know who needs help. And 2026 was less clear: June to August had 8,184 visitor trips, and July to September had 8,179.\nIn Section 7, you find out if a difference is real or only chance."),
  db="trips.csv.gz weather.csv"))

# ---------- Notes ----------

START = "Click **Try it** and press **Run all**. "
notes = {"title": "Section 6 notes: Charts with Matplotlib",
 "summary": "Step-by-step notes for Section 6: line charts, bars, histograms, scatter plots, small multiples, labels and contrast in Matplotlib, with diagrams, examples, common mistakes and practice tasks.",
 "concepts": [
  concept("first-plot", "your-first-plot", "Your first plot", "**Matplotlib** draws a chart in three steps: make a **figure**, draw on **ax**, and show it.", C("Matplotlib", "Figure", "Axes", "plt.show()"),
    ["Make the figure and the chart with `plt.subplots()`.", "Draw on `ax`.", "Write a label for both axes.", "Decide whether it starts at zero.", "End the cell with `plt.show()`."], ["figure-and-axes", "zero-or-not"],
    ("trips each month", START + "Then change `2025` into `2026` and look at the end of the line.", CELL1 + C2 + Y25 + FIG + 'ax.plot(month, n)\nax.set_ylim(0)\nax.set_xlabel("Month")\nax.set_ylabel("Trips")' + SHOW, ["The line is highest in July.", "It starts at zero, so you can compare the months."]),
    [('ax.title("Trips")', "The tool is called set_title.", 'ax.set_title("Trips")'), ("plt.show", "Without brackets, nothing is called.", "plt.show()"), ("fig.plot(month, n)", "You draw on ax, not on fig.", "ax.plot(month, n)")], REM[1],
    ("Easy", "The days of July", "Draw the trips of each day of July 2026 as a line, from zero.", CELL1 + C2 + YOUR, CELL1 + C2 + 'j = t.loc["2026-07"]\nn = j.resample("D").size()\n' + FIG + 'ax.plot(n.index.day, n)\nax.set_ylim(0)\nax.set_xlabel("July 2026")\nax.set_ylabel("Trips")' + SHOW, ["`n.index.day` gives the numbers 1 to 31.", "The line jumps, because each day is different."]),
    ("Medium", "Two years in one chart", "Draw the months of 2025 and of 2026 as two lines in **one** chart.", CELL1 + C2 + YOUR, CELL1 + C2 + 'n = t.resample("MS").size()\na = n.loc["2025"]\nb = n.loc["2026"]\n' + FIG + 'ax.plot(a.index.month, a)\nax.plot(\n    b.index.month, b,\n    linestyle="--"\n)\nax.set_ylim(0)\nax.set_xlabel("Month")\nax.set_ylabel("Trips")\nax.set_title(\n    "2025 and 2026 (broken)"\n)' + SHOW, ["Two times `ax.plot` before `plt.show()` gives two lines.", "2026 stops in November, because the data ends there."]), db="trips.csv.gz"),
  concept("choose-a-chart", "bars-lines-and-histograms", "Choose the chart", "Groups need **bars**, time needs a **line**, and the shape of one column needs a **histogram**.", C("barh", "bins", "Legend", "autofmt_xdate"),
    ["Ask: groups, time, or the shape of one column?", "For bars, sort the values first.", "For a histogram, choose the edges with bins.", "Count the values outside the bins.", "With two lines, add labels and a legend."], ["which-chart", "edge-of-a-bin"],
    ("the days of the week", START + "Then take away `.sort_values()` and compare.", CELL1 + C2 + 'd = t.index.day_name()\ns = pd.Series(d)\ns = s.value_counts()\ns = s.sort_values()\n' + FIG + 'ax.barh(s.index, s)\nax.set_xlabel("Trips")' + SHOW, ["`day_name()` turns a date into the name of its day.", "Wednesday has the most trips, and Sunday the fewest."]),
    [("ax.hist(names, trips)", "A histogram takes one column. Use bars for groups.", "ax.barh(names, trips)"), ("bins=5", "This means 5 groups, not groups of 5.", "bins=range(0, 95, 5)"), ("ax.legend()", "A legend needs labels.", 'ax.plot(n, label="Day")\nax.legend()')], REM[2],
    ("Easy", "Two kinds of riders", "Draw two bars: the trips of members and of visitors.", CELL1 + C2 + YOUR, CELL1 + C2 + 's = t["rider"]\ns = s.value_counts()\ns = s.sort_values()\n' + FIG + 'ax.barh(s.index, s)\nax.set_xlabel("Trips")' + SHOW, ["There are two groups, so there are two bars.", "Members have more trips: 61,396."]),
    ("Medium", "How visitors ride", "Draw a histogram of the minutes of visitors, in groups of 10 from 0 to 120. How many visitor trips are longer?", CELL1 + C2 + YOUR, CELL1 + C2 + 'r = t["rider"]\nv = t[r == "Visitor"]\nm = v["minutes"]\n' + FIG + 'ax.hist(\n    m, bins=range(0, 130, 10),\n    edgecolor="white"\n)\nax.set_xlabel("Minutes")\nax.set_ylabel("Visitor trips")' + SHOW + "\nprint((m > 120).sum())", ["The tallest bar is 30 to 39 minutes.", "The code counts the trips that are not in the chart."]), db="trips.csv.gz"),
  concept("scatter", "scatter-plots-with-a-third-column", "Dots and a third column", "**scatter** shows two columns of numbers. Colours, **markers** or a **colour bar** add a third one.", C("scatter", "Marker", "alpha", "Colour bar"),
    ["Draw one dot for each row.", "Use alpha when dots overlap.", "For a few groups, use colours, markers and a legend.", "For a number, use c and a colour bar.", "Check what you see with numbers."], ["colour-and-shape", "groups-or-number"],
    ("dry and wet days", START + "Then change `\"x\"` into `\"^\"` and look at the shape.", FRAME + C4 + WETDRY + FIG + DRYDOTS + WETDOTS + LABELS + "\nax.legend()" + SHOW, ["Each `ax.scatter` draws one group.", "The wet days are below the dry days."]),
    [('colour="red"', "Python uses the American spelling.", 'color="red"'), ('c="rain"', "c needs the numbers, not the name.", 'c=d["rain"]'), ("alpha=50", "alpha goes from 0 to 1.", "alpha=0.5")], REM[3],
    ("Easy", "Rain and trips", "Draw one dot for each day: the rain below and the trips at the side.", FRAME + C4 + YOUR, FRAME + C4 + FIG + 'ax.scatter(\n    d["rain"], d["trips"],\n    alpha=0.5\n)\nax.set_xlabel("Rain (mm)")\nax.set_ylabel("Trips a day")' + SHOW, ["Most dots are at 0, because most days are dry.", "To the right, there are fewer and fewer dots."]),
    ("Challenge", "The temperature as a colour", "Draw the dates below and the trips at the side. Show the temperature as a colour, with a colour bar.", FRAME + C4 + YOUR, FRAME + C4 + FIG + 'dots = ax.scatter(\n    d.index, d["trips"],\n    c=d["temp"],\n    cmap="viridis"\n)\nfig.colorbar(\n    dots, label="Temperature"\n)\nax.set_ylabel("Trips a day")\nfig.autofmt_xdate()' + SHOW, ["`d.index` holds the dates.", "In summer the dots are yellow (warm) and high. In winter they are dark and low."]), db="trips.csv.gz weather.csv"),
  concept("small-multiples", "small-multiples", "Small multiples", "**Small multiples** are many small charts with the same scale. A loop draws them.", C("Small multiples", "axs.flat", "sharey", "figsize"),
    ["Choose the number of rows and columns.", "Use sharey=True.", "Put the names in a list.", "Go through charts and names with zip.", "Write each name as a title.", "Start at zero after the loop."], ["axs-and-names", "same-scale"],
    ("four stations", START + "Then change one of the names and run it again.", CELL1 + C2 + Y26 + 'names = [\n    "Beach", "Castle",\n    "Lighthouse", "Market"\n]\nfig, axs = plt.subplots(\n    2, 2, sharey=True,\n    layout="constrained"\n)\n' + LOOP + SHOW, ["The loop runs four times, once for each chart.", "Only Lighthouse has a hole in spring."]),
    [("axs.plot(month, n)", "axs holds many charts. Choose one.", "axs[0, 0].plot(month, n)"), ("plt.subplots(4)", "This gives 4 rows with one chart each.", "plt.subplots(2, 2)"), ("for ax in names:", "Go through charts and names together.", "for ax, name in pairs:")], REM[4],
    ("Easy", "Two stations", "Draw Beach and Park side by side (1 row, 2 columns), for the months of 2026.", CELL1 + C2 + YOUR, CELL1 + C2 + Y26 + 'names = ["Beach", "Park"]\nfig, axs = plt.subplots(\n    1, 2, sharey=True,\n    layout="constrained"\n)\n' + LOOP + SHOW, ["1 row and 2 columns: `plt.subplots(1, 2)`.", "Both are busy in spring and summer."]),
    ("Challenge", "Four histograms", "How long do trips from Harbour, Hospital, Beach and Market take? Draw four histograms, in groups of 10 minutes up to 90. Here each chart should have its **own** scale at the side. Why?", CELL1 + C2 + YOUR, CELL1 + C2 + 'names = [\n    "Harbour", "Hospital",\n    "Beach", "Market"\n]\ns = t["station"]\nm = t["minutes"]\nfig, axs = plt.subplots(\n    2, 2, sharex=True,\n    layout="constrained"\n)\nb = range(0, 100, 10)\npairs = zip(axs.flat, names)\nfor ax, name in pairs:\n    x = m[s == name]\n    ax.hist(\n        x, bins=b,\n        edgecolor="white"\n    )\n    ax.set_title(name)' + SHOW, ["Here you compare the **shapes**, not how many trips there are. With one scale, Hospital would be too flat to see.", "Hospital has mostly short trips. Harbour has many long ones too.", "When you do this, tell your reader that the scales differ."]), db="trips.csv.gz"),
  concept("clear-charts", "labels-colour-and-contrast", "Clear and honest charts", "The title says what you found. One strong colour shows where to look, and enough **contrast** lets everybody see it.", C("set_title", "bar_label", "Highlight", "Contrast ratio"),
    ["Write your finding as the title.", "Say what the numbers are, with a label.", "Use one strong colour, and grey for the rest.", "Check the contrast.", "Start bars at zero."], ["contrast", "cut-axis"],
    ("a highlight", START + "Then highlight the second bar from the top. Change the list of colours and the title.", CELL1 + C2 + STATIONS + 'c = ["grey"] * 9 + ["navy"]\n' + FIG + 'ax.barh(\n    s.index, s, color=c\n)\nax.set_xlabel("Trips")\nax.set_title(\n    "Harbour is far ahead"\n)' + SHOW, ["The list has one colour for each bar.", "The last colour is for the bar at the top."]),
    [('ax.set_title("Chart 1")', "This does not say what you found.", 'ax.set_title(\n    "Harbour is far ahead"\n)'), ("ax.set_ylim(5400, 5900)", "Bars must start at zero.", "ax.set_ylim(0)"), ('color="yellow"', "Too pale on white: 1.1.", 'color="navy"')], REM[5],
    ("Easy", "Better words", "This chart has no words. Add a label below and a title that says what you found.", CELL1 + C2 + 's = t["rider"]\ns = s.value_counts()\n' + FIG + "ax.barh(s.index, s)" + SHOW, CELL1 + C2 + 's = t["rider"]\ns = s.value_counts()\n' + FIG + 'ax.barh(s.index, s)\nax.set_xlabel("Trips")\nax.set_title(\n    "Members make more trips"\n)' + SHOW, ["The title is a finding.", "The label says what the numbers count."]),
    ("Medium", "Highlight the building work", "Draw the trips of Lighthouse for each month of 2026 as bars that stand up (`ax.bar`). Highlight April and May, and say in the title what happened.", CELL1 + C2 + YOUR, CELL1 + C2 + 's = t["station"]\none = t[s == "Lighthouse"]\none = one.loc["2026"]\nn = one.resample("MS").size()\nc = ["grey"] * 11\nc[3] = "navy"\nc[4] = "navy"\n' + FIG + 'ax.bar(\n    n.index.month, n, color=c\n)\nax.set_xlabel("Month of 2026")\nax.set_ylabel("Trips")\nax.set_title(\n    "Closed in April and May"\n)' + SHOW, ["Positions start at 0. So April is `c[3]` and May is `c[4]`.", "The station was closed from 13 April to 24 May, so both months still have some trips."]), db="trips.csv.gz"),
  concept("one-page", "one-page-four-charts", "Many charts on one page", "Put each chart in a **function** that gets `ax`. Then you can draw it alone, or on a page with others.", [],
    ["Write a function that draws on ax.", "Draw it alone, and check it.", "Make a figure with one place for each chart.", "Call each function with its own place.", "Read the page as your reader would."], ["charts-as-functions"],
    ("two charts on one page", START + "Then change the order of the two charts.", CELL1 + C2 + 'def months(ax):\n    y = t.loc["2025"]\n    r = y.resample("MS")\n    n = r.size()\n    ax.plot(n.index.month, n)\n    ax.set_ylim(0)\n    ax.set_xlabel("Month")\n    ax.set_title("Top: July")\n\ndef riders(ax):\n    s = t["rider"]\n    s = s.value_counts()\n    ax.barh(s.index, s)\n    ax.set_xlabel("Trips")\n    ax.set_title(\n        "Members ride more"\n    )' + C3 + 'fig, axs = plt.subplots(\n    2, 1, figsize=(4.8, 7),\n    layout="constrained"\n)\nmonths(axs[0])\nriders(axs[1])' + SHOW, ["Each function draws in the place that it gets.", "The last cell only puts the charts together."]),
    [("months()", "The function needs a place to draw.", "months(axs[0])"), ("months(axs)", "axs holds all the charts. Choose one.", "months(axs[0])"), ("def months(ax)", "This line needs a colon at the end.", "def months(ax):")], ["A chart in a function can be used again.", "`axs[0]` is the chart at the top.", "On a phone, charts below each other are easier to read than side by side."],
    ("Easy", "One function, one chart", "Write a function `bars(ax)` that draws the ten stations as sorted bars. Then draw it.", CELL1 + C2 + YOUR, CELL1 + C2 + 'def bars(ax):\n    s = t["station"]\n    s = s.value_counts()\n    s = s.sort_values()\n    ax.barh(s.index, s)\n    ax.set_xlabel("Trips")\n\n' + FIG + "bars(ax)" + SHOW, ["The lines inside the function have four spaces in front.", "Nothing is drawn until you call the function."]),
    ("Challenge", "One function for every station", "Write a function `year(ax, name)` that draws the months of 2025 for one station. Use it for Harbour and for Beach, one below the other.", CELL1 + C2 + YOUR, CELL1 + C2 + 'def year(ax, name):\n    s = t["station"]\n    x = t[s == name]\n    r = x.resample("MS")\n    n = r.size().loc["2025"]\n    ax.plot(n.index.month, n)\n    ax.set_title(name)' + C3 + 'fig, axs = plt.subplots(\n    2, 1, sharey=True,\n    layout="constrained"\n)\nyear(axs[0], "Harbour")\nyear(axs[1], "Beach")\naxs[0].set_ylim(0)' + SHOW, ["The function gets two things: the place and the name.", "sharey=True works here too. So one `set_ylim(0)` is enough for both charts."]), db="trips.csv.gz"),
 ]}

finish(6, lessons, notes)
