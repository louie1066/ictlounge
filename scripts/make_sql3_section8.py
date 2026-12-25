"""Builds content/sql-course-3/section-8.json (SQL Advanced, Section 8 Final Project: Shop Analyst). Run: python3 scripts/make_sql3_section8.py
Same pattern as make_sql3_section6.py. Lessons 1 to 3 use "shop-large" (read only). Lesson 4 uses "shop-small", because it changes data.
Lesson 5 is the final quiz with the certificate (as in make_sql2_section8.py).
Diagrams: scripts/make_sql3_diagrams.py (section_8). Notes: scripts/make_sql3_notes8.py reuses T8, ALT8, REM8 and the code below.
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section6 import peek   # noqa: E402
from make_sql2_section5 import refuses   # noqa: E402
from make_sql3_section1 import (LARGE, SMALL, L, RUNS, WITH, TODAY, TRY, same, need, quiz, predict, fill, task, builder, step,   # noqa: E402
                                test_lessons, check_lines, save)
from make_sql3_section6 import table, key, trigger, sale, works, BUY, STOP, TRIGGER   # noqa: E402

ALT8 = {
    "plan": "From a question to a finding. The report brief asks: how was 2026? Next come the small steps: check the dates, add up the money, and compare. At the end is the finding: sales were 2.5% lower than in the same months of 2025.",
    "fair": "A like-for-like comparison. With 12 months of 2025 against 11 months of 2026, sales look 10.6% lower. With January to November of both years, the real change is 2.5% lower.",
    "total": "A report with a total row. Three genre rows show 10, 25 and 15 copies. The last row says All, and shows 50, which is the sum of the rows above it.",
    "groups": "All 20,000 customers split into three customer groups. Active, 13,470, ordered in 2026. Quiet, 4,677, ordered before 2026 but not in 2026. Never ordered, 1,853. The three groups add up to 20,000.",
    "keeps": "A summary table that looks after itself. Three changes to order_items each start their own trigger: a new sale adds copies, a deleted sale takes copies away, and a changed quantity takes away the old number and adds the new one. All three triggers update the table game_totals.",
}

# Key word cards, as approved by Mark (25 Dec 2026). "say" is HTML.
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}   # noqa: E731
T8 = {c["word"]: c for c in [
    _c("Report brief", "A short list of the questions a report must answer.", "How was 2026? Who buys?"),
    _c("Finding", "What a number tells you, in one plain sentence.", "-2.5: sales fell a little", "sales fell a little"),
    _c("Like-for-like", "Comparing the same months in each year.", "Jan to Nov 2025, Jan to Nov 2026", "Jan to Nov"),
    _c("Percentage change", "How much a number went up or down, compared with the old number.", "(new - old) * 100.0 / old", "/ old"),
    _c("Total row", "A last row that adds up the rows above it.", "All | 50", "All"),
    _c("Customer group", "Customers put together because they act in the same way.", "Active, Quiet, Never ordered", "Active"),
    _c("Summary table", "A table that stores totals, so a report does not add them up each time.", "game_totals (game_id, copies)", "game_totals"),
    _c("Self-check query", "A query that shows no rows when two results match.", "totals EXCEPT real totals", "EXCEPT"),
]}

# Remember boxes, as approved by Mark (25 Dec 2026). Lesson 5 has none.
REM8 = {
    1: ["Write the questions before you write any SQL.", "Check which dates the data covers.", "Give each step a clear name, and run it before you add the next.", "End with a finding, not only a table."],
    2: ["Compare the same months in each year.", "Show the change as money and as a percentage.", "The total row must match the total you found before."],
    3: ["Start from customers with LEFT JOIN to count people who never ordered.", "Every customer must be in one group only.", "Use RANK when a tie should show both rows."],
    4: ["Fill the summary table once, then let triggers keep it right.", "Adding, changing and deleting each need their own trigger.", "Test with a self-check query. No rows means the totals match."],
}

# ---------- Code used more than once ----------
JOINS = L("FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "INNER JOIN orders AS o", "ON i.order_id = o.order_id")
YEAR = L("  strftime('%Y',", "    o.order_date) AS year,")
MONEY = L("  SUM(g.price * i.quantity)", "    AS money")
JANNOV = L("WHERE strftime('%m',", "  o.order_date) <= '11'")
THIS = L("WHERE o.order_date", "  >= '2026-01-01'")


def two_years(first):
    """The step with one row for each month or genre, and the money of 2025 and 2026 side by side, January to November"""
    return L("SELECT", *first, "  SUM(CASE", "    WHEN o.order_date", "      < '2026-01-01'", "    THEN g.price", "      * i.quantity", "    ELSE 0 END) AS y2025,", "  SUM(CASE", "    WHEN o.order_date", "      >= '2026-01-01'",
             "    THEN g.price", "      * i.quantity", "    ELSE 0 END) AS y2026", *JOINS, "WHERE o.order_date", "    >= '2025-01-01'", "  AND strftime('%m',", "    o.order_date) <= '11'")


FAIR = step("fair", L("SELECT", *YEAR, *MONEY, *JOINS, *JANNOV, "GROUP BY year"))
BYMONTH = step("months", two_years(L("  strftime('%m',", "    o.order_date) AS month,")) + ["GROUP BY month"])
BYGENRE = two_years(["  g.genre,"]) + ["GROUP BY g.genre"]
GENRES = step("genres", BYGENRE)
LAST = step("last_orders", L("SELECT c.customer_id,", "  MAX(o.order_date)", "    AS last_date", "FROM customers AS c", "LEFT JOIN orders AS o", "ON o.customer_id", "  = c.customer_id", "GROUP BY c.customer_id"))
WHO = lambda a, b: L("SELECT customer_id", "FROM orders", "WHERE order_date", f"    >= '{a}'", "  AND order_date", f"    < '{b}'")   # noqa: E731
BOTHYEARS = L(*step("last_year", WHO("2025-01-01", "2025-12-01"), last=False), *step("this_year", WHO("2026-01-01", "2026-12-01"), first=False))
SPENT = L("SELECT o.customer_id,", *MONEY, *JOINS, "GROUP BY o.customer_id")
SOLD26 = L("SELECT g.title, g.genre,", "  g.stock,", "  SUM(i.quantity) AS sold", *JOINS, *THIS, "GROUP BY g.game_id")
NOVEMBER = L("SELECT i.game_id,", "  SUM(i.quantity) AS sold", "FROM order_items AS i", "INNER JOIN orders AS o", "ON i.order_id = o.order_id", "WHERE o.order_date", "  >= '2026-11-01'", "GROUP BY i.game_id")

# The summary table of lesson 4
TOTALS = table("game_totals", *key("game_id"), "  copies INTEGER NOT NULL")
FILLIT = L("INSERT INTO game_totals", "SELECT game_id,", "  SUM(quantity)", "FROM order_items", "GROUP BY game_id;")
READY = L(*TOTALS, *FILLIT)
ADDED = trigger("sale_added", "AFTER INSERT", "order_items", L("INSERT INTO game_totals", "VALUES (NEW.game_id,", "  NEW.quantity)", "ON CONFLICT (game_id)", "DO UPDATE SET", "  copies = copies", "    + excluded.copies;"))
REMOVED = trigger("sale_removed", "AFTER DELETE", "order_items", L("UPDATE game_totals", "SET copies =", "  copies - OLD.quantity", "WHERE game_id = OLD.game_id;"))
CHANGED = trigger("sale_changed", "AFTER UPDATE OF quantity", "order_items", L("UPDATE game_totals", "SET copies = copies", "  - OLD.quantity", "  + NEW.quantity", "WHERE game_id = NEW.game_id;"))
CHECKED = trigger("sale_check", "BEFORE INSERT", "order_items", STOP("Sell 1 copy or more"), L("WHEN NEW.quantity < 1"))
ONE = lambda g: L("SELECT * FROM game_totals", f"WHERE game_id = {g};")   # noqa: E731
REAL = step("real", L("SELECT game_id,", "  SUM(quantity) AS copies", "FROM order_items", "GROUP BY game_id"))
DIFF = L(*REAL, "SELECT * FROM game_totals", "EXCEPT", "SELECT * FROM real;")
WRONG = L("WITH real AS (", "  SELECT game_id,", "    SUM(quantity) AS copies", "  FROM order_items", "  GROUP BY game_id),", "extra AS (", "  SELECT * FROM game_totals", "  EXCEPT", "  SELECT * FROM real),",
          "missing AS (", "  SELECT * FROM real", "  EXCEPT", "  SELECT * FROM game_totals)", "SELECT", "  (SELECT COUNT(*)", "    FROM extra) AS extra,", "  (SELECT COUNT(*)", "    FROM missing) AS missing;")
CLEARS = "The DROP lines clear away your last try, so you can run the code again."
RESET = "Press <strong>Reset database</strong> before each job and before you run your code again."
ALLTOTALS = "SELECT game_id, copies FROM game_totals ORDER BY game_id"

lessons = []
learn, lesson = builder(T8, ALT8, REM8, lessons)

# ---------- Lesson 1 ----------
MONTHLY = step("monthly", L("SELECT", "  strftime('%Y-%m',", "    order_date) AS month,", "  COUNT(*) AS total", "FROM orders", "GROUP BY month"))
lesson("plan-the-report", "Plan the Report",
 "Meet your last job, turn a big question into small ones, and check what the data covers.",
 learn("You are the shop analyst",
   "<p>The owner of the Pixel Games Shop has a meeting, and needs two reports from you.</p><ul><li><strong>Report 1:</strong> how was 2026?</li><li><strong>Report 2:</strong> who buys, and what do they buy?</li></ul>"
   "<p>Before you type any SQL, write a <strong>report brief</strong>. It keeps you on the right questions.</p><!--term-->",
   ["Report brief"], code=L("SELECT MIN(order_date),", "  MAX(order_date)", "FROM orders;"), after=[TRY + ". The data goes from 1 January 2023 to 30 November 2026.", "So there is no December 2026. Write that in your brief."]),
 learn("One question, small steps",
   "<p>\"How was 2026?\" is too big for one query. Break it up: which dates, how much money, compared with what?</p>"
   "<p>Each part can be a named step. Run a step on its own before you add the next one.</p>",
   pic=("sql3-report-plan", "plan"), code=L(*MONTHLY, "SELECT * FROM monthly", "LIMIT 5;"), after=[TRY + ". One row is one month.", "The step works, so you can build on it."],
   cheat=[("WITH monthly AS (...)\nSELECT * FROM monthly\nLIMIT 5;", "Look at a step before you use it.")]),
 learn("Say what it means",
   "<p>The owner does not want a page of numbers. For each table, write a <strong>finding</strong>: one plain sentence.</p><!--term-->",
   ["Finding"], code=L("SELECT", "  strftime('%Y',", "    order_date) AS year,", "  COUNT(*) AS total", "FROM orders", "GROUP BY year;"),
   after=[TRY + ". 2026 has 23,316 orders, and 2025 has 25,760.", "A bad finding: \"The shop lost customers.\" The table does not say that.", "A better one: \"2026 has fewer orders so far, but December is missing.\""], rem=1),
 quiz("What should you write first?", ["The questions the report must answer", "The longest query", "The ORDER BY line", "The findings"], "The questions tell you which queries you need."),
 quiz("The data for 2026 stops on 30 November. Which finding is fair?", ["2026 has fewer orders so far", "The shop had its worst year", "Nobody buys in December", "The shop lost 2,444 customers"], "One month is missing, so you cannot judge the whole year yet."),
 quiz("Your report needs three steps, and the answer looks wrong. What should you do?", ["Run each step on its own", "Add LIMIT 1", "Add more ROUND", "Put the steps in a new order"], "Look at the steps one at a time, and you will see where it goes wrong."),
 predict("Predict: what does one row of this result stand for?", L(*MONTHLY, "SELECT * FROM monthly;"), ["One month of one year", "One order", "One customer", "One year"], "The step groups by year and month together, such as 2026-11."),
 fill("Complete the query for the first and last order dates.", L("SELECT [[MIN]](order_date),", "  [[MAX]](order_date)", "FROM orders;"), ["FIRST", "LAST", "COUNT"], "Dates with the year first sort in the right order, so MIN is the earliest."),
 task("Spot the bug: too many months", "<p>How many <strong>different months</strong> of 2026 are in the data? This query shows 23,316. Fix it.</p>",
   L("SELECT COUNT(", "  strftime('%m',", "    order_date))", "FROM orders", "WHERE order_date", "  >= '2026-01-01';"), "Put DISTINCT inside COUNT.",
   [same("Shows 11 months", "Count each month once, with <code>COUNT(DISTINCT ...)</code>."), RUNS],
   L("SELECT COUNT(DISTINCT", "  strftime('%m',", "    order_date))", "FROM orders", "WHERE order_date", "  >= '2026-01-01';")),
 task("Your turn: check the dates", "<p>For each <strong>year</strong>, show the year, the date of the <strong>first</strong> order and the date of the <strong>last</strong> order.</p>",
   L("-- Dates in each year"), "Use strftime('%Y', order_date) AS year, MIN(order_date) and MAX(order_date), then GROUP BY year.",
   [same("Shows 4 years with their first and last dates", "Show three columns: the year, the smallest date and the biggest date."), need("GROUP BY"), RUNS],
   L("-- Dates in each year", "SELECT", "  strftime('%Y',", "    order_date) AS year,", "  MIN(order_date),", "  MAX(order_date)", "FROM orders", "GROUP BY year;")),
 task("Your turn: a normal month", "<p>A missing month changes a total, but it does not spoil an <strong>average</strong> for each month.</p><p>The step is ready. Show each <strong>year</strong> and its <strong>average</strong> number of orders in a month. Round to a whole number.</p>",
   L(*MONTHLY, "SELECT * FROM monthly;"), "SUBSTR(month, 1, 4) gives the year. Then use ROUND(AVG(total)) and GROUP BY year.",
   [same("Shows the average month of each year", "Group the months by year, and find <code>ROUND(AVG(total))</code>."), WITH, need("AVG"), RUNS],
   L(*MONTHLY, "SELECT", "  SUBSTR(month, 1, 4)", "    AS year,", "  ROUND(AVG(total))", "    AS average", "FROM monthly", "GROUP BY year;")),
 db=LARGE)

# ---------- Lesson 2 ----------
R1 = "Report 1, question {} of 5: {}"
COPIES = step("genres", L("SELECT g.genre,", "  SUM(i.quantity) AS copies", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "GROUP BY g.genre"), last=False)
PCT = L("  ROUND((y2026 - y2025)", "    * 100.0 / y2025, 1)", "    AS percent")
lesson("report-1-sales-and-trends", "Report 1: How Was 2026?",
 "Compare 2026 with 2025 fairly, find the weak months and genres, and finish with a total row.",
 learn("Compare the same months",
   "<p>2025 has 12 months of sales, and 2026 has only 11. So compare January to November with January to November. This is a <strong>like-for-like</strong> comparison.</p><!--term-->",
   ["Like-for-like"], pic=("sql3-like-for-like", "fair"), code=L("SELECT", "  strftime('%Y',", "    order_date) AS year,", "  COUNT(*) AS total", "FROM orders", "WHERE strftime('%m',", "  order_date) <= '11'", "GROUP BY year;"),
   after=[TRY + ". Now 2025 has 23,550 orders and 2026 has 23,316.", "The gap is much smaller than before.", "A month from <code>strftime</code> is text with two digits, so write <code>'11'</code> in quotes."],
   cheat=[("WHERE strftime('%m',\n  order_date) <= '11'", "Keeps January to November of every year.")]),
 learn("How big is the change?",
   "<p>Is a fall of 234 orders a lot? A <strong>percentage change</strong> tells you. Take away the old number, then divide by the <strong>old</strong> number.</p><!--term-->",
   ["Percentage change"], code=L("SELECT ROUND(", "  (23316 - 23550) * 100.0", "  / 23550, 1) AS percent;"), after=[TRY + ". The answer is -1.0, so orders fell by 1%.", "The minus sign means a fall.", "Write 100.0, not 100, so that SQL keeps the decimals."],
   cheat=[("(new - old) * 100.0 / old", "The percentage change.")]),
 learn("Finish with a total row",
   "<p>A good table ends with a <strong>total row</strong>. Make it with <code>UNION ALL</code>: first the genres, then one more row that adds them up.</p><!--term-->"
   "<p>To keep it last, sort by <code>genre = 'All'</code>. This is 0 for each genre and 1 for the total row, and 0 comes before 1.</p>",
   ["Total row"], pic=("sql3-total-row", "total"),
   code=L(*COPIES, "report AS (", "  SELECT * FROM genres", "  UNION ALL", "  SELECT 'All', SUM(copies)", "  FROM genres)", "SELECT * FROM report", "ORDER BY genre = 'All',", "  genre;"),
   after=[TRY + ". The last row is All.", "In SQL Server, write <code>CASE WHEN genre = 'All' THEN 1 ELSE 0 END</code> in ORDER BY."], cheat=[("ORDER BY genre = 'All',\n  genre;", "Puts the total row last.")], rem=2),
 quiz("Which comparison is like-for-like?", ["Jan to Nov 2025 with Jan to Nov 2026", "All of 2025 with Jan to Nov 2026", "Jan 2026 with all of 2025", "Dec 2025 with Nov 2026"], "Both sides must cover the same months."),
 quiz("Sales were 200 and now they are 150. What is the percentage change?", ["-25%", "-33.3%", "-50%", "25%"], "150 - 200 = -50, and -50 x 100 / 200 = -25."),
 quiz("The genre changes add up to a different number from the change of the whole shop. What does this mean?", ["There is a mistake in one of the queries", "The genres are too small to count", "The total row needs LIMIT", "Nothing, because totals never match"], "The same sales are in both, so the two totals must agree."),
 predict("Predict: which row comes last?", L("WITH t AS (", "  SELECT 'Sport' AS genre", "  UNION ALL SELECT 'All'", "  UNION ALL SELECT 'Music')", "SELECT genre FROM t", "ORDER BY genre = 'All',", "  genre;"), ["All", "Sport", "Music", "They can be in any order"], "genre = 'All' is 1 only for that row, so it goes last. The others are in A to Z order."),
 fill("Complete the percentage change.", L("SELECT", "  (y2026 - y2025) * 100.0", "    / [[y2025]]", "FROM (SELECT 80 AS y2025,", "  [[100]] AS y2026);"), ["y2026", "0", "-25"], "Divide by the old year. The change from 80 to 100 is 25%."),
 task("Spot the bug: the wrong year below the line", "<p>This query should show the percentage change of each year, compared with the year before. But it divides by the <strong>new</strong> number. Fix it.</p><ul><li>The first year has no year before, so it shows NULL.</li></ul>",
   L(*FAIR, "SELECT year, ROUND(", "  (money - LAG(money) OVER (", "    ORDER BY year)) * 100.0", "  / money, 1) AS percent", "FROM fair;"), "Divide by LAG(money) OVER (ORDER BY year).",
   [same("Shows the right percentages", "Divide by the money of the year before: <code>LAG(money) OVER (ORDER BY year)</code>."), need("LAG", 2), RUNS],
   L(*FAIR, "SELECT year, ROUND(", "  (money - LAG(money) OVER (", "    ORDER BY year)) * 100.0", "  / LAG(money) OVER (", "    ORDER BY year), 1)", "    AS percent", "FROM fair;")),
 task(R1.format(1, "the first look"), "<p>Show each <strong>year</strong>, the number of <strong>months</strong> with sales in it, and the <strong>money</strong> taken in.</p><ul><li>Round the money to 2 decimal places.</li>" + TODAY + "</ul>",
   L("-- Money in each year"), "Join order_items, games and orders. Use COUNT(DISTINCT strftime('%m', o.order_date)) for the months, and GROUP BY year.",
   [same("Shows 4 years, with 11 months for 2026", "Show the year, the number of different months, and the money rounded to 2 decimal places."), need("DISTINCT"), RUNS],
   L("-- Money in each year", "SELECT", *YEAR, "  COUNT(DISTINCT", "    strftime('%m',", "    o.order_date)) AS months,", "  ROUND(SUM(", "    g.price * i.quantity), 2)", "    AS money", *JOINS, "GROUP BY year;"), project=True),
 task(R1.format(2, "the fair look"), "<p>2026 looks 10.6% lower than 2025, but December is missing. The step <code>fair</code> has only January to November.</p><p>Show each <strong>year</strong>, the <strong>money</strong>, and the <strong>change</strong> in money from the year before. Round both to 2 decimal places.</p>",
   L(*FAIR, "SELECT * FROM fair;"), "ROUND(money - LAG(money) OVER (ORDER BY year), 2).",
   [same("Shows the money and the change for 4 years", "Use <code>LAG(money) OVER (ORDER BY year)</code> to get the year before."), need("LAG"), RUNS],
   L(*FAIR, "SELECT year,", "  ROUND(money, 2) AS money,", "  ROUND(money - LAG(money)", "    OVER (ORDER BY year), 2)", "    AS change", "FROM fair;"), project=True),
 task(R1.format(3, "month by month"), "<p>Sales are 48,703.14 lower than last year. When did that happen? The step has the money of each month in both years.</p><p>Show the <strong>month</strong>, the <strong>gap</strong> (2026 minus 2025) and the <strong>running total</strong> of the gap, in month order. Round both to 2 decimal places.</p>",
   L(*BYMONTH, "SELECT * FROM months;"), "SUM(y2026 - y2025) OVER (ORDER BY month) gives the running total.",
   [same("Shows 11 months with the gap and the running gap", "The last running total should be -48703.14.", order=True), need("OVER"), RUNS],
   L(*BYMONTH, "SELECT month,", "  ROUND(y2026 - y2025, 2)", "    AS gap,", "  ROUND(SUM(y2026 - y2025)", "    OVER (ORDER BY month), 2)", "    AS running", "FROM months", "ORDER BY month;"), project=True),
 task(R1.format(4, "which genres?"), "<p>Now look at the genres. The step <code>genres</code> is ready.</p><p>Show the <strong>genre</strong>, the <strong>gap</strong> (rounded to 2 decimal places) and the <strong>percentage change</strong> (rounded to 1 decimal place). Put the biggest fall in <strong>money</strong> first.</p>",
   L(*GENRES, "SELECT * FROM genres;"), "ORDER BY y2026 - y2025 puts the biggest fall first, because it is the smallest number.",
   [same("Shows 7 genres, with Platform first", "Sort by the gap in money, smallest number first.", order=True), need("ORDER BY"), RUNS],
   L(*GENRES, "SELECT genre,", "  ROUND(y2026 - y2025, 2)", "    AS gap,", *PCT, "FROM genres", "ORDER BY y2026 - y2025;"), project=True),
 task(R1.format(5, "the final table"), "<p>Make the table for the owner. Show the <strong>genre</strong>, the money in <strong>2025</strong> and <strong>2026</strong> (rounded to 2 decimal places) and the <strong>percentage change</strong> (rounded to 1).</p><ul><li>Put the genres in A to Z order.</li><li>Add a total row called <code>All</code>, and keep it last.</li></ul>"
   "<p>The two steps are ready. The step <code>report</code> has the genres, but not the total row.</p>",
   L(*step("genres", BYGENRE, last=False), "report AS (", "  SELECT * FROM genres)", "SELECT genre,", "  ROUND(y2025, 2) AS y2025,", "  ROUND(y2026, 2) AS y2026,", *PCT, "FROM report", "ORDER BY genre;"),
   "In the step report, add UNION ALL SELECT 'All', SUM(y2025), SUM(y2026) FROM genres. Then ORDER BY genre = 'All', genre.",
   [same("Shows 7 genres and a total row, with All last", "Add the total row with UNION ALL, and sort by <code>genre = 'All'</code> first.", order=True), need("UNION ALL"), RUNS],
   L(*step("genres", BYGENRE, last=False), "report AS (", "  SELECT * FROM genres", "  UNION ALL", "  SELECT 'All', SUM(y2025),", "    SUM(y2026) FROM genres)", "SELECT genre,", "  ROUND(y2025, 2) AS y2025,", "  ROUND(y2026, 2) AS y2026,", *PCT, "FROM report", "ORDER BY genre = 'All',", "  genre;"), project=True),
 learn("Report 1: the findings",
   "<p>Here is what you can tell the owner.</p><ul><li>From January to November, sales were 2.5% lower than in the same months of 2025.</li><li>August was the weakest month next to last year, with 19,774 less. Only September and November were better than last year.</li>"
   "<li>Platform and Strategy games make up about three quarters of the fall.</li></ul><p>The total row says -2.5% too, so the queries agree. The data does not say <strong>why</strong> sales fell, so your report should not guess. And the money uses today's prices.</p>"),
 db=LARGE)

# ---------- Lesson 3 ----------
R2 = "Report 2, question {} of 5: {}"
CASES = L("  CASE", "    WHEN last_date IS NULL", "      THEN 'Never ordered'", "    WHEN last_date", "      >= '2026-01-01'", "      THEN 'Active'", "    ELSE 'Quiet'", "  END AS status")
lesson("report-2-customers-and-top-games", "Report 2: Who Buys, and What?",
 "Sort the customers into groups, find who left and who came back, and list the games to buy first.",
 learn("Put customers in groups",
   "<p>The shop has 20,000 customers, but they do not all act in the same way. Put them in <strong>customer groups</strong>.</p><!--term-->"
   "<ul><li><strong>Active:</strong> ordered in 2026.</li><li><strong>Quiet:</strong> ordered before 2026, but not in 2026.</li><li><strong>Never ordered.</strong></li></ul>",
   ["Customer group"], pic=("sql3-customer-groups", "groups"), code=L(*LAST, "SELECT * FROM last_orders", "WHERE customer_id", "  BETWEEN 15 AND 20;"),
   after=[TRY + ". One row is one customer, with the date of their last order.", "LEFT JOIN keeps the customers who never ordered. Look at customers 18 and 19: their last_date is NULL."]),
 learn("Who stayed, and who left?",
   "<p>Two lists of customers can answer this. <code>INTERSECT</code> finds the people in both lists. <code>EXCEPT</code> finds the people in the first list only.</p>",
   code=L(*step("before", WHO("2025-11-01", "2025-12-01"), last=False), *step("now", WHO("2026-11-01", "2026-12-01"), first=False), "SELECT COUNT(*) FROM (", "  SELECT * FROM before", "  INTERSECT", "  SELECT * FROM now);"),
   after=[TRY + ". 197 customers ordered in November 2025 and in November 2026.", "Each customer counts once, because INTERSECT and EXCEPT take out repeated rows."],
   cheat=[("SELECT COUNT(*) FROM (\n  SELECT * FROM a\n  EXCEPT\n  SELECT * FROM b);", "Counts who is in a but not in b.")]),
 learn("Say who you counted",
   "<p>From January to November 2025, 12,692 customers placed an order. But only 12,687 of them have something in <code>order_items</code>. Do you remember the 35 empty orders?</p>"
   "<p>Both numbers are right. They answer two different questions. So say what you counted: in this report, a customer who <strong>placed an order</strong>.</p>",
   code=L("SELECT COUNT(DISTINCT", "  customer_id)", "FROM orders", *WHO("2025-01-01", "2025-12-01")[2:-1], "    < '2025-12-01';"), after=[TRY + ". The answer is 12,692.", "Only the orders table is needed here."], rem=3),
 quiz("Three groups have 13,470, 4,677 and 1,853 customers. How can you check them?", ["They should add up to 20,000", "They should all be the same size", "The first should be the biggest", "They should all be even numbers"], "Every customer must be in one group only, so the groups add up to all the customers."),
 quiz("Which query finds the customers who ordered in 2025 but not in 2026?", ["2025 list EXCEPT 2026 list", "2026 list EXCEPT 2025 list", "2025 list INTERSECT 2026 list", "2025 list UNION 2026 list"], "EXCEPT keeps the rows of the first list that are not in the second."),
 quiz("Two games share first place, and the owner wants to see both. Which should you use?", ["RANK() and place = 1", "ROW_NUMBER() and place = 1", "LIMIT 1", "MAX(title)"], "RANK gives both games place 1. ROW_NUMBER gives place 1 to only one of them."),
 predict("Predict: this customer has never ordered. What will it show?", L("SELECT CASE", "  WHEN last_date", "    >= '2026-01-01'", "    THEN 'Active'", "  ELSE 'Quiet' END", "FROM (SELECT NULL", "  AS last_date);"), ["Quiet", "Active", "NULL", "Never ordered"], "A test with NULL is never true, so CASE goes to ELSE. That is why you test for IS NULL first."),
 fill("Complete the group for customers with no orders.", L("SELECT CASE", "  WHEN last_date [[IS NULL]]", "    THEN 'Never ordered'", "  [[ELSE]] 'Has ordered' END", "FROM (SELECT NULL", "  AS last_date);"), ["= NULL", "WHEN", "END"], "Use IS NULL, because nothing is equal to NULL."),
 task("Spot the bug: the wrong people", "<p>How many customers ordered in <strong>2025</strong>, but <strong>not</strong> in 2026? This query counts the people who ordered in 2026, but not in 2025. Fix it.</p>",
   L(*step("y2025", WHO("2025-01-01", "2026-01-01"), last=False), *step("y2026", WHO("2026-01-01", "2027-01-01"), first=False), "SELECT COUNT(*) FROM (", "  SELECT * FROM y2026", "  EXCEPT", "  SELECT * FROM y2025);"), "The first list is the one you keep. Change the order of the two lists.",
   [same("Shows 3,899 customers", "Start with the 2025 list, and take away the 2026 list."), need("EXCEPT"), RUNS],
   L(*step("y2025", WHO("2025-01-01", "2026-01-01"), last=False), *step("y2026", WHO("2026-01-01", "2027-01-01"), first=False), "SELECT COUNT(*) FROM (", "  SELECT * FROM y2025", "  EXCEPT", "  SELECT * FROM y2026);")),
 task(R2.format(1, "the three groups"), "<p>Count the customers in each group. Show the <strong>group</strong> and the <strong>number</strong> of customers, with the biggest group first.</p><ul><li>Use these names: <code>Never ordered</code>, <code>Active</code> (last order on or after 2026-01-01) and <code>Quiet</code>.</li><li>The step gives the last order of every customer.</li></ul>",
   L(*LAST, "SELECT * FROM last_orders", "LIMIT 8;"), "Use CASE with IS NULL first, then GROUP BY the name you gave it.",
   [same("Shows Active, Quiet and Never ordered", "Test for <code>IS NULL</code> first, then for 2026. Check the spelling of the names.", order=True), need("CASE"), need("GROUP BY", 2), RUNS],
   L(*LAST, "SELECT", *CASES[:-1], "  END AS status,", "  COUNT(*) AS total", "FROM last_orders", "GROUP BY status", "ORDER BY total DESC;"), project=True),
 task(R2.format(2, "stayed, left or new?"), "<p>Compare January to November of 2025 and 2026. Show three rows, each with a name and a number of customers:</p><ul><li><code>Stayed</code>: ordered in both.</li><li><code>Left</code>: ordered in 2025 only.</li><li><code>New or back</code>: ordered in 2026, but not in those months of 2025.</li></ul><p>The two lists are ready, and so is the first row.</p>",
   L(*BOTHYEARS, "SELECT 'Stayed' AS status,", "  COUNT(*) AS total FROM (", "  SELECT * FROM last_year", "  INTERSECT", "  SELECT * FROM this_year);"), "Add UNION ALL and a second SELECT with EXCEPT. Then do it again, with the two lists the other way round.",
   [same("Shows the three groups with the right numbers", "Use last_year EXCEPT this_year for Left, and this_year EXCEPT last_year for New or back."), need("UNION ALL", 2), need("EXCEPT", 2), RUNS],
   L(*BOTHYEARS, "SELECT 'Stayed' AS status,", "  COUNT(*) AS total FROM (", "  SELECT * FROM last_year", "  INTERSECT", "  SELECT * FROM this_year)", "UNION ALL", "SELECT 'Left', COUNT(*) FROM (", "  SELECT * FROM last_year", "  EXCEPT", "  SELECT * FROM this_year)",
     "UNION ALL", "SELECT 'New or back',", "  COUNT(*) FROM (", "  SELECT * FROM this_year", "  EXCEPT", "  SELECT * FROM last_year);"), project=True),
 task(R2.format(3, "the best customers"), "<p>18,147 customers have bought something. What percentage of all the money comes from the <strong>1,000</strong> who spent the most?</p><p>Show one number, rounded to 1 decimal place. The step <code>spent</code> is ready.</p>",
   L(*step("spent", SPENT), "SELECT * FROM spent", "LIMIT 5;"), "Add a step that numbers the customers with ROW_NUMBER() OVER (ORDER BY money DESC). Then divide the sum of places 1 to 1000 by the sum of all.",
   [same("Shows 13.8", "Divide the money of the first 1,000 places by all the money, and multiply by 100."), WITH, RUNS],
   L(*step("spent", SPENT, last=False), "placed AS (", "  SELECT money,", "    ROW_NUMBER() OVER (", "      ORDER BY money DESC)", "      AS place", "  FROM spent)", "SELECT ROUND(SUM(", "  CASE WHEN place <= 1000", "    THEN money ELSE 0 END)", "  * 100.0 / SUM(money), 1)", "    AS percent", "FROM placed;"), project=True),
 task(R2.format(4, "the best sellers"), "<p>Which game sold the most copies in <strong>2026</strong> in each genre, and is there enough in stock?</p><p>Show the <strong>genre</strong>, <strong>title</strong>, copies <strong>sold</strong> and <strong>stock</strong>, in A to Z order of genre. If two games share first place, show them both.</p>",
   L(*step("sales", SOLD26), "SELECT * FROM sales", "LIMIT 5;"), "Add a step with RANK() OVER (PARTITION BY genre ORDER BY sold DESC) AS place. Then keep place = 1.",
   [same("Shows the best seller of each of the 7 genres", "Rank the games inside each genre, and keep first place.", order=True), need("RANK"), need("PARTITION BY"), RUNS],
   L(*step("sales", SOLD26, last=False), "ranked AS (", "  SELECT *, RANK() OVER (", "    PARTITION BY genre", "    ORDER BY sold DESC)", "    AS place", "  FROM sales)", "SELECT genre, title,", "  sold, stock", "FROM ranked", "WHERE place = 1", "ORDER BY genre;"), project=True),
 task(R2.format(5, "what to buy first"), "<p>Some games sold more copies in <strong>November 2026</strong> than the shop has in stock now. If next month is the same, they will run out.</p><p>Show the <strong>title</strong>, the <strong>stock</strong> and the copies <strong>sold</strong> in November for the <strong>10</strong> games that need the most copies.</p><ul><li>Put the biggest difference (sold minus stock) first.</li><li>If the difference is the same, use A to Z order of title.</li></ul>",
   L(*step("november", NOVEMBER), "SELECT * FROM november", "LIMIT 5;"), "Join november to games. Keep the rows WHERE n.sold > g.stock, then ORDER BY n.sold - g.stock DESC, g.title and LIMIT 10.",
   [same("Shows the 10 games, with Mega Explorers first", "Sort by <code>sold - stock</code>, biggest first, then by title.", order=True), need("LIMIT"), RUNS],
   L(*step("november", NOVEMBER), "SELECT g.title, g.stock,", "  n.sold", "FROM november AS n", "INNER JOIN games AS g", "ON n.game_id = g.game_id", "WHERE n.sold > g.stock", "ORDER BY", "  n.sold - g.stock DESC,", "  g.title", "LIMIT 10;"), project=True),
 learn("Report 2: the findings",
   "<p>Here is what you can tell the owner.</p><ul><li>13,470 customers ordered in 2026. Another 1,853 have never ordered at all.</li><li>3,723 customers left, but 4,501 are new or came back. So the shop has more customers than last year.</li><li>The top 1,000 customers bring in 13.8% of the money. The shop does not depend on a few people.</li>"
   "<li>119 games sold more in November than there are in stock. Buy Mega Explorers first: it sold 17, and there are none left.</li></ul>"
   "<p>More customers, but less money? Put the two reports together, and you have a good question for the meeting.</p>"),
 db=LARGE)

# ---------- Lesson 4 ----------
JOB = "Job {} of 5: {}"
lesson("a-table-that-looks-after-itself", "A Table That Looks After Itself",
 "Build a table of totals for the owner, and write triggers that keep it right after every sale.",
 learn("Keep the totals ready",
   "<p>The owner looks at the copies sold every few minutes. Your query adds up every sale each time. With millions of sales, that is slow.</p>"
   "<p>A <strong>summary table</strong> keeps the totals ready. Make it, then fill it with <code>INSERT ... SELECT</code>.</p><!--term-->",
   ["Summary table"], code=L(*READY, "SELECT * FROM game_totals", "LIMIT 5;"), after=[TRY + ". Game 1 has sold 3 copies.", CLEARS, "A <strong>view</strong> is simpler, and it is always right. Use a summary table only when a view is too slow."],
   cheat=[("INSERT INTO game_totals\nSELECT game_id, SUM(quantity)\nFROM order_items\nGROUP BY game_id;", "Fills a summary table.")]),
 learn("Three changes, three triggers",
   "<p>The totals are right now, but what happens after the next sale? Triggers can keep them right. Sales can change in three ways:</p><ul><li>a sale is <strong>added</strong>;</li><li>a sale is <strong>deleted</strong>;</li><li>the quantity of a sale is <strong>changed</strong>.</li></ul>",
   pic=("sql3-summary-table", "keeps"), code=L(*READY, *ADDED, *sale((1, 2)), *ONE(1)),
   after=["Press <strong>Reset database</strong> first. Then " + TRY[0].lower() + TRY[1:] + ".", "Game 1 goes from 3 copies to 5.", "The trigger uses an UPSERT, because a game that has never been sold is not in the table yet."]),
 learn("Can you trust it?",
   "<p>A summary table can be wrong, and nobody will see it. So write a <strong>self-check query</strong>. It works out the real totals and compares them with <code>EXCEPT</code>.</p><!--term-->"
   "<p>In this example, somebody changes a total by hand.</p>",
   ["Self-check query"], code=L(*READY, "UPDATE game_totals", "SET copies = 99", "WHERE game_id = 1;", *DIFF), after=[TRY + ". It shows game 1 with 99 copies. That total is wrong.", "Take out the UPDATE and run it again. Now there are no rows, so every total is right.", "To find totals that are missing, swap the two sides of EXCEPT."],
   cheat=[("SELECT * FROM game_totals\nEXCEPT\nSELECT * FROM real;", "No rows: the totals match.")], rem=4),
 quiz("When is a summary table a better choice than a view?", ["When adding up takes too long each time", "When you have only a few rows", "When the totals do not need to be right", "When you want less work"], "A view is simpler, so use it until it is too slow."),
 quiz("Your self-check query shows no rows. What does it tell you?", ["The totals match", "The table is empty", "The trigger did not run", "The query has a mistake"], "EXCEPT found no total that is different from the real one."),
 quiz("The quantity of a sale changes from 2 to 5. What should the trigger do to the total?", ["Take away 2 and add 5", "Add 5", "Take away 5 and add 2", "Set it to 5"], "Take away OLD.quantity, then add NEW.quantity."),
 predict("Predict: there are 40 games, and one of them has never been sold. How many rows will this show?", L(*READY[2:], "SELECT COUNT(*)", "FROM game_totals;"), ["39", "40", "150", "1"], "The table is filled from order_items, and a game with no sales is not in it."),
 fill("Complete the trigger for a deleted sale.", L(*READY, "CREATE TRIGGER sale_removed", "[[AFTER DELETE]] ON", "  order_items", "BEGIN", "  UPDATE game_totals", "  SET copies = copies", "    - [[OLD]].quantity", "  WHERE game_id =", "    OLD.game_id;", "END;"), ["NEW", "AFTER INSERT", "BEFORE UPDATE"], "The row is gone after DELETE, so its values are in OLD."),
 task("Spot the bug: only one row", "<p>This code should put a total for <strong>each game</strong> in the summary table. But the table has only 1 row. Fix the line that is missing.</p>",
   L(*TOTALS, *FILLIT[:3], "FROM order_items;", "SELECT COUNT(*), SUM(copies)", "FROM game_totals;"), "Which clause makes one row for each game?",
   [same("Shows 39 games and 241 copies", "Add <code>GROUP BY game_id</code> to the SELECT that fills the table."), RUNS],
   L(*READY, "SELECT COUNT(*), SUM(copies)", "FROM game_totals;")),
 task(JOB.format(1, "make it and fill it"), "<p>Build the summary table yourself.</p><ol><li>Create <code>game_totals</code> with <code>game_id</code> (a whole number, the primary key) and <code>copies</code> (a whole number that cannot be empty).</li><li>Fill it with the copies sold of each game.</li><li>Show the <strong>5</strong> rows with the most copies. If two are the same, put the smaller game_id first.</li></ol>",
   L("DROP TABLE IF EXISTS", "  game_totals;", "-- 1: create the table", "", "-- 2: fill it", "", "-- 3: show the top 5"), "CREATE TABLE game_totals (...); then INSERT INTO game_totals SELECT game_id, SUM(quantity) FROM order_items GROUP BY game_id;",
   [peek(ALLTOTALS, "The table has the right total for every game", "Fill the columns <code>game_id</code> and <code>copies</code> from <code>order_items</code>, with one row for each game."),
    same("Shows the 5 best sellers in order", "Sort by <code>copies</code>, biggest first, then by <code>game_id</code>.", order=True), need("CREATE TABLE"), RUNS],
   L("DROP TABLE IF EXISTS", "  game_totals;", "-- 1: create the table", *TOTALS[2:], "-- 2: fill it", *FILLIT, "-- 3: show the top 5", "SELECT * FROM game_totals", "ORDER BY copies DESC,", "  game_id", "LIMIT 5;"), project=True),
 task(JOB.format(2, "a new sale"), "<p>Write a trigger that runs <strong>after a sale is added</strong> to <code>order_items</code>, and adds the quantity to the total of that game.</p><ul><li>Lava Builder (game 29) has never been sold, so it is not in the table yet. Your trigger must <strong>add</strong> the game if it is not there.</li><li>" + RESET + "</li></ul><p>The code sells 2 copies, so game 29 should have a total of 2.</p>",
   L(*READY, "", "-- Your trigger:", "", "-- A sale:", *sale((29, 2)), *ONE(29)), "In the body, use an UPSERT: INSERT INTO game_totals VALUES (NEW.game_id, NEW.quantity) ON CONFLICT (game_id) DO UPDATE SET copies = copies + excluded.copies;",
   [works("A sale adds to the total, or adds the game", "Use an UPSERT in the body, with <code>NEW.game_id</code> and <code>NEW.quantity</code>.", (BUY(29, 3) + "; " + BUY(29, 1), ALLTOTALS), (BUY(7, 4), ALLTOTALS)), TRIGGER, RUNS],
   L(*READY, "", "-- Your trigger:", *ADDED, "", "-- A sale:", *sale((29, 2)), *ONE(29)), project=True),
 task(JOB.format(3, "a sale is cancelled"), "<p>Write a trigger that runs <strong>after a sale is deleted</strong> from <code>order_items</code>, and takes the quantity away from the total of that game.</p><ul><li>" + RESET + "</li></ul><p>The code deletes a sale of 1 copy of game 33, so its total should go from 2 to 1.</p>",
   L(*READY, "", "-- Your trigger:", "", "-- Cancel a sale:", "DELETE FROM order_items", "WHERE item_id = 150;", *ONE(33)), "AFTER DELETE ON order_items. The deleted row is OLD, so take OLD.quantity from the total of OLD.game_id.",
   [works("A cancelled sale is taken from the total", "Take <code>OLD.quantity</code> away from the game in <code>OLD.game_id</code>.", ("DELETE FROM order_items WHERE item_id IN (2, 4)", ALLTOTALS), ("DELETE FROM order_items WHERE order_id = 2", ALLTOTALS)), TRIGGER, RUNS],
   L(*READY, "", "-- Your trigger:", *REMOVED, "", "-- Cancel a sale:", "DELETE FROM order_items", "WHERE item_id = 150;", *ONE(33)), project=True),
 task(JOB.format(4, "the quantity changes"), "<p>Write a trigger that runs <strong>after the quantity is updated</strong> in <code>order_items</code>. Take away the old number, and add the new one.</p><ul><li>" + RESET + "</li></ul><p>The code changes a sale of game 14 from 3 copies to 5, so its total should go from 10 to 12.</p>",
   L(*READY, "", "-- Your trigger:", "", "-- Change a sale:", "UPDATE order_items", "SET quantity = 5", "WHERE item_id = 1;", *ONE(14)), "AFTER UPDATE OF quantity ON order_items. Then SET copies = copies - OLD.quantity + NEW.quantity.",
   [works("The total changes by the right number", "Take away <code>OLD.quantity</code> and add <code>NEW.quantity</code>.", ("UPDATE order_items SET quantity = 6 WHERE item_id = 2", ALLTOTALS), ("UPDATE order_items SET quantity = 1 WHERE order_id < 4", ALLTOTALS)), TRIGGER, RUNS],
   L(*READY, "", "-- Your trigger:", *CHANGED, "", "-- Change a sale:", "UPDATE order_items", "SET quantity = 5", "WHERE item_id = 1;", *ONE(14)), project=True),
 task(JOB.format(5, "say no, then check"), "<p>The three triggers are ready. One problem is left: a sale of 0 or -2 copies makes the totals wrong.</p><p>Write a trigger that <strong>stops</strong> a new sale if the quantity is <strong>less than 1</strong>. The message is <code>Sell 1 copy or more</code>.</p>"
   "<p>Then the code makes three changes and runs the self-check in both directions. Both numbers should be 0.</p><ul><li>" + RESET + "</li></ul>",
   L(*READY, *ADDED, *REMOVED, *CHANGED, "", "-- Your trigger:", "", "-- Three changes:", *sale((29, 2)), "DELETE FROM order_items", "WHERE item_id = 150;", "UPDATE order_items", "SET quantity = 5", "WHERE item_id = 1;", "", "-- The self-check:", *WRONG),
   "BEFORE INSERT ON order_items, WHEN NEW.quantity < 1, then SELECT RAISE(ABORT, 'Sell 1 copy or more');",
   [refuses("Stops a sale of 0 or fewer, and allows a sale of 1", "Use <code>WHEN NEW.quantity &lt; 1</code> with <code>RAISE</code>, in a BEFORE INSERT trigger.", [BUY(5, 0), BUY(5, -2)], [BUY(5, 1), BUY(5, 4)]),
    same("The self-check shows 0 and 0", "Keep the other triggers and the self-check as they are."), need("RAISE"), RUNS],
   L(*READY, *ADDED, *REMOVED, *CHANGED, "", "-- Your trigger:", *CHECKED, "", "-- Three changes:", *sale((29, 2)), "DELETE FROM order_items", "WHERE item_id = 150;", "UPDATE order_items", "SET quantity = 5", "WHERE item_id = 1;", "", "-- The self-check:", *WRONG), project=True),
 learn("The job is done",
   "<p>Your table now keeps itself right when a sale is added, deleted or changed, and it says no to a bad sale. You also have a query that proves it.</p>"
   "<p>One thing to know: if a game's only sale is deleted, its total becomes 0 and the row stays. The self-check shows that row, because the game is not in the real totals. The total is still right.</p>"),
 db=SMALL)

# ---------- Lesson 5 ----------
lesson("section-8-final-quiz", "Final Quiz, Certificate and What Next",
 "Check what you learned in the whole course, then print your certificate.",
 learn("What you can do now",
   "<p>Well done, analyst! You can now:</p><ul><li>build a long query from named steps, and make a calendar with no gaps;</li><li>join a table to itself, and walk down a tree;</li><li>rank rows, and find the top 3 in every group;</li>"
   "<li>show running totals, changes and moving averages;</li><li>combine lists and clean messy data;</li><li>write an UPSERT and a trigger;</li><li>read a query plan, and make a slow query faster.</li></ul><p>Answer the final quiz, then print your certificate.</p>"),
 quiz("What does WITH do?", ["Gives a query a name, so you can use it like a table", "Saves a query in the database for ever", "Joins two tables", "Makes a query run faster every time"], "A named step lives only as long as the query. A view is saved in the database."),
 quiz("A recursive query never stops. What is missing?", ["A stopping rule in WHERE", "A LEFT JOIN", "A GROUP BY", "An index"], "Without a stopping rule, each round makes one more row."),
 quiz("Every row of staff has a manager_id. How do you show each person next to their manager?", ["Join staff to itself, with two short names", "Join staff to orders", "Use UNION on staff", "Use CROSS JOIN with no WHERE"], "A self join uses the same table twice, so each copy needs its own short name."),
 quiz("What is the difference between GROUP BY genre and OVER (PARTITION BY genre)?", ["OVER keeps every row", "OVER is only for dates", "GROUP BY keeps every row", "There is no difference"], "GROUP BY gives one row for each group. A window adds the result to each row."),
 quiz("The scores are 90, 80, 80 and 70. What does RANK give the score 70?", ["4", "3", "2", "1"], "The two 80s share place 2, so place 3 is empty. DENSE_RANK gives 3."),
 quiz("Which function shows the value from the row before?", ["LAG", "LEAD", "RANK", "SUBSTR"], "LAG looks back, and LEAD looks ahead."),
 quiz("Which one keeps rows that repeat?", ["UNION ALL", "UNION", "INTERSECT", "EXCEPT"], "The other three take out repeated rows."),
 quiz("Which words can a DELETE trigger use?", ["OLD only", "NEW only", "OLD and NEW", "excluded"], "After a DELETE there is no new row."),
 quiz("Why is WHERE visit_date >= '2026-01-01' often faster than using strftime on visit_date?", ["An index on the date can help", "It is shorter to type", "Dates are smaller than text", "It returns fewer columns"], "With no function around the column, the database can jump to the right place in the index."),
 quiz("Sales went from 400 to 380. Which finding is right?", ["Sales fell by 5%", "Sales fell by 20%", "Sales fell by 5.3%", "Sales rose by 5%"], "380 - 400 = -20, and -20 x 100 / 400 = -5."),
 fill("Complete the query for the 3 dearest games in every genre.",
   L("WITH ranked AS (", "  SELECT title, genre, price,", "    [[RANK()]] OVER (", "      [[PARTITION BY]] genre", "      ORDER BY price DESC)", "      AS place", "  FROM games)", "SELECT * FROM ranked", "WHERE place <= 3;"), ["GROUP BY", "COUNT()", "LAG()"], "Rank inside each genre in a step, then filter the step."),
 fill("Complete the running total of orders.",
   L("WITH monthly AS (", "  SELECT", "    strftime('%Y-%m',", "      order_date) AS month,", "    COUNT(*) AS total", "  FROM orders", "  GROUP BY month)", "SELECT month,", "  SUM(total) [[OVER]] (", "    [[ORDER BY]] month)", "FROM monthly;"), ["WHERE", "GROUP BY", "HAVING"], "SUM with ORDER BY inside OVER adds up the rows so far."),
 learn("What next?",
   "<p>You have finished SQL Advanced, the last of the three SQL courses. Here is where to go next:</p><ul><li><a href=\"../python-course/\">Python Basic</a>: write programs that draw with a turtle.</li><li><a href=\"../php-course/\">PHP Basic</a>: write code that runs on a server and builds web pages.</li><li><a href=\"../php-course-2/\">PHP and SQL</a>: after PHP Basic, build web pages that use a database.</li><li><a href=\"../js-course/\">JavaScript Basic</a>: make web pages that do things.</li>"
   "<li><a href=\"../excel-course/\">Excel Basic</a>: work with data in a spreadsheet.</li><li><a href=\"../access-course/\">Access Basic</a>: build a database with tables, forms and reports. New lessons are still being added.</li></ul>"
   "<p>Keep practising too. Write a report about something you like, such as music, sport or books.</p>"),
 db=SMALL, certificate=True, certificate_text="and wrote two full shop reports with SQL: named steps, rankings, trends, clean data, triggers and faster queries.")

# Numbers the text states, checked by --test: (database, query, value)
_J = "FROM order_items i JOIN games g USING (game_id) JOIN orders o USING (order_id)"
_M = lambda y, last="12-31": f"(SELECT SUM(price * quantity) {_J} WHERE order_date BETWEEN '{y}-01-01' AND '{y}-{last}')"   # noqa: E731
_N = lambda a, b: f"SELECT customer_id FROM orders WHERE order_date BETWEEN '{a}' AND '{b}'"   # noqa: E731
FACTS = [
    (LARGE, "SELECT MIN(order_date) || MAX(order_date) FROM orders", "2023-01-012026-11-30"), (LARGE, "SELECT COUNT(*) FROM orders WHERE order_date >= '2026-01-01'", 23316), (LARGE, "SELECT COUNT(*) FROM orders WHERE order_date LIKE '2025%'", 25760),
    (LARGE, "SELECT COUNT(*) FROM orders WHERE order_date BETWEEN '2025-01-01' AND '2025-11-30'", 23550),
    (LARGE, f"SELECT ROUND(({_M(2026)} - {_M(2025)}) * 100 / {_M(2025)}, 1)", -10.6), (LARGE, f"SELECT ROUND(({_M(2026)} - {_M(2025, '11-30')}) * 100 / {_M(2025, '11-30')}, 1)", -2.5), (LARGE, f"SELECT ROUND({_M(2026)} - {_M(2025, '11-30')}, 2)", -48703.14),
    (LARGE, " ".join([*BYMONTH, "SELECT group_concat(month) FROM months WHERE y2026 > y2025"]), "09,11"), (LARGE, " ".join([*BYMONTH, "SELECT month || ROUND(MIN(y2026 - y2025)) FROM months"]), "08-19774.0"),
    (LARGE, " ".join([*GENRES, "SELECT ROUND(SUM(CASE WHEN genre IN ('Platform', 'Strategy') THEN y2025 - y2026 END) / SUM(y2025 - y2026), 2) FROM genres"]), 0.75),
    (LARGE, f"SELECT COUNT(*) FROM ({_N('2025-01-01', '2025-11-30')} EXCEPT {_N('2026-01-01', '2026-11-30')})", 3723), (LARGE, f"SELECT COUNT(*) FROM ({_N('2026-01-01', '2026-11-30')} EXCEPT {_N('2025-01-01', '2025-11-30')})", 4501),
    (LARGE, "SELECT COUNT(DISTINCT customer_id) FROM orders WHERE order_date >= '2026-01-01'", 13470), (LARGE, "SELECT COUNT(*) FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM orders)", 1853),
    (LARGE, f"SELECT COUNT(DISTINCT customer_id) {_J} WHERE order_date BETWEEN '2025-01-01' AND '2025-11-30'", 12687), (LARGE, f"SELECT COUNT(DISTINCT customer_id) {_J}", 18147),
    (LARGE, " ".join([*step("n", NOVEMBER), "SELECT COUNT(*) FROM n JOIN games USING (game_id) WHERE sold > stock"]), 119),
    (SMALL, "SELECT COUNT(DISTINCT game_id) || ' ' || SUM(quantity) FROM order_items", "39 241"), (SMALL, "SELECT quantity FROM order_items WHERE item_id = 1", 3), (SMALL, "SELECT COUNT(*) FROM order_items WHERE game_id = 29", 0),
]

if __name__ == "__main__":
    check_lines(lessons)
    if "--test" in sys.argv:
        sys.exit(1 if test_lessons(lessons, FACTS, LARGE) else 0)
    save(lessons, 8)
