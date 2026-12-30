"""Data Analysis Basic, Section 6 Charts That Tell the Truth: section-6.json and notes-6.json. Run: python3 scripts/make_data_course_section6.py
Pictures: scripts/make_data_course_pics.py 6. Practice files: scripts/make_data_course_practice.py 6. The histogram and the scatter chart come from js/excel-expert-charts.js ("datacharts"), the other charts from js/excel-course.js.
Checked against Microsoft's pages (26 Dec 2026): Insert > Charts > Scatter, trendline, histogram. In Excel, a histogram starts at the smallest number and each bin holds its right edge."""
from data_course_lib import *  # noqa: F403

T = {
    "Column chart": ("Compares groups. The taller the column, the bigger the number.", "Trips for each station"),
    "Line chart": ("Shows how a number changes over time.", "Trips for each month"),
    "Pie chart": ("Shows the parts of one whole. It works for a few parts only.", "Members 70%, visitors 30%"),
    "Histogram": ("Shows how many values are in each part of a range. You see the shape of the data.", "How many trips took 10 to 20 minutes?"),
    "Bin": ("One part of the range in a histogram. Each column is one bin.", "10 to 20 minutes"),
    "Scatter chart": ("Shows two numbers for each thing as one dot. You see if they go together.", "Temperature and trips"),
    "Trendline": ("A line through the middle of the dots. It shows the direction.", "Warmer days, more trips"),
    "Correlation": ("Two numbers that change together. It does not prove that one causes the other.", "Ice cream sales and bike trips"),
    "Zero line": ("The place where the number axis starts. In a column chart, it must be 0.", "The axis goes from 0 to 120"),
    "Headline title": ("A chart title that says what you found.", "\u201cPark has the most trips for each bike\u201d"),
}
REM = {
    1: ["Choose the question first, then the chart.", "Compare: columns. Time: a line. Parts of a whole: a pie with 2 to 5 parts."],
    2: ["Put the columns in order, with the biggest first. Months stay in time order.", "Use a line only when the order on the bottom axis has a meaning, such as time."],
    3: ["A histogram shows what the mean hides.", "Try two or three bin widths before you decide."],
    4: ["Each dot is one record. Look for the direction and for dots that are far away.", "Correlation is not cause. Ask: what else could be the reason?"],
    5: ["Look at the numbers on the axis before you look at the picture.", "Ask what is missing: which months, which groups, how many people?"],
    6: ["Say one thing in one chart, and say it in the title.", "Every chart needs units, such as minutes or trips."],
}
CH_BOX = {"path": "Insert > Charts", "note": "Select the cells first, with the headings. <strong>Google Sheets:</strong> Insert &gt; Chart. Then choose the type in the panel on the right."}
HI_BOX = {"path": "Insert > Charts > Insert Statistic Chart > Histogram", "mouse": "Right-click the numbers on the bottom axis and choose <strong>Format Axis</strong> to change the bin width.", "note": "<strong>Google Sheets:</strong> Insert &gt; Chart &gt; Histogram chart. Set the bucket size under Customize."}
SC_BOX = {"path": "Insert > Charts > Insert Scatter (X, Y) or Bubble Chart > Scatter", "mouse": "Click the chart, then the <strong>+</strong> beside it, and tick <strong>Trendline</strong>.", "note": "The first column goes across and the second column goes up. <strong>Google Sheets:</strong> Insert &gt; Chart &gt; Scatter chart. The trendline is under Customize &gt; Series."}


def ch(kind, rng, label, **kw):
    return chk("chart", "A1", label, "The chart is not right yet: {got}.", kind=kind, range=rng, **kw)


def col(head, vals, rows=None, w=84, **kw):
    """A list with one column of numbers, for a histogram."""
    return sheet(table([head], [[v] for v in vals]), 3, len(vals) + 1, widths=(w, 24, 84), adv=["datacharts"], **kw)


