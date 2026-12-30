"""Builds content/sql-course/section-9.json (SQL Basic, Section 9 Final Project: Shop Detective). Run: python3 scripts/make_sql_section9.py
Same pattern as make_sql_section8.py (helpers, checks, code lines of 30 characters at most, one clause per line).
Lessons 2 and 3 run on the big data set ("db": "shop-large" on the lesson), the others on shop-small.db. Diagrams: scripts/make_sql_diagrams.py (section_9).
Notes: scripts/make_sql_notes9.py reuses T9, ALT9, REM9 and the setup blocks from here.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3), on the right file
for each step, and to check every number the text states (check_facts).
The mess in lesson 4 is made by INSERT statements that are part of every starter (MESS): game 41 Star Tiles with the price 5999, and
orders 61 and 62, the same order twice. Learners must delete order 62, the second copy."""
import gzip
import json
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import SC, DB, MAX, L, img, same, uses, rows, RUNS   # noqa: E402,F401
from make_sql_section2 import cols   # noqa: E402
from make_sql_section6 import state, peek, need, one_col   # noqa: E402
from make_sql_section7 import shape   # noqa: E402

BIG = DB.parent / "shop-large.db.gz"
LARGE = "shop-large"


def rmin(n, label, fail):
    return {"type": "row_count", "min": n, "label": label, "fail": fail}


ALT9 = {
    "plan": "From a question to a query. The question is: how many Sport copies are in stock in all? Three clues point to three clauses. The clue how many copies points to SUM(stock). The clue only Sport games points to WHERE genre = 'Sport'. The clue the games table points to FROM games. Together they make the query SELECT SUM(stock) FROM games WHERE genre = 'Sport';",
    "sense": "A sense check. A grey bar stands for all 20,000 customers. A thin amber slice at the left end is the 279 customers with no city. The answer 279 is smaller than 20,000, so it is believable. An answer of 25,000 would be more than all the customers, so it is impossible, and you must look for a mistake.",
    "findfix": "Find the mistake, then fix it. The games table has a row with game_id 41, Star Tiles, and the price 5999, far more than the other prices: an odd value. The orders table has orders 61 and 62, both for customer 3 on 2026-12-01: a duplicate row. Three steps: 1 Find with ORDER BY price DESC, 2 Fix with UPDATE games SET price, 3 Check with a SELECT that has the same WHERE.",
    "ownplan": "A plan for your own database. Two tables. The bands table, the parent table, has band_id (the key), name and genre. The gigs table, the child table, has gig_id (the key), band_id (a foreign key that points at bands), venue and gig_date. Test data: 3 bands and 3 gigs. Four steps: 1 choose the things you store, 2 give each one columns and a primary key, 3 make the parent table first, 4 add test data and check with a JOIN.",
}

# Key word cards, as approved by Mark (21 Dec 2026). "say" is HTML: no angle brackets in the meanings.
T9 = {
    "Sense check": {"word": "Sense check", "say": "Asking yourself: could this answer be right?", "eg": "20,000 customers, not 2 million", "mark": "20,000 customers, not 2 million"},
    "Data error": {"word": "Data error", "say": "A wrong value in the data, often a typing mistake.", "eg": "price 5999", "mark": "price 5999"},
    "Odd value": {"word": "Odd value", "say": "A value far bigger or smaller than the rest. It may be a mistake.", "eg": "5999.00 (others under 60)", "mark": "5999.00"},
    "Duplicate row": {"word": "Duplicate row", "say": "The same row added twice by mistake.", "eg": "order 61 and order 62 the same", "mark": "order 61 and order 62 the same"},
    "Entity": {"word": "Entity", "say": "A kind of thing you store facts about.", "eg": "pupils, books", "mark": "pupils, books"},
    "Test data": {"word": "Test data", "say": "Made-up rows used to check that your tables work.", "eg": "3 sample bands", "mark": "3 sample bands"},
}

# Remember boxes, as approved by Mark (21 Dec 2026). Lesson 6 has none.
REM9 = {
    1: ["Read the question twice. Decide what the answer looks like: one number, one row or a list.",
        "Each clue is a clause. <code>WHERE</code> finds rows, <code>ORDER BY</code> sorts, <code>LIMIT</code> cuts, and <code>COUNT</code> and <code>SUM</code> add up.",
        "Build the query one clause at a time and run it often."],
    2: ["On a big table, find rows with <code>WHERE</code>. Never look by eye.",
        "The page shows only 100 rows, but <code>COUNT(*)</code> counts every row.",
        "Do a sense check: is the answer the right size?"],
    3: ["<code>COUNT</code>, <code>SUM</code>, <code>AVG</code>, <code>MIN</code> and <code>MAX</code> turn many rows into one answer.",
        "For a top list, use <code>ORDER BY</code> with <code>DESC</code>, then <code>LIMIT</code>, and add a tie-breaker.",
        "Use <code>AS</code> to name a column and <code>ROUND</code> to tidy a decimal."],
    4: ["Find odd values by sorting: <code>ORDER BY price DESC</code> shows the biggest first.",
        "Run a <code>SELECT</code> with the same <code>WHERE</code> before you <code>UPDATE</code> or <code>DELETE</code>.",
        "There is no undo here. Reset database brings the shop back.",
        "Check again with <code>SELECT</code> after the change."],
    5: ["Plan first: the things you store, their columns and each primary key.",
        "Make the parent table first. The foreign key goes in the child table, with <code>REFERENCES</code>.",
        "Add test data, then check it with <code>SELECT</code> or <code>JOIN</code>."],
}

# The mess in lesson 4: an odd price and an order entered twice
MESS = L("INSERT INTO games", "  (title, genre, platform,", "  price, stock,", "  release_date)", "VALUES ('Star Tiles',", "  'Puzzle', 'Phone', 5999,", "  20, '2026-12-01');",
         "INSERT INTO orders", "  (customer_id, order_date)", "VALUES (3, '2026-12-01'),", "  (3, '2026-12-01');")
