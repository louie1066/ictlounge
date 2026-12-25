"""Builds content/php-course-2/section-1.json (PHP and SQL, Section 1 PHP Meets the Database). Run: python3 scripts/make_php2_section1.py
Same helpers and rules as PHP Basic (scripts/make_php_section1.py). Diagrams: scripts/make_php2_diagrams.py. Notes: scripts/make_php2_notes1.py.
Every page opens shop.db, a copy of files/sql-course/shop-small.db. Test all code in real PHP: python3 scripts/test_php_course.py --2 1
Later sections: import from here, so that cards go into the same T and files into the right folder."""
import make_php_section1 as s1
from make_php_section1 import L, RUNS, T, comment, fill, from_php, has, learn, predict, quiz, save, set_letters, shows, task, true_false, ul, uses   # noqa: F401

s1.PC = PC = s1.PC.parent / "php-course-2"   # save() writes here


def img(name, alt):
    return {"src": f"php-course-2/{name}.svg", "alt": alt, "width": 640, "height": 480}


def code_has(pattern, label, fail, n=1, **more):
    return {"type": "code_has", "pattern": pattern, "min": n, "label": label, "fail": fail, **more}


OPEN = ['$dsn = "sqlite:shop.db";', "$db = new PDO($dsn);"]
GAMES = '$sql = "SELECT * FROM games";'
ASK = "$result = $db->query($sql);"
OPENS = code_has(r"new\s+PDO\s*\(", "The code opens the database with new PDO", "Open the database with <code>$db = new PDO($dsn);</code>")

ALT = {
    "parts": "Three boxes from left to right: browser, PHP and database. 1: the browser asks PHP for a page. 2: PHP sends a query to the database. 3: the database sends back a result. 4: PHP sends the finished HTML page to the browser. The browser never talks to the database.",
    "stored": "Two rows. A variable, $game, has a value while the page runs, and it is gone when the page has finished. A row in the database is there while the page runs, and it is still there when the page has finished.",
    "object": "The class DateTime is a plan. The word new makes an object from the plan and puts it in the variable $now. The object holds a date and a time, and it can do jobs: format() and modify().",
    "arrow": "The parts of the code $now, arrow, format, Y in brackets. $now is the object. The arrow means: use this object. format is the method, the job to do. Y in the brackets says how to do it: show the year.",
    "dsn": "The parts of the DSN sqlite:shop.db. sqlite says which kind of database it is. A colon stands in the middle. shop.db is the name of the file. Below it, new PDO($dsn) opens the database and puts the connection in $db.",
    "wrong": "Two file names. With sqlite:shop.db, PHP opens the shop database with its four tables. With sqlite:shp.db, a spelling mistake, there is no such file, so SQLite makes a new, empty database with no tables.",
    "steps": "Three steps. 1: write the SQL as text in $sql. 2: query() sends it to the database, and $result holds the answer. 3: fetch() takes one row, and $game holds it. Then echo $game, title in square brackets, shows Space Racer.",
    "rows": "A result with two rows, Space Racer and Drum Planet. The first fetch() gives Space Racer. The second fetch() gives Drum Planet. The third fetch() gives false, because no rows are left.",
    "message": "A database error in three parts. PDOException is the kind of error: the database said no. SQLSTATE and the code can be skipped. No such table: gmes is the useful part. It says that the table name gmes is wrong.",
    "three": "Three messages and where to look. No such table: check the name after FROM, and the file name. No such column: check the column names, and put text in single quotes. Near a word, syntax error: check that word and the one before it.",
}

