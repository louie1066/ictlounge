"""Builds content/sql-course-2/section-3.json (SQL Intermediate, Section 3 Joining More Tables). Run: python3 scripts/make_sql2_section3.py
Same pattern as make_sql2_section2.py. Lessons 1 to 6 use the small shop file (section 3 in course.json has "db": "shop-small"), because
only that one has a game never sold; lesson 7 sets "db": "shop-large" (read only). Diagrams: scripts/make_sql2_diagrams.py (section_3).
Notes: scripts/make_sql2_notes3.py reuses T3, ALT3, REM3 and the join lines O3, C4, LJ and GL.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3) on the file its lesson
uses, that every example runs, and that the numbers in the text are still true (FACTS_SMALL and FACTS_LARGE)."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import MAX, L, same, uses, rows, RUNS   # noqa: E402
from make_sql_section2 import cols   # noqa: E402
from make_sql2_section1 import SC2, img   # noqa: E402
from make_sql2_section2 import IG, DBNOTE, JN, GB, end, small_db   # noqa: E402
import make_sql_section3 as s3   # noqa: E402

big_db = s3.big_db

# The joins used all through the section
IGJ = L("INNER JOIN games AS g", "ON i.game_id = g.game_id")
OIJ = L("INNER JOIN order_items AS i", "ON o.order_id = i.order_id")
CO = L("FROM customers AS c", "INNER JOIN orders AS o", "ON c.customer_id", "  = o.customer_id")
O3 = L("FROM orders AS o", *OIJ, *IGJ)          # three tables: orders, order_items, games
C4 = L(*CO, *OIJ, *IGJ)                         # four tables: customers, orders, order_items, games
LJ = L("FROM customers AS c", "LEFT JOIN orders AS o", "ON c.customer_id", "  = o.customer_id")
GL = L("FROM games AS g", "LEFT JOIN order_items AS i", "ON g.game_id = i.game_id")
MONEY = L("  ROUND(SUM(g.price", "    * i.quantity), 2) AS money")

ALT3 = {
    "chain": "A chain of three tables. Order 7 in the orders table has the date 2025-03-10. Order_items has two lines for order 7, for games 37 and 4. The games table turns those numbers into titles. The first join matches order_id and the second join matches game_id.",
    "money": "Money taken in for order 7. Lava Pilots costs 39.99 and 3 copies were bought, so the line total is 119.97. Garden Club costs 49.99 and 2 copies were bought, so the line total is 99.98. SUM adds the line totals, and the money taken in is 219.95.",
    "path": "The join path from a customer to a game. Customers joins to orders on customer_id. Orders joins to order_items on order_id. Order_items joins to games on game_id. Four tables need three joins.",
    "double": "Double counting. Owen Khan has 3 orders: order 14 with 4 lines, order 24 with 4 lines and order 33 with 6 lines. After the join there are 14 rows. COUNT(*) gives 14, which is wrong for orders. COUNT(DISTINCT o.order_id) gives 3, which is right.",
    "left": "INNER JOIN and LEFT JOIN side by side. Vera Ito has orders 1 and 58, and Jack Rossi has no orders. INNER JOIN shows two rows, both for Vera. LEFT JOIN shows the same two rows and one more: Jack, with NULL for the order_id.",
    "nomatch": "Finding rows with no match in two steps. Step 1: games LEFT JOIN order_items keeps every game, so Lava Builder has NULL for its item_id. Step 2: WHERE i.item_id IS NULL keeps only that row. The answer is Lava Builder, the game never sold.",
    "zero": "Counting after a LEFT JOIN. Jack Rossi has one row, and its order_id is NULL. COUNT(*) counts the row and gives 1, which is a false 1. COUNT(o.order_id) skips the NULL and gives 0, which is a true zero. Vera Ito has two orders, and both ways of counting give 2.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
T3 = {
    "Join chain": {"word": "Join chain", "say": "Joining tables one after another, each with its own ON.", "eg": "orders → order_items → games", "mark": "→ order_items →"},
    "Middle table": {"word": "Middle table", "say": "A table that links two others.", "eg": "order_items links orders and games", "mark": "order_items"},
    "Line total": {"word": "Line total", "say": "The price of a game times the number of copies.", "eg": "39.99 * 3 = 119.97", "mark": "119.97"},
    "Money taken in": {"word": "Money taken in", "say": "All the line totals added up.", "eg": "SUM(g.price * i.quantity)", "mark": "SUM"},
    "Today's price": {"word": "Today's price", "say": "The price in the games table now. It may not be the price paid.", "eg": "g.price", "mark": "g.price"},
    "Join path": {"word": "Join path", "say": "The tables you go through to get from one fact to another.", "eg": "customers → orders → order_items → games", "mark": "→ orders → order_items →"},
    "Double counting": {"word": "Double counting", "say": "Counting one thing more than once because a join repeats it.", "eg": "Owen Khan: 14 rows, 3 orders", "mark": "14 rows"},
    "LEFT JOIN": {"word": "LEFT JOIN", "say": "Keeps every row from the left table, even with no match.", "eg": "customers LEFT JOIN orders", "mark": "LEFT JOIN"},
    "Left table": {"word": "Left table", "say": "The table named before LEFT JOIN.", "eg": "FROM customers", "mark": "customers"},
    "Filled with NULL": {"word": "Filled with NULL", "say": "With no match, the right table's columns are empty.", "eg": "Jack Rossi, NULL", "mark": "NULL"},
    "No-match test": {"word": "No-match test", "say": "Keeps only the rows with no partner.", "eg": "WHERE o.order_id IS NULL", "mark": "IS NULL"},
    "Never list": {"word": "Never list", "say": "A list of things that never happened.", "eg": "games never sold: Lava Builder", "mark": "never sold"},
    "False 1": {"word": "False 1", "say": "COUNT(*) gives 1 when the real answer is 0.", "eg": "Jack Rossi: COUNT(*) is 1", "mark": "COUNT(*) is 1"},
    "True zero": {"word": "True zero", "say": "COUNT of a right table column gives 0 when there is no match.", "eg": "COUNT(o.order_id) is 0", "mark": "0"},
}

# Remember boxes, as approved by Mark (22 Dec 2026).
REM3 = {
    1: ["Each new table needs its own INNER JOIN and its own ON.",
        "Three tables need two joins.",
        "order_items links orders to games."],
    2: ["Line total = price * quantity.",
        "Use SUM to add up the line totals, and ROUND to tidy the answer.",
        "The shop only stores today's prices, so the total is at today's prices."],
    3: ["Four tables need three joins.",
        "Follow the keys from one table to the next.",
        "An order with 3 games gives 3 rows, so use <code>COUNT(DISTINCT o.order_id)</code> to count orders."],
    4: ["LEFT JOIN keeps every row from the left table.",
        "If there is no match, the right table's columns are NULL.",
        "The order of the tables matters: put the one you want to keep first."],
    5: ["LEFT JOIN, then WHERE the right table's key IS NULL, finds rows with no match.",
        "Write IS NULL, not = NULL.",
        "A WHERE test such as <code>o.order_date &gt;= '2026-01-01'</code> removes the rows with no match."],
    6: ["COUNT(*) counts rows, so a customer with no orders shows as 1.",
        "<code>COUNT(o.order_id)</code> skips NULL, so the same customer shows as 0.",
        "Count a column from the right table, and choose its key."],
    7: ["INNER JOIN keeps matches only. LEFT JOIN keeps every row from the left table.",
        "Every join needs its own ON.",
        "Check the number of rows before you trust a total."],
}

# Numbers the text states, checked by --test: (query, number)
_O3, _C4, _LJ, _GL, _IG = (" " + " ".join(x) + " " for x in (O3, C4, LJ, GL, IG))
_M = "SELECT ROUND(SUM(g.price * i.quantity), 2)"
FACTS_SMALL = [
    ("SELECT COUNT(*)" + _O3, 150), ("SELECT COUNT(*)" + _C4, 150), ("SELECT COUNT(*)" + _O3 + "WHERE o.order_id = 7", 2), ("SELECT order_date FROM orders WHERE order_id = 7", "2025-03-10"),
    ("SELECT GROUP_CONCAT(game_id) FROM order_items WHERE order_id = 7", "37,4"),
    ("SELECT COUNT(*)" + _O3 + "WHERE o.order_date LIKE '2026-11%'", 6), ("SELECT COUNT(*) FROM orders WHERE order_date LIKE '2026-11%'", 4),
    ("SELECT COUNT(*) FROM customers c JOIN orders o ON c.customer_id = o.customer_id JOIN order_items i ON o.order_id = i.order_id WHERE c.city = 'Lakeside'", 14),
    ("SELECT price FROM games WHERE title = 'Lava Pilots'", 39.99), ("SELECT price FROM games WHERE title = 'Garden Club'", 49.99),
    (_M + _IG + "WHERE i.order_id = 7", 219.95), (_M + _IG, 6161.59), ("SELECT ROUND(SUM(g.price), 2)" + _IG, 3873.5), ("SELECT price FROM games WHERE title = 'Cloud Run'", 59.99),
    ("SELECT SUM(i.quantity)" + _IG + "WHERE g.title = 'Cloud Run'", 11), (_M + _IG + "WHERE g.title = 'Cloud Run'", 659.89),
    ("SELECT SUM(i.quantity)" + _IG + "WHERE g.title = 'Comet Explorers'", 14), (_M + _IG + "WHERE g.title = 'Comet Explorers'", 349.86), (_M + _IG + "WHERE g.genre = 'Platform'", 1513.49),
    (_M + _C4 + "WHERE c.first_name = 'Owen'", 740.73), ("SELECT COUNT(*)" + _C4 + "WHERE c.first_name = 'Owen'", 14), ("SELECT COUNT(DISTINCT o.order_id)" + _C4 + "WHERE c.first_name = 'Owen'", 3),
    ("SELECT GROUP_CONCAT(n) FROM (SELECT o.order_id || ':' || COUNT(*) n" + _C4 + "WHERE c.first_name = 'Owen' GROUP BY o.order_id)", "14:4,24:4,33:6"),
    ("SELECT COUNT(*) FROM customers WHERE first_name = 'Owen'", 1), ("SELECT COUNT(DISTINCT o.order_id)" + _C4 + "WHERE c.city = 'Oakport'", 19), ("SELECT COUNT(*)" + _C4 + "WHERE c.city = 'Oakport'", 49),
    ("SELECT COUNT(*)" + _LJ, 61), ("SELECT COUNT(*)" + _GL, 151), ("SELECT COUNT(*)" + _LJ + "WHERE o.order_id IS NULL", 1), ("SELECT g.title" + _GL + "WHERE i.item_id IS NULL", "Lava Builder"),
    ("SELECT COUNT(*) FROM orders o LEFT JOIN customers c ON o.customer_id = c.customer_id", 60), ("SELECT COUNT(*) FROM customers WHERE first_name = 'Jack'", 1),
    ("SELECT COUNT(*)" + _LJ + "WHERE o.order_date >= '2026-01-01'", 32), ("SELECT COUNT(DISTINCT c.customer_id)" + _LJ + "WHERE o.order_date >= '2026-01-01'", 21),
    ("SELECT COUNT(*)" + _LJ + "AND o.order_date >= '2026-01-01'", 36), ("SELECT COUNT(DISTINCT c.customer_id)" + _LJ + "AND o.order_date >= '2026-01-01'", 25), ("SELECT COUNT(*)" + _LJ + "WHERE o.order_id = NULL", 0),
    ("SELECT COUNT(*) FROM orders WHERE customer_id = 16", 2), ("SELECT first_name FROM customers WHERE customer_id = 16", "Vera"),
    ("SELECT COUNT(*) FROM (SELECT 1" + _GL + "GROUP BY g.game_id HAVING COUNT(i.item_id) < 2)", 5),
]
FACTS_LARGE = [
    (_M + _IG + "WHERE i.order_id = 58775", 579.9), ("SELECT MAX(m) FROM (" + _M + " m" + _IG + "GROUP BY i.order_id)", 579.9), ("SELECT COUNT(*) FROM order_items WHERE order_id = 58775", 4),
    ("SELECT g.title" + _IG + "GROUP BY g.game_id ORDER BY SUM(g.price * i.quantity) DESC LIMIT 1", "Wizard Rescue"), ("SELECT SUM(i.quantity)" + _IG + "WHERE g.title = 'Silver Run'", 403),
    ("SELECT COUNT(*) FROM customers WHERE joined = '2026-07-12'", 7), ("SELECT COUNT(*) FROM orders o LEFT JOIN order_items i ON o.order_id = i.order_id WHERE i.item_id IS NULL", 35),
    ("SELECT COUNT(*) FROM (SELECT 1" + _IG + "GROUP BY g.genre)", 7),
]

LFT = uses("LEFT JOIN", "Uses LEFT JOIN", "Keep every row from the first table with <code>LEFT JOIN</code>.")
ISN = uses("IS NULL", "Uses IS NULL", "Test for no match with <code>IS NULL</code>.")
MUL = uses("*", "Multiplies with *", "Work out each line total with <code>price * quantity</code>.")


def jn(n, words):
    """At least n joins in the query"""
    return uses("JOIN", f"Uses {n} joins", f"{words} need {n} joins.", n=n)


J2, J3 = jn(2, "Three tables"), jn(3, "Four tables")

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "joining-three-tables", "title": "Joining Three Tables",
 "summary": "Add a second INNER JOIN to bring in a third table, and see how order_items links orders to games.",
 "steps": [
  {"type": "learn", "title": "One join after another",
   "html": "<p>When did the shop sell each game? The date is in orders. The title is in games. But orders has no game_id, so these two tables cannot be joined to each other.</p>"
           "<p>The table order_items has both an order_id and a game_id, so it links them. It is the <strong>middle table</strong>.</p><!--term-->"
           "<p>Join orders to order_items, then join games. This is a <strong>join chain</strong>.</p><!--term-->",
   "terms": [T3["Middle table"], T3["Join chain"]],
   "image": img("sql2-join-chain", ALT3["chain"]),
   "code": L("SELECT o.order_date, g.title", *end(O3)),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>150 rows: one for each of the 150 order lines.</li><li>Look at the two ON lines. The first matches order_id, and the second matches game_id.</li></ul>",
   "cheat": [{"code": "FROM orders AS o\nINNER JOIN order_items AS i\nON o.order_id = i.order_id\nINNER JOIN games AS g\nON i.game_id = g.game_id", "say": "Joins three tables: two joins, two ON lines."}]},
  {"type": "quiz", "ask": "Why does the query need order_items, when it shows no columns from it?",
   "options": ["It links orders to games", "It makes the query faster", "Every query must use all the tables", "It puts the rows in order"], "answer": 0,
   "explain": "Orders and games have no column in common. order_items holds both keys, so it links them."},
  {"type": "learn", "title": "Build it one join at a time",
   "html": "<p>A long query is easier to write in small steps.</p>"
           "<ol><li>Join the first two tables, and run it.</li><li>Check the number of rows.</li><li>Add the next INNER JOIN and its ON line, and run it again.</li></ol>"
           "<p>You can still use WHERE and ORDER BY. They go after the last ON line.</p>",
   "code": L("SELECT o.order_date, g.title,", "  i.quantity", *O3, "WHERE o.order_id = 7;"),
   "after": "<ul><li>Try it and press Run: order 7 has 2 games.</li><li>Change 7 to another number from 1 to 60 and run it again.</li></ul>",
   "cheat": [{"code": "ON i.game_id = g.game_id\nWHERE o.order_id = 7", "say": "WHERE goes after the last ON line."}],
   "remember": REM3[1]},
  {"type": "quiz", "ask": "You want to join three tables. How many ON lines do you need?",
   "options": ["2", "1", "3", "4"], "answer": 0,
   "explain": "The first table needs no join. Each table after that needs its own INNER JOIN and its own ON."},
  {"type": "quiz", "predict": True, "ask": "Predict: the shop had 4 orders in November 2026, and they had 6 order lines. How many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT o.order_id, g.title", *O3, "WHERE o.order_date", "  LIKE '2026-11%';"),
   "options": ["6", "4", "10", "24"], "answer": 0,
   "explain": "Each joined row is one order line, so there are 6 rows. Orders with two games appear twice."},
  {"type": "fill", "ask": "Complete the two ON lines.",
   "code": L("SELECT o.order_date, g.title", "FROM orders AS o", "INNER JOIN order_items AS i", "ON o.order_id = i.[[order_id]]", "INNER JOIN games AS g", "ON i.[[game_id]] = g.game_id;"),
   "extra": ["item_id", "quantity", "title"],
   "explain": "Follow the keys: order_id links orders to order_items, and game_id links order_items to games."},
  {"type": "code", "title": "Spot the bug: a missing link",
   "html": "<p>This query should show the date and title for every order line. It stops with an error, because one table is missing from the chain. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT o.order_date, g.title", "FROM orders AS o", "INNER JOIN games AS g", "ON i.game_id = g.game_id;"),
   "hint": "The name i is never set up. Add INNER JOIN order_items AS i and ON o.order_id = i.order_id before the games join.",
   "checks": [same("Shows the date and title for all 150 order lines", "Join orders to order_items first, and then to games."), J2, RUNS],
   "solution": L("SELECT o.order_date, g.title", *end(O3))},
  {"type": "code", "title": "Your turn: games sold in November",
   "html": "<p>Show the <strong>order_date</strong>, the game's <strong>title</strong> and the <strong>quantity</strong> for every order line from <strong>November 2026</strong>.</p><ul><li>The dates start with 2026-11.</li></ul>",
   "starter": L("-- Sold in November 2026"),
   "hint": "Join orders, order_items and games, then WHERE o.order_date LIKE '2026-11%';",
   "checks": [cols(["order_date", "title", "quantity"]), same("Shows the 6 order lines from November 2026", "Show the order_date, title and quantity for dates that start with 2026-11."), J2, RUNS],
   "solution": L("-- Sold in November 2026", "SELECT o.order_date, g.title,", "  i.quantity", *O3, "WHERE o.order_date", "  LIKE '2026-11%';")},
  {"type": "code", "title": "Your turn: a different chain",
   "html": "<p>Chains can start from other tables too. Show the customer's <strong>first_name</strong>, the <strong>order_id</strong> and the <strong>quantity</strong> for every order line from <strong>Lakeside</strong>.</p><ul><li>Go from customers to orders, then to order_items.</li></ul>",
   "starter": L("-- Order lines from Lakeside"),
   "hint": "FROM customers AS c, INNER JOIN orders AS o on customer_id, INNER JOIN order_items AS i on order_id, then WHERE c.city = 'Lakeside';",
   "checks": [cols(["first_name", "order_id", "quantity"]), same("Shows the 14 order lines from Lakeside", "Join customers to orders, then to order_items, and keep Lakeside."), J2, RUNS],
   "solution": L("-- Order lines from Lakeside", "SELECT c.first_name,", "  o.order_id, i.quantity", *CO, *OIJ, "WHERE c.city = 'Lakeside';")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "money-taken-in", "title": "Money Taken In",
 "summary": "Multiply price by quantity to get a line total, add the totals up with SUM, and learn why the answer uses today's prices.",
 "steps": [
  {"type": "learn", "title": "The total for one line",
   "html": "<p>The shop owner wants to know how much money the games have made. The price is in games, and the number of copies is in order_items. A join puts them in the same row, so you can multiply them.</p>"
           "<p>Price times quantity is the <strong>line total</strong>.</p><!--term-->",
   "terms": [T3["Line total"]],
   "image": img("sql2-money", ALT3["money"]),
   "code": L("SELECT g.title, g.price,", "  i.quantity,", "  g.price * i.quantity", "    AS line_total", *IG, "WHERE i.order_id = 7;"),
   "after": "<ul><li>Try it and press Run.</li><li>3 copies of Lava Pilots at 39.99 come to 119.97.</li></ul>",
   "cheat": [{"code": "g.price * i.quantity\n  AS line_total", "say": "The money for one order line."}]},
  {"type": "learn", "title": "Add up the line totals",
   "html": "<p>Put the sum inside <code>SUM( )</code> and SQL adds up every line total. This is the <strong>money taken in</strong>.</p><!--term-->"
           "<p><code>ROUND( , 2)</code> goes around the outside and keeps 2 decimal places.</p>",
   "terms": [T3["Money taken in"]],
   "code": L("SELECT ROUND(", "  SUM(g.price * i.quantity),", "  2) AS money", *end(IG)),
   "after": "<ul><li>Try it and press Run: 6161.59 for the whole shop.</li><li>Add <code>WHERE i.order_id = 7</code> after the ON line, and move the semicolon to the end. Order 7 comes to 219.95.</li></ul>",
   "cheat": [{"code": "ROUND(SUM(g.price\n  * i.quantity), 2)", "say": "The money taken in, with 2 decimal places."}]},
  {"type": "quiz", "ask": "One game costs 10 and 4 copies were bought. Another costs 5 and 2 copies were bought. How much money was taken in?",
   "options": ["50", "15", "90", "21"], "answer": 0,
   "explain": "10 * 4 is 40, and 5 * 2 is 10. Add the line totals: 40 + 10 is 50."},
  {"type": "learn", "title": "Which price is it?",
   "html": "<p>The shop has only one price for each game: <strong>today's price</strong>, in the games table. It does not store what each customer paid on the day.</p><!--term-->"
           "<p>So if a price changes, the totals for old orders change too. This query puts up the price of Cloud Run, then works out the money again.</p>",
   "terms": [T3["Today's price"]],
   "code": L("UPDATE games SET price = 100", "WHERE title = 'Cloud Run';", "SELECT ROUND(", "  SUM(g.price * i.quantity),", "  2) AS money", *end(IG)),
   "after": "<ul><li>Try it and press Run: 6601.7, not 6161.59. No new games were sold!</li><li>Press <strong>Reset database</strong> to put the old price back.</li><li>Section 6 shows how a better design saves the price paid.</li></ul>",
   "cheat": [{"code": "g.price", "say": "Today's price, not the price paid on the day."}],
   "remember": REM3[2]},
  {"type": "quiz", "ask": "Why might 6161.59 be different from the money customers really paid?",
   "options": ["Prices may have changed since the orders", "ROUND adds extra money", "INNER JOIN leaves out some order lines", "SUM ignores cheap games"], "answer": 0,
   "explain": "The query uses today's prices. A customer may have paid more or less when they placed the order."},
  {"type": "fill", "ask": "Complete the query for the money taken in from Racing games.",
   "code": L("SELECT ROUND([[SUM]](g.price", "  [[*]] i.quantity), 2)", *IG, "WHERE g.genre = 'Racing';"),
   "extra": ["+", "COUNT", "AVG"],
   "explain": "Multiply price by quantity for each line, then SUM adds up the line totals."},
  {"type": "code", "title": "Spot the bug: too little money",
   "html": "<p>This query should show the money taken in for the whole shop. It runs, but it says 3873.5, which is too little. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT ROUND(", "  SUM(g.price), 2) AS money", *end(IG)),
   "hint": "Some order lines have 2 or 3 copies. Multiply the price by i.quantity inside SUM.",
   "checks": [same("Shows 6161.59", "Add up price * quantity, and round to 2 decimal places."), MUL, RUNS],
   "solution": L("SELECT ROUND(", "  SUM(g.price * i.quantity),", "  2) AS money", *end(IG))},
  {"type": "code", "title": "Your turn: the top 5 earners",
   "html": "<p>Which games have made the most money? Show the <strong>title</strong> and the money taken in for the <strong>top 5</strong>.</p><ul><li>Group by the key and the title.</li><li>Round to 2 decimal places, and put the biggest first.</li></ul>",
   "starter": L("-- Top 5 earners"),
   "hint": "ROUND(SUM(g.price * i.quantity), 2) AS money, then GROUP BY g.game_id, g.title, then ORDER BY money DESC, then LIMIT 5;",
   "checks": [same("Shows the 5 games that made the most money", "Add up price * quantity for each game, round to 2 places, biggest first, and keep 5 rows.", order=True), JN, GB, RUNS],
   "solution": L("-- Top 5 earners", "SELECT g.title,", *MONEY, *IG, "GROUP BY g.game_id, g.title", "ORDER BY money DESC", "LIMIT 5;")},
  {"type": "code", "title": "Your turn: the biggest orders",
   "html": "<p>Now use three tables. Show the <strong>order_id</strong>, the <strong>order_date</strong> and the money for the <strong>3 biggest orders</strong>.</p><ul><li>Round to 2 decimal places, and put the biggest first.</li></ul>",
   "starter": L("-- The 3 biggest orders"),
   "hint": "Join orders, order_items and games. Then GROUP BY o.order_id, o.order_date, then ORDER BY money DESC, then LIMIT 3;",
   "checks": [same("Shows the 3 biggest orders, biggest first", "Show the order_id, order_date and rounded money for each order, biggest first, and keep 3 rows.", order=True), J2, GB, RUNS],
   "solution": L("-- The 3 biggest orders", "SELECT o.order_id,", "  o.order_date,", *MONEY, *O3, "GROUP BY o.order_id,", "  o.order_date", "ORDER BY money DESC", "LIMIT 3;")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "joining-four-tables", "title": "Joining Four Tables",
 "summary": "Follow the keys from customers all the way to games, and learn why counting rows can count one order many times.",
 "steps": [
  {"type": "learn", "title": "From customer to game",
   "html": "<p>Which games did each customer buy? The name is in customers and the title is in games. They are at opposite ends of the shop's database.</p>"
           "<p>Look at the picture and follow the keys from one table to the next. The tables you pass through are the <strong>join path</strong>.</p><!--term-->",
   "terms": [T3["Join path"]],
   "image": img("sql2-join-path", ALT3["path"]),
   "code": L("SELECT c.first_name, g.title", *C4, "WHERE c.first_name = 'Owen';"),
   "after": "<ul><li>Try it and press Run: 14 rows, one for each order line.</li><li>There are three ON lines. Say each key out loud: customer_id, order_id, game_id.</li></ul>",
   "cheat": [{"code": "customers -> orders\n-> order_items -> games", "say": "The join path: customer_id, order_id, game_id."}]},
  {"type": "quiz", "ask": "How many joins do four tables need?",
   "options": ["3", "4", "2", "1"], "answer": 0,
   "explain": "One fewer than the number of tables: customers is in FROM, and the other three each need a join."},
  {"type": "learn", "title": "Money from each customer",
   "html": "<p>With all four tables joined, you can group by the customer and add up the money. Group by the key as well as the name.</p>",
   "code": L("SELECT c.first_name,", "  c.last_name,", *MONEY, *C4, "GROUP BY c.customer_id,", "  c.first_name,", "  c.last_name", "ORDER BY money DESC", "LIMIT 3;"),
   "after": "<ul><li>Try it and press Run: Owen Khan is first, with 740.73.</li></ul>",
   "cheat": [{"code": "GROUP BY c.customer_id,\n  c.first_name,\n  c.last_name", "say": "One row for each customer, with their total."}]},
  {"type": "learn", "title": "Watch out for double counting",
   "html": "<p>How many <strong>orders</strong> has Owen placed? COUNT(*) says 14, but that is wrong.</p>"
           "<p>After the join, there is one row for each <strong>order line</strong>. An order with 6 games is there 6 times. This is <strong>double counting</strong>.</p><!--term-->"
           "<p><code>COUNT(DISTINCT o.order_id)</code> counts each order once.</p>",
   "terms": [T3["Double counting"]],
   "image": img("sql2-double-count", ALT3["double"]),
   "code": L("SELECT COUNT(*) AS lines,", "  COUNT(DISTINCT o.order_id)", "    AS orders", *C4, "WHERE c.first_name = 'Owen';"),
   "after": "<ul><li>Try it and press Run: 14 lines, but only 3 orders.</li><li>SUM of the line totals is safe, because each order line is there only once.</li></ul>",
   "cheat": [{"code": "COUNT(DISTINCT o.order_id)", "say": "Counts each order once after a join."}],
   "remember": REM3[3]},
  {"type": "quiz", "predict": True, "ask": "Predict: the shop has 25 customers, 60 orders, 150 order lines and 40 games. How many rows will the four-table join make? Choose, then run the query to check.",
   "code": L("SELECT COUNT(*)", *end(C4)),
   "options": ["150", "60", "275", "25"], "answer": 0,
   "explain": "Each order line has one order, one customer and one game, so there is one joined row for each of the 150 order lines."},
  {"type": "fill", "ask": "Complete the query that counts the orders from each city.",
   "code": L("SELECT c.city,", "  COUNT([[DISTINCT]] o.order_id)", *CO, "INNER JOIN order_items AS i", "ON o.[[order_id]] = i.order_id", "GROUP BY c.city;"),
   "extra": ["customer_id", "SUM", "game_id"],
   "explain": "DISTINCT counts each order once. order_id links orders to order_items."},
  {"type": "code", "title": "Spot the bug: too many orders",
   "html": "<p>This query should show the number of <strong>orders</strong> and the number of <strong>copies</strong> for Oakport. It says 49 orders, but the city has only 19. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT COUNT(*) AS orders,", "  SUM(i.quantity) AS copies", *CO, *OIJ, "WHERE c.city = 'Oakport';"),
   "hint": "COUNT(*) counts order lines. Change it to COUNT(DISTINCT o.order_id).",
   "checks": [same("Shows 19 orders and 72 copies", "Count each order once, and keep the total number of copies."), uses("DISTINCT", "Uses DISTINCT", "Count each order once with <code>COUNT(DISTINCT o.order_id)</code>."), RUNS],
   "solution": L("SELECT COUNT(", "  DISTINCT o.order_id)", "    AS orders,", "  SUM(i.quantity) AS copies", *CO, *OIJ, "WHERE c.city = 'Oakport';")},
  {"type": "code", "title": "Your turn: who bought Comet Explorers?",
   "html": "<p>The makers of <strong>Comet Explorers</strong> have a gift for the people who bought it. Show the <strong>first_name</strong>, <strong>last_name</strong> and <strong>order_date</strong>, with the <strong>oldest</strong> order first.</p><ul><li>Some customers bought it twice, so they appear twice.</li></ul>",
   "starter": L("-- Who bought Comet Explorers"),
   "hint": "Join all four tables, then WHERE g.title = 'Comet Explorers', then ORDER BY o.order_date;",
   "checks": [cols(["first_name", "last_name", "order_date"]), same("Shows the 8 rows, oldest first", "Show the first_name, last_name and order_date for Comet Explorers, oldest first.", order=True), J3, RUNS],
   "solution": L("-- Who bought Comet Explorers", "SELECT c.first_name,", "  c.last_name, o.order_date", *C4, "WHERE g.title", "  = 'Comet Explorers'", "ORDER BY o.order_date;")},
  {"type": "code", "title": "Your turn: the top 3 cities",
   "html": "<p>Show the <strong>city</strong> and the money taken in for the <strong>top 3</strong> cities.</p><ul><li>Round to 2 decimal places, and put the biggest first.</li></ul>",
   "starter": L("-- Top 3 cities"),
   "hint": "Join all four tables, then ROUND(SUM(g.price * i.quantity), 2) AS money, then GROUP BY c.city, then ORDER BY money DESC, then LIMIT 3;",
   "checks": [same("Shows the 3 cities with the most money", "Add up price * quantity for each city, round to 2 places, biggest first, and keep 3 rows.", order=True), J3, GB, RUNS],
   "solution": L("-- Top 3 cities", "SELECT c.city,", *MONEY, *C4, "GROUP BY c.city", "ORDER BY money DESC", "LIMIT 3;")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "left-join", "title": "LEFT JOIN",
 "summary": "Keep every row from the first table with LEFT JOIN, even when there is no match, and see where the NULLs come from.",
 "steps": [
  {"type": "learn", "title": "Keep everyone",
   "html": "<p>INNER JOIN leaves out Jack Rossi, because he has no orders. What if you want a list of <strong>every</strong> customer, with their orders if they have any?</p>"
           "<p>Use <strong>LEFT JOIN</strong>.</p><!--term-->"
           "<p>The <strong>left table</strong> is the one you write first, in the FROM line. LEFT JOIN keeps all of its rows.</p><!--term-->",
   "terms": [T3["LEFT JOIN"], T3["Left table"]],
   "image": img("sql2-left-join", ALT3["left"]),
   "code": L("SELECT c.first_name,", "  c.last_name, o.order_id", *end(LJ)),
   "after": "<ul><li>Try it and press Run: 61 rows. That is the 60 orders, and one row for Jack.</li><li>Change <code>LEFT</code> to <code>INNER</code> and run it again: 60 rows, and Jack is gone.</li></ul>",
   "cheat": [{"code": "FROM customers AS c\nLEFT JOIN orders AS o\nON c.customer_id\n  = o.customer_id", "say": "Every customer, with their orders if they have any."}]},
  {"type": "learn", "title": "What goes in the gaps?",
   "html": "<p>Jack has no order, so there is no order_id or order_date to show. SQL fills those columns with <strong>NULL</strong>, which means no value.</p><!--term-->"
           "<p>His own columns, such as his name and city, still have their values.</p>",
   "terms": [T3["Filled with NULL"]],
   "code": L("SELECT c.first_name, c.city,", "  o.order_id, o.order_date", *LJ, "WHERE c.first_name = 'Jack';"),
   "after": "<ul><li>Try it and press Run: one row, with NULL in both of the orders columns.</li><li>Change Jack to Vera and run it again. She has 2 orders, so there are 2 rows and no NULL.</li></ul>",
   "cheat": [{"code": "Jack | NULL", "say": "No match: the right table's columns are NULL."}]},
  {"type": "quiz", "ask": "In FROM games AS g LEFT JOIN order_items AS i, which is the left table?",
   "options": ["games", "order_items", "Both of them", "The bigger one"], "answer": 0,
   "explain": "The left table is the one named before LEFT JOIN. Every game will be in the result."},
  {"type": "learn", "title": "The order of the tables matters",
   "html": "<p>With INNER JOIN, you can write the two tables either way round. With LEFT JOIN, you cannot.</p>"
           "<p>This query has orders first, so it keeps every <strong>order</strong>. Jack is not an order, so he is missing again.</p>",
   "code": L("SELECT c.first_name,", "  c.last_name, o.order_id", "FROM orders AS o", "LEFT JOIN customers AS c", "ON o.customer_id", "  = c.customer_id;"),
   "after": "<ul><li>Try it and press Run: 60 rows, with no Jack.</li><li>Ask yourself: which list do I want all of? Put that table first.</li></ul>",
   "cheat": [{"code": "FROM the_one_to_keep\nLEFT JOIN the_other", "say": "The first table keeps all its rows."}],
   "remember": REM3[4]},
  {"type": "quiz", "predict": True, "ask": "Predict: there are 150 order lines, and 1 of the 40 games has never been sold. How many rows will this give? Choose, then run the query to check.",
   "code": L("SELECT COUNT(*)", *end(GL)),
   "options": ["151", "150", "40", "190"], "answer": 0,
   "explain": "There is one row for each of the 150 order lines, and one more for the game that was never sold."},
  {"type": "quiz", "ask": "True or false? LEFT JOIN gives an error if a row has no match.",
   "options": ["True", "False"], "answer": 1,
   "explain": "There is no error. The row stays in the result, and the right table's columns are NULL."},
  {"type": "fill", "ask": "Complete the query that lists every game, sold or not.",
   "code": L("SELECT g.title, i.quantity", "FROM [[games]] AS g", "[[LEFT JOIN]] order_items AS i", "ON g.game_id = i.game_id;"),
   "extra": ["INNER JOIN", "orders", "WHERE"],
   "explain": "games goes first, because you want all of them. LEFT JOIN keeps the games with no match."},
  {"type": "code", "title": "Spot the bug: where is Jack?",
   "html": "<p>This query should show <strong>every customer</strong> and the date of each of their orders. Jack Rossi is missing. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT c.first_name,", "  c.last_name, o.order_date", "FROM orders AS o", "LEFT JOIN customers AS c", "ON c.customer_id", "  = o.customer_id;"),
   "hint": "The tables are the wrong way round. Start with FROM customers AS c, then LEFT JOIN orders AS o.",
   "checks": [same("Shows all 61 rows, with Jack", "Put customers first, so that every customer is kept."), rows(61, "Finds 61 rows", "There should be 60 orders and one extra row for Jack."), LFT, RUNS],
   "solution": L("SELECT c.first_name,", "  c.last_name, o.order_date", *end(LJ))},
  {"type": "code", "title": "Your turn: every Strategy game",
   "html": "<p>Show the <strong>title</strong> and <strong>quantity</strong> for every order line of a <strong>Strategy</strong> game.</p><ul><li>Keep the Strategy games that were never sold.</li><li>Sort by title, then by quantity.</li></ul>",
   "starter": L("-- Every Strategy game"),
   "hint": "FROM games AS g, then LEFT JOIN order_items AS i, then WHERE g.genre = 'Strategy', then ORDER BY g.title, i.quantity;",
   "checks": [cols(["title", "quantity"]), same("Shows every Strategy game, with Lava Builder", "Keep every Strategy game, sorted by title and then quantity.", order=True), LFT, RUNS],
   "solution": L("-- Every Strategy game", "SELECT g.title, i.quantity", *GL, "WHERE g.genre = 'Strategy'", "ORDER BY g.title, i.quantity;")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "rows-with-no-match", "title": "Rows with No Match",
 "summary": "Use LEFT JOIN with IS NULL to find customers with no orders and games never sold, and avoid a WHERE test that hides them.",
 "steps": [
  {"type": "learn", "title": "Who has not ordered?",
   "html": "<p>LEFT JOIN puts NULL where there is no match. So to find customers with no orders, look for the NULL.</p>"
           "<p>Test the right table's primary key. A real order always has an order_id, so a NULL there can only mean that there was no match. This is the <strong>no-match test</strong>.</p><!--term-->",
   "terms": [T3["No-match test"]],
   "code": L("SELECT c.first_name,", "  c.last_name, c.email", *LJ, "WHERE o.order_id IS NULL;"),
   "after": "<ul><li>Try it and press Run: only Jack Rossi.</li><li>Take out the WHERE line and run it again to see all 61 rows. Remember to put a semicolon at the end.</li></ul>",
   "cheat": [{"code": "LEFT JOIN orders AS o\nON ...\nWHERE o.order_id IS NULL", "say": "Finds customers with no orders."}]},
  {"type": "learn", "title": "What has never sold?",
   "html": "<p>The same pattern works for any <strong>never list</strong>: games never sold, books never borrowed, or members who never came.</p><!--term-->"
           "<ol><li>Start with the full list, such as games.</li><li>LEFT JOIN the table of things that happened.</li><li>Keep the rows where its key IS NULL.</li></ol>",
   "terms": [T3["Never list"]],
   "image": img("sql2-no-match", ALT3["nomatch"]),
   "code": L("SELECT g.title, g.price", *GL, "WHERE i.item_id IS NULL;"),
   "after": "<ul><li>Try it and press Run: Lava Builder has never been sold.</li></ul>",
   "cheat": [{"code": "FROM games AS g\nLEFT JOIN order_items AS i\nON g.game_id = i.game_id\nWHERE i.item_id IS NULL", "say": "Finds games never sold."}]},
  {"type": "quiz", "predict": True, "ask": "Predict: this query uses = NULL. How many rows will it show? Choose, then run the query to check.",
   "code": L("SELECT c.first_name", *LJ, "WHERE o.order_id = NULL;"),
   "options": ["0", "1", "25", "61"], "answer": 0,
   "explain": "NULL means no value, so nothing is ever equal to it. Write IS NULL to find Jack."},
  {"type": "learn", "title": "The WHERE that hides people",
   "html": "<p>This query should show every customer, with their orders from 2026. But the 25 customers drop to 21, and there is no error.</p>"
           "<p>Why? Customers with no match have NULL for the date. NULL is not after 1 January 2026, so WHERE throws those rows away.</p>",
   "code": L("SELECT c.first_name,", "  c.last_name, o.order_date", *LJ, "WHERE o.order_date", "  >= '2026-01-01';"),
   "after": "<ul><li>Try it and press Run: 32 rows, and no Jack.</li><li>Change <code>WHERE</code> to <code>AND</code> and run it again: 36 rows. Now the date test is part of ON, so every customer is kept.</li></ul>",
   "cheat": [{"code": "ON c.customer_id\n  = o.customer_id\nAND o.order_date\n  >= '2026-01-01'", "say": "A test on the right table goes in ON, to keep every customer."}],
   "remember": REM3[5]},
  {"type": "quiz", "ask": "You LEFT JOIN orders to customers. Which test finds customers with no orders?",
   "options": ["WHERE o.order_id IS NULL", "WHERE o.order_id = 0", "WHERE c.customer_id IS NULL", "WHERE o.order_id = NULL"], "answer": 0,
   "explain": "With no match, the orders columns are NULL. The customer_id in customers always has a value."},
  {"type": "fill", "ask": "Complete the query that finds games never sold.",
   "code": L("SELECT g.title", "FROM games AS g", "[[LEFT JOIN]] order_items AS i", "ON g.game_id = i.game_id", "WHERE i.item_id [[IS NULL]];"),
   "extra": ["INNER JOIN", "= NULL", "IS NOT NULL"],
   "explain": "LEFT JOIN keeps every game. IS NULL keeps the ones with no order line."},
  {"type": "code", "title": "Spot the bug: an empty never list",
   "html": "<p>This query should find the <strong>game never sold</strong>, but it shows no rows. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT g.title", *IG[:1], "INNER JOIN games AS g", "ON g.game_id = i.game_id", "WHERE i.item_id IS NULL;"),
   "hint": "INNER JOIN has already left the game out. Start with FROM games AS g, then LEFT JOIN order_items AS i.",
   "checks": [same("Shows Lava Builder", "Start with games, and keep every one of them with LEFT JOIN."), LFT, ISN, RUNS],
   "solution": L("SELECT g.title", *GL, "WHERE i.item_id IS NULL;")},
  {"type": "code", "title": "Your turn: a welcome email",
   "html": "<p>The owner wants to send a welcome offer to customers who have <strong>never ordered</strong>. Show their <strong>first_name</strong>, <strong>email</strong> and the date they <strong>joined</strong>.</p>",
   "starter": L("-- Never ordered"),
   "hint": "FROM customers AS c, LEFT JOIN orders AS o, then WHERE o.order_id IS NULL;",
   "checks": [cols(["first_name", "email", "joined"]), same("Shows the one customer with no orders", "Show the first_name, email and joined date of customers with no orders."), LFT, ISN, RUNS],
   "solution": L("-- Never ordered", "SELECT c.first_name, c.email,", "  c.joined", *LJ, "WHERE o.order_id IS NULL;")},
  {"type": "code", "title": "Your turn: quiet in 2026",
   "html": "<p>Now a harder one. Which customers have <strong>no orders in 2026</strong>? Show the <strong>first_name</strong> and <strong>last_name</strong>.</p><ul><li>Some of them ordered in 2025, so the date test must go in ON.</li><li>Then do the no-match test in WHERE.</li></ul>",
   "starter": L("-- No orders in 2026"),
   "hint": "After ON c.customer_id = o.customer_id, add AND o.order_date >= '2026-01-01'. Then WHERE o.order_id IS NULL;",
   "checks": [cols(["first_name", "last_name"]), same("Shows the 4 customers with no orders in 2026", "Put the date test in ON, then keep the rows where o.order_id IS NULL."), LFT, ISN, RUNS],
   "solution": L("-- No orders in 2026", "SELECT c.first_name,", "  c.last_name", *LJ, "AND o.order_date", "  >= '2026-01-01'", "WHERE o.order_id IS NULL;")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "count-after-left-join", "title": "Counting after a LEFT JOIN",
 "summary": "See why COUNT(*) gives 1 when the answer is 0, and count a column from the right table to get a true zero.",
 "steps": [
  {"type": "learn", "title": "A 1 that should be 0",
   "html": "<p>How many orders has each customer placed? With LEFT JOIN and GROUP BY, every customer has a row, even Jack.</p>"
           "<p>But this query says Jack has 1 order. He has none! COUNT(*) counts <strong>rows</strong>, and LEFT JOIN gave Jack one row, filled with NULL. This is a <strong>false 1</strong>.</p><!--term-->",
   "terms": [T3["False 1"]],
   "code": L("SELECT c.first_name,", "  c.last_name,", "  COUNT(*) AS total", *LJ, "GROUP BY c.customer_id,", "  c.first_name,", "  c.last_name", "ORDER BY total;"),
   "after": "<ul><li>Try it and press Run. Find Jack Rossi near the top: it says 1.</li><li>Eli Taylor shows 1 as well, and he really does have 1 order. You cannot tell them apart.</li></ul>",
   "cheat": [{"code": "COUNT(*)", "say": "Counts rows, so no match still counts as 1."}]},
  {"type": "learn", "title": "Get a true zero",
   "html": "<p>In SQL Basic you learned that COUNT with a column name skips NULL. That is just what you need here.</p>"
           "<p>Count the right table's key: <code>COUNT(o.order_id)</code>. Jack's order_id is NULL, so it is skipped, and he gets a <strong>true zero</strong>.</p><!--term-->",
   "terms": [T3["True zero"]],
   "image": img("sql2-true-zero", ALT3["zero"]),
   "code": L("SELECT c.first_name,", "  COUNT(*) AS row_count,", "  COUNT(o.order_id) AS orders", *LJ, "GROUP BY c.customer_id,", "  c.first_name", "ORDER BY orders;"),
   "after": "<ul><li>Try it and press Run. Jack is first, with a row_count of 1 and 0 orders.</li><li>For everyone else, the two numbers are the same.</li></ul>",
   "cheat": [{"code": "COUNT(o.order_id)", "say": "Counts real orders, and gives 0 when there are none."}]},
  {"type": "quiz", "ask": "Every customer is LEFT JOINed to their orders. Which one counts the orders correctly?",
   "options": ["COUNT(o.order_id)", "COUNT(*)", "COUNT(c.customer_id)", "SUM(o.order_id)"], "answer": 0,
   "explain": "Only a column from the right table is NULL when there is no match. c.customer_id always has a value, so it would give a false 1 too."},
  {"type": "learn", "title": "SUM is different",
   "html": "<p>With COUNT, no match gives 0. With SUM, no match gives <strong>NULL</strong>, because there are no numbers to add up.</p>"
           "<p>This query shows the copies sold of each Strategy game.</p>",
   "code": L("SELECT g.title,", "  COUNT(i.item_id) AS lines,", "  SUM(i.quantity) AS copies", *GL, "WHERE g.genre = 'Strategy'", "GROUP BY g.game_id, g.title", "ORDER BY lines;"),
   "after": "<ul><li>Try it and press Run. Lava Builder has 0 lines, and NULL copies.</li><li>Section 4 shows how to turn that NULL into 0.</li></ul>",
   "cheat": [{"code": "SUM(i.quantity)", "say": "Gives NULL, not 0, when there is no match."}],
   "remember": REM3[6]},
  {"type": "quiz", "predict": True, "ask": "Predict: Lava Builder has never been sold. What number will this show? Choose, then run the query to check.",
   "code": L("SELECT COUNT(i.item_id)", *GL, "WHERE g.title", "  = 'Lava Builder';"),
   "options": ["0", "1", "NULL", "150"], "answer": 0,
   "explain": "Lava Builder has one row, but its item_id is NULL. COUNT of a column skips NULL, so the answer is 0."},
  {"type": "fill", "ask": "Complete the query that counts the order lines for each game.",
   "code": L("SELECT g.title,", "  COUNT([[i.item_id]])", "FROM games AS g", "[[LEFT JOIN]] order_items AS i", "ON g.game_id = i.game_id", "GROUP BY g.game_id, g.title;"),
   "extra": ["*", "g.game_id", "INNER JOIN"],
   "explain": "LEFT JOIN keeps every game. Counting i.item_id gives 0 for a game with no order lines."},
  {"type": "code", "title": "Spot the bug: Jack's false 1",
   "html": "<p>This query should show the number of orders for each customer in <strong>Brookfield</strong>. It says 1, but Jack has no orders. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT c.first_name,", "  COUNT(*) AS total", *LJ, "WHERE c.city = 'Brookfield'", "GROUP BY c.customer_id,", "  c.first_name;"),
   "hint": "Change COUNT(*) to COUNT(o.order_id).",
   "checks": [same("Shows Jack with 0 orders", "Count a column from orders, so that NULL is skipped."), LFT, RUNS],
   "solution": L("SELECT c.first_name,", "  COUNT(o.order_id) AS total", *LJ, "WHERE c.city = 'Brookfield'", "GROUP BY c.customer_id,", "  c.first_name;")},
  {"type": "code", "title": "Your turn: orders for everyone",
   "html": "<p>Show the <strong>first_name</strong>, <strong>last_name</strong> and number of orders for <strong>every</strong> customer.</p><ul><li>Put the fewest orders first, and use customer_id as the tie-breaker, smallest first.</li></ul>",
   "starter": L("-- Orders for everyone"),
   "hint": "COUNT(o.order_id) AS total, then GROUP BY c.customer_id, c.first_name, c.last_name, then ORDER BY total, c.customer_id;",
   "checks": [same("Shows all 25 customers, fewest orders first", "Keep every customer, count o.order_id, and sort by the total and then customer_id.", order=True), LFT, GB, RUNS],
   "solution": L("-- Orders for everyone", "SELECT c.first_name,", "  c.last_name,", "  COUNT(o.order_id) AS total", *LJ, "GROUP BY c.customer_id,", "  c.first_name,", "  c.last_name", "ORDER BY total,", "  c.customer_id;")},
  {"type": "code", "title": "Your turn: slow sellers",
   "html": "<p>Which games are on <strong>fewer than 2</strong> order lines? Show the <strong>title</strong> and the number of order lines.</p><ul><li>Include the game with 0.</li><li>Test the groups with HAVING.</li></ul>",
   "starter": L("-- Slow sellers"),
   "hint": "FROM games AS g, LEFT JOIN order_items AS i, then GROUP BY g.game_id, g.title, then HAVING COUNT(i.item_id) < 2;",
   "checks": [same("Shows the 5 slow sellers, with the right counts", "Keep every game, count i.item_id, and keep the groups with fewer than 2."), LFT, uses("HAVING", "Uses HAVING", "Test the groups with <code>HAVING</code>."), RUNS],
   "solution": L("-- Slow sellers", "SELECT g.title,", "  COUNT(i.item_id) AS lines", *GL, "GROUP BY g.game_id, g.title", "HAVING COUNT(i.item_id) < 2;")},
 ]})

# ---------- Lesson 7 (big data set) ----------
BS = "Best Sellers"
lessons.append({"id": "section-3-quiz-and-project", "title": "Section 3 Quiz and Project", "db": "shop-large",
 "summary": "Check what you know about joining more tables, then solve the six jobs in Best Sellers.",
 "steps": [
  {"type": "learn", "title": "Section 3 review",
   "html": "<p>Time to check what you have learned in Section 3.</p><ol><li>Answer eight quiz questions.</li><li>Complete two queries by filling in the gaps.</li><li>Do the section project: Best Sellers.</li></ol><p>Look at the picture to remember the path from customers to games.</p>" + DBNOTE,
   "image": img("sql2-join-path", ALT3["path"]), "remember": REM3[7]},
  {"type": "quiz", "ask": "Which table links orders to games?",
   "options": ["order_items", "customers", "orders", "None of them"], "answer": 0,
   "explain": "order_items holds both an order_id and a game_id."},
  {"type": "quiz", "ask": "How do you work out the line total for one order line?",
   "options": ["price * quantity", "price + quantity", "SUM(price)", "COUNT(quantity)"], "answer": 0,
   "explain": "Multiply the price of the game by the number of copies."},
  {"type": "quiz", "ask": "How many joins does a query with four tables need?",
   "options": ["3", "4", "2", "5"], "answer": 0, "explain": "The first table is in FROM. Each of the other three needs its own join."},
  {"type": "quiz", "ask": "After joining orders to order_items, how do you count the orders?",
   "options": ["COUNT(DISTINCT o.order_id)", "COUNT(*)", "COUNT(i.item_id)", "SUM(o.order_id)"], "answer": 0,
   "explain": "An order with several games is there several times. DISTINCT counts it once."},
  {"type": "quiz", "ask": "What does LEFT JOIN keep?",
   "options": ["Every row from the left table", "Only rows that match", "Every row from the right table", "Only rows with no match"], "answer": 0,
   "explain": "Rows from the left table stay in the result, even with no match."},
  {"type": "quiz", "ask": "A customer has no orders. After a LEFT JOIN, what is in the order_date column?",
   "options": ["NULL", "0", "Today's date", "The date the customer joined"], "answer": 0,
   "explain": "With no match, the right table's columns are filled with NULL."},
  {"type": "quiz", "ask": "True or false? WHERE o.order_id = NULL finds customers with no orders.",
   "options": ["True", "False"], "answer": 1, "explain": "Nothing is ever equal to NULL. Write IS NULL."},
  {"type": "quiz", "ask": "A game was never sold. After a LEFT JOIN to order_items, what does COUNT(*) give for it?",
   "options": ["1", "0", "NULL", "An error"], "answer": 0, "explain": "COUNT(*) counts the one row filled with NULL. COUNT(i.item_id) gives the true zero."},
  {"type": "fill", "ask": "Complete the query for the money taken in from each platform.",
   "code": L("SELECT g.platform,", "  ROUND(SUM(g.price", "    * [[i.quantity]]), 2)", *IG, "[[GROUP BY]] g.platform;"),
   "extra": ["g.stock", "ORDER BY", "i.item_id"], "explain": "Multiply price by quantity, then make one group for each platform."},
  {"type": "fill", "ask": "Complete the query that finds customers with no orders.",
   "code": L("SELECT c.customer_id", "FROM [[customers]] AS c", "LEFT JOIN orders AS o", "ON c.customer_id", "  = o.customer_id", "WHERE [[o.order_id]] IS NULL;"),
   "extra": ["games", "c.customer_id", "c.city"], "explain": "customers goes first, to keep them all. The orders key is NULL when there is no match."},
  {"type": "code", "title": f"{BS} 1 of 6: the biggest order", "project": True,
   "html": "<p>Your project is to find out what makes money for the shop. Prices are today's prices.</p><p>Order <strong>58775</strong> is the biggest the shop has ever had, at 579.90. Show what was in it: the <strong>order_date</strong>, <strong>title</strong>, <strong>price</strong> and <strong>quantity</strong>.</p>",
   "starter": L("-- Job 1: the biggest order"),
   "hint": "Join orders, order_items and games, then WHERE o.order_id = 58775;",
   "checks": [cols(["order_date", "title", "price", "quantity"]), same("Shows the 4 games in order 58775", "Show the order_date, title, price and quantity for order 58775."), J2, RUNS],
   "solution": L("-- Job 1: the biggest order", "SELECT o.order_date, g.title,", "  g.price, i.quantity", *O3, "WHERE o.order_id = 58775;")},
  {"type": "code", "title": f"{BS} 2 of 6: the top 5 earners", "project": True,
   "html": "<p>Silver Run has sold the most copies, 403. But has it made the most money?</p><p>Show the <strong>title</strong> and the money taken in for the <strong>5 games</strong> that made the most money.</p><ul><li>Round to 2 decimal places, and put the biggest first.</li><li>Two games have made exactly the same amount. Use game_id as the tie-breaker, smallest first.</li></ul>",
   "starter": L("-- Job 2: top 5 earners"),
   "hint": "ROUND(SUM(g.price * i.quantity), 2) AS money, then GROUP BY g.game_id, g.title, then ORDER BY money DESC, g.game_id, then LIMIT 5;",
   "checks": [same("Shows the 5 games that made the most money", "Add up price * quantity for each game, round to 2 places, biggest first, then by game_id, and keep 5 rows.", order=True), JN, GB, RUNS],
   "solution": L("-- Job 2: top 5 earners", "SELECT g.title,", *MONEY, *IG, "GROUP BY g.game_id, g.title", "ORDER BY money DESC,", "  g.game_id", "LIMIT 5;")},
  {"type": "code", "title": f"{BS} 3 of 6: money by genre", "project": True,
   "html": "<p>Which kind of game brings in the most money? Show each <strong>genre</strong> and the money taken in, with the biggest first.</p><ul><li>Round to 2 decimal places.</li></ul>",
   "starter": L("-- Job 3: money by genre"),
   "hint": "Join order_items to games, then ROUND(SUM(g.price * i.quantity), 2) AS money, then GROUP BY g.genre, then ORDER BY money DESC;",
   "checks": [same("Shows the 7 genres, biggest first", "Add up price * quantity for each genre, round to 2 places, biggest first.", order=True), JN, GB, RUNS],
   "solution": L("-- Job 3: money by genre", "SELECT g.genre,", *MONEY, *IG, "GROUP BY g.genre", "ORDER BY money DESC;")},
  {"type": "code", "title": f"{BS} 4 of 6: money by city", "project": True,
   "html": "<p>The owner wants to open a real shop. Which city spends the most? Show each <strong>city</strong> and the money taken in, with the biggest first.</p><ul><li>Leave out customers with no city.</li><li>Round to 2 decimal places.</li></ul>",
   "starter": L("-- Job 4: money by city"),
   "hint": "Join all four tables, then WHERE c.city IS NOT NULL, then GROUP BY c.city, then ORDER BY money DESC;",
   "checks": [same("Shows the 8 cities, biggest first", "Add up price * quantity for each city, round to 2 places, biggest first, without the NULL group.", order=True), J3, GB, RUNS],
   "solution": L("-- Job 4: money by city", "SELECT c.city,", *MONEY, *C4, "WHERE c.city IS NOT NULL", "GROUP BY c.city", "ORDER BY money DESC;")},
  {"type": "code", "title": f"{BS} 5 of 6: new customers", "project": True,
   "html": "<p>The shop ran an advert on <strong>12 July 2026</strong>. Did the people who joined that day buy anything?</p><p>Show the <strong>first_name</strong>, <strong>last_name</strong> and number of orders for every customer who <strong>joined</strong> on that date.</p><ul><li>Include the customers with 0 orders.</li><li>Put the most orders first, and use customer_id as the tie-breaker, smallest first.</li></ul>",
   "starter": L("-- Job 5: new customers"),
   "hint": "LEFT JOIN orders, then WHERE c.joined = '2026-07-12', then GROUP BY c.customer_id, c.first_name, c.last_name. Count o.order_id, not *.",
   "checks": [same("Shows the 7 new customers, most orders first", "Keep every customer who joined on 2026-07-12, count o.order_id, most orders first, then by customer_id.", order=True), LFT, GB, RUNS],
   "solution": L("-- Job 5: new customers", "SELECT c.first_name,", "  c.last_name,", "  COUNT(o.order_id) AS total", *LJ, "WHERE c.joined = '2026-07-12'", "GROUP BY c.customer_id,", "  c.first_name,", "  c.last_name", "ORDER BY total DESC,", "  c.customer_id;")},
  {"type": "code", "title": f"{BS} 6 of 6: orders with nothing in them", "project": True,
   "html": "<p>Something went wrong with <strong>35</strong> orders: they have no order lines at all. Find them.</p><p>Show the <strong>order_id</strong> and <strong>order_date</strong>, with the smallest order_id first.</p><ul><li>Well done: that finishes the project!</li></ul>",
   "starter": L("-- Job 6: empty orders"),
   "hint": "FROM orders AS o, LEFT JOIN order_items AS i, ON o.order_id = i.order_id, then WHERE i.item_id IS NULL, then ORDER BY o.order_id;",
   "checks": [cols(["order_id", "order_date"]), same("Shows the 35 empty orders", "Show the order_id and order_date of orders with no order lines, smallest order_id first.", order=True), LFT, ISN, RUNS],
   "solution": L("-- Job 6: empty orders", "SELECT o.order_id,", "  o.order_date", "FROM orders AS o", "LEFT JOIN order_items AS i", "ON o.order_id = i.order_id", "WHERE i.item_id IS NULL", "ORDER BY o.order_id;")},
 ]})


def test():
    """make_sql_section3.py test() (marks like js/sql-run.js), once for each data set. Also runs every example in a learn step."""
    bad, real = 0, s3.big_db
    for name, get, facts in (("shop-small", small_db, FACTS_SMALL), ("shop-large", real, FACTS_LARGE)):
        s3.big_db, s3.FACTS = get, facts
        s3.lessons = [les for les in lessons if les.get("db", "shop-small") == name]
        bad += s3.test() or 0
        for les in s3.lessons:
            for st in les["steps"]:
                if st["type"] == "learn" and st.get("code"):
                    db = get()   # a fresh copy each time: one example changes a price
                    try:
                        for stmt in "\n".join(st["code"]).split(";"):
                            r = db.execute(stmt).fetchall() if stmt.strip() else r
                        print("  example", les["id"], "->", len(r), r[:3])
                    except sqlite3.Error as e:
                        bad += 1
                        print("EXAMPLE FAILS", les["id"], st["title"], e)
    s3.big_db = real
    return bad


if __name__ == "__main__":
    for les in lessons:   # keep code lines short (phone width); count key word markers against cards
        for st in les["steps"]:
            for key in ("code", "starter", "solution"):
                for line in st.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", les["id"], key, repr(line))
            if st["type"] == "fill" and any(line.count("[[") > 1 for line in st["code"]):
                print("TWO GAPS", les["id"], st["ask"])
            if st.get("terms") and st["html"].count("<!--term-->") != len(st["terms"]):
                print("TERMS", les["id"], st.get("title"), st["html"].count("<!--term-->"), len(st["terms"]))
    if "--test" in sys.argv:
        sys.exit(1 if test() else 0)
    SC2.mkdir(parents=True, exist_ok=True)
    json.dump({"lessons": lessons}, open(SC2 / "section-3.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "section-3.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
