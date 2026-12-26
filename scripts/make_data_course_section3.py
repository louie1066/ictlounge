"""Data Analysis Basic, Section 3 Summarise with Formulas: section-3.json and notes-3.json. Run: python3 scripts/make_data_course_section3.py
Pictures: scripts/make_data_course_pics.py 3. Practice files: scripts/make_data_course_practice.py 3.
Checked against Microsoft's pages (26 Dec 2026): MEDIAN, MODE.SNGL (it gives #N/A when no number comes twice), COUNTIFS, SUMIFS (the numbers to add come first), AVERAGEIFS."""
from data_course_lib import *  # noqa: F403

T = {
    "Median": ("The number in the middle when you put the values in order.", "3, 5, 9: the median is 5"),
    "Mode": ("The value that comes most often.", "2, 4, 4, 7: the mode is 4"),
    "Outlier": ("A value that is far away from the others.", "12, 15, 14, 180", "180"),
    "Range": ("The largest value minus the smallest value.", "=MAX(B2:B9)-MIN(B2:B9)"),
    "Condition": ("A test that a row must pass to be counted.", "Station is Harbour"),
    "COUNTIFS": ("Counts the rows that pass all your conditions.", "=COUNTIFS(A2:A9,\"Sat\",B2:B9,\"Park\")", "COUNTIFS"),
    "SUMIFS": ("Adds the numbers in the rows that pass all your conditions.", "=SUMIFS(C2:C9,B2:B9,\"Park\")", "SUMIFS"),
    "AVERAGEIFS": ("Works out the average for the rows that pass all your conditions.", "=AVERAGEIFS(C2:C9,B2:B9,\"Park\")", "AVERAGEIFS"),
    "Share of the total": ("One part divided by the whole, as a percentage.", "20 of 80 trips is 25%"),
    "Percentage change": ("How much a number grew or fell, compared with where it started.", "(New - Old) / Old"),
    "Rate": ("A number for each one of something, such as each bike or each day.", "80 trips per bike"),
    "Fair comparison": ("Comparing things of different sizes with a rate, not with totals.", "Trips per bike, not trips"),
}
REM = {
    1: ["One very big value pulls the mean up, but it does not move the median much.", "If the mean and the median are far apart, look for an outlier."],
    2: ["Two groups can have the same mean and a very different range.", "Look at the smallest and the largest value to find mistakes."],
    3: ["COUNTIFS needs pairs: a range, then its condition.", "Every range must have the same number of rows."],
    4: ["In SUMIFS and AVERAGEIFS, the numbers come first and the conditions come after.", "Put the word in a cell and use the cell. Then you can fill the formula down."],
    5: ["Lock the total with $ before you fill a share down.", "In a percentage change, always divide by the old number."],
    6: ["Big groups have big totals. Use a rate to compare them.", "Say what the rate is per: per bike, per day or per person."],
}
AUTO_BOX = {"mouse": "Select a range of numbers and look at the <strong>status bar</strong> at the bottom of the window. It shows the average, the count and the sum without a formula.", "note": "Right-click the status bar to add the minimum and the maximum. <strong>Google Sheets:</strong> the box is at the bottom right."}
IFS_BOX = {"path": "Formulas > Function Library > More Functions > Statistical", "note": "Type the formula, or choose COUNTIFS here to get a box with one line for each part. <strong>Google Sheets:</strong> COUNTIFS, SUMIFS and AVERAGEIFS work in the same way."}
SUM_BOX = {"path": "Formulas > Function Library > Math & Trig > SUMIFS", "note": "AVERAGEIFS is in another menu: More Functions &gt; Statistical. You can also type the formula. <strong>Google Sheets:</strong> both functions work in the same way."}
PCT_BOX = {"path": "Home > Number > Percent Style", "win": "Ctrl + Shift + %", "mac": "Control + Shift + %", "note": "Excel keeps 0.25 in the cell and shows 25%. Do not multiply by 100 yourself. <strong>Google Sheets:</strong> Format &gt; Number &gt; Percent."}
P = {"nf": "percent"}

