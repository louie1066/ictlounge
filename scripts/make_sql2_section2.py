"""Builds content/sql-course-2/section-2.json (SQL Intermediate, Section 2 Joining Two Tables). Run: python3 scripts/make_sql2_section2.py
Same pattern as make_sql2_section1.py. Lessons 1 to 4 use the small shop file (section 2 in course.json has "db": "shop-small"); lessons 5
and 6 set "db": "shop-large" (read only). Diagrams: scripts/make_sql2_diagrams.py (section_2). Notes: scripts/make_sql2_notes2.py reuses
T2, ALT2, REM2 and the join lines OC and IG.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3) on the file its lesson
uses, that every example runs, and that the numbers in the text are still true (FACTS_SMALL and FACTS_LARGE)."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import DB, MAX, L, same, uses, rows, RUNS   # noqa: E402
from make_sql_section2 import cols   # noqa: E402
from make_sql2_section1 import SC2, img   # noqa: E402
import make_sql_section3 as s3   # noqa: E402

big_db = s3.big_db


def small_db():
    db = sqlite3.connect(":memory:")
    sqlite3.connect(DB).backup(db)
    return db


# The two joins used all through the section
OC = L("FROM orders AS o", "INNER JOIN customers AS c", "ON o.customer_id", "  = c.customer_id")
IG = L("FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id")


def end(lines):
    """The same lines with a semicolon at the end"""
    return lines[:-1] + [lines[-1] + ";"]


ALT2 = {
    "inner": "How INNER JOIN works. Order 3 has customer_id 1. In the customers table, customer_id 1 is Quinn Taylor. The two rows match, so INNER JOIN makes one joined row: order 3, Quinn, Taylor.",
    "unmatched": "Rows with no match are left out. Vera has customer_id 16 and order 1 has customer_id 16, so they match. Jack has customer_id 13 and no order has that number. The result shows Vera with order 1. Jack is not in the result, and there is no warning.",
    "alias": "Short table names. FROM orders AS o gives the orders table the short name o. INNER JOIN customers AS c gives customers the short name c. After that, write o.order_id and c.first_name. Writing orders.order_id in the same query is an error.",
    "onwhere": "ON links, WHERE chooses. 60 orders and 25 customers go in. ON o.customer_id = c.customer_id links them and gives 60 joined rows. WHERE c.city = 'Oakport' keeps 19 of those rows.",
    "cross": "The forgotten ON. With no ON, each of the 60 orders is paired with all 25 customers, which makes 1,500 rows. With ON, each order is paired with its own customer, which makes 60 rows.",
    "group": "Join, then group, then sort. Three order lines are joined to their games: Racing 2 copies, Puzzle 1 copy, Racing 2 copies. GROUP BY g.genre puts them in groups. SUM gives Racing 4 and Puzzle 1.",
    "samename": "The same-name trap. Grouping by first name and last name gives one row, Omar Lopez, with 187 orders. But 35 different customers have that name. Grouping by customer_id as well gives each customer a row of their own, and the most any customer has is 18 orders.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
T2 = {
    "INNER JOIN": {"word": "INNER JOIN", "say": "Keeps only the rows that match in both tables.", "eg": "orders INNER JOIN customers", "mark": "INNER JOIN"},
    "Joined row": {"word": "Joined row", "say": "One result row made from two matching rows.", "eg": "order 3 + Quinn Taylor", "mark": "order 3 + Quinn Taylor"},
    "Unmatched row": {"word": "Unmatched row", "say": "A row with no partner in the other table.", "eg": "Jack Rossi, no orders", "mark": "no orders"},
    "Table alias": {"word": "Table alias", "say": "A short name for a table, used in one query.", "eg": "orders AS o", "mark": "AS o"},
    "Ambiguous column": {"word": "Ambiguous column", "say": "A column name found in both tables, so SQL cannot tell which one you mean.", "eg": "customer_id", "mark": "customer_id"},
    "Join condition": {"word": "Join condition", "say": "The test after ON that links the two tables.", "eg": "ON o.customer_id = c.customer_id", "mark": "o.customer_id = c.customer_id"},
    "Row filter": {"word": "Row filter", "say": "A test after WHERE that chooses which joined rows to keep.", "eg": "WHERE c.city = 'Oakport'", "mark": "c.city = 'Oakport'"},
    "Cross join": {"word": "Cross join", "say": "Every row in one table paired with every row in the other.", "eg": "60 x 25 = 1,500 rows", "mark": "1,500 rows"},
    "Wrong key": {"word": "Wrong key", "say": "An ON line that compares two columns that do not belong together.", "eg": "ON o.order_id = c.customer_id", "mark": "o.order_id"},
    "Row check": {"word": "Row check", "say": "Comparing the number of rows you get with the number you expect.", "eg": "60 orders, so 60 rows", "mark": "60 rows"},
    "Joined group": {"word": "Joined group", "say": "A group made from joined rows.", "eg": "copies sold for each genre", "mark": "for each genre"},
    "Same-name trap": {"word": "Same-name trap", "say": "Different people with the same name counted as one.", "eg": "35 customers called Omar Lopez", "mark": "35 customers"},
    "Group by the key": {"word": "Group by the key", "say": "Put the primary key in GROUP BY, so each person or game has its own group.", "eg": "GROUP BY g.game_id, g.title", "mark": "g.game_id"},
}

# Remember boxes, as approved by Mark (22 Dec 2026).
REM2 = {
    1: ["INNER JOIN keeps only the rows that match in both tables.",
        "JOIN and INNER JOIN mean the same thing.",
        "A row with no match is left out, and SQL does not warn you."],
    2: ["<code>orders AS o</code> lets you write <code>o.order_date</code>.",
        "Once a table has an alias, use the alias everywhere in that query.",
        "If both tables have the column, write the alias in front of it."],
    3: ["ON links the tables. WHERE chooses the rows.",
        "The order is FROM, INNER JOIN, ON, WHERE, ORDER BY.",
        "You can filter and sort by columns from either table."],
    4: ["With no ON, every row is paired with every row.",
        "SQLite gives no error, so check the number of rows.",
        "Joining orders to customers should give one row for each order.",
        "ON must compare the foreign key with the primary key it points to."],
    5: ["Join first, then group, then sort.",
        "Group by the key as well as the name, because names can repeat.",
        "INNER JOIN leaves out customers with no orders, so they never show as 0."],
    6: ["INNER JOIN needs ON to link the two tables.",
        "WHERE filters joined rows. HAVING filters groups.",
        "Check the number of rows before you trust the answer."],
}

# Numbers the text states, checked by --test: (query, number)
_OC = " FROM orders o JOIN customers c ON o.customer_id = c.customer_id "
_IG = " FROM order_items i JOIN games g ON i.game_id = g.game_id "
FACTS_SMALL = [
    ("SELECT COUNT(*) FROM orders", 60), ("SELECT COUNT(*) FROM customers", 25), ("SELECT COUNT(*) FROM games", 40), ("SELECT COUNT(*) FROM order_items", 150),
    ("SELECT COUNT(*)" + _OC, 60), ("SELECT COUNT(*)" + _IG, 150), ("SELECT COUNT(*) FROM orders JOIN customers", 1500), ("SELECT COUNT(*) FROM order_items JOIN games", 6000),
    ("SELECT c.first_name || c.last_name" + _OC + "WHERE o.order_id = 3", "QuinnTaylor"), ("SELECT customer_id FROM orders WHERE order_id = 3", 1),
    ("SELECT customer_id FROM customers WHERE first_name = 'Jack'", 13), ("SELECT COUNT(*) FROM orders WHERE customer_id = 13", 0),
    ("SELECT COUNT(DISTINCT c.customer_id)" + _OC, 24), ("SELECT COUNT(*) FROM order_items WHERE game_id = (SELECT game_id FROM games WHERE title = 'Lava Builder')", 0),
    ("SELECT COUNT(DISTINCT g.game_id)" + _IG, 39), ("SELECT c.first_name" + _OC + "WHERE o.order_id = 1", "Vera"), ("SELECT customer_id FROM orders WHERE order_id = 1", 16),
    ("SELECT COUNT(*)" + _OC + "WHERE c.city = 'Oakport'", 19), ("SELECT COUNT(*)" + _OC + "WHERE c.city = 'Oakport' AND o.order_date >= '2026-01-01'", 14),
    ("SELECT COUNT(*)" + _IG + "WHERE g.genre = 'Puzzle'", 28), ("SELECT COUNT(*)" + _IG + "WHERE i.quantity = 3", 19),
    ("SELECT COUNT(*) FROM orders o JOIN customers c ON o.order_id = c.customer_id", 25), ("SELECT c.first_name FROM orders o JOIN customers c ON o.order_id = c.customer_id WHERE o.order_id = 1", "Quinn"),
    ("SELECT COUNT(*) FROM order_items i JOIN games g ON i.item_id = g.game_id", 40), ("SELECT COUNT(*) FROM order_items i JOIN games g WHERE i.order_id = 7", 80),
    ("SELECT COUNT(*)" + _IG + "WHERE i.order_id = 7", 2), ("SELECT COUNT(*) FROM orders o JOIN order_items i ON o.order_id = i.order_id", 150),
]
FACTS_LARGE = [
    ("SELECT COUNT(*) FROM orders", 100000), ("SELECT COUNT(*) FROM customers", 20000),
    ("SELECT SUM(i.quantity)" + _IG + "WHERE g.genre = 'Racing'", 66271), ("SELECT SUM(i.quantity)" + _IG + "WHERE g.genre = 'Music'", 290),
    ("SELECT SUM(i.quantity)" + _IG + "WHERE g.title = 'Silver Run'", 403), ("SELECT COUNT(*) FROM customers WHERE first_name = 'Omar' AND last_name = 'Lopez'", 35),
    ("SELECT COUNT(*)" + _OC + "WHERE c.first_name = 'Omar' AND c.last_name = 'Lopez'", 187), ("SELECT MAX(n) FROM (SELECT COUNT(*) n FROM orders GROUP BY customer_id)", 18),
    ("SELECT COUNT(DISTINCT c.customer_id)" + _OC, 18147), ("SELECT COUNT(*) FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM orders)", 1853),
    ("SELECT COUNT(*) FROM (SELECT 1" + _OC + "GROUP BY c.city)", 9), ("SELECT COUNT(*)" + _OC + "WHERE c.city = 'Brookfield'", 12608),
    ("SELECT COUNT(*)" + _OC + "WHERE c.email = 'iris.ito5@example.com'", 18), ("SELECT SUM(i.quantity)" + _IG + "WHERE g.platform = 'Console'", 87297),
    ("SELECT SUM(i.quantity)" + _IG + "WHERE g.title = 'Neon Maze'", 378), ("SELECT COUNT(*) FROM (SELECT 1 FROM orders GROUP BY customer_id HAVING COUNT(*) >= 16)", 13),
    ("SELECT COUNT(*) FROM (SELECT 1" + _OC + "WHERE o.order_date LIKE '2025%' GROUP BY c.city HAVING COUNT(*) > 3200)", 2),
    ("SELECT COUNT(*) FROM (SELECT title FROM games GROUP BY title HAVING COUNT(*) > 1)", 0),
]

DBNOTE = "<p class=\"pc-dbnote\">This lesson uses the shop's <strong>big data set</strong>. If you have not downloaded it yet, press <strong>Download the data set</strong> above the editor (about 3 MB). Your browser keeps it, so you only download it once.</p>"

JN = uses("JOIN", "Uses JOIN", "Bring in the second table with <code>INNER JOIN</code>.")
ON = uses("ON", "Uses ON", "Link the two tables with <code>ON</code>.")
GB = uses("GROUP BY", "Uses GROUP BY", "Make the groups with <code>GROUP BY</code>.")

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "inner-join", "title": "INNER JOIN in Full",
 "summary": "Join two tables with INNER JOIN, see how each joined row is made, and find out what happens to rows with no match.",
 "steps": [
  {"type": "learn", "title": "Two rows become one",
   "html": "<p>In SQL Basic you met <code>JOIN</code>, which puts two tables side by side. Its full name is <strong>INNER JOIN</strong>.</p><!--term-->"
           "<p>Look at order 3. It holds customer_id 1, but no name. In the customers table, customer 1 is Quinn Taylor. INNER JOIN finds that match and makes one <strong>joined row</strong> from the two rows.</p><!--term-->",
   "terms": [T2["INNER JOIN"], T2["Joined row"]],
   "image": img("sql2-inner-join", ALT2["inner"]),
   "code": L("SELECT orders.order_id,", "  customers.first_name,", "  customers.last_name", "FROM orders", "INNER JOIN customers", "ON orders.customer_id", "  = customers.customer_id;"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>60 rows: one joined row for each of the 60 orders.</li><li>Take out the word <code>INNER</code> and run it again. The result is the same.</li></ul>",
   "cheat": [{"code": "FROM orders\nINNER JOIN customers\nON orders.customer_id\n  = customers.customer_id", "say": "Joins each order to its customer."}]},
  {"type": "quiz", "ask": "What is the difference between JOIN and INNER JOIN?",
   "options": ["There is no difference", "JOIN is faster", "INNER JOIN does not need ON", "JOIN works on one table only"], "answer": 0,
   "explain": "They mean the same thing. This course writes INNER JOIN, because Section 3 brings in another kind of join."},
  {"type": "learn", "title": "Rows with no match",
   "html": "<p>Jack Rossi is customer 13. He has joined the shop, but he has not ordered anything yet. No order holds the number 13.</p>"
           "<p>Jack is an <strong>unmatched row</strong>. INNER JOIN leaves him out, and it does not warn you.</p><!--term-->",
   "terms": [T2["Unmatched row"]],
   "image": img("sql2-unmatched", ALT2["unmatched"]),
   "code": L("SELECT customers.first_name,", "  orders.order_id", "FROM customers", "INNER JOIN orders", "ON customers.customer_id", "  = orders.customer_id", "WHERE customers.first_name", "  = 'Jack';"),
   "after": "<ul><li>Try it and press Run: no rows.</li><li>Change Jack to Vera and run it again. Now you see her orders.</li><li>The game Lava Builder has the same problem. Nobody has bought it, so it goes missing when you join order_items to games.</li></ul>",
   "cheat": [{"code": "INNER JOIN", "say": "Leaves out rows with no match in the other table."}],
   "remember": REM2[1]},
  {"type": "quiz", "predict": True, "ask": "Predict: there are 150 order lines and 40 games. Each order line is for one game. How many joined rows are there? Choose, then run the query to check.",
   "code": L("SELECT COUNT(*)", "FROM order_items", "INNER JOIN games", "ON order_items.game_id", "  = games.game_id;"),
   "options": ["150", "40", "190", "39"], "answer": 0,
   "explain": "Each order line matches one game, so there is one joined row for each of the 150 order lines."},
  {"type": "quiz", "ask": "True or false? INNER JOIN shows a customer who has no orders.",
   "options": ["True", "False"], "answer": 1,
   "explain": "INNER JOIN keeps only rows that match in both tables. A customer with no orders has no match, so the row is left out."},
  {"type": "fill", "ask": "Complete the join between order lines and games.",
   "code": L("SELECT games.title,", "  order_items.quantity", "FROM order_items", "[[INNER JOIN]] games", "[[ON]] order_items.game_id", "  = games.game_id;"),
   "extra": ["WHERE", "GROUP BY", "AND"],
   "explain": "INNER JOIN names the second table. ON says which two columns must match."},
  {"type": "code", "title": "Spot the bug: the wrong table",
   "html": "<p>This query should show the title of the game in every order line. It stops with an error. Press <strong>Run</strong>, read the yellow box, then fix the bug.</p>",
   "starter": L("SELECT games.title", "FROM order_items", "INNER JOIN customers", "ON order_items.game_id", "  = games.game_id;"),
   "hint": "The query needs the games table, but it joins a different one. Change the INNER JOIN line.",
   "checks": [same("Shows the title for all 150 order lines", "Join order_items to games and show the title."), JN, RUNS],
   "solution": L("SELECT games.title", "FROM order_items", "INNER JOIN games", "ON order_items.game_id", "  = games.game_id;")},
  {"type": "code", "title": "Your turn: what was in each order?",
   "html": "<p>Show the <strong>order_id</strong>, the game's <strong>title</strong> and the <strong>quantity</strong> for every order line.</p><ul><li>order_id and quantity are in order_items. The title is in games.</li><li>Match the two game_id columns.</li></ul>",
   "starter": L("-- What was in each order"),
   "hint": "FROM order_items, then INNER JOIN games, then ON order_items.game_id = games.game_id;",
   "checks": [cols(["order_id", "title", "quantity"]), same("Shows all 150 order lines", "Show the order_id, title and quantity for every order line."), JN, ON, RUNS],
   "solution": L("-- What was in each order", "SELECT order_items.order_id,", "  games.title,", "  order_items.quantity", "FROM order_items", "INNER JOIN games", "ON order_items.game_id", "  = games.game_id;")},
  {"type": "code", "title": "Your turn: where do orders come from?",
   "html": "<p>Show the <strong>order_date</strong> and the customer's <strong>city</strong> for every order.</p><ul><li>order_date is in orders. The city is in customers.</li></ul>",
   "starter": L("-- Date and city of each order"),
   "hint": "FROM orders, then INNER JOIN customers, then ON orders.customer_id = customers.customer_id;",
   "checks": [cols(["order_date", "city"]), same("Shows the date and city of all 60 orders", "Show the order_date and city for every order."), JN, ON, RUNS],
   "solution": L("-- Date and city of each order", "SELECT orders.order_date,", "  customers.city", "FROM orders", "INNER JOIN customers", "ON orders.customer_id", "  = customers.customer_id;")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "table-aliases", "title": "Short Table Names",
 "summary": "Give each table a short name with AS, use it all through the query, and fix the ambiguous column error.",
 "steps": [
  {"type": "learn", "title": "A short name for a table",
   "html": "<p>Joins have a lot of long names, such as <code>customers.customer_id</code>. You can give a table a short name, called a <strong>table alias</strong>.</p><!--term-->"
           "<p>Write <code>AS</code> and the short name after the table. People often use the first letter: <code>o</code> for orders, <code>c</code> for customers.</p>",
   "terms": [T2["Table alias"]],
   "image": img("sql2-table-alias", ALT2["alias"]),
   "code": L("SELECT o.order_id,", "  c.first_name,", "  c.last_name", *end(OC)),
   "after": "<ul><li>Try it and press Run: the same 60 rows as before, with less typing.</li><li>SELECT uses <code>o</code> and <code>c</code> before the lines that name them. That is fine, because SQL reads the whole query first.</li></ul>",
   "cheat": [{"code": "FROM orders AS o\nINNER JOIN customers AS c", "say": "Short names: o for orders, c for customers."}]},
  {"type": "learn", "title": "Use the short name everywhere",
   "html": "<p>Once a table has an alias, its full name no longer works in front of a column in that query. This query mixes the two, so it stops with an error.</p>"
           "<p>The alias lasts for one query only. The table itself keeps its name.</p>",
   "code": L("SELECT orders.order_id,", "  c.first_name", *end(OC)),
   "after": "<ul><li>Try it and press Run. Read the yellow box.</li><li>Change <code>orders.order_id</code> to <code>o.order_id</code> and run it again.</li></ul>",
   "cheat": [{"code": "o.order_id", "say": "After orders AS o, write o. and not orders."}]},
  {"type": "quiz", "ask": "A query has the line FROM games AS g. How do you write the title column?",
   "options": ["g.title", "games.title", "title.g", "AS title"], "answer": 0,
   "explain": "The table is now called g in this query, so write g, a dot, then the column."},
  {"type": "learn", "title": "Which customer_id?",
   "html": "<p>Both tables have a column called customer_id. If you write only <code>customer_id</code>, SQL cannot tell which one you mean. It is an <strong>ambiguous column</strong>, and the query stops with an error.</p><!--term-->"
           "<p>Put the alias in front to fix it. Columns found in only one table, such as city, work without it, but the alias makes the query easier to read.</p>",
   "terms": [T2["Ambiguous column"]],
   "code": L("SELECT customer_id,", "  c.city", *end(OC)),
   "after": "<ul><li>Try it and press Run. The yellow box says two tables have this column.</li><li>Change <code>customer_id</code> to <code>c.customer_id</code> in the first line and run it again.</li></ul>",
   "cheat": [{"code": "c.customer_id", "say": "The alias shows which table the column comes from."}],
   "remember": REM2[2]},
  {"type": "quiz", "predict": True, "ask": "Predict: order_items and games both have a column called game_id. What will this query do? Choose, then run it to check.",
   "code": L("SELECT game_id, g.title", *end(IG)),
   "options": ["Stop with an error", "Show 150 rows", "Show 40 rows", "Show the game_id column twice"], "answer": 0,
   "explain": "game_id is in both tables, so it is ambiguous. Write i.game_id or g.game_id."},
  {"type": "fill", "ask": "Complete the query with the short names.",
   "code": L("SELECT [[g]].title,", "  [[i]].quantity", "FROM order_items [[AS]] i", "INNER JOIN games AS g", "ON i.game_id = g.game_id;"),
   "extra": ["games", "ON", "o"],
   "explain": "order_items is called i and games is called g. The title is in games, and the quantity is in order_items."},
  {"type": "code", "title": "Spot the bug: two names for one table",
   "html": "<p>This query should show the title and price of the game in every order line. It stops with an error. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT g.title, games.price", *end(IG)),
   "hint": "The games table is called g in this query. Use g in front of price too.",
   "checks": [same("Shows the title and price for all 150 order lines", "Show the title and price from games, using the short name g."), JN, RUNS],
   "solution": L("SELECT g.title, g.price", *end(IG))},
  {"type": "code", "title": "Your turn: make it shorter",
   "html": "<p>This query works, but it is long. Give the tables the short names <strong>o</strong> and <strong>c</strong>, and use them all through the query.</p><ul><li>The result stays the same.</li></ul>",
   "starter": L("SELECT orders.order_id,", "  customers.city", "FROM orders", "INNER JOIN customers", "ON orders.customer_id", "  = customers.customer_id;"),
   "hint": "FROM orders AS o, then INNER JOIN customers AS c. Then change every orders. to o. and every customers. to c.",
   "checks": [same("Shows the order_id and city of all 60 orders", "The result should still show the order_id and city for every order."),
              uses("orders AS o", "Uses orders AS o", "Give orders its short name with <code>orders AS o</code>."),
              uses("customers AS c", "Uses customers AS c", "Give customers its short name with <code>customers AS c</code>."), RUNS],
   "solution": L("SELECT o.order_id, c.city", *end(OC))},
  {"type": "code", "title": "Your turn: platform of each order line",
   "html": "<p>Show the <strong>order_id</strong>, the game's <strong>title</strong> and its <strong>platform</strong> for every order line.</p><ul><li>Call order_items <code>i</code> and games <code>g</code>.</li></ul>",
   "starter": L("-- Platform of each order line"),
   "hint": "FROM order_items AS i, INNER JOIN games AS g, ON i.game_id = g.game_id;",
   "checks": [cols(["order_id", "title", "platform"]), same("Shows all 150 order lines", "Show the order_id, title and platform for every order line."), JN,
              uses("AS", "Uses AS twice", "Give both tables a short name with <code>AS</code>.", n=2), RUNS],
   "solution": L("-- Platform of each order line", "SELECT i.order_id, g.title,", "  g.platform", *end(IG))},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "join-where-order-by", "title": "JOIN with WHERE and ORDER BY",
 "summary": "Filter and sort joined rows using columns from either table, and learn the difference between ON and WHERE.",
 "steps": [
  {"type": "learn", "title": "ON links, WHERE chooses",
   "html": "<p>The test after ON is the <strong>join condition</strong>. It says how the two tables fit together.</p><!--term-->"
           "<p>The test after WHERE is a <strong>row filter</strong>. It chooses which joined rows to keep. WHERE goes after the ON line.</p><!--term-->",
   "terms": [T2["Join condition"], T2["Row filter"]],
   "image": img("sql2-on-where", ALT2["onwhere"]),
   "code": L("SELECT o.order_id, c.city", *OC, "WHERE c.city = 'Oakport';"),
   "after": "<ul><li>Try it and press Run: 19 of the 60 orders come from Oakport.</li><li>The city is in customers, but it filters the orders. That is what a join lets you do.</li></ul>",
   "cheat": [{"code": "WHERE c.city = 'Oakport'", "say": "Filters the joined rows. Goes after ON."}]},
  {"type": "quiz", "ask": "Which part of a query says how two tables fit together?",
   "options": ["ON", "WHERE", "ORDER BY", "SELECT"], "answer": 0,
   "explain": "ON holds the join condition. WHERE then chooses which joined rows to keep."},
  {"type": "learn", "title": "Test both tables at once",
   "html": "<p>WHERE can use columns from both tables. Join the tests with AND.</p><p>This query looks for Oakport orders from 2026. The city comes from customers, and the date comes from orders.</p>",
   "code": L("SELECT o.order_id,", "  o.order_date, c.city", *OC, "WHERE c.city = 'Oakport'", "AND o.order_date", "  >= '2026-01-01';"),
   "after": "<ul><li>Try it and press Run: 14 rows.</li><li>Take out the two AND lines and run it again: 19 rows. Remember to put a semicolon at the end.</li></ul>",
   "cheat": [{"code": "WHERE c.city = 'Oakport'\nAND o.order_date\n  >= '2026-01-01'", "say": "One test for each table, joined with AND."}]},
  {"type": "learn", "title": "Sort by either table",
   "html": "<p>ORDER BY goes last, just as before. You can sort by a column from either table, and you can use LIMIT to keep the first few rows.</p>",
   "code": L("SELECT c.first_name,", "  c.last_name,", "  o.order_date", *OC, "ORDER BY o.order_date DESC", "LIMIT 5;"),
   "after": "<ul><li>Try it and press Run: the 5 newest orders, with names.</li><li>Change the ORDER BY line to <code>ORDER BY c.last_name</code> and run it again.</li></ul>",
   "cheat": [{"code": "ON ...\nWHERE ...\nORDER BY ...", "say": "The order after a join: ON, WHERE, ORDER BY."}],
   "remember": REM2[3]},
  {"type": "quiz", "predict": True, "ask": "Predict: which title is in the first row? Choose, then run the query to check.",
   "code": L("SELECT g.title, i.quantity", *IG, "WHERE i.order_id = 7", "ORDER BY g.title;"),
   "options": ["Garden Club", "Lava Pilots", "Space Racer", "Lava Builder"], "answer": 0,
   "explain": "Order 7 has two games, Lava Pilots and Garden Club. ORDER BY g.title puts them in A to Z order, so Garden Club is first."},
  {"type": "fill", "ask": "Complete the query for the Puzzle games that were ordered.",
   "code": L("SELECT g.title, i.quantity", "FROM order_items AS i", "INNER JOIN games AS g", "[[ON]] i.game_id = g.game_id", "[[WHERE]] g.genre = 'Puzzle';"),
   "extra": ["HAVING", "ORDER BY", "AS"],
   "explain": "ON links the tables. WHERE then keeps the 28 order lines for Puzzle games."},
  {"type": "code", "title": "Spot the bug: lines in the wrong order",
   "html": "<p>This query should show the orders from <strong>Hillcrest</strong>. It stops with an error. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT o.order_id, c.city", "FROM orders AS o", "WHERE c.city = 'Hillcrest'", "INNER JOIN customers AS c", "ON o.customer_id", "  = c.customer_id;"),
   "hint": "Finish the join first. Move the WHERE line to the end, and move the semicolon too.",
   "checks": [same("Shows the 11 orders from Hillcrest", "Show the order_id and city for the Hillcrest orders."), uses("WHERE", "Uses WHERE", "Choose the city with <code>WHERE</code>."), JN, RUNS],
   "solution": L("SELECT o.order_id, c.city", *OC, "WHERE c.city = 'Hillcrest';")},
  {"type": "code", "title": "Your turn: three copies",
   "html": "<p>Which games were bought <strong>3 copies</strong> at a time? Show the <strong>title</strong> and <strong>platform</strong> for each order line with a quantity of 3.</p><ul><li>Sort by title, A to Z.</li><li>Some games appear twice, because two orders had 3 copies.</li></ul>",
   "starter": L("-- Three copies at a time"),
   "hint": "Join order_items to games, then WHERE i.quantity = 3, then ORDER BY g.title;",
   "checks": [same("Shows the 19 order lines, A to Z", "Show the title and platform where the quantity is 3, sorted by title.", order=True), rows(19, "Finds 19 rows", "There are 19 order lines with a quantity of 3."), JN, RUNS],
   "solution": L("-- Three copies at a time", "SELECT g.title, g.platform", *IG, "WHERE i.quantity = 3", "ORDER BY g.title;")},
  {"type": "code", "title": "Your turn: Seaview orders",
   "html": "<p>Show the <strong>order_date</strong> and the customer's <strong>last_name</strong> for every order from <strong>Seaview</strong>, with the newest first.</p>",
   "starter": L("-- Seaview orders"),
   "hint": "Join orders to customers, then WHERE c.city = 'Seaview', then ORDER BY o.order_date DESC;",
   "checks": [cols(["order_date", "last_name"]), same("Shows the 11 Seaview orders, newest first", "Show the order_date and last_name for the Seaview orders, newest first.", order=True), JN, RUNS],
   "solution": L("-- Seaview orders", "SELECT o.order_date,", "  c.last_name", *OC, "WHERE c.city = 'Seaview'", "ORDER BY o.order_date DESC;")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "the-forgotten-on", "title": "The Forgotten ON",
 "summary": "See why a join can give far too many rows, or the wrong names, and use a row check to catch it.",
 "steps": [
  {"type": "learn", "title": "Every row with every row",
   "html": "<p>What happens if you forget the ON line? SQL has no rule for matching, so it pairs <strong>every</strong> order with <strong>every</strong> customer. This is a <strong>cross join</strong>.</p><!--term-->"
           "<p>There are 60 orders and 25 customers, and 60 x 25 is 1,500. Most of those rows are nonsense, because they pair an order with someone who did not place it.</p>",
   "terms": [T2["Cross join"]],
   "image": img("sql2-cross-join", ALT2["cross"]),
   "code": L("SELECT o.order_id,", "  c.first_name", "FROM orders AS o", "INNER JOIN customers AS c", "ORDER BY o.order_id;"),
   "after": "<ul><li>Try it and press Run: 1,500 rows, and no error.</li><li>Look at the first rows. Order 1 is there 25 times, once for each customer.</li><li>On the big data set this mistake would try to make 2,000,000,000 rows.</li></ul>",
   "cheat": [{"code": "60 x 25 = 1,500", "say": "Too many rows? Look for a missing ON."}]},
  {"type": "quiz", "predict": True, "ask": "Predict: there are 150 order lines and 40 games, and there is no ON line. How many rows will the join make? Choose, then run the query to check.",
   "code": L("SELECT COUNT(*)", "FROM order_items AS i", "INNER JOIN games AS g;"),
   "options": ["6,000", "150", "190", "40"], "answer": 0,
   "explain": "150 x 40 is 6,000. With the right ON line, the answer would be 150."},
  {"type": "learn", "title": "The wrong key",
   "html": "<p>An ON line can be there and still be wrong. This one compares the <strong>order</strong> number with the <strong>customer</strong> number. They are both whole numbers, so SQL finds matches, but the matches mean nothing.</p><!--term-->"
           "<p>The right ON line compares a foreign key with the primary key it points to: <code>o.customer_id = c.customer_id</code>.</p>",
   "terms": [T2["Wrong key"]],
   "code": L("SELECT o.order_id,", "  c.first_name", "FROM orders AS o", "INNER JOIN customers AS c", "ON o.order_id", "  = c.customer_id;"),
   "after": "<ul><li>Try it and press Run: 25 rows, and no error.</li><li>It says Quinn placed order 1. Change <code>o.order_id</code> in the ON line to <code>o.customer_id</code> and run it again. Order 1 belongs to Vera.</li></ul>",
   "cheat": [{"code": "ON o.customer_id\n  = c.customer_id", "say": "Foreign key = the primary key it points to."}]},
  {"type": "learn", "title": "Do a row check",
   "html": "<p>SQL will not tell you about these two mistakes, so check for yourself. A <strong>row check</strong> takes a few seconds.</p><!--term-->"
           "<ol><li>Ask what one row of the result should be. Here, it is one order.</li><li>Ask how many of those there are. There are 60 orders.</li><li>Count the joined rows. If the number is not 60, look at the ON line.</li></ol>",
   "terms": [T2["Row check"]],
   "code": L("SELECT COUNT(*)", *end(OC)),
   "after": "<ul><li>Try it and press Run: 60. The join is good.</li><li>1,500 would mean that ON is missing. 25 would mean that it uses the wrong key.</li></ul>",
   "cheat": [{"code": "SELECT COUNT(*)", "say": "Count the joined rows before you trust them."}],
   "remember": REM2[4]},
  {"type": "quiz", "ask": "You join 60 orders to their customers and get 1,500 rows. What is the most likely mistake?",
   "options": ["The ON line is missing", "The table is empty", "There is no ORDER BY", "Some customers have no city"], "answer": 0,
   "explain": "60 x 25 is 1,500, so every order was paired with every customer. Add the ON line."},
  {"type": "fill", "ask": "Complete the ON line. Match the foreign key to the primary key.",
   "code": L("SELECT g.title, i.quantity", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.[[game_id]] = g.[[game_id]];"),
   "extra": ["item_id", "order_id", "title"],
   "explain": "i.game_id is the foreign key. It points to g.game_id, the primary key of games."},
  {"type": "code", "title": "Spot the bug: 80 rows for one order",
   "html": "<p>This query should show the games in <strong>order 7</strong>, which has only 2 order lines. It shows 80 rows. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT g.title, i.quantity", "FROM order_items AS i", "INNER JOIN games AS g", "WHERE i.order_id = 7;"),
   "hint": "2 order lines x 40 games is 80. Add ON i.game_id = g.game_id before WHERE.",
   "checks": [same("Shows the 2 games in order 7", "Show the title and quantity for the games in order 7."), rows(2, "Finds 2 rows", "Order 7 has 2 order lines, so there should be 2 rows."), ON, RUNS],
   "solution": L("SELECT g.title, i.quantity", *IG, "WHERE i.order_id = 7;")},
  {"type": "code", "title": "Spot the bug: the wrong key",
   "html": "<p>This query should show the title for all <strong>150</strong> order lines. It shows only 40 rows, and the titles are wrong. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT i.item_id, g.title", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.item_id = g.game_id;"),
   "hint": "item_id is the number of the order line, not the number of the game. Which column in order_items points to games?",
   "checks": [same("Shows the right title for all 150 order lines", "Match i.game_id with g.game_id."), rows(150, "Finds 150 rows", "There should be one row for each of the 150 order lines."), RUNS],
   "solution": L("SELECT i.item_id, g.title", *end(IG))},
  {"type": "code", "title": "Your turn: do a row check",
   "html": "<p>Join <strong>orders</strong> to <strong>order_items</strong> and count the joined rows. Show one number.</p><ul><li>Work out the answer you expect first. One joined row is one order line.</li><li>Both tables have a column called order_id.</li></ul>",
   "starter": L("-- Row check"),
   "hint": "SELECT COUNT(*), FROM orders AS o, INNER JOIN order_items AS i, ON o.order_id = i.order_id;",
   "checks": [same("Shows 150, one for each order line", "Match o.order_id with i.order_id, then count the rows."), JN, ON, RUNS],
   "solution": L("-- Row check", "SELECT COUNT(*)", "FROM orders AS o", "INNER JOIN order_items AS i", "ON o.order_id = i.order_id;")},
 ]})

# ---------- Lesson 5 (big data set) ----------
lessons.append({"id": "join-group-by", "title": "JOIN with GROUP BY", "db": "shop-large",
 "summary": "Join two tables and then group the rows, find the best-selling games by title, and avoid mixing up people with the same name.",
 "steps": [
  {"type": "learn", "title": "Join, then group",
   "html": "<p>How many copies has the shop sold in each genre? The quantity is in order_items. The genre is in games. So join the tables first, then group the joined rows.</p>"
           "<p>Each group is a <strong>joined group</strong>. SUM adds up the copies in it.</p><!--term-->" + DBNOTE,
   "terms": [T2["Joined group"]],
   "image": img("sql2-join-group", ALT2["group"]),
   "code": L("SELECT g.genre,", "  SUM(i.quantity) AS sold", *IG, "GROUP BY g.genre", "ORDER BY sold DESC;"),
   "after": "<ul><li>Try it and press Run.</li><li>7 rows. Racing is first with 66,271 copies.</li><li>Music is last with 290, because the shop has only one Music game.</li></ul>",
   "cheat": [{"code": "ON i.game_id = g.game_id\nGROUP BY g.genre", "say": "Join first, then group the joined rows."}]},
  {"type": "learn", "title": "Best sellers, with titles",
   "html": "<p>In Section 1 you found the best-selling games, but you could only see each game_id. A join adds the title.</p>"
           "<p><strong>Group by the key</strong>, <code>g.game_id</code>, so that each game has its own group. Put <code>g.title</code> in GROUP BY too, because it is in SELECT.</p><!--term-->",
   "terms": [T2["Group by the key"]],
   "code": L("SELECT g.title,", "  SUM(i.quantity) AS sold", *IG, "GROUP BY g.game_id, g.title", "ORDER BY sold DESC", "LIMIT 5;"),
   "after": "<ul><li>Try it and press Run.</li><li>Silver Run is the best seller, with 403 copies.</li></ul>",
   "cheat": [{"code": "GROUP BY g.game_id, g.title", "say": "One group for each game, with its title."}]},
  {"type": "learn", "title": "The same-name trap",
   "html": "<p>Who has placed the most orders? This query groups by name, and Omar Lopez comes first with 187 orders.</p>"
           "<p>But that is not one person. The shop has <strong>35</strong> customers called Omar Lopez, and the query has mixed them together. This is the <strong>same-name trap</strong>.</p><!--term-->",
   "terms": [T2["Same-name trap"]],
   "image": img("sql2-same-name", ALT2["samename"]),
   "code": L("SELECT c.first_name,", "  c.last_name,", "  COUNT(*) AS total", *OC, "GROUP BY c.first_name,", "  c.last_name", "ORDER BY total DESC", "LIMIT 5;"),
   "after": "<ul><li>Try it and press Run: 187 orders for Omar Lopez.</li><li>Change <code>GROUP BY c.first_name,</code> to <code>GROUP BY c.customer_id, c.first_name,</code> and run it again.</li><li>Now each customer has a group of their own. The most orders is 18.</li></ul>",
   "cheat": [{"code": "GROUP BY c.customer_id,\n  c.first_name,\n  c.last_name", "say": "One group for each customer, even if names repeat."}]},
  {"type": "learn", "title": "Who is missing?",
   "html": "<p>The big data set has 20,000 customers. How many of them are in the join?</p><p>INNER JOIN leaves out customers with no orders. You will never see a customer with a total of 0. They are simply not there.</p>",
   "code": L("SELECT COUNT(DISTINCT", "  c.customer_id)", *end(OC)),
   "after": "<ul><li>Try it and press Run: 18,147 customers.</li><li>The other 1,853 have no orders.</li><li>Section 3 shows a join that keeps them.</li></ul>",
   "cheat": [{"code": "COUNT(DISTINCT c.customer_id)", "say": "How many different customers are in the join."}],
   "remember": REM2[5]},
  {"type": "quiz", "predict": True, "ask": "Predict: customers live in 8 cities, and some have no city. How many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT c.city, COUNT(*)", *OC, "GROUP BY c.city;"),
   "options": ["9", "8", "1", "100,000"], "answer": 0,
   "explain": "There is one row for each of the 8 cities, and one NULL group for orders from customers with no city."},
  {"type": "quiz", "ask": "Why should you group customers by customer_id as well as by name?",
   "options": ["Two customers can have the same name", "Names cannot go in GROUP BY", "It sorts the names from A to Z", "It adds customers with no orders"], "answer": 0,
   "explain": "Only the primary key is different for every customer. Names can repeat, so grouping by name alone can mix people together."},
  {"type": "fill", "ask": "Complete the query for the copies sold on each platform.",
   "code": L("SELECT g.platform,", "  [[SUM]](i.quantity)", "FROM order_items AS i", "INNER JOIN games AS g", "ON i.game_id = g.game_id", "GROUP BY [[g.platform]];"),
   "extra": ["COUNT", "i.quantity", "g.title"],
   "explain": "SUM adds up the copies. GROUP BY g.platform gives one total for each platform."},
  {"type": "code", "title": "Spot the bug: the best customers",
   "html": "<p>This query should show the <strong>5 customers</strong> with the most orders. It has fallen into the same-name trap. Press <strong>Run</strong>, then fix the bug.</p><ul><li>Keep the same three columns in the result.</li></ul>",
   "starter": L("SELECT c.first_name,", "  c.last_name,", "  COUNT(*) AS total", *OC, "GROUP BY c.first_name,", "  c.last_name", "ORDER BY total DESC", "LIMIT 5;"),
   "hint": "Add c.customer_id, to the start of the GROUP BY list.",
   "checks": [same("Shows the 5 customers with 17 or 18 orders", "Give each customer their own group: add c.customer_id to GROUP BY."), GB, JN, RUNS],
   "solution": L("SELECT c.first_name,", "  c.last_name,", "  COUNT(*) AS total", *OC, "GROUP BY c.customer_id,", "  c.first_name,", "  c.last_name", "ORDER BY total DESC", "LIMIT 5;")},
  {"type": "code", "title": "Your turn: orders from each city",
   "html": "<p>Show each <strong>city</strong> and the number of orders placed by its customers, with the biggest first.</p><ul><li>Leave out customers with no city.</li></ul>",
   "starter": L("-- Orders from each city"),
   "hint": "Join orders to customers, then WHERE c.city IS NOT NULL, then GROUP BY c.city, then ORDER BY total DESC;",
   "checks": [same("Shows the 8 cities, biggest first", "Show each city and its number of orders, biggest first, without the NULL group.", order=True), rows(8, "Finds 8 rows", "There should be one row for each of the 8 cities."), JN, GB, RUNS],
   "solution": L("-- Orders from each city", "SELECT c.city,", "  COUNT(*) AS total", *OC, "WHERE c.city IS NOT NULL", "GROUP BY c.city", "ORDER BY total DESC;")},
  {"type": "code", "title": "Your turn: the top Racing games",
   "html": "<p>Which <strong>Racing</strong> games have sold the most copies? Show the <strong>title</strong> and the total for the <strong>top 5</strong>.</p><ul><li>Group by the key and the title.</li><li>Put the biggest total first.</li></ul>",
   "starter": L("-- Top 5 Racing games"),
   "hint": "WHERE g.genre = 'Racing', then GROUP BY g.game_id, g.title, then ORDER BY sold DESC, then LIMIT 5;",
   "checks": [same("Shows the 5 best-selling Racing games", "Add up the quantity for each Racing game, biggest first, and keep 5 rows.", order=True), JN, GB, RUNS],
   "solution": L("-- Top 5 Racing games", "SELECT g.title,", "  SUM(i.quantity) AS sold", *IG, "WHERE g.genre = 'Racing'", "GROUP BY g.game_id, g.title", "ORDER BY sold DESC", "LIMIT 5;")},
 ]})

# ---------- Lesson 6 (big data set) ----------
WB = "Who Bought What?"
lessons.append({"id": "section-2-quiz-and-project", "title": "Section 2 Quiz and Project", "db": "shop-large",
 "summary": "Check what you know about joining two tables, then solve the six jobs in Who Bought What.",
 "steps": [
  {"type": "learn", "title": "Section 2 review",
   "html": "<p>Time to check what you have learned in Section 2.</p><ol><li>Answer eight quiz questions.</li><li>Complete two queries by filling in the gaps.</li><li>Do the section project: Who Bought What?</li></ol><p>Look at the picture to remember what ON and WHERE do.</p>" + DBNOTE,
   "image": img("sql2-on-where", ALT2["onwhere"]), "remember": REM2[6]},
  {"type": "quiz", "ask": "What does INNER JOIN keep?",
   "options": ["Rows that match in both tables", "Every row from the first table", "Every row from both tables", "Rows with no match"], "answer": 0,
   "explain": "A row is kept only if it has a match in the other table."},
  {"type": "quiz", "ask": "True or false? JOIN and INNER JOIN give the same result.",
   "options": ["True", "False"], "answer": 0, "explain": "INNER JOIN is the full name. JOIN on its own means the same thing."},
  {"type": "quiz", "ask": "After FROM orders AS o, which one is correct?",
   "options": ["o.order_date", "orders.order_date", "order_date.o", "AS.order_date"], "answer": 0,
   "explain": "Once a table has an alias, use the alias in front of its columns."},
  {"type": "quiz", "ask": "What does the error \"ambiguous column\" mean?",
   "options": ["Both tables have a column with that name", "The column does not exist", "The column is empty", "The column holds text, not numbers"], "answer": 0,
   "explain": "SQL cannot tell which table you mean. Put the table name or alias in front of the column."},
  {"type": "quiz", "ask": "Where does WHERE go in a query with a join?",
   "options": ["After ON", "Before FROM", "Between INNER JOIN and ON", "After ORDER BY"], "answer": 0,
   "explain": "The order is FROM, INNER JOIN, ON, WHERE, ORDER BY."},
  {"type": "quiz", "ask": "You join 10 orders to 5 customers and forget ON. How many rows do you get?",
   "options": ["50", "10", "15", "5"], "answer": 0, "explain": "Every order is paired with every customer: 10 x 5 is 50."},
  {"type": "quiz", "ask": "Which ON line links an order to its customer?",
   "options": ["ON o.customer_id = c.customer_id", "ON o.order_id = c.customer_id", "ON o.order_date = c.joined", "ON o.order_id = c.city"], "answer": 0,
   "explain": "The foreign key o.customer_id points to the primary key c.customer_id."},
  {"type": "quiz", "ask": "True or false? Grouping by first name and last name always gives one group for each person.",
   "options": ["True", "False"], "answer": 1, "explain": "Different people can share a name. Add the primary key to GROUP BY."},
  {"type": "fill", "ask": "Complete the query that lists orders with the customer's city.",
   "code": L("SELECT o.order_id, c.city", "FROM orders AS o", "[[INNER JOIN]] customers AS c", "ON o.[[customer_id]]", "  = c.customer_id", "LIMIT 10;"),
   "extra": ["ORDER BY", "order_id", "WHERE"], "explain": "INNER JOIN brings in customers. customer_id in orders is the foreign key."},
  {"type": "fill", "ask": "Complete the query for the copies sold of each game.",
   "code": L("SELECT g.title,", "  SUM(i.quantity)", "FROM order_items AS i", "INNER JOIN games AS g", "[[ON]] i.game_id = g.game_id", "GROUP BY [[g.game_id]], g.title;"),
   "extra": ["WHERE", "i.item_id", "HAVING"], "explain": "ON links the tables. Grouping by the key gives each game its own group."},
  {"type": "code", "title": f"{WB} 1 of 6: the newest orders", "project": True,
   "html": "<p>Your project is to answer six questions for the shop owner. Each one needs two tables.</p><p>Show the <strong>5 newest orders</strong>: the <strong>order_id</strong>, <strong>order_date</strong>, <strong>first_name</strong> and <strong>last_name</strong>.</p><ul><li>Put the newest date first.</li><li>Use order_id as the tie-breaker, biggest first.</li></ul>",
   "starter": L("-- Job 1: newest orders"),
   "hint": "Join orders to customers, then ORDER BY o.order_date DESC, o.order_id DESC, then LIMIT 5;",
   "checks": [cols(["order_id", "order_date", "first_name", "last_name"]), same("Shows the 5 newest orders with names", "Show the 5 newest orders, newest first, then by order_id, biggest first.", order=True), JN, RUNS],
   "solution": L("-- Job 1: newest orders", "SELECT o.order_id,", "  o.order_date,", "  c.first_name,", "  c.last_name", *OC, "ORDER BY o.order_date DESC,", "  o.order_id DESC", "LIMIT 5;")},
  {"type": "code", "title": f"{WB} 2 of 6: one customer's orders", "project": True,
   "html": "<p>A customer has emailed the shop to ask for a list of her orders. Her email is <code>iris.ito5@example.com</code>.</p><p>Show the <strong>order_id</strong> and <strong>order_date</strong> of all her orders, with the <strong>oldest first</strong>.</p><ul><li>Two orders have the same date. Use order_id as the tie-breaker, smallest first.</li></ul>",
   "starter": L("-- Job 2: one customer"),
   "hint": "The email is in customers. Join the tables, then WHERE c.email = 'iris.ito5@example.com', then ORDER BY o.order_date, o.order_id;",
   "checks": [cols(["order_id", "order_date"]), same("Shows her 18 orders, oldest first", "Show the order_id and order_date for this email, oldest first, then by order_id.", order=True), JN, RUNS],
   "solution": L("-- Job 2: one customer", "SELECT o.order_id,", "  o.order_date", *OC, "WHERE c.email", "  = 'iris.ito5@example.com'", "ORDER BY o.order_date,", "  o.order_id;")},
  {"type": "code", "title": f"{WB} 3 of 6: copies on each platform", "project": True,
   "html": "<p>How many <strong>copies</strong> have been sold on <strong>each platform</strong>? Show the platform and the total, with the biggest first.</p>",
   "starter": L("-- Job 3: platforms"),
   "hint": "Join order_items to games, then SUM(i.quantity) AS sold, then GROUP BY g.platform, then ORDER BY sold DESC;",
   "checks": [same("Shows the 4 platforms, biggest first", "Add up the quantity for each platform, biggest first.", order=True), JN, GB, RUNS],
   "solution": L("-- Job 3: platforms", "SELECT g.platform,", "  SUM(i.quantity) AS sold", *IG, "GROUP BY g.platform", "ORDER BY sold DESC;")},
  {"type": "code", "title": f"{WB} 4 of 6: the top Puzzle games", "project": True,
   "html": "<p>The owner wants a poster of the <strong>5 best-selling Puzzle games</strong>. Show the <strong>title</strong> and the number of copies sold.</p><ul><li>Group by the key and the title.</li><li>Put the biggest total first, and use game_id as the tie-breaker, smallest first.</li></ul>",
   "starter": L("-- Job 4: top Puzzle games"),
   "hint": "WHERE g.genre = 'Puzzle', then GROUP BY g.game_id, g.title, then ORDER BY sold DESC, g.game_id, then LIMIT 5;",
   "checks": [same("Shows the 5 best-selling Puzzle games", "Add up the copies of each Puzzle game, biggest first, then by game_id, and keep 5 rows.", order=True), JN, GB, RUNS],
   "solution": L("-- Job 4: top Puzzle games", "SELECT g.title,", "  SUM(i.quantity) AS sold", *IG, "WHERE g.genre = 'Puzzle'", "GROUP BY g.game_id, g.title", "ORDER BY sold DESC,", "  g.game_id", "LIMIT 5;")},
  {"type": "code", "title": f"{WB} 5 of 6: busy cities in 2025", "project": True,
   "html": "<p>Which cities had <strong>more than 3,200 orders</strong> in <strong>2025</strong>? Show the city and the number of orders.</p><ul><li>One test is for rows, and the other is for groups.</li></ul>",
   "starter": L("-- Job 5: busy cities"),
   "hint": "WHERE o.order_date LIKE '2025%', then GROUP BY c.city, then HAVING COUNT(*) > 3200;",
   "checks": [same("Shows the 2 busiest cities of 2025", "Count the 2025 orders for each city, and keep the cities with more than 3200."), uses("HAVING", "Uses HAVING", "Test the groups with <code>HAVING</code>."), JN, GB, RUNS],
   "solution": L("-- Job 5: busy cities", "SELECT c.city, COUNT(*)", *OC, "WHERE o.order_date", "  LIKE '2025%'", "GROUP BY c.city", "HAVING COUNT(*) > 3200;")},
  {"type": "code", "title": f"{WB} 6 of 6: thank-you cards", "project": True,
   "html": "<p>In Section 1 you found loyal customers by number. Now the owner needs their names for the cards.</p><p>Show the <strong>first_name</strong>, <strong>last_name</strong> and number of orders for every customer with <strong>16 or more orders</strong>.</p><ul><li>Look out for the same-name trap.</li><li>Put the most orders first, and use customer_id as the tie-breaker, smallest first.</li><li>Well done: that finishes the project!</li></ul>",
   "starter": L("-- Job 6: thank-you cards"),
   "hint": "GROUP BY c.customer_id, c.first_name, c.last_name, then HAVING COUNT(*) >= 16, then ORDER BY total DESC, c.customer_id;",
   "checks": [same("Shows the 13 customers with 16 or more orders", "Group by customer_id and name, keep 16 or more orders, most orders first, then by customer_id.", order=True), uses("HAVING", "Uses HAVING", "Test the groups with <code>HAVING</code>."), JN, RUNS],
   "solution": L("-- Job 6: thank-you cards", "SELECT c.first_name,", "  c.last_name,", "  COUNT(*) AS total", *OC, "GROUP BY c.customer_id,", "  c.first_name,", "  c.last_name", "HAVING COUNT(*) >= 16", "ORDER BY total DESC,", "  c.customer_id;")},
 ]})

ERRORS_ON_PURPOSE = {("table-aliases", "Use the short name everywhere"), ("table-aliases", "Which customer_id?")}   # examples that show an error


def test():
    """make_sql_section3.py test() (marks like js/sql-run.js), once for each data set. Also runs every example in a learn step."""
    bad, real = 0, s3.big_db
    for name, get, facts in (("shop-small", small_db, FACTS_SMALL), ("shop-large", real, FACTS_LARGE)):
        s3.big_db, s3.FACTS = get, facts
        s3.lessons = [les for les in lessons if les.get("db", "shop-small") == name]
        bad += s3.test() or 0
        db = get()
        for les in s3.lessons:
            for st in les["steps"]:
                if st["type"] == "learn" and st.get("code"):
                    try:
                        r = db.execute("\n".join(st["code"])).fetchall()
                        print("  example", les["id"], "->", len(r), r[:3])
                        failed = False
                    except sqlite3.Error as e:
                        print("  example", les["id"], "-> error:", e)
                        failed = True
                    if failed != ((les["id"], st["title"]) in ERRORS_ON_PURPOSE):
                        bad += 1
                        print("EXAMPLE", les["id"], st["title"])
    s3.big_db = real
    return bad


if __name__ == "__main__":
    for les in lessons:   # keep code lines short (phone width); count key word markers against cards
        for st in les["steps"]:
            for key in ("code", "starter", "solution"):
                for line in st.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", les["id"], key, repr(line))
            if st.get("terms") and st["html"].count("<!--term-->") != len(st["terms"]):
                print("TERMS", les["id"], st.get("title"), st["html"].count("<!--term-->"), len(st["terms"]))
    if "--test" in sys.argv:
        sys.exit(1 if test() else 0)
    SC2.mkdir(parents=True, exist_ok=True)
    json.dump({"lessons": lessons}, open(SC2 / "section-2.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "section-2.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
