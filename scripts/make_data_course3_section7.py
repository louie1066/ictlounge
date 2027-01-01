"""Data Analysis Advanced, Section 7 Test an Idea: content/data-course-3/section-7.json and notes-7.json. Run: python3 scripts/make_data_course3_section7.py
Key word cards, Remember boxes, findings and the project "The New App Screen" were approved by Mark on 1 Jan 2027 (claude/data-analysis-advanced-section7-proposal.md).
The data is invented. app.csv comes from scripts/make_app_csv.py: 42% (old) and 50% (new) were built in, the same at all ten stations. Needs scipy.
Every seed is fixed, so the numbers in the texts are those that the code gives."""
from data_course3_lib import card, concept, finish, gaps, learn, lesson, py, quiz, task, tf

T = {c["word"]: c for c in (
    card("Chance", "Luck. It makes a difference even when there is no reason for one.", "10 fair coins: 4 heads, then 6"),
    card("Random generator", "The part of NumPy that makes random numbers. We call it rng.", "np.random.default_rng(1)", "default_rng"),
    card("Seed", 'The start number of a random generator. The same seed gives the same "random" numbers again.', "The 1 in default_rng(1)", "1"),
    card("Null hypothesis", "The boring idea: there is no real difference, only chance. You test this idea.", "The colour of a bike does not matter"),
    card("Alternative hypothesis", "The other idea: there is a real difference.", "The colour does matter"),
    card("Permutation", "The same values in a new, random order.", "rng.permutation(c)", "permutation"),
    card("Shuffle test", "Mix the labels many times, and count how often chance makes a gap as big as yours.", "1,000 shuffles"),
    card("p-value", "If there is only chance, how often do you get a gap at least as big as yours?", "0.47: almost every second time", "0.47"),
    card("Two-sided", "You count big gaps in both directions.", "Red higher, or blue higher"),
    card("axvline", "Draws a line from the bottom to the top of a chart.", "ax.axvline(real)", "axvline"),
    card("Significance level", "The limit for p. You choose it before you look.", "0.05"),
    card("Significant", "p is below the limit. It does not mean big or important.", "p = 0.007"),
    card("False alarm", "You say there is a difference, but it was only chance. Also called a Type I error.", "About 5 of 100 tests"),
    card("Missed effect", "There is a real difference, but you do not find it. Also called a Type II error.", "Too few days"),
    card("Power", "How often a test finds a difference that is really there.", "80 of 100 times"),
    card("t-test", "Compares the means of two groups, without shuffling.", "stats.ttest_ind(a, b)", "ttest_ind"),
    card("equal_var=False", "Says that one group may be more spread out than the other. Always write it.", "Wet days and dry days"),
    card("confidence_interval", "Gives the range where the real gap probably is.", "From 45 to 57 trips"),
    card("e-08", "A short way to write a very small number: move the point 8 places to the left.", "6.8e-08 is 0.000000068", "e-08"),
    card("Chi-square test", "Compares counts in a table. Use it when both columns hold words.", "Problem and colour"),
    card("Expected count", "The count you would get if the two columns had nothing to do with each other.", "Chain, red: 120.8", "120.8"),
    card("chi2_contingency", "Does the chi-square test on a table of counts.", "stats.chi2_contingency(c)", "chi2_contingency"),
    card("A/B test", "An experiment with two versions. Chance decides who gets which one.", "Old screen, new screen"),
    card("Control group", "The people who get no change. You compare with them.", "The old screen"),
    card("Effect size", "How big the difference is, in units that people understand.", "8 more people in every 100"),
    card("Limit for many tests", "Divide 0.05 by the number of tests. Also called the Bonferroni correction.", "20 tests: 0.0025", "0.0025"),
)}
C = lambda *w: [T[x] for x in w]
REM = {
    1: ["Two groups are almost never exactly the same.", 'The question is not "Is there a gap?" but "Is the gap too big for luck?"', "Small groups jump around more than big ones."],
    2: ["Write both ideas and your limit before you look at the numbers.", "You never prove the null hypothesis. You only say: not proven.", "If the colour does not matter, you can move the colours around and nothing real changes."],
    3: ["A small p means: chance alone rarely does this.", "p is not the chance that your idea is wrong.", "No shuffle reached your gap? Write p < 0.001, not p = 0."],
    4: ["With the limit 0.05, about 5 of 100 tests give a false alarm when nothing is there.", "A big p can also mean: too little data.", "More data means fewer missed effects, not fewer false alarms."],
    5: ["Take out the empty values first. With one empty value, p is nan.", "Give the gap and its range, not only p.", "If the range contains 0, the difference is not proven.", "Each row must be its own case."],
    6: ["Give the test counts, never shares or percentages.", "Look at the expected counts: each one should be 5 or more. SciPy does not warn you.", "The test says that there is a link. It does not say where, or why."],
    7: ["Chance must choose the groups. Check that they were alike before the test.", "With very many people, a tiny difference has a small p. Ask if it is big enough to matter.", "Say how many tests you did, not only the one that worked."],
}


def code(*parts):
    """The parts as cells: "# Cell 1", "# Cell 2" and so on"""
    return "\n\n".join(f"# Cell {i}\n{p}" for i, p in enumerate(parts, 1))


BIKES = '''import numpy as np
import pandas as pd
b = pd.read_csv("bikes.csv")
r = pd.read_csv("repairs.csv")
k = r["bike_id"]
b = b.set_index("bike_id")
b["n"] = k.value_counts()
b["n"] = b["n"].fillna(0)
n = b["n"]
c = b["colour"]
red = n[c == "Red"]
blue = n[c == "Blue"]'''
DAYS = '''import numpy as np
import pandas as pd
t = pd.read_csv(
    "trips.csv",
    parse_dates=["trip_date"]
)
w = pd.read_csv(
    "weather.csv",
    parse_dates=["date"]
)
w = w.drop_duplicates()
w = w.set_index("date")
g = t.groupby("trip_date")
w["trips"] = g.size()
rain = w["rain_mm"] > 0
wet = w.loc[rain, "trips"]
dry = w.loc[~rain, "trips"]'''
ST = "\nfrom scipy import stats"
RNG = "rng = np.random.default_rng(1)\n"
LUCK = '''def luck(a, b, k):
    z = np.append(a, b)
    m = len(a)
    gap = a.mean() - b.mean()
    hits = 0
    for i in range(k):
        s = rng.permutation(z)
        d = s[:m].mean()
        d = d - s[m:].mean()
        if abs(d) >= abs(gap):
            hits = hits + 1
    return hits / k'''
COUNT = '''def count(a, b, num):
    low = 0
    for i in range(100):
        x = rng.choice(a, num)
        y = rng.choice(b, num)
        p = luck(x, y, 200)
        if p < 0.05:
            low = low + 1
    return low'''
TT = "stats.ttest_ind(\n    x, y, equal_var=False\n)"
WEEK = 'end = w.index.dayofweek >= 5\nx = w.loc[~end, "trips"]\ny = w.loc[end, "trips"]\nprint(x.mean(), y.mean())\n'
YOUR = "# Your code here"
RUNALL = "Click **Try it**, then press **Run all**."
NP = "import numpy as np"

# What the checks look at: every number that was printed or is on the last line
NUM = r'[float(x) for x in __import__("re").findall(r"-?\d+(?:\.\d+)?(?:e-?\d+)?", __import__("re").sub(r"(?<=\d),(?=\d{3}(?!\d))", "", _out + " " + str(_last)))]'


def near(label, fail, *values, tol=0.006):
    """Each value is among the numbers, give or take tol"""
    return py(label, " and ".join(f"any(abs(x - ({v})) <= {tol} for x in {NUM})" for v in values), fail)


def between(label, fail, low, high):
    return py(label, f"any({low} <= x <= {high} for x in {NUM})", fail)


# ---------- Lesson 1 ----------

COINS = RNG + 'for i in range(8):\n    x = rng.integers(0, 2, 10)\n    print(x.sum(), "heads")'
SPLITS = RNG + 'for i in range(6):\n    s = rng.permutation(n)\n    x = s[:123].mean()\n    y = s[123:].mean()\n    print(round(x - y, 2))'
FIVE = RNG + 'for i in range(5):\n    s = rng.choice(dry, 30)\n    print(round(s.mean(), 1))\ndry.mean()'
SEVEN = RNG + 'hits = 0\nfor i in range(1000):\n    x = rng.integers(0, 2, 10)\n    if x.sum() >= 7:\n        hits = hits + 1\nprint(hits)'
NOHEADS = COINS.replace("(0, 2, 10)", "(0, 1, 10)")