S = Section(3, "Summarise with Formulas", "", T, REM)
S.lesson("mean-median-and-mode", "Mean, Median and Mode", "Meet three kinds of \u201ctypical\u201d value, and see how one strange number changes only one of them.",
    learn("What is a typical trip?", """
        Seven people hired a bike at Castle. What is a typical trip?
        {T}
        **E1** shows the mean and **E2** shows the median. Both are 15 minutes.
        Now type **120** in **B8**. Somebody forgot to lock the bike! What happens to E1 and E2?""",
        ["Median"], sheet({**table(["Rider", "Minutes"], [["Ana", 12], ["Ben", 14], ["Cai", 15], ["Dee", 15], ["Eli", 16], ["Fay", 18], ["Gus", 15]]), "D1": "Mean", "E1": "=AVERAGE(B2:B8)", "D2": "Median", "E2": "=MEDIAN(B2:B8)"}, 5, 8, widths=(72, 80, 24, 80, 64), open=["B8"], target=["B8"]),
        ("mean-and-median-outlier", "Seven trips. With 15 at the end, the mean and the median are both 15. With 120 at the end, the mean jumps to 30 but the median stays at 15"),
        after="The mean jumps to **30**, but nobody rode for 30 minutes! The median is still **15**.", cheat=[("=MEDIAN(B2:B8)", "The number in the middle")]),
    predict("What does =MEDIAN(A1:A5) show?", ["6", "7", "4", "9"], "Put the numbers in order: 2, 4, 6, 9, 14. The one in the middle is 6. The mean is 7.", sheet({"A1": 9, "A2": 2, "A3": 14, "A4": 6, "A5": 4}, 1, 5, head=0)),
    learn("Outliers and the mode", """
        {T}
        An outlier can be a mistake, or it can be real and interesting. Always look at it before you decide.
        {T}
        The mode is good for things that you count, such as shoe sizes or the number of people in a group. Type **=MODE.SNGL(B2:B9)** in **E1**.""",
        ["Outlier", "Mode"], sheet({**table(["Booking", "People"], [[1, 2], [2, 4], [3, 2], [4, 1], [5, 2], [6, 3], [7, 2], [8, 12]]), "D1": "Mode", "D2": "Mean", "E2": "=AVERAGE(B2:B9)"}, 5, 9, widths=(80, 76, 24, 76, 60), target=["E1"]),
        after="Most groups have **2** people. The mean is 3.5, because of one group of 12. If no number comes twice, Excel shows **#N/A**: there is no mode.", cheat=[("=MODE.SNGL(B2:B9)", "The number that comes most often")], remember=1),
    quiz("Five people in a shop earn 20, 21, 22, 23 and 300 (thousand dollars). Which number describes a typical worker best?", ["The median, 22", "The mean, 77.2", "The largest, 300", "The total, 386"], "The owner's 300 is an outlier. It pulls the mean up to a number that nobody earns."),
    task("Your turn: pocket money", """
        Eight friends say how much pocket money they get each week.
        - **E1**: the mean
        - **E2**: the median
        - **E3**: the mode
        - **E4**: which one describes a typical friend better, the **mean** or the **median**? Type the word.""",
        sheet({**table(["Friend", "Money"], [["Ana", 5], ["Ben", 6], ["Cai", 5], ["Dee", 8], ["Eli", 5], ["Fay", 7], ["Gus", 6], ["Hal", 54]]), "D1": "Mean", "D2": "Median", "D3": "Mode", "D4": "Better"}, 5, 9, widths=(72, 72, 24, 76, 76), target=["E1", "E2", "E3", "E4"]),
        [val("E1", 12), fn("E1", "AVERAGE"), val("E2", 6), fn("E2", "MEDIAN"), val("E3", 5), fn("E3", "MODE.SNGL"), txt("E4", "median", "The better number is right")],
        ["E1: =AVERAGE(B2:B9)", "E2: =MEDIAN(B2:B9)", "E3: =MODE.SNGL(B2:B9)", "E4: median"], "Use AVERAGE, MEDIAN and MODE.SNGL with B2:B9. Look at Hal's money before you answer E4."))

S.lesson("smallest-largest-and-range", "Smallest, Largest and Range", "Describe how spread out the values are, and use the ends of the list to find mistakes.",
    learn("The same mean, a different story", """
        Two buses take the same time on average: **20** minutes. Which bus do you want to take to an exam?
        {T}
        1. **B8**: type **=MAX(B2:B6)-MIN(B2:B6)**
        2. Fill it right to **C8**, or type the same formula for column C.""",
        ["Range"], sheet({**table(["Day", "Bus A", "Bus B"], [["Mon", 19, 8], ["Tue", 20, 35], ["Wed", 21, 12], ["Thu", 20, 30], ["Fri", 20, 15]]), "A7": "Mean", "B7": "=AVERAGE(B2:B6)", "C7": "=AVERAGE(C2:C6)", "A8": "Range"}, 3, 8, widths=(76, 72, 72), fill=True, target=["B8", "C8"]),
        ("same-mean-different-range", "Dots for two buses. Bus A is always close to 20 minutes. Bus B goes from 8 to 35 minutes. The mean of both is 20"),
        after="Bus A has a range of **2** minutes and bus B has a range of **27**. Bus A is almost always on time.", excel=AUTO_BOX, cheat=[("=MIN(B2:B9)", "The smallest value"), ("=MAX(B2:B9)", "The largest value"), ("=MAX(B2:B9)-MIN(B2:B9)", "The range")]),
    quiz("The shortest trip is 4 minutes and the longest is 61 minutes. What is the range?", ["57", "65", "61", "32.5"], "Range = largest - smallest = 61 - 4 = 57."),
    learn("Find mistakes at the ends", """
        MIN and MAX are also good detectives. Wrong numbers often sit at the ends.
        This list has the ages of people who hired a bike. Look at the smallest and the largest age. Can both be right?""",
        sheet=sheet({**table(["Rider", "Age"], [["Ana", 34], ["Ben", 27], ["Cai", 200], ["Dee", 41], ["Eli", 19], ["Fay", -5], ["Gus", 52]]), "D1": "Smallest", "E1": "=MIN(B2:B8)", "D2": "Largest", "E2": "=MAX(B2:B8)"}, 5, 8, widths=(72, 64, 24, 84, 64), open=[f"B{r}" for r in range(2, 9)]),
        after="Nobody is 200 years old, and an age cannot be below 0. Perhaps Cai is 20. Do not guess: ask, or leave the cell empty.", remember=2),
    fill("Complete the formulas for the numbers in D2 to D30.", ["Smallest: =[[MIN]](D2:D30)", "Largest: =[[MAX]](D2:D30)", "Range: =MAX(D2:D30)[[-]]MIN(D2:D30)"], ["SMALL", "+"], "The range is the largest value minus the smallest value."),
    task("Your turn: which ice cream shop?", """
        Two shops write down how many ice creams they sell each day.
        - In row 7, work out the **range** for each shop.
        - **B9**: which shop has sales that change more from day to day? Type **North** or **South**.""",
        sheet({**table(["Day", "North", "South"], [["Mon", 52, 20], ["Tue", 48, 75], ["Wed", 50, 31], ["Thu", 55, 90], ["Fri", 45, 34]]), "A7": "Range", "A9": "Changes more"}, 3, 9, widths=(116, 72, 72), target=["B7", "C7", "B9"], bold=["A7", "A9"]),
        [val("B7", 10), val("C7", 70), fn("C7", "MAX"), fn("C7", "MIN"), txt("B9", "South", "The shop is right")], ["B7: =MAX(B2:B6)-MIN(B2:B6)", "C7: =MAX(C2:C6)-MIN(C2:C6)", "B9: South"], "Range = MAX - MIN. A bigger range means that the sales change more."))

