"""Data Analysis Basic, Section 2 Clean the Data: section-2.json and notes-2.json. Run: python3 scripts/make_data_course_section2.py
Pictures: scripts/make_data_course_pics.py 2. Practice files: scripts/make_data_course_practice.py 2.
Checked against Microsoft's and Google's help pages (26 Dec 2026): TRIM, PROPER, Find & Replace, Remove Duplicates (the first row stays; capitals do not matter), Convert to Number; Google Sheets: Data > Data cleanup."""
from data_course_lib import *  # noqa: F403

T = {
    "Dirty data": ("Data with mistakes in it, such as spelling mistakes, gaps or rows that are there twice.", "Harbour, Harbor, harbour"),
    "Data cleaning": ("Finding the mistakes in data and fixing them.", "Harbor becomes Harbour"),
    "Raw data": ("The data as it was when you got it, before you changed anything.", "Trips (original)"),
    "Cleaning log": ("A list of every change you made, and why.", "Row 7: Harbor changed to Harbour"),
    "Extra space": ("A space before, after or between words that should not be there.", "\"Castle \""),
    "TRIM": ("Takes out extra spaces. One space stays between words.", "=TRIM(A2)", "TRIM"),
    "PROPER": ("Gives every word a capital letter and makes the other letters small.", "=PROPER(A2)", "PROPER"),
    "Find and Replace": ("Changes one word into another everywhere in the cells you select.", "Find Harbor, replace with Harbour"),
    "Duplicate": ("A row that is in the list more than once by mistake.", "Trip 104 is there twice"),
    "ID": ("A number or code that belongs to only one record.", "Trip 104", "104"),
    "Missing value": ("An empty cell where there should be a fact.", "Minutes: (empty)"),
    "Number stored as text": ("A number that Excel treats as a word, so it does not add it.", "'25", "'"),
    "Date format": ("The order of day, month and year in a date.", "03/05/2026 or 05/03/2026"),
}
REM = {
    1: ["Dirty data gives wrong answers without any warning.", "Count each spelling before you trust a total."],
    2: ["Never clean the only copy of your data.", "Write down every change, so that other people can check it."],
    3: ["Clean in a new column. Then you can compare it with the old one.", "PROPER does not know every name. Check names such as McKay."],
    4: ["One thing should have one name in the whole column.", "Select the column first, so that you do not change other cells."],
    5: ["Look at the ID to decide if two rows are the same record.", "Two people can have the same name, so check more than one column."],
    6: ["An empty cell means \u201cwe do not know\u201d. Zero is a real number.", "Do not guess a missing value. Say how many are missing."],
    7: ["Text lines up on the left and numbers line up on the right.", "Write the month as a word if other countries will read your dates."],
}
REPLACE_BOX = {"path": "Home > Editing > Find & Select > Replace", "win": "Ctrl + H", "mac": "Control + H", "note": "Select the column first. <strong>Match entire cell contents</strong> is under Options. <strong>Google Sheets:</strong> Edit &gt; Find and replace."}
TRIM_BOX = {"path": "Formulas > Function Library > Text > TRIM or PROPER", "note": "TRIM and PROPER are the same in Google Sheets. <strong>Google Sheets</strong> can also trim without a formula: Data &gt; Data cleanup &gt; Trim whitespace."}
DUP_BOX = {"path": "Data > Data Tools > Remove Duplicates", "note": "Click a cell in the table first. Tick the columns that must be the same. Excel keeps the first row and deletes the others. <strong>Google Sheets:</strong> Data &gt; Data cleanup &gt; Remove duplicates."}
COPY_BOX = {"mouse": "Right-click the sheet tab, choose <strong>Move or Copy</strong>, tick <strong>Create a copy</strong> and click <strong>OK</strong>.", "note": "Double-click the new tab to give it a name, such as Clean. <strong>Google Sheets:</strong> click the arrow on the tab, then Duplicate."}
TEXT_BOX = {"mouse": "Click a cell with a small green triangle, click the warning sign beside it and choose <strong>Convert to Number</strong>.", "note": "<strong>Google Sheets:</strong> select the cells and choose Format &gt; Number &gt; Number."}
BLANK_BOX = {"path": "Home > Editing > Find & Select > Go To Special > Blanks", "note": "This selects every empty cell in the range, so that you can see them. <strong>Google Sheets:</strong> turn on a filter and tick only (Blanks)."}

S = Section(2, "Clean the Data", "", T, REM)
DIRTY = [[101, "Harbour", 25], [102, "Harbor", 31], [103, "Castle", 12], [104, "Harbour ", 18], [105, "Castle", 22], [106, "harbour", 9], [107, "Harbour", 40]]
W = (64, 100, 80)

