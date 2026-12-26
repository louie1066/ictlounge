"""Data Analysis Basic, Section 7 Kinds of Data and Analysis: section-7.json and notes-7.json. Run: python3 scripts/make_data_course_section7.py
Pictures: scripts/make_data_course_pics.py 7. Practice files: scripts/make_data_course_practice.py 7.
The four kinds of analysis (descriptive, diagnostic, predictive, prescriptive) are the usual names in business analytics. The lesson on ethics gives rules of thumb, not legal advice: the law is different in each country."""
from data_course_lib import *  # noqa: F403

T = {
    "Structured data": ("Data that fits in a table, with a field for each fact.", "Date, station, minutes"),
    "Unstructured data": ("Data without a fixed form, such as text, photos and sound.", "A customer's message"),
    "Descriptive analysis": ("Answers: what happened?", "Trips fell by 20% in June"),
    "Diagnostic analysis": ("Answers: why did it happen?", "12 bikes were broken"),
    "Predictive analysis": ("Answers: what will probably happen next?", "About 140 trips next week"),
    "Prescriptive analysis": ("Answers: what should we do?", "Repair the bikes first"),
    "Primary data": ("Data that you collect yourself for your question.", "Your own survey"),
    "Secondary data": ("Data that somebody else collected before.", "Weather records"),
    "Personal data": ("Data about a person who can be recognised.", "Name, phone number, photo"),
    "Consent": ("A person says yes after you explain what you collect and why.", "\u201cYes, you may use my answers\u201d"),
    "Bias": ("When the data does not show everybody fairly, so the answer leans to one side.", "Asking only members"),
}
REM = {
    1: ["A spreadsheet needs structured data.", "You can turn text into structured data: read it and write one fact in each column."],
    2: ["First say what happened. Only then ask why.", "A reason is a guess until the data supports it."],
    3: ["A prediction is never certain. Say \u201cabout\u201d and \u201cprobably\u201d.", "Data gives advice. People make the decision."],
    4: ["Ask four questions about every data set: who made it, when, how and why?", "Write the source under your chart."],
    5: ["Collect only what your question needs.", "Before you trust an answer, ask: who is missing from this data?"],
}

S = Section(7, "Kinds of Data and Analysis", "", T, REM)
S.lesson("structured-and-unstructured-data", "Structured and Unstructured Data", "See what fits in a table and what does not, and turn messages into data that you can count.",
    learn("Not everything is a table", """
        The list of bike trips is easy to sort and count. But the company also has messages, photos and phone calls. That is data too!
        {T}{T}""",
        ["Structured data", "Unstructured data"], img=("structured-and-unstructured", "Two groups. Structured data: a table of trips, a price list, a list of members. Unstructured data: messages, photos, videos and phone calls"), cheat=[("Structured", "Fits in a table"), ("Unstructured", "Text, photos, sound, video")]),
    quiz("Which one is structured data?", ["A list with the date and the price of each repair", "A video that shows how the team repairs the broken bikes", "A letter from a customer", "A photo of a broken bike"], "Each repair is a row, and date and price are fields."),
    learn("Turn text into a table", """
        **Question:** what do people complain about?
        You cannot count messages. So read each one and write the topic beside it: **Bikes**, **Price** or **App**. Fill in **B3**, **B4** and **B5**. Then look at the counts in **E2 to E4**.""",
        sheet=sheet({**table(["Message", "Topic"], [["My bike had a flat tyre.", "Bikes"], ["The app did not open.", ""], ["It costs too much for one hour.", ""], ["The brakes were bad!", ""]]), "D1": "Topic", "E1": "Count", "D2": "Bikes", "E2": "=COUNTIF(B2:B5,D2)", "D3": "Price", "E3": "=COUNTIF(B2:B5,D3)", "D4": "App", "E4": "=COUNTIF(B2:B5,D4)"}, 5, 6, widths=(236, 72, 20, 64, 60), target=["B3", "B4", "B5"]),
        after="The topics are App, Price and Bikes. **Bikes** has 2 messages, and the others have 1. Now you have structured data, and you can draw a chart.", remember=1),
    quiz("Two people read the same 100 messages and choose different topics for some of them. What helps?", ["Write down clear rules for each topic", "Use only one message", "Choose the topics with a coin", "Delete all the messages that are hard to read"], "For example: \u201cBikes = something is broken\u201d. With rules, two people get almost the same result."),
    task("Your turn: sort the data", """
        In column B, type **S** for structured data or **U** for unstructured data.""",
        sheet(table(["Data", "S or U"], [["Photos of parked bikes", ""], ["Temperature for each day", ""], ["Recorded phone calls", ""], ["Price list", ""], ["Comments on a web page", ""], ["Start and end time of each trip", ""]]), 3, 8, widths=(236, 72, 60), target=[f"B{r}" for r in range(2, 8)]),
        [txt(f"B{r}", a, f"Row {r}: {n}") for r, a, n in ((2, "U", "the photos"), (3, "S", "the temperatures"), (4, "U", "the phone calls"), (5, "S", "the price list"), (6, "U", "the comments"), (7, "S", "the start and end times"))],
        [f"B{r}: {a}" for r, a in zip(range(2, 8), "USUSUS")], "Ask: does it fit in a table with a field for each fact?"))