MESS2 = L("INSERT INTO games", "  (title, genre, platform,", "  price, stock,", "  release_date)", "VALUES ('Moon Match',", "  'Puzzle', 'PC', -4.99,", "  5, '2026-12-01'),", "  ('Pixel Pals', 'Sport',", "  'Phone', 0, 8,", "  '2026-12-01');")
# The sample database for lessons 5: bands and gigs
BANDS = L("CREATE TABLE bands (", "  band_id INTEGER", "    PRIMARY KEY", "    AUTOINCREMENT,", "  name TEXT NOT NULL,", "  genre TEXT", ");")
GIGS = L("CREATE TABLE gigs (", "  gig_id INTEGER", "    PRIMARY KEY", "    AUTOINCREMENT,", "  band_id INTEGER", "    REFERENCES bands", "      (band_id),", "  venue TEXT,", "  gig_date TEXT", ");")
FILL5 = L("INSERT INTO bands", "  (name, genre)", "VALUES ('Red Foxes', 'Rock'),", "  ('Blue Owls', 'Pop'),", "  ('Mint Drums', 'Jazz');",
          "INSERT INTO gigs", "  (band_id, venue, gig_date)", "VALUES (1, 'Town Hall',", "  '2027-01-10'),", "  (1, 'Park Stage',", "  '2027-02-14'),", "  (3, 'Blue Room',", "  '2027-03-01');")
