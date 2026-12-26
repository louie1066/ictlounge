"""Data Analysis Basic, Section 1 Start with a Spreadsheet: content/data-course/section-1.json and notes-1.json. Run: python3 scripts/make_data_course_section1.py
Pictures: scripts/make_data_course_pics.py 1. Practice files: scripts/make_data_course_practice.py 1.
The key word cards (T) and Remember boxes (REM) are word for word as Mark approved them on 26 Dec 2026 (claude/data-analysis-course-plan.md, part 10). Do not reword them."""
from data_course_data import WEEK, BUSY, STATIONS, count
from data_course_lib import *  # noqa: F403

T = {
    "Data": ("Facts that we collect, such as numbers, words and dates.", "25 minutes, Harbour, 3 May"),
    "Data set": ("A collection of data about one topic.", "40 bike trips"),
    "Data analysis": ("Looking at data carefully to answer a question.", "Which station is the busiest?"),
    "Record": ("One row. It holds everything about one thing.", "One bike trip"),
    "Field": ("One column. It holds the same kind of fact for every record.", "Minutes"),
    "Header": ("The name at the top of a column.", "Start station"),
    "Data type": ("The kind of value in a column.", "Text, number, date"),
    "Analysis question": ("A clear question that the data can answer.", "Which day had the most trips?"),
    "Measure": ("The number that answers the question.", "Number of trips"),
    "Category": ("A word that puts records into groups.", "Member or visitor"),
    "Sort": ("Puts the rows in order.", "Longest trip first"),
    "Filter": ("Shows only the rows you want. The other rows are hidden, not deleted.", "Only Harbour"),
    "Summary": ("A few numbers that describe many rows.", "40 trips, 22 minutes on average"),
    "Average (mean)": ("The total divided by how many values there are.", "=AVERAGE(D2:D41)"),
    "Analysis cycle": ("The steps of a data project: ask, collect, clean, analyse, share, act.", "Then ask again"),
    "Insight": ("Something useful that you learn from data.", "Visitors ride longer than members"),
}
REM = {
    1: ["Look at the data before you calculate anything. Ask what one row stands for."],
    2: ["One row is one record. One column is one kind of fact.", "Keep only one type of data in a column."],
    3: ["Start with a question, not with a chart.", "A good question names what you count and which groups you compare."],
    4: ["Sort the whole table, not one column.", "Clear the filter before you answer a new question."],
    5: ["COUNT counts only cells with numbers.", "Always say how many rows are behind an average."],
    6: ["Most projects go round the cycle more than once.", "An answer helps only if someone can use it."],
}
SORT_BOX = {"path": "Data > Sort & Filter > Sort Largest to Smallest", "note": "Click one cell in the column first. Excel moves whole rows, as long as the table has no empty rows or columns. <strong>Google Sheets:</strong> select the table, then Data &gt; Sort range &gt; Advanced range sorting options."}
FILTER_BOX = {"path": "Data > Sort & Filter > Filter", "win": "Ctrl + Shift + L", "mac": "Command + Shift + F", "note": "Click a cell in the table first. To show every row again, click <strong>Clear</strong>. <strong>Google Sheets:</strong> Data &gt; Create a filter."}
SUM_BOX = {"path": "Home > Editing > AutoSum", "win": "Alt + =", "note": "The arrow beside AutoSum also has Average and Count Numbers. <strong>Google Sheets:</strong> the same functions work. Type them, or use the \u03a3 button on the toolbar."}
END_BOX = {"win": "Ctrl + Down Arrow jumps to the last row", "mac": "Command + Down Arrow", "note": "Jump to the bottom of a long list to see how many rows it has. Ctrl + Home takes you back to A1. <strong>Google Sheets:</strong> the same keys work."}
HEAD = ["Day", "Start station", "Rider", "Minutes"]
W4 = (56, 108, 76, 80)


def trips(rows=WEEK, **kw):
    return sheet(table(HEAD, rows), kw.pop("cols", 4), len(rows) + 1, widths=kw.pop("widths", W4), sort=True, **kw)


SMALL = [["Mon", "Park", "Member", 12], ["Tue", "Castle", "Visitor", 35], ["Tue", "Park", "Member", 9], ["Wed", "Harbour", "Visitor", 41], ["Thu", "Castle", "Member", 16], ["Fri", "Harbour", "Member", 7]]
S = Section(1, "Start with a Spreadsheet", "", T, REM)
by = {s: count(WEEK, station=s) for s in STATIONS}
top5 = sorted(WEEK, key=lambda x: -x[3])