ST = [["Harbour", 160], ["Market", 98], ["Castle", 73], ["Park", 59]]
MO = [["Mar", 320], ["Apr", 390], ["May", 450], ["Jun", 545], ["Jul", 650], ["Aug", 680], ["Sep", 480]]
MIN = [12, 41, 9, 15, 37, 14, 46, 11, 18, 42, 8, 16, 39, 14, 19, 48, 13, 34, 17, 43]
assert sum(MIN) / 20 == 24.8 and not [x for x in MIN if 19 < x < 34]
MARK = [61, 48, 72, 55, 35, 66, 91, 53, 64, 78, 42, 69, 58, 75, 51, 67, 83, 62]
TEMP = [[6, 120], [8, 150], [9, 135], [12, 190], [14, 205], [15, 240], [17, 250], [19, 300], [21, 310], [23, 350], [25, 340], [28, 400]]
RAIN = [[0, 58], [1, 52], [2, 47], [3, 45], [4, 38], [5, 36], [6, 25], [8, 20], [9, 12]]

S = Section(6, "Charts That Tell the Truth", "", T, REM)
S.lesson("choose-the-right-chart", "Choose the Right Chart", "Match your question to one of three charts that everybody knows.",
    learn("Three questions, three charts", """
        A chart answers a question faster than a table. But each kind of chart answers a different question.
        {T}{T}{T}""",
        ["Column chart", "Line chart", "Pie chart"], img=("question-to-chart", "Three questions and their charts. Compare groups: a column chart. Follow time: a line chart. Parts of a whole: a pie chart"), cheat=[("Column chart", "Compare groups"), ("Line chart", "Change over time"), ("Pie chart", "A few parts of one whole")]),
    quiz("\u201cHow did the number of members change this year?\u201d Which chart is best?", ["Line chart", "Pie chart", "Column chart with one column", "A table with a colour"], "The question is about time, so use a line."),
    learn("Draw the first one", """
        **Question:** which station had the most trips in April?
        That is a comparison of groups. Drag from **A1** to **B5**. Then click **Column**.
        Now try **Pie** with the same cells. Which chart makes it easier to compare Castle and Park?""",
        sheet=sheet(table(["Station", "Trips in April"], ST), 3, 6, widths=(84, 108, 60), charts=True), excel=CH_BOX,
        after="In the column chart, you see at once that Castle is a little higher than Park. In a pie, two parts of almost the same size are hard to compare.", remember=1),
    quiz("Which data fits a pie chart?", ["Tickets sold: child 60%, adult 40%", "The temperature on 12 days", "Trips at 15 stations", "The height of five trees"], "The two parts make one whole: all the tickets. The heights of trees do not make a whole that means anything."),
    task("Your turn: the pet shop", """
        **Question:** which animal did people buy the most?
        Draw the best chart for this question from **A1 to B6**.""",
        sheet(table(["Animal", "Sold"], [["Fish", 48], ["Hamster", 31], ["Rabbit", 22], ["Bird", 14], ["Snake", 3]]), 3, 7, widths=(84, 68, 60), charts=True),
        [ch("column", "A1:B6", "There is a column chart drawn from A1:B6")], ["Chart A1:B6: Column"], "You compare groups. Select A1:B6 and click Column."))

S.lesson("compare-with-bars-follow-time-with-lines", "Compare with Bars, Follow Time with Lines", "Put columns in a helpful order, and use a line for months, weeks and days.",
    learn("Order helps", """
        The same four numbers can be easy or hard to read. Look at the picture.
        When the groups have no order of their own, put the **biggest first**. Then the chart answers \u201cWho is first?\u201d without any work.""",
        img=("order-the-bars", "Two column charts of the same data. On the left, the stations are in A to Z order. On the right, the biggest station comes first, so the order is clear"), after="Sort the list from largest to smallest. The chart follows the list."),
    quiz("Which groups should you NOT sort by size?", ["Months", "Stations", "Pets", "Football teams"], "Months have their own order. If you mix them, nobody can follow the time."),
    learn("A line for time", """
        **Question:** when did the summer rush start?
        Drag from **A1** to **B8** and click **Line**. Look where the line goes up fast.""",
        sheet=sheet(table(["Month", "Trips"], MO), 3, 9, widths=(76, 76, 60), charts=True), after="The line climbs from March to **August**. The biggest jump is from June to July, with 105 more trips. In September, it falls by **200**.", remember=2),
    quiz("A friend draws a line chart with Harbour, Castle, Market and Park on the bottom axis. What is wrong?", ["The line says that something changes between the stations, but nothing does", "A line chart needs at least ten points before it can show a pattern at all", "The colours are wrong", "Nothing is wrong"], "There is nothing halfway between Harbour and Castle. Use columns."),
    quiz("The names of your groups are long, such as \u201cWent swimming with friends\u201d. Which chart is easy to read?", ["A bar chart, with the bars from left to right", "A pie chart", "A line chart", "A column chart with very small letters under it"], "A bar chart is a column chart on its side. Long names have room on the left."),
    task("Your turn: the plant", """
        Mia measured her plant every week. Show how it **grew**.
        - Draw the best chart from **A1 to B7**.
        - Give it the title **Height of the plant**.
        - Add the vertical axis title **Height (cm)**.""",
        sheet(table(["Week", "Height"], [["Week 1", 2], ["Week 2", 5], ["Week 3", 9], ["Week 4", 15], ["Week 5", 18], ["Week 6", 19]]), 3, 8, widths=(76, 72, 60), charts=True),
        [ch("line", "A1:B7", "There is a line chart drawn from A1:B7"), chart("The title is Height of the plant", title="height of the plant"), chart("The vertical axis has the unit cm", y="cm")],
        ["Chart A1:B7: Line", "Chart title: Height of the plant", "Vertical axis title: Height (cm)"], "Weeks are time, so use a line."))

