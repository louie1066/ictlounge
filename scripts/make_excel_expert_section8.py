"""Builds content/excel-expert/section-8.json (Excel Expert, Section 8 Expert Charts). Run: python3 scripts/make_excel_expert_section8.py
Diagrams: section_8() in scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert. Engine: js/excel-expert-charts.js
(tests: node scripts/test_excel_expert_charts.js).

PR 8a holds lessons 1 to 3. Lessons 4 to 7 (Funnel, Sunburst, Choosing an Expert Chart, project Treetop Trail) come in PR 8b: add their cards to T, set LAST_REM to 24 and add the lessons to main().
All data is original (Sandcastle Beach Shop, made up). The key word cards (T) and Remember sentences (REM) are as Mark approved them on 24 Dec 2026
(claude/excel-expert-section8-proposal.md): do not reword them. The numbers in the text are worked out here with Python, not copied from the engine.
Checked on 24 Dec 2026. Microsoft support: bin options, overflow (above) and underflow (that number or below), Scott's rule for Automatic, the box and whisker options, Set as total, connector
lines, the three legend entries. Microsoft 365 blog: what the brackets in a bin label mean; a connector line slopes when a total does not match. Other sites: a number on the edge goes in the
lower bin (Microsoft Q&A), the first bin starts at the smallest number (Microsoft community), Excel does not know the totals (mrexcel.com), 1.5 box lengths and where a whisker ends (excel.tv)."""
import json
import math
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_advanced_section1 import balance, sheet  # noqa: E402
from make_excel_advanced_section2 import table  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "Histogram": ("A chart that shows how many numbers fall in each range.", "11 visitors took 40 to 60 minutes"),
    "Bin": ("One range of numbers. Each bin gets one column.", "40 to 60"),
    "Bin width": ("The size of each range.", "20"),
    "Number of bins": ("How many columns the chart has.", "5"),
    "Overflow bin": ("One column for everything above a number.", "More than 100"),
    "Underflow bin": ("One column for a number and everything below it.", "40 or less"),
    "Box and whisker chart": ("Shows how spread out the numbers are, so you can compare groups.", "Weekday and Weekend"),
    "Median": ("The middle number when the numbers are in order.", "38, 45, 52, 60, 65: the median is 52"),
    "Quartiles": ("Three numbers that split an ordered list into four equal parts.", "45, 52 and 60"),
    "Box": ("The middle half of the numbers.", "From 45 to 60"),
    "Whiskers": ("The lines that reach to the lowest and highest normal numbers.", "38 and 65"),
    "Outlier": ("A number that is very far from the others. Excel shows it as a dot.", "132"),
    "Mean marker": ("The x that shows the average.", "74"),
    "Waterfall chart": ("Shows how a total goes up and down, step by step.", "From 5,000 to 10,000"),
    "Increase and Decrease": ("Columns that add to the total or take away from it.", "+6,200 and -4,300"),
    "Set as total": ("Makes a column start at 0 and show a whole amount.", "Right-click > Set as Total"),
    "Connector lines": ("Thin lines that join each column to the next one.", "Show connector lines"),
}
REM = [None,
       "A histogram needs only one column of numbers. Excel does the counting.",
       "A histogram counts numbers in ranges. A column chart compares separate things.",
       "A number on the edge goes in the lower bin: 60 goes in 40 to 60, not in 60 to 80.",
       "Bins that are too wide hide the shape. Bins that are too narrow make it hard to see.",
       "A long box means the middle numbers are spread out. A short box means they are close together.",
       "The line in the box is the median. The x is the mean.",
       "One very large number moves the mean a lot, but it hardly moves the median.",
       "An outlier is not always a mistake. Check it before you delete it.",
       "Type a minus sign for every amount that goes down.",
       "Excel does not know which columns are totals. Set the first and last columns as totals yourself.",
       "If you forget to set the last total, Excel adds it on top and the chart is wrong.",
       "A subtotal in the middle must be set as a total too.",
       "Put the stages in order, from the first to the last. Excel does not sort them for you.",
       "Look for the biggest drop between two stages. That is the first place to improve.",
       "Use a funnel only when each stage is a part of the stage before it.",
       "Put the biggest group in the first column and the smallest group in the last text column.",
       "The numbers go in the column on the right.",
       "An empty cell means \"the same group as the row above\".",
       "If there is only one level, a sunburst looks like a doughnut chart. Use a simpler chart.",
       "Start with the question, not with the chart.",
       "These five charts cannot use a pivot table directly. Copy the results to ordinary cells first.",
       "If a simple column chart answers the question, use the column chart.",
       "Give every chart a title that says what it shows.",
       "Write one sentence under each chart that tells the reader what to notice."]
LAST_REM = 12


def term(word):
    say, eg = T[word]
    return {"word": word, "say": say, "eg": eg}


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": 640, "height": 480}


