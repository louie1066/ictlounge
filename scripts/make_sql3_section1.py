"""Builds content/sql-course-3/section-1.json (SQL Advanced, Section 1 Queries in Steps). Run: python3 scripts/make_sql3_section1.py
Same pattern as make_sql2_section8.py. Every lesson uses the small shop file ("db": "shop-small" on section 1 in course.json, because it has
a month with no orders), except lesson 3, which sets "db": "shop-large" (read only).
Diagrams: scripts/make_sql3_diagrams.py (section_1). Notes: scripts/make_sql3_notes1.py reuses T1, ALT1, REM1 and the code below.
Later sections import the helpers from here: SC3, img, builder, use, run, mark, check_lines, test_lessons and save.
"err" on an example or a predict quiz is the error it should stop with (tested, then left out of the JSON).
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sql2_section5 as s5   # noqa: E402
import make_sql2_section8 as s8   # noqa: E402
from make_sql2_section5 import L, MAX, RUNS, same, need, run   # noqa: E402
from make_sql2_section6 import quiz, predict, fill, task   # noqa: E402
from make_sql2_section8 import deep, end   # noqa: E402

SC3 = Path(__file__).resolve().parent.parent / "content" / "sql-course-3"
LARGE, SMALL, EXTRA = "shop-large", "shop-small", "shop-extra"   # EXTRA: the small shop with staff and old_customers (make_shop_extra.py)
mark = s8.mark


def img(name, alt):
    return {"src": f"sql-course-3/{name}.svg", "alt": alt, "width": 640, "height": 480}


def small(first=None):
    """The small shop, with a limit on the work done, so a recursive query with no stopping rule ends with the error "interrupted"."""
    db, left = (first or s8._small)(), [400]

    def tick():
        left[0] -= 1
        return left[0] < 0
    db.set_progress_handler(tick, 10000)
    return db


def _extra():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.deserialize((SC3.parent.parent / "files" / "sql-course" / "shop-extra.db").read_bytes())
    return db


def use(name):
    """run() and mark() start from this database"""
    s5.fk_db = s8.big if name == LARGE else (lambda: small(_extra)) if name == EXTRA else small


ALT1 = {
    "named": "A named step. The step is called dear. It is a query in brackets that finds the games with a price over 40, and it gives 8 rows. The main query below reads FROM dear, as if dear were a table, and counts the games in each genre.",
    "two": "Two steps in one query. The order_items table has 150 rows. The step totals adds up the money for each order, so it has 60 rows. The step big keeps the orders over 200, so it has 7 rows. The main query counts them and shows one number, 7.",
    "twice": "One step, used twice. The step counts has one row for each buyer: 18,147 rows. The main query reads it once to test each buyer, and once more to find the average, 5.51. The result is 8,742 buyers who ordered more than the average.",
    "recursive": "How a recursive query counts to 5. The starting row is 1. The second SELECT adds 1 to the row before, so 1 makes 2, 2 makes 3, 3 makes 4 and 4 makes 5. UNION ALL puts all the rows in one list. At 5 the test n is less than 5 is false, so the counting stops.",
    "stop": "With and without a stopping rule. With WHERE n < 5, the rows are 1, 2, 3, 4 and 5, and the query ends. With no WHERE, the rows are 1, 2, 3, 4, 5, 6, 7 and so on, and the query never ends by itself.",
    "gap": "The missing month. GROUP BY on its own shows October 2025 with 2 orders, November with 1 and January 2026 with 3. December is not there. With a calendar and a LEFT JOIN, the list has December too, with 0 orders.",
    "tools": "Three tools for long queries. To name a step, use WITH totals AS. To add another step, use a comma, then big AS. To make new rows, use WITH RECURSIVE, with a starting row, UNION ALL and a stopping rule.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}   # noqa: E731
T1 = {c["word"]: c for c in [
    _c("WITH", "Gives a query a name, so the main query can use it like a table.", "WITH dear AS (...)", "WITH"),
    _c("Named step", "A query in brackets with a name, written before the main query.", "dear AS (SELECT ...)", "dear"),
    _c("CTE", "The official name for a named step. It is short for common table expression.", "WITH totals AS (...)", "totals AS (...)"),
    _c("Comma between steps", "Separates one named step from the next.", "totals AS (...), big AS (...)", "),"),
    _c("Main query", "The last SELECT. It gives the result you see.", "SELECT * FROM big;"),
    _c("Reuse a step", "Use the same named step more than once in a query.", "FROM totals WHERE total > (SELECT AVG(total) FROM totals)", "FROM totals"),
    _c("Recursive query", "A step that uses its own name to make more rows.", "WITH RECURSIVE count_up AS (...)", "RECURSIVE count_up"),
    _c("Starting row", "The first row. The other rows grow from it.", "SELECT 1 AS n", "1"),
    _c("UNION ALL", "Puts the rows of two queries into one list.", "SELECT 1 UNION ALL SELECT 2", "UNION ALL"),
    _c("Stopping rule", "The WHERE test that ends the counting.", "WHERE n < 5"),
    _c("Endless query", "A recursive query that never stops by itself.", "SELECT n + 1 FROM count_up (no WHERE)", "no WHERE"),
    _c("Calendar step", "A step that makes one row for each month or day.", "months AS (...)", "months"),
    _c("Date step", "Moves a date forward, such as by one month.", "DATE(day, '+1 month')", "'+1 month'"),
    _c("Zero row", "A row that shows 0 because nothing happened.", "2025-12, 0", "0"),
]}

# Remember boxes, as approved by Mark (22 Dec 2026).
REM1 = {
    1: ["Write the named step first, then the main query.", "Put the step in round brackets after AS.", "The name works only in that one query. After it ends, the name is gone."],
    2: ["Write WITH once, and put a comma between the steps.", "Do not put a comma after the last step.", "A step can use the steps above it."],
    3: ["If you write the same subquery twice, make it a named step.", "Then you fix or change it in one place only.", "Do not give a step the name of a real table, because the step hides that table."],
    4: ["A recursive query needs a starting row, UNION ALL and a stopping rule.", "<code>WHERE n &lt; 5</code> counts up to 5, because the test looks at the row before.", "With no stopping rule, the query never ends by itself."],
    5: ["GROUP BY cannot show a month that has no rows. A calendar step can.", "Start from the calendar, then LEFT JOIN the orders.", "Use <code>COUNT(order_id)</code>, not <code>COUNT(*)</code>, to get 0 for an empty month.",
        "Start on day 1 of the month. One month after 31 January comes out as 3 March."],
    6: ["Build one step, test it, then add the next.", "Give each step a name that says what is in it.", "Use WITH to name a step, and WITH RECURSIVE to make new rows."],
}

# ---------- Code used more than once ----------


def step(name, lines, first=True, last=True, recursive=False):
    """A named step: its name line, the query moved in by 2 spaces, and the closing bracket (with a comma if another step follows)"""
    return [("WITH RECURSIVE " if recursive else "WITH " if first else "") + name + " AS ("] + end(deep(lines), ")" if last else "),")


DEAR = L("SELECT title, genre, price", "FROM games", "WHERE price > 40")
COUNTS = L("SELECT customer_id,", "  COUNT(*) AS total", "FROM orders", "GROUP BY customer_id")
TOTALS = L("SELECT i.order_id, SUM(", "  g.price * i.quantity)", "  AS money", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "GROUP BY i.order_id")
BIG = L("SELECT * FROM totals", "WHERE money > 200")
GMONEY = L("SELECT g.genre, SUM(", "  g.price * i.quantity)", "  AS money", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "GROUP BY g.genre")
NAMES = L("INNER JOIN customers AS c", "ON n.customer_id", "  = c.customer_id")


def counting(start, change, stop, name="count_up"):
    return L(f"SELECT {start} AS n", "UNION ALL", f"SELECT {change} FROM {name}", *([f"WHERE {stop}"] if stop else []))


def calendar(first, last, move="+1 month", name="months"):
    """The rows of a calendar step, from one date to another"""
    return L(f"SELECT '{first}' AS day", "UNION ALL", f"SELECT DATE(day, '{move}')", f"FROM {name}", f"WHERE day < '{last}'")


MONTHS = step("months", calendar("2025-07-01", "2026-06-01"), recursive=True)
ONMONTH = L("ON strftime('%Y-%m',", "    o.order_date)", "  = strftime('%Y-%m', m.day)")
MONTHCOL = L("  strftime('%Y-%m', m.day)", "    AS month,")
REPORT = L(*MONTHS, "SELECT", *MONTHCOL, "  COUNT(o.order_id) AS total", "FROM months AS m", "LEFT JOIN orders AS o", *ONMONTH, "GROUP BY month", "ORDER BY month;")

TRY = "Click <strong>Try it</strong>, then press <strong>Run</strong>"
TODAY = "<li>Prices are today's prices.</li>"
WITH = need("WITH")
REC = need("RECURSIVE")


def builder(terms, alts, rems, lessons):
    """learn() and lesson() for one section: its cards, alt texts, Remember boxes and the list its lessons go in"""
    def learn(title, html, names=(), pic=None, code=None, after=None, cheat=None, rem=None, err=None):
        st = {"type": "learn", "title": title, "html": html}
        if names:
            st["terms"] = [terms[t] for t in names]
        if pic:
            st["image"] = img(pic[0], alts[pic[1]])
        if code:
            st["code"] = code
        if after:
            st["after"] = "<ul>" + "".join(f"<li>{a}</li>" for a in after) + "</ul>"
        if cheat:
            st["cheat"] = [{"code": c, "say": s} for c, s in cheat]
        if rem:
            st["remember"] = rems[rem]
        if err:
            st["err"] = err
        return st

    def lesson(id_, title, summary, *steps, db=None, **more):
        lessons.append({"id": id_, "title": title, "summary": summary, **({"db": db} if db else {}), **more, "steps": list(steps)})
    return learn, lesson


lessons = []
learn, lesson = builder(T1, ALT1, REM1, lessons)

# ---------- Lesson 1 ----------
lesson("name-a-step", "Name a Step with WITH",
 "Give a query a name, then use it like a table, so a long query is easy to read from top to bottom.",
 learn("Give a query a name",
   "<p>How many dear games are in each genre? There are two jobs here: find the dear games, then count them.</p>"
   "<p><strong>WITH</strong> lets you do the first job and give it a name.</p><!--term--><p>The query in brackets is a <strong>named step</strong>. Here it is called <code>dear</code>, and the last SELECT uses it like a table.</p><!--term-->",
   ["WITH", "Named step"], pic=("sql3-named-step", "named"), code=L(*step("dear", DEAR), "SELECT genre,", "  COUNT(*) AS total", "FROM dear", "GROUP BY genre;"),
   after=[TRY + ": the 8 dear games, counted by genre.", "Read it from the top: first find the dear games, then count them.", "The step can give only what is after its SELECT: title, genre and price."],
   cheat=[("WITH dear AS (\n  SELECT ...\n)\nSELECT * FROM dear;", "Names a query, then uses it like a table.")]),
 learn("The same answer, easier to read",
   "<p>In SQL Intermediate you put a subquery in FROM. That works, but you must read it from the inside out. A named step gives the same answer, in the order you think.</p>"
   "<p>In books and on websites, a named step is called a <strong>CTE</strong>.</p><!--term-->",
   ["CTE"], code=L(*step("counts", COUNTS), "SELECT AVG(total)", "FROM counts;"),
   after=[TRY + ". A customer who has ordered makes 2.5 orders on average.", "The step counts the orders for each customer. The last two lines find the average.", "MySQL and SQL Server have WITH too, and it works in the same way."],
   cheat=[("WITH counts AS (\n  SELECT customer_id,\n    COUNT(*) AS total\n  ...\n)", "Name the counted column with AS, so the main query can use it.")]),
 learn("One query, then it is gone",
   "<p>A step is not a table, and it is not saved. It lasts for one query, up to the semicolon.</p><p>This code has two queries. The first one works. The second one cannot see <code>dear</code>, so it stops with an error.</p>",
   code=L(*step("dear", DEAR), "SELECT COUNT(*) FROM dear;", "SELECT * FROM dear;"), err="no such table: dear",
   after=[TRY + ", and read the yellow box.", "To keep a query for later, save it with CREATE VIEW.", "To use the step in the second query, write the step again."], rem=1),
 quiz("What does the main query do with a named step?", ["It uses it like a table", "It saves it in the database", "It runs it after the result is shown", "It changes the rows in it"], "The name goes after FROM or JOIN, just like the name of a table."),
 quiz("You want to use the same query next week. What should you make?", ["A view", "A named step", "A subquery", "A primary key"], "A view is saved in the database. A named step ends with its query."),
 predict("Predict: what will this query show? There are 40 games, and 8 of them cost more than 40.",
   L(*step("dear", DEAR), "SELECT COUNT(*) FROM games;"), ["40", "8", "32", "48"], "The main query reads from games, not from dear, so the step is not used. SQL gives no warning."),
 fill("Complete the query to count the Racing games.",
   L("[[WITH]] racing AS (", "  SELECT title FROM games", "  WHERE genre = 'Racing')", "SELECT COUNT(*)", "FROM [[racing]];"), ["FROM", "games", "GROUP BY"], "WITH names the step. The main query then reads from that name."),
 task("Spot the bug: cut in two", "<p>This query should count the dear games. It stops with an error. Press <strong>Run</strong>, then fix it.</p>",
   L(*end(step("dear", DEAR)), "SELECT COUNT(*)", "FROM dear;"), "The steps and the main query are one query. Take out the semicolon after the bracket.",
   [same("Shows 8", "Count the rows of <code>dear</code>."), WITH, RUNS],
   L(*step("dear", DEAR), "SELECT COUNT(*)", "FROM dear;")),
 task("Your turn: PC games", "<p>Make a step called <code>pc_games</code> with every game on the <strong>PC</strong> platform. Then show each <strong>genre</strong> and its number of PC games.</p>",
   L("-- PC games by genre"), "WITH pc_games AS (SELECT * FROM games WHERE platform = 'PC') SELECT genre, COUNT(*) FROM pc_games GROUP BY genre;",
   [same("Shows each genre and its number of PC games", "Keep the PC games in the step. Then count them for each genre."), WITH, need("GROUP BY"), RUNS],
   L("-- PC games by genre", *step("pc_games", L("SELECT * FROM games", "WHERE platform = 'PC'")), "SELECT genre, COUNT(*)", "FROM pc_games", "GROUP BY genre;")),
 task("Your turn: turn it round", "<p>This query finds the most copies sold of one game. The answer is right, but it is hard to read. Write it again with a named step called <code>sold</code>.</p>",
   L("-- The most copies", "SELECT MAX(copies)", "FROM (", "  SELECT game_id,", "    SUM(quantity) AS copies", "  FROM order_items", "  GROUP BY game_id", ") AS t;"), "Start with WITH sold AS ( and move the inside query there. After the bracket, write SELECT MAX(copies) FROM sold;",
   [same("Shows 14", "The answer is the biggest number of copies."), WITH, RUNS],
   L("-- The most copies", *step("sold", L("SELECT game_id,", "  SUM(quantity) AS copies", "FROM order_items", "GROUP BY game_id")), "SELECT MAX(copies)", "FROM sold;")))

# ---------- Lesson 2 ----------
lesson("two-steps-in-one-query", "Two Steps in One Query",
 "Add a second step that uses the first one, test one step at a time, and join a step to a table.",
 learn("A step that uses a step",
   "<p>How many orders are worth more than 200? First add up the money for each order. Then keep the big ones. Then count them.</p>"
   "<p>That is two steps and a count. Put a <strong>comma</strong> between the steps.</p><!--term--><p>The last SELECT is the <strong>main query</strong>. It gives the result you see.</p><!--term-->",
   ["Comma between steps", "Main query"], pic=("sql3-two-steps", "two"), code=L(*step("totals", TOTALS, last=False), *step("big", BIG, first=False), "SELECT COUNT(*)", "FROM big;"),
   after=[TRY + ": 7 orders.", "The step <code>big</code> reads from <code>totals</code>, the step above it.", "WITH is there only once, at the start."],
   cheat=[("WITH totals AS (\n  ...),\nbig AS (\n  SELECT * FROM totals\n  WHERE ...)\nSELECT * FROM big;", "Two steps, with a comma between them.")]),
 learn("Test one step at a time",
   "<p>When a long query gives a strange answer, look inside it. Change only the main query, so that it shows one step.</p><p>This is the same query with a new last part. It shows the first rows of <code>totals</code>.</p>",
   code=L(*step("totals", TOTALS, last=False), *step("big", BIG, first=False), "SELECT * FROM totals", "LIMIT 5;"),
   after=[TRY + ". One row is one order.", "Change totals to big, and run it again. One value looks odd: 308.90000000000003. Computers store some decimals like this, and ROUND tidies them.", "When each step is right, put the real main query back."],
   cheat=[("SELECT * FROM totals\nLIMIT 5;", "A main query that lets you look inside a step.")]),
 learn("Join a step to a table",
   "<p>A step works like a table, so you can join it too. The step <code>counts</code> has only customer numbers. A join adds the names.</p>",
   code=L(*step("counts", COUNTS), "SELECT c.first_name, n.total", "FROM counts AS n", *NAMES, "WHERE n.total = 5;"),
   after=[TRY + ". Ben has 5 orders, the most of any customer.", "A step can have a short name, like a table: <code>counts AS n</code>.", "The step must give the key, customer_id, or there is nothing to join on."], rem=2),
 quiz("A query has three named steps. How many times do you write WITH?", ["Once", "Twice", "Three times", "Four times"], "WITH goes before the first step only. Commas separate the others."),
 quiz("The second step gives no rows, and you do not know why. What is a good first test?", ["Make the main query show the first step", "Take out the commas between the steps", "Put a semicolon after each step", "Give both steps the same name"], "Check the first step on its own. If it is right, the mistake is in the second step."),
 predict("Predict: the step totals has 60 rows, one for each order. What will this query show?",
   L(*step("totals", TOTALS, last=False), *step("big", BIG, first=False), "SELECT COUNT(*)", "FROM totals;"), ["60", "7", "150", "67"], "The main query counts the rows of totals. The step big is there, but it is not used."),
 fill("Complete the query for the Phone games that cost less than 10.",
   L("WITH phone AS (", "  SELECT * FROM games", "  WHERE platform = 'Phone')[[,]]", "cheap AS (", "  SELECT * FROM [[phone]]", "  WHERE price < 10)", "SELECT title FROM cheap;"), [";", "WITH", "cheap"], "A comma separates the steps, and the second step reads from the first."),
 task("Spot the bug: two steps, one mistake", "<p>This query should count the orders worth more than 200. It stops with an error. Press <strong>Run</strong>, then fix it.</p>",
   L(*step("totals", TOTALS), *step("big", BIG, first=False), "SELECT COUNT(*)", "FROM big;"), "Look at the line where the first step ends. Something is missing after the bracket.",
   [same("Shows 7", "Count the orders in <code>big</code>."), WITH, RUNS],
   L(*step("totals", TOTALS, last=False), *step("big", BIG, first=False), "SELECT COUNT(*)", "FROM big;")),
 task("Your turn: the regulars", "<p>The first step is written for you. It counts the orders for each customer.</p><p>Add a second step called <code>regulars</code>, with the customers who have <strong>4 or more</strong> orders. Then show <strong>how many</strong> regulars there are.</p>",
   L("-- How many regulars?", *step("counts", COUNTS)), "Put a comma after the bracket. Then write regulars AS (SELECT * FROM counts WHERE total >= 4) and SELECT COUNT(*) FROM regulars;",
   [same("Shows 3", "Keep the customers with a total of 4 or more, then count them."), WITH, RUNS],
   L("-- How many regulars?", *step("counts", COUNTS, last=False), *step("regulars", L("SELECT * FROM counts", "WHERE total >= 4"), first=False), "SELECT COUNT(*)", "FROM regulars;")),
 task("Your turn: name the regulars", "<p>Now show the <strong>first_name</strong> and <strong>total</strong> for each of the 3 regulars.</p><ul><li>Join your step to <code>customers</code>.</li><li>Put the biggest total first. For the same total, use A to Z order of first_name.</li></ul>",
   L("-- Who are the regulars?", *step("counts", COUNTS)), "FROM counts AS n INNER JOIN customers AS c ON n.customer_id = c.customer_id WHERE n.total >= 4 ORDER BY n.total DESC, c.first_name;",
   [same("Shows the 3 regulars, biggest total first", "Show first_name and total for customers with 4 or more orders, biggest first, then A to Z.", order=True), WITH, need("JOIN"), RUNS],
   L("-- Who are the regulars?", *step("counts", COUNTS), "SELECT c.first_name, n.total", "FROM counts AS n", *NAMES, "WHERE n.total >= 4", "ORDER BY n.total DESC,", "  c.first_name;")))

# ---------- Lesson 3 ----------
ABOVE = L("WHERE total > (", "  SELECT AVG(total)", "  FROM counts);")
GCOUNT = L("SELECT genre,", "  COUNT(*) AS total", "FROM games", "GROUP BY genre")
lesson("use-a-step-twice", "Write It Once, Use It Twice",
 "Compare each row with the average of all the rows, without writing the same subquery twice.",
 learn("One step, two jobs",
   "<p>Which customers order more than the average? You need the number of orders for each customer <strong>twice</strong>: once to test each customer, and once to work out the average.</p>"
   "<p>With subqueries, you would write the same query two times. With a named step, you write it once and <strong>reuse</strong> it.</p><!--term-->",
   ["Reuse a step"], pic=("sql3-use-twice", "twice"), code=L(*step("counts", COUNTS), "SELECT COUNT(*)", "FROM counts", *ABOVE),
   after=[TRY + ": 8,742 of the 18,147 customers who have ordered.", "The name <code>counts</code> is in the main query twice.", "To look at only one year, you would add a WHERE line in one place."],
   cheat=[("FROM counts\nWHERE total > (\n  SELECT AVG(total)\n  FROM counts)", "Uses the same step twice: for the rows and for the average.")]),
 learn("A step can hide a table",
   "<p>What happens if a step has the same name as a real table? The step wins. In this query, <code>games</code> is not the games table. It is a list of cities.</p>",
   code=L("WITH games AS (", "  SELECT city", "  FROM customers)", "SELECT COUNT(*)", "FROM games;"),
   after=[TRY + ". It shows 20,000, the number of customers. The shop has 1,000 games.", "There is no error, so a mistake like this is hard to see.", "The real table is safe. It is hidden only in this query."], rem=3),
 quiz("Why is a named step better than writing the same subquery twice?", ["A change is made in one place only", "It is saved for the next query", "It can change the rows in a table", "It works without a main query"], "If you change one copy and forget the other, the answer is wrong and there is no error."),
 quiz("You are writing a step about orders. Which is the best name for it?", ["orders_2026", "orders", "customers", "SELECT"], "It says what is in the step. The names orders and customers belong to real tables, and SELECT is an SQL word."),
 predict("Predict: a customer who has ordered makes about 5.5 orders on average. The most is 18. What will this query show?",
   L(*step("counts", COUNTS), "SELECT MAX(total)", "FROM counts", "WHERE total < (", "  SELECT AVG(total)", "  FROM counts);"), ["5", "18", "5.5", "0"], "The query keeps the totals under 5.5, and the biggest whole number under 5.5 is 5."),
 fill("Complete the query for the customers with the most orders.",
   L(*step("counts", COUNTS), "SELECT customer_id, total", "FROM [[counts]]", "WHERE total = (", "  SELECT [[MAX(total)]]", "  FROM counts);"), ["orders", "AVG(total)", "COUNT(*)"], "The step is used twice: once for the rows, and once to find the biggest total."),
 task("Spot the bug: the wrong name", "<p>This query should count the customers with more than 10 orders. It stops with an error. Press <strong>Run</strong>, then fix it.</p>",
   L(*step("orders", COUNTS), "SELECT COUNT(*)", "FROM orders", "WHERE total > 10;"), "The step has the same name as the table it reads. Give the step a new name, and use that name in the main query.",
   [same("Shows the right number of customers", "Count the customers with more than 10 orders."), WITH, RUNS],
   L(*step("counts", COUNTS), "SELECT COUNT(*)", "FROM counts", "WHERE total > 10;")),
 task("Your turn: the big genres", "<p>The step counts the games in each genre. Show the <strong>genre</strong> and <strong>total</strong> for each genre with <strong>more games than the average genre</strong>. Put the biggest first.</p>",
   L("-- The big genres", *step("genres", GCOUNT)), "SELECT genre, total FROM genres WHERE total > (SELECT AVG(total) FROM genres) ORDER BY total DESC;",
   [same("Shows the 4 big genres, biggest first", "Compare each total with the average total of all the genres. Put the biggest first.", order=True), WITH, need("AVG"), RUNS],
   L("-- The big genres", *step("genres", GCOUNT), "SELECT genre, total", "FROM genres", "WHERE total > (", "  SELECT AVG(total)", "  FROM genres)", "ORDER BY total DESC;")),
 task("Your turn: cities above the average", "<p>Make a step called <code>cities</code> with each city and its number of <strong>customers</strong>. Leave out customers with no city.</p><p>Then show the <strong>city</strong> and the number for each city with <strong>more customers than the average city</strong>. Put the biggest first.</p>",
   L("-- Cities above the average"), "WITH cities AS (SELECT city, COUNT(*) AS people FROM customers WHERE city IS NOT NULL GROUP BY city), then compare people with (SELECT AVG(people) FROM cities).",
   [same("Shows the cities above the average, biggest first", "Count the customers in each city, without the NULL group. Then keep the cities above the average, biggest first.", order=True), WITH, need("AVG"), RUNS],
   L("-- Cities above the average", *step("cities", L("SELECT city,", "  COUNT(*) AS people", "FROM customers", "WHERE city IS NOT NULL", "GROUP BY city")), "SELECT city, people", "FROM cities", "WHERE people > (", "  SELECT AVG(people)", "  FROM cities)", "ORDER BY people DESC,", "  city;")),
 db=LARGE)

# ---------- Lesson 4 ----------
TO5 = step("count_up", counting(1, "n + 1", "n < 5"), recursive=True)
lesson("counting-with-a-recursive-query", "Counting with a Recursive Query",
 "Make a list of numbers with no table at all: start with one row, add more, and tell the query when to stop.",
 learn("Two lists into one",
   "<p>So far, every row has come from a table. SQL can make rows too. <code>SELECT 1</code> makes one row with the number 1 in it.</p><p><strong>UNION ALL</strong> puts the rows of two queries into one list.</p><!--term-->",
   ["UNION ALL"], code=L("SELECT 1 AS n", "UNION ALL", "SELECT 2;"),
   after=[TRY + ": two rows, 1 and 2.", "Both queries must give the same number of columns.", "The column takes its name from the first query."],
   cheat=[("SELECT 1 AS n\nUNION ALL\nSELECT 2;", "Two queries, one list of rows.")]),
 learn("A step that uses its own name",
   "<p>To count to 5 you could write five SELECTs. To count to 1,000 you need a better way.</p>"
   "<p>A <strong>recursive query</strong> is a step that reads from <strong>itself</strong>.</p><!--term--><p>It begins with a <strong>starting row</strong>. Then the second SELECT takes the row before, and makes the next one from it.</p><!--term-->",
   ["Recursive query", "Starting row"], pic=("sql3-recursive", "recursive"), code=L(*TO5, "SELECT n FROM count_up;"),
   after=[TRY + ": the numbers 1 to 5.", "Row 1 makes 2, row 2 makes 3, and so on.", "Change 5 to 1000 and run it again."],
   cheat=[("WITH RECURSIVE count_up AS (\n  SELECT 1 AS n\n  UNION ALL\n  SELECT n + 1 FROM count_up\n  WHERE n < 5)\nSELECT n FROM count_up;", "Counts from 1 to 5.")]),
 learn("Tell it when to stop",
   "<p>The WHERE line is the <strong>stopping rule</strong>. It looks at the row before. When the row before is 4, the test 4 &lt; 5 is true, so SQL makes 5. When it is 5, the test is false, and the counting stops.</p><!--term-->"
   "<p>With no WHERE line, you have an <strong>endless query</strong>. On this page, it is stopped after a few seconds.</p><!--term-->",
   ["Stopping rule", "Endless query"], pic=("sql3-stopping-rule", "stop"), code=L(*step("tens", counting(10, "n + 10", "n < 50", "tens"), recursive=True), "SELECT n FROM tens;"),
   after=[TRY + ": 10, 20, 30, 40 and 50.", "The first number and the size of each jump are yours to choose.", "The jump must go towards the stopping rule."],
   cheat=[("WHERE n < 50", "The stopping rule: make another row only while this is true.")], rem=4),
 learn("If you use MySQL or SQL Server",
   "<p>Recursive queries work in other databases too, with small differences:</p><ul><li><strong>MySQL:</strong> you must write the word RECURSIVE. By default, it stops the query with an error after 1,000 rounds.</li>"
   "<li><strong>SQL Server:</strong> there is no word RECURSIVE. Write only WITH. By default, the limit is 100 rounds.</li><li><strong>SQLite</strong> (this course): there is no limit of its own, so check your stopping rule.</li></ul>"),
 quiz("Which part of a recursive query makes the first row?", ["The SELECT before UNION ALL", "The SELECT after UNION ALL", "The main query", "The WHERE line"], "The first SELECT gives the starting row. The second SELECT makes all the others."),
 quiz("A recursive query has the stopping rule WHERE n > 0, and each round adds 1. What happens?", ["It never ends by itself", "It stops at 0", "It makes one row", "It stops with an error at once"], "Every number is bigger than 0, so the test is always true."),
 predict("Predict: what is the last number in this list?",
   L(*step("count_up", counting(1, "n + 1", "n <= 5"), recursive=True), "SELECT n FROM count_up;"), ["6", "5", "4", "7"], "The test looks at the row before. 5 <= 5 is true, so SQL makes one more row: 6."),
 fill("Complete the query to count from 1 to 10.",
   L("WITH RECURSIVE nums AS (", "  SELECT 1 AS n", "  [[UNION ALL]]", "  SELECT n + 1 FROM [[nums]]", "  WHERE n < 10)", "SELECT n FROM nums;"), ["GROUP BY", "games", "JOIN"], "UNION ALL adds the new rows to the list, and the second SELECT reads from its own step."),
 task("Spot the bug: it never ends", "<p>This query should count from <strong>1 to 10</strong>. Press <strong>Run</strong>. It is stopped after 5 seconds, because it never ends. Fix it.</p>",
   L(*step("count_up", counting(1, "n + 1", None), recursive=True), "SELECT n FROM count_up;"), "There is no stopping rule. Add WHERE n < 10 after FROM count_up, inside the bracket.",
   [same("Shows 1 to 10", "The list must stop at 10."), REC, RUNS],
   L(*step("count_up", counting(1, "n + 1", "n < 10"), recursive=True), "SELECT n FROM count_up;")),
 task("Your turn: even numbers", "<p>Show the even numbers from <strong>2 to 20</strong>. Use a recursive query.</p>",
   L("-- Even numbers"), "Start with SELECT 2 AS n. In the second SELECT, use n + 2, and stop with WHERE n < 20.",
   [same("Shows 2, 4, 6 and so on, up to 20", "Start at 2, add 2 each time, and stop at 20."), REC, RUNS],
   L("-- Even numbers", *step("evens", counting(2, "n + 2", "n < 20", "evens"), recursive=True), "SELECT n FROM evens;")),
 task("Your turn: lift-off", "<p>Count <strong>down</strong> from <strong>10 to 1</strong>, with 10 at the top.</p>",
   L("-- Count down"), "Start with 10 and use n - 1. The stopping rule changes too: WHERE n > 1.",
   [same("Shows 10 down to 1, in that order", "Start at 10, take away 1 each time, and stop at 1.", order=True), REC, RUNS],
   L("-- Count down", *step("lift_off", counting(10, "n - 1", "n > 1", "lift_off"), recursive=True), "SELECT n FROM lift_off;")))

# ---------- Lesson 5 ----------
GROUPED = L("SELECT", "  strftime('%Y-%m',", "    order_date) AS month,", "  COUNT(*) AS total", "FROM orders", "WHERE order_date", "  BETWEEN '2025-07-01'", "  AND '2026-06-30'", "GROUP BY month;")
DAYS = step("days", calendar("2026-11-01", "2026-11-07", "+1 day", "days"), recursive=True)
Y24 = step("months", calendar("2024-01-01", "2024-12-01"), recursive=True)
ONJOIN = L("ON strftime('%Y-%m',", "    c.joined)", "  = strftime('%Y-%m', m.day)")
lesson("a-calendar-with-no-gaps", "A Calendar with No Gaps",
 "Make a row for every month, join the orders to it, and show the month when nothing was sold.",
 learn("The month that is missing",
   "<p>The owner wants the number of orders for each month, from July 2025 to June 2026. That is 12 months. Run this query and count the rows.</p>",
   code=GROUPED, after=[TRY + ". There are only 11 rows.", "Look between 2025-11 and 2026-01. There is no December.", "Nobody ordered in December 2025, so there are no rows to group. In a report, a missing month is easy to miss."]),
 learn("Make your own calendar",
   "<p>The orders table cannot tell you about a month it does not have. So make the months yourself.</p><p>A <strong>calendar step</strong> is a recursive query that counts with dates.</p><!--term-->"
   "<p>To move to the next month, use a <strong>date step</strong> inside DATE.</p><!--term-->",
   ["Calendar step", "Date step"], code=L(*MONTHS, "SELECT day FROM months;"),
   after=[TRY + ": 12 dates, one for each month.", "The stopping rule compares dates. It works because they are written as year-month-day.", "Use <code>'+1 day'</code> or <code>'+7 days'</code> for other calendars.",
          "In MySQL, write <code>day + INTERVAL 1 MONTH</code>. In SQL Server, write <code>DATEADD(month, 1, day)</code>."],
   cheat=[("DATE(day, '+1 month')", "The date one month later."), ("SELECT '2025-07-01' AS day\nUNION ALL\nSELECT DATE(day, '+1 month')\nFROM months\nWHERE day < '2026-06-01'", "Makes the first day of each month.")]),
 learn("Join the orders to the calendar",
   "<p>Now start from the calendar and LEFT JOIN the orders. LEFT JOIN keeps every month, even one with no match.</p><p>December now has a <strong>zero row</strong>: a row that says nothing was sold.</p><!--term-->",
   ["Zero row"], pic=("sql3-calendar", "gap"), code=REPORT,
   after=[TRY + ": 12 rows, and December shows 0.", "The ON line compares the year and month of the two dates.", "The calendar must be the left table, after FROM."],
   cheat=[("FROM months AS m\nLEFT JOIN orders AS o\nON strftime('%Y-%m',\n    o.order_date)\n  = strftime('%Y-%m', m.day)", "Keeps every month, with or without orders.")], rem=5),
 quiz("Why does GROUP BY leave out December 2025?", ["There are no orders to put in that group", "GROUP BY shows only 11 rows", "December is hidden by the WHERE line", "The date format is wrong"], "GROUP BY makes groups from the rows it finds. No rows means no group."),
 quiz("Which table goes after FROM, so that no month is lost?", ["The calendar", "The orders", "The customers", "Either one"], "LEFT JOIN keeps every row of the first table, so the calendar must come first."),
 predict("Predict: nobody ordered on 5 November 2026. What will this query show?",
   L("WITH days AS (", "  SELECT '2026-11-05' AS day)", "SELECT COUNT(*)", "FROM days AS d", "LEFT JOIN orders AS o", "ON o.order_date = d.day;"), ["1", "0", "NULL", "No rows"], "LEFT JOIN keeps the calendar row, and COUNT(*) counts that row. COUNT(o.order_id) would give 0."),
 fill("Complete the calendar step for the first 7 days of November 2026.",
   L("WITH RECURSIVE days AS (", "  SELECT '2026-11-01' AS day", "  UNION ALL", "  SELECT DATE(day, [['+1 day']])", "  FROM days", "  WHERE day [[<]] '2026-11-07')", "SELECT day FROM days;"), ["'+1 month'", ">", "="], "Move one day at a time, while the day before is earlier than 7 November."),
 task("Spot the bug: a sale in December?", "<p>This report says that December 2025 had <strong>1</strong> order. It should say 0. Press <strong>Run</strong>, look at December, then fix the bug.</p>",
   L(*MONTHS, "SELECT", *MONTHCOL, "  COUNT(*) AS total", "FROM months AS m", "LEFT JOIN orders AS o", *ONMONTH, "GROUP BY month", "ORDER BY month;"), "COUNT(*) counts the calendar row too. Count a column from orders: COUNT(o.order_id).",
   [same("Shows 12 months, with 0 for December", "Count only the rows that have an order.", order=True), REC, RUNS], REPORT),
 task("Your turn: one week, day by day", "<p>The calendar step makes the first 7 days of November 2026. Show each <strong>day</strong> and its number of <strong>orders</strong>, with a 0 when there are none. Put the days in order.</p>",
   L("-- Orders for each day", *DAYS), "SELECT d.day, COUNT(o.order_id) AS total FROM days AS d LEFT JOIN orders AS o ON o.order_date = d.day GROUP BY d.day ORDER BY d.day;",
   [same("Shows 7 days, with the right count for each one", "Start from <code>days</code>, LEFT JOIN orders on the date, and count the order_id for each day.", order=True), need("LEFT JOIN"), RUNS],
   L("-- Orders for each day", *DAYS, "SELECT d.day,", "  COUNT(o.order_id) AS total", "FROM days AS d", "LEFT JOIN orders AS o", "ON o.order_date = d.day", "GROUP BY d.day", "ORDER BY d.day;")),
 task("Your turn: new customers in 2024", "<p>The calendar step makes the 12 months of 2024. Show each <strong>month</strong>, like 2024-01, and the number of <strong>customers</strong> who joined in it. Months with nobody must show 0. Put the months in order.</p>",
   L("-- New customers in 2024", *Y24), "LEFT JOIN customers AS c. In ON, compare strftime('%Y-%m', c.joined) with strftime('%Y-%m', m.day). Then COUNT(c.customer_id), GROUP BY month and ORDER BY month.",
   [same("Shows 12 months, with the right count for each one", "Start from <code>months</code>, LEFT JOIN customers on the month they joined, and count the customer_id.", order=True), need("LEFT JOIN"), RUNS],
   L("-- New customers in 2024", *Y24, "SELECT", *MONTHCOL, "  COUNT(c.customer_id)", "    AS total", "FROM months AS m", "LEFT JOIN customers AS c", *ONJOIN, "GROUP BY month", "ORDER BY month;")))

# ---------- Lesson 6 ----------
P = "Report in Steps {} of 6: {}"
lesson("section-1-quiz-and-project", "Section 1 Quiz and Project: Report in Steps",
 "Check what you know about named steps, then build a six-part report for the shop owner.",
 learn("Which tool do you need?",
   "<p>You have three new tools for long queries. Look at the picture, then try the quiz and the project.</p><p>In the project, build each query slowly: write a step, run it, then add the next part.</p>", pic=("sql3-which-tool", "tools"), rem=6),
 quiz("Which of these starts a query with two named steps in the right way?", ["WITH a AS (...), b AS (...)", "WITH a AS (...); b AS (...)", "WITH a AS (...), WITH b AS (...)", "WITH a, b AS (...)"], "One WITH, a comma between the steps, and AS with brackets for each step."),
 quiz("When does the name of a step stop working?", ["At the end of its query", "When you close the page", "When you press Reset database", "Never"], "A named step belongs to one query. To keep a query, make a view."),
 quiz("A step called totals gives order_id and money. The main query asks for order_date. What happens?", ["An error: the step has no such column", "It shows NULL for every date", "It finds the date in the orders table", "It shows today's date"], "The main query can use only the columns that the step gives. Join orders to get the date."),
 predict("Predict: how many rows will this query show?",
   L(*step("fives", counting(5, "n + 5", "n < 20", "fives"), recursive=True), "SELECT n FROM fives;"), ["4", "5", "3", "20"], "The rows are 5, 10, 15 and 20. At 20, the test 20 < 20 is false."),
 fill("Complete the query for the games that cost more than the average Racing game.",
   L("WITH racing [[AS]] (", "  SELECT * FROM games", "  WHERE genre = 'Racing')", "SELECT title FROM games", "WHERE price > (", "  SELECT AVG(price)", "  FROM [[racing]]);"), ["ON", "games", "genre"], "A named step can be used in a subquery too."),
 task(P.format(1, "the biggest orders"), "<p>Your project is a report for the owner. Each task is one part of it.</p><p>Show the <strong>5 orders</strong> that are worth the most: the <strong>order_id</strong> and the money. Put the biggest first.</p><ul><li>Make a step called <code>totals</code> with the money for each order.</li><li>In the main query, round the money to 2 decimal places.</li>" + TODAY + "</ul>",
   L("-- Report 1: biggest orders"), "The step joins order_items to games, adds up g.price * i.quantity AS money, and groups by i.order_id. The main query sorts by money DESC and keeps 5 rows.",
   [same("Shows the 5 biggest orders, biggest first", "Show order_id and the money, rounded to 2 places, for the 5 biggest orders.", order=True), WITH, RUNS],
   L("-- Report 1: biggest orders", *step("totals", TOTALS), "SELECT order_id,", "  ROUND(money, 2)", "FROM totals", "ORDER BY money DESC", "LIMIT 5;"), project=True),
 task(P.format(2, "above the average"), "<p>How many orders are worth <strong>more than the average order</strong>? Show one number.</p><ul><li>The step is written for you. Use it twice.</li></ul>",
   L("-- Report 2: above the average", *step("totals", TOTALS)), "SELECT COUNT(*) FROM totals WHERE money > (SELECT AVG(money) FROM totals);",
   [same("Shows 23", "Compare the money of each order with the average money of all the orders."), WITH, need("AVG"), RUNS],
   L("-- Report 2: above the average", *step("totals", TOTALS), "SELECT COUNT(*)", "FROM totals", "WHERE money > (", "  SELECT AVG(money)", "  FROM totals);"), project=True),
 task(P.format(3, "the best genres"), "<p>Which <strong>genres</strong> took more money than the average genre? Show the <strong>genre</strong> and the money, with the biggest first.</p><ul><li>Make a step with the money for each genre.</li><li>Round the money to 2 decimal places in the main query.</li></ul>",
   L("-- Report 3: the best genres"), "This is like report 1, but the step groups by g.genre. Then compare money with (SELECT AVG(money) FROM your step).",
   [same("Shows the 3 best genres, biggest first", "Find the money for each genre, then keep the genres above the average, biggest first.", order=True), WITH, need("AVG"), RUNS],
   L("-- Report 3: the best genres", *step("genre_money", GMONEY), "SELECT genre,", "  ROUND(money, 2)", "FROM genre_money", "WHERE money > (", "  SELECT AVG(money)", "  FROM genre_money)", "ORDER BY money DESC;"), project=True),
 task(P.format(4, "how often do they order?"), "<p>How many customers made 1 order? How many made 2, 3, 4 or 5? Show the <strong>number of orders</strong> and the <strong>number of customers</strong>, with 1 order at the top.</p><ul><li>First count the orders for each customer in a step.</li><li>Then count the customers for each number.</li></ul>",
   L("-- Report 4: how often?"), "The step gives customer_id and COUNT(*) AS total. The main query is SELECT total, COUNT(*) FROM your step GROUP BY total ORDER BY total;",
   [same("Shows 5 rows, from 1 order to 5 orders", "Group the step by the number of orders, and count the customers in each group.", order=True), WITH, need("GROUP BY", 2), RUNS],
   L("-- Report 4: how often?", *step("counts", COUNTS), "SELECT total,", "  COUNT(*) AS customers", "FROM counts", "GROUP BY total", "ORDER BY total;"), project=True),
 task(P.format(5, "twelve months"), "<p>The last part of the report needs a calendar. Show the <strong>first day</strong> of every month from <strong>July 2025</strong> to <strong>June 2026</strong>, in order. The first row is 2025-07-01.</p>",
   L("-- Report 5: the calendar"), "WITH RECURSIVE months AS (SELECT '2025-07-01' AS day UNION ALL SELECT DATE(day, '+1 month') FROM months WHERE day < '2026-06-01')",
   [same("Shows 12 dates, from 2025-07-01 to 2026-06-01", "Start at 2025-07-01, move one month at a time, and stop at 2026-06-01.", order=True), REC, RUNS],
   L("-- Report 5: the calendar", *MONTHS, "SELECT day FROM months;"), project=True),
 task(P.format(6, "customers each month"), "<p>For each of the 12 months, show the month, like <code>2025-07</code>, and the number of <strong>different customers</strong> who ordered. A month with no orders must show 0. Put the months in order.</p><ul><li>The calendar is written for you.</li><li>One customer can order twice in a month, so count each one once.</li><li>Well done: that finishes the report!</li></ul>",
   L("-- Report 6: customers", *MONTHS), "LEFT JOIN orders AS o on the month, as in the last lesson. Then use COUNT(DISTINCT o.customer_id).",
   [same("Shows 12 months, with the right count for each one", "Start from <code>months</code>, LEFT JOIN orders on the month, and count each different customer_id once.", order=True), need("LEFT JOIN"), RUNS],
   L("-- Report 6: customers", *MONTHS, "SELECT", *MONTHCOL, "  COUNT(DISTINCT", "    o.customer_id) AS total", "FROM months AS m", "LEFT JOIN orders AS o", *ONMONTH, "GROUP BY month", "ORDER BY month;"), project=True))

# Numbers the text states, checked by --test: (database, query, value)
_t = " ".join(TOTALS)
_n = " ".join(COUNTS)
FACTS = [
    (SMALL, "SELECT COUNT(*) FROM games", 40), (SMALL, "SELECT COUNT(*) FROM games WHERE price > 40", 8), (SMALL, "SELECT COUNT(*) FROM order_items", 150), (SMALL, "SELECT COUNT(*) FROM orders", 60),
    (SMALL, f"SELECT COUNT(*) FROM ({_t})", 60), (SMALL, f"SELECT COUNT(*) FROM ({_t}) WHERE money > 200", 7), (SMALL, f"SELECT AVG(total) FROM ({_n})", 2.5), (SMALL, f"SELECT MAX(total) FROM ({_n})", 5),
    (SMALL, f"SELECT GROUP_CONCAT(first_name) FROM customers WHERE customer_id IN (SELECT customer_id FROM ({_n}) WHERE total = 5)", "Ben"),
    (SMALL, "SELECT COUNT(*) FROM orders WHERE order_date LIKE '2025-12%'", 0), (SMALL, "SELECT COUNT(*) FROM orders WHERE order_date = '2026-11-05'", 0), (SMALL, "SELECT DATE('2026-01-31', '+1 month')", "2026-03-03"),
    (SMALL, "SELECT COUNT(DISTINCT strftime('%Y-%m', order_date)) FROM orders WHERE order_date BETWEEN '2025-07-01' AND '2026-06-30'", 11),
    (LARGE, "SELECT COUNT(*) FROM games", 1000), (LARGE, "SELECT COUNT(*) FROM customers", 20000), (LARGE, f"SELECT COUNT(*) FROM ({_n})", 18147), (LARGE, f"SELECT ROUND(AVG(total), 2) FROM ({_n})", 5.51), (LARGE, f"SELECT MAX(total) FROM ({_n})", 18),
]


def test_lessons(lessons, facts, start):
    """Checks the facts, every example, predict quiz, fill step and task. start: the database of a lesson that names none"""
    bad = tasks = 0
    for name, q, n in facts:
        use(name)
        got = s5.fk_db().execute(q).fetchone()[0]
        if got != n:
            bad += 1
            print("FACT", q, "is", got, "not", n)
    for les in lessons:
        use(les.get("db") or start)
        for k, st in enumerate(les["steps"], 1):
            if st["type"] == "code":
                tasks += 1
                ms, mt = mark(st["checks"], st["solution"], st["solution"]), mark(st["checks"], st["starter"], st["solution"])
                if not all(ms) or all(mt):
                    bad += 1
                    print("FAIL", les["id"], k, st["title"], "solution", ms, "starter", mt, run(st["solution"])[2])
                print("  task", les["id"], k, st["title"], "|", run(st["starter"])[2] or str((run(st["starter"])[1] or ["", []])[1][:2])[:80], "->", str((run(st["solution"])[1] or [0, ""])[1][:12])[:420])
            elif st.get("code") and st["type"] != "fill":
                _, last, err, every = run(st["code"])
                if bool(st.get("err")) != bool(err) or (st.get("err") or "") not in err:
                    bad += 1
                    print("EXAMPLE", les["id"], k, "error", repr(err), "planned", st.get("err"))
                print("  predict" if st.get("predict") else "  example", les["id"], k, err or [e[1][:12] for e in every], ("answer " + st["options"][st["answer"]]) if st.get("predict") else "")
            elif st["type"] == "fill":
                err = run("\n".join(st["code"]).replace("[[", "").replace("]]", ""))[2]
                if err:
                    bad += 1
                    print("FILL", les["id"], k, err)
    print("tasks checked:", tasks, "problems:", bad)
    return bad


def check_lines(lessons):
    """Code lines short enough for a phone, one gap on a line, a marker for every card, and the marked part inside its example"""
    for les in lessons:
        for st in les["steps"]:
            for key in ("code", "starter", "solution"):
                for line in st.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", les["id"], key, repr(line))
            if st["type"] == "fill" and any(line.count("[[") > 1 for line in st["code"]):
                print("TWO GAPS", les["id"], st["ask"])
            if st["type"] == "learn" and st["html"].count("<!--term-->") != len(st.get("terms", [])):
                print("TERMS", les["id"], st.get("title"))
            for t in st.get("terms", []):
                if t["mark"] not in t["eg"]:
                    print("MARK", t["word"])


def save(lessons, number):
    for les in lessons:
        for st in les["steps"]:
            st.pop("err", None)
    json.dump({"lessons": lessons}, open(SC3 / f"section-{number}.json", "w"), indent=1, ensure_ascii=False)
    open(SC3 / f"section-{number}.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for les in lessons for st in les["steps"]), "tasks", sum(st["type"] == "code" for les in lessons for st in les["steps"]))


if __name__ == "__main__":
    check_lines(lessons)
    if "--test" in sys.argv:
        sys.exit(1 if test_lessons(lessons, FACTS, SMALL) else 0)
    save(lessons, 1)
