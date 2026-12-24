"""Builds content/excel-expert/section-8.json (Excel Expert, Section 8 Expert Charts). Run: python3 scripts/make_excel_expert_section8.py
Diagrams: section_8() in scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert. Engine: js/excel-expert-charts.js
(tests: node scripts/test_excel_expert_charts.js).

All data is original (Sandcastle Beach Shop in lessons 1 to 6, Treetop Trail in the project, both made up). The key word cards (T) and Remember sentences (REM) are as Mark approved them on 24 Dec 2026
(claude/excel-expert-section8-proposal.md): do not reword them. The numbers in the text are worked out here with Python, not copied from the engine.
Checked on 24 Dec 2026. Microsoft support: bin options, overflow (above) and underflow (that number or below), Scott's rule for Automatic, the box and whisker options, Set as total, connector
lines, the three legend entries. Microsoft 365 blog: what the brackets in a bin label mean; a connector line slopes when a total does not match. Other sites: a number on the edge goes in the
lower bin (Microsoft Q&A), the first bin starts at the smallest number (Microsoft community), Excel does not know the totals (mrexcel.com), 1.5 box lengths and where a whisker ends (excel.tv).
Funnel and sunburst: the menus, the versions, the rings and "one level looks like a doughnut" (Microsoft support); a funnel keeps the order of the rows, and a sunburst sorts itself and leaves out names that do not fit (sumproduct.com)."""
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
    "Funnel chart": ("Shows how many are left at each stage.", "4,000 visits, then 720 bookings"),
    "Stage": ("One step in a process.", "Paid"),
    "Sunburst chart": ("Shows groups inside groups, as rings.", "Cafe > Drinks > Cold drinks"),
    "Hierarchy": ("Data in levels, with small groups inside bigger ones.", "Area, type, item"),
    "Ring": ("One level of the data. The inside ring is the top level.", "Tickets and Cafe"),
    "Distribution": ("How a set of numbers is spread out.", "Most visits take 40 to 80 minutes"),
    "Part of a whole": ("How much each piece adds to the total.", "Tickets are 75% of the takings"),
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
LAST_REM = 24


def term(word):
    say, eg = T[word]
    return {"word": word, "say": say, "eg": eg}


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": 640, "height": 480}


def chart(heads, rows, start=None, widths=None, **kw):
    """A list with the five chart buttons. start: solution lines for the chart it starts with."""
    return sheet(table(heads, rows), len(heads) + 1, len(rows) + 2, adv=["expcharts"], open=list(table(heads, rows)), widths=widths or {}, bold=[f"{'ABCD'[c]}1" for c in range(len(heads))], **({"state": {"expchart": start}} if start else {}), **kw)


def plus(sh, cells, open_=(), rows=0, **kw):
    """More cells beside or under a list. open_: the cells to type in."""
    return sh | {"cells": sh["cells"] | cells, "open": sh["open"] + list(open_), "cols": max(sh["cols"], *("ABCDEFG".index(c[0]) + 1 for c in [*cells, *open_])), "rows": max(sh["rows"], rows)} | kw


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


FUNNEL_BOX = {"path": "Insert > Insert Waterfall, Funnel, Stock, Surface or Radar Chart > Funnel", "note": "You need Microsoft 365, or Excel 2021 or later. In Excel, point at a bar to see its number. The percentages are extra help on this page."}
ORDER_BOX = {"mouse": "Is each stage smaller than the one before it? Then <strong>Data &gt; Sort Largest to Smallest</strong> puts the stages in order. If not, move the rows yourself."}
SUN_BOX = {"path": "Insert > Insert Hierarchy Chart > Sunburst", "note": "<strong>Treemap</strong> is in the same menu. It shows the same kind of list as boxes inside boxes."}
RING_BOX = {"mouse": "Excel puts the biggest group first, from the top and clockwise. You cannot change this order. A name that has no room is left out, so point at the small parts to read them."}
VERSION_BOX = {"mouse": "You need Microsoft 365, or Excel 2021 or later, on Windows or on a Mac. Can you not find one of these charts in your browser? Open the file in the Excel app."}
COPY_BOX = {"mouse": "Select the results in the pivot table and copy them: <kbd>Ctrl</kbd> + <kbd>C</kbd> (Mac: <kbd>Command</kbd> + <kbd>C</kbd>). Click an empty cell, then use <strong>Home &gt; Paste &gt; Values</strong>.", "note": "The copy does not change when the pivot table changes. Copy the results again after a refresh."}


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


STAGE_W = {"A": 168, "B": 62}


