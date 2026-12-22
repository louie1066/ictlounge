"""Builds content/sql-course-2/notes-4.json (SQL Intermediate Section 4 notes; key word cards, alt text and Remember points come from
make_sql2_section4.py). Run: python3 scripts/make_sql2_notes4.py
Same pattern as make_sql2_notes3.py. Every concept uses the small shop file. The script runs every query before writing the JSON:
examples and solutions must run, and starters marked "broken" must stop with an error. Starters that are not marked "broken" run, but give
a wrong answer. The numbers in the text are in ROWS and CHECKS."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql2_section4 import T4, ALT4, REM4, SC2, MAX, L, IG, LJ, GL, BANDS, ORDERS_EACH, COP, table, small_db   # noqa: E402
from make_sql_notes4 import task   # noqa: E402


def terms(*names):
    return [{"term": T4[n]["word"], "say": T4[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course-2/{name}.svg", "alt": ALT4[key]}


concepts = [
 {"id": "subquery-one-value", "lesson": "subquery-one-value", "title": "One value from a subquery",
  "intro": "<p>A <strong>subquery</strong> is a query in brackets inside another query. SQL works it out first, then the <strong>outer query</strong> uses the answer. After =, &gt; or &lt; the subquery should give a <strong>single value</strong>, such as an average or a biggest number.</p>",
  "terms": terms("Subquery", "Outer query", "Single value"),
  "steps": ["Write the subquery first, and run it on its own.",
            "Check that it gives one row and one column.",
            "Write the outer query, up to the sign: =, &gt; or &lt;.",
            "Put the subquery after the sign, in round brackets."],
  "images": [im("sql2-subquery", "sub")],
  "example": {"title": "games with the least stock", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change MIN to MAX.</p>",
              "code": L("SELECT title, stock", "FROM games", "WHERE stock = (", "  SELECT MIN(stock)", "  FROM games);"),
              "explain": ["The subquery gives 1, the smallest number in stock.", "The outer query finds the game with that stock: Turbo Club."]},
  "mistakes": [
    {"wrong": "WHERE price > AVG(price)", "why": "WHERE tests one row at a time, so it cannot work out an average of all the rows.", "right": "WHERE price > (\n  SELECT AVG(price)\n  FROM games)"},
    {"wrong": "WHERE price >\n  SELECT AVG(price)\n  FROM games", "why": "The subquery has no brackets, so this is an error.", "right": "WHERE price > (\n  SELECT AVG(price)\n  FROM games)"}],
  "remember": REM4[1],
  "practice": [
    task("Easy", "The cheapest games", "<p>Show the title and price of every game that has the lowest price. Use a subquery.</p>",
         L("-- The cheapest games"), L("SELECT title, price", "FROM games", "WHERE price = (", "  SELECT MIN(price)", "  FROM games);"), ["1 row: Rocket Maze, at 4.99."]),
    task("Medium", "The same price", "<p>Show the title of every game that costs the same as Comet Explorers. Do not type the price.</p>",
         L("-- The same price"), L("SELECT title", "FROM games", "WHERE price = (", "  SELECT price", "  FROM games", "  WHERE title", "    = 'Comet Explorers');"), ["6 rows, and Comet Explorers is one of them.", "The title is there only once, so the subquery gives one value."]),
    task("Challenge", "Dearer than the average Puzzle game", "<p>This query should show the Sport games that cost more than the average Puzzle game. It stops with an error. Fix it.</p>",
         L("SELECT title, price", "FROM games", "WHERE genre = 'Sport'", "AND price >", "  SELECT AVG(price)", "  FROM games", "  WHERE genre = 'Puzzle';"),
         L("SELECT title, price", "FROM games", "WHERE genre = 'Sport'", "AND price > (", "  SELECT AVG(price)", "  FROM games", "  WHERE genre = 'Puzzle');"), ["The subquery needs round brackets.", "3 rows: the average Puzzle game costs 21.82."], broken=True)]},

 {"id": "subquery-with-in", "lesson": "subquery-with-in", "title": "Subqueries with IN",
  "intro": "<p>A <strong>list subquery</strong> gives one column with many rows. <code>IN</code> checks whether a value is in that list. Each row of the outer query is tested once, so nothing is shown twice. Use a join instead if you want to show columns from both tables.</p>",
  "terms": terms("List subquery"),
  "steps": ["Ask which table has the rows you want to show. That is the outer query.",
            "Find the key that both tables share, such as customer_id.",
            "Write a subquery that gives a list of that key, and only that column.",
            "Join the two with <code>WHERE</code>, the key and <code>IN</code>."],
  "images": [im("sql2-list-subquery", "list")],
  "example": {"title": "customers with an order in October 2025", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change the month.</p>",
              "code": L("SELECT first_name, city", "FROM customers", "WHERE customer_id IN (", "  SELECT customer_id", "  FROM orders", "  WHERE order_date", "    LIKE '2025-10%');"),
              "explain": ["The date is in orders, but it is only a test, so no join is needed.", "Both sides use customer_id."]},
  "mistakes": [
    {"wrong": "WHERE customer_id = (\n  SELECT customer_id\n  FROM orders)", "why": "The subquery gives a list, but = checks only one value. SQLite uses the first one and gives no error.", "right": "WHERE customer_id IN (\n  SELECT customer_id\n  FROM orders)"},
    {"wrong": "IN (\n  SELECT order_id,\n    customer_id\n  FROM orders)", "why": "The list must have only one column.", "right": "IN (\n  SELECT customer_id\n  FROM orders)"}],
  "remember": REM4[2],
  "practice": [
    task("Easy", "Order lines for PC games", "<p>Show every column of order_items for games on the PC platform. Use a subquery on games.</p>",
         L("-- Order lines for PC games"), L("SELECT *", "FROM order_items", "WHERE game_id IN (", "  SELECT game_id", "  FROM games", "  WHERE platform = 'PC');"), ["22 rows.", "The platform is in games, and game_id links the two tables."]),
    task("Medium", "Fix the list", "<p>This query should show the title of every game in order 33, but it shows only one. Fix it.</p>",
         L("SELECT title", "FROM games", "WHERE game_id = (", "  SELECT game_id", "  FROM order_items", "  WHERE order_id = 33);"),
         L("SELECT title", "FROM games", "WHERE game_id IN (", "  SELECT game_id", "  FROM order_items", "  WHERE order_id = 33);"), ["Change = to IN, because the subquery gives a list.", "6 rows."]),
    task("Challenge", "Owen's games", "<p>Show the title of every game that the customer called Owen has bought. Use subqueries only, with no joins.</p>",
         L("-- Owen's games"), L("SELECT title", "FROM games", "WHERE game_id IN (", "  SELECT game_id", "  FROM order_items", "  WHERE order_id IN (", "    SELECT order_id", "    FROM orders", "    WHERE customer_id = 7));"),
         ["Owen's customer_id is 7. You can use one more subquery to find it: SELECT customer_id FROM customers WHERE first_name = 'Owen'.", "12 rows. He bought two of the games twice, and each one is shown once."])]},

 {"id": "not-in-and-null", "lesson": "not-in-and-null", "title": "NOT IN and the NULL trap",
  "intro": "<p><strong>NOT IN</strong> keeps the rows whose value is not in the list. It is a quick way to find things that never happened. But NULL means \"not known\". If the list has one NULL in it, SQL can never be sure that a value is not in the list, so it shows no rows. This is the <strong>NULL trap</strong>.</p>",
  "terms": terms("NOT IN", "NULL trap"),
  "steps": ["Write the subquery that gives the list, and run it on its own.",
            "Look for NULL in the list.",
            "If the column can be empty, add <code>IS NOT NULL</code> inside the brackets.",
            "Write the outer query with NOT IN."],
  "images": [im("sql2-null-trap", "trap")],
  "example": {"title": "cities with nobody who joined in 2022", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take out the IS NOT NULL line, and watch the rows disappear. Remember to keep the closing bracket.</p>",
              "code": L("SELECT DISTINCT city", "FROM customers", "WHERE city NOT IN (", "  SELECT city", "  FROM customers", "  WHERE joined LIKE '2022%'", "  AND city IS NOT NULL", ");"),
              "explain": ["4 cities are left: Stonehaven, Lakeside, Hillcrest and Brookfield.", "Dev and Kai joined in 2022 with no city, so the list has a NULL without the last test."]},
  "mistakes": [
    {"wrong": "WHERE city NOT IN (\n  SELECT city\n  FROM customers)", "why": "The city column has NULLs in it, so this shows no rows.", "right": "WHERE city NOT IN (\n  SELECT city\n  FROM customers\n  WHERE city IS NOT NULL)"},
    {"wrong": "WHERE game_id NOT (\n  SELECT game_id\n  FROM order_items)", "why": "The word IN is missing, so this is an error.", "right": "WHERE game_id NOT IN (\n  SELECT game_id\n  FROM order_items)"}],
  "remember": REM4[3],
  "practice": [
    task("Easy", "Never sold", "<p>Show the title and price of every game that has never been sold. Use NOT IN.</p>",
         L("-- Never sold"), L("SELECT title, price", "FROM games", "WHERE game_id NOT IN (", "  SELECT game_id", "  FROM order_items);"), ["1 row: Lava Builder."]),
    task("Medium", "Quiet since 2025", "<p>Show the first_name and last_name of every customer with no order in 2026.</p>",
         L("-- Quiet since 2025"), L("SELECT first_name, last_name", "FROM customers", "WHERE customer_id NOT IN (", "  SELECT customer_id", "  FROM orders", "  WHERE order_date", "    >= '2026-01-01');"), ["4 rows. Jack is one of them, because he has never ordered."]),
    task("Challenge", "Out of the trap", "<p>This query should show customers from cities with no orders in July 2025. It shows no rows. Fix it.</p>",
         L("SELECT first_name, city", "FROM customers", "WHERE city NOT IN (", "  SELECT city", "  FROM customers", "  WHERE customer_id IN (", "    SELECT customer_id", "    FROM orders", "    WHERE order_date", "      LIKE '2025-07%')", ");"),
         L("SELECT first_name, city", "FROM customers", "WHERE city NOT IN (", "  SELECT city", "  FROM customers", "  WHERE customer_id IN (", "    SELECT customer_id", "    FROM orders", "    WHERE order_date", "      LIKE '2025-07%')", "  AND city IS NOT NULL", ");"),
         ["Dev and Kai ordered in July 2025, and they have no city.", "11 rows."])]},

 {"id": "subquery-in-from", "lesson": "subquery-in-from", "title": "A subquery in FROM",
  "intro": "<p>The answer to a query is a table, so you can put a query in FROM and use its answer as a table. This is a <strong>derived table</strong>. It lets you do a <strong>two-step sum</strong>, such as the average of a set of totals.</p>",
  "terms": terms("Derived table", "Two-step sum"),
  "steps": ["Write the inside query. It gives one row for each group.",
            "Give its worked-out column a name with AS.",
            "Put it in FROM, in brackets, and give it a short name such as t.",
            "Write the outer SELECT, using the names from inside."],
  "images": [im("sql2-derived-table", "derived")],
  "example": {"title": "the most copies of one game", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change MAX to AVG.</p>",
              "code": L("SELECT MAX(copies)", "FROM (", *table(L("SELECT SUM(quantity)", "  AS copies", "FROM order_items", "GROUP BY game_id"))),
              "explain": ["Inside: the copies sold for each game.", "Outside: the biggest of those totals, 14."]},
  "mistakes": [
    {"wrong": "SELECT AVG(COUNT(*))", "why": "SQL cannot work out an average of counts in one step.", "right": "SELECT AVG(total)\nFROM (\n  SELECT COUNT(*) AS total\n  ...\n) AS t"},
    {"wrong": "SELECT AVG(total)\nFROM (\n  SELECT COUNT(*)\n  ...\n) AS t", "why": "The count has no name, so there is no column called total.", "right": "SELECT AVG(total)\nFROM (\n  SELECT COUNT(*) AS total\n  ...\n) AS t"}],
  "remember": REM4[4],
  "practice": [
    task("Easy", "The most orders", "<p>What is the most orders that one customer has placed? Show one number.</p>",
         L("-- The most orders"), L("SELECT MAX(total)", "FROM (", *table(ORDERS_EACH)), ["5"]),
    task("Medium", "Customers in each city", "<p>How many customers live in each city, on average? Leave out customers with no city, and round to 1 decimal place.</p>",
         L("-- Customers in each city"), L("SELECT ROUND(AVG(people), 1)", "FROM (", *table(L("SELECT COUNT(*) AS people", "FROM customers", "WHERE city IS NOT NULL", "GROUP BY city"))), ["3.3", "23 customers live in 7 cities."]),
    task("Challenge", "Big orders", "<p>How many orders come to more than 200, at today's prices? Work out the money for each order inside, then count outside.</p>",
         L("-- Big orders"), L("SELECT COUNT(*)", "FROM (", *table(L("SELECT SUM(g.price", "  * i.quantity) AS money", *IG, "GROUP BY i.order_id"), ") AS t"), "WHERE money > 200;"), ["7", "The outer query can have its own WHERE line, after AS t."])]},

 {"id": "case-when", "lesson": "case-when", "title": "CASE WHEN",
  "intro": "<p><strong>CASE</strong> chooses a value for each row. Each <strong>WHEN</strong> has a test, and <strong>THEN</strong> gives the value to use if it is true. <strong>ELSE</strong> covers every other row. Use CASE to put numbers or dates into <strong>bands</strong>.</p>",
  "terms": terms("CASE", "WHEN ... THEN", "ELSE", "Band"),
  "steps": ["Put a comma after the last column in SELECT, then write CASE.",
            "Write a WHEN and a THEN for each test, in the right order. Do not put commas between them.",
            "Write ELSE with the value for all the other rows.",
            "Finish with END, AS and a name."],
  "images": [im("sql2-case", "case")],
  "example": {"title": "customers by when they joined", "intro": "<p>Click <strong>Try it</strong> and press Run. Then add a line that counts each group.</p>",
              "code": L("SELECT first_name, joined,", "  CASE", "    WHEN joined < '2023-01-01'", "      THEN 'Old friend'", "    WHEN joined < '2025-01-01'", "      THEN 'Regular'", "    ELSE 'New'", "  END AS kind", "FROM customers;"),
              "explain": ["The oldest date is tested first.", "Dates are stored as year-month-day, so &lt; means earlier."]},
  "mistakes": [
    {"wrong": "CASE\n  WHEN price < 40\n    THEN 'Standard'\n  WHEN price < 10\n    THEN 'Budget'\nEND", "why": "Every price under 10 is also under 40, so SQL never gets to Budget.", "right": "CASE\n  WHEN price < 10\n    THEN 'Budget'\n  WHEN price < 40\n    THEN 'Standard'\nEND"},
    {"wrong": "THEN Budget", "why": "Budget is text, so it needs single quotes. Without them, SQL looks for a column called Budget.", "right": "THEN 'Budget'"}],
  "remember": REM4[5],
  "practice": [
    task("Easy", "Big or small screen", "<p>Show the title and a column called screen. Console and PC games are <code>Big</code>, and the rest are <code>Small</code>.</p>",
         L("-- Big or small screen"), L("SELECT title,", "  CASE", "    WHEN platform", "      IN ('Console', 'PC')", "      THEN 'Big'", "    ELSE 'Small'", "  END AS screen", "FROM games;"), ["40 rows.", "A WHEN test can use IN, AND and OR, just like WHERE."]),
    task("Medium", "Put the tests in order", "<p>This query should give 8 games the label <code>Low</code>, but it gives none. Fix it.</p>",
         L("SELECT title, stock,", "  CASE", "    WHEN stock < 30", "      THEN 'Fine'", "    WHEN stock < 10", "      THEN 'Low'", "    ELSE 'Lots'", "  END AS level", "FROM games;"),
         L("SELECT title, stock,", "  CASE", "    WHEN stock < 10", "      THEN 'Low'", "    WHEN stock < 30", "      THEN 'Fine'", "    ELSE 'Lots'", "  END AS level", "FROM games;"), ["Test for under 10 first.", "The first true test wins."]),
    task("Challenge", "Average stock in each band", "<p>Use the Budget, Standard and Premium bands from the lesson. Show each band and its average stock, with 1 decimal place.</p>",
         L("-- Average stock in each band"), L("SELECT", *BANDS[:-1], "  END AS band,", "  ROUND(AVG(stock), 1)", "FROM games", "GROUP BY band;"), ["3 rows, one for each band.", "AVG works out one answer for each group."])]},

 {"id": "coalesce", "lesson": "coalesce", "title": "COALESCE",
  "intro": "<p><strong>COALESCE</strong> takes a list of values and gives the first one that is not NULL. Use it to show a <strong>fallback value</strong> in a report, such as <code>Not given</code> or 0. The table itself does not change.</p>",
  "terms": terms("COALESCE", "Fallback value"),
  "steps": ["Find the column that can be NULL.",
            "Write COALESCE, a bracket and the column.",
            "Write a comma and the fallback value, then close the bracket.",
            "Name the new column with AS."],
  "images": [im("sql2-coalesce", "coalesce")],
  "example": {"title": "copies sold for each PC game", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change PC to Console, and find the 0.</p>",
              "code": L("SELECT g.title,", COP, "    AS copies", *GL, "WHERE g.platform = 'PC'", "GROUP BY g.game_id, g.title;"),
              "explain": ["Every PC game has been sold, so the 0 is not needed here.", "For Console games, Lava Builder shows 0 in place of NULL."]},
  "mistakes": [
    {"wrong": "COALESCE(city)", "why": "There is no fallback value, so this is an error. COALESCE needs at least two values.", "right": "COALESCE(city, 'Not given')"},
    {"wrong": "COALESCE('Not given', city)", "why": "The fallback is first and is never NULL, so every row says Not given.", "right": "COALESCE(city, 'Not given')"}],
  "remember": REM4[6],
  "practice": [
    task("Easy", "Swap them round", "<p>This query says Unknown for every customer. Fix it, so that it shows the city if there is one.</p>",
         L("SELECT first_name,", "  COALESCE('Unknown', city)", "FROM customers;"), L("SELECT first_name,", "  COALESCE(city, 'Unknown')", "FROM customers;"), ["Put the column first and the fallback second.", "Only Dev and Kai are Unknown."]),
    task("Medium", "The last order", "<p>Show each customer's first_name and the date of their newest order. If they have no orders, show <code>Never</code>.</p>",
         L("-- The last order"), L("SELECT c.first_name,", "  COALESCE(MAX(o.order_date),", "    'Never') AS last_order", *LJ, "GROUP BY c.customer_id,", "  c.first_name;"), ["25 rows.", "Jack shows Never. MAX finds the newest date for everyone else."]),
    task("Challenge", "Orders by city", "<p>Show each city and its number of orders, biggest first. Show <code>Not given</code> for customers with no city, and keep cities with no orders.</p>",
         L("-- Orders by city"), L("SELECT", "  COALESCE(c.city,", "    'Not given') AS town,", "  COUNT(o.order_id) AS total", *LJ, "GROUP BY town", "ORDER BY total DESC;"), ["8 rows.", "Brookfield has 0. COUNT gives a true zero, so it does not need COALESCE."])]},
]

notes = {"title": "Section 4 notes: Subqueries and CASE",
         "summary": "Step-by-step notes for Section 4: subqueries that give one value or a list, NOT IN and the NULL trap, a subquery in FROM, CASE WHEN and COALESCE, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# How many rows each practice solution finds, as the text says: (concept, task title) -> rows
ROWS = {("subquery-one-value", "The cheapest games"): 1, ("subquery-one-value", "The same price"): 6, ("subquery-one-value", "Dearer than the average Puzzle game"): 3,
        ("subquery-with-in", "Order lines for PC games"): 22, ("subquery-with-in", "Fix the list"): 6, ("subquery-with-in", "Owen's games"): 12,
        ("not-in-and-null", "Never sold"): 1, ("not-in-and-null", "Quiet since 2025"): 4, ("not-in-and-null", "Out of the trap"): 11,
        ("case-when", "Big or small screen"): 40, ("case-when", "Average stock in each band"): 3, ("coalesce", "The last order"): 25, ("coalesce", "Orders by city"): 8}
# The first value of the first row of each practice solution, as the text says
FIRST = {("subquery-one-value", "The cheapest games"): "Rocket Maze", ("subquery-in-from", "The most orders"): 5, ("subquery-in-from", "Customers in each city"): 3.3, ("subquery-in-from", "Big orders"): 7}
CHECKS = [("SELECT GROUP_CONCAT(title) FROM games WHERE stock = (SELECT MIN(stock) FROM games)", "Turbo Club"), ("SELECT MIN(stock) FROM games", 1), ("SELECT ROUND(AVG(price), 2) FROM games WHERE genre = 'Puzzle'", 21.82),
          ("SELECT customer_id FROM customers WHERE first_name = 'Owen'", 7), ("SELECT COUNT(*) FROM customers WHERE first_name = 'Owen'", 1), ("SELECT COUNT(*) FROM order_items WHERE order_id IN (SELECT order_id FROM orders WHERE customer_id = 7)", 14),
          ("SELECT MAX(c) FROM (SELECT SUM(quantity) c FROM order_items GROUP BY game_id) t", 14), ("SELECT COUNT(DISTINCT city) FROM customers", 7), ("SELECT COUNT(city) FROM customers", 23), ("SELECT COUNT(*) FROM games WHERE stock < 10", 8),
          ("SELECT COUNT(*) FROM games WHERE platform = 'PC' AND game_id NOT IN (SELECT game_id FROM order_items)", 0),
          ("SELECT GROUP_CONCAT(first_name) FROM customers WHERE city IS NULL AND customer_id IN (SELECT customer_id FROM orders WHERE order_date LIKE '2025-07%')", "Dev,Kai"),
          ("SELECT GROUP_CONCAT(city) FROM (" + "\n".join(concepts[2]["example"]["code"]).replace(";", "") + ") t", "Stonehaven,Lakeside,Hillcrest,Brookfield")]
DB = small_db()


def runs(lines):
    """The rows the code finds, or None if it stops with an error"""
    try:
        return DB.execute("\n".join(lines)).fetchall()
    except sqlite3.Error:
        return None


if __name__ == "__main__":
    bad = 0
    for c in concepts:
        for t in c["practice"]:
            got, start, key = runs(t["solution"]), runs(t["starter"]), (c["id"], t["title"])
            if got is None:
                bad += 1; print("SOLUTION FAILS", *key)
            if key in ROWS and len(got or []) != ROWS[key]:
                bad += 1; print("ROWS", *key, len(got or []))
            if key in FIRST and got[0][0] != FIRST[key]:
                bad += 1; print("FIRST", *key, got[0])
            if t.pop("_broken", False) and start is not None:
                bad += 1; print("BROKEN STARTER RUNS", *key)
            if start and start == got:
                bad += 1; print("STARTER IS ALREADY RIGHT", *key)
        if not runs(c["example"]["code"]):
            bad += 1; print("EXAMPLE FAILS", c["id"])
        for line in sum([c["example"]["code"]] + [t["starter"] + t["solution"] for t in c["practice"]], []) + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"]).split("\n"):
            if len(line) > MAX:
                print("LONG", c["id"], repr(line))
    for q, n in CHECKS:
        got = DB.execute(q).fetchone()[0]
        if got != n:
            bad += 1; print("FACT", q, "is", got, "not", n)
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC2 / "notes-4.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "notes-4.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(c["practice"]) for c in concepts))