lessons = [
lesson("chance-or-real-change", "Chance or a Real Change?", "See how chance alone makes groups differ, and make random numbers that you can repeat.",
  learn("Is that gap real?", """In Section 4 you counted the repairs of each bike. Here is a question about them: do red bikes need more repairs than blue ones?
@
In this course the data is made up, but we test it like real data.""", C("Chance"),
    code=code(BIKES, "print(len(red), len(blue))\nprint(red.mean())\nprint(blue.mean())"),
    after=[RUNALL, "The question from Section 4: red bikes had 6.24 repairs each and blue bikes 6.00. Is that real?", "There are 123 red bikes and 122 blue bikes."],
    cheat=[('n[c == "Red"]', "The repairs of the red bikes.")]),
  learn("Ten coins, eight times", """A fair coin gives heads half of the time. So do 10 coins always give 5 heads? Let the computer toss them.
@
@
`rng.integers(0, 2, 10)` gives 10 numbers, each 0 or 1. The 2 is not included. We say that 1 means heads, so the sum counts the heads.""", C("Random generator", "Seed"), image="same-seed",
    code=code(NP, COINS),
    after=[RUNALL, "Ten tosses of a fair coin, eight times: from 3 to 6 heads. The coin is the same each time.", "Run it again: you get the same numbers, because the seed is the same."],
    cheat=[("np.random.default_rng(1)", "A generator with seed 1."), ("rng.integers(0, 2, 10)", "Ten numbers, each 0 or 1.")]),
  learn("More tosses, calmer numbers", """What happens with more coins? The mean of the 0s and 1s is the share of heads. Try 10, 100 and 10,000 tosses.""",
    code=code(NP, RNG + "for k in [10, 100, 10000]:\n    x = rng.integers(0, 2, k)\n    print(k, x.mean())"),
    after=[RUNALL, "With 10,000 tosses, the share of heads is 0.5002. That is very close to one half.", "A few tosses can land far from one half. Many tosses rarely do."],
    cheat=[("x.mean()", "The share of 1s.")]),
  learn("Split the bikes by chance", """Now forget the colours. Put the 245 bikes in a random order with `rng.permutation(n)`. Then call the first 123 one group, and the other 122 the second group.
`s[:123]` takes the first 123 values, and `s[123:]` takes the rest. The two groups are made by chance alone. Is there still a gap?""", image="two-random-splits",
    code=code(BIKES, SPLITS),
    after=[RUNALL, "We split the same 245 bikes by chance, six times. The gaps are -0.05, -0.13, -0.44, 0.26, -0.26 and -0.08.", "Three of them are further from 0 than the 0.24 of red and blue.", "So chance alone can make a gap like ours."],
    cheat=[("rng.permutation(n)", "The same values, mixed."), ("s[:123]", "The first 123 values."), ("s[123:]", "All values after them.")], remember=REM[1]),
  quiz("Two groups of bikes have 6.24 and 6.00 repairs each. What should you ask first?", "Could chance alone make a gap of this size?", "Which group has the bigger number of repairs?", "How can both groups be made exactly equal?", "Which colour should the company stop buying?",
    why="Two groups almost always differ a little. The question is whether the gap is too big for luck."),
  quiz("Predict: two generators have the same seed. What will the code show? Choose, then run it to check.", "5", "0", "1", "2",
    why="The same seed gives the same numbers, so all 5 pairs are equal.",
    code=code(NP, "a = np.random.default_rng(7)\nb = np.random.default_rng(7)\nx = a.integers(0, 100, 5)\ny = b.integers(0, 100, 5)\n(x == y).sum()")),
  gaps("Toss 10 coins with seed 1 and count the heads.", code(NP, "rng = np.random.[[default_rng]](1)\nx = rng.[[integers]](0, 2, [[10]])\nx.sum()"), ["seed", "shuffle", "100"],
    "default_rng makes the generator, integers makes the numbers, and 10 says how many."),
  task("Your turn: five small groups", "The table `w` has the trips of each day, and `dry` holds the trips of the days without rain. `rng.choice(dry, 30)` takes 30 values by chance from `dry`. The same day can come twice.\n- Make a generator with **seed 1**.\n- Five times: take 30 dry days and print their mean.\n- Then show the mean of **all** dry days.",
    code(DAYS, YOUR), code(DAYS, FIVE), "Use a loop with range(5). Inside it: s = rng.choice(dry, 30), then print(s.mean()). After the loop: dry.mean().",
    near("Five means of 30 dry days", "Use seed 1, and take `rng.choice(dry, 30)` five times.", 164.3, 160.0, 169.9, 159.8, 159.7, tol=0.06),
    near("The mean of all dry days", "Write `dry.mean()` on the last line, after the loop.", 159.16, tol=0.2)),
  task("Your turn: seven heads or more", "How often do 10 fair coins give **7 heads or more**? Toss 10 coins **1,000 times** with **seed 1**, and print how many times that happens.",
    code(NP, YOUR), code(NP, SEVEN), "Start with hits = 0. In a loop with range(1000), add 1 to hits when x.sum() >= 7.",
    py("Prints the number of times: 171", f"any(x == 171 for x in {NUM})", "Use seed 1, make the generator before the loop, and count with `x.sum() >= 7`."),
    wrong=[code(NP, SEVEN.replace(">= 7", "> 7"))]),
  task("Spot the bug: no heads at all", "This code should toss 10 coins eight times, as in the lesson. But every line says 0 heads. Fix it.",
    code(NP, NOHEADS), code(NP, COINS), "Which numbers can rng.integers(0, 1, 10) give? Is the second number included?",
    py("Prints eight goes, with heads in them", '_out.count("heads") == 8 and len(set(_out.split("\\n"))) > 2', "The numbers must be 0 or 1. Write `rng.integers(0, 2, 10)`.")),
  db="trips.csv.gz weather.csv bikes.csv repairs.csv"),

# ---------- Lesson 2 ----------

lesson("the-null-hypothesis", "The Null Hypothesis", "Write down two ideas before you look, and see what chance alone does to the colours.",
  learn("The boring idea", """How can you decide whether a gap is too big for luck? Start by writing two ideas down.
@
@
Then choose a limit: how rare must your gap be, before you stop believing in luck? Most people take 0.05. Lesson 4 looks at this number.""", C("Null hypothesis", "Alternative hypothesis"), image="two-ideas",
    after=["You test the boring idea, not the exciting one.", "If the data does not fit the boring idea, you have a reason to doubt it."]),
  learn("Move the colours around", """Take the null hypothesis: "The colour does not matter." Then we may move the colours around. Each bike keeps its repairs, but gets a colour by chance.
@""", C("Permutation"), image="shuffle-the-labels",
    code=code(BIKES, RNG + 's = rng.permutation(c)\npd.DataFrame({\n    "n": n,\n    "colour": c,\n    "shuffled": s\n}).head(4)'),
    after=[RUNALL, "Compare the last two columns. Bike 1 was red, and now it is blue.", "The column `n` did not move."],
    cheat=[("rng.permutation(c)", "The colours in a new order.")]),
  learn("A gap from pure chance", """Now work out the gap between "red" and "blue" again, with the shuffled colours. Whatever comes out, chance made it.""",
    code=code(BIKES, RNG + 's = rng.permutation(c)\npd.DataFrame({\n    "n": n,\n    "colour": c,\n    "shuffled": s\n}).head(4)', 'x = n[s == "Red"]\ny = n[s == "Blue"]\nprint(len(x), len(y))\nx.mean() - y.mean()'),
    after=[RUNALL, "There are still 123 red and 122 blue. Only the bikes behind the colours changed.", "One shuffle gives a gap of 0.49, twice the real one."],
    cheat=[('n[s == "Red"]', "The bikes that are now red."), ("x.mean() - y.mean()", "The gap between the means.")], remember=REM[2]),
  quiz("Which sentence is a null hypothesis?", "Wet days and dry days have the same mean trips", "Wet days have fewer trips than dry days have", "Rain is the reason why people ride bikes less", "Dry days are the best days for our bike company",
    why="A null hypothesis says that there is no real difference."),
  quiz("Predict: how many of the shuffled labels are Red? Choose, then run it to check.", "2", "1", "3", "0",
    why="A permutation has the same values in a new order. So there are still two of Red.",
    code=code(NP, RNG + 'c = ["Red", "Red", "Blue"]\ns = rng.permutation(c)\n(s == "Red").sum()')),
  gaps("Shuffle the colours and work out the gap.", code(BIKES, RNG + 's = rng.[[permutation]](c)\nx = n[s [[==]] "Red"]\ny = n[s == "Blue"]\nx.[[mean]]() - y.mean()'), ["shuffle", "=", "sum"],
    "permutation mixes the colours, == compares, and mean works out the mean of each group."),
  task("Your turn: another shuffle", "Shuffle the colours with **seed 2**. Then show the gap: the mean of the shuffled red bikes minus the mean of the shuffled blue bikes.",
    code(BIKES, YOUR), code(BIKES, 'rng = np.random.default_rng(2)\ns = rng.permutation(c)\nx = n[s == "Red"]\ny = n[s == "Blue"]\nx.mean() - y.mean()'), 'Make rng with default_rng(2), then s = rng.permutation(c). Compare s with "Red" and "Blue".',
    py("Shows the gap for seed 2, about -0.07", f"any(abs(abs(x) - 0.0663) <= 0.004 for x in {NUM})", 'Use `default_rng(2)`, shuffle `c`, and take the difference of the two means.')),
  task("Your turn: five shuffles, five gaps", "How much does a gap from chance change? With **seed 1**, shuffle the colours **five times**. Print the gap (red minus blue) each time.",
    code(BIKES, YOUR), code(BIKES, RNG + 'for i in range(5):\n    s = rng.permutation(c)\n    x = n[s == "Red"]\n    y = n[s == "Blue"]\n    print(x.mean() - y.mean())'), "Make rng once, before the loop. Then shuffle inside a loop with range(5).",
    near("Prints the five gaps", "Make `rng` with seed 1 **before** the loop, shuffle `c` inside it and print red minus blue.", 0.489, 0.44, 0.21, -0.26, 0.18)),
  task("Spot the bug: the shuffle is not used", "This code shuffles the colours, but the gap is still the real one, 0.24. Fix it, so that it uses the shuffled colours.",
    code(BIKES, RNG + 's = rng.permutation(c)\nx = n[c == "Red"]\ny = n[c == "Blue"]\nx.mean() - y.mean()'), code(BIKES, RNG + 's = rng.permutation(c)\nx = n[s == "Red"]\ny = n[s == "Blue"]\nx.mean() - y.mean()'), "Which name holds the shuffled colours?",
    near("Shows the gap of the shuffled colours, 0.49", "Use `s`, not `c`, to choose the two groups.", 0.4888)),
  db="bikes.csv repairs.csv"),
]