def chart(heads, rows, start=None, widths=None, **kw):
    """A list with the three chart buttons. start: solution lines for the chart it starts with."""
    return sheet(table(heads, rows), len(heads) + 1, len(rows) + 2, adv=["expcharts"], open=list(table(heads, rows)), widths=widths or {}, bold=[f"{'ABCD'[c]}1" for c in range(len(heads))], **({"state": {"expchart": start}} if start else {}), **kw)


def ec(label, **kw):
    return fix({"type": "expert_chart", "cell": "A1", "label": label, "fail": "{got}."} | kw)


def one(vals):
    return [[str(v)] for v in vals]


def bins(vals, under, width, over):
    """The counts with an underflow and an overflow bin."""
    edges = list(range(under, over + 1, width))
    assert edges[-1] == over
    return [sum(v <= under for v in vals)] + [sum(a < v <= b for v in vals) for a, b in zip(edges, edges[1:])] + [sum(v > over for v in vals)]


def from_min(vals, width):
    """The counts when the first bin starts at the smallest number."""
    a, out = min(vals), []
    while a < max(vals):
        out.append(sum((v >= a if not out else v > a) and v <= a + width for v in vals))
        a += width
    return out


def box(vals):
    s = sorted(vals)
    q1, m, q3 = statistics.quantiles(s, n=4, method="exclusive")
    far = 1.5 * (q3 - q1)
    ins = [v for v in s if q1 - far <= v <= q3 + far]
    return {"q1": q1, "med": m, "q3": q3, "lo": ins[0], "hi": ins[-1], "out": [v for v in s if v not in ins], "mean": statistics.mean(s)}


# ---------- "In Excel" boxes ----------
HIST_BOX = {"path": "Insert > Insert Statistic Chart > Histogram", "note": "Automatic bins use a formula called Scott's rule. The bins on this page can be a little different from the ones in your Excel."}
AXIS_BOX = {"mouse": "Double-click the numbers along the bottom of the chart. The <strong>Format Axis</strong> pane opens. The bins are under <strong>Axis Options</strong>.", "note": "There is one more choice, <strong>By Category</strong>. Use it to count words instead of numbers."}
EDGE_BOX = {"mouse": "You cannot change this rule in the chart. Do you need 20 in the higher bin? Then count with <strong>COUNTIFS</strong> and draw a column chart."}
PARETO_BOX = {"mouse": "Beside Histogram, you will see <strong>Pareto</strong>. It puts the tallest column first and adds a line that shows the running percentage."}
WHISK_BOX = {"path": "Insert > Insert Statistic Chart > Box and Whisker", "note": "In Excel, point at the box to see its numbers. On this page, click the box."}
SERIES_BOX = {"mouse": "Right-click a box in the chart &gt; <strong>Format Data Series</strong>.", "note": "<strong>Exclusive</strong> and <strong>Inclusive</strong> are two ways to find the quartiles. The box can be a little different, but the median is the same. Use the same one for every chart in a report."}
FALL_BOX = {"path": "Insert > Insert Waterfall, Funnel, Stock, Surface or Radar Chart > Waterfall"}
TOTAL_BOX = {"mouse": "Click the column once: Excel selects all the columns. Click it again: now only that column is selected. Then right-click &gt; <strong>Set as Total</strong>.", "note": "On this page, use the <strong>Set as Total</strong> button above the chart."}
CONN_BOX = {"mouse": "Right-click a column &gt; <strong>Format Data Series</strong> &gt; <strong>Show connector lines</strong>."}