DAY = [["Sat", "Harbour", "Visitor", 40], ["Sat", "Park", "Member", 12], ["Sun", "Park", "Visitor", 35], ["Sat", "Harbour", "Member", 15], ["Sun", "Harbour", "Visitor", 38], ["Sat", "Park", "Visitor", 30], ["Sun", "Park", "Member", 10], ["Sat", "Harbour", "Visitor", 45]]
DH, DW = ["Day", "Station", "Rider", "Minutes"], (52, 84, 76, 80, 20, 84, 64)
S.lesson("count-with-conditions", "Count with Conditions: COUNTIFS", "Count only the rows you want, with one condition or more.",
    learn("Harbour trips on Saturday", """
        **Question:** how many trips started at Harbour on Saturday?
        {T}
        Here a row must pass two tests: the day is Sat **and** the station is Harbour.
        {T}
        Type this in **G1**: **=COUNTIFS(A2:A9,"Sat",B2:B9,"Harbour")**""",
        ["Condition", "COUNTIFS"], sheet({**table(DH, DAY), "F1": "Sat, Harbour"}, 7, 9, widths=DW[:5] + (104, 56), target=["G1"]),
        ("countifs-two-gates", "Eight trips go through two gates. The first gate lets through Saturday, 5 trips. The second gate lets through Harbour, 3 trips"), IFS_BOX,
        after="Three rows pass both tests. Check it with your eyes: rows 2, 5 and 9.", cheat=[("=COUNTIFS(A2:A9,\"Sat\",B2:B9,\"Park\")", "Count rows that pass both tests")]),
    quiz("What does =COUNTIFS(C2:C9,\"Member\",D2:D9,\">12\") count?", ["Members with trips of more than 12 minutes", "All the members", "Trips of 12 minutes", "Members or trips of more than 12 minutes"], "Both conditions must be true in the same row. \">12\" means more than 12."),
    learn("Use a cell for the condition", """
        Do not type the word in every formula. Put it in a cell and use the cell.
        Click **G2** and look at the formula: **=COUNTIFS($B$2:$B$9,F2)**. The range is locked with $, and F2 is not. Select **G2:G3** and click **Fill down**.""",
        sheet=sheet({**table(DH, DAY), "F1": "Station", "G1": "Trips", "F2": "Harbour", "G2": "=COUNTIFS($B$2:$B$9,F2)", "F3": "Park"}, 7, 9, widths=DW, fill=True, target=["G3"]),
        after="Now you have a small table that answers the question for each station. There are 8 trips: 4 + 4.", remember=3),
    quiz("Which formula is wrong?", ["=COUNTIFS(A2:A9,\"Sat\",B2:B8,\"Park\")", "=COUNTIFS(A2:A9,\"Sat\",B2:B9,\"Park\")", "=COUNTIFS(D2:D9,\">20\")", "=COUNTIFS(C2:C9,\"Visitor\")"], "A2:A9 has 8 rows, but B2:B8 has 7. The ranges must be the same size, or you get an error."),
    task("Your turn: who rides at the weekend?", """
        Count the trips for each kind of rider on each day. Type a formula in every marked cell.""",
        sheet({**table(DH, DAY), "F1": "", "G1": "Sat", "H1": "Sun", "F2": "Member", "F3": "Visitor"}, 8, 9, widths=DW + (64,), fill=True, target=["G2", "H2", "G3", "H3"]),
        [val("G2", 2, "Members on Saturday: 2"), val("H2", 1, "Members on Sunday: 1"), val("G3", 3, "Visitors on Saturday: 3"), val("H3", 2, "Visitors on Sunday: 2"), fn("G2", "COUNTIFS")],
        ["G2: =COUNTIFS($A$2:$A$9,G$1,$C$2:$C$9,$F2)", "H2: =COUNTIFS($A$2:$A$9,H$1,$C$2:$C$9,$F2)", "G3: =COUNTIFS($A$2:$A$9,G$1,$C$2:$C$9,$F3)", "H3: =COUNTIFS($A$2:$A$9,H$1,$C$2:$C$9,$F3)"],
        "For G2: =COUNTIFS(A2:A9,\"Sat\",C2:C9,\"Member\"). Change the two words for the other cells. Together they make 8."))

