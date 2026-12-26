"""Builds content/php-course-2/notes-4.json (PHP and SQL, Section 4 notes). Run: python3 scripts/make_php2_notes4.py
Key word cards, alt text and Remember points come from make_php2_section4.py. "sent", "error" and "visits" on an example are for scripts/test_php_course.py only."""
from make_php2_notes1 import task, terms
from make_php2_notes2 import swap
from make_php2_notes3 import im as _im, save_notes   # noqa: F401
from make_php2_section4 import (ADD1, ADD2, ADD3, ALT, ASK, BACKTO, DEL, DELN, DELP, EDIT, GETID, INS, L, LISTD, LOAD, NEWID, NOGO, ONEG, PREP, READY, REM, SALE, SAVED, SHORT, SQL3, STOCKNOW, TO, UPD40, WFORM, WISHES, WISHLIST, WLOAD, run, tab)


def im(name, key):
    return {"src": f"php-course-2/{name}.svg", "alt": ALT[key]}


SENTW = "Ana"
LOGF = L("<?php", *WLOAD, '$name = $_POST["name"] ?? "";', "if ($_POST !== []) {", '  $sql = "INSERT INTO wishes', "    (name, game)", '    VALUES (:name, :game)";', "  " + PREP, *tab(run(("name", "$name"), ("game", '"Lava Maze 2"'))), '  echo "<p>Thank you!</p>";', "}", "?>", '<form method="post">', "<p><label>Name:", '<input name="name">', "</label></p>", "<button>Lava Maze 2</button>", "</form>")
UPP = L("<?php", 'require "db.php";', '$sql = "UPDATE games', "  SET price = :price", '  WHERE game_id = :id";', PREP, *run(("price", "9.99"), ("id", "1")), '$sql = "SELECT * FROM games";', "$row = $db->query($sql);", "$row = $row->fetch();", 'echo $row["title"] . " ";', 'echo $row["price"];')
SELL0 = L("<?php", *LOAD, *GETID, "if ($_POST !== []) {", '  $id = $_POST["id"] ?? "";', "", '  go("index.php?id=$id");', "}", *ONEG, '$t = e($game["title"]);', '$s = $game["stock"];', "?>", "<h1><?= $t ?>: <?= $s ?></h1>", '<form method="post">', '<input type="hidden"', ' name="id"', ' value="<?= e($id) ?>">', "<button>Sell one</button>", "</form>")
SELL = swap(SELL0, ("", tab(L('$sql = "UPDATE games', "  SET stock = stock - 1", "  WHERE game_id = :id", '  AND stock > 0";', PREP, *run(("id", "$id"))))))
CLEAR = L("<?php", *WLOAD, "if ($_POST !== []) {", "", "  " + BACKTO, "}", "?>", '<form method="post">', '<input type="hidden"', ' name="all" value="1">', "<button>Delete all</button>", "</form>")