# Key word cards, as approved by Mark (25 Dec 2026)
T.update({
    "Database": {"word": "Database", "say": "Data kept in tables, so it can be searched and changed.", "eg": "games", "mark": "games"},
    "SQLite": {"word": "SQLite", "say": "A database that keeps everything in one file.", "eg": "shop.db", "mark": ".db"},
    "Query": {"word": "Query", "say": "A request to the database, written in SQL.", "eg": "SELECT * FROM games", "mark": "SELECT"},
    "Result": {"word": "Result", "say": "What the database sends back to PHP.", "eg": "40 rows"},
    "Stored data": {"word": "Stored data", "say": "Data that is still there after the page has finished.", "eg": "a new customer"},
    "Object": {"word": "Object", "say": "A value that holds data and can do jobs.", "eg": "$now", "mark": "$now"},
    "Class": {"word": "Class", "say": "The plan that an object is made from.", "eg": "DateTime", "mark": "DateTime"},
    "new": {"word": "new", "say": "Makes an object from a class.", "eg": "$now = new DateTime();", "mark": "new"},
    "Method": {"word": "Method", "say": "A function that belongs to an object.", "eg": "format()", "mark": "format()"},
    "Arrow": {"word": "Arrow ->", "say": "Goes between an object and its method.", "eg": "$now->format(\"Y\")", "mark": "->"},
    "PDO": {"word": "PDO", "say": "The PHP class that works with databases.", "eg": "new PDO($dsn)", "mark": "PDO"},
    "DSN": {"word": "DSN", "say": "Text that says which kind of database to open, and where it is.", "eg": "\"sqlite:shop.db\"", "mark": "sqlite:shop.db"},
    "Connection": {"word": "Connection", "say": "The open line between PHP and the database.", "eg": "$db", "mark": "$db"},
    "Database tab": {"word": "Database tab", "say": "Shows the tables and rows after your code has run.", "eg": "games: 40 rows"},
    "$sql": {"word": "$sql", "say": "A variable that holds your SQL as text.", "eg": GAMES, "mark": "$sql"},
    "query()": {"word": "query()", "say": "Sends SQL to the database and gives back a result.", "eg": "$db->query($sql)", "mark": "query"},
    "fetch()": {"word": "fetch()", "say": "Takes the next row from the result.", "eg": "$result->fetch()", "mark": "fetch()"},
    "Row": {"word": "Row", "say": "One record, as an array with named keys.", "eg": "$game[\"title\"]", "mark": "$game"},
    "Column name": {"word": "Column name", "say": "The key for one value in the row.", "eg": "\"price\"", "mark": "\"price\""},
    "PDOException": {"word": "PDOException", "say": "The error PHP shows when the database cannot do what you asked.", "eg": "Uncaught PDOException", "mark": "PDOException"},
    "SQLSTATE": {"word": "SQLSTATE", "say": "A code for the kind of error. The useful words come after it.", "eg": "SQLSTATE[HY000]", "mark": "SQLSTATE"},
    "no such table": {"word": "no such table", "say": "The table name is wrong, or the wrong file is open.", "eg": "no such table: gmes", "mark": "gmes"},
    "no such column": {"word": "no such column", "say": "The column name is wrong, or text has no quotes.", "eg": "no such column: titel", "mark": "titel"},
    "near": {"word": "near \"...\": syntax error", "say": "The SQL is wrong at this word, or just before it.", "eg": "near \"FORM\": syntax error", "mark": "\"FORM\""},
})

REM = {
    1: ["The browser asks for a page. PHP asks the database for data.",
        "PHP puts the data into HTML and sends the page.",
        "The browser never sees your SQL or your database file.",
        "In this course, each Run starts with a fresh copy of the shop database."],
    2: ["<code>new</code> makes an object. Keep it in a variable.",
        "Use <code>-&gt;</code> to call a method. A dot joins text.",
        "A method needs round brackets, like a function."],
    3: ["<code>$db = new PDO($dsn);</code> opens the database.",
        "The DSN starts with <code>sqlite:</code> and then the file name.",
        "Check the file name. If the file does not exist, SQLite makes a new, empty one."],
    4: ["SQL is text in PHP, so it goes in quote marks.",
        "Three steps: write the SQL, send it with <code>query()</code>, take a row with <code>fetch()</code>.",
        "Each <code>fetch()</code> gives the next row. When no rows are left, it gives <code>false</code>."],
    5: ["Skip the code. Read the words at the end of the message.",
        "PHP names the line with <code>query()</code>. The mistake is often in the SQL above it.",
        "PHP stops at the error, so the rest of the page is missing."],
    6: ["Open the database, send the SQL, fetch the row, then echo the value.",
        "<code>-&gt;</code> calls a method. <code>[\"title\"]</code> reads a column."],
}

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "page-php-and-database", "title": "Page, PHP and Database",
 "summary": "See how a browser, PHP and a database work together to build one page.",
 "steps": [
  learn("Three helpers build the page",
        "<p>In PHP Basic, your games were typed in the code. A real shop keeps its games in a <strong>database</strong>.</p><!--term-->"
        "<p>This course uses <strong>SQLite</strong>. It is small, free and used in most phones. The whole database is one file.</p><!--term-->"
        "<p>PHP stands in the middle. The browser talks to PHP. PHP talks to the database.</p>",
        ["Database", "SQLite"], image=img("php2-three-parts", ALT["parts"])),
  quiz("Who sends the SQL to the database?",
       ["PHP", "The browser", "The visitor", "The HTML"],
       "PHP runs on the server and talks to the database. The browser only asks for a page and gets HTML."),
  learn("Ask, then answer",
        "<p>You know SQL. In this course, you write it inside PHP.</p>"
        "<p>PHP sends a <strong>query</strong> to the database.</p><!--term-->"
        "<p>The database sends back a <strong>result</strong>. PHP takes what it needs and puts it on the page.</p><!--term-->"
        "<p>Here is a whole page. You do not have to understand every line yet. Lessons 2 to 4 explain them one by one.</p>",
        ["Query", "Result"],
        code=L("<h1>Game of the day</h1>", "<?php", *OPEN, GAMES, ASK, "$game = $result->fetch();", 'echo $game["title"];', "?>"),
        sent="<h1>Game of the day</h1>\nSpace Racer",
        after=ul("Try it and press Run. The name <code>Space Racer</code> is not in the code. It comes from the database.",
                 "Open <strong>HTML sent</strong>. There is no SQL in it.",
                 "Open <strong>Database</strong>. Space Racer is the first game in the <code>games</code> table."),
        cheat=[{"code": "SELECT * FROM games", "say": "SQL. Asks for every column of every game."}]),
  fill("Put the four steps in the right order.",
       L("1 Browser asks [[PHP]]", "2 PHP sends a [[query]]", "3 Database sends a [[result]]", "4 Browser gets [[HTML]]"), ["SQL", "DSN"],
       "The browser asks PHP. PHP asks the database with a query and gets a result. Then PHP sends HTML."),
  learn("Data that stays",
        "<p>A PHP variable lives only while the page runs. When the page has finished, the variable is gone.</p>"
        "<p>A database keeps its data in a file. This is <strong>stored data</strong>. It is there tomorrow, and for the next visitor too.</p><!--term-->"
        "<p>This course is for practice, so it works in a safer way. Each time you press <strong>Run</strong>, you get a fresh copy of the shop. You cannot break it.</p>",
        ["Stored data"], image=img("php2-stored-data", ALT["stored"]), remember=REM[1]),
  true_false("A visitor can read your SQL if they look at the HTML of the page.", False,
             "SQL is part of the PHP code. PHP runs on the server, and only the HTML that it makes is sent."),
  quiz("A shop sells a game. Where must the new stock number go, so that the next visitor sees it?",
       ["In the database", "In a PHP variable", "In an HTML comment", "In the browser's address bar"],
       "A variable is gone when the page has finished. The database keeps the number."),
  task("Your turn: show something else",
       "<p>This page shows the title of the first game. Make two changes:</p>"
       + ul("Change the heading to <code>First game</code>.", "In the last line, change <code>title</code> to <code>genre</code>. Keep the quote marks and the brackets.")
       + "<p>Press <strong>Run</strong>, then <strong>Submit</strong>.</p>",
       L("<h1>Game of the day</h1>", "<?php", *OPEN, GAMES, ASK, "$game = $result->fetch();", 'echo $game["title"];', "?>"),
       L("<h1>First game</h1>", "<?php", *OPEN, GAMES, ASK, "$game = $result->fetch();", 'echo $game["genre"];', "?>"),
       'The last line must be echo $game["genre"];',
       has("h1", "First game", "The heading says First game", "Change the words between <code><h1></code> and <code></h1></code> to First game."),
       code_has(r"\$game\s*\[\s*[\"']genre[\"']\s*\]", "The code reads the genre from the row", "Write <code>$game[\"genre\"]</code> in the <code>echo</code> line."),
       shows("Racing"), RUNS),
 ]})