S.lesson("totals-and-averages-for-a-group", "Totals and Averages for a Group: SUMIFS and AVERAGEIFS", "Add up or average the numbers of one group, and compare the groups.",
    learn("Add up one group", """
        **Question:** how many minutes did people ride from each station?
        {T}
        SUMIFS needs three parts: the numbers to add, the range to test and the condition.
        Type this in **G2** and fill it down: **=SUMIFS($D$2:$D$9,$B$2:$B$9,F2)**""",
        ["SUMIFS"], sheet({**table(DH, DAY), "F1": "Station", "G1": "Minutes", "F2": "Harbour", "F3": "Park"}, 7, 9, widths=DW[:6] + (76,), fill=True, target=["G2", "G3"]),
        ("sumifs-three-parts", "The formula SUMIFS split into three parts: add these numbers, D2:D9; look in this range, B2:B9; and find this word, F2"), SUM_BOX,
        after="Harbour has **138** minutes and Park has **87**. Together they make 225, the same as the total of column D.", cheat=[("=SUMIFS(D2:D9,B2:B9,\"Park\")", "Add up the rows of one group")]),
    predict("What does =SUMIFS(B2:B5,A2:A5,\"Tea\") show?", ["9", "4", "5", "14"], "The rows with Tea have 4 and 5. 4 + 5 = 9.", sheet(table(["Drink", "Sold"], [["Tea", 4], ["Juice", 3], ["Tea", 5], ["Milk", 2]]), 2, 5, widths=(76, 64))),
    learn("The average of one group", """
        {T}
        **Question:** do visitors ride for longer than members? Type this in **G2** and fill it down:
        **=AVERAGEIFS($D$2:$D$9,$C$2:$C$9,F2)**""",
        ["AVERAGEIFS"], sheet({**table(DH, DAY), "F1": "Rider", "G1": "Average", "F2": "Member", "F3": "Visitor"}, 7, 9, widths=DW[:6] + (76,), fill=True, target=["G2", "G3"]),
        after="Members ride for about **12.3** minutes and visitors for **37.6** minutes. In this small list, visitors ride about three times as long.", cheat=[("=AVERAGEIFS(D2:D9,C2:C9,\"Member\")", "The average of one group")], remember=4),
    fill("Put the parts of the formula in the right order: the total sales (C) for the town in F2 (A).", ["=SUMIFS([[C2:C20]],[[A2:A20]],[[F2]])"], ["A2:C20", "\"F2\""], "The numbers come first, then the range to test, then the condition. A cell such as F2 has no quotes."),
    task("Find the mistake: the wrong average", """
        This sheet should show the average **price** for each kind of ticket. But **F2** shows the average of the wrong column, and **F3** has a mistake in its condition.
        Fix both formulas.""",
        sheet({**table(["Kind", "Sold", "Price"], [["Child", 12, 4], ["Adult", 20, 9], ["Child", 8, 6], ["Adult", 14, 11], ["Child", 10, 5]]), "E1": "Kind", "F1": "Price", "E2": "Child", "F2": "=AVERAGEIFS(B2:B6,A2:A6,E2)", "E3": "Adult", "F3": "=AVERAGEIFS(C2:C6,A2:A6,\"E3\")"}, 6, 6, widths=(68, 60, 60, 20, 68, 76), open=["F2", "F3"], target=["F2", "F3"]),
        [val("F2", 5, "The average child price is 5"), val("F3", 10, "The average adult price is 10"), fn("F2", "AVERAGEIFS"), fn("F3", "AVERAGEIFS")], ["F2: =AVERAGEIFS(C2:C6,A2:A6,E2)", "F3: =AVERAGEIFS(C2:C6,A2:A6,E3)"],
        "The prices are in column C. With quotes, \"E3\" is a word and not the cell E3."),
    quiz("AVERAGEIFS shows #DIV/0!. What is the most likely reason?", ["No row passes the condition", "The average is 0", "There are too many rows", "The column is too narrow"], "The average of no rows cannot be worked out. Check the spelling of the condition and look for extra spaces."))

