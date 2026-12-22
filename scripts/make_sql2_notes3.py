"""Builds content/sql-course-2/notes-3.json (SQL Intermediate Section 3 notes; key word cards, alt text and Remember points come from
make_sql2_section3.py). Run: python3 scripts/make_sql2_notes3.py
Same pattern as make_sql2_notes2.py. Every concept uses the small shop file. The script runs every query before writing the JSON:
examples and solutions must run, and starters marked "broken" must stop with an error. Starters that are not marked "broken" run, but give
a wrong answer. The numbers in the text are in ROWS and CHECKS."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql2_section3 import T3, ALT3, REM3, SC2, MAX, L, IG, IGJ, OIJ, CO, O3, C4, LJ, GL, MONEY, end, small_db, big_db   # noqa: E402
from make_sql_notes4 import task   # noqa: E402


def terms(*names):
    return [{"term": T3[n]["word"], "say": T3[n]["say"]} for n in names]


def im(name, key):
    return {"src": f"sql-course-2/{name}.svg", "alt": ALT3[key]}


concepts = [
 {"id": "joining-three-tables", "lesson": "joining-three-tables", "title": "Joining three tables",
  "intro": "<p>Sometimes the facts you need are in two tables that have no column in common. A <strong>middle table</strong> links them. In the shop, order_items links orders to games. Joining one table after another is called a <strong>join chain</strong>.</p>",
  "terms": terms("Join chain", "Middle table"),
  "steps": ["Find the two tables that hold the facts you need.",
            "Find the middle table that has a key for each of them.",
            "Join the first table to the middle table, run it and check the number of rows.",
            "Add the next INNER JOIN with its own ON line."],
  "images": [im("sql2-join-chain", "chain")],
  "example": {"title": "the dates of each sale", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change Frost Dash to another title.</p>",
              "code": L("SELECT o.order_date,", "  i.quantity", *O3, "WHERE g.title = 'Frost Dash';"),
              "explain": ["The date comes from orders and the title comes from games.", "order_items links the two tables, and gives the quantity."]},
  "mistakes": [
    {"wrong": "FROM orders AS o\nINNER JOIN games AS g\nON o.order_id = g.game_id", "why": "This matches order numbers with game numbers, which means nothing. The middle table is missing.", "right": "FROM orders AS o\nINNER JOIN order_items AS i\nON o.order_id = i.order_id\nINNER JOIN games AS g\nON i.game_id = g.game_id"},
    {"wrong": "One ON line for three tables", "why": "Each join needs its own ON. A missing one pairs every row with every row.", "right": "Two joins and two ON lines."}],
  "remember": REM3[1],
  "practice": [
    task("Easy", "What was in order 33?", "<p>Show the order_date, title and quantity for order 33.</p>",
         L("-- Order 33"), L("SELECT o.order_date, g.title,", "  i.quantity", *O3, "WHERE o.order_id = 33;"), ["6 rows, one for each order line."]),
    task("Medium", "Puzzle games in 2026", "<p>Show the order_date and title for every Puzzle game sold in 2026, oldest first.</p>",
         L("-- Puzzle games in 2026"), L("SELECT o.order_date, g.title", *O3, "WHERE g.genre = 'Puzzle'", "AND o.order_date", "  >= '2026-01-01'", "ORDER BY o.order_date;"), ["16 rows.", "The genre is in games, and the date is in orders."]),
    task("Challenge", "Mend the chain", "<p>This query stops with an error. Add the missing table, so that it shows the order_id and platform for every order line.</p>",
         L("SELECT o.order_id, g.platform", "FROM orders AS o", *end(IGJ)), L("SELECT o.order_id, g.platform", *end(O3)),
         ["order_items is missing. It links orders to games."], broken=True)]},

 {"id": "money-taken-in", "lesson": "money-taken-in", "title": "Money taken in",
  "intro": "<p>The price is in games and the number of copies is in order_items. Join them, and multiply to get the <strong>line total</strong>. Add up all the line totals to get the <strong>money taken in</strong>. The shop only stores <strong>today's price</strong>, so the answer may not be exactly what customers paid.</p>",
  "terms": terms("Line total", "Money taken in", "Today's price"),
  "steps": ["Join order_items to games.",
            "Multiply for each line: <code>g.price * i.quantity</code>.",
            "Put SUM around it to add up the lines.",
            "Put <code>ROUND( , 2)</code> around the outside for 2 decimal places."],
  "images": [im("sql2-money", "money")],
  "example": {"title": "money by platform", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change platform to genre in both places.</p>",
              "code": L("SELECT g.platform,", *MONEY, *IG, "GROUP BY g.platform", "ORDER BY money DESC;"),
              "explain": ["Handheld games made the most: 2431.19.", "SUM works out one total for each platform."]},
  "mistakes": [
    {"wrong": "SUM(g.price)", "why": "This counts one copy for each order line, even if 3 copies were bought.", "right": "SUM(g.price * i.quantity)"},
    {"wrong": "SUM(g.price)\n  * SUM(i.quantity)", "why": "This multiplies two big totals, so the answer is far too large. Multiply each line first.", "right": "SUM(g.price * i.quantity)"}],
  "remember": REM3[2],
  "practice": [
    task("Easy", "Line totals for order 17", "<p>Show the title and the line total for each game in order 17. Call the line total <code>line_total</code>.</p>",
         L("-- Order 17"), L("SELECT g.title,", "  g.price * i.quantity", "    AS line_total", *IG, "WHERE i.order_id = 17;"), ["The line totals add up to 308.9."]),
    task("Medium", "Money from Puzzle games", "<p>How much money have Puzzle games taken in? Show one number, with 2 decimal places.</p>",
         L("-- Puzzle money"), L("SELECT ROUND(", "  SUM(g.price * i.quantity),", "  2) AS money", *IG, "WHERE g.genre = 'Puzzle';"), ["788.54"]),
    task("Challenge", "Money in each year", "<p>Show each year and the money taken in. You need three tables, and <code>strftime('%Y', o.order_date)</code> gives the year.</p>",
         L("-- Money in each year"), L("SELECT strftime('%Y',", "    o.order_date) AS year,", *MONEY, *O3, "GROUP BY year;"), ["2 rows: 2025 and 2026.", "2026 is a part year, because the orders stop in November."])]},

 {"id": "joining-four-tables", "lesson": "joining-four-tables", "title": "Joining four tables",
  "intro": "<p>To get from a customer to a game, follow the keys through all four tables. This is the <strong>join path</strong>. After the join there is one row for each order line, so an order with several games is there several times. Counting those rows as orders is <strong>double counting</strong>.</p>",
  "terms": terms("Join path", "Double counting"),
  "steps": ["Write the path first: customers, orders, order_items, games.",
            "Write FROM and the first table, then one join for each of the others.",
            "In each ON line, use the key that the two tables share.",
            "To count orders, use <code>COUNT(DISTINCT o.order_id)</code>."],
  "images": [im("sql2-join-path", "path"), im("sql2-double-count", "double")],
  "example": {"title": "games bought in Seaview", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change Seaview to Hillcrest.</p>",
              "code": L("SELECT c.first_name, g.title", *C4, "WHERE c.city = 'Seaview'", "ORDER BY g.title;"),
              "explain": ["21 rows, one for each order line.", "The city is in customers, and the title is in games."]},
  "mistakes": [
    {"wrong": "COUNT(*) AS orders", "why": "After joining order_items, this counts order lines, not orders.", "right": "COUNT(DISTINCT o.order_id)\n  AS orders"},
    {"wrong": "ON c.customer_id\n  = i.order_id", "why": "This matches a customer number with an order number. Follow the path one table at a time.", "right": "ON c.customer_id\n  = o.customer_id"}],
  "remember": REM3[3],
  "practice": [
    task("Easy", "Rosa's games", "<p>Show the title of every game bought by the customer called Rosa.</p>",
         L("-- Rosa's games"), L("SELECT g.title", *C4, "WHERE c.first_name = 'Rosa';"), ["10 rows."]),
    task("Medium", "Copies for each city", "<p>Show each city and the number of copies bought there, biggest first. You need only three tables.</p>",
         L("-- Copies for each city"), L("SELECT c.city,", "  SUM(i.quantity) AS copies", *CO, *OIJ, "GROUP BY c.city", "ORDER BY copies DESC;"), ["7 rows: 6 cities, and one row for customers with no city.", "Oakport is first, with 72 copies."]),
    task("Challenge", "Count the orders", "<p>This query should show how many orders Sam placed, but it says 11. Fix it.</p>",
         L("SELECT COUNT(*)", *CO, *OIJ, "WHERE c.first_name = 'Sam';"), L("SELECT COUNT(", "  DISTINCT o.order_id)", *CO, *OIJ, "WHERE c.first_name = 'Sam';"), ["Sam has 4 orders, with 11 order lines."])]},

 {"id": "left-join", "lesson": "left-join", "title": "LEFT JOIN",
  "intro": "<p><strong>LEFT JOIN</strong> keeps every row from the <strong>left table</strong>, which is the one named first. If a row has no match, the columns from the right table are <strong>filled with NULL</strong>. Use it when you want a full list, such as every customer.</p>",
  "terms": terms("LEFT JOIN", "Left table", "Filled with NULL"),
  "steps": ["Ask which list you want all of, such as every customer.",
            "Put that table first, in the FROM line.",
            "Write LEFT JOIN and the other table.",
            "Write ON as usual. Look for NULL in the result: those rows had no match."],
  "images": [im("sql2-left-join", "left")],
  "example": {"title": "every customer and their orders", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change LEFT to INNER and look for Jack.</p>",
              "code": L("SELECT c.first_name,", "  o.order_date", *LJ, "ORDER BY o.order_date;"),
              "explain": ["Jack is first, because SQLite puts NULL before every date.", "61 rows: 60 orders, and one row for Jack."]},
  "mistakes": [
    {"wrong": "FROM orders AS o\nLEFT JOIN customers AS c", "why": "This keeps every order, not every customer, so Jack is missing.", "right": "FROM customers AS c\nLEFT JOIN orders AS o"},
    {"wrong": "LEFT JOIN orders AS o;", "why": "LEFT JOIN needs ON too. Without it, every customer is paired with every order.", "right": "LEFT JOIN orders AS o\nON c.customer_id\n  = o.customer_id;"}],
  "remember": REM3[4],
  "practice": [
    task("Easy", "Every game and its copies", "<p>Show the title and quantity for every game, even if it was never sold.</p>",
         L("-- Every game"), L("SELECT g.title, i.quantity", *end(GL)), ["151 rows.", "Lava Builder has NULL for its quantity."]),
    task("Medium", "Two cities", "<p>Show the first_name and order_date for every customer from Brookfield or Lakeside. Keep customers with no orders.</p>",
         L("-- Two cities"), L("SELECT c.first_name,", "  o.order_date", *LJ, "WHERE c.city IN", "  ('Brookfield', 'Lakeside');"), ["4 rows. Jack is from Brookfield, and he has NULL for the order_date.", "The WHERE test is on the left table, so it is safe."]),
    task("Challenge", "Turn it round", "<p>This query leaves out the game that was never sold. Fix it, so that it shows the title and order_id for every game.</p>",
         L("SELECT g.title, i.order_id", "FROM order_items AS i", "LEFT JOIN games AS g", "ON g.game_id = i.game_id;"), L("SELECT g.title, i.order_id", *end(GL)), ["Put games first, because you want all of the games.", "151 rows."])]},

 {"id": "rows-with-no-match", "lesson": "rows-with-no-match", "title": "Rows with no match",
  "intro": "<p>LEFT JOIN puts NULL where there is no match. The <strong>no-match test</strong> keeps only those rows. It makes a <strong>never list</strong>, such as customers who have never ordered. Test the right table's primary key, because a real row always has one.</p>",
  "terms": terms("No-match test", "Never list"),
  "steps": ["Start with the full list, such as games.",
            "LEFT JOIN the table of things that happened, such as order_items.",
            "Add WHERE with the right table's key and IS NULL.",
            "Need another test on the right table? Put it in ON, after AND."],
  "images": [im("sql2-no-match", "nomatch")],
  "example": {"title": "games with no sales", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change IS NULL to IS NOT NULL.</p>",
              "code": L("SELECT g.title, g.stock", *GL, "WHERE i.item_id IS NULL;"),
              "explain": ["Only Lava Builder has no order lines.", "IS NOT NULL gives the 150 order lines, which is the same as an INNER JOIN."]},
  "mistakes": [
    {"wrong": "WHERE o.order_id = NULL", "why": "Nothing is ever equal to NULL, so this finds no rows. There is no error.", "right": "WHERE o.order_id IS NULL"},
    {"wrong": "LEFT JOIN orders AS o\nON c.customer_id\n  = o.customer_id\nWHERE o.order_date\n  >= '2026-01-01'", "why": "Customers with no match have a NULL date, so WHERE removes them.", "right": "LEFT JOIN orders AS o\nON c.customer_id\n  = o.customer_id\nAND o.order_date\n  >= '2026-01-01'"}],
  "remember": REM3[5],
  "practice": [
    task("Easy", "No orders yet", "<p>Show the first_name, last_name and city of every customer with no orders.</p>",
         L("-- No orders yet"), L("SELECT c.first_name,", "  c.last_name, c.city", *LJ, "WHERE o.order_id IS NULL;"), ["1 row: Jack Rossi, from Brookfield."]),
    task("Medium", "Fix the test", "<p>This query should find the game that was never sold, but it shows no rows. Fix it.</p>",
         L("SELECT g.title", *GL, "WHERE i.item_id = NULL;"), L("SELECT g.title", *GL, "WHERE i.item_id IS NULL;"), ["Write IS NULL, not = NULL."]),
    task("Challenge", "No 3-copy sales", "<p>Which Racing games have never sold 3 copies on one order line? Show the title. Put the quantity test in ON.</p>",
         L("-- No 3-copy sales"), L("SELECT g.title", *GL, "AND i.quantity = 3", "WHERE g.genre = 'Racing'", "AND i.item_id IS NULL;"), ["The ON line matches only the lines with 3 copies.", "IS NULL then keeps the games with no such line."])]},

 {"id": "count-after-left-join", "lesson": "count-after-left-join", "title": "Counting after a LEFT JOIN",
  "intro": "<p>After a LEFT JOIN, a customer with no orders still has one row. COUNT(*) counts that row, so it gives a <strong>false 1</strong>. Count a column from the right table instead. COUNT skips NULL, so you get a <strong>true zero</strong>.</p>",
  "terms": terms("False 1", "True zero"),
  "steps": ["Write the LEFT JOIN, with the full list first.",
            "Write GROUP BY with the left table's key and the name.",
            "In SELECT, count the right table's key, such as <code>COUNT(o.order_id)</code>.",
            "Check that something you know has no match shows 0."],
  "images": [im("sql2-true-zero", "zero")],
  "example": {"title": "order lines for each Console game", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change i.item_id to * and look at Lava Builder.</p>",
              "code": L("SELECT g.title,", "  COUNT(i.item_id) AS lines", *GL, "WHERE g.platform = 'Console'", "GROUP BY g.game_id, g.title", "ORDER BY lines;"),
              "explain": ["Lava Builder has 0 order lines.", "With COUNT(*) it would show 1."]},
  "mistakes": [
    {"wrong": "COUNT(*)", "why": "This counts the row filled with NULL, so no orders shows as 1.", "right": "COUNT(o.order_id)"},
    {"wrong": "COUNT(c.customer_id)", "why": "This column is from the left table, so it is never NULL. It gives a false 1 too.", "right": "COUNT(o.order_id)"}],
  "remember": REM3[6],
  "practice": [
    task("Easy", "Fix the count", "<p>This query says Jack has 1 order. Fix it, so that it says 0.</p>",
         L("SELECT c.first_name, COUNT(*)", *LJ, "WHERE c.first_name = 'Jack'", "GROUP BY c.customer_id,", "  c.first_name;"), L("SELECT c.first_name,", "  COUNT(o.order_id)", *LJ, "WHERE c.first_name = 'Jack'", "GROUP BY c.customer_id,", "  c.first_name;"), ["COUNT(o.order_id) skips the NULL."]),
    task("Medium", "Orders from each city", "<p>Show every city and its number of orders, fewest first. Keep cities with no orders.</p>",
         L("-- Orders from each city"), L("SELECT c.city,", "  COUNT(o.order_id) AS total", *LJ, "GROUP BY c.city", "ORDER BY total;"), ["8 rows: 7 cities, and one row for customers with no city.", "Brookfield has 0. Jack is its only customer."]),
    task("Challenge", "Copies of each Strategy game", "<p>Show the title, the number of order lines and the number of copies sold for every Strategy game.</p>",
         L("-- Strategy games"), L("SELECT g.title,", "  COUNT(i.item_id) AS lines,", "  SUM(i.quantity) AS copies", *GL, "WHERE g.genre = 'Strategy'", "GROUP BY g.game_id, g.title;"), ["7 rows.", "Lava Builder shows 0 lines and NULL copies, because SUM has nothing to add up."])]},
]

notes = {"title": "Section 3 notes: Joining More Tables",
         "summary": "Step-by-step notes for Section 3: joining three and four tables, money taken in, LEFT JOIN, finding rows with no match, and counting after a LEFT JOIN, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

# How many rows each practice solution finds, as the text says: (concept, task title) -> rows
ROWS = {("joining-three-tables", "What was in order 33?"): 6, ("joining-three-tables", "Puzzle games in 2026"): 16, ("joining-three-tables", "Mend the chain"): 150,
        ("money-taken-in", "Money in each year"): 2, ("joining-four-tables", "Rosa's games"): 10, ("joining-four-tables", "Copies for each city"): 7,
        ("left-join", "Every game and its copies"): 151, ("left-join", "Two cities"): 4, ("left-join", "Turn it round"): 151, ("rows-with-no-match", "No orders yet"): 1, ("rows-with-no-match", "Fix the test"): 1,
        ("count-after-left-join", "Orders from each city"): 8, ("count-after-left-join", "Copies of each Strategy game"): 7}
_S = {k: " " + " ".join(v) + " " for k, v in {"IG": IG, "O3": O3, "C4": C4, "LJ": LJ, "GL": GL}.items()}
CHECKS = [("shop-small", "SELECT ROUND(SUM(g.price * i.quantity), 2)" + _S["IG"] + "WHERE i.order_id = 17", 308.9), ("shop-small", "SELECT ROUND(SUM(g.price * i.quantity), 2)" + _S["IG"] + "WHERE g.genre = 'Puzzle'", 788.54),
          ("shop-small", "SELECT ROUND(SUM(g.price * i.quantity), 2)" + _S["IG"] + "GROUP BY g.platform ORDER BY 1 DESC", 2431.19), ("shop-small", "SELECT COUNT(*)" + _S["C4"] + "WHERE c.city = 'Seaview'", 21),
          ("shop-small", "SELECT SUM(i.quantity)" + _S["C4"] + "WHERE c.city = 'Oakport'", 72), ("shop-small", "SELECT COUNT(DISTINCT o.order_id)" + _S["C4"] + "WHERE c.first_name = 'Sam'", 4), ("shop-small", "SELECT COUNT(*)" + _S["C4"] + "WHERE c.first_name = 'Sam'", 11),
          ("shop-small", "SELECT COUNT(*) FROM customers WHERE first_name IN ('Sam', 'Rosa')", 2), ("shop-small", "SELECT c.first_name" + _S["LJ"] + "ORDER BY o.order_date", "Jack"),
          ("shop-small", "SELECT COUNT(*) FROM customers WHERE city = 'Brookfield'", 1),
          ("shop-small", "SELECT COUNT(i.item_id)" + _S["GL"] + "WHERE g.platform = 'Console' GROUP BY g.game_id ORDER BY 1", 0)]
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
    json.dump(notes, open(SC2 / "notes-3.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "notes-3.json", "a").write("\n")
    print("concepts", len(concepts), "tasks", sum(len(c["practice"]) for c in concepts))
