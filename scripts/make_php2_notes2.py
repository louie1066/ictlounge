"""Builds content/php-course-2/notes-2.json (PHP and SQL, Section 2 notes). Run: python3 scripts/make_php2_notes2.py
Key word cards, alt text and Remember points come from make_php2_section2.py. "sent", "error" and "visits" on an example are for scripts/test_php_course.py only."""
import json

from make_php2_notes1 import task, terms
from make_php2_section2 import (ADD, ALL, ALT, ASK, BACK, CHECKED, CHESS, DETAIL, EACH, FETCH, G41, GENRE, L, LOAD, NEW3, OPEN, PC, PUZZLE, READY, REM, SAFE, SPORT, TEST, THREE, TITLE, TOOLS)
from make_php_section1 import long_lines


def im(name, key):
    return {"src": f"php-course-2/{name}.svg", "alt": ALT[key]}


SHOW = L(EACH, TITLE, '  echo "<p>$t</p>";', "}")
LIST = L("<?php", *OPEN, *THREE, ASK, ALL, *SHOW)
TABLE = L("<table>", "<tr><th>Game</th>", "<th>Stock</th></tr>", "<?php", *OPEN, *THREE, ASK, ALL, EACH, TITLE, '  $s = $game["stock"];', '  echo "<tr><td>$t</td>";', '  echo "<td>$s</td></tr>\\n";', "}", "?>", "</table>")
CLEAN = L("<?php", *OPEN, ADD, *NEW3, ASK, ALL, *SHOW)


def swap(code, *pairs):
    """The code with some lines changed. A new value of None deletes the line, and a list puts in more lines."""
    out = list(code)
    for old, new in pairs:
        i = out.index(old)
        out[i:i + 1] = [] if new is None else new if isinstance(new, list) else [new]
    return out