S.lesson("open-the-data", "Open the Data: 40 Bike Trips", "Meet the bike-hire data, look around a table of 40 trips and find out what one row stands for.",
    learn("A table full of answers", """
        Saltmarsh Bikes is a made-up company. It hires out bikes from four stations in a small city by the sea. The manager wants to know how people use the bikes.
        {T}{T}
        This sheet holds 40 trips from one week. Do not calculate anything yet. Just look.
        1. Scroll down to the last row.
        2. Click a cell in the **Minutes** column. The formula bar shows what is in it.""",
        ["Data", "Data set"], trips(), ("data-set-of-trips", "A table of bike trips with the headings Day, Start station, Rider and Minutes. One row is marked: Saturday, Harbour, Visitor, 33. It is one trip"),
        END_BOX, cheat=[("Ctrl + Down Arrow", "Jump to the last row of a list")]),
    quiz("What does one row of this table stand for?", ["One bike trip", "One bike", "One station", "One day"], "Every row has a day, a station, a kind of rider and a number of minutes. Together they describe one trip."),
    learn("What is data analysis?", """
        The table has answers in it, but nobody can see them yet. Which station is the busiest? Do visitors ride for longer?
        {T}
        You do not need difficult maths. You need a good question, tidy data and a careful look.""",
        ["Data analysis"], img=("from-data-to-answer", "Three boxes with arrows: a table of data, then a careful look, then an answer: Harbour is the busiest station"), remember=1),
    quiz("The sheet has headings in row 1 and trips in rows 2 to 41. How many trips are there?", ["40", "41", "42", "39"], "Row 1 is not a trip. Rows 2 to 41 are 40 rows."),
    task("Your turn: look around", """
        Here is a smaller list. Look at it, then type your answers in the marked cells.
        - **B9**: how many trips are in the list?
        - **B10**: at which station did the longest trip start?""",
        sheet({**table(HEAD, SMALL), "A9": "Trips", "A10": "Station"}, 4, 10, widths=(72, 104, 76, 72), target=["B9", "B10"]),
        [val("B9", 6, formula=False, label="B9 has the number of trips"), txt("B10", "Harbour", "B10 has the station of the longest trip")], ["B9: 6", "B10: Harbour"],
        "Do not count the heading row. For B10, find the biggest number in the Minutes column and read along the row."))

S.lesson("rows-columns-and-data-types", "Rows, Columns and Data Types", "Learn the names for the parts of a data table, and why each column should hold only one type of data.",
    learn("Records and fields", """
        In a data table, rows and columns have special names.
        {T}{T}{T}
        Click a few cells. Go along a row: the facts are about the same trip. Go down a column: it is the same kind of fact for different trips.""",
        ["Record", "Field", "Header"], trips(SMALL), ("record-field-header", "A small table. The top row is marked header, one row is marked record, and the Minutes column is marked field"),
        cheat=[("Row", "One record"), ("Column", "One field")]),
    quiz("Which part of the table holds everything about one trip?", ["A record", "A field", "A header", "A cell"], "A record is one row. A field is one column."),
    learn("Text, numbers and dates", """
        Excel treats words and numbers differently. It can add up numbers, but it cannot add up words.
        {T}
        Look at how the cells line up: text goes to the left and numbers go to the right. Type **15** in **D3**. Now type **15 min**. What happens to the total in D6?""",
        ["Data type"], sheet({**table(HEAD, [["Mon", "Park", "Member", 12], ["Tue", "Castle", "Visitor", 35], ["Wed", "Harbour", "Member", 9], ["Thu", "Park", "Member", 20]]), "C6": "Total", "D6": "=SUM(D2:D5)"}, 4, 6, widths=W4, open=["D3"], target=["D3"]),
        ("three-data-types", "Three boxes. Text, such as Harbour, lines up on the left. A number, such as 25, lines up on the right. A date, such as 03/05/2026, lines up on the right, because Excel stores it as a number"),
        after="With **15 min** the cell is text, so SUM leaves it out. Put the unit in the header instead, such as Minutes.", remember=2),
    fill("Complete the sentences about a data table.", ["One row is one [[record]].", "One column is one [[field]].", "Text lines up on the [[left]] of a cell."], ["right", "header"], "A record is a row and a field is a column. Numbers and dates line up on the right."),
    quiz("Which column has a problem with its data type?", ["Price: 4, 5, five, 6", "Town: Ely, York, Bath", "Age: 12, 14, 13, 15", "Colour: red, blue, red"], "The word five is text, so Excel leaves it out of the total. Keep only one type of data in a column."),
    task("Find the mistake: a cell that Excel cannot add", """
        The total in **D7** is too small. One of the numbers has a word in the cell, so Excel treats it as text.
        Find the cell and type only the number.""",
        sheet({**table(HEAD, [["Mon", "Park", "Member", 12], ["Tue", "Castle", "Visitor", 35], ["Wed", "Harbour", "Member", "20 mins"], ["Thu", "Park", "Member", 18], ["Fri", "Market", "Visitor", 40]]), "C7": "Total", "D7": "=SUM(D2:D6)"}, 4, 7, widths=W4, open=["D2", "D3", "D4", "D5", "D6"]),
        [val("D4", 20, "D4 holds the number 20", formula=False), val("D7", 125, "The total shows 125")], ["D4: 20"], "Look for the cell that lines up on the left. Click it and type 20."))