S.lesson("see-the-shape-histograms", "See the Shape: Histograms", "Find out where most of the values are, and see what the average hides.",
    learn("The average trip that nobody makes", """
        Here are 20 trips. The mean is **24.8** minutes. So most people ride for about 25 minutes. Is that true?
        {T}{T}
        Click a cell in the list and click **Histogram**. Then choose a bin width of **10**.""",
        ["Histogram", "Bin"], col("Minutes", MIN), ("histogram-two-hills", "A histogram of 20 trips with two hills. 11 trips are from 8 to 18 minutes and 6 trips are from 38 to 48 minutes. The mean, 24.8, is in the empty part between them"), HI_BOX,
        after="There are **two hills**: one with short trips and one with long trips. Only **one** trip is in the bin from 18 to 28, where the mean is. Two kinds of riders are mixed: members and visitors.", cheat=[("Histogram", "How many values are in each bin"), ("Bin width: 10", "Each column covers 10 units")]),
    quiz("What does the height of a column in a histogram show?", ["How many values are in the bin", "The biggest value in the bin", "The mean of the bin", "The name of the bin"], "A histogram counts. Eleven trips in a bin make a column with a height of 11."),
    learn("Wide or narrow?", """
        Change the bin width to **2**. Then try **40**. What happens to the two hills?""",
        sheet=col("Minutes", MIN, state={"expchart": ["Histogram of A1:A21", "Bins: width 10"]}), after="With 2, you see many small columns and the shape is hard to see. With 40, everything is in one column and the two hills are gone. A good bin width shows the shape.", remember=3),
    quiz("Which question needs a histogram?", ["Do most pupils live near the school or far away?", "Which bus has the most seats?", "How did the price of a school lunch change each year?", "What part of the class has a pet?"], "You have one number for each pupil, the distance, and you want to see where most of the numbers are."),
    task("Your turn: the test results", """
        A class of 18 took a test.
        - Draw a **histogram** of the marks in A1 to A19 with a bin width of **10**.
        - Look at the first column. How many learners have **45 marks or less**? Type the number in **C2**.""",
        col("Marks", MARK) | {"cells": table(["Marks"], [[v] for v in MARK]) | {"C1": "45 or less"}, "target": ["C2"], "bold": ["A1", "C1"]},
        [expert("There is a histogram of all the marks", kind="hist", n=18), expert("The bins have a width of 10", bins={"width": 10}), val("C2", 2, "C2 has the number of learners in the first bin", False)],
        ["Histogram of A1:A19", "Bins: width 10", "C2: 2"], "Select A1:A19 and click Histogram. Choose the bin width 10. The first column goes from 35 to 45."))