WK = [["Week 1", 200, 1], ["Week 2", 205, 2], ["Week 3", 160, 12], ["Week 4", 155, 14], ["Week 5", 210, 1]]
S.lesson("what-happened-and-why", "What Happened, and Why?", "Describe a change with numbers, and look for a reason that the data supports.",
    learn("What happened?", """
        {T}
        Everything in Sections 1 to 6 was mostly this kind: counts, averages and charts.
        Look at the trips for five weeks. Something happened. What was it, and when?""",
        ["Descriptive analysis"], sheet(table(["Week", "Trips"], [x[:2] for x in WK]), 3, 7, widths=(76, 72, 60), charts=True, chart={"type": "line", "range": "A1:B6", "title": "Trips for each week", "x": None, "y": None, "legend": False, "labels": False}),
        after="In weeks 3 and 4, there were about **45** trips fewer than before. In week 5, the number went back up."),
    learn("Why did it happen?", """
        {T}
        Now you need more data. Here are three ideas from the team: the weather was bad, the price went up, or bikes were broken. The table shows three more facts for each week. Which idea fits?""",
        ["Diagnostic analysis"], sheet(table(["Week", "Trips", "Broken bikes", "Rain days", "Price"], [[*WK[0], 2, 3], [*WK[1], 3, 3], [*WK[2], 2, 3], [*WK[3], 1, 3], [*WK[4], 4, 3]]), 5, 7, widths=(76, 64, 108, 84, 60)), ("describe-then-diagnose", "First what happened: trips fell from 205 to 160. Then three ideas: rain, no; price, no; broken bikes, yes, from 2 to 12"),
        after="The price did not change, and there was not more rain in weeks 3 and 4. But the **broken bikes** went from 2 to 12. This idea fits the data. Next, talk to the repair team to be sure.", remember=2),
    quiz("\u201cWe sold 300 tickets in May and 240 in June.\u201d What kind of analysis is this?", ["Descriptive", "Diagnostic", "Neither: there is no chart", "Both"], "It says what happened. It gives no reason."),
    quiz("Sales fell in the same month as a new shop opened next door. What can you say?", ["The new shop may be the reason. Look for more data", "The new shop is the reason, because nothing else changed", "The two things cannot be connected", "Close the shop next door"], "They happened together, but that is not proof. For example, did sales also fall in this month last year?"),
    task("Your turn: the quiet week", """
        A school canteen sold fewer meals in one week.
        - **F2**: by how many meals did the sales fall from **week 2 to week 3**? Use a formula. The answer is a positive number.
        - **F3**: which column fits as the reason? Type **Class trips** or **Price**. In that column, something was different only in week 3.""",
        sheet({**table(["Week", "Meals", "Class trips", "Price"], [["Week 1", 410, 0, 3], ["Week 2", 420, 0, 3], ["Week 3", 290, 4, 3], ["Week 4", 415, 0, 3]]), "E2": "Fall", "E3": "Reason"}, 6, 6, widths=(76, 64, 92, 60, 72, 92), bold=["E2", "E3"], target=["F2", "F3"]),
        [val("F2", 130, "The sales fell by 130 meals"), txt("F3", "Class trips", "F3 names the reason that fits the data")], ["F2: =B3-B4", "F3: Class trips"], "F2 is week 2 minus week 3: =B3-B4. Four classes were on a trip in week 3."))

