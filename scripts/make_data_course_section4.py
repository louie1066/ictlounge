"""Data Analysis Basic, Section 4 Join and Group Data: section-4.json and notes-4.json. Run: python3 scripts/make_data_course_section4.py
Pictures: scripts/make_data_course_pics.py 4. Practice files: scripts/make_data_course_practice.py 4.
Checked against Microsoft's pages (26 Dec 2026): XLOOKUP (exact match is the default; the fourth part is the text to show when nothing matches; Excel 2021 and later, and Microsoft 365). The TEXT codes come from general knowledge."""
from data_course_lib import *  # noqa: F403

T = {
    "Lookup table": ("A short table that describes each thing once.", "Station, Area, Bikes"),
    "Key": ("The column that two tables share, so that you can match their rows.", "Station"),
    "XLOOKUP": ("Finds a value in one column and gives you the value beside it from another column.", "=XLOOKUP(A2,F2:F5,G2:G5)", "XLOOKUP"),
    "#N/A": ("The error code for \u201cnot found\u201d. The value is not in the lookup table.", "Harbor is not in the list"),
    "If not found": ("The fourth part of XLOOKUP: the text to show when nothing matches.", "=XLOOKUP(A2,F2:F5,G2:G5,\"Not found\")", "\"Not found\""),
    "Grouping": ("Putting values into a few groups, so that you can compare them.", "Short, Medium, Long"),
    "Boundary": ("The value where one group ends and the next one starts.", "30 minutes: Long starts here", "30"),
    "TEXT": ("Shows a number or a date as text, in the way that you choose.", "=TEXT(A2,\"dddd\") gives Saturday", "TEXT"),
}
REM = {
    1: ["Keep each fact in one place. The number of bikes belongs in the station table, not in every trip.", "The key must be written in the same way in both tables."],
    2: ["XLOOKUP needs three parts: what to find, where to find it, and what to give back.", "Lock both ranges with $ before you fill the formula down."],
    3: ["#N/A is a message, not a disaster. It shows you a value that does not match.", "Count the rows that did not match, and say how many there are."],
    4: ["Choose the boundaries before you look at the answer, and write them down.", "Check what happens exactly on the boundary."],
    5: ["ddd gives Sat and dddd gives Saturday. mmm gives Jun and mmmm gives June.", "Days and months are groups too. Use them to look for patterns."],
}
X_BOX = {"path": "Formulas > Function Library > Lookup & Reference > XLOOKUP", "note": "XLOOKUP is in Microsoft 365 and in Excel 2021 and later. Older versions have VLOOKUP. <strong>Google Sheets:</strong> XLOOKUP works in the same way."}
T_BOX = {"path": "Formulas > Function Library > Text > TEXT", "note": "The code depends on the language of your computer. In English it is d, m and y. <strong>Google Sheets:</strong> the same codes work."}
LK = {"F1": "Station", "G1": "Bikes", "F2": "Harbour", "G2": 40, "F3": "Castle", "G3": 20, "F4": "Market", "G4": 25, "F5": "Park", "G5": 12}
KW = (80, 64, 76, 20, 20, 80, 60)

S = Section(4, "Join and Group Data", "", T, REM)
S.lesson("two-tables-one-key", "Two Tables, One Key", "See why facts live in different tables, and find the column that joins them.",
    learn("The facts are in two places", """
        **Question:** do stations with more bikes have more trips?
        The list on the left has the trips. The number of bikes is not there! It is in a second table.
        {T}{T}
        Try it with your eyes first. How many bikes does the station of the first trip have?""",
        ["Lookup table", "Key"], sheet({**table(["Station", "Trips"], [["Market", 31], ["Harbour", 52], ["Park", 18], ["Castle", 22], ["Harbour", 48]]), **LK}, 7, 6, widths=KW),
        ("two-tables-one-key", "A trips table and a stations table. A line joins the Station column of both. Station is the key"),
        after="The first trip row is **Market**. In the second table, Market has **25** bikes. You used the station to go from one table to the other.", cheat=[("Key", "The column that two tables share")]),
    quiz("Table 1 has Order, Customer number and Price. Table 2 has Customer number, Name and Town. What is the key?", ["Customer number", "Price", "Town", "Order"], "It is the only column that is in both tables."),
    learn("Why not put everything in one table?", """
        You could type the number of bikes beside every trip. Then you would type **40** thousands of times. When Harbour gets five new bikes, you would change thousands of cells.
        With two tables, you change **one** cell.""",
        img=("one-fact-one-place", "One big table repeats 40 bikes in every Harbour row. With two tables, the 40 is there only once"), remember=1),
    quiz("The trips table says \u201cHarbour\u201d and the stations table says \u201cHarbour St\u201d. What happens when you join them?", ["Those rows do not match", "Excel joins them anyway", "Excel fixes the name", "The trips are deleted"], "The key must be the same in both tables. That is why you clean the data first."),
    task("Your turn: join by hand", """
        The prices are in the table on the right. Use the key **Item** to fill in column C yourself. In the next lesson, Excel will do it for you.""",
        sheet({**table(["Item", "Sold", "Price"], [["Pen", 14, ""], ["Ruler", 6, ""], ["Pen", 9, ""], ["Glue", 5, ""]]), "E1": "Item", "F1": "Price", "E2": "Glue", "F2": 3, "E3": "Pen", "F3": 1, "E4": "Ruler", "F4": 2}, 6, 5, widths=(72, 60, 64, 20, 72, 60), target=["C2", "C3", "C4", "C5"]),
        [val("C2", 1, "The first pen costs 1", False), val("C3", 2, "The ruler costs 2", False), val("C4", 1, "The second pen costs 1", False), val("C5", 3, "The glue costs 3", False)], ["C2: 1", "C3: 2", "C4: 1", "C5: 3"], "Find the item in column E and read the price beside it."))