S.lesson("two-numbers-together-scatter-charts", "Two Numbers Together: Scatter Charts", "See if two numbers go up and down together, and be careful with what it means.",
    learn("Does the weather matter?", """
        **Question:** do people ride more on warm days?
        You have two numbers for each day: the temperature and the trips.
        {T}
        Drag from **A1** to **B13** and click **Scatter**.""",
        ["Scatter chart"], sheet(table(["Temp", "Trips"], TEMP), 3, 14, widths=(76, 76, 60), adv=["datacharts"]), ("scatter-one-dot", "A scatter chart. One dot is one day: 21 degrees across and 310 trips up. The dots go up from left to right"), SC_BOX,
        after="The dots go **up** from left to right. On warmer days there are more trips.", cheat=[("Scatter chart", "Two numbers for each record, one dot each")]),
    quiz("The dots go down from left to right. What does that mean?", ["When the first number goes up, the second goes down", "The data is wrong", "Both numbers go up", "There is no pattern, so the two numbers are not connected"], "For example: more hours of rain, fewer visitors at the beach."),
    learn("Draw the direction", """
        {T}
        Turn on the **Trendline**. Then type **40** in **B13**, a hot day with very few trips. What does the line do?""",
        ["Trendline"], sheet(table(["Temp", "Trips"], TEMP), 3, 14, widths=(76, 76, 60), adv=["datacharts"], state={"expchart": ["Scatter chart of A1:B13"]}, target=["B13"]),
        after="One dot is now far away from the others, and it pulls the line down. A dot like that is an outlier. Find out what happened on that day: perhaps the bikes were broken."),
    learn("Together is not because", """
        On days when a shop sells a lot of ice cream, there are also many bike trips. Does ice cream make people ride?
        {T}
        No! There is a third thing: **warm weather**. It makes people buy ice cream, and it makes people ride.""",
        ["Correlation"], img=("correlation-third-thing", "Warm weather has an arrow to ice cream sales and an arrow to bike trips. Between ice cream and bike trips there is only a dotted line: they go together, but one does not cause the other"), remember=4),
    quiz("Children with bigger feet read better. What is the best explanation?", ["Older children have bigger feet and also read better", "Big feet help you to sit well, and then you read better", "Reading makes your feet grow", "The numbers are a lie"], "Age is the third thing. It changes both numbers."),
    task("Your turn: rain on the beach", """
        A beach cafe wrote down the hours of rain and the number of customers for nine days.
        - Draw a **scatter chart** of A1 to B10 with a **trendline**.
        - What happens when it rains more? Type **More** or **Fewer** in **D2** for the customers.""",
        sheet({**table(["Rain", "Customers"], RAIN), "D1": "Customers"}, 4, 11, widths=(72, 96, 20, 96), adv=["datacharts"], bold=["D1"], target=["D2"]),
        [expert("There is a scatter chart of the nine days", kind="scatter", n=9), expert("The trendline is on", trend=True), txt("D2", "Fewer", "D2 says what happens to the customers")],
        ["Scatter chart of A1:B10", "Trendline: on", "D2: Fewer"], "Select A1:B10 and click Scatter. Turn the trendline on. Does it go up or down?"))