S.lesson("what-next-and-what-should-we-do", "What Next, and What Should We Do?", "Make a careful prediction from a pattern, and use numbers to compare what you can do.",
    learn("What will probably happen next?", """
        {T}
        The trips go up by about 10 every week. Click **B6** and type **=B5+(B5-B2)/3**. This adds the average step of the last three weeks.""",
        ["Predictive analysis"], sheet(table(["Week", "Trips"], [["Week 1", 100], ["Week 2", 112], ["Week 3", 119], ["Week 4", 130], ["Week 5", ""]]), 3, 7, widths=(76, 72, 60), target=["B6"]), after="From 100 to 130 is 30 in three steps, so one step is **10**. The prediction for week 5 is about **140** trips. It is only a good guess: a storm can change it."),
    quiz("The trips went up by 10 each week in April and May. Can you use this to predict December?", ["No, December is far away and winter is different", "Yes, count the weeks and add 10 trips for each of them", "Yes, patterns never change", "No, you can never predict anything"], "The further away, the less certain. And cold weather breaks the pattern."),
    learn("What should we do?", """
        {T}
        Next month will be busy. There are three plans. Which one is worth it?
        Type **=B2-C2** in **D2** and fill it down.""",
        ["Prescriptive analysis"], sheet(table(["Plan", "Brings in", "Costs", "Left over"], [["Buy 10 bikes", 900, 1500], ["Repair 12 bikes", 1000, 240], ["More adverts", 400, 300]]), 4, 5, widths=(124, 84, 64, 84), fill=True, target=["D2", "D3", "D4"]), ("four-kinds-of-analysis", "Four steps going up. Descriptive: what happened? Diagnostic: why? Predictive: what next? Prescriptive: what should we do?"),
        after="Repairing the bikes leaves **760**. Buying new bikes costs **600** more than it brings in this month. So the advice is: repair first.", remember=3, cheat=[("Descriptive", "What happened?"), ("Diagnostic", "Why?"), ("Predictive", "What next?"), ("Prescriptive", "What should we do?")]),
    quiz("\u201cOrder 40 more sandwiches for Friday.\u201d What kind of analysis gives this answer?", ["Prescriptive", "Descriptive", "Diagnostic", "Predictive"], "It says what to do."),
    quiz("Put the four kinds in order, from \u201cwhat happened\u201d to \u201cwhat should we do\u201d.", ["Descriptive, diagnostic, predictive, prescriptive", "Predictive, descriptive, prescriptive, diagnostic", "Diagnostic, prescriptive, descriptive, predictive", "Prescriptive, predictive, diagnostic, descriptive"], "Each step needs the one before it. You cannot give good advice if you do not know what happened."),
    task("Your turn: four sentences", """
        In column B, type the kind of analysis: **Descriptive**, **Diagnostic**, **Predictive** or **Prescriptive**. Use each word once.""",
        sheet(table(["Sentence", "Kind"], [["Fewer people came because the bus was late.", ""], ["Next Saturday we will have about 90 visitors.", ""], ["We had 75 visitors last Saturday.", ""], ["Open one hour earlier on Saturdays.", ""]]), 2, 6, widths=(320, 112), target=["B2", "B3", "B4", "B5"]),
        [txt(f"B{r}", w, f"Row {r} is right") for r, w in ((2, "Diagnostic"), (3, "Predictive"), (4, "Descriptive"), (5, "Prescriptive"))], ["B2: Diagnostic", "B3: Predictive", "B4: Descriptive", "B5: Prescriptive"], "Look for \u201cbecause\u201d (why), \u201cwill\u201d (what next), a past number (what happened) and an order (what to do)."))