ST = [["Harbour", 3200], ["Castle", 1400], ["Market", 2200], ["Park", 1200]]
S.lesson("percentages-and-change", "Percentages and Percentage Change", "Show a part of the whole, and show how much a number grew or fell.",
    learn("A share of the total", """
        3,200 trips started at Harbour. Is that a lot? It depends on the total.
        {T}
        Type **=B2/$B$6** in **C2** and fill it down to C5. The $ signs keep the total in place.""",
        ["Share of the total"], sheet({**table(["Station", "Trips", "Share"], ST), "A6": "Total", "B6": "=SUM(B2:B5)"}, 3, 6, widths=(84, 76, 76), fill=True, target=["C2", "C3", "C4", "C5"], fmt={f"C{r}": P for r in range(2, 6)}, bold=["A6"]),
        ("share-of-the-total", "A bar split into four parts: Harbour 40%, Market 27.5%, Castle 17.5% and Park 15%. Together they make 100%"), PCT_BOX,
        after="Harbour has **40%** of all the trips. The four shares add up to 100%. Excel may show 17.5% as 18%, because it shows no decimals.", cheat=[("=B2/$B$6", "Share of the total. Then use Percent Style")]),
    quiz("A school has 200 pupils. 50 of them cycle to school. What share is that?", ["25%", "50%", "4%", "150%"], "50 / 200 = 0.25, and that is 25%."),
    learn("Did it grow or fall?", """
        Park had 800 trips last year and 1,200 this year.
        {T}
        The change is 1,200 - 800 = 400 trips. Compared with the old 800, that is 400 / 800 = 50%.
        Type **=(C2-B2)/B2** in **D2** and fill it down.""",
        ["Percentage change"], sheet(table(["Station", "Last year", "This year", "Change"], [["Harbour", 2560, 3200], ["Castle", 1750, 1400], ["Market", 2000, 2200], ["Park", 800, 1200]]), 4, 5, widths=(84, 84, 84, 76), fill=True, target=["D2", "D3", "D4", "D5"], fmt={f"D{r}": P for r in range(2, 6)}),
        ("percentage-change-steps", "Three steps. 1: new minus old, 1200 - 800 = 400. 2: divide by the old number, 400 / 800 = 0.5. 3: show it as a percentage, 50%"),
        after="Harbour **+25%**, Castle **-20%**, Market **+10%** and Park **+50%**. A minus sign means that the number fell.", cheat=[("=(C2-B2)/B2", "Percentage change: (new - old) / old")], remember=5),
    quiz("A bus ticket goes from $4 to $5. What is the percentage change?", ["25%", "20%", "1%", "80%"], "The change is 1, and the old price is 4. 1 / 4 = 25%. If you divide by the new price, you get 20%, and that is wrong."),
    task("Your turn: the school canteen", """
        The canteen compares two terms.
        - **D2 to D4**: the share of the total for **Term 2**
        - **E2 to E4**: the percentage change from Term 1 to Term 2""",
        sheet({**table(["Food", "Term 1", "Term 2", "Share", "Change"], [["Pasta", 400, 500], ["Salad", 200, 300], ["Pizza", 250, 200]]), "A5": "Total", "B5": "=SUM(B2:B4)", "C5": "=SUM(C2:C4)"}, 5, 5, widths=(72, 72, 72, 72, 76), fill=True, target=[f"{c}{r}" for c in "DE" for r in (2, 3, 4)], fmt={f"{c}{r}": P for c in "DE" for r in (2, 3, 4)}, bold=["A5"]),
        [val("D2", 0.5, "Pasta has 50% of Term 2"), val("D3", 0.3, "Salad has 30%"), val("D4", 0.2, "Pizza has 20%"), val("E2", 0.25, "Pasta grew by 25%"), val("E3", 0.5, "Salad grew by 50%"), val("E4", -0.2, "Pizza fell by 20%")],
        [f"D{r}: =C{r}/$C$5" for r in (2, 3, 4)] + [f"E{r}: =(C{r}-B{r})/B{r}" for r in (2, 3, 4)], "D2: =C2/$C$5. E2: =(C2-B2)/B2. Then fill both columns down."))

S.lesson("fair-comparisons", "Fair Comparisons: per Bike, per Day", "Learn why the biggest total is not always the best, and compare groups with a rate.",
    learn("Is Harbour really the best?", """
        Harbour has the most trips. But Harbour also has the most bikes! That is not a fair race.
        {T}{T}
        Type **=B2/C2** in **D2** and fill it down. Which station uses its bikes the most?""",
        ["Rate", "Fair comparison"], sheet(table(["Station", "Trips", "Bikes", "Per bike"], [[a, b, c] for (a, b), c in zip(ST, (40, 20, 25, 12))]), 4, 5, widths=(84, 72, 68, 80), fill=True, target=["D2", "D3", "D4", "D5"]),
        ("total-or-rate", "Two bar charts. By total trips, Harbour is first with 3200. By trips per bike, Park is first with 100 and Harbour has 80"),
        after="Park has **100** trips for each bike and Harbour has only **80**. Park is the smallest station, but its bikes work the hardest.", cheat=[("=B2/C2", "A rate: the total divided by the size of the group")]),
    quiz("Town A had 60 accidents and has 30,000 people. Town B had 20 accidents and has 5,000 people. Which town has more accidents for its size?", ["Town B: 4 per 1,000 people", "Town A: 60 accidents is more than 20", "They are the same", "You cannot know"], "Town A has 60 / 30 = 2 per 1,000 people. Town B has 20 / 5 = 4 per 1,000 people."),
    learn("Per what?", """
        A rate always needs something to divide by. Choose it with the question in mind:
        - Is the station busy? **Trips per day**
        - Do we need more bikes? **Trips per bike**
        - Do people like it? **Trips per member**
        Be careful with time too. June has 30 days and May has 31, and a shop that is closed on Mondays has fewer days.""",
        img=("per-what", "One number, 3200 trips, divided in three ways: by 200 days it is 16 per day, by 40 bikes it is 80 per bike, by 640 members it is 5 per member"), remember=6),
    fill("Complete the rates.", ["Trips per bike = trips / [[bikes]]", "Sales per day = sales / [[days]]"], ["trips", "sales"], "Divide by the thing that comes after the word per."),
    task("Your turn: the reading race", """
        Three classes read books for a month. The head teacher wants to give a prize to the class that reads the most. The classes have different sizes.
        - **D2 to D4**: the books per pupil
        - **B6**: the class that should get the prize""",
        sheet({**table(["Class", "Books", "Pupils", "Per pupil"], [["7A", 90, 30], ["7B", 84, 21], ["7C", 75, 25]]), "A6": "Prize"}, 4, 6, widths=(72, 72, 72, 84), fill=True, target=["D2", "D3", "D4", "B6"], bold=["A6"]),
        [val("D2", 3), val("D3", 4), val("D4", 3), refs("D3"), txt("B6", "7B", "The prize goes to the right class")], ["D2: =B2/C2", "D3: =B3/C3", "D4: =B4/C4", "B6: 7B"], "Divide the books by the pupils. 7A read the most books, but it is also the biggest class."))

