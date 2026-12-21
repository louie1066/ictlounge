"""Builds content/sql-course/notes-9.json (SQL Basic Section 9 notes; key word cards, alt text and Remember points come from
make_sql_section9.py). Run: python3 scripts/make_sql_notes9.py
Same pattern as make_sql_notes8.py: every example, starter and solution is run in SQLite before the JSON is written: examples and
solutions must run, and starters marked "broken" must stop with an error. Starters not marked "broken" run, but give a wrong answer.
Concepts 2 and 3 run on the big data set ("db": "shop-large"), the others on shop-small.db. Code lines stay at 30 characters.
No row counts are stated that check_facts() in make_sql_section9.py does not check."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section9 import T9, ALT9, REM9, SC, MAX, L, check_facts, MESS, BANDS, GIGS, FILL5, JOIN5, conn, LARGE   # noqa: E402


def terms(*names):
    return [{"term": T9[n]["word"], "say": T9[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course/{name}.svg", "alt": ALT9[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, explain, broken=False):
    t = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution, "explain": pts(*explain)}
    if broken:
        t["_broken"] = True   # the starter must stop with an error (checked below, then removed)
    return t


concepts = [
 {"id": "plan-the-investigation", "lesson": "plan-the-investigation", "title": "Plan the investigation",
  "intro": "<p>A good detective plans before writing SQL. Read the question, find the <strong>clues</strong>, and match each clue to a <strong>clause</strong>. Then write the query one clause at a time and run it often.</p>",
  "terms": [],
  "steps": ["Read the question twice, and decide what the answer looks like: one number, one row or a list.",
            "Underline the clues, such as how many, only PC, newest first.",
            "Match each clue to a clause: COUNT, WHERE, ORDER BY, LIMIT, SUM.",
            "Write the plan as comments, then add one clause at a time and run the query after each one."],
  "images": [im("sql-detective-plan", "plan")],
  "example": {"title": "a plan in comments", "intro": "<p>Click <strong>Try it</strong> and press Run. The plan stays in the editor above the query.</p>",
              "code": L("-- Question: count PC games", "-- Clue: how many -> COUNT", "-- Clue: PC -> WHERE", "SELECT COUNT(*)", "FROM games", "WHERE platform = 'PC';"),
              "explain": ["Two clues made two clauses.", "SQL ignores the comments, so the plan does no harm."]},
  "mistakes": [
    {"wrong": "SELECT COUNT(*)\nFROM games;", "why": "This counts every game. The clue PC was missed, so there is no WHERE. It runs with no error, so you must check the answer.", "right": "SELECT COUNT(*)\nFROM games\nWHERE platform = 'PC';"},
    {"wrong": "WHERE platform = PC;", "why": "Text must be in single quotes. Without them SQL looks for a column called PC, and stops with an error.", "right": "WHERE platform = 'PC';"}],
  "remember": REM9[1],
  "practice": [
    task("Easy", "Plan, then count", "<p>Write the plan in comments, then count the <strong>Racing</strong> games that cost <strong>more than 20</strong>.</p>",
         L("-- Question:", "-- Clues:", "-- Clauses:"),
         L("-- Question: dear Racing games", "-- Clues: count, Racing, >20", "-- Clauses: COUNT, WHERE, AND", "SELECT COUNT(*)", "FROM games", "WHERE genre = 'Racing'", "  AND price > 20;"), ["Two tests in WHERE joined by AND."]),
    task("Medium", "The five newest orders", "<p>Show every column of the <strong>5 newest</strong> orders. Many orders share a date, so use order_id as a tie-breaker, biggest first.</p>",
         L("-- Show the 5 newest orders"),
         L("SELECT *", "FROM orders", "ORDER BY order_date DESC,", "  order_id DESC", "LIMIT 5;"), ["Newest first needs ORDER BY with DESC.", "LIMIT 5 keeps five rows."]),
    task("Challenge", "Quotes are missing", "<p>The query stops with an error. Fix it so that it counts the Sport games.</p>",
         L("SELECT COUNT(*)", "FROM games", "WHERE genre = Sport;"), L("SELECT COUNT(*)", "FROM games", "WHERE genre = 'Sport';"), ["Text values go in single quotes."], broken=True)]},

 {"id": "search-and-count", "lesson": "search-and-count", "db": LARGE, "title": "Search and count a big data set",
  "intro": "<p>The big data set has 20,000 customers, 1,000 games and 100,000 orders. You cannot read it by eye, so every answer needs a query. A big answer can be wrong with no error, so do a <strong>sense check</strong>: could this answer be right?</p>",
  "terms": terms("Sense check"),
  "steps": ["Find the clue for the rows you want, and pick the right test: <code>=</code>, <code>LIKE</code>, <code>BETWEEN</code> or <code>IS NULL</code>.",
            "Use <code>COUNT(*)</code> when the question asks how many.",
            "Add <code>ORDER BY</code> when the answer must be in order.",
            "Do a sense check: is the answer smaller than the whole table?"],
  "images": [im("sql-sense-check", "sense")],
  "example": {"title": "customers in one city", "intro": "<p>Click <strong>Try it</strong> and press Run. The first run loads the big data set.</p>",
              "code": L("SELECT COUNT(*)", "FROM customers", "WHERE city = 'Seaview';"),
              "explain": ["The answer is a small share of all the customers, so it is believable.", "COUNT(*) counts every matching row."]},
  "mistakes": [
    {"wrong": "WHERE city = NULL", "why": "Nothing is equal to NULL, not even NULL. This shows no rows, with no error.", "right": "WHERE city IS NULL"},
    {"wrong": "SELECT * FROM orders;", "why": "The page shows only the first 100 of 100,000 rows, so you cannot count them by eye.", "right": "SELECT COUNT(*)\nFROM orders;"}],
  "remember": REM9[2],
  "practice": [
    task("Easy", "A city count", "<p>How many customers live in <strong>Oakport</strong>?</p>",
         L("-- Count Oakport customers"), L("SELECT COUNT(*)", "FROM customers", "WHERE city = 'Oakport';"), ["WHERE picks the city, and COUNT(*) counts the rows."]),
    task("Medium", "Bakery games", "<p>Show the <strong>title</strong> of the first <strong>5</strong> games with the word <strong>Bakery</strong> in the title, in A to Z order.</p>",
         L("-- 5 Bakery titles, A to Z"), L("SELECT title", "FROM games", "WHERE title LIKE '%Bakery%'", "ORDER BY title", "LIMIT 5;"), ["LIKE with % on both sides finds the word anywhere.", "ORDER BY comes before LIMIT."]),
    task("Challenge", "A comma in BETWEEN", "<p>The query should count the customers who joined in 2024, but it stops with an error. Fix it.</p>",
         L("SELECT COUNT(*)", "FROM customers", "WHERE joined BETWEEN", "  '2024-01-01',", "  '2024-12-31';"),
         L("SELECT COUNT(*)", "FROM customers", "WHERE joined BETWEEN", "  '2024-01-01'", "  AND '2024-12-31';"), ["BETWEEN needs AND between the two dates, not a comma."], broken=True)]},

 {"id": "totals-and-a-top-3", "lesson": "totals-and-a-top-3", "db": LARGE, "title": "Totals, averages and a top list",
  "intro": "<p>Some questions turn many rows into one answer, with <code>COUNT</code>, <code>SUM</code>, <code>AVG</code>, <code>MIN</code> or <code>MAX</code>. A top list uses <code>ORDER BY</code> with <code>DESC</code> and <code>LIMIT</code>, and a tie-breaker so that the list is the same every time.</p>",
  "terms": [],
  "steps": ["Pick the function that matches the clue: total is SUM, average is AVG, smallest is MIN.",
            "Use WHERE to pick the group of rows first.",
            "Add AS to name the column, and ROUND to tidy a decimal.",
            "For a top list, sort with DESC, add a tie-breaker, then LIMIT."],
  "images": [],
  "example": {"title": "an average price", "intro": "<p>Click <strong>Try it</strong> and press Run.</p>",
              "code": L("SELECT ROUND(AVG(price), 2)", "  AS avg_price", "FROM games", "WHERE genre = 'Racing';"),
              "explain": ["WHERE picks the Racing games.", "ROUND gives 2 decimal places, and AS names the column."]},
  "mistakes": [
    {"wrong": "ORDER BY price DESC\nLIMIT 3;", "why": "Many games share a price, so the 3 you get can change. Add a tie-breaker.", "right": "ORDER BY price DESC,\n  title\nLIMIT 3;"},
    {"wrong": "SELECT AVG(price)\nFROM games;", "why": "The answer can have a long tail of decimals. ROUND tidies it.", "right": "SELECT ROUND(AVG(price), 2)\nFROM games;"}],
  "remember": REM9[3],
  "practice": [
    task("Easy", "Cheapest and dearest", "<p>Show the cheapest and the dearest price of the <strong>Console</strong> games. Call the columns <strong>cheapest</strong> and <strong>dearest</strong>.</p>",
         L("-- Console: cheapest, dearest"), L("SELECT MIN(price) AS cheapest,", "  MAX(price) AS dearest", "FROM games", "WHERE platform = 'Console';"), ["MIN and MAX each give one value."]),
    task("Medium", "Three cheapest PC games", "<p>Show the <strong>title</strong> and <strong>price</strong> of the 3 cheapest <strong>PC</strong> games. Use the title as a tie-breaker, A to Z.</p>",
         L("-- 3 cheapest PC games"), L("SELECT title, price", "FROM games", "WHERE platform = 'PC'", "ORDER BY price,", "  title", "LIMIT 3;"), ["Cheapest first is the default order, so no DESC.", "The title breaks the ties."]),
    task("Challenge", "Too many arguments", "<p>The query should show the average price of the <strong>Phone</strong> games with 2 decimal places, but it stops with an error. Fix it.</p>",
         L("SELECT ROUND(AVG(price, 2))", "FROM games", "WHERE platform = 'Phone';"), L("SELECT ROUND(AVG(price), 2)", "FROM games", "WHERE platform = 'Phone';"), ["The 2 belongs to ROUND, so close the bracket of AVG first."], broken=True)]},

 {"id": "fix-the-shop-data", "lesson": "fix-the-shop-data", "title": "Fix the shop data",
  "intro": "<p>Real data has mistakes. A <strong>data error</strong> is a wrong value. An <strong>odd value</strong> is far bigger or smaller than the rest. A <strong>duplicate row</strong> is the same row added twice. Find the mistake with a query, fix it with <code>UPDATE</code> or <code>DELETE</code>, and check again.</p>",
  "terms": terms("Data error", "Odd value", "Duplicate row"),
  "steps": ["Sort to find an odd value: <code>ORDER BY price DESC</code>.",
            "Look at the exact row with a SELECT and the WHERE you will use.",
            "Fix it with UPDATE or DELETE and the same WHERE.",
            "Run the SELECT again to check."],
  "images": [im("sql-find-fix", "findfix")],
  "example": {"title": "look, fix, look again", "intro": "<p>Click <strong>Try it</strong> and press Run. The first statements add the mistakes to your small shop.</p>",
              "code": MESS + L("SELECT * FROM games", "WHERE game_id = 41;", "UPDATE games", "SET price = 59.99", "WHERE game_id = 41;", "SELECT * FROM games", "WHERE game_id = 41;"),
              "explain": ["The same WHERE was used three times.", "The last table shows the new price."]},
  "mistakes": [
    {"wrong": "UPDATE games\nSET price = 59.99;", "why": "There is no WHERE, so every game gets the price 59.99. It runs with no error.", "right": "UPDATE games\nSET price = 59.99\nWHERE game_id = 41;"},
    {"wrong": "DELETE FROM orders;", "why": "There is no WHERE, so every order is deleted. Reset database brings them back, but it also undoes your other work.", "right": "DELETE FROM orders\nWHERE order_id = 62;"}],
  "remember": REM9[4],
  "practice": [
    task("Easy", "Find the odd price", "<p>The mistakes are added for you. Show the <strong>title</strong> and <strong>price</strong> of the single dearest game.</p>",
         MESS + L("-- Show the dearest game"), MESS + L("SELECT title, price", "FROM games", "ORDER BY price DESC", "LIMIT 1;"), ["Sorting the biggest first puts the odd value on top."]),
    task("Medium", "Delete the second copy", "<p>Orders 61 and 62 are the same. Delete order <strong>62</strong>, then show the orders from 2026-12-01.</p>",
         MESS + L("-- Delete order 62, then look"), MESS + L("DELETE FROM orders", "WHERE order_id = 62;", "SELECT * FROM orders", "WHERE order_date", "  = '2026-12-01';"), ["Delete one copy and keep the other.", "The last SELECT shows that one order is left."]),
    task("Challenge", "A missing equals sign", "<p>This should set the price of game 41 to 59.99, but it stops with an error. Fix it.</p>",
         MESS + L("UPDATE games", "SET price 59.99", "WHERE game_id = 41;"), MESS + L("UPDATE games", "SET price = 59.99", "WHERE game_id = 41;"), ["SET needs the column, an equals sign and the new value."], broken=True)]},

 {"id": "build-your-own-database", "lesson": "build-your-own-database", "title": "Build your own database",
  "intro": "<p>Plan before you build. An <strong>entity</strong> is a kind of thing you store facts about, and each one gets a table. Give every table a primary key, and link the child table to the parent table with a foreign key. Then add <strong>test data</strong> and check it with a JOIN.</p>",
  "terms": terms("Entity", "Test data"),
  "steps": ["Choose the things you store, and give each one a table.",
            "Give each table columns and a primary key.",
            "Make the parent table first. Put the foreign key in the child table with REFERENCES.",
            "Add test data to each table, then check with a SELECT and a JOIN."],
  "images": [im("sql-own-plan", "ownplan")],
  "example": {"title": "bands and gigs", "intro": "<p>Click <strong>Try it</strong> and press Run. Two tables are made and filled, then joined.</p>",
              "code": BANDS + GIGS + FILL5 + JOIN5,
              "explain": ["gigs holds band_id, a foreign key that points at bands.", "The JOIN shows each gig with its band."]},
  "mistakes": [
    {"wrong": "band_id INTEGER\n  REFERENCES bands\n    (band_id,", "why": "The bracket after the key name is never closed, so SQL stops with an error.", "right": "band_id INTEGER\n  REFERENCES bands\n    (band_id),"},
    {"wrong": "INSERT INTO gigs\n  (band_id, venue)\nVALUES (7, 'Town Hall');", "why": "There is no band 7. SQLite lets this orphan row in, so there is no error to warn you.", "right": "INSERT INTO gigs\n  (band_id, venue)\nVALUES (1, 'Town Hall');"}],
  "remember": REM9[5],
  "practice": [
    task("Easy", "Add a band", "<p>The two tables are made and filled for you. Add a band called <strong>Gold Cats</strong>, genre <strong>Folk</strong>, then show every band.</p>",
         BANDS + GIGS + FILL5 + L("-- Add Gold Cats, then look"), BANDS + GIGS + FILL5 + L("INSERT INTO bands", "  (name, genre)", "VALUES ('Gold Cats', 'Folk');", "SELECT * FROM bands;"), ["band_id is made for you, so you do not type it."]),
    task("Medium", "Add a gig", "<p>Add a gig for band <strong>2</strong> at <strong>Sky Dome</strong> on <strong>2027-04-04</strong>, then show every gig.</p>",
         BANDS + GIGS + FILL5 + L("-- Add the gig, then look"), BANDS + GIGS + FILL5 + L("INSERT INTO gigs", "  (band_id, venue, gig_date)", "VALUES (2, 'Sky Dome',", "  '2027-04-04');", "SELECT * FROM gigs;"), ["band_id 2 is Blue Owls, so the foreign key matches a real band."]),
    task("Challenge", "A comma is missing", "<p>This should make a table called <strong>tracks</strong>, but it stops with an error. Fix it.</p>",
         L("CREATE TABLE tracks (", "  track_id INTEGER", "    PRIMARY KEY", "  title TEXT", ");"), L("CREATE TABLE tracks (", "  track_id INTEGER", "    PRIMARY KEY,", "  title TEXT", ");"), ["Every column definition ends with a comma, except the last one."], broken=True)]},
]

notes = {"title": "Section 9 notes: Final Project: Shop Detective",
         "summary": "Step-by-step notes for Section 9: plan a query from the clues in a question, search and count a big data set, totals and top lists, fix data errors, and plan and build your own two-table database, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}


def runs(db_name, lines):
    """True if the code runs in SQLite on a copy of the right data file"""
    db = conn(db_name)
    try:
        db.executescript("\n".join(lines))
        return True
    except sqlite3.Error:
        return False


if __name__ == "__main__":
    bad = 0
    broken_n = 0
    for c in concepts:
        name = c.get("db", "shop-small")
        for t in c["practice"]:
            if not runs(name, t["solution"]):
                bad += 1; print("SOLUTION FAILS", c["id"], t["title"])
            if t.pop("_broken", False):
                broken_n += 1
                if runs(name, t["starter"]):
                    bad += 1; print("BROKEN STARTER RUNS", c["id"], t["title"])
            elif not runs(name, t["starter"]):
                bad += 1; print("STARTER ERRORS (not marked broken)", c["id"], t["title"])
        if not runs(name, c["example"]["code"]):
            bad += 1; print("EXAMPLE FAILS", c["id"])
        for b in [c["example"]["code"]] + [t["starter"] for t in c["practice"]] + [t["solution"] for t in c["practice"]]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", c["id"], repr(line))
    bad += check_facts()
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC / "notes-9.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "notes-9.json", "a").write("\n")
    print("concepts", len(concepts), "practice tasks", sum(len(c["practice"]) for c in concepts), "planned broken starters", broken_n)
