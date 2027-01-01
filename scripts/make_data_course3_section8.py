"""Data Analysis Advanced, Section 8 Predict: content/data-course-3/section-8.json and notes-8.json. Run: python3 scripts/make_data_course3_section8.py
Key word cards, Remember boxes, findings and the project "Bikes Needed Tomorrow" were approved by Mark on 1 Jan 2027 (claude/data-analysis-advanced-section8-proposal.md).
The data is invented: trips.csv and weather.csv. Needs scipy.
Every seed is fixed, so the numbers in the texts are those that the code gives."""
from data_course3_lib import card, concept, finish, gaps, learn, lesson, py, quiz, task, tf

T = {c["word"]: c for c in (
    card("Outcome", "The number that you want to predict.", "Trips a day"),
    card("Input", "A number that you know, and that helps you to predict.", "The temperature"),
    card("Best line", "The line that is closest to the dots: the sum of the squared gaps is as small as possible. Excel calls it a trendline.", "The red line through the dots"),
    card("linregress", "Finds the best line for one input. Write the input first, then the outcome.", "stats.linregress(temp, trips)", "linregress"),
    card("Slope", "How much the prediction changes when the input goes up by 1.", "5.6 more trips for each degree", "5.6"),
    card("Intercept", "The prediction when the input is 0.", "69 trips at 0 degrees", "69"),
    card("stderr", "Shows how far the slope could be off. Go 2 of them down and 2 up to get a range.", "From 5.2 to 5.9 trips"),
    card("Outside the data", "An input that is smaller or bigger than all the inputs you have. The line may be wrong there.", "-15 degrees"),
    card("Error", "The real number minus the prediction. Also called a residual.", "124 - 107.7 = 16.3", "16.3"),
    card("Mean absolute error", "The mean size of the errors, without minus signs. MAE for short.", "24 trips a day"),
    card("R squared", "The share of the ups and downs that the line explains, from 0 to 1.", "line.rvalue ** 2 gives 0.62", "0.62"),
    card("Prediction range", "From a low to a high number, where most real values fall.", "125 to 218 trips at 20 degrees"),
    card("Model", "A rule that turns inputs into a prediction. Our line is a model.", "70 + 5.5 × degrees"),
    card("Training data", "The rows that you use to make the model.", "The days of 2025"),
    card("Test data", "Rows that the model has never seen. You use them to check it.", "The days of 2026"),
    card("Overfitting", "The model learns the training data by heart, luck included. It is then worse on new data.", "Error 0 in 2025, 35 in 2026"),
    card("0/1 column", "A yes-or-no fact as a number. 1 is yes and 0 is no.", "wet: 1 on a day with rain", "wet"),
    card("column_stack", "Puts columns side by side in one table of numbers.", "np.column_stack([a, b])", "column_stack"),
    card("lstsq", "Finds the best slopes for several inputs at once. The slopes are its first result.", "np.linalg.lstsq(x, y)[0]", "lstsq"),
    card("@", "Multiplies each input by its slope and adds everything up.", "table(test) @ b", "@"),
    card("Simple forecast", "A guess that needs no model. A model is useful only if it does better. Also called a baseline.", "The mean of the last 7 days"),
    card("shift", "Moves a column down, so that each day gets the value of an earlier day.", "trips.shift(1) is yesterday", "shift"),
    card("Data leak", "The model uses something that you cannot know yet. It looks better than it is.", "A mean that includes today"),
    card("Safety margin", "An extra amount on top of the prediction, so that you rarely have too few.", "137 trips, and 14 more", "14"),
)}
C = lambda *w: [T[x] for x in w]
REM = {
    1: ["Input first, outcome second. If you swap them, you get another line.", '"Best" means: the smallest sum of squared gaps.', "A prediction is an estimate, not a promise."],
    2: ["Say the slope with its units: trips for each degree.", "Predict only inside the range of your data.", "A slope shows that two things go together. It does not prove that one causes the other."],
    3: ["Take away the minus signs first. Without that, the mean error is 0 on the data that made the line.", "Compare your error with a plain guess, such as the mean.", "Draw the errors. A pattern means that something is missing."],
    4: ["Judge a model only on data that it has not seen.", "For a forecast, train on the past and test on later days.", "An error of 0 on the training data is a warning, not a success."],
    5: ["Each slope counts with the other inputs held the same. Do not forget the column of ones: it gives the intercept.",
        "More inputs always fit the training data at least as well. Only the test shows if they help.", "An input that helps to predict is not always a cause."],
    6: ["Try the simple forecast first, and use the same test days for both.", "Ask of each input: will I know it the evening before?",
        "A prediction is a middle number. If too few is a problem, add a safety margin."],
}


def code(*parts):
    """The parts as cells: "# Cell 1", "# Cell 2" and so on"""
    return "\n\n".join(f"# Cell {i}\n{p}" for i, p in enumerate(parts, 1))


ST = "from scipy import stats\n"
READ = '''w = pd.read_csv(
    "weather.csv",
    parse_dates=["date"]
)
w = w.drop_duplicates()
w = w.set_index("date")'''
TRIPS = '''import numpy as np
import pandas as pd
''' + ST + '''t = pd.read_csv(
    "trips.csv",
    parse_dates=["trip_date"]
)
''' + READ
DAYS = TRIPS + '''
g = t.groupby("trip_date")
w["trips"] = g.size()
temp = w["max_temp"]
trips = w["trips"]'''
LINE = "line = stats.linregress(\n    temp, trips\n)"
ERR = LINE + "\ns = line.slope * temp\npred = line.intercept + s\nmiss = trips - pred"
HB = 's = t["station"]\nh = t[s == "Harbour"]\ng = h.groupby("trip_date")\nharbour = g.size()'
SPLIT = 'train = w.loc["2025"]\ntest = w.loc["2026"]\nprint(len(train), len(test))'
TL = 'line = stats.linregress(\n    train["max_temp"],\n    train["trips"]\n)\ndef guess(d):\n    x = d["max_temp"]\n    s = line.slope * x\n    return line.intercept + s'
MAE = "def mae(real, pred):\n    miss = abs(real - pred)\n    return miss.mean()"
COL = 'rain = w["rain_mm"] > 0\nend = w.index.dayofweek > 4\nw["wet"] = rain.astype(int)\nw["end"] = end.astype(int)'
TAB = 'def table(d):\n    return np.column_stack([\n        np.ones(len(d)),\n        d["max_temp"],\n        d["wet"],\n        d["end"]\n    ])'
FIT = 'b = np.linalg.lstsq(\n    table(train),\n    train["trips"]\n)[0]'
TWO = TAB.replace('        d["wet"],\n        d["end"]\n', '        d["wet"]\n')
M5 = [DAYS + "\n" + COL, MAE + "\n" + SPLIT, TAB, FIT]
PRED = 'pred = table(test) @ b\nmae(test["trips"], pred)'
BASE = 'real = w["trips"]\nlast = real.shift(1)\nweek = real.shift(7)\nmean7 = last.rolling(7).mean()'
ERRS = 'pred = table(test) @ b\ne = test["trips"] - pred'
NP = "import numpy as np"
YOUR = "# Your code here"
RUNALL = "Click **Try it**, then press **Run all**."

# What the checks look at: every number that was printed or is on the last line
NUM = r'[float(x) for x in __import__("re").findall(r"-?\d+(?:\.\d+)?(?:e-?\d+)?", __import__("re").sub(r"(?<=\d),(?=\d{3}(?!\d))", "", _out + " " + str(_last)))]'


def near(label, fail, *values, tol=0.006):
    """Each value is among the numbers, give or take tol"""
    return py(label, " and ".join(f"any(abs(x - ({v})) <= {tol} for x in {NUM})" for v in values), fail)


# ---------- Lesson 1 ----------