def histogram():
    spend = [12, 7, 18, 4, 14, 23, 9, 16, 31, 13, 20, 11, 6, 19, 27, 14, 46, 8, 17, 12]
    cust = [[f"C{i}", str(v)] for i, v in enumerate(spend, 1)]
    ten = from_min(spend, 10)
    assert ten == [11, 6, 2, 0, 1], ten
    tidy = bins(spend, 10, 10, 40)
    assert tidy == [5, 11, 2, 1, 1] and sum(tidy) == 20, tidy
    moved = bins([21 if v == 20 else v for v in spend], 10, 10, 40)
    assert moved[1:3] == [10, 3]
    wait = [3, 8, 12, 6, 9, 14, 7, 22, 11, 5, 9, 13, 17, 8, 10, 26, 6, 12]
    wb = bins(wait, 5, 5, 20)
    assert wb == [2, 8, 5, 1, 2], wb
    temp = [19, 21, 22, 22, 23, 24, 24, 25, 25, 25, 26, 26, 27, 27, 28, 28, 29, 30, 31, 34]
    ages = [[str(1001 + i), str(a)] for i, a in enumerate([8, 34, 41, 11, 9, 37, 52, 6, 29, 44, 12, 39, 10, 61, 35])]
    ab = bins([int(r[1]) for r in ages], 15, 15, 45)
    assert ab == [6, 1, 6, 2], ab
    return {
        "id": "histogram", "title": "Histogram",
        "summary": "Count how many numbers fall in each range, and choose the ranges so that the shape is easy to see.",
        "steps": [
            {"type": "learn", "title": "What do most customers spend?",
             "html": "<p>Sandcastle Beach Shop sells towels, buckets and ice cream. This list shows what 20 customers spent. The owner asks: \"What do most people spend?\" The list does not answer that. A histogram does.</p><!--term--><!--term-->"
                     "<ol><li>Select <strong>B1:B21</strong>. Leave out column A.</li><li>Click <strong>Histogram</strong>.</li><li>Click the tallest column in the chart to read its numbers.</li></ol>",
             "terms": [term("Histogram"), term("Bin")],
             "image": img("histogram-counts-numbers", "Twenty numbers drop into three boxes for small, medium and large amounts. The box with the most numbers becomes the tallest column"),
             "sheet": chart(["Customer", "Spent"], cust, widths={"A": 96, "B": 68}),
             "excel": HIST_BOX,
             "after": "<p>The columns on the left are the tallest. Most customers spend a small amount, and only one spends more than 40. You did not count anything: Excel did it.</p>",
             "cheat": [{"code": "Insert > Histogram", "say": "Show how many numbers fall in each range"}],
             "remember": rem(1)},
            {"type": "quiz", "ask": "Which question needs a histogram?",
             "options": ["How many customers wait 5 to 10 minutes?", "Which shop sold the most towels?", "How did sales change from May to August?", "What part of the sales is ice cream?"], "answer": 0, "explain": "A histogram counts numbers in ranges, such as 5 to 10 minutes. The other questions compare shops, months or parts.", "remember": rem(2)},
            {"type": "learn", "title": "Choose the bins",
             "html": "<p>Excel chose the bins for you. Now choose them yourself. You can set the size of each bin or how many there are.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>Format Axis\u2026</strong> above the chart. Set the <strong>Bin width</strong> to <strong>10</strong> and click <strong>OK</strong>.</li><li>Now try a bin width of <strong>2</strong>. Then try <strong>50</strong>. Which one helps you?</li><li>Set the <strong>Number of bins</strong> to <strong>5</strong>.</li></ol>",
             "terms": [term("Bin width"), term("Number of bins")],
             "image": img("histogram-bin-width", "Three histograms of the same numbers. With a bin width of 50 there is one wide column. With 10 you see a clear shape. With 2 there are many thin columns with gaps"),
             "sheet": chart(["Customer", "Spent"], cust, ["Histogram of B1:B21"], widths={"A": 96, "B": 68}),
             "excel": AXIS_BOX,
             "after": f"<p>With a width of 10, the first bin holds <strong>{ten[0]}</strong> customers and the second one holds <strong>{ten[1]}</strong>. With 50, everybody is in one column. With 2, there are gaps everywhere.</p>",
             "cheat": [{"code": "Format Axis > Bin width: 10", "say": "Each column covers 10"}],
             "remember": rem(4)},
            {"type": "learn", "title": "Tidy edges",
             "html": f"<p>Look at the bins now: 4 to 14, 14 to 24, and so on. The first bin starts at the <strong>smallest number</strong>, which is {min(spend)}. That is hard to talk about. Two special bins make the edges tidy.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>Format Axis\u2026</strong></li><li>Keep the bin width at <strong>10</strong>.</li><li>Tick <strong>Overflow bin</strong> and type <strong>40</strong>.</li><li>Tick <strong>Underflow bin</strong> and type <strong>10</strong>. Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Overflow bin"), term("Underflow bin")],
             "image": img("histogram-overflow-underflow", "A histogram with five columns: 10 or less has 5, 10 to 20 has 11, 20 to 30 has 2, 30 to 40 has 1 and more than 40 has 1. The first is the underflow bin and the last is the overflow bin"),
             "sheet": chart(["Customer", "Spent"], cust, ["Histogram of B1:B21", "Bins: width 10"], widths={"A": 96, "B": 68}),
             "after": f"<p>Now it is easy to say: <strong>{tidy[1]}</strong> of the 20 customers spend more than 10 and up to 20. The sign <strong>\u2264</strong> means \"this number or less\".</p>",
             "cheat": [{"code": "Overflow bin: 40", "say": "Everything above 40 goes in one column"}, {"code": "Underflow bin: 10", "say": "10 and everything below it goes in one column"}]},
            {"type": "learn", "title": "On the edge",
             "html": "<p>Customer C11 spent exactly <strong>20</strong>. Is that in 10 to 20, or in 20 to 30? The brackets under the columns tell you. A round bracket <strong>(</strong> means \"not this number\". A square bracket <strong>]</strong> means \"this number too\".</p>"
                     f"<ol><li>Look at the columns for <strong>(10, 20]</strong> and <strong>(20, 30]</strong>. They say {tidy[1]} and {tidy[2]}.</li><li>Change <strong>B12</strong> from 20 to <strong>21</strong>. Watch the two columns.</li></ol>",
             "image": img("histogram-edge", "The number 20 stands on the line between two bins. An arrow shows that it goes in the lower bin, 10 to 20"),
             "sheet": chart(["Customer", "Spent"], cust, ["Histogram of B1:B21", "Bins: width 10, underflow 10, overflow 40", "The data labels are on"], widths={"A": 96, "B": 68}),
             "excel": EDGE_BOX,
             "after": f"<p>With 21, the customer moves to the next bin. The columns now say <strong>{moved[1]}</strong> and <strong>{moved[2]}</strong>. With 20, the customer was in the lower bin.</p>",
             "remember": rem(3)},
            {"type": "quiz", "title": "Predict the result", "ask": "The numbers are 5, 10, 12, 15 and 20. The bins are (0, 10] and (10, 20]. How many numbers are in the first bin?",
             "options": ["2", "1", "3", "5"], "answer": 0, "explain": "5 and 10 are in the first bin. 10 is on the edge, so it goes in the lower one."},
            {"type": "fill", "ask": "You want these columns: 5 or less, 5 to 10, 10 to 15, more than 15. Finish the settings.",
             "code": ["Bin width: [[5]]", "Overflow bin: [[15]]", "[[Underflow]] bin: 5"], "extra": ["10", "Number"],
             "explain": "The bins between 5 and 15 are 5 wide. Everything above 15 is in the overflow bin."},
            {"type": "code", "title": "Your turn: the ice cream queue",
             "html": "<p>The owner wrote down how many minutes 18 customers waited for an ice cream. Make a <strong>histogram</strong> with these columns: 5 or less, 5 to 10, 10 to 15, 15 to 20, more than 20.</p><p>Then give it the title <strong>Waiting time for ice cream</strong>.</p>",
             "sheet": chart(["Minutes"], one(wait), widths={"A": 76}),
             "hint": "Select A1:A19 and click Histogram. In Format Axis, set the width to 5, the underflow to 5 and the overflow to 20. The title is in + Elements.",
             "checks": [ec("It is a histogram of all 18 numbers", kind="hist", n=18), ec(f"The columns show {', '.join(map(str, wb))}", counts=wb), ec("The title is Waiting time for ice cream", title="Waiting time for ice cream")],
             "solution": ["Histogram of A1:A19", "Bins: width 5, underflow 5, overflow 20", "The chart title is Waiting time for ice cream"]},
            {"type": "code", "title": "Your turn: too many columns",
             "html": "<p>This chart shows the temperature on 20 beach days. The bins are so narrow that you cannot see a shape. Change the <strong>number of bins</strong> to <strong>5</strong>. Then add the horizontal axis title <strong>Temperature (\u00b0C)</strong> and the vertical axis title <strong>Days</strong>.</p>",
             "sheet": chart(["Temperature"], one(temp), ["Histogram of A1:A21", "Bins: width 0.5", "The chart title is How warm were the beach days?"], widths={"A": 116}),
             "hint": "Use Format Axis for the bins and + Elements for the two axis titles.",
             "checks": [ec("The number of bins is 5", kind="hist", bins={"count": 5}), ec("The horizontal axis title is Temperature (\u00b0C)", x="Temperature"), ec("The vertical axis title is Days", y="Days")],
             "solution": ["Bins: count 5", "The horizontal axis title is Temperature (\u00b0C)", "The vertical axis title is Days"]},
            {"type": "code", "title": "Find the mistake: every column is the same",
             "html": "<p>The owner wants to know how old the customers are. In this histogram, every column has the same height. That is strange! Which cells does the chart use? Fix the chart so that it shows the <strong>ages</strong>. Use these bins: 15 or less, 15 to 30, 30 to 45, more than 45.</p>",
             "sheet": chart(["Order", "Age"], ages, ["Histogram of A1:A16", "Bins: width 5, underflow 1005", "The chart title is How old are our customers?"], widths={"A": 68, "B": 60}),
             "hint": "The chart draws the order numbers. Click Select Data and change the range to B1:B16. Then set the bins: width 15, underflow 15, overflow 45.",
             "checks": [ec("The chart shows the 15 ages", kind="hist", n=15, bins={"width": 15, "under": 15, "over": 45}), ec(f"The columns show {', '.join(map(str, ab))}", counts=ab)],
             "solution": ["Histogram of B1:B16", "Bins: width 15, underflow 15, overflow 45"]},
        ]}