concepts = [
 {"id": "all-the-rows", "lesson": "all-the-rows", "title": "All the rows: fetchAll and foreach",
  "intro": "<p><strong><code>fetchAll()</code></strong> takes all the rows of a result and gives you an array. Keep it in <strong><code>$games</code></strong>. A <code>foreach</code> loop takes the rows one by one. In each round, <strong><code>$game</code></strong> is the next row. <strong><code>count()</code></strong> tells you how many rows there are.</p>",
  "terms": terms("fetchAll()", "$games", "$game", "count()"),
  "steps": ["Send the query and keep the result.", "Take all the rows: <code>$games = $result-&gt;fetchAll();</code>", "Start the loop: <code>foreach ($games as $game) {</code>", "Read the values from <code>$game</code>, and send HTML for one game.", "Close the loop with <code>}</code>."],
  "images": [im("php2-fetch-all", "all"), im("php2-loop-rows", "loop")],
  "example": {"title": "a number and a list", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change <code>LIMIT 3</code> to <code>LIMIT 8</code>.</p>",
              "code": L("<?php", *OPEN, *THREE, ASK, ALL, "echo count($games);", 'echo " games";', *SHOW), "sent": "3 games<p>Space Racer</p><p>Drum Planet</p><p>Frost Dash</p>",
              "explain": ["Line 7 takes all three rows with one call.", "Line 8 counts the rows in the array.", "Lines 10 to 13 are the loop. It runs once for each row.", "The array is used two times, but <code>fetchAll()</code> is called only once."]},
  "mistakes": [
    {"wrong": "echo $games[\"title\"];", "why": "$games is the whole list. It has no title. Only a row has one.", "right": "echo $game[\"title\"];"},
    {"wrong": "$games = $result->fetch();", "why": "fetch() takes one row. A loop needs the whole list.", "right": ALL},
    {"wrong": "foreach ($result as $game) {\n(after fetchAll)", "why": "fetchAll() has emptied the result, so the loop finds nothing. Use the array.", "right": EACH}],
  "remember": REM[1],
  "practice": [
    task("Easy", "More games", "The page shows three games. Change the SQL, so that it shows the first five.", LIST, swap(LIST, ('  LIMIT 3";', '  LIMIT 5";')), "Only the number after <code>LIMIT</code> changes. The loop works for any number of rows."),
    task("Medium", "How many sport games?", "Under the list, show the number of games in a paragraph, such as <code>5 games</code>.", L("<?php", *OPEN, *SPORT, ASK, ALL, *SHOW), L("<?php", *OPEN, *SPORT, ASK, ALL, *SHOW, "$n = count($games);", 'echo "<p>$n games</p>";'),
         "The array is still there after the loop.", "<code>count($games)</code> gives 5."),
    task("Challenge", "All the copies", "Add up the stock of the three games and show the total. Start with <code>$sum = 0;</code> above the loop.", L("<?php", *OPEN, *THREE, ASK, ALL), L("<?php", *OPEN, *THREE, ASK, ALL, "$sum = 0;", EACH, '  $sum += $game["stock"];', "}", "echo $sum;"),
         "The total grows in each round: 12, then 17, then 55.", "The <code>echo</code> is after the loop, so the page shows only the last total.")]},

 {"id": "a-table-of-games", "lesson": "a-table-of-games", "title": "A table of games",
  "intro": "<p>An HTML table shows rows neatly. The <strong>heading row</strong> goes before the loop. A <strong>data row</strong> goes inside it. <strong>ORDER BY</strong> sorts the rows in the database, before PHP gets them.</p>",
  "terms": terms("Heading row", "Data row", "ORDER BY 2"),
  "steps": ["Send <code>&lt;table&gt;</code> and the heading row.", "Start the loop.", "In the loop, send one <code>&lt;tr&gt;</code> with one <code>&lt;td&gt;</code> for each value.", "Close the loop.", "Send <code>&lt;/table&gt;</code>."],
  "images": [im("php2-table-parts", "table"), im("php2-order-by", "order")],
  "example": {"title": "games and their stock", "intro": "<p>Click <strong>Try it</strong> and press Run. Then open <strong>HTML sent</strong> and count the <code>&lt;tr&gt;</code> tags.</p>",
              "code": TABLE, "sent": "<table>\n<tr><th>Game</th>\n<th>Stock</th></tr>\n<tr><td>Space Racer</td><td>12</td></tr>\n<tr><td>Drum Planet</td><td>5</td></tr>\n<tr><td>Frost Dash</td><td>38</td></tr>\n</table>",
              "explain": ["Lines 1 to 3 are HTML. They are sent once.", "The loop sends one row for each game.", "The last line closes the table, after the loop."]},
  "mistakes": [
    {"wrong": "foreach ($games as $game) {\n  echo \"<table>\";", "why": "This starts a new table for each game. Start the table before the loop.", "right": "echo \"<table>\";\nforeach ($games as $game) {"},
    {"wrong": "  ORDER BY title\n  WHERE price < 9", "why": "In SQL, WHERE comes before ORDER BY.", "right": "  WHERE price < 9\n  ORDER BY title"},
    {"wrong": "echo $price * 10;", "why": "PHP shows 199.9, not 199.90. Give the number two decimal places.", "right": "$p = $price * 10;\necho number_format($p, 2);"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "From A to Z", "Show all the games in the table, sorted by title.", TABLE, swap(TABLE, ('  LIMIT 3";', '  ORDER BY title";')), "The database sorts the rows. The first one is Bubble Dash, and the last one is Turbo Club."),
    task("Medium", "A third column", "Add a column with the heading <code>For</code>. It shows the <code>platform</code> of each game.", TABLE,
         swap(TABLE, ("<th>Stock</th></tr>", ["<th>Stock</th>", "<th>For</th></tr>"]), ('  $s = $game["stock"];', ['  $s = $game["stock"];', '  $f = $game["platform"];']), ('  echo "<td>$s</td></tr>\\n";', ['  echo "<td>$s</td>";', '  echo "<td>$f</td></tr>\\n";'])),
         "A new column needs two things: a <code>&lt;th&gt;</code> before the loop and a <code>&lt;td&gt;</code> inside it.", "<code>&lt;/tr&gt;</code> must stay at the end of the row."),
    task("Challenge", "Half price", "Show the puzzle games in a table with their price at 50% off, with two decimal places.", L("<table>", "<tr><th>Game</th>", "<th>Now</th></tr>", "<?php", *OPEN, *PUZZLE, ASK, ALL, "", "?>", "</table>"),
         L("<table>", "<tr><th>Game</th>", "<th>Now</th></tr>", "<?php", *OPEN, *PUZZLE, ASK, ALL, EACH, TITLE, '  $p = $game["price"] / 2;', "  $p = number_format($p, 2);", '  echo "<tr><td>$t</td>";', '  echo "<td>$p</td></tr>\\n";', "}", "?>", "</table>"),
         "Do the sum first, and use <code>number_format</code> last.", "Lava Maze costs 12.50 now.")]},

 {"id": "show-data-safely", "lesson": "show-data-safely", "title": "Show data safely with e()",
  "intro": "<p>The text in a database was typed by somebody, so it is <strong>untrusted text</strong>. <strong>Escape</strong> it with <strong><code>e()</code></strong> before you show it. The function is in <strong><code>tools.php</code></strong>, so every page can use it.</p>",
  "terms": terms("Untrusted text", "Escape", "e()", "tools.php"),
  "steps": ["Load the functions at the top: <code>require \"tools.php\";</code>", "Take the row from the database.", "Make each text safe: <code>$t = e($game[\"title\"]);</code>", "Put <code>$t</code> on the page."],
  "images": [im("php2-escape", "escape"), im("php2-where-e", "where")],
  "example": {"title": "a title with tags in it", "intro": "<p>Click <strong>Try it</strong> and press Run. Then delete <code>e(</code> and one <code>)</code>, and run it again. The ready file <code>test-game.php</code> adds the practice game number 41.</p>",
              "code": L("<?php", 'require "tools.php";', *OPEN, ADD, *G41, ASK, FETCH, '$t = e($game["title"]);', 'echo "<p>$t</p>";'), "files": {**TOOLS, **TEST}, "sent": "<p>Cats &amp; &lt;b&gt;Dogs&lt;/b&gt;</p>",
              "explain": ["With <code>e()</code>, the page shows <code>&lt;b&gt;</code> as text.", "Without it, the browser uses the tag and makes <code>Dogs</code> bold.", "The database keeps the title just as it was typed."]},
  "mistakes": [
    {"wrong": "echo e($game);", "why": "$game is a whole row. e() needs one text from the row.", "right": "echo e($game[\"title\"]);"},
    {"wrong": "$t = e($game[\"title\"]);\necho e($t);", "why": "Do not use e() two times. The page then shows codes such as &amp;amp;.", "right": "$t = e($game[\"title\"]);\necho $t;"},
    {"wrong": "The shop has clean titles,\nso e() is not needed", "why": "Tomorrow, somebody can add a new title. Do not wait for a problem.", "right": "Use e() on every text"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "One safe line", "Make the title safe. The function is ready in <code>tools.php</code>.", L("<?php", 'require "tools.php";', *OPEN, ADD, *G41, ASK, FETCH, 'echo $game["title"];'), L("<?php", 'require "tools.php";', *OPEN, ADD, *G41, ASK, FETCH, 'echo e($game["title"]);'), "Put <code>e(</code> before the value and <code>)</code> after it.") | {"files": {**TOOLS, **TEST}},
    task("Medium", "A safe list", "Load <code>tools.php</code>, and make every title in the loop safe.", CLEAN, swap(CLEAN, ("<?php", ["<?php", 'require "tools.php";']), (TITLE, SAFE)),
         "<code>require</code> goes at the top, before you use <code>e()</code>.", "In the loop, only one line changes.") | {"files": {**TOOLS, **TEST}},
    task("Challenge", "Customers with no city", "Two customers have no city. The value is then <code>null</code>, which means nothing, and <code>e()</code> shows a message. Use <code>?? \"unknown\"</code> before you call <code>e()</code>. Show the names and cities of all customers.",
         L("<?php", 'require "tools.php";', *OPEN, '$sql = "SELECT *', '  FROM customers";', ASK, "$rows = $result->fetchAll();"),
         L("<?php", 'require "tools.php";', *OPEN, '$sql = "SELECT *', '  FROM customers";', ASK, "$rows = $result->fetchAll();", "foreach ($rows as $row) {", '  $n = e($row["first_name"]);', '  $c = $row["city"];', '  $c = e($c ?? "unknown");', '  echo "<p>$n: $c</p>";', "}"),
         "<code>??</code> gives the second value when the first one is <code>null</code>.", "The page shows <code>Dev: unknown</code> and <code>Kai: unknown</code>.") | {"files": TOOLS}]},

 {"id": "one-game-one-page", "lesson": "one-game-one-page", "title": "One game on its own page",
  "intro": "<p>A <strong>detail page</strong> shows one record. One file, <code>game.php</code>, works for every game. A <strong>link with an ID</strong> says which one. The page finds the row with <strong><code>game_id</code></strong>. <strong><code>(int)</code></strong> makes sure that the ID is a whole number.</p>",
  "terms": terms("Detail page", "Link with an ID", "game_id", "(int)"),
  "steps": ["In the list, build the address: <code>$a = \"game.php?id=$id\";</code>", "On the detail page, read the ID: <code>$id = $_GET[\"id\"] ?? 0;</code>", "Turn it into a whole number: <code>$id = (int) $id;</code>", "Ask for one row with <code>WHERE game_id = $id</code>.", "Take the row with <code>fetch()</code> and show it."],
  "images": [im("php2-detail-page", "detail"), im("php2-int", "int")],
  "example": {"title": "the ID in the address", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change the number in the address bar and press Go.</p>",
              "code": L(*DETAIL, 'echo e($game["title"]);', 'echo ": ";', 'echo money($game["price"]);'), "files": READY, "address": "index.php?id=14", "sent": "Lava Maze: $24.99", "visits": [{"get": {"id": "3"}, "sent": "Frost Dash: $12.99"}],
              "explain": ["<code>db.php</code> opens the shop, and <code>tools.php</code> holds <code>e()</code> and <code>money()</code>.", "Lines 4 and 5 read the ID and make it a whole number.", "The SQL uses this number, so the same code works for every game."]},
  "mistakes": [
    {"wrong": "$a = 'game.php?id=$id';", "why": "In single quotes, PHP does not put in the value of $id.", "right": "$a = \"game.php?id=$id\";"},
    {"wrong": "<a href=\"game.php?3\">", "why": "The name of the value is missing. PHP finds it with $_GET[\"id\"].", "right": "<a href=\"game.php?id=3\">"},
    {"wrong": "$id = $_GET[\"id\"];\n(straight into the SQL)", "why": "Anyone can type anything in the address. First make it a whole number.", "right": "$id = $_GET[\"id\"] ?? 0;\n$id = (int) $id;"}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Add the stock", "Under the title, show how many copies there are, such as <code>Stock: 27</code>, in a paragraph.", L(*DETAIL, '$t = e($game["title"]);', 'echo "<h1>$t</h1>";'), L(*DETAIL, '$t = e($game["title"]);', 'echo "<h1>$t</h1>";', '$s = $game["stock"];', 'echo "<p>Stock: $s</p>";'),
         "All the columns are in the row. You do not need a new query.") | {"files": READY, "address": "index.php?id=14"},
    task("Medium", "Next game", "Add a link with the word <code>Next</code>. It opens the game with the next number. On the page of game 14, it goes to <code>index.php?id=15</code>.", L(*DETAIL, '$t = e($game["title"]);', 'echo "<h1>$t</h1>";'),
         L(*DETAIL, '$t = e($game["title"]);', 'echo "<h1>$t</h1>";', "$n = $id + 1;", '$a = "index.php?id=$n";', "echo \"<a href='$a'>Next</a>\";"),
         "<code>$id</code> is a whole number, so you can add 1 to it.", "Game 40 is the last one. Its link goes to a game that is not there. The next part shows what to do.") | {"files": READY, "address": "index.php?id=14"},
    task("Challenge", "The customers as links", "Show the first name of every customer as a link, such as <code>customer.php?id=4</code>. (The page <code>customer.php</code> is not there, so the links do not work yet.)", L("<?php", *LOAD, '$sql = "SELECT *', '  FROM customers";', ASK, "$rows = $result->fetchAll();"),
         L("<?php", *LOAD, '$sql = "SELECT *', '  FROM customers";', ASK, "$rows = $result->fetchAll();", "foreach ($rows as $row) {", '  $id = $row["customer_id"];', '  $a = "customer.php?id=$id";', '  $n = e($row["first_name"]);', "  echo \"<p><a href='$a'>\";", '  echo "$n</a></p>";', "}"),
         "The column with the number is <code>customer_id</code>.", "Look at HTML sent. Each link has its own ID.") | {"files": READY}]},

 {"id": "no-rows-found", "lesson": "no-rows-found", "title": "No rows found",
  "intro": "<p>A query can work and still find nothing. This is an <strong>empty result</strong>. After <code>fetch()</code>, check for <strong><code>=== false</code></strong>. After <code>fetchAll()</code>, check for <strong><code>=== []</code></strong>. Then show a <strong>not-found message</strong>.</p>",
  "terms": terms("Empty result", "=== false", "=== []", "Not-found message"),
  "steps": ["Take the row with <code>fetch()</code>.", "Ask: <code>if ($game === false)</code>", "If it is, show the message.", "In the <code>else</code> block, show the game.", "Under both, show a link back to the list."],
  "images": [im("php2-empty-result", "empty")],
  "example": {"title": "a page for every ID", "intro": "<p>Click <strong>Try it</strong> and press Run. Then try <code>id=9</code> in the address bar.</p>",
              "code": L(*CHECKED, "?>", *BACK), "files": READY, "address": "index.php?id=99", "sent": 'Game not found.<p><a href="index.php">\nAll games</a></p>', "visits": [{"get": {"id": "9"}, "sent": 'Garden Rescue<p><a href="index.php">\nAll games</a></p>'}],
              "explain": ["Game 99 does not exist, so <code>fetch()</code> gives <code>false</code>.", "The first block sends the message. The <code>else</code> block does not run.", "The link is outside both blocks, so it is always there."]},
  "mistakes": [
    {"wrong": "if ($game = false) {", "why": "One equals sign stores a value. It does not compare.", "right": "if ($game === false) {"},
    {"wrong": "$games = $result->fetchAll();\nif ($games === false) {", "why": "fetchAll() always gives an array, so this is never true.", "right": "if ($games === []) {"},
    {"wrong": "SELECT COUNT(*) ...\nif ($row === false) {", "why": "COUNT(*) always gives one row. If nothing matches, the number in it is 0.", "right": "if ($row[\"n\"] === 0) {"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "A better message", "Change the message for a missing game to <code>We do not have this game.</code>", CHECKED, swap(CHECKED, ('  echo "Game not found.";', ['  echo "We do not have ";', '  echo "this game.";'])), "Change only the text in the first block.", "You can use one <code>echo</code> or two.") | {"files": READY, "address": "index.php?id=99"},
    task("Medium", "No chess games", "The page is empty, because the shop has no chess games. Show <code>No games.</code> in this case.", L("<?php", *LOAD, *CHESS, ASK, ALL, EACH, SAFE, '  echo "<p>$t</p>";', "}"), GENRE,
         "<code>fetchAll()</code> gives an empty array, so compare with <code>[]</code>.", "The loop can stay as it is. With no rows, it runs zero times.") | {"files": READY},
    task("Challenge", "The end of the line", "This page has a link to the next game. Show the link only if there is a next game. Hint: count the games with a number above <code>$id</code>.", L(*DETAIL, 'echo e($game["title"]);', "$n = $id + 1;", '$a = "index.php?id=$n";', "echo \"<a href='$a'>Next</a>\";"),
         L(*DETAIL, 'echo e($game["title"]);', "$n = $id + 1;", '$a = "index.php?id=$n";', '$sql = "SELECT COUNT(*) AS n', "  FROM games", '  WHERE game_id > $id";', ASK, "$row = $result->fetch();", 'if ($row["n"] > 0) {', "  echo \"<a href='$a'>\";", '  echo "Next</a>";', "}"),
         "The number is 0 for game 40, so its page has no link.", "Test the page with the IDs 39 and 40.") | {"files": READY, "address": "index.php?id=40"}]},
]

notes = {"title": "Section 2 notes: Rows on a Page",
         "summary": "Step-by-step notes for Section 2: all the rows with fetchAll and foreach, HTML tables, safe text with e(), detail pages and empty results, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        long_lines(c["id"], [c["example"]["code"]] + [t[k] for t in c["practice"] for k in ("starter", "solution")] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error", "visits")}} for c in concepts]}
    (PC / "notes-2.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-2.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