LOOK = "print(len(w))\nprint(temp.min(), temp.max())\ntrips.mean()"
GUESS = "a = 50 + 8 * temp\nb = 60 + 6 * temp\nprint(((trips-a) ** 2).sum())\nprint(((trips-b) ** 2).sum())"
FITL = LINE + "\nprint(line.slope)\nprint(line.intercept)"
DRAW = 'import matplotlib.pyplot as plt\nx = np.array([-5, 30])\ny = line.intercept\ny = y + line.slope * x\nfig, ax = plt.subplots()\nax.scatter(\n    temp, trips, alpha=0.3\n)\nax.plot(x, y, color="red")\nax.set_xlabel("Temperature")\nax.set_ylabel("Trips a day")\nplt.show()'
H25 = "line = stats.linregress(\n    temp, harbour\n)\nprint(line.slope)\nline.intercept+line.slope*25"
SWAP = "line = stats.linregress(\n    trips, temp\n)\nline.slope"
RIGHT = "line = stats.linregress(\n    temp, trips\n)\nline.slope"

lessons = [
lesson("draw-the-best-line", "Draw the Best Line", "Draw the line that fits your dots best, and use it to predict a number.",
  learn("What do you want to know?", """A manager asks: how many trips will there be tomorrow? You cannot know that. But you can make a good estimate.
@
@
Our outcome is the number of trips on a day. Our first input is the highest temperature of that day.""", C("Outcome", "Input"),
    code=code(DAYS, LOOK),
    after=[RUNALL, "There are 699 days, from -5 to 30 degrees. The mean is about 143 trips a day.", "Without an input, 143 is the only guess you have."],
    cheat=[('w["max_temp"]', "The input: temperature."), ('w["trips"]', "The outcome: trips a day.")]),
  learn("Two guesses", """A line can turn a temperature into a number of trips. Here are two lines: 50 + 8 × degrees, and 60 + 6 × degrees.
Which one is better? For each day, take the gap between the line and the dot. Square it, and add up all the squares. **The smaller sum wins.**""", image="two-guesses",
    code=code(DAYS, GUESS),
    after=[RUNALL, "The first line has 961,286 and the second 646,570. So the second line is better."],
    cheat=[("((trips-a) ** 2).sum()", "The sum of squared gaps.")]),
  learn("The best line", """You do not need to guess again and again. The computer can find the line with the smallest sum of all.
@
@""", C("Best line", "linregress"), image="best-line",
    code=code(DAYS, FITL, "s = line.slope * temp\npred = line.intercept + s\n((trips - pred) ** 2).sum()"),
    after=[RUNALL, "The best line is 68.7 + 5.57 × degrees.", "Its sum of squared gaps is 634,146. That is less than both guesses."],
    cheat=[("stats.linregress(x, y)", "Find the best line."), ("line.slope", "Trips for each degree."), ("line.intercept", "Trips at 0 degrees.")]),
  learn("See the line", """Draw all the days as dots, and draw the line through them. A line needs only two points: one at -5 degrees and one at 30 degrees.""",
    code=code(DAYS, LINE, DRAW),
    after=[RUNALL, "The dots go up as it gets warmer, and the line goes through the middle of them.", "Many dots are far from the line. Temperature is not the whole story."],
    cheat=[('ax.plot(x, y, color="red")', "Draw the line.")]),
  learn("Make a prediction", """Now predict a day with 20 degrees. Take the intercept, and add the slope 20 times.""",
    code=code(DAYS, LINE, "line.intercept+line.slope*20"),
    after=[RUNALL, "The prediction for a day with 20 degrees is about 180 trips.", "It is an estimate, not a promise."],
    cheat=[("line.intercept+line.slope*20", "Predict at 20 degrees.")], remember=REM[1]),
  quiz("You want to predict ice cream sales from the temperature. What is the outcome?", "The number of ice creams sold", "The temperature on that day", "The line through the dots", "The name of the ice cream shop",
    why="The outcome is the number that you want to predict. The temperature is the input."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "3.0", "2.0", "1.0", "5.0",
    why="The dots are on the line y = 3x + 2. So the slope is 3.",
    code=code(ST.strip(), "line = stats.linregress(\n    [1, 2, 3], [5, 8, 11]\n)\nfloat(line.slope)")),
  gaps("Find the best line and predict a day with 10 degrees.", code(DAYS, "line = stats.[[linregress]](\n    temp, trips\n)\ny = line.slope * 10\nline.[[intercept]] + y"), ["rvalue", "ttest_ind", "stderr"],
    "linregress finds the line, and a prediction is the intercept plus the slope times the input."),
  task("Your turn: Harbour", "Cell 2 counts the trips from **Harbour** for each day, in `harbour`.\n- Find the best line from the temperature `temp` to `harbour`, and print its slope.\n- Show the prediction for **25 degrees**.",
    code(DAYS, HB, YOUR), code(DAYS, HB, H25), "stats.linregress(temp, harbour), then line.intercept + line.slope * 25.",
    near("Prints the slope, about 1.59", "Give `linregress` the temperature first and `harbour` second, and print `line.slope`.", 1.59),
    near("Shows the prediction at 25 degrees, about 50", "Write `line.intercept + line.slope * 25` on the last line.", 50, tol=0.6),
    wrong=[code(DAYS, HB, H25.replace("temp, harbour", "temp, trips"))]),
  task("Spot the bug: a tiny slope", "This code should show how many trips each degree adds. It shows 0.11, which is far too small. Fix it.",
    code(DAYS, SWAP), code(DAYS, RIGHT), "Which comes first in linregress: the input or the outcome?",
    near("Shows the slope, about 5.57", "Write the input `temp` first, then the outcome `trips`.", 5.57)),
  db="trips.csv.gz weather.csv"),

]

# ---------- Lesson 2 ----------

SRANGE = "low=line.slope-2*line.stderr\ntop=line.slope+2*line.stderr\nprint(low, top)\n10 * line.slope"
COLD = "for x in [0, 30, -15]:\n    y = line.slope * x\n    y = y + line.intercept\n    print(x, y)"
DAILY = 'def daily(name):\n    s = t["station"]\n    d = t[s == name]\n    g = d.groupby("trip_date")\n    n = g.size()\n    n = n.reindex(w.index)\n    return n.fillna(0)'
STAT = 'for k in ["Beach","Hospital"]:\n    q = stats.linregress(\n        temp, daily(k)\n    )\n    print(k, q.slope)'
Y26 = 'd = w.loc["2026"]\nline = stats.linregress(\n    d["max_temp"],\n    d["trips"]\n)\nlow=line.slope-2*line.stderr\ntop=line.slope+2*line.stderr\nprint(line.slope)\nprint(low, top)'
FAHR = "f = 68\ny = line.slope * f\nline.intercept + y"
CELS = "f = 68\nc = (f - 32) / 1.8\ny = line.slope * c\nline.intercept + y"