WK = [["Mon", "Harbour", 42], ["Mon", "Park", 20], ["Tue", "Harbour", 38], ["Tue", "Park", 24], ["Wed", "Harbour", 40], ["Wed", "Park", 22], ["Sat", "Harbour", 61], ["Sat", "Park", 48], ["Sun", "Harbour", 59], ["Sun", "Park", 46]]
S.lesson("which-station-works-hardest", "Quiz and Project: Which Station Works Hardest?", "Check the section with a quiz, then compare four stations in a fair way.",
    learn("Section 3 in a nutshell", """
        - The **mean**, the **median** and the **mode** are three kinds of typical value.
        - The **range** shows how spread out the values are.
        - **COUNTIFS**, **SUMIFS** and **AVERAGEIFS** work with the rows that pass your conditions.
        - A **share** is a part of the total. A **percentage change** compares new with old.
        - A **rate** makes a comparison fair."""),
    quiz("A list of house prices has one castle that costs 9 million. Which number do you use for a typical house?", ["The median", "The mean", "The range", "The total"], "The castle is an outlier. It pulls the mean up, but not the median."),
    quiz("Which formula adds the sales in C for the shop in F2, when the shops are in A?", ["=SUMIFS(C2:C50,A2:A50,F2)", "=SUMIFS(A2:A50,F2,C2:C50)", "=SUMIFS(F2,A2:A50,C2:C50)", "=COUNTIFS(C2:C50,F2)"], "In SUMIFS, the numbers to add come first."),
    quiz("A club had 40 members and now has 30. What is the percentage change?", ["-25%", "-33%", "-10%", "75%"], "(30 - 40) / 40 = -0.25, and that is -25%."),
    quiz("Shop X sold 500 loaves in 10 days. Shop Y sold 420 loaves in 7 days. Which shop sells more per day?", ["Shop Y, with 60 per day", "Shop X, with 500 loaves", "Shop X, with 50 per day", "They sell the same"], "500 / 10 = 50 and 420 / 7 = 60."),
    task("Project, part 1: a week at two stations", """
        The manager asks: \u201c**Which station works hardest?**\u201d Start with five days at two stations. Use formulas in the marked cells.
        - Row 2: the **total trips** for each station
        - Row 3: the **average trips per day**
        - Row 4: the number of days with **more than 45** trips""",
        sheet({**table(["Day", "Station", "Trips"], WK), "F1": "Harbour", "G1": "Park", "E2": "Total", "E3": "Average", "E4": "Over 45"}, 7, 11, widths=(52, 80, 60, 20, 76, 80, 60), target=[f"{c}{r}" for c in "FG" for r in (2, 3, 4)], fill=True),
        [val("F2", 240), val("G2", 160), fn("F2", "SUMIFS"), val("F3", 48), val("G3", 32), fn("F3", "AVERAGEIFS"), val("F4", 2), val("G4", 2), fn("F4", "COUNTIFS")],
        [f"{c}2: =SUMIFS($C$2:$C$11,$B$2:$B$11,{c}1)" for c in "FG"] + [f"{c}3: =AVERAGEIFS($C$2:$C$11,$B$2:$B$11,{c}1)" for c in "FG"] + [f"{c}4: =COUNTIFS($B$2:$B$11,{c}1,$C$2:$C$11,\">45\")" for c in "FG"],
        "F2: =SUMIFS(C2:C11,B2:B11,F1). F3 is the same with AVERAGEIFS. F4: =COUNTIFS(B2:B11,F1,C2:C11,\">45\").", True),
    task("Project, part 2: a fair comparison", """
        Now use the whole year and all four stations. Type formulas in the marked cells and fill them down.
        - **D**: the share of all trips
        - **E**: the percentage change from last year
        - **F**: the trips per bike
        - **B8**: the station that works hardest for its number of bikes""",
        sheet({**table(["Station", "This year", "Last year", "Share", "Change", "Per bike", "Bikes"], [["Harbour", 3200, 2560, "", "", "", 40], ["Castle", 1400, 1750, "", "", "", 20], ["Market", 2200, 2000, "", "", "", 25], ["Park", 1200, 800, "", "", "", 12]]), "A6": "Total", "B6": "=SUM(B2:B5)", "A8": "Hardest"}, 7, 8, widths=(80, 80, 80, 68, 72, 76, 60), fill=True, bold=["A6", "A8"],
              target=[f"{c}{r}" for c in "DEF" for r in range(2, 6)] + ["B8"], fmt={f"{c}{r}": P for c in "DE" for r in range(2, 6)}),
        [val("D2", 0.4, "Harbour has 40% of the trips"), val("D5", 0.15, "Park has 15% of the trips"), val("E3", -0.2, "Castle fell by 20%"), val("E5", 0.5, "Park grew by 50%"), val("F2", 80), val("F4", 88), val("F5", 100), txt("B8", "Park", "The station is right")],
        [f"D{r}: =B{r}/$B$6" for r in range(2, 6)] + [f"E{r}: =(B{r}-C{r})/C{r}" for r in range(2, 6)] + [f"F{r}: =B{r}/G{r}" for r in range(2, 6)] + ["B8: Park"],
        "D2: =B2/$B$6. E2: =(B2-C2)/C2. F2: =B2/G2. Then compare the numbers in column F.", True),
    learn("Now try it in Excel", """
        The practice file has 28 days of trips from the four stations.
        1. For each station, work out the total, the mean per day and the range.
        2. Work out the share and the trips per bike.
        3. Find the mean and the median of all the numbers. Why are they different?
        4. Write one sentence for the manager. Then look at the model answer.""", practice=True,
        after="A sentence for the manager: \u201cPark works hardest. It has only 15% of the trips, but each of its bikes makes **100** trips a year. Harbour's bikes make 80.\u201d"))

