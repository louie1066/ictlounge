"""Data Analysis Intermediate, Section 10 Final Project: Why Are Members Leaving? content/data-course-2/section-10.json and notes-10.json. Run: python3 scripts/make_data_course2_section10.py
How to write a text: see rich() in data_course2_lib.py. The answer was planted by scripts/make_bikes_db.py (finding 6): Lighthouse was closed from 13 April to 24 May 2026. The last lesson has the certificate."""
from data_course2_lib import card, learn, quiz, tf, gaps, query, lesson, concept, finish, DB
from data_course2_draw import *

T = {c["word"]: c for c in (
    card("Churn rate", "The share of customers who leave in a certain time.", "8 of 100 members left this year: 8%", "8%"),
    card("Hypothesis", "A possible explanation that you can test with data.", "“They leave because Plus is too expensive.”", "because Plus is too expensive"),
    card("Comparison group", "A similar group where the thing did not happen.", "Members of the other nine stations", "other nine stations"),
    card("Evidence", "Facts that make a claim stronger or weaker.", "55% at Lighthouse, 3% elsewhere", "55% at Lighthouse"),
    card("Recommendation", "Your advice after the analysis. It says what to do.", "Give the Lighthouse members a free month", "Give"),
    card("Limits", "What your data cannot tell you. An honest report says it.", "We did not ask anybody why they left", "did not ask"),
)}
REM = {
    1: ["Turn a big question into small ones that a query can answer.", "Write down several explanations before you look for the answer. If not, you see only what you expect.", "Profile the data first, even if you know it."],
    2: ["Ask when, where and who. A pattern in one of them shows you where to look.", "Compare rates, not totals.", "Keep every query. Somebody will ask you how you got the number."],
    3: ["Test the other explanations too, not only your favourite.", "A strong case: the right time, the right place, a big gap, and a good reason.", "A report has the answer first, then the evidence, the limits and the recommendation."],
}
MONTHS = "SELECT\n  strftime('%Y-%m', left_on)\n    AS month,\n  COUNT(*) AS have_left\nFROM members\nWHERE left_on IS NOT NULL\nGROUP BY month\nORDER BY month;"
WINDOW = "WITH there AS (\n  SELECT home_station_id,\n    plan,\n    CASE WHEN left_on\n      BETWEEN '2026-04-13'\n      AND '2026-06-30'\n      THEN 1.0 ELSE 0 END\n      AS has_left\n  FROM members\n  WHERE joined < '2026-04-13'\n    AND (left_on IS NULL\n    OR left_on\n      >= '2026-04-13'))\n"
WHO = "SELECT CASE\n    WHEN home_station_id = 9\n      THEN 'Lighthouse'\n    ELSE 'Others'\n  END AS who,\n"
rows_ = DB.execute("SELECT strftime('%Y-%m', left_on), COUNT(*), SUM(home_station_id = 9) FROM members WHERE left_on IS NOT NULL GROUP BY 1").fetchall()
lig, oth = [r[2] for r in rows_], [r[1] - r[2] for r in rows_]
PICS = {
    "project-plan": ("The plan for the project. The question: why are members leaving? Then four small questions: how many and when, where, who, and what happened there? Then test each explanation, and write the report.",
        title("From one big question to small ones") + note(120, 58, 400, 54, AMBER, "Why are members leaving?") + [arrow("M320 116V138")] + [p for k, (a, b) in enumerate((("When?", "each month"), ("Where?", "each station"), ("Who?", "each plan"), ("What?", "what changed"))) for p in note(16 + k * 154, 146, 146, 90, BLUE, a, b)] + [arrow("M320 240V262")] + note(60, 270, 520, 58, PURPLE, "Test every explanation") + [arrow("M320 332V350")] + note(60, 356, 520, 50, GREEN, "Report: answer, evidence, limits, advice") + foot("Small questions have answers.")),
    "leaving-by-month": ("Members who left in each month from February 2025 to November 2026. In most months, 5 to 19 people left. In April 2026 it was 36, in May 97 and in June 79. The dark part of the columns shows the members of Lighthouse: 22, 77 and 67.",
        title("Members who left, month by month") + [p for k in range(len(lig)) for a, b in ((lig[k], oth[k]),) for p in (f'<rect x="{40 + k * 25.4:.1f}" y="{340 - b * 2.7:.1f}" width="22" height="{b * 2.7:.1f}" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="1.5"/>', f'<rect x="{40 + k * 25.4:.1f}" y="{340 - (a + b) * 2.7:.1f}" width="22" height="{a * 2.7:.1f}" fill="{RED[1]}" stroke="{RED[1]}" stroke-width="1.5"/>')]
        + [f'<path d="M36 340H604" stroke="{LINE}" stroke-width="2"/>', text(40, 364, "Feb 2025", size=16, anchor="start"), text(604, 364, "Nov 2026", size=16, anchor="end"), text(432, 68, "May: 97", size=18, bold=True), text(384, 364, "Apr 2026", size=16), box(60, 90, 22, 22, (RED[1], RED[1]), rx=3, sw=1), text(92, 108, "home station Lighthouse", size=18, anchor="start"), box(60, 122, 22, 22, BLUE, rx=3, sw=1), text(92, 140, "all other home stations", size=18, anchor="start")] + foot("Three months, and one station.")),
    "evidence-table": ("The evidence. Members who left from 13 April to 30 June 2026. Lighthouse: 166 of 300, 55 percent. All other stations: 41 of 1,523, 3 percent. One year before, in the same weeks, Lighthouse had 1.5 percent and the others 1.6 percent.",
        title("Compare with others, and with last year") + [text(20, 84, "13 April to 30 June 2026", size=20, bold=True, anchor="start")] + bars(16, 94, 608, 110, [("Lighthouse", 55.3, RED), ("Others", 2.7, BLUE)], room=120, fmt="{:.1f}% left", top=62) + [text(20, 248, "The same weeks in 2025", size=20, bold=True, anchor="start")] + bars(16, 258, 608, 110, [("Lighthouse", 1.5, RED), ("Others", 1.6, BLUE)], room=120, fmt="{:.1f}% left", top=62) + foot("Only here, and only then.")),
}
P = lambda n: (n, PICS[n][0])