S.lesson("ask-a-question", "Ask a Question That Data Can Answer", "Turn a vague question into a clear one, and check that the table has the columns to answer it.",
    learn("Vague or clear?", """
        The manager asks: \u201cHow are we doing?\u201d Nobody can answer that with one number. A clear question is easier.
        {T}
        Compare the two:
        - **Vague:** Are the bikes popular?
        - **Clear:** Which day had the most trips this week?""",
        ["Analysis question"], img=("vague-and-clear-questions", "Two panels. Vague: Are we doing well? Clear: Which day had the most trips this week? The clear question has a measure, a group and a time"),
        cheat=[("Which ... has the most ...?", "The shape of a clear question")]),
    learn("What to count, and which groups", """
        A clear question has two parts: something to count, and groups to compare.
        {T}{T}
        In our table, **Minutes** is a good measure. **Day**, **Start station** and **Rider** are categories. You can always use the number of rows as a measure too.""",
        ["Measure", "Category"], trips(SMALL), ("measure-and-category", "The question Which station has the most trips? is split into two parts: most trips is the measure and station is the category"), remember=3),
    quiz("Which question can this table answer? It has the columns Day, Start station, Rider and Minutes.", ["Do visitors ride for longer than members?", "Which bike is the oldest?", "Why do people like the park?", "How much money did we make?"], "The table has Rider and Minutes. It has no columns for the age of a bike, for reasons or for money."),
    quiz("\u201cWhich station has the longest trips on average?\u201d What is the category?", ["Start station", "Minutes", "The number of rows", "Average"], "You make one group for each station. The average minutes is the measure."),
    task("Your turn: measure or category?", """
        A cafe keeps a list of its sales. For each column, type **Measure** or **Category** in column C.""",
        sheet(table(["Column", "Example", "Kind"], [["Drink", "Tea", ""], ["Price", "3", ""], ["Weekday", "Monday", ""], ["Cups sold", "14", ""], ["Size", "Large", ""]]), 3, 6, widths=(92, 84, 92), target=["C2", "C3", "C4", "C5", "C6"]),
        [txt("C2", "Category", "Drink is right"), txt("C3", "Measure", "Price is right"), txt("C4", "Category", "Weekday is right"), txt("C5", "Measure", "Cups sold is right"), txt("C6", "Category", "Size is right")],
        ["C2: Category", "C3: Measure", "C4: Category", "C5: Measure", "C6: Category"], "Can you work out a useful average of it? Then it is a measure. Does it put the rows in groups? Then it is a category."))

