"""Builds content/sql-course/section-3.json (SQL Basic, Section 3 Searching with WHERE). Run: python3 scripts/make_sql_section3.py
Same pattern as make_sql_section2.py, but every editor in this section opens the big data set (files/sql-course/shop-large.db.gz,
"db": "shop-large" on section 3 in course.json; read only). Diagrams: scripts/make_sql_diagrams.py (section_3).
Notes: scripts/make_sql_notes3.py reuses T3, ALT3, REM3 from here.
Run with --test to check every starter fails and every solution passes against the real SQLite (Python's sqlite3) on the big file.
Numbers in the text (rows found) come from that file: --test prints any that no longer match (see FACTS)."""
import gzip
import json
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_section1 import SC, MAX, L, img, same, uses, rows, RUNS   # noqa: E402,F401
from make_sql_section2 import cols   # noqa: E402

BIG = Path(__file__).resolve().parent.parent / "files" / "sql-course" / "shop-large.db.gz"


def big_db():
    """The big data set, opened in memory from the .gz file (the same bytes the browser gets)"""
    db = sqlite3.connect(":memory:")
    db.deserialize(gzip.decompress(BIG.read_bytes()))
    return db


ALT3 = {
    "sieve": "WHERE works like a sieve. 20,000 customer rows go in at the top. The condition city = 'Seaview' lets through only the rows where it is true, so 2,461 rows come out at the bottom. The other rows stay in the table.",
    "compare": "The six comparison operators. = is equal to, <> is not equal to, < is less than, > is greater than, <= is less than or equal to, and >= is greater than or equal to. Each one is shown with an example such as price < 5 or stock = 0.",
    "textnum": "Text and numbers in a condition. Text such as 'Racing' goes in single quotes, and must match capital letters exactly, so 'racing' finds nothing. Numbers such as 19.99 have no quotes. Dates are text written year, month, day, like '2024-02-29'.",
    "truth": "A truth table for AND and OR. AND gives true only when both conditions are true. OR gives true when one or both are true. NOT turns true into false and false into true.",
    "between": "BETWEEN and IN. price BETWEEN 10 AND 20 keeps prices from 10 to 20, and both ends count. platform IN ('PC', 'Phone') keeps a row if its platform is any value in the list.",
    "like": "LIKE and wildcards. 'Moon%' matches any title that starts with Moon, such as Moon Racer and Moon Maze. The percent sign stands for any number of letters. '___' with three underscores matches any name of exactly three letters, such as Sam and Leo.",
    "null": "NULL is an empty value. Three customers are shown, and one has no city: the box is empty and the result shows NULL. WHERE city IS NULL finds that row. WHERE city = NULL finds no rows at all.",
    "brackets": "Brackets in conditions. Without brackets, AND works first, so genre = 'Racing' OR genre = 'Sport' AND price < 10 finds every Racing game and only the cheap Sport games: 234 rows. With brackets round the OR part, it finds cheap Racing and cheap Sport games: 78 rows.",
}

# Key word cards, as approved by Mark (21 Dec 2026). "say" is HTML: write &lt; and &gt; for the signs.
T3 = {
    "WHERE": {"word": "WHERE", "say": "Keeps only the rows that match a condition.", "eg": "WHERE genre = 'Racing'", "mark": "WHERE"},
    "Condition": {"word": "Condition", "say": "A test that is true or false for each row.", "eg": "price < 10", "mark": "price < 10"},
    "Filter": {"word": "Filter", "say": "To keep some rows and leave the rest out.", "eg": "20,000 rows to 1 row", "mark": "20,000 rows to 1 row"},
    "Data set": {"word": "Data set", "say": "A large collection of data that you search.", "eg": "100,000 orders", "mark": "100,000 orders"},
    "Comparison operator": {"word": "Comparison operator", "say": "A symbol that compares two values.", "eg": "=  <>  <  >", "mark": "=  <>  <  >"},
    "=": {"word": "=", "say": "Is equal to.", "eg": "stock = 0", "mark": "="},
    "<>": {"word": "<>", "say": "Is not equal to.", "eg": "platform <> 'PC'", "mark": "<>"},
    "< and >": {"word": "< and >", "say": "Less than, and greater than.", "eg": "price > 50", "mark": ">"},
    "<= and >=": {"word": "<= and >=", "say": "Less than or equal to, and greater than or equal to.", "eg": "stock >= 10", "mark": ">="},
    "Text value": {"word": "Text value", "say": "Text you type in a query, inside single quotes.", "eg": "'Racing'", "mark": "'Racing'"},
    "Number value": {"word": "Number value", "say": "A number typed with no quotes.", "eg": "19.99", "mark": "19.99"},
    "Case sensitive": {"word": "Case sensitive", "say": "Capital and small letters count as different.", "eg": "'racing' is not 'Racing'", "mark": "'racing'"},
    "AND": {"word": "AND", "say": "Both conditions must be true.", "eg": "price < 10 AND stock > 0", "mark": "AND"},
    "OR": {"word": "OR", "say": "At least one condition must be true.", "eg": "genre = 'Racing' OR genre = 'Sport'", "mark": "OR"},
    "NOT": {"word": "NOT", "say": "Turns true into false, and false into true.", "eg": "NOT genre = 'Puzzle'", "mark": "NOT"},
    "Truth table": {"word": "Truth table", "say": "A table that shows every true and false result.", "eg": "true AND false = false", "mark": "true AND false = false"},
    "BETWEEN": {"word": "BETWEEN", "say": "Matches values from one value to another, including both ends.", "eg": "price BETWEEN 10 AND 20", "mark": "BETWEEN"},
    "IN": {"word": "IN", "say": "Matches any value in a list.", "eg": "platform IN ('PC', 'Phone')", "mark": "IN"},
    "LIKE": {"word": "LIKE", "say": "Matches text that fits a pattern.", "eg": "title LIKE 'Moon%'", "mark": "LIKE"},
    "Wildcard": {"word": "Wildcard", "say": "A symbol that stands for other letters.", "eg": "% and _", "mark": "% and _"},
    "NULL": {"word": "NULL", "say": "An empty value: nothing was stored.", "eg": "city is NULL", "mark": "NULL"},
    "IS NULL": {"word": "IS NULL / IS NOT NULL", "say": "Finds empty values, or values that are not empty.", "eg": "WHERE city IS NULL", "mark": "IS NULL"},
    "Brackets": {"word": "Brackets", "say": "Make part of a condition work first.", "eg": "(A OR B) AND C", "mark": "(A OR B)"},
}

# Remember boxes, as approved by Mark (21 Dec 2026). Lesson 2's first point was changed after testing: SQLite does accept ==.
REM3 = {
    1: ["WHERE keeps only the rows where the condition is true.",
        "WHERE goes after FROM.",
        "Searching by eye fails on big tables, but WHERE finds a row in a moment."],
    2: ["<code>=</code> means \"is equal to\". Use one = sign: most databases do not accept <code>==</code>.",
        "<code>&lt;&gt;</code> means \"is not equal to\" (<code>!=</code> works too).",
        "In <code>&gt;=</code> and <code>&lt;=</code>, the equals sign goes second."],
    3: ["Text goes in single quotes. Numbers do not.",
        "Text with = must match capital letters exactly.",
        "Dates are text like <code>'2024-02-29'</code>: year, then month, then day."],
    4: ["AND: both conditions must be true.",
        "OR: one or both conditions must be true.",
        "NOT turns a condition round.",
        "Write the column name again after AND or OR."],
    5: ["BETWEEN includes both end values.",
        "Put the smaller value first.",
        "IN checks a list in brackets, with commas between the values."],
    6: ["<code>%</code> stands for any number of letters, even none.",
        "<code>_</code> stands for exactly one letter.",
        "LIKE ignores capitals for the letters A to Z."],
    7: ["NULL means empty: not 0, and not <code>''</code>.",
        "Use IS NULL, never <code>= NULL</code>.",
        "<code>= NULL</code> gives no rows at all."],
    8: ["AND works before OR.",
        "Brackets make a part work first.",
        "If a condition mixes AND and OR, use brackets."],
    9: ["WHERE keeps the rows that match. It goes after FROM.",
        "Compare with <code>= &lt;&gt; &lt; &gt; &lt;= &gt;=</code>. Text goes in quotes.",
        "AND, OR, NOT, BETWEEN, IN and LIKE make bigger tests.",
        "Use IS NULL for empty values, and brackets when you mix AND and OR."],
}