lessons += [
lesson("read-the-slope", "Read the Slope", "Say what the slope and the intercept mean, how sure you are, and where the line stops working.",
  learn("Two numbers with a meaning", """The line has two numbers, and you can say each of them in plain words.
@
@""", C("Slope", "Intercept"), image="slope-and-intercept",
    code=code(DAYS, FITL),
    after=[RUNALL, "Each extra degree goes with about 5.6 more trips. So 10 degrees more go with about 56 more trips.", "At 0 degrees, the line says about 69 trips."],
    cheat=[("line.slope", "The change for each 1 more."), ("line.intercept", "The value at 0.")]),
  learn("How sure is the slope?", """Our days are only a sample. With other days, the slope would be a little different.
@""", C("stderr"),
    code=code(DAYS, LINE, SRANGE),
    after=[RUNALL, "The slope is probably between 5.2 and 5.9 trips for each degree.", "This is like the **confidence interval** of Section 7: a range, not one number."],
    cheat=[("line.stderr", "How far the slope is off."), ("line.slope-2*line.stderr", "The low end of the range.")]),
  learn("Too cold for the line", """The line gives an answer for every temperature. But our days go only from -5 to 30 degrees.
@""", C("Outside the data"), image="outside-the-data",
    code=code(DAYS, LINE, COLD),
    after=[RUNALL, "At -15 degrees the line predicts about -15 trips. That is impossible.", "The line knows nothing about days that it has never seen."],
    cheat=[("for x in [0, 30, -15]:", "Predict several values.")], remember=REM[2]),
  quiz("A line says: price = 20 + 3 × kilometres. What does the 3 mean?", "Each extra kilometre adds 3 to the price", "The price of a trip of 0 kilometres is 3", "Each trip in our data is 3 kilometres long", "The price goes up by 3 percent each time",
    why="The slope says how much the prediction changes when the input goes up by 1."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "50", "40", "45", "10",
    why="The intercept is 10 and the slope is 4. So 10 + 4 × 10 = 50.",
    code=code("intercept = 10\nslope = 4\nintercept + slope * 10")),
  gaps("Work out the range of the slope.", code(DAYS, LINE, "e = line.[[stderr]]\nlow = line.slope - [[2]] * e\ntop = line.slope [[+]] 2 * e\nprint(low, top)"), ["rvalue", "10", "*"],
    "Go 2 standard errors down and 2 up from the slope."),
  task("Your turn: Beach and Hospital", "Does the temperature matter in the same way everywhere? Cell 2 has `daily(name)`, which counts the trips of one station for each day.\nPrint the slope for **Beach** and for **Hospital**.",
    code(DAYS, DAILY, YOUR), code(DAYS, DAILY, STAT), 'Make two lines: stats.linregress(temp, daily("Beach")) and the same for "Hospital".',
    near("Prints the slopes, about 0.66 and 0.14", "Give `linregress` the temperature first, then `daily(\"Beach\")` or `daily(\"Hospital\")`.", 0.66, 0.14)),
  task("Your turn: only 2026", "What is the slope if you use only the days of **2026**? Print the slope, and the low and high ends of its range.",
    code(DAYS, YOUR), code(DAYS, Y26), 'd = w.loc["2026"], then linregress on d["max_temp"] and d["trips"]. Go 2 stderr down and up.',
    near("Prints the range, about 5.2 to 6.2", "Use only the days of 2026, and print the slope minus and plus 2 × `stderr`.", 5.2, 6.2, tol=0.05),
    wrong=[code(DAYS, Y26.replace('w.loc["2026"]', "w"))]),
  task("Spot the bug: 448 trips", "A weather app says 68 degrees **Fahrenheit**. This code predicts 448 trips, which is far too many. Our data is in Celsius. Fix it.",
    code(DAYS, LINE, FAHR), code(DAYS, LINE, CELS), "Change the temperature first: c = (f - 32) / 1.8. Then use c.",
    near("Shows about 180 trips", "Change 68 °F into Celsius, `(f - 32) / 1.8`, before you predict.", 180.1, tol=0.6)),
  db="trips.csv.gz weather.csv"),
]

# ---------- Lesson 3 ----------

HEAD = 'pd.DataFrame({\n    "real": trips,\n    "pred": pred.round(1),\n    "miss": miss.round(1)\n}).head(4)'
ECHART = 'import matplotlib.pyplot as plt\nfig, ax = plt.subplots()\nax.scatter(\n    temp, miss, alpha=0.3\n)\nax.axhline(0, color="red")\nax.set_xlabel("Temperature")\nax.set_ylabel("Error (trips)")\nplt.show()'
SIZE = "cold = temp < 10\nwarm = temp >= 18\nsize = abs(miss)\nprint(size[cold].mean())\nprint(size[warm].mean())"
R20 = "y=line.intercept+line.slope*20\nlow = y + miss.quantile(0.05)\ntop = y + miss.quantile(0.95)\nprint(low, y, top)"
AGAINST = "flat = trips - trips.mean()\nprint(abs(flat).mean())\nprint(abs(miss).mean())\nline.rvalue ** 2"
HERR = HB + "\n" + ERR.replace("trips", "harbour")
HMAE = "print(abs(miss).mean())\nflat=harbour-harbour.mean()\nabs(flat).mean()"

lessons += [
lesson("how-wrong-is-it", "How Wrong Is It?", "Measure the errors of your line, draw them, and give a range instead of one number.",
  learn("The error of one day", """A prediction is almost never exactly right. Look how far it is off.
@""", C("Error"), image="error-picture",
    code=code(DAYS, ERR, HEAD),
    after=[RUNALL, "1 January 2025 had 124 trips, and the line said 107.7. The error is 16.3.", "A plus means that there were more trips than the line said."],
    cheat=[("trips - pred", "The errors.")]),
  learn("The mean error", """You want one number for all 699 errors. Try the mean.
@""", C("Mean absolute error"),
    code=code(DAYS, ERR, "print(miss.mean().round(6))\nabs(miss).mean()"),
    after=[RUNALL, "The mean of all errors is 0, because plus and minus cancel out.", "Without the minus signs, the mean is 24.3 trips."],
    cheat=[("abs(miss).mean()", "The mean absolute error.")]),
  learn("Is that good?", """Is 24 trips a lot? Compare it with a plain guess: say the mean number of trips for every day.
@""", C("R squared"),
    code=code(DAYS, ERR, AGAINST),
    after=[RUNALL, "If you always guess the mean, the error is 40.4 trips. The line does much better, with 24.3.", "R squared is 0.62: the line explains more than half of the ups and downs."],
    cheat=[("line.rvalue ** 2", "R squared.")]),
  learn("The biggest errors", """Which days surprise the line most? `nlargest(3)` gives the three biggest sizes.""",
    code=code(DAYS, ERR, "abs(miss).nlargest(3)"),
    after=[RUNALL, "The biggest error is 235 trips, on 15 August 2026: the city festival.", "The temperature cannot know about a festival."],
    cheat=[("abs(miss).nlargest(3)", "The three biggest errors.")]),
  learn("Draw the errors", """Now draw the error of each day against its temperature. If the line misses nothing important, you see one flat cloud around 0.""", image="two-clouds",
    code=code(DAYS, ERR, ECHART, SIZE),
    after=[RUNALL, "**The chart shows two clouds**, one above the other. Something is missing, and Lesson 5 finds it.", "Errors are also bigger on warm days: 32 trips from 18 degrees up, and 16 below 10 degrees."],
    cheat=[("ax.axhline(0)", "A flat line at 0.")]),
  learn("A range, not one number", """For 20 degrees, the line says 180. Add the errors to it: leave out the lowest 5% and the highest 5%.
@""", C("Prediction range"), image="prediction-range",
    code=code(DAYS, ERR, R20),
    after=[RUNALL, "A range that holds 9 of 10 errors goes from about 125 to 218 trips.", "The range is rough. Near 20 degrees it held only 8 of 10 days, because errors are bigger on warm days."],
    cheat=[("miss.quantile(0.05)", "5% of errors are below it.")], remember=REM[3]),
  quiz("The errors of a line are 5, -5, 3 and -3. What is the mean absolute error?", "4", "0", "8", "16",
    why="Without the minus signs they are 5, 5, 3 and 3. Their mean is 4."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "2.0", "0.0", "6.0", "3.0",
    why="abs takes away the minus signs: 2, 4 and 0. Their mean is 2.",
    code=code(NP, "miss = np.array([2, -4, 0])\nfloat(abs(miss).mean())")),
  gaps("Work out the mean absolute error.", code(DAYS, ERR, "size = [[abs]](miss)\nsize.[[mean]]()"), ["sum", "round", "max"],
    "abs takes away the minus signs, and mean gives one number."),
  task("Your turn: errors at Harbour", "Cell 2 counts the trips from Harbour and makes the best line. `miss` holds the errors.\n- Print the mean absolute error.\n- Then show the mean absolute error of a plain guess: the mean of `harbour`.",
    code(DAYS, HERR, YOUR), code(DAYS, HERR, HMAE), "abs(miss).mean(), then take harbour.mean() away from harbour and do the same.",
    near("Prints the error of the line, about 6.4", "Print `abs(miss).mean()`.", 6.4, tol=0.05),
    near("Shows the error of the plain guess, about 11.2", "Take `harbour - harbour.mean()`, then `abs` and `mean`.", 11.2, tol=0.05)),
  task("Spot the bug: a perfect line?", "This code says that the mean error is 0, as if the line were never wrong. Fix it.",
    code(DAYS, ERR, "miss.mean().round(6)"), code(DAYS, ERR, "abs(miss).mean()"), "Plus and minus cancel out. Which tool takes the minus signs away?",
    near("Shows about 24.3", "Use `abs(miss)` before you take the mean.", 24.29, tol=0.02)),
  db="trips.csv.gz weather.csv"),
]

