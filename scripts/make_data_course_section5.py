"""Data Analysis Basic, Section 5 PivotTables: section-5.json and notes-5.json. Run: python3 scripts/make_data_course_section5.py
Pictures: scripts/make_data_course_pics.py 5. Practice files: scripts/make_data_course_practice.py 5. The pivot tables on the page come from js/excel-pivot.js, js/excel-pivot-plus.js and js/excel-pivot-dash.js.
Checked against Microsoft's pages (26 Dec 2026): Refresh and Alt + F5, Auto Refresh in newer versions, right-click > Refresh. The other menu paths are the ones in Excel Advanced Section 7 and Excel Expert Section 7."""
from data_course_lib import *  # noqa: F403

T = {
    "PivotTable": ("A small table that Excel makes from a long list. It counts or adds up for each group.", "Trips for each station"),
    "Rows": ("The box for the field that makes one line for each group.", "Station in Rows"),
    "Values": ("The box for the field that you want to count or add up.", "Sum of Minutes in Values"),
    "Columns": ("The box for a second field. Its groups go across the top.", "Rider in Columns"),
    "Value Field Settings": ("The box where you choose Sum, Count or Average.", "Average of Minutes"),
    "Show Values As": ("Shows each number as a percentage of a total.", "40% of all trips"),
    "Slicer": ("A box with one button for each group. Click a button to filter the PivotTable.", "Member | Visitor"),
    "Refresh": ("Tells the PivotTable to read the list again.", "PivotTable Analyze > Refresh"),
    "Grand Total": ("The number at the end of a PivotTable, for all the groups together.", "Grand Total: 1000"),
}
REM = {
    1: ["Put the groups in Rows and the number in Values.", "A PivotTable never changes your list. Try things, you cannot break it."],
    2: ["Rows go down, Columns go across. Put the longer list of groups in Rows.", "An empty cell means that there are no rows for these two groups."],
    3: ["Sum answers \u201chow much?\u201d, Count answers \u201chow many?\u201d and Average answers \u201chow much for one?\u201d.", "If you see Count but you want Sum, look for text in the number column."],
    4: ["Always say what the percentage is a part of: all the trips, or the trips of one station."],
    5: ["Before you read a PivotTable, check the filter. Is a part of the data hidden?"],
    6: ["After a change in the list, choose Refresh.", "Compare the Grand Total with a SUM of the list. They must be the same."],
}
P12 = [["Harbour", "Visitor", "Weekend", 40], ["Harbour", "Member", "Weekday", 12], ["Castle", "Member", "Weekday", 10], ["Harbour", "Visitor", "Weekend", 38], ["Market", "Member", "Weekend", 14], ["Park", "Visitor", "Weekend", 50],
       ["Market", "Member", "Weekday", 16], ["Harbour", "Member", "Weekday", 14], ["Castle", "Visitor", "Weekend", 30], ["Market", "Visitor", "Weekend", 36], ["Harbour", "Member", "Weekday", 16], ["Market", "Member", "Weekday", 14]]
assert sum(x[3] for x in P12) == 290 and sum(x[3] for x in P12 if x[0] == "Harbour") == 120 and sum(x[3] for x in P12 if x[1] == "Visitor") == 194
S8 = [["Harbour", "Summer", 300], ["Castle", "Summer", 90], ["Market", "Summer", 130], ["Park", "Summer", 180], ["Harbour", "Winter", 100], ["Castle", "Winter", 60], ["Market", "Winter", 120], ["Park", "Winter", 20]]
assert sum(x[2] for x in S8) == 1000
HP = ["Station", "Rider", "Part", "Minutes"]


def piv(head, rows, state=None, slicer=False, widths=None, more=None, extra=0, **kw):
    cells = table(head, rows)
    cells.update(more or {})
    return sheet(cells, len(head) + 1 + extra, len(rows) + 2, widths=widths, adv=["pivot"] + (["slicer"] if slicer else []), **({"state": {"pivot": state}} if state else {}), **kw)


W4, W3 = (80, 72, 84, 76), (80, 80, 64)
PV_BOX = {"path": "Insert > Tables > PivotTable", "note": "Click a cell in the list first. <strong>Google Sheets:</strong> Insert &gt; Pivot table. Then use the Add buttons for Rows, Columns and Values."}