def funnel():
    order = [["Opened the web shop", "1200"], ["Looked at a towel", "1000"], ["Put it in the basket", "400"], ["Typed an address", "320"], ["Paid", "280"]]
    v = [int(x[1]) for x in order]
    drop = [a - b for a, b in zip(v, v[1:])]
    assert drop == [200, 600, 80, 40] and max(drop) / 1000 == 0.6 and round(280 / 1200 * 100) == 23 and max(range(4), key=lambda k: drop[k] / v[k]) == 1
    mixed = [order[k] for k in (3, 0, 4, 2, 1)]
    left = plus(chart(["Stage", "People"], order, ["Funnel chart of A1:B6", "The chart title is From the web shop to a sale"], widths=STAGE_W | {"C": 56}), {"C1": "Left"} | {f"C{k}": f"=B{k - 1}-B{k}" for k in range(3, 7)}, bold=["A1", "B1", "C1"])
    colour = [["Blue towels", "90"], ["Green towels", "70"], ["Red towels", "50"], ["White towels", "20"]]
    surf = [["Asked about lessons", "150"], ["Tried a free lesson", "90"], ["Booked a course", "36"], ["Finished the course", "30"]]
    assert 30 / 150 == 0.2
    club = [["Got the email", "800"], ["Clicked the link", "120"], ["Opened the email", "300"], ["Joined the club", "60"]]
    app = [["Installed the app", "500"], ["Made an account", "420"], ["Saved an item", "180"], ["Bought an item", "150"]]
    assert [500 - 420, 420 - 180, 180 - 150] == [80, 240, 30]
    return {
        "id": "funnel-chart", "title": "Funnel",
        "summary": "Show how many people are left at each stage, and find the place where most of them stop.",
        "steps": [
            {"type": "learn", "title": "Where do the buyers go?",
             "html": "<p>Sandcastle Beach Shop sells towels on its website too. 1,200 people opened the web shop, but only 280 paid. Where did the others stop?</p><!--term--><!--term-->"
                     "<ol><li>Select <strong>A1:B6</strong> and click <strong>Funnel</strong>.</li><li>Click the bar for <strong>Paid</strong> to read its numbers.</li></ol>",
             "terms": [term("Funnel chart"), term("Stage")],
             "image": img("funnel-web-shop", "A funnel with five bars: 1,200 people opened the web shop, 1,000 looked at a towel, 400 put it in the basket, 320 typed an address and 280 paid"),
             "sheet": chart(["Stage", "People"], order, widths=STAGE_W),
             "excel": FUNNEL_BOX,
             "after": "<p>The first bar is the widest. Every bar after it is shorter, so the chart looks like a funnel. Only <strong>23%</strong> of the people paid.</p>",
             "cheat": [{"code": "Insert > Funnel", "say": "Show how many are left at each stage"}]},
            {"type": "quiz", "ask": "Which list is good for a funnel chart?",
             "options": ["People who asked for a job, had an interview and got the job", "The sales of five shops in one month", "The temperature at noon for a week", "Money in and money out for a week"], "answer": 0, "explain": "Asking, the interview and the job are stages. Everybody in the last stage was in the stages before it."},
            {"type": "learn", "title": "The order of the stages",
             "html": "<p>Somebody typed the stages in the wrong order. The chart is not a funnel now. It is hard to read!</p>"
                     "<ol><li>Look at the bars. They are in the same order as the rows.</li><li>Click <strong>B2</strong>. Then click <strong>Z\u2192A</strong> (Sort Z to A). It puts the largest number first.</li><li>Look at the chart again.</li></ol>",
             "image": img("funnel-order", "On the left, bars in the order of a mixed list: they jump in and out. On the right, the same bars from the first stage to the last look like a funnel"),
             "sheet": chart(["Stage", "People"], mixed, ["Funnel chart of A1:B6"], widths=STAGE_W, sort=True),
             "excel": ORDER_BOX,
             "after": "<p>Now the stages go from <strong>Opened the web shop</strong> to <strong>Paid</strong>. Sorting works here because each stage is smaller than the one before it.</p>",
             "remember": rem(13)},
            {"type": "quiz", "title": "Predict the result", "ask": "In your list, the rows are: Paid 50, Visited 400, Chose 120. You insert a funnel chart. Which bar is at the top?",
             "options": ["Paid, because it is in the first row", "Visited, because it is the biggest", "Chose, because it is in the middle", "Excel asks you which one"], "answer": 0, "explain": "The bars are in the same order as the rows. Put the rows in order first."},
            {"type": "learn", "title": "Find the biggest drop",
             "html": "<p>Column C shows how many people <strong>left</strong> before each stage. C3 is =B2-B3.</p>"
                     "<ol><li>Click the bars one by one and read the numbers.</li><li>Find the biggest number in column C.</li><li>The shop makes the basket button bigger. Change <strong>B4</strong> from 400 to <strong>700</strong>. What happens to the chart?</li></ol>",
             "image": img("funnel-biggest-drop", "A funnel with 1,200, 1,000, 400, 320 and 280 people. An arrow points at the step from 1,000 to 400, where 600 people leave"),
             "sheet": left,
             "after": "<p>At first, <strong>600</strong> people stopped before the basket. No other stage lost so many. With 700 in the basket, the biggest drop is before <strong>Typed an address</strong>: 380 people. That is the next place to improve.</p>",
             "remember": rem(14)},
            {"type": "quiz", "ask": "A funnel shows 500, 450, 200 and 180 people. What should the owner look at first?",
             "options": ["Why people stop between stage 2 and stage 3", "Why people stop between stage 1 and stage 2", "Why people stop between stage 3 and stage 4", "How to get more people in stage 1"], "answer": 0, "explain": "From 450 to 200 is a drop of 250. The other drops are 50 and 20."},
            {"type": "learn", "title": "When a funnel is the wrong chart",
             "html": "<p>This funnel shows towels in four colours. It looks fine, but it tells a story that is not true.</p>"
                     "<ol><li>Click the bar for <strong>Red towels</strong>. The page says how many \"fewer\" there are.</li><li>Ask yourself: were the red towels blue before? Of course not!</li></ol>",
             "image": img("funnel-not-a-process", "Two lists. Visited, Chose and Paid is a process, so a funnel is right. Blue, Green and Red are separate things, so a column chart is right"),
             "sheet": chart(["Towel", "Sold"], colour, ["Funnel chart of A1:B5", "The chart title is Towels sold"], widths={"A": 112, "B": 56}),
             "after": "<p>The colours are separate things. They are not stages. A <strong>column chart</strong> or a <strong>bar chart</strong> compares them better.</p>",
             "remember": rem(15)},
            {"type": "fill", "ask": "A beach club has a new sign-up page. Finish the plan for the funnel chart.",
             "code": ["First row: [[Opened]] the page", "Second row: [[Started]] the form", "Last row: [[Sent]] the form", "The biggest number is in the [[first]] row"], "extra": ["last", "Red"],
             "explain": "The stages go from the first to the last. Everybody opens the page, so that number is the biggest."},
            {"type": "code", "title": "Your turn: surf lessons",
             "html": "<p>The shop has a surf school. The list shows how many people are left at each stage. Make a <strong>funnel chart</strong> with the title <strong>From question to surfer</strong>.</p><p>Then work out in <strong>B7</strong> what part of the people who asked also finished the course. Use a formula: the last number divided by the first.</p>",
             "sheet": plus(chart(["Stage", "People"], surf, widths=STAGE_W), {"A7": "Finished, of all"}, ["B7"], 8, target=["B7"]),
             "hint": "Select A1:B5 for the chart. The title is in + Elements. The formula in B7 is =B5/B2.",
             "checks": [ec("It is a funnel chart of the 4 stages", kind="funnel", n=4, vals=[150, 90, 36, 30]), ec("The title is From question to surfer", title="From question to surfer"), fix(chk("value", "B7", "B7 works out 0.2, which is 20%", "B7 should be a formula that shows 0.2. It shows {got}.", is_=0.2, tol=0.001, formula=True))],
             "solution": ["Funnel chart of A1:B5", "The chart title is From question to surfer", "B7: =B5/B2"]},
            {"type": "code", "title": "Find the mistake: the bump in the middle",
             "html": "<p>The shop sent an email about its new club. The funnel has a bump: more people opened the email than clicked the link, but the chart shows them the other way round. Put the four stages in the right order.</p>",
             "sheet": chart(["Stage", "People"], club, ["Funnel chart of A1:B5", "The chart title is Our club email"], widths=STAGE_W, sort=True),
             "hint": "Click B2 and then Z\u2192A, so that the largest number comes first. You can also type the two rows again.",
             "checks": [ec("The stages go from Got the email to Joined the club", kind="funnel", groups=["Got the email", "Opened the email", "Clicked the link", "Joined the club"]), ec("Every stage has its own number: 800, 300, 120 and 60", vals=[800, 300, 120, 60])],
             "solution": ["Sort A2:B5 by B: Largest to Smallest"]},
            {"type": "code", "title": "Your turn: the shop's app",
             "html": "<p>The owner asks: \"Where do we lose the most people in our app?\" Make a <strong>funnel chart</strong> of the list. Then type in <strong>B7</strong> how many people stop at the <strong>biggest</strong> drop.</p>",
             "sheet": plus(chart(["Stage", "People"], app, widths=STAGE_W), {"A7": "Biggest drop"}, ["B7"], 8, target=["B7"]),
             "hint": "Click each bar and read how many fewer people there are. The biggest drop is before Saved an item.",
             "checks": [ec("It is a funnel chart of the 4 stages", kind="funnel", n=4, vals=[500, 420, 180, 150]), fix(chk("value", "B7", "B7 shows how many people stop at the biggest drop", "B7 should show the biggest drop. It shows {got}.", is_=240))],
             "solution": ["Funnel chart of A1:B5", "B7: =B3-B4"]},
        ]}


