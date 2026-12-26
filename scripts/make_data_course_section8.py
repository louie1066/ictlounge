"""Data Analysis Basic, Section 8 Build a Dashboard: section-8.json and notes-8.json. Run: python3 scripts/make_data_course_section8.py
Pictures: scripts/make_data_course_pics.py 8. Practice files: scripts/make_data_course_practice.py 8. The two pivot tables, their charts and the slicer come from js/excel-pivot.js and js/excel-pivot-dash.js.
The menu paths are the ones in Excel Advanced Section 7 and Excel Expert Section 7."""
from data_course_lib import *  # noqa: F403

T = {
    "Dashboard": ("One page with the most important numbers and charts for one reader.", "The manager's Monday page"),
    "KPI": ("Key performance indicator: a number that shows if things go well.", "Trips this week: 500"),
    "PivotChart": ("A chart that is drawn from a PivotTable and changes with it.", "Trips for each station"),
    "Report Connections": ("The list where you choose which PivotTables a slicer filters.", "Rider filters PivotTable1 and PivotTable2"),
    "Source note": ("A small line that says where the data comes from and when you updated it.", "Source: trips list, 8 June 2026"),
}
REM = {
    1: ["One dashboard, one reader, one decision.", "If you do not know why a chart is there, leave it out."],
    2: ["Show three to five big numbers, not ten.", "A number alone says little. Compare it with last week or with a goal."],
    3: ["Each chart on a dashboard answers one question.", "The PivotTables can go on another sheet. The reader only needs the charts."],
    4: ["After you insert a slicer, connect it to every PivotTable.", "Test it: click a button. All the charts must change."],
    5: ["Clear the slicers, refresh, and compare the totals before you share.", "Always write the source and the date."],
}
DAYS = {"Harbour": (30, 20, 24, 56, 20, 50), "Castle": (18, 7, 12, 23, 10, 20), "Market": (34, 16, 20, 30, 16, 14), "Park": (10, 5, 10, 25, 8, 22)}
D = [[s, d, w, v[2 * i + j]] for s, v in DAYS.items() for i, d in enumerate(("Fri", "Sat", "Sun")) for j, w in enumerate(("Member", "Visitor"))]
tot = lambda c, x: sum(r[3] for r in D if r[c] == x)
assert sum(r[3] for r in D) == 500 and [tot(1, d) for d in ("Fri", "Sat", "Sun")] == [140, 200, 160] and [tot(0, s) for s in DAYS] == [200, 90, 130, 80] and tot(2, "Visitor") == 288
HD = ["Station", "Day", "Rider", "Trips"]
WD = (80, 60, 76, 64, 20, 120, 80)
P1 = {"from": "A1:D25", "rows": ["Station"], "values": ["Sum of Trips"]}
TWO = ["Pivot table 2 from A1:D25", "Pivot table 2: Pivot rows: Day", "Pivot table 2: Pivot values: Sum of Trips"]


def dash(rows, state=None, more=None, extra=0, slicer=True, widths=WD, **kw):
    return sheet({**table(HD, rows), **(more or {})}, 5 + extra, len(rows) + 2, widths=widths, adv=["pivot"] + (["slicer"] if slicer else []), **({"state": {"pivot": state}} if state else {}), **kw)


PC_BOX = {"path": "PivotTable Analyze > Tools > PivotChart", "note": "Click the PivotTable first. To put the chart on another sheet, cut it with Ctrl + X and paste it there. <strong>Google Sheets:</strong> select the pivot table and choose Insert &gt; Chart."}
RC_BOX = {"path": "Slicer > Report Connections", "mouse": "Or right-click the slicer and choose <strong>Report Connections</strong>.", "note": "The PivotTables must use the same list. <strong>Google Sheets:</strong> a slicer filters all the charts and pivot tables on the sheet that use the same data."}