# ---------- Lesson 3 ----------

GAPS = RNG + "gaps = []\nfor i in range(1000):\n    s = rng.permutation(n)\n    x = s[:123].mean()\n    y = s[123:].mean()\n    gaps.append(x - y)\ngaps = np.array(gaps)\nlen(gaps)"
HIST = 'import matplotlib.pyplot as plt\nreal = red.mean()-blue.mean()\nfig, ax = plt.subplots()\nax.hist(\n    gaps, bins=30,\n    edgecolor="white"\n)\nax.axvline(real, color="red")\nax.axvline(-real, color="red")\nax.set_xlabel("Repair gap")\nax.set_ylabel("Shuffles")\nplt.show()'
FAR = "far = abs(gaps) >= abs(real)\nprint(far.sum())\nfar.mean()"
RUN = RNG + "luck(red, blue, 1000)"
JULY = 'x = w.loc["2025-07", "trips"]\ny = w.loc["2026-07", "trips"]\nprint(x.mean(), y.mean())\n' + RNG + "luck(x, y, 1000)"
COST = 'j = r.merge(\n    pd.read_csv("bikes.csv"),\n    on="bike_id"\n)\nq = j["colour"]\nx = j.loc[q == "Red", "cost"]\ny = j.loc[q == "Blue", "cost"]'
ONE = LUCK.replace("abs(d) >= abs(gap)", "d >= gap")

lessons += [
lesson("the-shuffle-test", "Shuffle the Labels: a p-value You Can See", "Shuffle 1,000 times, draw the gaps and count how often chance is as big as the real gap.",
  learn("A thousand shuffles", """One shuffle gives one gap from chance. To see what chance can do, you need many.
@
The list `gaps` starts empty, and each turn of the loop adds one gap with `append`.""", C("Shuffle test"),
    code=code(BIKES, GAPS),
    after=[RUNALL, "Now `gaps` holds 1,000 gaps that chance made. It takes a moment."],
    cheat=[("gaps.append(x - y)", "Add one gap to the list."), ("np.array(gaps)", "Turn the list into an array.")]),
  learn("See them all", """Draw the gaps as a histogram. Then draw a red line at the real gap of 0.24, and one at -0.24 on the other side.
@
@""", C("axvline", "Two-sided"),
    code=code(BIKES, GAPS, HIST),
    after=[RUNALL, "Most gaps from chance are near 0. Many lie outside the red lines.", "We did not know before which colour would be higher. So both sides count."],
    cheat=[("ax.axvline(real)", "A line from bottom to top."), ("ax.axvline(-real)", "The same, on the other side.")]),
  learn("The p-value", """Now count the shuffles that are at least as far from 0 as the real gap. `abs` takes away the minus sign.
@""", C("p-value"), image="p-value-picture",
    code=code(BIKES, GAPS, HIST, FAR),
    after=[RUNALL, "470 shuffles are as far out or further: p = 0.47.", "**The gap between red and blue can easily be luck**. That does not prove that the colour never matters. A difference is not proven."],
    cheat=[("abs(gaps) >= abs(real)", "True where as big or bigger."), ("far.mean()", "The share of True: p.")]),
  learn("The same steps as a function", """You will test other gaps too. So put the steps into a function, `luck(a, b, k)`. It takes two groups and the number of shuffles, and gives back p.
`np.append(a, b)` puts the two groups into one long array.""",
    code=code(BIKES, LUCK, RUN),
    after=[RUNALL, "It gives 0.459. That is close to 0.47, but not the same, because these are other shuffles.", "A p-value from shuffles is an estimate."],
    cheat=[("luck(red, blue, 1000)", "p from 1,000 shuffles.")]),
  learn("Dry days and wet days", """Now try a gap that you expect to be real: trips on dry days and on wet days.""",
    code=code(DAYS, LUCK, RNG + "print(dry.mean(), wet.mean())\nluck(dry, wet, 1000)"),
    after=[RUNALL, "Dry days have 159 trips and wet days 108. Not one of 1,000 shuffles gives such a gap: p < 0.001.", "The code shows 0.0, but write p < 0.001. With more shuffles, one could still reach the gap.", "The test says that chance alone rarely does this. It does not say why."],
    cheat=[("luck(dry, wet, 1000)", "Test another pair of groups.")], remember=REM[3]),
  quiz("A shuffle test gives p = 0.47. What does it mean?", "Chance alone often makes a gap this big", "There is a 47% chance that colour is all luck", "Red bikes need 47% more repairs than blue", "The test has shown that the colour never counts",
    why="p says how often chance alone gives a gap at least as big. It is not the chance that an idea is true."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "0.4", "0.2", "0.6", "2.0",
    why="Only -0.5 and 0.4 are at least 0.3 away from 0. That is 2 of 5, or 0.4.",
    code=code(NP, "gaps = np.array(\n    [-0.5, -0.1, 0, 0.2, 0.4]\n)\nfar = abs(gaps) >= 0.3\nfar.mean()")),
  gaps("Draw the real gap as a line, and work out p.", code(BIKES, GAPS, "import matplotlib.pyplot as plt\nreal = red.mean()-blue.mean()\nfig, ax = plt.subplots()\nax.hist(gaps, bins=30)\nax.[[axvline]](real)\nplt.show()", "far = [[abs]](gaps) >= abs(real)\nfar.[[mean]]()"), ["max", "sum", "axhline"],
    "axvline draws a line up the chart, abs takes away minus signs, and the mean of True and False is the share."),
  task("Your turn: two Julys", "Is July 2026 really different from July 2025? Test the trips a day in the two months with `luck`.\n- Print both means.\n- Show p, from **1,000** shuffles with **seed 1**.",
    code(DAYS, LUCK, YOUR), code(DAYS, LUCK, JULY), 'x = w.loc["2025-07", "trips"] gives the days of July 2025. Make rng, then call luck(x, y, 1000).',
    near("Prints the means, about 192 and 184", 'Use `w.loc["2025-07", "trips"]` and `w.loc["2026-07", "trips"]`, and print both means.', 192.23, 183.94, tol=0.5),
    between("p is about 0.41: not proven", "Make `rng` with seed 1, and show `luck(x, y, 1000)`.", 0.37, 0.46)),
  task("Your turn: the cost of repairs", "Cell 3 joins the two tables. `x` holds the cost of each repair of a red bike, and `y` of a blue bike.\nPrint both mean costs, and test the gap with `luck`, **1,000** shuffles and **seed 1**.",
    code(BIKES, LUCK, COST, YOUR), code(BIKES, LUCK, COST, "print(x.mean(), y.mean())\n" + RNG + "luck(x, y, 1000)"), "print(x.mean(), y.mean()), then rng = np.random.default_rng(1) and luck(x, y, 1000).",
    near("Prints the means, about 20.24 and 20.89", "Print `x.mean()` and `y.mean()`.", 20.24, 20.89, tol=0.05),
    between("p is about 0.28: not proven", "Make `rng` with seed 1, and show `luck(x, y, 1000)`.", 0.24, 0.32)),
  task("Spot the bug: only one side", "This function counts only the shuffles that are big in one direction. So p is about half as big as it should be. Fix the line with `if`, so that the test is **two-sided**.",
    code(BIKES, ONE, RUN), code(BIKES, LUCK, RUN), "A gap of -0.5 is big too. Take away the minus signs of d and gap.",
    between("p is about 0.46", "Compare `abs(d)` with `abs(gap)`.", 0.40, 0.52)),
  db="trips.csv.gz weather.csv bikes.csv repairs.csv"),
]

# ---------- Lesson 4 ----------

FALSE = RNG + "count(dry, dry, 20)"
MISSED = RNG + "for num in [5, 10, 20]:\n    k = count(dry, wet, num)\n    print(num, k)"
OWN = 'old = b["bought"] < "2023"\nx = n[old]\ny = n[~old]\nprint(len(x), len(y))\nprint(x.mean(), y.mean())\n' + RNG + "luck(x, y, 1000)"