S.lesson("where-data-comes-from", "Where Data Comes From", "Compare surveys, sensors, records and open data, and check if you can trust a source.",
    learn("Collect it, or find it?", """
        {T}{T}
        Your own data fits your question, but it takes time. Data from others is quick, but perhaps it is old, or it counts things in a different way.""",
        ["Primary data", "Secondary data"], img=("four-sources", "Four sources of data. A survey asks people. A sensor measures, such as a counter on a bike path. A record is made when something happens, such as a sale. Open data is shared by others for everyone to use")),
    quiz("The manager wants to know how happy the riders are. Which source is best?", ["A survey", "A temperature sensor", "The list of bikes", "A map of the city"], "Only the riders can tell you how they feel."),
    learn("Good questions, good answers", """
        A bad survey question gives bad data. Compare these two:
        - \u201cDo you love our great new bikes?\u201d
        - \u201cHow comfortable was your bike? 1 = not at all, 5 = very\u201d
        The first question **pushes** people to say yes. The second one is fair, and you can work out an average.""",
        img=("fair-question", "A pushing question, Do you love our great new bikes, has a cross. A fair question, How comfortable was your bike, 1 to 5, has a tick"), after="Try your questions on one or two friends first. If they do not understand them, change the words."),
    quiz("Which survey question is fair?", ["\u201cHow often do you ride a bike in a normal week?\u201d", "\u201cYou like bikes, don't you?\u201d", "\u201cWhy are cars so bad?\u201d", "\u201cDo you agree that everybody should ride?\u201d"], "It does not tell people what to think."),
    learn("Can you trust it?", """
        You find a table on the internet: \u201c8 of 10 people prefer Zoom bikes\u201d. Ask four questions:
        1. **Who** made it? The company that sells Zoom bikes?
        2. **When?** Last month, or 15 years ago?
        3. **How?** How many people did they ask, and where?
        4. **Why?** To inform you, or to sell something?""", remember=4),
    quiz("A web page says \u201c90% of dentists choose our toothpaste\u201d. What do you want to know first?", ["How many dentists they asked, and who paid for it", "The colour of the toothpaste", "How old the dentists are, and where they went to school", "How long the web page is"], "9 of 10 dentists is 90% too. If the company paid them, be careful."),
    task("Your turn: choose the source", """
        In column B, type the best source for each question: **Survey**, **Sensor**, **Records** or **Open data**. Use each one once.""",
        sheet(table(["Question", "Source"], [["How many bikes pass this bridge every hour?", ""], ["Why did you stop riding with us?", ""], ["How many people live in our city?", ""], ["How many repairs did we do last year?", ""]]), 2, 6, widths=(316, 96), target=["B2", "B3", "B4", "B5"]),
        [txt(f"B{r}", w, f"Row {r} is right") for r, w in ((2, "Sensor"), (3, "Survey"), (4, "Open data"), (5, "Records"))], ["B2: Sensor", "B3: Survey", "B4: Open data", "B5: Records"], "A counter on the bridge is a sensor. Only people can say why. City numbers are often shared by the government. The repair shop writes down every repair."))

S.lesson("data-ethics", "Data Ethics: Privacy, Consent and Bias", "Treat data about people with care, and notice when a group is missing.",
    learn("It is about people", """
        Behind many rows there is a person. A list of trips can show where someone lives and when they are not at home.
        {T}{T}""",
        ["Personal data", "Consent"], img=("only-what-you-need", "A form with six fields. Date, station and minutes have a tick: the question needs them. Name, phone number and home address have a cross: the question does not need them"), after="The best way to protect data is not to collect it. Do you want to know the busiest station? Then you do not need any names."),
    quiz("You want to know how many pupils walk to school. What do you collect?", ["The way to school, without names", "Names, addresses and phone numbers", "A photo of each pupil", "The names of the parents"], "The question is about a number. Nobody needs to know who said what."),
    learn("No name, but still not safe", """
        A list has no names. But one row says: age 71, plays the harp, lives in Mill Street. In a small town, everybody knows who that is!
        So take away details that you do not need, or make them wider. Write **70 or over** and not **71**.
        Click **B4** and do it.""",
        sheet=sheet(table(["Rider", "Age group", "Minutes"], [["R1", "20 to 29", 14], ["R2", "30 to 39", 22], ["R3", "71", 35]]), 3, 5, widths=(68, 108, 76), open=["B4"], target=["B4"]), after="**70 or over** is still useful for the analysis, and it does not point at one person so clearly."),
    learn("Who is missing?", """
        The company asked 100 people: \u201cIs our app easy to use?\u201d and 94% said yes. The question was **in the app**.
        {T}
        Who did not answer? The people who could not open the app!""",
        ["Bias"], img=("who-is-missing", "Ten people. Seven who use the app are inside the survey circle and say that it is easy. Three who could not open the app are outside, and nobody asked them"), remember=5),
    quiz("A school asks about lunch, but only the pupils who eat in the canteen. What is the problem?", ["The pupils who do not like the food are not asked", "There are too many pupils, so nobody can count them", "Lunch is not data", "The answers are numbers"], "They stay away because they do not like it. Their opinion is missing."),
    quiz("Which one is a fair way to choose 50 riders for a survey?", ["Pick 50 from the whole list by chance", "Ask 50 friends", "Ask the first 50 on a Sunday morning", "Ask the 50 who ride the most"], "Everybody has the same chance to be chosen."),
    task("Your turn: keep or remove?", """
        A sports club wants to know: **which day is the best for a new class?** It has a form with six fields.
        In column B, type **Keep** or **Remove** for each field. Keep only what the question needs.""",
        sheet(table(["Field", "Keep or remove"], [["Best day for you", ""], ["Full name", ""], ["Date of birth", ""], ["Second best day", ""], ["Phone number", ""], ["Home address", ""]]), 3, 8, widths=(148, 128, 60), target=[f"B{r}" for r in range(2, 8)]),
        [txt(f"B{r}", w, f"Row {r}: {n}") for r, w, n in ((2, "Keep", "the best day"), (3, "Remove", "the name"), (4, "Remove", "the date of birth"), (5, "Keep", "the second best day"), (6, "Remove", "the phone number"), (7, "Remove", "the address"))],
        [f"B{r}: {w}" for r, w in zip(range(2, 8), ("Keep", "Remove", "Remove", "Keep", "Remove", "Remove"))], "The question is only about days."))