# ---------- Lesson 2 ----------
DATE = ['$date = "2026-12-25";', "$day = new DateTime($date);"]
lessons.append({"id": "objects-and-the-arrow", "title": "Objects, new and ->",
 "summary": "Make an object with new and use its methods with an arrow. PHP talks to databases in the same way.",
 "steps": [
  learn("A value that can do jobs",
        "<p>A number is just a number. An <strong>object</strong> is more. It holds data, and it can do jobs with that data.</p><!--term-->"
        "<p>Each object is made from a plan. The plan is called a <strong>class</strong>. PHP has many classes ready to use. <code>DateTime</code> is one of them.</p><!--term-->"
        "<p>The word <code>new</code> makes an object. Keep it in a variable.</p><!--term-->",
        ["Object", "Class", "new"], image=img("php2-object", ALT["object"]),
        code=L("<?php", "$now = new DateTime();", 'echo $now->format("Y");'),
        after=ul("Try it and press Run. The page shows this year.", "Line 2 makes an object. It holds the date and time of now.", "Line 3 asks the object to show its year."),
        cheat=[{"code": "$now = new DateTime();", "say": "Makes an object that holds the date and time of now."}]),
  quiz("What does the word new do?",
       ["It makes an object from a class", "It makes a new page", "It empties a variable", "It opens a new tab in the browser"],
       "new makes an object from a class, such as DateTime. You keep the object in a variable."),
  learn("Use the arrow",
        "<p>The jobs of an object are called <strong>methods</strong>. A method is a function that belongs to an object.</p><!--term-->"
        "<p>Write the object, then an <strong>arrow</strong> <code>-&gt;</code>, then the method. The arrow is a minus sign and a greater than sign, with no space.</p><!--term-->"
        "<p>You can give a new <code>DateTime</code> a date. The method <code>format()</code> then shows any part of it.</p>",
        ["Method", "Arrow"], image=img("php2-arrow", ALT["arrow"]),
        code=L("<?php", *DATE, 'echo $day->format("l");', 'echo " ";', 'echo $day->format("j F Y");'), sent="Friday 25 December 2026",
        after=ul("Try it and press Run. The page shows <code>Friday 25 December 2026</code>.", "<code>l</code> is a small letter L. It gives the name of the day.",
                 "Change the date on line 2 to your next birthday. On which day is it?"),
        cheat=[{"code": '$day->format("l")', "say": "Calls the method format() of the object $day. Gives the name of the day."}],
        remember=REM[2]),
  predict("what the page shows", L("<?php", '$date = "2030-06-01";', "$day = new DateTime($date);", 'echo $day->format("Y");'),
          ["2030", "2030-06-01", "Y", "This year"],
          "The object holds 1 June 2030. The letter Y asks for the year only.", sent="2030"),
  quiz("Which line calls the method format()?",
       ['$day->format("Y");', '$day.format("Y");', '$day=>format("Y");', 'format->$day("Y");'],
       "First the object, then the arrow ->, then the method. A dot joins text, and => belongs to arrays."),
  fill("Complete the code. It shows the year.",
       L("<?php", "$now = [[new]] DateTime();", "echo $now[[->]]format[[(\"Y\")]];"), ["=>", "class", "[\"Y\"]"],
       "new makes the object. The arrow calls the method, and a method needs round brackets."),
  task("Spot the bug: the wrong sign",
       "<p>This page should show <code>Friday</code>. Press <strong>Run</strong> and read the yellow box. Then fix one line.</p>",
       L("<?php", *DATE, 'echo $day.format("l");'), L("<?php", *DATE, 'echo $day->format("l");'),
       "A dot joins text. To call a method, use the arrow ->.",
       code_has(r"\$day\s*->\s*format\s*\(", "An arrow calls the method format()", "Write <code>$day->format(\"l\")</code>, with an arrow."), shows("Friday"), RUNS),
  task("Your turn: opening day",
       "<p>Pixel Games Shop opened on 1 March 2021. Write the PHP:</p>"
       + ul("Make an object from the class <code>DateTime</code> with <code>$date</code> in the brackets. Keep it in <code>$day</code>.",
            "Show the name of the day. Use <code>echo</code> and the method <code>format()</code>, with a small letter L in the quote marks."),
       L("<h1>We opened on a</h1>", "<?php", '$date = "2021-03-01";'), L("<h1>We opened on a</h1>", "<?php", '$date = "2021-03-01";', "$day = new DateTime($date);", 'echo $day->format("l");'),
       'You need two lines: $day = new DateTime($date); and echo $day->format("l");',
       code_has(r"\$day\s*=\s*new\s+DateTime\s*\(\s*\$date\s*\)", "$day is a new DateTime object", "Write <code>$day = new DateTime($date);</code>"),
       code_has(r"\$day\s*->\s*format\s*\(", "The method format() is called with an arrow", "Write <code>$day->format(\"l\")</code> after <code>echo</code>."), shows("Monday"), RUNS),
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "open-the-database", "title": "Open the Database",
 "summary": "Open the shop database from PHP with PDO, and look inside it with the Database tab.",
 "steps": [
  learn("Say where the database is",
        "<p>PHP has a class for databases. Its name is <strong>PDO</strong>. The letters stand for PHP Data Objects.</p><!--term-->"
        "<p>PDO must know what to open. You tell it with a <strong>DSN</strong> (data source name). It is one piece of text with two parts: the kind of database, a colon, and the file name.</p><!--term-->"
        "<p>Then <code>new PDO($dsn)</code> opens the database. You make this object just as you made the date.</p>",
        ["PDO", "DSN"], image=img("php2-dsn", ALT["dsn"]),
        code=L("<?php", *OPEN, 'echo "The database is open.";'), sent="The database is open.",
        after=ul("Try it and press Run.", "Line 2 says what to open: an SQLite database in the file <code>shop.db</code>.", "Line 3 opens it."),
        cheat=[{"code": '$dsn = "sqlite:shop.db";', "say": "The kind of database, a colon, and the file name."}, {"code": "$db = new PDO($dsn);", "say": "Opens the database."}]),
  quiz("What does \"sqlite:\" at the start of the DSN mean?",
       ["The database is an SQLite database", "The file is in a folder called sqlite", "The SQL query starts here", "The database is empty"],
       "The first part of the DSN names the kind of database. The part after the colon is the file name."),
  learn("Look inside",
        "<p>The object in <code>$db</code> is your <strong>connection</strong>. It is like an open phone line. PHP uses it for every query on the page.</p><!--term-->"
        "<p>After Run, open the <strong>Database tab</strong> next to HTML sent. It shows every table. Press a table name to see its rows.</p><!--term-->"
        "<p>Be careful with the file name. SQLite does not say that a file is missing. It makes a new one, with nothing in it.</p>",
        ["Connection", "Database tab"], image=img("php2-wrong-file", ALT["wrong"]),
        code=L("<?php", '$dsn = "sqlite:shp.db";', "$db = new PDO($dsn);", 'echo "The database is open.";'), sent="The database is open.",
        after=ul("Try it and press Run. PHP shows no error, but the yellow box has a tip.", "Open <strong>Database</strong>. The file <code>shp.db</code> is new and empty.",
                 "Change <code>shp.db</code> to <code>shop.db</code> and run it again. Now there is only the shop, with its four tables."),
        remember=REM[3]),
  true_false("If the file name in the DSN is wrong, SQLite always shows an error.", False,
             "SQLite makes a new, empty database with the wrong name. Look in the Database tab when tables seem to be missing."),
  fill("Complete the code that opens the shop database.",
       L("<?php", '$dsn = "[[sqlite]]:[[shop.db]]";', "$db = [[new]] [[PDO]]($dsn);"), ["games", "echo", "DateTime"],
       "The DSN has the kind of database and the file name. new PDO makes the connection."),
  quiz("The connection is in $db. How many times must you open the database to send three queries on one page?",
       ["One time", "Three times", "Four times", "Never"],
       "The connection stays open until the page has finished. Use $db for every query."),
  task("Spot the bug: PHP cannot open it",
       "<p>Press <strong>Run</strong> and read the yellow box. Something is missing in the DSN. Fix it.</p>",
       L("<?php", '$dsn = "shop.db";', "$db = new PDO($dsn);", 'echo "The database is open.";'), L("<?php", *OPEN, 'echo "The database is open.";'),
       "The DSN must start with the kind of database and a colon: sqlite:",
       code_has(r"[\"']sqlite:shop\.db[\"']", "The DSN is sqlite:shop.db", "Write <code>\"sqlite:shop.db\"</code> on line 2."), shows("The database is open"), RUNS),
  task("Your turn: open the shop",
       "<p>Write the code from the start:</p>"
       + ul("Store the DSN for <code>shop.db</code> in <code>$dsn</code>.", "Open the database and keep the connection in <code>$db</code>.", "Use <code>echo</code> to send a paragraph with the words <code>Welcome to the shop</code>.")
       + "<p>Then find a game that costs less than 5 in the Database tab.</p>",
       L("<?php"), L("<?php", *OPEN, 'echo "<p>Welcome to ";', 'echo "the shop</p>";'),
       'Line 2: $dsn = "sqlite:shop.db"; Line 3: $db = new PDO($dsn);',
       code_has(r"[\"']sqlite:shop\.db[\"']", "The DSN is sqlite:shop.db", "Write <code>$dsn = \"sqlite:shop.db\";</code>"),
       code_has(r"\$db\s*=\s*new\s+PDO\s*\(", "$db holds the connection", "Write <code>$db = new PDO($dsn);</code>"),
       from_php("p", "Welcome to the shop", "PHP sends the paragraph", "Use <code>echo</code> to send <code><p>Welcome to the shop</p></code>."), RUNS),
 ]})

# ---------- Lesson 4 ----------
FIVE = ['$sql = "SELECT * FROM games', '  WHERE game_id = 5";']
lessons.append({"id": "first-query-and-fetch", "title": "Your First Query and Fetch",
 "summary": "Send a query with query(), take a row with fetch() and show its values on the page.",
 "steps": [
  learn("Send your SQL",
        "<p>For PHP, SQL is just text. So put it in quote marks. Most people keep it in a variable called <strong><code>$sql</code></strong>.</p><!--term-->"
        "<p>The connection has a method called <strong><code>query()</code></strong>. It sends the text to the database.</p><!--term-->"
        "<p><code>query()</code> gives back a result. Keep it in a variable. The rows are waiting in it, but you cannot print them yet.</p>",
        ["$sql", "query()"], image=img("php2-query-steps", ALT["steps"]),
        code=L("<?php", *OPEN, GAMES, ASK, 'echo "The query worked.";'), sent="The query worked.",
        after=ul("Try it and press Run. The page shows no games yet.", "Line 4 writes the SQL. Line 5 sends it.", "Change the last line to <code>echo $result;</code> and run it again. Read the yellow box: a result is not a row."),
        cheat=[{"code": ASK, "say": "Sends the SQL and keeps the result."}]),
  quiz("What does $db->query($sql) give back?",
       ["A result with the rows in it", "The first title as text", "The number of rows", "The SQL in capital letters"],
       "query() gives back a result. You still have to take a row out of it."),
  learn("Take a row",
        "<p>The result has a method called <strong><code>fetch()</code></strong>. To fetch means to go and get something.</p><!--term-->"
        "<p><code>fetch()</code> gives you one <strong>row</strong>. It is an array with named keys, like the records in PHP Basic.</p><!--term-->"
        "<p>The keys are the <strong>column names</strong> of the table, such as <code>title</code>, <code>genre</code> and <code>price</code>.</p><!--term-->",
        ["fetch()", "Row", "Column name"],
        code=L("<?php", *OPEN, GAMES, ASK, "$game = $result->fetch();", 'echo $game["title"];', 'echo " costs $";', 'echo $game["price"];'), sent="Space Racer costs $19.99",
        after=ul("Try it and press Run. The page shows <code>Space Racer costs $19.99</code>.", "Line 6 takes the first row.", "Open <strong>Database</strong> to see all the column names. Then change <code>price</code> to <code>stock</code>."),
        cheat=[{"code": "$game = $result->fetch();", "say": "Takes the next row from the result."}, {"code": '$game["title"]', "say": "The value in the column title."}]),
  predict("what the page shows", L("<?php", *OPEN, *FIVE, ASK, "$game = $result->fetch();", 'echo $game["title"];'),
          ["Tiny Quest, the game with number 5", "Five games", "The number 5", "Space Racer, the first game in the table"],
          "WHERE keeps only the game with game_id 5. fetch() takes that row, and echo shows its title.", sent="Tiny Quest"),
  learn("Fetch again",
        "<p>Each <code>fetch()</code> gives the <strong>next</strong> row. It is like taking cards from the top of a pile.</p>"
        "<p>When the pile is empty, <code>fetch()</code> gives <code>false</code>. Then there is no row to read.</p>"
        "<p>In Section 2 you let a loop fetch all the rows for you.</p>",
        image=img("php2-fetch-rows", ALT["rows"]),
        code=L("<?php", *OPEN, GAMES, ASK, "$first = $result->fetch();", "$second = $result->fetch();", 'echo $first["title"];', 'echo ", ";', 'echo $second["title"];'), sent="Space Racer, Drum Planet",
        after=ul("Try it and press Run. Two calls of <code>fetch()</code> give two different games.", "Add one more <code>fetch()</code> and show the third game."),
        remember=REM[4]),
  quiz("A query finds 2 rows. What does the third fetch() give?",
       ["false", "The first row again", "An empty page", "The last row again"],
       "There are only two rows, so nothing is left. fetch() gives false."),
  fill("Put the three steps in the code.",
       L("$sql = [[\"SELECT * FROM games\"]];", "$result = $db->[[query]]($sql);", "$game = $result->[[fetch]]();"), ["SELECT * FROM games", "echo", "new"],
       "The SQL is text, so it has quote marks. query() belongs to the connection, and fetch() belongs to the result."),
  task("Spot the bug: that is not a row",
       "<p>This page should show <code>Space Racer</code>. One line is missing between line 5 and line 6. Press <strong>Run</strong>, read the yellow box and add it.</p>",
       L("<?php", *OPEN, GAMES, ASK, 'echo $game["title"];'), L("<?php", *OPEN, GAMES, ASK, "$game = $result->fetch();", 'echo $game["title"];'),
       "The result is there, but nobody took a row. Add $game = $result->fetch();",
       code_has(r"\$game\s*=\s*\$result\s*->\s*fetch\s*\(", "$game holds a row from fetch()", "Add the line <code>$game = $result->fetch();</code> under the query."), shows("Space Racer"), RUNS),
  task("Your turn: game number 12",
       "<p>The database is open. Show the game with <code>game_id</code> 12:</p>"
       + ul("Write the SQL in <code>$sql</code>. Use <code>WHERE game_id = 12</code>.", "Send it, and take the row.", "Send the title in an <code>h2</code>.", "Under it, send the genre in a paragraph."),
       L("<?php", *OPEN),
       L("<?php", *OPEN, '$sql = "SELECT * FROM games', '  WHERE game_id = 12";', ASK, "$game = $result->fetch();", 'echo "<h2>";', 'echo $game["title"];', 'echo "</h2><p>";', 'echo $game["genre"];', 'echo "</p>";'),
       'After the SQL you need $result = $db->query($sql); and $game = $result->fetch(); Then echo "<h2>"; echo $game["title"]; echo "</h2>";',
       code_has(r"->\s*query\s*\(", "The code sends a query", "Send your SQL with <code>$db->query($sql)</code>."),
       code_has(r"->\s*fetch\s*\(", "The code fetches a row", "Take the row with <code>$result->fetch()</code>."),
       from_php("h2", "Robot Tactics", "The title is in an h2", "Send <code><h2></code>, then the title from the row, then <code></h2></code>. Is the number in your SQL 12?"),
       from_php("p", "Strategy", "The genre is in a paragraph", "Send <code><p></code>, then <code>$game[\"genre\"]</code>, then <code></p></code>."), RUNS),
 ]})

# ---------- Lesson 5 ----------
BAD = '$sql = "SELECT * FROM gmes";'
lessons.append({"id": "reading-a-database-error", "title": "Reading a Database Error",
 "summary": "Find the useful words in a long database error, and fix the three most common mistakes in SQL.",
 "steps": [
  learn("The useful part is at the end",
        "<p>Sometimes the database cannot do what you ask. Then PHP stops and shows a <strong>PDOException</strong>. An exception is an error that comes from an object.</p><!--term-->"
        "<p>The message is long. It has a code that starts with <strong>SQLSTATE</strong>. You can skip it. The useful words come after it.</p><!--term-->"
        "<p>In the code below, <code>gmes</code> should be <code>games</code>.</p>",
        ["PDOException", "SQLSTATE"], image=img("php2-error-message", ALT["message"]),
        code=L("<h1>Pixel Games Shop</h1>", "<?php", *OPEN, BAD, ASK, 'echo "<p>Goodbye</p>";'), error="Fatal error",
        after=ul("Try it and press Run. Find the words <code>no such table: gmes</code> in the message.", "The heading is there, but <code>Goodbye</code> is not. PHP stopped at the error.",
                 "The message on the page names line 6, where the query is sent. The mistake is in the SQL on line 5."),
        cheat=[{"code": "SQLSTATE[HY000]: ...", "say": "A database error. Read the words at the end."}]),
  quiz("A message says: SQLSTATE[HY000]: General error: 1 no such table: gamse. What do you look for?",
       ["The word gamse in your SQL", "The number 1 in your code", "The word HY000 in your code", "A missing semicolon in PHP"],
       "The words at the end tell you: there is no table called gamse. The table is called games."),
  learn("Three messages to know",
        "<p><strong>no such table</strong>: SQLite cannot find the table. Check its name. If the name is right, check the file name in the DSN.</p><!--term-->"
        "<p><strong>no such column</strong>: a column name is wrong. Or it is really text, and the single quotes are missing.</p><!--term-->"
        "<p><strong>near \"...\": syntax error</strong>: SQLite got stuck at this word. The mistake is this word, or just before it.</p><!--term-->",
        ["no such table", "no such column", "near"], image=img("php2-three-errors", ALT["three"]),
        code=L("<?php", *OPEN, '$sql = "SELECT titel', '  FROM games";', ASK), error="Fatal error",
        after=ul("Try it and press Run. Which of the three messages do you get?", "Fix <code>titel</code>. Then change <code>FROM</code> to <code>FORM</code> and run it again. Now you get another message."),
        cheat=[{"code": "no such column: titel", "say": "Check the spelling of the column, or add single quotes round text."}, {"code": 'near "FORM": syntax error', "say": "Check this word and the one before it."}],
        remember=REM[5]),
  predict("which words are in the message", L("<?php", *OPEN, '$sql = "SELECT * FROM games', '  WHERE genre = Puzzle";', ASK),
          ["no such column: Puzzle", "no such table: Puzzle", "no such genre: Puzzle", "There is no error"],
          "Puzzle has no quotes, so SQLite thinks that it is a column. Text needs single quotes: 'Puzzle'.", error="Fatal error"),
  quiz("The table name games is right, but the message says: no such table: games. What is the likely mistake?",
       ["The file name in the DSN is wrong", "The table is too big", "fetch() is missing", "The SQL has no semicolon"],
       "With a wrong file name, SQLite makes an empty database. It has no tables at all."),
  fill("Fix three mistakes in this SQL.",
       L("$sql = \"SELECT [[title]]", "  [[FROM]] games", "  WHERE genre = [['Puzzle']]\";"), ["titel", "FORM", "Puzzle"],
       "The column is title, the keyword is FROM, and text needs single quotes."),
  task("Spot the bug: two mistakes in the SQL",
       "<p>This page should show the title of a sport game.</p>" + ul("Press Run and fix the first mistake.", "Press Run again and fix the second one."),
       L("<?php", *OPEN, '$sql = "SELECT * FORM games', '  WHERE genre = Sport";', ASK, "$game = $result->fetch();", 'echo $game["title"];'),
       L("<?php", *OPEN, '$sql = "SELECT * FROM games', "  WHERE genre = 'Sport'\";", ASK, "$game = $result->fetch();", 'echo $game["title"];'),
       "The keyword is FROM. Sport is text, so it needs single quotes: 'Sport'.",
       code_has(r"=\s*'Sport'", "Sport is in single quotes", "Write <code>WHERE genre = 'Sport'</code>.", flags=""), shows("Garden Club"), RUNS),
  task("Your turn: repair the page",
       "<p>Someone left this page broken. There are three mistakes, and one of them is not in the SQL. The page should show <code>Quinn</code>, the first customer.</p>"
       "<p>Fix one mistake, then run again.</p>",
       L("<?php", '$dsn = "sqlite:shops.db";', "$db = new PDO($dsn);", '$sql = "SELECT *', '  FROM customer";', ASK, "$person = $result->fetch();", 'echo $person["name"];'),
       L("<?php", *OPEN, '$sql = "SELECT *', '  FROM customers";', ASK, "$person = $result->fetch();", 'echo $person["first_name"];'),
       "The file is shop.db and the table is customers. Look in the Database tab for the name of the column.",
       code_has(r"sqlite:shop\.db", "The right file is open", "The database file is called <code>shop.db</code>."),
       code_has(r"FROM\s+customers\b", "The table is customers", "The table is called <code>customers</code>, with an s."),
       code_has(r"\$person\s*\[\s*[\"']first_name[\"']\s*\]", "The code reads the column first_name", "The column is called <code>first_name</code>."), shows("Quinn"), RUNS),
 ]})

# ---------- Lesson 6 ----------
COUNT = ['$sql = "SELECT COUNT(*) AS n', '  FROM games";']
lessons.append({"id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
 "summary": "Check what you know about objects, PDO, queries and errors. Then build a shop counter with real numbers from the database.",
 "steps": [
  learn("Section 1 review",
        "<p>Every page with a database has the same four parts:</p><ol><li><strong>Open</strong> the database with <code>new PDO</code>.</li><li><strong>Send</strong> your SQL with <code>query()</code>.</li>"
        "<li><strong>Take</strong> a row with <code>fetch()</code>.</li><li><strong>Show</strong> a value with <code>echo</code>.</li></ol>"
        "<p>The database can also count for you. <code>COUNT(*) AS n</code> gives one row with one column, called <code>n</code>. The name after <code>AS</code> is the key in PHP.</p>",
        code=L("<?php", *OPEN, *COUNT, ASK, "$row = $result->fetch();", 'echo $row["n"] . " games";'), sent="40 games",
        after=ul("Try it and press Run.", "Change <code>games</code> on line 5 to <code>orders</code>. How many orders are there?"),
        remember=REM[6]),
  quiz("Which line opens the database?",
       ["$db = new PDO($dsn);", "$db = PDO($dsn);", "$db = new DateTime($dsn);", "$db->open($dsn);"],
       "new makes an object from the class PDO. That object is the connection."),
  quiz("What is wrong with this line? $game = $db->fetch();",
       ["fetch() belongs to the result, not to the connection", "fetch() needs a DSN in its brackets", "The arrow must be a dot", "Nothing is wrong with it"],
       "The connection sends the query. The result holds the rows, so write $result->fetch()."),
  predict("what the page shows", L("<?php", *OPEN, *COUNT, "$result = $db->query($sql);", "$row = $result->fetch();", 'echo $row["n"] + 1;'),
          ["41", "40", "n1", "401"],
          "There are 40 games. The value in n is a number, so PHP can add 1 to it.", sent="41"),
  quiz("In the SQL, you write MAX(price) AS top. Which key do you use in PHP?",
       ['$row["top"]', '$row["MAX"]', '$row["price"]', '$row["AS"]'],
       "The name after AS is the name of the column, so it is the key in the row."),
  true_false("fetch() gives false when no row is left.", True,
             "Each fetch() takes the next row. When there are no more, it gives false."),
  quiz("The message says: near \"FORM\": syntax error. What do you change?",
       ["FORM to FROM in the SQL", "The name of the table", "The file name in the DSN", "The word form in the HTML"],
       "SQLite got stuck at the word FORM. The keyword is FROM."),
  fill("Complete the page. It shows how many customers there are.",
       L('$sql = "SELECT COUNT(*) AS n', '  FROM customers";', "$result = $db[[->]]query($sql);", "$row = [[$result]]->fetch();", 'echo $row["[[n]]"];'), [".", "$sql", "COUNT"],
       "Arrows call methods. The row comes from the result, and n is the name of the column with the number."),
  task("Project: Shop counter",
       "<p>The boss of Pixel Games Shop wants a page with real numbers. Build it in <code>index.php</code>. It needs:</p><ol>"
       "<li>The database <code>shop.db</code>, opened one time.</li>"
       "<li>A paragraph with the number of games and the word <code>games</code>, such as <code>40 games</code>.</li>"
       "<li>A paragraph with the number of customers and the word <code>customers</code>.</li>"
       "<li>A paragraph with the word <code>Newest:</code> and the title of the newest game. Sort by <code>release_date</code> with <code>DESC</code>, and use <code>LIMIT 1</code>.</li>"
       "<li>A comment above each query that says what it asks.</li></ol>"
       "<p>The numbers must come from the database. Do not type them. <strong>Extra challenge:</strong> show the lowest price with <code>MIN(price) AS low</code>.</p>",
       L("<h1>Pixel Games Shop</h1>", "<?php", "", "?>"),
       L("<h1>Pixel Games Shop</h1>", "<?php", *OPEN, "// How many games?", *COUNT, ASK, "$row = $result->fetch();", "$n = $row[\"n\"];", 'echo "<p>$n games</p>";',
         "// How many customers?", COUNT[0], '  FROM customers";', ASK, "$row = $result->fetch();", "$n = $row[\"n\"];", 'echo "<p>$n customers</p>";',
         "// Which game is newest?", '$sql = "SELECT * FROM games', "  ORDER BY release_date DESC", '  LIMIT 1";', ASK, "$row = $result->fetch();", '$name = $row["title"];', 'echo "<p>Newest: $name</p>";', "?>"),
       'Do one paragraph at a time: SQL, query(), fetch(), echo. Store the value in a variable first: $n = $row["n"]; Then echo "<p>$n games</p>";',
       OPENS,
       from_php("p", "40 games", "A paragraph shows the number of games", "Count the games with <code>SELECT COUNT(*) AS n FROM games</code>. Then send a paragraph with the number and the word <code>games</code>."),
       from_php("p", "25 customers", "A paragraph shows the number of customers", "Count the rows in the table <code>customers</code>. Then send a paragraph with the number and the word <code>customers</code>."),
       from_php("p", "Newest: Lava Maze", "A paragraph shows the newest game", "Use <code>ORDER BY release_date DESC</code> and <code>LIMIT 1</code>. The paragraph starts with <code>Newest:</code>"),
       code_has(r"COUNT\s*\(", "The database counts, two times", "Use <code>COUNT(*)</code> in the SQL for the games and for the customers. Do not type the numbers.", n=2),
       code_has(r"->\s*fetch(Column)?\s*\(", "The code fetches three rows", "Each of the three queries needs its own <code>fetch()</code>.", n=3),
       comment("Three PHP comments say what the queries ask", "Write a comment above each query, such as <code>// How many games?</code>", min=3), RUNS, project=True),
 ]})
set_letters(lessons, "BDACCABDABCDBCADCBAD"[:sum(1 for le in lessons for s in le["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    save("section-1.json", lessons)