S.lesson("bring-data-in-with-xlookup", "Bring Data In with XLOOKUP", "Use one formula to bring a fact from a second table into every row.",
    learn("Find it, then give me the value beside it", """
        {T}
        Type this in **C2** and fill it down to C6:
        **=XLOOKUP(A2,$F$2:$F$5,$G$2:$G$5)**
        Read it like this: find the station in A2, look in the Station column, and give me the number from the Bikes column.""",
        ["XLOOKUP"], sheet({**table(["Station", "Trips", "Bikes"], [["Market", 31], ["Harbour", 52], ["Park", 18], ["Castle", 22], ["Harbour", 48]]), **LK}, 7, 6, widths=KW, fill=True, target=[f"C{r}" for r in range(2, 7)]),
        ("xlookup-three-parts", "The formula XLOOKUP split into three parts: find A2, look in the Station column F2 to F5, and give back the value from the Bikes column G2 to G5"), X_BOX,
        after="Every row has its number of bikes now: 25, 40, 12, 20 and 40.", cheat=[("=XLOOKUP(A2,$F$2:$F$5,$G$2:$G$5)", "Find A2 in F and give the value from G")]),
    fill("Complete the formula. Find the item in A2, look in column E, and give the price from column F.", ["=XLOOKUP([[A2]],[[$E$2:$E$9]],[[$F$2:$F$9]])"], ["$A$2:$F$9", "F2"], "First what to find, then where to find it, then what to give back."),
    predict("What does =XLOOKUP(\"Rug\",A2:A4,B2:B4) show?", ["45", "20", "Rug", "3"], "Rug is in A3. The value beside it in column B is 45.", sheet(table(["Item", "Price"], [["Lamp", 20], ["Rug", 45], ["Chair", 60]]), 2, 4)),
    learn("Then calculate with it", """
        A lookup is only the first step. Now you can work with both tables together.
        Column **C** has the bikes. Type **=B2/C2** in **D2** and fill it down. Which row has the most trips per bike?""",
        sheet=sheet({**table(["Station", "Trips", "Bikes", "Per bike"], [[s, n, f"=XLOOKUP(A{r},$F$2:$F$5,$G$2:$G$5)"] for r, (s, n) in enumerate([["Market", 31], ["Harbour", 52], ["Park", 18], ["Castle", 22], ["Harbour", 48]], 2)]), **LK}, 7, 6, widths=(80, 60, 60, 76, 20, 80, 60), fill=True, target=[f"D{r}" for r in range(2, 7)]),
        after="Park has **1.5** trips per bike, the highest number. You could not see that in the trips table alone.", remember=2),
    task("Your turn: the snack bar", """
        The snack bar has a list of sales and a list of prices.
        - **C2 to C6**: bring in the price with XLOOKUP.
        - **D2 to D6**: work out the money: sold times price.
        - **D7**: the total money""",
        sheet({**table(["Snack", "Sold", "Price", "Money"], [["Nuts", 12], ["Apple", 20], ["Crisps", 15], ["Apple", 8], ["Nuts", 5]]), "C7": "Total", "F1": "Snack", "G1": "Price", "F2": "Apple", "G2": 1, "F3": "Crisps", "G3": 2, "F4": "Nuts", "G4": 3}, 7, 7, widths=(72, 56, 64, 72, 20, 72, 60), fill=True, bold=["C7"], target=[f"{c}{r}" for c in "CD" for r in range(2, 7)] + ["D7"]),
        [val("C2", 3), fn("C2", "XLOOKUP"), val("C4", 2), val("C6", 3), fn("C6", "XLOOKUP"), val("D3", 20), val("D7", 109, "The total money is 109")],
        [f"C{r}: =XLOOKUP(A{r},$F$2:$F$4,$G$2:$G$4)" for r in range(2, 7)] + [f"D{r}: =B{r}*C{r}" for r in range(2, 7)] + ["D7: =SUM(D2:D6)"], "C2: =XLOOKUP(A2,$F$2:$F$4,$G$2:$G$4). D2: =B2*C2. Fill both down, then add up D2:D6."))