S.lesson("why-dirty-data", "Why Dirty Data Gives Wrong Answers", "See how two small typing mistakes change the answer to a simple question.",
    learn("Count the Harbour trips", """
        This list has seven trips. Look at the stations yourself. How many trips started at Harbour?
        {T}
        **E1** counts them with COUNTIF, which counts the cells that match a word. Does Excel agree with you?
        Fix **B3** (it should be Harbour). Then click **B5** and type the word again. Watch E1.""",
        ["Dirty data"], sheet({**table(["Trip", "Station", "Minutes"], DIRTY), "D1": "Harbour", "E1": "=COUNTIF(B2:B8,\"Harbour\")"}, 5, 8, widths=(*W, 84, 60), open=["B2", "B3", "B4", "B5", "B6", "B7", "B8"], target=["B3", "B5"]),
        ("dirty-data-count", "A list with Harbour, Harbor, Harbour with a space at the end, and harbour. Excel counts 3, but the right answer is 5"),
        after="At first Excel says **3**. The right answer is **5**. One cell has a spelling mistake, and one has a space at the end that you cannot see. Capital letters are not a problem for COUNTIF.",
        cheat=[("=COUNTIF(B2:B8,\"Harbour\")", "Count the cells that match a word")]),
    quiz("Excel counted 3 trips and not 5. What did Excel do to warn you?", ["Nothing", "It showed an error code", "It coloured the cells red", "It fixed the words"], "A wrong total looks just like a right one. That is why you check the data first."),
    learn("Where do the mistakes come from?", """
        People type in a hurry. Different people use different words. Files are copied from one program to another.
        {T}
        In this section you will fix five common problems:
        - extra spaces and capital letters
        - different names for the same thing
        - rows that are there twice
        - empty cells
        - numbers and dates that are stored as text""",
        ["Data cleaning"], img=("five-problems", "Five boxes with an example each: spaces, different names, duplicates, gaps, and numbers stored as text"), remember=1),
    quiz("Which list is clean?", ["Bus, Car, Bus, Bike", "Bus, bus , Buss, Bike", "Bus, (empty), Bus, Bike", "Bus, Autobus, Bus, Bike"], "Each thing has one name, and there are no gaps or extra spaces."),
    task("Your turn: how many cats?", """
        A vet counts the cats in this list. **E1** should show **4**, but it does not.
        Find the two cells with a mistake and type **Cat** in them.""",
        sheet({**table(["Pet", "Animal"], [["Milo", "Cat"], ["Rex", "Dog"], ["Coco", "Cta"], ["Luna", "Cat"], ["Bella", "Dog"], ["Oscar", "Cat "]]), "D1": "Cats", "E1": "=COUNTIF(B2:B7,\"Cat\")"}, 5, 7, widths=(76, 84, 24, 60, 60), open=["B2", "B3", "B4", "B5", "B6", "B7"]),
        [val("E1", 4, "The count shows 4 cats"), txt("B3", "Dog", "Rex is still a dog")],
        ["B4: Cat", "B7: Cat"], "One cell has its letters in the wrong order. One has a space at the end: click it and look at the end of the formula bar."))

S.lesson("keep-the-original", "Keep the Original, and Write a Cleaning Log", "Work on a copy, and write down every change so that other people can check your work.",
    learn("Two sheets are better than one", """
        What if you delete the wrong row? What if somebody asks: \u201cWhy did you change this?\u201d
        {T}
        Before you clean, make a copy of the sheet. Call one **Raw** and one **Clean**. Never change Raw.""",
        ["Raw data"], img=("raw-and-clean-copy", "Two sheet tabs. Raw is locked and never changes. Clean is a copy that you work on. A cleaning log lists each change"), excel=COPY_BOX, cheat=[("Raw / Clean", "Keep one sheet that you never change")]),
    quiz("You removed 12 rows. Next week you see that 3 of them were real trips. What saves you?", ["The Raw sheet, because it still has them", "The Undo button", "The average, because it includes every trip", "A new chart"], "Undo does not help after you close the file. The raw data still has every row."),
    learn("Write it down", """
        {T}
        A good line in the log says **where**, **what** and **why**. Look at this example. Could you repeat the work with it?""",
        ["Cleaning log"], sheet(table(["Where", "What I changed", "Why"], [["B3", "Harbor to Harbour", "Spelling"], ["Row 9", "Deleted", "Trip 104 was there twice"], ["C6", "Left empty", "Nobody knows the minutes"]]), 3, 4, widths=(64, 150, 184)), remember=2),
    quiz("Which line is the most useful in a cleaning log?", ["B3: Harbor to Harbour, spelling", "I fixed a few spelling mistakes", "Column B was checked and tidied", "Cleaned all the data on Monday"], "It says where, what and why. Another person can check it."),
    task("Your turn: complete the log", """
        Compare the **Raw** list (column A) with the **Clean** list (column B). Two cells changed. Fill in the log:
        - **D2** and **D3**: the row numbers of the two changes, with the smaller number first
        - **E2** and **E3**: the reason. Type **Spelling** or **Space**.""",
        sheet({**table(["Raw", "Clean"], [["Park", "Park"], ["Markt", "Market"], ["Castle", "Castle"], ["Market", "Market"], ["Castle ", "Castle"]]), "D1": "Row", "E1": "Why"}, 5, 6, widths=(84, 84, 24, 60, 90), target=["D2", "D3", "E2", "E3"]),
        [val("D2", 3, "The first change is in the right row", False), txt("E2", "Spelling", "The reason for the first change is right"), val("D3", 6, "The second change is in the right row", False), txt("E3", "Space", "The reason for the second change is right")],
        ["D2: 3", "E2: Spelling", "D3: 6", "E3: Space"], "Market lost a letter in one row. The other mistake is hard to see: click each cell in column A and look at the end of the formula bar."))

