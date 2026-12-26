"""Data Analysis Basic, Section 9 Final Project: section-9.json and notes-9.json. Run: python3 scripts/make_data_course_section9.py
Pictures: scripts/make_data_course_pics.py 9. Practice files: scripts/make_data_course_practice.py 9.
The planted answer: a Sunday earns less than a Saturday, but more than a Monday or a Wednesday, and more than it costs. Saturdays did not lose customers."""
from data_course_lib import *  # noqa: F403

T = {
    "Brief": ("A short text that says what the reader wants to know, and why.", "Should the shop open on Sundays?"),
    "Recommendation": ("Your advice after the analysis. It says what to do.", "Open on Sundays from July"),
    "Limits": ("What your data cannot tell you. An honest report says it.", "We tested only 4 Sundays"),
}
REM = {
    1: ["Read the brief again before you start and again before you finish.", "Clean a copy of the list, and write down each change."],
    2: ["Compare days with the mean, not with the total.", "Money that comes in is not the same as money that is left."],
    3: ["Put the answer first. Then give the evidence, the limits and the next step.", "A short report that people read is better than a long one that nobody reads."],
}
CU = {"Mon": (14, 12, 15, 11), "Wed": (18, 20, 17, 21), "Sat": (48, 52, 45, 55), "Sun": (28, 31, 34, 39)}
EA = {"Mon": (110, 95, 120, 75), "Wed": (150, 170, 140, 180), "Sat": (420, 460, 400, 480), "Sun": (220, 250, 270, 300)}
L16 = [[f"Week {w + 1}", d, CU[d][w], EA[d][w]] for w in range(4) for d in CU]
assert {d: sum(v) / 4 for d, v in CU.items()} == {"Mon": 13, "Wed": 19, "Sat": 50, "Sun": 33} and {d: sum(v) / 4 for d, v in EA.items()} == {"Mon": 100, "Wed": 160, "Sat": 440, "Sun": 260}
HD = ["Week", "Day", "Customers", "Earned"]
W4 = (76, 60, 92, 72)
RAW = [["D1", "Mon", "14", 110], ["D2", "Wed", "18", 150], ["D3", "Sat", "48", 420], ["D4", "Sunday", "28", 220], ["D3", "Sat", "48", 420], ["D5", "Mon", "12", 95], ["D6", "Wed", "20", 170], ["D7", "Sat", "52", 460], ["D8", "Sunday", "'31", 250]]

S = Section(9, "Final Project: Should We Open on Sundays?", "", T, REM)
S.lesson("plan-the-work-and-clean-the-data", "Plan the Work and Clean the Data", "Read what the manager wants, make a plan, and get a list that you can trust.",
    learn("A real question from the manager", """
        Saltmarsh Bikes has a small shop at Harbour. It sells helmets, maps and drinks. You can take a bike on any day, but the **shop** is closed on Sundays.
        In June, the shop opened on four Sundays as a test. The manager writes: \u201c**Should we open the shop on Sundays? I need to decide by Friday.**\u201d
        {T}""",
        ["Brief"], img=("final-project-steps", "Four steps with arrows: read the brief and plan, clean the data, find the answers, and report with a dashboard and a recommendation")),
    learn("The plan", """
        Write the plan before you open the list:
        1. **Reader:** the manager. **Decision:** open on Sundays or not.
        2. **Question 1:** how many customers come on a Sunday, compared with the other days?
        3. **Question 2:** does a Sunday earn more than it costs?
        4. **Question 3:** do the Sunday customers come **instead of** on Saturday?
        5. **Data:** the shop's sales list for June, and the cost of a day.""", remember=1),
    quiz("Why is question 3 in the plan?", ["If people only move from Saturday to Sunday, the shop does not win new customers", "Saturday is a better day for a holiday", "A plan must always have at least three questions, or the manager will not read it", "The list has a column for it"], "Then the shop would pay for one more day and sell the same things."),
    quiz("The manager's question is about June. Which data do you NOT need?", ["The home addresses of the customers", "The number of customers each day", "The money that the shop earned each day", "The cost of opening for a day"], "Remember Section 7: collect only what the question needs."),
    task("Final project, part 1: clean the list", """
        Here are the first two weeks. This is already a **copy** of the raw list. It has three problems:
        - The same day has two names: **Sun** and **Sunday**. Change it to **Sun**.
        - One row is there twice. Look at the ID. Remove the copy.
        - One number of customers is stored as **text**. Type it again as a number. Do this last.""",
        sheet(table(["ID", "Day", "Customers", "Earned"], RAW), 4, 10, widths=(56, 80, 92, 72), adv=["replace", "dups"]),
        [values("B2:B9", [[d] for d in ("Mon", "Wed", "Sat", "Sun", "Mon", "Wed", "Sat", "Sun")], "Every day has one name", False, True), values("A2:A9", [[f"D{k}"] for k in range(1, 9)], "There are eight different rows"), txt("A10", "", "The copy of D3 is gone"), val("C9", 31, "The last number of customers is a real number", False)],
        ['Replace "Sunday" with "Sun" in B2:B10 (whole cell)', "Remove duplicates A1:D10 by all", "C9: 31"], "Select B2:B10 and use Replace. Click a cell in the table and use Remove Duplicates. Then type 31 in C9.", True),
    quiz("What do you write in the cleaning log?", ["Each change: where, what and why", "Only the name of the file", "The answer for the manager", "Nothing, because the list is clean now"], "Then somebody else can check your work."))