BAD = [["Market", 31], ["Harbor", 52], ["Park", 18], ["Tower", 9]]
S.lesson("when-nothing-matches", "When Nothing Matches", "Read the #N/A code, show a clear message, and find out why a row has no match.",
    learn("What does #N/A mean?", """
        {T}
        Two rows here have no match. Look at the names. One is a spelling mistake. The other is a station that nobody added to the table yet.
        Click **A3** and type **Harbour**. What happens?""",
        ["#N/A"], sheet({**table(["Station", "Trips", "Bikes"], [[s, n, f"=XLOOKUP(A{r},$F$2:$F$5,$G$2:$G$5)"] for r, (s, n) in enumerate(BAD, 2)]), **LK}, 7, 5, widths=KW, open=["A2", "A3", "A4", "A5"], target=["A3"]),
        ("two-reasons-for-na", "Two reasons for #N/A. Reason 1: Harbor is spelled wrong, so fix the word. Reason 2: Tower is not in the table, so add a row to the table"),
        after="Harbour gets its 40 bikes. Tower still shows #N/A, because it is not in the table.", cheat=[("#N/A", "The value is not in the lookup table")]),
    quiz("A SUM adds a column that has one #N/A in it. What does the SUM show?", ["#N/A", "0", "The sum of the other cells", "An empty cell"], "One error in the range makes the whole SUM an error."),
    learn("Show a clear message", """
        {T}
        Add a fourth part to the formula. Change **C2** to **=XLOOKUP(A2,$F$2:$F$5,$G$2:$G$5,"Not found")** and fill it down.""",
        ["If not found"], sheet({**table(["Station", "Trips", "Bikes"], [[s, n, f"=XLOOKUP(A{r},$F$2:$F$5,$G$2:$G$5)"] for r, (s, n) in enumerate(BAD, 2)]), **LK, "A7": "No match", "C7": "=COUNTIF(C2:C5,\"Not found\")"}, 7, 7, widths=KW, fill=True, open=["C2", "C3", "C4", "C5"], target=["C2", "C3", "C4", "C5"], bold=["A7"]),
        after="Two rows say Not found, and **C7** counts them. Now everybody can see the problem. Do not write 0 there: a station with 0 bikes is something different.", excel=X_BOX, remember=3),
    quiz("Your join has 200 rows. 3 rows say \u201cNot found\u201d. What do you do?", ["Look at the 3 keys and find out why", "Delete the whole table", "Write 0 in the 3 rows so that the SUM works", "Ignore them and say nothing"], "Perhaps they are spelling mistakes that you can fix. If not, say that 3 rows have no match."),
    task("Your turn: the zoo's food", """
        The keeper wants to know the food for each animal.
        - **C2 to C6**: use XLOOKUP to bring in the food. If the animal is not in the table, show **Ask**.
        - Fix the animal that has a spelling mistake in column A.""",
        sheet({**table(["Animal", "Zone", "Food"], [["Otter", "Lake"], ["Fox", "Forest"], ["Dear", "Forest"], ["Owl", "Forest"], ["Llama", "Farm"]]), "E1": "Animal", "F1": "Food", "E2": "Deer", "F2": "Hay", "E3": "Fox", "F3": "Meat", "E4": "Otter", "F4": "Fish", "E5": "Owl", "F5": "Mice"}, 6, 6, widths=(76, 72, 76, 20, 76, 68), fill=True, open=[f"A{r}" for r in range(2, 7)], target=[f"C{r}" for r in range(2, 7)]),
        [txt("A4", "Deer", "The spelling mistake is fixed"), val("C2", "Fish", "The otter eats fish"), val("C4", "Hay", "The deer eats hay"), val("C6", "Ask", "The llama says Ask"), fn("C6", "XLOOKUP")],
        ["A4: Deer"] + [f"C{r}: =XLOOKUP(A{r},$E$2:$E$5,$F$2:$F$5,\"Ask\")" for r in range(2, 7)], "A dear is not an animal! The fourth part of XLOOKUP is \"Ask\", with quotes."))