lessons += [
lesson("two-kinds-of-mistake", "Two Kinds of Mistake", "Choose a limit for p, and see how a test can be wrong in two ways.",
  learn("Choose the limit first", """When is p small enough? You decide that **before** you look. Most people choose 0.05, which is 1 time in 20.
@
@
A test can then be wrong in two ways. The picture shows them.""", C("Significance level", "Significant"), image="two-mistakes",
    after=["If you choose the limit after you see p, you can always get the answer that you want.", '"Not significant" means: not proven.']),
  learn("False alarms", """What does a test say when nothing is there? Take two groups of 20 days, both by chance from the same dry days. Then test them. Do that 100 times.
@
The function `count` uses `luck` and counts the tests with p below 0.05.""", C("False alarm"),
    code=code(DAYS, LUCK, COUNT, FALSE),
    after=[RUNALL + " It takes a few seconds.", "False alarms: 20 dry days against 20 dry days, 100 times. 6 of 100 tests say \"different\", but nothing is there.", "Both groups are taken by chance from the dry days, so a day can be in both. There is no real difference to find."],
    cheat=[("rng.choice(a, num)", "Take num values by chance."), ("count(dry, dry, 20)", "Count the p below 0.05.")]),
  learn("Missed effects", """Now the other mistake. Dry days and wet days really are different. Does a test with only a few days find it?
@
@""", C("Missed effect", "Power"), image="power",
    code=code(DAYS, LUCK, COUNT, MISSED),
    after=[RUNALL + " This one takes longer.", "Missed effects: dry days against wet days, 100 times. With 5 days in each group the test finds the difference 37 times, with 10 days 80 times, with 20 days 100 times.", "So with 5 days, the test missed it 63 times out of 100."],
    cheat=[("for num in [5, 10, 20]:", "Try three group sizes.")]),
  learn("A false alarm in our own file", """Here is one more test. Do bikes that were bought in 2022 have a different number of repairs from newer bikes?""",
    code=code(BIKES, LUCK, OWN),
    after=[RUNALL, "**A false alarm in our own file:** bikes bought in 2022 had 5.6 repairs, and newer bikes 6.5, with p = 0.01.", "But we made this data, and chance chose the bike for each repair. So even a small p can be wrong. Only new data can show it."],
    cheat=[('b["bought"] < "2023"', "True for bikes from 2022.")], remember=REM[4]),
  quiz("A test with very few days gives p = 0.30. What can you say?", "Not proven. There may be too little data", "Proven: the two groups are just the same", "There is a 30% chance that both are equal", "The test is broken, because p is above 0.05",
    why="A big p never proves that two groups are the same. A small test often misses a real difference."),
  quiz("Predict: how many of these p-values are significant with the limit 0.05? Choose, then run it to check.", "2", "3", "4", "1",
    why="Only 0.01 and 0.04 are below 0.05. The value 0.05 is not below the limit.",
    code=code("ps = [\n    0.01, 0.04, 0.05,\n    0.2, 0.6\n]\nlow = 0\nfor p in ps:\n    if p < 0.05:\n        low = low + 1\nlow")),
  gaps("Finish the function that counts the small p-values.", code(DAYS, LUCK, "def count(a, b, num):\n    low = 0\n    for i in range(100):\n        x = rng.[[choice]](a, num)\n        y = rng.choice(b, num)\n        p = luck(x, y, 200)\n        if p [[<]] 0.05:\n            low = [[low]] + 1\n    return low"), [">", "permutation", "num"],
    "choice takes values by chance. A p below 0.05 adds 1 to low."),
  task("Your turn: 15 days", "How often does the test find the difference between dry and wet days, with **15 days** in each group? Use **seed 1** and show the count.",
    code(DAYS, LUCK, COUNT, YOUR), code(DAYS, LUCK, COUNT, RNG + "count(dry, wet, 15)"), "Make rng with seed 1, then count(dry, wet, 15).",
    between("Shows the count for 15 days, about 94", "Make `rng` with seed 1, and show `count(dry, wet, 15)`.", 88, 99)),
  task("Your turn: a stricter limit", "What happens with a stricter limit? In the function `count`, change the limit to **0.01**. Then count dry against wet days with **10 days** in each group, with **seed 1**.",
    code(DAYS, LUCK, COUNT, RNG + "count(dry, wet, 10)"), code(DAYS, LUCK, COUNT.replace("0.05", "0.01"), RNG + "count(dry, wet, 10)"), "Change 0.05 to 0.01 in the line with if. Then run all again.",
    between("Finds the difference about 40 times, not 80", "Change the limit inside `count` to 0.01, and keep 10 days.", 33, 48)),
  task("Spot the bug: too many false alarms", "This code should count the false alarms. It says that about 93 of 100 tests find a difference between dry days and dry days. Fix it.",
    code(DAYS, LUCK, COUNT.replace("p < 0.05", "p > 0.05"), FALSE), code(DAYS, LUCK, COUNT, FALSE), "Which p-values are significant: those below the limit, or those above it?",
    py("Counts only a few false alarms", '0 < int(_last if _last is not None else _out.split()[-1]) <= 10', "A test is significant when p is **below** 0.05.")),
  db="trips.csv.gz weather.csv bikes.csv repairs.csv"),
]

# ---------- Lesson 5 ----------

RB = "r = stats.ttest_ind(\n    red, blue,\n    equal_var=False\n)\nr.pvalue"
DW = "r = stats.ttest_ind(\n    dry, wet,\n    equal_var=False\n)\nr.pvalue"
CI = "ci = r.confidence_interval()\nprint(ci.low, ci.high)"
MEM = 'm = t[t["rider"] == "Member"]\nd = m["trip_date"]\nend = d.dt.dayofweek >= 5\nx = m.loc[end, "minutes"]\ny = m.loc[~end, "minutes"]\n'
VISIT = MEM.replace("Member", "Visitor").replace("m = t", "v = t").replace("m[", "v[").replace("m.loc", "v.loc")
DROP = "x = x.dropna()\ny = y.dropna()\n"
MEANS = "print(x.mean(), y.mean())\n"
WD = WEEK + "r = " + TT + "\n" + CI + "\nr.pvalue"
SUM = 'd = w["trips"]\nx = d.loc["2026-06":"2026-08"]\ny = d.loc["2025-06":"2025-08"]\n' + MEANS + "r = " + TT + "\n" + CI + "\nr.pvalue"


def size(label, fail, *values):
    """Numbers that may come with either sign, as the groups can be given in either order"""
    return py(label, " and ".join(f"any(abs(abs(x) - {v}) <= 0.6 for x in {NUM})" for v in values), fail)


lessons += [
lesson("the-t-test", "The t-test", "Test the gap between two means with SciPy, and give the range where the real gap probably is.",
  learn("A test without shuffling", """There is a faster way to get a p-value for two means. The library SciPy has it, in a part called `stats`.
@
@""", C("t-test", "equal_var=False"),
    code=code(BIKES + ST, RB),
    after=[RUNALL + " The first time, your browser now gets SciPy too (about 2 MB).", "The t-test for red and blue: p = 0.45, almost the same as with 1,000 shuffles."],
    cheat=[("from scipy import stats", "Import the tests."), ("stats.ttest_ind(a, b)", "Test two groups."), ("r.pvalue", "The p-value of the test.")]),
  learn("How big is the gap?", """A p-value does not say how big the gap can be. The range does. In Data Analysis Intermediate you met the **confidence interval**: the real value is probably between two numbers.
@""", C("confidence_interval"), image="gap-and-range",
    code=code(BIKES + ST, RB, CI),
    after=[RUNALL, "The real gap is probably between -0.4 and 0.9 repairs. Zero is in the range.", "So a difference between red and blue is not proven."],
    cheat=[("r.confidence_interval()", "The range of the gap."), ("ci.low, ci.high", "Its two ends.")]),
  learn("Dry days and wet days", """Now the days. The p-value is so small that Python writes it in a short way.
@""", C("e-08"),
    code=code(DAYS + ST, DW, CI, "r.pvalue < 0.001"),
    after=[RUNALL, "Dry and wet days: 51 trips fewer on a wet day, probably between 45 and 57. p = 2.1e-53.", "Here `e-53` means: move the point 53 places to the left. In a report, write p < 0.001."],
    cheat=[("r.pvalue < 0.001", "True for a very small p.")]),
  learn("Empty values", """In Section 5 you asked whether members ride longer at the weekend. Test it. But the column `minutes` has some empty values.""",
    code=code(DAYS + ST, MEM + TT + ".pvalue", DROP + MEANS + TT + ".pvalue"),
    after=[RUNALL, "**The empty values:** weekend and weekday trips of members give p = nan. That means: no answer.", "After dropna, 15.3 and 15.3 minutes, p = 0.82. This agrees with Section 5: there is no sign that members ride longer at the weekend.", "But the test does not prove that the two are equal. A longer ride is not proven."],
    cheat=[("x.dropna()", "Take out the empty values.")], remember=REM[5]),
  quiz("The range of a gap goes from -0.4 to 0.9. What does this tell you?", "A difference is not proven, as 0 is inside", "The two groups have been shown to be equal", "The first group is bigger by 0.9 on average", "The test has failed, because -0.4 is below 0",
    why="The real gap is probably somewhere in the range. It could be 0, or a little below or above."),
  quiz("Predict: what will the code show? Choose, then run it to check.", "True", "False", "3.5", "An error",
    why="3.5e-04 is 0.00035. That is smaller than 0.001.",
    code=code("p = 3.5e-04\np < 0.001")),
  gaps("Test red against blue bikes, and print the range.", code(BIKES + ST, "r = stats.[[ttest_ind]](\n    red, blue,\n    [[equal_var]]=False\n)\nci = r.[[confidence_interval]]()\nprint(ci.low, ci.[[high]])"), ["equal_vars", "chi2_contingency", "mean"],
    "ttest_ind does the test, equal_var=False allows different spreads, and confidence_interval gives the range."),
  task("Your turn: weekdays and weekends", "Do weekdays and weekends differ? Cell 2 makes `x` (trips of each weekday) and `y` (trips of each weekend day), and prints the means.\nDo a t-test, print the **range** of the gap and show **p**.",
    code(DAYS + ST, WEEK.rstrip("\n"), YOUR), code(DAYS + ST, WEEK.rstrip("\n"), "r = " + TT + "\n" + CI + "\nr.pvalue"), "r = stats.ttest_ind(x, y, equal_var=False), then ci = r.confidence_interval().",
    size("Prints the range, about 14 to 29 trips", "Print `ci.low` and `ci.high` of the test of `x` and `y`.", 13.67, 28.88),
    near("Shows p, about 6.8e-08", "Write `r.pvalue` on the last line, and use `equal_var=False`.", 6.79e-08, tol=2e-09)),
  task("Your turn: two summers", "Was the summer of 2026 different from the summer of 2025? Take the days of **June to August** of each year from `w[\"trips\"]`.\n- Print both means.\n- Do a t-test, print the range and show p.",
    code(DAYS + ST, YOUR), code(DAYS + ST, SUM), 'd = w["trips"], then x = d.loc["2026-06":"2026-08"] and the same for 2025.',
    size("Prints the means, about 182 and 185", "Use the days from June to August of both years, and print both means.", 181.73, 185.39),
    size("Prints the range, about -17 to 9", "Print `ci.low` and `ci.high`.", 16.56, 9.24),
    near("Shows p, about 0.58", "Write `r.pvalue` on the last line, and use `equal_var=False`.", 0.576, tol=0.006)),
  task("Spot the bug: p is nan", "This code compares the minutes of **visitors** at the weekend and on weekdays. The answer is nan. Fix it.",
    code(DAYS + ST, VISIT + TT + ".pvalue"), code(DAYS + ST, VISIT + DROP + TT + ".pvalue"), "Some trips have no minutes. Which tool takes empty values out?",
    near("Shows p, about 0.37", "Use `dropna()` on both groups before the test.", 0.372, tol=0.006),
    wrong=[code(DAYS + ST, VISIT + "x = x.fillna(0)\ny = y.fillna(0)\n" + TT + ".pvalue")]),
  db="trips.csv.gz weather.csv bikes.csv repairs.csv"),
]