# Numbers the text states, checked by --test against the big file: (query, number)
FACTS = [
    ("SELECT COUNT(*) FROM customers", 20000), ("SELECT COUNT(*) FROM customers WHERE city = 'Seaview'", 2461),
    ("SELECT COUNT(*) FROM games WHERE genre = 'Music'", 1), ("SELECT COUNT(*) FROM games WHERE platform = 'Phone'", 219),
    ("SELECT COUNT(*) FROM games WHERE stock = 0", 32), ("SELECT COUNT(*) FROM games WHERE price < 5", 81),
    ("SELECT COUNT(*) FROM games WHERE platform <> 'PC'", 754), ("SELECT COUNT(*) FROM games WHERE price >= 59.99", 91),
    ("SELECT COUNT(*) FROM games WHERE genre = 'racing'", 0), ("SELECT COUNT(*) FROM orders WHERE order_date = '2025-12-25'", 75),
    ("SELECT COUNT(*) FROM games WHERE genre = 'Racing' AND platform = 'PC'", 58),
    ("SELECT COUNT(*) FROM games WHERE genre = 'Racing' OR genre = 'Sport'", 308),
    ("SELECT COUNT(*) FROM games WHERE genre = 'Racing'", 209),
    ("SELECT COUNT(*) FROM games WHERE price BETWEEN 10 AND 20", 281), ("SELECT COUNT(*) FROM games WHERE price BETWEEN 20 AND 10", 0),
    ("SELECT COUNT(*) FROM games WHERE platform IN ('PC', 'Phone')", 465), ("SELECT COUNT(*) FROM games WHERE title LIKE 'Moon%'", 23),
    ("SELECT COUNT(*) FROM customers WHERE first_name LIKE '___'", 5018), ("SELECT COUNT(*) FROM customers WHERE city IS NULL", 279),
    ("SELECT COUNT(*) FROM customers WHERE city = NULL", 0), ("SELECT COUNT(*) FROM customers WHERE city <> 'Seaview'", 17260),
    ("SELECT COUNT(*) FROM games WHERE genre = 'Racing' OR genre = 'Sport' AND price < 10", 234),
    ("SELECT COUNT(*) FROM games WHERE (genre = 'Racing' OR genre = 'Sport') AND price < 10", 78),
    ("SELECT COUNT(*) FROM games WHERE title LIKE 'moon%'", 23), ("SELECT COUNT(*) FROM games WHERE stock == 0", 32),
    ("SELECT COUNT(*) FROM orders WHERE order_date BETWEEN '2024-01-01' AND '2024-01-31'", 2214),
]