# ---------- Lesson 4 ----------

HEART = 'a = train["trips"].values\nb = test["trips"].values\nprint(mae(a, a))\nmae(b, a[:334])'
BOTH = 'for d in [train, test]:\n    p = guess(d)\n    print(mae(d["trips"], p))'
FLAT = 'm = train["trips"].mean()\nprint(m)\nmae(test["trips"], m)'
SPLITB = 'train = w.loc["2026"]\ntest = w.loc["2025"]\nprint(len(train), len(test))'
HW = HB + '\nw["trips"] = harbour\n' + SPLIT
HHEART = 'a = train["trips"].values\nb = test["trips"].values\nprint(mae(b, a[:334]))\nmae(b, guess(test))'
OWN = 'p = guess(train)\nmae(train["trips"], p)'
NEWD = 'p = guess(test)\nmae(test["trips"], p)'

lessons += [
lesson("train-and-test", "Train and Test", "Check your model on days that it has never seen, and see why learning by heart fails.",
  learn("A model", """Our line is a rule: give it a temperature, and it gives a number of trips. Such a rule is called a model.
@
@
@
We make the model with the days of 2025. Then we test it on the days of 2026.""", C("Model", "Training data", "Test data"), image="train-and-test",
    code=code(DAYS, SPLIT),
    after=[RUNALL, "There are 365 training days and 334 test days.", "A forecast is always about later days. So we train on the past and test on later days."],
    cheat=[('w.loc["2025"]', "All days of 2025.")]),
  learn("Learning by heart", """Here is a strange model: for each day of 2026, predict the trips of the same day of 2025. On its training days it is never wrong.
@
`.values` gives only the numbers, without the dates. `a[:334]` takes the first 334 days, because 2026 has only 334 days so far.""", C("Overfitting"), image="by-heart",
    code=code(DAYS + "\n" + MAE, SPLIT, HEART),
    after=[RUNALL, "The error is 0 in 2025 and 34.7 in 2026.", "The model learned the luck of each day by heart, and that luck does not come back."],
    cheat=[('train["trips"].values', "The numbers without dates.")]),
  learn("The line on new days", """Now do the same with the line. Make it from 2025 only, and check it on both years.""",
    code=code(DAYS + "\n" + MAE, SPLIT, TL, BOTH),
    after=[RUNALL, "The line has an error of 23.8 in 2025 and 24.8 in 2026.", "It is never perfect, but it works on new days."],
    cheat=[("def guess(d):", "Predict for a table of days.")]),
  learn("Beat the mean", """A model must also beat the plainest guess: the mean of the training days, for every test day.""",
    code=code(DAYS + "\n" + MAE, SPLIT, FLAT),
    after=[RUNALL, "The mean of 2025 has an error of 40.6 on 2026. The line, with 24.8, is much better."],
    cheat=[('train["trips"].mean()', "A plain guess.")], remember=REM[4]),
  quiz("A model has an error of 0 on its training data. What do you do first?", "Test it on data that it has not seen", "Use it at once, since it is never wrong", "Add more inputs, to make it even better", "Throw away the test data to save time",
    why="An error of 0 can mean that the model learned the data by heart. Only new data shows it."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "3.0", "0.0", "1.5", "6.0",
    why="The model repeats 10 and 20. The new values are 14 and 18, so it is off by 4 and 2. The mean is 3.",
    code=code(NP, "old = np.array([10, 20])\nnew = np.array([14, 18])\nfloat(abs(new - old).mean())")),
  gaps("Split the days, and make the line from the training days only.", code(DAYS, SPLIT.replace('w.loc["2025"]', 'w.[[loc]]["2025"]'), 'line = stats.linregress(\n    [[train]]["max_temp"],\n    [[train]]["trips"]\n)\nline.slope'), ["test", "iloc", "w"],
    "loc chooses the days of a year. The model learns from the training days only."),
  task("Your turn: the other way round", "Now train on **2026** and test on **2025**.\n- Cell 2 makes `train` and `test`. Change it.\n- Cell 3 makes the line and `guess(d)`.\n- Print the error on the training days and on the test days.",
    code(DAYS + "\n" + MAE, SPLIT, TL, BOTH), code(DAYS + "\n" + MAE, SPLITB, TL, BOTH), 'In cell 2, train is w.loc["2026"] and test is w.loc["2025"].',
    near("Prints the errors, about 23.9 and 24.9", "Make `train` from 2026 and `test` from 2025, then run all again.", 23.9, 24.9, tol=0.05)),
  task("Your turn: by heart or line?", "For **Harbour**, which is better: last year's number or the line? Cell 2 puts the Harbour trips in `w[\"trips\"]` and splits the days.\nPrint the test error of learning by heart, then show the test error of the line.",
    code(DAYS + "\n" + MAE, HW, TL, YOUR), code(DAYS + "\n" + MAE, HW, TL, HHEART), "Take the values of both years. Then mae(b, a[:334]) and mae(b, guess(test)).",
    near("Prints the error by heart, about 10.2", "Compare the test values with `a[:334]`.", 10.2, tol=0.05),
    near("Shows the error of the line, about 6.7", "Write `mae(b, guess(test))` on the last line.", 6.7, tol=0.05)),
  task("Spot the bug: the wrong test", "This code should show how good the line is on new days. But it tests the line on the days that made it. Fix it.",
    code(DAYS + "\n" + MAE, SPLIT, TL, OWN), code(DAYS + "\n" + MAE, SPLIT, TL, NEWD), "Which table holds the days that the line has never seen?",
    near("Shows the test error, about 24.8", "Use `test` in both places.", 24.8, tol=0.05)),
  db="trips.csv.gz weather.csv"),
]

# ---------- Lesson 5 ----------

SEE = 'g = miss.groupby(w["wet"])\nprint(g.mean())\ng = miss.groupby(w["end"])\ng.mean()'
COLS = 'w[[\n    "max_temp", "wet", "end"\n]].head(4)'
HAND = "day = [1, 20, 1, 0]\nprint(day @ b)\nb[0] + b[1] * 20 + b[2]"
JUNK = 'rng = np.random.default_rng(1)\njunk = rng.random((699, 100))\na = np.column_stack([\n    table(w), junk\n])\ny = w["trips"].values\nb = np.linalg.lstsq(\n    a[:365], y[:365]\n)[0]\nmiss = abs(y - a @ b)\nprint(miss[:365].mean())\nmiss[365:].mean()'
WRONG = ERRS + '\nhot = test["max_temp"] >= 18\ncold = test["max_temp"] < 10\nwet = test["wet"] == 1\nprint(e[hot & wet].mean())\nprint(e[cold & wet].mean())'
SHOW = 'print(b.round(2))\n' + PRED
MM = TWO.replace('"wet"', '"rain_mm"')
BEACH = DAYS + "\n" + COL + "\n" + DAILY + '\nw["trips"] = daily("Beach")'
NOONES = TAB.replace("        np.ones(len(d)),\n", "")