S.lesson("charts-that-mislead", "Charts That Mislead", "Spot three tricks that make true numbers look like something else.",
    learn("Trick 1: the cut axis", """
        Two shops have almost the same number of customers: **96** and **100**. Look at the two charts. The numbers are the same.
        {T}""",
        ["Zero line"], img=("cut-axis", "Two column charts of 96 and 100. The left one starts at 94, so the second column is three times as high. The right one starts at 0, and the columns are almost the same"),
        after="On the left, shop B looks **three times** as big. The axis starts at 94. On the right, it starts at 0, and you see the truth: the two are almost the same."),
    quiz("A column chart of prices starts at 500. What should you do?", ["Read the numbers, not the height of the columns", "Trust the picture, because charts are easier than numbers", "Only look at the title", "Count the columns"], "The columns are cut off, so their heights do not compare fairly."),
    learn("Trick 2: only a part of the story", """
        This chart says: \u201cOur sales are growing!\u201d It uses only three months, from **April to June**. Look at the whole list. Is it true?
        Drag from **A1** to **B9** and click **Line**.""",
        sheet=sheet(table(["Month", "Sales"], [["Jan", 90], ["Feb", 84], ["Mar", 75], ["Apr", 50], ["May", 54], ["Jun", 60], ["Jul", 52], ["Aug", 48]]), 3, 10, widths=(76, 76, 60), charts=True, chart={"type": "line", "range": "A5:B7", "title": "Our sales are growing!", "x": None, "y": None, "legend": False, "labels": False}),
        after="The sales went from 90 down to 48. Somebody chose the only part of the year that went up."),
    learn("Trick 3: a pie that is not a whole", """
        In a survey, pupils could choose **more than one** sport: 60% said football, 45% said swimming and 40% said cycling. That is 145%!
        A pie chart must show the parts of **one** whole, so 145% cannot be a pie. Use columns.""",
        img=("pie-over-100", "A pie chart with 60%, 45% and 40% has a red cross: together it is 145%. A column chart with the same numbers has a green tick"), remember=5),
    quiz("The columns of a chart start at 0, all months are there, and the title is \u201cSales fell by a third\u201d. The numbers are 90 and 60. Is this chart fair?", ["Yes, the picture and the title fit the numbers", "No, because a title must never say something bad", "No, columns are never fair", "No, it needs a pie"], "90 - 60 = 30, and 30 is a third of 90. A fair chart can show bad news."),
    task("Your turn: the full story", """
        A gym says: \u201c**More and more members!**\u201d Its chart uses only the last three months.
        - Draw a **line** chart of the whole list, **A1 to B10**.
        - Give it an honest title: **Members fell, then grew a little**.""",
        sheet(table(["Month", "Members"], [["Jan", 410], ["Feb", 395], ["Mar", 372], ["Apr", 340], ["May", 318], ["Jun", 300], ["Jul", 304], ["Aug", 311], ["Sep", 319]]), 3, 11, widths=(76, 88, 60), charts=True, chart={"type": "column", "range": "A8:B10", "title": "More and more members!", "x": None, "y": None, "legend": False, "labels": False}),
        [ch("line", "A1:B10", "There is a line chart of all nine months"), chart("The title tells the honest story", title="members fell, then grew a little")],
        ["Chart A1:B10: Line", "Chart title: Members fell, then grew a little"], "Select A1:B10, click Line, and then change the title."))

S.lesson("a-title-that-says-what-you-found", "A Title That Says What You Found", "Write a title, axis names and units, so that a busy reader understands the chart in five seconds.",
    learn("What do you want to say?", """
        \u201cTrips per station\u201d tells the reader what is **in** the chart. It does not tell them what you **found**.
        {T}""",
        ["Headline title"], img=("label-or-headline", "The same column chart twice. The title Trips per station only names the data. The title Harbour has twice as many trips as Castle says what you found"), after="Read only the second title. You know the answer before you look at the columns."),
    quiz("Which one is a headline title?", ["\u201cVisitors ride for almost three times as long as members\u201d", "\u201cAverage minutes per ride for visitors and for members\u201d", "\u201cChart 4: ride length in minutes, by type of rider, June\u201d", "\u201cA bar chart to show how long each group of riders rides\u201d"], "It is a full sentence with a finding."),
    learn("Units and names", """
        The chart below shows 160 and 73. But 160 what? Trips, minutes, people?
        1. Add the vertical axis title **Trips in April**.
        2. Change the title to **Harbour has twice as many trips as Castle**.""",
        sheet=sheet(table(["Station", "Trips"], ST), 3, 6, widths=(84, 76, 60), charts=True, chart={"type": "column", "range": "A1:B5", "title": "Trips", "x": None, "y": None, "legend": False, "labels": False}), excel={"path": "Chart Design > Chart Layouts > Add Chart Element", "mouse": "Double-click the title and type a new one.", "note": "<strong>Google Sheets:</strong> double-click the chart, then Customize &gt; Chart &amp; axis titles."},
        after="Is it true? 160 / 73 is about 2.2, so \u201ctwice as many\u201d is fair. Always check your headline with the numbers.", remember=6),
    quiz("Your chart shows 98 trips for Market and 73 for Castle. Which title is NOT true?", ["\u201cMarket has twice as many trips as Castle\u201d", "\u201cMarket has more trips than Castle\u201d", "\u201cCastle has 25 trips fewer than Market\u201d", "\u201cMarket is ahead of Castle\u201d"], "Twice 73 is 146. A headline must fit the numbers."),
    quiz("Red and green lines are hard to tell apart for some people. What helps?", ["Write the name beside each line", "Use a smaller chart", "Use more colours, such as pink and brown", "Remove the title"], "Then nobody needs the colour. A clear difference between light and dark helps too."),
    task("Your turn: tell the reader", """
        Look at the numbers of the school library. Draw a **column** chart of **A1 to B5**. Then add:
        - a headline title that names the **busiest day**
        - the vertical axis title **Books**""",
        sheet(table(["Day", "Books"], [["Mon", 34], ["Tue", 29], ["Wed", 81], ["Thu", 40]]), 3, 6, widths=(76, 76, 60), charts=True),
        [ch("column", "A1:B5", "There is a column chart drawn from A1:B5"), chart("The title names the busiest day", title="wed"), chart("The vertical axis title is Books", y="books")],
        ["Chart A1:B5: Column", "Chart title: Wednesday is the busiest day in the library", "Vertical axis title: Books"], "For example: Wednesday is the busiest day in the library."))