def whisker():
    q = [9, 3, 12, 6, 8, 13, 5]
    b = box(q)
    assert (b["lo"], b["q1"], b["med"], b["q3"], b["hi"], b["mean"], b["out"]) == (3, 5, 8, 12, 13, 8, []), b
    sun, rain = [58, 73, 46, 80, 62, 51, 69], [21, 27, 18, 24, 30, 23, 25]
    bs, br = box(sun), box(rain)
    assert (bs["q1"], bs["med"], bs["q3"]) == (51, 62, 73) and (br["q1"], br["med"], br["q3"]) == (21, 24, 27) and not bs["out"] + br["out"], (bs, br)
    days = [["Sunny", str(v)] for v in sun] + [["Rainy", str(v)] for v in rain]
    tow = [14, 11, 16, 12, 15, 13, 73]
    bt, bf = box(tow), box([v if v != 73 else 17 for v in tow])
    assert (bt["med"], bt["mean"], bt["out"]) == (14, 22, [73]) and (bf["med"], bf["mean"], bf["out"]) == (14, 14, []), (bt, bf)
    st = {"North": [42, 55, 38, 61, 47, 50, 58], "South": [44, 49, 47, 52, 46, 50, 48]}
    bn, bo = box(st["North"]), box(st["South"])
    assert (bn["q1"], bn["med"], bn["q3"]) == (42, 50, 58) and (bo["q1"], bo["med"], bo["q3"]) == (46, 48, 50) and not bn["out"] + bo["out"], (bn, bo)
    par = [6, 9, 7, 8, 10, 7, 8, 31, 9, 6, 8]
    bp = box(par)
    assert bp["out"] == [31] and bp["med"] == 8, bp
    cash = [54, 61, 48, 57, 520, 63, 59, 50, 66]
    bc, bd = box(cash), box([v if v != 520 else 52 for v in cash])
    assert bc["out"] == [520] and bd["out"] == [], (bc, bd)
    return {
        "id": "box-and-whisker", "title": "Box and Whisker",
        "summary": "See the middle, the spread and the unusual numbers of a list in one small picture, and compare groups.",
        "steps": [
            {"type": "learn", "title": "Five numbers in one picture",
             "html": "<p>How long do people wait at the till? The owner timed 7 customers. A box and whisker chart shows the lowest number, the highest number and the middle of the list.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Select <strong>A1:A8</strong> and click <strong>Box and Whisker</strong>.</li><li>Click the blue box to read its numbers.</li></ol>",
             "terms": [term("Box and whisker chart"), term("Median"), term("Quartiles")],
             "image": img("box-from-ordered-list", "Seven numbers in order: 3, 5, 6, 8, 9, 12 and 13. The box goes from 5 to 12, the line in the box is at 8 and the whiskers reach 3 and 13"),
             "sheet": chart(["Minutes"], one(q), widths={"A": 76}),
             "excel": WHISK_BOX,
             "after": "<p>Put the numbers in order: 3, <strong>5</strong>, 6, <strong>8</strong>, 9, <strong>12</strong>, 13. The median is <strong>8</strong>. The quartiles are <strong>5</strong>, <strong>8</strong> and <strong>12</strong>. Excel puts the numbers in order for you.</p>",
             "cheat": [{"code": "Insert > Box and Whisker", "say": "Show the middle and the spread of a list"}]},
            {"type": "quiz", "ask": "What is the median of 9, 2, 7, 4 and 5?",
             "options": ["5", "7", "4", "5.4"], "answer": 0, "explain": "Put them in order first: 2, 4, 5, 7, 9. The middle one is 5."},
            {"type": "learn", "title": "Compare two groups",
             "html": "<p>Does the weather change how many customers come? Column A holds the group and column B holds the number of customers that day.</p><!--term--><!--term-->"
                     "<ol><li>Select <strong>A1:B15</strong> and click <strong>Box and Whisker</strong>.</li><li>Click each box. Compare the medians.</li><li>Which box is longer?</li></ol>",
             "terms": [term("Box"), term("Whiskers")],
             "image": img("box-parts", "The parts of a box and whisker chart: the top whisker, the box, the median line, the x for the mean, the bottom whisker and a dot for an outlier"),
             "sheet": chart(["Weather", "Customers"], days, widths={"A": 80, "B": 104}),
             "after": f"<p>Sunny days have a median of <strong>{bs['med']:.0f}</strong> customers and rainy days only <strong>{br['med']:.0f}</strong>. The sunny box is long, from {bs['q1']:.0f} to {bs['q3']:.0f}, so sunny days are hard to predict. The rainy box is short, from {br['q1']:.0f} to {br['q3']:.0f}.</p>",
             "remember": rem(5, 6)},
            {"type": "quiz", "ask": "The box of shop A goes from 20 to 24. The box of shop B goes from 10 to 40. What do you know?",
             "options": ["The sales of shop B change much more from day to day", "Shop B always sells more than shop A", "Shop A has more numbers in the list", "Shop A has an outlier"], "answer": 0, "explain": "A long box means that the middle numbers are spread out. It does not say which shop sells more, or how many numbers there are."},
            {"type": "learn", "title": "The dot far away",
             "html": "<p>On most days the shop sells 11 to 16 towels. One day it sold <strong>73</strong>! A swimming club came in and bought towels for everyone.</p><!--term--><!--term-->"
                     "<ol><li>Look at the <strong>dot</strong> at the top. Then look at the small <strong>x</strong>. It is above the box!</li><li>Click the box and read the median and the mean.</li><li>Change <strong>A8</strong> from 73 to <strong>17</strong>. Which one moves more, the x or the line?</li></ol>",
             "terms": [term("Outlier"), term("Mean marker")],
             "image": img("box-mean-and-median", "The same list twice. With 73 in the list the mean is 22 and the median is 14. With 17 in place of 73, the mean is 14 and the median is still 14"),
             "sheet": chart(["Towels"], one(tow), ["Box and Whisker chart of A1:A8"], widths={"A": 76}),
             "after": f"<p>With 73, the mean is <strong>{bt['mean']:.0f}</strong> and the median is <strong>{bt['med']:.0f}</strong>. With 17, both are <strong>{bf['med']:.0f}</strong>. The 73 was a real sale, so do not delete it. But the median tells you more about a normal day.</p>",
             "remember": rem(7, 8)},
            {"type": "quiz", "title": "Predict the result", "ask": "Six people earn about 30 an hour. A seventh person earns 900 an hour. Where is the x in the box and whisker chart?",
             "options": ["Far above the median line", "On the median line", "Far below the median line", "There is no x"], "answer": 0, "explain": "The 900 pulls the mean up. The median stays close to 30."},
            {"type": "learn", "title": "Choose what the chart shows",
             "html": "<p>You can show or hide the dots, the x and the numbers between the whiskers.</p>"
                     "<ol><li>Click <strong>Format Data Series\u2026</strong></li><li>Tick <strong>Show inner points</strong> and <strong>Show mean line</strong>. Click <strong>OK</strong>.</li><li>Open the box again. Choose <strong>Inclusive median</strong> and click <strong>OK</strong>. Look at the two boxes.</li></ol>",
             "sheet": chart(["Weather", "Customers"], days, ["Box and Whisker chart of A1:B15"], widths={"A": 80, "B": 104}),
             "excel": SERIES_BOX,
             "after": "<p>The inner points are the numbers between the whiskers. The mean line joins the x of one group to the x of the next. With Inclusive median, the boxes get a little shorter. The medians stay the same.</p>",
             "cheat": [{"code": "Format Data Series > Show inner points", "say": "Show every number between the whiskers"}]},
            {"type": "fill", "ask": "Finish the sentences about a box and whisker chart.",
             "code": ["The line in the box is the [[median]].", "The x is the [[mean]].", "A dot far from the box is an [[outlier]].", "The box holds the middle [[half]] of the numbers."], "extra": ["quarter", "whisker"],
             "explain": "One quarter of the numbers is below the box, and one quarter is above it."},
            {"type": "code", "title": "Your turn: two ice cream stalls",
             "html": "<p>The shop has two ice cream stalls. The list shows how many ice creams each stall sold on 7 days. Make one <strong>box and whisker chart</strong> that compares <strong>North</strong> and <strong>South</strong>. Give it the title <strong>Ice creams sold each day</strong> and the vertical axis title <strong>Ice creams</strong>.</p><p>Which stall is easier to plan for?</p>",
             "sheet": chart(["Stall", "Sold"], [[k, str(v)] for k in st for v in st[k]], widths={"A": 68, "B": 60}),
             "hint": "Select both columns, A1:B15. The two titles are in + Elements.",
             "checks": [ec("The chart has one box for North and one for South", kind="box", groups=["North", "South"], n=14), ec("The title is Ice creams sold each day", title="Ice creams sold each day"), ec("The vertical axis title is Ice creams", y="Ice creams")],
             "solution": ["Box and Whisker chart of A1:B15", "The chart title is Ice creams sold each day", "The vertical axis title is Ice creams"]},
            {"type": "code", "title": "Your turn: the hidden dot",
             "html": "<p>The report about parking says: \"Nobody parked for longer than 10 minutes.\" But the list has a much bigger number, and the chart hides it. Show the <strong>outlier points</strong>. Show the <strong>mean markers</strong> too.</p>",
             "sheet": chart(["Minutes"], one(par), ["Box and Whisker chart of A1:A12", "Outlier points: off", "Mean markers: off", "The chart title is Parking time"], widths={"A": 76}),
             "hint": "Click Format Data Series and tick two boxes.",
             "checks": [ec("The chart shows the outlier 31", kind="box", outliers=[31]), ec("The mean markers are on", show={"mean": True})],
             "solution": ["Outlier points: on", "Mean markers: on"]},
            {"type": "code", "title": "Find the mistake: a very busy day",
             "html": "<p>The chart shows how many customers came on 9 days. One dot is far above the box. The owner checks the paper list. It says <strong>52</strong>, not 520! Find the wrong cell and type the right number. Then give the chart the title <strong>Customers each day</strong>.</p>",
             "sheet": chart(["Customers"], one(cash), ["Box and Whisker chart of A1:A10"], widths={"A": 104}),
             "hint": "Look for 520 in column A.",
             "checks": [fix(chk("value", "A6", "A6 holds the right number, 52", "A6 should show 52. It shows {got}.", is_=52)), ec("The chart has no outlier now", kind="box", outliers=[], show={"out": True}, n=9), ec("The title is Customers each day", title="Customers each day")],
             "solution": ["A6: 52", "The chart title is Customers each day"]},
        ]}