LEN = [["Ana", 8], ["Ben", 42], ["Cai", 19], ["Dee", 30], ["Eli", 12], ["Fay", 65], ["Gus", 27], ["Hal", 9]]
S.lesson("make-groups-with-if", "Make Groups with IF", "Turn a column of numbers into a few clear groups, and count each group.",
    learn("Two groups", """
        **Question:** how many people take a long ride?
        First you must decide: what is long? Let us say **30 minutes or more**.
        {T}
        Type **=IF(B2>=30,"Long","Short")** in **C2** and fill it down. Then look at **F1** and **F2**.""",
        ["Grouping"], sheet({**table(["Rider", "Minutes", "Group"], LEN), "E1": "Long", "F1": "=COUNTIF(C2:C9,\"Long\")", "E2": "Short", "F2": "=COUNTIF(C2:C9,\"Short\")"}, 6, 9, widths=(68, 72, 72, 20, 64, 52), fill=True, target=[f"C{r}" for r in range(2, 10)]),
        after="Three people had a long ride and five had a short one. Dee's 30 minutes is in the long group, because the test says 30 **or more**.", cheat=[("=IF(B2>=30,\"Long\",\"Short\")", "Put each row into one of two groups")]),
    learn("Three groups", """
        Put a second IF inside the first one. Excel stops at the first test that is true.
        {T}
        Type this in **C2** and fill it down:
        **=IF(B2&lt;15,"Short",IF(B2&lt;30,"Medium","Long"))**""",
        ["Boundary"], sheet({**table(["Rider", "Minutes", "Group"], LEN)}, 3, 9, widths=(68, 72, 80), fill=True, target=[f"C{r}" for r in range(2, 10)]),
        ("groups-on-a-line", "A line from 0 to 60 minutes with boundaries at 15 and 30. Under 15 is Short, from 15 to under 30 is Medium, and 30 or more is Long"),
        after="You have 3 short, 2 medium and 3 long rides.", cheat=[("=IF(B2<15,\"Short\",IF(B2<30,\"Medium\",\"Long\"))", "Three groups with two tests")], remember=4),
    predict("What does =IF(A1<15,\"Short\",IF(A1<30,\"Medium\",\"Long\")) show?", ["Medium", "Short", "Long", "15"], "15 is not less than 15, so the first test is false. 15 is less than 30, so the answer is Medium.", sheet({"A1": 15}, 1, 1, head=0)),
    quiz("A report puts people into the groups 0-18, 18-65 and 65-100. What is wrong?", ["Somebody who is 18 fits in two groups", "There are too few groups for so many people", "The groups are not in order", "Nothing is wrong"], "Each value must fit in one group only. Better: under 18, 18 to 64, and 65 or over."),
    task("Your turn: hot or cold?", """
        Put each day into a group in column C. Use one formula and fill it down.
        - under **10** degrees: **Cold**
        - from 10 to under **20**: **Mild**
        - **20** or more: **Warm**""",
        sheet(table(["Day", "Degrees", "Group"], [["Mon", 10], ["Tue", 4], ["Wed", 16], ["Thu", 20], ["Fri", 23], ["Sat", 9]]), 3, 7, widths=(64, 80, 80), fill=True, target=[f"C{r}" for r in range(2, 8)]),
        [val("C2", "Mild", "10 degrees is Mild"), val("C3", "Cold", "4 degrees is Cold"), val("C4", "Mild", "16 degrees is Mild"), val("C5", "Warm", "20 degrees is Warm"), val("C6", "Warm", "23 degrees is Warm"), val("C7", "Cold", "9 degrees is Cold"), fn("C2", "IF")],
        [f"C{r}: =IF(B{r}<10,\"Cold\",IF(B{r}<20,\"Mild\",\"Warm\"))" for r in range(2, 8)], "=IF(B2<10,\"Cold\",IF(B2<20,\"Mild\",\"Warm\"))"))