S.lesson("sort-and-filter-for-answers", "Your First Answer: Sort and Filter", "Find the longest trips with a sort, then count the trips from one station with a filter.",
    learn("Sort to find the top", f"""
        **Question:** which trips were the longest?
        {{T}}
        1. Click **D2**, a cell in the Minutes column.
        2. Click **Z\u2192A** above the sheet. The biggest number goes to the top.""",
        ["Sort"], trips(target=["D2"]), ("sort-moves-whole-rows", "A table before and after a sort. The row with 41 minutes moves to the top, and its station and rider move with it"),
        SORT_BOX, after=f"The longest trip took **{top5[0][3]} minutes**. Look at the Rider column: the top {next(i for i, x in enumerate(top5) if x[2] == 'Member')} trips were all made by visitors.",
        cheat=[("Data > Sort & Filter", "Put the rows in order, or show only some of them")]),
    learn("Filter to count a group", """
        **Question:** how many trips started at Harbour?
        {T}
        1. Click a cell in the table, then click **Filter** above the sheet.
        2. Click the arrow in **B1**. Untick **(Select All)** and tick **Harbour**. Click **OK**.
        3. Read the line under the sheet. It says how many records were found.""",
        ["Filter"], trips(), excel=FILTER_BOX, after=f"Harbour had **{by['Harbour']} of 40** trips. Try the other stations too: Market had {by['Market']}, Castle had {by['Castle']} and Park had {by['Park']}. So Harbour was the busiest station.", remember=4),
    predict("You filter this list to show only Park. What happens to the Harbour row?", ["It is hidden, but it is still there", "It is deleted, and you must type it again", "It moves to the bottom", "It changes to Park"], "A filter only hides rows. Clear the filter and the row comes back.", sheet(table(["Station", "Minutes"], [["Park", 12], ["Harbour", 30], ["Park", 9]]), 2, 4)),
    quiz("You want to find the three shortest trips. What do you do?", ["Sort Minutes from smallest to largest", "Sort Minutes from largest to smallest", "Filter the Rider column", "Sort the Day column"], "The smallest numbers go to the top, so the three shortest trips are the first three rows."),
    task("Your turn: the Castle trips", """
        The manager asks: \u201cShow me the trips from **Castle**, with the longest one first.\u201d
        - Sort the table by **Minutes**, from largest to smallest.
        - Filter it to show only **Castle**.""",
        trips(WEEK[:16]), [sorted_("A2:D17", "D", "desc", "The longest trips are at the top, and every row is still complete"), filtered("A1:D17", "Only the Castle trips show", {"col": "B", "in": ["Castle"]})],
        ["Sort A2:D17 by D: Largest to Smallest", "Filter A1:D17 by B: Castle"], "Click a number in column D and click Z\u2192A. Then click Filter, open the arrow in B1 and tick only Castle."))

S.lesson("your-first-numbers", "Your First Numbers: COUNT, SUM and AVERAGE", "Describe 40 trips with three short formulas, and learn why the number of rows matters.",
    learn("Many rows, three numbers", """
        Nobody wants to read 40 rows. So we describe them with a few numbers.
        {T}{T}
        Type these formulas in the marked cells:
        1. **G1**: =COUNT(D2:D41)
        2. **G2**: =SUM(D2:D41)
        3. **G3**: =AVERAGE(D2:D41)""",
        ["Summary", "Average (mean)"], sheet({**table(HEAD, WEEK), "F1": "Trips", "F2": "Total minutes", "F3": "Average"}, 7, 41, widths=(52, 108, 76, 80, 24, 108, 64), target=["G1", "G2", "G3"]),
        ("count-sum-average", "40 trips go into three boxes: COUNT gives 40, SUM gives 880 minutes, and AVERAGE gives 22 minutes. 880 divided by 40 is 22"), SUM_BOX,
        after="There are **40** trips and **880** minutes. The average is 880 / 40 = **22** minutes.", cheat=[("=COUNT(D2:D41)", "How many numbers there are"), ("=SUM(D2:D41)", "The total"), ("=AVERAGE(D2:D41)", "The total divided by how many")]),
    predict("What does =COUNT(B2:B5) show?", ["3", "4", "5", "0"], "COUNT counts only cells with numbers. The word none is text, so it is not counted.", sheet(table(["Day", "Trips"], [["Mon", 12], ["Tue", "none"], ["Wed", 9], ["Thu", 15]]), 2, 5)),
    learn("How many rows are behind it?", """
        Look at these two averages. Which one do you trust more?
        - Castle: an average of 24 minutes, from **7** trips.
        - Tower: an average of 50 minutes, from **1** trip.
        One long trip is not a pattern. When you give an average, say how many rows it comes from.""",
        img=("average-and-row-count", "Two bars. Castle has an average of 24 minutes from 7 trips. Tower has an average of 50 minutes from only 1 trip, with a warning sign"), remember=5),
    fill("Complete the formulas for the numbers in C2 to C20.", ["How many: =[[COUNT]](C2:C20)", "Total: =[[SUM]](C2:C20)", "Average: =[[AVERAGE]](C2:C20)"], ["TOTAL", "MEAN"], "Excel has no functions called TOTAL or MEAN. The mean is AVERAGE."),
    task("Your turn: the visitors", """
        This list has only the visitors' trips. Describe it with three formulas.
        - **D1**: how many trips there are
        - **D2**: the total minutes
        - **D3**: the average minutes""",
        sheet({**table(["Station", "Minutes"], [[x[1], x[3]] for x in WEEK if x[2] == "Visitor"]), "C1": "Trips", "C2": "Total", "C3": "Average"}, 4, 17, widths=(84, 76, 76, 68), target=["D1", "D2", "D3"], bold=[]),
        [val("D1", 16), fn("D1", "COUNT"), val("D2", 528), fn("D2", "SUM"), val("D3", 33), fn("D3", "AVERAGE")], ["D1: =COUNT(B2:B17)", "D2: =SUM(B2:B17)", "D3: =AVERAGE(B2:B17)"],
        "The numbers are in B2 to B17. Use COUNT, SUM and AVERAGE with that range."),
    quiz("The average trip of all 40 riders is 22 minutes. The 16 visitors have an average of 33 minutes. What can you say about the members?", ["Their average is lower than 22 minutes", "Their average is also 22 minutes", "Their average is higher than 33 minutes", "You can say nothing"], "The visitors pull the average up, so the members must be below 22. Their real average is about 15 minutes."))