S = Section(5, "PivotTables", "", T, REM)
S.lesson("your-first-pivottable", "Your First PivotTable", "Turn a list of trips into a small table with one row for each station.",
    learn("A summary in a few clicks", """
        In Section 3 you wrote a formula for each station. There is a faster way.
        {T}
        Look at the list and at the PivotTable under it. The list has 12 trips. How many rows does the PivotTable have? What is the number for Harbour?""",
        ["PivotTable"], piv(HP, P12, {"from": "A1:D13", "rows": ["Station"], "values": ["Sum of Minutes"]}, widths=W4), ("list-to-pivottable", "A list of 12 trips goes through an arrow and becomes a small table with the total minutes for four stations: Castle 40, Harbour 120, Market 80 and Park 50"),
        after="There is one row for each station, and one for the total. Harbour has **120** minutes. Excel added up its five trips for you."),
    learn("Two boxes to fill", """
        You make a PivotTable with boxes. You put a field in each box.
        {T}{T}
        Now you try:
        1. Click **PivotTable** and then **OK**.
        2. Put **Rider** in the **Rows** box.
        3. Put **Minutes** in the **Values** box.""",
        ["Rows", "Values"], piv(HP, P12, widths=W4), ("rows-and-values", "The PivotTable Fields list. Station goes in the Rows box and Sum of Minutes goes in the Values box. The PivotTable gets one line for each station"), PV_BOX,
        after="Members rode for **96** minutes and visitors for **194** minutes. The total is 290.", cheat=[("Insert > PivotTable", "Make a summary from a list"), ("Rows", "One line for each group"), ("Values", "The number to count or add up")], remember=1),
    quiz("You want to know the total sales for each month. Where do the fields go?", ["Month in Rows, Sales in Values", "Sales in Rows, Month in Values", "Both in Rows", "Both in Values"], "The groups go in Rows. The number goes in Values."),
    predict("Imagine a PivotTable with Fruit in Rows and Sum of Kilos in Values. What does it show for Apple?", ["11", "3", "2", "19"], "The two Apple rows are 3 and 8. Together they are 11.", sheet(table(["Fruit", "Kilos"], [["Apple", 3], ["Pear", 6], ["Apple", 8], ["Fig", 2]]), 2, 5)),
    task("Your turn: the bake sale", """
        Each row is one sale. How much money did each **class** make?
        Make a PivotTable with **Class** in Rows and **Money** in Values.""",
        piv(["Class", "Cake", "Money"], [["7A", "Lemon", 6], ["7B", "Carrot", 9], ["7A", "Carrot", 12], ["7C", "Lemon", 8], ["7B", "Lemon", 5], ["7C", "Carrot", 7], ["7A", "Lemon", 4]], widths=(68, 72, 72)),
        [pfields(["Class"], [], [], "Class is in Rows, and nothing is in Columns or Filters"), pvals(["Sum of Money"], "Values shows the Sum of Money"), pcell({"Class": "7A"}, "Sum of Money", 22, "Class 7A made 22"), pcell({}, "Sum of Money", 51, "The Grand Total is 51")],
        ["Pivot table from A1:C8", "Pivot rows: Class", "Pivot values: Sum of Money"], "Click PivotTable and OK. Then put Class in Rows and Money in Values."))

S.lesson("rows-and-columns-together", "Rows and Columns Together", "Compare two fields at the same time, with one down the side and one across the top.",
    learn("Add a second field", """
        **Question:** at which stations do visitors ride the most?
        That question needs two fields: Station and Rider.
        {T}
        Put **Rider** in the **Columns** box. Look at the new table.""",
        ["Columns"], piv(HP, P12, {"from": "A1:D13", "rows": ["Station"], "values": ["Sum of Minutes"]}, widths=W4), ("rows-and-columns", "A PivotTable with stations down the side and riders across the top. The cell where Harbour and Visitor meet shows 78"),
        after="Find the row **Harbour** and the column **Visitor**. They meet at **78**. Visitors ride the most from Harbour.", cheat=[("Columns", "A second field, across the top")]),
    quiz("In that table, the cell for Park and Member is empty. What does it mean?", ["No member started a trip at Park", "The PivotTable is broken", "Members rode for less than a minute", "The data is missing by mistake"], "There are no rows with Park and Member in the list, so there is nothing to add up."),
    learn("Swap them", """
        The same numbers can look better the other way round. Move **Station** to **Columns** and **Rider** to **Rows**.
        Which one is easier to read?""",
        sheet=piv(HP, P12, {"from": "A1:D13", "rows": ["Station"], "cols": ["Rider"], "values": ["Sum of Minutes"]}, widths=W4),
        after="The numbers did not change. Many people find a tall table easier to read than a wide one, above all on a phone.", remember=2),
    quiz("You have 31 days and 2 kinds of rider. What is the best layout?", ["Days in Rows, riders in Columns", "Riders in Rows, days in Columns", "Days in Values", "Everything in Columns"], "31 rows are easy to scroll. 31 columns do not fit on the screen."),
    task("Your turn: the library", """
        When do people borrow which kind of book? Make a PivotTable:
        - **Kind** in Rows
        - **Time** in Columns
        - **Loans** in Values""",
        piv(["Kind", "Time", "Loans"], [["Comic", "Morning", 4], ["Novel", "Morning", 9], ["Comic", "Afternoon", 15], ["Science", "Afternoon", 6], ["Novel", "Afternoon", 7], ["Comic", "Afternoon", 8], ["Science", "Morning", 5]], widths=(76, 88, 68)),
        [pfields(["Kind"], ["Time"], [], "Kind is in Rows and Time is in Columns"), pvals(["Sum of Loans"], "Values shows the Sum of Loans"), pcell({"Kind": "Comic", "Time": "Afternoon"}, "Sum of Loans", 23, "23 comics went out in the afternoon")],
        ["Pivot table from A1:C8", "Pivot rows: Kind", "Pivot columns: Time", "Pivot values: Sum of Loans"], "Insert the PivotTable first. Then fill three boxes: Rows, Columns and Values."))