S = Section(8, "Build a Dashboard", "", T, REM)
S.lesson("plan-it-for-one-reader", "Plan It for One Reader", "Decide who will read your page and what they need to decide, before you draw a chart.",
    learn("A page that answers", """
        You have PivotTables, charts and numbers in many sheets. The manager has two minutes on Monday morning.
        {T}""",
        ["Dashboard"], img=("dashboard-layout", "A plan for a dashboard. A headline is at the top, then three big numbers, then two charts side by side, a slicer with buttons on the left, and the source at the bottom"), after="Think of the dashboard of a car. It shows the speed and the fuel, because the driver needs them now. It does not show the colour of the seats."),
    learn("Three questions before you start", """
        1. **Who** reads it? The manager.
        2. **What** will they decide? How many bikes and people each station needs next weekend.
        3. **Which** numbers help? Trips for each station and trips for each day.
        Write the answers down. They tell you what to put on the page and what to leave out.""", remember=1),
    quiz("The reader is the repair team. Which chart do they need?", ["Broken bikes at each station", "Tickets sold for each month", "Age groups of the riders", "Number of visitors to the website"], "The team decides where to go first. The other charts are for other people."),
    quiz("Where does the most important number go?", ["At the top, on the left", "At the bottom, on the right", "In the middle of a table", "On the second page"], "In English and many other languages, people start to read there."),
    quiz("Your dashboard has 14 charts. What is the best thing to do?", ["Keep the ones that help the decision, and remove the others", "Make all of them smaller, so that they fit on one page together", "Add more colours", "Add a fifteenth chart that explains them"], "A busy page hides the answer."),
    task("Your turn: what goes on the page?", """
        The head of a school reads a page every Monday. The decision: **do we need more help in the library?**
        Type **Yes** or **No** in column B. Does this belong on the page?""",
        sheet(table(["Item", "Yes or No"], [["Visitors to the library each day", ""], ["The names of all the pupils", ""], ["Busiest hour", ""], ["The menu of the canteen", ""], ["Change from last week", ""]]), 3, 7, widths=(228, 88, 60), target=[f"B{r}" for r in range(2, 7)]),
        [txt(f"B{r}", w, f"Row {r}: {n}") for r, w, n in ((2, "Yes", "visitors each day"), (3, "No", "the names"), (4, "Yes", "the busiest hour"), (5, "No", "the menu"), (6, "Yes", "the change from last week"))], ["B2: Yes", "B3: No", "B4: Yes", "B5: No", "B6: Yes"], "Ask for each item: does it help to decide about help in the library?"))

KP = {"A1": "This week", "B1": "Last week", "C1": "Name", "A2": 500, "B2": 400, "C2": "Trips"}
S.lesson("big-numbers-at-the-top", "Big Numbers at the Top", "Work out three key numbers with formulas, and show if they are better or worse than before.",
    learn("The first thing they see", """
        {T}
        The list has the trips of last weekend. In **G2**, type **=SUM(D2:D25)**. In **G3**, type **=SUMIFS(D2:D25,C2:C25,"Visitor")**.""",
        ["KPI"], sheet({**table(HD, D), "F1": "Key numbers", "F2": "All trips", "F3": "Visitor trips", "F4": "Visitors %", "G4": "=G3/G2"}, 7, 26, widths=WD, bold=["F1"], target=["G2", "G3"], fmt={"F1": {"b": True}, "G4": {"nf": "percent"}}), ("three-kpis", "Three boxes with big numbers. Trips 500, up 25% from last week. Visitors 58%. Busiest day Saturday"),
        after="There are **500** trips, and **288** of them are from visitors. That is about 58%. The numbers are formulas, so they change when the list changes."),
    quiz("Which one is a good KPI for the repair team?", ["Bikes that are broken today", "The name of the oldest bike", "The colour of the bikes", "The number of letters in \u201crepair\u201d"], "It shows if things go well, and the team can do something about it."),
    learn("Better or worse?", """
        500 trips. Is that good? Compare it with last week: 400.
        Type **=(B2-A2)/A2** in **C2**. It is the percentage change from Section 3.""",
        sheet=sheet(table(["Last week", "This week", "Change"], [[400, 500, ""]]), 3, 3, widths=(84, 84, 80), target=["C2"], fmt={"C2": {"nf": "percent"}}), after="The trips went up by **25%**. Under the big number, write: \u201cup 25% from last week\u201d.", remember=2),
    quiz("A dashboard says \u201cSales: 1,204\u201d. What is missing?", ["The unit and something to compare it with", "A bigger font", "A pie chart", "The name of every customer who bought something"], "1,204 what? And is it more or less than last month?"),
    task("Your turn: the canteen numbers", """
        Make three key numbers for the canteen. Use formulas.
        - **E2**: all the meals of this week
        - **E3**: the average number of meals per day
        - **E4**: the change from last week as a part of last week. Last week had 400 meals. That number is in **E5**.""",
        sheet({**table(["Day", "Meals"], [["Mon", 80], ["Tue", 95], ["Wed", 110], ["Thu", 85], ["Fri", 70]]), "D1": "Key numbers", "D2": "Meals", "D3": "Per day", "D4": "Change", "D5": "Last week", "E5": 400}, 5, 7, widths=(60, 68, 20, 100, 72), bold=["D1"], target=["E2", "E3", "E4"], fmt={"E4": {"nf": "percent"}}),
        [val("E2", 440, "The canteen sold 440 meals"), val("E3", 88, "88 meals per day"), val("E4", 0.1, "The change is 10%"), refs("E4")], ["E2: =SUM(B2:B6)", "E3: =AVERAGE(B2:B6)", "E4: =(E2-E5)/E5"], "E4: =(E2-E5)/E5. New minus old, divided by old."))

