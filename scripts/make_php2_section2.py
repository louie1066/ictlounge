"""Builds content/php-course-2/section-2.json (PHP and SQL, Section 2 Rows on a Page). Run: python3 scripts/make_php2_section2.py
Cards and Remember points: claude/php-course-2-section2-proposal.md, approved by Mark 25 Dec 2026. Test: python3 scripts/test_php_course.py --2 2
From Lesson 3 on, examples have ready files: tools.php (e and money), db.php (opens the shop) and test-game.php (adds a practice game with HTML in its title)."""
from make_php2_section1 import ASK, L, OPEN, PC, RUNS, T, code_has, fill, from_php, has, img, learn, predict, quiz, save, set_letters, shows, task, true_false, ul   # noqa: F401
from make_php_section5 import in_order, lacks
from make_php_section8 import none
from make_php_section9 import E_ONLY, count

FETCH = "$game = $result->fetch();"
ALL = "$games = $result->fetchAll();"
EACH = "foreach ($games as $game) {"
THREE = ['$sql = "SELECT * FROM games', '  LIMIT 3";']
TITLE = '  $t = $game["title"];'
SAFE = '  $t = e($game["title"]);'
MONEY = L("function money($n) {", "  $n = number_format($n, 2);", '  return "$" . $n;', "}")
TOOLS = {"tools.php": E_ONLY}
TEST = {"test-game.php": L("<?php", '$sql = "INSERT INTO games', "  VALUES (41,", "  'Cats & <b>Dogs</b>',", "  'Puzzle', 'PC', 9.99, 5,", "  '2026-12-01')\";", "$db->query($sql);")}
DB = {"db.php": L("<?php", *OPEN)}
READY = {**DB, "tools.php": E_ONLY + MONEY}
LOAD = ['require "db.php";', 'require "tools.php";']
ID = ['$id = $_GET["id"] ?? 0;', "$id = (int) $id;"]
ONE = ['$sql = "SELECT * FROM games', '  WHERE game_id = $id";', ASK, FETCH]
BACK = ['<p><a href="index.php">', "All games</a></p>"]


def opens(address, label, fail, *checks):
    """Opens this address, such as game.php?id=3, and checks the page that comes back."""
    return {"type": "with", "open": address, "checks": list(checks), "label": label, "fail": fail}


ALT = {
    "all": "A result with three rows: Space Racer, Drum Planet and Frost Dash. fetchAll() takes them all and puts them in the array $games. Item 0 is Space Racer, item 1 is Drum Planet and item 2 is Frost Dash.",
    "loop": "The array $games has three rows. foreach takes them one by one. In round 1, $game is Space Racer. In round 2, $game is Drum Planet. In round 3, $game is Frost Dash. Each round sends one list item.",
    "table": "Three parts of the code for a table. Before the loop, one time: the table tag and the heading row. In the loop, once for each game: one data row. After the loop, one time: the end tag of the table.",
    "order": "The database sorts, and PHP shows. On the left, the games table has the order Space Racer, Drum Planet, Frost Dash. The words ORDER BY title sort the rows. On the right, PHP gets Drum Planet, Frost Dash, Space Racer.",
    "escape": "The same title shown in two ways. The title is Cats and b tag Dogs end b tag. Without e(), the browser reads the tags as HTML, and Dogs is bold. With e(), the browser shows every sign as text.",
    "where": "The way of a title in three steps. 1: somebody types a title. 2: the database keeps it as it is. 3: PHP uses e() just before the title goes on the page.",
    "detail": "Two pages. index.php has a list of three games. Each title is a link with its own ID. The link of Frost Dash is game.php?id=3. It opens the page game.php, which shows only Frost Dash, its price and its stock.",
    "int": "What (int) makes from the value in the address. 3 becomes 3. 14 becomes 14. abc becomes 0. 3abc becomes 3. No value becomes 0. After (int), the value is always a whole number.",
    "empty": "A query that finds no rows. With fetch(), you get false, so check for three equals signs and false. With fetchAll(), you get an empty array, so check for three equals signs and empty square brackets.",
    "plan": "The plan of the Game catalogue. index.php shows all games in a table, and each title is a link. game.php shows one game, or the words Game not found. Its link All games goes back. Both pages use the ready files db.php and tools.php.",
}

# Key word cards, as approved by Mark (25 Dec 2026)
T.update({
    "fetchAll()": {"word": "fetchAll()", "say": "Takes all the rows that are left in the result.", "eg": "$result->fetchAll()", "mark": "fetchAll()"},
    "$games": {"word": "$games", "say": "An array of rows. Each item is one game.", "eg": '$games[0]["title"]', "mark": "$games[0]"},
    "$game": {"word": "$game", "say": "One row, while the loop is working on it.", "eg": "foreach ($games as $game)", "mark": "$game)"},
    "count()": {"word": "count()", "say": "Tells you how many rows are in the array.", "eg": "count($games)", "mark": "count"},
    "Heading row": {"word": "Heading row", "say": "The first row of a table. Write it once, before the loop.", "eg": "<tr><th>Game</th></tr>", "mark": "<th>Game</th>"},
    "Data row": {"word": "Data row", "say": "One row of the table for one record. Write it inside the loop.", "eg": "<tr><td>$t</td></tr>", "mark": "<td>$t</td>"},
    "ORDER BY 2": {"word": "ORDER BY", "say": "Sorts the rows in the database, before PHP gets them.", "eg": "ORDER BY title", "mark": "ORDER BY"},
    "Escape": {"word": "Escape", "say": "Change HTML signs, so that the browser shows them as text.", "eg": "< becomes &lt;", "mark": "&lt;"},
    "e()": {"word": "e()", "say": "Our short function for htmlspecialchars.", "eg": 'e($game["title"])', "mark": "e("},
    "tools.php": {"word": "tools.php", "say": "A file that holds functions for all your pages.", "eg": 'require "tools.php";', "mark": "tools.php"},
    "Untrusted text": {"word": "Untrusted text", "say": "Text that somebody else typed. It may have HTML in it.", "eg": "<b>Dogs</b>", "mark": ["<b>", "</b>"]},
    "Detail page": {"word": "Detail page", "say": "A page that shows one record.", "eg": "game.php?id=3", "mark": "game.php"},
    "game_id": {"word": "game_id", "say": "The number that belongs to only one game.", "eg": "WHERE game_id = 3", "mark": "game_id"},
    "Link with an ID": {"word": "Link with an ID", "say": "Tells the next page which record to show.", "eg": '<a href="game.php?id=3">', "mark": "?id=3"},
    "(int)": {"word": "(int)", "say": "Turns a value into a whole number.", "eg": '(int) "3"', "mark": "(int)"},
    "Empty result": {"word": "Empty result", "say": "The query worked, but no rows match. It is not an error.", "eg": "WHERE game_id = 99", "mark": "99"},
    "=== false": {"word": "=== false", "say": "Asks if fetch() found no row.", "eg": "if ($game === false)", "mark": "=== false"},
    "=== []": {"word": "=== []", "say": "Asks if fetchAll() found no rows.", "eg": "if ($games === [])", "mark": "=== []"},
    "Not-found message": {"word": "Not-found message", "say": "Tells the visitor that there is nothing to show.", "eg": "Game not found."},
})

