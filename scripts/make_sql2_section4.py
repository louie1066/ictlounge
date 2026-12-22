"""Builds content/sql-course-2/section-4.json (SQL Intermediate, Section 4 Subqueries and CASE). Run: python3 scripts/make_sql2_section4.py
Same pattern as make_sql2_section3.py. Lessons 1 to 6 use the small shop file (section 4 in course.json has "db": "shop-small"), because it has
the game never sold and the two customers with no city; lesson 7 sets "db": "shop-large" (read only).
Diagrams: scripts/make_sql2_diagrams.py (section_4). Notes: scripts/make_sql2_notes4.py reuses T4, ALT4 and REM4.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3) on the file its lesson
uses, that every example runs, and that the numbers in the text are still true (FACTS_SMALL and FACTS_LARGE)."""
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import MAX, L, same, uses, RUNS   # noqa: E402
from make_sql_section2 import cols   # noqa: E402
from make_sql2_section1 import SC2, img   # noqa: E402
from make_sql2_section2 import IG, DBNOTE, JN, GB, end, small_db   # noqa: E402
from make_sql2_section3 import O3, C4, LJ, GL, MONEY, J2, J3, LFT   # noqa: E402
import make_sql_section3 as s3   # noqa: E402

big_db = s3.big_db


def sub(lines, close=")"):
    """Lines of a subquery, moved in by 2 spaces, with the closing bracket (and what follows it) on the last line"""
    lines = ["  " + x for x in lines]
    return lines[:-1] + [lines[-1] + close]


def table(lines, close=") AS t;"):
    """Lines of a subquery in FROM, moved in by 2 spaces, with the closing bracket and the short name on a line of their own"""
    return ["  " + x for x in lines] + [close]


# The subqueries and CASE lines used all through the section
AVGP = sub(L("SELECT AVG(price)", "FROM games"), ");")                          # the average price, at the end of a query
BANDS = L("  CASE", "    WHEN price < 10", "      THEN 'Budget'", "    WHEN price < 40", "      THEN 'Standard'", "    ELSE 'Premium'", "  END AS band")
C22 = L("SELECT city FROM customers", "WHERE joined LIKE '2022%'")              # cities of the people who joined in 2022 (one is NULL)
ORDERS_EACH = L("SELECT COUNT(*) AS total", "FROM orders", "GROUP BY customer_id")

ALT4 = {
    "sub": "How a subquery works. The outer query is SELECT title FROM games WHERE price is greater than the subquery. The subquery SELECT AVG(price) FROM games runs first and gives one value, 26.34. SQL puts that value in its place, so the outer query keeps games with a price over 26.34: 15 games.",
    "list": "A list subquery. The subquery finds the customer_id for each order in November 2026: 8, 16, 22 and 22. The outer query keeps a customer if their customer_id is in the list. Sofia is 8, Vera is 16 and Ben is 22, so each is shown once: 3 rows.",
    "trap": "The NULL trap. The list has Seaview, Oakport, Millbridge and NULL. Is Hillcrest not in the list? It is not Seaview, not Oakport and not Millbridge, but SQL cannot tell if it is different from NULL. The answer is not known, so the row is not shown. With NULL taken out of the list, the answer is yes and the row is shown.",
    "derived": "A subquery in FROM. Step 1: the subquery counts the orders for each customer and makes a small table called t, with a total for each customer: 4, 2 and more rows, 24 in all. Step 2: the outer query works out AVG(total) from that table. The answer is 2.5.",
    "case": "How CASE chooses a band. Test 1: is the price under 10? If yes, the band is Budget. If no, test 2: is the price under 40? If yes, the band is Standard. If no, ELSE gives Premium. A game at 7.99 stops at test 1, a game at 19.99 stops at test 2, and a game at 59.99 reaches ELSE.",
    "coalesce": "COALESCE fills in a NULL. Quinn's city is Stonehaven, so COALESCE(city, 'Not given') gives Stonehaven. Dev's city is NULL, so it gives the fallback value, Not given. The table itself does not change.",
    "tools": "Which tool do you need? To compare with one value, use a subquery after an equals or greater than sign. To check a list, use IN or NOT IN. To use the answers as a table, put a subquery in FROM. To choose a value for each row, use CASE. To fill in a NULL, use COALESCE.",
}

# Key word cards, as approved by Mark (22 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
T4 = {
    "Subquery": {"word": "Subquery", "say": "A query in brackets inside another query.", "eg": "(SELECT AVG(price) FROM games)", "mark": "SELECT AVG(price) FROM games"},
    "Outer query": {"word": "Outer query", "say": "The main query. It uses the subquery's answer.", "eg": "SELECT title FROM games WHERE price > (...)", "mark": "SELECT title FROM games WHERE price >"},
    "Single value": {"word": "Single value", "say": "One row and one column, so you can compare with it.", "eg": "26.34 (the average price)", "mark": "26.34"},
    "List subquery": {"word": "List subquery", "say": "A subquery that gives one column with many rows.", "eg": "IN (SELECT customer_id FROM orders)", "mark": "SELECT customer_id FROM orders"},
    "NOT IN": {"word": "NOT IN", "say": "Keeps rows whose value is not in the list.", "eg": "game_id NOT IN (...)", "mark": "NOT IN"},
    "NULL trap": {"word": "NULL trap", "say": "One NULL in the list makes NOT IN show no rows.", "eg": "NOT IN ('Oakport', NULL)", "mark": "NULL"},
    "Derived table": {"word": "Derived table", "say": "A subquery in FROM, used like a table.", "eg": "FROM (SELECT ...) AS t", "mark": "(SELECT ...) AS t"},
    "Two-step sum": {"word": "Two-step sum", "say": "Work out each group first, then use those answers.", "eg": "AVG(total)", "mark": "total"},
    "CASE": {"word": "CASE", "say": "Chooses a value for each row. It finishes with END.", "eg": "CASE ... END", "mark": "CASE"},
    "WHEN ... THEN": {"word": "WHEN ... THEN", "say": "A test, and the value to show if it is true.", "eg": "WHEN price < 10 THEN 'Budget'", "mark": "THEN 'Budget'"},
    "ELSE": {"word": "ELSE", "say": "The value to show if no test is true.", "eg": "ELSE 'Premium'", "mark": "ELSE"},
    "Band": {"word": "Band", "say": "A named range of values.", "eg": "Budget: under 10", "mark": "Budget"},
    "COALESCE": {"word": "COALESCE", "say": "Gives the first value that is not NULL.", "eg": "COALESCE(city, 'Not given')", "mark": "COALESCE"},
    "Fallback value": {"word": "Fallback value", "say": "What to show in place of NULL.", "eg": "COALESCE(SUM(i.quantity), 0)", "mark": "0"},
}

# Remember boxes, as approved by Mark (22 Dec 2026).
REM4 = {
    1: ["Put the subquery in round brackets.",
        "After =, &gt; or &lt;, the subquery should give one value.",
        "<code>WHERE price &gt; AVG(price)</code> is an error. Use a subquery to get the average."],
    2: ["Use IN when the subquery can give more than one row.",
        "The subquery must give only one column.",
        "A subquery only tests rows. To show columns from both tables, use a join."],
    3: ["NOT IN finds rows with no match, such as games never sold.",
        "If the list has a NULL in it, NOT IN shows no rows, and there is no error.",
        "Add WHERE ... IS NOT NULL inside the subquery to be safe."],
    4: ["A subquery in FROM works like a table.",
        "Give it a short name with AS, and give its worked-out columns names too.",
        "Use it for a sum of a sum, such as the average number of orders per customer."],
    5: ["SQL checks the WHEN lines from top to bottom and stops at the first true one.",
        "With no ELSE, rows that match nothing get NULL.",
        "Every CASE needs an END."],
    6: ["COALESCE gives the first value that is not NULL.",
        "It changes what you see, not what is stored.",
        "Use <code>COALESCE(SUM(...), 0)</code> to show 0 when nothing was sold."],
    7: ["Use = for one value and IN for a list.",
        "Check for NULL before you use NOT IN.",
        "CASE chooses a value, and COALESCE fills in a NULL."],
}