lessons += [
lesson("more-than-one-cause", "More Than One Cause", "Use rain and the weekend as well as temperature, and test if each one helps.",
  learn("What are the two clouds?", """Look at the errors again, in groups. Is the line wrong in the same way on every kind of day?
@
Cell 2 makes two such columns: `wet` and `end` (for weekend). `astype(int)` turns True into 1 and False into 0.""", C("0/1 column"), image="two-clouds",
    code=code(DAYS, COL, ERR, SEE),
    after=[RUNALL, "**The two clouds are dry and wet days.** On dry days the line is 17 trips too low, and on wet days 36 too high.", "At the weekend it is also a little too high."],
    cheat=[("rain.astype(int)", "True to 1, False to 0.")]),
  learn("Several inputs in one table", """A model with several inputs needs them side by side: one row for each day, one column for each input.
@
The first column is all ones. It gives the intercept.""", C("column_stack"), image="more-inputs",
    code=code(DAYS + "\n" + COL, TAB, "table(w)[:4]"),
    after=[RUNALL, "Each row is one day: 1, the temperature, wet and weekend."],
    cheat=[("np.column_stack([a, b])", "Columns side by side."), ("np.ones(len(d))", "A column of ones.")]),
  learn("Rain as a second input", """`linregress` takes only one input. For more, NumPy has its own tool. At work, many people use a library called scikit-learn for this, but this page does not need it.
@
@""", C("lstsq", "@"),
    code=code(DAYS + "\n" + COL, MAE + "\n" + SPLIT, TWO, FIT, SHOW),
    after=[RUNALL, "The test error falls from 24.8 with temperature only to 13.0.", "The three numbers are: the intercept, the slope of temperature, and the change on a wet day."],
    cheat=[("np.linalg.lstsq(x, y)[0]", "The best slopes."), ("table(test) @ b", "One prediction a row.")]),
  learn("The weekend as a third input", """Add the weekend. Then check the model on both years.""",
    code=code(*M5, 'print(b.round(2))\nfor d in [train, test]:\n    y = d["trips"]\n    pred = table(d) @ b\n    print(mae(y, pred))'),
    after=[RUNALL, "The test error falls to 9.7.", "The model: 92.1, plus 5.58 for each degree, minus 53.5 if it is wet, minus 24.1 at the weekend."],
    cheat=[("b[0], b[1], b[2], b[3]", "Intercept and three slopes.")]),
  learn("Useless inputs", """More inputs helped. So are more inputs always better? Add 100 columns of random numbers, which mean nothing.""", image="useless-inputs",
    code=code(*M5[:3], JUNK),
    after=[RUNALL, "The training error gets better, from 8.6 to 7.4. The test error gets worse, from 9.7 to 11.4.", "That is overfitting again. Only the test shows it."],
    cheat=[("rng.random((699, 100))", "100 columns of random numbers.")]),
  learn("Where it is still wrong", """The model is much better, but look at the wet days, warm and cold.""",
    code=code(*M5, WRONG),
    after=[RUNALL, "On cold wet days it says 13 trips too few, and on warm wet days 11 too many.", "Our model always takes away 53.5 trips for rain. Really, rain takes away more on a busy day."],
    cheat=[("e[hot & wet].mean()", "The mean error of a group.")], remember=REM[5]),
  quiz("A column is 1 on a public holiday and 0 on other days. Its slope is -20. What does it mean?", "A holiday goes with 20 fewer trips", "There were 20 holidays in the data", "Holidays have 20 percent of the trips", "Each trip on a holiday is 20 minutes less",
    why="The slope of a 0/1 column is the change when the answer is yes, with the other inputs the same."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "31.0", "13.0", "25.0", "16.0",
    why="@ multiplies in pairs and adds: 1 × 10 + 3 × 5 + 1 × 6 = 31.",
    code=code(NP, "day = [1, 3, 1]\nb = [10, 5, 6]\nfloat(np.array(day) @ b)")),
  gaps("Make the slopes and the predictions.", code(*M5[:3], 'b = np.linalg.[[lstsq]](\n    table([[train]]),\n    train["trips"]\n)[0]\npred = table(test) [[@]] b\nmae(test["trips"], pred)'), ["*", "test", "linregress"],
    "lstsq finds the slopes, its first result is [0], and @ makes one prediction for each day."),
  task("Your turn: millimetres of rain", "Is the amount of rain better than just wet or dry? Use two inputs: `max_temp` and `rain_mm`.\nCell 3 makes the table. Change it. Then show the test error.",
    code(*M5[:2], TWO, FIT, PRED), code(*M5[:2], MM, FIT, PRED), 'In cell 3, write d["rain_mm"] instead of d["wet"].',
    near("Shows the test error, about 18.1: wet or dry works better here", "Use `rain_mm` in the table, and run all again.", 18.1, tol=0.05)),
  task("Your turn: Beach", "Make the three-input model for **Beach**. Cell 1 already puts the Beach trips in `w[\"trips\"]`.\nCell 3 has the table and cell 4 the slopes. Show the test error.",
    code(BEACH, M5[1], TAB, FIT, YOUR), code(BEACH, M5[1], TAB, FIT, PRED), 'pred = table(test) @ b, then mae(test["trips"], pred).',
    near("Shows the test error, about 3.4", "Predict the test days with `table(test) @ b`, and compare with `test[\"trips\"]`.", 3.4, tol=0.05)),
  task("Spot the bug: no intercept", "The test error should be 9.7, but this model has 33.1. Something is missing from the table. Fix it.",
    code(*M5[:2], NOONES, FIT, PRED), code(*M5[:2], TAB, FIT, PRED), "Which column gives the intercept? Add np.ones(len(d)) as the first column.",
    near("Shows the test error, about 9.7", "Add the column of ones, `np.ones(len(d))`, to the table.", 9.7, tol=0.05)),
  db="trips.csv.gz weather.csv"),
]

# ---------- Lesson 6 ----------

THREE = 'a = real.loc["2026"]\nfor p in [last, week, mean7]:\n    p = p.loc["2026"]\n    print(mae(a, p))'
LEAK = 'real = w["trips"]\nbad = real.rolling(7).mean()\na = real.loc["2026"]\nmae(a, bad.loc["2026"])'
NOLEAK = 'real = w["trips"]\nlast = real.shift(1)\np = last.rolling(7).mean()\na = real.loc["2026"]\nmae(a, p.loc["2026"])'
WWRONG = 'rng = np.random.default_rng(1)\nd = test.copy()\nk = len(d)\nc = rng.choice([-2, 0, 2], k)\nd["max_temp"] += c\nx = d["wet"]\nflip = rng.random(k) < 0.1\nd["wet"] = np.where(\n    flip, 1 - x, x\n)\nprint(flip.sum())\npred = table(d) @ b\nmae(test["trips"], pred)'
TOM = ERRS + "\nday = [1, 8, 0, 0]\ny = day @ b\nmore = e.quantile(0.9)\nprint(y, more)\nnp.ceil(y + more)"
M28 = 'real = w["trips"]\np = real.shift(1)\np = p.rolling(28).mean()\na = real.loc["2026"]\nmae(a, p.loc["2026"])'
SUN = ERRS + "\nday = [1, 10, 0, 1]\ny = day @ b\nprint(y)\nnp.ceil(y + e.quantile(0.9))"