S.lesson("pivot-charts-on-one-sheet", "Pivot Charts on One Sheet", "Make two charts from the same list, so that each one answers its own question.",
    learn("A chart from a PivotTable", """
        {T}
        The PivotTable has the trips for each station. Click **PivotChart** and choose **Column**. Then give the chart the title **Harbour has the most trips**.""",
        ["PivotChart"], dash(D, P1, slicer=False), None, PC_BOX, after="When the PivotTable changes, the chart changes too. You do not need to draw it again.", cheat=[("PivotTable Analyze > PivotChart", "A chart that follows the PivotTable")]),
    learn("A second question", """
        **Question:** which day is the busiest? For that you need a second PivotTable.
        There are two PivotTables here now. The second one has **Day** in Rows. Make a **Column** chart for each of them.""",
        sheet=dash(D, {**P1, "then": TWO}), img=("two-pivots-one-list", "One list of trips has two arrows. One goes to a PivotTable by station with a chart, and one goes to a PivotTable by day with a chart"), after="The first chart answers \u201cWhere?\u201d and the second answers \u201cWhen?\u201d. Saturday has the most trips: 200. In a PivotTable, the week starts on Sunday, so Sun comes first.", remember=3),
    quiz("Why do you use two PivotTables and not one?", ["Each chart shows one PivotTable, and each chart answers another question", "Excel needs two of everything", "The list is too long for one PivotTable, so Excel cuts it into two parts", "Two PivotTables are faster"], "Station and Day are two different questions."),
    quiz("Days are time. Is a column chart wrong for Fri, Sat and Sun?", ["No, for only a few days, columns are fine too", "Yes, everything about time must always be a line", "Yes, use a pie", "No, but only in summer"], "With three days, you compare them. With 30 days, a line is better."),
    task("Your turn: two charts for the cinema", """
        PivotTable 1 shows the tickets for each **film**. PivotTable 2 shows the tickets for each **day**.
        - Make a **bar** chart from PivotTable 1 with the title **Moon is the favourite film**.
        - Make a **column** chart from PivotTable 2 with the title **Most people come on Saturday**.""",
        sheet(table(["Film", "Day", "Tickets"], [["Moon", "Fri", 30], ["River", "Fri", 25], ["Moon", "Sat", 70], ["River", "Sat", 40], ["Robot", "Sat", 55], ["Robot", "Sun", 20], ["Moon", "Sun", 35]]), 4, 9, widths=(68, 60, 72, 60), adv=["pivot", "slicer"], state={"pivot": {"from": "A1:C8", "rows": ["Film"], "values": ["Sum of Tickets"], "then": ["Pivot table 2 from A1:C8", "Pivot table 2: Pivot rows: Day", "Pivot table 2: Pivot values: Sum of Tickets"]}}),
        [chk("pivot_chart", "A1", "Chart 1 is a bar chart with the right title", "{got}.", kind="bar", title="Moon is the favourite film"), chk("pivot_chart", "A1", "Chart 2 is a column chart with the right title", "{got}.", kind="column", title="Most people come on Saturday", table=2)],
        ["Pivot chart: Bar", "Pivot chart title: Moon is the favourite film", "Pivot table 2: Pivot chart: Column", "Pivot table 2: Pivot chart title: Most people come on Saturday"], "Click a cell in a PivotTable first. Then click PivotChart. Do the same for the other one."))