DT = [["01/06/2026", 118], ["05/06/2026", 131], ["06/06/2026", 204], ["07/06/2026", 188], ["10/06/2026", 109], ["13/06/2026", 215], ["14/06/2026", 197]]
S.lesson("weekday-and-month", "Weekday and Month from a Date", "Take the day of the week and the month out of a date, and find a pattern that the dates hide.",
    learn("Which day was it?", """
        Here are the trips of seven days. Some days are much busier. Why? The dates do not tell you.
        {T}
        Type **=TEXT(A2,"dddd")** in **C2** and fill it down.""",
        ["TEXT"], sheet(table(["Date", "Trips", "Day"], DT), 3, 8, widths=(100, 64, 100), fill=True, target=[f"C{r}" for r in range(2, 9)]),
        ("date-to-weekday-and-month", "The date 06/06/2026 goes into TEXT. With dddd it gives Saturday, with ddd Sat, and with mmmm June"), T_BOX,
        after="Now you see it: all the busy days are **Saturdays and Sundays**.", cheat=[("=TEXT(A2,\"dddd\")", "The day of the week, such as Saturday"), ("=TEXT(A2,\"mmmm\")", "The month, such as June")]),
    quiz("Which formula gives Jun for a date in June?", ["=TEXT(A2,\"mmm\")", "=TEXT(A2,\"m\")", "=TEXT(A2,\"ddd\")", "=TEXT(A2,mmm)"], "Three m's give the short name of the month. The code needs quotes."),
    learn("Weekend or weekday?", """
        You can use the day in a test. Type this in **D2** and fill it down:
        **=IF(LEFT(C2,1)="S","Weekend","Weekday")**
        In English, only Saturday and Sunday start with an S. **LEFT** takes the first letter.
        Then look at the two averages.""",
        sheet=sheet({**table(["Date", "Trips", "Day", "Kind"], [[d, n, f"=TEXT(A{r},\"dddd\")"] for r, (d, n) in enumerate(DT, 2)]), "A10": "Weekend", "B10": "=AVERAGEIFS(B2:B8,D2:D8,\"Weekend\")", "A11": "Weekday", "B11": "=AVERAGEIFS(B2:B8,D2:D8,\"Weekday\")"}, 4, 11, widths=(100, 72, 100, 84), fill=True, target=[f"D{r}" for r in range(2, 9)], bold=["A10", "A11"]),
        after="A weekend day has **201** trips on average, and a weekday has about **119**. The averages showed #DIV/0! before, because no row had a kind yet.", remember=5),
    quiz("A cafe has a list with the date of every sale. Which question can you answer with TEXT and COUNTIFS?", ["Which day of the week is the busiest?", "Which customer comes most often?", "What is the best price?", "How long do people stay?"], "You can take the weekday out of the date and count the sales for each day. The other questions need other columns."),
    task("Your turn: when do people join?", """
        A gym has a list of new members.
        - **C2 to C7**: the full name of the **month**
        - **F1**: how many people joined in **January**? Use COUNTIF.""",
        sheet({**table(["Member", "Joined", "Month"], [["M1", "04/01/2026"], ["M2", "17/01/2026"], ["M3", "02/02/2026"], ["M4", "28/01/2026"], ["M5", "09/03/2026"], ["M6", "11/01/2026"]]), "E1": "January"}, 6, 7, widths=(76, 100, 96, 20, 80, 56), fill=True, target=[f"C{r}" for r in range(2, 8)] + ["F1"]),
        [val("C2", "January", "The first member joined in January"), val("C4", "February", "The third member joined in February"), val("C6", "March", "The fifth member joined in March"), fn("C2", "TEXT"), val("F1", 4), fn("F1", "COUNTIF")],
        [f"C{r}: =TEXT(B{r},\"mmmm\")" for r in range(2, 8)] + ["F1: =COUNTIF(C2:C7,E1)"], "=TEXT(B2,\"mmmm\") gives the full name. Then count the cells in C2:C7 that say January."))