TXT = [["Mon", 22], ["Mon", "18 min"], ["Tue", 25], ["Tue", 31]]
S.lesson("sum-count-or-average", "Sum, Count or Average?", "Choose the calculation that answers your question, and learn why Excel sometimes says Count.",
    learn("Same list, three questions", """
        - How many minutes did visitors ride in total? That is **Sum**.
        - How many trips did they make? That is **Count**.
        - How long is one trip? That is **Average**.
        {T}
        Open **Value Field Settings** and choose **Average**.""",
        ["Value Field Settings"], piv(HP, P12, {"from": "A1:D13", "rows": ["Rider"], "values": ["Sum of Minutes"]}, widths=W4), ("sum-count-average", "Three questions for the same five visitor trips. Sum: 194 minutes in total. Count: 5 trips. Average: 38.8 minutes for one trip"),
        {"mouse": "Right-click a number in the PivotTable and choose <strong>Value Field Settings</strong>.", "note": "<strong>Google Sheets:</strong> choose the calculation in the menu under <strong>Summarize by</strong>."},
        after="A visitor trip takes **38.8** minutes on average. A member trip takes about **13.7** minutes.", cheat=[("Value Field Settings > Average", "Show the average for each group")], remember=[REM[3][0]]),
    quiz("The manager asks: \u201cAt which station do most trips start?\u201d Which calculation do you use?", ["Count of trips", "Sum of minutes", "Average of minutes", "The longest trip"], "Most trips means: how many. A station with a few very long trips can have a big Sum, but not many trips."),
    learn("Excel says Count. Why?", """
        This PivotTable should add up the minutes, but it says **Count of Minutes**. Look at the list. Which cell is the problem?
        Excel sees text in the column, so it thinks that it cannot add it up. Fix the cell: type **18** in **B3**. Then click **Refresh** and change Count to **Sum**.""",
        sheet=piv(["Day", "Minutes"], TXT, {"from": "A1:B5", "rows": ["Day"], "values": ["Count of Minutes"]}, widths=(64, 84), target=["B3"]),
        after="Now Monday has **40** minutes and Tuesday has **56**. One small word in a cell can change the whole table. That is why you clean the data first.", remember=[REM[3][1]]),
    predict("A PivotTable shows the Average of Minutes. What is it for Mon?", ["15", "30", "2", "20"], "Mon has 10 and 20. Together they are 30, and 30 / 2 = 15.", sheet(table(["Day", "Minutes"], [["Mon", 10], ["Mon", 20], ["Tue", 20]]), 2, 4)),
    task("Your turn: the swimming club", """
        Which team has the best **average** time? (In swimming, a small number is better!)
        - Make a PivotTable with **Team** in Rows and the **Average of Seconds** in Values.
        - Type the name of the best team in **E2**.""",
        piv(["Swimmer", "Team", "Seconds"], [["Ana", "Seals", 36], ["Ben", "Otters", 31], ["Cai", "Seals", 34], ["Dee", "Otters", 41], ["Eli", "Rays", 35], ["Fay", "Rays", 33], ["Gus", "Otters", 39]], widths=(80, 72, 80, 20, 92), more={"E1": "Best team"}, extra=1, bold=["E1"], target=["E2"]),
        [pfields(["Team"], [], [], "Team is in Rows"), pvals(["Average of Seconds"], "Values shows the Average of Seconds"), pcell({"Team": "Otters"}, "Average of Seconds", 37, "The Otters have an average of 37"), txt("E2", "Rays", "E2 has the team with the best average")],
        ["Pivot table from A1:C8", "Pivot rows: Team", "Pivot values: Average of Seconds", "E2: Rays"], "Open Value Field Settings and choose Average. The fastest swimmer is an Otter, but which team has the smallest average?"))