S.lesson("trim-and-proper", "Spaces and Capitals: TRIM and PROPER", "Fix a whole column of untidy names with one formula.",
    learn("TRIM takes out the spaces", """
        You cannot see a space at the end of a word, but Excel can.
        {T}{T}
        Column B shows how many characters are in each cell. Type **=TRIM(A2)** in **C2** and fill it down to C4. Then look at column D.""",
        ["Extra space", "TRIM"], sheet({**table(["Station", "Length", "Clean", "Length"], [["Castle", "=LEN(A2)", "", "=LEN(C2)"], ["Castle ", "=LEN(A3)", "", "=LEN(C3)"], ["  Old  Market", "=LEN(A4)", "", "=LEN(C4)"]])}, 4, 4, widths=(120, 68, 108, 68), fill=True, target=["C2", "C3", "C4"]),
        ("trim-removes-spaces", "Red boxes show the extra spaces. Two spaces before Old and two between Old and Market become one space between the words"), TRIM_BOX,
        after="Now both cells with Castle have **6** characters. Old Market has 10, because TRIM keeps one space between the words.", cheat=[("=TRIM(A2)", "Take out extra spaces")]),
    predict("What does =TRIM(A1) give?", ["\"Sea View\"", "\"SeaView\"", "\"  Sea View\"", "\"Sea  View\""], "TRIM takes out the spaces at the start and the end, and leaves one space between the words.", sheet({"A1": "  Sea   View "}, 1, 1, head=0, widths=(130,))),
    learn("PROPER fixes the capitals", """
        {T}
        You can put one function inside the other. **=PROPER(TRIM(A2))** takes out the spaces first and then fixes the capitals.
        Type it in **B2** and fill it down.""",
        ["PROPER"], sheet(table(["Name", "Clean name"], [["ANA SILVA", ""], [" ben okoro", ""], ["mia  CHEN ", ""], ["tom mcKAY", ""]]), 2, 5, widths=(130, 130), fill=True, target=["B2", "B3", "B4", "B5"]),
        after="Three names are perfect. The last one is **Tom Mckay**, but he writes it McKay. Fix a name like this by hand.", cheat=[("=PROPER(TRIM(A2))", "Tidy spaces and capitals together")], remember=3),
    fill("Complete the formulas.", ["Take out extra spaces: =[[TRIM]](A2)", "Fix the capitals: =[[PROPER]](A2)"], ["CLEAN", "UPPER"], "TRIM works on spaces and PROPER works on capital letters."),
    task("Your turn: tidy the towns", """
        The towns in column A are untidy. In **B2 to B6**, show each town without extra spaces and with a capital letter at the start of each word. Use **one** formula and fill it down.""",
        sheet(table(["Town", "Clean town"], [["york", ""], [" LEEDS", ""], ["milton  keynes", ""], ["Bath ", ""], ["new york", ""]]), 2, 6, widths=(130, 130), fill=True, target=["B2", "B3", "B4", "B5", "B6"], adv=["dates"]),
        [values("B2:B6", [["York"], ["Leeds"], ["Milton Keynes"], ["Bath"], ["New York"]], "The five towns are tidy", True, True), fn("B2", "TRIM"), fn("B2", "PROPER")],
        [f"B{r}: =PROPER(TRIM(A{r}))" for r in range(2, 7)], "Type =PROPER(TRIM(A2)) in B2. Select B2:B6 and click Fill down."),
    quiz("Why do we put the clean names in a new column?", ["We can compare them with the old names", "Excel cannot change text that is in a cell already", "It makes the file smaller", "The old names are always wrong"], "When you see both, you find names that the formula got wrong. Delete the old column at the end, in your Clean sheet only."))

S.lesson("one-name-for-one-thing", "One Name for One Thing: Find and Replace", "Find the different names for the same thing, and change them all in one step.",
    learn("Look for strange names", """
        TRIM cannot fix a word that is spelled in a different way. First you must find it.
        A quick way: sort the column. The same words come together, and the strange ones are easy to see. A filter menu shows each different word once too.
        Click **B2** and then **A\u2192Z**.""",
        sheet=sheet(table(["Trip", "Station"], [[1, "Market"], [2, "Harbour"], [3, "Mkt"], [4, "Castle"], [5, "Harbor"], [6, "Market"], [7, "The Castle"], [8, "Harbour"]]), 2, 9, widths=(60, 110), sort=True),
        after="There are only three stations, but the list has six different names: Castle, Harbor, Harbour, Market, Mkt and The Castle.", cheat=[("Sort or filter the column", "See every different spelling")]),
    quiz("A column should hold only Yes or No. The filter menu shows: Y, Yes, yes , No, N. What does this tell you?", ["The same answers are written in different ways", "There are five kinds of answer, so you need five columns", "The filter is broken", "The data is clean"], "Y and yes with a space both mean Yes. N means No. Choose one name for each."),
    learn("Change them all together", """
        {T}
        1. Select **B2:B9** (or type it in the Name Box).
        2. Click **Replace**.
        3. Find **Mkt** and replace it with **Market**. Tick **Match entire cell contents**, so that only whole cells change.
        4. Do the same for **Harbor** and **The Castle**.""",
        ["Find and Replace"], sheet(table(["Trip", "Station"], [[1, "Market"], [2, "Harbour"], [3, "Mkt"], [4, "Castle"], [5, "Harbor"], [6, "Market"], [7, "The Castle"], [8, "Harbour"]]), 2, 9, widths=(60, 110), adv=["replace"]),
        ("match-entire-cell", "Replace N with No. Without Match entire cell contents, Nora becomes Noora. With it, only the cell that holds N changes"), REPLACE_BOX, remember=4),
    quiz("You replace N with No in a whole sheet, and you do not tick \u201cMatch entire cell contents\u201d. What can happen?", ["North becomes Noorth", "Nothing changes", "Only the cells with N change", "Excel deletes the cells"], "Without the tick, Excel changes every N that it finds, also inside longer words."),
    task("Your turn: three classes", """
        The school has only three classes: **7A**, **7B** and **7C**. Two of them are written in different ways here.
        Use Replace so that column B holds only 7A, 7B and 7C.""",
        sheet(table(["Pupil", "Class"], [["Ana", "7A"], ["Ben", "Class 7B"], ["Cai", "7C"], ["Dee", "7-A"], ["Eli", "7B"], ["Fay", "Class 7B"], ["Gus", "7-A"]]), 2, 8, widths=(76, 100), adv=["replace"]),
        [values("B2:B8", [["7A"], ["7B"], ["7C"], ["7A"], ["7B"], ["7B"], ["7A"]], "Every class has its right name", False, True)],
        ['Replace "Class 7B" with "7B" in B2:B8 (whole cell)', 'Replace "7-A" with "7A" in B2:B8 (whole cell)'], "Select B2:B8. Replace Class 7B with 7B, and 7-A with 7A."))