# ---------- Lesson 6 ----------

J = 'import pandas as pd\nfrom scipy import stats\nb = pd.read_csv("bikes.csv")\nr = pd.read_csv("repairs.csv")\nj = r.merge(b, on="bike_id")\nc = pd.crosstab(\n    j["problem"], j["colour"]\n)'
CHI = "r = stats.chi2_contingency(c)\nr.pvalue"
EXP = "e = pd.DataFrame(\n    r.expected_freq,\n    index=c.index,\n    columns=c.columns\n)\ne.round(1)"
SHARE = "share = c / c.sum()\nr = stats.chi2_contingency(\n    share\n)\nr.pvalue"
TR = 'import pandas as pd\nfrom scipy import stats\nt = pd.read_csv(\n    "trips.csv",\n    parse_dates=["trip_date"]\n)'
TE = TR + '\nd = t["trip_date"]\nt["end"] = d.dt.dayofweek >= 5'
FEW = "few = [[3, 5], [1, 7]]\nr = stats.chi2_contingency(\n    few\n)\nprint(r.expected_freq)\nr.pvalue"
YEARS = 'y = j["repair_date"].str[:4]\nc = pd.crosstab(\n    j["problem"], y\n)\nr = stats.chi2_contingency(c)\nprint(r.pvalue)\nr.expected_freq.min()'
TWO = 's = t["station"]\ntwo = t[s.isin(\n    ["Castle", "Museum"]\n)]'
TWOC = 'c = pd.crosstab(\n    two["station"],\n    two["rider"]\n)\nprint(c)\n' + CHI
IMP = "import pandas as pd\nfrom scipy import stats"

lessons += [
lesson("the-chi-square-test", "The Chi-square Test", "Test whether two columns of words have a link, with a table of counts.",
  learn("Two columns of words", """A t-test needs numbers. But what if both columns hold words, such as the problem of a repair and the colour of the bike?
@
First make the table of counts with `pd.crosstab`.""", C("Chi-square test"), image="which-test",
    code=code(J, "c"),
    after=[RUNALL, "Six problems and two colours. Each cell says how many repairs there were."],
    cheat=[("pd.crosstab(a, b)", "A table of counts.")]),
  learn("What would we expect?", """If colour and problem have nothing to do with each other, what would the table look like? The test works that out, and compares it with your table.
@
@""", C("Expected count", "chi2_contingency"), image="expected-counts",
    code=code(J, "c", CHI, EXP),
    after=[RUNALL, "Red bikes had 134 chain repairs, and 120.8 were expected. It looks like a lot, but p = 0.38: not proven.", "The p-value is for the whole table, not for one cell."],
    cheat=[("stats.chi2_contingency(c)", "Test the table."), ("r.pvalue", "The p-value."), ("r.expected_freq", "The expected counts.")]),
  learn("The shares mistake", """You know shares from Section 5. But the test needs **counts**. Look what happens with shares.""",
    code=code(J, SHARE),
    after=[RUNALL, "**The shares mistake:** the same table as shares gives p = 1.0, without an error.", "The test thinks that there were only two repairs."],
    cheat=[("c / c.sum()", "Shares: not for this test.")]),
  learn("Who rides at the weekend?", """Here is another pair of words: weekday or weekend, and member or visitor.""",
    code=code(TE, 'pd.crosstab(\n    t["end"], t["rider"],\n    normalize="index"\n)', 'c = pd.crosstab(\n    t["end"], t["rider"]\n)\nr = stats.chi2_contingency(c)\nprint(r.pvalue)\nc'),
    after=[RUNALL, "Visitors made 35 percent of the trips on weekdays and 48 percent at the weekend. p = 2.4e-270.", "Cell 2 shows shares, for you to read. Cell 3 gives the test the counts.", "The test says that there is a link. It does not say why."],
    cheat=[('normalize="index"', "Shares in each row.")]),
  learn("Too few to test", """The test needs enough cases. Here are two groups of only 8 bikes. Each row of the list is one group: with a problem, and without.""",
    code=code(IMP, FEW),
    after=[RUNALL, "Too few: 3 of 8 bikes and 1 of 8. The expected counts are 2 and 6, so we do not trust the test.", "SciPy still gives a p-value. You have to look at the expected counts yourself."],
    cheat=[("[[3, 5], [1, 7]]", "A table: two rows.")], remember=REM[6]),
  quiz("Which question needs a chi-square test?", "Do members and visitors use different stations?", "Do members ride more minutes than visitors?", "Do warm days have more bike trips than cold days?", "Do red bikes get more repairs for each bike?",
    why="Rider and station are both words. The other questions compare numbers."),
  quiz("Predict: what count is expected in the first cell? Choose, then run it to check.", "20.0", "30.0", "10.0", "40.0",
    why="80 cases in 4 cells, and both rows and both columns have 40. So each cell expects 20.",
    code=code("from scipy import stats", "few = [\n    [30, 10],\n    [10, 30]\n]\nr = stats.chi2_contingency(\n    few\n)\nfloat(r.expected_freq[0][0])")),
  gaps("Make the table and test it.", code(J.replace("pd.crosstab", "pd.[[crosstab]]"), "r = stats.[[chi2_contingency]](c)\nprint(r.[[pvalue]])\nr.[[expected_freq]]"), ["ttest_ind", "value_counts", "mean"],
    "crosstab counts, chi2_contingency tests, pvalue gives p and expected_freq gives the expected counts."),
  task("Your turn: two years", "Did the kinds of problems change from year to year? The table `j` has one row for each repair, and `repair_date` starts with the year.\n- Make a table of counts of **problem** and **year**.\n- Test it and print p.\n- Show the smallest expected count.",
    code(J, YOUR), code(J, YEARS), 'y = j["repair_date"].str[:4] gives the year. Then crosstab, chi2_contingency and r.expected_freq.min().',
    near("Prints p, about 0.19: not proven", "Test the table of counts of `j[\"problem\"]` and the year.", 0.187, tol=0.004),
    near("Shows the smallest expected count, about 31.9", "Write `r.expected_freq.min()` on the last line.", 31.88, tol=0.3)),
  task("Your turn: Castle and Museum", "Is the mix of members and visitors different at **Castle** and **Museum**? The table `two` has only the trips of these stations.\nMake a table of counts of station and rider, test it and show p.",
    code(TR + ST, TWO, YOUR), code(TR + ST, TWO, TWOC), 'pd.crosstab(two["station"], two["rider"]), then stats.chi2_contingency(c).',
    near("Shows p, about 0.088: not proven", "Give the test the counts of `two[\"station\"]` and `two[\"rider\"]`.", 0.088, tol=0.004)),
  task("Spot the bug: a sum that does not belong", "The table has an extra row and column, called `All`, with the totals. The test counts them as real groups, so p is wrong. Fix it.",
    code(J.replace('j["colour"]\n)', 'j["colour"],\n    margins=True\n)'), CHI), code(J, CHI), "Look at the table c. Which setting adds the totals?",
    near("Shows p, about 0.38", "Leave out `margins=True`.", 0.3787, tol=0.004)),
  db="trips.csv.gz bikes.csv repairs.csv"),
]

# ---------- Lesson 7 ----------