SALES = [["Beach", "Towels", "Big towel", "900"], ["", "", "Small towel", "500"], ["", "Toys", "Buckets", "400"], ["", "", "Spades", "200"], ["Food", "Ice cream", "Cones", "700"], ["", "", "Tubs", "300"], ["", "Drinks", "Water", "250"], ["", "", "Juice", "150"]]
SALES_W = {"A": 58, "B": 80, "C": 92, "D": 56}


def sums(rows, *path):
    """The total of the rows in a group. An empty cell means the same group as the row above."""
    up, total = [""] * (len(rows[0]) - 1), 0
    for row in rows:
        up = [c or u for c, u in zip(row[:-1], up)]
        if up[:len(path)] == list(path):
            total += int(row[-1])
    return total


def sunburst():
    beach, food, ice, all_ = sums(SALES, "Beach"), sums(SALES, "Food"), sums(SALES, "Food", "Ice cream"), sums(SALES)
    assert (beach, food, ice, all_) == (2000, 1400, 1000, 3400)
    heads = ["Area", "Type", "Item", "Sales"]
    one_level = [["Cones", "700"], ["Tubs", "300"], ["Water", "250"], ["Juice", "150"]]
    hire = [["Water", "Boards", "Surfboard", "480"], ["", "", "Paddleboard", "620"], ["", "Boats", "Kayak", "540"], ["", "", "Pedal boat", "360"], ["Sand", "Shade", "Umbrella", "450"], ["", "", "Tent", "250"], ["", "Seats", "Chair", "300"]]
    assert (sums(hire, "Water"), sums(hire, "Sand"), sums(hire, "Water", "Boards")) == (2000, 1000, 1100)
    kiosk = [["Drinks", "Water", "90"], ["Drinks", "Juice", "60"], ["Drink", "Cola", "50"], ["Snacks", "Crisps", "70"], ["Snacks", "Nuts", "30"]]
    toys = [["Toys", "Bucket", "40"], ["", "Spade", "35"], ["", "Ball", "25"], ["", "Cone", "80"], ["", "Tub", "45"], ["", "Lolly", "75"]]
    assert sums(toys, "Toys") == 300 and 40 + 35 + 25 == 100
    w3 = {"A": 80, "B": 72, "C": 56}
    return {
        "id": "sunburst-chart", "title": "Sunburst",
        "summary": "Show groups inside groups as rings, and set up the list so that Excel understands it.",
        "steps": [
            {"type": "learn", "title": "Groups inside groups",
             "html": "<p>The shop has two areas: Beach and Food. Each area has types, and each type has items. How can one chart show all three levels?</p><!--term--><!--term-->"
                     "<ol><li>Look at the list. The biggest groups are in column A. The items are in column C.</li><li>Select <strong>A1:D9</strong> and click <strong>Sunburst</strong>.</li><li>Click <strong>Beach</strong> in the middle of the chart.</li></ol>",
             "terms": [term("Sunburst chart"), term("Hierarchy")],
             "image": img("sunburst-from-list", "A list with the columns Area, Type, Item and Sales. Arrows show that Area makes the inside ring, Type the middle ring and Item the outside ring"),
             "sheet": chart(heads, SALES, widths=SALES_W),
             "excel": SUN_BOX,
             "after": f"<p>Beach sells for <strong>{beach:,}</strong> and Food for <strong>{food:,}</strong>. You did not type these totals. The chart adds up the items for you.</p>",
             "cheat": [{"code": "Insert > Sunburst", "say": "Show groups inside groups as rings"}],
             "remember": rem(16)},
            {"type": "quiz", "ask": "A list has the columns City, Country, Continent and People. You want a sunburst chart. What is the right order of the columns?",
             "options": ["Continent, Country, City, People", "City, Country, Continent, People", "People, Continent, Country, City", "Country, Continent, City, People"], "answer": 0, "explain": "The biggest group comes first and the smallest one is last. The numbers go on the right."},
            {"type": "learn", "title": "Read the rings",
             "html": "<p>Start in the middle and go out. Each step takes you from a big group to a smaller one.</p><!--term-->"
                     "<ol><li>Click <strong>Food</strong>. Then click <strong>Ice cream</strong>, and then <strong>Cones</strong>.</li><li>Look at the colours. All the parts of one area have the same colour.</li><li>Change <strong>D6</strong> from 700 to <strong>2000</strong>. Which area is first now?</li></ol>",
             "terms": [term("Ring")],
             "image": img("sunburst-rings", "A sunburst with three rings. Inside: Beach and Food. Middle: Towels, Toys, Ice cream and Drinks. Outside: the items"),
             "sheet": chart(heads, SALES, ["Sunburst chart of A1:D9"], widths=SALES_W),
             "excel": RING_BOX,
             "after": f"<p>Ice cream was <strong>{ice:,}</strong> of the {food:,} for Food. With 2,000 cones, Food is bigger than Beach. So Food moves to the first place, at the top right.</p>",
             "remember": rem(17)},
            {"type": "learn", "title": "The empty cells",
             "html": "<p>The list has empty cells. Are they a mistake? No! Excel reads them for you.</p>"
                     "<ol><li>Type <strong>Beach</strong> in <strong>A4</strong>. The chart does not change.</li><li>Now type <strong>Food</strong> in <strong>A4</strong>. Look at the chart. The toys are Food now!</li><li>Click <strong>Undo</strong> to bring Beach back.</li></ol>",
             "image": img("sunburst-empty-cells", "The word Beach is in the first row. Grey arrows show that the three empty cells under it mean Beach too. Food starts a new group"),
             "sheet": plus(chart(heads, SALES, ["Sunburst chart of A1:D9"], widths=SALES_W), {}, ["A4"]),
             "after": "<p>Excel uses the last name above an empty cell. One wrong name can move many rows, so check the first row of every group.</p>",
             "remember": rem(18)},
            {"type": "quiz", "title": "Predict the result", "ask": "Column A holds: Fruit, (empty), (empty), Bread, (empty). Column B holds five items. How many items are in the group Fruit?",
             "options": ["3", "1", "5", "2"], "answer": 0, "explain": "The two empty cells under Fruit mean Fruit too. The next group starts at Bread."},
            {"type": "learn", "title": "Only one level",
             "html": "<p>This list has only items. There are no groups.</p><ol><li>Select <strong>A1:B5</strong> and click <strong>Sunburst</strong>.</li><li>How many rings do you see?</li></ol>",
             "image": img("sunburst-one-level", "On the left, a sunburst with one level is one ring, like a doughnut chart. On the right, a bar chart of the same numbers is easier to compare"),
             "sheet": chart(["Item", "Sales"], one_level, widths={"A": 76, "B": 60}),
             "after": "<p>There is only one ring. It works, but it does not tell you more than a doughnut chart. A <strong>bar chart</strong> makes it easier to compare the items.</p>",
             "remember": rem(19)},
            {"type": "fill", "ask": "A library wants a sunburst chart of its books. Finish the headings, from left to right.",
             "code": ["Column A: [[Floor]]", "Column B: [[Shelf]]", "Column C: [[Book]]", "Column D: [[Loans]]"], "extra": ["Total", "Page"],
             "explain": "A floor has many shelves, and a shelf has many books. The number of loans goes on the right."},
            {"type": "code", "title": "Your turn: things to hire",
             "html": "<p>The shop hires out things for the water and the sand. Make a <strong>sunburst chart</strong> of the list. Give it the title <strong>What people hire</strong>.</p><p>Then click the chart to find the total for <strong>Boards</strong>. Type it in <strong>D10</strong>.</p>",
             "sheet": plus(chart(["Place", "Type", "Item", "Takings"], hire, widths={"A": 58, "B": 66, "C": 106, "D": 72}), {"C10": "Boards"}, ["D10"], 11, target=["D10"]),
             "hint": "Select A1:D8, not row 10. Boards is in the middle ring.",
             "checks": [ec("It is a sunburst chart with 3 rings and 7 items", kind="sun", n=7, levels=3), ec("Water is 2,000 and Sand is 1,000", sizes={"Water": 2000, "Sand": 1000}), ec("The title is What people hire", title="What people hire"), fix(chk("value", "D10", "D10 shows the total for Boards", "D10 should show the total for Boards. It shows {got}.", is_=1100))],
             "solution": ["Sunburst chart of A1:D8", "The chart title is What people hire", "D10: 1100"]},
            {"type": "code", "title": "Find the mistake: one group too many",
             "html": "<p>The kiosk sells drinks and snacks. That is <strong>two</strong> groups, but the chart has <strong>three</strong>. Find the cell with the mistake and correct it. Then give the chart the title <strong>Sold at the kiosk</strong>.</p>",
             "sheet": chart(["Group", "Item", "Sold"], kiosk, ["Sunburst chart of A1:C6"], widths=w3),
             "hint": "Read column A slowly. One name has a letter missing.",
             "checks": [ec("The chart has two groups: Drinks and Snacks", kind="sun", groups=["Drinks", "Snacks"]), ec("Drinks is 200 and Snacks is 100", sizes={"Drinks": 200, "Snacks": 100}), ec("The title is Sold at the kiosk", title="Sold at the kiosk")],
             "solution": ["A4: Drinks", "The chart title is Sold at the kiosk"]},
            {"type": "code", "title": "Find the mistake: a cone is not a toy",
             "html": "<p>In this chart, everything is in the group <strong>Toys</strong>. But the last three items are ice cream! One name is missing in column A. Type <strong>Ice cream</strong> in the right cell.</p>",
             "sheet": plus(chart(["Group", "Item", "Sold"], toys, ["Sunburst chart of A1:C7", "The chart title is Toys and ice cream"], widths=w3), {}, ["A3", "A4", "A5", "A6", "A7"]),
             "hint": "The first ice cream item is Cone, in row 5. An empty cell means \"the same group as the row above\".",
             "checks": [ec("The chart has two groups: Ice cream and Toys", kind="sun", n=6, groups=["Ice cream", "Toys"]), ec("Ice cream is 200 and Toys is 100", sizes={"Ice cream": 200, "Toys": 100})],
             "solution": ["A5: Ice cream"]},
        ]}