HOP = [["Ana", "Blue", 8], ["Ben", "Red", 5], ["Cai", "Blue", 6], ["Dee", "Red", 7], ["Eli", "Blue", 40]]
HW3 = (68, 64, 64, 20, 84, 64)
S.concept("mean-median-and-mode", "Mean, median and mode", "Choose the number that describes a typical value best.", ["Work out the mean and the median.", "Compare them.", "If they are far apart, look for an outlier.", "Use the median when there is an outlier."],
    ("Goals in a season", "Change **C6** from 40 to 9. Watch both numbers.", sheet({**table(["Name", "Team", "Goals"], HOP), "E1": "Mean", "F1": "=AVERAGE(C2:C6)", "E2": "Median", "F2": "=MEDIAN(C2:C6)"}, 6, 6, widths=HW3, open=["C6"]), ["With 40, the mean is 13.2 and the median is 7.", "With 9, both are 7."]),
    [("Using the mean for house prices", "A few very expensive houses pull it up.", "Use the median"), ("Deleting an outlier at once", "It can be real.", "Look at it first, and write it in the log")],
    [("Easy", "Shoe sizes", "In **D1**, show the size that the shop sells most often.", sheet({**table(["Sale", "Size"], [[1, 39], [2, 41], [3, 39], [4, 42], [5, 39], [6, 40]]), "C1": "Mode"}, 4, 7, widths=(60, 60, 68, 60), target=["D1"]), ["D1: =MODE.SNGL(B2:B7)"], "Size 39 comes three times.")])
S.concept("smallest-largest-and-range", "MIN, MAX and the range", "The range tells you how much the values change.", ["Find the smallest value with MIN.", "Find the largest value with MAX.", "Subtract: largest - smallest.", "Ask if the two ends can be right."],
    ("Goals again", "Look at the range. One player changes it a lot.", sheet({**table(["Name", "Team", "Goals"], HOP), "E1": "Smallest", "F1": "=MIN(C2:C6)", "E2": "Largest", "F2": "=MAX(C2:C6)", "E3": "Range", "F3": "=F2-F1"}, 6, 6, widths=HW3, open=["C6"]), ["The range is 40 - 5 = 35.", "Without the outlier it is only 3."]),
    [("\u201cBoth buses take 20 minutes\u201d", "One of them can take 35 minutes on a bad day.", "Give the mean and the range"), ("Range = 5 to 40", "The range is one number.", "Range = 35")],
    [("Easy", "The coldest and the warmest", "Work out the range of the temperatures in **B7**.", sheet({**table(["Day", "Degrees"], [["Mon", 14], ["Tue", 9], ["Wed", 17], ["Thu", 21], ["Fri", 12]]), "A7": "Range"}, 2, 7, widths=(76, 80), target=["B7"]), ["B7: =MAX(B2:B6)-MIN(B2:B6)"], "21 - 9 = 12 degrees.")])