# Numbers the text states, checked by --test: (query, number)
_O3, _C4, _LJ, _GL, _IG = (" " + " ".join(x) + " " for x in (O3, C4, LJ, GL, IG))
_AVG = "(SELECT AVG(price) FROM games)"
_BAND = " ".join(" ".join(BANDS).split()).replace(" AS band", "")
_C22 = " ".join(C22)
_NOV = "(SELECT customer_id FROM orders WHERE order_date LIKE '2026-11%')"
_M = "SUM(g.price * i.quantity)"
_EACH = " ".join(ORDERS_EACH)
FACTS_SMALL = [
    ("SELECT ROUND(AVG(price), 2) FROM games", 26.34), ("SELECT COUNT(*) FROM games WHERE price > " + _AVG, 15), ("SELECT MAX(price) FROM games", 59.99), ("SELECT COUNT(*) FROM games WHERE price = 59.99", 5),
    ("SELECT COUNT(*) FROM games WHERE genre = 'Racing' AND price > " + _AVG, 4), ("SELECT COUNT(*) FROM games WHERE genre = 'Racing'", 9), ("SELECT COUNT(*) FROM games WHERE genre = 'Puzzle'", 6),
    ("SELECT COUNT(*) FROM games WHERE release_date = (SELECT MAX(release_date) FROM games)", 1), ("SELECT price FROM games WHERE genre = 'Puzzle'", 7.99),
    ("SELECT GROUP_CONCAT(customer_id) FROM orders WHERE order_date LIKE '2026-11%'", "8,16,22,22"), ("SELECT GROUP_CONCAT(first_name) FROM customers WHERE customer_id IN " + _NOV, "Sofia,Vera,Ben"),
    ("SELECT COUNT(*) FROM order_items WHERE quantity = 3", 19), ("SELECT COUNT(DISTINCT game_id) FROM order_items WHERE quantity = 3", 15),
    ("SELECT COUNT(*) FROM orders WHERE order_date >= '2026-01-01'", 32), ("SELECT COUNT(DISTINCT customer_id) FROM orders WHERE order_date >= '2026-01-01'", 21),
    ("SELECT COUNT(*) FROM orders WHERE customer_id IN (SELECT customer_id FROM customers WHERE city = 'Hillcrest')", 11), ("SELECT COUNT(DISTINCT game_id) FROM order_items i JOIN orders o ON i.order_id = o.order_id WHERE order_date LIKE '2026-11%'", 5),
    ("SELECT title FROM games WHERE game_id NOT IN (SELECT game_id FROM order_items)", "Lava Builder"), ("SELECT COUNT(*) FROM customers WHERE city NOT IN (" + _C22 + ")", 0), ("SELECT COUNT(*) FROM customers WHERE city NOT IN (" + _C22 + " AND city IS NOT NULL)", 8),
    ("SELECT COUNT(*) FROM customers WHERE city IN (" + _C22 + ")", 15), ("SELECT GROUP_CONCAT(first_name) FROM customers WHERE city IS NULL", "Dev,Kai"), ("SELECT COUNT(*) FROM customers WHERE city IS NULL AND joined LIKE '2022%'", 2),
    ("SELECT GROUP_CONCAT(city) FROM (SELECT DISTINCT city FROM customers WHERE joined LIKE '2022%' ORDER BY city)", "Millbridge,Oakport,Seaview"),
    ("SELECT COUNT(*) FROM orders o JOIN customers c ON o.customer_id = c.customer_id WHERE c.first_name = 'Kai' AND order_date LIKE '2026-03%'", 1),
    ("SELECT AVG(total) FROM (" + _EACH + ") AS t", 2.5), ("SELECT COUNT(*) FROM (" + _EACH + ") AS t", 24), ("SELECT AVG(n) FROM (SELECT COUNT(o.order_id) n" + _LJ + "GROUP BY c.customer_id) t", 2.4),
    ("SELECT GROUP_CONCAT(n) FROM (SELECT COUNT(*) n FROM orders WHERE customer_id < 3 GROUP BY customer_id)", "4,2"),
    ("SELECT ROUND(AVG(m), 2) FROM (SELECT " + _M + " m" + _IG + "GROUP BY i.order_id) t", 102.69), ("SELECT ROUND(AVG(c), 1) FROM (SELECT SUM(quantity) c FROM order_items GROUP BY order_id) t", 4.0),
    ("SELECT GROUP_CONCAT(n) FROM (SELECT COUNT(*) n FROM games GROUP BY " + _BAND + ")", "12,8,20"), ("SELECT COUNT(*) FROM games WHERE stock < 10", 8), ("SELECT COUNT(*) FROM games WHERE release_date < '2020-01-01'", 14),
    ("SELECT price FROM games WHERE title = 'Space Racer'", 19.99), ("SELECT price FROM games WHERE title = 'Tiny Quest'", 7.99), ("SELECT price FROM games WHERE title = 'Cloud Run'", 59.99),
    ("SELECT city FROM customers WHERE first_name = 'Quinn'", "Stonehaven"), ("SELECT SUM(i.quantity)" + _GL + "WHERE g.title = 'Lava Builder'", None), ("SELECT SUM(i.quantity)" + _GL + "WHERE g.title = 'Bubble Tactics'", 7),
    ("SELECT COUNT(*) FROM games WHERE genre = 'Strategy'", 7), ("SELECT COUNT(*) FROM games WHERE platform = 'Console'", 10),
]
FACTS_LARGE = [
    ("SELECT COUNT(*) FROM games WHERE price > " + _AVG, 382), ("SELECT COUNT(DISTINCT strftime('%m', order_date)) FROM orders WHERE order_date >= '2026-01-01'", 11), ("SELECT MAX(order_date) < '2026-12-01' FROM orders", 1),
    ("SELECT c.first_name" + _C4 + "GROUP BY c.customer_id ORDER BY " + _M + " DESC", "Iris"), ("SELECT COUNT(*) FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM orders)", 1853), ("SELECT COUNT(*) FROM customers WHERE city IS NULL", 279),
    ("SELECT GROUP_CONCAT(n) FROM (SELECT COUNT(*) n FROM (SELECT COUNT(o.order_id) n" + _LJ + "GROUP BY c.customer_id) t GROUP BY CASE WHEN n = 0 THEN 1 WHEN n < 6 THEN 2 ELSE 3 END)", "1853,9405,8742"),
]