KINDS = "Histogram, Box and Whisker, Waterfall, Funnel, Sunburst, Column"


def asks(rows):
    """A list of questions with a drop-down list of charts beside each one."""
    n = len(rows) + 1
    return sheet({"A1": "Question", "B1": "Chart"} | {f"A{k}": q for k, (q, _) in enumerate(rows, 2)}, 2, n, adv=["expcharts"], open=[f"B{k}" for k in range(2, n + 1)], target=[f"B{k}" for k in range(2, n + 1)], widths={"A": 170, "B": 134}, bold=["A1", "B1"], fmt={f"A{k}": {"wr": True} for k in range(2, n + 1)},
                 dv=[{"range": f"B2:B{n}", "type": "list", "source": KINDS}])


def right(rows, why):
    return [fix(chk("text", f"B{k}", f"B{k} has the best chart for question {k - 1}", f"B{k} has {{got}}. {w}", is_=a)) for k, ((_, a), w) in enumerate(zip(rows, why), 2)]


def choosing():
    pasted = [["Towels", "1400"], ["Ice cream", "1000"], ["Toys", "600"], ["Drinks", "400"], ["Grand Total", "3400"]]
    assert 1400 + 1000 + 600 + 400 == 3400
    shop_asks = [("How long do people queue?", "Histogram"), ("Which stall is steadier?", "Box and Whisker"), ("Why did the cash go down?", "Waterfall"), ("Where do sign-ups stop?", "Funnel"), ("Sales by area and item?", "Sunburst"), ("Which town sells most?", "Column")]
    why = ["Count the times in ranges.", "Compare how spread out two lists are.", "Show the money in and out, step by step.", "Sign-ups go through stages.", "Items are inside areas.", "The towns are separate things, so use a simple chart."]
    stay = [12, 25, 8, 31, 17, 22, 14, 45, 19, 27, 11, 23, 16, 36, 21, 9]
    till = [["Morning cash", "100"], ["Sales", "540"], ["Refunds", "-40"], ["To the bank", "-450"], ["Evening cash", "150"]]
    assert 100 + 540 - 40 - 450 == 150
    return {
        "id": "choosing-an-expert-chart", "title": "Choosing an Expert Chart",
        "summary": "Start with the question, choose the chart that answers it, and know when a simple chart is better.",
        "steps": [
            {"type": "learn", "title": "What do you want to know?",
             "html": "<p>You know five new charts. Which one do you need? The question tells you.</p><!--term--><!--term-->"
                     "<ul><li><strong>How are the numbers spread out?</strong> Histogram.</li><li><strong>Is one group more spread out than another?</strong> Box and Whisker.</li><li><strong>How did the total change, step by step?</strong> Waterfall.</li><li><strong>How many are left at each stage?</strong> Funnel.</li><li><strong>What is inside each group?</strong> Sunburst.</li></ul>",
             "terms": [term("Distribution"), term("Part of a whole")],
             "image": img("choose-by-question", "Five questions with a small chart beside each one: spread, histogram. Compare spread, box and whisker. Change, waterfall. Stages, funnel. Groups in groups, sunburst"),
             "excel": VERSION_BOX,
             "after": "<p>A histogram and a box and whisker chart show a <strong>distribution</strong>. A sunburst shows <strong>parts of a whole</strong>.</p>",
             "remember": rem(20)},
            {"type": "quiz", "ask": "The owner asks: \"Do small orders or big orders come in more often?\" You have a list of 300 orders. Which chart do you use?",
             "options": ["Histogram", "Funnel", "Sunburst", "Waterfall"], "answer": 0, "explain": "A histogram counts how many orders are in each range, such as 0 to 10 and 10 to 20."},
            {"type": "quiz", "ask": "A report must show the takings by country, then by city, then by shop. Which chart shows all three levels?",
             "options": ["Sunburst", "Histogram", "Box and Whisker", "Funnel"], "answer": 0, "explain": "Shops are inside cities, and cities are inside countries. Each level gets its own ring."},
            {"type": "quiz", "ask": "Two buses take the same time on average. You want to know which one is late more often by a lot. Which chart helps?",
             "options": ["Box and Whisker", "Sunburst", "Waterfall", "Funnel"], "answer": 0, "explain": "The boxes, the whiskers and the dots show how spread out the times of each bus are."},
            {"type": "learn", "title": "From a pivot table to an expert chart",
             "html": "<p>These numbers come from a pivot table. Somebody copied the results and pasted them as values. Now they are ordinary cells, so every chart works.</p>"
                     "<ol><li>Select <strong>A1:B6</strong> and click <strong>Waterfall</strong>.</li><li>Set <strong>Grand Total</strong> as a total.</li></ol>",
             "image": img("copy-pivot-results", "Three steps: a pivot table, then Copy and Paste Values into ordinary cells, then a waterfall chart of those cells"),
             "sheet": chart(["Type", "Sales"], pasted, widths={"A": 98, "B": 60}),
             "excel": COPY_BOX,
             "after": "<p>The chart builds the total from its four parts: 1,400, then 2,400, 3,000 and <strong>3,400</strong>.</p>",
             "cheat": [{"code": "Home > Paste > Values", "say": "Turn pivot table results into ordinary cells"}],
             "remember": rem(21)},
            {"type": "quiz", "ask": "You click in a pivot table and want a sunburst chart of its results. What do you do first?",
             "options": ["Copy the results and paste them as values", "Refresh the pivot table", "Add a slicer", "Group the dates by Months"], "answer": 0, "explain": "The five charts in this section need ordinary cells."},
            {"type": "learn", "title": "Do you need an expert chart?",
             "html": "<p>A special chart is not always a better chart. Many readers have never seen a box and whisker chart. Everybody can read a column chart.</p>"
                     "<ul><li>To compare separate things, use a <strong>column</strong> or <strong>bar</strong> chart.</li><li>To show a change over time, use a <strong>line</strong> chart.</li><li>To show two kinds of numbers, such as visitors and temperature, use a <strong>combination chart</strong> with a <strong>secondary axis</strong>. The Microsoft exam asks for this too. See <a href=\"../excel-advanced/combination-charts-and-secondary-axis.html\">Combination Chart with a Secondary Axis</a> in Excel Advanced.</li></ul>",
             "image": img("simple-chart-first", "The question: which stall sold the most? On the left, a box and whisker chart needs an explanation. On the right, a column chart answers at once"),
             "remember": rem(22)},
            {"type": "fill", "ask": "Match each question with its chart.",
             "code": ["How many paid after they visited? [[Funnel]]", "How did 900 become 650? [[Waterfall]]", "How many people are 20 to 30 years old? [[Histogram]]", "Which of three shops sold the most? [[Column]]"], "extra": ["Sunburst", "Line"],
             "explain": "Stages need a funnel, steps to a new total need a waterfall and ranges need a histogram. Separate shops need only a column chart."},
            {"type": "code", "title": "Your turn: six questions",
             "html": "<p>The owner of Sandcastle Beach Shop has six questions. Choose the best chart for each one from the list in column B. Use each chart <strong>once</strong>.</p>",
             "sheet": asks(shop_asks),
             "hint": "Look for the important words: how long, steadier, go down, stop, area and item. The last question needs a simple chart.",
             "checks": right(shop_asks, why),
             "solution": [f"B{k}: {a}" for k, (_, a) in enumerate(shop_asks, 2)]},
            {"type": "code", "title": "Your turn: you choose",
             "html": "<p>The owner asks: \"<strong>How long do most customers stay in the shop?</strong>\" The list shows the minutes for 16 customers. Choose the chart that counts them in ranges, and make it. Then give it a title of your own.</p>",
             "sheet": chart(["Minutes"], one(stay), widths={"A": 76}),
             "hint": "The question is about the spread of one list. Lesson 1 has the right chart. The title is in + Elements.",
             "checks": [ec("The chart counts the 16 numbers in ranges", kind="hist", n=16), ec("The chart has a title of your own", title=True)],
             "solution": ["Histogram of A1:A17", "The chart title is How long customers stay"]},
            {"type": "code", "title": "Find the mistake: the wrong chart",
             "html": "<p>The question is: \"<strong>How did the cash in the till change today?</strong>\" Somebody made a funnel chart, but these rows are not stages. Make the right chart in its place, and set the <strong>two</strong> totals.</p>",
             "sheet": chart(["Item", "Cash"], till, ["Funnel chart of A1:B6", "The chart title is Cash today"], widths={"A": 108, "B": 56}),
             "hint": "Money goes in and out, step by step, so use a waterfall chart. Morning cash and Evening cash are totals.",
             "checks": [ec("It is a waterfall chart of the 5 rows", kind="fall", n=5), ec("Morning cash and Evening cash are totals", totals=["Morning cash", "Evening cash"])],
             "solution": ["Waterfall chart of A1:B6", "Set as total: Morning cash, Evening cash"]},
        ]}