S.lesson("the-analysis-cycle", "From Question to Decision: the Analysis Cycle", "See the six steps of a data project, and learn to finish with something that people can use.",
    learn("Six steps, again and again", """
        In this section you have asked questions, looked at the data and found answers. That is most of a data project already.
        {T}
        - **Ask** a clear question.
        - **Collect** the data.
        - **Clean** it: fix the mistakes.
        - **Analyse** it: sort, filter, count and compare.
        - **Share** what you found.
        - **Act**: decide what to do. Then ask the next question.""",
        ["Analysis cycle"], img=("analysis-cycle", "Six boxes in a circle with arrows: ask, collect, clean, analyse, share, act, and then back to ask"),
        cheat=[("Ask, collect, clean, analyse, share, act", "The analysis cycle")]),
    fill("Put the missing steps in the analysis cycle.", ["Ask, collect, [[clean]], analyse, [[share]], [[act]]"], ["delete", "guess"], "First you clean the data and analyse it. Then you share the answer, and somebody acts on it."),
    learn("From a number to an insight", """
        \u201cThe average is 22 minutes\u201d is a number. It does not tell the manager anything yet.
        {T}
        Now somebody can act: put more bikes with comfortable seats at the stations that visitors use.""",
        ["Insight"], img=("number-insight-action", "Three steps. Number: visitors 33 minutes, members 15 minutes. Insight: visitors ride longer than members. Action: give visitors comfortable bikes"), remember=6),
    quiz("Which sentence is an insight?", ["Saturday is the busiest day, so we need more bikes then", "The table has four columns", "The total is 880", "The data is in a spreadsheet with one row for each trip"], "It says something useful that the manager can act on. The other sentences only describe the table or give a number."),
    quiz("You finish a project. The manager says: \u201cGood! Now, is it the same in winter?\u201d What happens?", ["You go round the cycle again with a new question", "You did the first project wrong", "You delete the old data and make a new table for May", "You can answer from the May data"], "Most answers lead to a new question. For this one you need to collect winter data."),
    task("Your turn: put the steps in order", """
        Sam did a project about lost umbrellas. The steps are mixed up. Type a number from **1** to **6** in column B, so that they follow the analysis cycle.""",
        sheet(table(["What Sam did", "Step"], [["Put a box for umbrellas at the door", ""], ["Counted the lost umbrellas for each month", ""], ["Asked: in which month do we lose the most?", ""], ["Showed the head teacher a chart", ""], ["Copied the list from the office book", ""], ["Fixed two spelling mistakes in the list", ""]]), 2, 7, widths=(300, 60), target=[f"B{r}" for r in range(2, 8)]),
        [val("B4", 1, "Ask comes first", False), val("B6", 2, "Collect is step 2", False), val("B7", 3, "Clean is step 3", False), val("B3", 4, "Analyse is step 4", False), val("B5", 5, "Share is step 5", False), val("B2", 6, "Act is step 6", False)],
        ["B2: 6", "B3: 4", "B4: 1", "B5: 5", "B6: 2", "B7: 3"], "Start with the question. Copying the list is collecting, and fixing spelling is cleaning."))