CT = {"F1": "Day", "G1": "Customers", "H1": "Earned", "F2": "Mon", "F3": "Wed", "F4": "Sat", "F5": "Sun"}
S.lesson("find-the-answers", "Find the Answers", "Compare the days fairly, work out what is left after the costs, and test one more idea.",
    learn("Look first", """
        The clean list has 16 days: four weeks with a Monday, a Wednesday, a Saturday and a Sunday. **Earned** is the money that is left after the shop paid for the goods.
        Look at the Sundays in the chart. What do you see?""",
        sheet=sheet(table(["Sunday", "Customers"], [[f"Week {k + 1}", v] for k, v in enumerate(CU["Sun"])]), 3, 6, widths=(80, 92, 60), charts=True, chart={"type": "line", "range": "A1:B5", "title": "Customers on the four Sundays", "x": None, "y": None, "legend": False, "labels": False}), after="It goes up every week: 28, 31, 34 and 39. Perhaps more people heard about the new day. Four points are not many, so be careful with this."),
    quiz("The shop opened on all 30 days of June, and only 4 of them were Sundays. How do you compare Sundays with other days?", ["With the mean for one day", "With the total of all days", "With the best day", "With the first week only"], "A total of 4 days and a total of 26 days are not a fair comparison."),
    task("Final project, part 2: a normal day", """
        Fill in the table with **AVERAGEIFS**. Lock the ranges with $ and fill down.
        - **G2 to G5**: the mean number of customers for each day
        - **H2 to H5**: the mean money earned for each day""",
        sheet({**table(HD, L16), **CT}, 8, 17, widths=W4 + (20, 56, 92, 72), fill=True, bold=["F1", "G1", "H1"], target=[f"{c}{r}" for c in "GH" for r in range(2, 6)]),
        [val("G2", 13), val("G4", 50), val("G5", 33, "A Sunday has 33 customers"), fn("G5", "AVERAGEIFS"), val("H2", 100), val("H5", 260, "A Sunday earns 260"), fn("H5", "AVERAGEIFS")],
        [f"G{r}: =AVERAGEIFS($C$2:$C$17,$B$2:$B$17,F{r})" for r in range(2, 6)] + [f"H{r}: =AVERAGEIFS($D$2:$D$17,$B$2:$B$17,F{r})" for r in range(2, 6)], "G2: =AVERAGEIFS($C$2:$C$17,$B$2:$B$17,F2). H2 is the same with column D.", True),
    task("Final project, part 3: is it worth it?", """
        To open the shop costs money for people and light. A Sunday costs more than a Monday, because people get extra pay. A Saturday costs the most, because more people work.
        - **D2 to D5**: what is left after the cost of the day
        - **B7**: how many times bigger is the Sunday result than the Monday result? Divide the two.""",
        sheet({**table(["Day", "Earned", "Cost", "Left"], [["Mon", 100, 80, ""], ["Wed", 160, 80, ""], ["Sat", 440, 160, ""], ["Sun", 260, 120, ""]]), "A7": "Sun / Mon"}, 5, 8, widths=(84, 72, 60, 64, 40), fill=True, bold=["A7"], target=["D2", "D3", "D4", "D5", "B7"]),
        [val("D2", 20, "A Monday leaves 20"), val("D3", 80), val("D4", 280), val("D5", 140, "A Sunday leaves 140"), val("B7", 7, "The Sunday result is 7 times the Monday result"), refs("B7")],
        [f"D{r}: =B{r}-C{r}" for r in range(2, 6)] + ["B7: =D5/D2"], "D2: =B2-C2. B7: =D5/D2.", True),
    learn("Did Saturday lose customers?", """
        Now question 3. In May, the shop was closed on Sundays. In June, it was open. Look at the **Saturdays** in both months.
        Type **=C2-B2** in **D2**.""",
        sheet=sheet(table(["Day", "May mean", "June mean", "Change"], [["Sat", 49, 50, ""]]), 4, 3, widths=(56, 88, 92, 72), target=["D2"]), after="Saturday did not lose customers: 49 in May and **50** in June. So Sunday did not take customers away from Saturday.", remember=2),
    quiz("Which sentence is honest?", ["\u201cIn our test of 4 Sundays, a Sunday left 140 on average\u201d", "\u201cEvery Sunday will always leave 140\u201d", "\u201cSunday is the best day of the week for every shop in the city\u201d", "\u201cPeople love Sundays because of the weather\u201d"], "It says what the data shows and how much data there is. Saturday leaves more, and you have no data about the weather."))