lessons += [
lesson("a-simple-forecast-to-beat", "A Simple Forecast to Beat", "Compare your model with simple forecasts, watch for a data leak, and plan with a safety margin.",
  learn("Yesterday again", """Before you trust a model, try something very simple: say that today will be like yesterday.
@
@""", C("Simple forecast", "shift"), image="shift",
    code=code(DAYS + "\n" + MAE, 'real = w["trips"]\npd.DataFrame({\n    "real": real,\n    "last": real.shift(1)\n}).head(3)'),
    after=[RUNALL, "Each day now has the number of the day before. The first day has no day before, so it is NaN."],
    cheat=[("real.shift(1)", "Yesterday's value.")]),
  learn("Three simple forecasts", """Try three: yesterday, the same day last week, and the mean of the last 7 days.""",
    code=code(DAYS + "\n" + MAE, BASE, THREE),
    after=[RUNALL, "Their errors in 2026 are 36.9, 35.5 and 29.3 trips.", "The line with only the temperature (24.8) is a little better than the best of them. The full model (9.7) is much better."],
    cheat=[("last.rolling(7).mean()", "Mean of the 7 days before.")]),
  learn("A data leak", """Now leave out `shift`. The error gets smaller. Is that good news?
@""", C("Data leak"), image="data-leak",
    code=code(DAYS + "\n" + MAE, LEAK),
    after=[RUNALL, "Without shift, the error of the 7-day mean is 25.5. It looks better than 29.3.", "But it uses today's trips to predict today. In the evening before, you do not have them."],
    cheat=[("real.rolling(7).mean()", "Includes today: a leak.")]),
  learn("The weather forecast can be wrong", """Our test used the real weather. The evening before, you have only a forecast. Let us make it wrong on purpose: change many temperatures by 2 degrees, and swap dry and wet on some days.""",
    code=code(*M5, WWRONG),
    after=[RUNALL, "About two of three temperatures change, and 38 of the 334 days swap dry and wet.", "The error goes from 9.7 to 17.0. That still beats 29.3."],
    cheat=[("np.where(flip, 1 - x, x)", "Swap 0 and 1 where True.")]),
  learn("Plan with a margin", """It is Wednesday 2 December 2026, and the forecast says 8 degrees and dry. The model gives a middle number: half the time there are more trips.
@
`e.quantile(0.9)` is the extra that was enough on 9 of 10 test days. `np.ceil` rounds up.""", C("Safety margin"), image="safety-margin",
    code=code(*M5, TOM),
    after=[RUNALL, "The model says about 137 trips. With a margin of 14, plan for 151.", "That was enough on 9 of 10 test days."],
    cheat=[("e.quantile(0.9)", "Enough on 9 of 10 days."), ("np.ceil(y)", "Round up.")], remember=REM[6]),
  quiz("You predict tomorrow's sales. Which input causes a data leak?", "The number of customers tomorrow", "The number of sales on yesterday", "The day of the week for tomorrow", "The weather forecast for tomorrow",
    why="You cannot know tomorrow's customers the evening before. The others you already have."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "20.0", "30.0", "10.0", "nan",
    why="shift(1) moves each value down by one. So the third row gets the second value, 20.",
    code=code("import pandas as pd", "s = pd.Series([10, 20, 30])\nfloat(s.shift(1).iloc[2])")),
  gaps("Make the mean of the last 7 days, without today.", code(DAYS + "\n" + MAE, 'real = w["trips"]\nlast = real.[[shift]](1)\np = last.[[rolling]](7).[[mean]]()\na = real.loc["2026"]\nmae(a, p.loc["2026"])'), ["sum", "resample", "head"],
    "shift moves the values down, rolling takes a window of 7 days, and mean gives its mean."),
  task("Your turn: 28 days", "Is a longer mean better? Use the mean of the last **28** days, **without today**, and show its error in 2026.",
    code(DAYS + "\n" + MAE, YOUR), code(DAYS + "\n" + MAE, M28), 'p = real.shift(1), then p.rolling(28).mean(). Compare the days of "2026".',
    near("Shows the error, about 28.8", "Use `shift(1)` and `rolling(28)`, and compare the days of 2026.", 28.8, tol=0.05),
    wrong=[code(DAYS + "\n" + MAE, M28.replace(".shift(1)", ""))]),
  task("Your turn: next Sunday", "Sunday 6 December: the forecast says **10 degrees** and **no rain**.\n- Print the prediction of the model.\n- Show the number to plan for: add the margin of 9 in 10 days, and round up.",
    code(*M5, YOUR), code(*M5, SUN), "A day is [1, temperature, wet, weekend]. Then day @ b and np.ceil(y + e.quantile(0.9)).",
    near("Prints the prediction, about 124", "The day is `[1, 10, 0, 1]`: dry, and a weekend.", 123.8, tol=0.6),
    near("Shows the number to plan for, 138", "Add `e.quantile(0.9)` and use `np.ceil`.", 138, tol=0),
    wrong=[code(*M5, SUN.replace("[1, 10, 0, 1]", "[1, 10, 0, 0]"))]),
  task("Spot the bug: too good", "This forecast has an error of 25.5, but it uses today's trips to predict today. Fix it, so that it uses only earlier days.",
    code(DAYS + "\n" + MAE, LEAK), code(DAYS + "\n" + MAE, NOLEAK), "Move the values down by one day with shift(1), before you take the rolling mean.",
    near("Shows the honest error, about 29.3", "Use `real.shift(1)` first, then `rolling(7).mean()`.", 29.3, tol=0.05)),
  db="trips.csv.gz weather.csv"),
]

# ---------- Quiz and project ----------

P1 = 'import numpy as np\nimport pandas as pd\nt = pd.read_csv(\n    "trips.csv",\n    parse_dates=["trip_date"]\n)\n' + READ
HARB = 's = t["station"]\nh = t[s == "Harbour"]\ng = h.groupby("trip_date")\nw["n"] = g.size()'
C1 = P1 + "\n" + HARB
PC = COL + "\n" + MAE
PT = 'train = w.loc["2025"]\ntest = w.loc["2026"]'
PF = FIT.replace('"trips"', '"n"')
# each step starts with the cells before its own
PRE = {2: [C1, PC], 3: [C1, PC, PT], 4: [C1, PC, PT, TAB], 5: [C1, PC, PT, TAB, PF], 6: [C1, PC, PT, TAB, PF]}
P = {
    1: 'print(len(w))\nw["n"].mean()',
    2: PT + "\nprint(len(train), len(test))",
    3: 'p = w["n"].shift(1)\np = p.rolling(7).mean()\nmae(test["n"], p.loc["2026"])',
    4: PF + "\nprint(b.round(2))",
    5: 'pred = table(test) @ b\nmae(test["n"], pred)',
    6: 'pred = table(test) @ b\ne = test["n"] - pred\nday = [1, 7, 0, 0]\ny = day @ b\nprint(y)\nnp.ceil(y + e.quantile(0.9))',
}
SOL = {1: code(C1, P[1])} | {k: code(*PRE[k], P[k]) for k in range(2, 7)}
GIVEN = {1: code(P1, "# Step 1")} | {k: code(*PRE[k], f"# Step {k}") for k in range(2, 7)}


def wrong(k, *pairs):
    s = SOL[k]
    for a, b in pairs:
        assert a in s, (k, a)
        s = s.replace(a, b)
    return s