LIST = {"A9": "Day", "B9": "Start station", "C9": "Rider", "D9": "Minutes"}
S.lesson("the-busy-weekend", "Quiz and Project: The Busy Weekend", "Check the whole section with a quiz, then answer the manager's question about a busy weekend.",
    learn("Section 1 in a nutshell", """
        - One row is a **record**. One column is a **field**.
        - A clear question has a **measure** and a **category**.
        - **Sort** finds the top. **Filter** shows one group.
        - **COUNT**, **SUM** and **AVERAGE** describe many rows with a few numbers.
        - Finish with an **insight**: something that people can use."""),
    quiz("A table has one row for each lost bag. What is the bag's colour?", ["A field", "A record", "A header", "A data set"], "Colour is a column. It is the same kind of fact for every bag."),
    quiz("Which is a clear question for a list of library loans?", ["Which month had the most loans?", "Is the library good?", "What about the books?", "Why?"], "It names what to count (loans) and the groups to compare (months)."),
    quiz("You have filtered a list to show only Sunday. What must you do before you count all the trips?", ["Clear the filter", "Sort the list", "Delete the other rows", "Save the file"], "With the filter on, you see only the Sunday rows."),
    quiz("COUNT counts cells with words in them.", ["False", "True"], "COUNT counts only cells with numbers."),
    task("Project, part 1: understand the data (5 marks)", """
        **The Busy Weekend.** The manager has a list of 40 trips from one weekend. It has the columns **Day**, **Start station**, **Rider** and **Minutes**. The first three trips are in the sheet.
        - **B6**: what does one row stand for? Type one word.
        - **B7**: how many fields does the list have?
        - **B8**: which field holds numbers?
        - **B9** and **B10**: which two questions can the list answer? Type their letters, in the order of the alphabet.""",
        sheet({**table(HEAD, BUSY[:3]), "A6": "One row is one ...", "A7": "Number of fields", "A8": "Field with numbers", "A9": "First question (letter)", "A10": "Second question (letter)", "A12": "A: Which station was the busiest on Saturday?", "A13": "B: How old were the riders?", "A14": "C: Did visitors ride for longer than members?", "A15": "D: Which bikes were broken?"}, 4, 15, widths=(290, 104, 76, 72), target=["B6", "B7", "B8", "B9", "B10"]),
        [txt("B6", "Trip", "The record is named"), val("B7", 4, "The number of fields is right", False), txt("B8", "Minutes", "The field with numbers is right"), txt("B9", "A", "The first question is right"), txt("B10", "C", "The second question is right")],
        ["B6: Trip", "B7: 4", "B8: Minutes", "B9: A", "B10: C"], "Look at the headings. A question about age needs a column with ages.", True),
    task("Project, part 2: answer the manager (5 marks)", """
        The manager asks: \u201c**Which station needs more bikes on Saturday?**\u201d All 40 trips are under the answers.
        - **B1**: the longest trip, in minutes
        - **B2**: the number of trips from **Harbour**, on both days
        - **B3**: the total minutes, with a formula
        - **B4**: the average minutes, with a formula
        - **B5**: the station that had the most trips on **Saturday**""",
        sheet({"A1": "Longest trip", "A2": "Harbour trips", "A3": "Total minutes", "A4": "Average minutes", "A5": "More bikes at", **LIST, **table(BUSY[0], BUSY[1:], 10)}, 4, 49, head=9, widths=(120, 104, 76, 72), sort=True, target=["B1", "B2", "B3", "B4", "B5"]),
        [val("B1", 55, "The longest trip is right", False), val("B2", 15, "The number of Harbour trips is right", False), val("B3", 1120, "The total is right"), val("B4", 28, "The average is right"), txt("B5", "Harbour", "The station for the manager is right")],
        ["B1: 55", "B2: 15", "B3: =SUM(D10:D49)", "B4: =AVERAGE(D10:D49)", "B5: Harbour"], "Filter column B for Harbour and read how many records were found. For B5, filter Day to show only Sat, then try each station. The formulas use D10:D49. Clear the filter at the end.", True),
    learn("Now try it in Excel", """
        The practice file has the same 40 trips.
        1. Download it and open it in Excel. If a yellow bar says **Protected View**, click **Enable Editing**.
        2. Answer the questions on the **Task** sheet.
        3. Do one more thing: which station needs more bikes on **Sunday**?
        4. Compare your work with the model answer.
        In Google Sheets, choose File &gt; Import &gt; Upload to open the file.""", practice=True,
        after="A sentence for the manager could be: \u201cPut more bikes at **Harbour** on Saturday (11 of 22 trips) and at **Park** on Sunday (9 of 18 trips).\u201d"))

