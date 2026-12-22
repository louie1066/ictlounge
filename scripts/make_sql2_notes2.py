"""Builds content/sql-course-2/notes-2.json (SQL Intermediate Section 2 notes; key word cards, alt text and Remember points come from
make_sql2_section2.py). Run: python3 scripts/make_sql2_notes2.py
Same pattern as make_sql2_notes1.py. The first four concepts use the small shop file; the last sets "db": "shop-large". The script runs
every query on the right file before writing the JSON: examples and solutions must run, and starters marked "broken" must stop with an
error. Starters that are not marked "broken" run, but give a wrong answer. The numbers in the text are in CHECKS."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql2_section2 import T2, ALT2, REM2, SC2, MAX, L, OC, IG, end, small_db, big_db   # noqa: E402
from make_sql_notes4 import task   # noqa: E402


def terms(*names):
    return [{"term": T2[n]["word"], "say": T2[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course-2/{name}.svg", "alt": ALT2[key]}


concepts = [
 {"id": "inner-join", "lesson": "inner-join", "title": "INNER JOIN in full",
  "intro": "<p><strong>INNER JOIN</strong> puts rows from two tables side by side. It keeps only the rows that match in both. Each match makes one <strong>joined row</strong>. A row with no partner is an <strong>unmatched row</strong>, and it is left out with no warning.</p>",
  "terms": terms("INNER JOIN", "Joined row", "Unmatched row"),
  "steps": ["Find the two tables that hold the columns you need.",
            "Write FROM and the first table, then INNER JOIN and the second table.",
            "Write ON, and match the foreign key with the primary key it points to.",
            "In SELECT, write the table name, a dot and the column."],
  "images": [im("sql2-inner-join", "inner"), im("sql2-unmatched", "unmatched")],
  "example": {"title": "orders with names", "intro": "<p>Click <strong>Try it</strong> and press Run. Then add <code>customers.city</code> to SELECT.</p>",
              "code": L("SELECT orders.order_id,", "  customers.last_name", "FROM orders", "INNER JOIN customers", "ON orders.customer_id", "  = customers.customer_id;"),
              "explain": ["60 orders, so 60 rows.", "Jack Rossi is not in the result, because he has no orders."]},
  "mistakes": [
    {"wrong": "FROM orders\nINNER JOIN customers\nWHERE city = 'Seaview';", "why": "There is no ON line, so every order is paired with every customer in Seaview.", "right": "FROM orders\nINNER JOIN customers\nON orders.customer_id\n  = customers.customer_id\nWHERE city = 'Seaview';"},
    {"wrong": "Every customer is in the result", "why": "INNER JOIN leaves out customers with no orders.", "right": "Only customers with orders are in the result."}],
  "remember": REM2[1],
  "practice": [
    task("Easy", "Titles and quantities", "<p>Show the title and quantity for every order line. Join order_items to games.</p>",
         L("-- Titles and quantities"), L("SELECT games.title,", "  order_items.quantity", "FROM order_items", "INNER JOIN games", "ON order_items.game_id", "  = games.game_id;"), ["150 rows, one for each order line."]),
    task("Medium", "Dates and names", "<p>Show the order_date, first_name and last_name for every order.</p>",
         L("-- Dates and names"), L("SELECT orders.order_date,", "  customers.first_name,", "  customers.last_name", "FROM orders", "INNER JOIN customers", "ON orders.customer_id", "  = customers.customer_id;"), ["60 rows, one for each order."]),
    task("Challenge", "Fix the join", "<p>This query stops with an error. Fix it so it shows the order_id and city for every order.</p>",
         L("SELECT orders.order_id,", "  customers.city", "FROM orders", "INNER JOIN games", "ON orders.customer_id", "  = customers.customer_id;"), L("SELECT orders.order_id,", "  customers.city", "FROM orders", "INNER JOIN customers", "ON orders.customer_id", "  = customers.customer_id;"),
         ["The city is in customers, so that is the table to join."], broken=True)]},

 {"id": "table-aliases", "lesson": "table-aliases", "title": "Short table names",
  "intro": "<p>A <strong>table alias</strong> is a short name for a table, such as <code>o</code> for orders. It saves typing and makes a join easier to read. A column name found in both tables is an <strong>ambiguous column</strong>. Put the alias in front of it, so SQL knows which one you mean.</p>",
  "terms": terms("Table alias", "Ambiguous column"),
  "steps": ["Write AS and a short name after each table: <code>FROM orders AS o</code>.",
            "Use the short name in SELECT, ON, WHERE and ORDER BY.",
            "Do not use the full table name in front of a column any more.",
            "If SQL says a column is ambiguous, add the short name in front of it."],
  "images": [im("sql2-table-alias", "alias")],
  "example": {"title": "a join with short names", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take out <code>i.</code> before order_id. It still works, because only order_items has that column.</p>",
              "code": L("SELECT i.order_id, g.title", *end(IG)),
              "explain": ["i means order_items, and g means games.", "game_id is in both tables, so it needs the short name in the ON line."]},
  "mistakes": [
    {"wrong": "SELECT games.title\nFROM games AS g;", "why": "The table is now called g in this query, so games.title is an error.", "right": "SELECT g.title\nFROM games AS g;"},
    {"wrong": "SELECT customer_id\nFROM orders AS o\nINNER JOIN customers AS c\nON o.customer_id\n  = c.customer_id;", "why": "Both tables have a customer_id, so SQL stops and asks which one you mean.", "right": "SELECT c.customer_id\nFROM orders AS o\nINNER JOIN customers AS c\nON o.customer_id\n  = c.customer_id;"}],
  "remember": REM2[2],
  "practice": [
    task("Easy", "Title and genre", "<p>Show the order_id, title and genre for every order line. Use the short names i and g.</p>",
         L("-- Title and genre"), L("SELECT i.order_id, g.title,", "  g.genre", *end(IG)), ["150 rows."]),
    task("Medium", "Emails for orders", "<p>Show the order_id and the customer's email for every order. Use the short names o and c.</p>",
         L("-- Emails for orders"), L("SELECT o.order_id, c.email", *end(OC)), ["60 rows."]),
    task("Challenge", "Which game_id?", "<p>This query stops with an error. Fix it so it shows the game_id and title for every order line.</p>",
         L("SELECT game_id, g.title", *end(IG)), L("SELECT g.game_id, g.title", *end(IG)),
         ["game_id is in both tables, so it is ambiguous.", "i.game_id works too, because the two numbers match."], broken=True)]},

 {"id": "join-where-order-by", "lesson": "join-where-order-by", "title": "JOIN with WHERE and ORDER BY",
  "intro": "<p>The test after ON is the <strong>join condition</strong>: it links the tables. The test after WHERE is a <strong>row filter</strong>: it chooses which joined rows to keep. You can filter and sort by columns from either table.</p>",
  "terms": terms("Join condition", "Row filter"),
  "steps": ["Write the join first: FROM, INNER JOIN and ON.",
            "Add WHERE, with a test on a column from either table.",
            "Add AND if you need a second test.",
            "Finish with ORDER BY, and LIMIT if you want only the first few rows."],
  "images": [im("sql2-on-where", "onwhere")],
  "example": {"title": "the games in order 22", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change 22 to another order from 1 to 60.</p>",
              "code": L("SELECT g.title, g.price", *IG, "WHERE i.order_id = 22", "ORDER BY g.price DESC;"),
              "explain": ["WHERE uses a column from order_items.", "ORDER BY uses a column from games."]},
  "mistakes": [
    {"wrong": "FROM orders AS o\nWHERE c.city = 'Oakport'\nINNER JOIN customers AS c", "why": "WHERE comes before the join is finished. This is an error.", "right": "FROM orders AS o\nINNER JOIN customers AS c\nON o.customer_id\n  = c.customer_id\nWHERE c.city = 'Oakport'"},
    {"wrong": "ON c.city = 'Oakport'", "why": "This does not link the tables. Every order is paired with every Oakport customer.", "right": "ON o.customer_id\n  = c.customer_id\nWHERE c.city = 'Oakport'"}],
  "remember": REM2[3],
  "practice": [
    task("Easy", "Lakeside orders", "<p>Show the order_id and order_date for every order from Lakeside.</p>",
         L("-- Lakeside orders"), L("SELECT o.order_id,", "  o.order_date", *OC, "WHERE c.city = 'Lakeside';"), ["3 rows."]),
    task("Medium", "Phone games, by title", "<p>Show the title and quantity for every order line that is for a Phone game. Sort by title.</p>",
         L("-- Phone games, by title"), L("SELECT g.title, i.quantity", *IG, "WHERE g.platform = 'Phone'", "ORDER BY g.title;"), ["49 rows.", "The platform is in games."]),
    task("Challenge", "Move a line", "<p>This query stops with an error. Fix it so it shows the Hughes orders, newest first.</p>",
         L("SELECT o.order_date,", "  c.first_name", *OC, "ORDER BY o.order_date DESC", "WHERE c.last_name", "  = 'Hughes';"), L("SELECT o.order_date,", "  c.first_name", *OC, "WHERE c.last_name", "  = 'Hughes'", "ORDER BY o.order_date DESC;"),
         ["WHERE goes before ORDER BY.", "Three customers have the last name Hughes: Iris, Omar and Ben."], broken=True)]},

 {"id": "the-forgotten-on", "lesson": "the-forgotten-on", "title": "The forgotten ON",
  "intro": "<p>With no ON line, every row in one table is paired with every row in the other. This is a <strong>cross join</strong>, and it can make a huge result. An ON line with the <strong>wrong key</strong> is a problem too, because the matches mean nothing. SQLite gives no error for either mistake, so do a <strong>row check</strong>.</p>",
  "terms": terms("Cross join", "Wrong key", "Row check"),
  "steps": ["Ask what one row of the result should be, such as one order.",
            "Find out how many of those there are.",
            "Count the joined rows with <code>COUNT(*)</code>.",
            "Far too many rows? Look for a missing ON. Any other wrong number? Check the two columns in the ON line."],
  "images": [im("sql2-cross-join", "cross")],
  "example": {"title": "a row check", "intro": "<p>Click <strong>Try it</strong> and press Run. Then take out the ON line (put a semicolon after <code>g</code>) and run it again.</p>",
              "code": L("SELECT COUNT(*)", *end(IG)),
              "explain": ["150 order lines, so 150 joined rows. The join is good.", "With no ON line you get 6,000, which is 150 x 40."]},
  "mistakes": [
    {"wrong": "FROM orders AS o\nINNER JOIN customers AS c;", "why": "No ON line, so you get 60 x 25 = 1,500 rows.", "right": "FROM orders AS o\nINNER JOIN customers AS c\nON o.customer_id\n  = c.customer_id;"},
    {"wrong": "ON o.order_id\n  = c.customer_id", "why": "This matches order 1 with customer 1, and order 2 with customer 2. Those customers did not place those orders.", "right": "ON o.customer_id\n  = c.customer_id"}],
  "remember": REM2[4],
  "practice": [
    task("Easy", "Count the orders", "<p>This query should give 60, but it gives 1,500. Add the missing line.</p>",
         L("SELECT COUNT(*)", "FROM orders AS o", "INNER JOIN customers AS c;"), L("SELECT COUNT(*)", *end(OC)), ["ON o.customer_id = c.customer_id links each order to its own customer."]),
    task("Medium", "Who placed order 1?", "<p>This query says Quinn placed order 1. That is wrong. Fix the ON line.</p>",
         L("SELECT o.order_id,", "  c.first_name", "FROM orders AS o", "INNER JOIN customers AS c", "ON o.order_id", "  = c.customer_id", "WHERE o.order_id = 1;"), L("SELECT o.order_id,", "  c.first_name", *OC, "WHERE o.order_id = 1;"),
         ["Match the two customer_id columns.", "Vera placed order 1."]),
    task("Challenge", "Dates for order lines", "<p>Show the item_id and the order_date for every order line. Join orders to order_items. How many rows should there be?</p>",
         L("-- Dates for order lines"), L("SELECT i.item_id,", "  o.order_date", "FROM orders AS o", "INNER JOIN order_items AS i", "ON o.order_id = i.order_id;"), ["150 rows, one for each order line.", "order_id is the primary key of orders and a foreign key in order_items."])]},

 {"id": "join-group-by", "lesson": "join-group-by", "title": "JOIN with GROUP BY", "db": "shop-large",
  "intro": "<p>Join two tables first, then group the joined rows. Each group is a <strong>joined group</strong>. Always <strong>group by the key</strong> as well as the name. If you group people by name alone, you can fall into the <strong>same-name trap</strong>: different people counted as one. This part uses the big data set.</p>",
  "terms": terms("Joined group", "Group by the key", "Same-name trap"),
  "steps": ["Write the join: FROM, INNER JOIN and ON.",
            "Add WHERE if you want only some of the rows.",
            "Write GROUP BY with the primary key, then the name or title.",
            "Add HAVING, ORDER BY and LIMIT if you need them."],
  "images": [im("sql2-join-group", "group"), im("sql2-same-name", "samename")],
  "example": {"title": "the 5 best-selling games", "intro": "<p>Click <strong>Try it</strong> and press Run. Then add <code>WHERE g.platform = 'Phone'</code> after the ON line.</p>",
              "code": L("SELECT g.title,", "  SUM(i.quantity) AS sold", *IG, "GROUP BY g.game_id, g.title", "ORDER BY sold DESC", "LIMIT 5;"),
              "explain": ["The quantity comes from order_items, and the title comes from games.", "Silver Run is first, with 403 copies."]},
  "mistakes": [
    {"wrong": "GROUP BY c.first_name,\n  c.last_name", "why": "35 customers are called Omar Lopez. This puts their orders in one group.", "right": "GROUP BY c.customer_id,\n  c.first_name,\n  c.last_name"},
    {"wrong": "A customer with no orders shows as 0", "why": "INNER JOIN leaves that customer out, so there is no row at all.", "right": "The customer is missing from the result."}],
  "remember": REM2[5],
  "practice": [
    task("Easy", "Order lines by genre", "<p>Show each genre and how many order lines it has.</p>",
         L("-- Order lines by genre"), L("SELECT g.genre, COUNT(*)", *IG, "GROUP BY g.genre;"), ["7 rows.", "Racing has the most: 42,169."]),
    task("Medium", "Cities in 2026", "<p>Show each city and its number of orders in 2026, biggest first.</p>",
         L("-- Cities in 2026"), L("SELECT c.city,", "  COUNT(*) AS total", *OC, "WHERE o.order_date", "  LIKE '2026%'", "GROUP BY c.city", "ORDER BY total DESC;"), ["9 rows: 8 cities, and one row for customers with no city.", "2026 is a part year, because the orders stop in November."]),
    task("Challenge", "Swap two lines", "<p>This query stops with an error. Fix it so it shows the games with 380 or more copies sold.</p>",
         L("SELECT g.title,", "  SUM(i.quantity) AS sold", *IG, "HAVING SUM(i.quantity) >= 380", "GROUP BY g.game_id, g.title;"), L("SELECT g.title,", "  SUM(i.quantity) AS sold", *IG, "GROUP BY g.game_id, g.title", "HAVING SUM(i.quantity) >= 380;"),
         ["HAVING goes after GROUP BY.", "4 games."], broken=True)]},
]

notes = {"title": "Section 2 notes: Joining Two Tables",
         "summary": "Step-by-step notes for Section 2: INNER JOIN, short table names, WHERE and ORDER BY after a join, the forgotten ON, and JOIN with GROUP BY, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# How many rows each practice solution finds, as the text says: (concept, task title) -> rows
ROWS = {("inner-join", "Titles and quantities"): 150, ("inner-join", "Dates and names"): 60, ("table-aliases", "Title and genre"): 150, ("table-aliases", "Emails for orders"): 60,
        ("join-where-order-by", "Lakeside orders"): 3, ("join-where-order-by", "Phone games, by title"): 49, ("the-forgotten-on", "Dates for order lines"): 150,
        ("join-group-by", "Order lines by genre"): 7, ("join-group-by", "Cities in 2026"): 9, ("join-group-by", "Swap two lines"): 4}
CHECKS = [("shop-small", "SELECT COUNT(*) FROM customers WHERE last_name = 'Hughes' AND customer_id IN (SELECT customer_id FROM orders)", 3),
          ("shop-large", "SELECT COUNT(*) FROM order_items i JOIN games g ON i.game_id = g.game_id WHERE g.genre = 'Racing'", 42169)]
DBS = {"shop-small": small_db(), "shop-large": big_db()}


def runs(db, lines):
    """The rows the code finds, or None if it stops with an error"""
    try:
        return DBS[db].execute("\n".join(lines)).fetchall()
    except sqlite3.Error:
        return None


if __name__ == "__main__":
    bad = 0
    for c in concepts:
        db = c.get("db", "shop-small")
        for t in c["practice"]:
            got, start = runs(db, t["solution"]), runs(db, t["starter"])
            if got is None:
                bad += 1; print("SOLUTION FAILS", c["id"], t["title"])
            if (c["id"], t["title"]) in ROWS and len(got or []) != ROWS[(c["id"], t["title"])]:
                bad += 1; print("ROWS", c["id"], t["title"], len(got or []))
            if t.pop("_broken", False) and start is not None:
                bad += 1; print("BROKEN STARTER RUNS", c["id"], t["title"])
            if start and start == got:
                bad += 1; print("STARTER IS ALREADY RIGHT", c["id"], t["title"])
        if not runs(db, c["example"]["code"]):
            bad += 1; print("EXAMPLE FAILS", c["id"])
        for line in sum([c["example"]["code"]] + [t["starter"] + t["solution"] for t in c["practice"]], []) + "\n".join(m["wrong"] + "\n" + m["right"] for m in c["mistakes"] if "\n" in m["wrong"]).split("\n"):
            if len(line) > MAX:
                print("LONG", c["id"], repr(line))
    for db, q, n in CHECKS:
        got = DBS[db].execute(q).fetchone()[0]
        if got != n:
            bad += 1; print("FACT", q, "is", got, "not", n)
    if bad:
        sys.exit(1)
    json.dump(notes, open(SC2 / "notes-2.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "notes-2.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(c["practice"]) for c in concepts))
