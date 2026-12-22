"""Builds content/sql-course-2/notes-7.json (SQL Intermediate Section 7 notes; key word cards, alt text and Remember points come from
make_sql2_section7.py). Run: python3 scripts/make_sql2_notes7.py
Same pattern as make_sql2_notes6.py: every example and solution is run before the JSON is written, starters marked "broken" must stop
with an error, and SHOWS holds the last result of each practice solution. The last four concepts set "db": "shop-visits": it has a
different number of rows on phones, so their text gives no counts."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql2_section7 import (T7, ALT7, REM7, SC2, MAX, L, SMALL, VISITS, use, run, dropv, view, dropi, index, CHEAP, ALLCHEAP, SALE, NAMES,   # noqa: E402
                                C777, PLAN, ICUST, IGAME, IDATE, Y25, SLOW25)
from make_sql_notes4 import task   # noqa: E402


def terms(*names):
    return [{"term": T7[n]["word"], "say": T7[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course-2/{name}.svg", "alt": ALT7[key]}


def concept(id_, title, intro, names, steps, image, example, mistakes, rem, practice, db=None):
    return {"id": id_, "lesson": id_, "title": title, **({"db": db} if db else {}), "intro": intro, "terms": terms(*names), "steps": steps, "images": [image],
            "example": {"title": example[0], "intro": example[1], "code": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "remember": REM7[rem], "practice": practice}


TRY = "<p>Click <strong>Try it</strong> and press Run.</p>"
DAY = L("SELECT COUNT(*) FROM visits", "WHERE visit_date", "  = '2026-03-01';")
G9 = L("SELECT * FROM visits", "WHERE game_id = 9;")
SPORT = view("sport_games", "SELECT title, price, stock", "FROM games", "WHERE genre = 'Sport';")

concepts = [
 concept("create-view", "Saving a query as a view",
  "<p>A <strong>view</strong> is a saved query. <strong>CREATE VIEW</strong> gives the query a name. The rows stay in the <strong>base table</strong>.</p>",
  ["View", "CREATE VIEW", "Base table"],
  ["Write the query and run it until it is right.", "Put <code>CREATE VIEW name AS</code> in front of it.", "Use the name after FROM."],
  im("sql2-view", "view"),
  ("a view of sport games", TRY, L(*SPORT, "SELECT * FROM sport_games;"), ["The view has 5 games and 3 columns.", "The DROP VIEW line lets you run the code again."]),
  [("CREATE VIEW cheap_games\nSELECT title FROM games;", "The word AS is missing.", "CREATE VIEW cheap_games AS\nSELECT title FROM games;"),
   ("CREATE VIEW cheap games AS", "The name of a view is one word.", "CREATE VIEW cheap_games AS")], 1,
  [task("Easy", "Phone games", "<p>Make a view called <strong>phone_games</strong> with the <strong>title</strong> of every game for the platform <code>Phone</code>. Then count its rows.</p>",
        L(*dropv("phone_games"), "-- Make the view"), L(*view("phone_games", "SELECT title FROM games", "WHERE platform = 'Phone';"), "SELECT COUNT(*)", "FROM phone_games;"), ["The view is a query on games."]),
   task("Medium", "A name that is taken", "<p>This code stops with an error, because <code>orders</code> is a table. Call the view <strong>new_orders</strong> instead.</p>",
        L(*dropv("new_orders"), "CREATE VIEW orders AS", "SELECT * FROM orders", "WHERE order_id > 55;", "SELECT COUNT(*) FROM orders;"),
        L(*view("new_orders", "SELECT * FROM orders", "WHERE order_id > 55;"), "SELECT COUNT(*)", "FROM new_orders;"), ["Change the name in CREATE VIEW and in the last query.", "Orders 56 to 60 are found."], broken=True),
   task("Challenge", "Stock value", "<p>Make a view called <strong>stock_value</strong>. It shows each <strong>platform</strong> and the total of <code>price * stock</code>, called <strong>total</strong>, rounded to 2 decimal places. Show the view.</p>",
        L(*dropv("stock_value"), "-- Make the view"), L(*view("stock_value", "SELECT platform, ROUND(", "  SUM(price * stock), 2)", "  AS total", "FROM games", "GROUP BY platform;"), "SELECT * FROM stock_value;"), ["Group by platform inside the view.", "Give the total a name with AS."])]),

 concept("using-a-view", "Using a view",
  "<p>Search, sort and join a view as you would a table. A view is <strong>always up to date</strong>. In SQLite it is <strong>read-only</strong>. <strong>DROP VIEW</strong> deletes it.</p>",
  ["Always up to date", "Read-only view", "DROP VIEW"],
  ["Put the view after FROM.", "Add WHERE, ORDER BY or COUNT if you need them.", "To change the data, change the base table.", "To change the query, drop the view and create it again."],
  im("sql2-view-live", "live"),
  ("a new price shows at once", TRY, L(*CHEAP, *SALE, "SELECT * FROM cheap_games", "WHERE title = 'Drum Planet';"), ["The UPDATE changed the games table only.", "The view shows Drum Planet at 4.99.", "Press Reset database afterwards."]),
  [("UPDATE cheap_games\nSET price = 5;", "A SQLite view is read-only.", "UPDATE games\nSET price = 5\nWHERE game_id = 2;"),
   ("DROP TABLE cheap_games;", "It is a view, not a table.", "DROP VIEW cheap_games;")], 2,
  [task("Easy", "Search the view", "<p>Use the view <strong>order_names</strong> to show the <strong>order_id</strong> of every order by <code>Quinn</code>.</p>",
        L(*NAMES, "-- Quinn's orders"), L(*NAMES, "-- Quinn's orders", "SELECT order_id", "FROM order_names", "WHERE first_name = 'Quinn';"), ["4 orders.", "You did not have to write the join."]),
   task("Medium", "The wrong DROP", "<p>This code stops with an error. Fix it, so that the view is deleted and the games are counted.</p>",
        L(*CHEAP, "DROP TABLE cheap_games;", "SELECT COUNT(*) FROM games;"), L(*CHEAP, "DROP VIEW cheap_games;", "SELECT COUNT(*) FROM games;"), ["A view needs DROP VIEW.", "All 40 games are still there."], broken=True),
   task("Challenge", "One more column", "<p>Drop <strong>cheap_games</strong> and make it again, so that it also shows the <strong>stock</strong>. Then show the titles in the view that have more than <strong>30</strong> copies.</p>",
        L(*CHEAP, "-- Drop it and make it again"), L(*CHEAP, "-- Drop it and make it again", "DROP VIEW cheap_games;", "CREATE VIEW cheap_games AS", "SELECT title, price, stock", "FROM games", "WHERE price < 10;", "SELECT title FROM cheap_games", "WHERE stock > 30;"), ["Add stock to the SELECT inside the view.", "You can search only the columns that the view has."])]),

 concept("a-million-rows", "Searching a million rows",
  "<p>The visits table has 1,000,000 rows, or 250,000 on a phone or a small device. With no index, a search is a <strong>full table scan</strong>. The <strong>query time</strong> is under the result.</p>",
  ["Full table scan", "Query time"],
  ["Run the search and look at the time.", "Run it two more times, because times vary.", "Ask: how many rows did I want, and how many were read?"],
  im("sql2-full-scan", "scan"),
  ("the visits of one customer", TRY + "<p>The first run makes the table, so it takes a little longer.</p>", C777, ["Only a few rows match.", "The database checked every row to find them."]),
  [("WHERE visit_id = 777", "This finds visit number 777, not customer 777.", "WHERE customer_id = 777")], 3,
  [task("Easy", "One day", "<p>Count the visits on <strong>1 March 2026</strong>.</p>", L("-- Visits on 1 March 2026"), L("-- Visits on 1 March 2026", *DAY), ["Dates are text in the order year, month, day."]),
   task("Medium", "The missing column", "<p>This code stops with an error. Look at the Tables panel and fix it.</p>",
        L("SELECT COUNT(*) FROM visits", "WHERE customer = 300;"), L("SELECT COUNT(*) FROM visits", "WHERE customer_id = 300;"), ["The column is called customer_id."], broken=True),
   task("Challenge", "First and last", "<p>Show the first and the last <strong>visit_date</strong> in the table, in one query.</p>", L("-- First and last date"), L("-- First and last date", "SELECT MIN(visit_date),", "  MAX(visit_date)", "FROM visits;"), ["1 January 2023 and 30 November 2026.", "MIN and MAX work on dates, because the text is in date order."])], db=VISITS),

 concept("create-index", "CREATE INDEX",
  "<p>An <strong>index</strong> is a sorted list of a column's values, with the place of each row. Make one with <strong>CREATE INDEX</strong> and delete it with <strong>DROP INDEX</strong>.</p>",
  ["Index", "CREATE INDEX", "DROP INDEX"],
  ["Find a slow search that you run often.", "Look at the column in its WHERE.", "Make an index on that column.", "Run the search again and compare the times."],
  im("sql2-index", "index"),
  ("an index on customer_id", TRY + "<p>Then delete the first four lines and run the search on its own, to see its time.</p>", L(*dropi("visits_customer"), *ICUST, *C777), ["The rows are the same as before.", "Only the time is different."]),
  [("CREATE INDEX visits_game\nON visits game_id;", "The column goes in round brackets.", "CREATE INDEX visits_game\nON visits (game_id);"),
   ("DROP INDEX visits_game\nON visits;", "DROP INDEX needs only the name.", "DROP INDEX visits_game;")], 4,
  [task("Easy", "Index the game", "<p>Make an index called <strong>visits_game</strong> on the game column. Then show the visits to game <strong>9</strong>.</p>",
        L(*dropi("visits_game"), "-- Make the index"), L(*dropi("visits_game"), "-- Make the index", *IGAME, *G9), ["The WHERE uses game_id, so that is the column to index."]),
   task("Medium", "Missing brackets", "<p>This code stops with an error. Fix it.</p>",
        L(*dropi("visits_date"), "CREATE INDEX visits_date", "ON visits visit_date;", *DAY), L(*dropi("visits_date"), *IDATE, *DAY), ["Put visit_date in round brackets."], broken=True),
   task("Challenge", "List your indexes", "<p>SQLite keeps a list of everything you make in a table called <code>sqlite_master</code>. Make the index <strong>visits_game</strong>. Then show the <strong>name</strong> of each row in sqlite_master where <code>type</code> is <code>'index'</code> and the name is <code>'visits_game'</code>.</p>",
        L(*dropi("visits_game"), "-- Make it, then find it"), L(*dropi("visits_game"), "-- Make it, then find it", *IGAME, "SELECT name", "FROM sqlite_master", "WHERE type = 'index'", "  AND name = 'visits_game';"), ["You can query sqlite_master like any other table."])], db=VISITS),

 concept("explain-query-plan", "EXPLAIN QUERY PLAN",
  "<p>A <strong>query plan</strong> tells you how the database will find your rows. <strong>SCAN</strong> reads everything. <strong>SEARCH</strong> uses an index or the primary key.</p>",
  ["Query plan", "EXPLAIN QUERY PLAN", "SCAN", "SEARCH"],
  ["Put EXPLAIN QUERY PLAN in front of your query.", "Read the detail column.", "If it says SCAN on a big table, think about an index.", "Make the index and look at the plan again."],
  im("sql2-query-plan", "plan"),
  ("a plan that uses an index", TRY, L(*dropi("visits_customer"), *ICUST, *PLAN, *C777), ["The detail column says SEARCH and names the index.", "The query itself did not run."]),
  [("EXPLAIN PLAN\nSELECT * FROM visits;", "In SQLite you need all three words.", "EXPLAIN QUERY PLAN\nSELECT * FROM visits;"),
   ("EXPLAIN QUERY PLAN;\nSELECT * FROM visits;", "There is no semicolon after PLAN.", "EXPLAIN QUERY PLAN\nSELECT * FROM visits;")], 5,
  [task("Easy", "A plan with no index", "<p>Show the plan for finding the visits to game <strong>9</strong>, with no index on the game.</p>",
        L(*dropi("visits_game"), "-- Show the plan"), L(*dropi("visits_game"), "-- Show the plan", *PLAN, *G9), ["The plan says SCAN visits."]),
   task("Medium", "A word is missing", "<p>This code stops with an error. Fix it.</p>",
        L("EXPLAIN PLAN", "SELECT * FROM visits", "WHERE visit_id = 5;"), L(*PLAN, "SELECT * FROM visits", "WHERE visit_id = 5;"), ["Write QUERY between the two words.", "The plan says SEARCH, because visit_id is the primary key."], broken=True),
   task("Challenge", "Before and after", "<p>In one piece of code, show the plan for game <strong>9</strong>, make the index <strong>visits_game</strong>, and show the plan again.</p>",
        L(*dropi("visits_game"), "-- Plan, index, plan"), L(*dropi("visits_game"), "-- Plan, index, plan", *PLAN, *G9, *IGAME, *PLAN, *G9), ["The page shows the last result: SEARCH.", "The first plan was SCAN."])], db=VISITS),

 concept("when-not-to-index", "When not to index",
  "<p>Each index has a <strong>write cost</strong>. A primary key or UNIQUE column is <strong>already fast</strong>. An index cannot jump to the values of a <strong>hidden column</strong>.</p>",
  ["Write cost", "Already fast", "Hidden column"],
  ["Ask how often you search by this column.", "Check that it is not a primary key or UNIQUE.", "Check that the search finds a small part of the table.", "Leave the column on its own in WHERE."],
  im("sql2-hidden-column", "hidden"),
  ("a year with BETWEEN", TRY, L(*dropi("visits_date"), *IDATE, *PLAN, *Y25), ["The plan says SEARCH.", "With strftime in the WHERE it would say SCAN."]),
  [("WHERE strftime('%Y',\n  visit_date) = '2025'", "The column is hidden inside a function.", "WHERE visit_date BETWEEN\n  '2025-01-01'\n  AND '2025-12-31'"),
   ("CREATE INDEX visits_number\nON visits (visit_id);", "The primary key is fast already.", "-- no index needed")], 6,
  [task("Easy", "One month", "<p>Count the visits in <strong>May 2025</strong>, with the date column on its own.</p>",
        L("-- Visits in May 2025"), L("-- Visits in May 2025", "SELECT COUNT(*) FROM visits", "WHERE visit_date BETWEEN", "  '2025-05-01'", "  AND '2025-05-31';"), ["May has 31 days.", "BETWEEN includes both dates."]),
   task("Medium", "Out of the sum", "<p>The plan for this query says SCAN. Rewrite the WHERE, so that it says SEARCH.</p>",
        L(*dropi("visits_customer"), *ICUST, *PLAN, "SELECT * FROM visits", "WHERE customer_id + 5 = 105;"), L(*dropi("visits_customer"), *ICUST, *PLAN, "SELECT * FROM visits", "WHERE customer_id = 100;"), ["105 take away 5 is 100.", "The index holds customer_id, not customer_id + 5."]),
   task("Challenge", "Clear them out", "<p>Make indexes on the customer and the game. Then drop the one on the game, and show the plan for customer <strong>777</strong>.</p>",
        L(*dropi("visits_customer"), *dropi("visits_game"), "-- Make two, drop one"), L(*dropi("visits_customer"), *dropi("visits_game"), "-- Make two, drop one", *ICUST, *IGAME, "DROP INDEX visits_game;", *PLAN, *C777), ["The plan still says SEARCH, because the customer index is there."])], db=VISITS),
]

notes = {"title": "Section 7 notes: Views and Indexes",
         "summary": "Step-by-step notes for Section 7: saving a query as a view, using a view, full table scans, CREATE INDEX, EXPLAIN QUERY PLAN and when not to index, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# The last result of each practice solution, as the text says (None: printed, to read by eye; the row counts of visits vary)
SHOWS = {"A name that is taken": [(5,)], "Search the view": 4, "The wrong DROP": [(40,)], "First and last": [("2023-01-01", "2026-11-30")], "List your indexes": [("visits_game",)],
         "A plan with no index": "SCAN visits", "A word is missing": "SEARCH visits", "Before and after": "SEARCH visits", "Out of the sum": "SEARCH visits", "Clear them out": "SEARCH visits"}


if __name__ == "__main__":
    bad = 0
    for c in concepts:
        use(c.get("db") or SMALL)
        for t in c["practice"]:
            _, got, err, every = run(t["solution"])
            _, start, serr, _ = run(t["starter"])
            want = SHOWS.get(t["title"])
            ok = bool(got) and bool(got[1]) and (want is None or (len(got[1]) == want if isinstance(want, int) else got[1][0][-1].startswith(want) if isinstance(want, str) else got[1] == want))
            if err or not ok:
                bad += 1; print("SOLUTION", c["id"], t["title"], err, got)
            if want is None:
                print("  shows", t["title"], got[1][:5])
            if t.pop("_broken", False) != bool(serr):
                bad += 1; print("BROKEN?", c["id"], t["title"], serr)
            if start and got and start[1] == got[1]:
                bad += 1; print("STARTER IS ALREADY RIGHT", c["id"], t["title"])
        _, got, err, every = run(c["example"]["code"])
        print("example", c["id"], err or [e[1][:5] for e in every])
        bad += bool(err)
        for line in sum([c["example"]["code"]] + [t["starter"] + t["solution"] for t in c["practice"]], []) + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"]).split("\n"):
            if len(line) > MAX:
                print("LONG", c["id"], repr(line))
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC2 / "notes-7.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "notes-7.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(c["practice"]) for c in concepts))