CH2 = TWO + ["Pivot chart: Column", "Pivot chart title: Trips for each station", "Pivot table 2: Pivot chart: Column", "Pivot table 2: Pivot chart title: Trips for each day"]
S.lesson("one-slicer-for-all-the-charts", "One Slicer for All the Charts", "Connect a slicer to every PivotTable, so that one click changes the whole page.",
    learn("Half of the page changes", """
        There is a slicer for **Rider**, but it is only connected to PivotTable 1.
        Click **Member**. Which chart changes? Which one does not?""",
        sheet=dash(D, {**P1, "then": CH2 + ["Slicer Rider", "Connect slicer Rider to 1"]}), after="Only the stations change. The second chart still shows all the riders. That is dangerous: the two charts do not tell the same story any more."),
    learn("Connect it", """
        {T}
        Click **Report Connections** on the slicer and tick **both** PivotTables. Then click **Member** again.""",
        ["Report Connections"], dash(D, {**P1, "then": CH2 + ["Slicer Rider", "Connect slicer Rider to 1"]}), ("slicer-connections", "One slicer for Rider with two arrows. Both arrows go to charts: trips for each station and trips for each day. One click changes both"), RC_BOX,
        after="Now both charts show only members. For members, **Friday** is the busiest day with 92 trips. For visitors, it is Saturday.", cheat=[("Slicer > Report Connections", "Choose the PivotTables that a slicer filters")], remember=4),
    quiz("You click a slicer button, but one chart does not change. What do you check?", ["Is the slicer connected to its PivotTable?", "Is the chart too small for all of its columns?", "Is the title right?", "Is the list sorted?"], "Open Report Connections and tick the missing PivotTable."),
    quiz("Which field makes a useful slicer on the manager's page?", ["Rider: Member or Visitor", "Trip number: 1 to 5,000", "Exact time: 08:01, 08:02 and so on", "Notes"], "A slicer needs a few groups. Nobody wants 5,000 buttons."),
    task("Your turn: connect the cinema", """
        The slicer for **Day** must work for both PivotTables: films and halls.
        - Add a slicer for **Day**.
        - Connect it to **both** PivotTables.
        - Show only **Sat**.""",
        sheet(table(["Film", "Hall", "Day", "Tickets"], [["Moon", "A", "Fri", 30], ["River", "B", "Fri", 25], ["Moon", "A", "Sat", 70], ["River", "B", "Sat", 40], ["Robot", "B", "Sat", 55], ["Moon", "B", "Sat", 20]]), 5, 8, widths=(68, 52, 56, 72, 60), adv=["pivot", "slicer"], state={"pivot": {"from": "A1:D7", "rows": ["Film"], "values": ["Sum of Tickets"], "then": ["Pivot table 2 from A1:D7", "Pivot table 2: Pivot rows: Hall", "Pivot table 2: Pivot values: Sum of Tickets"]}}),
        [chk("pivot_slicer", "A1", "The slicer for Day shows only Sat, for both PivotTables", "{got}.", field="Day", is_=["Sat"], to=[1, 2]), pcell({"Film": "Moon"}, "Sum of Tickets", 90, "Moon sold 90 tickets on Saturday"), pcell({"Hall": "B"}, "Sum of Tickets", 115, "Hall B sold 115 tickets on Saturday", 2)],
        ["Slicer Day", "Connect slicer Day to 1, 2", "Slicer Day shows Sat"], "Click Slicer and tick Day. Then click Report Connections on the slicer and tick both PivotTables."))