PT = [["06/06/2026", "R3", 44], ["06/06/2026", "R1", 12], ["08/06/2026", "R2", 15], ["09/06/2026", "R5", 28], ["10/06/2026", "R1", 9], ["12/06/2026", "R4", 36], ["13/06/2026", "R4", 52], ["13/06/2026", "R9", 20], ["14/06/2026", "R3", 40], ["15/06/2026", "R2", 18]]
RID = {"name": "Riders", "tab": "Trips", "cells": {"A1": "Rider", "B1": "Kind", "A2": "R1", "B2": "Member", "A3": "R2", "B3": "Member", "A4": "R3", "B4": "Visitor", "A5": "R4", "B5": "Visitor", "A6": "R5", "B6": "Member"}, "cols": 2, "rows": 6, "bold": ["A1", "B1"]}
KIND = [f"=XLOOKUP(B{r},Riders!$A$2:$A$6,Riders!$B$2:$B$6,\"Unknown\")" for r in range(2, 12)]
S.lesson("members-and-visitors", "Quiz and Project: Members and Visitors", "Check the section with a quiz, then join two tables to compare members and visitors.",
    learn("Section 4 in a nutshell", """
        - A **key** joins two tables.
        - **XLOOKUP** finds a value and gives you the value beside it.
        - **#N/A** means: not found. Find out why.
        - **IF** puts numbers into groups. Take care at the boundary.
        - **TEXT** takes the weekday or the month out of a date."""),
    quiz("What makes a good key?", ["A different value for each row of the lookup table", "A long name", "A number over 100", "A value that is there many times in the lookup table"], "If the lookup table has the same key twice, XLOOKUP gives you only the first one."),
    quiz("XLOOKUP shows #N/A for one row. What do you check first?", ["The spelling and the spaces of the key", "The colour of the cell", "The size of the file", "The width of the column that has the formula"], "Most of the time, the key is written in a different way in the two tables."),
    quiz("Prices under 10 are Cheap. All others are Expensive. What is the group of a price of exactly 10?", ["Expensive", "Cheap", "Both", "None"], "10 is not under 10, so it goes to the other group."),
    quiz("=TEXT(A2,\"dddd\") gives a number.", ["False", "True"], "It gives text, such as Monday."),
    task("Project, part 1: join the tables", """
        **Members and visitors.** The manager asks: \u201c**Do members and visitors use the bikes in different ways?**\u201d The trips have only a rider number. The kind of rider is on the second sheet, **Riders**. Click its tab to look at it.
        In **D2 to D11**, bring in the kind of rider with XLOOKUP. If the rider is not on the list, show **Unknown**.""",
        sheet(table(["Date", "Rider", "Minutes", "Kind"], PT), 4, 11, widths=(100, 64, 72, 84), fill=True, other=RID, target=[f"D{r}" for r in range(2, 12)]),
        [val("D2", "Visitor", "The first trip was made by a visitor"), val("D3", "Member", "The second trip was made by a member"), val("D9", "Unknown", "Rider R9 is Unknown"), val("D11", "Member", "The last trip was made by a member"), fn("D11", "XLOOKUP")],
        [f"D{r}: {KIND[r - 2]}" for r in range(2, 12)], "=XLOOKUP(B2,Riders!$A$2:$A$6,Riders!$B$2:$B$6,\"Unknown\"). Fill it down to D11.", True),
    task("Project, part 2: make groups", """
        Column D is ready. Now add two more columns and fill them down.
        - **E**: the short name of the weekday, such as **Sat**
        - **F**: **Long** for 30 minutes or more, and **Short** for the others""",
        sheet(table(["Date", "Rider", "Minutes", "Kind", "Day", "Length"], [[*p, k] for p, k in zip(PT, KIND)]), 6, 11, widths=(100, 60, 72, 76, 56, 68), fill=True, other=RID, target=[f"{c}{r}" for c in "EF" for r in range(2, 12)]),
        [val("E2", "Sat", "6 June is a Sat"), val("E4", "Mon", "8 June is a Mon"), val("E10", "Sun", "14 June is a Sun"), fn("E2", "TEXT"), val("F2", "Long", "44 minutes is Long"), val("F3", "Short", "12 minutes is Short"), val("F7", "Long", "36 minutes is Long"), fn("F2", "IF")],
        [f"E{r}: =TEXT(A{r},\"ddd\")" for r in range(2, 12)] + [f"F{r}: =IF(C{r}>=30,\"Long\",\"Short\")" for r in range(2, 12)], "E2: =TEXT(A2,\"ddd\"). F2: =IF(C2>=30,\"Long\",\"Short\").", True),
    task("Project, part 3: compare", """
        Everything is in one table now. Fill in the summary at the top with formulas.
        - **B2** and **C2**: the average minutes
        - **B3** and **C3**: the number of **Long** trips
        - **B4** and **C4**: the number of trips
        - **B5**: how many trips have an **Unknown** rider?""",
        sheet({"B1": "Member", "C1": "Visitor", "A2": "Average", "A3": "Long trips", "A4": "Trips", "A5": "Unknown", **table(["Date", "Rider", "Minutes", "Kind", "Length"], [[*p, k, "Long" if p[2] >= 30 else "Short"] for p, k in zip(PT, ("Visitor", "Member", "Member", "Member", "Member", "Visitor", "Visitor", "Unknown", "Visitor", "Member"))], 7)}, 5, 17, head=7, widths=(100, 76, 76, 76, 68), bold=["B1", "C1"], target=["B2", "C2", "B3", "C3", "B4", "C4", "B5"], fill=True),
        [val("B2", 16.4, "Members ride for 16.4 minutes on average", tol=0.01), val("C2", 43, "Visitors ride for 43 minutes on average"), fn("B2", "AVERAGEIFS"), val("B3", 0, "Members made no long trips"), val("C3", 4, "Visitors made 4 long trips"), val("B4", 5), val("C4", 4), val("B5", 1)],
        ["B2: =AVERAGEIFS($C$8:$C$17,$D$8:$D$17,B$1)", "C2: =AVERAGEIFS($C$8:$C$17,$D$8:$D$17,C$1)", "B3: =COUNTIFS($D$8:$D$17,B$1,$E$8:$E$17,\"Long\")", "C3: =COUNTIFS($D$8:$D$17,C$1,$E$8:$E$17,\"Long\")", "B4: =COUNTIFS($D$8:$D$17,B$1)", "C4: =COUNTIFS($D$8:$D$17,C$1)", "B5: =COUNTIFS(D8:D17,\"Unknown\")"],
        "B2: =AVERAGEIFS(C8:C17,D8:D17,\"Member\"). B3: =COUNTIFS(D8:D17,\"Member\",E8:E17,\"Long\"). B4: =COUNTIFS(D8:D17,\"Member\").", True),
    learn("Now try it in Excel", """
        The practice file has 300 trips from May and June, and a sheet with 80 riders.
        1. Join the two sheets with XLOOKUP. How many trips have no match?
        2. Add the weekday and the length group.
        3. Compare members and visitors, on weekdays and at the weekend.
        4. Look at the model answer.""", practice=True,
        after="A sentence for the manager: \u201cIn this small list, visitors ride for 43 minutes and members for 16. Every long trip was made by a visitor. One trip has an unknown rider.\u201d"))