SQ = uses("SELECT", "Uses a subquery", "Put a second <code>SELECT</code> in brackets, inside your query.", n=2)
CS = uses("CASE", "Uses CASE", "Choose the value with <code>CASE</code>.")
CO = uses("COALESCE", "Uses COALESCE", "Fill in the NULL with <code>COALESCE</code>.")
NI = uses("NOT IN", "Uses NOT IN", "Keep the rows that are not in the list, with <code>NOT IN</code>.")

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "subquery-one-value", "title": "One Value from a Subquery",
 "summary": "Put one query inside another, and compare every row with an average, a biggest or a newest value.",
 "steps": [
  {"type": "learn", "title": "A query inside a query",
   "html": "<p>Which games cost more than the average price? You could do it in two steps: find the average, 26.34, then type that number into a second query. But if a price changes, your number is wrong.</p>"
           "<p>Put the first query in brackets inside the second one. The query in brackets is a <strong>subquery</strong>.</p><!--term-->"
           "<p>The main query around it is the <strong>outer query</strong>.</p><!--term-->",
   "terms": [T4["Subquery"], T4["Outer query"]],
   "image": img("sql2-subquery", ALT4["sub"]),
   "code": L("SELECT title, price", "FROM games", "WHERE price > (", *AVGP),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>: 15 games.</li><li>SQL runs the subquery first, then uses its answer.</li><li>Change &gt; to &lt; to see the 25 games below the average.</li></ul>",
   "cheat": [{"code": "WHERE price > (\n  SELECT AVG(price)\n  FROM games);", "say": "Compares each price with the average."}]},
  {"type": "quiz", "ask": "In the query you just ran, which part does SQL work out first?",
   "options": ["The query in brackets", "The first line", "The WHERE test for the first game", "Both queries at the same moment"], "answer": 0,
   "explain": "The outer query needs the average before it can test any price."},
  {"type": "learn", "title": "It must be one value",
   "html": "<p>The signs =, &gt; and &lt; compare one value with one value. So the subquery should give a <strong>single value</strong>. AVG, MAX, MIN, SUM and COUNT all do this.</p><!--term-->"
           "<p>This query finds the dearest games. You do not need to know the biggest price.</p>",
   "terms": [T4["Single value"]],
   "code": L("SELECT title, price", "FROM games", "WHERE price = (", "  SELECT MAX(price)", "  FROM games);"),
   "after": "<ul><li>Try it and press Run: 5 games cost 59.99.</li><li>Take care: if a subquery after = gives several rows, SQLite uses only the first one and does not warn you. Many other databases stop with an error.</li></ul>",
   "cheat": [{"code": "WHERE price = (\n  SELECT MAX(price)\n  FROM games);", "say": "Finds the dearest games."}],
   "remember": REM4[1]},
  {"type": "quiz", "ask": "Which subquery gives a single value?",
   "options": ["(SELECT MIN(price) FROM games)", "(SELECT price FROM games)", "(SELECT title, price FROM games)", "(SELECT * FROM games)"], "answer": 0,
   "explain": "MIN gives one number. The others give many rows, or more than one column."},
  {"type": "quiz", "predict": True, "ask": "Predict: how many games cost less than the cheapest game? Choose, then run the query to check.",
   "code": L("SELECT title", "FROM games", "WHERE price < (", "  SELECT MIN(price)", "  FROM games);"),
   "options": ["0", "1", "5", "40"], "answer": 0,
   "explain": "MIN gives the smallest price, and no price is smaller than that. With = in place of <, you would see the cheapest games."},
  {"type": "fill", "ask": "Complete the query for games with less stock than the average.",
   "code": L("SELECT title, stock", "FROM games", "WHERE stock < (", "  [[SELECT]]", "    AVG([[stock]])", "  FROM games);"),
   "extra": ["WHERE", "price", "ORDER BY"],
   "explain": "A subquery is a full query, so it starts with SELECT. Compare stock with the average stock."},
  {"type": "code", "title": "Spot the bug: AVG in WHERE",
   "html": "<p>This query should show the games that cost more than the average price. It stops with an error. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT title, price", "FROM games", "WHERE price > AVG(price);"),
   "hint": "Change AVG(price) to a subquery: (SELECT AVG(price) FROM games)",
   "checks": [cols(["title", "price"]), same("Shows the 15 games above the average price", "Compare each price with the average from a subquery."), SQ, RUNS],
   "solution": L("SELECT title, price", "FROM games", "WHERE price > (", *AVGP)},
  {"type": "code", "title": "Your turn: the newest game",
   "html": "<p>Show the <strong>title</strong> and <strong>release_date</strong> of the newest game.</p><ul><li>Use a subquery to find the newest date. Do not type the date yourself.</li></ul>",
   "starter": L("-- The newest game"),
   "hint": "The newest date is the biggest one: WHERE release_date = (SELECT MAX(release_date) FROM games);",
   "checks": [cols(["title", "release_date"]), same("Shows the newest game", "Find the game whose release_date is the biggest date."), SQ, RUNS],
   "solution": L("-- The newest game", "SELECT title, release_date", "FROM games", "WHERE release_date = (", "  SELECT MAX(release_date)", "  FROM games);")},
  {"type": "code", "title": "Your turn: dear Racing games",
   "html": "<p>Show the <strong>title</strong> and <strong>price</strong> of the <strong>Racing</strong> games that cost more than the average price of <strong>all</strong> games.</p>",
   "starter": L("-- Dear Racing games"),
   "hint": "WHERE genre = 'Racing' AND price > (SELECT AVG(price) FROM games);",
   "checks": [cols(["title", "price"]), same("Shows the 4 dear Racing games", "Keep Racing games with a price above the average of all games."), SQ, RUNS],
   "solution": L("-- Dear Racing games", "SELECT title, price", "FROM games", "WHERE genre = 'Racing'", "AND price > (", *AVGP)},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "subquery-with-in", "title": "Subqueries with IN",
 "summary": "Use IN with a subquery to check each row against a list from another table, and learn when a join is better.",
 "steps": [
  {"type": "learn", "title": "Is it in the list?",
   "html": "<p>Who ordered in November 2026? You know how to use IN with a list that you type, such as <code>IN ('PC', 'Phone')</code>. A subquery can make the list for you.</p>"
           "<p>A <strong>list subquery</strong> gives one column with as many rows as it likes. IN checks whether the value is in it.</p><!--term-->",
   "terms": [T4["List subquery"]],
   "image": img("sql2-list-subquery", ALT4["list"]),
   "code": L("SELECT first_name, last_name", "FROM customers", "WHERE customer_id IN (", "  SELECT customer_id", "  FROM orders", "  WHERE order_date", "    LIKE '2026-11%');"),
   "after": "<ul><li>Try it and press Run: Sofia, Vera and Ben.</li><li>Change 2026-11 to 2026-10 to see who ordered in October.</li></ul>",
   "cheat": [{"code": "WHERE customer_id IN (\n  SELECT customer_id\n  FROM orders);", "say": "Keeps customers who are in the list of orders."}]},
  {"type": "quiz", "ask": "There were 4 orders in November 2026, but the query shows 3 customers. Why?",
   "options": ["Ben ordered twice, and IN shows him once", "One order was deleted", "IN can only find 3 rows", "One customer has no city"], "answer": 0,
   "explain": "IN asks one question for each customer: are you in the list? The answer is yes or no, so nobody appears twice."},
  {"type": "learn", "title": "Subquery or join?",
   "html": "<p>Both can use two tables, so which one do you need?</p>"
           "<ul><li>Use a <strong>subquery</strong> when the other table only helps you to choose rows.</li><li>Use a <strong>join</strong> when you want to show columns from both tables.</li></ul>"
           "<p>This query finds games that someone has bought 3 copies of at once. The quantity is only a test, so a subquery is enough.</p>",
   "code": L("SELECT title", "FROM games", "WHERE game_id IN (", "  SELECT game_id", "  FROM order_items", "  WHERE quantity = 3);"),
   "after": "<ul><li>Try it and press Run: 15 games, with no repeats.</li><li>A join would give 19 rows, because some games were sold like this more than once.</li></ul>",
   "cheat": [{"code": "WHERE game_id IN (\n  SELECT game_id\n  FROM order_items\n  WHERE quantity = 3);", "say": "Keeps games sold 3 at a time, each one once."}],
   "remember": REM4[2]},
  {"type": "quiz", "ask": "You want to show each customer's name next to the date of each order. What do you need?",
   "options": ["A join", "A subquery with IN", "Two queries, run one at a time", "Only the orders table"], "answer": 0,
   "explain": "The name is in customers and the date is in orders. To show columns from both tables, join them."},
  {"type": "quiz", "predict": True, "ask": "Predict: there were 32 orders in 2026, from 21 different customers. How many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT first_name", "FROM customers", "WHERE customer_id IN (", "  SELECT customer_id", "  FROM orders", "  WHERE order_date", "    >= '2026-01-01');"),
   "options": ["21", "32", "25", "53"], "answer": 0,
   "explain": "Each customer is tested once, so there is one row for each of the 21 customers."},
  {"type": "fill", "ask": "Complete the query for games that have been sold.",
   "code": L("SELECT title", "FROM games", "WHERE game_id [[IN]] (", "  SELECT [[game_id]]", "  FROM order_items);"),
   "extra": ["=", "title", "item_id"],
   "explain": "The subquery gives a list, so use IN. Both sides must be the same kind of number: a game_id."},
  {"type": "code", "title": "Spot the bug: only one customer",
   "html": "<p>This query should show everyone who ordered in November 2026. There is no error, but only Sofia appears. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT first_name, last_name", "FROM customers", "WHERE customer_id = (", "  SELECT customer_id", "  FROM orders", "  WHERE order_date", "    LIKE '2026-11%');"),
   "hint": "The subquery gives a list, but = compares with one value. Change = to IN.",
   "checks": [cols(["first_name", "last_name"]), same("Shows all 3 customers", "Check each customer against the whole list, not just its first value."), uses("IN", "Uses IN", "Use <code>IN</code> when the subquery gives a list."), RUNS],
   "solution": L("SELECT first_name, last_name", "FROM customers", "WHERE customer_id IN (", "  SELECT customer_id", "  FROM orders", "  WHERE order_date", "    LIKE '2026-11%');")},
  {"type": "code", "title": "Your turn: orders from Hillcrest",
   "html": "<p>Show the <strong>order_id</strong> and <strong>order_date</strong> of every order from a customer in <strong>Hillcrest</strong>.</p><ul><li>Use a subquery on the customers table.</li></ul>",
   "starter": L("-- Orders from Hillcrest"),
   "hint": "FROM orders WHERE customer_id IN (SELECT customer_id FROM customers WHERE city = 'Hillcrest');",
   "checks": [cols(["order_id", "order_date"]), same("Shows the 11 orders from Hillcrest", "Keep the orders whose customer_id belongs to someone in Hillcrest."), SQ, RUNS],
   "solution": L("-- Orders from Hillcrest", "SELECT order_id, order_date", "FROM orders", "WHERE customer_id IN (", "  SELECT customer_id", "  FROM customers", "  WHERE city = 'Hillcrest');")},
  {"type": "code", "title": "Your turn: a subquery in a subquery",
   "html": "<p>Show the <strong>title</strong> of every game sold in <strong>November 2026</strong>. Each game should appear once.</p>"
           "<ol><li>The inside query finds the order_id of each November order.</li><li>The middle query finds the game_id for those orders, in order_items.</li><li>The outer query shows the titles.</li></ol>",
   "starter": L("-- Games sold in November", "SELECT title", "FROM games", "WHERE game_id IN (", "  SELECT game_id", "  FROM order_items", "  );"),
   "hint": "In the middle query, add WHERE order_id IN (SELECT order_id FROM orders WHERE order_date LIKE '2026-11%'). Then check that you have two closing brackets.",
   "checks": [cols(["title"]), same("Shows the 5 games sold in November", "Keep the games on orders from November 2026, each one once."), RUNS],
   "solution": L("-- Games sold in November", "SELECT title", "FROM games", "WHERE game_id IN (", "  SELECT game_id", "  FROM order_items", "  WHERE order_id IN (", "    SELECT order_id", "    FROM orders", "    WHERE order_date", "      LIKE '2026-11%'));")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "not-in-and-null", "title": "NOT IN and the NULL Trap",
 "summary": "Find rows that are not in a list with NOT IN, and see how one NULL can hide every row.",
 "steps": [
  {"type": "learn", "title": "Not in the list",
   "html": "<p>Which game has never been sold? The table order_items lists every game sold. So look for games that are <strong>not in</strong> that list.</p><!--term-->"
           "<p>In Section 3 you did this with LEFT JOIN and IS NULL. NOT IN gives the same answer, and it reads more like English.</p>",
   "terms": [T4["NOT IN"]],
   "code": L("SELECT title", "FROM games", "WHERE game_id NOT IN (", "  SELECT game_id", "  FROM order_items);"),
   "after": "<ul><li>Try it and press Run: Lava Builder.</li><li>Take out the word NOT to see the 39 games that have been sold.</li></ul>",
   "cheat": [{"code": "WHERE game_id NOT IN (\n  SELECT game_id\n  FROM order_items);", "say": "Finds games never sold."}]},
  {"type": "quiz", "ask": "What does NOT IN keep?",
   "options": ["Rows whose value is not in the list", "Rows whose value is NULL", "Every row in the subquery", "Rows with a value of 0"], "answer": 0,
   "explain": "NOT IN is the opposite of IN. A row stays only if its value is nowhere in the list."},
  {"type": "learn", "title": "The NULL trap",
   "html": "<p>The shop wants to find customers from cities where nobody joined in 2022. There are 8 of them. But run this query, and it shows no rows at all.</p>"
           "<p>Why? Dev and Kai joined in 2022, and they did not give a city. So the list has a NULL in it. NULL means \"not known\", so SQL cannot be sure that Hillcrest is different from it. SQL shows only rows it is sure about. This is the <strong>NULL trap</strong>.</p><!--term-->",
   "terms": [T4["NULL trap"]],
   "image": img("sql2-null-trap", ALT4["trap"]),
   "code": L("SELECT first_name, city", "FROM customers", "WHERE city NOT IN (", *sub(C22, ");")),
   "after": "<ul><li>Try it and press Run: 0 rows, and no error.</li><li>Run the part inside the brackets on its own, and look for NULL in the list.</li></ul>",
   "cheat": [{"code": "NOT IN ('Oakport', NULL)", "say": "The NULL trap: this never shows any rows."}]},
  {"type": "learn", "title": "Take out the NULLs",
   "html": "<p>To fix it, leave the NULLs out of the list. Add <code>IS NOT NULL</code> <strong>inside</strong> the brackets.</p>",
   "code": L("SELECT first_name, city", "FROM customers", "WHERE city NOT IN (", *sub(L(*C22, "AND city IS NOT NULL"), ");")),
   "after": "<ul><li>Try it and press Run: now there are 8 rows.</li><li>The key columns in this shop are never NULL, so lists of customer_id or game_id are safe. Take care with columns that can be empty, such as city.</li></ul>",
   "cheat": [{"code": "NOT IN (\n  SELECT city\n  FROM customers\n  WHERE city IS NOT NULL);", "say": "A safe list, with no NULL in it."}],
   "remember": REM4[3]},
  {"type": "quiz", "ask": "Your NOT IN query shows no rows, and you expected some. What should you check first?",
   "options": ["If the subquery's list has a NULL in it", "If the table has a primary key", "If there is an ORDER BY line", "If the outer query uses AS"], "answer": 0,
   "explain": "One NULL in the list is enough to hide every row. Run the subquery on its own to look."},
  {"type": "quiz", "predict": True, "ask": "Predict: this list has a NULL in it too, but the query uses IN, not NOT IN. How many rows will it show? Choose, then run the query to check.",
   "code": L("SELECT first_name, city", "FROM customers", "WHERE city IN (", *sub(C22, ");")),
   "options": ["15", "0", "25", "2"], "answer": 0,
   "explain": "IN is safe. If SQL finds a match, it is sure, so it shows the row. A NULL in the list only hides rows with NOT IN."},
  {"type": "fill", "ask": "Complete the query for customers with no orders.",
   "code": L("SELECT first_name", "FROM customers", "WHERE customer_id", "  [[NOT IN]] (", "  SELECT [[customer_id]]", "  FROM orders);"),
   "extra": ["IS NOT", "order_id", "IN"],
   "explain": "Keep the customers whose number is not in the orders table."},
  {"type": "code", "title": "Spot the bug: nobody at all",
   "html": "<p>This query should show customers from cities with <strong>no orders in March 2026</strong>. It shows no rows, because Kai ordered in March and has no city. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT first_name, city", "FROM customers", "WHERE city NOT IN (", "  SELECT c.city", "  FROM customers AS c", "  INNER JOIN orders AS o", "  ON c.customer_id", "    = o.customer_id", "  WHERE o.order_date", "    LIKE '2026-03%');"),
   "hint": "Inside the brackets, after the LIKE line, add AND c.city IS NOT NULL. Move the closing bracket and semicolon to the end of that line.",
   "checks": [cols(["first_name", "city"]), same("Shows the 10 customers", "Leave the NULL out of the list, and keep the rest of the query the same."), uses("IS NOT NULL", "Uses IS NOT NULL", "Take the NULL out of the list with <code>IS NOT NULL</code>."), RUNS],
   "solution": L("SELECT first_name, city", "FROM customers", "WHERE city NOT IN (", "  SELECT c.city", "  FROM customers AS c", "  INNER JOIN orders AS o", "  ON c.customer_id", "    = o.customer_id", "  WHERE o.order_date", "    LIKE '2026-03%'", "  AND c.city IS NOT NULL);")},
  {"type": "code", "title": "Your turn: no orders yet",
   "html": "<p>Show the <strong>first_name</strong>, <strong>last_name</strong> and <strong>email</strong> of every customer who has never ordered.</p><ul><li>Use NOT IN this time, not LEFT JOIN.</li></ul>",
   "starter": L("-- No orders yet"),
   "hint": "WHERE customer_id NOT IN (SELECT customer_id FROM orders);",
   "checks": [cols(["first_name", "last_name", "email"]), same("Shows the customer with no orders", "Keep the customers whose customer_id is not in orders."), NI, RUNS],
   "solution": L("-- No orders yet", "SELECT first_name,", "  last_name, email", "FROM customers", "WHERE customer_id NOT IN (", "  SELECT customer_id", "  FROM orders);")},
  {"type": "code", "title": "Your turn: not sold in 2026",
   "html": "<p>Show the <strong>title</strong> of every game that was <strong>not sold in 2026</strong>.</p><ul><li>In the subquery, join order_items to orders, so that you can test the date.</li></ul>",
   "starter": L("-- Not sold in 2026"),
   "hint": "In the brackets: SELECT i.game_id FROM order_items AS i INNER JOIN orders AS o ON i.order_id = o.order_id WHERE o.order_date >= '2026-01-01'",
   "checks": [cols(["title"]), same("Shows the 4 games not sold in 2026", "Make a list of the games sold from 2026-01-01, and keep the games that are not in it."), NI, RUNS],
   "solution": L("-- Not sold in 2026", "SELECT title", "FROM games", "WHERE game_id NOT IN (", "  SELECT i.game_id", "  FROM order_items AS i", "  INNER JOIN orders AS o", "  ON i.order_id = o.order_id", "  WHERE o.order_date", "    >= '2026-01-01');")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "subquery-in-from", "title": "A Subquery in FROM",
 "summary": "Use the answers from one query as a table for the next, and work out the average of a group of totals.",
 "steps": [
  {"type": "learn", "title": "A table made by a query",
   "html": "<p>How many orders does a customer place, on average? You need to count first, then find the average of the counts. But <code>AVG(COUNT(*))</code> is an error: SQL cannot do both at once.</p>"
           "<p>The answer to a query is a table. So put the counting query in FROM, and use it as a table. This is a <strong>derived table</strong>.</p><!--term-->",
   "terms": [T4["Derived table"]],
   "image": img("sql2-derived-table", ALT4["derived"]),
   "code": L("SELECT AVG(total)", "FROM (", *table(ORDERS_EACH)),
   "after": "<ul><li>Try it and press Run: 2.5 orders.</li><li>Run the part in brackets on its own to see the 24 rows it makes.</li><li>The name <code>t</code> is the table's short name, and <code>total</code> is its column.</li></ul>",
   "cheat": [{"code": "SELECT AVG(total)\nFROM (\n  SELECT COUNT(*) AS total\n  FROM orders\n  GROUP BY customer_id\n) AS t;", "say": "The average number of orders per customer."}]},
  {"type": "quiz", "ask": "Why does the subquery say COUNT(*) AS total?",
   "options": ["The outer query needs a name for the column", "COUNT only works with AS", "It makes the numbers bigger", "It puts the rows in order"], "answer": 0,
   "explain": "The outer query writes AVG(total), so the derived table must have a column called total."},
  {"type": "learn", "title": "Sums in two steps",
   "html": "<p>Use a <strong>two-step sum</strong> each time you need a total of totals.</p><!--term-->"
           "<ol><li>Inside: one row for each group, such as the money for each order.</li><li>Outside: one answer from all those rows, such as their average.</li></ol>",
   "terms": [T4["Two-step sum"]],
   "code": L("SELECT", "  ROUND(AVG(money), 2)", "FROM (", *table(L("SELECT SUM(g.price", "  * i.quantity) AS money", *IG, "GROUP BY i.order_id"))),
   "after": "<ul><li>Try it and press Run: the average order comes to 102.69, at today's prices.</li><li>Change AVG to MAX to see the biggest order.</li></ul>",
   "cheat": [{"code": "FROM (\n  SELECT ... AS money\n  ...\n  GROUP BY i.order_id\n) AS t;", "say": "Work out each order first, then use the answers."}],
   "remember": REM4[4]},
  {"type": "quiz", "ask": "You want the average number of games in each genre. What should the subquery do?",
   "options": ["Count the games in each genre", "Find the average price", "List every title", "Count the genres"], "answer": 0,
   "explain": "First count the games in each genre. Then the outer query finds the average of those counts."},
  {"type": "quiz", "predict": True, "ask": "Predict: the shop has 25 customers and 60 orders, and one customer has never ordered. What number will this show? Choose, then run the query to check.",
   "code": L("SELECT COUNT(*)", "FROM (", *table(ORDERS_EACH)),
   "options": ["24", "25", "60", "1"], "answer": 0,
   "explain": "The subquery makes one row for each customer in the orders table. Jack has no orders, so he is not there."},
  {"type": "fill", "ask": "Complete the query for the most orders placed by one customer.",
   "code": L("SELECT MAX([[total]])", "FROM (", "  SELECT COUNT(*) AS total", "  FROM orders", "  GROUP BY [[customer_id]]", ") AS t;"),
   "extra": ["order_id", "orders", "t"],
   "explain": "The subquery counts the orders for each customer and calls the answer total. MAX finds the biggest."},
  {"type": "code", "title": "Spot the bug: a column with no name",
   "html": "<p>This query should show the average number of orders for each customer. It stops with an error. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT AVG(total)", "FROM (", "  SELECT COUNT(*)", "  FROM orders", "  GROUP BY customer_id", ") AS t;"),
   "hint": "Give the count a name inside the brackets: COUNT(*) AS total",
   "checks": [same("Shows 2.5", "Count the orders for each customer, then find the average of the counts."), SQ, RUNS],
   "solution": L("SELECT AVG(total)", "FROM (", *table(ORDERS_EACH))},
  {"type": "code", "title": "Your turn: copies in an order",
   "html": "<p>How many <strong>copies</strong> of games are in an order, on average? Show one number, with <strong>1</strong> decimal place.</p><ul><li>Inside, add up the quantity for each order_id in order_items.</li></ul>",
   "starter": L("-- Copies in an order"),
   "hint": "SELECT ROUND(AVG(copies), 1) FROM (SELECT SUM(quantity) AS copies FROM order_items GROUP BY order_id) AS t;",
   "checks": [same("Shows 4 (or 4.0)", "Add up the quantity for each order, find the average, and round it to 1 decimal place."), SQ, GB, RUNS],
   "solution": L("-- Copies in an order", "SELECT ROUND(AVG(copies), 1)", "FROM (", "  SELECT SUM(quantity)", "    AS copies", "  FROM order_items", "  GROUP BY order_id", ") AS t;")},
  {"type": "code", "title": "Your turn: count everyone",
   "html": "<p>The average of 2.5 leaves out Jack, who has no orders. Work out the average number of orders for <strong>all 25</strong> customers.</p><ul><li>Inside, use LEFT JOIN from customers to orders, and count o.order_id.</li></ul>",
   "starter": L("-- Average for all customers"),
   "hint": "Inside the brackets: SELECT COUNT(o.order_id) AS total, FROM customers AS c, LEFT JOIN orders AS o with its ON line, then GROUP BY c.customer_id. Outside: SELECT AVG(total).",
   "checks": [same("Shows 2.4", "Count Jack as 0 orders, then find the average for all 25 customers."), SQ, LFT, RUNS],
   "solution": L("-- Average for all customers", "SELECT AVG(total)", "FROM (", *table(L("SELECT COUNT(o.order_id)", "  AS total", *LJ, "GROUP BY c.customer_id")))},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "case-when", "title": "CASE WHEN",
 "summary": "Choose a value for each row with CASE, sort prices into bands, and count the games in each one.",
 "steps": [
  {"type": "learn", "title": "Choose a value for each row",
   "html": "<p>The shop wants a label for each game: Budget, Standard or Premium. The label is not in any table. It depends on the price.</p>"
           "<p><strong>CASE</strong> makes a new column by asking questions about each row.</p><!--term--><!--term--><!--term-->",
   "terms": [T4["CASE"], T4["WHEN ... THEN"], T4["ELSE"]],
   "image": img("sql2-case", ALT4["case"]),
   "code": L("SELECT title, price,", *BANDS, "FROM games;"),
   "after": "<ul><li>Try it and press Run: every game has a band.</li><li><code>END AS band</code> finishes the CASE and names the new column.</li><li>There are no commas between the WHEN lines.</li></ul>",
   "cheat": [{"code": "CASE\n  WHEN price < 10\n    THEN 'Budget'\n  ELSE 'Premium'\nEND AS band", "say": "Chooses a value for each row."}]},
  {"type": "quiz", "ask": "A game costs exactly 10. The tests are: under 10 is Budget, under 40 is Standard, ELSE is Premium. Which band does it get?",
   "options": ["Standard", "Budget", "Premium", "NULL"], "answer": 0,
   "explain": "10 is not less than 10, so the first test is false. 10 is less than 40, so the second test is true."},
  {"type": "learn", "title": "Count the games in each band",
   "html": "<p>A <strong>band</strong> is a named range of values. Once each row has a band, you can use GROUP BY to count them.</p><!--term-->"
           "<p>In SQLite, you can group by the name you gave the column. Some other databases ask you to write the whole CASE again.</p>",
   "terms": [T4["Band"]],
   "code": L("SELECT", *BANDS[:-1], "  END AS band,", "  COUNT(*) AS games", "FROM games", "GROUP BY band;"),
   "after": "<ul><li>Try it and press Run: 12 Budget, 8 Premium and 20 Standard.</li><li>The bands are in A to Z order, not price order.</li></ul>",
   "cheat": [{"code": "  END AS band,\n  COUNT(*) AS games\nFROM games\nGROUP BY band;", "say": "Counts the rows in each band."}]},
  {"type": "learn", "title": "The order matters",
   "html": "<p>SQL checks the WHEN lines from the top and stops at the first one that is true. Here the two tests are the wrong way round. A game at 7.99 is under 40, so it is called Standard, and SQL never gets to the Budget test.</p>",
   "code": L("SELECT title, price,", "  CASE", "    WHEN price < 40", "      THEN 'Standard'", "    WHEN price < 10", "      THEN 'Budget'", "    ELSE 'Premium'", "  END AS band", "FROM games;"),
   "after": "<ul><li>Try it and press Run: there are no Budget games.</li><li>Move the <code>price &lt; 10</code> test to the top to fix it. With &lt;, put the smallest number first.</li></ul>",
   "cheat": [{"code": "WHEN price < 10 ...\nWHEN price < 40 ...", "say": "With <, put the smallest number first."}],
   "remember": REM4[5]},
  {"type": "quiz", "ask": "A CASE has one test, WHEN price < 10 THEN 'Budget', and no ELSE. What does a game at 19.99 get?",
   "options": ["NULL", "'Budget'", "0", "An error"], "answer": 0,
   "explain": "No test is true and there is no ELSE, so the value is NULL."},
  {"type": "quiz", "predict": True, "ask": "Predict: Lava Builder has 11 in stock. What will its note say? Choose, then run the query to check.",
   "code": L("SELECT title, stock,", "  CASE", "    WHEN stock = 0", "      THEN 'Sold out'", "    WHEN stock < 12", "      THEN 'Going fast'", "    ELSE 'Plenty'", "  END AS note", "FROM games", "WHERE title = 'Lava Builder';"),
   "options": ["Going fast", "Sold out", "Plenty", "NULL"], "answer": 0,
   "explain": "11 is not 0, so SQL moves on. 11 is less than 12, so it stops there."},
  {"type": "fill", "ask": "Complete the CASE that labels games as New or Old.",
   "code": L("SELECT title,", "  CASE", "    [[WHEN]] release_date", "      >= '2025-01-01'", "      THEN 'New'", "    [[ELSE]] 'Old'", "  END AS age", "FROM games;"),
   "extra": ["WHERE", "IF", "END"],
   "explain": "WHEN starts a test. ELSE gives the value for every other row."},
  {"type": "code", "title": "Spot the bug: an unfinished CASE",
   "html": "<p>This query should show the <strong>title</strong> of each game and a column called <strong>deal</strong>. It stops with an error. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT title,", "  CASE", "    WHEN price < 10", "      THEN 'Bargain'", "    ELSE 'Full price'", "  AS deal", "FROM games;"),
   "hint": "Every CASE needs an END. Write END AS deal.",
   "checks": [cols(["title", "deal"]), same("Shows a deal for all 40 games", "Bargain for prices under 10, and Full price for the rest."), CS, RUNS],
   "solution": L("SELECT title,", "  CASE", "    WHEN price < 10", "      THEN 'Bargain'", "    ELSE 'Full price'", "  END AS deal", "FROM games;")},
  {"type": "code", "title": "Your turn: what to order",
   "html": "<p>Show the <strong>title</strong>, the <strong>stock</strong> and a new column called <strong>note</strong> for every game.</p><ul><li>If the stock is under 10, the note is <code>Order more</code>.</li><li>If not, the note is <code>OK</code>.</li></ul>",
   "starter": L("-- What to order"),
   "hint": "CASE WHEN stock < 10 THEN 'Order more' ELSE 'OK' END AS note",
   "checks": [cols(["title", "stock", "note"]), same("Gives every game the right note", "Order more for stock under 10, and OK for the rest. Check your spelling and capital letters."), CS, RUNS],
   "solution": L("-- What to order", "SELECT title, stock,", "  CASE", "    WHEN stock < 10", "      THEN 'Order more'", "    ELSE 'OK'", "  END AS note", "FROM games;")},
  {"type": "code", "title": "Your turn: classic or modern",
   "html": "<p>Games released before <strong>1 January 2020</strong> are <code>Classic</code>. The rest are <code>Modern</code>. Show each <strong>age</strong> and the number of games.</p><ul><li>Call the new column age, and group by it.</li></ul>",
   "starter": L("-- Classic or modern"),
   "hint": "CASE WHEN release_date < '2020-01-01' THEN 'Classic' ELSE 'Modern' END AS age, COUNT(*) then FROM games, then GROUP BY age;",
   "checks": [same("Shows 14 Classic and 26 Modern", "Show the age first and then the number of games, one row for each age."), CS, GB, RUNS],
   "solution": L("-- Classic or modern", "SELECT", "  CASE", "    WHEN release_date", "      < '2020-01-01'", "      THEN 'Classic'", "    ELSE 'Modern'", "  END AS age,", "  COUNT(*) AS games", "FROM games", "GROUP BY age;")},
 ]})