CAFE = [["Tea", "Small", 3], ["Coffee", "Large", 5], ["Tea", "Large", 4], ["Juice", "Small", 4], ["Coffee", "Small", 4]]
PETS = [["Rex", "Dog", 14], ["Milo", "Cat", 5], ["Bella", "Dog", 22], ["Coco", "Cat", 4], ["Luna", "Dog", 9]]
S.concept("open-the-data", "Look at the data first", "Before you calculate anything, find out what is in the table.",
    ["Read the headings in row 1.", "Say what one row stands for.", "Jump to the last row to see how long the list is.", "Look for empty cells and strange values."],
    ("A cafe's sales", "Each row is one drink that the cafe sold. Look for the most expensive one.", sheet(table(["Drink", "Size", "Price"], CAFE), 3, 6, widths=(84, 76, 68)), ["There are 5 sales in rows 2 to 6.", "The most expensive drink is the large coffee, at 5."]),
    [("Counting the heading as a row of data", "Row 1 holds names, not facts.", "Start to count in row 2"), ("Starting with a chart", "You do not know yet what the numbers mean.", "Look at the table first")],
    [("Easy", "The vet's list", "Type in **B8** how many animals are in the list, and in **B9** the name of the heaviest one.", sheet({**table(["Name", "Animal", "Kilos"], PETS), "A8": "Animals", "A9": "Heaviest"}, 3, 9, widths=(84, 76, 68), target=["B8", "B9"]), ["B8: 5", "B9: Bella"], "There are 5 animals. Bella weighs 22 kilos.")])
S.concept("rows-columns-and-data-types", "Records, fields and data types", "A tidy table has one record in each row, one field in each column and one type of data in each field.",
    ["Give every column a clear header.", "Put the unit in the header, not in the cells.", "Check that numbers line up on the right."],
    ("The cat's weight", "Type **5 kg** in **C3** and watch the total.", sheet({**table(["Name", "Animal", "Kilos"], PETS[:3]), "B5": "Total", "C5": "=SUM(C2:C4)"}, 3, 5, widths=(84, 76, 68), open=["C3"]), ["The total is 41 with the number 5.", "It is only 36 with 5 kg, because the cell is text now."]),
    [("12 min", "Excel cannot add text.", "12, with Minutes in the header"), ("Dog, 14 in one cell", "Two facts are mixed in one field.", "Two columns: Animal and Kilos")],
    [("Easy", "A price that is text", "The total in **C7** is too low. Fix the cell that holds text.", sheet({**table(["Drink", "Size", "Price"], [["Tea", "Small", 3], ["Coffee", "Large", "5 dollars"], ["Tea", "Large", 4], ["Juice", "Small", 4], ["Coffee", "Small", 4]]), "B7": "Total", "C7": "=SUM(C2:C6)"}, 3, 7, widths=(84, 76, 84), open=["C2", "C3", "C4", "C5", "C6"]), ["C3: 5"], "Type 5 in C3. The total changes from 15 to 20.")])
S.concept("ask-a-question", "Ask a clear question", "A clear question tells you which columns to use.",
    ["Choose the measure: what do you count, add up or average?", "Choose the category: which groups do you compare?", "Check that the table has both columns.", "Add a time if you need one, such as this week."],
    ("Questions for the vet", "Which columns answer the question: which kind of animal is the heaviest on average?", sheet(table(["Name", "Animal", "Kilos"], PETS), 3, 6, widths=(84, 76, 68)), ["The category is Animal: one group for dogs and one for cats.", "The measure is the average of Kilos."]),
    [("Are the animals healthy?", "The table has no column for it.", "Which animal is the heaviest?"), ("Tell me about the dogs", "It does not say what to count.", "How many dogs are in the list?")],
    [("Medium", "Find the columns", "The question is: **which size of drink sold more often?** Type the name of the category in **B8**. Type **Rows** or **Price** in **B9** for the measure.", sheet({**table(["Drink", "Size", "Price"], CAFE), "A8": "Category", "A9": "Measure"}, 3, 9, widths=(84, 76, 68), target=["B8", "B9"]), ["B8: Size", "B9: Rows"], "How often means the number of rows. The groups are the sizes.")])
