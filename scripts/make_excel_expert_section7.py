"""Builds content/excel-expert/section-7.json (Excel Expert, Section 7 Expert Pivot Tables). Run: python3 scripts/make_excel_expert_section7.py
Diagrams: section_7() in scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert. Engine: js/excel-pivot.js, js/excel-pivot-plus.js
and js/excel-pivot-dash.js (tests: node scripts/test_excel_pivot_plus.js and node scripts/test_excel_pivot_dash.js). Notes: scripts/make_excel_expert_notes7.py. Practice files: scripts/make_excel_expert_practice.py 7.

All data is original (Odd Socks, a made-up online sock shop). The key word cards (T) and Remember sentences (REM) are as Mark approved them on 24 Dec 2026
(claude/excel-expert-section7-proposal.md): do not reword them. Every number in the text is worked out here from the lists, not copied from the engine.
The project is Moonlight Mini Golf (GOLF, made up). Its answers are asserted in project().
Checked on 24 Dec 2026. Microsoft support: the Grouping box, Show Values As, the same field twice, calculated fields work with totals, no cell references, quotes round names of more than one
word. Other sites: two months in one row and text in the date column (helpdeskgeek.com, wps.com), pivot tables that share groups (mrexcel.com, Microsoft community), "PivotTable field name already exists" (exceldemy.com).
Lessons 4 to 6: Microsoft support (slicer steps, Report Connections, timelines); a deleted slicer leaves its filter on (mrexcel.com, podcast 1915); a Show Details sheet is not connected to the list or the
pivot table (exceljet.net); field buttons are printed with the chart (introtopivot.weebly.com, Excel 2016)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import balance  # noqa: E402
from make_excel_advanced_section2 import table  # noqa: E402
from make_excel_advanced_section7 import pivot, pc, fields, pcell  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "Group": ("Puts many dates or numbers into a few bigger rows.", "24 dates become 6 months"),
    "By": ("The size of each group.", "Months, Quarters, Years, or 5"),
    "Starting at": ("The first date or number in the groups.", "1"),
    "Ending at": ("The last date or number in the groups.", "20"),
    "Ungroup": ("Shows the separate dates or numbers again.", "Right-click > Ungroup"),
    "Summarize Values By": ("Picks the calculation.", "Sum, Count, Average, Max, Min"),
    "Show Values As": ("Shows the same answer in another way, such as a percentage.", "250 of 1,000 shows as 25%"),
    "% of Grand Total": ("Each number as a part of the whole table.", "25%"),
    "Running total": ("Adds each row to the rows above it.", "100, 250, 450"),
    "Difference From": ("How much a number is above or below another item.", "July is 40 more than June"),
    "Custom name": ("Your own heading for a value field.", "Share of sales"),
    "Calculated field": ("A new field that you make with a formula.", "Profit"),
    "Field formula": ("A formula that uses field names, not cells.", "=Sales-Costs"),
    "Insert Calculated Field": ("The box where you type the name and the formula.", "PivotTable Analyze > Fields, Items, & Sets"),
    "Slicer": ("A box of buttons that filters a pivot table.", "Insert > Slicer"),
    "Multi-Select": ("Lets you choose more than one button.", "Ctrl + click also works"),
    "Clear Filter": ("Shows everything again.", "The button at the top of the slicer"),
    "Report Connections": ("Links one slicer to more than one pivot table.", "Slicer > Report Connections"),
    "Chart style": ("A ready-made look for the whole chart.", "Design > Chart Styles"),
    "Field buttons": ("The grey buttons on a pivot chart. Use them to filter, or hide them.", "PivotChart Analyze > Field Buttons"),
    "Expand": ("Shows the next level of detail.", "Quarter 3 opens to July, August, September"),
    "Collapse": ("Hides the detail again.", "Back to Quarter 3"),
    "Show Details": ("Lists the rows behind one number on a new sheet.", "Double-click the number"),
    "Dashboard": ("One sheet that shows the most important numbers and charts together.", "2 pivot tables, 1 chart, 1 slicer"),
}
REM = [None,
       "Right-click one date or number in the pivot table, then choose Group.",
       "If your list covers more than one year, choose Months and Years. If you choose only Months, both Januaries go in one row.",
       "One date typed as text can stop the grouping. Fix it in the list, then refresh.",
       "Two pivot tables made from the same list can share their groups. Change one and the other can change too.",
       "Summarize Values By changes the calculation. Show Values As changes only how the answer is shown.",
       "Add the same field to Values twice to see the number and its percentage side by side.",
       "Difference From needs something to compare with, such as the month before.",
       "A custom name cannot be the same as a field name.",
       "Use field names in the formula. You cannot use cell references.",
       "A calculated field adds up each field first. Then it does the formula.",
       "For a percentage, divide the totals. Do not average the percentages.",
       "Put single quotes around a field name that has a space, such as 'Tickets sold'.",
       "A slicer does the same job as a filter, but you can see what is chosen.",
       "One slicer can control many pivot tables, if they all use the same source data.",
       "Deleting a slicer and clearing its filter are different. Clear the filter first.",
       "If numbers seem to be missing, check the slicers.",
       "A pivot chart always shows what its pivot table shows.",
       "You need two fields in Rows before you can expand or collapse.",
       "Show Details makes a copy. Changing the copy does not change your list.",
       "Hide the field buttons before you print or share the chart.",
       "Start with the questions the reader wants answered. Then choose the tables and charts.",
       "Test the slicer before you share the dashboard. Every table and chart should change."]


def term(word):
    say, eg = T[word]
    return {"word": word, "say": say, "eg": eg}


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": 640, "height": 480}


# ---------- "In Excel" boxes ----------
GROUP_BOX = {"path": "PivotTable Analyze > Group Selection", "mouse": "Right-click a date in the pivot table &gt; <strong>Group</strong>. On a phone, tap the date and then <strong>Group Selection</strong>.",
             "note": "Excel may group the dates by itself when you add them. Then you see months at once, with a small + in front."}
YEARS_BOX = {"mouse": "In the Grouping box, a click turns a unit on, and another click turns it off. Excel also has Days, Hours, Minutes and Seconds.", "note": "The new fields can have other names in your version, such as Months (Date) or just Years."}
SIZE_BOX = {"mouse": "Excel fills in the smallest number, the biggest number and a size for you. Change them if you want tidier groups.", "note": "Numbers outside the groups are not lost. They go in a row such as &lt;1 or &gt;21."}
SHARE_BOX = {"mouse": "Do you want different groups in two pivot tables? Then they need separate copies of the data. Microsoft calls this <strong>unsharing the data cache</strong>.", "note": "On this page there is only one pivot table, so you cannot see this here."}
TEXT_BOX = {"mouse": "Look at the left and right edges of the cells. Real dates sit on the <strong>right</strong>. Text sits on the <strong>left</strong>.", "note": "Excel's message is short: \"Cannot group that selection.\" It does not tell you which cell is wrong."}
SHOW_BOX = {"path": "Right-click a number > Show Values As", "mouse": "Or right-click &gt; <strong>Value Field Settings</strong>, and use the two tabs.", "note": "On this page, both tabs are in one box."}
NAME_BOX = {"mouse": "You can also click the heading in the pivot table and type a new name.", "note": "Do you really want the field name? Type it with a space at the end. To Excel, that is a different name."}
RUN_BOX = {"path": "Show Values As > Running Total In", "note": "<strong>% Running Total In</strong> shows the same steps as a percentage. The last one is always 100%."}
DIFF_BOX = {"path": "Show Values As > Difference From", "note": "<strong>% Difference From</strong> shows the change as a percentage of the other item."}
CALC_BOX = {"path": "PivotTable Analyze > Fields, Items, & Sets > Calculated Field", "note": "The list does not get a new column. The field lives only in the pivot table."}
PCT_BOX = {"mouse": "Right-click a number &gt; <strong>Number Format</strong> &gt; <strong>Percentage</strong>.", "note": "A calculated field always uses Sum. You cannot change it to Average or Count."}
AVG_BOX = {"mouse": "A percentage column in the list is fine for one row. For a total, always use a calculated field."}
QUOTE_BOX = {"mouse": "In the Fields list of the box, <strong>double-click</strong> a name. Excel puts it in the formula, with the quotes if it needs them."}
SLICE_BOX = {"path": "Insert > Slicer", "note": "Excel also has a <strong>timeline</strong>: a slicer for dates only. Choose PivotTable Analyze &gt; Insert Timeline, then drag over the months that you want."}
MULTI_BOX = {"mouse": "Hold <strong>Ctrl</strong> (Mac: <strong>Command</strong>) and click the buttons, or turn on <strong>Multi-Select</strong>.", "note": "Click the slicer, then press <strong>Alt + C</strong> to clear the filter."}
LINK_BOX = {"path": "Slicer > Report Connections", "note": "You can also right-click the slicer. The list shows the pivot tables on every sheet, so check their names."}
DEL_BOX = {"mouse": "Click the edge of the slicer and press <strong>Delete</strong>.", "note": "To clear the filters without a slicer, choose <strong>PivotTable Analyze &gt; Clear &gt; Clear Filters</strong>."}
STYLE_BOX = {"path": "Design > Chart Styles", "note": "Excel has more styles than this page. <strong>Change Colors</strong> is beside them, for a new set of colours with the same style."}
BUTTON_BOX = {"path": "PivotChart Analyze > Field Buttons", "mouse": "Or right-click a field button on the chart &gt; <strong>Hide All Field Buttons on Chart</strong>.", "note": "On this page, the field buttons are above the chart. In Excel, they are on it."}
OPEN_BOX = {"path": "PivotTable Analyze > Expand Field or Collapse Field", "mouse": "Click the small <strong>+</strong> or <strong>\u2212</strong> in front of a row, or double-click its name."}
DETAIL_BOX = {"mouse": "Double-click the number, or right-click it &gt; <strong>Show Details</strong>.", "note": "Every double-click makes one more sheet. Delete the sheets that you do not need. Excel can also add columns for your groups, such as Months."}

# ---------- Data (all made up): Odd Socks sells ankle socks at 9, knee socks at 11 and sport socks at 12 a pack ----------
PRICE = {"Ankle": 9, "Knee": 11, "Sport": 12}
W = {"A": 98, "B": 68, "C": 62, "D": 62, "E": 62}
HEAD = ["Date", "Sock", "Packs", "Sales", "Costs"]


def orders(*rows):
    """(day, sock, packs, costs) -> the five columns, with the sales worked out."""
    return [[d, s, str(p), str(p * PRICE[s]), str(c)] for d, s, p, c in rows]


AUT = orders(("04/09/2026", "Ankle", 3, 12), ("11/09/2026", "Sport", 2, 11), ("19/09/2026", "Knee", 4, 20), ("02/10/2026", "Ankle", 6, 22), ("10/10/2026", "Knee", 1, 7),
             ("23/10/2026", "Sport", 5, 25), ("31/10/2026", "Ankle", 2, 9), ("06/11/2026", "Sport", 8, 38), ("14/11/2026", "Knee", 3, 16), ("27/11/2026", "Ankle", 10, 35))
HALF = orders(("08/01/2026", "Knee", 4, 18), ("26/01/2026", "Ankle", 5, 19), ("13/02/2026", "Sport", 3, 15), ("03/03/2026", "Ankle", 7, 26), ("21/03/2026", "Knee", 2, 11),
              ("09/04/2026", "Sport", 6, 30), ("28/04/2026", "Ankle", 4, 15), ("16/05/2026", "Knee", 5, 23), ("02/06/2026", "Sport", 9, 41), ("24/06/2026", "Ankle", 3, 13))


def month(r):
    return int(r[0][3:5])


def tot(rows, k, test=lambda r: True):
    return sum(float(r[k]) for r in rows if test(r))


def by(rows, i, k):
    out = {}
    for r in rows:
        out[r[i]] = out.get(r[i], 0) + float(r[k])
    return dict(sorted(out.items()))


def pct(x):
    return f"{x * 100:.2f}%"


def num(x):
    return f"{x:,.0f}"


MON = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def months(rows, k=3):
    out = {}
    for r in rows:
        out[MON[month(r)]] = out.get(MON[month(r)], 0) + float(r[k])
    return out


def shop(rows, state=None, heads=HEAD, extra_rows=2, widths=W, **kw):
    n = len(rows) + 1
    state = {"from": f"A1:{'ABCDEFG'[len(heads) - 1]}{n}"} | state if state else None
    return pivot(table(heads, rows), len(heads) + (1 if len(heads) < 5 else 0), n + extra_rows, {k: v for k, v in widths.items() if "ABCDEFG".index(k) < len(heads)}, state, **kw)


def grouped(field, is_, label):
    return pc("group", label, field=field, is_=is_)


def shown(val, how, label, **kw):
    return pc("as", label, val=val, is_=how, **kw)


def named(val, name, label):
    return pc("name", label, val=val, is_=name)


def calc(name, same, label):
    return pc("calc", label, name=name, same=same)


def group_lesson():
    m = months(AUT)
    assert m == {"Sep": 95, "Oct": 143, "Nov": 219} and tot(AUT, 3) == 457, m
    two = [["12/12/2025", "30"], ["09/01/2026", "45"], ["24/02/2026", "20"], ["08/12/2026", "60"], ["15/01/2027", "35"], ["20/02/2027", "25"]]
    sizes = [["S1", "2"], ["S2", "4"], ["S3", "1"], ["S4", "7"], ["S5", "9"], ["S6", "3"], ["S7", "12"], ["S8", "15"], ["S9", "5"], ["S10", "20"], ["S11", "6"], ["S12", "2"]]
    cnt = [sum(a <= int(r[1]) < a + 5 for r in sizes) for a in (1, 6, 11, 16)]
    assert cnt == [6, 3, 2, 1], cnt
    q = [tot(HALF, 3, lambda r: month(r) <= 3), tot(HALF, 3, lambda r: month(r) > 3)]
    back = [["03/07/2026", "2"], ["17/07/2026", "1"], ["31/07/2026", "3"], ["08/08/2026", "4"], ["31/06/2026", "2"], ["22/08/2026", "1"], ["05/09/2026", "5"]]
    fixed = [r if r[0] != "31/06/2026" else ["30/06/2026", "2"] for r in back]
    ages = [["18", "27"], ["24", "36"], ["31", "18"], ["35", "44"], ["22", "12"], ["47", "33"], ["52", "24"], ["39", "9"], ["28", "48"], ["55", "22"], ["41", "36"], ["33", "11"]]
    dec = [tot(ages, 1, lambda r, a=a: a <= int(r[0]) < a + 10) for a in (18, 28, 38, 48)]
    assert sum(dec) == tot(ages, 1), dec
    yr = [["15/11/2025", "Ankle", "54"], ["03/12/2025", "Sport", "72"], ["19/01/2026", "Knee", "33"], ["08/03/2026", "Ankle", "45"], ["22/11/2026", "Sport", "96"], ["11/12/2026", "Knee", "88"], ["27/12/2026", "Ankle", "63"]]
    return {
        "id": "group-dates-and-numbers", "title": "Group Dates and Numbers",
        "summary": "Turn a long column of dates into months, quarters or years, and put numbers into size groups.",
        "steps": [
            {"type": "learn", "title": "Too many dates",
             "html": "<p>Odd Socks is a small online shop. Every order has its own date, so the pivot table has one row for each order. That does not help. How much did the shop sell each <strong>month</strong>?</p><!--term--><!--term-->"
                     "<ol><li>In the pivot table, right-click the date <strong>04/09/2026</strong> and choose <strong>Group</strong>. On a phone, tap the date and then the <strong>Group Selection</strong> button.</li><li>Tick only <strong>Months</strong> and click <strong>OK</strong>.</li></ol>",
             "terms": [term("Group"), term("By")],
             "image": img("group-dates-into-months", "Ten order dates go into three groups. The pivot table then has one row for each month: Sep 95, Oct 143 and Nov 219"),
             "sheet": shop(AUT, {"rows": ["Date"], "values": ["Sum of Sales"]}),
             "excel": GROUP_BOX,
             "after": f"<p>Ten rows become three: September <strong>{num(m['Sep'])}</strong>, October <strong>{num(m['Oct'])}</strong> and November <strong>{num(m['Nov'])}</strong>. The grand total is still 457, and the list above has not changed.</p>",
             "cheat": [{"code": "Right-click a date > Group", "say": "Put the dates into months, quarters or years"}],
             "remember": rem(1)},
            {"type": "quiz", "ask": "You group 90 order dates by month. The orders are from April, May and June of one year. How many rows are there above the grand total?",
             "options": ["3", "90", "12", "1"], "answer": 0, "explain": "There is one row for each month that has orders: April, May and June."},
            {"type": "learn", "title": "Two years, one January?",
             "html": "<p>This list goes from December 2025 to February 2027. The dates are grouped by <strong>Months</strong> only. Look at <strong>Jan</strong>: it shows 80. But no January had sales of 80!</p>"
                     "<ol><li>Click <strong>Jan</strong> in the pivot table, then <strong>Group Selection</strong>.</li><li>Tick <strong>Years</strong> as well as Months. Click <strong>OK</strong>.</li></ol>",
             "image": img("group-months-and-years", "With only Months, January 2026 and January 2027 share one row that says 80. With Months and Years, January 2026 shows 45 and January 2027 shows 35"),
             "sheet": shop(two, {"rows": ["Date"], "values": ["Sum of Sales"], "then": ["Group Date by Months"]}, heads=["Date", "Sales"]),
             "excel": YEARS_BOX,
             "after": "<p>Now each year has its own January: <strong>45</strong> in 2026 and <strong>35</strong> in 2027. Excel added a new field for the years, and you can move it like any other field.</p>",
             "remember": rem(2)},
            {"type": "learn", "title": "Groups of numbers",
             "html": "<p>Are most orders small or big? This pivot table counts the orders for each number of packs. The rows are too short to show a pattern. Make groups of 5.</p><!--term--><!--term-->"
                     "<ol><li>Click the number <strong>1</strong> under Row Labels, then <strong>Group Selection</strong>.</li><li>Starting at <strong>1</strong>, Ending at <strong>20</strong>, By <strong>5</strong>. Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Starting at"), term("Ending at")],
             "image": img("group-numbers-by-five", "The Grouping box says Starting at 1, Ending at 20, By 5. The four groups are 1-5 with 6 orders, 6-10 with 3, 11-15 with 2 and 16-20 with 1"),
             "sheet": shop(sizes, {"rows": ["Packs"], "values": ["Count of Order"]}, heads=["Order", "Packs"], widths={"A": 68, "B": 62}),
             "excel": SIZE_BOX,
             "after": "<p>Now you can see it: <strong>6</strong> of the 12 orders have 1 to 5 packs, and only <strong>1</strong> order has more than 15.</p>",
             "cheat": [{"code": "Group: 1 to 20 by 5", "say": "Make the groups 1-5, 6-10, 11-15 and 16-20"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "The numbers go from 1 to 30. You group them with Starting at 1, Ending at 30 and By 10. What is the second group?",
             "options": ["11-20", "10-20", "2-12", "10-19"], "answer": 0, "explain": "Each group has 10 numbers. The first is 1-10, so the next one starts at 11."},
            {"type": "learn", "title": "Quarters, and back again",
             "html": "<p>A quarter is three months. Quarter 1 is January to March. You can show quarters and months together, and you can always go back to the dates.</p><!--term-->"
                     "<ol><li>Click a date, then <strong>Group Selection</strong>. Tick <strong>Months</strong> and <strong>Quarters</strong>. Click <strong>OK</strong>.</li><li>Look at the rows. Each quarter has its months under it.</li><li>Click <strong>Jan</strong>, then <strong>Ungroup</strong>. All the dates are back.</li></ol>",
             "terms": [term("Ungroup")],
             "image": img("group-quarters-and-months", f"Quarter 1 holds January, February and March and has sales of {num(q[0])}. Quarter 2 holds April, May and June and has sales of {num(q[1])}"),
             "sheet": shop(HALF, {"rows": ["Date"], "values": ["Sum of Sales"]}),
             "excel": SHARE_BOX,
             "after": f"<p>Quarter 1 sold <strong>{num(q[0])}</strong> and Quarter 2 sold <strong>{num(q[1])}</strong>. After Ungroup, the pivot table shows one row for each date again.</p>",
             "remember": rem(4)},
            {"type": "learn", "title": "When Excel says no",
             "html": "<p>These are the socks that customers sent back. Try to group the dates by month.</p>"
                     "<ol><li>Click <strong>03/07/2026</strong> in the pivot table, then <strong>Group Selection</strong>. Read the message.</li><li>Look at the dates in the list. One of them is on the <strong>left</strong> side of its cell. June has only 30 days!</li><li>Change <strong>A6</strong> to <strong>30/06/2026</strong>. Click <strong>Refresh</strong>.</li><li>Now group the dates by <strong>Months</strong>.</li></ol>",
             "image": img("group-text-date", "A list of dates. Real dates are on the right side of the cell. The date 31/06/2026 is on the left side, because June has 30 days, so Excel keeps it as text"),
             "sheet": shop(back, {"rows": ["Date"], "values": ["Sum of Returns"]}, heads=["Date", "Returns"], widths={"A": 98, "B": 76}),
             "excel": TEXT_BOX,
             "after": f"<p>June has <strong>2</strong> returns, July <strong>{num(months(fixed, 1)['Jul'])}</strong>, August <strong>{num(months(fixed, 1)['Aug'])}</strong> and September <strong>{num(months(fixed, 1)['Sep'])}</strong>. One bad date stopped the whole column.</p>",
             "remember": rem(3)},
            {"type": "fill", "ask": "Your list has orders from 2025 and 2026. Put the steps in order to show the sales for every month.",
             "code": ["1. Put Date in [[Rows]] and Sales in [[Values]]", "2. Right-click a [[date]] and choose [[Group]]", "3. Choose Months and [[Years]]"], "extra": ["Filters", "Days"],
             "explain": "Without Years, the months of 2025 and 2026 share the same rows."},
            {"type": "code", "title": "Your turn: sales by quarter",
             "html": "<p>Make a pivot table that shows the total <strong>Sales</strong> for each <strong>quarter</strong>. Do not show the months.</p>",
             "sheet": shop(HALF),
             "hint": "Click a cell in the list, then PivotTable and OK. Tick Date and Sales. Then group the dates by Quarters only.",
             "checks": [grouped("Date", ["Quarters"], "The dates are grouped by Quarters only"), pc("values", "Values shows the Sum of Sales", is_=["Sum of Sales"]), pcell({"Date": "Qtr2"}, "Sum of Sales", q[1], "The sales for Quarter 2 are right")],
             "solution": ["Pivot table from A1:E11", "Pivot rows: Date", "Pivot values: Sum of Sales", "Group Date by Quarters"]},
            {"type": "code", "title": "Your turn: how old are the customers?",
             "html": "<p>Odd Socks asked 12 customers for their age. The pivot table shows how much each of them spent. Group the ages from <strong>18</strong> to <strong>57</strong>, in groups of <strong>10</strong> years.</p><p>Which age group spends the most?</p>",
             "sheet": shop(ages, {"rows": ["Age"], "values": ["Sum of Spent"]}, heads=["Age", "Spent"], widths={"A": 60, "B": 68}),
             "hint": "Click an age in the pivot table, then Group Selection. Starting at 18, Ending at 57, By 10.",
             "checks": [grouped("Age", {"from": 18, "to": 57, "by": 10}, "The ages are grouped from 18 to 57 by 10"), pcell({"Age": "28-37"}, "Sum of Spent", dec[1], f"The group 28-37 spent {num(dec[1])}")],
             "solution": ["Group Age from 18 to 57 by 10"]},
            {"type": "code", "title": "Find the mistake: a very good December",
             "html": "<p>The owner says: \"December was amazing! We sold 223.\" But the list has two Decembers. Change the groups so that every month has its own year.</p>",
             "sheet": shop(yr, {"rows": ["Date"], "values": ["Sum of Sales"], "then": ["Group Date by Months"]}, heads=["Date", "Sock", "Sales"]),
             "hint": "Click a month in the pivot table, then Group Selection. Tick Months and Years.",
             "checks": [grouped("Date", ["Months", "Years"], "The dates are grouped by Months and Years"), pcell({"Years (Date)": "2026", "Date": "Dec"}, "Sum of Sales", tot(yr, 2, lambda r: r[0][3:] == "12/2026"), "December 2026 has its own number")],
             "solution": ["Group Date by Months, Years"]},
        ]}


def show_lesson():
    s = by(AUT, 1, 3)
    m = months(AUT)
    assert s == {"Ankle": 189, "Knee": 88, "Sport": 180} and [pct(v / 457) for v in s.values()] == ["41.36%", "19.26%", "39.39%"], s
    h = months(HALF)
    run, acc = {}, 0
    for k, v in h.items():
        acc += v
        run[k] = acc
    assert run["May"] >= 350 > run["Apr"], run
    town = [["Leeds", "Ankle", "72"], ["York", "Sport", "48"], ["Hull", "Knee", "55"], ["Leeds", "Sport", "84"], ["York", "Ankle", "27"], ["Hull", "Ankle", "36"], ["Leeds", "Knee", "44"], ["York", "Knee", "33"]]
    tw = by(town, 0, 2)
    post = [["Email", "14"], ["Advert", "22"], ["Friend", "9"], ["Email", "18"], ["Advert", "13"], ["Friend", "4"]]
    p = by(post, 0, 1)
    visits = [["05/03/2026", "310"], ["19/03/2026", "290"], ["04/04/2026", "350"], ["22/04/2026", "330"], ["09/05/2026", "280"], ["25/05/2026", "300"], ["13/06/2026", "420"], ["28/06/2026", "390"]]
    v = months(visits, 1)
    assert (v["Apr"] - v["Mar"], v["May"] - v["Apr"], v["Jun"] - v["May"]) == (80, -100, 230), v
    return {
        "id": "value-field-settings", "title": "Value Field Settings",
        "summary": "Show a total as a percentage, a running total or a change from the month before, and give it a clear name.",
        "steps": [
            {"type": "learn", "title": "The same number, shown another way",
             "html": "<p>Ankle socks sold 189. Is that a lot? It is easier to say with a percentage. In Excel, the box with these choices is called <strong>Value Field Settings</strong>.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>In the PivotTable Fields list, use the arrow beside <strong>Sales</strong> and choose <strong>Add to Values</strong>. Now Sales is there twice.</li><li>In the Values area, click <strong>Sum of Sales2</strong>, then <strong>Value Field Settings</strong>.</li><li>For Show values as, choose <strong>% of Grand Total</strong>. Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Summarize Values By"), term("Show Values As"), term("% of Grand Total")],
             "image": img("show-values-as", "The sales of 189, 88 and 180 make a grand total of 457. As percentages of the grand total they are 41.36%, 19.26% and 39.39%"),
             "sheet": shop(AUT, {"rows": ["Sock"], "values": ["Sum of Sales"]}),
             "excel": SHOW_BOX,
             "after": f"<p>Ankle socks make <strong>{pct(s['Ankle'] / 457)}</strong> of the sales, and knee socks only <strong>{pct(s['Knee'] / 457)}</strong>. The sum did not change. Excel only shows it in another way.</p>",
             "cheat": [{"code": "Show Values As > % of Grand Total", "say": "Each number as a part of the whole table"}],
             "remember": rem(5, 6)},
            {"type": "learn", "title": "A better name",
             "html": "<p>Nobody understands the heading <strong>Sum of Sales2</strong>. Give it your own name.</p><!--term-->"
                     "<ol><li>In the Values area, click <strong>Sum of Sales2</strong>, then <strong>Value Field Settings</strong>.</li><li>In Custom Name, type <strong>Share of sales</strong>. Click <strong>OK</strong>.</li><li>Now try to change the name to <strong>Sales</strong>. What does the page say?</li></ol>",
             "terms": [term("Custom name")],
             "image": img("custom-name", "The heading Sum of Sales2 changes to Share of sales. The name Sales is not allowed, because the list has a field with that name"),
             "sheet": shop(AUT, {"rows": ["Sock"], "values": ["Sum of Sales", "Sum of Sales"], "then": ["Show Sum of Sales2 as % of Grand Total"]}),
             "excel": NAME_BOX,
             "after": "<p>Excel says <strong>PivotTable field name already exists</strong>. The list has a field called Sales, so you need a different name.</p>",
             "remember": rem(8)},
            {"type": "quiz", "ask": "You want the average sale, not the total. What do you change?",
             "options": ["Summarize Values By", "Show Values As", "The custom name", "The number format"], "answer": 0, "explain": "Average is another calculation. Show Values As only shows the same answer in another way."},
            {"type": "learn", "title": "Running total",
             "html": "<p>The shop wants to reach sales of <strong>350</strong> as early as possible. In which month does that happen? Add up the months one by one.</p><!--term-->"
                     "<ol><li>In the Values area, click <strong>Sum of Sales2</strong>, then <strong>Value Field Settings</strong>.</li><li>For Show values as, choose <strong>Running Total In</strong>. The base field is <strong>Date</strong>. Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Running total")],
             "image": img("running-total", "Six bars get taller from January to June, because each bar adds its month to the months before. The bar for May is the first one over the line at 350"),
             "sheet": shop(HALF, {"rows": ["Date"], "values": ["Sum of Sales", "Sum of Sales"], "then": ["Group Date by Months"]}),
             "excel": RUN_BOX,
             "after": f"<p>At the end of April the shop has <strong>{num(run['Apr'])}</strong>. At the end of May it has <strong>{num(run['May'])}</strong>, so it reaches 350 in <strong>May</strong>. The Grand Total row is empty, because the last month already shows the full total.</p>",
             "cheat": [{"code": "Show Values As > Running Total In", "say": "Add each row to the rows above it"}]},
            {"type": "learn", "title": "Better or worse than last month?",
             "html": "<p>Now compare each month with the month before it.</p><!--term-->"
                     "<ol><li>In the Values area, click <strong>Sum of Sales2</strong>, then <strong>Value Field Settings</strong>.</li><li>Choose <strong>Difference From</strong>. The base field is <strong>Date</strong> and the base item is <strong>(previous)</strong>. Click <strong>OK</strong>.</li><li>Open the box again. Change the base item to <strong>Jan</strong>. Now every month is compared with January.</li></ol>",
             "terms": [term("Difference From")],
             "image": img("difference-from", f"The sales of each month from September to November, with the change from the month before: nothing for Sep, {num(m['Oct'] - m['Sep'])} more in Oct and {num(m['Nov'] - m['Oct'])} more in Nov"),
             "sheet": shop(HALF, {"rows": ["Date"], "values": ["Sum of Sales", "Sum of Sales"], "then": ["Group Date by Months"]}),
             "excel": DIFF_BOX,
             "after": f"<p>With (previous), February shows <strong>{num(h['Feb'] - h['Jan'])}</strong> and March shows <strong>{num(h['Mar'] - h['Feb'])}</strong>. A minus means that the shop sold less. January is empty, because there is no month before it.</p>",
             "remember": rem(7)},
            {"type": "quiz", "title": "Predict the result", "ask": "March sold 200, April sold 260 and May sold 240. What does May show with Difference From, base item (previous)?",
             "options": ["-20", "20", "40", "240"], "answer": 0, "explain": "240 - 260 = -20. May is compared with April, the month before it."},
            {"type": "fill", "ask": "Match each question with the right choice in Show Values As.",
             "code": ["What part of all the sales is this? [[% of Grand Total]]", "How much did we sell up to now? [[Running Total In]]", "How much more than last month? [[Difference From]]"], "extra": ["No Calculation", "Average"],
             "explain": "A part of the whole is a percentage, \"up to now\" is a running total, and \"more than\" is a difference."},
            {"type": "code", "title": "Your turn: where do the customers live?",
             "html": "<p>Show the sales of each town and its part of all the sales.</p><ol><li>Add <strong>Sales</strong> to Values a second time.</li><li>Show the second one as <strong>% of Grand Total</strong>.</li><li>Give the second one the custom name <strong>Share</strong>.</li></ol>",
             "sheet": shop(town, {"rows": ["Town"], "values": ["Sum of Sales"]}, heads=["Town", "Sock", "Sales"], widths={"A": 68, "B": 68, "C": 62}),
             "hint": "Use the arrow beside Sales in the field list, then Add to Values. Everything else is in Value Field Settings.",
             "checks": [pc("cell", "The first value still shows the sales", at={"Town": "Leeds"}, val="Sum of Sales", is_=tw["Leeds"]), shown("Sum of Sales2", "% of Grand Total", "The second value shows the % of Grand Total"), named("Sum of Sales2", "Share", "Its custom name is Share")],
             "solution": ["Pivot values: Sum of Sales, Sum of Sales", "Show Sum of Sales2 as % of Grand Total", "Pivot value name Sum of Sales2: Share"]},
            {"type": "code", "title": "Your turn: more visitors or fewer?",
             "html": "<p>The list shows how many people visited the website. Show how much each <strong>month</strong> changed from the month before.</p><ol><li>Group the dates by <strong>Months</strong>.</li><li>Change <strong>Sum of Visits2</strong> to the difference from the previous month.</li></ol>",
             "sheet": shop(visits, {"rows": ["Date"], "values": ["Sum of Visits", "Sum of Visits"]}, heads=["Date", "Visits"], widths={"A": 98, "B": 64}),
             "hint": "Group first. Then open Value Field Settings for Sum of Visits2. The base field is Date and the base item is (previous).",
             "checks": [grouped("Date", ["Months"], "The dates are grouped by Months"), shown("Sum of Visits2", "Difference From", "The second value shows the difference from the previous month", base="Date", item="(previous)"),
                        pcell({"Date": "May"}, "Sum of Visits2", v["May"] - v["Apr"], "May had 100 visits fewer than April")],
             "solution": ["Group Date by Months", "Show Sum of Visits2 as Difference From Date: (previous)"]},
            {"type": "code", "title": "Find the mistake: the average order",
             "html": f"<p>The owner asked: \"What is the <strong>average</strong> order for each way that people found us?\" This table shows percentages of the total. Fix the value: use <strong>Average</strong>, with <strong>no calculation</strong> in Show values as.</p>",
             "sheet": shop(post, {"rows": ["Found us"], "values": ["Sum of Spent"], "then": ["Show Sum of Spent as % of Grand Total"]}, heads=["Found us", "Spent"], widths={"A": 84, "B": 64}),
             "hint": "Open Value Field Settings. Two things must change: Summarize value field by, and Show values as.",
             "checks": [pc("values", "Values shows the Average of Spent", is_=["Average of Spent"]), shown("Average of Spent", "No Calculation", "Show values as is No Calculation"), pcell({"Found us": "Advert"}, "Average of Spent", p["Advert"] / 2, "The average for Advert is 17.5")],
             "solution": ["Pivot values: Average of Spent", "Show Average of Spent as No Calculation"]},
        ]}


def calc_lesson():
    s, c = by(AUT, 1, 3), by(AUT, 1, 4)
    prof = {k: s[k] - c[k] for k in s}
    S, C = tot(AUT, 3), tot(AUT, 4)
    assert prof == {"Ankle": 111, "Knee": 45, "Sport": 106} and (S, C) == (457, 195), (prof, S, C)
    # Two orders with very different sizes: the average of the percentages is far from the real one
    big = [["Web shop", "900", "810"], ["Web shop", "20", "8"], ["Market", "60", "30"], ["Market", "40", "18"]]
    rowm = [(float(r[1]) - float(r[2])) / float(r[1]) for r in big]
    avg_web, real_web = (rowm[0] + rowm[1]) / 2, (920 - 818) / 920
    assert (pct(avg_web), pct(real_web)) == ("35.00%", "11.09%"), (avg_web, real_web)
    marg = {f"D{r}": f"=(B{r}-C{r})/B{r}" for r in range(2, 6)}
    packs = [["Ankle", "12", "30"], ["Knee", "5", "21"], ["Sport", "8", "28"], ["Ankle", "9", "27"], ["Knee", "7", "27"], ["Sport", "4", "14"]]
    P1, P2 = by(packs, 0, 1), by(packs, 0, 2)
    ads = [["Email", "96", "12"], ["Poster", "54", "30"], ["Email", "120", "15"], ["Video", "210", "90"], ["Poster", "38", "20"], ["Video", "150", "60"]]
    a1, a2 = by(ads, 0, 1), by(ads, 0, 2)
    ship = [["Hull", "48", "40"], ["Leeds", "72", "51"], ["York", "36", "33"], ["Hull", "60", "44"], ["Leeds", "90", "66"], ["York", "54", "42"]]
    s1, s2 = by(ship, 0, 1), by(ship, 0, 2)
    tax = [["Ankle", "4", "36"], ["Sport", "3", "36"], ["Knee", "2", "22"], ["Ankle", "6", "54"], ["Knee", "5", "55"], ["Sport", "1", "12"]]
    t1 = by(tax, 0, 2)
    return {
        "id": "calculated-fields", "title": "Calculated Fields",
        "summary": "Make a new field with a formula, such as profit or margin, without a new column in your list.",
        "steps": [
            {"type": "learn", "title": "A field that is not in the list",
             "html": "<p>The list has Sales and Costs, but no Profit. You do not need a new column. The pivot table can work it out: <strong>Profit = Sales - Costs</strong>.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>Calculated Field</strong> above the sheet.</li><li>In Name, type <strong>Profit</strong>.</li><li>In Formula, type <strong>=Sales-Costs</strong>. You can click the field names under the box.</li><li>Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Calculated field"), term("Field formula"), term("Insert Calculated Field")],
             "image": img("calculated-field-profit", "The Insert Calculated Field box has the name Profit and the formula =Sales-Costs. The pivot table gets a new column: Ankle 111, Knee 45 and Sport 106"),
             "sheet": shop(AUT, {"rows": ["Sock"], "values": ["Sum of Sales"]}),
             "excel": CALC_BOX,
             "after": f"<p>Ankle socks made a profit of <strong>{num(prof['Ankle'])}</strong>, and all the socks together made <strong>{num(S - C)}</strong>. Profit is now in the field list too, so you can use it again.</p>",
             "cheat": [{"code": "=Sales-Costs", "say": "A field formula: field names, not cells"}],
             "remember": rem(9)},
            {"type": "learn", "title": "First the totals, then the formula",
             "html": "<p>The <strong>margin</strong> is the part of the sales that is profit. Profit 25 on sales of 100 is a margin of 25%.</p>"
                     "<ol><li>Click <strong>Calculated Field</strong>. Make a new field called <strong>Margin</strong> with the formula <strong>=Profit/Sales</strong>.</li><li>In the Values area, click <strong>Sum of Margin</strong>, then <strong>Value Field Settings</strong>. Change the number format to <strong>Percentage</strong>.</li></ol>",
             "image": img("calculated-field-totals", "For ankle socks, Excel first adds up the sales, 189, and the profit, 111. Then it divides 111 by 189 and shows 58.73%"),
             "sheet": shop(AUT, {"rows": ["Sock"], "values": ["Sum of Sales"], "then": ["Calculated field Profit = Sales-Costs"]}),
             "excel": PCT_BOX,
             "after": f"<p>Ankle socks have a margin of <strong>{pct(prof['Ankle'] / s['Ankle'])}</strong>. Excel added up four orders to get 189 and 111, and only then did it divide.</p>",
             "remember": rem(10)},
            {"type": "quiz", "ask": "Sales are in column D and costs are in column E. Which formula works in a calculated field?",
             "options": ["=Sales-Costs", "=D2-E2", "=D:D-E:E", "=SUM(D2:D9)-SUM(E2:E9)"], "answer": 0, "explain": "A calculated field knows only field names. It adds up the numbers by itself."},
            {"type": "learn", "title": "The average of percentages is wrong",
             "html": "<p>This list has a margin in every row. The web shop had one big order with a small margin, <strong>10%</strong>, and one tiny order with a big margin, <strong>60%</strong>. What is the margin of the web shop?</p>"
                     "<ol><li>Look at the pivot table. <strong>Average of Margin</strong> says 35% for the web shop.</li><li>Make a calculated field called <strong>Real margin</strong> with the formula <strong>=(Sales-Costs)/Sales</strong>.</li><li>Change its number format to <strong>Percentage</strong>. Compare the two columns.</li></ol>",
             "image": img("average-of-percentages", "A big order of 900 with a margin of 10% and a tiny order of 20 with a margin of 60%. The average of 10% and 60% is 35%, but the real margin is 102 divided by 920, which is 11.09%"),
             "sheet": pivot(table(["Shop", "Sales", "Costs", "Margin"], big) | marg, 5, 7, {"A": 90, "B": 62, "C": 62, "D": 68}, {"from": "A1:D5", "rows": ["Shop"], "values": ["Average of Margin"], "then": ["Pivot value format Average of Margin: Percentage"]},
                            fmt={k: {"nf": "percent", "dp": 0} for k in marg}),
             "excel": AVG_BOX,
             "after": f"<p>The real margin is only <strong>{pct(real_web)}</strong>: a profit of 102 on sales of 920. The average says <strong>{pct(avg_web)}</strong>, because it counts the tiny order as much as the big one.</p>",
             "remember": rem(11)},
            {"type": "learn", "title": "Names with a space",
             "html": "<p>One of these fields is called <strong>Packs sold</strong>. What does one pack cost the shop?</p>"
                     "<ol><li>Click <strong>Calculated Field</strong>. The name is <strong>Cost of one</strong>.</li><li>Type <strong>=Costs/Packs sold</strong> and click <strong>OK</strong>. Read the message.</li><li>Change the formula to <strong>=Costs/'Packs sold'</strong>.</li></ol>",
             "image": img("field-name-quotes", "The formula =Costs/Packs sold does not work, because Excel reads two words. With single quotes, =Costs/'Packs sold', it works"),
             "sheet": shop(packs, {"rows": ["Sock"], "values": ["Sum of Packs sold"]}, heads=["Sock", "Packs sold", "Costs"], widths={"A": 68, "B": 92, "C": 62}),
             "excel": QUOTE_BOX,
             "after": f"<p>A pack of ankle socks costs <strong>{P2['Ankle'] / P1['Ankle']:.9f}</strong>, or about <strong>{P2['Ankle'] / P1['Ankle']:.2f}</strong>. A pack of knee socks costs <strong>{num(P2['Knee'] / P1['Knee'])}</strong>. The quotes tell Excel where the name starts and ends.</p>",
             "cheat": [{"code": "='Packs sold'*2", "say": "Single quotes around a field name with a space"}],
             "remember": rem(12)},
            {"type": "quiz", "title": "Predict the result", "ask": "Two orders have sales of 100 and 300. Their profits are 50 and 30. A calculated field is =Profit/Sales. What is the grand total?",
             "options": ["20%", "30%", "60%", "80%"], "answer": 0, "explain": "First the totals: a profit of 80 and sales of 400. Then the formula: 80 / 400 = 20%. The average of 50% and 10% is 30%, but that is not the real answer."},
            {"type": "fill", "ask": "The list has the fields Tickets sold, Income and Costs. Fill in the formula for the profit of each ticket: the profit divided by the tickets.",
             "code": ["=([[Income]]-[[Costs]])/[['Tickets sold']]"], "extra": ["B2", "Tickets sold"],
             "explain": "Income and Costs are one word each. Tickets sold has a space, so it needs single quotes."},
            {"type": "code", "title": "Your turn: profit by town",
             "html": "<p>Make a calculated field called <strong>Profit</strong>: the sales minus the costs. The pivot table then shows the profit for each town.</p>",
             "sheet": shop(ship, {"rows": ["Town"], "values": ["Sum of Sales"]}, heads=["Town", "Sales", "Costs"], widths={"A": 68, "B": 62, "C": 62}),
             "hint": "Click Calculated Field. The formula uses the names Sales and Costs.",
             "checks": [calc("Profit", "Sales-Costs", "Profit is the sales minus the costs"), pcell({"Town": "Leeds"}, "Sum of Profit", s1["Leeds"] - s2["Leeds"], f"The profit for Leeds is {num(s1['Leeds'] - s2['Leeds'])}")],
             "solution": ["Calculated field Profit = Sales-Costs"]},
            {"type": "code", "title": "Your turn: which advert works best?",
             "html": "<p>Odd Socks pays for three kinds of adverts. How much does the shop <strong>sell</strong> for each 1 that an advert <strong>costs</strong>?</p><p>Make a calculated field called <strong>Return</strong>: the sales divided by the <strong>Ad cost</strong>. Look at the name of that field!</p>",
             "sheet": shop(ads, {"rows": ["Advert"], "values": []}, heads=["Advert", "Sales", "Ad cost"], widths={"A": 72, "B": 62, "C": 72}),
             "hint": "Ad cost has a space, so it needs single quotes: 'Ad cost'.",
             "checks": [calc("Return", "Sales/'Ad cost'", "Return is the sales divided by the ad cost"), pcell({"Advert": "Email"}, "Sum of Return", a1["Email"] / a2["Email"], "Email brings in 8 for each 1 that it costs")],
             "solution": ["Calculated field Return = Sales/'Ad cost'"]},
            {"type": "code", "title": "Find the mistake: a loss everywhere",
             "html": "<p>This table says that Odd Socks lost money on every kind of sock. That is not true! The shop pays a <strong>10%</strong> fee on its sales, so it should keep <strong>90%</strong>. Fix the formula of the field <strong>Kept</strong>.</p>",
             "sheet": shop(tax, {"rows": ["Sock"], "values": ["Sum of Sales"], "then": ["Calculated field Kept = Sales*10%-Sales"]}, heads=["Sock", "Packs", "Sales"], widths={"A": 68, "B": 62, "C": 62}),
             "hint": "Click Calculated Field and choose Kept in the Field list. The sales come first. Then take away the fee: Sales*10%.",
             "checks": [calc("Kept", "Sales-Sales*10%", "Kept is the sales minus the fee"), pcell({"Sock": "Ankle"}, "Sum of Kept", t1["Ankle"] * .9, "The shop keeps 81 from the ankle socks")],
             "solution": ["Calculated field Kept = Sales-Sales*10%"]},
        ]}


def slicer(is_, label, to=None, field="Sock", **kw):
    return pc("slicer", label, field=field, **({"is_": is_} if is_ else {}), **({"to": to} if to else {}), **kw)


def slicer_lesson():
    sock = {k: tot(HALF, 3, lambda r, k=k: r[1] == k) for k in PRICE}
    assert sock == {"Ankle": 171, "Knee": 121, "Sport": 216} and sum(sock.values()) == 508, sock
    ank = months([r for r in HALF if r[1] == "Ankle"])
    aut = by(AUT, 1, 3)
    town = [["Leeds", "Ankle", "Card", "72"], ["York", "Sport", "Cash", "48"], ["Hull", "Knee", "Card", "55"], ["Leeds", "Sport", "Card", "84"], ["York", "Ankle", "Card", "27"], ["Hull", "Ankle", "Cash", "36"], ["Leeds", "Knee", "Cash", "44"], ["York", "Knee", "Card", "33"], ["Hull", "Sport", "Card", "60"]]
    tw = by(town, 0, 3)
    assert tw == {"Hull": 151, "Leeds": 200, "York": 108}, tw
    TW, TH = {"A": 68, "B": 68, "C": 62, "D": 62}, ["Town", "Sock", "Paid", "Sales"]
    two = {"rows": ["Sock"], "values": ["Sum of Sales"], "then": ["Pivot table 2 from A1:D10", "Pivot table 2: Pivot rows: Paid", "Pivot table 2: Pivot values: Sum of Sales", "Slicer Town"]}
    leeds = by([r for r in town if r[0] == "Leeds"], 2, 3)
    assert leeds == {"Card": 156, "Cash": 44}, leeds
    why = [["Too small", "Ankle", "4"], ["Colour", "Knee", "2"], ["Too small", "Sport", "3"], ["Late", "Ankle", "1"], ["Too small", "Ankle", "5"], ["Late", "Knee", "2"], ["Colour", "Sport", "1"], ["Too small", "Knee", "2"]]
    small = by([r for r in why if r[0] == "Too small"], 1, 2)
    assert small == {"Ankle": 9, "Knee": 2, "Sport": 3}, small
    return {
        "id": "slicers", "title": "Slicers",
        "summary": "Filter pivot tables with big, clear buttons, and control two pivot tables with one slicer.",
        "steps": [
            {"type": "learn", "title": "A filter that you can see",
             "html": "<p>A filter works well, but it hides in a small menu. Other people do not notice it. A <strong>slicer</strong> puts the choices on the sheet as buttons.</p><!--term-->"
                     "<ol><li>Click <strong>Slicer</strong> above the sheet. Tick <strong>Sock</strong> and click <strong>OK</strong>.</li><li>In the slicer, click <strong>Ankle</strong>. Look at the pivot table.</li><li>Click <strong>Sport</strong>. The numbers change at once.</li></ol>",
             "terms": [term("Slicer")],
             "image": img("slicer-buttons", "A slicer called Sock has three buttons. Ankle is blue, so the pivot table shows only the ankle socks: Jan 45, Mar 63, Apr 36, Jun 27 and a total of 171"),
             "sheet": shop(HALF, {"rows": ["Date"], "values": ["Sum of Sales"], "then": ["Group Date by Months"]}, adv=["slicer"]),
             "excel": SLICE_BOX,
             "after": f"<p>Ankle socks sold <strong>{num(sock['Ankle'])}</strong> and sport socks sold <strong>{num(sock['Sport'])}</strong>. Some months are gone, because nobody bought that kind of sock then.</p>",
             "cheat": [{"code": "Insert > Slicer", "say": "Add a box of buttons that filters a pivot table"}],
             "remember": rem(13)},
            {"type": "learn", "title": "Two buttons, or all of them",
             "html": "<p>One click chooses one button. Do you want two? Use the small buttons at the top of the slicer.</p><!--term--><!--term-->"
                     "<ol><li>The slicer shows only <strong>Ankle</strong>. Click <strong>Multi-Select</strong>, the button with two ticks.</li><li>Click <strong>Knee</strong>. Now both are blue.</li><li>Click <strong>Clear Filter</strong>, the button with the red cross. Everything is back.</li></ol>",
             "terms": [term("Multi-Select"), term("Clear Filter")],
             "image": img("slicer-multi-select", "Two slicers. In the first one, Multi-Select is on, and Ankle and Knee are blue: 171 + 121 = 292. In the second one, Clear Filter was clicked, so all three buttons are blue: 508"),
             "sheet": shop(HALF, {"rows": ["Date"], "values": ["Sum of Sales"], "then": ["Group Date by Months", "Slicer Sock", "Slicer Sock shows Ankle"]}, adv=["slicer"]),
             "excel": MULTI_BOX,
             "after": f"<p>Ankle and knee socks together sold <strong>{num(sock['Ankle'] + sock['Knee'])}</strong>. After Clear Filter, the total is <strong>508</strong> again.</p>"},
            {"type": "quiz", "ask": "A slicer has the buttons Red, Blue and Green. Only Blue is coloured in. What does the pivot table show?",
             "options": ["Only the rows for Blue", "Everything except Blue", "Red, Blue and Green", "Nothing"], "answer": 0, "explain": "The coloured buttons are the ones that are chosen."},
            {"type": "learn", "title": "One slicer, two pivot tables",
             "html": "<p>There are two pivot tables under this list. The first one shows the sales of each <strong>sock</strong>. The second one shows how people <strong>paid</strong>. The slicer <strong>Town</strong> controls only the first one.</p><!--term-->"
                     "<ol><li>In the slicer, click <strong>Leeds</strong>. Only PivotTable1 changes.</li><li>Click <strong>Report Connections</strong> under the slicer. Tick <strong>PivotTable2</strong> as well. Click <strong>OK</strong>.</li><li>Look at PivotTable2. Now it shows Leeds too.</li></ol>",
             "terms": [term("Report Connections")],
             "image": img("slicer-two-tables", "One slicer called Town with arrows to two pivot tables. Leeds is chosen, and both pivot tables have a grand total of 200"),
             "sheet": shop(town, two, heads=TH, widths=TW, adv=["slicer"]),
             "excel": LINK_BOX,
             "after": f"<p>Both grand totals are <strong>{num(tw['Leeds'])}</strong>. In Leeds, <strong>{num(leeds['Card'])}</strong> was paid by card and <strong>{num(leeds['Cash'])}</strong> in cash. If the two totals are different, one table is not connected.</p>",
             "remember": rem(14)},
            {"type": "quiz", "title": "Predict the result", "ask": "A sheet has three pivot tables. One slicer is connected to two of them. You click a button in the slicer. How many pivot tables change?",
             "options": ["2", "1", "3", "0"], "answer": 0, "explain": "A slicer filters only the pivot tables that are ticked in Report Connections."},
            {"type": "learn", "title": "The slicer is gone, but the filter is not",
             "html": "<p>The slicer shows only <strong>Knee</strong>, and the total is 88. Somebody does not like the slicer and deletes it. What happens to the total?</p>"
                     "<ol><li>Click <strong>Delete slicer</strong>. The total is still 88!</li><li>Click <strong>Slicer</strong>, tick <strong>Sock</strong> and click <strong>OK</strong>. The slicer still shows only Knee.</li><li>Click <strong>Clear Filter</strong> first. Then click <strong>Delete slicer</strong>.</li></ol>",
             "image": img("slicer-delete-filter-stays", "Two ways to take away a slicer. Delete it at once: the total stays 88, which is wrong. Clear the filter first and then delete it: the total is 457"),
             "sheet": shop(AUT, {"rows": ["Date"], "values": ["Sum of Sales"], "then": ["Group Date by Months", "Slicer Sock", "Slicer Sock shows Knee"]}, adv=["slicer"]),
             "excel": DEL_BOX,
             "after": f"<p>The real total is <strong>{num(sum(aut.values()))}</strong>. A hidden filter is dangerous: the table looks complete, but it is not.</p>",
             "remember": rem(15)},
            {"type": "quiz", "ask": "Your manager says: \"Half of the sales are missing in this pivot table!\" The list is complete. What do you check first?",
             "options": ["Is a slicer button still on?", "Is the printer on?", "Is the chart too small?", "Is the font too big?"], "answer": 0, "explain": "A slicer hides numbers, but it never deletes them. Click Clear Filter and look again.",
             "remember": rem(16)},
            {"type": "fill", "ask": "Match each job with the right button.",
             "code": ["Choose two towns: [[Multi-Select]]", "Show every town again: [[Clear Filter]]", "Control another pivot table: [[Report Connections]]"], "extra": ["Refresh", "Ungroup"],
             "explain": "Refresh reads the list again, and Ungroup is for dates and numbers."},
            {"type": "code", "title": "Your turn: why did the socks come back?",
             "html": "<p>The pivot table shows how many packs customers sent back. Add a slicer for <strong>Reason</strong>. Then show only the packs that were <strong>Too small</strong>.</p>",
             "sheet": shop(why, {"rows": ["Sock"], "values": ["Sum of Packs"]}, heads=["Reason", "Sock", "Packs"], widths={"A": 84, "B": 68, "C": 62}, adv=["slicer"]),
             "hint": "Click Slicer and tick Reason. Then click the button Too small in the slicer.",
             "checks": [slicer(["Too small"], "There is a slicer for Reason, and it shows only Too small", field="Reason"), pcell({}, "Sum of Packs", sum(small.values()), f"The grand total is {num(sum(small.values()))}")],
             "solution": ["Slicer Reason", "Slicer Reason shows Too small"]},
            {"type": "code", "title": "Your turn: two towns, two tables",
             "html": "<p>Here are the two pivot tables again. The slicer controls only PivotTable1.</p><ol><li>Connect the slicer to <strong>both</strong> pivot tables.</li><li>Show <strong>Hull</strong> and <strong>York</strong> together.</li></ol>",
             "sheet": shop(town, two, heads=TH, widths=TW, adv=["slicer"]),
             "hint": "Use Report Connections first. Then turn on Multi-Select and turn off Leeds.",
             "checks": [slicer(None, "The slicer controls both pivot tables", [1, 2], "Town"), slicer(["Hull", "York"], "The slicer shows Hull and York", field="Town"), pcell({}, "Sum of Sales", tw["Hull"] + tw["York"], f"The total of PivotTable2 is {num(tw['Hull'] + tw['York'])}") | {"table": 2}],
             "solution": ["Connect slicer Town to 1, 2", "Slicer Town shows Hull, York"]},
            {"type": "code", "title": "Find the mistake: the missing sales",
             "html": f"<p>The owner knows that the shop sold <strong>{num(sum(aut.values()))}</strong> in the autumn. This pivot table says <strong>{num(aut['Ankle'] + aut['Knee'])}</strong>. Nothing is wrong with the list. Fix the total, but <strong>keep</strong> the slicer.</p>",
             "sheet": shop(AUT, {"rows": ["Date"], "values": ["Sum of Sales"], "then": ["Group Date by Months", "Slicer Sock", "Slicer Sock shows Ankle, Knee"]}, adv=["slicer"]),
             "hint": "Look at the buttons in the slicer. One of them is white. Which small button shows everything again?",
             "checks": [slicer("all", "The slicer is still there and shows everything"), pcell({}, "Sum of Sales", sum(aut.values()), "The grand total is 457")],
             "solution": ["Slicer Sock shows all"]},
        ]}


def chart_lesson():
    m = months(AUT)
    sport = months([r for r in AUT if r[1] == "Sport"])
    assert sport == {"Sep": 24, "Oct": 60, "Nov": 96}, sport
    q = [tot(HALF, 3, lambda r: month(r) <= 3), tot(HALF, 3, lambda r: month(r) > 3)]
    knee = [r for r in AUT if r[1] == "Knee"]
    assert AUT[2][1] == "Knee" and AUT[2][3] == "44" and tot(knee, 3) == 88, knee
    ads = [["Email", "96"], ["Poster", "54"], ["Email", "120"], ["Video", "210"], ["Poster", "38"], ["Video", "150"]]
    year = [["15/01/2026", "120"], ["20/02/2026", "90"], ["11/04/2026", "150"], ["06/05/2026", "110"], ["08/07/2026", "95"], ["19/08/2026", "130"], ["02/10/2026", "160"], ["14/11/2026", "210"], ["05/12/2026", "240"]]
    q4 = tot(year, 1, lambda r: month(r) > 9)
    post = [["Hull", "P1", "6"], ["York", "P2", "7"], ["Leeds", "P3", "5"], ["York", "P4", "58"], ["Hull", "P5", "8"], ["Leeds", "P6", "6"], ["York", "P7", "6"], ["Hull", "P8", "7"]]
    cost = by(post, 0, 2)
    assert cost == {"Hull": 21, "Leeds": 11, "York": 71}, cost
    chart = {"type": "column", "title": "Autumn sales"}
    return {
        "id": "pivot-chart-styles-and-drill-down", "title": "Pivot Chart Styles and Drill Down",
        "summary": "Give a pivot chart a clean look, open and close the detail, and see the rows behind any number.",
        "steps": [
            {"type": "learn", "title": "A new look with one click",
             "html": "<p>You do not have to colour a chart piece by piece. A <strong>chart style</strong> changes the background, the lines and the colours together.</p><!--term-->"
                     "<ol><li>Under the pivot table, find <strong>Chart Styles</strong>. Click <strong>Style 2</strong>.</li><li>Try Style 3 and Style 4 as well. The numbers never change.</li><li>Which one is easy to read on paper? A dark background uses a lot of ink.</li></ol>",
             "terms": [term("Chart style")],
             "image": img("chart-style-same-numbers", "The same column chart with sales of 95, 143 and 219, in a light style and in a dark style"),
             "sheet": shop(AUT, {"rows": ["Date"], "values": ["Sum of Sales"], "chart": chart, "then": ["Group Date by Months"]}),
             "excel": STYLE_BOX,
             "after": "<p>A style changes only the look. Choose one style and use it for every chart in the same report.</p>",
             "cheat": [{"code": "Design > Chart Styles", "say": "Change the look of the whole chart"}]},
            {"type": "learn", "title": "The grey buttons",
             "html": "<p>A pivot chart has a button for each of its fields. You can filter with them, but on paper they are only in the way.</p><!--term-->"
                     "<ol><li>Next to <strong>Field buttons</strong>, click <strong>Sock</strong>. Leave only <strong>Sport</strong> ticked and click <strong>OK</strong>.</li><li>Look at the chart and at the pivot table. Both show only sport socks.</li><li>Now click <strong>Field Buttons</strong> to hide the grey buttons. The filter still works.</li></ol>",
             "terms": [term("Field buttons")],
             "image": img("field-buttons-hide", "On the left, a chart with grey field buttons on it. On the right, the same chart without the buttons. It is ready to print"),
             "sheet": shop(AUT, {"rows": ["Date"], "filters": ["Sock"], "values": ["Sum of Sales"], "chart": chart, "then": ["Group Date by Months"]}),
             "excel": BUTTON_BOX,
             "after": f"<p>Sport socks sold <strong>{num(sport['Sep'])}</strong>, <strong>{num(sport['Oct'])}</strong> and <strong>{num(sport['Nov'])}</strong>. The title still says \"Autumn sales\", so tell your reader that a filter is on.</p>",
             "remember": rem(17, 20)},
            {"type": "quiz", "ask": "You filter a pivot table so that it shows only 2026. What does its pivot chart show?",
             "options": ["Only 2026", "Every year", "An error", "The last chart that you saved"], "answer": 0, "explain": "The chart draws the pivot table. It cannot show anything else."},
            {"type": "learn", "title": "Open and close",
             "html": "<p>This pivot table has quarters, with the months under them. Your manager wants the short version. You want the long version. You can have both!</p><!--term--><!--term-->"
                     "<ol><li>Click the small <strong>\u2212</strong> in front of <strong>Qtr1</strong>. Its three months are hidden.</li><li>Click <strong>Collapse Field</strong>. Now both quarters are closed, and the chart has only two columns.</li><li>Click the <strong>+</strong> in front of <strong>Qtr2</strong>. Its months are back, in the chart too.</li></ol>",
             "terms": [term("Expand"), term("Collapse")],
             "image": img("expand-and-collapse", f"On the left, both quarters are closed: Qtr1 {num(q[0])} and Qtr2 {num(q[1])}. On the right, Qtr2 is open and shows April 108, May 55 and June 135"),
             "sheet": shop(HALF, {"rows": ["Date"], "values": ["Sum of Sales"], "chart": {"type": "column", "title": "Sales by quarter"}, "then": ["Group Date by Months, Quarters"]}, adv=["drill"]),
             "excel": OPEN_BOX,
             "after": f"<p>Quarter 1 stays <strong>{num(q[0])}</strong> and Quarter 2 stays <strong>{num(q[1])}</strong>. You hide only the detail, and the totals do not change.</p>",
             "remember": rem(18)},
            {"type": "learn", "title": "What is behind this number?",
             "html": "<p>Knee socks sold 88. Which orders make that number? Ask the pivot table.</p><!--term-->"
                     "<ol><li>Double-click the number <strong>88</strong>. On a phone, tap 88 and then <strong>Show Details</strong>.</li><li>A new sheet opens at the bottom. It lists the orders for knee socks.</li><li>Now change <strong>D4</strong> in your list from 44 to <strong>50</strong>. Look at the new sheet: it still says 44.</li></ol>",
             "terms": [term("Show Details")],
             "image": img("show-details", "A double-click on the number 88 opens a new sheet with three orders for knee socks: 44, 11 and 33"),
             "sheet": shop(AUT, {"rows": ["Sock"], "values": ["Sum of Sales"]}, adv=["drill"]),
             "excel": DETAIL_BOX,
             "after": f"<p>Three orders make the number: 44 + 11 + 33 = <strong>{num(tot(knee, 3))}</strong>. The new sheet is a copy of those rows. It has no link to your list.</p>",
             "cheat": [{"code": "Double-click a number", "say": "Show Details: list the rows behind it on a new sheet"}],
             "remember": rem(19)},
            {"type": "quiz", "title": "Predict the result", "ask": "A pivot table counts the orders. It shows Hull 4, Leeds 6 and a grand total of 10. You double-click the 6. How many orders are on the new sheet?",
             "options": ["6", "10", "4", "1"], "answer": 0, "explain": "Show Details lists only the rows behind the number that you double-click."},
            {"type": "fill", "ask": "Which tool do you need for each job?",
             "code": ["Hide the months under every quarter: [[Collapse Field]]", "List the orders behind one number: [[Show Details]]", "Give the whole chart new colours: [[Chart Styles]]"], "extra": ["Field Buttons", "Expand Field"],
             "explain": "Expand Field shows the months again. Field Buttons are for filters on the chart."},
            {"type": "code", "title": "Your turn: a chart for the wall",
             "html": "<p>Odd Socks wants to print a chart of its adverts.</p><ol><li>Make a <strong>column</strong> pivot chart from the pivot table.</li><li>Give it the title <strong>Sales by advert</strong>.</li><li>Choose any style <strong>except Style 1</strong>.</li><li>Hide the field buttons.</li></ol>",
             "sheet": shop(ads, {"rows": ["Advert"], "values": ["Sum of Sales"]}, heads=["Advert", "Sales"], widths={"A": 72, "B": 62}),
             "hint": "Click PivotChart first. The title is in + Elements. Chart Styles and Field Buttons are above the chart.",
             "checks": [pc("chart", "There is a column chart with the title Sales by advert", kind="column", title="Sales by advert"), pc("chart", "The chart has a new style", style="new"), pc("chart", "The field buttons are hidden", buttons=False)],
             "solution": ["Pivot chart: Column", "Pivot chart title: Sales by advert", "Pivot chart style 3", "Pivot chart field buttons: off"]},
            {"type": "code", "title": "Your turn: only the last quarter",
             "html": "<p>The table shows the visits to the website. The owner wants <strong>one</strong> row for each quarter, but the months of <strong>Quarter 4</strong> must show.</p>",
             "sheet": shop(year, {"rows": ["Date"], "values": ["Sum of Visits"], "then": ["Group Date by Months, Quarters"]}, heads=["Date", "Visits"], widths={"A": 98, "B": 64}, adv=["drill"]),
             "hint": "Click Collapse Field to close every quarter. Then click the + in front of Qtr4.",
             "checks": [pc("open", "Quarters 1, 2 and 3 are closed, and Quarter 4 is open", field="Quarters (Date)", open=["Qtr4"], shut=["Qtr1", "Qtr2", "Qtr3"]), pcell({"Quarters (Date)": "Qtr4"}, "Sum of Visits", q4, f"Quarter 4 has {num(q4)} visits")],
             "solution": ["Collapse Quarters (Date)", "Expand Quarters (Date): Qtr4"]},
            {"type": "code", "title": "Find the mistake: expensive York",
             "html": f"<p>Sending parcels to York cost <strong>{num(cost['York'])}</strong>. That is much more than the other towns. Somebody typed one cost wrong.</p><ol><li>Use <strong>Show Details</strong> on the York number to see its parcels.</li><li>One cost is almost ten times too big: it should be <strong>5</strong>. Correct it in the <strong>list</strong>, not in the copy.</li><li>Click <strong>Refresh</strong>.</li></ol>",
             "sheet": shop(post, {"rows": ["Town"], "values": ["Sum of Cost"]}, heads=["Town", "Parcel", "Cost"], widths={"A": 68, "B": 68, "C": 58}, adv=["drill"]),
             "hint": "Parcel P4 is in row 5 of the list, so change C5.",
             "checks": [pc("details", "The new sheet lists the 3 parcels for York", at={"Town": "York"}, rows=3), pc("fresh", "The pivot table is up to date"), pcell({"Town": "York"}, "Sum of Cost", cost["York"] - 53, f"York costs {num(cost['York'] - 53)} now")],
             "solution": ["Show Details of Sum of Cost: Town = York", "C5: 5", "Refresh the pivot table"]},
        ]}


# ---------- The project ----------
GOLF_HEAD = ["Date", "Course", "Players", "Takings", "Costs"]
GOLF = [[f"{d.split('/')[0]:0>2}/{d.split('/')[1]:0>2}/2026", c, str(p), str(p * (14 if c == "Space" else 12)), str(k)] for d, c, p, k in (
    ("4/4", "Jungle", 4, 20), ("11/4", "Pirate", 6, 30), ("18/4", "Space", 2, 15), ("25/4", "Jungle", 8, 38), ("2/5", "Pirate", 5, 27), ("9/5", "Space", 7, 40), ("16/5", "Jungle", 3, 18), ("30/5", "Pirate", 10, 45),
    ("6/6", "Space", 4, 25), ("13/6", "Jungle", 6, 28), ("20/6", "Pirate", 2, 16), ("27/6", "Space", 9, 50), ("4/7", "Jungle", 12, 52), ("11/7", "Pirate", 8, 38), ("18/7", "Space", 6, 34), ("25/7", "Jungle", 5, 24),
    ("1/8", "Pirate", 11, 50), ("8/8", "Space", 10, 54), ("15/8", "Jungle", 7, 32), ("29/8", "Pirate", 4, 24), ("5/9", "Space", 3, 21), ("12/9", "Jungle", 10, 44), ("19/9", "Pirate", 7, 34), ("26/9", "Space", 8, 45))]
SIZES = [("1-4", 1, 4), ("5-8", 5, 8), ("9-12", 9, 12)]


def golf(k, course=None, size=None, months_=None):
    """The total of column k (3 Takings, 4 Costs) of the bookings that match."""
    return tot(GOLF, k, lambda r: (not course or r[1] == course) and (not size or size[1] <= int(r[2]) <= size[2]) and (not months_ or month(r) in months_))


def project():
    m = months(GOLF)
    size = {s[0]: (golf(3, size=s), golf(3, size=s) - golf(4, size=s)) for s in SIZES}
    T0, P0 = golf(3), golf(3) - golf(4)
    assert list(m.values()) == [244, 314, 278, 384, 404, 358] and T0 == 1982 and P0 == 1178, (m, T0, P0)
    assert size == {"1-4": (282, 143), "5-8": (918, 548), "9-12": (782, 487)}, size
    marg = {k: p / t for k, (t, p) in size.items()}
    assert [f"{x * 100:.1f}" for x in [*marg.values(), P0 / T0, sum(marg.values()) / 3]] == ["50.7", "59.7", "62.3", "59.4", "57.6"], marg
    sp, spp = golf(3, "Space"), golf(3, "Space") - golf(4, "Space")
    assert (sp, spp, f"{spp / sp * 100:.1f}") == (686, 402, "58.6")
    Q2, Q3 = golf(3, months_=(4, 5, 6)), golf(3, months_=(7, 8, 9))
    space3 = [r for r in GOLF if r[1] == "Space" and month(r) > 6]
    assert (Q2, Q3) == (836, 1146) and [r[3] for r in space3] == ["84", "140", "42", "112"] and tot(space3, 3) == 378
    GW = {"A": 98, "B": 70, "C": 68, "D": 72, "E": 62}

    def g(then, rows=("Date",), values=("Sum of Takings",), adv=("slicer", "drill")):
        return shop(GOLF, {"rows": list(rows), "values": list(values), "then": then} if then is not None else None, heads=GOLF_HEAD, extra_rows=1, widths=GW, adv=list(adv))
    t2 = lambda *lines: ["Pivot table 2: " + x for x in lines]
    BYM, THREE = ["Group Date by Months"], ("Sum of Takings", "Sum of Takings", "Sum of Takings")
    AS = ["Show Sum of Takings2 as % of Grand Total", "Show Sum of Takings3 as Running Total In Date"]
    SIZE2 = ["Pivot table 2 from A1:E25", *t2("Pivot rows: Players", "Pivot values: Sum of Takings", "Group Players from 1 to 12 by 4")]
    PROF, MARG = t2("Calculated field Profit = Takings-Costs"), t2("Calculated field Margin = Profit/Takings", "Pivot value format Sum of Margin: Percentage")
    LINK = ["Slicer Course", "Connect slicer Course to 1, 2"]
    CH = ["Slicer Course shows all", "Group Date by Months, Quarters", "Collapse Quarters (Date)", "Pivot chart: Column", "Pivot chart title: Takings by quarter", "Pivot chart style 3", "Pivot chart field buttons: off"]
    QF = "Quarters (Date)"
    return {
        "id": "moonlight-mini-golf", "title": "Quiz and Project: Moonlight Mini Golf",
        "summary": "Check the whole section with a quiz, then build a dashboard for the manager of a mini golf centre.",
        "steps": [
            {"type": "learn", "title": "Section 7 in a nutshell",
             "html": "<ul><li><strong>Group</strong> turns many dates or numbers into a few rows.</li><li><strong>Show Values As</strong> shows a percentage, a running total or a difference.</li><li>A <strong>calculated field</strong> makes a new field from a formula.</li>"
                     "<li>A <strong>slicer</strong> filters one or more pivot tables with buttons.</li><li><strong>Expand</strong>, <strong>Collapse</strong> and <strong>Show Details</strong> take you from the total to the detail.</li></ul><p>Put these tools together, and you have a dashboard.</p><!--term-->",
             "terms": [term("Dashboard")],
             "image": img("dashboard-parts", "A dashboard on one sheet: a slicer at the top left, two pivot tables beside it and a chart under them. Each part answers one question"),
             "remember": rem(21)},
            {"type": "quiz", "ask": "A list has orders from three years. You want one row for each month of each year. How do you group the dates?",
             "options": ["By Months and Years", "By Months only", "By Years only", "By Quarters only"], "answer": 0, "explain": "With Months only, the same month of all three years goes in one row."},
            {"type": "quiz", "ask": "You want to see each town's sales as a part of all the sales. What do you change?",
             "options": ["Show Values As", "Summarize Values By", "The chart style", "The slicer"], "answer": 0, "explain": "Choose % of Grand Total in Show Values As. The calculation is still Sum."},
            {"type": "quiz", "title": "Predict the result", "ask": "A calculated field is =Profit/Sales. Row 1 has a profit of 20 and sales of 100. Row 2 has a profit of 30 and sales of 400. What does the grand total show?",
             "options": ["10%", "13.75%", "27.5%", "50%"], "answer": 0, "explain": "Excel adds first: a profit of 50 and sales of 500. Then it divides: 50 / 500 = 10%."},
            {"type": "quiz", "ask": "You click a slicer button. One pivot table changes, and the other one does not. Both use the same list. What do you do?",
             "options": ["Tick both in Report Connections", "Refresh the second pivot table", "Delete the slicer", "Group the dates again"], "answer": 0, "explain": "A slicer controls only the pivot tables that it is connected to.",
             "remember": rem(22)},
            {"type": "quiz", "ask": "You double-click a number in a pivot table and correct a mistake on the new sheet. What happens to the pivot table?",
             "options": ["Nothing, because the sheet is a copy", "It changes at once", "It changes after Refresh", "It shows an error"], "answer": 0, "explain": "Correct the mistake in the list. Then refresh."},
            {"type": "quiz", "ask": "What is the best first step when you plan a dashboard?",
             "options": ["Ask what the reader wants to know", "Choose the colours", "Make as many charts as you can", "Hide the field buttons"], "answer": 0, "explain": "The questions tell you which tables and charts you need."},
            {"type": "code", "title": "Project, part 1: takings by month",
             "html": "<p><strong>Moonlight Mini Golf.</strong> A mini golf centre has 3 courses. The manager wants one sheet that shows which course and which group size make the most money. The list has 24 group bookings, from April to September 2026.</p><p>Make a pivot table that shows the total <strong>Takings</strong> for each <strong>month</strong>.</p>",
             "sheet": g(None),
             "hint": "Click a cell in the list, then PivotTable and OK. Put Date in Rows and Takings in Values. Then group the dates by Months.",
             "checks": [grouped("Date", ["Months"], "The dates are grouped by Months"), pcell({"Date": "Aug"}, "Sum of Takings", m["Aug"], "August has takings of 404"), pcell({}, "Sum of Takings", T0, "The grand total is 1982")],
             "solution": ["Pivot table from A1:E25", "Pivot rows: Date", "Pivot values: Sum of Takings", *BYM]},
            {"type": "code", "title": "Project, part 2: shares and a running total",
             "html": "<p>Which month was the best, and how fast did the money come in?</p><ol><li>Add <strong>Takings</strong> to Values two more times.</li><li>Show <strong>Sum of Takings2</strong> as <strong>% of Grand Total</strong>.</li><li>Show <strong>Sum of Takings3</strong> as a <strong>running total</strong> in Date.</li></ol>",
             "sheet": g(BYM),
             "hint": "Use the arrow beside Takings in the field list, then Add to Values. The other two steps are in Value Field Settings.",
             "checks": [shown("Sum of Takings2", "% of Grand Total", "The second value is the share of each month"), shown("Sum of Takings3", "Running Total In", "The third value is a running total", base="Date"), pcell({"Date": "Sep"}, "Sum of Takings3", T0, "In September, the running total is 1982")],
             "solution": ["Pivot values: " + ", ".join(THREE), *AS]},
            {"type": "code", "title": "Project, part 3: small, medium and big groups",
             "html": "<p>Now a <strong>second</strong> pivot table. It goes under the first one.</p><ol><li>Click a cell in the list, then <strong>PivotTable</strong> and <strong>OK</strong>.</li><li>Put <strong>Players</strong> in <strong>Rows</strong> and <strong>Takings</strong> in <strong>Values</strong>.</li><li>Group the players from <strong>1</strong> to <strong>12</strong>, by <strong>4</strong>.</li></ol>",
             "sheet": g(BYM + AS, values=THREE),
             "hint": "Players is a number, so the tick puts it in Values. Use its arrow and choose Add to Rows. Then click a number of players, and Group Selection.",
             "checks": [grouped("Players", {"from": 1, "to": 12, "by": 4}, "PivotTable2 groups the players from 1 to 12 by 4") | {"table": 2}, *[pcell({"Players": k}, "Sum of Takings", v[0], f"Groups of {k} players: {num(v[0])}") | {"table": 2} for k, v in size.items()]],
             "solution": SIZE2},
            {"type": "code", "title": "Project, part 4: profit",
             "html": "<p>Big takings are good, but the manager wants to know the <strong>profit</strong>. In <strong>PivotTable2</strong>, make a calculated field called <strong>Profit</strong>: the takings minus the costs.</p>",
             "sheet": g(BYM + AS + SIZE2, values=THREE),
             "hint": "Click a number in PivotTable2 first. Then click Calculated Field. The formula is =Takings-Costs.",
             "checks": [calc("Profit", "Takings-Costs", "Profit is the takings minus the costs") | {"table": 2}, pcell({}, "Sum of Profit", P0, f"PivotTable2 shows a total profit of {num(P0)}") | {"table": 2}],
             "solution": PROF},
            {"type": "code", "title": "Project, part 5: margin",
             "html": f"<p>What part of the takings is profit? In <strong>PivotTable2</strong>, make a calculated field called <strong>Margin</strong>: the profit divided by the takings. Show it as a <strong>percentage</strong>.</p><p>Then look at the grand total. It is not the average of the three rows!</p>",
             "sheet": g(BYM + AS + SIZE2 + PROF, values=THREE),
             "hint": "Click a number in PivotTable2, then Calculated Field: =Profit/Takings. The number format is in Value Field Settings.",
             "checks": [calc("Margin", "Profit/Takings", "Margin is the profit divided by the takings") | {"table": 2}, pcell({"Players": "9-12"}, "Sum of Margin", marg["9-12"], "The biggest groups have the best margin: 62.28%") | {"table": 2}, pcell({}, "Sum of Margin", P0 / T0, "The margin of all the bookings is 59.43%") | {"table": 2}],
             "solution": MARG},
            {"type": "code", "title": "Project, part 6: one slicer for everything",
             "html": "<p>The manager wants to look at one course at a time.</p><ol><li>Add a slicer for <strong>Course</strong>.</li><li>Connect it to <strong>both</strong> pivot tables.</li><li>Show only <strong>Space</strong>.</li></ol>",
             "sheet": g(BYM + AS + SIZE2 + PROF + MARG, values=THREE),
             "hint": "Click Slicer and tick Course. Then use Report Connections under the slicer.",
             "checks": [slicer(None, "The slicer controls both pivot tables", [1, 2], "Course"), slicer(["Space"], "The slicer shows only Space", field="Course"), pcell({}, "Sum of Takings", sp, f"PivotTable1: Space has takings of {num(sp)}"), pcell({}, "Sum of Profit", spp, f"PivotTable2: Space has a profit of {num(spp)}") | {"table": 2}],
             "solution": [*LINK, "Slicer Course shows Space"]},
            {"type": "code", "title": "Project, part 7: the chart",
             "html": "<p>A picture is faster than a table. PivotTable1 shows only the takings now, so the chart stays simple.</p><ol><li>Clear the filter of the slicer.</li><li>In PivotTable1, group the dates by <strong>Months</strong> and <strong>Quarters</strong>. Then <strong>collapse</strong> the quarters.</li><li>Make a <strong>column</strong> pivot chart with the title <strong>Takings by quarter</strong>.</li><li>Choose a new style and hide the field buttons.</li></ol>",
             "sheet": g(BYM + SIZE2 + PROF + MARG + LINK + ["Slicer Course shows Space"]),
             "hint": "Click a month in PivotTable1 before you use Group Selection, Collapse Field and PivotChart. The buttons work for the pivot table that you clicked last.",
             "checks": [slicer("all", "The slicer shows every course", field="Course"), pc("open", "Both quarters are closed", field=QF, shut=["Qtr2", "Qtr3"]), pcell({QF: "Qtr3"}, "Sum of Takings", Q3, "Quarter 3 has takings of 1146"), pc("chart", "The chart is a column chart with the title Takings by quarter", kind="column", title="Takings by quarter"),
                        pc("chart", "The chart has a new style and no field buttons", style="new", buttons=False)],
             "solution": CH},
            {"type": "code", "title": "Project, part 8: open Quarter 3",
             "html": "<p>Quarter 3 was the better one. The manager asks: \"Which month was the best?\" Open <strong>Quarter 3</strong> to see its months, but keep Quarter 2 closed. The chart changes too.</p>",
             "sheet": g(BYM + SIZE2 + PROF + MARG + LINK + CH),
             "hint": "Click the + in front of Qtr3 in PivotTable1.",
             "checks": [pc("open", "Quarter 3 is open, and Quarter 2 is closed", field=QF, open=["Qtr3"], shut=["Qtr2"]), pcell({QF: "Qtr3", "Date": "Aug"}, "Sum of Takings", m["Aug"], "August is the best month: 404")],
             "solution": ["Expand Quarters (Date): Qtr3"]},
            {"type": "code", "title": "Project, part 9: the rows behind the number",
             "html": "<p>Last question: which bookings make the number for the Space course in Quarter 3?</p><ol><li>In the slicer, choose <strong>Space</strong>.</li><li>In PivotTable1, use <strong>Show Details</strong> on the number beside <strong>Qtr3</strong>.</li></ol>",
             "sheet": g(BYM + SIZE2 + PROF + MARG + LINK + CH + ["Expand Quarters (Date): Qtr3"]),
             "hint": "Double-click the number beside Qtr3. On a phone, tap it and then Show Details.",
             "checks": [slicer(["Space"], "The slicer shows only Space", field="Course"), pcell({QF: "Qtr3"}, "Sum of Takings", tot(space3, 3), f"Space has takings of {num(tot(space3, 3))} in Quarter 3"), pc("details", "The new sheet lists the 4 bookings: 84, 140, 42 and 112", at={QF: "Qtr3"}, rows=4)],
             "solution": ["Slicer Course shows Space", "Show Details of Sum of Takings: Quarters (Date) = Qtr3"]},
        ]}


def main():
    data = {"lessons": [group_lesson(), show_lesson(), calc_lesson(), slicer_lesson(), chart_lesson(), project()]}
    balance(data["lessons"])
    used = [(t["word"], t["say"]) for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(said) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-7.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-7.json", sum(len(x["steps"]) for x in data["lessons"]), "steps", sum(s["type"] == "code" for x in data["lessons"] for s in x["steps"]), "tasks")


if __name__ == "__main__":
    main()