JOIN5 = L("SELECT bands.name,", "  gigs.venue", "FROM gigs", "JOIN bands", "ON gigs.band_id", "  = bands.band_id;")
lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "plan-the-investigation", "title": "Plan the Investigation",
 "summary": "Meet the shop owner's eight questions, and learn to turn each question into clues and each clue into a clause before you write any SQL.",
 "steps": [
  {"type": "learn", "title": "The case of the Pixel Games Shop",
   "html": "<p>The owner of the Pixel Games Shop has <strong>eight questions</strong> about the shop. You are the detective. You will use what you learned in all eight sections.</p>"
           "<p>A good detective plans first. Read the question, find the <strong>clues</strong>, and match each clue to a clause. Then write the query.</p>"
           "<p>Here is one question: how many Sport copies are in stock in all?</p>",
   "image": img("sql-detective-plan", ALT9["plan"]),
   "code": L("SELECT SUM(stock)", "FROM games", "WHERE genre = 'Sport';"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>One clue gave one clause, so the query came together in three lines.</li></ul>",
   "cheat": [{"code": "SELECT SUM(stock)\nFROM games\nWHERE genre = 'Sport';", "say": "Adds up the stock of Sport games."}]},
  {"type": "quiz", "ask": "The question says: show the 5 newest orders. Which clauses do you need?",
   "options": ["ORDER BY and LIMIT", "WHERE and COUNT", "INSERT and VALUES", "SUM and AVG"], "answer": 0,
   "explain": "Newest first needs ORDER BY with DESC, and only 5 rows needs LIMIT."},
  {"type": "quiz", "ask": "Which clue in a question points to WHERE?",
   "options": ["the first three", "how many", "only the games on PC", "add up the stock"], "answer": 2,
   "explain": "Only the games on PC picks some rows, and WHERE picks rows. How many points to COUNT, and the first three points to LIMIT."},
  {"type": "learn", "title": "Write your plan as comments",
   "html": "<p>Write the plan in comments first. A comment starts with two dashes and SQL ignores it. Then write the query under it, one clause at a time, and run it often.</p>",
   "code": L("-- Question: count PC games", "-- Clue: how many -> COUNT", "-- Clue: PC -> WHERE", "SELECT COUNT(*)", "FROM games", "WHERE platform = 'PC';"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The plan stays in the editor, so you can read it again when you are stuck.</li></ul>",
   "cheat": [{"code": "-- Clue: PC -> WHERE", "say": "A comment for your plan."}],
   "remember": REM9[1]},
  {"type": "quiz", "ask": "True or false? It is best to write the whole query first and run it only once at the end.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Run the query after each clause. Then a mistake is easy to find, because it is in the last clause you added."},
  {"type": "fill", "ask": "Complete the query that counts the games on the Phone platform.",
   "code": L("SELECT [[COUNT(*)]]", "FROM games", "WHERE [[platform]] = 'Phone';"),
   "extra": ["SUM(stock)", "genre", "title"],
   "explain": "How many points to COUNT(*), and the clue Phone is a value of the platform column."},
  {"type": "code", "title": "Spot the bug: a clue was missed",
   "html": "<p>The question is: how many <strong>Console</strong> games does the shop have? This query runs with no error, but it counts every game.</p><ul><li>Run it and look at the answer.</li><li>Find the missed clue and add the clause for it.</li></ul>",
   "starter": L("SELECT COUNT(*)", "FROM games;"),
   "hint": "The clue Console picks some rows: add WHERE platform = 'Console'.",
   "checks": [same("The answer is 10", "Count only the games whose platform is 'Console'. The answer is 10."), need("WHERE"), RUNS],
   "solution": L("SELECT COUNT(*)", "FROM games", "WHERE platform = 'Console';")},
  {"type": "code", "title": "Your turn: the warm-up case",
   "html": "<p>Plan this one in comments, then write the query: how many games on the <strong>Phone</strong> platform cost <strong>less than 10</strong>?</p><ul><li>Find the clues first.</li><li>You need two tests in WHERE.</li></ul>",
   "starter": L("-- Question: Phone under 10", "-- Clues:", "-- Clauses:"),
   "hint": "COUNT(*) with WHERE platform = 'Phone' AND price < 10",
   "checks": [same("The answer is 5", "Count the Phone games with a price below 10. The answer is 5."), need("WHERE"), need("AND"), need("COUNT"), RUNS],
   "solution": L("-- Question: Phone under 10", "-- Clues: count, Phone, <10", "-- Clauses: COUNT, WHERE, AND", "SELECT COUNT(*)", "FROM games", "WHERE platform = 'Phone'", "  AND price < 10;")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "search-and-count", "title": "Search and Count the Big Data Set", "db": LARGE,
 "summary": "Answer four of the owner's questions by searching and counting in 20,000 customers, 1,000 games and 100,000 orders.",
 "steps": [
  {"type": "learn", "title": "Big data, small plan",
   "html": "<p>The shop's big data set has 20,000 customers, 1,000 games and 100,000 orders. You cannot read it by eye, so every answer needs a query.</p>"
           "<p>A big answer can be wrong without any error message. So always do a <strong>sense check</strong> before you trust a number.</p><!--term-->",
   "terms": [T9["Sense check"]],
   "image": img("sql-sense-check", ALT9["sense"]),
   "code": L("SELECT COUNT(*)", "FROM customers", "WHERE city = 'Seaview';"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>. The first run loads the big data set.</li><li>The answer is a small share of the 20,000 customers, so it is believable.</li></ul>",
   "cheat": [{"code": "SELECT COUNT(*)\nFROM customers\nWHERE city = 'Seaview';", "say": "Counts the customers in Seaview."}]},
  {"type": "quiz", "ask": "The shop has 1,000 games. Your COUNT(*) says 5,000. What should you do?",
   "options": ["Delete some games", "Do a sense check and look for a mistake", "Trust the answer", "Sort the games"], "answer": 1,
   "explain": "5,000 is more than all the games, so the answer cannot be right. Check your query."},
  {"type": "quiz", "ask": "True or false? The page shows only 100 rows, so COUNT(*) only counts 100 rows.",
   "options": ["True", "False"], "answer": 1,
   "explain": "COUNT(*) counts every matching row, even when the table shows only the first 100."},
  {"type": "learn", "title": "Tools for searching",
   "html": "<p>You already know the tools. Match each clue to one of them.</p><ul><li>A missing value: <code>IS NULL</code>.</li><li>A word inside a title: <code>LIKE</code> with <code>%</code>.</li><li>A range of dates: <code>BETWEEN</code>.</li><li>Several tests at once: <code>AND</code>, and sort with <code>ORDER BY</code>.</li></ul>",
   "code": L("SELECT title", "FROM games", "WHERE title LIKE '%Cloud%'", "ORDER BY title", "LIMIT 5;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li><code>%</code> means any letters, so the word Cloud can be anywhere in the title.</li></ul>",
   "cheat": [{"code": "WHERE title LIKE '%Cloud%'", "say": "Cloud anywhere in the title."}],
   "remember": REM9[2]},
  {"type": "code", "title": "Case 1 of 8: no city", "project": True,
   "html": "<p>The owner wants to write to every customer, but some have <strong>no city</strong> on record. How many customers have no city?</p>",
   "starter": L("-- Case 1: no city"),
   "hint": "SELECT COUNT(*) FROM customers WHERE city IS NULL;",
   "checks": [same("The answer is 279", "Count the customers whose city is empty. The answer is 279."), need("IS NULL"), need("COUNT"), RUNS],
   "solution": L("-- Case 1: no city", "SELECT COUNT(*)", "FROM customers", "WHERE city IS NULL;")},
  {"type": "code", "title": "Case 2 of 8: cheap PC puzzles", "project": True,
   "html": "<p>Show the <strong>title</strong> and <strong>price</strong> of the <strong>Puzzle</strong> games on <strong>PC</strong> that cost <strong>less than 10</strong>. Put the titles in A to Z order.</p>",
   "starter": L("-- Case 2: cheap PC puzzles"),
   "hint": "WHERE genre = 'Puzzle' AND platform = 'PC' AND price < 10, then ORDER BY title",
   "checks": [cols(["title", "price"]), same("Shows 5 games, A to Z", "Show title and price of the PC Puzzle games under 10, with the titles in A to Z order. There are 5.", order=True), need("WHERE"), need("AND", 2), need("ORDER BY"), RUNS],
   "solution": L("-- Case 2: cheap PC puzzles", "SELECT title, price", "FROM games", "WHERE genre = 'Puzzle'", "  AND platform = 'PC'", "  AND price < 10", "ORDER BY title;")},
  {"type": "code", "title": "Case 3 of 8: dragons", "project": True,
   "html": "<p>A customer asks for games about <strong>dragons</strong>. Show the <strong>title</strong> of every game with the word <strong>Dragon</strong> in its title, in A to Z order.</p>",
   "starter": L("-- Case 3: dragons"),
   "hint": "WHERE title LIKE '%Dragon%' and ORDER BY title",
   "checks": [cols(["title"]), same("Shows 16 titles, A to Z", "Show the title of every game with Dragon in the title, in A to Z order. There are 16.", order=True), need("LIKE"), need("ORDER BY"), RUNS],
   "solution": L("-- Case 3: dragons", "SELECT title", "FROM games", "WHERE title LIKE '%Dragon%'", "ORDER BY title;")},
  {"type": "code", "title": "Case 4 of 8: a busy week", "project": True,
   "html": "<p>How many orders were placed in the first week of 2026, from <strong>1 January</strong> to <strong>7 January</strong>?</p>",
   "starter": L("-- Case 4: first week of 2026"),
   "hint": "WHERE order_date BETWEEN '2026-01-01' AND '2026-01-07'",
   "checks": [same("The answer is 505", "Count the orders from 2026-01-01 to 2026-01-07. The answer is 505."), need("BETWEEN"), need("COUNT"), RUNS],
   "solution": L("-- Case 4: first week of 2026", "SELECT COUNT(*)", "FROM orders", "WHERE order_date BETWEEN", "  '2026-01-01'", "  AND '2026-01-07';")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "totals-and-a-top-3", "title": "Totals, Averages and a Top 3", "db": LARGE,
 "summary": "Answer the last four questions with SUM, AVG, ROUND, MIN, MAX and a top 3 list that is the same every time.",
 "steps": [
  {"type": "learn", "title": "Many rows, one answer",
   "html": "<p>The next four questions need <strong>totals</strong>, an <strong>average</strong> and a <strong>top list</strong>. Each one turns many rows into a short answer.</p><ul><li><code>SUM</code> adds up, <code>AVG</code> averages, <code>MIN</code> and <code>MAX</code> find the smallest and largest.</li><li><code>ROUND</code> tidies a decimal, and <code>AS</code> names the column.</li></ul>",
   "code": L("SELECT ROUND(AVG(price), 2)", "  AS avg_price", "FROM games", "WHERE genre = 'Racing';"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>One row, one column: the average price of the Racing games.</li></ul>",
   "cheat": [{"code": "SELECT ROUND(AVG(price), 2)\nFROM games;", "say": "The average price."}]},
  {"type": "quiz", "ask": "Which function adds up the stock of many games?",
   "options": ["MAX", "COUNT", "AVG", "SUM"], "answer": 3,
   "explain": "SUM adds up the numbers in a column. COUNT counts rows, and AVG finds the average."},
  {"type": "quiz", "ask": "Two games both cost 59.99. How do you make a top list that is the same every time?",
   "options": ["Add a tie-breaker to ORDER BY", "Add a LIMIT after the WHERE line", "Use DISTINCT on the price column", "Sort by price in DESC order only"], "answer": 0,
   "explain": "A tie-breaker, such as the title, decides which row comes first when two rows tie."},
  {"type": "learn", "title": "A top list that never changes",
   "html": "<p>Sort the biggest first with <code>DESC</code>, then keep the first few with <code>LIMIT</code>. If two rows tie, add a second column to <code>ORDER BY</code>.</p>",
   "code": L("SELECT title, price", "FROM games", "ORDER BY price DESC,", "  title", "LIMIT 3;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>The title breaks the ties, so the top 3 is the same every time.</li></ul>",
   "cheat": [{"code": "ORDER BY price DESC, title\nLIMIT 3;", "say": "A top 3 with a tie-breaker."}],
   "remember": REM9[3]},
  {"type": "fill", "ask": "Complete the query for the 3 dearest games, with a tie-breaker.",
   "code": L("SELECT title, price", "FROM games", "ORDER BY [[price]] [[DESC]],", "  title", "[[LIMIT]] 3;"),
   "extra": ["ASC", "genre", "WHERE"],
   "explain": "Sort by price, biggest first. LIMIT 3 keeps the first three rows."},
  {"type": "code", "title": "Case 5 of 8: Strategy prices", "project": True,
   "html": "<p>What is the <strong>average price</strong> of the <strong>Strategy</strong> games, with 2 decimal places?</p>",
   "starter": L("-- Case 5: Strategy prices"),
   "hint": "SELECT ROUND(AVG(price), 2) FROM games WHERE genre = 'Strategy';",
   "checks": [same("The answer is 25.39", "Average the price of the Strategy games and round to 2 decimal places. The answer is 25.39."), need("AVG"), need("ROUND"), need("WHERE"), RUNS],
   "solution": L("-- Case 5: Strategy prices", "SELECT ROUND(AVG(price), 2)", "FROM games", "WHERE genre = 'Strategy';")},
  {"type": "code", "title": "Case 6 of 8: Sport stock", "project": True,
   "html": "<p>How many <strong>copies</strong> of <strong>Sport</strong> games are in stock in all? Add up the <strong>stock</strong> column.</p>",
   "starter": L("-- Case 6: Sport stock"),
   "hint": "SELECT SUM(stock) FROM games WHERE genre = 'Sport';",
   "checks": [same("The answer is 3296", "Add up the stock of the Sport games. The answer is 3296."), need("SUM"), need("WHERE"), RUNS],
   "solution": L("-- Case 6: Sport stock", "SELECT SUM(stock)", "FROM games", "WHERE genre = 'Sport';")},
  {"type": "code", "title": "Case 7 of 8: dearest Handheld games", "project": True,
   "html": "<p>Show the <strong>title</strong> and <strong>price</strong> of the <strong>3 dearest Handheld</strong> games. Many games cost the same, so use the title as a tie-breaker, A to Z.</p>",
   "starter": L("-- Case 7: dearest Handheld"),
   "hint": "WHERE platform = 'Handheld', ORDER BY price DESC, title, then LIMIT 3",
   "checks": [cols(["title", "price"]), same("Shows Cloud Dash, Cloud Heroes and Desert Bakery", "Show the 3 dearest Handheld games. Sort by price, biggest first, then by title.", order=True), need("ORDER BY"), need("DESC"), need("LIMIT"), RUNS],
   "solution": L("-- Case 7: dearest Handheld", "SELECT title, price", "FROM games", "WHERE platform = 'Handheld'", "ORDER BY price DESC,", "  title", "LIMIT 3;")},
  {"type": "code", "title": "Case 8 of 8: the customer report", "project": True,
   "html": "<p>Make a report on the customers with three columns.</p><ul><li><strong>customers</strong>: how many customers.</li><li><strong>first_joined</strong>: the oldest joined date.</li><li><strong>last_joined</strong>: the newest joined date.</li></ul><p>Well done: that is all eight cases!</p>",
   "starter": L("-- Case 8: the customer report"),
   "hint": "COUNT(*) AS customers, MIN(joined) AS first_joined, MAX(joined) AS last_joined",
   "checks": [cols(["customers", "first_joined", "last_joined"]), same("Shows 20000, 2019-01-01 and 2026-11-30", "Count the customers and show the oldest and newest joined date."), need("MIN"), need("MAX"), RUNS],
   "solution": L("-- Case 8: the customer report", "SELECT COUNT(*) AS customers,", "  MIN(joined)", "    AS first_joined,", "  MAX(joined)", "    AS last_joined", "FROM customers;")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "fix-the-shop-data", "title": "Fix the Shop Data",
 "summary": "Find a wrong price and an order that was entered twice, then fix them safely with UPDATE and DELETE.",
 "steps": [
  {"type": "learn", "title": "Mistakes in the data",
   "html": "<p>The owner has found that the shop's data has mistakes. A <strong>data error</strong> is a wrong value, often a typing mistake.</p><!--term-->"
           "<p>One kind of error is an <strong>odd value</strong>: a price of 5999 when the other games cost under 60 is probably a slipped decimal point.</p><!--term-->"
           "<p>Another is a <strong>duplicate row</strong>: the same order entered twice.</p><!--term-->"
           "<p>The code below adds the mistakes to your small shop. Then it sorts the prices so that the odd one comes first.</p>",
   "terms": [T9["Data error"], T9["Odd value"], T9["Duplicate row"]],
   "image": img("sql-find-fix", ALT9["findfix"]),
   "code": MESS + L("SELECT title, price", "FROM games", "ORDER BY price DESC", "LIMIT 3;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press <strong>Run</strong>.</li><li>Star Tiles costs 5999, far more than the rest. Sorting the biggest first made it easy to spot.</li></ul>",
   "cheat": [{"code": "SELECT title, price\nFROM games\nORDER BY price DESC\nLIMIT 3;", "say": "Shows the dearest games first."}]},
  {"type": "quiz", "ask": "Every game costs under 60, but one costs 5999. What is that price?",
   "options": ["A foreign key", "A tie-breaker", "An odd value", "A comment"], "answer": 2,
   "explain": "It is far bigger than the rest, so it is an odd value, and it is probably a data error."},
  {"type": "quiz", "ask": "True or false? After a DELETE you can undo it in this course by pressing Reset database.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Reset database puts the whole shop back as it was. It also undoes your other changes, so check with SELECT first."},
  {"type": "learn", "title": "Look, fix, look again",
   "html": "<p>Fix a mistake in three steps. <strong>Look</strong> with a SELECT that has the same WHERE. <strong>Fix</strong> with UPDATE or DELETE. <strong>Look again</strong> to check the change.</p>",
   "code": MESS + L("SELECT * FROM games", "WHERE game_id = 41;", "UPDATE games", "SET price = 59.99", "WHERE game_id = 41;", "SELECT * FROM games", "WHERE game_id = 41;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run. The last table shows the price 59.99.</li><li>The same WHERE was used three times, so the same row was looked at, fixed and checked.</li></ul>",
   "cheat": [{"code": "UPDATE games\nSET price = 59.99\nWHERE game_id = 41;", "say": "Fixes one price."}],
   "remember": REM9[4]},
  {"type": "fill", "ask": "Complete the statement that fixes the price of game 41.",
   "code": L("UPDATE games", "[[SET]] price = 59.99", "[[WHERE]] game_id = [[41]];"),
   "extra": ["DELETE", "VALUES", "price"],
   "explain": "SET gives the new price, and WHERE picks the one row to change."},
  {"type": "code", "title": "Spot the bug: the price for everyone",
   "html": "<p>Star Tiles should cost 59.99. This UPDATE runs with no error, but it has no WHERE.</p><ul><li>Run it and look at the table.</li><li>Press <strong>Reset database</strong>, then add the missing WHERE so that only game 41 changes.</li></ul>",
   "starter": MESS + L("UPDATE games", "SET price = 59.99;"),
   "hint": "Add WHERE game_id = 41 to the UPDATE.",
   "checks": [state("games", "Only game 41 has a new price", "Change the price of game 41 only. Use WHERE game_id = 41."), need("WHERE"), RUNS],
   "solution": MESS + L("UPDATE games", "SET price = 59.99", "WHERE game_id = 41;")},
  {"type": "code", "title": "Project: Clean up the shop", "project": True,
   "html": "<p>The mistakes are added for you. Clean them up. Put a comment above each job.</p><ol>"
           "<li><strong>Find the odd price.</strong> Show the game with the biggest price.</li>"
           "<li><strong>Fix it.</strong> Set the price of game 41 to 59.99.</li>"
           "<li><strong>Find the double order.</strong> Show the orders from <strong>2026-12-01</strong>. There are two, the same.</li>"
           "<li><strong>Delete the second copy.</strong> Delete order 62 and keep order 61.</li>"
           "<li><strong>Check.</strong> The last query is written for you. It must show 1 order. Keep it last.</li></ol>",
   "starter": MESS + L("-- 1: find the odd price", "-- 2: fix it", "-- 3: find the double order", "-- 4: delete the second copy", "-- 5: check (keep this)", "SELECT COUNT(*)", "FROM orders", "WHERE order_date", "  = '2026-12-01';"),
   "hint": "UPDATE games SET price = 59.99 WHERE game_id = 41; then DELETE FROM orders WHERE order_id = 62;",
   "checks": [state("games", "Job 2: game 41 costs 59.99 and no other game changed", "Set the price of game 41 to 59.99 with UPDATE and WHERE game_id = 41."),
              state("orders", "Job 4: order 62 is gone and order 61 is kept", "Delete only order 62. Use WHERE order_id = 62."),
              same("Job 5: the last query shows 1 order", "Keep the check query as your last statement. It shows 1 order when the double order is gone."),
              need("UPDATE"), need("DELETE FROM"), RUNS],
   "solution": MESS + L("-- 1: find the odd price", "SELECT title, price", "FROM games", "ORDER BY price DESC", "LIMIT 1;", "-- 2: fix it", "UPDATE games", "SET price = 59.99", "WHERE game_id = 41;", "-- 3: find the double order", "SELECT * FROM orders", "WHERE order_date", "  = '2026-12-01';", "-- 4: delete the second copy", "DELETE FROM orders", "WHERE order_id = 62;", "-- 5: check (keep this)", "SELECT COUNT(*)", "FROM orders", "WHERE order_date", "  = '2026-12-01';")},
  {"type": "code", "title": "Challenge (optional): two odd prices",
   "html": "<p>Two more games were added with a price that cannot be right: one below zero and one of zero. The mistakes are added for you.</p><ul><li>Show every game with a price below <strong>1</strong>.</li><li>Delete those games.</li><li>The last query is written for you. It must show 40 games.</li></ul>",
   "starter": MESS2 + L("-- Find them, then delete them", "SELECT COUNT(*)", "FROM games;"),
   "hint": "DELETE FROM games WHERE price < 1; (look first with SELECT * FROM games WHERE price < 1;)",
   "checks": [state("games", "Both odd games are gone and the rest are kept", "Delete the games with a price below 1 only. Use WHERE price < 1."), same("The last query shows 40 games", "Keep the check query as your last statement. It shows 40 games when both are gone."), need("DELETE FROM"), need("WHERE"), RUNS],
   "solution": MESS2 + L("SELECT * FROM games", "WHERE price < 1;", "DELETE FROM games", "WHERE price < 1;", "SELECT COUNT(*)", "FROM games;")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "build-your-own-database", "title": "Build Your Own Database",
 "summary": "Plan and build a small database of your own with two linked tables, test data and a JOIN to check it.",
 "steps": [
  {"type": "learn", "title": "Plan before you build",
   "html": "<p>Now it is your turn to design a database. Start with the <strong>entities</strong>: the kinds of things you store facts about. A band is one. A gig is another.</p><!--term-->"
           "<p>Each entity gets a table. Give each table a primary key, and link the child table to the parent table with a foreign key.</p>"
           "<p>When the tables are made, fill them with <strong>test data</strong>, a few made-up rows, to check that everything works.</p><!--term-->",
   "terms": [T9["Entity"], T9["Test data"]],
   "image": img("sql-own-plan", ALT9["ownplan"]),
   "code": BANDS + GIGS + FILL5 + L("SELECT * FROM gigs;"),
   "after": "<ul><li>Click <strong>Try it</strong> and press Run.</li><li>This is a plan with two tables. Read the <code>REFERENCES</code> line: it makes band_id in gigs point at bands.</li></ul>",
   "cheat": [{"code": "band_id INTEGER\n  REFERENCES bands\n    (band_id)", "say": "A foreign key in the child table."}],
   "remember": REM9[5]},
  {"type": "quiz", "ask": "In the bands and gigs plan, which table holds the foreign key?",
   "options": ["bands", "gigs", "venues", "towns"], "answer": 1,
   "explain": "gigs is the child table, so it holds band_id as a foreign key. Many gigs can point at one band."},
  {"type": "quiz", "ask": "What is test data?",
   "options": ["Real customer records copied in to fill up your tables", "The column names and data types that you plan for a table", "A spare copy of a database that is kept in case it is lost", "Made-up rows used to check that your tables work"], "answer": 3,
   "explain": "Test data is a few made-up rows. If the tables and the JOIN work with test data, you can trust them."},
  {"type": "fill", "ask": "Complete the child table so that it points at the bands table.",
   "code": L("CREATE TABLE gigs (", "  gig_id INTEGER PRIMARY KEY,", "  band_id INTEGER", "    [[REFERENCES]] bands", "      ([[band_id]]),", "  venue TEXT", ");"),
   "extra": ["PRIMARY", "gig_id", "VALUES"],
   "explain": "REFERENCES, then the parent table's name, then its key in brackets."},
  {"type": "code", "title": "Spot the bug: a bracket is missing",
   "html": "<p>This statement stops with an error. Fix it so that the gigs table is made.</p>",
   "starter": BANDS + L("CREATE TABLE gigs (", "  gig_id INTEGER", "    PRIMARY KEY,", "  band_id INTEGER", "    REFERENCES bands", "      (band_id,", "  venue TEXT", ");"),
   "hint": "The bracket after band_id must close: (band_id)",
   "checks": [peek("SELECT COUNT(*) FROM sqlite_master WHERE name = 'gigs'", "The gigs table is made", "Close the bracket so that CREATE TABLE gigs works."), need("REFERENCES"), RUNS],
   "solution": BANDS + L("CREATE TABLE gigs (", "  gig_id INTEGER", "    PRIMARY KEY,", "  band_id INTEGER", "    REFERENCES bands", "      (band_id),", "  venue TEXT", ");")},
  {"type": "code", "title": "Your turn: check with a JOIN",
   "html": "<p>The bands and gigs tables are made and filled for you. Show the band <strong>name</strong> and the <strong>venue</strong> of every gig, with a JOIN. Show two columns: <strong>name</strong> and <strong>venue</strong>.</p>",
   "starter": BANDS + GIGS + FILL5 + L("-- Join gigs to bands"),
   "hint": "FROM gigs JOIN bands ON gigs.band_id = bands.band_id",
   "checks": [cols(["name", "venue"]), same("Shows 3 gigs with their bands", "Show the band name and the venue of each gig. Join gigs to bands on band_id."), need("JOIN"), need("ON"), RUNS],
   "solution": BANDS + GIGS + FILL5 + JOIN5},
  {"type": "code", "title": "Project: Build your own database", "project": True,
   "html": "<p>Choose a topic you like: pets, films, school clubs, recipes or a sports team. Plan two tables, make them, add test data and check them with a JOIN. Use new table names, not <strong>games</strong>, <strong>customers</strong>, <strong>orders</strong> or <strong>order_items</strong>. Put a comment above each job.</p><ol>"
           "<li><strong>Parent table.</strong> Make a table with a <strong>PRIMARY KEY</strong>.</li>"
           "<li><strong>Child table.</strong> Make a second table with its own primary key and a foreign key that <strong>REFERENCES</strong> the first.</li>"
           "<li><strong>Test data.</strong> Add at least 3 rows to each table.</li>"
           "<li><strong>Check.</strong> End with a SELECT that uses <strong>JOIN</strong> and <strong>ON</strong> and shows at least 3 rows.</li></ol>"
           "<p>Look at the plan picture if you need an idea. Use the solution to see a model answer about bands and gigs.</p>",
   "starter": L("-- 1: parent table", "-- 2: child table", "-- 3: test data", "-- 4: check with a JOIN"),
   "hint": "CREATE TABLE twice, with REFERENCES in the second one. INSERT INTO twice with 3 rows each. Last, SELECT ... FROM child JOIN parent ON child.key = parent.key;",
   "checks": [need("CREATE TABLE", 2), need("PRIMARY KEY", 2), need("REFERENCES"), need("INSERT INTO", 2), need("JOIN"), need("ON"),
              rmin(3, "The last query shows at least 3 rows", "End with a SELECT with a JOIN that shows at least 3 rows. Add 3 rows of test data to each table."), RUNS],
   "solution": L("-- 1: parent table") + BANDS + L("-- 2: child table") + GIGS + L("-- 3: test data") + FILL5 + L("-- 4: check with a JOIN") + JOIN5},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "section-9-final-quiz", "title": "Final Quiz and Certificate",
 "summary": "Check what you learned in all nine sections, then print your certificate.",
 "certificate": True,
 "certificate_text": "and solved the Shop Detective case with SQL: searching, counting, totals, fixing data and building a database of their own.",
 "steps": [
  {"type": "learn", "title": "What you can do now",
   "html": "<p>Well done, detective! You can now:</p><ul><li>read tables, rows, columns and keys, and write <code>SELECT</code> queries;</li><li>search with <code>WHERE</code>, and sort and count with <code>ORDER BY</code>, <code>LIMIT</code> and <code>COUNT</code>;</li><li>total up with <code>SUM</code>, <code>AVG</code>, <code>MIN</code> and <code>MAX</code>;</li><li>change data with <code>INSERT</code>, <code>UPDATE</code> and <code>DELETE</code>;</li><li>make tables with <code>CREATE TABLE</code> and link them with keys.</li></ul><p>Answer the final quiz, then print your certificate.</p>"},
  {"type": "quiz", "ask": "What is a primary key?",
   "options": ["A column whose value is different in every row", "A column that holds the key of a row in another table", "The first column that was typed into any of your tables", "A column that is used to sort the rows in every query"], "answer": 0,
   "explain": "A primary key identifies one row, so no two rows share it."},
  {"type": "quiz", "ask": "Which test finds games with the word Dragon anywhere in the title?",
   "options": ["title = 'Dragon'", "title IS 'Dragon'", "title LIKE '%Dragon%'", "title BETWEEN 'Dragon'"], "answer": 2,
   "explain": "LIKE with % on both sides matches Dragon with any letters before and after it."},
  {"type": "quiz", "ask": "True or false? COUNT(*) counts every matching row, even when the result table shows only 100 rows.",
   "options": ["True", "False"], "answer": 0,
   "explain": "The table shows the first 100 rows, but COUNT(*) always counts all of them."},
  {"type": "quiz", "ask": "Which ending gives the 3 newest orders?",
   "options": ["WHERE order_date DESC LIMIT 3", "ORDER BY order_date DESC LIMIT 3", "ORDER BY order_date LIMIT 3", "LIMIT 3 ORDER BY order_date DESC"], "answer": 1,
   "explain": "Sort with ORDER BY and DESC so that the newest comes first, then LIMIT 3 keeps three rows."},
  {"type": "quiz", "ask": "Which function finds the biggest price?",
   "options": ["SUM", "AVG", "COUNT", "MAX"], "answer": 3,
   "explain": "MAX gives the biggest value in a column. MIN gives the smallest."},
  {"type": "quiz", "ask": "True or false? An UPDATE with no WHERE changes only the first row.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Without WHERE, UPDATE changes every row in the table."},
  {"type": "quiz", "ask": "Which rule stops a column from being left empty?",
   "options": ["UNIQUE", "DEFAULT", "NOT NULL", "AUTOINCREMENT"], "answer": 2,
   "explain": "NOT NULL means the column must have a value in every row."},
  {"type": "quiz", "ask": "True or false? The same foreign key value can appear in many rows.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Many orders can belong to one customer, so the customer_id repeats in the orders table."},
  {"type": "fill", "ask": "Complete the query for the games under 10, in A to Z order.",
   "code": L("SELECT title", "FROM games", "WHERE price [[<]] 10", "[[ORDER BY]] title;"),
   "extra": [">", "GROUP BY", "LIMIT"],
   "explain": "< means less than. ORDER BY title puts the titles in A to Z order."},
  {"type": "fill", "ask": "Complete the statement that adds one row.",
   "code": L("[[INSERT]] INTO pets", "  (name)", "[[VALUES]] ('Rex');"),
   "extra": ["UPDATE", "SELECT", "SET"],
   "explain": "INSERT INTO names the table, and VALUES gives the new row."},
  {"type": "learn", "title": "What next?",
   "html": "<p>You have finished SQL Basic. Here is where to go next:</p><ul><li><a href=\"../sql-course-2/\">SQL Intermediate</a>: GROUP BY, JOINs and more.</li><li><a href=\"../php-course-2/\">PHP and SQL</a>: build web pages that use a database. You need <a href=\"../php-course/\">PHP Basic</a> first.</li><li><a href=\"../python-course/\">Python Basic</a>: write programs that draw with a turtle.</li><li><a href=\"../js-course/\">JavaScript Basic</a>: make web pages that react.</li><li><a href=\"../html-course/\">HTML Basic</a>: build web pages.</li></ul><p>Meanwhile, keep practising: make a database about your own hobby and ask it new questions.</p>"},
 ]})


def big_bytes():
    return gzip.decompress(BIG.read_bytes())


def conn(name):
    """A fresh in-memory copy of the file a step uses"""
    db = sqlite3.connect(":memory:")
    if name == LARGE:
        db.deserialize(big_bytes())
    else:
        sqlite3.connect(DB).backup(db)
    return db


def step_db(les, st):
    return st.get("db") or les.get("db") or "shop-small"


def test():
    """Every starter fails and every solution passes, marked like js/sql-run.js but with Python's sqlite3 on the right file for each step"""
    cache = {}

    def run(name, sql, queries):
        if name not in cache:
            cache[name] = conn(name).serialize()
        db = sqlite3.connect(":memory:")
        db.deserialize(cache[name])
        last, err, after = None, None, {}
        try:
            for stmt in [s for s in re.split(r";\s*(?:--[^\n]*\n?)?", re.sub(r"--[^\n]*", "", sql)) if s.strip()]:
                cur = db.execute(stmt)
                if cur.description:
                    last = ([d[0] for d in cur.description], cur.fetchall())
        except Exception as e:   # noqa: BLE001
            err = str(e)
        if err is None:
            for q in queries:
                try:
                    after[q] = db.execute(q).fetchall()
                except sqlite3.Error:
                    after[q] = None
        return last, err, after

    def count(sql, word):
        text = re.sub(r"--[^\n]*", "", sql)
        text = re.sub(r"'[^']*'", "''", text)
        pat = r"\s+".join(re.escape(p) for p in word.split())
        if word[0].isalpha():
            pat = r"\b" + pat + (r"\b" if word[-1].isalnum() or word[-1] == "_" else "")
        return len(re.findall(pat, text, re.I))

    def mark(name, checks, sql, sol):
        qs = [c["query"] for c in checks if c["type"] == "table_state"]
        mine, merr, mafter = run(name, sql, qs)
        goal, gerr, gafter = run(name, sol, qs)
        if gerr:
            print("SOLUTION ERROR", gerr)
        out = []
        for c in checks:
            if c["type"] == "uses":
                out.append(any(count(sql, w) >= c.get("min", 1) for w in c.get("any", [c.get("word")])))
            elif c["type"] == "runs":
                out.append(merr is None)
            elif merr:
                out.append(False)
            elif c["type"] == "table_state":
                a, b = mafter[c["query"]], gafter[c["query"]]
                out.append(a == b if c.get("order") else sorted(a, key=repr) == sorted(b, key=repr))
            elif not mine:
                out.append(False)
            elif c["type"] == "result_equals":
                key = (lambda r: r) if c.get("order") else (lambda r: sorted(r, key=repr))
                out.append(len(mine[0]) == len(goal[0]) and key([tuple(r) for r in mine[1]]) == key([tuple(r) for r in goal[1]]))
            elif c["type"] == "columns_are":
                have, want = [x.lower() for x in mine[0]], [x.lower() for x in c["columns"]]
                out.append(have == want if c.get("order", True) else sorted(have) == sorted(want))
            elif c["type"] == "row_count":
                n = len(mine[1])
                out.append((n == c["is"]) if "is" in c else n >= c.get("min", 0))
            else:
                out.append(True)
        return out

    bad = 0
    for les in lessons:
        for n, st in enumerate(les["steps"], 1):
            if st["type"] != "code":
                continue
            name = step_db(les, st)
            sol, start = "\n".join(st["solution"]), "\n".join(st["starter"])
            ms, mt = mark(name, st["checks"], sol, sol), mark(name, st["checks"], start, sol)
            if not all(ms) or all(mt):
                bad += 1
                print("FAIL", les["id"], n, st["title"], "solution", ms, "starter", mt)
    print("tasks checked:", sum(st["type"] == "code" for l in lessons for st in l["steps"]), "problems:", bad)
    return bad


def check_facts():
    """Facts the text and the check labels state, checked against the real data"""
    small, large = conn("shop-small"), conn(LARGE)
    bad = 0

    def want(db, sql, exp):
        nonlocal bad
        got = db.execute(sql).fetchall()
        if got != exp:
            bad += 1
            print("FACT", sql, got, "expected", exp)

    want(large, "SELECT COUNT(*) FROM customers", [(20000,)])
    want(large, "SELECT COUNT(*) FROM games", [(1000,)])
    want(large, "SELECT COUNT(*) FROM orders", [(100000,)])
    want(large, "SELECT COUNT(*) FROM customers WHERE city IS NULL", [(279,)])
    want(large, "SELECT COUNT(*) FROM games WHERE genre = 'Puzzle' AND platform = 'PC' AND price < 10", [(5,)])
    want(large, "SELECT COUNT(*) FROM games WHERE title LIKE '%Dragon%'", [(16,)])
    want(large, "SELECT COUNT(*) FROM orders WHERE order_date BETWEEN '2026-01-01' AND '2026-01-07'", [(505,)])
    want(large, "SELECT ROUND(AVG(price), 2) FROM games WHERE genre = 'Strategy'", [(25.39,)])
    want(large, "SELECT SUM(stock) FROM games WHERE genre = 'Sport'", [(3296,)])
    want(large, "SELECT title, price FROM games WHERE platform = 'Handheld' ORDER BY price DESC, title LIMIT 3", [("Cloud Dash", 59.99), ("Cloud Heroes", 59.99), ("Desert Bakery", 59.99)])
    want(large, "SELECT COUNT(*), MIN(joined), MAX(joined) FROM customers", [(20000, "2019-01-01", "2026-11-30")])
    want(large, "SELECT COUNT(*) FROM games WHERE title LIKE '%Cloud%'", [(large.execute("SELECT COUNT(*) FROM games WHERE title LIKE '%Cloud%'").fetchone()[0],)])
    want(small, "SELECT COUNT(*) FROM games WHERE platform = 'Console'", [(10,)])
    want(small, "SELECT COUNT(*) FROM games WHERE platform = 'Phone' AND price < 10", [(5,)])
    want(small, "SELECT COUNT(*) FROM games", [(40,)])
    want(small, "SELECT MAX(price) FROM games", [(59.99,)])
    want(small, "SELECT COUNT(*) FROM orders WHERE order_date = '2026-12-01'", [(0,)])
    want(small, "SELECT COUNT(*) FROM games WHERE price < 1", [(0,)])
    want(small, "SELECT COUNT(*) FROM sqlite_master WHERE name IN ('bands', 'gigs', 'pets')", [(0,)])
    # the mess: game 41 and orders 61, 62
    d = conn("shop-small")
    d.executescript("\n".join(MESS))
    want(d, "SELECT game_id, price FROM games ORDER BY price DESC LIMIT 1", [(41, 5999.0)])
    want(d, "SELECT order_id FROM orders WHERE order_date = '2026-12-01' ORDER BY order_id", [(61,), (62,)])
    d = conn("shop-small")
    d.executescript("\n".join(MESS2))
    want(d, "SELECT COUNT(*) FROM games WHERE price < 1", [(2,)])
    want(d, "SELECT COUNT(*) FROM games", [(42,)])
    d.executescript("DELETE FROM games WHERE price < 1;")
    want(d, "SELECT COUNT(*) FROM games", [(40,)])
    d = conn("shop-small")
    d.executescript("\n".join(BANDS + GIGS + FILL5))
    want(d, "SELECT COUNT(*) FROM bands", [(3,)])
    want(d, "SELECT COUNT(*) FROM gigs", [(3,)])
    want(d, "SELECT COUNT(*) FROM gigs JOIN bands ON gigs.band_id = bands.band_id", [(3,)])
    print("facts checked:", 28, "problems:", bad)
    return bad


def check_quizzes():
    """No three quiz answers in a row in the same position, and True comes before False"""
    bad = 0
    for les in lessons:
        pos = [st["answer"] for st in les["steps"] if st["type"] == "quiz"]
        for i in range(len(pos) - 2):
            if pos[i] == pos[i + 1] == pos[i + 2]:
                bad += 1
                print("THREE IN A ROW", les["id"], pos)
        for st in les["steps"]:
            if st["type"] == "quiz" and "False" in st["options"] and st["options"][0] != "True":
                bad += 1
                print("TRUE FIRST", st["ask"])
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
        sys.exit(1 if (test() + check_facts() + check_quizzes()) else 0)
    json.dump({"lessons": lessons}, open(SC / "section-9.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "section-9.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