S.lesson("check-it-then-share-it", "Check It, Then Share It", "Test your page like a stranger, add the source and the date, and choose a safe way to share it.",
    learn("Five checks", """
        1. **Refresh** all the PivotTables.
        2. **Clear** the slicers. Is the Grand Total the same as the SUM of the list?
        3. Do the **titles** still fit the numbers?
        4. Are there **units** and dates?
        5. Give it to a friend for one minute. What do they say is the message?""", img=("five-checks", "A list with five ticks: refresh, clear the slicers, titles fit, units and dates, ask a friend")),
    learn("Find the mistake", """
        The big number in **G2** says 420 trips. But the list has 500. Click **G2** and look at the formula. Which rows are missing? Fix it.""",
        sheet=sheet({**table(HD, D), "F1": "Key numbers", "F2": "All trips", "G2": "=SUM(D2:D19)", "F3": "Check", "G3": "=SUM(D2:D25)-G2"}, 7, 26, widths=WD, bold=["F1"], open=["G2"], target=["G2"]), after="The formula stopped at row 19, so **Park** was missing. Change it to **=SUM(D2:D25)**. The check in **G3** is 0 when everything is there. A small check cell like this finds many mistakes.", remember=5),
    learn("Where does it come from?", """
        {T}
        Then share the page. Save it as a **PDF** when people only need to look. Share the **workbook** when they need the slicers. But be careful: the workbook also holds the list. Is there personal data in it? Then take it out first.""",
        ["Source note"], excel={"path": "File > Save As > PDF (*.pdf)", "note": "On a Mac: File &gt; Save As, then choose PDF. <strong>Google Sheets:</strong> File &gt; Download &gt; PDF."}),
    quiz("You send a workbook with a dashboard to 200 people. The hidden sheet has the names and phone numbers of the riders. Is that OK?", ["No, everybody can show the hidden sheet", "Yes, because a hidden sheet is always secret", "Yes, if the font is white", "No, because 200 is too many people"], "A hidden sheet is easy to open. Send a PDF, or remove the personal data."),
    quiz("Your headline says \u201cSaturday is the busiest day\u201d. After Refresh, Sunday has more trips. What do you do?", ["Change the headline", "Change the numbers", "Hide the chart", "Do nothing"], "The numbers change, so the words must change too. Read every title again after an update."),
    task("Your turn: repair the page", """
        This small dashboard has two mistakes.
        - **E2** should show all the tickets, but some rows are missing. Fix the formula.
        - **E3** should show the average for **one day**, but it divides by the wrong number. Fix it. There are 5 days.
        - Then type a source note in **D5**: **Source: ticket list, 8 June 2026**""",
        sheet({**table(["Day", "Tickets"], [["Wed", 40], ["Thu", 55], ["Fri", 90], ["Sat", 150], ["Sun", 115]]), "D1": "Key numbers", "D2": "Tickets", "E2": "=SUM(B2:B5)", "D3": "Per day", "E3": "=E2/4"}, 5, 7, widths=(60, 72, 20, 260, 72), bold=["D1"], open=["E2", "E3"], target=["E2", "E3", "D5"]),
        [val("E2", 450, "E2 shows all 450 tickets"), val("E3", 90, "E3 shows 90 tickets per day"), txt("D5", "Source: ticket list, 8 June 2026", "D5 has the source and the date")], ["E2: =SUM(B2:B6)", "E3: =E2/5", "D5: Source: ticket list, 8 June 2026"], "Look at the ranges: the last row is 6. Then count the days."))