S.lesson("fix-the-bad-charts", "Quiz and Project: Fix the Bad Charts", "Check the section with a quiz, then repair three charts from a report.",
    learn("Section 6 in a nutshell", """
        - **Columns** compare groups, a **line** follows time, a **pie** shows a few parts of a whole.
        - A **histogram** shows the shape of one column of numbers.
        - A **scatter chart** shows if two numbers go together. It does not prove a cause.
        - Columns start at **zero**. Show all the data.
        - A **headline title** says what you found."""),
    quiz("You have the age of 200 visitors. Which chart shows if they are mostly young or old?", ["Histogram", "Pie chart", "Line chart", "Scatter chart"], "One number for each person, and you want to see the shape."),
    quiz("You have the price and the weight of 30 bikes. Do heavy bikes cost less? Which chart?", ["Scatter chart", "Histogram", "Pie chart", "Line chart"], "There are two numbers for each bike."),
    quiz("A column chart that starts at 80 makes small differences look big.", ["True", "False"], "The bottom part of each column is cut off."),
    quiz("Towns with more fire engines have more fires. What is the third thing?", ["The size of the town", "The colour of the engines", "The number of firefighters on holiday", "There is none, so engines cause fires"], "A big town has more fires and also needs more fire engines."),
    task("Project, part 1: the pie with eight slices", """
        **Fix the bad charts.** A student wrote a report for Saltmarsh Bikes. The manager says: \u201cI do not understand these charts.\u201d
        The first one is a pie of eight months. The question is: **how did the number of trips change?**
        - Draw the right chart from **A1 to B9**.
        - Give it the title **Trips more than doubled by August**.""",
        sheet(table(["Month", "Trips"], [["Jan", 230], ["Feb", 250], ["Mar", 320], ["Apr", 390], ["May", 450], ["Jun", 545], ["Jul", 650], ["Aug", 680]]), 3, 10, widths=(76, 76, 60), charts=True, chart={"type": "pie", "range": "A1:B9", "title": "Months", "x": None, "y": None, "legend": True, "labels": False}),
        [ch("line", "A1:B9", "There is a line chart of all eight months"), chart("The title says what you found", title="trips more than doubled by august")],
        ["Chart A1:B9: Line", "Chart title: Trips more than doubled by August"], "Months are time. Select A1:B9 and click Line.", True),
    task("Project, part 2: twenty columns", """
        The second chart had one column for each of 20 trips. The question is: **how long are most trips?**
        - Draw a **histogram** of A1 to A21 with a bin width of **10**.
        - How many trips are in the **highest** column? Type it in **C2**.""",
        col("Minutes", MIN) | {"cells": table(["Minutes"], [[v] for v in MIN]) | {"C1": "Highest"}, "target": ["C2"], "bold": ["A1", "C1"]},
        [expert("There is a histogram of all 20 trips", kind="hist", n=20), expert("The bins have a width of 10", bins={"width": 10}), val("C2", 11, "C2 has the number of trips in the highest column", False)],
        ["Histogram of A1:A21", "Bins: width 10", "C2: 11"], "Select A1:A21, click Histogram and choose the bin width 10.", True),
    task("Project, part 3: what can we say?", """
        The third chart was a line that jumped up and down. The question is: **do trips and temperature go together?**
        - Draw a **scatter chart** of A1 to B13 with a **trendline**.
        - Which sentence fits the data? Type its letter in **D2**.
        **A** Bike trips make the weather warmer.
        **B** On warmer days there are more trips.
        **C** Temperature and trips have nothing to do with each other.""",
        sheet({**table(["Temp", "Trips"], TEMP), "D1": "Sentence"}, 4, 14, widths=(72, 72, 20, 88), adv=["datacharts"], bold=["D1"], target=["D2"]),
        [expert("There is a scatter chart of the 12 days", kind="scatter", n=12), expert("The trendline is on", trend=True), txt("D2", "B", "D2 has the sentence that fits")],
        ["Scatter chart of A1:B13", "Trendline: on", "D2: B"], "Which way does the trendline go? And which of the two can be a cause of the other?", True),
    learn("Now try it in Excel", """
        The practice file has four bad charts and their data.
        1. Say what is wrong with each chart.
        2. Make a better one beside it.
        3. Give each chart a headline title and units.
        4. Compare your charts with the model answer.""", practice=True,
        after="A sentence for the manager: \u201cThere are more trips when it is warm, and most trips are short: 11 of 20 took 18 minutes or less.\u201d"))