# ---------- The project ----------
WEEKDAY, WEEKEND = [38, 42, 45, 47, 50, 52, 54, 57, 60, 62, 65], [48, 55, 58, 62, 66, 71, 74, 78, 82, 88, 132]
VISITS = [["Weekday", str(v)] for v in WEEKDAY] + [["Weekend", str(v)] for v in WEEKEND]
MONEY = [["Opening balance", "5000"], ["Tickets", "18400"], ["Cafe", "6200"], ["Staff", "-12500"], ["Repairs", "-4300"], ["Insurance", "-2800"], ["Closing balance", "10000"]]
BOOKING = [["Visited the website", "4000"], ["Opened the booking page", "1800"], ["Chose a time", "1200"], ["Typed their details", "900"], ["Paid", "720"]]
TAKINGS = [["Tickets", "Day", "Adult day", "7200"], ["", "", "Child day", "5600"], ["", "Night", "Adult night", "3600"], ["", "", "Child night", "2000"], ["Cafe", "Food", "Hot food", "2400"], ["", "", "Cakes", "1300"], ["", "Drinks", "Hot drinks", "1500"], ["", "", "Cold drinks", "1000"]]
TRAIL_ASKS = [("How old are our visitors?", "Histogram"), ("Which guide's walks vary more?", "Box and Whisker"), ("How did member numbers change?", "Waterfall"), ("Which month was the busiest?", "Column")]
TRAIL_WHY = ["Count the ages in ranges.", "Compare how spread out the times of the guides are.", "Members join and leave, so show each step.", "The months are separate things, so a simple chart is enough."]
FINDINGS = [("Visit times", "Half of the visits take 40 to 60 minutes."), ("Visits by day", "Weekend visits are longer and more spread out."), ("Season money", "The balance doubled, but staff cost the most."), ("Online booking", "Most people stop before the booking page."), ("Takings", "Tickets bring in 75% of the takings.")]
TITLES = {"hist": "Half of the visits take 40 to 60 minutes", "box": "Weekend visits are longer", "fall": "From 5,000 to 10,000 in one season", "funnel": "18% of the website visitors pay", "sun": "Tickets bring in most of the money"}
TRAIL_W = {"A": 80, "B": 74, "C": 14, "D": 136, "E": 56}