S.lesson("find-duplicates", "Find and Remove Duplicates", "Decide which rows are really the same record, and remove the copies.",
    learn("Is it the same trip?", """
        {T}{T}
        Look at this list. Which rows are the same trip?
        - Two rows say Castle, 12 minutes. Are they the same? No. They have different trip numbers.
        - Trip **104** is there twice, with the same facts. One of them is a copy.
        Click a cell in the table and then **Remove Duplicates**. Leave all the columns ticked.""",
        ["Duplicate", "ID"], sheet(table(["Trip", "Station", "Minutes"], [[101, "Harbour", 25], [102, "Castle", 12], [103, "Castle", 12], [104, "Park", 30], [105, "Market", 18], [104, "Park", 30]]), 3, 7, widths=W, adv=["dups"]),
        ("duplicate-or-not", "Two pairs of rows. Trip 104 twice is a duplicate. Trip 102 and trip 103 have the same station and minutes, but different numbers, so both are real"), DUP_BOX,
        after="Five trips are left. Excel keeps the first row and deletes the copy.", cheat=[("Data > Remove Duplicates", "Delete rows that are there twice")]),
    quiz("A shop adds up its orders. One order of $50 is in the list twice. What happens to the total?", ["It is $50 too high", "It is $50 too low", "It does not change", "It shows an error"], "The same money is counted two times."),
    learn("Which columns must be the same?", """
        A sports club has two members called Ana Silva. They are two different people. If you compare only the name, you lose one of them.
        Tick the columns that make a record special. An ID is the best. Without an ID, use several columns, such as name **and** birthday.""",
        img=("same-name-two-people", "Two members called Ana Silva with different birthdays. Compare only the name and one is deleted. Compare the name and the birthday and both stay"), remember=5),
    predict("You remove duplicates and tick only the Name column. How many people are left?", ["2", "3", "4", "1"], "There are only two different names, Ana and Ben. The second Ana is a different person, but she is deleted too.", sheet(table(["Name", "Town"], [["Ana", "York"], ["Ben", "Bath"], ["Ana", "Leeds"], ["Ben", "Bath"]]), 2, 5, widths=(76, 76))),
    task("Your turn: the double orders", """
        This list of orders was copied two times by mistake, so some rows are there twice. Remove the duplicates. Real orders that only look alike must stay.""",
        sheet(table(["Order", "Item", "Price"], [["A1", "Lamp", 20], ["A2", "Rug", 45], ["A3", "Lamp", 20], ["A2", "Rug", 45], ["A4", "Chair", 60], ["A1", "Lamp", 20]]), 3, 7, widths=(72, 80, 68), adv=["dups"]),
        [values("A2:C5", [["A1", "Lamp", 20], ["A2", "Rug", 45], ["A3", "Lamp", 20], ["A4", "Chair", 60]], "Four different orders are left"), txt("A6", "", "The copies are gone")],
        ["Remove duplicates A1:C7 by all"], "Click a cell in the table, then Remove Duplicates. Order A3 is also a lamp for 20, but it has its own number, so leave all the columns ticked."))