assert sum(x <= 18 for x in MIN) == 11 and 680 > 2 * 230

FT = [["Apple", 30], ["Pear", 18], ["Fig", 7]]
cs = lambda head, rows, **kw: sheet(table(head, rows), 3, len(rows) + 2, widths=(84, 76, 60), charts=True, **kw)
def cht(kind, rng, title):
    return {"type": kind, "range": rng, "title": title, "x": None, "y": None, "legend": kind == "pie", "labels": False}
S.concept("choose-the-right-chart", "Three charts to know", "The question tells you which chart to draw.", ["Say your question.", "Compare groups? Use columns.", "Change over time? Use a line.", "A few parts of one whole? Use a pie."],
    ("Fruit in the kitchen", "Click **Pie** and then **Column**. What does each chart tell you?", cs(["Fruit", "Kilos"], FT, chart=cht("column", "A1:B4", "Kilos of fruit")), ["Columns: Apple is first.", "Pie: more than half of the fruit is apples."]),
    [("A pie with 12 parts", "The parts are too thin to compare.", "A column chart"), ("A line between names of people", "There is nothing between two people.", "A column chart")],
    [("Easy", "Favourite colours", "Draw the best chart to **compare** the votes in A1:B5.", cs(["Colour", "Votes"], [["Blue", 14], ["Red", 9], ["Green", 6], ["Pink", 5]]), ["Chart A1:B5: Column"], "You compare groups, so use columns.")])
S.concept("compare-with-bars-follow-time-with-lines", "Columns and lines", "Both show numbers, but a line tells a story over time.", ["No order in the groups? Put the biggest first.", "Time? Keep the order, and use a line.", "Long names? Use a bar chart."],
    ("A week of steps", "Click **Line**. Is it easier to follow the week?", cs(["Day", "Steps"], [["Mon", 6200], ["Tue", 7100], ["Wed", 4300], ["Thu", 8000], ["Fri", 9400]], chart=cht("column", "A1:B6", "Steps")), ["The days are in time order, so a line works well."]),
    [("Months from biggest to smallest", "Nobody can follow the year.", "Jan, Feb, Mar and so on"), ("A line for five shops", "The shops have no order.", "A column chart")],
    [("Easy", "Water in the river", "Draw the best chart to show how the river **changed**. Use A1:B6.", cs(["Day", "Metres"], [["Day 1", 1.2], ["Day 2", 1.4], ["Day 3", 2.1], ["Day 4", 2.6], ["Day 5", 2.0]]), ["Chart A1:B6: Line"], "Days are time, so use a line.")])
S.concept("see-the-shape-histograms", "Histograms", "A histogram counts how many values are in each bin.", ["Select one column of numbers.", "Insert a histogram.", "Try a few bin widths.", "Look for hills, gaps and values far away."],
    ("Ages at a swimming pool", "Try a bin width of **10** and then **20**.", col("Age", [6, 8, 9, 10, 11, 7, 34, 38, 41, 36, 39, 8, 12, 35], state={"expchart": ["Histogram of A1:A15", "Bins: width 10"]}), ["There are two hills: children and adults.", "With a width of 20, you see it less clearly."]),
    [("A histogram of names", "It needs numbers.", "Count the names and use columns"), ("Reading a column as the biggest value", "The height is a count.", "\u201c8 people are in this bin\u201d")],
    [("Medium", "How long is a song?", "Draw a histogram of A1:A11 with a bin width of **30**.", col("Seconds", [150, 162, 175, 181, 190, 204, 210, 215, 238, 290]), ["Histogram of A1:A11", "Bins: width 30"], "Most of the songs are from 150 to 210 seconds.")])
