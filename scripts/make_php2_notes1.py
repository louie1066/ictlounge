"""Builds content/php-course-2/notes-1.json (PHP and SQL, Section 1 notes). Run: python3 scripts/make_php2_notes1.py
Key word cards, alt text and Remember points come from make_php2_section1.py. "sent" and "error" on an example are for scripts/test_php_course.py only."""
import json
from html import escape

from make_php2_section1 import ALT, ASK, COUNT, FIVE, GAMES, L, OPEN, PC, REM, T
from make_php_section1 import long_lines
from make_php_notes1 import pts, task   # noqa: F401

FETCH = "$game = $result->fetch();"


def terms(*names):
    return [{"term": escape(T[n]["word"], quote=False), **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course-2/{name}.svg", "alt": ALT[key]}


concepts = [
 {"id": "page-php-and-database", "lesson": "page-php-and-database", "title": "Page, PHP and database",
  "intro": "<p>A shop keeps its games in a <strong>database</strong>. In this course it is an <strong>SQLite</strong> database: one file, called <code>shop.db</code>. PHP sends a <strong>query</strong> and gets back a <strong>result</strong>. Data in the database is <strong>stored data</strong>. It stays when the page has finished.</p>",
  "terms": terms("Database", "SQLite", "Query", "Result", "Stored data"),
  "steps": ["The browser asks PHP for a page.", "PHP sends a query to the database.", "The database sends back a result.", "PHP puts the data into HTML.", "The browser gets the HTML and shows the page."],
  "images": [im("php2-three-parts", "parts"), im("php2-stored-data", "stored")],
  "example": {"title": "one game from the database", "intro": "<p>Click <strong>Try it</strong> and press Run. Then look at <strong>HTML sent</strong> and <strong>Database</strong>.</p>",
              "code": L("<h1>Game of the day</h1>", "<?php", *OPEN, GAMES, ASK, FETCH, 'echo $game["title"];', "?>"), "sent": "<h1>Game of the day</h1>\nSpace Racer",
              "explain": ["Lines 3 and 4 open the database.", "Line 5 is the SQL, and line 6 sends it.", "Line 7 takes one row, and line 8 shows its title.", "HTML sent has no SQL in it."]},
  "mistakes": [
    {"wrong": "$new = \"Lava Racer\";\n// saved for tomorrow?", "why": "A variable is gone when the page has finished. To keep data, put it in the database.", "right": "Keep it in the database"},
    {"wrong": "Put shop.db where visitors\ncan download it", "why": "The database file holds all the data, such as customers. On a real server, keep it outside the public folder.", "right": "Keep shop.db private"}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Show the price", "Change the last line. It must show the <code>price</code> of the game.", L("<?php", *OPEN, GAMES, ASK, FETCH, 'echo $game["title"];'), L("<?php", *OPEN, GAMES, ASK, FETCH, 'echo $game["price"];'),
         "The word in the square brackets is the column name.", "The page shows 19.99."),
    task("Medium", "A customer, not a game", "Read from the table <code>customers</code>, and show the <code>city</code> of the first customer.", L("<?php", *OPEN, GAMES, ASK, FETCH, 'echo $game["title"];'),
         L("<?php", *OPEN, '$sql = "SELECT *', '  FROM customers";', ASK, "$person = $result->fetch();", 'echo $person["city"];'),
         "Change the table name in the SQL.", "Change the column name in the last line.", "<code>$person</code> is a better name than <code>$game</code> now."),
    task("Challenge", "The cheapest game", "Show the title of the cheapest game. Use <code>ORDER BY</code> and <code>LIMIT 1</code>.", L("<?php", *OPEN, GAMES, ASK, FETCH, 'echo $game["title"];'),
         L("<?php", *OPEN, '$sql = "SELECT * FROM games', "  ORDER BY price", '  LIMIT 1";', ASK, FETCH, 'echo $game["title"];'),
         "The database does the sorting. PHP only shows the answer.", "It is Rocket Maze, for 4.99.")]},

 {"id": "objects-and-the-arrow", "lesson": "objects-and-the-arrow", "title": "Objects, new and -&gt;",
  "intro": "<p>An <strong>object</strong> holds data and can do jobs. It is made from a plan, called a <strong>class</strong>. The word <strong>new</strong> makes the object. A job is a <strong>method</strong>. Call it with an <strong>arrow</strong>: <code>$now-&gt;format(\"Y\")</code>.</p>",
  "terms": terms("Object", "Class", "new", "Method", "Arrow"),
  "steps": ["Choose a class, such as <code>DateTime</code>.", "Make an object with <code>new</code> and keep it in a variable.", "Write the variable, then the arrow <code>-&gt;</code>.", "Write the method with round brackets.", "Put what the method needs inside the brackets."],
  "images": [im("php2-object", "object"), im("php2-arrow", "arrow")],
  "example": {"title": "two objects from one class", "intro": "<p>Click <strong>Try it</strong> and press Run.</p>",
              "code": L("<?php", '$one = "2026-01-01";', "$a = new DateTime($one);", '$two = "2027-01-01";', "$b = new DateTime($two);", 'echo $a->format("l");', 'echo ", ";', 'echo $b->format("l");'), "sent": "Thursday, Friday",
              "explain": ["Both objects come from the class <code>DateTime</code>.", "Each object holds its own date.", "The same method gives a different answer for each object."]},
  "mistakes": [
    {"wrong": "$now = DateTime();", "why": "The word new is missing, so PHP looks for a function called DateTime.", "right": "$now = new DateTime();"},
    {"wrong": "$now.format(\"Y\")", "why": "A dot joins text. A method needs an arrow.", "right": "$now->format(\"Y\")"},
    {"wrong": "$now->format;", "why": "A method needs round brackets, like a function.", "right": "$now->format(\"Y\");"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "This month", "Show the name of the month. The letter for it is <code>F</code>.", L("<?php", "$now = new DateTime();", 'echo $now->format("Y");'), L("<?php", "$now = new DateTime();", 'echo $now->format("F");'), "Only the letter in the brackets changes."),
    task("Medium", "Leap day", "Show the name of the day for 29 February 2028.", L("<?php", '$date = "2028-02-29";'), L("<?php", '$date = "2028-02-29";', "$day = new DateTime($date);", 'echo $day->format("l");'),
         "Make the object first, then call the method.", "It is a Tuesday."),
    task("Challenge", "One week later", "An object can also change its data. Use <code>$day-&gt;modify(\"+7 days\");</code> and then show the new date with <code>format(\"j F\")</code>.", L("<?php", '$date = "2026-12-25";', "$day = new DateTime($date);"),
         L("<?php", '$date = "2026-12-25";', "$day = new DateTime($date);", '$day->modify("+7 days");', 'echo $day->format("j F");'),
         "<code>modify()</code> changes the date inside the object.", "The page shows 1 January.")]},

 {"id": "open-the-database", "lesson": "open-the-database", "title": "Open the database",
  "intro": "<p><strong>PDO</strong> is the PHP class for databases. The <strong>DSN</strong> says which kind of database it is and where it is. <code>new PDO($dsn)</code> opens it. The object is your <strong>connection</strong>. The <strong>Database tab</strong> shows what is inside after a run.</p>",
  "terms": terms("PDO", "DSN", "Connection", "Database tab"),
  "steps": ["Store the DSN: <code>$dsn = \"sqlite:shop.db\";</code>", "Open the database: <code>$db = new PDO($dsn);</code>", "Press Run.", "Open the Database tab and check that your tables are there."],
  "images": [im("php2-dsn", "dsn"), im("php2-wrong-file", "wrong")],
  "example": {"title": "open the shop", "intro": "<p>Click <strong>Try it</strong> and press Run. Then open the <strong>Database</strong> tab.</p>",
              "code": L("<?php", *OPEN, 'echo "<p>Open!</p>";'), "sent": "<p>Open!</p>",
              "explain": ["The DSN has two parts, with a colon between them.", "<code>$db</code> holds the connection. You use it for every query on the page.", "The shop has four tables: games, customers, orders and order_items."]},
  "mistakes": [
    {"wrong": "$dsn = \"shop.db\";", "why": "PDO does not know which kind of database this is.", "right": "$dsn = \"sqlite:shop.db\";"},
    {"wrong": "$dsn = \"sqlite: shop.db\";", "why": "The space becomes part of the file name. SQLite makes a new, empty file.", "right": "$dsn = \"sqlite:shop.db\";"},
    {"wrong": "$db = PDO($dsn);", "why": "The word new is missing.", "right": "$db = new PDO($dsn);"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Complete the DSN", "Add the missing part, so that PHP can open the shop.", L("<?php", '$dsn = "shop.db";', "$db = new PDO($dsn);", 'echo "Open";'), L("<?php", *OPEN, 'echo "Open";'), "The kind of database comes first, then a colon."),
    task("Medium", "From an empty page", "Open <code>shop.db</code> and send the paragraph <code>Ready</code>.", L("<?php"), L("<?php", *OPEN, 'echo "<p>Ready</p>";'), "Two lines open the database.", "The variable names <code>$dsn</code> and <code>$db</code> are a habit, not a rule."),
    task("Challenge", "Three mistakes", "Fix the code. It must show <code>Ready</code>, and the Database tab must show the shop.", L("<?php", '$dsn = "sqlite;shop.db";', "$db = PDO($dns);", 'echo "Ready";'), L("<?php", *OPEN, 'echo "Ready";'),
         "Line 2 has a semicolon where the colon must be.", "Line 3 needs the word <code>new</code>.", "Line 3 also has a spelling mistake: <code>$dns</code>.")]},

 {"id": "first-query-and-fetch", "lesson": "first-query-and-fetch", "title": "Your first query and fetch",
  "intro": "<p>Keep your SQL as text in <strong><code>$sql</code></strong>. Send it with <strong><code>query()</code></strong>. Take a <strong>row</strong> with <strong><code>fetch()</code></strong>. A row is an array, and the <strong>column names</strong> are its keys.</p>",
  "terms": terms("$sql", "query()", "fetch()", "Row", "Column name"),
  "steps": ["Write the SQL in <code>$sql</code>.", "Send it: <code>$result = $db-&gt;query($sql);</code>", "Take a row: <code>$game = $result-&gt;fetch();</code>", "Show a value: <code>echo $game[\"title\"];</code>"],
  "images": [im("php2-query-steps", "steps"), im("php2-fetch-rows", "rows")],
  "example": {"title": "two values from one row", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change the number 5.</p>",
              "code": L("<?php", *OPEN, *FIVE, ASK, FETCH, 'echo $game["title"];', 'echo " is for ";', 'echo $game["platform"];'), "sent": "Tiny Quest is for Handheld",
              "explain": ["The SQL can go over two lines. The quote marks are at the start and at the end.", "One <code>fetch()</code> is enough, because only one game has the number 5.", "You can read many columns from the same row."]},
  "mistakes": [
    {"wrong": "$sql = SELECT * FROM games;", "why": "SQL is text in PHP, so it needs quote marks.", "right": GAMES},
    {"wrong": "echo $result[\"title\"];", "why": "The result is not a row. Take a row first.", "right": "$game = $result->fetch();\necho $game[\"title\"];"},
    {"wrong": "$game = $db->fetch();", "why": "fetch() belongs to the result, not to the connection.", "right": FETCH}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Another number", "Show the title of the game with <code>game_id</code> 20.", L("<?php", *OPEN, *FIVE, ASK, FETCH, 'echo $game["title"];'), L("<?php", *OPEN, FIVE[0], '  WHERE game_id = 20";', ASK, FETCH, 'echo $game["title"];'), "Only the SQL changes. It is Moon Quest."),
    task("Medium", "The second row", "Show the <strong>second</strong> game in the table, not the first.", L("<?php", *OPEN, GAMES, ASK, FETCH, 'echo $game["title"];'), L("<?php", *OPEN, GAMES, ASK, FETCH, FETCH, 'echo $game["title"];'),
         "The second <code>fetch()</code> gives the next row.", "The new row takes the place of the old one in <code>$game</code>."),
    task("Challenge", "The full name", "Show the first name and the last name of the customer with <code>customer_id</code> 3, with a space between them.", L("<?php", *OPEN),
         L("<?php", *OPEN, '$sql = "SELECT *', "  FROM customers", '  WHERE customer_id = 3";', ASK, "$person = $result->fetch();", 'echo $person["first_name"];', 'echo " ";', 'echo $person["last_name"];'),
         "The customer is Ella Martin.", "The space is text, so it has its own <code>echo</code>.")]},

 {"id": "reading-a-database-error", "lesson": "reading-a-database-error", "title": "Reading a database error",
  "intro": "<p>When the database cannot do what you asked, PHP stops with a <strong>PDOException</strong>. Skip the <strong>SQLSTATE</strong> code and read the last words. Three messages are the most common: <strong>no such table</strong>, <strong>no such column</strong> and <strong>near \"...\": syntax error</strong>.</p>",
  "terms": terms("PDOException", "SQLSTATE", "no such table", "no such column", "near"),
  "steps": ["Find the words after <code>General error: 1</code>.", "Look for the word that they name in your SQL.", "Check the spelling. For text, check the single quotes.", "If a table is missing, check the file name in the DSN.", "Fix one mistake and press Run again."],
  "images": [im("php2-error-message", "message"), im("php2-three-errors", "three")],
  "example": {"title": "text with no quotes", "intro": "<p>Click <strong>Try it</strong> and press Run. Then put single quotes round <code>PC</code>.</p>",
              "code": L("<?php", *OPEN, '$sql = "SELECT * FROM games', '  WHERE platform = PC";', ASK, FETCH, 'echo $game["title"];'), "error": "Fatal error",
              "explain": ["The message says <code>no such column: PC</code>.", "Without quotes, SQLite thinks that PC is the name of a column.", "The right SQL is <code>WHERE platform = 'PC'</code>."]},
  "mistakes": [
    {"wrong": "Look for the word HY000\nin your code", "why": "It is only a code for the kind of error. The useful words come at the end.", "right": "Read the last words"},
    {"wrong": "Look only at the line\nwith query()", "why": "PHP names the line that sends the SQL. The mistake is often in the SQL above it.", "right": "Look at the SQL too"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "A wrong table", "Press Run, read the message and fix the SQL.", L("<?php", *OPEN, '$sql = "SELECT * FROM game";', ASK, FETCH, 'echo $game["title"];'), L("<?php", *OPEN, GAMES, ASK, FETCH, 'echo $game["title"];'), "The table is called <code>games</code>, with an s."),
    task("Medium", "A word in the wrong place", "Press Run, read the message and fix the SQL.", L("<?php", *OPEN, '$sql = "SELECT * games";', ASK, FETCH, 'echo $game["title"];'), L("<?php", *OPEN, GAMES, ASK, FETCH, 'echo $game["title"];'),
         "The message says: near \"games\".", "The mistake is just before that word. <code>FROM</code> is missing."),
    task("Challenge", "Two in one", "Fix two mistakes. The page must show a music game.", L("<?php", *OPEN, '$sql = "SELECT * FROM games', '  WERE genre = Music";', ASK, FETCH, 'echo $game["title"];'), L("<?php", *OPEN, '$sql = "SELECT * FROM games', "  WHERE genre = 'Music'\";", ASK, FETCH, 'echo $game["title"];'),
         "The keyword is <code>WHERE</code>.", "Music is text, so it needs single quotes.", "The game is Drum Planet.")]},
]

notes = {"title": "Section 1 notes: PHP Meets the Database",
         "summary": "Step-by-step notes for Section 1: how PHP and a database work together, objects, PDO, query, fetch and database errors, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        long_lines(c["id"], [c["example"]["code"]] + [t[k] for t in c["practice"] for k in ("starter", "solution")] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error")}} for c in concepts]}
    (PC / "notes-1.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-1.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