S.lesson("missing-values", "Missing Values: Empty Is Not Zero", "Learn what an empty cell means, and what happens to the average if you fill it with 0.",
    learn("We do not know", """
        The computer at Castle station stopped for an hour. For two trips, nobody knows the minutes.
        {T}
        The average in **B8** is **20**. Now type **0** in both empty cells. What happens?""",
        ["Missing value"], sheet({**table(["Trip", "Minutes"], [[1, 18], [2, ""], [3, 22], [4, 25], [5, ""], [6, 15]]), "A8": "Average", "B8": "=AVERAGE(B2:B7)"}, 2, 8, widths=(84, 84), open=[], target=["B3", "B6"]),
        ("empty-or-zero", "Two panels. With empty cells the average is 80 divided by 4, which is 20. With zeros it is 80 divided by 6, which is about 13"), BLANK_BOX,
        after="The average falls to about **13**. A trip of 0 minutes is not real. AVERAGE leaves out empty cells, but it counts a zero.", cheat=[("=COUNTBLANK(B2:B7)", "Count the empty cells")]),
    quiz("A pupil was ill and missed a test. What is the best thing to put in the cell?", ["Leave it empty", "0", "The class average", "50"], "A 0 says that the pupil took the test and got no marks. That is not true."),
    learn("Say what is missing", """
        You have three honest choices:
        - **Ask** somebody. Perhaps the fact is on paper.
        - **Leave it empty**, and say how many are missing.
        - **Leave out the row**, if you cannot use it at all. Write it in your log.
        Type **=COUNTBLANK(B2:B8)** in **E1**. Then type **=COUNT(B2:B8)** in **E2**.""",
        sheet=sheet({**table(["Day", "Visitors"], [["Mon", 40], ["Tue", 35], ["Wed", ""], ["Thu", 52], ["Fri", 61], ["Sat", ""], ["Sun", 87]]), "D1": "Missing", "D2": "Numbers"}, 5, 8, widths=(60, 80, 24, 84, 60), target=["E1", "E2"]),
        after="Now you can write: \u201cThe average is 55 visitors, from 5 of the 7 days.\u201d", remember=6),
    quiz("Which sentence is the most honest?", ["The average is 55, from 5 of 7 days", "The average is 55", "The average is about 39 with zeros", "There is no data"], "The reader can see how much data is behind the number and how much is missing."),
    task("Your turn: the rain gauge", """
        A school measures the rain every day. On two days, somebody typed **0** because nobody was there to look. These cells have the note **no reading** in column C.
        - Delete the wrong zeros, so that the cells are empty.
        - **F1**: count the missing values with COUNTBLANK.
        - **F2**: work out the average of the days that you know.""",
        sheet({**table(["Day", "Rain (mm)", "Note"], [["Mon", 6, ""], ["Tue", 0, "dry"], ["Wed", 0, "no reading"], ["Thu", 11, ""], ["Fri", 0, "no reading"], ["Sat", 4, ""], ["Sun", 9, ""]]), "E1": "Missing", "E2": "Average"}, 6, 8, widths=(56, 88, 92, 20, 76, 60), open=[f"B{r}" for r in range(2, 9)], target=["F1", "F2"]),
        [txt("B4", "", "Wednesday is empty"), txt("B6", "", "Friday is empty"), val("B3", 0, "Tuesday still shows 0, because it was a dry day", False), val("F1", 2), fn("F1", "COUNTBLANK"), val("F2", 6), fn("F2", "AVERAGE")],
        ["B4: ", "B6: ", "F1: =COUNTBLANK(B2:B8)", "F2: =AVERAGE(B2:B8)"], "Clear B4 and B6 with the Delete key. Keep the 0 on Tuesday: it is a real dry day."))

S.lesson("numbers-and-dates-as-text", "Numbers and Dates Stored as Text", "Find numbers that Excel cannot add, and dates that two countries read in different ways.",
    learn("A number that is a word", """
        These minutes came from another program. The total is much too small.
        {T}
        Look at the sides of the cells. **40** and **25 min** line up on the left, so they are text.
        1. Click **B3** and type **40**.
        2. Select **B2:B6** and click **Replace**. In the first box, type a space and then **min**. Leave the second box empty.""",
        ["Number stored as text"], sheet({**table(["Trip", "Minutes"], [[1, 12], [2, "'40"], [3, 18], [4, "25 min"], [5, 30]]), "A7": "Total", "B7": "=SUM(B2:B6)"}, 2, 7, widths=(76, 90), adv=["replace"], bold=["A7"]),
        ("text-left-number-right", "A column where 12, 18 and 30 line up on the right, and 40 and 25 min line up on the left. SUM gives 60. After cleaning, SUM gives 125"), TEXT_BOX,
        after="The total changes from **60** to **125**. Put the unit in the heading, not in the cells.", cheat=[("=VALUE(A2)", "Turn text such as \"40\" into a number")]),
    quiz("How can you see that a number is stored as text?", ["It lines up on the left of the cell", "It is red", "It is bold", "It has two decimal places and a grey colour"], "Excel puts text on the left and numbers on the right, unless somebody changed the alignment."),
    learn("Is it March or May?", """
        What day is **03/05/2026**?
        {T}
        In most of the world, the day comes first: 3 May. In the USA, the month comes first: March 5. If you open a file from another country, Excel can read the dates in the wrong way.
        - Look for a number over 12. **25/05/2026** can only be 25 May.
        - Write the month as a word in your reports: **3 May 2026**.""",
        ["Date format"], img=("day-first-month-first", "The date 03/05/2026 is 3 May when the day comes first and March 5 when the month comes first. Writing 3 May 2026 is clear for everyone"), remember=7),
    quiz("Which date is clear for readers in every country?", ["7 June 2026", "07/06/2026", "06/07/2026", "7.6.26"], "The month is a word, so nobody can mix up the day and the month."),
    task("Your turn: the bake sale", """
        The total in **B8** should be **71**, but it is too small.
        - Fix the prices that are stored as text. A price must be only a number.
        - Fix the date in **C5** so that it is a real date like the others: 12 June 2026.""",
        sheet({**table(["Cake", "Money", "Date"], [["Lemon", 14, "10/06/2026"], ["Apple", "'9", "10/06/2026"], ["Carrot", 21, "11/06/2026"], ["Plum", "12 dollars", "12th of June"], ["Berry", 15, "12/06/2026"]]), "A8": "Total", "B8": "=SUM(B2:B6)"}, 3, 8, widths=(76, 96, 116), open=[f"{c}{r}" for c in "BC" for r in range(2, 7)], bold=["A8"]),
        [val("B3", 9, "Apple is the number 9", False), val("B5", 12, "Plum is the number 12", False), val("B8", 71, "The total shows 71"), val("C5", 46185, "C5 is a real date, 12 June 2026", False)],
        ["B3: 9", "B5: 12", "C5: 12/06/2026"], "Type 9 in B3 and 12 in B5. Type 12/06/2026 in C5: on this page, the day comes first."))