SUR = [["Under 25", 10, 200], ["25 to 59", 70, 500], ["60 or over", 20, 300]]
S.lesson("should-we-collect-this", "Quiz and Project: Should We Collect This?", "Check the section with a quiz, then look at a survey plan before anybody uses it.",
    learn("Section 7 in a nutshell", """
        - **Structured** data fits in a table. **Unstructured** data does not.
        - **Descriptive:** what happened? **Diagnostic:** why? **Predictive:** what next? **Prescriptive:** what should we do?
        - Data comes from surveys, sensors, records and open data.
        - Collect only what you need, and ask for **consent**.
        - **Bias:** ask who is missing."""),
    quiz("Which one is unstructured data?", ["An email", "A table of prices", "A list of dates", "The ages of 20 people"], "An email is free text. It has no field for each fact."),
    quiz("\u201cTrips fell because of the rain.\u201d What kind of analysis is this?", ["Diagnostic", "Descriptive", "Predictive", "Prescriptive"], "It gives a reason."),
    quiz("Consent means that people know what you collect and why, and then they say yes.", ["True", "False"], "They can also say no, or change their mind."),
    quiz("You use weather numbers from a public website for your report. What are they?", ["Secondary data", "Primary data", "Unstructured data", "Personal data"], "Somebody else collected them."),
    task("Project, part 1: the form", """
        **Should we collect this?** Saltmarsh Bikes wants to ask riders: \u201c**Where should the new station be?**\u201d The plan has seven fields.
        In column B, type **Keep** or **Remove**. Keep the fields that help to answer the question and do not point at one person.""",
        sheet(table(["Field", "Keep or remove"], [["Best place for a new station", ""], ["Full name", ""], ["Age group", ""], ["Phone number", ""], ["Rides per month", ""], ["Photo of your face", ""], ["Exact home address", ""]]), 3, 9, widths=(204, 128, 60), target=[f"B{r}" for r in range(2, 9)]),
        [txt(f"B{r}", w, f"Row {r}: {n}") for r, w, n in ((2, "Keep", "the best place"), (3, "Remove", "the name"), (4, "Keep", "the age group"), (5, "Remove", "the phone number"), (6, "Keep", "rides per month"), (7, "Remove", "the photo"), (8, "Remove", "the address"))],
        [f"B{r}: {w}" for r, w in zip(range(2, 9), ("Keep", "Remove", "Keep", "Remove", "Keep", "Remove", "Remove"))], "Three fields help: the place, the age group and how often people ride. The others can show who the person is.", True),
    task("Project, part 2: who answered?", """
        100 people answered a test survey. The company has 1,000 riders. Do the answers show everybody fairly?
        - **D2 to D4**: the share of each group in the **survey**. Divide by the total in B5.
        - **E2 to E4**: the share of each group of **all riders**. Divide by the total in C5.
        - **B7**: which group is too **big** in the survey? Type its name, such as **Under 25**.""",
        sheet({**table(["Age group", "Survey", "All riders", "Share survey", "Share riders"], SUR + [["Total", "=SUM(B2:B4)", "=SUM(C2:C4)"]]), "A7": "Too big"}, 5, 8, widths=(100, 80, 84, 104, 104), fill=True, bold=["A5", "A7"], target=[f"{c}{r}" for c in "DE" for r in (2, 3, 4)] + ["B7"]),
        [val("D2", 0.1), val("D3", 0.7), val("D4", 0.2), refs("D3"), val("E2", 0.2), val("E3", 0.5), val("E4", 0.3), txt("B7", "25 to 59", "B7 names the group that is too big in the survey")],
        [f"D{r}: =B{r}/$B$5" for r in (2, 3, 4)] + [f"E{r}: =C{r}/$C$5" for r in (2, 3, 4)] + ["B7: 25 to 59"], "D2: =B2/$B$5 and E2: =C2/$C$5. Fill both down. Which group has a bigger share in column D than in column E?", True),
    task("Project, part 3: your advice", """
        The manager wants to use the survey tomorrow. What do you say? Type the letter of the best answer in **B1**.
        **A** Use it. 100 answers are enough for every question.
        **B** Do not use it yet. Ask more people under 25 and over 59, without names, and tell them why you ask.
        **C** Use it, but ask for phone numbers too, so that we can call people.
        Then type in **B2** how many people under 25 a fair survey of 100 riders should have. Look at the share of riders: **20%**.""",
        sheet({"A1": "Best answer", "A2": "People under 25"}, 3, 3, head=0, widths=(132, 72, 60), bold=["A1", "A2"], target=["B1", "B2"]),
        [txt("B1", "B", "B1 has the letter of the best answer"), val("B2", 20, "B2 has the fair number of people under 25", False)], ["B1: B", "B2: 20"], "Two groups are too small in the survey. 20% of 100 people is 20.", True),
    learn("Now try it in Excel", """
        The practice file has a plan with 12 fields and the answers of 120 riders.
        1. Decide for each field: keep it, change it or remove it. Write the reason.
        2. Compare the age groups in the survey with all riders.
        3. Say who is missing.
        4. Look at the model answer. Your reasons can be different.""", practice=True,
        after="A sentence for the manager: \u201cDo not use this survey yet. People from 25 to 59 are 70% of the answers but only 50% of our riders, so the others are not heard.\u201d"))