concepts = [
 {"id": "add-a-row", "lesson": "add-a-row", "title": "Add a row from a form",
  "intro": "<p><strong><code>INSERT INTO</code></strong> adds a row. It names the table and the columns, and <strong><code>VALUES</code></strong> has one placeholder for each of them. The new row gets an <strong>automatic ID</strong>. A form that changes data uses <strong>POST</strong>.</p>",
  "terms": terms("INSERT INTO", "VALUES", "Automatic ID", "POST for changes"),
  "steps": ["Give the form <code>method=\"post\"</code>.", "Read the values from <code>$_POST</code>.", "Ask if the form was sent: <code>if ($_POST !== [])</code>", "Write the SQL with <code>INSERT INTO</code> and <code>VALUES</code>.", "Prepare it, and send the values with <code>execute()</code>."],
  "images": [im("php2-insert-a-row", "insert"), im("php2-get-or-post", "getpost")],
  "example": {"title": "save a wish", "intro": "<p>Click <strong>Try it</strong> and press Run. Send two wishes, and look at the table <code>wishes</code> in <strong>Database</strong>. The ready file <code>wishes.php</code> makes the table.</p>",
              "code": ADD1, "files": WISHES, "address": "index.php", "visits": [{"post": {"name": "Ana", "game": "Star Farm"}}],
              "explain": ["The values come from <code>$_POST</code>.", "The block after <code>if</code> runs only when the form was sent.", "The SQL does not name <code>wish_id</code>. The database fills it in."]},
  "mistakes": [
    {"wrong": "INSERT INTO wishes\n  (name, game)\n  VALUES (:name)", "why": "Two columns need two values.", "right": "INSERT INTO wishes\n  (name, game)\n  VALUES (:name, :game)"},
    {"wrong": "<form>\n(to save data)", "why": "A form with no method uses GET. Then the values are in the address, and every reload saves again.", "right": '<form method="post">'},
    {"wrong": "The query is above\nif ($_POST !== [])", "why": "Then every visit adds a row, also the first one.", "right": "Put it inside the block"}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Another message", "After a wish is saved, the page says <code>Thank you!</code> Change it to <code>Thank you, Ana!</code>, with the name that was typed. Use <code>e()</code>.", ADD1, swap(ADD1, ('  echo "<p>Thank you!</p>";', ["  $n = e($name);", '  $m = "Thank you, $n!";', '  echo "<p>$m</p>";'])), "Make the name safe first, and keep it in a new variable.", "Save the name as it was typed. <code>e()</code> is only for the page.") | {"files": WISHES, "address": "index.php"},
    task("Medium", "One button, one game", "This page has a button for one game. The visitor types only a name. Change it, so that it saves wishes for <code>Lava Maze 3</code>. Change the button too.", LOGF, swap(LOGF, ('    "game" => "Lava Maze 2",', '    "game" => "Lava Maze 3",'), ("<button>Lava Maze 2</button>", "<button>Lava Maze 3</button>")), "A value in the array does not have to come from the visitor.") | {"files": WISHES, "address": "index.php"},
    task("Challenge", "How many wishes?", "Under the form, show how many wishes are in the table, such as <code>Wishes: 2</code>. Use <code>COUNT(*)</code>.", ADD1, L(*ADD1, "<?php", '$sql = "SELECT COUNT(*) AS n', '  FROM wishes";', ASK, "$row = $result->fetch();", '$n = $row["n"];', 'echo "<p>Wishes: $n</p>";'), "The count is under the form, so it runs after the new row is saved.", "<code>COUNT(*)</code> always gives one row, so use <code>fetch()</code>.") | {"files": WISHES, "address": "index.php"}]},

 {"id": "check-then-save", "lesson": "check-then-save", "title": "Check first, then save",
  "intro": "<p>A wrong row stays in the database. So <strong>check, then save</strong>. Collect the messages in <strong><code>$errors</code></strong>. <strong><code>strlen()</code></strong> finds a text that is too short or too long. Save only if the form was sent and there are no errors.</p>",
  "terms": terms("Check, then save", "$errors", "strlen() 2"),
  "steps": ["Read the values and use <code>trim()</code>.", "Start with <code>$errors = [];</code>", "Write one <code>if</code> for each check.", "Decide: <code>$ok = $sent &amp;&amp; !$errors;</code>", "Save inside <code>if ($ok) { }</code>.", "Show the messages and the form."],
  "images": [im("php2-check-then-save", "check")],
  "example": {"title": "a form with checks", "intro": "<p>Click <strong>Try it</strong> and press Run. Send the empty form, then a form with only a name, and then a good one.</p>",
              "code": ADD2, "files": WISHES, "address": "index.php", "visits": [{"post": {"name": "Ana", "game": ""}}, {"post": {"name": "Ana", "game": "Star Farm"}}],
              "explain": ["The two checks add messages to <code>$errors</code>.", "<code>$ok</code> is true only if the form was sent and the list is empty.", "On the first visit, the messages are thrown away: <code>if (!$sent)</code>.", "The boxes keep the typed text."]},
  "mistakes": [
    {"wrong": "$ok = $sent;", "why": "This saves the row even if there are errors.", "right": "$ok = $sent && !$errors;"},
    {"wrong": "$name = e($name);\n(before you save)", "why": "Then codes such as &amp;amp; go into the database. Use e() only when you show the text.", "right": "Save the text as it was typed"},
    {"wrong": "Only required in the HTML", "why": "A visitor can take it out. PHP must check again.", "right": "Check in PHP too"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "A longer limit", "The page allows names with up to 10 characters. Change it to 20.", SHORT, swap(SHORT, ("if (strlen($name) > 10) {", "if (strlen($name) > 20) {")), "Only the number changes.", "Test it with <code>name=Maximiliano</code>.") | {"files": READY, "address": "index.php?name=Maximiliano"},
    task("Medium", "A short game name", "Add a third check to the page: if the game has more than 40 characters, show <code>Too long.</code>", ADD2, swap(ADD2, ("$sent = $_POST !== [];", ["if (strlen($game) > 40) {", '  $errors[] = "Too long.";', "}", "$sent = $_POST !== [];"])), "The new check goes under the other two.") | {"files": WISHES, "address": "index.php"},
    task("Challenge", "The same wish again", "If the same person has already wished for the same game, show <code>You have this wish.</code> and do not save it. Use a query with <code>COUNT(*)</code> above the line with <code>$sent</code>.", ADD2,
         swap(ADD2, ("$sent = $_POST !== [];", ['$sql = "SELECT COUNT(*) AS n', "  FROM wishes", "  WHERE name = :name", '  AND game = :game";', PREP, *run(("name", "$name"), ("game", "$game")), "$row = $stmt->fetch();", 'if ($row["n"] > 0) {', '  $m = "You have this wish.";', "  $errors[] = $m;", "}", "$sent = $_POST !== [];"])),
         "The query looks for a row with the same name <strong>and</strong> the same game.", "Send the same wish two times. The second time, you see the message.") | {"files": WISHES, "address": "index.php"}]},

 {"id": "redirect-after-post", "lesson": "redirect-after-post", "title": "Redirect after POST",
  "intro": "<p>After Send, the Reload button sends the form again. A <strong>redirect</strong> stops this. <strong><code>header()</code></strong> sends the browser an order. It starts with <strong><code>Location:</code></strong> and names the next page. <strong><code>exit;</code></strong> stops the page that sent it. Our function <code>go()</code> in <code>tools.php</code> does all of it.</p>",
  "terms": terms("Redirect", "header()", "Location:", "exit"),
  "steps": ["Save the row.", "Send the browser on: <code>go(\"index.php\");</code>", "The browser opens the page with GET.", "To show a message there, put a sign in the address: <code>?ok=1</code>"],
  "images": [im("php2-reload-problem", "reload"), im("php2-redirect-steps", "redirect")],
  "example": {"title": "one wish, one row", "intro": "<p>Click <strong>Try it</strong> and press Run. Send a wish. Then press <strong>↻</strong> (Reload) three times. The list still has one wish.</p>",
              "code": ADD3, "files": WISHES, "address": "index.php", "visits": [{"post": {"name": "Ana", "game": "Star Farm"}}],
              "explain": ["<code>$to</code> holds the order for the browser.", "<code>header($to);</code> sends it, and <code>exit;</code> stops the page.", "All this happens before the first HTML."]},
  "mistakes": [
    {"wrong": "<h1>Wishes</h1>\n<?php header($to);", "why": "HTML has already been sent. The order must come first.", "right": "<?php header($to);\n...\n<h1>Wishes</h1>"},
    {"wrong": "header($to);\necho \"Saved\";", "why": "The visitor never sees this text. And without exit, PHP goes on.", "right": "header($to);\nexit;"},
    {"wrong": '$to = "index.php";', "why": "The word Location: is missing, so the browser does not know what to do.", "right": TO}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Use go()", "Change the page, so that it uses our function <code>go()</code> in place of <code>header()</code> and <code>exit;</code>.", ADD3, [w for w in swap(ADD3, ("  header($to);", "  " + BACKTO), (TO, None)) if w != "  exit;"], "Three lines go away, and one new line comes in.", "The page works as before.") | {"files": WISHES, "address": "index.php"},
    task("Medium", "Stop the double wish", "This page saves the same wish again on every Reload. Repair it with <code>go()</code>.", NOGO, swap(NOGO, (TO, None) if TO in NOGO else ("if ($_POST !== []) {", "if ($_POST !== []) {"), ("}", ["  " + BACKTO, "}"])), "The new line goes at the end of the <code>if</code> block, under <code>execute()</code>.") | {"files": WISHES, "address": "index.php"},
    task("Challenge", "Thank you, Ana", "After a wish, show the number of the wish: <code>Thank you! Wish no. 1</code>. Send the number in the address, such as <code>index.php?no=1</code>. Use <code>$db-&gt;lastInsertId()</code>.", SAVED,
         swap(SAVED, ('  go("index.php?ok=1");', ["  $no = $db->lastInsertId();", '  go("index.php?no=$no");']), ('$ok = $_GET["ok"] ?? "";', '$no = $_GET["no"] ?? "";'), ('<?php if ($ok === "1") { ?>', '<?php if ($no !== "") { ?>'), ("<p>Thank you!</p>", ["<p>Thank you!", "Wish no. <?= e($no) ?></p>"])),
         "The number comes back in the address, so it is input. Use <code>e()</code>.", "Lesson 6 explains <code>lastInsertId()</code>.") | {"files": WISHES, "address": "index.php"}]},

 {"id": "change-a-row", "lesson": "change-a-row", "title": "Change a row with an edit form",
  "intro": "<p><strong><code>UPDATE</code></strong> names the table, <strong><code>SET</code></strong> gives the new values, and <strong><code>WHERE</code></strong> chooses the row. An edit form shows the old values first. A <strong>hidden field</strong> sends the ID.</p>",
  "terms": terms("UPDATE", "SET", "WHERE in a change", "Hidden field"),
  "steps": ["Open the page with an ID: <code>index.php?id=3</code>", "Read the row, and put the old values in the boxes.", "Put the ID in a hidden field.", "When the form is sent, run <code>UPDATE ... SET ... WHERE</code>.", "Send the browser on with <code>go()</code>."],
  "images": [im("php2-update-one-row", "update"), im("php2-hidden-field", "hidden")],
  "example": {"title": "change the stock", "intro": "<p>Click <strong>Try it</strong> and press Run. Change the number and press <strong>Save</strong>. Then try <code>id=14</code>.</p>",
              "code": EDIT, "files": READY, "address": "index.php?id=3", "visits": [{"get": {"id": "3"}, "post": {"id": "3", "stock": "40"}}],
              "explain": ["The block after <code>if</code> saves the new stock.", "The second query reads the row for the form.", "After a change, the page opens again and shows the new number."]},
  "mistakes": [
    {"wrong": "UPDATE games\n  SET stock = 40", "why": "Without WHERE, every game has 40 copies now.", "right": "UPDATE games\n  SET stock = 40\n  WHERE game_id = 3"},
    {"wrong": "SET stock = :s\nAND price = :p", "why": "Use a comma between two columns, not AND.", "right": "SET stock = :s,\n  price = :p"},
    {"wrong": "The form has no ID", "why": "PHP cannot know which row to change.", "right": '<input type="hidden"\n name="id" value="3">'}],
  "remember": REM[4],
  "practice": [
    task("Easy", "A special price", "Change the code, so that Space Racer costs 14.99.", UPP, swap(UPP, ('  "price" => 9.99,', '  "price" => 14.99,')), "The new value is in the array.") | {"files": READY},
    task("Medium", "Two columns", "Change the stock <strong>and</strong> the price of Frost Dash in one query. The new price is 9.99.", UPD40, swap(UPD40, ("  SET stock = :stock", ["  SET stock = :stock,", "  price = :price"]), ('  "stock" => 40,', ['  "stock" => 40,', '  "price" => 9.99,'])), "Put a comma after <code>:stock</code>.", "Look at the row in <strong>Database</strong>.") | {"files": READY},
    task("Challenge", "Sell one copy", "The button sells one copy. Write the query: the new stock is <code>stock - 1</code>. It must never go below 0, so change the row only if the stock is more than 0.", SELL0, SELL, "SQL can do the sum: <code>SET stock = stock - 1</code>.", "Add <code>AND stock &gt; 0</code> after the ID.") | {"files": READY, "address": "index.php?id=30"}]},

 {"id": "delete-a-row", "lesson": "delete-a-row", "title": "Delete a row safely",
  "intro": "<p><strong><code>DELETE</code></strong> takes rows out of a table, and there is no way back. A link must never delete, because programs open links by themselves. Show a <strong>\"Sure?\" page</strong> with a form that uses POST.</p>",
  "terms": terms("DELETE", "Sure? page"),
  "steps": ["On the list, make a link to <code>delete.php?id=3</code>.", "With GET, <code>delete.php</code> shows the question and a form.", "With POST, it runs <code>DELETE FROM ... WHERE ...</code>", "Then it sends the browser back to the list."],
  "images": [im("php2-sure-page", "delete")],
  "example": {"title": "ask first", "intro": "<p>Click <strong>Try it</strong> and press Run. This is the question page itself. Press the button, and look at <strong>Database</strong>.</p>",
              "code": [w if w != "  " + BACKTO else '  go("index.php?id=$id");' for w in DELP], "files": READY, "address": "index.php?id=3", "visits": [{"get": {"id": "3"}, "post": {"id": "3"}, "sent": "Game not found."}],
              "explain": ["With GET, the block after <code>if</code> does not run. The page only asks.", "With POST, the row is deleted, and the page opens again.", "Now the game is not there, so the page says <code>Game not found.</code>"]},
  "mistakes": [
    {"wrong": "DELETE FROM games", "why": "Without WHERE, all the games are gone.", "right": "DELETE FROM games\n  WHERE game_id = :id"},
    {"wrong": "DELETE * FROM games\n  WHERE game_id = :id", "why": "DELETE takes out whole rows. It has no star and no columns.", "right": "DELETE FROM games\n  WHERE game_id = :id"},
    {"wrong": "delete.php?id=3 deletes\nas soon as it opens", "why": "A search engine or a browser can open this link by itself.", "right": "Ask, and delete with POST"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "Links for all games", "The list shows only four games. Show all of them, sorted by title.", LISTD, swap(LISTD, ('  LIMIT 4";', '  ORDER BY title";')), "Change only the SQL. Each game gets its own Delete link.") | {"files": {**READY, "delete.php": DELP}, "address": "index.php"},
    task("Medium", "Games that are too old", "Delete all the games that came out before 2017. Then show the number of games that are left. The date is in <code>release_date</code>, such as <code>2016-01-15</code>.", L("<?php", *LOAD, ""), L("<?php", *LOAD, '$sql = "DELETE FROM games', '  WHERE release_date < :d";', PREP, *run(("d", '"2017-01-01"')), '$sql = "SELECT COUNT(*) AS n', '  FROM games";', ASK, "$row = $result->fetch();", 'echo $row["n"];'),
         "A date is a text. Send it as a value: <code>\"2017-01-01\"</code>.", "The page shows 33.") | {"files": READY},
    task("Challenge", "Clear the wishes", "The button deletes <strong>all</strong> the wishes. This is the one time when you do not need <code>WHERE</code>. Write the query. (On a real page, ask first.)", CLEAR, swap(CLEAR, ("", ['  $sql = "DELETE', '    FROM wishes";', "  $db->query($sql);"])), "There is no value, so <code>query()</code> is fine.") | {"files": WISHES, "address": "index.php"}]},

 {"id": "what-changed", "lesson": "what-changed", "title": "What changed? rowCount and lastInsertId",
  "intro": "<p><strong><code>rowCount()</code></strong> tells you how many rows a query changed. If it is 0, no row matched. <strong><code>lastInsertId()</code></strong> tells you the number of the row that you have just added.</p>",
  "terms": terms("rowCount()", "lastInsertId()"),
  "steps": ["Run the change with <code>execute()</code>.", "Ask how many rows: <code>$n = $stmt-&gt;rowCount();</code>", "After an <code>INSERT</code>, ask for the number: <code>$id = $db-&gt;lastInsertId();</code>", "Use the answer in a message or in a redirect."],
  "images": [im("php2-what-changed", "count")],
  "example": {"title": "a sale for one genre", "intro": "<p>Click <strong>Try it</strong> and press Run. Then try <code>genre=Racing</code> and <code>genre=Chess</code>.</p>",
              "code": SALE, "files": READY, "address": "index.php?genre=Sport", "sent": "<p>On sale: 5</p>",
              "explain": ["The query changes the price of every sport game.", "<code>rowCount()</code> belongs to <code>$stmt</code>.", "For <code>Chess</code>, the number is 0. That is not an error."]},
  "mistakes": [
    {"wrong": "$db->rowCount()", "why": "The prepared query knows the number, not the database.", "right": "$stmt->rowCount()"},
    {"wrong": "$stmt->lastInsertId()", "why": "The database gives the numbers to new rows.", "right": "$db->lastInsertId()"},
    {"wrong": "$n = $stmt->rowCount();\n(after SELECT)", "why": "rowCount() is for changes. After SELECT, count the array.", "right": "$n = count($games);"}],
  "remember": REM[6],
  "practice": [
    task("Easy", "A number for each wish", "Change the message to <code>Your wish has the number 1.</code>, with the right number.", NEWID, swap(NEWID, ('  echo "<p>Wish no. $id</p>";', ['  $m = "Your wish has the";', '  $m .= " number $id.";', '  echo "<p>$m</p>";'])), "Change only the text. The number is in <code>$id</code>.") | {"files": WISHES, "address": "index.php"},
    task("Medium", "Deleted or not?", "This page always says <code>Deleted.</code> Show <code>Game not found.</code> if no row was deleted.", L("<?php", *LOAD, *GETID, *DEL, 'echo "Deleted.";'), DELN, "Ask <code>rowCount()</code> after <code>execute()</code>.", "Test the page with <code>id=3</code> and with <code>id=99</code>.") | {"files": READY, "address": "index.php?id=99"},
    task("Challenge", "New stock for all", "All games with fewer than 5 copies get 10 more. Show how many games that was. The page must show <code>5 games</code>.", L("<?php", *LOAD, ""), L("<?php", *LOAD, '$sql = "UPDATE games', "  SET stock = stock + 10", '  WHERE stock < :min";', PREP, *run(("min", "5")), "$n = $stmt->rowCount();", 'echo "$n games";'),
         "SQL can do the sum: <code>stock = stock + 10</code>.", "Look at the games in <strong>Database</strong>.") | {"files": READY}]},
]

if __name__ == "__main__":
    save_notes(4, "Section 4 notes: Add, Change, Delete",
               "Step-by-step notes for Section 4: INSERT from a form, checks before you save, redirects, edit forms with UPDATE, safe DELETE pages, rowCount and lastInsertId, with diagrams, examples, common mistakes and practice tasks.", concepts)