SMALL = "small = [[8, 12], [4, 16]]\nr = stats.chi2_contingency(\n    small\n)\nr.pvalue"
HUGE = "huge = [[10300, 89700],\n        [10000, 90000]]\nr = stats.chi2_contingency(\n    huge\n)\nr.pvalue"
TWENTY = RNG + "low = 0\nfor i in range(20):\n    s = rng.permutation(n)\n    r = stats.ttest_ind(\n        s[:123], s[123:],\n        equal_var=False\n    )\n    if r.pvalue < 0.05:\n        low = low + 1\n        print(r.pvalue)\nlow"
NEW = "print(1 - 0.95 ** 20)\n0.05 / 20"
MID = "mid = [[80, 120], [40, 160]]\nprint(80 / 200, 40 / 200)\nr = stats.chi2_contingency(\n    mid\n)\nr.pvalue"
PS = 'ps = {\n    "Colour": 0.04,\n    "Font": 0.003,\n    "Logo": 0.2,\n    "Sound": 0.012,\n    "Menu": 0.7\n}'
FIVEP = "limit = 0.05 / len(ps)\nprint(limit)\nfor name, p in ps.items():\n    if p < limit:\n        print(name)"

lessons += [
lesson("ab-tests-and-effect-size", "A/B Tests, Effect Size and Too Many Tests", "Run a fair experiment, ask how big a difference is, and take care with many tests.",
  learn("A fair test of two versions", """Is a new button better than the old one? Do not give it only to your friends. In Data Analysis Intermediate you met the **experiment**: you change one thing on purpose.
@
@
Chance makes the two groups alike in everything else, on average. So if the gap is too big for luck, the change is the likely reason.""", C("A/B test", "Control group"), image="ab-test",
    after=["First check that the groups were alike before the test.", "Then count what happened in each group."]),
  learn("Big or significant?", """Here are two tests. In each row of a table, the first number is "yes" and the second is "no". In the small test, 8 of 20 people said yes with the new version, and 4 of 20 with the old one.
@""", C("Effect size"), image="significant-or-big",
    code=code("from scipy import stats", SMALL, HUGE),
    after=[RUNALL, "Small test: 8 of 20 people and 4 of 20. That is 40 and 20 percent, but p = 0.30.", "Huge test: 10.3 and 10.0 percent of 100,000 people each, p = 0.027.", "The first gap is big and not proven. The second is significant and tiny."],
    cheat=[("[[8, 12], [4, 16]]", "Yes and no, for two groups.")]),
  learn("Twenty tests on nothing", """What if you test many things? Shuffle the bikes 20 times, so that every gap is only chance. Then do 20 t-tests, and print each p below 0.05.""", image="many-tests",
    code=code(BIKES + ST, TWENTY),
    after=[RUNALL, "Twenty tests on shuffled bikes, where every gap is only chance: one has p = 0.038.", "Someone who shows only this one test would seem to have found something."],
    cheat=[("for i in range(20):", "Twenty tests.")]),
  learn("A new limit", """One false alarm in 20 tests is no surprise. Use a stricter limit when you do many tests.
@""", C("Limit for many tests"),
    code=code(BIKES + ST, TWENTY, NEW),
    after=[RUNALL, "With 20 such tests, the chance of at least one false alarm is 64 percent. The new limit is 0.0025.", "The p of 0.038 is above 0.0025. So it is not significant."],
    cheat=[("0.05 / 20", "The limit for 20 tests.")], remember=REM[7]),
  quiz("In an A/B test, who should decide which version a person gets?", "Chance, so that the groups are alike", "The people, who choose what they like", "The manager, who knows the customers", "The date: old in May and new in June",
    why="If people or dates decide, the groups can differ in other ways too."),
  quiz("Predict: you do 5 tests. Which limit does the code show? Choose, then run it to check.", "0.01", "0.25", "0.05", "0.1",
    why="Divide 0.05 by the number of tests: 0.05 / 5 is 0.01.",
    code=code("tests = 5\n0.05 / tests")),
  gaps("Do 20 tests and work out the new limit.", code(BIKES + ST, RNG + "for i in range([[20]]):\n    s = rng.permutation(n)\n    r = stats.ttest_ind(\n        s[:123], s[123:],\n        equal_var=False\n    )\n    if r.pvalue [[<]] 0.05:\n        print(r.pvalue)\n0.05 [[/]] 20"), [">", "*", "100"],
    "range(20) gives 20 turns, a p below 0.05 is printed, and the limit is 0.05 divided by 20."),
  task("Your turn: more people", "A test has 200 people in each group: 80 said yes with the new version, and 40 with the old one. The shares are those of the small test.\nPrint both shares, then test the table and show p.",
    code("from scipy import stats", YOUR), code("from scipy import stats", MID), "Each row is yes and no: [[80, 120], [40, 160]]. The shares are 80 / 200 and 40 / 200.",
    py("Prints the shares 40 and 20 percent", f"any(x in (0.4, 40) for x in {NUM}) and any(x in (0.2, 20) for x in {NUM})", "Print `80 / 200` and `40 / 200`."),
    py("Shows a very small p", f"any(1e-06 < x < 0.0001 for x in {NUM})", "Give the test the counts of yes and no for both groups.")),
  task("Your turn: five tests", "A team made five changes to a web page and tested each one. The dictionary `ps` holds the p-values (made up).\n- Work out the limit for five tests and print it.\n- Print the names of the changes with p below that limit.",
    code(PS, YOUR), code(PS, FIVEP), "limit = 0.05 / len(ps). Then go through ps.items() and print the name when p < limit.",
    near("Prints the limit, 0.01", "Divide 0.05 by the number of tests.", 0.01, tol=1e-09),
    py("Prints only the change that is below the limit", '"Font" in _out + str(_last) and not any(x in _out + str(_last) for x in ("Colour", "Logo", "Sound", "Menu"))', "Print a name only when its p is below the limit."),
    wrong=[code(PS, FIVEP.replace("0.05 / len(ps)", "0.05"))]),
  task("Spot the bug: yes and total", "The test is the small one again: 8 of 20 and 4 of 20. But p is not 0.30. Look at the table. The test needs yes and **no**, not yes and total.",
    code("from scipy import stats", SMALL.replace("[[8, 12], [4, 16]]", "[[8, 20], [4, 20]]")), code("from scipy import stats", SMALL), "8 of 20 said yes. How many said no?",
    near("Shows p, about 0.30", "Write the counts of yes and no in each row.", 0.3006, tol=0.004)),
  db="bikes.csv repairs.csv"),
]

# ---------- Quiz and project ----------

A = 'import pandas as pd\nfrom scipy import stats\na = pd.read_csv("app.csv")'
N = 'new = a[a["screen"] == "New"]\nold = a[a["screen"] == "Old"]'
P = {
    1: 'print(len(a))\na["screen"].value_counts()',
    2: 'x = new["before"]\ny = old["before"]\nprint(x.mean(), y.mean())\n' + TT + ".pvalue",
    3: 'print(new["booked"].mean())\nprint(old["booked"].mean())\nc = pd.crosstab(\n    a["screen"], a["booked"]\n)\nr = stats.chi2_contingency(c)\nr.pvalue',
    4: 'x = new["booked"]\ny = old["booked"]\nr = ' + TT + "\n" + CI,
    5: 'x = new["seconds"].dropna()\ny = old["seconds"].dropna()\nprint(x.mean(), y.mean())\n' + TT + ".pvalue",
    6: 'test = stats.chi2_contingency\ng = a.groupby("station")\nfor name, d in g:\n    c = pd.crosstab(\n        d["screen"],\n        d["booked"]\n    )\n    p = test(c).pvalue\n    print(name, round(p, 3))\n0.05 / 10',
}
HAS = {1: [A], 6: [A]} | {k: [A, N] for k in (2, 3, 4, 5)}   # the cells that each step starts with
SOL = {k: code(*HAS[k], P[k]) for k in P}
GIVEN = {k: code(*HAS[k], f"# Step {k}") for k in P} | {1: code("import pandas as pd\nfrom scipy import stats\n# Step 1")}


def wrong(k, *pairs):
    s = SOL[k]
    for a, b in pairs:
        assert a in s, (k, a)
        s = s.replace(a, b)
    return s