S.concept("structured-and-unstructured-data", "Two kinds of data", "Can you put it in a table without losing anything? Then it is structured.", ["Look at the data.", "Is there a field for each fact? It is structured.", "Is it text, sound or a picture? It is unstructured.", "To count it, write topics in a new column."],
    ("Shop comments", "Type **Food** in **B3** and look at the count.", sheet({**table(["Comment", "Topic"], [["The soup was cold.", "Food"], ["Too much salt!", ""], ["Friendly people.", "Staff"]]), "D1": "Food", "E1": "=COUNTIF(B2:B4,\"Food\")"}, 5, 5, widths=(176, 68, 20, 60, 52), open=["B3"]), ["There are two comments about food."]),
    [("\u201cUnstructured data is useless\u201d", "It holds a lot of information.", "Read it and write topics")],
    [("Easy", "Count the topics", "In **E1**, count the comments about **Staff**.", sheet({**table(["Comment", "Topic"], [["Fast help!", "Staff"], ["Cold tea.", "Food"], ["She was kind.", "Staff"]]), "D1": "Staff"}, 5, 5, widths=(152, 68, 20, 60, 52), target=["E1"]), ["E1: =COUNTIF(B2:B4,D1)"], "Two comments are about the staff.")])
S.concept("what-happened-and-why", "Describe, then diagnose", "First the fact, then the reason.", ["Say what changed, when and by how much.", "Write a list of possible reasons.", "Look for data about each one.", "Cross out the reasons that do not fit."],
    ("The empty pool", "Which column explains Tuesday?", sheet(table(["Day", "Visitors", "Water \u00b0C", "Price"], [["Mon", 80, 26, 4], ["Tue", 22, 17, 4], ["Wed", 78, 26, 4]]), 4, 5, widths=(60, 80, 84, 60)), ["The price is the same every day. The water was cold on Tuesday."]),
    [("Giving a reason before you look at the numbers", "It is only a guess.", "First the numbers, then the reason")],
    [("Easy", "How big is the change?", "In **B4**, work out how many visitors fewer came on Tuesday than on Monday.", sheet({**table(["Day", "Visitors"], [["Mon", 80], ["Tue", 22]]), "A4": "Fewer"}, 3, 5, widths=(68, 80, 60), target=["B4"]), ["B4: =B2-B3"], "58 visitors fewer.")])