S = "Bikes Needed Tomorrow %d of 7: "
lessons.append(lesson("bikes-needed-tomorrow", "Quiz and Project: Bikes Needed Tomorrow", "Check what you know, then tell a manager how many bikes to keep at a station.",
  learn("Section 8 in a nutshell", """- **Best line:** `linregress` for one input. Say the slope with its units.
- **Errors:** take away the minus signs, and compare with a simple guess.
- **Train and test:** judge a model only on days that it has not seen.
- **Several inputs:** a table with a column of ones, then `lstsq` and `@`.
- **Forecast:** beat a simple forecast, avoid data leaks, and add a safety margin.
First answer six quiz questions. Then do the project."""),
  quiz("A line from heights 150 to 190 cm predicts weight. Someone is 60 cm tall. What do you say?", "This is outside the data, so do not trust it", "The line works for every height there can be", "Add 2 standard errors and then it is right", "The weight must be zero for a person so small",
    why="The line was made from other heights. It may be very wrong at 60 cm."),
  quiz("Ice cream sales and sunburn go up together. A line predicts one from the other. What is true?", "It may predict well, but neither causes the other", "Eating ice cream is the cause of the sunburn", "Sunburn is the reason why people buy ice cream", "The line cannot be used, as nothing is a cause",
    why="Both go up on sunny days. An input that helps to predict is not always a cause."),
  quiz("Model A has errors of 2 in training and 9 in testing. Model B has 5 and 6. Which is better for new days?", "Model B, which has the smaller test error", "Model A, which has the smaller training error", "Model A, because 2 is the smallest number here", "Both are the same, as the errors add up to 11",
    why="New days are like test days. So the test error counts."),
  quiz("Why do you train on 2025 and test on 2026, not on days chosen by chance?", "A forecast is always about later days", "Random days cannot be used with pandas", "The days of 2026 are easier to predict", "It gives a smaller error in every case",
    why="In real use, the model sees only the past and predicts the future. The test should do the same."),
  quiz("A model predicts 40 sandwiches. Selling out is bad. How many do you make?", "40 plus a margin found from past errors", "Exactly 40, because the model says so", "Twice 40, so that you can never run out", "Less than 40, so that none are wasted",
    why="40 is a middle number. On about half of the days you need more."),
  tf("If you add more inputs, the model is always better on new data.", False, "More inputs fit the training data at least as well, but the test error can get worse."),
  task(S % 1 + "count the days (1 mark)", "It is the evening of **30 November 2026**, the last day in our data. The manager says: **\"Harbour has 40 bikes. Some of them need a check in the workshop. How many can go tomorrow, so that Harbour still has enough bikes on 9 of 10 days like this? The forecast says 7 degrees and no rain.\"** Tomorrow is Tuesday 1 December.\nWe count one bike for each trip. That is careful, because some bikes come back and go out again.\nCount the trips from **Harbour** for each day, in `w[\"n\"]`. Print the number of days, and show the mean.",
    GIVEN[1], SOL[1], 'Take the trips with station "Harbour", group them by trip_date, and put g.size() into w["n"].',
    near("Shows 699 days and a mean of about 31.2 (1 mark)", "Count only the trips from Harbour, then `len(w)` and `w[\"n\"].mean()`.", 699, 31.2, tol=0.05),
    project=True, wrong=[wrong(1, ('h = t[s == "Harbour"]', "h = t")), wrong(1, ("w = w.drop_duplicates()\n", ""))]),
  task(S % 2 + "split the days (1 mark)", "Split the days: **2025** to train and **2026** to test. Call them `train` and `test`.\nPrint how many days each has.",
    GIVEN[2], SOL[2], 'train = w.loc["2025"] and test = w.loc["2026"]. Then print(len(train), len(test)).',
    py("Prints 365 training days, then 334 test days (1 mark)", '__import__("re").search(r"\\b365\\b\\D+\\b334\\b", _out + " " + str(_last)) is not None and len(train) == 365 and len(test) == 334', "Train on 2025 and test on 2026. Print the length of `train` first."),
    project=True, wrong=[wrong(2, ('"2025"', '"x"'), ('"2026"', '"2025"'), ('"x"', '"2026"'))]),
  task(S % 3 + "the simple forecast (2 marks)", "First the simple forecast: the mean of the last **7 days**, **without today**.\nShow its error on the days of 2026. `mae` is ready.",
    GIVEN[3], SOL[3], 'p = w["n"].shift(1), then p.rolling(7).mean(). Compare test["n"] with p.loc["2026"].',
    near("Shows the error, about 8.2 trips (2 marks)", "Use `shift(1)` before `rolling(7).mean()`, and compare the days of 2026.", 8.2, tol=0.05),
    project=True, wrong=[wrong(3, (".shift(1)", "")), wrong(3, ("p = p.rolling(7).mean()\n", ""))]),
  task(S % 4 + "make the model (2 marks)", "Make a model from **2025** with temperature, wet and weekend. `table(d)` is ready.\nPrint its four numbers, rounded to 2 places.",
    GIVEN[4], SOL[4], 'b = np.linalg.lstsq(table(train), train["n"])[0], then print(b.round(2)).',
    near("Prints 14.47, 1.54, -11.87 and -2.24 (2 marks)", "Give `lstsq` the table of `train` and the trips `train[\"n\"]`.", 14.47, 1.54, -11.87, -2.24),
    project=True, wrong=[wrong(4, ('train = w.loc["2025"]', "train = w"))]),
  task(S % 5 + "test it (1 mark)", "Which error does the model have on the days of **2026**? Show it.",
    GIVEN[5], SOL[5], 'pred = table(test) @ b, then mae(test["n"], pred).',
    near("Shows the error, about 4.9 trips (1 mark)", "Predict the test days with `table(test) @ b`, and compare with `test[\"n\"]`.", 4.86, tol=0.008),
    project=True, wrong=[wrong(5, ("pred = table(test)", "pred = table(train)"), ('mae(test["n"]', 'mae(train["n"]')), wrong(5, ('train = w.loc["2025"]', 'train = w.loc["2026"]'))]),
  task(S % 6 + "plan tomorrow (2 marks)", "Now predict tomorrow: **7 degrees**, no rain, a Tuesday.\n- Print the prediction.\n- Add the margin that was enough on 9 of 10 test days, round up, and show it.",
    GIVEN[6], SOL[6], 'e = test["n"] - pred. The day is [1, 7, 0, 0]. Then np.ceil(y + e.quantile(0.9)).',
    near("Prints the prediction, about 25.2 (1 mark)", "The day is `[1, 7, 0, 0]`: a 1, the temperature, not wet, not a weekend.", 25.2, tol=0.05),
    near("Shows 34 bikes (1 mark)", "Add `e.quantile(0.9)` of the test errors, and use `np.ceil`.", 34, tol=0),
    project=True, wrong=[wrong(6, (" + e.quantile(0.9)", "")), wrong(6, ("[1, 7, 0, 0]", "[1, 7, 1, 0]")), wrong(6, ("[1, 7, 0, 0]", "[1, 7, 0, 1]")), wrong(6, ("np.ceil", "np.floor")), wrong(6, ("[1, 7, 0, 0]", "[7, 1, 0, 0]"))]),
  quiz("Bikes Needed Tomorrow, step 7 of 7 (1 mark). Choose the sentence for the manager.",
    "Keep 34 bikes at Harbour and send 6 to the workshop. We expect about 25 trips, and with this margin there were enough bikes on 9 of 10 test days.",
    "Keep 25 bikes at Harbour and send 15 to the workshop. The model expects 25 trips, and in the test it was much better than the simple forecast.",
    "Keep 34 bikes at Harbour and send 6 to the workshop. The test shows that there will certainly be no more than 34 trips at Harbour tomorrow.",
    "Keep all 40 bikes at Harbour. In the test the model was wrong by about 5 trips a day, so we cannot use it to make a plan for tomorrow.",
    why="25 is a middle number. Without a margin, there were too few bikes on about half of the test days. 34 is a good plan, but not certain: on about 1 of 10 test days it was not enough. And a model does not have to be perfect. It only has to be better than the simple forecast, and you must know how wrong it can be.",
    project=True),
  learn("Well done!", """You made a forecast and gave the manager a plan. Add up your marks: the project has 10.
**A quick check:** there were 45 dry weekdays with 6 to 8 degrees. Harbour had 25.6 trips on average, and only one of these days had more than 34.
**What we still do not know:** the weather forecast can be wrong. A new station, Northgate, opens on the same day, and nobody knows if it takes trips from Harbour. And the model knows nothing about festivals.
The data is made up. **The truth in the file:** we built in more trips on warm days, fewer on wet days and fewer at the weekend. So all three inputs are really right. But we built rain as a share: 28 percent fewer trips, and 38 percent on very wet days. A model that only adds and subtracts cannot copy that exactly.
In Section 9, you let a script do this work every week."""),
  db="trips.csv.gz weather.csv"))

# ---------- Notes ----------