SIGN = [["ana silva", "York", "14", "S1"], ["Ben Okoro ", "Bath", "15", "S2"], ["MIA CHEN", "york city", "13", "S3"], ["Tom Reed", "Bath", "", "S4"], ["Ben Okoro ", "Bath", "15", "S2"], [" eva lopez", "York", "16", "S5"], ["Raj Patel", "york city", "'17", "S6"], ["Ana Silva", "Leeds", "15", "S7"]]
PW = (110, 90, 56, 52, 120)
S.lesson("the-messy-sign-up-list", "Quiz and Project: The Messy Sign-up List", "Check the section with a quiz, then clean a sign-up list for a summer camp.",
    learn("Section 2 in a nutshell", """
        - Keep the **raw data**, and write a **cleaning log**.
        - **TRIM** takes out spaces, and **PROPER** fixes capitals.
        - **Find and Replace** gives one thing one name.
        - **Remove Duplicates** deletes the copies. Look at the ID first.
        - An **empty cell** is not zero.
        - Numbers on the left side of a cell are **text**."""),
    quiz("What do you do first with a new file?", ["Make a copy and keep the original", "Remove the duplicates", "Draw a chart", "Fill in the empty cells with the average"], "You need the original to check your work and to fix a wrong step."),
    quiz("COUNTIF finds 7 rows for Leeds, but you can see 8. What is the most likely reason?", ["One cell has a space at the end", "COUNTIF cannot count more than seven rows", "Leeds has a capital letter", "The list is not sorted"], "A space at the end is hard to see. TRIM takes it out."),
    quiz("Two rows have the same name, but different IDs. What do you do?", ["Keep both", "Delete the second one", "Delete both", "Give them the same ID"], "Different IDs mean two different records. Two people can have the same name."),
    quiz("An average with empty cells and an average with zeros are the same.", ["False", "True"], "AVERAGE leaves out empty cells, but it counts zeros. The zeros pull the average down."),
    task("Project, part 1: tidy the names", """
        **Summer camp.** Eight rows of a sign-up list came from three different phones. The camp leader asks: how many children come from each town, and how old are they on average?
        In **E2 to E9**, show each name without extra spaces and with the right capitals. Use one formula and fill it down.""",
        sheet(table(["Name", "Town", "Age", "ID", "Clean name"], [r + [""] for r in SIGN]), 5, 9, widths=PW, fill=True, target=[f"E{r}" for r in range(2, 10)], adv=["dates"]),
        [values("E2:E9", [["Ana Silva"], ["Ben Okoro"], ["Mia Chen"], ["Tom Reed"], ["Ben Okoro"], ["Eva Lopez"], ["Raj Patel"], ["Ana Silva"]], "The eight names are tidy", True, True)],
        [f"E{r}: =PROPER(TRIM(A{r}))" for r in range(2, 10)], "Type =PROPER(TRIM(A2)) in E2. Select E2:E9 and click Fill down.", True),
    task("Project, part 2: towns and copies", """
        The clean names are in column A now.
        - The town **York** is also written as **york city**. Give it one name: **York**.
        - One child is in the list twice. Remove the copy. Be careful: there are two different children called Ana Silva.""",
        sheet(table(["Name", "Town", "Age", "ID"], [["Ana Silva", "York", "14", "S1"], ["Ben Okoro", "Bath", "15", "S2"], ["Mia Chen", "york city", "13", "S3"], ["Tom Reed", "Bath", "", "S4"], ["Ben Okoro", "Bath", "15", "S2"], ["Eva Lopez", "York", "16", "S5"], ["Raj Patel", "york city", "'17", "S6"], ["Ana Silva", "Leeds", "15", "S7"]]), 4, 9, widths=PW[:4], adv=["replace", "dups"]),
        [values("B2:B8", [["York"], ["Bath"], ["York"], ["Bath"], ["York"], ["York"], ["Leeds"]], "Every town has one name", False, True), values("D2:D8", [["S1"], ["S2"], ["S3"], ["S4"], ["S5"], ["S6"], ["S7"]], "Seven different children are left"), txt("A9", "", "The copy of Ben is gone")],
        ['Replace "york city" with "York" in B2:B9 (whole cell)', "Remove duplicates A1:D9 by all"], "Select B2:B9 and use Replace. Then click a cell in the table and use Remove Duplicates with all the columns ticked.", True),
    task("Project, part 3: answer the camp leader", """
        One age is stored as text, and one age is missing. The camp leader does not know it.
        - Fix the age that is text.
        - **G1**: how many children come from York? Use COUNTIF.
        - **G2**: how many ages are missing?
        - **G3**: the average age of the children whose age you know""",
        sheet({**table(["Name", "Town", "Age", "ID"], [["Ana Silva", "York", "14", "S1"], ["Ben Okoro", "Bath", "15", "S2"], ["Mia Chen", "York", "13", "S3"], ["Tom Reed", "Bath", "", "S4"], ["Eva Lopez", "York", "16", "S5"], ["Raj Patel", "York", "'17", "S6"], ["Ana Silva", "Leeds", "15", "S7"]]), "F1": "York", "F2": "Missing", "F3": "Average age"}, 7, 8, widths=(100, 68, 52, 48, 20, 100, 60), open=["C7", "C5"], target=["G1", "G2", "G3"]),
        [val("C7", 17, "Raj's age is a number", False), txt("C5", "", "Tom's age is still empty"), val("G1", 4), fn("G1", "COUNTIF"), val("G2", 1), val("G3", 15), fn("G3", "AVERAGE")],
        ["C7: 17", "G1: =COUNTIF(B2:B8,\"York\")", "G2: =COUNTBLANK(C2:C8)", "G3: =AVERAGE(C2:C8)"], "Type 17 in C7. Do not guess Tom's age. =COUNTIF(B2:B8,\"York\") counts the York rows.", True),
    learn("Now try it in Excel", """
        The practice file has a longer sign-up list, with 60 rows and all the problems from this section.
        1. Download it and open it. Copy the **Raw** sheet and call the copy **Clean**.
        2. Clean the copy, and fill in the **Log** sheet.
        3. Compare your answers with the model answer.""", practice=True,
        after="A sentence for the camp leader: \u201cSeven children signed up. Four come from York. The average age is 15, from six of the seven children.\u201d"))

