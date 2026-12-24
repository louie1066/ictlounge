"""Builds content/sql-course-3/section-7.json (SQL Advanced, Section 7 Faster Queries). Run: python3 scripts/make_sql3_section7.py
Same pattern as make_sql3_section6.py. Lessons 1 and 4 use "shop-large" (read only). Lessons 2, 3 and most of the project use
"shop-visits": the visits table made by js/sql-worker.js (1,000,000 rows, 250,000 on phones, 20,000 when a task is marked), so no text
states a row count or a time. All editors on a page share that table, so code that shows a plan drops the indexes first.
Diagrams: scripts/make_sql3_diagrams.py (section_7). Notes: scripts/make_sql3_notes7.py.
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sql2_section5 as s5   # noqa: E402
import make_sql2_section7 as v7   # noqa: E402
import make_sql2_section8 as s8   # noqa: E402
from make_sql2_section7 import VISITS, visits_db, mark, has_index, index, run   # noqa: E402
from make_sql2_section5 import uses   # noqa: E402
from make_sql3_section1 import LARGE, L, RUNS, same, need, quiz, predict, fill, task, builder, TRY, check_lines, save   # noqa: E402


def use(name):
    """run() and mark() start from this database"""
    s5.fk_db = visits_db if name == VISITS else s8.big


ALT7 = {
    "plan": "A query plan with four lines, read from the top. SCAN i reads every row of order_items. SEARCH g finds each game by its primary key. USE TEMP B-TREE FOR GROUP BY groups the rows. USE TEMP B-TREE FOR ORDER BY sorts the result.",
    "two": "A two-column index on game_id and then visit_date. The list is sorted by game first. All the rows for game 77 are together, and inside that block the dates are in order.",
    "order": "Column order matters. With an index on game_id and visit_date, a search for game_id 77 jumps to one block. A search for one date alone cannot jump, because that date is spread through every game, so the whole table is read.",
    "function": "A function stops an index. On the left, strftime changes every date before it is compared, so every row is read. On the right, the column is left on its own between a start date and an end date, so the database jumps to the start and stops at the end.",
    "rewrite": "Two ways to count orders for each customer. The correlated subquery reads the orders table once for every customer. The LEFT JOIN with GROUP BY matches customers and orders, then counts each group. Both give the same rows.",
    "fix": "How to fix a slow report in four steps: read the plan, change one thing, read the plan again, then check that the answer is still right.",
}

# Key word cards, as approved by Mark (25 Dec 2026).
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}   # noqa: E731
T7 = {c["word"]: c for c in [
    _c("Join order", "The order the database reads the tables in.", "SCAN i, then SEARCH g", "SCAN i"),
    _c("Temporary B-tree", "A temporary sorted list the database builds to group or sort rows.", "USE TEMP B-TREE FOR ORDER BY", "TEMP B-TREE"),
    _c("Automatic index", "A short-lived index the database builds by itself for one query.", "USING AUTOMATIC COVERING INDEX", "AUTOMATIC"),
    _c("Two-column index", "One index sorted by a first column, then by a second.", "ON visits (game_id, visit_date)", "(game_id, visit_date)"),
    _c("Column order", "Which column comes first in an index.", "game_id first, then visit_date", "game_id first"),
    _c("Covering index", "An index that holds every column the query needs.", "USING COVERING INDEX", "COVERING INDEX"),
    _c("Function on a column", "A function that changes a value before it is compared.", "strftime('%Y-%m', visit_date)", "visit_date"),
    _c("Range search", "Finds values from a start point up to an end point.", "visit_date >= '2026-11-01'", ">="),
    _c("Correlated subquery", "A subquery that uses a value from the outer row.", "o.customer_id = c.customer_id", "c.customer_id"),
    _c("Rewrite", "To write a query a new way that gives the same answer.", "subquery to LEFT JOIN", "LEFT JOIN"),
    _c("Same-answer check", "Comparing the old and new results to be sure they match.", "old EXCEPT new: no rows", "EXCEPT"),
    _c("Slow report", "A report that takes too long because of how it is asked.", "every row read for one month", "every row read"),
]}

# Remember boxes, as approved by Mark (25 Dec 2026).
REM7 = {
    1: ["Read the plan one line at a time.", "The first table line is the table read first.", "TEMP B-TREE means extra work to group or sort."],
    2: ["Put the column you match with = first.", "An index on (game_id, visit_date) does not help a search on visit_date alone.", "The right index can also remove a sorting step."],
    3: ["A function around a column stops a normal index from helping.", "For a month, use &gt;= the first day and &lt; the first day of the next month.", "In this database, LIKE '2026-11%' reads the whole table too."],
    4: ["A correlated subquery can run once for every outer row.", "A JOIN with GROUP BY can often do the same job faster.", "Use LEFT JOIN so rows with no match stay in.", "Check that both queries give the same answer."],
    5: ["Read the plan first.", "Change one thing, then read the plan again.", "A faster query must still give the right answer."],
}

# ---------- Code used more than once ----------
PLAN = L("EXPLAIN QUERY PLAN")
NAMES = ("visits_game", "visits_game_date", "visits_date")


def drop(*names):
    return [x for n in names for x in L("DROP INDEX IF EXISTS", f"  {n};")]


CLEAR = drop(*NAMES)
IGAME = index("visits_game", "game_id")
ITWO = L("CREATE INDEX visits_game_date", "ON visits (", "  game_id, visit_date);")
IDATE = index("visits_date", "visit_date")
SOLD = L("SELECT g.title,", "  SUM(i.quantity) AS sold", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "GROUP BY g.title", "ORDER BY sold DESC;")


def visits(cols, *where):
    return L(f"SELECT {cols} FROM visits", *where)


LATEST = visits("visit_date", "WHERE game_id = 77", "ORDER BY visit_date DESC;")
MONTHF = L("WHERE strftime('%Y-%m',", "  visit_date) = '2026-11';")
MONTHR = L("WHERE visit_date", "    >= '2026-11-01'", "  AND visit_date", "    < '2026-12-01';")
SUBQ = L("SELECT c.customer_id,", "  c.first_name,", "  (SELECT COUNT(*)", "   FROM orders AS o", "   WHERE o.customer_id", "     = c.customer_id)", "    AS total", "FROM customers AS c", "WHERE c.customer_id <= 200", "ORDER BY c.customer_id")
JOINQ = L("SELECT c.customer_id,", "  c.first_name,", "  COUNT(o.order_id) AS total", "FROM customers AS c", "LEFT JOIN orders AS o", "ON o.customer_id", "  = c.customer_id", "WHERE c.customer_id <= 200", "GROUP BY c.customer_id", "ORDER BY c.customer_id")
semi = lambda q: q[:-1] + [q[-1] + ";"]   # noqa: E731
deep = lambda q: ["  " + x for x in q]   # noqa: E731
CHECK = L("WITH old_way AS (", *deep(SUBQ), "),", "new_way AS (", *deep(JOINQ), ")", "SELECT * FROM old_way", "EXCEPT", "SELECT * FROM new_way;")

AGAIN = "The DROP INDEX lines clear away your last try, so you can run the code again."
DETAIL = "Look at the last column, <strong>detail</strong>."
EXPLAIN = need("EXPLAIN QUERY PLAN")
# a function on the date gives the same rows, so the code must also have a start and an end joined by AND
RANGE = uses("AND", "Has a start date and an end date", "Give a start date and an end date, with no function around <code>visit_date</code>.", n=2)

lessons = []
learn, lesson = builder(T7, ALT7, REM7, lessons)

# ---------- Lesson 1 ----------
CITY = L("SELECT city,", "  COUNT(*) AS total", "FROM customers", "GROUP BY city;")
lesson("reading-a-longer-plan", "Reading a Longer Plan",
 "Read a plan with several lines, and find the steps that make the database do extra work.",
 learn("More than one line",
   "<p>In SQL Intermediate you read plans with one line. A query with a join, a group and a sort gives a longer plan.</p>"
   "<p>This report shows how many copies of each game were sold. Ask for its plan.</p>",
   code=L(*PLAN, *SOLD), after=[TRY + ". " + DETAIL, "There are four lines. Each line is one job that the database will do."]),
 learn("Read from the top",
   "<p>Read one line at a time. The first table line is the table that is read first. This is called the <strong>join order</strong>.</p><!--term-->"
   "<p><code>SCAN i</code> reads every order item. Then <code>SEARCH g</code> finds the game for each one by its primary key. The letters <code>i</code> and <code>g</code> are the short names from the query.</p>",
   ["Join order"], pic=("sql3-long-plan", "plan"), cheat=[("SCAN i\nSEARCH g USING ...", "The first table line is the table read first.")]),
 learn("A sorted list for one query",
   "<p>To group or sort rows, the database often builds a <strong>temporary B-tree</strong>. It is a sorted list that is thrown away when the query ends.</p><!--term-->"
   "<p>A B-tree is the shape that databases use to keep a list in order. Indexes are B-trees too.</p>",
   ["Temporary B-tree"], code=L(*PLAN, *CITY), after=[TRY + ". The plan has a <code>SCAN</code> line and a <code>USE TEMP B-TREE FOR GROUP BY</code> line."],
   cheat=[("USE TEMP B-TREE FOR ORDER BY", "Extra work to sort the rows.")]),
 learn("An index you did not make",
   "<p>Sometimes the database sees that an index would help, and there is none. So it builds one for this query only. This is an <strong>automatic index</strong>.</p><!--term-->",
   ["Automatic index"], code=L(*PLAN, *semi(JOINQ)),
   after=[TRY + ". Find the line with <code>AUTOMATIC COVERING INDEX</code>.", "A <code>BLOOM FILTER</code> line may show too. It is a quick first check, and you do not need it here.",
          "Building the index takes time on every run. If a query runs often, a real index can be better."], rem=1),
 learn("If you use MySQL or SQL Server",
   "<ul><li><strong>MySQL:</strong> write <code>EXPLAIN</code> before the query. It shows a table with one row for each table in the query.</li>"
   "<li><strong>SQL Server:</strong> in SQL Server Management Studio, show the <strong>execution plan</strong>. It is drawn as boxes and arrows.</li></ul>"),
 quiz("A plan starts with SCAN o, then SEARCH c. Which table is read first?", ["The table with the short name o", "The table with the short name c", "Both at the same moment", "The one first in the alphabet"], "The first table line is the table read first."),
 quiz("What does USE TEMP B-TREE FOR ORDER BY tell you?", ["The database must sort the rows itself", "The table has been deleted", "An index was used to sort the rows", "The query has a mistake"], "It builds a sorted list for this query, which is extra work."),
 predict("Predict: what does this code show?", L(*PLAN, "SELECT title FROM games", "ORDER BY title;"), ["The steps of the query", "The titles in A to Z order", "The number of games", "An error"], "EXPLAIN QUERY PLAN shows the plan. It does not show the rows."),
 fill("Complete the code to see the plan of this query.", L("[[EXPLAIN]] QUERY", "  [[PLAN]]", "SELECT * FROM games", "ORDER BY price;"), ["SHOW", "LIST", "SCAN"], "The three words are EXPLAIN QUERY PLAN."),
 task("Spot the bug: rows, not a plan", "<p>You want the <strong>plan</strong> of this report, but the code shows the rows. Add what is missing.</p>",
   L("-- Show the plan", *SOLD), "Write EXPLAIN QUERY PLAN on the line above SELECT.",
   [same("Shows the plan of the report", "Put <code>EXPLAIN QUERY PLAN</code> in front of the query, and do not change the query."), EXPLAIN, RUNS],
   L("-- Show the plan", *PLAN, *SOLD)),
 task("Your turn: remove the sort", "<p>This plan has two temporary B-trees. The shop does not need the games in order of sales. Change the query so that it does <strong>not sort</strong>, then look at the plan.</p>",
   L(*PLAN, *SOLD), "Take out the ORDER BY line. Keep a semicolon at the end of the GROUP BY line.",
   [same("The plan has no sorting step for ORDER BY", "Take out <code>ORDER BY</code> only, and keep the rest of the query."), EXPLAIN, RUNS],
   L(*PLAN, *SOLD[:-2], "GROUP BY g.title;")),
 task("Your turn: ask about your own query", "<p>Show the plan for a query that lists every <strong>title</strong> in <code>games</code> in order of <strong>price</strong>, the cheapest first.</p>",
   L("-- The plan for games by price"), "EXPLAIN QUERY PLAN SELECT title FROM games ORDER BY price;",
   [same("Shows the plan for titles in price order", "Select <code>title</code> from <code>games</code>, and order by <code>price</code>."), EXPLAIN, need("ORDER BY"), RUNS],
   L("-- The plan for games by price", *PLAN, "SELECT title FROM games", "ORDER BY price;")),
 db=LARGE)

# ---------- Lesson 2 ----------
lesson("an-index-on-two-columns", "An Index on Two Columns",
 "Make one index on two columns, choose which column goes first, and remove a sorting step.",
 learn("Found, but not sorted",
   "<p>The website shows the visits to one game, the newest first. An index on <code>game_id</code> finds the rows. What about the order?</p>",
   code=L(*CLEAR, *IGAME, *PLAN, *LATEST), after=[TRY + ". The plan says <code>SEARCH</code>, but then <code>USE TEMP B-TREE FOR ORDER BY</code>.", "The index finds the rows. Then the database must still sort them by date.", AGAIN]),
 learn("Two columns in one index",
   "<p>A <strong>two-column index</strong> is sorted by the first column. Rows with the same first value are then sorted by the second column.</p><!--term-->"
   "<p>It is like a class list sorted by family name, and then by first name.</p>",
   ["Two-column index"], pic=("sql3-two-column", "two"), code=L(*CLEAR, *ITWO, *PLAN, *LATEST),
   after=[TRY + ". The sorting line has gone.", "The dates for game 77 are already in order inside the index."],
   cheat=[("CREATE INDEX name\nON visits (game_id, visit_date);", "Sorted by game, then by date.")]),
 learn("Which column goes first?",
   "<p><strong>Column order</strong> matters. This index starts with <code>game_id</code>. What if you search by date alone?</p><!--term-->",
   ["Column order"], pic=("sql3-column-order", "order"), code=L(*CLEAR, *ITWO, *PLAN, *visits("*", "WHERE visit_date", "  = '2026-11-01';")),
   after=[TRY + ". The plan says <code>SCAN visits</code>. Every row is read.", "The dates are in order only inside each game.", "A search on <code>game_id</code> alone can still use this index, because that column is first."]),
 learn("Everything is in the index",
   "<p>If the index holds every column that the query needs, the database does not have to open the table. This is a <strong>covering index</strong>.</p><!--term-->",
   ["Covering index"], code=L(*CLEAR, *ITWO, *PLAN, *visits("visit_date", "WHERE game_id = 77;")),
   after=[TRY + ". The plan says <code>USING COVERING INDEX</code>.", "Change <code>visit_date</code> to <code>*</code>. Now the word COVERING is gone, because <code>customer_id</code> is not in the index."], rem=2),
 quiz("An index is on (game_id, visit_date). Which search cannot use it to jump to the rows?", ["WHERE visit_date = '2026-05-01'", "WHERE game_id = 5", "WHERE game_id = 5 AND visit_date = '2026-05-01'", "WHERE game_id = 5 ORDER BY visit_date"], "The first column is game_id, and this search does not use it."),
 quiz("A query often asks for WHERE customer_id = 9 ORDER BY visit_date. Which index fits best?", ["(customer_id, visit_date)", "(visit_date, customer_id)", "(visit_date)", "(game_id, visit_date)"], "Put the column matched with = first, then the column to sort by."),
 predict("Predict: with an index on (game_id, visit_date), will this plan have a TEMP B-TREE line?",
   L(*CLEAR, *ITWO, *PLAN, *visits("visit_date", "WHERE game_id = 5", "ORDER BY visit_date;")), ["No", "Yes", "Only on a phone", "It gives an error"], "Inside game 5, the dates are already in order."),
 fill("Complete the index. It is for searches on customer_id, sorted by date.",
   L("CREATE INDEX visits_cust_date", "[[ON]] visits (", "  [[customer_id]],", "  [[visit_date]]);"), ["game_id", "visit_id", "FROM"], "The column matched with = goes first, and the column to sort by goes second."),
 task("Spot the bug: the wrong way round", "<p>This index should help the search for game 77, but the plan still says it reads everything. Fix the index.</p><ul><li>" + AGAIN + "</li></ul>",
   L(*CLEAR, "CREATE INDEX visits_game_date", "ON visits (visit_date,", "  game_id);", *PLAN, *LATEST), "Which column is matched with = in WHERE? Put that one first.",
   [has_index("game_id"), same("The plan searches by game, with no sorting step", "Put <code>game_id</code> first and <code>visit_date</code> second. Keep the name visits_game_date."), RUNS],
   L(*CLEAR, *ITWO, *PLAN, *LATEST)),
 task("Your turn: make the sort go", "<p>Make an index called <strong>visits_game_date</strong> so that this plan has <strong>no</strong> sorting step.</p>",
   L(*CLEAR, "-- Make the index", "", *PLAN, *visits("visit_date", "WHERE game_id = 250", "ORDER BY visit_date;")), "CREATE INDEX visits_game_date ON visits (game_id, visit_date);",
   [has_index("game_id"), same("The plan searches the index, with no sorting step", "Index <code>game_id</code> first, then <code>visit_date</code>."), RUNS],
   L(*CLEAR, "-- Make the index", *ITWO, "", *PLAN, *visits("visit_date", "WHERE game_id = 250", "ORDER BY visit_date;"))),
 task("Your turn: ask for less", "<p>Change the query so that its plan says <code>COVERING INDEX</code>. The report needs only the <strong>visit_date</strong>.</p>",
   L(*CLEAR, *ITWO, *PLAN, *visits("*", "WHERE game_id = 42;")), "Change * to visit_date.",
   [same("The plan uses a covering index", "Select only <code>visit_date</code>."), EXPLAIN, RUNS],
   L(*CLEAR, *ITWO, *PLAN, *visits("visit_date", "WHERE game_id = 42;"))),
 db=VISITS)

# ---------- Lesson 3 ----------
lesson("functions-that-stop-an-index", "Functions That Stop an Index",
 "See why a function in WHERE makes the database read every row, and write a date range instead.",
 learn("An index that does nothing",
   "<p>There is an index on <code>visit_date</code>. This query asks for November 2026.</p>"
   "<p><code>strftime()</code> is a <strong>function on a column</strong>. It changes each date before it is compared.</p><!--term-->",
   ["Function on a column"], code=L(*CLEAR, *IDATE, *PLAN, *visits("*", *MONTHF)),
   after=[TRY + ". The plan says <code>SCAN visits</code>.", "The index is sorted by the full date, not by the answer of the function. So the database must work out every row.", AGAIN]),
 learn("Leave the column alone",
   "<p>Ask for a start and an end, and leave the column on its own. This is a <strong>range search</strong>.</p><!--term-->"
   "<p>Use <code>&gt;=</code> for the first day of the month, and <code>&lt;</code> for the first day of the next month. Then you do not need to know how many days the month has.</p>",
   ["Range search"], pic=("sql3-function-stops", "function"), code=L(*CLEAR, *IDATE, *PLAN, *visits("*", *MONTHR)),
   after=[TRY + ". The plan says <code>SEARCH</code>, using the index."], cheat=[("WHERE d >= '2026-11-01'\n  AND d < '2026-12-01'", "A whole month, with no function.")]),
 learn("The same count, less work",
   "<p>Both ways must count the same visits. Run the two queries and look at the answers.</p>",
   code=L(*CLEAR, *IDATE, "SELECT", "  (SELECT COUNT(*) FROM visits", "   WHERE strftime('%Y-%m',", "     visit_date) = '2026-11')", "    AS old_way,", "  (SELECT COUNT(*) FROM visits", "   WHERE visit_date", "       >= '2026-11-01'", "     AND visit_date", "       < '2026-12-01')", "    AS new_way;"),
   after=[TRY + ". The two numbers are the same."]),
 learn("LIKE and SUBSTR",
   "<p>Other ways of picking the month have the same problem. <code>SUBSTR()</code> is a function, so the plan is <code>SCAN</code>.</p><p>In this database, <code>LIKE '2026-11%'</code> reads the whole table too.</p>",
   code=L(*CLEAR, *IDATE, *PLAN, *visits("*", "WHERE visit_date", "  LIKE '2026-11%';")), after=[TRY + ". The plan says <code>SCAN visits</code>."], rem=3),
 learn("If you use MySQL or SQL Server",
   "<p>A function around a column can stop a normal index there too. But both can often use an index for <code>LIKE '2026-11%'</code> on a text column, because the pattern does not start with <code>%</code>.</p>"),
 quiz("Why can a normal index not help WHERE strftime('%Y', visit_date) = '2025'?", ["The function changes the value first", "The year is written in quotes", "An index works only on numbers", "COUNT stops all indexes"], "The index holds the dates, not the answers of the function."),
 quiz("Which WHERE line finds all of June 2026 with a range?", ["d >= '2026-06-01' AND d < '2026-07-01'", "d > '2026-06-01' AND d < '2026-06-30'", "d >= '2026-06-01' AND d < '2026-06-30'", "d LIKE '2026-06%'"], "Start on the first day, and stop before the first day of July."),
 predict("Predict: there is an index on visit_date. What will the plan say?",
   L(*CLEAR, *IDATE, *PLAN, *visits("*", "WHERE SUBSTR(visit_date,", "  1, 4) = '2026';")), ["SCAN visits", "SEARCH visits", "No plan at all", "An error"], "SUBSTR is a function around the column, so every row is read."),
 fill("Complete the range for March 2026.", L("SELECT COUNT(*) FROM visits", "WHERE visit_date", "    [[>=]] '2026-03-01'", "  AND visit_date", "    [[<]]", "    '[[2026-04-01]]';"), ["=", "<=", "2026-03-31"], "From the first day of March, up to but not including 1 April."),
 task("Spot the bug: one day missing", "<p>This should count all of <strong>November 2026</strong>, but it misses the last day. Fix it.</p>",
   L(*CLEAR, *IDATE, "SELECT COUNT(*) FROM visits", "WHERE visit_date", "    >= '2026-11-01'", "  AND visit_date", "    < '2026-11-30';"), "The end of the range should be the first day of the next month.",
   [same("Counts every day of November", "Use <code>&lt; '2026-12-01'</code> for the end."), RUNS],
   L(*CLEAR, *IDATE, "SELECT COUNT(*) FROM visits", *MONTHR)),
 task("Your turn: free the date", "<p>Rewrite the WHERE part as a <strong>range</strong>, so that the plan says <code>SEARCH</code>.</p>",
   L(*CLEAR, *IDATE, *PLAN, *visits("*", *MONTHF)), "Use visit_date >= '2026-11-01' AND visit_date < '2026-12-01'.",
   [same("The plan searches the index", "Leave <code>visit_date</code> on its own, and give a start and an end."), EXPLAIN, RUNS],
   L(*CLEAR, *IDATE, *PLAN, *visits("*", *MONTHR))),
 task("Your turn: a whole year", "<p>Count the visits in <strong>2025</strong> with a range. Do not use a function.</p>",
   L(*CLEAR, *IDATE, "-- Count 2025"), "SELECT COUNT(*) FROM visits WHERE visit_date >= '2025-01-01' AND visit_date < '2026-01-01';",
   [same("Counts all the visits in 2025", "Start on 1 January 2025, and stop before 1 January 2026."), uses("AND", "Has a start date and an end date", "Give a start date and an end date, with no function around <code>visit_date</code>."), RUNS],
   L(*CLEAR, *IDATE, "-- Count 2025", "SELECT COUNT(*) FROM visits", "WHERE visit_date", "    >= '2025-01-01'", "  AND visit_date", "    < '2026-01-01';")),
 db=VISITS)

# ---------- Lesson 4 ----------
TOTAL = same("Shows each customer with the right number of orders", "Show <code>customer_id</code>, <code>first_name</code> and the number of orders, for customers 1 to 200, in order.")
lesson("rewrite-a-slow-query", "Rewrite a Slow Query",
 "Swap a subquery that runs again and again for a join, and check that the answer is the same.",
 learn("One query inside each row",
   "<p>The shop wants the number of orders for each of its first 200 customers.</p>"
   "<p>The query in brackets uses <code>c.customer_id</code> from the row outside it. This is a <strong>correlated subquery</strong>.</p><!--term-->",
   ["Correlated subquery"], code=semi(SUBQ), after=[TRY + ". The answer is right, but you may notice a short wait."]),
 learn("What the plan says",
   "<p>Ask for the plan of the same query.</p>",
   code=L(*PLAN, *semi(SUBQ)), after=[TRY + ". Find <code>CORRELATED SCALAR SUBQUERY</code>, and the <code>SCAN o</code> under it.",
     "<strong>Scalar</strong> means that it gives one value.", "The orders table can be read again for every customer. For 200 customers, that is 200 times."]),
 learn("Write it another way",
   "<p>To <strong>rewrite</strong> a query is to ask for the same answer in a new way.</p><!--term-->"
   "<p>Join the customers to their orders once. Then count each group.</p>",
   ["Rewrite"], pic=("sql3-rewrite", "rewrite"), code=semi(JOINQ),
   after=[TRY + ". The rows are the same, and they come faster.", "<code>LEFT JOIN</code> keeps a customer with no orders, and <code>COUNT(o.order_id)</code> gives them 0."],
   cheat=[("LEFT JOIN orders AS o\nON ...\nGROUP BY c.customer_id", "Counts for each customer in one pass.")]),
 learn("Are they really the same?",
   "<p>Do not trust a few rows. Do a <strong>same-answer check</strong>. <code>EXCEPT</code> shows the rows of the first result that are not in the second.</p><!--term-->",
   ["Same-answer check"], code=CHECK, after=[TRY + ". No rows means that every old row is also in the new result.", "To check the other way, swap <code>old_way</code> and <code>new_way</code> in the last three lines."], rem=4),
 learn("If you use MySQL or SQL Server",
   "<p>Their planners can sometimes rewrite a subquery for you. So a join is not always faster. Read the plan, and test both.</p>"),
 quiz("What makes a subquery correlated?", ["It uses a value from the outer row", "It is written after FROM", "It gives more than one column", "It has a COUNT in it"], "Because it needs the outer row, it can run again for each one."),
 quiz("Why use LEFT JOIN when you count orders for each customer?", ["To keep customers with no orders", "To sort the customers by name", "To make the count bigger", "To remove repeated rows"], "An INNER JOIN would drop every customer who has no order."),
 predict("Predict: customer 1 has 6 orders. What will this show?", L("SELECT COUNT(o.order_id)", "FROM customers AS c", "LEFT JOIN orders AS o", "ON o.customer_id", "  = c.customer_id", "WHERE c.customer_id = 1;"), ["6", "1", "100", "0"], "The join gives one row for each order of customer 1, and COUNT counts them."),
 fill("Complete the rewrite.", L("SELECT c.customer_id,", "  COUNT(o.order_id)", "FROM customers AS c", "[[LEFT JOIN]] orders AS o", "ON o.customer_id", "  = c.customer_id", "[[GROUP BY]] c.customer_id;"), ["ORDER BY", "UNION", "WHERE"], "LEFT JOIN keeps every customer, and GROUP BY makes one row for each."),
 task("Spot the bug: somebody is missing", "<p>This rewrite counts orders, but customers with <strong>no orders</strong> have gone. Fix it.</p>",
   semi([x.replace("LEFT JOIN", "INNER JOIN") for x in JOINQ]), "Which join keeps every customer?", [TOTAL, need("LEFT JOIN"), RUNS], semi(JOINQ)),
 task("Your turn: rewrite it", "<p>Rewrite this query with <strong>LEFT JOIN</strong> and <strong>GROUP BY</strong>. It must give the same rows.</p>",
   L("-- Rewrite me", *semi(SUBQ)), "Join orders to customers, use COUNT(o.order_id), then GROUP BY c.customer_id.",
   [TOTAL, need("LEFT JOIN"), need("GROUP BY"), RUNS], L("-- Rewrite me", *semi(JOINQ))),
 task("Your turn: newest order", "<p>This query shows the date of each customer's <strong>newest order</strong>. Rewrite it with <strong>LEFT JOIN</strong>, <strong>GROUP BY</strong> and <strong>MAX</strong>. Call the column <code>newest</code>.</p>",
   L("SELECT c.customer_id,", "  (SELECT MAX(order_date)", "   FROM orders AS o", "   WHERE o.customer_id", "     = c.customer_id)", "    AS newest", "FROM customers AS c", "WHERE c.customer_id <= 200", "ORDER BY c.customer_id;"),
   "Use MAX(o.order_date) AS newest, and GROUP BY c.customer_id.",
   [same("Shows the newest order date of each customer", "Show <code>customer_id</code> and <code>MAX(o.order_date)</code> for customers 1 to 200, in order."), need("LEFT JOIN"), need("GROUP BY"), RUNS],
   L("SELECT c.customer_id,", "  MAX(o.order_date) AS newest", "FROM customers AS c", "LEFT JOIN orders AS o", "ON o.customer_id", "  = c.customer_id", "WHERE c.customer_id <= 200", "GROUP BY c.customer_id", "ORDER BY c.customer_id;")),
 db=LARGE)

# ---------- Lesson 5 ----------
P = "Fix the Slow Report {} of 6: {}"
G11 = visits("visit_date", "WHERE game_id = 11", "ORDER BY visit_date DESC;")
NOV = L("SELECT visit_date FROM visits", "WHERE game_id = 11", "  AND visit_date", "    >= '2026-11-01'", "  AND visit_date", "    < '2026-12-01'", "ORDER BY visit_date;")
NOVOLD = L("SELECT visit_date FROM visits", "WHERE game_id = 11", "  AND strftime('%Y-%m',", "    visit_date) = '2026-11'", "ORDER BY visit_date;")
ALL11 = visits("*", "WHERE game_id = 11", "ORDER BY visit_date DESC;")
lesson("section-7-quiz-and-project", "Section 7 Quiz and Project: Fix the Slow Report",
 "Check what you know about plans and indexes, then fix a slow report one change at a time.",
 learn("Four steps to a faster report",
   "<p>A <strong>slow report</strong> is often slow because of how it is asked. Work in small steps, so you know which change helped.</p><!--term-->",
   ["Slow report"], pic=("sql3-fix-report", "fix"), rem=5),
 quiz("A plan says SCAN visits and USE TEMP B-TREE FOR ORDER BY. What is happening?", ["Every row is read, then rows are sorted", "An index finds the rows in order", "Only the first row is read", "The table is being sorted and saved"], "SCAN reads everything, and the temporary B-tree does the sorting."),
 quiz("Which index helps WHERE game_id = 3 ORDER BY visit_date?", ["(game_id, visit_date)", "(visit_date, game_id)", "(visit_date)", "(customer_id)"], "Match on game_id first, then the dates are already in order."),
 quiz("Which of these can use an index on visit_date to jump to the rows?", ["visit_date >= '2026-01-01'", "SUBSTR(visit_date, 1, 4) = '2026'", "strftime('%Y', visit_date) = '2026'", "visit_date LIKE '2026%'"], "Only here is the column left on its own, in a way this database can search."),
 quiz("You rewrite a query and it is much faster. What must you do next?", ["Check that it gives the same answer", "Delete every index", "Add ORDER BY to the query", "Nothing, because faster is enough"], "A fast wrong answer is no use."),
 task(P.format(1, "read the plan"), "<p>The shop's page for game 11 is slow. It lists the visits, the newest first. Show the <strong>plan</strong> of its query.</p>",
   L(*CLEAR, "-- Show the plan", *ALL11), "Write EXPLAIN QUERY PLAN on the line above SELECT.",
   [same("Shows the plan of the report", "Put <code>EXPLAIN QUERY PLAN</code> in front of the query."), EXPLAIN, RUNS],
   L(*CLEAR, "-- Show the plan", *PLAN, *ALL11), project=True, db=VISITS),
 task(P.format(2, "remove the sort"), "<p>The plan reads every row and then sorts. Make an index called <strong>visits_game_date</strong> that fixes both. Keep the plan line.</p>",
   L(*CLEAR, "-- Make the index", "", *PLAN, *ALL11), "CREATE INDEX visits_game_date ON visits (game_id, visit_date);",
   [has_index("game_id"), same("The plan searches, with no sorting step", "Index <code>game_id</code> first, then <code>visit_date</code>."), RUNS],
   L(*CLEAR, "-- Make the index", *ITWO, "", *PLAN, *ALL11), project=True, db=VISITS),
 task(P.format(3, "free the date"), "<p>The report for November 2026 uses a function on the date. Rewrite it as a <strong>range</strong>. The result must be the same.</p>",
   L(*CLEAR, *ITWO, "-- Rewrite this query", *NOVOLD), "Use visit_date >= '2026-11-01' AND visit_date < '2026-12-01'.",
   [same("Shows the same November visits", "Keep game 11 and the order, and use a start and an end date."), RANGE, RUNS],
   L(*CLEAR, *ITWO, "-- Rewrite this query", *NOV), project=True, db=VISITS),
 task(P.format(4, "cover it"), "<p>The page shows only the dates. Change the query so that its plan says <code>COVERING INDEX</code>.</p>",
   L(*CLEAR, *ITWO, *PLAN, *ALL11), "Ask for visit_date only, not *.",
   [same("The plan uses a covering index", "Select only <code>visit_date</code>."), EXPLAIN, RUNS],
   L(*CLEAR, *ITWO, *PLAN, *G11), project=True, db=VISITS),
 task(P.format(5, "rewrite the count"), "<p>The customer report counts orders with a subquery. Rewrite it with <strong>LEFT JOIN</strong> and <strong>GROUP BY</strong>.</p>",
   L("-- The customer report", *semi(SUBQ)), "Join orders to customers, use COUNT(o.order_id), then GROUP BY c.customer_id.",
   [TOTAL, need("LEFT JOIN"), need("GROUP BY"), RUNS], L("-- The customer report", *semi(JOINQ)), project=True, db=LARGE),
 task(P.format(6, "fast and correct"), "<p>Put it together. Make the index <strong>visits_game_date</strong>. Then show the <strong>visit_date</strong> of every visit to <strong>game 11</strong> in <strong>November 2026</strong>, the earliest first. Use a range.</p>",
   L(*CLEAR, "-- Make the index", "", "-- The November report"), "CREATE INDEX first. Then SELECT visit_date with game_id = 11, a range of dates and ORDER BY visit_date.",
   [has_index("game_id"), same("Shows November's visits to game 11 in order", "Match game 11, start on 1 November, stop before 1 December, and order by <code>visit_date</code>."), RANGE, RUNS],
   L(*CLEAR, "-- Make the index", *ITWO, "", "-- The November report", *NOV), project=True, db=VISITS),
 db=VISITS)

# Numbers the text states, checked by --test: (database, query, value)
FACTS = [(LARGE, "SELECT COUNT(*) FROM orders WHERE customer_id = 1", 6)]


def test():
    bad = tasks = 0
    for db, q, n in FACTS:
        use(db)
        got = s5.fk_db().execute(q).fetchone()[0]
        if got != n:
            bad += 1
            print("FACT", q, "is", got, "not", n)
    for les in lessons:
        for k, st in enumerate(les["steps"], 1):
            use(st.get("db") or les["db"])
            if st["type"] == "code":
                tasks += 1
                ms, mt = mark(st["checks"], st["solution"], st["solution"]), mark(st["checks"], st["starter"], st["solution"])
                _, last, err, _ = run(st["solution"])
                if not all(ms) or all(mt) or err or not (last and last[1]):
                    bad += 1
                    print("FAIL", les["id"], k, st["title"], "solution", ms, "starter", mt, err, last)
                print("  task", les["id"], k, "|", str(last and (len(last[1]), last[1][:4]))[:170])
            elif st.get("code") and st["type"] != "fill":
                _, last, err, every = run(st["code"])
                if err:
                    bad += 1
                    print("EXAMPLE", les["id"], k, err)
                print("  predict" if st.get("predict") else "  example", les["id"], k, str([e[1][:4] for e in every])[:220], ("answer " + st["options"][st["answer"]]) if st.get("predict") else "")
            elif st["type"] == "fill":
                err = run("\n".join(st["code"]).replace("[[", "").replace("]]", ""))[2]
                if err:
                    bad += 1
                    print("FILL", les["id"], k, err)
    print("tasks checked:", tasks, "problems:", bad)
    return bad


if __name__ == "__main__":
    check_lines(lessons)
    if "--test" in sys.argv:
        sys.exit(1 if test() else 0)
    save(lessons, 7)