S.concept("count-with-conditions", "COUNTIFS", "Count the rows that pass one test or more.", ["Write the first range and its condition.", "Add another pair for each condition.", "Lock the ranges with $ if you fill the formula.", "Check the count with a filter."],
    ("Blue players with more than 7 goals", "Look at the formula in **F1**. Change the 7 to 5.", sheet({**table(["Name", "Team", "Goals"], HOP), "E1": "Blue, >7", "F1": "=COUNTIFS(B2:B6,\"Blue\",C2:C6,\">7\")"}, 6, 6, widths=HW3, open=["F1"]), ["Two blue players have more than 7 goals: Ana and Eli.", "With >5 the answer is 3."]),
    [("=COUNTIFS(B2:B6,Blue)", "A word needs quotes.", "=COUNTIFS(B2:B6,\"Blue\")"), ("=COUNTIFS(C2:C6,>7)", "The sign and the number need quotes too.", "=COUNTIFS(C2:C6,\">7\")")],
    [("Medium", "Red and small", "In **F1**, count the **Red** players with **fewer than 6** goals.", sheet({**table(["Name", "Team", "Goals"], HOP), "E1": "Red, <6"}, 6, 6, widths=HW3, target=["F1"]), ["F1: =COUNTIFS(B2:B6,\"Red\",C2:C6,\"<6\")"], "Only Ben: he is red and has 5 goals.")])
S.concept("totals-and-averages-for-a-group", "SUMIFS and AVERAGEIFS", "Add up or average the numbers of one group.", ["Start with the numbers to add or average.", "Add the range to test.", "Add the condition: a word in quotes or a cell.", "Check that the groups add up to the total."],
    ("Two teams", "**F1** has the total goals of the blue team. Change it to **Red**.", sheet({**table(["Name", "Team", "Goals"], HOP), "E1": "Blue", "F1": "=SUMIFS(C2:C6,B2:B6,E1)"}, 6, 6, widths=HW3, open=["E1"]), ["Blue has 54 goals and Red has 12.", "Together they have 66, the total of the column."]),
    [("=SUMIFS(B2:B6,\"Blue\",C2:C6)", "The numbers must come first.", "=SUMIFS(C2:C6,B2:B6,\"Blue\")"), ("=AVERAGEIFS(C2:C6,B2:B6,\"E1\")", "With quotes, E1 is a word.", "=AVERAGEIFS(C2:C6,B2:B6,E1)")],
    [("Medium", "The average of the reds", "In **F1**, show the average goals of the **Red** team.", sheet({**table(["Name", "Team", "Goals"], HOP), "E1": "Red"}, 6, 6, widths=HW3, target=["F1"]), ["F1: =AVERAGEIFS(C2:C6,B2:B6,E1)"], "Ben has 5 and Dee has 7, so the average is 6.")])
S.concept("percentages-and-change", "Shares and percentage change", "Percentages show how big a part is, and how much something changed.", ["Share: divide the part by the total.", "Lock the total with $.", "Change: new - old, then divide by the old number.", "Use Percent Style."],
    ("Votes for a mascot", "Type a new number of votes in **B2** and watch the shares.", sheet({**table(["Animal", "Votes", "Share"], [["Otter", 30, "=B2/$B$5"], ["Fox", 50, "=B3/$B$5"], ["Owl", 20, "=B4/$B$5"]]), "A5": "Total", "B5": "=SUM(B2:B4)"}, 3, 5, widths=(76, 68, 72), open=["B2", "B3", "B4"], fmt={f"C{r}": P for r in (2, 3, 4)}), ["The fox has 50 of 100 votes, so 50%.", "The shares always add up to 100%."]),
    [("=(C2-B2)/C2", "It divides by the new number.", "=(C2-B2)/B2"), ("=B2/B5*100 with Percent Style", "It shows 3000%.", "=B2/$B$5")],
    [("Medium", "The price of a coffee", "In **D2**, show the percentage change of the price.", sheet(table(["Drink", "Old", "New", "Change"], [["Coffee", 2, 3]]), 4, 2, widths=(76, 60, 60, 76), target=["D2"], fmt={"D2": P}), ["D2: =(C2-B2)/B2"], "The change is 1 and the old price is 2, so 50%.")])
S.concept("fair-comparisons", "Rates and fair comparisons", "Divide by the size of the group before you compare.", ["Look for groups of different sizes.", "Choose what to divide by.", "Work out the rate for each group.", "Say what the rate is per."],
    ("Two farms", "Which farm has better cows? Look at the rate.", sheet(table(["Farm", "Milk", "Cows", "Per cow"], [["Hill", 900, 45, "=B2/C2"], ["Lake", 600, 24, "=B3/C3"]]), 4, 3, widths=(68, 68, 68, 80)), ["Hill has more milk, but it also has more cows.", "Lake has 25 litres per cow and Hill has 20."]),
    [("\u201cHarbour is the best, because it has the most trips\u201d", "It also has the most bikes.", "Compare the trips per bike"), ("A rate without a unit: 80", "Nobody knows what it means.", "80 trips per bike")],
    [("Easy", "Lemonade", "In **D2** and **D3**, work out the cups sold per hour.", sheet(table(["Stand", "Cups", "Hours", "Per hour"], [["Ana", 48, 6, ""], ["Ben", 45, 5, ""]]), 4, 3, widths=(68, 68, 68, 80), fill=True, target=["D2", "D3"]), ["D2: =B2/C2", "D3: =B3/C3"], "Ana sold 8 cups per hour and Ben sold 9. Ben sold fewer cups, but in less time.")])

if __name__ == "__main__":
    S.write("Notes for Data Analysis Basic Section 3: mean, median and mode, the range, COUNTIFS, SUMIFS and AVERAGEIFS, percentages, percentage change and rates.")