P = {"from": "A1:D17", "rows": ["Day"], "values": ["Average of Earned"]}
S.lesson("build-the-dashboard-and-write-the-report", "Build the Dashboard and Write the Report", "Show the answer with one chart, write four honest sentences, and make your own version in Excel.",
    learn("One chart for the decision", """
        What does the manager need to see? A normal day, for each day of the week. So the chart shows the **average** money earned for each day.
        The headline is the answer: **Sunday earns more than Monday and Wednesday**.""",
        img=("sunday-dashboard", "A dashboard. Headline: Open on Sundays. Three big numbers: 33 customers, 260 earned, 140 left after the costs. A column chart shows the money earned: Monday 100, Wednesday 160, Saturday 440 and Sunday 260")),
    task("Final project, part 4: the dashboard", """
        - Make a PivotTable from **A1:D17** with **Day** in Rows and the **Average of Earned** in Values.
        - Make a **column** chart from it with the title **Sunday earns more than Monday and Wednesday**.
        - Add a slicer for **Week**, so that the manager can look at each week.""",
        sheet(table(HD, L16), 5, 18, widths=W4 + (60,), adv=["pivot", "slicer"]),
        [pfields(["Day"], [], None, "Day is in Rows"), pvals(["Average of Earned"], "Values shows the Average of Earned"), chk("pivot_chart", "A1", "There is a column chart with the right title", "{got}.", kind="column", title="Sunday earns more than Monday and Wednesday"), chk("pivot_slicer", "A1", "There is a slicer for Week, and all the weeks are on", "{got}.", field="Week", is_="all")],
        ["Pivot table from A1:D17", "Pivot rows: Day", "Pivot values: Average of Earned", "Pivot chart: Column", "Pivot chart title: Sunday earns more than Monday and Wednesday", "Slicer Week"], "First the PivotTable. Change Sum to Average in Value Field Settings. Then click PivotChart, and at the end Slicer.", True),
    learn("Four sentences are enough", """
        {T}{T}
        1. **Answer:** Yes, open the shop on Sundays.
        2. **Evidence:** A Sunday had 33 customers and left 140 after the costs. That is seven times a Monday. Saturday did not lose customers.
        3. **Limits:** We tested only four Sundays, and all of them were in June.
        4. **Next step:** Open every Sunday in July and August. Then look at the numbers again.""",
        ["Recommendation", "Limits"], remember=3),
    quiz("Why do you put the answer in the first sentence?", ["The reader is busy and wants to know it now", "It is easier to write", "The numbers are not important in a short report", "The rest is not true"], "If the manager reads only one sentence, it must be this one."),
    task("Final project, part 5: the report", """
        Put the report in order. In **B1 to B4**, type the letter of the right sentence.
        **A** We tested only four Sundays, and all of them were in June.
        **B** Open every Sunday in July and August, and check the numbers again in September.
        **C** Yes, we should open the shop on Sundays.
        **D** A Sunday left 140 after the costs, and a Monday left 20.""",
        sheet({"A1": "1. Answer", "A2": "2. Evidence", "A3": "3. Limits", "A4": "4. Next step"}, 3, 5, head=0, widths=(108, 60, 60), bold=["A1", "A2", "A3", "A4"], target=["B1", "B2", "B3", "B4"]),
        [txt("B1", "C", "The answer comes first"), txt("B2", "D", "The evidence has the numbers"), txt("B3", "A", "The limits say what we do not know"), txt("B4", "B", "The next step says what to do")], ["B1: C", "B2: D", "B3: A", "B4: B"], "Which sentence says yes? Which one has numbers from the analysis? Which one is honest about the data?", True),
    learn("Your own version in Excel", """
        The practice file is the full project: three months of the shop, with real problems in the list. It has every open day, so the numbers are not the same as in this lesson.
        1. **Plan:** fill in the Plan sheet.
        2. **Clean:** copy the Raw sheet, clean the copy and write a log.
        3. **Analyse:** a PivotTable for each question.
        4. **Dashboard:** a headline, three key numbers, two charts and one slicer.
        5. **Report:** four sentences.
        Give yourself a mark out of 20 with the Check sheet. Then look at the model answer.""", practice=True,
        after="There is more than one good dashboard. But the numbers must be the same as in the model answer."))