S.lesson("show-values-as-a-percentage", "Show Values as a Percentage", "Show each group as a part of all the data, or as a part of its own row.",
    learn("A part of everything", """
        Harbour has 400 trips. Is that a lot? You need the total to know.
        {T}
        Right-click a number, choose **Show Values As** and then **% of Grand Total**. On a phone, tap a number and use the button.""",
        ["Show Values As"], piv(["Station", "Season", "Trips"], S8, {"from": "A1:C9", "rows": ["Station"], "values": ["Sum of Trips"]}, widths=W3), None,
        {"path": "Right-click a number > Show Values As > % of Grand Total", "note": "<strong>Google Sheets:</strong> in the Values part of the pivot table editor, open the menu under <strong>Show as</strong>."},
        after="Harbour has **40%** of all the trips. The four percentages together make 100%.", cheat=[("Show Values As > % of Grand Total", "Each number as a part of everything")]),
    quiz("Which question does % of Grand Total answer?", ["How big is this group's part of all the data?", "How much did this group grow since the last month?", "How long is one trip?", "Which row was added last?"], "It divides each number by the total of the whole table."),
    learn("A part of the row", """
        A different question: **which station depends most on the summer?**
        Now you want the summer trips of a station as a part of **that station's** trips. Choose **Show Values As** and then **% of Row Total**.""",
        sheet=piv(["Station", "Season", "Trips"], S8, {"from": "A1:C9", "rows": ["Station"], "cols": ["Season"], "values": ["Sum of Trips"]}, widths=W3), img=("percent-of-what", "Two tables of the same trips. In % of Grand Total, all the cells together make 100%. In % of Row Total, each row makes 100%: Harbour 75% and 25%, Park 90% and 10%"),
        after="At Park, **90%** of the trips are in summer. At Market, it is only **52%**. In winter, the company can close some of the bike stands at Park.", cheat=[("Show Values As > % of Row Total", "Each number as a part of its row")], remember=4),
    quiz("Park: 90% summer, 10% winter. Market: 52% summer, 48% winter. Can you say that Park has more summer trips than Market?", ["No, a percentage does not tell you the number of trips", "Yes, 90 is more than 52", "Yes, because the two numbers in each row make 100% together", "No, Market is always bigger"], "90% of a small number can be less than 52% of a big number. Always look at the numbers too. Here Park really has more summer trips, 180 and not 130, but the percentages do not show that."),
    task("Your turn: how do pupils come to school?", """
        Make a PivotTable that shows the part of each way to travel.
        - **Way** in Rows
        - **Sum of Pupils** in Values
        - show it as **% of Grand Total**""",
        piv(["Year", "Way", "Pupils"], [["Year 7", "Walk", 30], ["Year 7", "Bus", 50], ["Year 7", "Bike", 20], ["Year 8", "Walk", 40], ["Year 8", "Bus", 40], ["Year 8", "Bike", 20]], widths=(72, 68, 68)),
        [pfields(["Way"], [], [], "Way is in Rows"), chk("pivot_as", "A1", "Values shows a part of the Grand Total", "{got}.", val="Sum of Pupils", is_="% of Grand Total"), pcell({"Way": "Bus"}, "Sum of Pupils", 0.45, "45% come by bus")],
        ["Pivot table from A1:C7", "Pivot rows: Way", "Pivot values: Sum of Pupils", "Show Sum of Pupils as % of Grand Total"], "First make the PivotTable with the Sum of Pupils. Then right-click a number and choose Show Values As."))