def waterfall():
    week = [["Start", "800"], ["Toys", "450"], ["Towels", "320"], ["Rent", "-500"], ["Staff", "-380"], ["End", "690"]]
    v = [int(r[1]) for r in week]
    assert sum(v[:5]) == v[5]
    sub = [["Sales", "900"], ["Refunds", "-100"], ["Net sales", "800"], ["Stock", "-350"], ["Staff", "-250"], ["Profit", "200"]]
    assert 900 - 100 == 800 and 800 - 350 - 250 == 200
    buck = [["Monday", "60"], ["Delivery", "40"], ["Sold", "-55"], ["Broken", "-5"], ["Sunday", "40"]]
    assert 60 + 40 - 55 - 5 == 40
    stall = [["Opening cash", "120"], ["Ice cream", "260"], ["Drinks", "90"], ["Milk", "70"], ["Cones", "30"], ["Closing cash", "370"]]
    assert 120 + 260 + 90 - 70 - 30 == 370
    seas = [["April", "1500"], ["May", "600"], ["June", "900"], ["Spring", "3000"], ["July", "1400"], ["August", "-300"], ["Season", "4100"]]
    assert 1500 + 600 + 900 == 3000 and 3000 + 1400 - 300 == 4100
    w = {"A": 84, "B": 76}
    return {
        "id": "waterfall-chart", "title": "Waterfall",
        "summary": "Show how a total goes up and down on its way from the start to the end.",
        "steps": [
            {"type": "learn", "title": "Where did the money go?",
             "html": "<p>The shop started the week with 800 and ended it with 690. Why is there less money? A waterfall chart shows every step between the start and the end.</p><!--term--><!--term-->"
                     "<ol><li>Look at the list. Rent and Staff have a <strong>minus sign</strong>, because that money goes out.</li><li>Select <strong>A1:B7</strong> and click <strong>Waterfall</strong>.</li><li>Click a column. Then click <strong>Rent</strong> to read its numbers.</li></ol>",
             "terms": [term("Waterfall chart"), term("Increase and Decrease")],
             "image": img("waterfall-steps", "A waterfall chart. It starts at 800, goes up by 450 and 320, goes down by 500 and 380 and ends at 690"),
             "sheet": chart(["Item", "Amount"], week, widths=w),
             "excel": FALL_BOX,
             "after": f"<p>Toys and Towels go up. Rent and Staff go down. Each column starts where the one before it stopped. But look at <strong>End</strong>: it goes up to {v[5] * 2:,}. That is wrong! You will fix it in the next step.</p>",
             "cheat": [{"code": "Insert > Waterfall", "say": "Show how a total goes up and down"}],
             "remember": rem(9)},
            {"type": "learn", "title": "Tell Excel which columns are totals",
             "html": "<p>Excel thinks that End is one more step, so it adds 690 on top of 690. Start and End are not steps. They are whole amounts.</p><!--term-->"
                     "<ol><li>Click <strong>Set as Total\u2026</strong> above the chart.</li><li>Choose the column <strong>End</strong>, tick <strong>Set as total</strong> and click <strong>OK</strong>.</li><li>Do the same for <strong>Start</strong>.</li></ol>",
             "terms": [term("Set as total")],
             "image": img("waterfall-set-as-total", "Before: the End column floats from 690 to 1,380. After Set as Total: the End column starts at 0 and stops at 690"),
             "sheet": chart(["Item", "Amount"], week, ["Waterfall chart of A1:B7"], widths=w),
             "excel": TOTAL_BOX,
             "after": "<p>Both columns are grey now and start at <strong>0</strong>. The legend has three colours: Increase, Decrease and Total. End stops at <strong>690</strong>, the same height as the last step.</p>",
             "cheat": [{"code": "Right-click > Set as Total", "say": "The column starts at 0"}],
             "remember": rem(10, 11)},
            {"type": "quiz", "ask": "The last column of a waterfall chart floats high in the air, far above the other columns. What did the person forget?",
             "options": ["To set the last column as a total", "To type a minus sign for the last number", "To turn the legend on", "To sort the list"], "answer": 0, "explain": "The last number is the end amount. If it is not a total, Excel adds it on top of the other steps."},
            {"type": "learn", "title": "The thin lines",
             "html": "<p>The thin lines help your eyes to go from one column to the next. They can also show you a mistake.</p><!--term-->"
                     "<ol><li>Change <strong>B7</strong> from 690 to <strong>1000</strong>. Look at the line before End. It is not flat now!</li><li>Type <strong>690</strong> again. The line is flat.</li><li>Click <strong>Format Data Series\u2026</strong> and turn <strong>Show connector lines</strong> off. Is the chart easier or harder to read?</li></ol>",
             "terms": [term("Connector lines")],
             "image": img("waterfall-connector-lines", "On the left, the line to the End column is flat, so the total is right. On the right, the line goes up, so the total does not match the steps"),
             "sheet": chart(["Item", "Amount"], week, ["Waterfall chart of A1:B7", "Set as total: Start, End"], widths=w),
             "excel": CONN_BOX,
             "after": "<p>A line that is not flat means that the total and the steps do not match. Here, the steps end at 690, so a total of 1,000 must be wrong. Better: use a <strong>formula</strong> for the last amount.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": "A waterfall chart has Start 200 (a total), then +50 and -80. Where does the last column stop?",
             "options": ["170", "330", "120", "80"], "answer": 0, "explain": "200 + 50 = 250. Then 250 - 80 = 170."},
            {"type": "learn", "title": "A total in the middle",
             "html": "<p>Net sales are the sales after the refunds. In this list, <strong>Net sales</strong> is a subtotal in the middle. The chart shows it as one more increase, and that is wrong.</p>"
                     "<ol><li>Click <strong>Set as Total\u2026</strong> and set <strong>Net sales</strong> as a total.</li><li>Set <strong>Profit</strong> as a total too.</li></ol>",
             "image": img("waterfall-subtotal", "A waterfall chart with three whole columns: Sales 900, Net sales 800 and Profit 200. Refunds, Stock and Staff float between them"),
             "sheet": chart(["Item", "Amount"], sub, ["Waterfall chart of A1:B7", "Set as total: Sales"], widths=w),
             "after": "<p>Now the chart tells the story in two parts: from sales to net sales (<strong>800</strong>), and from net sales to profit (<strong>200</strong>).</p>",
             "remember": rem(12)},
            {"type": "fill", "ask": "A bank account starts at 300. You pay a bill of 120. You get 50. It ends at 230. Finish the plan for the waterfall chart.",
             "code": ["Start 300: set as [[total]]", "Bill: [[-120]]", "Money in: [[50]]", "End [[230]]: set as total"], "extra": ["120", "increase"],
             "explain": "Money that goes out needs a minus sign. The first and the last column are totals."},
            {"type": "code", "title": "Your turn: a week of buckets",
             "html": "<p>The shop counts its buckets on Monday and on Sunday. Make a <strong>waterfall chart</strong> that shows what happened in between. Set <strong>Monday</strong> and <strong>Sunday</strong> as totals. Give the chart the title <strong>Buckets in the shop</strong>.</p>",
             "sheet": chart(["Item", "Buckets"], buck, widths=w),
             "hint": "Select A1:B6 and click Waterfall. Use Set as Total two times. The title is in + Elements.",
             "checks": [ec("It is a waterfall chart of the 5 rows", kind="fall", n=5), ec("Monday and Sunday are totals, and the other columns are not", totals=["Monday", "Sunday"]), ec("The title is Buckets in the shop", title="Buckets in the shop")],
             "solution": ["Waterfall chart of A1:B6", "Set as total: Monday, Sunday", "The chart title is Buckets in the shop"]},
            {"type": "code", "title": "Find the mistake: everything goes up",
             "html": "<p>This chart shows the cash of one ice cream stall. The stall <strong>paid</strong> for milk and cones, but the chart goes up for them. The line before Closing cash is not flat. Fix the two cells in the list.</p>",
             "sheet": chart(["Item", "Cash"], stall, ["Waterfall chart of A1:B7", "Set as total: Opening cash, Closing cash", "The chart title is Cash at the stall"], widths={"A": 124, "B": 60}),
             "hint": "Money that goes out needs a minus sign: change B5 and B6.",
             "checks": [fix(chk("value", "B5", "Milk goes down by 70", "B5 should show -70. It shows {got}.", is_=-70)), fix(chk("value", "B6", "Cones go down by 30", "B6 should show -30. It shows {got}.", is_=-30)), ec("Opening cash and Closing cash are still totals", kind="fall", totals=["Opening cash", "Closing cash"], n=6)],
             "solution": ["B5: -70", "B6: -30"]},
            {"type": "code", "title": "Your turn: the whole season",
             "html": "<p>The list shows the profit for each month. August was a bad month. <strong>Spring</strong> is the total of April, May and June. <strong>Season</strong> is the total of everything.</p><ol><li>Make a <strong>waterfall chart</strong> of the list.</li><li>Set <strong>Spring</strong> and <strong>Season</strong> as totals.</li><li>Turn the <strong>legend</strong> off.</li><li>Give the chart the title <strong>Profit this season</strong>.</li></ol>",
             "sheet": chart(["Month", "Profit"], seas, widths=w),
             "hint": "Select A1:B8 and click Waterfall. The legend and the title are both in + Elements.",
             "checks": [ec("It is a waterfall chart of the 7 rows", kind="fall", n=7), ec("Spring and Season are totals, and the months are not", totals=["Spring", "Season"]), ec("The legend is off", legend=False), ec("The title is Profit this season", title="Profit this season")],
             "solution": ["Waterfall chart of A1:B8", "Set as total: Spring, Season", "The legend is off", "The chart title is Profit this season"]},
        ]}


def main():
    data = {"lessons": [histogram(), whisker(), waterfall()]}
    balance(data["lessons"])
    used = [(t["word"], t["say"]) for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(said) == sorted(REM[1:LAST_REM + 1]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-8.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-8.json", sum(len(x["steps"]) for x in data["lessons"]), "steps", sum(s["type"] == "code" for x in data["lessons"] for s in x["steps"]), "tasks")


if __name__ == "__main__":
    main()