BK = {"E1": "Book", "F1": "Pages", "E2": "Atlas", "F2": 320, "E3": "Comic", "F3": 48, "E4": "Novel", "F4": 210}
S.concept("two-tables-one-key", "Two tables and a key", "One table lists what happened. Another table describes the things in it.", ["Find the column that is in both tables.", "Check that the lookup table has each key only once.", "Check that the key is written in the same way."],
    ("Library loans", "Column E is the lookup table. Which book did Ben borrow, and how many pages does it have?", sheet({**table(["Pupil", "Book"], [["Ana", "Comic"], ["Ben", "Atlas"], ["Cai", "Comic"]]), **BK}, 6, 4, widths=(68, 72, 20, 20, 72, 60)), ["The key is Book.", "Ben borrowed the Atlas, and it has 320 pages."]),
    [("Typing the pages beside every loan", "You type the same fact again and again.", "Keep it once, in the lookup table"), ("comics and Comic", "The keys do not match.", "Clean the key first")],
    [("Easy", "Find the key", "Type the name of the key in **B6**.", sheet({**table(["Pet", "Owner number"], [["Rex", 12], ["Milo", 15]]), "D1": "Owner number", "E1": "Phone", "D2": 12, "E2": "555-0101", "D3": 15, "E3": "555-0102", "A6": "Key"}, 5, 6, widths=(60, 116, 20, 116, 84), target=["B6"], bold=["A6"]), ["B6: Owner number"], "Owner number is in both tables.")])
S.concept("bring-data-in-with-xlookup", "XLOOKUP", "Bring a fact from the lookup table into your list.", ["What do you want to find?", "In which column is it?", "Which column has the answer?", "Lock the two ranges with $.", "Fill the formula down."],
    ("Pages for each loan", "Click **C2** and read the formula. Then change **B2** to Novel.", sheet({**table(["Pupil", "Book", "Pages"], [["Ana", "Comic", "=XLOOKUP(B2,$E$2:$E$4,$F$2:$F$4)"], ["Ben", "Atlas", "=XLOOKUP(B3,$E$2:$E$4,$F$2:$F$4)"]]), **BK}, 6, 4, widths=(68, 72, 64, 20, 72, 60), open=["B2", "B3"]), ["Comic has 48 pages. Novel has 210."]),
    [("=XLOOKUP(B2,E2:F4)", "It does not say which column to give back.", "=XLOOKUP(B2,E2:E4,F2:F4)"), ("Filling down without $", "The ranges move down too, and rows are missed.", "$E$2:$E$4")],
    [("Medium", "The price of a ticket", "In **B2** and **B3**, bring in the price with XLOOKUP.", sheet({**table(["Ticket", "Price"], [["Child", ""], ["Adult", ""]]), "D1": "Kind", "E1": "Price", "D2": "Adult", "E2": 9, "D3": "Child", "E3": 5}, 5, 3, widths=(68, 64, 20, 68, 60), fill=True, target=["B2", "B3"]), ["B2: =XLOOKUP(A2,$D$2:$D$3,$E$2:$E$3)", "B3: =XLOOKUP(A3,$D$2:$D$3,$E$2:$E$3)"], "A child pays 5 and an adult pays 9.")])