S.lesson("filters-and-slicers", "Filters and Slicers", "Look at one part of the data with a click, and always show which part it is.",
    learn("Buttons for your data", """
        **Question:** is Harbour also the busiest station for members?
        {T}
        There is a slicer for **Rider** here. Click **Member**. What happens to the PivotTable?""",
        ["Slicer"], piv(HP, P12, {"from": "A1:D13", "rows": ["Station"], "values": ["Count of Minutes"], "then": ["Slicer Rider"]}, True, W4), ("slicer-buttons", "A slicer with the buttons Member and Visitor. Member is on, and the PivotTable beside it shows only the trips of members"),
        {"path": "PivotTable Analyze > Filter > Insert Slicer", "note": "To choose two buttons, hold <strong>Ctrl</strong> (Mac: <strong>Command</strong>). <strong>Google Sheets:</strong> Data &gt; Add a slicer."},
        after="For members, Harbour and Market have **3** trips each. Park is gone, because no member started there.", cheat=[("PivotTable Analyze > Insert Slicer", "Filter buttons that everyone can see")]),
    quiz("What does a slicer do to the list of trips?", ["Nothing. It only filters the PivotTable", "It deletes the other rows", "It sorts the rows", "It adds a new column with the name of the button"], "Your list is safe. Click Clear Filters to see all the data again."),
    learn("Another way: the Filters box", """
        You can also put a field in the **Filters** box. You get a small menu above the PivotTable.
        Put **Part** in **Filters** and show only **Weekend**.""",
        sheet=piv(HP, P12, {"from": "A1:D13", "rows": ["Station"], "values": ["Count of Minutes"]}, widths=W4),
        after="At the weekend, Harbour and Market have **2** trips each, and Castle and Park have **1**. A slicer does the same job, but it is easier to see which part is on.", remember=5),
    quiz("A friend shows you a PivotTable: \u201cWe had only 6 trips!\u201d You know that there were 12. What do you check first?", ["Is a filter or a slicer on?", "Is the computer slow?", "Is the list sorted from A to Z?", "Is the file name right?"], "A filter that nobody sees is a common mistake. The numbers are right, but only for a part of the data."),
    task("Your turn: the cinema", """
        How many tickets did each film sell on **Saturday**?
        - Make a PivotTable with **Film** in Rows and **Sum of Tickets** in Values.
        - Add a slicer for **Day** and show only **Sat**.""",
        piv(["Film", "Day", "Tickets"], [["Moon", "Fri", 30], ["River", "Fri", 45], ["Moon", "Sat", 70], ["River", "Sat", 40], ["Robot", "Sat", 55], ["Robot", "Fri", 20], ["Moon", "Sat", 25]], None, True, (68, 60, 72)),
        [pfields(["Film"], [], None, "Film is in Rows"), chk("pivot_slicer", "A1", "The slicer for Day shows only Sat", "{got}.", field="Day", is_=["Sat"]), pcell({"Film": "Moon"}, "Sum of Tickets", 95, "Moon sold 95 tickets on Saturday"), pcell({}, "Sum of Tickets", 190, "The Grand Total for Saturday is 190")],
        ["Pivot table from A1:C8", "Pivot rows: Film", "Pivot values: Sum of Tickets", "Slicer Day", "Slicer Day shows Sat"], "Make the PivotTable first. Then click Slicer, tick Day and click the Sat button."))

S.lesson("refresh-and-check-the-total", "Refresh, and Check the Total", "Update the PivotTable when the list changes, and prove that no rows are missing.",
    learn("Old numbers", """
        A PivotTable keeps a copy of the list. When the list changes, it can still show the old numbers.
        {T}
        Somebody made a mistake: Harbour had **330** summer trips. Type **330** in **C2**. Look at the PivotTable. Then click **Refresh**.""",
        ["Refresh"], piv(["Station", "Season", "Trips"], S8, {"from": "A1:C9", "rows": ["Station"], "values": ["Sum of Trips"]}, widths=W3, target=["C2"]), ("refresh-the-copy", "The list says 330 but the PivotTable still says 300. After Refresh, both say 330"),
        {"path": "PivotTable Analyze > Data > Refresh", "win": "Alt + F5", "note": "You can also right-click the PivotTable and choose Refresh. Some newer versions refresh by themselves. <strong>Google Sheets</strong> updates a pivot table by itself."},
        after="Harbour changes from 400 to **430** only after you click Refresh.", cheat=[("PivotTable Analyze > Refresh", "Read the list again")]),
    learn("Are all the rows in it?", """
        Eight rows are in this PivotTable. Then somebody added two new rows at the bottom of the list, for the station **Pier**.
        {T}
        Compare the Grand Total with **F2**, a SUM of the whole list. Are they the same?
        Click **Change Data Source**, type **A1:C11** and click **OK**.""",
        ["Grand Total"], piv(["Station", "Season", "Trips"], S8 + [["Pier", "Summer", 70], ["Pier", "Winter", 30]], {"from": "A1:C9", "rows": ["Station"], "values": ["Sum of Trips"]}, widths=W3 + (20, 76, 64), more={"E1": "Check", "E2": "SUM", "F2": "=SUM(C2:C11)"}, extra=2, bold=["E1"]),
        after="The Grand Total was 1000, but the list has **1100** trips. After the change, both show 1100, and Pier is in the table.", cheat=[("Change Data Source", "Include new rows")],
        excel={"path": "PivotTable Analyze > Data > Change Data Source", "note": "Make your list an <strong>Excel table</strong> first (Ctrl + T, Mac: Command + T). Then new rows are included each time you refresh."}, remember=6),
    quiz("The SUM of your list is 5,400. The Grand Total says 5,150. What can be the reason?", ["New rows are not in the data source, or a filter is on", "The SUM is always bigger", "PivotTables round the numbers, so the total is always smaller", "The Rows box has the wrong field"], "Rows are missing in the PivotTable. Check the data source, the filters and Refresh."),
    quiz("If a field moves from Rows to Columns, the Grand Total changes.", ["False", "True"], "The groups only move to another place. All the rows are still in the table."),
    task("Your turn: the plant shop", """
        The owner corrected the list this morning and added a sale. The PivotTable is out of date.
        - Make the PivotTable use the **whole list**.
        - In **F2**, add up the whole Sold column to check the Grand Total.""",
        piv(["Plant", "Seller", "Sold"], [["Fern", "Ivo", 5], ["Cactus", "Nia", 8], ["Fern", "Nia", 9], ["Mint", "Ivo", 4], ["Mint", "Nia", 6]], {"from": "A1:C5", "rows": ["Plant"], "values": ["Sum of Sold"], "old": {"C4": "7"}}, widths=(76, 68, 60, 20, 68, 60), more={"E2": "SUM"}, extra=2, target=["F2"]),
        [chk("pivot_source", "A1", "The data source is the whole list", "{got}.", is_="A1:C6"), chk("pivot_fresh", "A1", "The PivotTable is up to date", "{got}."), pcell({}, "Sum of Sold", 32, "The Grand Total is 32"), val("F2", 32), fn("F2", "SUM")],
        ["Pivot source A1:C6", "F2: =SUM(C2:C6)"], "Click Change Data Source and type A1:C6. In F2, type =SUM(C2:C6)."))

MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
MEM, VIS = (210, 215, 240, 250, 260, 265, 230, 204, 270, 255, 225, 176), (20, 35, 80, 140, 190, 280, 420, 476, 210, 95, 30, 24)
assert sum(MEM) == 2800 and sum(VIS) == 2000 and max(a + b for a, b in zip(MEM, VIS)) == 680
Y = [[m, k, n] for m, a, b in zip(MON, MEM, VIS) for k, n in (("Member", a), ("Visitor", b))]
WY = (68, 76, 64, 20, 120, 76)
S.lesson("a-year-of-trips", "Quiz and Project: A Year of Trips", "Check the section with a quiz, then find out when the company needs extra staff.",
    learn("Section 5 in a nutshell", """
        - The groups go in **Rows**, and the number goes in **Values**.
        - Put a second field in **Columns** to compare two things.
        - Choose **Sum**, **Count** or **Average** for your question.
        - **Show Values As** gives percentages. Say what they are a part of.
        - A **slicer** shows one part of the data.
        - **Refresh**, and check the **Grand Total**."""),
    quiz("Which calculation shows how long one normal trip is?", ["Average", "Sum", "Count", "% of Grand Total"], "The average is the total divided by the number of trips."),
    quiz("A PivotTable shows the wrong total after you fixed a cell in the list. What do you do?", ["Click Refresh", "Make a new list", "Delete the PivotTable", "Change the font"], "The PivotTable still has the old copy of the list."),
    quiz("You want to compare boys and girls in each year group. Which layout works?", ["Year group in Rows, boys and girls in Columns", "Both fields in Values, and nothing in Rows or Columns", "Year group in Values", "Only one field in Rows"], "Each year group gets a line, and the two numbers are side by side."),
    quiz("A PivotTable can change the numbers in your list.", ["False", "True"], "It only reads the list. That is why it is safe to try things."),
    task("Project, part 1: the busiest month", """
        **A year of trips.** The manager asks: \u201c**When do we need extra staff?**\u201d The list has the trips of members and visitors for each month of last year.
        - Make a PivotTable with **Month** in Rows, **Rider** in Columns and **Sum of Trips** in Values.
        - Look at the Grand Total column. Type the busiest month in **F2**, such as **Mar**.""",
        piv(["Month", "Rider", "Trips"], Y, widths=WY, more={"E1": "Answers", "E2": "Busiest month"}, extra=2, bold=["E1"], target=["F2"]),
        [pfields(["Month"], ["Rider"], [], "Month is in Rows and Rider is in Columns"), pvals(["Sum of Trips"], "Values shows the Sum of Trips"), pcell({"Month": "Aug"}, "Sum of Trips", 680, "August has 680 trips"), txt("F2", "Aug", "F2 has the busiest month")],
        ["Pivot table from A1:C25", "Pivot rows: Month", "Pivot columns: Rider", "Pivot values: Sum of Trips", "F2: Aug"], "Three boxes: Month in Rows, Rider in Columns and Trips in Values. Then find the biggest number in the Grand Total column.", True),
    task("Project, part 2: who comes in summer?", """
        Who makes August so busy?
        - Show the trips as **% of Row Total**.
        - What part of the August trips are from **visitors**? Type it in **F3** with the % sign, such as **25%**.""",
        piv(["Month", "Rider", "Trips"], Y, {"from": "A1:C25", "rows": ["Month"], "cols": ["Rider"], "values": ["Sum of Trips"]}, widths=WY, more={"E1": "Answers", "E2": "Busiest month", "F2": "Aug", "E3": "Visitors in Aug"}, extra=2, bold=["E1"], target=["F3"]),
        [chk("pivot_as", "A1", "The numbers are a part of the row total", "{got}.", val="Sum of Trips", is_="% of Row Total"), pcell({"Month": "Aug", "Rider": "Visitor"}, "Sum of Trips", 0.7, "The PivotTable shows the part of visitors in August"), val("F3", 0.7, "F3 shows the part of visitors in August", False, 0.001)],
        ["Show Sum of Trips as % of Row Total", "F3: 70%"], "Right-click a number and choose Show Values As > % of Row Total. Then find the row Aug and the column Visitor.", True),
    task("Project, part 3: only the visitors", """
        The extra staff will help visitors. When do they come?
        - Add a slicer for **Rider** and show only **Visitor**.
        - Show the trips as **% of Grand Total**.
        - Which three months have the biggest parts? Type their names in **F4**, **F5** and **F6**, with the biggest first.""",
        piv(["Month", "Rider", "Trips"], Y, {"from": "A1:C25", "rows": ["Month"], "values": ["Sum of Trips"]}, True, WY, {"E1": "Answers", "E4": "Biggest part", "E5": "Second", "E6": "Third"}, 2, bold=["E1"], target=["F4", "F5", "F6"]),
        [chk("pivot_slicer", "A1", "The slicer shows only Visitor", "{got}.", field="Rider", is_=["Visitor"]), chk("pivot_as", "A1", "The numbers are a part of the Grand Total", "{got}.", val="Sum of Trips", is_="% of Grand Total"), txt("F4", "Aug", "F4 has the month with the biggest part"), txt("F5", "Jul", "F5 has the second month"), txt("F6", "Jun", "F6 has the third month")],
        ["Slicer Rider", "Slicer Rider shows Visitor", "Show Sum of Trips as % of Grand Total", "F4: Aug", "F5: Jul", "F6: Jun"], "Click Slicer, tick Rider and click Visitor. Then use Show Values As > % of Grand Total.", True),
    learn("Now try it in Excel", """
        The practice file has 1,200 trips of a whole year, with the date, the station, the rider and the minutes.
        1. Make the list an Excel table and insert a PivotTable.
        2. Count the trips for each month and station.
        3. Add a slicer for the rider.
        4. Check the Grand Total. Then compare your numbers with the model answer.""", practice=True,
        after="A sentence for the manager: \u201cWe need extra staff in June, July and August. More than half of all visitor trips are in these three months, and in August 7 of 10 trips are by visitors.\u201d"))