# ---------- Lesson 6 ----------
COP = "  COALESCE(SUM(i.quantity), 0)"
lessons.append({"id": "coalesce", "title": "COALESCE",
 "summary": "Show something useful in place of NULL, such as Not given for a missing city or 0 for a game never sold.",
 "steps": [
  {"type": "learn", "title": "Fill in the gaps",
   "html": "<p>Dev and Kai did not give a city, so the shop's list shows NULL for them. People who read a report may not know what NULL means.</p>"
           "<p><strong>COALESCE</strong> takes a list of values and gives the first one that is not NULL. Say it \"koh-uh-less\".</p><!--term-->",
   "terms": [T4["COALESCE"]],
   "image": img("sql2-coalesce", ALT4["coalesce"]),
   "code": L("SELECT first_name,", "  COALESCE(city,", "    'Not given') AS city", "FROM customers;"),
   "after": "<ul><li>Try it and press Run, then find Dev and Kai.</li><li>The city in the table is still NULL. COALESCE only changes the result.</li></ul>",
   "cheat": [{"code": "COALESCE(city, 'Not given')", "say": "The city, or Not given if it is NULL."}]},
  {"type": "quiz", "ask": "After you run that query, what is stored in Dev's city field?",
   "options": ["NULL", "Not given", "An empty space", "0"], "answer": 0,
   "explain": "SELECT never changes a table. To change what is stored, you need UPDATE."},
  {"type": "learn", "title": "Turn NULL into 0",
   "html": "<p>In Section 3, Lava Builder showed NULL for the copies sold. SUM had nothing to add up. For a report, 0 is clearer.</p>"
           "<p>Put COALESCE around the SUM, with 0 as the <strong>fallback value</strong>.</p><!--term-->",
   "terms": [T4["Fallback value"]],
   "code": L("SELECT g.title,", COP, "    AS copies", *GL, "WHERE g.genre = 'Strategy'", "GROUP BY g.game_id, g.title;"),
   "after": "<ul><li>Try it and press Run: Lava Builder now shows 0.</li><li>Games with sales do not change. Bubble Tactics still shows 7.</li></ul>",
   "cheat": [{"code": "COALESCE(SUM(i.quantity), 0)", "say": "The total, or 0 if there is nothing to add up."}],
   "remember": REM4[6]},
  {"type": "quiz", "ask": "COALESCE(SUM(i.quantity), 0) is worked out for a game with 7 copies sold. What does it give?",
   "options": ["7", "0", "NULL", "70"], "answer": 0,
   "explain": "SUM gives 7. That is not NULL, so COALESCE uses it and never needs the 0."},
  {"type": "quiz", "predict": True, "ask": "Predict: COALESCE can take more than two values. What will this show? Choose, then run the query to check.",
   "code": L("SELECT COALESCE(NULL,", "  'Hillcrest', 'Oakport');"),
   "options": ["Hillcrest", "NULL", "Oakport", "Hillcrest, Oakport"], "answer": 0,
   "explain": "COALESCE goes from left to right and stops at the first value that is not NULL."},
  {"type": "fill", "ask": "Complete the query that shows Unknown for a missing city.",
   "code": L("SELECT last_name,", "  [[COALESCE]](city,", "    [['Unknown']])", "FROM customers;"),
   "extra": ["COUNT", "NULL", "ROUND"],
   "explain": "The column goes first and the fallback value goes second. Text needs single quotes."},
  {"type": "code", "title": "Spot the bug: NULL in the report",
   "html": "<p>This report shows the copies sold for each <strong>Console</strong> game. One of them says NULL, and it should say 0. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT g.title,", "  SUM(i.quantity) AS copies", *GL, "WHERE g.platform = 'Console'", "GROUP BY g.game_id, g.title;"),
   "hint": "Put COALESCE around the SUM: COALESCE(SUM(i.quantity), 0) AS copies",
   "checks": [cols(["title", "copies"]), same("Shows all 10 Console games, with 0 for Lava Builder", "Keep every Console game, and show 0 in place of NULL."), CO, LFT, RUNS],
   "solution": L("SELECT g.title,", COP, "    AS copies", *GL, "WHERE g.platform = 'Console'", "GROUP BY g.game_id, g.title;")},
  {"type": "code", "title": "Your turn: a tidy address list",
   "html": "<p>Show the <strong>first_name</strong>, <strong>last_name</strong> and city of every customer.</p><ul><li>If there is no city, show <code>Ask at next order</code>.</li><li>Call the last column <strong>city</strong>.</li></ul>",
   "starter": L("-- A tidy address list"),
   "hint": "COALESCE(city, 'Ask at next order') AS city",
   "checks": [cols(["first_name", "last_name", "city"]), same("Shows all 25 customers, with no NULL", "Show the city, or Ask at next order if it is NULL. Check your spelling and capital letters."), CO, RUNS],
   "solution": L("-- A tidy address list", "SELECT first_name, last_name,", "  COALESCE(city,", "    'Ask at next order')", "    AS city", "FROM customers;")},
  {"type": "code", "title": "Your turn: money from Strategy games",
   "html": "<p>Show the <strong>title</strong> and the money taken in for every <strong>Strategy</strong> game, even the one never sold.</p><ul><li>Show 0 if there is no money.</li><li>Round to 2 decimal places, and put the <strong>smallest</strong> first.</li></ul>",
   "starter": L("-- Money from Strategy games"),
   "hint": "Start from games with a LEFT JOIN. Then ROUND(COALESCE(SUM(g.price * i.quantity), 0), 2) AS money, then GROUP BY g.game_id, g.title, then ORDER BY money;",
   "checks": [same("Shows the 7 Strategy games, smallest first", "Keep every Strategy game, show 0 in place of NULL, round to 2 places, smallest first.", order=True), CO, LFT, RUNS],
   "solution": L("-- Money from Strategy games", "SELECT g.title,", "  ROUND(COALESCE(", "    SUM(g.price", "      * i.quantity), 0), 2)", "    AS money", *GL, "WHERE g.genre = 'Strategy'", "GROUP BY g.game_id, g.title", "ORDER BY money;")},
 ]})