REM = {
    1: ["<code>fetch()</code> takes one row. <code>fetchAll()</code> takes all the rows that are left.",
        "Use the plural name for the list and the singular name for one row: <code>$games</code>, <code>$game</code>.",
        "Call <code>fetchAll()</code> once and keep the array. A second call gives an empty array."],
    2: ["<code>&lt;table&gt;</code> and the heading row go before the loop. <code>&lt;/table&gt;</code> goes after it.",
        "One record makes one <code>&lt;tr&gt;</code>. One value makes one <code>&lt;td&gt;</code>.",
        "Let SQL sort the rows. Let PHP show them.",
        "Use <code>number_format($price, 2)</code>, so that every price has two decimal places."],
    3: ["Text in a database was typed by somebody. Do not trust it.",
        "Use <code>e()</code> when you show the text, not when you save it.",
        "Use <code>e()</code> on every text column, even if the data looks safe today."],
    4: ["One file, <code>game.php</code>, can show all 40 games. Only the ID changes.",
        "Anyone can change the ID in the address bar.",
        "Use <code>(int)</code> before the ID goes into the SQL. Then it can only be a whole number.",
        "<code>(int)</code> is only for numbers. Section 3 shows the safe way for text."],
    5: ["With no rows, <code>fetch()</code> gives <code>false</code> and <code>fetchAll()</code> gives an empty array.",
        "Check for no rows before you read a column.",
        "Give a clear message and a link back, not an empty page.",
        "<code>COUNT(*)</code> always gives one row, even when the count is 0."],
    6: ["Many rows: <code>fetchAll()</code> and <code>foreach</code>. One row: <code>fetch()</code> and a check for <code>false</code>.",
        "Put <code>(int)</code> on the ID that comes in. Put <code>e()</code> on the text that goes out."],
}

HAS_ALL = code_has(r"->\s*fetchAll\s*\(", "The code takes all the rows with fetchAll()", "Write <code>$games = $result->fetchAll();</code> under the query.")
HAS_LOOP = code_has(r"foreach\s*\(", "A foreach loop goes through the rows", "Use <code>foreach ($games as $game) { }</code>.")
HAS_INT = r"\(\s*int\s*\)|\bintval\s*\("
HAS_E = r"\be\s*\("

lessons = []

# ---------- Lesson 1 ----------
SPORT = ['$sql = "SELECT * FROM games', "  WHERE genre = 'Sport'\";"]
lessons.append({"id": "all-the-rows", "title": "All the Rows: fetchAll and foreach",
 "summary": "Take every row of a result with fetchAll(), and show the rows one by one with a foreach loop.",
 "steps": [
  learn("Take all the rows",
        "<p>One <code>fetch()</code> takes one row. For 40 games, you would need 40 of them.</p>"
        "<p>The method <strong><code>fetchAll()</code></strong> takes all the rows with one call.</p><!--term-->"
        "<p>It gives you an array of rows. Keep it in <strong><code>$games</code></strong>. The first game has the number 0, as in every PHP array.</p><!--term-->",
        ["fetchAll()", "$games"], image=img("php2-fetch-all", ALT["all"]),
        code=L("<?php", *OPEN, *THREE, ASK, ALL, 'echo $games[0]["title"];', 'echo ", ";', 'echo $games[2]["title"];'), sent="Space Racer, Frost Dash",
        after=ul("Try it and press Run. The page shows the first and the third game.", "Line 7 takes all the rows. The query found three.", "Read <code>$games[2][\"title\"]</code> in two parts: row number 2, then the column <code>title</code>."),
        cheat=[{"code": ALL, "say": "Takes all the rows and keeps them in an array."}, {"code": '$games[0]["title"]', "say": "The title in the first row."}]),
  quiz("What does fetchAll() give you?",
       ["An array with all the rows that are left", "The first row only", "One long text with every title", "The number of rows"],
       "fetchAll() takes every row that is left in the result and puts them in one array."),
  learn("One row at a time",
        "<p>You know <code>foreach</code> from PHP Basic. It repeats a block, once for each item in an array.</p>"
        "<p>Here, each item is a row. In each round, <strong><code>$game</code></strong> holds the next game.</p><!--term-->"
        "<p>So you write the HTML for one game, and the loop makes it for all of them.</p>",
        ["$game"], image=img("php2-loop-rows", ALT["loop"]),
        code=L("<ul>", "<?php", *OPEN, *THREE, ASK, ALL, EACH, TITLE, '  echo "<li>$t</li>";', "}", "?>", "</ul>"),
        sent="<ul>\n<li>Space Racer</li><li>Drum Planet</li><li>Frost Dash</li></ul>",
        after=ul("Try it and press Run. The page has a list with three games.", "Line 9 starts the loop. Line 10 takes the title from the row, and line 11 sends one list item.",
                 "Change <code>LIMIT 3</code> to <code>LIMIT 10</code>. You do not have to change the loop."),
        cheat=[{"code": "foreach ($games as $game) { }", "say": "Repeats the block, once for each row."}]),
  predict("what the page shows", L("<?php", *OPEN, *THREE, ASK, ALL, EACH, '  echo "Hi! ";', "}"),
          ["Hi! three times", "Hi! one time", "Three titles", "Hi! 40 times"],
          "The query finds three rows, so the loop runs three times. The block does not use $game, so no title is shown.", sent="Hi! Hi! Hi! "),
  learn("How many rows?",
        "<p><strong><code>count()</code></strong> tells you how many items an array has. For an array of rows, that is the number of rows.</p><!--term-->"
        "<p>Be careful: <code>fetchAll()</code> empties the result. If you call it again, there is nothing left. So call it once, keep the array and use the array as often as you like.</p>",
        ["count()"],
        code=L("<?php", *OPEN, *SPORT, ASK, ALL, "$n = count($games);", 'echo "<p>$n sport games</p>";', EACH, TITLE, '  echo "<p>$t</p>";', "}"),
        sent="<p>5 sport games</p><p>Garden Club</p><p>Candy League</p><p>Turbo Club</p><p>Jungle League</p><p>Jungle Club</p>",
        after=ul("Try it and press Run. The page uses <code>$games</code> two times: for the number and for the list.", "Change <code>Sport</code> to <code>Racing</code>. The number and the list both change."),
        cheat=[{"code": "$n = count($games);", "say": "The number of rows in the array."}], remember=REM[1]),
  quiz("The code calls fetchAll() two times on the same result. What does the second call give?",
       ["An empty array", "The same rows again", "The last row", "A fatal error"],
       "The first call has already taken all the rows. Keep the first array and use it again."),
  fill("Complete the loop. It shows the title of every game.",
       L("$games = $result->[[fetchAll]]();", "foreach ([[$games]] as [[$game]]) {", '  echo $game["title"];', "}"), ["fetch", "$result", "count"],
       "fetchAll() gives the list, $games. In each round, $game is one row of the list."),
  task("Spot the bug: list or row?",
       "<p>This page should show three titles. Press <strong>Run</strong> and read the yellow box. Then change one line in the loop.</p>",
       L("<?php", *OPEN, *THREE, ASK, ALL, EACH, '  echo $games["title"];', '  echo "<br>";', "}"), L("<?php", *OPEN, *THREE, ASK, ALL, EACH, '  echo $game["title"];', '  echo "<br>";', "}"),
       "$games is the whole list. In the loop, one row is called $game, with no s.",
       code_has(r"\$game\s*\[\s*[\"']title[\"']\s*\]", "The loop reads the title from $game", "Write <code>$game[\"title\"]</code> in the <code>echo</code> line."),
       in_order(["Space Racer", "Drum Planet", "Frost Dash"], "The page shows the three titles", "The page must show Space Racer, Drum Planet and Frost Dash."), RUNS),
  task("Your turn: the customer list",
       "<p>The boss wants a list of all the customers. The database is open, and the list tags are ready. Write the PHP between them:</p>"
       + ul("Ask for every row of the table <code>customers</code>, and take all the rows.", "Send one <code>&lt;li&gt;</code> for each customer, with the <code>first_name</code> in it.")
       + "<p>Then, under the list, send a paragraph with the number of customers, such as <code>25 customers</code>. Let PHP count.</p>",
       L("<ul>", "<?php", *OPEN, "", "?>", "</ul>", "<?php", "", "?>"),
       L("<ul>", "<?php", *OPEN, '$sql = "SELECT *', '  FROM customers";', ASK, "$rows = $result->fetchAll();", "foreach ($rows as $row) {", '  $f = $row["first_name"];', '  echo "<li>$f</li>";', "}", "?>", "</ul>", "<?php", "$n = count($rows);", 'echo "<p>$n customers</p>";', "?>"),
       'Good names are $rows for the list and $row for one row. Under the list, write $n = count($rows);',
       HAS_ALL | {"fail": "Write <code>$rows = $result->fetchAll();</code> under the query."}, HAS_LOOP | {"fail": "Use <code>foreach ($rows as $row) { }</code>."},
       count("ul li", 25, "The list has 25 items", "Send one <code><li></code> in each round of the loop."),
       from_php("li", "Amira", "PHP sends the first names", "Read <code>$row[\"first_name\"]</code> in the loop."),
       from_php("p", "25 customers", "A paragraph shows the number of customers", "Send a paragraph with the number and the word <code>customers</code>."),
       code_has(r"\bcount\s*\(", "PHP counts the rows", "Use <code>count($rows)</code>. Do not type the number."), RUNS),
 ]})