def trail():
    hb = bins(WEEKDAY + WEEKEND, 40, 20, 100)
    wd, we = box(WEEKDAY), box(WEEKEND)
    assert hb == [1, 11, 7, 2, 1] and hb[1] * 2 == 22
    assert (wd["q1"], wd["med"], wd["q3"], wd["mean"], wd["out"]) == (45, 52, 60, 52, []) and (we["q1"], we["med"], we["q3"], we["mean"], we["out"]) == (58, 71, 82, 74, [132])
    assert statistics.quantiles(sorted(WEEKEND), n=4, method="inclusive") == [60, 71, 80]
    m = [int(x[1]) for x in MONEY]
    assert sum(m[:6]) == m[6] == 10000 and sum(m[:3]) == 29600
    b = [int(x[1]) for x in BOOKING]
    assert [p - q for p, q in zip(b, b[1:])] == [2200, 600, 300, 180] and b[4] / b[0] == 0.18
    assert (sums(TAKINGS, "Tickets"), sums(TAKINGS, "Cafe"), sums(TAKINGS)) == (m[1], m[2], 24600) and round(18400 / 24600 * 100) == 75
    visits, money = (lambda *lines: chart(["Day", "Minutes"], VISITS, list(lines) or None, widths={"A": 80, "B": 74})), {"A": 134, "B": 76}
    bx, fl = "Box and Whisker chart of A1:B23", "Waterfall chart of A1:B8"
    sizes = {"Tickets": 18400, "Cafe": 6200, "Tickets > Day": 12800, "Cafe > Drinks": 2500}
    report = plus(chart(["Area", "Type", "Item", "Takings"], TAKINGS, ["Sunburst chart of A1:D9"], widths={"A": 124, "B": 62, "C": 92, "D": 76}), {"A11": "Chart", "B11": "What to notice"} | {f"A{k}": n for k, (n, _) in enumerate(FINDINGS, 12)}, [f"B{k}" for k in range(12, 17)], 17, target=[f"B{k}" for k in range(12, 17)],
                  bold=["A1", "B1", "C1", "D1", "A11", "B11"], fmt={f"B{k}": {"mg": f"B{k}:D{k}", "wr": True} for k in range(12, 17)} | {"B11": {"mg": "B11:D11"}})
    return {
        "id": "treetop-trail", "title": "Quiz and Project: Treetop Trail",
        "summary": "Check the whole section with a quiz, then make five charts for the end-of-season report of a walk in the trees.",
        "steps": [
            {"type": "learn", "title": "Section 8 in a nutshell",
             "html": "<ul><li>A <strong>histogram</strong> counts numbers in ranges.</li><li>A <strong>box and whisker</strong> chart shows the middle, the spread and the unusual numbers.</li><li>A <strong>waterfall</strong> chart goes from one total to the next, step by step.</li><li>A <strong>funnel</strong> chart shows how many are left at each stage.</li><li>A <strong>sunburst</strong> chart shows groups inside groups.</li></ul><p>A good chart also needs good words. \"Chart Title\" tells the reader nothing.</p>",
             "image": img("chart-title-and-finding", "Two funnel charts. The first has the title Chart Title. The second says 18% of the website visitors pay, with one sentence under it"),
             "remember": rem(23)},
            {"type": "quiz", "ask": "A histogram has the bins (20, 30] and (30, 40]. In which bin is the number 30?",
             "options": ["(20, 30]", "(30, 40]", "In both bins", "In no bin"], "answer": 0, "explain": "The square bracket means \"this number too\". A number on the edge goes in the lower bin."},
            {"type": "quiz", "ask": "In a box and whisker chart, the x is far above the line in the box. What does that tell you?",
             "options": ["A few very big numbers pull the mean up", "Most of the numbers are above the box", "The list has an even number of rows", "The chart uses Inclusive median"], "answer": 0, "explain": "The x is the mean and the line is the median. Very big numbers move the mean much more."},
            {"type": "quiz", "title": "Predict the result", "ask": "A waterfall chart has Start 50, then +30, -20 and End 60. You set only Start as a total. Where does the last column stop?",
             "options": ["120", "60", "110", "0"], "answer": 0, "explain": "After -20, the chart is at 60. End is not a total, so Excel adds 60 on top: 120."},
            {"type": "quiz", "ask": "In the list for a sunburst chart, a cell in column A is empty. What does Excel do with that row?",
             "options": ["It uses the group of the row above", "It leaves the row out", "It makes a group with no name", "It shows an error"], "answer": 0, "explain": "An empty cell means the same group as the row above."},
            {"type": "quiz", "ask": "You have a chart of the bookings. Which sentence under the chart helps the manager most?",
             "options": ["\"More than half of the people leave before the booking page.\"", "\"This is a funnel chart with five blue bars.\"", "\"The data comes from column B.\"", "\"See the chart above.\""], "answer": 0, "explain": "It tells the reader what to notice. The other sentences only describe the picture.",
             "remember": rem(24)},
            {"type": "code", "title": "Project, part 1: how long are the visits?",
             "html": "<p><strong>Treetop Trail</strong> is a walk high in the trees, with a cafe. The manager wants five charts for the end-of-season report.</p><p>First question: \"How long do most visits take?\" The list holds 22 visits in minutes.</p><ol><li>Make a <strong>histogram</strong> of the minutes.</li><li>Use a bin width of <strong>20</strong>, an underflow bin of <strong>40</strong> and an overflow bin of <strong>100</strong>.</li><li>Give the chart a title that says what it shows.</li></ol>",
             "sheet": visits(),
             "hint": "Select B1:B23, without column A. The bins are in Format Axis, and the title is in + Elements.",
             "checks": [ec("It is a histogram of all 22 visits", kind="hist", n=22), ec("The bins are 20 wide, with an underflow bin of 40 and an overflow bin of 100", bins={"width": 20, "under": 40, "over": 100}), ec("The columns show 1, 11, 7, 2, 1", counts=hb), ec("The chart has a title of its own", title=True)],
             "solution": ["Histogram of B1:B23", "Bins: width 20, underflow 40, overflow 100", "The chart title is " + TITLES["hist"]]},
            {"type": "code", "title": "Project, part 2: weekday or weekend?",
             "html": "<p>The tallest column is 40 to 60 minutes. But are weekend visits different?</p><ol><li>Make a <strong>box and whisker chart</strong> that compares Weekday and Weekend.</li><li>Click the two boxes. Type the <strong>medians</strong> in <strong>E1</strong> and <strong>E2</strong>.</li><li>Give the chart a title that says what it shows.</li></ol>",
             "sheet": plus(visits(), {"D1": "Weekday median", "D2": "Weekend median"}, ["E1", "E2"], widths=TRAIL_W, target=["E1", "E2"]),
             "hint": "Select A1:B23, with both columns. Click a box to read its median under the sheet.",
             "checks": [ec("The chart has one box for Weekday and one for Weekend", kind="box", n=22, groups=["Weekday", "Weekend"], quart="exc"), fix(chk("value", "E1", "E1 shows the weekday median", "E1 should show the weekday median. It shows {got}.", is_=52)), fix(chk("value", "E2", "E2 shows the weekend median", "E2 should show the weekend median. It shows {got}.", is_=71)), ec("The chart has a title of its own", title=True)],
             "solution": [bx, "E1: 52", "E2: 71", "The chart title is " + TITLES["box"]]},
            {"type": "code", "title": "Project, part 3: the unusual visit",
             "html": "<p>One visit was very long, but this chart hides it.</p><ol><li>Show the <strong>outlier points</strong> and the <strong>mean markers</strong>.</li><li>Type the length of the unusual visit in <strong>E1</strong>.</li><li>Type the <strong>mean</strong> of the weekend in <strong>E2</strong>. It is higher than the median, 71. Do you see why?</li></ol>",
             "sheet": plus(visits(bx, "Outlier points: off", "Mean markers: off", "The chart title is " + TITLES["box"]), {"D1": "Unusual visit", "D2": "Weekend mean"}, ["E1", "E2"], widths=TRAIL_W, target=["E1", "E2"]),
             "hint": "Use Format Data Series. Then click the weekend box to read its outlier and its mean.",
             "checks": [ec("The chart shows the outlier", kind="box", outliers=[132]), ec("The mean markers are on", show={"mean": True}), fix(chk("value", "E1", "E1 shows the length of the unusual visit", "E1 should show the outlier. It shows {got}.", is_=132)), fix(chk("value", "E2", "E2 shows the weekend mean", "E2 should show the weekend mean. It shows {got}.", is_=74))],
             "solution": ["Outlier points: on", "Mean markers: on", "E1: 132", "E2: 74"]},
            {"type": "code", "title": "Project, part 4: the money",
             "html": "<p>The visit of 132 minutes was real: a family had lunch in the cafe. Now the money. Treetop Trail started the season with 5,000 and ended it with 10,000.</p><p>Make a <strong>waterfall chart</strong> that shows how the balance changed. Do not set the totals yet.</p>",
             "sheet": chart(["Item", "Amount"], MONEY, widths=money),
             "hint": "Select A1:B8 and click Waterfall.",
             "checks": [ec("It is a waterfall chart of the 7 rows", kind="fall", n=7)],
             "solution": [fl]},
            {"type": "code", "title": "Project, part 5: the first and last columns",
             "html": "<p>The last column goes up to 20,000. That is wrong!</p><ol><li>Set <strong>Opening balance</strong> and <strong>Closing balance</strong> as totals.</li><li>Give the chart a title that says what it shows.</li></ol>",
             "sheet": chart(["Item", "Amount"], MONEY, [fl], widths=money),
             "hint": "Use Set as Total two times, one time for each column.",
             "checks": [ec("Opening balance and Closing balance are totals, and the other columns are not", kind="fall", n=7, totals=["Opening balance", "Closing balance"]), ec("The chart has a title of its own", title=True)],
             "solution": ["Set as total: Opening balance, Closing balance", "The chart title is " + TITLES["fall"]]},
            {"type": "code", "title": "Project, part 6: where do people stop booking?",
             "html": "<p>The balance goes up to 29,600 and then down to 10,000. More bookings would help. Where do most people stop?</p><ol><li>Make a <strong>funnel chart</strong> of the five stages. Give it a title that says what it shows.</li><li>In <strong>B8</strong>, work out how many people leave at the biggest drop.</li><li>In <strong>B9</strong>, use a formula to work out what part of the website visitors pay.</li></ol>",
             "sheet": plus(chart(["Stage", "People"], BOOKING, widths={"A": 194, "B": 64}), {"A8": "Biggest drop", "A9": "Paid, of all visitors"}, ["B8", "B9"], 9, target=["B8", "B9"]),
             "hint": "Select A1:B6 for the chart. The biggest drop is after the first stage: =B2-B3. The part that pays is =B6/B2.",
             "checks": [ec("It is a funnel chart of the 5 stages", kind="funnel", n=5, vals=b), ec("The chart has a title of its own", title=True), fix(chk("value", "B8", "B8 shows how many people leave at the biggest drop", "B8 should show the biggest drop. It shows {got}.", is_=2200)), fix(chk("value", "B9", "B9 has a formula for the part of the visitors who pay", "B9 should be a formula that shows 0.18. It shows {got}.", is_=0.18, tol=0.001, formula=True))],
             "solution": ["Funnel chart of A1:B6", "The chart title is " + TITLES["funnel"], "B8: =B2-B3", "B9: =B6/B2"]},
            {"type": "code", "title": "Project, part 7: inside the takings",
             "html": "<p>Where do the takings come from? Make a <strong>sunburst chart</strong> that shows the area, the type and the item.</p><p>Click <strong>Tickets</strong> and <strong>Cafe</strong> in the chart. Compare them with the waterfall chart: 18,400 and 6,200.</p>",
             "sheet": chart(["Area", "Type", "Item", "Takings"], TAKINGS, widths={"A": 66, "B": 62, "C": 92, "D": 76}),
             "hint": "Select all four columns, A1:D9. The empty cells are not a mistake.",
             "checks": [ec("It is a sunburst chart with 3 rings and 8 items", kind="sun", n=8, levels=3), ec("Tickets is 18,400 and Cafe is 6,200", sizes=sizes)],
             "solution": ["Sunburst chart of A1:D9"]},
            {"type": "code", "title": "Project, part 8: next year's questions",
             "html": "<p>The manager has four new questions for next year. Choose the best chart for each one from the list in column B.</p>",
             "sheet": asks(TRAIL_ASKS),
             "hint": "Ages go in ranges. Two guides can have different spreads. Members join and leave. Months are separate things.",
             "checks": right(TRAIL_ASKS, TRAIL_WHY),
             "solution": [f"B{k}: {a}" for k, (_, a) in enumerate(TRAIL_ASKS, 2)]},
            {"type": "code", "title": "Project, part 9: finish the report",
             "html": "<p>Four of your charts have a title now. Finish the report.</p><ol><li>Give the sunburst chart a title that says what it shows.</li><li>Under the list, write <strong>one sentence</strong> for each of the five charts, in <strong>B12</strong> to <strong>B16</strong>. What should the manager notice?</li></ol><p>The page checks only that every cell is filled. Read your sentences again: does each one tell the manager something useful?</p>",
             "sheet": report,
             "hint": "Use the numbers from parts 1 to 7. For example: Half of the visits take 40 to 60 minutes.",
             "checks": [ec("The sunburst chart has a title of its own", kind="sun", title=True), *[chk("text", f"B{k}", f"B{k} has a sentence about: {n}", f"B{k} is empty. Write one sentence about: {n}.", has="") for k, (n, _) in enumerate(FINDINGS, 12)]],
             "solution": ["The chart title is " + TITLES["sun"], *[f"B{k}: {t}" for k, (_, t) in enumerate(FINDINGS, 12)]]},
        ]}


def main():
    data = {"lessons": [histogram(), whisker(), waterfall(), funnel(), sunburst(), choosing(), trail()]}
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