ZOO = [["Otter", "Lake", 6], ["Fox", "Forest", 4], ["otter", "Lake", 5], ["Deer", "Forrest", 7]]
S.concept("why-dirty-data", "Dirty data", "Small mistakes change your answers, and Excel does not warn you.", ["Count each different spelling.", "Compare the count with what you can see.", "Fix the cell, then look at the total again."],
    ("Animals in the forest", "**E1** should be 2. Fix the wrong word in column B.", sheet({**table(["Animal", "Zone", "Meals"], ZOO), "D1": "Forest", "E1": "=COUNTIF(B2:B5,\"Forest\")"}, 5, 5, widths=(76, 80, 68, 76, 52), open=["B2", "B3", "B4", "B5"]), ["Deer has Forrest with two r's.", "After you fix it, COUNTIF finds 2."]),
    [("Trusting a total because there is no error", "Dirty data gives a wrong number, not an error.", "Check the words first"), ("Fixing only the first mistake", "There can be more than one.", "Check every different spelling")],
    [("Easy", "The lake", "Two animals live at the **Lake**, but **E1** shows 1. Fix the cell with the space.", sheet({**table(["Animal", "Zone"], [["Otter", "Lake"], ["Fox", "Forest"], ["Duck", "Lake "]]), "D1": "Lake", "E1": "=COUNTIF(B2:B4,\"Lake\")"}, 5, 4, widths=(76, 80, 24, 60, 52), open=["B2", "B3", "B4"]), ["B4: Lake"], "B4 had a space at the end. Now E1 shows 2.")])
S.concept("keep-the-original", "Raw data and the cleaning log", "Keep the first version, and write down what you change.", ["Copy the sheet.", "Name the two sheets Raw and Clean.", "Change only Clean.", "Write where, what and why in the log."],
    ("A short log", "Each line tells another person exactly what you did.", sheet(table(["Where", "What", "Why"], [["B5", "Forrest to Forest", "Spelling"], ["A4", "otter to Otter", "Capital letter"]]), 3, 3, widths=(64, 150, 120)), ["The log has one line for each change.", "Anyone can check it against the raw data."]),
    [("Cleaning the only copy", "You cannot go back.", "Make a copy first"), ("\u201cFixed the list\u201d in the log", "Nobody can check it.", "\u201cB5: Forrest to Forest, spelling\u201d")],
    [("Easy", "Fill in the log", "Column B is the clean version of column A. In **D2**, type the row number of the change.", sheet({**table(["Raw", "Clean"], [["Lake", "Lake"], ["Forest", "Forest"], ["Lak", "Lake"]]), "D1": "Row"}, 4, 4, widths=(80, 80, 24, 60), target=["D2"]), ["D2: 4"], "Lak in row 4 changed to Lake.")])
S.concept("trim-and-proper", "TRIM and PROPER", "Use formulas to tidy a whole column in one go.", ["Make a new column beside the old one.", "Type =PROPER(TRIM(A2)) in the first row.", "Fill it down.", "Read the result and fix special names by hand."],
    ("Tidy the zoo", "Type **=PROPER(TRIM(A2))** in B2 and fill it down.", sheet(table(["Animal", "Clean"], [[" red panda", ""], ["SEA  LION", ""], ["owl ", ""]]), 2, 4, widths=(110, 110), fill=True, target=["B2", "B3", "B4"]), ["The names become Red Panda, Sea Lion and Owl."]),
    [("=TRIM(A2) for ANA", "TRIM does not change capitals.", "=PROPER(TRIM(A2))"), ("=PROPER(\"john's\")", "It gives John'S, with a big S.", "Fix words with ' by hand")],
    [("Medium", "The guest list", "Show the tidy names in **B2 to B4**.", sheet(table(["Name", "Clean name"], [["LEO BANKS", ""], [" zoe  hart", ""], ["max ray ", ""]]), 2, 4, widths=(110, 110), fill=True, target=["B2", "B3", "B4"]), ["B2: =PROPER(TRIM(A2))", "B3: =PROPER(TRIM(A3))", "B4: =PROPER(TRIM(A4))"], "The names are Leo Banks, Zoe Hart and Max Ray.")])