S = "The New App Screen %d of 7: "
lessons.append(lesson("the-new-app-screen", "Quiz and Project: The New App Screen", "Check what you know, then test a new app screen and advise the manager.",
  learn("Section 7 in a nutshell", """- **Chance:** two groups are almost never exactly the same.
- **Two ideas:** the null hypothesis says that the gap is only chance. The alternative says that it is real.
- **p-value:** if there is only chance, how often is the gap at least this big?
- **Two mistakes:** a false alarm and a missed effect.
- **Tests:** a t-test for two means, and a chi-square test for a table of counts.
- **A/B tests:** chance chooses the groups. Give the size of the gap and its range, and be careful with many tests.
First answer six quiz questions. Then do the project."""),
  quiz("A colleague says: p = 0.03, so there is a 3% chance that it was luck. Is that right?", "No. p says how often luck gives such a gap", "Yes. It was luck in 3 of every 100 such cases", "Yes. So the other idea is 97% sure to be true", "No. It means that the gap is 3% of the mean",
    why="p is worked out as if there is only chance. So it cannot be the chance that chance is the reason."),
  quiz("You have the columns city and favourite sport. Which test do you use?", "A chi-square test on a table of counts", "A t-test that compares the two columns", "A confidence interval of the two means", "A t-test on the shares of each sport",
    why="Both columns hold words, so count them in a table and use chi-square."),
  quiz("None of 1,000 shuffles reaches your gap. What do you write?", "p < 0.001", "p = 0, exactly", "p = 1.0", "p > 0.999",
    why="More shuffles could still reach the gap. So p is very small, but not 0."),
  quiz("You test 10 products and use the limit for many tests. What is the limit?", "0.005", "0.05", "0.0005", "0.01",
    why="Divide 0.05 by the number of tests: 0.05 / 10 = 0.005."),
  quiz("A test with a million people finds a gap of 0.1 seconds, p < 0.001. What do you say?", "Significant, but perhaps too small to matter", "Very important, since p is far below the limit", "Not proven, as 0.1 seconds is very little", "Wrong, as a big test cannot have a small p",
    why="Significant does not mean big or important. Ask what 0.1 seconds means for people."),
  tf("A p-value of 0.60 proves that the two groups are the same.", False, "A big p means: not proven. There may be a difference that the test missed."),
  task(S % 1 + "who got which screen? (1 mark)", "The manager says: **\"We tested a new screen in our app for four weeks. 1,200 people took part, and chance decided who got it. Should everybody get the new screen?\"**\n**app.csv** has one row for each person: `screen` (Old or New), `station`, `before` (bookings in the month before the test), `booked` (1 or 0, in the four weeks) and `seconds` (the time that the booking took, empty if there was none). The data is made up.\nOpen the file. How many people had each screen?",
    GIVEN[1], SOL[1], 'Read app.csv into a. Then print(len(a)) and a["screen"].value_counts().',
    near("Shows 1,200 people: 593 New and 607 Old (1 mark)", "Print `len(a)` and count the values of the column `screen`.", 1200, 593, 607, tol=0),
    project=True, wrong=[wrong(1, ('a["screen"].value', 'a["station"].value'))]),
  task(S % 2 + "was the start fair? (2 marks)", "Was the start fair? Compare the bookings before the test.\nThe cells above make `new` and `old`. Print both means of `before`, and test the gap.",
    GIVEN[2], SOL[2], 'Take new["before"] and old["before"], print both means, then stats.ttest_ind with equal_var=False.',
    near("Prints the means, 3.99 and 3.97 (1 mark)", "Print the mean of `before` for both groups.", 3.9865, 3.9703),
    near("Shows p, about 0.95: no sign of a difference (1 mark)", "Do a t-test on the two columns `before`, and show `pvalue`.", 0.9477),
    project=True, wrong=[wrong(2, ('"before"', '"booked"')), wrong(2, ('y = old["before"]', 'y = new["before"]'))]),
  task(S % 3 + "who booked? (2 marks)", "Which part of each group booked? Test it with a table of counts.\nPrint the share of `booked` for each group, then test a table of `screen` and `booked`, and show p.",
    GIVEN[3], SOL[3], 'The mean of booked is the share. Then pd.crosstab(a["screen"], a["booked"]) and stats.chi2_contingency.',
    py("Prints the shares, 50.3 and 42.3 percent (1 mark)", f"all(any(abs(x - v) <= 0.004 or abs(x - 100 * v) <= 0.4 for x in {NUM}) for v in (0.5025, 0.4234))", "Print the mean of `booked` for `new` and for `old`."),
    between("Shows p, about 0.007 (1 mark)", "Give the test the counts of `screen` and `booked`, not shares.", 0.005, 0.0078),
    project=True, wrong=[wrong(3, ('a["booked"]\n)', 'a["booked"],\n    normalize="index"\n)')), wrong(3, ('a["booked"]\n)', 'a["station"]\n)'))]),
  task(S % 4 + "how big is the gain? (1 mark)", "How big is the gain? Give the range.\nDo a t-test on `booked`, **new** first and **old** second. Print both ends of the range. A share of 0.01 is one percentage point.",
    GIVEN[4], SOL[4], 'x = new["booked"] and y = old["booked"]. Then r.confidence_interval().',
    py("Prints the range, from 2 to 14 percentage points (1 mark)", f"all(any(abs(x - v) <= 0.006 or abs(x - 100 * v) <= 0.6 for x in {NUM}) for v in (0.0228, 0.1355))", "Print `ci.low` and `ci.high`. Give the test `new` first, so that the gain is above 0."),
    project=True, wrong=[wrong(4, ("x, y, equal_var", "y, x, equal_var")), wrong(4, ("ci.low, ci.high", "ci.low"))]),
  task(S % 5 + "is it faster? (1 mark)", "Is the new screen faster too?\nOnly people who booked have a time. Print the mean `seconds` of each group, test the gap and show p.",
    GIVEN[5], SOL[5], "Take out the empty values with dropna() before the test.",
    near("Shows p, about 0.74: not proven (1 mark)", "Use `dropna()` on the seconds of both groups, then a t-test with `equal_var=False`.", 0.7437),
    project=True, wrong=[wrong(5, (".dropna()", "")), wrong(5, (".dropna()", ".fillna(0)"))]),
  task(S % 6 + "each station (2 marks)", "Do the test for each of the ten stations. Which limit do you need?\n- For each station, test a table of `screen` and `booked`, and print the name and p.\n- On the last line, show the limit for ten tests.",
    GIVEN[6], SOL[6], 'for name, d in a.groupby("station"): make the table from d, not from a. Then 0.05 / 10.',
    near("Prints p for the stations, such as Lighthouse 0.017 (1 mark)", "Inside the loop, make the table from the rows of one station, `d`.", 0.017, 0.831, 0.106, 0.788, tol=0.0006),
    py("Shows the limit for ten tests, 0.005 (1 mark)", f"any(abs(x - 0.005) < 1e-9 for x in {NUM})", "Divide 0.05 by the number of tests."),
    project=True, wrong=[wrong(6, ('d["screen"]', 'a["screen"]'), ('d["booked"]', 'a["booked"]')), wrong(6, ("0.05 / 10", "0.05"))]),
  quiz("The New App Screen, step 7 of 7 (1 mark). Choose the sentence for the manager.",
    "Give everybody the new screen. 50% of the people booked with it, and 42% with the old one. This is probably not luck (p = 0.007).",
    "Give the new screen only to Lighthouse. It is the only station where the new screen works, because only there p is below 0.05.",
    "Keep the old screen. At nine of the ten stations p is above 0.05, so at these stations the new screen does not change anything.",
    "Give everybody the new screen. We are now 99.3% sure that it is better, because the p-value of the whole test was only 0.007.",
    why="Each station has only about 120 people, so its test misses most real gains. That is a missed effect, not \"no change\". Lighthouse is the best of ten tests, and one of ten can look good by luck. And p = 0.007 does not mean 99.3 percent sure. It means: if the screens were equally good, a gap this big would come about 7 times in 1,000.",
    project=True),
  learn("Well done!", """You tested an idea and gave the manager an answer with its size. Add up your marks: the project has 10.
**What we still do not know:** four weeks are short. Perhaps people try a new screen because it is new, and stop later. The gain can also be small: 2 points are possible.
The data is made up. **The truth in the file:** we built in 42 and 50 percent, the same at all ten stations, and no change in the seconds. So the right sentence is really right.
In Section 8, you go one step further: you use data to **predict** a number that you do not know yet."""),
  db="app.csv"))

# ---------- Notes ----------