S.concept("what-next-and-what-should-we-do", "Predict and advise", "Use a pattern to look ahead, then compare what you can do.", ["Find the average step.", "Add it to the last number.", "Say how sure you are.", "Compare the plans: what comes in, minus what goes out."],
    ("The growing club", "Look at the formula in **B5**.", sheet(table(["Year", "Members"], [["Year 1", 40], ["Year 2", 46], ["Year 3", 52], ["Year 4", "=B4+(B4-B2)/2"]]), 3, 6, widths=(72, 80, 60)), ["Two steps bring 12 more members, so one step is 6.", "Year 4 will have about 58 members."]),
    [("\u201cWe will have exactly 58 members\u201d", "Nobody knows the future.", "\u201cWe will probably have about 58\u201d"), ("Predicting ten years from three numbers", "Too far away.", "Predict only the next step or two")],
    [("Medium", "Which stall?", "In **D2** and **D3**, work out what is left over for each plan.", sheet(table(["Stall", "Brings in", "Costs", "Left over"], [["Cakes", 90, 35, ""], ["Games", 120, 80, ""]]), 4, 4, widths=(72, 84, 64, 84), fill=True, target=["D2", "D3"]), ["D2: =B2-C2", "D3: =B3-C3"], "Cakes leave 55 and games leave 40. Games bring in more, but cakes are the better plan.")])
S.concept("where-data-comes-from", "Sources of data", "Every number comes from somewhere.", ["Do you need an opinion? Use a survey.", "Do you need a measurement? Use a sensor.", "Did you write it down already? Use your records.", "Did somebody else share it? Check who, when, how and why."],
    ("A five-point question", "Look at **D2**: a scale lets you work out an average.", sheet({**table(["Rider", "Comfort 1-5"], [["R1", 4], ["R2", 5], ["R3", 3]]), "D1": "Average", "D2": "=AVERAGE(B2:B4)"}, 4, 5, widths=(64, 108, 20, 76)), ["The average is 4 of 5."]),
    [("\u201cDon't you think our bikes are great?\u201d", "It pushes people to say yes.", "\u201cHow do you like our bikes? 1 to 5\u201d"), ("A table without a source", "Nobody can check it.", "Write the source under it")],
    [("Easy", "Work out the average answer", "In **D2**, work out the average of the answers.", sheet({**table(["Rider", "Price 1-5"], [["R1", 2], ["R2", 3], ["R3", 1], ["R4", 2]]), "D1": "Average"}, 4, 6, widths=(64, 96, 20, 76), target=["D2"]), ["D2: =AVERAGE(B2:B5)"], "The average is 2 of 5: people are not happy with the price.")])
S.concept("data-ethics", "Privacy, consent and bias", "Be fair to the people in your data and to the people who are missing from it.", ["Collect only what you need.", "Tell people what you collect and why. Let them say no.", "Keep the list in a safe place, and delete it when you are finished.", "Ask who is missing."],
    ("A safer list", "Column B has age groups and not exact ages.", sheet(table(["Pupil", "Age group", "Books"], [["P1", "11 to 12", 4], ["P2", "13 to 14", 7], ["P3", "11 to 12", 2]]), 3, 5, widths=(64, 96, 68)), ["You can still compare the groups, and nobody is named."]),
    [("\u201cIt may be useful one day\u201d", "That is not a reason to collect personal data.", "Collect what your question needs"), ("A survey among your friends", "Friends often think like you.", "Choose people by chance")],
    [("Medium", "Is the group too small?", "Half of the pupils are in Year 7. In **C2**, work out the share of Year 7 in the survey.", sheet({**table(["Group", "Answers", "Share"], [["Year 7", 12, ""], ["Year 8", 48, ""]])}, 3, 4, widths=(72, 80, 68), target=["C2"]), ["C2: =B2/SUM(B2:B3)"], "0.2 is 20%. It should be about 50%, so too few pupils of Year 7 answered.")])

if __name__ == "__main__":
    S.write("Notes for Data Analysis Basic Section 7: structured and unstructured data, the four kinds of analysis, sources of data, and privacy, consent and bias.")