# ---------- Lesson 2 ----------
SORT3 = ['$sql = "SELECT * FROM games', "  ORDER BY title", '  LIMIT 3";']
PUZZLE = ['$sql = "SELECT * FROM games', "  WHERE genre = 'Puzzle'", '  ORDER BY title";']
HEADS = L("<table>", "<tr><th>Game</th>", "<th>Genre</th></tr>")
ROWS = L(EACH, TITLE, '  $g = $game["genre"];', '  echo "<tr><td>$t</td>";', '  echo "<td>$g</td></tr>\\n";', "}")
lessons.append({"id": "a-table-of-games", "title": "A Table of Games",
 "summary": "Put the rows of a query in an HTML table, sort them in the database and show neat prices.",
 "steps": [
  learn("Before, in and after the loop",
        "<p>A database table has rows and columns. An HTML table does too, so they fit together well.</p>"
        "<p>The <strong>heading row</strong> says what is in each column. You need it only once, so write it before the loop.</p><!--term-->"
        "<p>Each game needs its own <strong>data row</strong>. So it goes inside the loop.</p><!--term-->",
        ["Heading row", "Data row"], image=img("php2-table-parts", ALT["table"]),
        code=L(*HEADS, "<?php", *OPEN, *THREE, ASK, ALL, *ROWS, "?>", "</table>"),
        sent="<table>\n<tr><th>Game</th>\n<th>Genre</th></tr>\n<tr><td>Space Racer</td><td>Racing</td></tr>\n<tr><td>Drum Planet</td><td>Music</td></tr>\n<tr><td>Frost Dash</td><td>Racing</td></tr>\n</table>",
        after=ul("Try it and press Run. Then open <strong>HTML sent</strong>. There is one <code>&lt;tr&gt;</code> for the heading, and one for each game.",
                 "<code>\\n</code> starts a new line in the HTML, so it is easier to read.", "Delete the words <code>LIMIT 3</code>, but keep the quote mark and the semicolon. Now you see all 40 games."),
        cheat=[{"code": 'echo "<tr><td>$t</td></tr>";', "say": "Sends one row of an HTML table."}]),
  quiz("By mistake, the heading row is inside the loop. What does the page show for 3 games?",
       ["The heading row three times", "No heading row", "The heading row one time, at the end", "Only the heading row"],
       "Everything inside the loop is repeated, once for each game."),
  learn("Let the database sort",
        "<p>Visitors find a game faster when the list is sorted. <strong><code>ORDER BY</code></strong> does this in the SQL.</p><!--term-->"
        "<p>PHP gets the rows in the right order, and the loop stays the same.</p>",
        ["ORDER BY 2"], image=img("php2-order-by", ALT["order"]),
        code=L("<?php", *OPEN, *SORT3, ASK, ALL, EACH, TITLE, '  echo "<p>$t</p>";', "}"), sent="<p>Bubble Dash</p><p>Bubble Tactics</p><p>Bubble Tower</p>",
        after=ul("Try it and press Run. These are the first three titles from A to Z.", "Change <code>ORDER BY title</code> to <code>ORDER BY title DESC</code>. Now the list starts at the end of the alphabet."),
        cheat=[{"code": "ORDER BY title", "say": "SQL. Sorts the rows by title, from A to Z."}]),
  true_false("If you want another order, you must change the foreach loop.", False,
             "Change ORDER BY in the SQL. The loop shows the rows in the order in which they come."),
  learn("Neat prices",
        "<p>A price needs two decimal places. But PHP does not show a zero at the end of a number. It writes 199.9, not 199.90.</p>"
        "<p>You know the answer from PHP Basic: <code>number_format($p, 2)</code>. Do the sums first, and use it last.</p>",
        code=L("<?php", *OPEN, *THREE, ASK, ALL, EACH, '  $p = $game["price"] * 10;', "  $n = number_format($p, 2);", '  echo "<p>$p or $n</p>";', "}"),
        sent="<p>199.9 or 199.90</p><p>299.9 or 299.90</p><p>129.9 or 129.90</p>",
        after=ul("Try it and press Run. The page shows the price of 10 copies in two ways. Which one looks better?", "Line 9 does the sum. Line 10 gives the number two decimal places."),
        cheat=[{"code": "number_format($price, 2)", "say": "Shows a number with two decimal places."}], remember=REM[2]),
  quiz("A table shows the title, the genre and the price of 12 games. How many <td> tags does the loop send?",
       ["36", "12", "3", "15"],
       "Each game has three values, so each row has three cells: 12 times 3 is 36."),
  fill("Put the tags in the right place.",
       L("<table>", "[[<tr>]]<th>Game</th></tr>", "<?php", "foreach ($games as $game) {", '  $t = $game["title"];', '  echo "<tr>[[<td>]]$t</td>";', '  echo "</tr>";', "}", "?>", "[[</table>]]"), ["<th>", "</tr>", "<ul>"],
       "The heading row and </table> are outside the loop. A data cell is a <td>.") | {"test_files": {}, "error": ["Warning", "Warning"]},
  task("Spot the bug: too many headings",
       "<p>The heading should be there only once. Press <strong>Run</strong> and look at the page. Then move one line.</p>",
       L("<table>", "<?php", *OPEN, *THREE, ASK, ALL, '$h = "<th>Game</th>";', EACH, '  echo "<tr>$h</tr>";', TITLE, '  echo "<tr><td>$t</td>";', '  echo "</tr>";', "}", "?>", "</table>"),
       L("<table>", "<?php", *OPEN, *THREE, ASK, ALL, '$h = "<th>Game</th>";', 'echo "<tr>$h</tr>";', EACH, TITLE, '  echo "<tr><td>$t</td>";', '  echo "</tr>";', "}", "?>", "</table>"),
       'Cut the line echo "<tr>$h</tr>"; and put it above the line with foreach.',
       count("th", 1, "The heading is there one time", "Move the line <code>echo \"<tr>$h</tr>\";</code> above <code>foreach</code>."),
       count("td", 3, "The table still has three games", "Keep the line with <code><td></code> inside the loop."),
       in_order(["Game", "Space Racer"], "The heading comes first", "The heading row must be above the loop, not under it."), RUNS),
  task("Your turn: puzzle prices",
       "<p>Make a table of all the <strong>puzzle</strong> games:</p>"
       + ul("Two columns, with the headings <code>Game</code> and <code>Price</code>.", "Only games with the genre <code>Puzzle</code>, sorted by title.", "Prices with a dollar sign and two decimal places, such as <code>$7.99</code>."),
       L("<table>", "", "<?php", *OPEN, "", "?>", "</table>"),
       L("<table>", "<tr><th>Game</th>", "<th>Price</th></tr>", "<?php", *OPEN, *PUZZLE, ASK, ALL, EACH, TITLE, '  $p = $game["price"];', "  $p = number_format($p, 2);", '  echo "<tr><td>$t</td>";', "  echo \"<td>$\" . $p;", '  echo "</td></tr>\\n";', "}", "?>", "</table>"),
       "In the SQL, WHERE genre = 'Puzzle' comes before ORDER BY title. For the dollar sign, join two texts: echo \"<td>$\" . $p;",
       has("th", "Game", "One heading says Game", "Write <code><th>Game</th></code> before the loop."), has("th", "Price", "One heading says Price", "Write <code><th>Price</th></code> before the loop."),
       count("table tr", 7, "The table has a heading row and six games", "Use <code>WHERE genre = 'Puzzle'</code>. Send one <code><tr></code> for each game."),
       in_order(["Bubble Tower", "Crystal Bakery", "Frost Bakery", "Lava Maze", "Ocean Maze", "Rocket Maze"], "The titles go from A to Z", "Add <code>ORDER BY title</code> at the end of the SQL."),
       from_php("td", "$7.99", "A cell shows the price $7.99", "Send a dollar sign and then the price in a <code><td></code>."),
       code_has(r"number_format\s*\(|printf\s*\(", "The prices get two decimal places", "Use <code>number_format($p, 2)</code>."), RUNS),
 ]})