S.lesson("the-managers-monday-page", "Quiz and Project: The Manager's Monday Page", "Check the section with a quiz, then build a small dashboard for the manager.",
    learn("Section 8 in a nutshell", """
        - One **reader** and one **decision**.
        - Three to five **KPIs** at the top, with something to compare.
        - One **chart** for each question, with a headline title.
        - One **slicer** for all the PivotTables.
        - **Check**, add the source and the date, then share."""),
    quiz("What is a KPI?", ["A number that shows if things go well", "A kind of chart", "A key on the keyboard", "A password that opens the hidden sheets"], "KPI stands for key performance indicator."),
    quiz("Who decides what goes on a dashboard?", ["The needs of the reader", "The number of empty cells", "The newest chart type", "The colour of the logo"], "Start with the reader and the decision."),
    quiz("A PivotChart changes when you filter its PivotTable.", ["True", "False"], "The two are always connected."),
    quiz("Before you share a dashboard, you clear the slicers. Why?", ["So that the reader starts with all the data", "So that the file gets smaller and opens faster", "So that the colours change", "So that nobody can use them"], "A filter that is still on can give the reader a wrong idea."),
    task("Project, part 1: the key numbers", """
        **The manager's Monday page.** The manager asks: \u201c**How was the weekend, and what do we need next weekend?**\u201d
        Fill in the key numbers with formulas:
        - **G2**: all the trips
        - **G3**: the change from last weekend as a part of last weekend. That number is in **G5**.
        - **G4**: the trips on **Sat**""",
        sheet({**table(HD, D), "F1": "Key numbers", "F2": "All trips", "F3": "Change", "F4": "Saturday", "F5": "Last weekend", "G5": 400}, 7, 26, widths=WD, bold=["F1"], target=["G2", "G3", "G4"], fmt={"G3": {"nf": "percent"}}),
        [val("G2", 500, "There were 500 trips"), val("G3", 0.25, "The change is 25%"), refs("G3"), val("G4", 200, "There were 200 trips on Saturday"), fn("G4", "SUMIFS")], ["G2: =SUM(D2:D25)", "G3: =(G2-G5)/G5", "G4: =SUMIFS(D2:D25,B2:B25,\"Sat\")"], "G2: =SUM(D2:D25). G3: new minus old, divided by old. G4: =SUMIFS(D2:D25,B2:B25,\"Sat\").", True),
    task("Project, part 2: the two charts", """
        PivotTable 1 is ready. Now add the rest.
        - Make a **column** chart from it with the title **Harbour is the busiest station**.
        - Make a second PivotTable from **A1:D25** with **Day** in Rows and **Sum of Trips** in Values.
        - Make a **column** chart from it with the title **Saturday is the busiest day**.""",
        dash(D, P1),
        [chk("pivot_chart", "A1", "Chart 1 is a column chart with the right title", "{got}.", kind="column", title="Harbour is the busiest station"), pfields(["Day"], [], [], "PivotTable 2 has Day in Rows", 2), pvals(["Sum of Trips"], "PivotTable 2 shows the Sum of Trips", 2), chk("pivot_chart", "A1", "Chart 2 is a column chart with the right title", "{got}.", kind="column", title="Saturday is the busiest day", table=2)],
        ["Pivot chart: Column", "Pivot chart title: Harbour is the busiest station", *TWO, "Pivot table 2: Pivot chart: Column", "Pivot table 2: Pivot chart title: Saturday is the busiest day"], "Click PivotChart for the first one. Then click PivotTable again to make the second one.", True),
    task("Project, part 3: one slicer, one sentence", """
        Now the manager wants to see the visitors.
        - Add a slicer for **Rider**, connect it to **both** PivotTables and show only **Visitor**.
        - Which station has the most **visitor** trips, and how many? Type the name in **G2** and the number in **G3**.
        - Which day is the busiest for **visitors**? Type **Fri**, **Sat** or **Sun** in **G4**.""",
        dash(D, {**P1, "then": [x.replace("Trips for each station", "Harbour is the busiest station").replace("Trips for each day", "Saturday is the busiest day") for x in CH2]}, {"F1": "Visitors", "F2": "Station", "F3": "Trips there", "F4": "Busiest day"}, 2, bold=["F1"], target=["G2", "G3", "G4"]),
        [chk("pivot_slicer", "A1", "The slicer shows only Visitor, for both PivotTables", "{got}.", field="Rider", is_=["Visitor"], to=[1, 2]), txt("G2", "Harbour", "G2 names the station"), val("G3", 126, "G3 has the number of visitor trips there", False), txt("G4", "Sat", "G4 names the day")],
        ["Slicer Rider", "Connect slicer Rider to 1, 2", "Slicer Rider shows Visitor", "G2: Harbour", "G3: 126", "G4: Sat"], "Click Slicer and tick Rider. Open Report Connections and tick both. Then click Visitor and read the two PivotTables.", True),
    learn("Now try it in Excel", """
        The practice file has 1,200 trips of a year and an empty page called Dashboard.
        1. Write down the reader and the decision.
        2. Add three key numbers at the top.
        3. Make two PivotCharts and put them on the page.
        4. Add one slicer and connect it.
        5. Do the five checks. Then compare your page with the model answer.""", practice=True,
        after="A sentence for the manager: \u201cTrips went up by 25%. Next Saturday, put more bikes at Harbour, because more visitors start there than at any other station.\u201d"))