DBNOTE = "<p class=\"pc-dbnote\">This section uses the shop's <strong>big data set</strong>. The first time, press <strong>Download the data set</strong> above the editor (about 3 MB). Your browser keeps it, so you only download it once.</p>"

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "why-where", "title": "Why We Need WHERE",
 "summary": "Meet the shop's big data set of 20,000 customers, see why searching by eye fails, and find rows in a moment with WHERE.",
 "steps": [
  {"type": "learn", "title": "20,000 customers",
   "html": "<p>Until now the shop had 25 customers. You could read them all. Now you will use the shop's big data: 1,000 games, 20,000 customers and 100,000 orders.</p>"
           "<p>A large collection of data like this is a <strong>data set</strong>.</p><!--term-->" + DBNOTE +
           "<p>Run the query and look under the Result box. It says <strong>Showing 100 of 20,000 rows</strong>. The page only shows the first 100, so your phone does not freeze.</p>",
   "terms": [T3["Data set"]],
   "code": L("SELECT *", "FROM customers;"),
   "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>Run</strong>.</li><li>Can you find the customer called Pip Marlow? Scrolling will not help: only 100 rows show.</li><li>Even with every row, you would need hours to read them all.</li></ul>",
   "cheat": [{"code": "SELECT * FROM customers;", "say": "All 20,000 customers (the result shows the first 100)."}]},
  {"type": "quiz", "ask": "Why is it hard to find one customer by reading the result?",
   "options": ["There are 20,000 rows, far too many to read", "The customers table has no names in it", "SQL hides every customer's email", "The table is sorted the wrong way"], "answer": 0,
   "explain": "The data set is huge. Reading 20,000 rows by eye would take hours, and it is easy to miss the one you want."},
  {"type": "learn", "title": "WHERE: keep only the rows you want",
   "html": "<p><strong>WHERE</strong> keeps only the rows that match a condition. It goes on its own line, after FROM.</p><!--term-->"
           "<p>A <strong>condition</strong> is a test, such as <code>city = 'Seaview'</code>. For each row it is true or false. Only the rows where it is true are kept.</p><!--term-->"
           "<p>To keep some rows and leave the rest out is to <strong>filter</strong> the data. WHERE is a filter, like a sieve.</p><!--term-->",
   "terms": [T3["WHERE"], T3["Condition"], T3["Filter"]],
   "image": img("sql-where-sieve", ALT3["sieve"]),
   "code": L("SELECT *", "FROM customers", "WHERE city = 'Seaview';"),
   "after": "<ul><li>Try it and press Run.</li><li>Only customers from Seaview are left: 2,461 rows, not 20,000.</li><li>The table has not changed. WHERE only chooses what the result shows.</li></ul>",
   "cheat": [{"code": "WHERE city = 'Seaview'", "say": "Keeps only the rows where the condition is true."}],
   "remember": REM3[1]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows will this query show? Choose, then run the query to check.",
   "code": L("SELECT title, platform", "FROM games", "WHERE genre = 'Music';"),
   "options": ["1", "0", "1,000", "100"], "answer": 0,
   "explain": "Only one of the 1,000 games is a Music game: Drum Planet. WHERE threw away the other 999 rows."},
  {"type": "fill", "ask": "Complete the query so it shows only the games for PC.",
   "code": L("SELECT *", "[[FROM]] games", "[[WHERE]] platform = 'PC';"),
   "extra": ["IF", "LIMIT", "SELECT"],
   "explain": "FROM names the table, and WHERE comes next with the condition."},
  {"type": "code", "title": "Spot the bug: WHERE in the wrong place",
   "html": "<p>This query should show every Sport game, but it stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L("SELECT *", "WHERE genre = 'Sport'", "FROM games;"),
   "hint": "WHERE must come after FROM. Swap the two lines.",
   "checks": [same("Shows the 99 Sport games", "Show every Sport game, with all their columns."), uses("WHERE", "Uses WHERE", "Choose the rows with <code>WHERE</code>."), RUNS],
   "solution": L("SELECT *", "FROM games", "WHERE genre = 'Sport';")},
  {"type": "code", "title": "Your turn: games for phones",
   "html": "<p>Show the <strong>title</strong> and <strong>price</strong> of every game for the <strong>Phone</strong> platform.</p><ul><li>Write SELECT, FROM and WHERE on their own lines.</li><li>Type Phone with a capital P, in single quotes.</li></ul>",
   "starter": L("-- Games for phones"),
   "hint": "SELECT title, price, then FROM games, then WHERE platform = 'Phone';",
   "checks": [cols(["title", "price"]), same("Shows the 219 Phone games", "Show the title and price of every Phone game."), uses("WHERE", "Uses WHERE", "Choose the rows with <code>WHERE</code>."), RUNS],
   "solution": L("-- Games for phones", "SELECT title, price", "FROM games", "WHERE platform = 'Phone';")},
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "comparing-values", "title": "Comparing Values",
 "summary": "Use the comparison operators =, <>, <, >, <= and >= to find games by price and stock.",
 "steps": [
  {"type": "learn", "title": "Equal and not equal",
   "html": "<p>A <strong>comparison operator</strong> is a symbol that compares two values. The condition is true or false for each row.</p><!--term-->"
           "<p><strong>=</strong> means <em>is equal to</em>. <code>stock = 0</code> finds the games that are sold out.</p><!--term-->"
           "<p><strong>&lt;&gt;</strong> means <em>is not equal to</em>. <code>platform &lt;&gt; 'PC'</code> finds every game that is not for PC.</p><!--term-->",
   "terms": [T3["Comparison operator"], T3["="], T3["<>"]],
   "image": img("sql-compare", ALT3["compare"]),
   "code": L("SELECT title, stock", "FROM games", "WHERE stock = 0;"),
   "after": "<ul><li>Try it and press Run.</li><li>32 games are sold out.</li><li>Now change <code>=</code> to <code>&lt;&gt;</code> and run it again: 968 games are in stock.</li></ul>",
   "cheat": [{"code": "stock = 0", "say": "= means is equal to."}, {"code": "platform <> 'PC'", "say": "<> means is not equal to."}]},
  {"type": "quiz", "ask": "Which condition finds every game that is NOT a Racing game?",
   "options": ["genre <> 'Racing'", "genre = 'Racing'", "genre > 'Racing'", "genre => 'Racing'"], "answer": 0,
   "explain": "<> means is not equal to, so it keeps every genre except Racing."},
  {"type": "learn", "title": "Less than and greater than",
   "html": "<p><strong>&lt;</strong> means <em>less than</em> and <strong>&gt;</strong> means <em>greater than</em>. The open side of the sign faces the bigger value.</p><!--term-->"
           "<p><strong>&lt;=</strong> means <em>less than or equal to</em>, and <strong>&gt;=</strong> means <em>greater than or equal to</em>. The equals sign always goes second.</p><!--term-->"
           "<p>These work with numbers, and with dates too, as you will see in the next lesson.</p>",
   "terms": [T3["< and >"], T3["<= and >="]],
   "code": L("SELECT title, price", "FROM games", "WHERE price < 5;"),
   "after": "<ul><li>Try it and press Run: 81 games cost less than 5.</li><li>Change it to <code>price &gt;= 59.99</code>. How many games now?</li></ul>",
   "cheat": [{"code": "price < 5", "say": "Less than. > is greater than."}, {"code": "stock >= 10", "say": "Greater than or equal to. <= is less than or equal to."}],
   "remember": REM3[2]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many games does this find? One game costs 99.99 and 90 games cost 59.99. Choose, then run the query to check.",
   "code": L("SELECT title, price", "FROM games", "WHERE price >= 59.99;"),
   "options": ["91", "90", "1", "0"], "answer": 0,
   "explain": ">= keeps prices equal to 59.99 as well as higher ones, so the 90 games at 59.99 and the one at 99.99 are all kept."},
  {"type": "fill", "ask": "Complete the query so it shows the games with fewer than 5 in stock.",
   "code": L("SELECT title, stock", "FROM games", "WHERE stock [[<]] 5;"),
   "extra": [">", "=", "<>"],
   "explain": "< means less than, so stock < 5 keeps the games with 0, 1, 2, 3 or 4 in stock."},
  {"type": "code", "title": "Spot the bug: the signs the wrong way round",
   "html": "<p>This query should show the games with <strong>50 or more</strong> in stock, but it stops with an error. Press <strong>Run</strong>, then fix the bug.</p>",
   "starter": L("SELECT title, stock", "FROM games", "WHERE stock => 50;"),
   "hint": "In greater than or equal to, the equals sign goes second: >=",
   "checks": [same("Shows the games with 50 or more in stock", "Show the title and stock of the games with 50 or more."), uses(">=", "Uses >=", "Use <code>&gt;=</code> for greater than or equal to."), RUNS],
   "solution": L("SELECT title, stock", "FROM games", "WHERE stock >= 50;")},
  {"type": "code", "title": "Your turn: the expensive games",
   "html": "<p>Show the <strong>title</strong> and <strong>price</strong> of every game that costs <strong>more than 50</strong>.</p>",
   "starter": L("-- Games over 50"),
   "hint": "WHERE price > 50; (more than: the open side faces price).",
   "checks": [cols(["title", "price"]), same("Shows the 91 games over 50", "Show the title and price of each game over 50."), uses(">", "Uses >", "Use <code>&gt;</code> for more than."), RUNS],
   "solution": L("-- Games over 50", "SELECT title, price", "FROM games", "WHERE price > 50;")},
  {"type": "code", "title": "Your turn: not for PC",
   "html": "<p>Show the <strong>title</strong> and <strong>platform</strong> of every game that is <strong>not</strong> for PC.</p>",
   "starter": L("-- Not for PC"),
   "hint": "WHERE platform <> 'PC';",
   "checks": [cols(["title", "platform"]), same("Shows the 754 games that are not for PC", "Show every game whose platform is not PC."), uses("WHERE", "Uses WHERE", "Choose the rows with <code>WHERE</code>."), RUNS],
   "solution": L("-- Not for PC", "SELECT title, platform", "FROM games", "WHERE platform <> 'PC';")},
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "text-and-numbers", "title": "Text, Numbers and Dates",
 "summary": "Put text in single quotes, type numbers without them, match capital letters exactly, and search by date.",
 "steps": [
  {"type": "learn", "title": "Text in quotes, numbers without",
   "html": "<p>A <strong>text value</strong> is text you type in a query. It goes inside single quotes: <code>'Racing'</code>.</p><!--term-->"
           "<p>A <strong>number value</strong> has no quotes: <code>19.99</code>.</p><!--term-->"
           "<p>Without quotes, SQL thinks a word is a column name. <code>genre = Racing</code> looks for a column called Racing, and stops with an error.</p>",
   "terms": [T3["Text value"], T3["Number value"]],
   "image": img("sql-text-number", ALT3["textnum"]),
   "code": L("SELECT title, genre, price", "FROM games", "WHERE price = 19.99;"),
   "after": "<ul><li>Try it and press Run: 90 games cost exactly 19.99.</li><li>Now change the condition to <code>genre = 'Puzzle'</code>, with the quotes.</li></ul>",
   "cheat": [{"code": "genre = 'Racing'", "say": "Text goes in single quotes."}, {"code": "price = 19.99", "say": "Numbers have no quotes."}]},
  {"type": "quiz", "ask": "Which condition is written the right way?",
   "options": ["city = 'Lakeside'", "city = Lakeside", "'city' = Lakeside", "city = \"Lakeside\" '"], "answer": 0,
   "explain": "The column name has no quotes, and the text value goes in single quotes."},
  {"type": "learn", "title": "Capital letters and dates",
   "html": "<p>With <code>=</code>, text is <strong>case sensitive</strong>. <code>'racing'</code> is not the same as <code>'Racing'</code>, so it finds nothing. Check the capitals in the result table first.</p><!--term-->"
           "<p>Dates are stored as text, written year, month, day: <code>'2025-12-25'</code>. They go in single quotes too.</p>"
           "<p>Because the year comes first, <code>&lt;</code> and <code>&gt;</code> work on dates. <code>joined &gt;= '2026-11-01'</code> finds customers who joined on or after 1 November 2026.</p>",
   "terms": [T3["Case sensitive"]],
   "code": L("SELECT *", "FROM orders", "WHERE order_date =", "  '2025-12-25';"),
   "after": "<ul><li>Try it and press Run: 75 orders were placed on Christmas Day 2025.</li><li>Try <code>'2024-12-25'</code> too.</li></ul>",
   "cheat": [{"code": "order_date = '2025-12-25'", "say": "Dates are text: year-month-day, in quotes."}],
   "remember": REM3[3]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT title", "FROM games", "WHERE genre = 'racing';"),
   "options": ["0", "209", "1", "An error"], "answer": 0,
   "explain": "The genre is stored as Racing, with a capital R. With = the capitals must match, so 'racing' finds no rows. There is no error: the query worked, but nothing matched."},
  {"type": "fill", "ask": "Complete the query so it shows the customers who live in Oakport.",
   "code": L("SELECT first_name, city", "FROM customers", "WHERE city = [[']]Oakport[[']];"),
   "extra": ["\"", "`"],
   "explain": "Oakport is text, so it goes in single quotes."},
  {"type": "code", "title": "Spot the bug: missing quotes",
   "html": "<p>This query should show every Strategy game, but it stops with an error. Press <strong>Run</strong> and read the yellow box. Then fix the bug.</p>",
   "starter": L("SELECT title, genre", "FROM games", "WHERE genre = Strategy;"),
   "hint": "Strategy is text, so it needs single quotes: 'Strategy'",
   "checks": [same("Shows the 210 Strategy games", "Show the title and genre of every Strategy game."), uses("WHERE", "Uses WHERE", "Choose the rows with <code>WHERE</code>."), RUNS],
   "solution": L("SELECT title, genre", "FROM games", "WHERE genre = 'Strategy';")},
  {"type": "code", "title": "Spot the bug: no rows",
   "html": "<p>This query should show the games for <strong>Handheld</strong>. It runs with no error, but finds no rows. Fix the bug.</p>",
   "starter": L("SELECT title, platform", "FROM games", "WHERE platform = 'handheld';"),
   "hint": "Check the capital letters. The platform is stored as Handheld.",
   "checks": [same("Shows the 258 Handheld games", "Show the title and platform of every Handheld game."), rows(258, "Finds 258 rows", "Find all 258 Handheld games. Check the capital letter."), RUNS],
   "solution": L("SELECT title, platform", "FROM games", "WHERE platform = 'Handheld';")},
  {"type": "code", "title": "Your turn: new customers",
   "html": "<p>Show the <strong>first_name</strong> and <strong>joined</strong> date of every customer who joined on or after <strong>1 November 2026</strong>.</p>",
   "starter": L("-- Joined from 1 Nov 2026"),
   "hint": "WHERE joined >= '2026-11-01'; (year, month, day, in quotes).",
   "checks": [cols(["first_name", "joined"]), same("Shows the 211 customers who joined from 1 November 2026", "Show the customers who joined on or after 2026-11-01."), uses(">=", "Uses >=", "Use <code>&gt;=</code> for on or after."), RUNS],
   "solution": L("-- Joined from 1 Nov 2026", "SELECT first_name, joined", "FROM customers", "WHERE joined >= '2026-11-01';")},
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "and-or-not", "title": "AND, OR and NOT",
 "summary": "Join two conditions with AND or OR, turn one round with NOT, and read a truth table.",
 "steps": [
  {"type": "learn", "title": "AND: both must be true",
   "html": "<p>Often one test is not enough. You want Racing games <em>and</em> they must be for PC.</p>"
           "<p><strong>AND</strong> joins two conditions. A row is kept only if <strong>both</strong> are true.</p><!--term-->"
           "<p>Put AND at the start of a new line, pushed in two spaces, so the query stays easy to read.</p>",
   "terms": [T3["AND"]],
   "code": L("SELECT title, genre, platform", "FROM games", "WHERE genre = 'Racing'", "  AND platform = 'PC';"),
   "after": "<ul><li>Try it and press Run: 58 games.</li><li>There are 209 Racing games, but only 58 of them are for PC.</li><li>AND makes the result smaller.</li></ul>",
   "cheat": [{"code": "WHERE a = 1 AND b = 2", "say": "AND: both conditions must be true."}]},
  {"type": "quiz", "ask": "A game costs 8 and has 0 in stock. Is it kept by WHERE price < 10 AND stock > 0?",
   "options": ["No, because stock > 0 is false", "Yes, because price < 10 is true", "Yes, because one test is enough", "No, because 8 is more than 0"], "answer": 0,
   "explain": "AND needs both conditions to be true. price < 10 is true, but stock > 0 is false, so the row is left out."},
  {"type": "learn", "title": "OR and NOT",
   "html": "<p><strong>OR</strong> keeps a row if <strong>at least one</strong> condition is true. OR makes the result bigger.</p><!--term-->"
           "<p><strong>NOT</strong> turns a condition round: true becomes false, and false becomes true. <code>NOT platform = 'PC'</code> is the same as <code>platform &lt;&gt; 'PC'</code>.</p><!--term-->"
           "<p>A <strong>truth table</strong> shows every true and false result. Look at the picture.</p><!--term-->",
   "terms": [T3["OR"], T3["NOT"], T3["Truth table"]],
   "image": img("sql-truth-table", ALT3["truth"]),
   "code": L("SELECT title, genre", "FROM games", "WHERE genre = 'Racing'", "  OR genre = 'Sport';"),
   "after": "<ul><li>Try it and press Run: 308 games.</li><li>That is the 209 Racing games plus the 99 Sport games.</li><li>Change OR to AND. No game has two genres, so you get 0 rows.</li></ul>",
   "cheat": [{"code": "WHERE a = 1 OR a = 2", "say": "OR: at least one condition must be true."}, {"code": "WHERE NOT a = 1", "say": "NOT turns a condition round."}],
   "remember": REM3[4]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows? There are 209 Racing games and 99 Sport games. Choose, then run the query to check.",
   "code": L("SELECT title", "FROM games", "WHERE genre = 'Racing'", "  AND genre = 'Sport';"),
   "options": ["0", "308", "209", "99"], "answer": 0,
   "explain": "AND needs both to be true. A game has only one genre, so it cannot be Racing and Sport at once. No rows match."},
  {"type": "fill", "ask": "Complete the truth table sentences.",
   "code": L("true AND false is [[false]]", "true OR false is [[true]]", "NOT true is [[false]]"),
   "extra": ["empty", "NULL"],
   "explain": "AND needs both to be true. OR needs one. NOT turns true into false."},
  {"type": "code", "title": "Spot the bug: OR on its own",
   "html": "<p>This query should show the Racing <strong>and</strong> Sport games: 308 rows. It runs, but shows only 209. Fix the bug.</p>",
   "starter": L("SELECT title, genre", "FROM games", "WHERE genre = 'Racing'", "  OR 'Sport';"),
   "hint": "After OR, write the whole condition again: OR genre = 'Sport'",
   "checks": [same("Shows the 308 Racing and Sport games", "Show every Racing game and every Sport game."), rows(308, "Finds 308 rows", "Find all 308 games. Write <code>genre =</code> again after OR."), uses("OR", "Uses OR", "Join the two tests with <code>OR</code>."), RUNS],
   "solution": L("SELECT title, genre", "FROM games", "WHERE genre = 'Racing'", "  OR genre = 'Sport';")},
  {"type": "code", "title": "Your turn: cheap and in stock",
   "html": "<p>Show the <strong>title</strong>, <strong>price</strong> and <strong>stock</strong> of every game that costs <strong>less than 10</strong> and has <strong>more than 0</strong> in stock.</p>",
   "starter": L("-- Cheap games in stock"),
   "hint": "WHERE price < 10, then on the next line AND stock > 0;",
   "checks": [cols(["title", "price", "stock"]), same("Shows the 236 cheap games in stock", "Show the games under 10 that are in stock."), uses("AND", "Uses AND", "Join the two tests with <code>AND</code>."), RUNS],
   "solution": L("-- Cheap games in stock", "SELECT title, price, stock", "FROM games", "WHERE price < 10", "  AND stock > 0;")},
  {"type": "code", "title": "Your turn: two towns",
   "html": "<p>Show the <strong>first_name</strong>, <strong>last_name</strong> and <strong>city</strong> of every customer who lives in <strong>Seaview</strong> or <strong>Oakport</strong>.</p>",
   "starter": L("-- Seaview or Oakport"),
   "hint": "WHERE city = 'Seaview', then OR city = 'Oakport';",
   "checks": [cols(["first_name", "last_name", "city"]), same("Shows the 4,905 customers in the two towns", "Show the customers from Seaview and from Oakport."), uses("OR", "Uses OR", "Join the two tests with <code>OR</code>."), RUNS],
   "solution": L("-- Seaview or Oakport", "SELECT first_name, last_name,", "  city", "FROM customers", "WHERE city = 'Seaview'", "  OR city = 'Oakport';")},
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "between-and-in", "title": "BETWEEN and IN",
 "summary": "Find values in a range with BETWEEN, including both ends, and values in a list with IN.",
 "steps": [
  {"type": "learn", "title": "BETWEEN: a range of values",
   "html": "<p><strong>BETWEEN</strong> matches values from one value to another. Both end values count.</p><!--term-->"
           "<p><code>price BETWEEN 10 AND 20</code> is a short way to write <code>price &gt;= 10 AND price &lt;= 20</code>.</p>"
           "<p>BETWEEN works for dates too: <code>order_date BETWEEN '2024-01-01' AND '2024-01-31'</code> finds every order in January 2024.</p>",
   "terms": [T3["BETWEEN"]],
   "image": img("sql-between-in", ALT3["between"]),
   "code": L("SELECT title, price", "FROM games", "WHERE price", "  BETWEEN 10 AND 20;"),
   "after": "<ul><li>Try it and press Run: 281 games.</li><li>Change it to <code>BETWEEN 20 AND 10</code>. You get 0 rows, because the smaller value must come first.</li></ul>",
   "cheat": [{"code": "price BETWEEN 10 AND 20", "say": "From 10 to 20, and both ends count."}]},
  {"type": "quiz", "ask": "Is a game that costs exactly 20 kept by WHERE price BETWEEN 10 AND 20?",
   "options": ["Yes, both end values count", "No, only values under 20 count", "No, BETWEEN only works with dates", "Only if it is also 10"], "answer": 0,
   "explain": "BETWEEN includes both ends, so 10 and 20 are both kept."},
  {"type": "learn", "title": "IN: any value in a list",
   "html": "<p><strong>IN</strong> matches any value in a list. Put the list in brackets, with a comma between the values.</p><!--term-->"
           "<p><code>platform IN ('PC', 'Phone')</code> is a short way to write <code>platform = 'PC' OR platform = 'Phone'</code>. A long list of ORs becomes one short line.</p>",
   "terms": [T3["IN"]],
   "code": L("SELECT title, platform", "FROM games", "WHERE platform", "  IN ('PC', 'Phone');"),
   "after": "<ul><li>Try it and press Run: 465 games.</li><li>Add <code>'Console'</code> to the list, with a comma.</li></ul>",
   "cheat": [{"code": "platform IN ('PC', 'Phone')", "say": "Any value in the list. Brackets and commas."}],
   "remember": REM3[5]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT title, price", "FROM games", "WHERE price", "  BETWEEN 20 AND 10;"),
   "options": ["0", "281", "10", "An error"], "answer": 0,
   "explain": "BETWEEN 20 AND 10 means at least 20 and at most 10. No price can be both, so no rows match. Put the smaller value first."},
  {"type": "fill", "ask": "Complete the query so it shows the customers from Hillcrest and Millbridge.",
   "code": L("SELECT first_name, city", "FROM customers", "WHERE city [[IN]]", "  [[(]]'Hillcrest', 'Millbridge'[[)]];"),
   "extra": ["BETWEEN", "[", "]"],
   "explain": "IN is followed by the list in round brackets, with a comma between the values."},
  {"type": "code", "title": "Spot the bug: the range the wrong way round",
   "html": "<p>This query should show the orders from <strong>January 2024</strong>. It runs, but finds no rows. Fix the bug.</p>",
   "starter": L("SELECT *", "FROM orders", "WHERE order_date BETWEEN", "  '2024-01-31'", "  AND '2024-01-01';"),
   "hint": "Put the smaller (earlier) date first: BETWEEN '2024-01-01' AND '2024-01-31'",
   "checks": [same("Shows the 2,214 orders from January 2024", "Show every order from 1 to 31 January 2024."), uses("BETWEEN", "Uses BETWEEN", "Use <code>BETWEEN</code> for the range."), RUNS],
   "solution": L("SELECT *", "FROM orders", "WHERE order_date BETWEEN", "  '2024-01-01'", "  AND '2024-01-31';")},
  {"type": "code", "title": "Your turn: December 2025",
   "html": "<p>Show every column of the orders placed in <strong>December 2025</strong>, from the 1st to the 31st.</p>",
   "starter": L("-- Orders in December 2025"),
   "hint": "WHERE order_date BETWEEN '2025-12-01' AND '2025-12-31';",
   "checks": [same("Shows the 2,210 orders from December 2025", "Show every order from 1 to 31 December 2025."), uses("BETWEEN", "Uses BETWEEN", "Use <code>BETWEEN</code> for the range."), RUNS],
   "solution": L("-- Orders in December 2025", "SELECT *", "FROM orders", "WHERE order_date BETWEEN", "  '2025-12-01'", "  AND '2025-12-31';")},
  {"type": "code", "title": "Your turn: three genres",
   "html": "<p>Show the <strong>title</strong> and <strong>genre</strong> of every Puzzle, Sport and Music game. Use <strong>IN</strong>.</p>",
   "starter": L("-- Puzzle, Sport, Music"),
   "hint": "WHERE genre IN ('Puzzle', 'Sport', 'Music'); Split it over two lines if it is long.",
   "checks": [cols(["title", "genre"]), same("Shows the 233 Puzzle, Sport and Music games", "Show the games of those three genres."), uses("IN", "Uses IN", "Use <code>IN</code> with a list."), RUNS],
   "solution": L("-- Puzzle, Sport, Music", "SELECT title, genre", "FROM games", "WHERE genre IN ('Puzzle',", "  'Sport', 'Music');")},
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "like-and-wildcards", "title": "LIKE and Wildcards",
 "summary": "Search for text that fits a pattern with LIKE, using the wildcards % and _.",
 "steps": [
  {"type": "learn", "title": "LIKE and the % wildcard",
   "html": "<p>Sometimes you only know part of the text. <strong>LIKE</strong> matches text that fits a pattern.</p><!--term-->"
           "<p>A <strong>wildcard</strong> is a symbol that stands for other letters. <code>%</code> stands for any number of letters, even none.</p><!--term-->"
           "<ul><li><code>'Moon%'</code> starts with Moon.</li><li><code>'%Kart'</code> ends with Kart.</li><li><code>'%Kart%'</code> has Kart anywhere.</li></ul>",
   "terms": [T3["LIKE"], T3["Wildcard"]],
   "image": img("sql-like", ALT3["like"]),
   "code": L("SELECT title", "FROM games", "WHERE title LIKE 'Moon%';"),
   "after": "<ul><li>Try it and press Run: 23 games start with Moon.</li><li>Change the pattern to <code>'%Kart%'</code>.</li></ul>",
   "cheat": [{"code": "title LIKE 'Moon%'", "say": "% is any number of letters, even none."}]},
  {"type": "quiz", "ask": "Which pattern finds every title that ends with Maze?",
   "options": ["'%Maze'", "'Maze%'", "'Maze'", "'_Maze_'"], "answer": 0,
   "explain": "The % goes in front, so any letters can come before Maze, and nothing after it."},
  {"type": "learn", "title": "The _ wildcard and capital letters",
   "html": "<p><code>_</code> (an underscore) stands for <strong>exactly one</strong> letter. <code>'___'</code>, three underscores, matches any name with exactly three letters.</p>"
           "<p>LIKE ignores capital letters for A to Z, so <code>'moon%'</code> finds Moon Racer too. This is different from <code>=</code>.</p>"
           "<p>Wildcards only work with LIKE. With <code>=</code>, a % is just a % sign.</p>",
   "code": L("SELECT first_name, last_name", "FROM customers", "WHERE first_name", "  LIKE '___';"),
   "after": "<ul><li>Try it and press Run: 5,018 customers have a three-letter first name, like Sam, Leo and Ava.</li><li>Try <code>'____'</code>, with four underscores.</li></ul>",
   "cheat": [{"code": "LIKE '___'", "say": "_ is exactly one letter."}],
   "remember": REM3[6]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows? 23 titles start with Moon. Choose, then run the query to check.",
   "code": L("SELECT title", "FROM games", "WHERE title LIKE 'moon%';"),
   "options": ["23", "0", "1", "An error"], "answer": 0,
   "explain": "LIKE ignores capitals for A to Z, so 'moon%' finds the same 23 titles as 'Moon%'."},
  {"type": "fill", "ask": "Complete the query so it finds every title with Island anywhere in it.",
   "code": L("SELECT title", "FROM games", "WHERE title [[LIKE]] '[[%]]Island[[%]]';"),
   "extra": ["=", "_", "*"],
   "explain": "LIKE with a % on each side finds Island at the start, in the middle or at the end."},
  {"type": "code", "title": "Spot the bug: a wildcard with =",
   "html": "<p>This query should find every title that starts with Robot. It runs, but finds no rows. Fix the bug.</p>",
   "starter": L("SELECT title", "FROM games", "WHERE title = 'Robot%';"),
   "hint": "Wildcards only work with LIKE: WHERE title LIKE 'Robot%';",
   "checks": [same("Shows the titles that start with Robot", "Show every game whose title starts with Robot."), uses("LIKE", "Uses LIKE", "Use <code>LIKE</code> for a pattern."), RUNS],
   "solution": L("SELECT title", "FROM games", "WHERE title LIKE 'Robot%';")},
  {"type": "code", "title": "Your turn: the Deluxe games",
   "html": "<p>Show the <strong>title</strong> and <strong>price</strong> of every game whose title <strong>ends with</strong> Deluxe.</p>",
   "starter": L("-- Titles ending in Deluxe"),
   "hint": "WHERE title LIKE '%Deluxe'; (the % goes in front).",
   "checks": [cols(["title", "price"]), same("Shows the 118 Deluxe games", "Show the games whose title ends with Deluxe."), uses("LIKE", "Uses LIKE", "Use <code>LIKE</code> for a pattern."), RUNS],
   "solution": L("-- Titles ending in Deluxe", "SELECT title, price", "FROM games", "WHERE title LIKE '%Deluxe';")},
 ]})

# ---------- Lesson 7 ----------
lessons.append({"id": "empty-values", "title": "Empty Values: IS NULL",
 "summary": "Find empty values with IS NULL and IS NOT NULL, and see why = NULL never finds anything.",
 "steps": [
  {"type": "learn", "title": "NULL: nothing was stored",
   "html": "<p>Some customers did not give a city. Their city is <strong>NULL</strong>: an empty value. Nothing was stored.</p><!--term-->"
           "<p>NULL is not 0, and it is not empty text <code>''</code>. It means <em>we do not know</em>.</p>"
           "<p>To find empty values, use <strong>IS NULL</strong>. To find values that are not empty, use <strong>IS NOT NULL</strong>.</p><!--term-->",
   "terms": [T3["NULL"], T3["IS NULL"]],
   "image": img("sql-null", ALT3["null"]),
   "code": L("SELECT *", "FROM customers", "WHERE city IS NULL;"),
   "after": "<ul><li>Try it and press Run: 279 customers have no city.</li><li>Change it to <code>IS NOT NULL</code>: 19,721 customers.</li></ul>",
   "cheat": [{"code": "WHERE city IS NULL", "say": "Finds empty values. IS NOT NULL finds the rest."}]},
  {"type": "quiz", "ask": "What does NULL mean?",
   "options": ["An empty value: nothing was stored", "The number 0", "A space", "The word NULL typed in the table"], "answer": 0,
   "explain": "NULL means nothing was stored. It is not 0 and not a space."},
  {"type": "learn", "title": "Why = NULL finds nothing",
   "html": "<p>A NULL is unknown, so SQL cannot say it is equal to anything. Even <code>city = NULL</code> is never true. It finds no rows, and there is no error to warn you.</p>"
           "<p>NULL hides in other tests too. <code>city &lt;&gt; 'Seaview'</code> finds 17,260 customers, not 17,539: the 279 with no city are left out, because SQL does not know their city.</p>",
   "code": L("SELECT *", "FROM customers", "WHERE city = NULL;"),
   "after": "<ul><li>Try it and press Run: no rows, and no error.</li><li>Change <code>= NULL</code> to <code>IS NULL</code> and run it again.</li></ul>",
   "cheat": [{"code": "city = NULL", "say": "Never true: use IS NULL."}],
   "remember": REM3[7]},
  {"type": "quiz", "predict": True, "ask": "Predict: how many rows will this show? Choose, then run the query to check.",
   "code": L("SELECT *", "FROM customers", "WHERE city = NULL;"),
   "options": ["0", "279", "20,000", "An error"], "answer": 0,
   "explain": "= NULL is never true, so no rows match. Use IS NULL instead."},
  {"type": "fill", "ask": "Complete the query so it shows the customers who do have a city.",
   "code": L("SELECT first_name, city", "FROM customers", "WHERE city [[IS]] [[NOT]] NULL;"),
   "extra": ["=", "<>", "NO"],
   "explain": "IS NOT NULL keeps the rows where the value is not empty."},
  {"type": "code", "title": "Spot the bug: = NULL",
   "html": "<p>This query should show the customers with no city. It runs, but finds no rows. Fix the bug.</p>",
   "starter": L("SELECT first_name, last_name", "FROM customers", "WHERE city = NULL;"),
   "hint": "Use IS NULL, not = NULL.",
   "checks": [same("Shows the 279 customers with no city", "Show the customers whose city is empty."), uses("IS NULL", "Uses IS NULL", "Find empty values with <code>IS NULL</code>."), RUNS],
   "solution": L("SELECT first_name, last_name", "FROM customers", "WHERE city IS NULL;")},
  {"type": "code", "title": "Your turn: Stonehaven, empty or not",
   "html": "<p>Show the <strong>first_name</strong> and <strong>city</strong> of every customer who lives in <strong>Stonehaven</strong> or has <strong>no city</strong>.</p>",
   "starter": L("-- Stonehaven or no city"),
   "hint": "WHERE city = 'Stonehaven', then OR city IS NULL;",
   "checks": [cols(["first_name", "city"]), same("Shows the 2,684 customers from Stonehaven or with no city", "Show the Stonehaven customers and the customers with no city."), uses("IS NULL", "Uses IS NULL", "Find empty values with <code>IS NULL</code>."), RUNS],
   "solution": L("-- Stonehaven or no city", "SELECT first_name, city", "FROM customers", "WHERE city = 'Stonehaven'", "  OR city IS NULL;")},
 ]})

# ---------- Lesson 8 ----------
lessons.append({"id": "brackets-in-conditions", "title": "Brackets in Conditions",
 "summary": "Learn that AND works before OR, and use brackets to make part of a condition work first.",
 "steps": [
  {"type": "learn", "title": "AND works before OR",
   "html": "<p>In maths, times works before plus. In SQL, <strong>AND works before OR</strong>.</p>"
           "<p>The shop wants cheap Racing and cheap Sport games. This query looks right, but AND works first:</p>"
           "<ul><li><code>genre = 'Sport' AND price &lt; 10</code> is worked out first.</li><li>Then OR adds <strong>every</strong> Racing game, cheap or not.</li></ul>",
   "code": L("SELECT title, genre, price", "FROM games", "WHERE genre = 'Racing'", "  OR genre = 'Sport'", "  AND price < 10;"),
   "after": "<ul><li>Try it and press Run: 234 rows.</li><li>Scroll the result. Some Racing games cost 49.99.</li></ul>",
   "cheat": [{"code": "a OR b AND c", "say": "AND works first: a OR (b AND c)."}]},
  {"type": "quiz", "ask": "In WHERE a OR b AND c, which part is worked out first?",
   "options": ["b AND c", "a OR b", "a", "They are all worked out at the same time"], "answer": 0,
   "explain": "AND works before OR, so b AND c is worked out first, and then OR joins it with a."},
  {"type": "learn", "title": "Brackets make a part work first",
   "html": "<p><strong>Brackets</strong> make part of a condition work first, just as in maths.</p><!--term-->"
           "<p>Put brackets round the OR part. Now SQL first finds the Racing or Sport games, then keeps only the cheap ones.</p>",
   "terms": [T3["Brackets"]],
   "image": img("sql-brackets", ALT3["brackets"]),
   "code": L("SELECT title, genre, price", "FROM games", "WHERE (genre = 'Racing'", "  OR genre = 'Sport')", "  AND price < 10;"),
   "after": "<ul><li>Try it and press Run: 78 rows, and every price is under 10.</li><li>The brackets changed the answer from 234 rows to 78.</li></ul>",
   "cheat": [{"code": "(a OR b) AND c", "say": "Brackets work first."}],
   "remember": REM3[8]},
  {"type": "quiz", "predict": True, "ask": "Predict: are any prices of 10 or more in the result? Choose, then run the query to check.",
   "code": L("SELECT title, price", "FROM games", "WHERE (genre = 'Racing'", "  OR genre = 'Sport')", "  AND price < 10;"),
   "options": ["No, every price is under 10", "Yes, some Racing games cost more", "Yes, some Sport games cost more", "There are no rows"], "answer": 0,
   "explain": "The brackets make the OR part work first. Then AND price < 10 applies to every row, so all the prices are under 10."},
  {"type": "fill", "ask": "Add the brackets so the query finds Puzzle games for Phone or Handheld.",
   "code": L("WHERE genre = 'Puzzle'", "  AND [[(]]platform = 'Phone'", "  OR platform = 'Handheld'[[)]];"),
   "extra": ["[", "]", "{"],
   "explain": "The brackets go round the OR part, so it is worked out before AND."},
  {"type": "code", "title": "Spot the bug: missing brackets",
   "html": "<p>This query should show the <strong>Puzzle</strong> games for <strong>Phone</strong> or <strong>Handheld</strong>: 70 rows. It runs, but shows 293 rows, with other genres too. Fix the bug.</p>",
   "starter": L("SELECT title, genre, platform", "FROM games", "WHERE genre = 'Puzzle'", "  AND platform = 'Phone'", "  OR platform = 'Handheld';"),
   "hint": "Put brackets round the two platform tests: AND (platform = 'Phone' OR platform = 'Handheld')",
   "checks": [same("Shows the 70 Puzzle games for Phone or Handheld", "Show only Puzzle games, for Phone or Handheld."), rows(70, "Finds 70 rows", "Find the 70 games. Put brackets round the OR part."), uses("(", "Uses brackets", "Put brackets round the OR part."), RUNS],
   "solution": L("SELECT title, genre, platform", "FROM games", "WHERE genre = 'Puzzle'", "  AND (platform = 'Phone'", "  OR platform = 'Handheld');")},
  {"type": "code", "title": "Your turn: sold out on PC or Console",
   "html": "<p>Show the <strong>title</strong>, <strong>platform</strong> and <strong>stock</strong> of every game with <strong>0</strong> in stock for <strong>PC</strong> or <strong>Console</strong>.</p>",
   "starter": L("-- Sold out on PC or Console"),
   "hint": "WHERE stock = 0, then AND (platform = 'PC' on the next line, then OR platform = 'Console');",
   "checks": [cols(["title", "platform", "stock"]), same("Shows the sold-out PC and Console games", "Show the games with 0 in stock that are for PC or Console."), uses("(", "Uses brackets", "Put brackets round the OR part."), RUNS],
   "solution": L("-- Sold out on PC or Console", "SELECT title, platform, stock", "FROM games", "WHERE stock = 0", "  AND (platform = 'PC'", "  OR platform = 'Console');")},
 ]})

# ---------- Lesson 9 ----------
TREASURE = "<p class=\"pc-dbnote\">Five rows are hidden among 20,000 customers, 1,000 games and 100,000 orders. Each one can only be found with the right WHERE.</p>"
lessons.append({"id": "section-3-quiz-and-project", "title": "Section 3 Quiz and Project",
 "summary": "Check what you know about WHERE, comparisons, AND, OR, NOT, BETWEEN, IN, LIKE and IS NULL, then find five hidden records in a treasure hunt.",
 "steps": [
  {"type": "learn", "title": "Section 3 review",
   "html": "<p>Time to check what you have learned in Section 3.</p><ol><li>Answer eight quiz questions.</li><li>Complete two queries by filling in the gaps.</li><li>Do the section project: a treasure hunt for five hidden records.</li></ol><p>Look at the picture to remember how WHERE works.</p>",
   "image": img("sql-where-sieve", ALT3["sieve"]),
   "remember": REM3[9]},
  {"type": "quiz", "ask": "Where does WHERE go in a query?",
   "options": ["After FROM", "Before SELECT", "Between SELECT and FROM", "After the semicolon"], "answer": 0,
   "explain": "SELECT, then FROM, then WHERE. Each clause goes on its own line."},
  {"type": "quiz", "ask": "Which sign means is not equal to?",
   "options": ["<>", "=>", "><", "=="], "answer": 0,
   "explain": "<> means is not equal to. != works too."},
  {"type": "quiz", "ask": "True or false? WHERE genre = 'puzzle' finds the Puzzle games.",
   "options": ["True", "False"], "answer": 1,
   "explain": "With = the capital letters must match. The genre is stored as Puzzle, so 'puzzle' finds nothing."},
  {"type": "quiz", "ask": "Which condition keeps a game only if it is cheap AND in stock?",
   "options": ["price < 10 AND stock > 0", "price < 10 OR stock > 0", "NOT price < 10", "price < 10 AND > 0"], "answer": 0,
   "explain": "AND needs both tests to be true, and each test needs its own column name."},
  {"type": "quiz", "ask": "True or false? price BETWEEN 10 AND 20 keeps a game that costs 20.",
   "options": ["True", "False"], "answer": 0,
   "explain": "BETWEEN includes both end values."},
  {"type": "quiz", "ask": "Which pattern finds titles that start with Star?",
   "options": ["LIKE 'Star%'", "LIKE '%Star'", "= 'Star%'", "LIKE 'Star_'"], "answer": 0,
   "explain": "The % at the end lets any letters follow Star. With = the % does not work as a wildcard."},
  {"type": "quiz", "ask": "How do you find the customers with no email?",
   "options": ["WHERE email IS NULL", "WHERE email = NULL", "WHERE email = 0", "WHERE email = ''"], "answer": 0,
   "explain": "Empty values are NULL, and you find them with IS NULL. = NULL is never true."},
  {"type": "quiz", "ask": "In WHERE a OR b AND c, what makes a OR b work first?",
   "options": ["Brackets: (a OR b) AND c", "Writing OR in capitals", "Putting AND first", "A semicolon after b"], "answer": 0,
   "explain": "AND works before OR, unless brackets say otherwise."},
  {"type": "fill", "ask": "Complete the query: Sport or Racing games for PC.",
   "code": L("SELECT title", "FROM games", "WHERE genre [[IN]] ('Sport',", "  'Racing')", "  [[AND]] platform = 'PC';"),
   "extra": ["OR", "LIKE"],
   "explain": "IN checks the list of genres, and AND adds the PC test."},
  {"type": "fill", "ask": "Complete the query: customers with no city whose last name starts with K.",
   "code": L("SELECT *", "FROM customers", "WHERE city [[IS]] NULL", "  AND last_name [[LIKE]] 'K%';"),
   "extra": ["=", "IN"],
   "explain": "IS NULL finds the empty cities, and LIKE 'K%' finds last names that start with K."},
  {"type": "code", "title": "Treasure 1 of 5: the email", "project": True,
   "html": TREASURE + "<p>A customer wrote in from the email <strong>pip.marlow@example.com</strong>. Find them.</p><ul><li>Show every column of that customer.</li></ul>",
   "starter": L("-- Treasure 1: the email"),
   "hint": "FROM customers, then WHERE email = 'pip.marlow@example.com'; Put the text on its own line if it is long.",
   "checks": [same("Shows the one customer with that email", "Show every column of the customer with that email."), rows(1, "Finds 1 row", "Only one customer has that email."), uses("WHERE", "Uses WHERE", "Search with <code>WHERE</code>."), RUNS],
   "solution": L("-- Treasure 1: the email", "SELECT *", "FROM customers", "WHERE email =", "  'pip.marlow@example.com';")},
  {"type": "code", "title": "Treasure 2 of 5: the most expensive game", "project": True,
   "html": "<p>Most games cost 59.99 or less, but one game costs more than that. Find it.</p><ul><li>Show its <strong>title</strong> and <strong>price</strong>.</li></ul>",
   "starter": L("-- Treasure 2: over 59.99"),
   "hint": "WHERE price > 59.99;",
   "checks": [cols(["title", "price"]), same("Shows the only game over 59.99", "Show the title and price of the game that costs more than 59.99."), rows(1, "Finds 1 row", "Only one game costs more than 59.99."), RUNS],
   "solution": L("-- Treasure 2: over 59.99", "SELECT title, price", "FROM games", "WHERE price > 59.99;")},
  {"type": "code", "title": "Treasure 3 of 5: the secret title", "project": True,
   "html": "<p>One game has the word <strong>Secret</strong> somewhere in its title. Find it.</p><ul><li>Show its <strong>game_id</strong> and <strong>title</strong>.</li></ul>",
   "starter": L("-- Treasure 3: Secret"),
   "hint": "WHERE title LIKE '%Secret%';",
   "checks": [cols(["game_id", "title"]), same("Shows the only title with Secret in it", "Show the game_id and title of the game with Secret in its title."), uses("LIKE", "Uses LIKE", "Search part of the title with <code>LIKE</code>."), RUNS],
   "solution": L("-- Treasure 3: Secret", "SELECT game_id, title", "FROM games", "WHERE title LIKE '%Secret%';")},
  {"type": "code", "title": "Treasure 4 of 5: no city, first day", "project": True,
   "html": "<p>Only one customer has <strong>no city</strong> and joined on <strong>1 January 2023</strong>. Find them.</p><ul><li>Show their <strong>first_name</strong>, <strong>last_name</strong> and <strong>joined</strong> date.</li></ul>",
   "starter": L("-- Treasure 4: no city"),
   "hint": "WHERE city IS NULL, then AND joined = '2023-01-01';",
   "checks": [cols(["first_name", "last_name", "joined"]), same("Shows the one customer", "Show the customer with no city who joined on 2023-01-01."), uses("IS NULL", "Uses IS NULL", "Find the empty city with <code>IS NULL</code>."), uses("AND", "Uses AND", "Join the two tests with <code>AND</code>."), RUNS],
   "solution": L("-- Treasure 4: no city", "SELECT first_name, last_name,", "  joined", "FROM customers", "WHERE city IS NULL", "  AND joined = '2023-01-01';")},
  {"type": "code", "title": "Treasure 5 of 5: the leap day", "project": True,
   "html": "<p>2024 was a leap year, with a 29 February. Only one order was placed on that day. Find it.</p><ul><li>Show every column of that order.</li><li>Well done: that is all five treasures!</li></ul>",
   "starter": L("-- Treasure 5: leap day"),
   "hint": "FROM orders, then WHERE order_date = '2024-02-29';",
   "checks": [same("Shows the only order on 29 February 2024", "Show every column of the order placed on 2024-02-29."), rows(1, "Finds 1 row", "Only one order was placed that day."), uses("WHERE", "Uses WHERE", "Search with <code>WHERE</code>."), RUNS],
   "solution": L("-- Treasure 5: leap day", "SELECT *", "FROM orders", "WHERE order_date =", "  '2024-02-29';")},
 ]})


def test():
    """Every starter fails and every solution passes, marked like js/sql-run.js but with Python's sqlite3 on the big data set.
    Also checks the numbers in FACTS."""
    db = big_db()

    def run(sql):
        last, err = None, None
        try:
            for stmt in [s for s in re.split(r";\s*(?:--[^\n]*\n?)?", re.sub(r"--[^\n]*", "", sql)) if s.strip()]:
                cur = db.execute(stmt)
                if cur.description:
                    last = ([d[0] for d in cur.description], cur.fetchall())
        except Exception as e:   # noqa: BLE001
            err = str(e)
        return last, err

    def uses_count(sql, word):
        text = re.sub(r"--[^\n]*", "", sql)
        text = re.sub(r"'[^']*'", "''", text)
        pat = r"\s+".join(re.escape(p) for p in word.split())
        if word[0].isalpha():
            pat = r"\b" + pat + (r"\b" if word[-1].isalnum() or word[-1] == "_" else "")
        return len(re.findall(pat, text, re.I))

    def mark(checks, sql, sol):
        mine, merr = run(sql)
        goal, _ = run(sol)
        out = []
        for c in checks:
            if c["type"] == "uses":
                out.append(any(uses_count(sql, w) >= c.get("min", 1) for w in c.get("any", [c.get("word")])))
            elif c["type"] == "runs":
                out.append(merr is None)
            elif merr or not mine:
                out.append(False)
            elif c["type"] == "result_equals":
                key = (lambda r: r) if c.get("order") else (lambda r: sorted(r, key=repr))
                out.append(len(mine[0]) == len(goal[0]) and key([tuple(r) for r in mine[1]]) == key([tuple(r) for r in goal[1]]))
            elif c["type"] == "columns_are":
                have, need = [x.lower() for x in mine[0]], [x.lower() for x in c["columns"]]
                out.append(have == need if c.get("order", True) else sorted(have) == sorted(need))
            elif c["type"] == "row_count":
                out.append(len(mine[1]) == c["is"])
            else:
                out.append(True)
        return out

    bad = 0
    for q, n in FACTS:
        got = db.execute(q).fetchone()[0]
        if got != n:
            bad += 1
            print("FACT", q, "is", got, "not", n)
    for les in lessons:
        for k, st in enumerate(les["steps"], 1):
            if st["type"] == "quiz" and st.get("predict"):   # print the real result next to the predicted answer, to compare by eye
                res, err = run("\n".join(st["code"]))
                print("PREDICT", les["id"], k, "rows:", len(res[1]) if res else err, "answer:", st["options"][st["answer"]])
            if st["type"] != "code":
                continue
            sol, start = "\n".join(st["solution"]), "\n".join(st["starter"])
            ms, mt = mark(st["checks"], sol, sol), mark(st["checks"], start, sol)
            res, _ = run(sol)
            if not all(ms) or all(mt):
                bad += 1
                print("FAIL", les["id"], k, st["title"], "solution", ms, "starter", mt)
            print("  task", les["id"], k, st["title"], "->", len(res[1]) if res else None, "rows")
    print("tasks checked:", sum(st["type"] == "code" for l in lessons for st in l["steps"]), "problems:", bad)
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
    json.dump({"lessons": lessons}, open(SC / "section-3.json", "w"), indent=1, ensure_ascii=False)
    open(SC / "section-3.json", "a").write("\n")
    print("lessons", len(lessons), "cards", sum(len(st.get("terms", [])) for l in lessons for st in l["steps"]))