# ---------- Lesson 7 (big data set) ----------
SR = "Shop Reports"
lessons.append({"id": "section-4-quiz-and-project", "title": "Section 4 Quiz and Project", "db": "shop-large",
 "summary": "Check what you know about subqueries, CASE and COALESCE, then write the six reports in Shop Reports.",
 "steps": [
  {"type": "learn", "title": "Section 4 review",
   "html": "<p>Time to check what you have learned in Section 4.</p><ol><li>Answer eight quiz questions.</li><li>Complete two queries by filling in the gaps.</li><li>Do the section project: Shop Reports.</li></ol><p>Look at the picture to help you choose the right tool.</p>" + DBNOTE,
   "image": img("sql2-which-tool", ALT4["tools"]), "remember": REM4[7]},
  {"type": "quiz", "ask": "What is a subquery?",
   "options": ["A query in brackets inside another query", "A query that runs twice", "A query with no FROM", "A saved copy of a table"], "answer": 0,
   "explain": "The outer query uses the subquery's answer."},
  {"type": "quiz", "ask": "Which line finds the games that cost more than the average?",
   "options": ["WHERE price > (SELECT AVG(price) FROM games)", "WHERE price > AVG(price)", "HAVING price > AVG", "WHERE AVG(price) > (SELECT price)"], "answer": 0,
   "explain": "AVG cannot go straight into WHERE. A subquery works it out first."},
  {"type": "quiz", "ask": "A subquery gives a list of 200 customer numbers. Which word do you use to check against the list?",
   "options": ["IN", "=", "LIKE", "BETWEEN"], "answer": 0, "explain": "= compares with one value. IN checks the whole list."},
  {"type": "quiz", "ask": "True or false? If a list has a NULL in it, NOT IN stops with an error.",
   "options": ["True", "False"], "answer": 1, "explain": "There is no error. NOT IN just shows no rows, which makes this mistake hard to see."},
  {"type": "quiz", "ask": "What is a subquery in FROM used as?",
   "options": ["A table", "A single number", "A column name", "A test"], "answer": 0,
   "explain": "Its rows and columns work like a table, so give it a short name with AS."},
  {"type": "quiz", "ask": "Two WHEN tests in a CASE are both true for a row. Which value does the row get?",
   "options": ["The value from the first true test", "The value from the last true test", "Both values", "The ELSE value"], "answer": 0,
   "explain": "SQL checks from the top and stops at the first true test."},
  {"type": "quiz", "ask": "What must every CASE finish with?",
   "options": ["END", "ELSE", "STOP", "CLOSE"], "answer": 0, "explain": "ELSE is optional, but END is not."},
  {"type": "quiz", "ask": "What does COALESCE(city, 'Not given') show for a customer from Oakport?",
   "options": ["Oakport", "Not given", "NULL", "Oakport, Not given"], "answer": 0, "explain": "The city is not NULL, so COALESCE uses it."},
  {"type": "fill", "ask": "Complete the query for customers who have never ordered.",
   "code": L("SELECT first_name, last_name", "FROM customers", "WHERE customer_id [[NOT IN]] (", "  SELECT customer_id", "  FROM [[orders]]);"),
   "extra": ["IS NOT", "games", "="], "explain": "Keep the customers whose number is not in the orders table."},
  {"type": "fill", "ask": "Complete the CASE that puts stock into two bands.",
   "code": L("SELECT title,", "  CASE", "    WHEN stock < 10", "      [[THEN]] 'Low'", "    ELSE 'Fine'", "  [[END]] AS level", "FROM games;"),
   "extra": ["WHEN", "AND", "STOP"], "explain": "WHEN and THEN go together, and END finishes the CASE."},
  {"type": "code", "title": f"{SR} 1 of 6: above the average", "project": True,
   "html": "<p>Your project is to write six reports for the shop owner. Prices are today's prices.</p><p>First, <strong>how many</strong> games cost more than the average price? Show one number.</p><ul><li>Do not type the average yourself.</li></ul>",
   "starter": L("-- Report 1: above the average"),
   "hint": "SELECT COUNT(*) FROM games WHERE price > (SELECT AVG(price) FROM games);",
   "checks": [same("Shows 382", "Count the games with a price above the average price."), SQ, RUNS],
   "solution": L("-- Report 1: above the average", "SELECT COUNT(*)", "FROM games", "WHERE price > (", *AVGP)},
  {"type": "code", "title": f"{SR} 2 of 6: sales by month", "project": True,
   "html": "<p>Show the money taken in for each month of <strong>2026</strong>. The first column is the month, like 2026-01, and the second is the money.</p><ul><li>Round to 2 decimal places, and put January first.</li><li>There are 11 rows, because the orders stop in November.</li></ul>",
   "starter": L("-- Report 2: sales by month"),
   "hint": "strftime('%Y-%m', o.order_date) AS month, then the money from orders, order_items and games, then WHERE o.order_date >= '2026-01-01', then GROUP BY month, then ORDER BY month;",
   "checks": [same("Shows the 11 months in order", "Show each month of 2026 and the money taken in, rounded to 2 places, with January first.", order=True), J2, GB, RUNS],
   "solution": L("-- Report 2: sales by month", "SELECT strftime('%Y-%m',", "    o.order_date) AS month,", *MONEY, *O3, "WHERE o.order_date", "  >= '2026-01-01'", "GROUP BY month", "ORDER BY month;")},
  {"type": "code", "title": f"{SR} 3 of 6: the best customers", "project": True,
   "html": "<p>The owner wants to thank the <strong>5 customers</strong> who have spent the most. Show the <strong>first_name</strong>, <strong>last_name</strong> and the money each one has spent.</p><ul><li>Round to 2 decimal places, and put the biggest first.</li><li>Many customers have the same name, so group by the key too.</li></ul>",
   "starter": L("-- Report 3: best customers"),
   "hint": "Join all four tables, then GROUP BY c.customer_id, c.first_name, c.last_name, then ORDER BY money DESC, then LIMIT 5;",
   "checks": [same("Shows the 5 best customers, biggest first", "Add up price * quantity for each customer_id, round to 2 places, biggest first, and keep 5 rows.", order=True), J3, GB, RUNS],
   "solution": L("-- Report 3: best customers", "SELECT c.first_name,", "  c.last_name,", *MONEY, *C4, "GROUP BY c.customer_id,", "  c.first_name,", "  c.last_name", "ORDER BY money DESC", "LIMIT 5;")},
  {"type": "code", "title": f"{SR} 4 of 6: customers with no orders", "project": True,
   "html": "<p><strong>How many</strong> customers have joined but never ordered? Show one number.</p><ul><li>Use NOT IN with a subquery.</li></ul>",
   "starter": L("-- Report 4: no orders"),
   "hint": "SELECT COUNT(*) FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM orders);",
   "checks": [same("Shows 1,853", "Count the customers whose customer_id is not in orders."), NI, RUNS],
   "solution": L("-- Report 4: no orders", "SELECT COUNT(*)", "FROM customers", "WHERE customer_id NOT IN (", "  SELECT customer_id", "  FROM orders);")},
  {"type": "code", "title": f"{SR} 5 of 6: customers by city", "project": True,
   "html": "<p>Show each city and the number of customers who live there, with the biggest first.</p><ul><li>For customers with no city, show <code>Not given</code>.</li><li>Two cities have the same number. Put those in A to Z order.</li></ul>",
   "starter": L("-- Report 5: customers by city"),
   "hint": "COALESCE(city, 'Not given') AS town, COUNT(*) AS total, then FROM customers, then GROUP BY town, then ORDER BY total DESC, town;",
   "checks": [same("Shows 8 cities and Not given, biggest first", "Show the city, or Not given, and the number of customers, biggest first, then A to Z.", order=True), CO, GB, RUNS],
   "solution": L("-- Report 5: customers by city", "SELECT", "  COALESCE(city,", "    'Not given') AS town,", "  COUNT(*) AS total", "FROM customers", "GROUP BY town", "ORDER BY total DESC,", "  town;")},
  {"type": "code", "title": f"{SR} 6 of 6: customer levels", "project": True,
   "html": "<p>The last report uses everything. Give each customer a <strong>level</strong>, then count the customers in each level.</p><ul><li>0 orders: <code>No orders</code></li><li>1 to 5 orders: <code>Regular</code></li><li>6 or more orders: <code>Star</code></li></ul>"
           "<p>The subquery is written for you. It counts the orders for every customer. Write the outer query: show the level first, then the number of customers.</p>",
   "starter": L("-- Report 6: customer levels", "SELECT total", "FROM (", *table(L("SELECT COUNT(o.order_id)", "  AS total", *LJ, "GROUP BY c.customer_id"))),
   "hint": "Change SELECT total to a CASE: WHEN total = 0 THEN 'No orders', WHEN total <= 5 THEN 'Regular', ELSE 'Star', END AS level. Then a comma and COUNT(*). Add GROUP BY level at the end, after AS t.",
   "checks": [same("Shows the 3 levels, with the right counts", "Show No orders, Regular and Star, each with its number of customers. Check your spelling and capital letters."), CS, GB, LFT, RUNS],
   "solution": L("-- Report 6: customer levels", "SELECT", "  CASE", "    WHEN total = 0", "      THEN 'No orders'", "    WHEN total <= 5", "      THEN 'Regular'", "    ELSE 'Star'", "  END AS level,", "  COUNT(*) AS customers", "FROM (",
                 *table(L("SELECT COUNT(o.order_id)", "  AS total", *LJ, "GROUP BY c.customer_id"), ") AS t"), "GROUP BY level;")},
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
                    try:
                        r = get().execute("\n".join(st["code"])).fetchall()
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
    json.dump({"lessons": lessons}, open(SC2 / "section-4.json", "w"), indent=1, ensure_ascii=False)
    open(SC2 / "section-4.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
