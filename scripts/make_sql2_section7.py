"""Builds content/sql-course-2/section-7.json (SQL Intermediate, Section 7 Views and Indexes). Run: python3 scripts/make_sql2_section7.py
Same pattern as make_sql2_section6.py. Lessons 1, 2 and 7 use "shop-small-fk" (views). Lessons 3 to 6 and project jobs 4 to 6 use
"shop-visits": the visits table that js/sql-worker.js makes (1,000,000 rows, 250,000 on phones, 20,000 when a task is marked), so no
text or check may state an exact count for one size only. Code that makes a view or an index drops it first, so it can be run again.
Diagrams: scripts/make_sql2_diagrams.py (section_7). Notes: scripts/make_sql2_notes7.py reuses T7, ALT7, REM7 and the code below.
"err" on an example or a predict quiz is the error it should stop with (tested, then left out of the JSON).
Run with --test to check every starter fails and every solution passes against Python's sqlite3, and that FACTS are still true."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sql2_section5 as s5   # noqa: E402
from make_sql2_section5 import L, MAX, SC2, RUNS, same, peek, img, need, run   # noqa: E402
from make_sql2_section6 import quiz, predict, fill, task   # noqa: E402

SMALL, VISITS = "shop-small-fk", "shop-visits"

ALT7 = {
    "view": "A view is a saved query. The games table holds the rows. The view cheap_games holds only the query: SELECT title, price FROM games WHERE price is less than 10. When you use the view, it runs the query and shows the rows, such as Tiny Quest 7.99.",
    "live": "A view is always up to date. The games table says Drum Planet costs 29.99, so the view cheap_games does not show it. After an UPDATE sets the price to 4.99 in games, the same view shows Drum Planet at 4.99.",
    "scan": "A full table scan. To find the visits of customer 777, the database checks the rows from the top to the bottom: row 1 no, row 2 no, row 3 no, and so on, until it has checked every row in the table.",
    "index": "An index on customer_id is a sorted list. It has customer 776, then 777 twice, then 778, each with the number of its row. An arrow goes from customer 777 to the matching rows 18904 and 38904 in the visits table. The other rows are not read.",
    "plan": "Two query plans for the same search. Without an index, the plan says SCAN visits, and every row is read. With an index, the plan says SEARCH visits USING INDEX visits_customer, and only the matching rows are read.",
    "cost": "The cost of three indexes. With no index, adding one visit is one change: the table. With indexes on customer_id, game_id and visit_date, adding one visit is four changes: the table and all three indexes.",
    "hidden": "A hidden column. WHERE strftime('%Y', visit_date) = '2025' puts the column inside a function, so the plan is SCAN. WHERE visit_date BETWEEN '2025-01-01' AND '2025-12-31' leaves the column on its own, so the plan is SEARCH.",
    "project": "The project has two parts. Part 1, a view: orders, order_items and games join into the view order_lines. Part 2, an index: a slow SCAN of the visits table becomes a fast SEARCH.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML.
_c = lambda word, say, eg, mark=None: {"word": word, "say": say, "eg": eg, "mark": mark or eg}
T7 = {c["word"]: c for c in [
    _c("View", "A saved query that you can use like a table.", "cheap_games"),
    _c("CREATE VIEW", "Saves a query under a name.", "CREATE VIEW cheap_games AS SELECT ...", "CREATE VIEW"),
    _c("Base table", "A real table that a view gets its rows from.", "games"),
    _c("Always up to date", "A view runs its query each time you use it, so it shows the latest data.", "new price in games, new price in the view"),
    _c("Read-only view", "You can look at the rows, but you cannot change them through the view.", "UPDATE cheap_games: error", "error"),
    _c("DROP VIEW", "Deletes the view. The base tables keep all their rows.", "DROP VIEW cheap_games;", "DROP VIEW"),
    _c("Full table scan", "Reading every row in a table to find the ones you want.", "1,000,000 rows read, 50 found"),
    _c("Query time", "How long the database takes to run a query.", "52 ms"),
    _c("Index", "A sorted list of a column's values that shows where each row is, like the index of a book.", "customer 777: rows 18904, 38904 ..."),
    _c("CREATE INDEX", "Makes an index on a column.", "CREATE INDEX visits_customer ON visits (customer_id);", "CREATE INDEX"),
    _c("DROP INDEX", "Deletes an index. The table keeps all its rows.", "DROP INDEX visits_customer;", "DROP INDEX"),
    _c("Query plan", "The steps the database chooses to find your rows.", "scan or search"),
    _c("EXPLAIN QUERY PLAN", "Shows the plan without running the query.", "EXPLAIN QUERY PLAN SELECT ...", "EXPLAIN QUERY PLAN"),
    _c("SCAN", "The plan reads the whole table or index.", "SCAN visits", "SCAN"),
    _c("SEARCH", "The plan goes to the matching rows, using an index or the primary key.", "SEARCH visits USING INDEX visits_customer", "SEARCH"),
    _c("Write cost", "The extra work of updating every index when rows are added, changed or deleted.", "3 indexes, slower INSERT"),
    _c("Already fast", "PRIMARY KEY and UNIQUE columns do not need another index.", "visit_id"),
    _c("Hidden column", "A column inside a function or a sum. A normal index cannot jump to its values.", "strftime('%Y', visit_date)", "visit_date"),
]}

# Remember boxes, as approved by Mark (22 Dec 2026).
REM7 = {
    1: ["A view saves the query, not the rows.", "Use a view for a long query that you need often.", "Give the view a name that no table is using."],
    2: ["Use a view after FROM, just like a table.", "When a base table changes, the view shows the change.", "In SQLite, change the rows in the base table, not in the view.", "To change a view, drop it and create it again."],
    3: ["Without an index, the database checks every row.", "More rows means a slower scan.", "Run a query a few times before you compare times, because they vary."],
    4: ["An index makes searches faster. It does not change the answer.", "Index a column that you often use in WHERE or JOIN.", "You make an index once. The database keeps it up to date."],
    5: ["Put EXPLAIN QUERY PLAN in front of a query to see its plan.", "SCAN reads everything. SEARCH goes to the matching rows.", "Check the plan before and after you add an index."],
    6: ["Every index takes up space and slows down INSERT, UPDATE and DELETE.", "Do not index a small table, or a column that you rarely search.", "An index helps little when most of the rows match.",
        "Leave the column on its own in WHERE. For a year, use BETWEEN two dates."],
    7: ["A view makes a query easier to use. An index makes a search faster.", "Look at the plan first, then add an index only if it helps.", "A foreign key column does not get an index by itself in SQLite."],
}


def dropv(name):
    one = f"DROP VIEW IF EXISTS {name};"
    return L(one) if len(one) <= MAX else L("DROP VIEW IF EXISTS", f"  {name};")


def view(name, *query):
    return L(*dropv(name), f"CREATE VIEW {name} AS", *query)


def dropi(name):
    return L("DROP INDEX IF EXISTS", f"  {name};")


def index(name, col, table="visits"):
    return L(f"CREATE INDEX {name}", f"ON {table} ({col});")


def has_view(name, cols):
    return {"type": "view_has", "view": name, "columns": cols, "label": f"{name} is a view with the right columns", "fail": f"Make the view <code>{name}</code> with " + ", ".join(f"<code>{c}</code>" for c in cols) + "."}


def has_index(col, table="visits"):
    return {"type": "index_has", "table": table, "columns": [col], "label": f"There is an index on {col}", "fail": f"Make an index on <code>{table} ({col})</code>."}


def no_index(name):
    return peek(f"SELECT COUNT(*) FROM sqlite_master WHERE type = 'index' AND lower(name) = '{name}'", f"The index {name} is gone", f"Use <code>DROP INDEX {name};</code>")


CHEAP = view("cheap_games", "SELECT title, price", "FROM games", "WHERE price < 10;")
ALLCHEAP = L("SELECT * FROM cheap_games;")
SALE = L("UPDATE games", "SET price = 4.99", "WHERE game_id = 2;")
NAMES = view("order_names", "SELECT o.order_id,", "  c.first_name, o.order_date", "FROM orders AS o", "INNER JOIN customers AS c", "ON o.customer_id", "  = c.customer_id;")
C777 = L("SELECT * FROM visits", "WHERE customer_id = 777;")
PLAN = L("EXPLAIN QUERY PLAN")
ICUST, IGAME, IDATE = index("visits_customer", "customer_id"), index("visits_game", "game_id"), index("visits_date", "visit_date")
Y25 = L("SELECT COUNT(*) FROM visits", "WHERE visit_date BETWEEN", "  '2025-01-01'", "  AND '2025-12-31';")
SLOW25 = L("SELECT COUNT(*) FROM visits", "WHERE strftime('%Y',", "  visit_date) = '2025';")

AGAIN = "The DROP VIEW line clears away your last try, so you can run the code again."
AGAINI = "The DROP INDEX line clears away your last try, so you can run the code again."
RESET = "Press <strong>Reset database</strong> afterwards."
TRY = "Click <strong>Try it</strong>, then press <strong>Run</strong>"
DETAIL = "Look at the last column, <strong>detail</strong>. The numbers before it are only for the database."


def learn(title, html, terms=(), pic=None, code=None, after=None, cheat=None, rem=None, err=None):
    st = {"type": "learn", "title": title, "html": html}
    if terms:
        st["terms"] = [T7[t] for t in terms]
    if pic:
        st["image"] = img(pic[0], ALT7[pic[1]])
    if code:
        st["code"] = code
    if after:
        st["after"] = "<ul>" + "".join(f"<li>{a}</li>" for a in after) + "</ul>"
    if cheat:
        st["cheat"] = [{"code": c, "say": s} for c, s in cheat]
    if rem:
        st["remember"] = REM7[rem]
    if err:
        st["err"] = err
    return st


lessons = []


def lesson(id_, title, summary, *steps, db=None):
    lessons.append({"id": id_, "title": title, "summary": summary, **({"db": db} if db else {}), "steps": list(steps)})


# ---------- Lesson 1 ----------
lesson("create-view", "Saving a Query as a View",
 "Give a query a name with CREATE VIEW, so that you never have to type it again.",
 learn("A query with a name",
   "<p>Every morning, the shop asks for its cheap games. Typing the same query each day is slow, and one slip gives the wrong list.</p>"
   "<p>Save the query as a <strong>view</strong>.</p><!--term-->"
   "<p>Write <strong>CREATE VIEW</strong>, a name and <code>AS</code> in front of the query.</p><!--term-->",
   ["View", "CREATE VIEW"], pic=("sql2-view", "view"), code=L(*CHEAP, *ALLCHEAP), after=[TRY + ". You will see 12 cheap games.", "Look at the Tables panel: the view is listed there too.", AGAIN],
   cheat=[("CREATE VIEW cheap_games AS\nSELECT ...", "Saves a query as a view.")]),
 learn("Hide a long join",
   "<p>A view can save any SELECT, even a join. The people who use it do not need to know how the join works.</p>"
   "<p>This view takes its rows from two tables, orders and customers. Each one is a <strong>base table</strong>.</p><!--term-->",
   ["Base table"], code=L(*NAMES, "SELECT * FROM order_names", "WHERE first_name = 'Vera';"), after=[TRY + ". The last query is short, but it uses a join of two tables."], rem=1),
 quiz("What does a view save?",
   ["The query", "A copy of the rows", "A picture of the table", "The time of the last run"], "The rows stay in the base tables. The view runs its query when you use it."),
 predict("Predict: what does this code do?",
   L("CREATE VIEW games AS", "SELECT title, price", "FROM games;"),
   ["It stops with an error, because games is a table already", "It makes a view called games", "It replaces the games table", "It shows every title and price"], "A view and a table cannot share a name."),
 predict("Predict: cheap_games finds 12 games. How many rows does the games table have after this?",
   L(*CHEAP, "SELECT COUNT(*) FROM games;"), ["40", "12", "28", "52"], "Making a view does not change its base table. All 40 games are still there."),
 fill("Complete the code to save a view of the PC games.",
   L("[[CREATE VIEW]] pc_games", "[[AS]] SELECT title, price", "FROM games", "WHERE platform = 'PC';"), ["CREATE TABLE", "INSERT INTO", "ON"], "The pattern is CREATE VIEW, a name, AS, then the query."),
 task("Spot the bug: one word short", "<p>This view should list the Racing games. Press <strong>Run</strong>, read the yellow box and fix the code.</p>",
   L(*dropv("racing"), "CREATE VIEW racing", "SELECT title, price", "FROM games", "WHERE genre = 'Racing';", "SELECT * FROM racing;"), "Write AS after the name of the view.",
   [has_view("racing", ["title", "price"]), same("Shows the 9 Racing games", "Keep the SELECT at the end."), RUNS],
   L(*view("racing", "SELECT title, price", "FROM games", "WHERE genre = 'Racing';"), "SELECT * FROM racing;")),
 task("Your turn: nearly sold out", "<p>Make a view called <strong>low_stock</strong>. It shows the <strong>title</strong> and <strong>stock</strong> of every game with fewer than <strong>5</strong> copies left. Then show all of the view.</p>",
   L(*dropv("low_stock"), "-- Make low_stock"), "CREATE VIEW low_stock AS SELECT title, stock FROM games WHERE stock < 5; then SELECT * FROM low_stock;",
   [has_view("low_stock", ["title", "stock"]), same("Shows the 5 games that are nearly sold out", "Use <code>stock &lt; 5</code>, then show the view."), RUNS],
   L(*dropv("low_stock"), "-- Make low_stock", "CREATE VIEW low_stock AS", "SELECT title, stock", "FROM games", "WHERE stock < 5;", "SELECT * FROM low_stock;")),
 task("Your turn: a report view", "<p>Make a view called <strong>genre_report</strong> with one row for each genre. It has two columns: <strong>genre</strong>, and the number of games, called <strong>how_many</strong>. Then show all of the view.</p>",
   L(*dropv("genre_report"), "-- Make genre_report"), "The query is SELECT genre, COUNT(*) AS how_many FROM games GROUP BY genre;",
   [has_view("genre_report", ["genre", "how_many"]), same("Shows 7 genres with the right counts", "Group the games by genre, then show the view."), need("GROUP BY"), RUNS],
   L(*dropv("genre_report"), "-- Make genre_report", "CREATE VIEW genre_report AS", "SELECT genre,", "  COUNT(*) AS how_many", "FROM games", "GROUP BY genre;", "SELECT * FROM genre_report;")),
)

# ---------- Lesson 2 ----------
lesson("using-a-view", "Using a View",
 "Search and sort a view like a table, see it change with its base table, and drop it when you are done.",
 learn("Just like a table",
   "<p>Put a view after FROM and use WHERE, ORDER BY, COUNT or a join, as you do with a table.</p>"
   "<p>A view is <strong>always up to date</strong>. Here Drum Planet, game 2, goes on sale, and the view shows it.</p><!--term-->",
   ["Always up to date"], pic=("sql2-view-live", "live"), code=L(*CHEAP, *SALE, "SELECT * FROM cheap_games", "ORDER BY price;"),
   after=[TRY + ". Drum Planet is now near the top, and nobody changed the view.", RESET]),
 learn("Look, but do not change",
   "<p>In SQLite, a view is a <strong>read-only view</strong>. To change a price, change it in the base table.</p><!--term-->",
   ["Read-only view"], code=L(*CHEAP, "UPDATE cheap_games", "SET price = 1;"), err="cannot modify cheap_games because it is a view",
   after=[TRY + " and read the yellow box.", "Some other databases let you change rows through a simple view."]),
 learn("Drop it and make it again",
   "<p><strong>DROP VIEW</strong> deletes a view. The games stay safe in their table.</p><!--term-->"
   "<p>SQLite has no command to edit a view. So drop it, then create it with the new query.</p>",
   ["DROP VIEW"], code=L(*CHEAP, "DROP VIEW cheap_games;", "SELECT COUNT(*) FROM games;"), after=[TRY + ". The view is gone, and all 40 games are still there."],
   cheat=[("DROP VIEW cheap_games;", "Deletes the view, not the rows.")], rem=2),
 quiz("A game's price changes in the games table. What must you do to update a view of games?",
   ["Nothing, the view shows the new price", "Create the view again", "Run UPDATE on the view", "Reset the database"], "The view runs its query each time you use it."),
 predict("Predict: cheap_games finds 12 games. How many will this show?",
   L(*CHEAP, *SALE, "SELECT COUNT(*)", "FROM cheap_games;"), ["13", "12", "1", "40"], "Drum Planet cost 29.99. At 4.99 it is cheap too, so the view finds one more game."),
 fill("Complete the code to delete the view, but no games.",
   L("[[DROP VIEW]] cheap_games;"), ["DROP TABLE", "DELETE FROM", "UPDATE"], "DROP VIEW removes the saved query only."),
 task("Spot the bug: change the real table", "<p>Rocket Maze should now cost <strong>5.99</strong>. This code tries to change it through the view. Fix it.</p>",
   L(*CHEAP, "UPDATE cheap_games", "SET price = 5.99", "WHERE title = 'Rocket Maze';", *ALLCHEAP), "Change the table name after UPDATE to games.",
   [peek("SELECT title, price FROM games ORDER BY game_id", "Rocket Maze costs 5.99, and no other price changed", "UPDATE the <code>games</code> table."), same("The view shows the new price", "Keep the SELECT at the end."), RUNS],
   L(*CHEAP, "UPDATE games", "SET price = 5.99", "WHERE title = 'Rocket Maze';", *ALLCHEAP)),
 task("Your turn: ask the view", "<p>The view <strong>order_names</strong> is made for you. Use it to count the orders for each <strong>first_name</strong>. Show the name and the count, with the highest count first.</p>",
   L(*NAMES, "-- Count orders for each name"), "SELECT first_name, COUNT(*) FROM order_names GROUP BY first_name ORDER BY COUNT(*) DESC;",
   [same("Each name has the right number of orders", "Group the view by first_name and count the rows."), need("order_names", 3), need("GROUP BY"), need("ORDER BY"), need("DESC"), RUNS],
   L(*NAMES, "-- Count orders for each name", "SELECT first_name, COUNT(*)", "FROM order_names", "GROUP BY first_name", "ORDER BY COUNT(*) DESC;")),
 task("Your turn: a new limit", "<p>The shop now calls a game cheap when it costs less than <strong>15</strong>. The first lines make the old view. Drop it, make <strong>cheap_games</strong> again with the new limit, and show it.</p>",
   L(*CHEAP, "-- Drop it and make it again"), "DROP VIEW cheap_games; then CREATE VIEW cheap_games AS with price < 15.",
   [has_view("cheap_games", ["title", "price"]), peek("SELECT title, price FROM cheap_games ORDER BY 1, 2", "The view finds the 15 games under 15", "Use <code>price &lt; 15</code> in the new view."), need("CREATE VIEW", 2), RUNS],
   L(*CHEAP, "-- Drop it and make it again", "DROP VIEW cheap_games;", "CREATE VIEW cheap_games AS", "SELECT title, price", "FROM games", "WHERE price < 15;", *ALLCHEAP)),
)

# ---------- Lesson 3 ----------
lesson("a-million-rows", "Searching a Million Rows",
 "Make a table with 1,000,000 rows in your browser, and see how the database finds a few of them.",
 learn("One million visits",
   "<p>The shop's website saves a row each time a customer looks at a game. The <strong>visits</strong> table has <strong>1,000,000</strong> rows, or 250,000 on a phone or a small device.</p>"
   "<p>Your browser makes the rows the first time you press Run. They are made-up practice data.</p>",
   code=L("SELECT * FROM visits", "LIMIT 5;"), after=[TRY + ". The first run can take a few seconds.", "Each row has a customer, a game and a date."]),
 learn("Check every row",
   "<p>Which visits belong to customer 777? They could be anywhere in the table. So the database checks each row, from first to last. This is a <strong>full table scan</strong>.</p><!--term-->"
   "<p>The <strong>query time</strong> is shown under the result, in milliseconds (ms). There are 1,000 ms in one second.</p><!--term-->",
   ["Full table scan", "Query time"], pic=("sql2-full-scan", "scan"), code=C777,
   after=[TRY + " a few times. Write down the time.", "You will find 50 visits, or 12 on a phone. The database read the whole table to find them.", "That is still quick for one person. A busy website runs thousands of searches, so the time adds up."], rem=3),
 quiz("Why does the database read every row to find customer 777?",
   ["The rows for customer 777 could be anywhere", "The table has no primary key", "The query has a mistake in it", "Customer 777 has a million visits"], "The rows are stored in visit_id order, not in customer order."),
 quiz("A table grows from 100,000 rows to 1,000,000 rows. What happens to a full table scan?",
   ["It takes about ten times as long", "It takes the same time", "It gets faster", "It stops with an error"], "Ten times as many rows means about ten times as much reading."),
 quiz("You run the same query three times and get 52 ms, 60 ms and 49 ms. Why?",
   ["Your device is doing other jobs too", "The rows changed each time", "The answer was wrong twice", "The table got smaller"], "Times always vary a little. Compare a few runs, not just one."),
 predict("Predict: visit_id is the primary key. How many rows will this show?",
   L("SELECT * FROM visits", "WHERE visit_id = 777;"), ["1", "50", "0", "777"], "A primary key is different in every row, so one row matches at most."),
 fill("Complete the query to find the visits to game 42.",
   L("SELECT * [[FROM]] visits", "[[WHERE]] game_id = 42;"), ["INTO", "HAVING", "SET"], "The condition checks the game_id of each row."),
 task("Spot the bug: the wrong number", "<p>This query should count the visits to <strong>game 250</strong>, but it always shows 1. Press <strong>Run</strong>, then fix it.</p>",
   L("SELECT COUNT(*) FROM visits", "WHERE visit_id = 250;"), "visit_id is the number of the visit. Use the column that holds the game.",
   [same("Counts the visits to game 250", "Search the <code>game_id</code> column."), RUNS],
   L("SELECT COUNT(*) FROM visits", "WHERE game_id = 250;")),
 task("Your turn: one busy day", "<p>How many visits were there on <strong>1 November 2026</strong>? Count them.</p><ul><li>Dates are stored as text, like <code>'2026-11-30'</code>.</li><li>Look at the query time too.</li></ul>",
   L("-- Count visits on 1 Nov 2026"), "SELECT COUNT(*) FROM visits WHERE visit_date = '2026-11-01';",
   [same("Counts the visits on that day", "Compare <code>visit_date</code> with <code>'2026-11-01'</code>."), need("COUNT"), RUNS],
   L("-- Count visits on 1 Nov 2026", "SELECT COUNT(*) FROM visits", "WHERE visit_date", "  = '2026-11-01';")),
 task("Your turn: latest first", "<p>Show the <strong>customer_id</strong> and <strong>visit_date</strong> of every visit to game <strong>250</strong>, with the latest date first.</p>",
   L("-- Visits to game 250"), "SELECT customer_id, visit_date FROM visits WHERE game_id = 250 ORDER BY visit_date DESC;",
   [same("Shows the visits to game 250, latest first", "Show two columns, and sort by visit_date with DESC.", order=True), RUNS],
   L("-- Visits to game 250", "SELECT customer_id, visit_date", "FROM visits", "WHERE game_id = 250", "ORDER BY visit_date DESC;")),
 db=VISITS)

# ---------- Lesson 4 ----------
lesson("create-index", "CREATE INDEX",
 "Build an index on a column, then time the same search again.",
 learn("Like the back of a book",
   "<p>To find one topic in a thick book, you do not read every page. You look in the index at the back, which is in A to Z order and gives the page numbers.</p>"
   "<p>A database <strong>index</strong> works in the same way.</p><!--term-->"
   "<p>Make one with <strong>CREATE INDEX</strong>, a name, and the table with the column in brackets.</p><!--term-->",
   ["Index", "CREATE INDEX"], pic=("sql2-index", "index"), code=L(*dropi("visits_customer"), *ICUST),
   after=[TRY + ". Building the index takes a moment, because every row goes into it.", "The name <code>visits_customer</code> tells you the table and the column. Any name will do.", "The index now shows in the Tables panel."],
   cheat=[("CREATE INDEX visits_customer\nON visits (customer_id);", "Makes an index on one column.")]),
 learn("Time it again",
   "<p>Here is the search from the last lesson. If you ran the code above, the index is ready.</p>",
   code=C777, after=[TRY + ". The rows are the same, but the time is much shorter.", "On our test computer it went from about 50 ms to under 1 ms.", "You did not change the query. The database saw the index and used it."]),
 learn("Take it away",
   "<p><strong>DROP INDEX</strong> deletes the index. No visits are lost, but the search is slow again.</p><!--term-->",
   ["DROP INDEX"], code=L(*dropi("visits_customer"), *C777), after=[TRY + " and look at the time.", "<code>IF EXISTS</code> means there is no error if the index is gone already."],
   cheat=[("DROP INDEX visits_customer;", "Deletes the index, not the rows.")], rem=4),
 quiz("What does an index change?",
   ["How fast the rows are found", "Which rows are found", "The order of the columns", "The number of rows in the table"], "The answer is the same with or without the index."),
 quiz("The website often runs WHERE game_id = 42. Which column should have an index?",
   ["game_id", "visit_id", "customer_id", "visit_date"], "Index the column that the search uses."),
 predict("Predict: what happens when this code runs?",
   L(*dropi("visits_customer"), *ICUST, *ICUST),
   ["Error: the index already exists", "The table gets two indexes", "The search is twice as fast", "The first index is replaced"], "Two indexes cannot share a name. You need to make an index only once."),
 fill("Complete the code to index the date column.",
   L("[[CREATE INDEX]] visits_date", "[[ON]] visits (visit_date);"), ["CREATE VIEW", "FROM", "AS"], "CREATE INDEX, a name, ON, then the table and column."),
 task("Spot the bug: the wrong column", "<p>The website searches by <strong>game</strong>, but this index does not help. Press <strong>Run</strong>, look at the code, and fix the index.</p><ul><li>" + AGAINI + "</li></ul>",
   L(*dropi("visits_game"), "CREATE INDEX visits_game", "ON visits (customer_id);", "SELECT * FROM visits", "WHERE game_id = 42;"), "The column in brackets should be the one in WHERE.",
   [has_index("game_id"), same("Finds the visits to game 42", "Keep the search for game 42."), RUNS],
   L(*dropi("visits_game"), *IGAME, "SELECT * FROM visits", "WHERE game_id = 42;")),
 task("Your turn: search by date", "<p>Make an index called <strong>visits_date</strong> on the date column. Then count the visits on <strong>1 November 2026</strong>.</p><ul><li>" + AGAINI + "</li><li>The time covers all of your code. To time only the search, delete the other lines and run it again.</li></ul>",
   L(*dropi("visits_date"), "-- Make the index, then count"), "CREATE INDEX visits_date ON visits (visit_date); then SELECT COUNT(*) FROM visits WHERE visit_date = '2026-11-01';",
   [has_index("visit_date"), same("Counts the visits on that day", "Compare <code>visit_date</code> with <code>'2026-11-01'</code>."), RUNS],
   L(*dropi("visits_date"), "-- Make the index, then count", *IDATE, "SELECT COUNT(*) FROM visits", "WHERE visit_date", "  = '2026-11-01';")),
 task("Your turn: swap the index", "<p>The first lines make an index on customer_id. The shop now searches by game instead. Drop <strong>visits_customer</strong>, then make <strong>visits_game</strong> on the game column.</p>",
   L(*dropi("visits_customer"), *dropi("visits_game"), *ICUST, "-- Swap the index"), "DROP INDEX visits_customer; then CREATE INDEX visits_game ON visits (game_id);",
   [no_index("visits_customer"), has_index("game_id"), RUNS],
   L(*dropi("visits_customer"), *dropi("visits_game"), *ICUST, "-- Swap the index", "DROP INDEX visits_customer;", *IGAME)),
 db=VISITS)

# ---------- Lesson 5 ----------
lesson("explain-query-plan", "EXPLAIN QUERY PLAN",
 "Ask the database how it will find your rows, and check that it uses your index.",
 learn("Ask for the plan",
   "<p>Times vary, so how can you be sure that an index is used? Ask the database for its <strong>query plan</strong>.</p><!--term-->"
   "<p>Write <strong>EXPLAIN QUERY PLAN</strong> in front of the query.</p><!--term-->"
   "<p>With no index to help, the plan says <strong>SCAN</strong>.</p><!--term-->",
   ["Query plan", "EXPLAIN QUERY PLAN", "SCAN"], code=L(*dropi("visits_customer"), *PLAN, *C777), after=[TRY + ". You see the plan, not the visits.", DETAIL],
   cheat=[("EXPLAIN QUERY PLAN\nSELECT ...", "Shows how the rows will be found.")]),
 learn("From SCAN to SEARCH",
   "<p>Now make the index and ask again. The plan changes to <strong>SEARCH</strong>.</p><!--term-->",
   ["SEARCH"], pic=("sql2-query-plan", "plan"), code=L(*dropi("visits_customer"), *ICUST, *PLAN, *C777),
   after=[TRY + ". The plan names the index it will use.", "<code>COVERING INDEX</code> in a plan is good news: the index holds every column the query needs, so the table is not read at all.",
          "In MySQL, the command is just <code>EXPLAIN</code>, and the result looks different."], rem=5),
 quiz("The plan says SCAN visits. What does this mean?",
   ["The whole table will be read", "The index is being built", "The query has an error", "Only one row will be read"], "SCAN reads everything. SEARCH goes to the matching rows."),
 quiz("What does EXPLAIN QUERY PLAN SELECT * FROM visits; show you?",
   ["The plan, but not the visits", "The visits and the plan", "All the visits, sorted", "The query time in ms"], "It explains the query without running it."),
 predict("Predict: visit_id is the primary key, and you made no index for it. What will the plan say?",
   L(*PLAN, "SELECT * FROM visits", "WHERE visit_id = 777;"),
   ["SEARCH, using the primary key", "SCAN visits", "SEARCH, using visits_customer", "No plan, because there is an error"], "The table is stored in primary key order, so the database can go straight to the row."),
 fill("Complete the code to see the plan for this search.",
   L("[[EXPLAIN]] QUERY PLAN", "SELECT * FROM visits", "[[WHERE]] game_id = 42;"), ["SHOW", "INDEX", "ORDER BY"], "All three words, EXPLAIN QUERY PLAN, go before the query."),
 task("Spot the bug: two words missing", "<p>This code should show the plan. EXPLAIN on its own gives a long list of tiny steps for experts. Press <strong>Run</strong> to see it, then fix the code.</p>",
   L(*dropi("visits_game"), "EXPLAIN", "SELECT * FROM visits", "WHERE game_id = 42;"), "Write EXPLAIN QUERY PLAN.",
   [need("EXPLAIN QUERY PLAN"), same("Shows a plan with SCAN", "Keep the search for game 42, and do not make an index."), RUNS],
   L(*dropi("visits_game"), *PLAN, "SELECT * FROM visits", "WHERE game_id = 42;")),
 task("Your turn: prove it", "<p>Make an index called <strong>visits_game</strong> on the game column. Then show the plan for this query, to prove that the index is used:</p><p><code>SELECT * FROM visits WHERE game_id = 42;</code></p>",
   L(*dropi("visits_game"), "-- Make the index", "-- Show the plan"), "CREATE INDEX visits_game ON visits (game_id); then EXPLAIN QUERY PLAN and the query.",
   [has_index("game_id"), same("The plan says SEARCH, using visits_game", "Name the index <code>visits_game</code>, and show the plan for the query exactly as it is written."), need("EXPLAIN QUERY PLAN"), RUNS],
   L(*dropi("visits_game"), "-- Make the index", *IGAME, "-- Show the plan", *PLAN, "SELECT * FROM visits", "WHERE game_id = 42;")),
 task("Your turn: which index is missing?", "<p>This code makes an index and shows a plan, but the plan says SCAN. Read the query, then change the <strong>index</strong> so that the plan says SEARCH. Call it <strong>visits_date</strong>.</p>",
   L(*dropi("visits_date"), *dropi("visits_game"), *IGAME, *PLAN, "SELECT * FROM visits", "WHERE visit_date", "  = '2026-11-01';"), "The query searches by visit_date, so that column needs the index.",
   [has_index("visit_date"), same("The plan says SEARCH, using visits_date", "Name the index <code>visits_date</code> and leave the query as it is."), need("EXPLAIN QUERY PLAN"), RUNS],
   L(*dropi("visits_date"), *dropi("visits_game"), *IDATE, *PLAN, "SELECT * FROM visits", "WHERE visit_date", "  = '2026-11-01';")),
 db=VISITS)

# ---------- Lesson 6 ----------
ADDROWS = L("BEGIN;", "INSERT INTO visits (", "  customer_id, game_id,", "  visit_date)", "SELECT customer_id, game_id,", "  visit_date", "FROM visits LIMIT 50000;", "SELECT COUNT(*) FROM visits;", "ROLLBACK;")
D3 = L(*dropi("visits_customer"), *dropi("visits_game"), *dropi("visits_date"))
KEEP3 = L("CREATE INDEX IF NOT EXISTS", "  visits_customer", "  ON visits (customer_id);", "CREATE INDEX IF NOT EXISTS", "  visits_game", "  ON visits (game_id);", "CREATE INDEX IF NOT EXISTS", "  visits_date", "  ON visits (visit_date);")
lesson("when-not-to-index", "When Not to Index",
 "Find out what an index costs, which columns do not need one, and why a function can hide a column.",
 learn("Adding rows with no index",
   "<p>If indexes are so good, why not index everything? Let's add 50,000 visits and time it, first with no index.</p>",
   code=L(*D3, *ADDROWS), after=[TRY + ". Write down the time.", "BEGIN and ROLLBACK take the new rows out again, so the table stays the same."]),
 learn("The same rows, three indexes",
   "<p>An index must stay in order. So each new row goes into the table <strong>and</strong> into every index. This is the <strong>write cost</strong>.</p><!--term-->",
   ["Write cost"], pic=("sql2-write-cost", "cost"), code=L(*KEEP3, *ADDROWS),
   after=[TRY + " <strong>twice</strong>. The first run also builds the indexes, so use the second time.", "Compare it with the time you wrote down. Adding the same rows is now much slower.", "Indexes take up space too."]),
 learn("Columns that are ready",
   "<p>Some columns are <strong>already fast</strong>. The database can find a primary key or a UNIQUE value without your help, so another index is a waste.</p><!--term-->"
   "<p>A small table does not need an index either. Reading 40 games takes no time at all.</p>",
   ["Already fast"], code=L(*PLAN, "SELECT * FROM visits", "WHERE visit_id = 777;"), after=[TRY + ". The plan says SEARCH, and you made no index on visit_id."]),
 learn("Do not hide the column",
   "<p>The index holds full dates, such as 2025-03-14. It does not hold years. When the date is inside <code>strftime</code>, it is a <strong>hidden column</strong>, and the database has to work out the year for every date.</p><!--term-->"
   "<p>Use two dates with BETWEEN, and the index can go straight to that part of the list.</p>",
   ["Hidden column"], pic=("sql2-hidden-column", "hidden"), code=L(*dropi("visits_date"), *IDATE, *PLAN, *SLOW25),
   after=[TRY + ". The plan says SCAN, even though there is an index on the date. It reads the whole index.", "The two queries give the same count. Only the plan is different."],
   cheat=[("WHERE visit_date BETWEEN\n  '2025-01-01'\n  AND '2025-12-31'", "A year, with the column on its own.")], rem=6),
 quiz("Why does an INSERT take longer when a table has many indexes?",
   ["Every index has to be updated too", "The new row is checked by every query", "The table is sorted from the start", "The indexes are deleted first"], "One new row means one change in the table and one in each index."),
 quiz("Which column needs an index of its own?",
   ["A foreign key that you often search", "The primary key", "A UNIQUE email column", "A column in a table of 40 rows"], "The first is searched often and has no index yet. The others are fast already."),
 quiz("A search matches 95% of the rows. Will an index help much?",
   ["No, nearly everything is read anyway", "Yes, it will be 95% faster", "Yes, but only on a phone", "No, because the query will fail"], "An index is best when you want a few rows out of many."),
 predict("Predict: customer_id has an index. What will the plan say?",
   L(*dropi("visits_customer"), *ICUST, *PLAN, "SELECT * FROM visits", "WHERE customer_id - 1 = 776;"),
   ["SCAN visits", "SEARCH, using visits_customer", "SEARCH, using the primary key", "No plan, because there is an error"], "The column is inside a sum, so it is hidden. Write customer_id = 777."),
 fill("Complete the code to count the visits in 2024, so that an index on the date can help.",
   L("SELECT COUNT(*) FROM visits", "WHERE visit_date [[BETWEEN]]", "  '2024-01-01'", "  [[AND]] '2024-12-31';"), ["LIKE", "OR", "IN"], "BETWEEN includes both dates."),
 task("Spot the bug: a hidden date", "<p>There is an index on the date, but the plan still says SCAN. Rewrite the <strong>WHERE</strong> with <strong>BETWEEN</strong>, so that it counts the visits in 2025 with a SEARCH.</p>",
   L(*dropi("visits_date"), *IDATE, *PLAN, *SLOW25), "WHERE visit_date BETWEEN '2025-01-01' AND '2025-12-31'",
   [same("The plan says SEARCH, using visits_date", "Leave <code>visit_date</code> on its own in WHERE."), need("BETWEEN"), RUNS],
   L(*dropi("visits_date"), *IDATE, *PLAN, *Y25)),
 task("Your turn: free the column", "<p>This query finds the visits to one game, but the column is inside a sum. Work out the game number. Then rewrite the WHERE, so that the plan says SEARCH.</p>",
   L(*dropi("visits_game"), *IGAME, *PLAN, "SELECT * FROM visits", "WHERE game_id * 2 = 500;"), "Half of 500 is 250.",
   [same("The plan says SEARCH, using visits_game", "Write <code>game_id</code> on its own before the equals sign."), need("EXPLAIN QUERY PLAN"), RUNS],
   L(*dropi("visits_game"), *IGAME, *PLAN, "SELECT * FROM visits", "WHERE game_id = 250;")),
 task("Your turn: too many indexes", "<p>Somebody made three indexes. The website searches visits by <strong>customer_id</strong> and by <strong>visit_id</strong>, and by nothing else. Drop the <strong>two</strong> indexes that are not needed.</p>",
   L(*dropi("visits_customer"), *dropi("visits_date"), *dropi("visits_number"), *ICUST, *IDATE, *index("visits_number", "visit_id"), "-- Drop two indexes"), "visit_id is the primary key, so it is fast already. Nobody searches by date.",
   [no_index("visits_number"), no_index("visits_date"), has_index("customer_id"), RUNS],
   L(*dropi("visits_customer"), *dropi("visits_date"), *dropi("visits_number"), *ICUST, *IDATE, *index("visits_number", "visit_id"), "-- Drop two indexes", "DROP INDEX visits_number;", "DROP INDEX visits_date;")),
 db=VISITS)

# ---------- Lesson 7: quiz and project ----------
SU = "Speed Up the Shop"


def lines_view(*more):
    return L("CREATE VIEW order_lines AS", "SELECT o.order_id,", "  o.order_date, g.title,", "  i.quantity" + ("," if more else ""), *more, "FROM orders AS o", "INNER JOIN order_items AS i", "ON o.order_id = i.order_id", "INNER JOIN games AS g", "ON i.game_id = g.game_id;")


LINES = L(*dropv("order_lines"), *lines_view())
LINES2 = lines_view("  ROUND(g.price", "    * i.quantity, 2)", "    AS line_total")
BEST = L("SELECT title,", "  SUM(quantity) AS sold", "FROM order_lines", "GROUP BY title", "ORDER BY sold DESC, title", "LIMIT 3;")
Y26, SLOW26 = ([x.replace("2025", "2026") for x in y] for y in (Y25, SLOW25))
G77 = L("SELECT * FROM visits", "WHERE game_id = 77;")
SOFAR = "<ul><li>The first lines build the work so far. Leave them as they are, and write your code at the end.</li></ul>"
lesson("section-7-quiz-and-project", "Section 7 Quiz and Project",
 "Check what you know about views and indexes, then make the shop's reports easier and its searches faster.",
 learn("Section 7 review",
   "<p>Time to check what you have learned in Section 7.</p><ol><li>Answer eight quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Do the section project: Speed Up the Shop.</li></ol>",
   pic=("sql2-speed-project", "project"), rem=7),
 quiz("What is a view?", ["A saved query that you use like a table", "A copy of a table that you can edit", "A sorted list of one column", "A picture of the links between tables"], "It holds the query. The rows stay in the base tables."),
 quiz("A new cheap game is added to games. When does the view cheap_games show it?", ["The next time you use the view", "After you create the view again", "After one day", "Never"], "A view is always up to date."),
 quiz("How do you change the query in a SQLite view?", ["Drop the view and create it again", "Use UPDATE on the view", "Use ALTER TABLE on the view", "Delete the base table"], "SQLite cannot edit a view."),
 quiz("What is an index most like?", ["The index at the back of a book", "The cover of a book", "A second copy of a book", "A bookmark on the last page"], "It is in order, and it tells you where to look."),
 quiz("What does SEARCH in a query plan tell you?", ["The database goes to the matching rows", "The database reads every row", "The database found no rows", "The database is making an index"], "SCAN reads everything. SEARCH does not have to."),
 quiz("Which is a cost of having many indexes?", ["Adding rows is slower", "Answers can be wrong", "Views stop working", "Tables lose their primary key"], "Each index is updated with every new row."),
 quiz("orders.customer_id is a foreign key. Does SQLite index it for you?", ["No, you must make the index", "Yes, every foreign key has one", "Yes, but only in small tables", "No, foreign keys cannot be indexed"], "Primary keys and UNIQUE columns are fast already. Foreign keys are not."),
 quiz("Which WHERE can use an index on visit_date to jump to the rows?", ["visit_date = '2025-05-01'", "strftime('%Y', visit_date) = '2025'", "strftime('%m', visit_date) = '05'", "visit_date || '' = '2025-05-01'"], "The column must stand on its own."),
 fill("Complete the code to save a query as a view.",
   L("[[CREATE VIEW]] sport_games", "[[AS]] SELECT title FROM games", "WHERE genre = 'Sport';"), ["CREATE INDEX", "ON", "SAVE"], "CREATE VIEW, a name, AS, then the query."),
 fill("Complete the code to make an index and check the plan.",
   L("CREATE [[INDEX]] visits_game", "ON visits (game_id);", "[[EXPLAIN]] QUERY PLAN", "SELECT * FROM visits", "WHERE game_id = 5;"), ["VIEW", "SHOW", "TABLE"], "Check the plan to be sure that the index is used."),
 task(f"{SU} 1 of 6: one easy view", "<p>The shop's reports always join the same three tables. Save the join as a view called <strong>order_lines</strong>.</p><ul><li>Its columns are <strong>order_id</strong> and <strong>order_date</strong> from orders, <strong>title</strong> from games and <strong>quantity</strong> from order_items.</li><li>Then show the first 5 rows of the view.</li></ul>",
   L(*dropv("order_lines"), "-- Make order_lines"), "Join orders to order_items on order_id, and order_items to games on game_id. Use o.order_id, because two tables have that column.",
   [has_view("order_lines", ["order_id", "order_date", "title", "quantity"]), peek("SELECT order_id, order_date, title, quantity FROM order_lines ORDER BY 1, 3, 4", "The view has all 150 order lines", "Join all three tables with INNER JOIN, and leave no rows out."), RUNS],
   L(*dropv("order_lines"), "-- Make order_lines", *lines_view(), "SELECT * FROM order_lines", "LIMIT 5;"), project=True),
 task(f"{SU} 2 of 6: the best sellers", "<p>Use <strong>order_lines</strong> to find the <strong>3</strong> best-selling games.</p><ul><li>Show the <strong>title</strong> and the total <strong>quantity</strong> sold.</li><li>Put the highest total first. If two totals are the same, sort those by title.</li></ul>" + SOFAR,
   L("-- So far", *LINES, "-- The 3 best sellers"), "GROUP BY title, ORDER BY SUM(quantity) DESC, title, then LIMIT 3.",
   [same("Shows the 3 best sellers in order", "Add up the quantity for each title in the view.", order=True), need("order_lines", 3), need("SUM"), RUNS],
   L("-- So far", *LINES, "-- The 3 best sellers", *BEST), project=True),
 task(f"{SU} 3 of 6: a better view", "<p>The shop wants the money for each line too. Drop <strong>order_lines</strong> and make it again with one more column, <strong>line_total</strong>: the price times the quantity, rounded to 2 decimal places.</p><ul><li>Keep the other four columns.</li><li>Then show the lines of order <strong>58</strong>.</li></ul>" + SOFAR,
   L("-- So far", *LINES, "-- Drop it and make it again"), "DROP VIEW order_lines; then add ROUND(g.price * i.quantity, 2) AS line_total to the SELECT.",
   [has_view("order_lines", ["order_id", "order_date", "title", "quantity", "line_total"]), peek("SELECT order_id, title, quantity, ROUND(line_total, 2) FROM order_lines ORDER BY 1, 2, 3", "Every line total is right", "Multiply <code>g.price</code> by <code>i.quantity</code>."),
    same("Shows the lines of order 58", "End with SELECT * from the view, for order_id 58, with line_total as the last column."), RUNS],
   L("-- So far", *LINES, "-- Drop it and make it again", "DROP VIEW order_lines;", *LINES2, "SELECT * FROM order_lines", "WHERE order_id = 58;"), project=True),
 task(f"{SU} 4 of 6: find the slow search", "<p>Now the website. It is slow to show the visits to one game. Show the <strong>plan</strong> for this query:</p><p><code>SELECT * FROM visits WHERE game_id = 77;</code></p><ul><li>This job uses the big visits table.</li></ul>",
   L(*dropi("visits_game"), "-- Show the plan"), "Write EXPLAIN QUERY PLAN on the line before the query.",
   [same("The plan says SCAN visits", "Show the plan for the query exactly as it is written."), need("EXPLAIN QUERY PLAN"), RUNS],
   L(*dropi("visits_game"), "-- Show the plan", *PLAN, *G77), project=True, db=VISITS),
 task(f"{SU} 5 of 6: make it fast", "<p>Make an index called <strong>visits_game</strong> that helps this search. Then show the plan for the same query again.</p><p><code>SELECT * FROM visits WHERE game_id = 77;</code></p>",
   L(*dropi("visits_game"), "-- Make the index", "-- Show the plan"), "CREATE INDEX visits_game ON visits (game_id); then EXPLAIN QUERY PLAN and the query.",
   [has_index("game_id"), same("The plan says SEARCH, using visits_game", "Name the index <code>visits_game</code>, then show the plan for the query exactly as it is written."), RUNS],
   L(*dropi("visits_game"), "-- Make the index", *IGAME, "-- Show the plan", *PLAN, *G77), project=True, db=VISITS),
 task(f"{SU} 6 of 6: the year report", "<p>The yearly report counts the visits in <strong>2026</strong>. The date has an index, but this query hides the column.</p><ol><li>Rewrite the query with <strong>BETWEEN</strong>.</li><li>Show its plan. It should say SEARCH.</li><li>Then run the same query without EXPLAIN QUERY PLAN, so that the count is the last result.</li></ol><p>The visits stop on 30 November 2026.</p>",
   L(*dropi("visits_date"), *IDATE, "-- Rewrite this query", *SLOW26), "Write the query twice, with EXPLAIN QUERY PLAN in front of the first one. Use WHERE visit_date BETWEEN '2026-01-01' AND '2026-12-31'.",
   [has_index("visit_date"), need("BETWEEN"), need("EXPLAIN QUERY PLAN"), same("The last result counts the visits in 2026", "End with the count, using the first and last day of 2026."), RUNS],
   L(*dropi("visits_date"), *IDATE, "-- Show the plan", *PLAN, *Y26, "-- Count the visits", *Y26), project=True, db=VISITS),
)

# Numbers the text states, checked by --test: (query, value)
FACTS = [
    ("SELECT COUNT(*) FROM games", 40), ("SELECT COUNT(*) FROM games WHERE price < 10", 12), ("SELECT COUNT(*) FROM games WHERE price < 15", 15), ("SELECT COUNT(*) FROM games WHERE stock < 5", 5),
    ("SELECT COUNT(*) FROM games WHERE genre = 'Racing'", 9), ("SELECT COUNT(DISTINCT genre) FROM games", 7), ("SELECT title || price FROM games WHERE game_id = 2", "Drum Planet29.99"),
    ("SELECT price FROM games WHERE title = 'Rocket Maze'", 4.99), ("SELECT price FROM games WHERE title = 'Tiny Quest'", 7.99), ("SELECT COUNT(*) FROM order_items", 150),
]


def visits_db(size=20000):
    """The visits table, made as in js/sql-worker.js (makeVisits); 20,000 rows is the size a task is marked on"""
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE visits (visit_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL, game_id INTEGER NOT NULL, visit_date TEXT NOT NULL)")
    db.execute("INSERT INTO visits WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < ?) "
               "SELECT i, (i * 7919) % 20000 + 1, (i * 31) % 1000 + 1, date('2023-01-01', '+' || ((i * 37) % 1430) || ' days') FROM n", (size,))
    return db


_small = s5.fk_db


def use(name):
    """run() and s5.mark() below start from this database"""
    s5.fk_db = visits_db if name == VISITS else _small


def mark(checks, code, sol):
    """s5.mark, plus view_has and index_has"""
    plain = iter(s5.mark([c for c in checks if c["type"] not in ("view_has", "index_has")], code, sol))
    db, _, err, _ = run(code)
    out = []
    for c in checks:
        if c["type"] == "view_has":
            cols = [r[0].lower() for r in db.execute("SELECT name FROM pragma_table_info(?)", (c["view"],))] if db.execute("SELECT 1 FROM sqlite_master WHERE type = 'view' AND lower(name) = ?", (c["view"],)).fetchone() else []
            out.append(not err and bool(cols) and set(c["columns"]) <= set(cols))
        elif c["type"] == "index_has":
            names = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type = 'index' AND tbl_name = ?", (c["table"],))]
            out.append(not err and any([r[0] for r in db.execute("SELECT name FROM pragma_index_info(?)", (n,))][:len(c["columns"])] == c["columns"] for n in names))
        else:
            out.append(next(plain))
    return out


def test():
    bad = tasks = 0
    use(SMALL)
    for q, n in FACTS:
        got = s5.fk_db().execute(q).fetchone()[0]
        if got != n:
            bad += 1
            print("FACT", q, "is", got, "not", n)
    for size, n in ((1000000, 50), (250000, 12)):   # "50 visits, or 12 on a phone"
        got = visits_db(size).execute("SELECT COUNT(*) FROM visits WHERE customer_id = 777").fetchone()[0]
        if got != n:
            bad += 1
            print("FACT visits", size, got)
    for les in lessons:
        for k, st in enumerate(les["steps"], 1):
            use(st.get("db") or les.get("db") or SMALL)
            if st["type"] == "code":
                tasks += 1
                ms, mt = mark(st["checks"], st["solution"], st["solution"]), mark(st["checks"], st["starter"], st["solution"])
                twice = run(st["solution"], run(st["solution"])[0])[2]
                if not all(ms) or all(mt) or twice:
                    bad += 1
                    print("FAIL", les["id"], k, st["title"], "solution", ms, "starter", mt, run(st["solution"])[2], "twice", twice)
                last = run(st["solution"])[1]
                print("  task", les["id"], k, "|", (run(st["starter"])[2] or str((run(st["starter"])[1] or ["", []])[1][:2]))[:90], "->", str(last and last[1][:3])[:150])
            elif st.get("code") and st["type"] != "fill":
                _, last, err, every = run(st["code"])
                if bool(st.get("err")) != bool(err) or (st.get("err") or "") not in err:
                    bad += 1
                    print("EXAMPLE", les["id"], k, "error", repr(err), "planned", st.get("err"))
                print("  predict" if st.get("predict") else "  example", les["id"], k, err or [e[1][:3] for e in every], ("answer " + st["options"][st["answer"]]) if st.get("predict") else "")
    print("tasks checked:", tasks, "problems:", bad)
    return bad


for _les in lessons:   # the two predict quizzes that stop with an error
    for _st in _les["steps"]:
        if _st.get("predict") and ("already" in _st["options"][0]):
            _st["err"] = "already exists"

if __name__ == "__main__":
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
    if "--test" in sys.argv:
        sys.exit(1 if test() else 0)
    for les in lessons:
        for st in les["steps"]:
            st.pop("err", None)
    json.dump({"lessons": lessons}, open(SC2 / "section-7.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "section-7.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