S.concept("two-numbers-together-scatter-charts", "Scatter charts", "One dot shows two numbers of one thing.", ["Put the two numbers side by side.", "Insert a scatter chart.", "Add a trendline.", "Say: they go together. Do not say: one causes the other."],
    ("Weight and price of parcels", "Turn the trendline on.", sheet(table(["Kilos", "Price"], [[1, 4], [2, 5], [3, 7], [5, 9], [8, 14], [10, 16]]), 3, 8, widths=(72, 72, 60), adv=["datacharts"], state={"expchart": ["Scatter chart of A1:B7"]}), ["The dots go up. Heavier parcels cost more."]),
    [("\u201cUmbrellas cause rain\u201d", "The rain comes first.", "\u201cPeople carry umbrellas on wet days\u201d"), ("A scatter chart of names and numbers", "It needs two numbers.", "A column chart")],
    [("Medium", "Screen time and sleep", "Draw a scatter chart of A1:B7 with a trendline.", sheet(table(["Screen", "Sleep"], [[1, 9.2], [2, 9], [3, 8.4], [4, 8], [5, 7.1], [6, 7]]), 3, 8, widths=(76, 72, 60), adv=["datacharts"]), ["Scatter chart of A1:B7", "Trendline: on"], "The line goes down: more hours of screen time go together with less sleep. The chart does not prove the reason.")])
S.concept("charts-that-mislead", "Misleading charts", "A chart can have true numbers and still give a wrong idea.", ["Where does the axis start?", "Are all the months and groups there?", "Do the parts of the pie make 100%?", "Does the title fit the numbers?"],
    ("Only the good weeks", "The chart uses only the last two weeks. Select **A1:B6** and click **Line**.", cs(["Week", "Visitors"], [["Week 1", 80], ["Week 2", 66], ["Week 3", 51], ["Week 4", 40], ["Week 5", 46]], chart=cht("line", "A5:B6", "We are growing!")), ["The number of visitors fell from 80 to 46."]),
    [("A column axis from 90 to 100", "Small differences look very big.", "Start at 0"), ("A pie of 60%, 45% and 40%", "The parts make 145%.", "A column chart")],
    [("Easy", "All the days", "The chart leaves out two days. Draw a **column** chart of the whole list, A1:B6.", cs(["Day", "Late"], [["Mon", 9], ["Tue", 8], ["Wed", 2], ["Thu", 1], ["Fri", 2]], chart=cht("column", "A4:B6", "Nobody is late!")), ["Chart A1:B6: Column", "Chart title: Most people are late on Monday and Tuesday"], "Monday and Tuesday have the most late people. They were missing.")])
S.concept("a-title-that-says-what-you-found", "Titles, names and units", "A reader looks at the title first.", ["Write your finding as a short sentence.", "Check it with the numbers.", "Add the unit to the axis.", "Write names beside lines, so that colour is not the only help."],
    ("From label to headline", "Change the title to **Apples are more than half of our fruit**.", cs(["Fruit", "Kilos"], FT, chart=cht("pie", "A1:B4", "Fruit")), ["30 of 55 kilos is about 55%, so the headline is true."]),
    [("\u201cChart 1\u201d", "It says nothing.", "\u201cPark is busiest on Sunday\u201d"), ("\u201cSales exploded\u201d for 100 and 104", "The word is too strong.", "\u201cSales grew by 4%\u201d")],
    [("Medium", "Say it in the title", "Give the chart the title **Bus B is late twice as often as Bus A** and the vertical axis title **Late days**.", cs(["Bus", "Late"], [["Bus A", 6], ["Bus B", 12]], chart=cht("column", "A1:B3", "Buses")), ["Chart title: Bus B is late twice as often as Bus A", "Vertical axis title: Late days"], "12 is twice 6, so the headline is true.")])

if __name__ == "__main__":
    S.write("Notes for Data Analysis Basic Section 6: choosing a chart, columns and lines, histograms, scatter charts and correlation, misleading charts, and headline titles.")