START = "Click **Try it** and press **Run all**. "
notes = {"title": "Section 7 notes: Test an Idea",
 "summary": "Step-by-step notes for Section 7: chance, the null hypothesis, shuffle tests, p-values, t-tests, chi-square tests and A/B tests in Python, with diagrams, examples, common mistakes and practice tasks.",
 "concepts": [
  concept("chance", "chance-or-real-change", "Chance or a real change?", "Two groups are almost never exactly the same. A **random generator** with a **seed** shows what **chance** alone can do.", C("Chance", "Random generator", "Seed"),
    ["Make a generator with a seed.", "Make random numbers or a random order.", "Split the data by chance.", "Look how big the gaps are.", "Compare your real gap with them."], ["same-seed", "two-random-splits"],
    ("six dice", START + "Then change the seed and look again.", code(NP, RNG + "x = rng.integers(1, 7, 6)\nprint(x)"), ["It gives six numbers from 1 to 6, because 7 is not included.", "The same seed gives the same numbers again."]),
    [("np.default_rng(1)", "The generator is in np.random.", "np.random.default_rng(1)"), ("rng.integers(0, 1, 10)", "The last number is not included: this gives only 0s.", "rng.integers(0, 2, 10)"), ("rng = np.random.default_rng", "Without brackets, there is no generator.", "rng = np.random.default_rng(1)")], REM[1],
    ("Easy", "Twenty coins", "Toss 20 coins with seed 3 and print how many heads there are.", code(NP, YOUR), code(NP, "rng = np.random.default_rng(3)\nx = rng.integers(0, 2, 20)\nprint(x.sum())"), ["Heads are 1s, so the sum counts them."]),
    ("Medium", "Small and big groups", "Print the share of heads for 20 tosses and for 2,000 tosses, with seed 1.", code(NP, YOUR), code(NP, RNG + "for k in [20, 2000]:\n    x = rng.integers(0, 2, k)\n    print(k, x.mean())"), ["The share of the big group is usually closer to one half."])),
  concept("null", "the-null-hypothesis", "The null hypothesis", "Write the boring idea down first: there is only chance. Then **shuffle** the labels to see what that idea gives.", C("Null hypothesis", "Alternative hypothesis", "Permutation"),
    ["Write the null hypothesis.", "Write the alternative.", "Choose your limit.", "Shuffle the labels.", "Work out the gap again."], ["two-ideas", "shuffle-the-labels"],
    ("shuffle five numbers", START + "Then press Run all again.", code(NP, RNG + "x = [1, 2, 3, 4, 5]\nrng.permutation(x)"), ["The same five numbers come in a new order."]),
    [("rng.permutation(c", "Close the bracket.", "rng.permutation(c)"), ('n[s = "Red"]', "Use == to compare.", 'n[s == "Red"]'), ("np.permutation(c)", "permutation belongs to the generator.", "rng.permutation(c)")], REM[2],
    ("Easy", "Shuffle the colours", "Shuffle the colours with seed 5 and count the red bikes.", code(BIKES, YOUR), code(BIKES, 'rng = np.random.default_rng(5)\ns = rng.permutation(c)\n(s == "Red").sum()'), ["It is still 123: a shuffle changes only the order."]),
    ("Medium", "The biggest gap of ten", "Shuffle ten times with seed 1. Print the biggest gap, without minus signs.", code(BIKES, YOUR), code(BIKES, RNG + 'big = 0\nfor i in range(10):\n    s = rng.permutation(c)\n    x = n[s == "Red"].mean()\n    y = n[s == "Blue"].mean()\n    big = max(big, abs(x - y))\nbig'), ["`abs` makes both directions count."]),
    db="bikes.csv repairs.csv"),
  concept("p-value", "the-shuffle-test", "The p-value", "A **shuffle test** counts how often chance makes a gap as big as yours. That share is the **p-value**.", C("Shuffle test", "p-value", "Two-sided", "axvline"),
    ["Work out the real gap.", "Shuffle the labels many times.", "Keep each gap.", "Count the gaps at least as big, on both sides.", "Read the share as p."], ["p-value-picture"],
    ("red and blue bikes", START + "Then change 1000 into 100 and look again.", code(BIKES, LUCK, RUN), ["p is about 0.46: chance alone often makes such a gap.", "With 100 shuffles, p jumps more from seed to seed."]),
    [("d >= gap", "This counts only one side.", "abs(d) >= abs(gap)"), ("far.sum()", "This is a count, not p.", "far.mean()"), ("ax.axline(real)", "The tool is axvline.", "ax.axvline(real)")], REM[3],
    ("Medium", "Two Junes", "Test the trips a day in June 2025 and June 2026 with seed 1.", code(DAYS, LUCK, YOUR), code(DAYS, LUCK, 'x = w.loc["2025-06", "trips"]\ny = w.loc["2026-06", "trips"]\nprint(x.mean(), y.mean())\n' + RNG + "luck(x, y, 1000)"), ["The means are about 187 and 174.", "p is about 0.16: not proven."]),
    ("Challenge", "Old and new bikes", "Compare the repairs of bikes bought before 2024 with the others, with seed 1.", code(BIKES, LUCK, YOUR), code(BIKES, LUCK, 'old = b["bought"] < "2024"\nx = n[old]\ny = n[~old]\n' + RNG + "luck(x, y, 1000)"), ["p is about 0.17: not proven."]),
    db="trips.csv.gz weather.csv bikes.csv repairs.csv"),
  concept("mistakes", "two-kinds-of-mistake", "Two kinds of mistake", "With a limit for p, a test can give a **false alarm** or a **missed effect**.", C("Significance level", "Significant", "False alarm", "Missed effect", "Power"),
    ["Choose the limit first.", "Do the test.", "Below the limit: significant.", "Else: not proven.", "Ask if you had enough data."], ["two-mistakes", "power"],
    ("nothing to find", START + "It takes a few seconds.", code(DAYS, LUCK, COUNT, RNG + "count(wet, wet, 20)"), ["About 5 of 100 tests find a difference between wet days and wet days.", "All of them are false alarms."]),
    [("if p > 0.05:", "Significant means below the limit.", "if p < 0.05:"), ("limit = 5", "5 percent is written 0.05.", "limit = 0.05"), ('print("no difference")', "A big p proves nothing.", 'print("not proven")')], REM[4],
    ("Easy", "Is it significant?", "For p = 0.03 and the limits 0.05 and 0.01, print whether p is below.", code("p = 0.03\n" + YOUR), code("p = 0.03\nprint(p < 0.05)\nprint(p < 0.01)"), ["The same p can pass one limit and not another."]),
    ("Medium", "Small groups", "Count the false alarms with 10 dry days in each group, with seed 1.", code(DAYS, LUCK, COUNT, YOUR), code(DAYS, LUCK, COUNT, RNG + "count(dry, dry, 10)"), ["There are 4. Small groups do not give many more false alarms."]),
    db="trips.csv.gz weather.csv"),
  concept("t-test", "the-t-test", "The t-test", "A **t-test** compares the means of two groups. Give its p-value and the **range** of the gap.", C("t-test", "equal_var=False", "confidence_interval", "e-08"),
    ["Take the two groups.", "Take out the empty values.", "Call ttest_ind with equal_var=False.", "Read p.", "Give the gap and its range."], ["gap-and-range"],
    ("red and blue bikes", START + "Then swap red and blue and look at the range.", code(BIKES + ST, RB, CI), ["p is 0.45.", "Zero is inside the range, so a difference is not proven."]),
    [("stats.ttest_ind(a)", "It needs two groups.", "stats.ttest_ind(a, b)"), ("r.pvalue()", "pvalue is a number, not a tool.", "r.pvalue"), ("r.confidence_interval", "Without brackets, nothing is worked out.", "r.confidence_interval()")], REM[5],
    ("Easy", "Fridays and Mondays", "Test the trips a day on Mondays and Fridays. Show p.", code(DAYS + ST, YOUR), code(DAYS + ST, "day = w.index.dayofweek\nx = w.loc[day == 0, \"trips\"]\ny = w.loc[day == 4, \"trips\"]\nprint(x.mean(), y.mean())\n" + TT + ".pvalue"), ["dayofweek gives 0 for Monday and 4 for Friday."]),
    ("Medium", "Warm and cold days", "Compare the trips on days with 20 degrees or more and on colder days. Print the range.", code(DAYS + ST, YOUR), code(DAYS + ST, 'warm = w["max_temp"] >= 20\nx = w.loc[warm, "trips"]\ny = w.loc[~warm, "trips"]\nr = ' + TT + "\n" + CI), ["The whole range is above 0: warm days have more trips."]),
    db="trips.csv.gz weather.csv bikes.csv repairs.csv"),
  concept("chi-square", "the-chi-square-test", "The chi-square test", "Use it when both columns hold words. Give it a table of **counts**.", C("Chi-square test", "Expected count", "chi2_contingency"),
    ["Make the table with pd.crosstab.", "Call chi2_contingency on the counts.", "Check the expected counts.", "Read p.", "Look at shares to see what differs."], ["which-test", "expected-counts"],
    ("problem and colour", START + "Then look at the table c.", code(J, CHI), ["p is 0.38: a link is not proven."]),
    [("chi2_contingency(c)", "Write stats in front.", "stats.chi2_contingency(c)"), ('pd.crosstab(j["problem"])', "A table needs two columns.", 'pd.crosstab(\n    j["problem"],\n    j["colour"]\n)'), ("chi2_contingency(share)", "The test needs counts, not shares.", "chi2_contingency(c)")], REM[6],
    ("Easy", "Expected counts", "Show the smallest expected count of the table of problem and colour.", code(J, YOUR), code(J, "r = stats.chi2_contingency(c)\nr.expected_freq.min()"), ["It is well above 5, so there are enough cases."]),
    ("Medium", "Riders at two stations", "Test the riders at Beach and Market. Show p.", code(TR + ST, YOUR), code(TR + ST, 's = t["station"]\ntwo = t[s.isin(\n    ["Beach", "Market"]\n)]\n' + TWOC), ["p is very small: the mix of riders differs."]),
    db="trips.csv.gz bikes.csv repairs.csv"),
  concept("ab-tests", "ab-tests-and-effect-size", "A/B tests and many tests", "In an **A/B test**, chance makes the groups. Give the **effect size**, and use a stricter limit for many tests.", C("A/B test", "Control group", "Effect size", "Limit for many tests"),
    ["Let chance choose the groups.", "Check that they were alike before.", "Test the difference.", "Say how big it is.", "Count all your tests."], ["ab-test", "significant-or-big", "many-tests"],
    ("the same shares, more people", START + "Then make each number ten times smaller.", code("from scipy import stats", "big = [[800, 1200],\n       [400, 1600]]\nr = stats.chi2_contingency(\n    big\n)\nr.pvalue"), ["The shares are 40 and 20 percent, and p is very small.", "With fewer people, the same gap is less sure."]),
    [("0.05 * 20", "Divide, do not multiply.", "0.05 / 20"), ("[[8, 20], [4, 20]]", "A row is yes and no, not yes and total.", "[[8, 12], [4, 16]]"), ('print("p = 0.04, it works!")', "Say how many tests you did.", 'print("1 of 20 tests")')], REM[7],
    ("Easy", "Effect size", "Of 500 people, 60 booked with the old version. Of 500, 85 booked with the new one. Print the gain in percentage points.", code(YOUR), code("old = 60 / 500\nnew = 85 / 500\nprint((new - old) * 100)"), ["The gain is 5 points: 5 more people in every 100."]),
    ("Medium", "Test it", "Test the same numbers with a chi-square test.", code("from scipy import stats", YOUR), code("from scipy import stats", "c = [[85, 415], [60, 440]]\nr = stats.chi2_contingency(\n    c\n)\nr.pvalue"), ["p is about 0.03, below 0.05."])),
 ]}

finish(7, lessons, notes)