assert (420 + 476 + 280) / 2000 > 0.5

C6 = [["Art", "Mon", 12], ["Art", "Fri", 18], ["Chess", "Mon", 9], ["Chess", "Fri", 6], ["Drama", "Fri", 15]]
CP = lambda **k: piv(["Club", "Day", "Pupils"], C6, {"from": "A1:C6", "rows": ["Club"], "values": ["Sum of Pupils"], **k}, widths=(72, 60, 68))
FR = [["Ben", "City", 10], ["Ben", "Airport", 42], ["Sia", "City", 14], ["Sia", "City", 12]]
S.concept("your-first-pivottable", "A first PivotTable", "A PivotTable makes a small summary from a long list.", ["Click a cell in the list.", "Choose Insert &gt; PivotTable and click OK.", "Put the groups in Rows.", "Put the number in Values."],
    ("After-school clubs", "Take **Club** out of Rows and put **Day** there.", CP(), ["Club: Art 30, Chess 15 and Drama 15.", "Day: Mon 21 and Fri 39.", "The Grand Total is 60 each time."]),
    [("The number in Rows and the groups in Values", "You get one line for each number.", "Groups in Rows, number in Values"), ("A list with an empty heading", "Excel cannot make the PivotTable.", "Give every column a name")],
    [("Easy", "Two drivers", "Make a PivotTable with **Driver** in Rows and the total **Fare** in Values.", piv(["Driver", "Trip", "Fare"], FR, widths=(72, 80, 60)), ["Pivot table from A1:C5", "Pivot rows: Driver", "Pivot values: Sum of Fare"], "Ben has 52 and Sia has 26.")])
S.concept("rows-and-columns-together", "Rows and columns", "Two fields give you a table with a number for each pair.", ["Put the longer list of groups in Rows.", "Put the shorter one in Columns.", "Read the cell where a row and a column meet."],
    ("Clubs on two days", "Find the number for Art on Friday.", CP(cols=["Day"]), ["Art on Friday has 18 pupils.", "Drama on Monday is empty: there is no Drama on Monday."]),
    [("20 groups in Columns", "The table is too wide to read.", "Put them in Rows"), ("Reading an empty cell as a mistake", "It means that there are no such rows.", "Say: none")],
    [("Medium", "City or airport?", "Put **Driver** in Rows, **Trip** in Columns and the total **Fare** in Values.", piv(["Driver", "Trip", "Fare"], FR, widths=(72, 80, 60)), ["Pivot table from A1:C5", "Pivot rows: Driver", "Pivot columns: Trip", "Pivot values: Sum of Fare"], "Sia has 26 for City and nothing for Airport.")])