lessons = [
lesson("plan-and-profile", "Plan and Profile", "Turn the manager's question into a plan, and take a first look at the members.",
  learn("The question", """The manager writes: “Something is wrong. Many members have left this year. **Why?** Is it the price of Plus? The bad weather? Do we need new bikes? Please find out. I have a meeting on Friday.”
This is your final project. It has **20 marks**: 5 in this lesson, 8 in the next and 7 in the third. After that comes the final quiz with your certificate.
The number that we need is the **churn rate**. Companies look at it every month, because it costs much more to find a new customer than to keep one.
@""", [T["Churn rate"]], image=P("project-plan")),
  learn("Explanations first", """Before you look at the data, write down what could be the reason. Each one is a **hypothesis**.
@
- **A:** Plus is too expensive.
- **B:** The weather was bad.
- **C:** It always happens at this time of the year.
- **D:** Something happened at one station.
Why now? If you look first, you will find **one** pattern, like it, and stop. With a list, you must test them all.""", [T["Hypothesis"]], remember=REM[1]),
  quiz("Which one is a good hypothesis?", "Members leave because their station was closed", "Members are strange", "Is something wrong?", "We need more members", why="You can test it: compare members of the closed station with the others."),
  quiz("For hypothesis C, which comparison do you need?", "The same months of last year", "Members and visitors", "Red and blue bikes", "Harbour and Castle", why="If it happens every spring, last year must show it too."),
  gaps("Get ready: complete the query for people who left in May 2026.", "SELECT COUNT(*)\nFROM members\nWHERE left_on [[>=]] '2026-05-01'\n  [[AND]] left_on\n    [[<]] '2026-06-01';", ["OR", "=", "LIKE"], "From the first day of May to before the first day of June: 97 people."),
  query("Final Project 1 of 9: profile the members (2 marks)", "Look at the **members** table. Show in one row:\n- the number of people (`people`)\n- how many have left (`have_left`)\n- the first and the last date in `left_on` (`first_date` and `last_date`)", "-- Profile of members", "SELECT COUNT(*) AS people,\n  COUNT(left_on) AS have_left,\n  MIN(left_on) AS first_date,\n  MAX(left_on) AS last_date\nFROM members;", "COUNT(*), COUNT(left_on), MIN(left_on), MAX(left_on)", "Shows the profile of the members table", "Four columns: all people, those who left, and the first and last date.", columns=["people", "have_left", "first_date", "last_date"], project=True),
  query("Final Project 2 of 9: is it true? (3 marks)", "The manager says that **many** have left this year. Check it. For **2025** and **2026**, show the `year`, the number of people who left (`have_left`), and what percentage this is of all 2,000 people (`percent`, 1 decimal place).\n- Use a subquery for the total, not the number 2000.", "-- People who left each year", "SELECT\n  strftime('%Y', left_on)\n    AS year,\n  COUNT(*) AS have_left,\n  ROUND(COUNT(*) * 100.0 /\n    (SELECT COUNT(*)\n      FROM members), 1)\n    AS percent\nFROM members\nWHERE left_on IS NOT NULL\nGROUP BY year;", "WHERE left_on IS NOT NULL, GROUP BY strftime('%Y', left_on), and divide by (SELECT COUNT(*) FROM members).", "Shows both years with the numbers and percentages", "Leave out the people who are still here, and use a subquery for all the members.", columns=["year", "have_left", "percent"], project=True),
  learn("The manager is right", """122 people left in 2025, and 334 in 2026. And 2026 is even a part year. So there really is something to find.
Now you know **that** it happened. In the next lesson, you will ask **when**, **where** and **who**."""),
),
lesson("query-the-data", "Query the Data", "Ask when, where and who, and follow the pattern.",
  learn("When, where, who?", """Good analysts do not guess. They cut the data in different ways and look for the place where the number is much bigger than the rest.
Every cut is one query: by month, by station, by plan. Three of them are your tasks here."""),
  quiz("You cut the data by station and see that Harbour lost 35 members and Museum 10. Is Harbour the problem?", "Not yet: Harbour has many more members, so compare rates", "Yes, 35 is more than 10", "Yes, because Harbour is first", "No, 35 is a small number", why="35 of 312 is 11%, and 10 of 90 is 11%. The rates are the same."),
  query("Final Project 3 of 9: when? (2 marks)", "Count the people who left in each `month` (year and month). Call the number `have_left`, and put the months in order.", "-- When did they leave?", MONTHS, "strftime('%Y-%m', left_on) AS month, WHERE left_on IS NOT NULL, GROUP BY month, ORDER BY month", "Shows the number for every month, in order", "Group by year and month of `left_on`, without the empty values.", order=True, columns=["month", "have_left"], project=True),
  quiz("Look at your result. What stands out?", "April, May and June 2026 are far above the other months", "It gets worse every month", "Every spring is bad", "December is the worst month", why="36, 97 and 79, when most months have 5 to 19. Spring 2025 was normal, so it does not happen every year."),
  query("Final Project 4 of 9: where? (3 marks)", "For each home station, show the `name`, the number of `people` and the churn rate `percent` (the share who have left, 1 decimal place). Put the highest rate first.", "-- Where did they live?", "SELECT s.name,\n  COUNT(*) AS people,\n  ROUND(COUNT(m.left_on)\n    * 100.0 / COUNT(*), 1)\n    AS percent\nFROM members m\nJOIN stations s\n  ON s.station_id\n    = m.home_station_id\nGROUP BY s.name\nORDER BY percent DESC;", "JOIN stations on home_station_id. ROUND(COUNT(m.left_on) * 100.0 / COUNT(*), 1) AS percent.", "Shows the churn rate of each home station, highest first", "Join the home station, work out the share who left, and sort.", order=True, columns=["name", "people", "percent"], needs=["JOIN"], project=True),
  learn("One station", """Lighthouse: 61%. No other station is above 26%. In Section 5, you saw that the trips at Lighthouse fell too. Now put both facts together: when and where.""", code="SELECT\n  strftime('%Y-%m', left_on)\n    AS month,\n  SUM(CASE WHEN\n    home_station_id = 9\n    THEN 1 ELSE 0 END)\n    AS lighthouse,\n  SUM(CASE WHEN\n    home_station_id <> 9\n    THEN 1 ELSE 0 END)\n    AS others\nFROM members\nWHERE left_on >= '2026-01-01'\nGROUP BY month;", after=["Try it and press Run: 22, 77 and 67 people from Lighthouse in three months. The others hardly changed."], image=P("leaving-by-month")),
  query("Final Project 5 of 9: what happened there? (3 marks)", "Look at the trips that **started** at Lighthouse (station **9**) from **1 April to 31 May 2026**. Show each day with trips (`trip_date`) and the date of the day with trips **before** it (`before`), but only where there is a gap of more than **1** day.\n- Steps: the different days, then LAG, then a filter with `julianday(trip_date) - julianday(before) > 1`.", "-- A gap at Lighthouse?\nWITH days AS (\n  SELECT DISTINCT trip_date\n  FROM trips\n  WHERE station_id = 9\n    AND trip_date\n      >= '2026-04-01'\n    AND trip_date\n      < '2026-06-01')\nSELECT * FROM days;", "WITH days AS (\n  SELECT DISTINCT trip_date\n  FROM trips\n  WHERE station_id = 9\n    AND trip_date\n      >= '2026-04-01'\n    AND trip_date\n      < '2026-06-01'),\npairs AS (\n  SELECT trip_date,\n    LAG(trip_date) OVER (\n      ORDER BY trip_date)\n      AS before\n  FROM days)\nSELECT trip_date, before\nFROM pairs\nWHERE julianday(trip_date)\n  - julianday(before) > 1;", "Add a step with LAG(trip_date) OVER (ORDER BY trip_date) AS before. Then keep the rows where the difference of the two julianday values is more than 1.", "Shows the one gap in the trips of Lighthouse", "Put the day before beside each day with `LAG`, and keep only gaps of more than 1 day.", columns=["trip_date", "before"], needs=["LAG"], project=True),
  learn("A closed station", """There were trips on 12 April and again on 25 May, and none between. For **42 days**, nobody took a bike at Lighthouse. You call the station team. “Yes,” they say, “the street was open for building work. We had to close the station.”
Did anybody tell the members? Nobody remembers.""", remember=REM[2]),
  tf("The gap in the trips proves that the closed station was the reason.", False, "It is a strong hint: the right time and the right place. But you must still test the other explanations and compare with the other stations."),
),
lesson("test-and-report", "Test the Claims and Write the Report", "Test every explanation, and write a report that the manager can use on Friday.",
  learn("A fair comparison", """Your hypothesis is D: “Members left because Lighthouse was closed.” To test it, you need a **comparison group**: members of the other stations, in the **same weeks**. They had the same weather, the same prices and the same season.
@
Count only people who were members on 13 April. Then look who left from 13 April to 30 June.
Facts that make your claim stronger or weaker are the **evidence**.
@""", [T["Comparison group"], T["Evidence"]], WINDOW + "SELECT COUNT(*),\n  SUM(has_left)\nFROM there;", ["Try it and press Run: 1,823 people were members on that day, and 207 of them left in these weeks.", "This step is long. Read it slowly: who was there, and who has left?"]),
  query("Final Project 6 of 9: Lighthouse and the others (3 marks)", "Use the step. Show for `Lighthouse` and for `Others` (a column called `who`):\n- the number of `people`\n- the `percent` who left in these weeks (1 decimal place)\n- the `margin` of error in percent (1 decimal place): 196 * SQRT(p * (1 - p) / n), where p is AVG(has_left)", WINDOW + WHO.rstrip("\n").rstrip(",") + "\nFROM there\nGROUP BY who;", WINDOW + WHO + "  COUNT(*) AS people,\n  ROUND(AVG(has_left) * 100,\n    1) AS percent,\n  ROUND(196 * SQRT(\n    AVG(has_left)\n    * (1 - AVG(has_left))\n    / COUNT(*)), 1)\n    AS margin\nFROM there\nGROUP BY who;", "COUNT(*) AS people, ROUND(AVG(has_left) * 100, 1) AS percent, ROUND(196 * SQRT(AVG(has_left) * (1 - AVG(has_left)) / COUNT(*)), 1) AS margin", "Shows both groups with the share and the margin", "Use the column `has_left` of the step. Its average is p.", columns=["who", "people", "percent", "margin"], needs=["SQRT"], project=True),
  learn("Not by chance", """55.3% plus or minus 5.6 at Lighthouse, and 2.7% plus or minus 0.8 at the others. These two ranges are very far apart. This is not chance.
And one year before, in the same weeks, both groups had less than 2%. So it is not the season.""", image=P("evidence-table")),
  query("Final Project 7 of 9: is it the price? (2 marks)", "Test hypothesis A. Compare the two plans **inside** both groups. Show `who`, `plan` and `percent` (1 decimal place), with the same step.", "-- Plans inside both groups\n" + WINDOW, WINDOW + WHO + "  plan,\n  ROUND(AVG(has_left) * 100,\n    1) AS percent\nFROM there\nGROUP BY who, plan;", "Take your query from the last task. Add plan to SELECT and to GROUP BY.", "Shows the four groups with their percentages", "Group by `who` and `plan`.", columns=["who", "plan", "percent"], project=True),
  quiz("Final Project 8 of 9 (1 mark). What about the four explanations?", "D fits the data. A, B and C do not: both plans left, the other stations had the same weather, and last year was normal", "A fits: Plus is too expensive", "B fits: April was wet", "All four are equally likely", why="At Lighthouse, more than half of both plans left. In the other stations, almost nobody did, with the same prices, weather and season.", project=True),
  learn("What a report needs", """The manager has two minutes. Put the answer first:
1. **Answer:** one or two sentences.
2. **Evidence:** the three or four numbers that show it.
3. **Limits:** what you do not know.
4. **Recommendation:** what to do now.
@
@""", [T["Limits"], T["Recommendation"]], remember=REM[3]),
  quiz("Final Project 9 of 9 (1 mark). Which report do you send?", "Most of these members left because Lighthouse was closed for 42 days. 55% of its members left from April to June, but only 3% elsewhere. We did not ask them why. Write to them, offer a free month, and tell members early before a station closes.", "Members leave because of many reasons. We should look at more data next year.", "456 members left. The churn rate is 22.8%. The query has 14 lines and uses BETWEEN.", "Lighthouse is a bad station. We should close it for ever.", why="The first report has the answer, the evidence, a limit and a recommendation. It is a claim with very strong evidence, and it says honestly that nobody was asked.", project=True),
  learn("A model report", """**To:** the manager. **About:** members who left in 2026

**Answer.** Lighthouse was closed from 13 April to 24 May 2026. Most of the extra members who left this year lived near this station.
**Evidence.**
- 166 of the 300 Lighthouse members left from 13 April to 30 June: 55%. At the other stations, 41 of 1,523 did: 3%.
- In the same weeks of 2025, both groups were under 2%.
- Basic and Plus members left in the same way, so the price is not the reason.
**Limits.** We did not ask people why they left. The data does not show if they were told about the building work.
**Recommendation.** Write to the 166 people and offer a free month. Before the next closing, tell members early and put bikes nearby.

Now add up your marks: the final project has **20**. 16 or more is excellent. With 10 or more, you can be proud. With fewer, look at the lessons again and try once more."""),
),
]
fq = lambda *a, **k: quiz(*a, **k)
final = lesson("final-quiz-and-certificate", "Final Quiz, Certificate and What Next", "Show what you have learned, print your certificate and choose your next course.",
  learn("What you can do now", """You started with `SELECT * FROM trips;`. Now you can:
- ask a database questions with joins, groups, named steps and windows
- clean messy data, and check every step
- describe data with the median, quartiles and the standard deviation
- say how sure you are, and judge if a claim is true, false or not proven
Twelve questions are left. Good luck!"""),
  fq("Which part of a query filters groups?", "HAVING", "WHERE", "ORDER BY", "LIMIT", why="WHERE filters rows before the groups are made."),
  fq("A report must show all 11 stations, also those with no trips. What do you need?", "stations LEFT JOIN trips", "stations JOIN trips", "trips LEFT JOIN stations", "UNION ALL", why="The complete list is the left table."),
  fq("After a join, the total is 400 times too big. Why?", "The join repeats each row for every match", "The numbers are stored as text", "NULL is counted", "The database is slow", why="Check the rows before and after, and do not add up a repeated number."),
  fq("COUNT(plan) gives 59 and COUNT(*) gives 68. What does it mean?", "9 rows have no plan (NULL)", "9 plans are there twice", "There are 59 kinds of plan", "9 rows are wrong", why="COUNT with a column leaves out NULL."),
  fq("Which one gives the value of the month before?", "LAG(trips) OVER (ORDER BY month)", "RANK() OVER (ORDER BY month)", "SUM(trips) OVER (ORDER BY month)", "MIN(month)", why="LAG looks one row back."),
  fq("House prices have a long tail on the right. Which number describes a normal house best?", "The median", "The mean", "The maximum", "The standard deviation", why="A few very expensive houses pull the mean up."),
  fq("Q1 is 10, and Q3 is 30. Where is the upper fence for outliers?", "60", "50", "45", "40", why="The IQR is 20. 30 + 1.5 * 20 = 60."),
  fq("You ask 1,000 people in a sports shop if they do sport. What is the problem?", "The sample is biased", "The sample is too small", "The margin of error is 0", "There is no problem", why="In a sports shop, you meet more people who do sport. More answers do not repair this."),
  fq("60%, plus or minus 4%. What is the 95% confidence interval?", "56% to 64%", "58% to 62%", "60% to 64%", "95% to 100%", why="Subtract and add the margin."),
  fq("Ice cream sales and swimming accidents go up together. Why?", "Hot weather changes both", "Ice cream is dangerous", "Accidents make people hungry", "r is wrong", why="The hot weather is a confounder. A correlation is not a cause."),
  fq("A share goes from 50% to 60%. What is right?", "10 percentage points, or 20 percent more", "10 percent more", "20 percentage points more", "60 percent more", why="60 - 50 = 10 points, and 10 / 50 = 20 percent."),
  fq("What is in the middle of a star schema?", "The fact table", "The dimension tables", "The staging table", "The lake", why="The facts are in the middle, and the dimensions describe them."),
  gaps("One last query: the 3 best stations of every month. Complete it.", "WITH counts AS (\n  SELECT station_id,\n    strftime('%Y-%m',\n      trip_date) AS month,\n    COUNT(*) AS n\n  FROM trips\n  GROUP BY station_id, month),\nranked AS (\n  SELECT *, [[RANK()]] OVER (\n    [[PARTITION BY]] month\n    ORDER BY n DESC) AS place\n  FROM counts)\nSELECT *\nFROM ranked\n[[WHERE]] place <= 3;", ["GROUP BY", "HAVING", "LAG()"], "Count, rank, keep. Three steps, and a hard question has an answer."),
  learn("What next?", """You have finished Data Analysis Intermediate. Here are some ideas:
- [SQL Basic](../sql-course/index.html): more practice with SQL, and how to add, change and delete data.
- [Python Basic](../python-course/index.html): learn to program. The next level of Data Analysis uses Python.
- [Excel Basic](../excel-course/index.html): build and format spreadsheets for your reports.
- [Data Analysis Basic](../data-course/index.html): look again at charts and dashboards for your results.
**Data Analysis Advanced**, with Python and pandas, is planned.
Keep going with your own data: your steps, your music, your team. Ask one good question, and answer it honestly."""),
)
final |= {"certificate": True, "certificate_text": "and can find answers in a database, check them with statistics and report them honestly."}
lessons.append(final)