# ---------- Lesson 3 ----------
G41 = ['$sql = "SELECT * FROM games', '  WHERE game_id = 41";']
ADD = 'require "test-game.php";'
NEW3 = ['$sql = "SELECT * FROM games', "  ORDER BY release_date DESC", '  LIMIT 3";']
lessons.append({"id": "show-data-safely", "title": "Show Data Safely with e()",
 "summary": "See what happens when a title in the database has HTML in it, and make every text safe with e().",
 "steps": [
  learn("Who typed that?",
        "<p>The text in a database was typed by a person. In a real shop, that can be the staff, a customer or a stranger. It is <strong>untrusted text</strong>.</p><!--term-->"
        "<p>The shop has only clean titles. So this example uses a ready file, <code>test-game.php</code>. It adds one practice game, number 41, with HTML tags in its title.</p>",
        ["Untrusted text"], image=img("php2-escape", ALT["escape"]),
        code=L("<?php", *OPEN, ADD, *G41, ASK, FETCH, 'echo $game["title"];'), files=TEST, sent="Cats & <b>Dogs</b>",
        after=ul("Try it and press Run. The word <code>Dogs</code> is bold. The browser thought that <code>&lt;b&gt;</code> was part of your page.", "Bold text is harmless. But a stranger could also type a <code>&lt;script&gt;</code> tag. On a real site, that code would run for every visitor.",
                 "The practice game is gone after the run. You always start with a fresh copy.")),
  quiz("Why is a title with <b> in it a problem?",
       ["The browser reads it as a tag, not as text", "The database cannot keep it", "PHP stops with an error", "The title is too long for the page"],
       "The database keeps any text. The problem starts when the text is put in a page: the browser cannot know that it is not your HTML."),
  learn("Make it safe",
        "<p>To <strong>escape</strong> text means to change its HTML signs into codes. The browser shows the codes as signs, and does not use them as tags.</p><!--term-->"
        "<p>In PHP Basic, you made a short function for this: <strong><code>e()</code></strong>. It uses <code>htmlspecialchars</code>.</p><!--term-->"
        "<p>Every page needs it, so it is in the file <strong><code>tools.php</code></strong>. One line, <code>require \"tools.php\";</code>, gives a page all its functions.</p><!--term-->",
        ["Escape", "e()", "tools.php"],
        code=L("<?php", 'require "tools.php";', *OPEN, ADD, *G41, ASK, FETCH, 'echo e($game["title"]);'), files={**TOOLS, **TEST}, sent="Cats &amp; &lt;b&gt;Dogs&lt;/b&gt;",
        after=ul("Try it and press Run. Now the page shows the title just as it was typed, with all its signs.", "Open <strong>HTML sent</strong> and find the code <code>&amp;lt;</code>. It stands for the sign &lt;.", "Open the file <code>tools.php</code> above the code to see the function."),
        cheat=[{"code": 'require "tools.php";', "say": "Loads your functions, such as e()."}, {"code": 'e($game["title"])', "say": "The title, safe to show on a page."}]),
  predict("what the visitor sees on the page", L("<?php", 'require "tools.php";', '$t = "<h1>Sale</h1>";', "echo e($t);"),
          ["The text <h1>Sale</h1>, with its tags", "A big heading: Sale", "The word Sale, with no tags", "An empty page"],
          "e() does not delete the tags. It changes their signs, so the browser shows them as text.", files=TOOLS, sent="&lt;h1&gt;Sale&lt;/h1&gt;"),
  learn("Where does e() go?",
        "<p>Use <code>e()</code> at the last moment: when the text goes on the page.</p>"
        "<p>Do not use it when you save. Then the database would hold <code>&amp;lt;</code> in place of &lt;, and a search would not find the title.</p>"
        "<p>In a loop, make the value safe when you take it from the row. Then you cannot forget it later.</p>",
        image=img("php2-where-e", ALT["where"]),
        code=L("<?php", 'require "tools.php";', *OPEN, ADD, *NEW3, ASK, ALL, EACH, SAFE, '  echo "<p>$t</p>";', "}"), files={**TOOLS, **TEST},
        sent="<p>Cats &amp; &lt;b&gt;Dogs&lt;/b&gt;</p><p>Lava Maze</p><p>Shadow Dash</p>",
        after=ul("Try it and press Run. The three newest games are all shown as text.", "<code>e()</code> does not change <code>Lava Maze</code>, because it has no HTML signs."),
        cheat=[{"code": '$t = e($game["title"]);', "say": "Makes the title safe as soon as it leaves the row."}], remember=REM[3]),
  true_false("All 40 titles in the shop look clean, so you do not need e().", False,
             "Tomorrow, somebody can add a new game with any title. Use e() on every text column, every time."),
  quiz("When do you use e()?",
       ["When the text goes on the page", "When the text is saved in the database", "Before the SQL is sent", "Only after somebody attacks the site"],
       "Keep the text in the database just as it was typed. Make it safe when you show it."),
  fill("Make the title safe before it is shown.",
       L("<?php", "[[require]] \"tools.php\";", '$t = "Cats & Dogs";', "$t = [[e]]($t);", 'echo "<p>[[$t]]</p>";'), ["echo", "h", "tools"],
       "require loads the function. e() gives back the safe text, and the page shows it.") | {"test_files": TOOLS},
  task("Spot the bug: PHP does not know e()",
       "<p>The code uses <code>e()</code>, but the page stops with an error. Press <strong>Run</strong> and read the yellow box. Add the missing line at the top.</p>",
       L("<?php", *OPEN, ADD, *G41, ASK, FETCH, 'echo e($game["title"]);'), L("<?php", 'require "tools.php";', *OPEN, ADD, *G41, ASK, FETCH, 'echo e($game["title"]);'),
       'The function is in the file tools.php. Load it with require "tools.php";',
       code_has(r"(require|include)(_once)?\s*\(?\s*[\"'](\./)?tools\.php[\"']", "The page loads tools.php", "Write <code>require \"tools.php\";</code> under <code><?php</code>."),
       shows("Cats & <b>Dogs</b>", "The title is shown with all its signs"), RUNS, files={**TOOLS, **TEST}),
  task("Your turn: a safe table",
       "<p>This page shows the three newest games, but it trusts every text. Make it safe:</p>"
       + ul("Load <code>tools.php</code>.", "Use <code>e()</code> for the title <strong>and</strong> for the genre."),
       L("<table>", "<?php", *OPEN, ADD, *NEW3, ASK, ALL, *ROWS, "?>", "</table>"),
       L("<table>", "<?php", 'require "tools.php";', *OPEN, ADD, *NEW3, ASK, ALL, EACH, SAFE, '  $g = e($game["genre"]);', *ROWS[3:], "?>", "</table>"),
       'Put e( and ) round $game["title"], and do the same for the genre.',
       from_php("td", "Cats & <b>Dogs</b>", "The first title is shown as text", "Write <code>$t = e($game[\"title\"]);</code>"),
       none("td b") | {"label": "No word in the table is bold", "fail": "The tags in the title still work as HTML. Use <code>e()</code> for the title."},
       count("tr", 3, "The table still has three games", "Keep the loop as it is. Change only the two lines that read the row."),
       code_has(HAS_E, "Both texts go through e()", "Use <code>e()</code> two times: for the title and for the genre.", n=2), RUNS, files={**TOOLS, **TEST}),
 ]})