START = "Click **Try it** and press **Run all**. "
SM = 'import numpy as np\nfrom scipy import stats\nx = [1, 2, 3, 4, 5]\ny = [12, 15, 21, 24, 28]\nline = stats.linregress(x, y)'
db = "trips.csv.gz weather.csv"
notes = {"title": "Section 8 notes: Predict",
 "summary": "Step-by-step notes for Section 8: the best line, slope and intercept, errors, training and test data, several inputs and simple forecasts in Python, with diagrams, examples, common mistakes and practice tasks.",
 "concepts": [
  concept("best-line", "draw-the-best-line", "The best line", "The **best line** turns an **input** into a prediction of the **outcome**. It has the smallest sum of squared gaps.", C("Outcome", "Input", "Best line", "linregress"),
    ["Choose the outcome.", "Choose an input.", "Find the line with linregress.", "Draw it with the dots.", "Predict."], ["two-guesses", "best-line"],
    ("five points", START + "Then change one value of y.", code(SM, "print(line.slope)\nline.intercept"), ["The line goes up by 4.1 for each 1 more.", "At 0 it is 7.7."]),
    [("linregress(x, y)", "Write stats in front.", "stats.linregress(x, y)"), ("stats.linregress(y, x)", "The input comes first.", "stats.linregress(x, y)"), ("line(6)", "The line is not a tool.", "line.intercept+line.slope*6")], REM[1],
    ("Easy", "Predict for 6", "Predict the value for x = 6.", code(SM, YOUR), code(SM, "line.intercept+line.slope*6"), ["Intercept plus slope times 6."]),
    ("Medium", "Beach and temperature", "Find the slope from temperature to Beach trips.", code(DAYS, DAILY, YOUR), code(DAYS, DAILY, 'q = stats.linregress(\n    temp, daily("Beach")\n)\nq.slope'), ["Each degree goes with about 0.66 more trips."]), db=db),
  concept("slope", "read-the-slope", "Slope and intercept", "The **slope** is the change for each 1 more. The **intercept** is the prediction at 0.", C("Slope", "Intercept", "stderr", "Outside the data"),
    ["Say the slope with its units.", "Say what 0 means.", "Give a range with stderr.", "Check the smallest and biggest input.", "Do not predict far outside."], ["slope-and-intercept", "outside-the-data"],
    ("the range of a slope", START, code(SM, "e = 2 * line.stderr\nprint(line.slope - e)\nline.slope + e"), ["The slope is probably between these two numbers."]),
    [("line.slope()", "slope is a number, not a tool.", "line.slope"), ("line.r", "The number is called rvalue.", "line.rvalue"), ("line.slope - line.stderr", "Go 2 stderr for the usual range.", "line.slope - 2*line.stderr")], REM[2],
    ("Easy", "Ten degrees", "How many more trips go with 10 degrees more?", code(DAYS, LINE, YOUR), code(DAYS, LINE, "10 * line.slope"), ["About 56 trips."]),
    ("Medium", "Smallest and biggest", "Print the smallest and biggest temperature.", code(DAYS, YOUR), code(DAYS, "print(temp.min())\nprint(temp.max())"), ["Predict only between -5 and 30 degrees."]), db=db),
  concept("errors", "how-wrong-is-it", "Errors", "An **error** is the real number minus the prediction. The **mean absolute error** sums them up in one number.", C("Error", "Mean absolute error", "R squared", "Prediction range"),
    ["Make the predictions.", "Take them away from the real numbers.", "Take the sizes with abs.", "Take the mean.", "Draw the errors."], ["error-picture", "two-clouds", "prediction-range"],
    ("errors of five points", START, code(SM, "x = np.array(x)\ns = line.slope * x\nmiss = y - line.intercept - s\nabs(miss).mean()"), ["The mean size of the five errors."]),
    [("miss.mean()", "Plus and minus cancel out.", "abs(miss).mean()"), ("line.rvalue", "R squared needs ** 2.", "line.rvalue ** 2"), ("abs(miss.mean())", "Take the sizes first, then the mean.", "abs(miss).mean()")], REM[3],
    ("Easy", "Biggest error", "Show the biggest error, without minus signs.", code(DAYS, ERR, YOUR), code(DAYS, ERR, "abs(miss).max()"), ["It is the day of the festival."]),
    ("Medium", "Share within 30", "Which share of days has an error of 30 trips or less?", code(DAYS, ERR, YOUR), code(DAYS, ERR, "(abs(miss) <= 30).mean()"), ["The mean of True and False is the share."]), db=db),
  concept("train-test", "train-and-test", "Train and test", "Make the **model** with **training data**. Judge it with **test data**.", C("Model", "Training data", "Test data", "Overfitting"),
    ["Split the days by time.", "Train on the past.", "Predict the later days.", "Work out the test error.", "Compare with a plain guess."], ["train-and-test", "by-heart"],
    ("split and test", START + "Then look at both errors.", code(DAYS + "\n" + MAE, SPLIT, TL, BOTH), ["23.8 on the training days and 24.8 on the test days."]),
    [('mae(test["trips"],\n    train["trips"])', "The dates differ, so this gives nan without an error. Use .values, or predict the test days.", 'mae(test["trips"],\n    guess(test))'), ('w.loc[2025]', "Put the year in quote marks.", 'w.loc["2025"]'), ('test = w.loc["2025"]', "The test days must be new.", 'test = w.loc["2026"]')], REM[4],
    ("Easy", "Count the days", "Print how many days each half of 2025 has.", code(DAYS, YOUR), code(DAYS, 'a = w.loc["2025-01":"2025-06"]\nb = w.loc["2025-07":"2025-12"]\nprint(len(a), len(b))'), ["181 and 184 days."]),
    ("Medium", "Train on a half year", "Train the line on January to June 2025, and test it on 2026.", code(DAYS + "\n" + MAE, YOUR), code(DAYS + "\n" + MAE, 'train = w.loc[\n    "2025-01":"2025-06"\n]\ntest = w.loc["2026"]', TL, NEWD), ["The test error shows if half a year is enough."]), db=db),
  concept("inputs", "more-than-one-cause", "Several inputs", "Put the inputs side by side with **column_stack**, and find the slopes with **lstsq**.", C("0/1 column", "column_stack", "lstsq", "@"),
    ["Make yes-or-no columns as 0 and 1.", "Build a table with a column of ones.", "Find the slopes on the training days.", "Predict with @.", "Test if each input helps."], ["more-inputs", "useless-inputs"],
    ("two inputs", START, code(NP, "a = [1, 2, 3, 4]\nw = [0, 1, 0, 1]\ny = [10, 7, 14, 11]\none = np.ones(4)\nx = np.column_stack(\n    [one, a, w]\n)\nb = np.linalg.lstsq(x, y)[0]\nb.round(2)"), ["It finds 8, 2 and -5: the intercept and two slopes."]),
    [("np.lstsq(x, y)", "It is in np.linalg.", "np.linalg.lstsq(x, y)"), ("b = np.linalg.lstsq(x, y)", "The slopes are the first result.", "b = np.linalg.lstsq(x, y)[0]"), ("table(test) * b", "Use @ to add up for each day.", "table(test) @ b")], REM[5],
    ("Easy", "One day by hand", "Predict a dry weekday with 15 degrees.", code(*M5, YOUR), code(*M5, "day = [1, 15, 0, 0]\nday @ b"), ["About 176 trips."]),
    ("Medium", "Only the weekend", "Use temperature and weekend only. Show the test error.", code(*M5[:2], TWO, FIT, PRED), code(*M5[:2], TWO.replace('"wet"', '"end"'), FIT, PRED), ["Without rain, the error is much bigger than 9.7."]), db=db),
  concept("forecast", "a-simple-forecast-to-beat", "Forecasts", "A model is useful only if it beats a **simple forecast**. Watch for **data leaks**.", C("Simple forecast", "shift", "Data leak", "Safety margin"),
    ["Make a simple forecast.", "Use the same test days for both.", "Use only what you know the evening before.", "Add a margin from past errors.", "Say how sure you are."], ["shift", "data-leak", "safety-margin"],
    ("the same day last week", START, code(DAYS + "\n" + MAE, 'p = w["trips"].shift(7)\nmae(w.loc["2026", "trips"],\n    p.loc["2026"])'), ["The error is 35.5 trips."]),
    [("p = real.rolling(7).mean()", "This includes today.", "p = real.shift(1)\np = p.rolling(7).mean()"), ("real.shift(-1)", "This takes tomorrow's value.", "real.shift(1)"), ("np.floor(y + more)", "Round up, to have enough.", "np.ceil(y + more)")], REM[6],
    ("Easy", "Three days", "Show the error of the mean of the last 3 days.", code(DAYS + "\n" + MAE, YOUR), code(DAYS + "\n" + MAE, 'p = w["trips"].shift(1)\np = p.rolling(3).mean()\nmae(w.loc["2026", "trips"],\n    p.loc["2026"])'), ["Compare it with 29.3 for 7 days."]),
    ("Medium", "A bigger margin", "Show the margin that was enough on 95 of 100 test days.", code(*M5, ERRS, YOUR), code(*M5, ERRS, "e.quantile(0.95)"), ["It is bigger than the margin for 9 of 10."]), db=db),
 ]}

finish(8, lessons, notes)