assert tot(2, "Visitor") == 288 and sum(r[3] for r in D if r[2] == "Member" and r[1] == "Fri") == 92
assert {d: sum(r[3] for r in D if r[2] == "Visitor" and r[1] == d) for d in ("Fri", "Sat", "Sun")} == {"Fri": 48, "Sat": 134, "Sun": 106}

BK = [["Comic", "Mon", 12], ["Novel", "Mon", 8], ["Comic", "Wed", 20], ["Novel", "Wed", 14], ["Science", "Wed", 6], ["Science", "Mon", 5]]
bk = lambda st=None, **kw: sheet(table(["Kind", "Day", "Loans"], BK), 4, 8, widths=(76, 56, 64, 60), adv=["pivot", "slicer"], **({"state": {"pivot": st}} if st else {}), **kw)
B1 = {"from": "A1:C7", "rows": ["Kind"], "values": ["Sum of Loans"]}
B2 = ["Pivot table 2 from A1:C7", "Pivot table 2: Pivot rows: Day", "Pivot table 2: Pivot values: Sum of Loans"]
S.concept("plan-it-for-one-reader", "The plan", "A good dashboard starts on paper.", ["Write down who reads it.", "Write down what they decide.", "Choose three to five numbers.", "Choose one chart for each question.", "Draw boxes on paper to try the layout."],
    ("A plan in a table", "This is a plan for the head of a library.", sheet(table(["Part", "Answer"], [["Reader", "Head of the library"], ["Decision", "Which books to buy"], ["Key number", "Loans this month"], ["Chart 1", "Loans for each kind of book"]]), 2, 6, widths=(96, 204)), ["Everything on the page helps to decide which books to buy."]),
    [("\u201cIt is for everybody\u201d", "Everybody needs something else.", "Choose one reader"), ("Starting with the colours", "The content comes first.", "Start with the decision")],
    [("Easy", "Name the reader", "The page shows broken bikes for each station. Who needs it most? Type **Repair team**, **Riders** or **Bank** in **B1**.", sheet({"A1": "Reader"}, 2, 2, head=0, widths=(72, 116), bold=["A1"], target=["B1"]), ["B1: Repair team"], "The repair team decides where to go first.")])
S.concept("big-numbers-at-the-top", "Key numbers", "Big numbers give the answer in two seconds.", ["Work out each number with a formula.", "Add the unit.", "Compare it with last time or with a goal.", "Use a large font in the cell."],
    ("Up or down?", "Change **B2** to 45. What happens to the change?", sheet(table(["Last week", "This week", "Change"], [[50, 60, "=(B2-A2)/A2"]]), 3, 3, widths=(84, 84, 76), open=["B2"], fmt={"C2": {"nf": "percent"}}), ["60 is 20% more than 50.", "45 is 10% less than 50, so C2 shows -10%."]),
    [("Typing 500 as a key number", "It does not change when the list changes.", "=SUM(D2:D25)"), ("Ten big numbers", "Then nothing is big.", "Three to five")],
    [("Medium", "Did we reach the goal?", "The goal is 200 members. In **C2**, show which part of the goal the club has now.", sheet(table(["Members", "Goal", "Part"], [[150, 200, ""]]), 3, 3, widths=(80, 60, 68), target=["C2"], fmt={"C2": {"nf": "percent"}}), ["C2: =A2/B2"], "150 / 200 is 75%.")])