S.lesson("data-analysis-final-quiz", "Final Quiz, Certificate and What Next", "Check what you learned in all nine sections, then print your certificate.",
    learn("What you can do now", """
        Well done! You can now:
        - ask a clear question and find the data for it;
        - clean a list without losing the original;
        - summarise with formulas, XLOOKUP and PivotTables;
        - choose an honest chart and give it a headline;
        - look after data about people;
        - build a dashboard and write a short report.
        Answer the final quiz, then print your certificate."""),
    quiz("What does one row in a list of bike trips stand for?", ["One trip", "One field", "All the trips of a day", "One kind of fact"], "One row is one record. (Section 1)"),
    quiz("Two rows in a list are exactly the same, with the same ID. What are they?", ["A duplicate", "An outlier", "A missing value", "A header"], "Remove one of them. (Section 2)"),
    quiz("The trips are 10, 12, 13, 14 and 90 minutes. Which number shows a normal trip best?", ["The median, 13", "The mean, 27.8", "The largest, 90", "The range, 80"], "The trip of 90 minutes pulls the mean up. (Section 3)"),
    quiz("XLOOKUP shows #N/A. What does it mean?", ["The value is not in the lookup table", "The number is zero", "The file is broken", "The column is too narrow to show the value"], "Check the spelling of the key. (Section 4)"),
    quiz("You want the number of trips for each station and each month. Which tool is the fastest?", ["A PivotTable", "A pie chart", "Find and Replace", "A new list, typed by hand"], "Put one field in Rows and one in Columns. (Section 5)"),
    quiz("A column chart starts at 90 and not at 0. What happens?", ["Small differences look big", "The numbers in the cells change too", "The chart gets smaller", "Nothing"], "The columns are cut off. (Section 6)"),
    quiz("\u201cThe trips will probably go up by 10% next month.\u201d What kind of analysis is this?", ["Predictive", "Descriptive", "Diagnostic", "Prescriptive"], "It says what will probably happen. (Section 7)"),
    quiz("What do you do first when you build a dashboard?", ["Decide who reads it and what they will decide", "Choose the colours", "Draw six charts", "Write the source note and choose the size of the font"], "The reader and the decision tell you what to show. (Section 8)"),
    fill("Complete the formula: add up the trips in column D where the station in column A is Park.", "=[[SUMIFS]](D2:D25,[[A2:A25]],[[\"Park\"]])".split("\n"), ["COUNTIFS", "Park"], "First the numbers to add, then the range to look in, then the word in quotes."),
    fill("Complete the formula: the change from last month (B2) to this month (C2), as a part of last month.", ["=([[C2]]-[[B2]])/[[B2]]"], ["C3", "100"], "New minus old, divided by old."),
    learn("What next?", """
        You have finished Data Analysis Basic. Here is where to go next:
        - <a href="../sql-course/">SQL Basic</a>: ask questions to a database with thousands of rows. Data analysts use SQL almost every day.
        - <a href="../python-course/">Python Basic</a>: learn to program. Later you can use Python for large data sets.
        - <a href="../excel-course/">Excel Basic</a>: go back to any part of Excel that you want to practise.
        Meanwhile, analyse something from your own life: your screen time, your steps or the bus that is always late. Start with a question."""))
S.lessons[-1] |= {"certificate": True, "certificate_text": "and answered a real question with data: cleaning a list, comparing with formulas and PivotTables, building a dashboard and writing a report."}

S.concept("plan-the-work-and-clean-the-data", "Plan and clean", "A good plan saves work, and clean data saves you from wrong answers.", ["Read the brief. Who decides what?", "Write two or three questions.", "Make a copy of the list.", "Fix names, copies, text and gaps.", "Write a log."],
    ("A question for each step", "This is the plan of the project in a table.", sheet(table(["Part", "In this project"], [["Decision", "Open on Sundays?"], ["Question 1", "How many customers?"], ["Question 2", "More than it costs?"], ["Question 3", "Fewer on Saturday?"]]), 2, 6, widths=(92, 176)), ["Every question helps with the decision."]),
    [("Starting with a chart", "You do not know yet what the reader needs.", "Start with the brief"), ("Changing the raw list", "You cannot go back.", "Work on a copy")],
    [("Easy", "One more spelling", "In **B2 to B4**, one day has another name. Change it to **Sat**.", sheet(table(["ID", "Day"], [["D1", "Sat"], ["D2", "Saturday"], ["D3", "Sat"]]), 3, 5, widths=(56, 84, 60), open=["B3"], target=["B3"]), ["B3: Sat"], "Now a formula that counts Sat finds all three rows.")])