S.concept("one-name-for-one-thing", "Find and Replace", "Give each thing one name in the whole column.", ["Sort the column or open the filter menu to see each spelling.", "Choose the right name.", "Select the column.", "Replace each wrong name with the right one.", "Check the filter menu again."],
    ("Transport to school", "Replace **Bicycle** with **Bike**.", sheet(table(["Pupil", "Travel"], [["Ana", "Bike"], ["Ben", "Bus"], ["Cai", "Bicycle"], ["Dee", "Bus"]]), 2, 5, widths=(76, 90), adv=["replace"]), ["Now there are only two kinds: Bike and Bus."]),
    [("Replacing in the whole sheet", "It can change cells that were right.", "Select the column first"), ("Replacing N with No", "It changes every n in longer words.", "Tick Match entire cell contents")],
    [("Easy", "Yes or no", "Column B should hold only **Yes** and **No**. Replace **Y** with Yes.", sheet(table(["Guest", "Coming"], [["Ana", "Yes"], ["Yusuf", "Y"], ["Cai", "No"], ["Dee", "Y"]]), 2, 5, widths=(76, 80), adv=["replace"]), ["B3: Yes", "B5: Yes"], "Tick Match entire cell contents. Then the Y in Yes and in Yusuf does not change.")])
S.concept("find-duplicates", "Duplicates", "Remove copies of the same record, but keep records that only look alike.", ["Look for an ID column.", "Click a cell in the table.", "Choose Data > Remove Duplicates.", "Tick the columns that must be the same.", "Write in the log how many rows you removed."],
    ("Library loans", "Remove the copy. Loan 2 and loan 3 are different, so both must stay.", sheet(table(["Loan", "Book"], [[1, "Atlas"], [2, "Comic"], [3, "Comic"], [1, "Atlas"]]), 2, 5, widths=(68, 84), adv=["dups"]), ["Three loans are left."]),
    [("Ticking only Name", "Different people with the same name are deleted.", "Tick the ID, or several columns"), ("Deleting every row that looks alike", "Two people can buy the same thing.", "Compare the ID")],
    [("Medium", "Tickets", "One ticket is in the list twice. Remove the copy.", sheet(table(["Ticket", "Seat"], [["T1", "A4"], ["T2", "A5"], ["T3", "B1"], ["T2", "A5"]]), 2, 5, widths=(76, 68), adv=["dups"]), ["A5: ", "B5: "], "Ticket T2 was there twice. The first one stays.")])
S.concept("missing-values", "Missing values", "An empty cell means that you do not know.", ["Count the empty cells with COUNTBLANK.", "Try to find the real value.", "If you cannot, leave the cell empty.", "Say how many values are missing."],
    ("Shoe sizes", "Type **0** in the empty cell and look at the average. Then clear it again.", sheet({**table(["Name", "Size"], [["Ana", 38], ["Ben", ""], ["Cai", 42], ["Dee", 40]]), "A6": "Average", "B6": "=AVERAGE(B2:B5)"}, 2, 6, widths=(84, 72), target=["B3"]), ["The average is 40 without the zero.", "It is 30 with the zero. Nobody has a shoe size of 0."]),
    [("0 for \u201cI do not know\u201d", "It pulls the average down.", "Leave the cell empty"), ("Filling a gap with a guess", "The reader thinks it is a fact.", "Say that it is missing")],
    [("Easy", "Count the gaps", "Count the empty cells in B2 to B6. Put the formula in **B7**.", sheet({**table(["Day", "Sales"], [["Mon", 5], ["Tue", ""], ["Wed", 8], ["Thu", ""], ["Fri", 9]]), "A7": "Missing"}, 2, 7, widths=(84, 72), target=["B7"]), ["B7: =COUNTBLANK(B2:B6)"], "Two days are missing.")])
S.concept("numbers-and-dates-as-text", "Numbers and dates stored as text", "Excel can only calculate with real numbers and real dates.", ["Look for numbers on the left side of a cell.", "Take the units out of the cells.", "Type the number again, or use Convert to Number.", "Check that dates have the same order of day and month."],
    ("The market stall", "Fix **B3** and watch the total.", sheet({**table(["Fruit", "Kilos"], [["Apples", 12], ["Pears", "8 kg"], ["Plums", 5]]), "A5": "Total", "B5": "=SUM(B2:B4)"}, 2, 5, widths=(84, 76), open=["B2", "B3", "B4"]), ["With 8 kg the total is 17.", "With 8 the total is 25."]),
    [("25 min in a cell", "It is text, so SUM leaves it out.", "25, with Minutes in the heading"), ("03/05/2026 in a report for the USA", "The reader may think of March 5.", "3 May 2026")],
    [("Easy", "Two wrong numbers", "The total should be **30**. Fix the two numbers that are text.", sheet({**table(["Day", "Eggs"], [["Mon", "'7"], ["Tue", 9], ["Wed", "6 eggs"], ["Thu", 8]]), "A6": "Total", "B6": "=SUM(B2:B5)"}, 2, 6, widths=(84, 76), open=["B2", "B3", "B4", "B5"]), ["B2: 7", "B4: 6"], "Type 7 in B2 and 6 in B4. 7 + 9 + 6 + 8 = 30.")])

if __name__ == "__main__":
    S.write("Notes for Data Analysis Basic Section 2: dirty data, cleaning logs, TRIM and PROPER, Find and Replace, duplicates, missing values and numbers stored as text.")
