"""Builds content/sql-course-3/notes-1.json (SQL Advanced Section 1 notes; key word cards, alt text and Remember points come from
make_sql3_section1.py). Run: python3 scripts/make_sql3_notes1.py
Same pattern as make_sql2_notes8.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution. The third concept sets "db": "shop-large".
Later notes scripts import concept_for, check and save_notes from here."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql3_section1 import (T1, ALT1, REM1, SC3, MAX, L, LARGE, SMALL, use, run, end, step, counting, calendar, DEAR, COUNTS, TOTALS, BIG, NAMES,   # noqa: E402
                                MONTHS, MONTHCOL, ONMONTH, REPORT)
from make_sql_notes4 import task   # noqa: E402


def concept_for(terms, alts, rems):
    def concept(id_, title, intro, names, steps, pic, example, mistakes, rem, practice, db=None):
        return {"id": id_, "lesson": id_, "title": title, **({"db": db} if db else {}), "intro": intro, "terms": [{"term": terms[n]["word"], "say": terms[n]["say"]} for n in names], "steps": steps,
                "images": [{"src": f"sql-course-3/{name}.svg", "alt": alts[key]} for name, key in (pic if isinstance(pic, list) else [pic])],
                "example": {"title": example[0], "intro": example[1], "code": example[2], "explain": example[3]},
                "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "remember": rems[rem], "practice": practice}
    return concept


concept = concept_for(T1, ALT1, REM1)
TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"
STOCK = L("SELECT genre,", "  SUM(stock) AS total", "FROM games", "GROUP BY genre")
CITYORDERS = L("SELECT c.city,", "  COUNT(*) AS total", "FROM orders AS o", "INNER JOIN customers AS c", "ON o.customer_id", "  = c.customer_id", "WHERE c.city IS NOT NULL", "GROUP BY c.city")
SPRING = step("months", calendar("2025-10-01", "2026-03-01"), recursive=True)
WEEKS = L("SELECT '2026-01-01' AS day", "UNION ALL", "SELECT DATE(day, '+7 days')", "FROM weeks", "WHERE day < '2026-01-29'")
NOVDAYS = step("days", calendar("2026-11-01", "2026-11-30", "+1 day", "days"), recursive=True)

concepts = [
 concept("name-a-step", "Naming a step with WITH",
  "<p><strong>WITH</strong> gives a query a name. The main query then uses that name like a table. A named step is also called a <strong>CTE</strong>. It does the same job as a subquery in FROM, but you can read it from top to bottom.</p>",
  ["WITH", "Named step", "CTE"],
  ["Write the first query on its own, and run it.", "Put WITH, a name, AS and an opening bracket above it.", "Close the bracket after its last line, with no semicolon.", "Write the main query below, and use the name after FROM."],
  ("sql3-named-step", "named"),
  ("Racing games that are running low", TRY + "<p>Then change Racing to Puzzle.</p>", L(*step("racing", L("SELECT title, stock", "FROM games", "WHERE genre = 'Racing'")), "SELECT title, stock", "FROM racing", "WHERE stock < 10;"),
   ["The step finds the Racing games.", "The main query keeps those with fewer than 10 in stock."]),
  [("WITH dear AS (\n  SELECT title\n  FROM games);\nSELECT * FROM dear;", "The semicolon cuts the query in two, so the first part has no main query.", "WITH dear AS (\n  SELECT title\n  FROM games)\nSELECT * FROM dear;"),
   ("WITH dear AS\n  SELECT title\n  FROM games", "The step needs round brackets.", "WITH dear AS (\n  SELECT title\n  FROM games)")], 1,
  [task("Easy", "Count the Phone games", "<p>Make a step called <code>phone</code> with every game on the Phone platform. Then count its rows.</p>", L("-- Count the Phone games"),
        L("-- Count the Phone games", *step("phone", L("SELECT * FROM games", "WHERE platform = 'Phone'")), "SELECT COUNT(*) FROM phone;"), ["The step has the WHERE line.", "The main query needs only COUNT(*) and the name of the step."]),
   task("Medium", "A column with no name", "<p>This query should find the biggest stock total of any genre. It stops with an error. Fix it.</p>", L(*step("stocks", L("SELECT genre, SUM(stock)", "FROM games", "GROUP BY genre")), "SELECT MAX(total)", "FROM stocks;"),
        L(*step("stocks", STOCK), "SELECT MAX(total)", "FROM stocks;"), ["Give the sum a name with AS total, inside the step.", "The main query can use only names that the step gives."], broken=True),
   task("Challenge", "The average number of games", "<p>How many games does each genre have, on average? Count the games for each genre in a step. Then show the average, rounded to 1 decimal place.</p>", L("-- Average games in a genre"),
        L("-- Average games in a genre", *step("genres", L("SELECT genre,", "  COUNT(*) AS total", "FROM games", "GROUP BY genre")), "SELECT ROUND(AVG(total), 1)", "FROM genres;"), ["There are 40 games in 7 genres.", "You cannot write AVG(COUNT(*)), so do the count first, in the step."])]),

 concept("two-steps-in-one-query", "Two or more steps",
  "<p>A query can have several named steps. Put a <strong>comma</strong> between them. Each step can use the steps above it, and the <strong>main query</strong> at the end gives the result.</p>",
  ["Comma between steps", "Main query"],
  ["Say each job in a few words: add up, keep the big ones, count.", "Write the first step, with a main query that shows it.", "Add a comma and the next step.", "Change the main query to show the new step.", "When every step is right, write the real main query."],
  ("sql3-two-steps", "two"),
  ("names for the biggest orders", TRY, L(*step("totals", TOTALS, last=False), *step("big", BIG, first=False), "SELECT c.first_name,", "  ROUND(b.money, 2)", "FROM big AS b", "INNER JOIN orders AS o", "ON b.order_id = o.order_id", "INNER JOIN customers AS c", "ON o.customer_id", "  = c.customer_id", "ORDER BY b.money DESC;"),
   ["The steps find the 7 orders over 200.", "The main query joins them to orders and customers, to get the names."]),
  [("WITH a AS (...),\nWITH b AS (...)", "WITH is written only once.", "WITH a AS (...),\nb AS (...)"),
   ("b AS (...),\nSELECT * FROM b;", "There is no comma after the last step.", "b AS (...)\nSELECT * FROM b;")], 2,
  [task("Easy", "Look inside a step", "<p>This query counts the orders worth more than 200. Change only the main query, so that it shows every row of <code>big</code>.</p>", L(*step("totals", TOTALS, last=False), *step("big", BIG, first=False), "SELECT COUNT(*)", "FROM big;"),
        L(*step("totals", TOTALS, last=False), *step("big", BIG, first=False), "SELECT * FROM big;"), ["7 rows, each with an order_id and its money.", "One value is 308.90000000000003. Computers store some decimals like this. Use ROUND(money, 2) to tidy them."]),
   task("Medium", "Put the steps together", "<p>This query should count the cheap Puzzle games. It stops with an error. Fix it.</p>", L("WITH puzzle AS (", "  SELECT * FROM games", "  WHERE genre = 'Puzzle')", "WITH cheap AS (", "  SELECT * FROM puzzle", "  WHERE price < 20)", "SELECT COUNT(*) FROM cheap;"),
        L("WITH puzzle AS (", "  SELECT * FROM games", "  WHERE genre = 'Puzzle'),", "cheap AS (", "  SELECT * FROM puzzle", "  WHERE price < 20)", "SELECT COUNT(*) FROM cheap;"), ["Take out the second WITH, and put a comma after the first bracket."], broken=True),
   task("Challenge", "Customers with just one order", "<p>Show the <strong>first_name</strong> of each customer who has ordered exactly <strong>once</strong>, in A to Z order. Use a step for the number of orders.</p>", L("-- Just one order"),
        L("-- Just one order", *step("counts", COUNTS), "SELECT c.first_name", "FROM counts AS n", *NAMES, "WHERE n.total = 1", "ORDER BY c.first_name;"), ["The step gives customer_id and total.", "Join it to customers, then keep a total of 1."])]),

 concept("use-a-step-twice", "Using a step twice",
  "<p>You can use the same step more than once in a query. This is handy when you <strong>compare each row with all the rows</strong>, such as each city with the average city. This page uses the big data set.</p>",
  ["Reuse a step"],
  ["Write a step with one row for each thing, and its total.", "Put the step after FROM in the main query.", "In WHERE, compare the total with a subquery.", "In the subquery, use the same step again."],
  ("sql3-use-twice", "twice"),
  ("cities with more orders than average", TRY, L(*step("cities", CITYORDERS), "SELECT city, total", "FROM cities", "WHERE total > (", "  SELECT AVG(total)", "  FROM cities)", "ORDER BY total DESC;"),
   ["The step gives one row for each city.", "Three cities are above the average."]),
  [("WHERE total > AVG(total)", "WHERE tests one row at a time, so it cannot find an average.", "WHERE total > (\n  SELECT AVG(total)\n  FROM cities)"),
   ("WITH orders AS (\n  SELECT ...\n  FROM orders)", "The step has the name of a real table, and it reads from that name too.", "WITH counts AS (\n  SELECT ...\n  FROM orders)")], 3,
  [task("Easy", "Below the average", "<p>Change this query, so that it counts the customers with <strong>fewer</strong> orders than the average.</p>", L(*step("counts", COUNTS), "SELECT COUNT(*)", "FROM counts", "WHERE total > (", "  SELECT AVG(total)", "  FROM counts);"),
        L(*step("counts", COUNTS), "SELECT COUNT(*)", "FROM counts", "WHERE total < (", "  SELECT AVG(total)", "  FROM counts);"), ["Change > to <.", "9,405 below and 8,742 above make 18,147 customers."]),
   task("Medium", "A total in WHERE", "<p>This query should show the genre with the most games. It stops with an error. Fix it.</p>", L(*step("genres", L("SELECT genre,", "  COUNT(*) AS total", "FROM games", "GROUP BY genre")), "SELECT genre, total", "FROM genres", "WHERE total = MAX(total);"),
        L(*step("genres", L("SELECT genre,", "  COUNT(*) AS total", "FROM games", "GROUP BY genre")), "SELECT genre, total", "FROM genres", "WHERE total = (", "  SELECT MAX(total)", "  FROM genres);"), ["Put MAX in a subquery that reads the same step."], broken=True),
   task("Challenge", "The busiest customers", "<p>Show the <strong>customer_id</strong> and <strong>total</strong> for every customer who has the <strong>most orders</strong> of all.</p>", L("-- The busiest customers"),
        L("-- The busiest customers", *step("counts", COUNTS), "SELECT customer_id, total", "FROM counts", "WHERE total = (", "  SELECT MAX(total)", "  FROM counts);"), ["The biggest total is 18.", "If you used LIMIT 1, you would not know if two customers had the same total."])], db=LARGE),

 concept("counting-with-a-recursive-query", "Recursive queries",
  "<p>A <strong>recursive query</strong> is a step that reads from itself. It begins with a <strong>starting row</strong>, and each round makes a new row from the row before. The <strong>stopping rule</strong> in WHERE ends it.</p>",
  ["Recursive query", "Starting row", "UNION ALL", "Stopping rule", "Endless query"],
  ["Write WITH RECURSIVE and a name.", "Write the starting row, and name its column with AS.", "Write UNION ALL.", "Write a second SELECT that changes the value and reads from the step.", "Add the stopping rule with WHERE."],
  [("sql3-recursive", "recursive"), ("sql3-stopping-rule", "stop")],
  ("the 7 times table", TRY, L(*step("nums", counting(1, "n + 1", "n < 12", "nums"), recursive=True), "SELECT n, n * 7 AS answer", "FROM nums;"), ["The step makes the numbers 1 to 12.", "The main query multiplies each one by 7."]),
  [("SELECT 1\nUNION ALL\nSELECT n + 1 FROM nums", "The first column has no name, so there is no column called n.", "SELECT 1 AS n\nUNION ALL\nSELECT n + 1 FROM nums"),
   ("SELECT n + 1 FROM nums", "There is no stopping rule, so the query never ends by itself.", "SELECT n + 1 FROM nums\nWHERE n < 10")], 4,
  [task("Easy", "Count in tens", "<p>Show 10, 20, 30 and so on, up to 100.</p>", L("-- Count in tens"), L("-- Count in tens", *step("tens", counting(10, "n + 10", "n < 100", "tens"), recursive=True), "SELECT n FROM tens;"), ["Start at 10 and add 10.", "The stopping rule is WHERE n < 100."]),
   task("Medium", "One too many", "<p>This query should count from 1 to 8, but it goes too far. Fix it.</p>", L(*step("nums", counting(1, "n + 1", "n <= 8", "nums"), recursive=True), "SELECT n FROM nums;"),
        L(*step("nums", counting(1, "n + 1", "n < 8", "nums"), recursive=True), "SELECT n FROM nums;"), ["The test looks at the row before.", "With <=, the row 8 makes one more row, 9."]),
   task("Challenge", "Double it", "<p>Start at 1 and <strong>double</strong> the number each time: 1, 2, 4, 8 and so on. Stop at 1,024.</p>", L("-- Double it"), L("-- Double it", *step("doubles", counting(1, "n * 2", "n < 1024", "doubles"), recursive=True), "SELECT n FROM doubles;"),
        ["Use n * 2 in place of n + 1.", "11 rows. Computers use these numbers a lot."])]),

 concept("a-calendar-with-no-gaps", "A calendar with no gaps",
  "<p>GROUP BY cannot show a month with no rows. So make a <strong>calendar step</strong> with every month, then LEFT JOIN the orders to it. An empty month gets a <strong>zero row</strong>.</p>",
  ["Calendar step", "Date step", "Zero row"],
  ["Make the calendar with a recursive query and a date step.", "Run it, and check the first and last dates.", "Put the calendar after FROM.", "LEFT JOIN the orders, and compare the month of both dates in ON.", "Count a column from orders, and group by the month."],
  ("sql3-calendar", "gap"),
  ("only the months with no orders", TRY, L(*MONTHS, "SELECT", *MONTHCOL, "  COUNT(o.order_id) AS total", "FROM months AS m", "LEFT JOIN orders AS o", *ONMONTH, "GROUP BY month", "HAVING total = 0;"), ["HAVING keeps only the groups with a total of 0.", "December 2025 is the only one."]),
  [("COUNT(*) AS total", "This counts the calendar row too, so an empty month shows 1.", "COUNT(o.order_id) AS total"),
   ("INNER JOIN orders AS o", "INNER JOIN keeps only months with a match, so the empty month is lost.", "LEFT JOIN orders AS o"),
   ("SELECT '2026-01-31' AS day", "Not every month has a day 31, so the next date is 3 March.", "SELECT '2026-01-01' AS day")], 5,
  [task("Easy", "Every seven days", "<p>Show the dates from 1 January 2026 to 29 January 2026, <strong>7 days</strong> apart.</p>", L("-- Every seven days"), L("-- Every seven days", *step("weeks", WEEKS, recursive=True), "SELECT day FROM weeks;"), ["The date step is '+7 days'.", "5 rows."]),
   task("Medium", "Where did December go?", "<p>This report should have 6 rows, with a 0 for December. Fix it.</p>", L(*SPRING, "SELECT", *MONTHCOL, "  COUNT(o.order_id) AS total", "FROM months AS m", "INNER JOIN orders AS o", *ONMONTH, "GROUP BY month", "ORDER BY month;"),
        L(*SPRING, "SELECT", *MONTHCOL, "  COUNT(o.order_id) AS total", "FROM months AS m", "LEFT JOIN orders AS o", *ONMONTH, "GROUP BY month", "ORDER BY month;"), ["Change INNER JOIN to LEFT JOIN, so that every month stays."]),
   task("Challenge", "Quiet days", "<p>On how many days in <strong>November 2026</strong> were there <strong>no orders</strong>? Show one number.</p>", L("-- Quiet days"),
        L("-- Quiet days", *NOVDAYS, "SELECT COUNT(*)", "FROM days AS d", "LEFT JOIN orders AS o", "ON o.order_date = d.day", "WHERE o.order_id IS NULL;"), ["Make a step with all 30 days.", "LEFT JOIN with IS NULL finds the days with no match.", "There were orders on only 4 days."])]),
]

notes = {"title": "Section 1 notes: Queries in Steps",
         "summary": "Step-by-step notes for Section 1: naming steps with WITH, using a step twice, counting with a recursive query and making a calendar with no gaps, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says (a number: how many rows)
SHOWS = {"Count the Phone games": None, "A column with no name": None, "The average number of games": [(5.7,)], "Look inside a step": 7, "Put the steps together": None, "Customers with just one order": 3,
         "Below the average": [(9405,)], "A total in WHERE": [("Strategy", 210)], "The busiest customers": None, "Count in tens": 10, "One too many": 8, "Double it": 11, "Every seven days": 5, "Where did December go?": 6, "Quiet days": [(26,)]}


def check(concepts, shows, start):
    """Runs every example, starter and solution. Returns the number of problems"""
    bad = 0
    for c in concepts:
        use(c.get("db") or start)
        for t in c["practice"]:
            _, got, err, every = run(t["solution"])
            _, first, serr, _ = run(t["starter"])
            want = shows[t["title"]]
            ok = bool(got) and bool(got[1]) and (want is None or (len(got[1]) == want if isinstance(want, int) else got[1] == want))
            if err or not ok:
                bad += 1; print("SOLUTION", c["id"], t["title"], err, got)
            if want is None:
                print("  shows", t["title"], got and got[1][:5])
            if t.pop("_broken", False) != bool(serr):
                bad += 1; print("BROKEN?", c["id"], t["title"], serr)
            if first and got and first[1] == got[1]:
                bad += 1; print("STARTER IS ALREADY RIGHT", c["id"], t["title"])
        _, got, err, every = run(c["example"]["code"])
        print("example", c["id"], err or [e[1][:12] for e in every])
        bad += bool(err)
        for line in sum([c["example"]["code"]] + [t["starter"] + t["solution"] for t in c["practice"]], []) + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"]).split("\n"):
            if len(line) > MAX:
                print("LONG", c["id"], repr(line))
    return bad


def save_notes(notes, number):
    json.dump(notes, open(SC3 / f"notes-{number}.json", "w"), indent=1, ensure_ascii=False)
    open(SC3 / f"notes-{number}.json", "a").write("\n")
    print("concepts", len(notes["concepts"]), "tasks", sum(len(c["practice"]) for c in notes["concepts"]))


if __name__ == "__main__":
    if check(concepts, SHOWS, SMALL):
        sys.exit(1)
    save_notes(notes, 1)