S.concept("when-nothing-matches", "#N/A and \u201cnot found\u201d", "A row without a match tells you something about your data.", ["Look at the key that did not match.", "Is it a mistake? Fix it.", "Is it new? Add it to the lookup table.", "Show a clear message for the rest.", "Count the rows without a match."],
    ("A book that is not in the table", "**C2** has a message for a book that is not found. Type **Atlas** in **B2**.", sheet({**table(["Pupil", "Book", "Pages"], [["Ana", "Manga", "=XLOOKUP(B2,$E$2:$E$4,$F$2:$F$4,\"Not found\")"]]), **BK}, 6, 4, widths=(68, 72, 84, 20, 72, 60), open=["B2"]), ["Manga is not in the table, so C2 says Not found.", "Atlas gives 320."]),
    [("Showing 0 when nothing matches", "Zero looks like a real number.", "\"Not found\""), ("Deleting the rows with #N/A", "You lose real data.", "Find out why there is no match")],
    [("Medium", "Is it on the menu?", "In **B2** and **B3**, bring in the price. If the food is not on the menu, show **No**.", sheet({**table(["Food", "Price"], [["Soup", ""], ["Sushi", ""]]), "D1": "Menu", "E1": "Price", "D2": "Pie", "E2": 6, "D3": "Soup", "E3": 4}, 5, 3, widths=(68, 64, 20, 68, 60), fill=True, target=["B2", "B3"]), ["B2: =XLOOKUP(A2,$D$2:$D$3,$E$2:$E$3,\"No\")", "B3: =XLOOKUP(A3,$D$2:$D$3,$E$2:$E$3,\"No\")"], "Soup costs 4. Sushi is not on the menu.")])
S.concept("make-groups-with-if", "Groups with IF", "Groups make a long list of numbers easier to compare.", ["Choose the groups and their boundaries.", "Start with the lowest group.", "Put the next IF in the last part.", "Test a value that is exactly on a boundary."],
    ("Books by length", "Change **B2** to 100 and then to 99.", sheet(table(["Book", "Pages", "Kind"], [["Comic", 48, "=IF(B2<100,\"Thin\",\"Thick\")"], ["Novel", 210, "=IF(B3<100,\"Thin\",\"Thick\")"]]), 3, 3, widths=(72, 64, 72), open=["B2", "B3"]), ["100 is Thick, because it is not less than 100.", "99 is Thin."]),
    [("0-10, 10-20, 20-30", "10 and 20 fit in two groups.", "Under 10, 10 to 19, 20 to 29"), ("=IF(B2<30,\"Medium\",IF(B2<15,\"Short\",\"Long\"))", "5 is less than 30, so it says Medium.", "Test the lowest group first")],
    [("Medium", "Pass or try again", "In **C2** and **C3**, show **Pass** for 50 or more and **Try again** for less.", sheet(table(["Pupil", "Marks", "Result"], [["Ana", 50, ""], ["Ben", 49, ""]]), 3, 3, widths=(68, 64, 84), fill=True, target=["C2", "C3"]), ["C2: =IF(B2>=50,\"Pass\",\"Try again\")", "C3: =IF(B3>=50,\"Pass\",\"Try again\")"], "50 is enough, because the test uses >=.")])
S.concept("weekday-and-month", "Weekdays and months", "A date holds more than a date. It also has a weekday and a month.", ["Make a new column.", "Use =TEXT(A2,\"ddd\") for the weekday or \"mmm\" for the month.", "Fill it down.", "Count or average for each group."],
    ("Birthdays", "Type your own date of birth in **B2**, such as 14/07/2012.", sheet(table(["Name", "Date", "Day"], [["You", "14/07/2012", "=TEXT(B2,\"dddd\")"]]), 3, 2, widths=(64, 100, 100), open=["B2"]), ["14 July 2012 was a Saturday."]),
    [("=TEXT(A2,dddd)", "The code needs quotes.", "=TEXT(A2,\"dddd\")"), ("A date stored as text", "TEXT gives the same words back.", "Fix the date first")],
    [("Easy", "The month of the trip", "In **C2** and **C3**, show the short name of the month.", sheet(table(["Trip", "Date", "Month"], [["Zoo", "09/10/2026", ""], ["Beach", "21/08/2026", ""]]), 3, 3, widths=(68, 100, 72), fill=True, target=["C2", "C3"]), ["C2: =TEXT(B2,\"mmm\")", "C3: =TEXT(B3,\"mmm\")"], "The answers are Oct and Aug.")])

if __name__ == "__main__":
    S.write("Notes for Data Analysis Basic Section 4: lookup tables and keys, XLOOKUP, #N/A, groups with IF, and weekdays and months from dates with TEXT.")