S.concept("find-the-answers", "From numbers to an answer", "Use a fair comparison and take the costs away.", ["Work out the mean for one day.", "Take away the cost.", "Test another explanation.", "Say how much data you have."],
    ("One more hour", "Should the shop close at 18:00 or at 19:00? Look at **D2** and **D3**.", sheet(table(["Close at", "Earned", "Cost", "Left"], [["18:00", 440, 160, "=B2-C2"], ["19:00", 455, 180, "=B3-C3"]]), 4, 4, widths=(80, 68, 60, 60)), ["With one more hour, the shop earns more but keeps less: 275 and not 280."]),
    [("\u201cSunday earns 260, so we win 260\u201d", "The cost is missing.", "\u201c260 - 120 = 140\u201d"), ("Comparing 4 Sundays with 26 other days", "More days always make a bigger total.", "Compare the mean of one day")],
    [("Medium", "The rainy day", "In **C2** and **C3**, work out the money earned for each customer.", sheet(table(["Day", "Customers", "Per customer", "Earned"], [["Dry", 40, "", 320], ["Rainy", 15, "", 150]]), 4, 4, widths=(64, 88, 104, 72), fill=True, target=["C2", "C3"]), ["C2: =D2/B2", "C3: =D3/B3"], "8 on a dry day and 10 on a rainy day. Fewer people came, but each one spent more.")])
S.concept("build-the-dashboard-and-write-the-report", "Show it and say it", "The dashboard shows the answer. The report says it in words.", ["Headline: the answer.", "Three key numbers.", "One chart for each question.", "Four sentences: answer, evidence, limits, next step."],
    ("Average for each day", "The PivotTable shows a normal day.", sheet(table(HD, L16), 5, 18, widths=W4 + (60,), adv=["pivot"], state={"pivot": P}), ["Sat 440, Sun 260, Wed 160 and Mon 100."]),
    [("\u201cHere is some data about June\u201d", "It gives no answer.", "\u201cYes, open on Sundays\u201d"), ("Hiding the limits", "The reader finds out later and does not trust you.", "\u201cWe tested only four Sundays\u201d")],
    [("Medium", "Customers on a normal day", "Change the PivotTable so that it shows the **average** number of **customers** for each day.", sheet(table(HD, L16), 5, 18, widths=W4 + (60,), adv=["pivot"], state={"pivot": P}), ["Pivot values: Average of Customers"], "Sat 50, Sun 33, Wed 19 and Mon 13.")])
S.concept("data-analysis-final-quiz", "The whole course on one page", "These are the steps of every analysis.", ["Ask a clear question.", "Collect only what you need.", "Clean a copy.", "Analyse with formulas and PivotTables.", "Share one honest chart and one clear sentence.", "Act, and then ask again."],
    ("A small analysis", "Which bus is late more often? Look at the formulas in column F.", sheet({**table(["Day", "Bus", "Late"], [["Mon", "A", 4], ["Mon", "B", 0], ["Tue", "A", 6], ["Tue", "B", 1], ["Wed", "A", 5], ["Wed", "B", 2]]), "E1": "Bus", "F1": "Mean", "E2": "A", "F2": "=AVERAGEIFS(C2:C7,B2:B7,E2)", "E3": "B", "F3": "=AVERAGEIFS(C2:C7,B2:B7,E3)"}, 6, 8, widths=(60, 52, 60, 20, 52, 64)), ["Bus A is 5 minutes late on average, and bus B 1 minute.", "Sentence: take bus B if you must be on time."]),
    [("Stopping after the number", "Nobody knows what to do with it.", "Finish with a sentence that answers the question")],
    [("Medium", "Your last formula", "In **E2**, work out the mean of the rows where the class is **7A**.", sheet({**table(["Class", "Marks"], [["7A", 60], ["7B", 72], ["7A", 80], ["7B", 64]]), "D2": "7A"}, 5, 6, widths=(60, 60, 20, 56, 64), target=["E2"]), ["E2: =AVERAGEIFS(B2:B5,A2:A5,D2)"], "60 and 80 have a mean of 70.")])

if __name__ == "__main__":
    S.write("Notes for Data Analysis Basic Section 9, the final project: planning from a brief, cleaning, comparing days fairly, a dashboard, and a report with four sentences.")