S.concept("sum-count-or-average", "Sum, Count and Average", "The question tells you which calculation to use.", ["How much in total? Use Sum.", "How many? Use Count.", "How much for one? Use Average.", "Change it in Value Field Settings."],
    ("Three ways to look at a club", "Change **Sum** to **Average**.", CP(), ["Art has a Sum of 30, a Count of 2 and an Average of 15."]),
    [("A Sum of ages", "The total of all ages means nothing.", "Average of Age"), ("Count of Fare when you want the money", "There is text in the Fare column.", "Clean the column, Refresh, choose Sum")],
    [("Easy", "The average fare", "Change the PivotTable so that it shows the **average** fare.", piv(["Driver", "Trip", "Fare"], FR, {"from": "A1:C5", "rows": ["Driver"], "values": ["Sum of Fare"]}, widths=(72, 80, 60)), ["Pivot values: Average of Fare"], "Ben has an average of 26 and Sia has 13.")])
S.concept("show-values-as-a-percentage", "Percentages in a PivotTable", "A percentage shows how big a part is.", ["Right-click a number.", "Choose Show Values As.", "Choose % of Grand Total for a part of everything.", "Choose % of Row Total for a part of one row."],
    ("The size of each club", "The numbers are a part of all 60 pupils.", CP(then=["Show Sum of Pupils as % of Grand Total"]), ["Art has 50% of the pupils. Chess and Drama have 25% each."]),
    [("\u201c90% are in summer\u201d", "90% of what?", "\u201c90% of the trips from Park are in summer\u201d")],
    [("Medium", "The part of each driver", "Show the fares as **% of Grand Total**.", piv(["Driver", "Trip", "Fare"], [["Ben", "City", 10], ["Ben", "Airport", 20], ["Sia", "City", 6], ["Sia", "City", 4]], {"from": "A1:C5", "rows": ["Driver"], "values": ["Sum of Fare"]}, widths=(72, 80, 60)), ["Show Sum of Fare as % of Grand Total"], "Ben has 30 of 40, which is 75%. Sia has 25%.")])
S.concept("filters-and-slicers", "Filters and slicers", "Look at a part of the data without a new PivotTable.", ["Click the PivotTable.", "Choose Insert Slicer and tick a field.", "Click a button in the slicer.", "Click Clear Filters to see everything again."],
    ("One day at a time", "Click **Mon** in the slicer.", piv(["Club", "Day", "Pupils"], C6, {"from": "A1:C6", "rows": ["Club"], "values": ["Sum of Pupils"], "then": ["Slicer Day"]}, True, (72, 60, 68)), ["On Monday, Art has 12 pupils and Chess has 9. The Grand Total is 21."]),
    [("Sharing a table with a filter that nobody sees", "People think that it is all the data.", "Leave the slicer on the page, or write it in the title")],
    [("Medium", "Only the city", "Add a slicer for **Trip** and show only **City**.", piv(["Driver", "Trip", "Fare"], FR, {"from": "A1:C5", "rows": ["Driver"], "values": ["Sum of Fare"]}, True, (72, 80, 60)), ["Slicer Trip", "Slicer Trip shows City"], "Ben has 10 and Sia has 26.")])
S.concept("refresh-and-check-the-total", "Refresh and check", "A PivotTable can be out of date, or miss rows.", ["Choose Refresh after each change in the list.", "Check that the data source has all the rows.", "Compare the Grand Total with a SUM."],
    ("A new number", "Change **C2** to 20. Then click **Refresh**.", CP(), ["Art changes from 30 to 38, but only after Refresh."]),
    [("Typing a new row under the list and refreshing", "The row is outside the data source.", "Change Data Source, or use an Excel table")],
    [("Medium", "One more trip", "The last trip is not in the PivotTable. Make it use the whole list.", piv(["Driver", "Trip", "Fare"], FR + [["Ben", "City", 8]], {"from": "A1:C5", "rows": ["Driver"], "values": ["Sum of Fare"]}, widths=(72, 80, 60)), ["Pivot source A1:C6"], "Ben has 60 now, and the Grand Total is 86.")])

if __name__ == "__main__":
    S.write("Notes for Data Analysis Basic Section 5: PivotTables with Rows, Columns and Values, Sum, Count and Average, percentages, slicers, and how to refresh and check the total.")