S.concept("sort-and-filter-for-answers", "Sort and filter", "A sort puts the rows in order. A filter shows only one group.",
    ["Click a cell in the column you want to use.", "Sort largest to smallest to see the top.", "Turn on the filter and tick the group you want.", "Read how many records were found.", "Clear the filter before the next question."],
    ("The vet's list", "Sort by **Kilos**, then show only the dogs.", sheet(table(["Name", "Animal", "Kilos"], PETS), 3, 6, widths=(84, 84, 68), sort=True), ["Bella is at the top with 22 kilos.", "3 of 5 records are dogs."]),
    [("Sorting only one column", "The rows get mixed up.", "Click one cell and let Excel sort the whole table"), ("Counting with a filter still on", "Some rows are hidden.", "Clear the filter first")],
    [("Medium", "Small drinks", "Show only the **Small** drinks, with the most expensive one first.", sheet(table(["Drink", "Size", "Price"], CAFE), 3, 6, widths=(84, 84, 68), sort=True), ["Sort A2:C6 by C: Largest to Smallest", "Filter A1:C6 by B: Small"], "Three drinks are small. Juice and coffee cost 4, and tea costs 3.")])
S.concept("your-first-numbers", "COUNT, SUM and AVERAGE", "Three numbers give a good first picture of a column.",
    ["Use COUNT to see how many numbers there are.", "Use SUM for the total.", "Use AVERAGE for the mean.", "Say the count together with the average."],
    ("How heavy are the animals?", "Change a number in the list and watch the summary.", sheet({**table(["Name", "Animal", "Kilos"], PETS), "D1": "Count", "E1": "=COUNT(C2:C6)", "D2": "Sum", "E2": "=SUM(C2:C6)", "D3": "Average", "E3": "=AVERAGE(C2:C6)"}, 5, 6, widths=(68, 72, 60, 76, 60), open=["C2", "C3", "C4", "C5", "C6"]), ["5 animals weigh 54 kilos together.", "The average is 54 / 5 = 10.8 kilos."]),
    [("=COUNT(A2:A6) for names", "COUNT skips text, so it shows 0.", "=COUNTA(A2:A6)"), ("The average is 50", "We do not know how many rows it comes from.", "The average is 50, from 1 trip")],
    [("Easy", "The cafe's morning", "Work out the number of sales in **E1**, the total in **E2** and the average price in **E3**.", sheet({**table(["Drink", "Size", "Price"], CAFE), "D1": "Sales", "D2": "Total", "D3": "Average"}, 5, 6, widths=(76, 68, 60, 76, 60), target=["E1", "E2", "E3"]), ["E1: =COUNT(C2:C6)", "E2: =SUM(C2:C6)", "E3: =AVERAGE(C2:C6)"], "5 sales, 20 in total, and an average of 4.")])
S.concept("the-analysis-cycle", "The analysis cycle", "Good projects follow the same steps, and they end with an action.",
    ["Ask", "Collect", "Clean", "Analyse", "Share", "Act, then ask the next question"],
    ("A small project", "Read column B from top to bottom. It is one trip round the cycle.", sheet(table(["Step", "What we did"], [["Ask", "Which drink sells best?"], ["Collect", "Wrote down each sale"], ["Clean", "Fixed Cofee to Coffee"], ["Analyse", "Counted each drink"], ["Share", "Told the owner"], ["Act", "Ordered more coffee"]]), 2, 7, widths=(84, 200)), ["Each step needs the one before it.", "The next question could be: is it the same on Sundays?"]),
    [("Stopping at \u201cthe average is 22\u201d", "Nobody knows what to do with it.", "\u201cVisitors ride longer, so give them comfortable bikes\u201d"), ("Analysing before cleaning", "Mistakes in the data give wrong answers.", "Clean first")],
    [("Easy", "Which step is it?", "Type the name of the step in column B: **Ask**, **Clean** or **Share**.", sheet(table(["What happened", "Step"], [["Took out a row that was there twice", ""], ["Sent a chart to the team", ""], ["Wrote: how many people walk to school?", ""]]), 2, 4, widths=(290, 84), target=["B2", "B3", "B4"]), ["B2: Clean", "B3: Share", "B4: Ask"], "Fixing the list is cleaning. A chart for the team is sharing. A question is where you start.")])

if __name__ == "__main__":
    S.write("Notes for Data Analysis Basic Section 1: data sets, records and fields, clear questions, sort and filter, COUNT, SUM and AVERAGE, and the analysis cycle.")