S.concept("pivot-charts-on-one-sheet", "PivotCharts", "A PivotChart changes when its PivotTable changes.", ["Click the PivotTable.", "Choose PivotChart and a type.", "Write a headline title.", "Make another PivotTable for the next question."],
    ("Loans by kind and by day", "Make a chart from each PivotTable.", bk({**B1, "then": B2}), ["Comic has the most loans: 32.", "Wednesday has 40 loans and Monday has 25."]),
    [("One chart that answers three questions", "It is hard to read.", "One chart for each question")],
    [("Medium", "A chart for the kinds", "Make a **column** chart from the PivotTable with the title **Comics are the favourite**.", sheet(table(["Kind", "Day", "Loans"], BK), 4, 8, widths=(76, 56, 64, 60), adv=["pivot"], state={"pivot": B1}), ["Pivot chart: Column", "Pivot chart title: Comics are the favourite"], "Comics have 32 loans, novels 22 and science books 11.")])
S.concept("one-slicer-for-all-the-charts", "One slicer for the page", "All the charts must show the same part of the data.", ["Insert one slicer.", "Open Report Connections.", "Tick every PivotTable.", "Click a button to test it."],
    ("Loans on one day", "Click **Wed**. Both PivotTables are connected.", sheet(table(["Kind", "Class", "Day", "Loans"], [["Comic", "7A", "Mon", 12], ["Novel", "7B", "Mon", 8], ["Comic", "7B", "Wed", 20], ["Novel", "7A", "Wed", 14]]), 5, 6, widths=(72, 60, 56, 64, 60), adv=["pivot", "slicer"], state={"pivot": {"from": "A1:D5", "rows": ["Kind"], "values": ["Sum of Loans"], "then": ["Pivot table 2 from A1:D5", "Pivot table 2: Pivot rows: Class", "Pivot table 2: Pivot values: Sum of Loans", "Slicer Day", "Connect slicer Day to 1, 2"]}}), ["On Wednesday, both Grand Totals are 34."]),
    [("Two charts with different filters", "The reader compares things that do not fit together.", "Connect the slicer to both")],
    [("Medium", "Connect it", "Add a slicer for **Kind** and connect it to **both** PivotTables.", bk({**B1, "then": B2}), ["Slicer Kind", "Connect slicer Kind to 1, 2"], "Open Report Connections and tick PivotTable1 and PivotTable2.")])
S.concept("check-it-then-share-it", "The last checks", "One wrong number, and nobody trusts the page any more.", ["Refresh all the PivotTables.", "Clear the slicers and compare the totals.", "Read every title again.", "Add the source and the date.", "Take out personal data before you share the workbook."],
    ("A check cell", "**D2** compares two totals. Change **B3** to 9 and look at it.", sheet({**table(["Day", "Sold"], [["Mon", 5], ["Tue", 7]]), "C1": "Total", "C2": "=SUM(B2:B3)", "D1": "Check", "D2": "=IF(C2=12,\"OK\",\"Look again\")"}, 4, 4, widths=(60, 60, 60, 96), open=["B3"]), ["The PivotTable said 12, so D2 compares the total with 12.", "When the list changes, it says: Look again."]),
    [("Sharing with a slicer still on", "The reader sees only a part.", "Clear the slicers"), ("A hidden sheet with names", "Everybody can open it.", "Delete it, or send a PDF")],
    [("Medium", "Is everything there?", "The page says **45** in B5. In **B6**, show **OK** if it is the same as the sum of B2:B4, and **Look again** if not.", sheet({**table(["Day", "Sold"], [["Mon", 20], ["Tue", 15], ["Wed", 12]]), "A5": "On the page", "B5": 45, "A6": "Check"}, 3, 7, widths=(100, 88, 60), target=["B6"]), ["B6: =IF(SUM(B2:B4)=B5,\"OK\",\"Look again\")"], "The sum is 47, so B6 says: Look again.")])

if __name__ == "__main__":
    S.write("Notes for Data Analysis Basic Section 8: planning a dashboard for one reader, key numbers, PivotCharts, one slicer for all the charts, and checking before you share.")