# ---------- Lesson 4 ----------
DETAIL = L("<?php", *LOAD, *ID, *ONE)
GAMEPAGE = L(*DETAIL, '$t = e($game["title"]);', '$p = money($game["price"]);', "?>", "<h1><?= $t ?></h1>", "<p>Price: <?= $p ?></p>", *BACK)
LINKS = L("<h1>Games</h1>", "<?php", *LOAD, *THREE, ASK, ALL, EACH, '  $id = $game["game_id"];', '  $a = "game.php?id=$id";', SAFE, "  echo \"<p><a href='$a'>\";", '  echo "$t</a></p>";', "}")
SITE = {**READY, "game.php": GAMEPAGE}
PERSON = L("<?php", *LOAD, *ID, '$sql = "SELECT *', "  FROM customers", '  WHERE customer_id = $id";', ASK, "$row = $result->fetch();")


def by_id(n, *checks, label, fail):
    return {"type": "with", "get": {"id": n}, "checks": list(checks), "label": label, "fail": fail}


lessons.append({"id": "one-game-one-page", "title": "One Game on Its Own Page",
 "summary": "Build one page that can show any game. The ID in the address says which one.",
 "steps": [
  learn("Forty games, one file",
        "<p>A visitor presses a title and wants to see more about that game. A page that shows one record is a <strong>detail page</strong>.</p><!--term-->"
        "<p>Do you need 40 files? No. One file, <code>game.php</code>, can show every game. It only needs to know which one.</p>"
        "<p>A <strong>link with an ID</strong> tells it. The ID is in the query string, after the question mark.</p><!--term-->",
        ["Detail page", "Link with an ID"], image=img("php2-detail-page", ALT["detail"]),
        code=L("<h1>Games</h1>", '<p><a href="game.php?id=3">', "Frost Dash</a></p>", '<p><a href="game.php?id=14">', "Lava Maze</a></p>"), files=SITE, address="index.php",
        visits=[{"file": "game.php", "get": {"id": "3"}, "sent": '<h1>Frost Dash</h1>\n<p>Price: $12.99</p>\n<p><a href="index.php">\nAll games</a></p>'}],
        after=ul("Try it and press Run. Then press a link in the page.", "Look at the address bar. The file is the same for both games, but the ID is not.", "The page <code>game.php</code> is ready. You learn how it works in the next step."),
        cheat=[{"code": '<a href="game.php?id=3">', "say": "A link that opens game.php and sends the ID 3."}]),
  quiz("In the address game.php?id=14, what does 14 tell PHP?",
       ["Which game to show", "How many games to show", "How many copies are left", "Which file to open"],
       "14 is the ID of one game. The file is game.php, for every game."),
  learn("Read the ID",
        "<p>The value is in <code>$_GET[\"id\"]</code>. Each game has its own number in the column <strong><code>game_id</code></strong>. So <code>WHERE game_id = $id</code> finds one row.</p><!--term-->"
        "<p>But anyone can change the address. So first use <strong><code>(int)</code></strong>. It turns the value into a whole number, whatever the visitor typed.</p><!--term-->"
        "<p>Both pages of the site open the same database. So the two lines that open it are now in a ready file, <code>db.php</code>.</p>",
        ["game_id", "(int)"], image=img("php2-int", ALT["int"]),
        code=L(*DETAIL, 'echo e($game["title"]);'), files=READY, address="index.php?id=3", sent="Frost Dash",
        after=ul("Try it and press Run. This example has its code in <code>index.php</code>, so the address is <code>index.php?id=3</code>.", "Change 3 to 14 in the address and press <strong>Go</strong>.",
                 "Try <code>id=3abc</code>. <code>(int)</code> reads the number at the start, so you see game 3 again.", "Line 4 gives <code>0</code> if there is no ID. No game has the number 0."),
        cheat=[{"code": "$id = (int) $id;", "say": "Turns the ID into a whole number."}, {"code": 'require "db.php";', "say": "Runs the lines that open the database."}]),
  predict("what the page shows", L("<?php", '$id = "7 games";', "$id = (int) $id;", "echo $id + 1;"),
          ["8", "7 games1", "71", "7 games + 1"],
          "(int) reads the 7 at the start and leaves out the rest. Then 7 + 1 is 8.", sent="8"),
  learn("Make the links in a loop",
        "<p>Do not type 40 links. The loop has the row, and the row has the ID.</p>"
        "<p>Build the address first, and keep it in a variable. Then put it in the link.</p>",
        code=LINKS, files=SITE, address="index.php",
        sent="<h1>Games</h1>\n<p><a href='game.php?id=1'>Space Racer</a></p><p><a href='game.php?id=2'>Drum Planet</a></p><p><a href='game.php?id=3'>Frost Dash</a></p>",
        after=ul("Try it and press Run. Press each link, and use <code>All games</code> to come back.", "Line 10 reads the ID, and line 11 builds the address.", "The link has single quotes, because the text already has double quotes round it."),
        cheat=[{"code": '$a = "game.php?id=$id";', "say": "Builds the address of the page for one game."}], remember=REM[4]),
  quiz("Why do you use (int) on the ID?",
       ["A visitor can type anything in the address", "The database has only text", "It makes the page faster", "It checks that the game exists"],
       "The address bar belongs to the visitor. After (int), the value can only be a whole number. It can still be the number of a game that does not exist."),
  true_false("If the shop gets ten new games, you must make ten new files.", False,
             "game.php works for every ID. The new games get their pages with no new code."),
  fill("Complete the detail page.",
       L("<?php", 'require "db.php";', '$id = [[$_GET]]["id"] ?? 3;', "$id = ([[int]]) $id;", '$sql = "SELECT * FROM games', '  WHERE [[game_id]] = $id";', "$result = $db->query($sql);", "$game = $result->[[fetch]]();", 'echo $game["title"];'), ["$_POST", "string", "title"],
       "The ID comes from the address, so it is in $_GET. (int) makes it a whole number, and fetch() takes the one row.") | {"test_files": READY},
  task("Spot the bug: always the same game",
       "<p>Press <strong>Run</strong> and press the three links. Each one opens the same game. Fix the line that builds the address.</p>",
       [w if "game.php?id=" not in w else '  $a = "game.php?id=3";' for w in LINKS], LINKS,
       "The address must have the ID of this row. It is in $id.",
       has("a[href='game.php?id=1']", "Space Racer", "The link Space Racer has the ID 1", "Write <code>$a = \"game.php?id=$id\";</code>"),
       has("a[href='game.php?id=2']", "Drum Planet", "The link Drum Planet has the ID 2", "Write <code>$a = \"game.php?id=$id\";</code>"),
       has("a[href='game.php?id=3']", "Frost Dash", "The link Frost Dash has the ID 3", "Use the variable <code>$id</code>, not the number 3."), RUNS, files=SITE, address="index.php"),
  task("Your turn: a page for each customer",
       "<p>Build a detail page for the staff. The address <code>index.php?id=4</code> must show customer number 4. The first lines are ready.</p>"
       + ul("Read the ID from the address, and turn it into a whole number.", "Take the row from the table <code>customers</code> where <code>customer_id</code> is this number.", "Show the <code>first_name</code> in an <code>h1</code>.", "Show the date in a paragraph, such as <code>Joined: 2021-05-23</code>. The column is <code>joined</code>.", "Use <code>e()</code> for both values.")
       + "<p>Test your page with other numbers in the address bar.</p>",
       L("<?php", *LOAD), L(*PERSON, '$f = e($row["first_name"]);', '$j = e($row["joined"]);', 'echo "<h1>$f</h1>";', 'echo "<p>Joined: $j</p>";'),
       'Start with $id = $_GET["id"] ?? 0; and $id = (int) $id; Then write the SQL with WHERE customer_id = $id',
       code_has(HAS_INT, "The ID becomes a whole number", "Write <code>$id = (int) $id;</code> before the SQL."),
       by_id("4", from_php("h1", "Amira", "", ""), shows("Joined: 2021-05-23"), RUNS, label="id=4 shows Amira and her date", fail="Show <code>first_name</code> in an <code>h1</code>, and <code>Joined:</code> with the date in a paragraph."),
       by_id("12", from_php("h1", "Iris", "", ""), shows("Joined: 2022-03-06"), RUNS, label="id=12 shows Iris and her date", fail="Use <code>$id</code> in the SQL, not a number that you typed."),
       code_has(HAS_E, "Both texts go through e()", "Use <code>e()</code> two times: for the name and for the date.", n=2), RUNS, files=READY, address="index.php?id=4"),
 ]})