C = lambda *w: [T[x] for x in w]
notes = {"title": "Section 10 notes: Final Project",
 "summary": "Notes for the final project: plan a question, look for the pattern in time, place and people, compare with a fair group, and write a report with evidence, limits and a recommendation.",
 "concepts": [
  concept("plan", "plan-and-profile", "Plan the project", "A big question needs a plan: small questions, several explanations and a first look at the data. The **churn rate** is the share of customers who leave.", C("Churn rate", "Hypothesis"),
    ["Write the big question in one sentence.", "Write three or four explanations that you can test.", "Profile the tables.", "Check if the problem is real."], [P("project-plan")],
    ("who is still here?", "Click **Try it** and press Run.", "SELECT COUNT(*) AS people,\n  SUM(CASE WHEN\n    left_on IS NULL\n    THEN 1 ELSE 0 END)\n    AS still_here\nFROM members;", ["1,544 of the 2,000 are still members."]),
    [("Start with the first idea, and look only for facts that fit", "You will find some, even if the idea is wrong.", "Write down several ideas, and test each one."), ("“Many have left.”", "How many, and compared with what?", "“334 have left in 2026, and 122 in 2025.”")], REM[1],
    ("Easy", "New members", "Count the people who joined in each year.", "-- New members", "SELECT\n  strftime('%Y', joined)\n    AS year, COUNT(*)\nFROM members\nGROUP BY year;", ["2022 is a part year. Nobody joined after December 2025 in this data."]),
    ("Medium", "How long did they stay?", "For the people who left, show the average number of days between joined and left_on. Use julianday.", "-- Days as a member", "SELECT AVG(\n  julianday(left_on)\n  - julianday(joined)) AS days\nFROM members\nWHERE left_on IS NOT NULL;", ["julianday turns a date into a number of days, so you can subtract."]),
    ("Challenge", "Members at the start of each year", "How many people were members on 1 January 2025, and how many on 1 January 2026?", "-- Members on two days", "SELECT\n  SUM(CASE WHEN\n    joined <= '2025-01-01'\n    AND (left_on IS NULL OR\n      left_on > '2025-01-01')\n    THEN 1 ELSE 0 END)\n    AS start_2025,\n  SUM(CASE WHEN\n    joined <= '2026-01-01'\n    AND (left_on IS NULL OR\n      left_on > '2026-01-01')\n    THEN 1 ELSE 0 END)\n    AS start_2026\nFROM members;", ["A member on a day has joined before it and has not left yet."])),
  concept("pattern", "query-the-data", "Find the pattern", "Cut the data by time, place and people. Look for the cut where one group is very different.", C("Churn rate"),
    ["When? Count for each month.", "Where? Work out the rate for each station.", "Who? Compare the plans inside each place.", "What changed there? Look at the days."], [P("leaving-by-month")],
    ("Lighthouse, month by month", "Click **Try it** and press Run. Then change 9 to 6.", "SELECT\n  strftime('%Y-%m', left_on)\n    AS month, COUNT(*)\nFROM members\nWHERE home_station_id = 9\n  AND left_on IS NOT NULL\nGROUP BY month;", ["22, 77 and 67 people in April, May and June 2026."]),
    [("“Harbour lost 35 members, and Museum only 10.”", "Harbour has more members. The rates are the same.", "“Both lost 11 percent.”"), ("GROUP BY left_on", "Almost every day is a group of its own.", "GROUP BY strftime('%Y-%m', left_on)")], REM[2],
    ("Easy", "Trips at Lighthouse", "Count the trips from station 9 in each month of 2026.", "-- Trips at Lighthouse", "SELECT\n  strftime('%Y-%m',\n    trip_date) AS month,\n  COUNT(*) AS trips\nFROM trips\nWHERE station_id = 9\n  AND trip_date\n    >= '2026-01-01'\nGROUP BY month;", ["April and May are very low, and the summer is weaker than before."]),
    ("Medium", "Where did they ride?", "Where did the members of Lighthouse start their trips from 13 April to 24 May 2026? Show station_id and trips.", "-- Trips while it was closed", "SELECT t.station_id,\n  COUNT(*) AS trips\nFROM trips t\nJOIN members m\n  ON m.member_id\n    = t.member_id\nWHERE m.home_station_id = 9\n  AND t.trip_date\n    BETWEEN '2026-04-13'\n    AND '2026-05-24'\nGROUP BY t.station_id\nORDER BY trips DESC;", ["They used other stations, such as Park, University and Beach."]),
    ("Challenge", "Other gaps?", "Is there another station with a day without trips in 2026? Count the different days with trips for each station.", "-- Days with trips", "SELECT station_id,\n  COUNT(DISTINCT trip_date)\n    AS days\nFROM trips\nWHERE trip_date\n  >= '2026-01-01'\nGROUP BY station_id;", ["The other stations have trips on almost all of the 334 days. Lighthouse has at least 42 days less."])),
  concept("report", "test-and-report", "Test and report", "Test every explanation with a **comparison group**. Then write the answer, the **evidence**, the **limits** and the **recommendation**.", C("Comparison group", "Evidence", "Limits", "Recommendation"),
    ["Choose a group that is similar, but where the thing did not happen.", "Compare rates in the same weeks, with margins.", "Test the other explanations inside both groups.", "Write the report: answer first."], [P("evidence-table")],
    ("one year before", "Click **Try it** and press Run.", "WITH there AS (\n  SELECT home_station_id,\n    CASE WHEN left_on\n      BETWEEN '2025-04-13'\n      AND '2025-06-30'\n      THEN 100.0 ELSE 0 END\n      AS has_left\n  FROM members\n  WHERE joined < '2025-04-13'\n    AND (left_on IS NULL\n    OR left_on\n      >= '2025-04-13'))\nSELECT\n  home_station_id = 9\n    AS lighthouse,\n  AVG(has_left) AS percent\nFROM there\nGROUP BY lighthouse;", ["About 1.5 percent in both groups. In 2025, Lighthouse was a normal station."]),
    [("“It is proven that the closing was the reason.”", "Nobody asked the people, and it was not an experiment.", "“All the evidence points to the closing.”"), ("Start the report with your queries", "The manager needs the answer, not the way.", "Answer, evidence, limits, recommendation.")], REM[3],
    ("Easy", "Still here", "How many members of Lighthouse are still members?", "-- Still at Lighthouse", "SELECT COUNT(*)\nFROM members\nWHERE home_station_id = 9\n  AND left_on IS NULL;", ["125 people. Keep them happy!"]),
    ("Medium", "The other suburbs", "Compare the churn rate of the Suburb stations without Lighthouse with the Centre.", "-- Without Lighthouse", "SELECT s.area,\n  ROUND(COUNT(m.left_on)\n    * 100.0 / COUNT(*), 1)\n    AS percent\nFROM members m\nJOIN stations s\n  ON s.station_id\n    = m.home_station_id\nWHERE s.station_id <> 9\nGROUP BY s.area;", ["The Suburb is still higher than the Centre. That would be a good next project."]),
    ("Challenge", "A list for the letter", "Show the member_id, the plan and left_on of the people from Lighthouse who left from 13 April to 30 June 2026, in the order of left_on.", "-- List for the letter", "SELECT member_id, plan,\n  left_on\nFROM members\nWHERE home_station_id = 9\n  AND left_on\n    BETWEEN '2026-04-13'\n    AND '2026-06-30'\nORDER BY left_on;", ["166 people. Your analysis ends with something that somebody can do."])),
 ]}

if __name__ == "__main__":
    finish(10, lessons, notes)