# ---------- Lesson 5 ----------
CHESS = ['$sql = "SELECT * FROM games', "  WHERE genre = 'Chess'\";"]
CHECKED = L(*DETAIL, "if ($game === false) {", '  echo "Game not found.";', "} else {", '  echo e($game["title"]);', "}")
GENRE = L("<?php", *LOAD, *CHESS, ASK, ALL, "if ($games === []) {", '  echo "<p>No games.</p>";', "}", EACH, SAFE, '  echo "<p>$t</p>";', "}")
lessons.append({"id": "no-rows-found", "title": "No Rows Found",
 "summary": "Find out when a query gives no rows, and show a clear message in place of a warning or an empty page.",
 "steps": [
  learn("There is no game 99",
        "<p>The shop has 40 games. What happens if a visitor asks for number 99?</p>"
        "<p>The SQL is right, and the database looks for the game. It finds nothing. This is an <strong>empty result</strong>, not a database error.</p><!--term-->"
        "<p>But now <code>fetch()</code> gives <code>false</code>. There is no row, so your code cannot read a title from it.</p>",
        ["Empty result"], image=img("php2-empty-result", ALT["empty"]),
        code=L(*DETAIL, 'echo $game["title"];'), files=READY, address="index.php?id=99", error="Warning",
        after=ul("Try it and press Run. PHP shows a warning, because <code>$game</code> is <code>false</code> and not a row.", "Change 99 to 9 in the address and press Go. The same code works.", "Visitors must never see such a warning. Next, you learn to check first.")),
  quiz("A query asks for game 99. It does not exist. What does the database do?",
       ["It gives a result with no rows", "It stops with a PDOException", "It gives the last game", "It makes a new game with the number 99"],
       "The query is right, so there is no database error. The result just has no rows."),
  learn("Check for false",
        "<p>Ask this question before you read the row: is <code>$game</code> the same as <code>false</code>? In PHP, you write <strong><code>=== false</code></strong>.</p><!--term-->"
        "<p>If it is, show a <strong>not-found message</strong>. If not, show the game.</p><!--term-->",
        ["=== false", "Not-found message"],
        code=CHECKED, files=READY, address="index.php?id=99", sent="Game not found.", visits=[{"get": {"id": "9"}, "sent": "Garden Rescue"}, {"get": {}, "sent": "Game not found."}],
        after=ul("Try it and press Run. Now the visitor gets a clear answer.", "Test <code>id=9</code>, <code>id=0</code> and <code>id=abc</code> in the address. Then delete the question mark and everything after it."),
        cheat=[{"code": "if ($game === false) { }", "say": "Runs the block if fetch() found no row."}]),
  predict("what the page shows", L("<?php", 'require "db.php";', '$sql = "SELECT * FROM games', '  WHERE price < 1";', ASK, FETCH, "if ($game === false) {", '  echo "Nothing";', "} else {", '  echo "Found";', "}"),
          ["Nothing", "Found", "A warning", "false"],
          "The cheapest game costs 4.99, so no row has a price below 1. fetch() gives false, and the first block runs.", files=READY, sent="Nothing"),
  learn("Check a list",
        "<p>A list can be empty too. With no rows, <code>fetchAll()</code> gives an empty array. The loop then runs zero times. There is no warning, but the visitor sees an empty page.</p>"
        "<p>So compare the array with an empty one: <strong><code>=== []</code></strong>.</p><!--term-->",
        ["=== []"], code=GENRE, files=READY, sent="<p>No games.</p>",
        after=ul("Try it and press Run. The shop has no chess games.", "Change <code>Chess</code> to <code>Music</code>. The message is gone, and the loop shows a game."),
        cheat=[{"code": "if ($games === []) { }", "say": "Runs the block if fetchAll() found no rows."}]),
  learn("COUNT is different",
        "<p>There is one surprise. A query with <code>COUNT(*)</code> always gives one row. If nothing matches, the number in that row is 0.</p>"
        "<p>So do not check for <code>false</code> here. Read the number.</p>",
        code=L("<?php", 'require "db.php";', '$sql = "SELECT COUNT(*) AS n', "  FROM games", "  WHERE genre = 'Chess'\";", ASK, "$row = $result->fetch();", 'echo $row["n"] . " games";'), files=READY, sent="0 games",
        after=ul("Try it and press Run. The page shows <code>0 games</code>, with no warning."), remember=REM[5]),
  quiz("You use fetchAll(), and the query finds nothing. Which check is right?",
       ["if ($games === [])", "if ($games === false)", 'if ($games === "")', "if ($games === 0)"],
       "fetchAll() always gives an array. With no rows, the array is empty. Only fetch() gives false."),
  fill("Complete the check for one game.",
       L("$game = $result->fetch();", "if ($game [[===]] [[false]]) {", '  echo "Game not found.";', "} [[else]] {", '  echo $game["title"];', "}"), ["=", "[]", "foreach"],
       "Three equals signs compare. One equals sign would store a new value in $game."),
  task("Spot the bug: an empty page",
       "<p>The shop has no chess games, so the page should say <code>No games.</code> But it stays empty. Press <strong>Run</strong>, and then fix the check.</p>",
       [w.replace("=== []", "=== false") for w in GENRE], GENRE,
       "fetchAll() never gives false. With no rows, it gives an empty array: []",
       from_php("p", "No games.", "The page says: No games.", "Compare <code>$games</code> with an empty array: <code>=== []</code>"),
       {"type": "code_lacks", "pattern": r"\$games\s*={2,3}\s*false", "label": "The list is not compared with false", "fail": "Change <code>false</code> to <code>[]</code>."}, RUNS, files=READY),
  task("Your turn: a page that is never empty",
       "<p>This detail page works for real games, but game 99 gives a warning. Make it ready for every visitor:</p>"
       + ul("If there is no such game, show <code>Game not found.</code> in a paragraph.", "If there is one, show its title in an <code>h1</code>, as now.", "In both cases, show a link to <code>index.php</code> with the words <code>All games</code>."),
       L(*DETAIL, '$t = e($game["title"]);', 'echo "<h1>$t</h1>";', "?>"),
       L(*DETAIL, "if ($game === false) {", '  $m = "Game not found.";', '  echo "<p>$m</p>";', "} else {", '  $t = e($game["title"]);', '  echo "<h1>$t</h1>";', "}", "?>", *BACK),
       "Put the two lines for the title in the else block. Write the link as HTML under ?>, so it is always sent.",
       by_id("99", from_php("p", "Game not found.", "", ""), none("h1"), RUNS, label="id=99 shows: Game not found.", fail="Check <code>if ($game === false)</code> before you read the title, and send the message in a paragraph."),
       by_id("14", from_php("h1", "Lava Maze", "", ""), lacks("not found", "", ""), RUNS, label="id=14 shows Lava Maze, and no message", fail="Show the title in the <code>else</code> block."),
       *[by_id(n, has("a[href='index.php']", "All games", "", ""), label=f"id={n} has the link All games", fail="Write <code><a href=\"index.php\">All games</a></code> under <code>?></code>, outside the <code>if</code>.") for n in ("99", "14")],
       files=READY, address="index.php?id=99"),
 ]})

# ---------- Lesson 6 ----------
INDEX = L("<h1>Game catalogue</h1>", "<?php", *LOAD, '$sql = "SELECT * FROM games', '  ORDER BY title";', ASK, ALL, "$n = count($games);", 'echo "<p>$n games</p>";', "?>", "<table>", "<tr>", "  <th>Game</th>", "  <th>Genre</th>", "  <th>Price</th>", "</tr>", "<?php",
          EACH, '  $id = $game["game_id"];', '  $a = "game.php?id=$id";', SAFE, '  $g = e($game["genre"]);', '  $p = money($game["price"]);', '  echo "<tr><td>";', "  echo \"<a href='$a'>$t</a>\";", '  echo "</td><td>$g</td>";', '  echo "<td>$p</td></tr>\\n";', "}", "?>", "</table>")
GAME = L(*DETAIL, "if ($game === false) {", '  $m = "Game not found.";', '  echo "<p>$m</p>";', "} else {", '  $t = e($game["title"]);', '  $p = money($game["price"]);', '  $s = $game["stock"];', '  echo "<h1>$t</h1>";', '  echo "<p>Price: $p</p>";', '  echo "<p>In stock: $s</p>";', "}", "?>", *BACK)
lessons.append({"id": "section-2-quiz-and-project", "title": "Section 2 Quiz and Project",
 "summary": "Check what you know about lists, tables, safe text and detail pages. Then build a catalogue for all 40 games, with a page for each game.",
 "steps": [
  learn("Section 2 review",
        "<p>Most sites with a database have two kinds of page:</p>"
        + ul("A <strong>list page</strong> shows many rows. It uses <code>fetchAll()</code> and a loop.", "A <strong>detail page</strong> shows one row. It reads an ID from the address and uses <code>fetch()</code>.")
        + "<p>Links join the two pages. In the project, you build both.</p>",
        image=img("php2-catalogue-plan", ALT["plan"]), remember=REM[6]),
  quiz("Which line gives you a list of all the games?",
       ["$games = $result->fetchAll();", "$games = $result->fetch();", "$games = $db->fetchAll();", "$games = count($result);"],
       "fetchAll() belongs to the result, and it gives an array with all the rows."),
  quiz("Where does </table> go?",
       ["After the loop", "Inside the loop, at the end", "Before the loop", "Inside the last <tr>"],
       "The table ends one time, when all the rows are there."),
  predict("what the page shows", L("<?php", 'require "db.php";', '$sql = "SELECT * FROM games', "  ORDER BY stock DESC", '  LIMIT 1";', ASK, ALL, "echo count($games);"),
          ["1", "40", "3", "Tiny Dash"],
          "The game with the most copies has 40, but the code does not show it. It counts the rows, and LIMIT 1 leaves only one.", files=DB, sent="1"),
  quiz("What does e() do with the text <b>Dogs</b>?",
       ["It changes the signs, so the page shows the tags as text", "It deletes the tags", "It makes the word bold", "It deletes the whole text"],
       "Nothing is deleted. The browser shows the text just as it was typed."),
  quiz("A visitor opens game.php?id=abc. What is in $id after (int)?",
       ["0", "abc", "false", "1"],
       "The text has no number at the start, so (int) gives 0. No game has the ID 0, so the page says that the game is not found."),
  true_false("When fetch() finds no row, PHP stops with a PDOException.", False,
             "fetch() gives false, and the page goes on. Your code must check for it."),
  quiz("Which text belongs in the link to the page of one game?",
       ["game.php?id=$id", "game.php=$id", "$id.php", "game.php?$id"],
       "First the file, then a question mark, the name id, an equals sign and the number."),
  fill("Complete the loop of the list page.",
       L("[[foreach]] ($games as $game) {", '  $id = $game["[[game_id]]"];', '  $a = "game.php[[?]]id=$id";', '  $t = [[e]]($game["title"]);', '  echo "<a href=\'$a\'>$t</a>";', "}"), ["=", "while", "title"],
       "The loop takes one game at a time. The link has its ID, and e() makes the title safe."),
  task("Project: Game catalogue",
       "<p>Build a catalogue for Pixel Games Shop. It has two pages, and you write both. The files <code>db.php</code> and <code>tools.php</code> are ready. In <code>tools.php</code>, there is <code>e()</code> for text and <code>money()</code> for prices: <code>money(4.5)</code> gives <code>$4.50</code>.</p>"
       "<p><strong>Page 1: <code>index.php</code></strong></p><ol>"
       "<li>Get all the games, sorted by title.</li>"
       "<li>Show the number in a paragraph: <code>40 games</code>.</li>"
       "<li>Show the games in a table with the headings <code>Game</code>, <code>Genre</code> and <code>Price</code>.</li>"
       "<li>Make each title a link, such as <code>game.php?id=14</code>.</li></ol>"
       "<p><strong>Page 2: <code>game.php</code></strong> (press its name above the code to open it)</p><ol>"
       "<li>Read the ID, and turn it into a whole number.</li>"
       "<li>Show the title in an <code>h1</code>. Under it, show two paragraphs, such as <code>Price: $24.99</code> and <code>In stock: 27</code>.</li>"
       "<li>If there is no such game, show <code>Game not found.</code></li>"
       "<li>Always show a link to <code>index.php</code> with the words <code>All games</code>.</li></ol>"
       "<p>Finish page 1 first and run it. Then write page 2, and test it with the links. <strong>Extra challenge:</strong> show <code>Sold out</code> if the stock is 0. No game is sold out now, so test your code with a number that you type.</p>",
       L("<h1>Game catalogue</h1>", "<?php", *LOAD, "", "?>"), INDEX,
       'Page 1 is Lesson 2 with the links from Lesson 4. Page 2 is the last task of Lesson 5 with two more paragraphs. For a price, write $p = money($game["price"]);',
       RUNS, from_php("p", "40 games", "index.php shows: 40 games", "Use <code>count($games)</code>, and send the number and the word <code>games</code> in a paragraph."),
       *[has("th", w, f"A heading says {w}", f"Write <code><th>{w}</th></code> before the loop.") for w in ("Game", "Genre", "Price")],
       count("table tr", 41, "The table has a heading row and 40 games", "Send one <code><tr></code> for each game. The heading row is outside the loop."),
       in_order(["Bubble Dash", "Bubble Tactics", "Lava Maze", "Tiny Quest", "Turbo Club"], "The titles go from A to Z", "Add <code>ORDER BY title</code> to the SQL."),
       from_php("td", "$14.99", "The prices look like $14.99", "Use <code>money($game[\"price\"])</code> in a <code><td></code>."),
       count("td a[href*='game.php?id=']", 40, "Every title is a link to game.php", "Build the address in the loop: <code>$a = \"game.php?id=$id\";</code>"),
       has("a[href$='game.php?id=14']", "Lava Maze", "The link Lava Maze has the ID 14", "Take the ID from the row: <code>$game[\"game_id\"]</code>"),
       opens("game.php?id=14", "game.php?id=14 shows Lava Maze, its price and its stock", "In game.php, show the title in an <code>h1</code>, then <code>Price: $24.99</code> and <code>In stock: 27</code>.", from_php("h1", "Lava Maze", "", ""), shows("Price: $24.99"), shows("In stock: 27"), lacks("not found", "", ""), RUNS),
       opens("game.php?id=3", "game.php?id=3 shows Frost Dash", "Use the ID from the address in your SQL.", from_php("h1", "Frost Dash", "", ""), shows("Price: $12.99"), shows("In stock: 38"), RUNS),
       *[opens("game.php" + q, f"{'game.php' + q if q else 'game.php with no ID'} shows: Game not found.", why, shows("Game not found."), none("h1"), RUNS)
         for q, why in (("?id=99", "Check <code>if ($game === false)</code> before you read the row."), ("?id=abc", "Turn the ID into a whole number with <code>(int)</code>."), ("", "Use <code>$_GET[\"id\"] ?? 0</code>."))],
       opens("game.php?id=3", "game.php has the link All games", "Write <code><a href=\"index.php\">All games</a></code> under <code>?></code>.", has("a[href='index.php']", "All games", "", "")),
       opens("game.php?id=99", "The link All games is there for a missing game too", "Put the link outside the <code>if</code> and <code>else</code> blocks.", has("a[href='index.php']", "All games", "", "")),
       code_has(HAS_INT, "game.php turns the ID into a whole number", "Write <code>$id = (int) $id;</code> before the SQL.", file="game.php"),
       code_has(HAS_E, "index.php uses e() for the title and the genre", "Use <code>e()</code> two times in the loop.", n=2),
       code_has(HAS_E, "game.php uses e() for the title", "Write <code>$t = e($game[\"title\"]);</code>", file="game.php"),
       files={"game.php": L("<?php", *LOAD, "", "?>"), **READY}, solution_files={"game.php": GAME, **READY}, project=True),
 ]})
set_letters(lessons, ("CADBACDBADCBDACB" * 3)[:sum(1 for le in lessons for s in le["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    save("section-2.json", lessons)
