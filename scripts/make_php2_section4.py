"""Builds content/php-course-2/section-4.json (PHP and SQL, Section 4 Add, Change, Delete). Run: python3 scripts/make_php2_section4.py
Test: python3 scripts/test_php_course.py --2 4. Lessons 1 to 3 save wishes in a small table of their own (the ready file wishes.php makes it), Lessons 4 to 7 change the games.
The pretend browser keeps the database between Send, links and Reload, and it follows header("Location: ..."). Run starts with a fresh database."""
from make_php2_section3 import BYID, HAS_EXEC, HAS_PREP, NO_JOIN, PREP, run
from make_php2_section2 import ASK, DB, EACH, HAS_E, L, LOAD, PC, READY, RUNS, SAFE, T, code_has, fill, from_php, has, img, learn, opens, predict, quiz, save, set_letters, shows, task, true_false, ul   # noqa: F401
from make_php_section5 import in_order, lacks
from make_php_section8 import none, sends, visit
from make_php_section9 import IS_POST, count


def tab(lines, n=1):
    return ["  " * n + w for w in lines]


def in_table(name, label="", fail="", **more):
    """The database after the run: count, row, or lacks with a row."""
    return {"type": "table", "table": name, "label": label or f"The table {name} is right", "fail": fail, **more}


def goes(to, label="", fail=""):
    return {"type": "goes", "to": to, "label": label or f"The page sends the browser to {to}", "fail": fail}


STAYS = {"type": "goes", "never": True, "label": "The page does not send the browser away", "fail": ""}


def path(label, fail, *checks, do):
    """One visitor goes from page to page: see js/php-run.js."""
    return {"type": "path", "do": do, "checks": list(checks), "label": label, "fail": fail}


GO_FN = L("function go($page) {", '  header("Location: $page");', "  exit;", "}")
READY = {**READY, "tools.php": READY["tools.php"] + GO_FN}   # from Lesson 3 on, tools.php has go("index.php"): a redirect and exit in one
BACKTO = 'go("index.php");'
WISHES = {**READY, "wishes.php": L("<?php", '$sql = "CREATE TABLE IF', "  NOT EXISTS wishes (", "  wish_id INTEGER", "    PRIMARY KEY,", "  name TEXT NOT NULL,", '  game TEXT NOT NULL)";', "$db->query($sql);")}
WLOAD = [*LOAD, 'require "wishes.php";']
READ2 = ['$name = $_POST["name"] ?? "";', '$game = $_POST["game"] ?? "";']
TRIM2 = ["$name = trim($name);", "$game = trim($game);"]
INS = L('$sql = "INSERT INTO wishes', "  (name, game)", '  VALUES (:name, :game)";', PREP, *run(("name", "$name"), ("game", "$game")))
WFORM = L('<form method="post">', "<p><label>Name:", '<input name="name">', "</label></p>", "<p><label>Game:", '<input name="game">', "</label></p>", "<button>Send</button>", "</form>")
KEEPF = L('<form method="post">', "<p><label>Name:", '<input name="name"', ' value="<?= e($name) ?>">', "</label></p>", "<p><label>Game:", '<input name="game"', ' value="<?= e($game) ?>">', "</label></p>", "<button>Send</button>", "</form>")
ADD1 = L("<?php", *WLOAD, *READ2, "if ($_POST !== []) {", *tab(INS), '  echo "<p>Thank you!</p>";', "}", "?>", *WFORM)
CHECKS = L("$errors = [];", 'if ($name === "") {', '  $errors[] = "Type a name.";', "}", 'if ($game === "") {', '  $errors[] = "Type a game.";', "}")
SENT = ["$sent = $_POST !== [];", "$ok = $sent && !$errors;"]
IFSENT = L("<?php", "if (!$sent) {", "  $errors = [];", "}", "foreach ($errors as $err) {", '  echo "<p>$err</p>";', "}", "?>")
SHOWERR = L("<?php", "foreach ($errors as $err) {", '  echo "<p>$err</p>";', "}", "?>")
ADD2 = L("<?php", *WLOAD, *READ2, *TRIM2, *CHECKS, *SENT, "if ($ok) {", *tab(INS), '  echo "<p>Thank you!</p>";', "}", *IFSENT[1:-1], "?>", *KEEPF)
WISHLIST = L("<?php", '$sql = "SELECT * FROM wishes', '  ORDER BY wish_id DESC";', "$result = $db->query($sql);", "$rows = $result->fetchAll();", "foreach ($rows as $row) {", '  $n = e($row["name"]);', '  $g = e($row["game"]);', '  echo "<li>$n: $g</li>";', "}", "?>")
TO = '$to = "Location: index.php";'
ADD3 = L("<?php", *WLOAD, *READ2, TO, "if ($_POST !== []) {", *tab(INS), "  header($to);", "  exit;", "}", "?>", *WFORM, "<ul>", *WISHLIST, "</ul>")
NOGO = [w for w in ADD3 if "Location" not in w and w not in ("  exit;", "  header($to);")]
GETID = ['$id = $_GET["id"] ?? "";']
ONEG = L('$sql = "SELECT * FROM games', '  WHERE game_id = :id";', PREP, *run(("id", "$id")), "$game = $stmt->fetch();")
UPD = L('$sql = "UPDATE games', "  SET stock = :stock", '  WHERE game_id = :id";', PREP, *run(("stock", "$stock"), ("id", "$id")))
EDITF = L("<h1><?= $t ?></h1>", '<form method="post">', '<input type="hidden"', ' name="id"', ' value="<?= e($id) ?>">', "<p><label>Stock:", '<input name="stock"', ' value="<?= e($s) ?>">', "</label></p>", "<button>Save</button>", "</form>")

ALT = {
    "insert": "A form with the name Ana and the game Star Farm. An arrow goes to a table of wishes. A new row appears at the end: 1, Ana, Star Farm. The database made the number 1 itself.",
    "getpost": "GET is for looking: search, open a page, sort a list. It can be repeated with no harm. POST is for changing: add, change, delete. It must not happen by accident.",
    "check": "The way of a form. It was sent. Are there errors? Yes: show the messages and the form again, and save nothing. No: save the row.",
    "reload": "Without a redirect, the visitor presses Send and then Reload. The browser sends the form again, and the table has the same wish two times. With a redirect, Reload only opens the list again, and the table has one wish.",
    "redirect": "Three steps between browser and PHP. 1: the browser sends the form with POST. 2: PHP saves the row and answers: open index.php. 3: the browser asks for index.php with GET and shows the page.",
    "update": "The query UPDATE games SET stock = 40 WHERE game_id = 3. Before, Frost Dash has a stock of 38. After, it has 40. The rows of the other games do not change.",
    "hidden": "An edit form for Frost Dash. The visitor sees a box for the stock and a Save button. A hidden field, which the visitor does not see, holds the ID 3. Send gives PHP both values.",
    "delete": "Deleting in two steps. On the list, the link Delete only opens a question page: Delete Frost Dash? There, the button Yes sends a form with POST, and the row is deleted. The link No goes back, and nothing changes.",
    "count": "Two questions to ask after a query. rowCount(): how many rows did it change? 1 means that it worked, and 0 means that no row matched. lastInsertId(): which number did the new row get?",
    "plan": "The plan of the Stock manager. index.php shows the list. It has a link to add.php and, for each game, links to edit.php and delete.php with the ID. Each of the three pages saves with POST and sends the browser back to index.php.",
}

T.update({
    "INSERT INTO": {"word": "INSERT INTO", "say": "Adds a new row to a table.", "eg": "INSERT INTO wishes", "mark": "INSERT INTO"},
    "VALUES": {"word": "VALUES", "say": "Comes before the values of the new row.", "eg": "VALUES (:name, :game)", "mark": "VALUES"},
    "POST for changes": {"word": "POST for changes", "say": "Use GET to look at data, and POST to change it.", "eg": '<form method="post">', "mark": '"post"'},
    "Automatic ID": {"word": "Automatic ID", "say": "The database gives each new row its own number.", "eg": "wish_id", "mark": "wish_id"},
    "$errors": {"word": "$errors", "say": "A list of messages. If it is empty, everything is fine.", "eg": '$errors[] = "Type a name.";', "mark": "$errors[]"},
    "Check, then save": {"word": "Check, then save", "say": "Save a row only when there are no errors.", "eg": "$ok = $sent && !$errors;", "mark": "!$errors"},
    "strlen() 2": {"word": "strlen()", "say": "Counts the characters of a text, so you can stop a text that is too long.", "eg": "strlen($name) > 30", "mark": "strlen"},
    "Redirect": {"word": "Redirect", "say": "The page tells the browser to open another page.", "eg": "index.php"},
    "header()": {"word": "header()", "say": "Sends an order to the browser, before the page.", "eg": "header($to);", "mark": "header"},
    "Location:": {"word": "Location:", "say": "Says which page to open next.", "eg": '"Location: index.php"', "mark": "Location:"},
    "exit": {"word": "exit;", "say": "Stops the page here. Write it after every redirect.", "eg": "exit;", "mark": "exit"},
    "UPDATE": {"word": "UPDATE", "say": "Changes rows that are already in the table.", "eg": "UPDATE games", "mark": "UPDATE"},
    "SET": {"word": "SET", "say": "Says which column gets which new value.", "eg": "SET stock = :stock", "mark": "SET"},
    "WHERE in a change": {"word": "WHERE in a change", "say": "Says which row to change. Without it, every row changes.", "eg": "WHERE game_id = :id", "mark": "WHERE"},
    "Hidden field": {"word": "Hidden field", "say": "A value in a form that the visitor does not see.", "eg": '<input type="hidden">', "mark": "hidden"},
    "DELETE": {"word": "DELETE", "say": "Takes rows out of a table. There is no way back.", "eg": "DELETE FROM games", "mark": "DELETE"},
    "Sure? page": {"word": '"Sure?" page', "say": "Asks the visitor again, before anything is deleted.", "eg": "Delete Frost Dash?"},
    "rowCount()": {"word": "rowCount()", "say": "Tells you how many rows the query changed.", "eg": "$stmt->rowCount()", "mark": "rowCount()"},
    "lastInsertId()": {"word": "lastInsertId()", "say": "Tells you the number of the new row.", "eg": "$db->lastInsertId()", "mark": "lastInsertId()"},
})

REM = {
    1: ["<code>INSERT INTO</code> names the table and the columns. <code>VALUES</code> has one placeholder for each column.",
        "Use POST when a form changes data. Use GET only to look at data.",
        "Do not send an ID for a new row. The database makes one.",
        "In this course, new rows stay while you use Send and links. Run starts with a fresh database."],
    2: ["Check every value on the server, before you save.",
        "Save only if the form was sent and <code>$errors</code> is empty.",
        "Show all the messages at once, and keep the typed text in the form.",
        "Save the text as it was typed. Use <code>e()</code> later, when you show it."],
    3: ["After you save, send the browser to another page. Then Reload does not save the row again.",
        "Write <code>header()</code> before any HTML and before any <code>echo</code>.",
        "Write <code>exit;</code> after every redirect. Our function <code>go()</code> does both."],
    4: ["<code>UPDATE</code> names the table, <code>SET</code> gives the new values and <code>WHERE</code> chooses the row.",
        "Without <code>WHERE</code>, every row changes.",
        "The form shows the old values first.",
        "A hidden field is not a secret. A visitor can read it and change it."],
    5: ["<code>DELETE</code> needs <code>WHERE</code> too. Without it, the table is empty.",
        "Never delete with a link. Use a form with POST.",
        "Ask before you delete, and show the name of the thing."],
    6: ["<code>rowCount()</code> belongs to <code>$stmt</code>. <code>lastInsertId()</code> belongs to <code>$db</code>.",
        "If <code>rowCount()</code> is 0 after a change, no row matched.",
        "Use <code>rowCount()</code> for changes only. To count rows that you read, use <code>count()</code> on the array."],
    7: ["The pattern for every change: read, check, save, redirect, exit.",
        "GET shows a page. POST changes the data."],
}

HAS_GO = code_has(r"\bheader\s*\(|\bgo\s*\(", "The page has a redirect", "Write <code>$to = \"Location: index.php\";</code> and then <code>header($to);</code>")
HAS_EXIT = code_has(r"\bheader\s*\([^;]*;\s*(exit|die)\b|\bgo\s*\(", "exit; comes straight after the redirect", "Write <code>exit;</code> on the line under <code>header(...)</code>.")

lessons = []

# ---------- Lesson 1 ----------
GENRE_F = L('<form method="post">', "<p><label>First name:", '<input name="who">', "</label></p>", "<p><label>City:", '<input name="city">', "</label></p>", "<button>Send</button>", "</form>")
VISITS = {**READY, "visits.php": L("<?php", '$sql = "CREATE TABLE IF', "  NOT EXISTS visits (", "  visit_id INTEGER", "    PRIMARY KEY,", "  who TEXT NOT NULL,", '  city TEXT NOT NULL)";', "$db->query($sql);")}
VREAD = ['$who = $_POST["who"] ?? "";', '$city = $_POST["city"] ?? "";']
VTOP = L("<?php", 'require "db.php";', 'require "visits.php";', *VREAD)
VSOL = L(*VTOP, "if ($_POST !== []) {", '  $sql = "INSERT INTO visits', "    (who, city)", '    VALUES (:who, :city)";', "  " + PREP, *tab(run(("who", "$who"), ("city", "$city"))), '  echo "<p>Saved.</p>";', "}", "?>", *GENRE_F)
BADORDER = [w.replace('"name" => $name', '"name" => $game').replace('"game" => $game', '"game" => $name') for w in ADD1]
lessons.append({"id": "add-a-row", "title": "Add a Row from a Form",
 "summary": "Save what a visitor types in a form as a new row in the database.",
 "steps": [
  learn("Your page can remember",
        "<p>Until now, your pages only read data. Now they save it. This is how a shop takes orders, and how a message board keeps its messages.</p>"
        "<p>Our shop wants to know which games people wish for. So there is a new table, <code>wishes</code>. The ready file <code>wishes.php</code> makes it.</p>"
        "<p><strong><code>INSERT INTO</code></strong> adds a row. You name the table and the columns. Then <strong><code>VALUES</code></strong> holds one placeholder for each column.</p><!--term--><!--term-->",
        ["INSERT INTO", "VALUES"], image=img("php2-insert-a-row", ALT["insert"]),
        code=ADD1, files=WISHES, address="index.php", visits=[{"post": {"name": "Ana", "game": "Star Farm"}, "sent": "<p>Thank you!</p>" + "\n".join(WFORM)}],
        after=ul("Try it and press Run. Type a name and a game, and press <strong>Send</strong>.", "Open <strong>Database</strong> and the table <code>wishes</code>. Your row is there.", "Go back to <strong>Page</strong> and send another wish. Now the table has two rows."),
        cheat=[{"code": "INSERT INTO wishes (name, game)", "say": "SQL. Adds a row. Names the table and the columns."}, {"code": "VALUES (:name, :game)", "say": "SQL. One placeholder for each column."}]),
  quiz("The SQL has (name, game, city) after the table name. How many placeholders are in VALUES?",
       ["3", "1", "2", "4"],
       "Each column needs one value, so there are three: VALUES (:name, :game, :city)."),
  learn("The row gets its own number",
        "<p>The table has a third column, <code>wish_id</code>. Your SQL does not name it. The database fills it in: 1, 2, 3 and so on. This is an <strong>automatic ID</strong>.</p><!--term-->"
        "<p>Your new rows stay when you press Send, open a link or press Reload. <strong>Run</strong> starts again with a fresh database. So does the button <strong>Reset database</strong> in the Database view.</p>",
        ["Automatic ID"], code=L("<?php", *WLOAD, '$sql = "INSERT INTO wishes', "  (name, game)", '  VALUES (:name, :game)";', PREP, *run(("name", '"Ana"'), ("game", '"Star Farm"')), *run(("name", '"Ben"'), ("game", '"Moon Kart"')), '$sql = "SELECT *', '  FROM wishes";', "$result = $db->query($sql);", "$rows = $result->fetchAll();", "foreach ($rows as $row) {", '  echo $row["wish_id"];', '  echo $row["name"] . " ";', "}"), files=WISHES, sent="1Ana 2Ben ",
        after=ul("Try it and press Run. The page saves two wishes and then reads them.", "The query is prepared once and runs two times, with other values.")),
  learn("GET or POST?",
        "<p>A search form uses GET. The visitor only looks, and the word is in the address. But a form that saves data uses <strong>POST</strong>.</p><!--term-->"
        "<p>Why? An address can be opened again and again: by a bookmark, by a search engine, by the Back button. You do not want a new order each time.</p>"
        "<p><code>if ($_POST !== [])</code> asks if a form was sent. On the first visit, the answer is no, and nothing is saved.</p>",
        ["POST for changes"], image=img("php2-get-or-post", ALT["getpost"])),
  quiz("Which form should use POST?",
       ["A form that adds a review", "A search box", "A menu that sorts a list", "A box that filters by genre"],
       "The review changes the data. The other three only show data in another way."),
  true_false("You must think of a new wish_id for each wish.", False,
             "The database gives each new row the next free number. Leave this column out of your SQL.", ),
  fill("Complete the query.",
       L('$sql = "INSERT [[INTO]] wishes', "  (name, [[game]])", '  [[VALUES]] (:name, :game)";', "$stmt = $db->prepare($sql);", "$stmt->execute([", '  "name" => $name,', '  "game" => [[$game]],', "]);"), ["FROM", "SET", "wish_id"],
       "INSERT INTO names the table and the columns. VALUES has a placeholder for each of them."),
  task("Spot the bug: mixed up",
       "<p>Press <strong>Run</strong>. Send the name <code>Ana</code> and the game <code>Star Farm</code>. Then look at the table <code>wishes</code> in <strong>Database</strong>. Something is in the wrong column. There is no error, so read the code.</p>",
       BADORDER, ADD1, 'Look at the array in execute(). The value for "name" must be $name.',
       sends("The name is in the column name, and the game is in the column game", "Give each name its own value: <code>\"name\" => $name</code>", {"name": "Ana", "game": "Star Farm"}, in_table("wishes", count=1, row={"name": "Ana", "game": "Star Farm"}), RUNS), HAS_PREP, NO_JOIN, files=WISHES, address="index.php"),
  task("Your turn: a visitor book",
       "<p>The shop wants to know where its visitors come from. The table <code>visits</code> and the form are ready. The two values are in <code>$who</code> and <code>$city</code>.</p>"
       + ul("If the form was sent, add a row to <code>visits</code>. The columns are <code>who</code> and <code>city</code>.", "Then show <code>Saved.</code> in a paragraph.", "On the first visit, save nothing and show only the form."),
       L(*VTOP, "", "?>", *GENRE_F), VSOL, "Start with if ($_POST !== []) { and look at the first example of this lesson.",
       {"type": "table", "table": "visits", "count": 0, "label": "The first visit saves nothing", "fail": "Put the query inside <code>if ($_POST !== []) { }</code>."}, lacks("Saved", "The first visit does not say Saved", "Put the message inside the <code>if</code> block too."),
       sends("Send adds a row with Ana and Lisbon", "Use <code>INSERT INTO visits (who, city)</code> and send both values.", {"who": "Ana", "city": "Lisbon"}, in_table("visits", count=1, row={"who": "Ana", "city": "Lisbon"}), from_php("p", "Saved.", "", ""), RUNS),
       sends("A name with a quote mark is saved too", "Use placeholders for both values.", {"who": "D'Arcy", "city": "Cork"}, in_table("visits", count=1, row={"who": "D'Arcy", "city": "Cork"}), RUNS), HAS_PREP, NO_JOIN, files=VISITS, address="index.php"),
 ]})
lessons[0]["steps"][3]["remember"] = REM[1]

# ---------- Lesson 2 ----------
SHORT = L("<?php", 'require "tools.php";', '$name = $_GET["name"] ?? "";', "$name = trim($name);", "$errors = [];", 'if ($name === "") {', '  $errors[] = "Type a name.";', "}", "if (strlen($name) > 10) {", '  $errors[] = "Too long.";', "}", "foreach ($errors as $err) {", '  echo "<p>$err</p>";', "}", "$n = count($errors);", 'echo "<p>Errors: $n</p>";')
LATE2 = [w.replace("$ok = $sent && !$errors;", "$ok = $sent;") for w in ADD2]
VTOP = L("<?php", *LOAD, 'require "visits.php";', *VREAD)
VCHECK = L(*VTOP, "$who = trim($who);", "$city = trim($city);", "$errors = [];", 'if ($who === "") {', '  $errors[] = "Type a name.";', "}", "if (strlen($city) < 2) {", '  $errors[] = "Type a city.";', "}", *SENT, "if ($ok) {", *VSOL[VSOL.index("if ($_POST !== []) {") + 1:VSOL.index("?>")], *IFSENT[1:-1], "?>", *GENRE_F)
VCHECK0 = L(*VTOP, "$who = trim($who);", "$city = trim($city);", *SENT[:1], "if ($sent) {", *VSOL[VSOL.index("if ($_POST !== []) {") + 1:])
lessons.append({"id": "check-then-save", "title": "Check First, Then Save",
 "summary": "Stop empty and wrong values before they reach the database, and keep what the visitor typed.",
 "steps": [
  learn("Bad rows stay",
        "<p>A wrong word on a page is gone after a reload. A wrong row in a database stays. Everybody sees it, until somebody deletes it.</p>"
        "<p>So the rule is: <strong>check, then save</strong>. If one value is wrong, save nothing.</p><!--term-->",
        ["Check, then save"], image=img("php2-check-then-save", ALT["check"]),
        code=ADD1, files=WISHES, address="index.php", visits=[{"post": {"name": "", "game": ""}}],
        after=ul("Try it and press Run. This is the page from Lesson 1. Press <strong>Send</strong> with both boxes empty.", "Open <strong>Database</strong>. The page has saved a wish with no name and no game.")),
  learn("Collect the messages",
        "<p>You know this from PHP Basic. Start with an empty list, <strong><code>$errors</code></strong>. Each problem adds a message.</p><!--term-->"
        "<p><strong><code>strlen()</code></strong> counts the characters. With it, you can stop a text that is too long for your page.</p><!--term-->",
        ["$errors", "strlen() 2"], code=SHORT, files=READY, address="index.php?name=Maximiliano", sent="<p>Too long.</p><p>Errors: 1</p>", visits=[{"get": {"name": " "}, "sent": "<p>Type a name.</p><p>Errors: 1</p>"}, {"get": {"name": "Ana"}, "sent": "<p>Errors: 0</p>"}],
        after=ul("Try it and press Run. Then try <code>name=Ana</code> and <code>name=</code> in the address.", "<code>trim()</code> comes first, so a name made of spaces counts as empty."),
        cheat=[{"code": '$errors[] = "Type a name.";', "say": "Adds a message to the list."}, {"code": "if (strlen($name) > 30) { }", "say": "Runs the block if the text is too long."}]),
  quiz("When may the page save the row?",
       ["When $errors is empty", "When $errors has one message", "Always, and it shows the errors later", "When the first box is filled in"],
       "An empty list means that no check found a problem. Only then is it safe to save."),
  learn("All together",
        "<p>Here is the full page. It has three parts:</p>"
        + ul("Read the values and trim them.", "Do the checks. Save only if the form was sent <strong>and</strong> there are no errors: <code>$ok = $sent &amp;&amp; !$errors;</code>", "Show the messages, but not on the first visit. Then show the form with the typed text."),
        code=ADD2, files=WISHES, address="index.php", visits=[{"post": {"name": "Ana", "game": " "}, "sent": "<p>Type a game.</p>" + "\n".join(KEEPF).replace("<?= e($name) ?>", "Ana").replace("<?= e($game) ?>", "")}],
        after=ul("Try it and press Run. Send only a name. The page shows a message, and the name is still in its box.", "Now fill in both boxes and press Send. Look at <strong>Database</strong>: there is only the good row.", "The line with <code>$ok</code> decides. <code>!$errors</code> means: the list is empty."), remember=REM[2]),
  true_false("The word required in the HTML form is enough. PHP does not have to check again.", False,
             "A visitor can change the HTML, or send values with no form at all. The browser helps the visitor, but only PHP protects your data."),
  quiz("A visitor types Tom & Jerry. What do you save in the database?",
       ["Tom & Jerry", "Tom &amp; Jerry", "Tom Jerry", "e(Tom & Jerry)"],
       "Save the text as it was typed. Use e() later, when the text goes on a page."),
  fill("Complete the check.",
       L("[[$errors]] = [];", 'if ([[trim]]($name) === "") {', '  $errors[] = "Type a name.";', "}", "$ok = $sent && [[!]]$errors;"), ["strlen", "$", "$_POST"],
       "The list starts empty. The sign ! means not: there are no errors."),
  task("Spot the bug: saved with errors",
       "<p>This page shows the messages, but it saves the row in any case. Press <strong>Run</strong>, send an empty form and look at <strong>Database</strong>. Then repair the line that decides.</p>",
       LATE2, ADD2, "The line $ok = $sent; asks only if the form was sent. It must also ask if there are no errors: && !$errors",
       sends("An empty form saves nothing", "Write <code>$ok = $sent && !$errors;</code>", {"name": "", "game": ""}, in_table("wishes", count=0), shows("Type a name."), shows("Type a game."), lacks("Thank you", "", ""), RUNS),
       sends("A form with no game saves nothing", "Save only if there are no errors at all.", {"name": "Ana", "game": "  "}, in_table("wishes", count=0), RUNS),
       sends("A good form saves one row", "Keep the query as it is.", {"name": "Ana", "game": "Star Farm"}, in_table("wishes", count=1, row={"name": "Ana"}), shows("Thank you!"), RUNS), files=WISHES, address="index.php"),
  task("Your turn: check the visitor book",
       "<p>This is your visitor book from Lesson 1. It saves everything. Add two checks:</p>"
       + ul("If <code>$who</code> is empty, show <code>Type a name.</code>", "If <code>$city</code> has fewer than 2 characters, show <code>Type a city.</code>", "Save the row and show <code>Saved.</code> only if there are no errors.")
       + "<p>Show each message in a paragraph.</p>",
       VCHECK0, VCHECK, "Do the two checks above the line with $sent. Then write $ok = $sent && !$errors; and change if ($sent) to if ($ok). Show the messages in a loop above the form, but only if the form was sent.",
       sends("An empty form shows both messages and saves nothing", "Do both checks, and collect the messages in <code>$errors</code>.", {"who": " ", "city": ""}, in_table("visits", count=0), shows("Type a name."), shows("Type a city."), lacks("Saved", "", ""), RUNS),
       sends("A city with one letter is not saved", "Use <code>strlen($city) < 2</code>.", {"who": "Ana", "city": "X"}, in_table("visits", count=0), shows("Type a city."), lacks("Type a name", "", ""), RUNS),
       sends("A good form saves one row", "Save if <code>$ok</code> is true.", {"who": "Ana", "city": "Lisbon"}, in_table("visits", count=1, row={"who": "Ana", "city": "Lisbon"}), shows("Saved."), lacks("Type a", "", ""), RUNS), lacks("Type a", "The first visit shows no messages", "Check only if the form was sent."), files=VISITS, address="index.php"),
 ]})

# ---------- Lesson 3 ----------
SAVED = L("<?php", *WLOAD, *READ2, "if ($_POST !== []) {", *tab(INS), '  go("index.php?ok=1");', "}", '$ok = $_GET["ok"] ?? "";', "?>", '<?php if ($ok === "1") { ?>', "<p>Thank you!</p>", "<?php } ?>", *WFORM)
GO = L("<?php", '$to = "Location: hello.php";', "header($to);", "exit;")
LATEGO = L("<h1>Wishes</h1>", *ADD3)
EARLY = ADD3[:ADD3.index("?>") + 1] + ["<h1>Wishes</h1>"] + ADD3[ADD3.index("?>") + 1:]
VLIST = L("<ul>", "<?php", '$sql = "SELECT *', '  FROM visits";', "$result = $db->query($sql);", "$rows = $result->fetchAll();", "foreach ($rows as $row) {", '  $c = e($row["city"]);', '  echo "<li>$c</li>";', "}", "?>", "</ul>")
V3 = L(*VTOP, TO, "if ($_POST !== []) {", *VSOL[VSOL.index("if ($_POST !== []) {") + 1:VSOL.index('  echo "<p>Saved.</p>";')], "  header($to);", "  exit;", "}", "?>", *GENRE_F, *VLIST)
V30 = [w for w in V3 if "Location" not in w and w not in ("  exit;", "  header($to);")]
lessons.append({"id": "redirect-after-post", "title": "Redirect After POST",
 "summary": "Send the browser to another page after you save, so that Reload does not save the same row again.",
 "steps": [
  learn("The double wish",
        "<p>The page works well. But there is a trap: the <strong>Reload</strong> button. After Send, the browser remembers the form. Reload sends it again, and the page saves the same row again.</p>"
        "<p>In a real shop, that is a second order. So many shops say \"Do not press Reload\". There is a better way.</p>",
        image=img("php2-reload-problem", ALT["reload"]),
        code=NOGO, files=WISHES, address="index.php", visits=[{"post": {"name": "Ana", "game": "Star Farm"}}],
        after=ul("Try it and press Run. Send one wish. The list under the form shows it.", "Now press <strong>↻</strong> (Reload) next to the address, three times. The list has the same wish four times.")),
  learn("Send the browser on",
        "<p>A <strong>redirect</strong> is an answer with no page in it. It only says: open this address now.</p><!--term-->"
        "<p>In PHP, <strong><code>header()</code></strong> sends this order. The text starts with <strong><code>Location:</code></strong> and then has the file name.</p><!--term--><!--term-->"
        "<p>PHP does not stop at this line. So write <strong><code>exit;</code></strong> under it.</p><!--term-->",
        ["Redirect", "header()", "Location:", "exit"], image=img("php2-redirect-steps", ALT["redirect"]),
        code=GO, files={"hello.php": L("<h1>Hello!</h1>", "<p>This is hello.php.</p>")}, address="index.php", sent="<h1>Hello!</h1>\n<p>This is hello.php.</p>",
        after=ul("Try it and press Run. You opened <code>index.php</code>, but you see <code>hello.php</code>.", "Look at the address bar. The browser has moved.", "Under the page, <strong>Sent on</strong> shows what happened. A real browser does it without telling you."),
        cheat=[{"code": "header($to);", "say": "Sends an order, such as Location: index.php, to the browser."}, {"code": "exit;", "say": "Stops the page after a redirect."}]),
  quiz("What does the visitor see after header(\"Location: list.php\"); and exit;?",
       ["The page list.php", "The words Location: list.php", "An empty page", "A link to list.php"],
       "The browser gets the order and opens list.php at once. The visitor sees only that page."),
  learn("Save, then send on",
        "<p>Now put it together. The form is sent with POST. PHP saves the row and sends the browser to the same page. The browser opens it with GET.</p>"
        "<p>The last thing that the browser did was GET. So Reload only shows the list again.</p>",
        code=ADD3, files=WISHES, address="index.php", visits=[{"post": {"name": "Ana", "game": "Star Farm"}, "sent": "\n".join(WFORM) + "\n<ul>\n<li>Ana: Star Farm</li></ul>"}],
        after=ul("Try it and press Run. Send one wish, and then press <strong>↻</strong> a few times. There is only one wish.", "Three lines are new: <code>$to</code> above the <code>if</code>, and <code>header()</code> and <code>exit;</code> at the end of the block.", "The new wish is at the top, because of <code>ORDER BY wish_id DESC</code>."), remember=REM[3]),
  learn("Say thank you",
        "<p>Every page that saves needs these three lines. So there is now a short function for them in <code>tools.php</code>: <code>go(\"index.php\");</code>. It sends the browser on and stops the page. From now on, you can use it.</p>"
        "<p>After a redirect, the page starts again. It does not know that a row was saved. So put a small sign in the address: <code>?ok=1</code>. The page looks for it and shows the message.</p>",
        code=SAVED, files=WISHES, address="index.php", visits=[{"post": {"name": "Ana", "game": "Star Farm"}, "sent": "<p>Thank you!</p>\n" + "\n".join(WFORM)}],
        cheat=[{"code": 'go("index.php");', "say": "Our function in tools.php: a redirect and exit in one."}],
        after=ul("Try it and press Run. Send a wish, and look at the message and the address.", "Open <code>tools.php</code> and read the function <code>go()</code>.", "Anyone can type <code>?ok=1</code>. That is no problem, because it only shows a message.")),
  true_false("PHP stops by itself after header(\"Location: ...\").", False,
             "PHP goes on with the next line. Without exit, it can still save, change or delete something."),
  quiz("The page gives the warning \"headers already sent\". What is wrong?",
       ["Some HTML is above the header() line", "The file name is wrong", "The form uses POST", "The word exit is missing"],
       "The order to the browser must go first. Even one line of HTML, or an empty line above <?php, is too much."),
  fill("Complete the redirect.",
       L('$to = "[[Location:]] index.php";', "if ($ok) {", "  // the row is saved here", "  [[header]]($to);", "  [[exit]];", "}"), ["echo", "href=", "else"],
       "header() sends the order, Location: names the page, and exit stops this page."),
  task("Spot the bug: too late",
       "<p>Press <strong>Run</strong> and send a wish. The yellow box shows a warning, and the browser does not move. Find the line that is in the wrong place, and move it under <code>?&gt;</code>.</p>",
       LATEGO, EARLY, "The heading in line 1 is sent before the header. Cut it, and put it above the form tag.",
       has("h1", "Wishes", "The page still has its heading", "Do not delete the heading. Move it."),
       sends("After Send, the browser opens index.php again", "The first line of the file must be <code><?php</code>.", {"name": "Ana", "game": "Star Farm"}, goes("index.php"), in_table("wishes", count=1), has("h1", "Wishes", "", ""), RUNS), HAS_EXIT, RUNS, files=WISHES, address="index.php"),
  task("Your turn: no double visits",
       "<p>Your visitor book now shows a list of cities. But Reload saves the last visitor again. Add a redirect to <code>index.php</code> after the row is saved. Do not forget the line that stops the page.</p>",
       V30, V3, 'Write $to = "Location: index.php"; above the if. At the end of the if block, write header($to); and exit; You can also use go("index.php");',
       HAS_GO, HAS_EXIT, sends("After Send, the browser opens index.php", "Write the redirect inside the <code>if</code> block, under <code>execute()</code>.", {"who": "Ana", "city": "Lisbon"}, goes("index.php"), in_table("visits", count=1, row={"city": "Lisbon"}), has("li", "Lisbon", "", ""), RUNS),
       {"type": "goes", "never": True, "label": "The first visit does not redirect", "fail": "The redirect must be inside <code>if ($_POST !== []) { }</code>."}, files=VISITS, address="index.php"),
 ]})

# ---------- Lesson 4 ----------
STOCKNOW = L("$rows = $db->query($sql);", "foreach ($rows as $row) {", '  $t = $row["title"];', '  $s = $row["stock"];', '  echo "<p>$t: $s</p>";', "}")
SQL3 = L('$sql = "SELECT * FROM games', '  LIMIT 3";')
UPD40 = L("<?php", 'require "db.php";', '$sql = "UPDATE games', "  SET stock = :stock", '  WHERE game_id = :id";', PREP, *run(("stock", "40"), ("id", "3")), *SQL3, *STOCKNOW)
EDIT = L("<?php", *LOAD, *GETID, "if ($_POST !== []) {", '  $id = $_POST["id"] ?? "";', '  $stock = $_POST["stock"];', *tab(UPD), '  go("index.php?id=$id");', "}", *ONEG, '$t = e($game["title"]);', '$s = $game["stock"];', "?>", *EDITF)
EDITC = L("<?php", *LOAD, *GETID, *ONEG, '$t = e($game["title"]);', '$s = $_POST["stock"]', '  ?? $game["stock"];', "$ok = ctype_digit(\"$s\");", "if ($_POST !== [] && $ok) {", *tab([w.replace("$stock", "$s") for w in UPD]), '  go("index.php?id=$id");', "}", "?>", *EDITF[:1], "<?php if (!$ok) { ?>", "<p>Type a number.</p>", "<?php } ?>", *EDITF[1:])
ALLROWS = [w for w in UPD40 if "WHERE" not in w and '"id" => 3' not in w]
ALLROWS[ALLROWS.index("  SET stock = :stock")] = '  SET stock = :stock";'
PRICE0 = L("<?php", *LOAD, *GETID, "", *ONEG, '$t = e($game["title"]);', '$p = $game["price"];', "?>", "<h1><?= $t ?></h1>", '<form method="post">', "", "<p><label>Price:", '<input name="price"', ' value="<?= e($p) ?>">', "</label></p>", "<button>Save</button>", "</form>")
PRICE = L("<?php", *LOAD, *GETID, "if ($_POST !== []) {", '  $id = $_POST["id"] ?? "";', '  $price = $_POST["price"];', '  $sql = "UPDATE games', "    SET price = :price", '    WHERE game_id = :id";', "  " + PREP, *tab(run(("price", "$price"), ("id", "$id"))), '  go("index.php?id=$id");', "}", *PRICE0[5:PRICE0.index('<form method="post">') + 1], '<input type="hidden"', ' name="id"', ' value="<?= e($id) ?>">', *PRICE0[PRICE0.index("<p><label>Price:"):])
BUGALL = [w for w in EDIT if w != "    WHERE game_id = :id\";" and w != '    "id" => $id,']
BUGALL[BUGALL.index("    SET stock = :stock")] = '    SET stock = :stock";'
lessons.append({"id": "change-a-row", "title": "Change a Row with an Edit Form",
 "summary": "Show the old values in a form, and save the new ones with UPDATE.",
 "steps": [
  learn("New value, same row",
        "<p>Two copies of Frost Dash come back to the shop. The game is already in the table, so you do not add a row. You change one.</p>"
        "<p><strong><code>UPDATE</code></strong> names the table. <strong><code>SET</code></strong> gives a column its new value. And <strong><code>WHERE</code></strong> says which row.</p><!--term--><!--term--><!--term-->",
        ["UPDATE", "SET", "WHERE in a change"], image=img("php2-update-one-row", ALT["update"]),
        code=UPD40, files=READY, sent="<p>Space Racer: 12</p><p>Drum Planet: 5</p><p>Frost Dash: 40</p>",
        after=ul("Try it and press Run. Frost Dash now has 40 copies. The other games have not changed.", "To change two columns, use a comma: <code>SET stock = :stock, price = :price</code>."),
        cheat=[{"code": "UPDATE games SET stock = :stock", "say": "SQL. Changes a column. Never use it without WHERE."}, {"code": "WHERE game_id = :id", "say": "SQL. Changes only this row."}]),
  predict("what happens when WHERE is missing", ALLROWS,
          ["Every game has 40 copies", "Only the first game has 40 copies", "An error", "Nothing changes"],
          "There is no WHERE, so the change is for every row. There is no warning, and no way back. Always write WHERE first.", files=READY, sent="<p>Space Racer: 40</p><p>Drum Planet: 40</p><p>Frost Dash: 40</p>"),
  learn("The edit form",
        "<p>An edit page has two jobs. When you <strong>open</strong> it, it reads the row and shows the old value in the box. When you <strong>send</strong> it, it saves the new value.</p>"
        "<p>When the form comes back, PHP must know which game it is for. So the form has a <strong>hidden field</strong> with the ID. The visitor does not see it, but the browser sends it.</p><!--term-->",
        ["Hidden field"], image=img("php2-hidden-field", ALT["hidden"]),
        code=EDIT, files=READY, address="index.php?id=3", visits=[{"get": {"id": "3"}, "post": {"id": "3", "stock": "40"}}],
        after=ul("Try it and press Run. The box shows 38. Type 40 and press <strong>Save</strong>.", "Open <strong>Database</strong> and look at the row of Frost Dash.", "Change the address to <code>id=14</code> and press Go. The same page changes another game.", "Lines 5 to 21 save. The lines under them read the row for the form."),
        cheat=[{"code": '<input type="hidden" name="id">', "say": "Sends a value that the visitor does not see."}], remember=REM[4]),
  quiz("Why does the form need the hidden field?",
       ["PHP must know which row to change", "The visitor must see the ID", "It makes the form safe from attacks", "UPDATE works only with hidden fields"],
       "Without the ID, the query does not know which game was open. A hidden field is not a secret: anyone can read it in the HTML."),
  learn("Check before you change",
        "<p>The stock must be a whole number. If the visitor types <code>many</code>, show a message and keep the old row.</p>"
        "<p><code>ctype_digit()</code> asks if a text has only the digits 0 to 9. The box keeps what the visitor typed.</p>",
        code=EDITC, files=READY, address="index.php?id=3", visits=[{"get": {"id": "3"}, "post": {"id": "3", "stock": "many"}}],
        after=ul("Try it and press Run. Type <code>many</code> and press Save. Then type <code>41</code>.", "Lines 13 and 14 use the typed text if there is one. If not, they use the value from the table.", "The form has no <code>action</code>, so it is sent to the same address, with the same <code>?id=3</code>.")),
  true_false("UPDATE adds a new row if it finds no row with this ID.", False,
             "It changes the rows that match. If no row matches, nothing happens, and there is no error."),
  fill("Complete the query. It gives game 14 a new price.",
       L('$sql = "[[UPDATE]] games', "  [[SET]] price = :price", '  [[WHERE]] game_id = :id";', PREP, "$stmt->execute([", '  "price" => 19.99,', '  "id" => 14,', "]);"), ["INSERT INTO", "VALUES", "FROM"],
       "UPDATE names the table, SET gives the new value and WHERE chooses the row."),
  task("Spot the bug: all the games at once",
       "<p>Press <strong>Run</strong>. Change the stock of Frost Dash to 40, and press Save. Then look at the table <code>games</code> in <strong>Database</strong>. Repair the query.</p>",
       BUGALL, EDIT, "Add WHERE game_id = :id at the end of the SQL, and send the value for :id in the array.",
       sends("Frost Dash has 40 copies", "Keep <code>SET stock = :stock</code>.", {"stock": "40"}, in_table("games", row={"title": "Frost Dash", "stock": 40}), RUNS, start="index.php?id=3"),
       sends("The other games have not changed", "Add <code>WHERE game_id = :id</code>, and <code>\"id\" => $id</code> in the array.", {"stock": "40"}, in_table("games", row={"title": "Space Racer", "stock": 12}), in_table("games", row={"title": "Lava Maze", "stock": 27}), start="index.php?id=3"), files=READY, address="index.php?id=3"),
  task("Your turn: a new price",
       "<p>Make an edit page for the price. The page already shows the game and its old price. Two parts are missing:</p>"
       + ul("In the form: a hidden field with the name <code>id</code>.", "At the top: if the form was sent, save the new price for this game. Then send the browser to the same page, <code>index.php?id=...</code>, and stop."),
       PRICE0, PRICE, "Look at the example \"The edit form\". Change stock to price in the SQL, in the array and in $_POST.",
       {"type": "with", "get": {"id": "14"}, "checks": [{"type": "attr", "selector": "input[name=id]", "name": "value", "value": "14", "label": "", "fail": ""}, {"type": "attr", "selector": "input[name=price]", "name": "value", "value": "24.99", "label": "", "fail": ""}, RUNS], "label": "The form has a hidden field with the ID", "fail": "Write <code><input type=\"hidden\" name=\"id\" value=\"<?= e($id) ?>\"></code> in the form."},
       sends("Lava Maze gets the new price", "Use <code>UPDATE games SET price = :price WHERE game_id = :id</code>.", {"price": "19.5"}, in_table("games", row={"title": "Lava Maze", "price": 19.5}), in_table("games", row={"title": "Space Racer", "price": 19.99}), RUNS, start="index.php?id=14"),
       sends("After Save, the browser opens the same page", "Write <code>go(\"index.php?id=$id\");</code>", {"price": "19.5"}, goes("index.php?id=14"), {"type": "attr", "selector": "input[name=price]", "name": "value", "value": "19.5", "label": "", "fail": ""}, RUNS, start="index.php?id=14"), HAS_EXIT, HAS_PREP, NO_JOIN, files=READY, address="index.php?id=14"),
 ]})

# ---------- Lesson 5 ----------
LISTD = L("<?php", *LOAD, '$sql = "SELECT * FROM games', '  LIMIT 4";', ASK, "foreach ($result as $game) {", '  $id = $game["game_id"];', SAFE, '  $a = "delete.php?id=$id";', '  echo "<p>$t ";', "  echo \"<a href='$a'>\";", '  echo "Delete</a></p>\\n";', "}")
DEL = L('$sql = "DELETE FROM games', '  WHERE game_id = :id";', PREP, *run(("id", "$id")))
SURE = L("<h1>Delete <?= $t ?>?</h1>", '<form method="post">', '<input type="hidden"', ' name="id"', ' value="<?= e($id) ?>">', "<button>Yes, delete</button>", "</form>", '<p><a href="index.php">No', "</a></p>")
DELP = L("<?php", *LOAD, *GETID, "if ($_POST !== []) {", '  $id = $_POST["id"] ?? "";', *tab(DEL), "  " + BACKTO, "}", *ONEG, "if ($game === false) {", '  echo "Game not found.";', "  exit;", "}", '$t = e($game["title"]);', "?>", *SURE)
LINKDEL = L("<?php", *LOAD, *GETID, *DEL, BACKTO)
DSITE = {**READY, "delete.php": DELP}
D0 = L("<?php", *LOAD, *GETID, *ONEG, '$t = e($game["title"]);', "?>", "<h1>Delete <?= $t ?>?</h1>")
CLIST = L("<?php", *LOAD, '$sql = "SELECT *', "  FROM customers", '  LIMIT 4";', ASK, "foreach ($result as $row) {", '  $id = $row["customer_id"];', '  $n = e($row["first_name"]);', '  $a = "delete.php?id=$id";', '  echo "<p>$n ";', "  echo \"<a href='$a'>\";", '  echo "Delete</a></p>\\n";', "}")
CDEL0 = L("<?php", *LOAD, *GETID, "", '$sql = "SELECT *', "  FROM customers", '  WHERE customer_id = :id";', PREP, *run(("id", "$id")), "$row = $stmt->fetch();", '$n = e($row["first_name"]);', "?>", "<h1>Delete <?= $n ?>?</h1>", '<form method="post">', '<input type="hidden"', ' name="id"', ' value="<?= e($id) ?>">', "<button>Yes, delete</button>", "</form>", '<p><a href="index.php">No', "</a></p>")
CDEL = L(*CDEL0[:4], "if ($_POST !== []) {", '  $id = $_POST["id"] ?? "";', '  $sql = "DELETE', "    FROM customers", '    WHERE customer_id = :id";', "  " + PREP, *tab(run(("id", "$id"))), "  " + BACKTO, "}", *CDEL0[5:])
lessons.append({"id": "delete-a-row", "title": "Delete a Row Safely",
 "summary": "Delete with a form and POST, and ask the visitor first with a \"Sure?\" page.",
 "steps": [
  learn("No way back",
        "<p><strong><code>DELETE</code></strong> takes a row out of the table. There is no Undo in a database. So take more care here than anywhere else.</p><!--term-->"
        "<p>As in <code>UPDATE</code>, the <code>WHERE</code> chooses the row. Without it, the whole table is empty.</p>",
        ["DELETE"], code=L("<?php", 'require "db.php";', "$id = 3;", *DEL, '$sql = "SELECT * FROM games', '  LIMIT 3";', ASK, "foreach ($result as $game) {", '  echo $game["title"] . " ";', "}"), files=DB, sent="Space Racer Drum Planet Garden Club ",
        after=ul("Try it and press Run. Frost Dash was number 3. Now it is gone, and Garden Club is next.", "The other games keep their numbers. The number 3 stays empty."),
        cheat=[{"code": "DELETE FROM games WHERE game_id = :id", "say": "SQL. Takes one row out of the table."}]),
  quiz("What does DELETE FROM games do, with no WHERE?",
       ["It deletes every game", "It deletes the first game", "It gives an error", "It deletes the last game"],
       "With no WHERE, every row matches. The table is still there, but it is empty."),
  learn("Never with a link",
        "<p>It looks easy: a link <code>delete.php?id=3</code> that deletes at once. Do not do it.</p>"
        "<p>A link is opened with GET, and many things open links: a search engine that reads your site, a browser that loads pages early, a finger that slips. In one night, a search engine could press every Delete link in your shop.</p>"
        "<p>So the link only opens a <strong>\"Sure?\" page</strong>. The button on that page sends a form with POST, and only then the row is deleted.</p><!--term-->",
        ["Sure? page"], image=img("php2-sure-page", ALT["delete"])),
  learn("The question page",
        "<p>The page <code>delete.php</code> has two jobs. With GET, it asks. With POST, it deletes and goes back to the list.</p>"
        "<p>Show the name of the thing in the question. Then the visitor can see a mistake.</p>",
        code=LISTD, files=DSITE, address="index.php", visits=[{"file": "delete.php", "get": {"id": "3"}, "sent": "\n".join(SURE).replace("<?= $t ?>", "Frost Dash").replace("<?= e($id) ?>", "3")}],
        after=ul("Try it and press Run. Press <strong>Delete</strong> next to Frost Dash, and then <strong>No</strong>. Nothing has changed.", "Press Delete again, and then <strong>Yes, delete</strong>. The game is not on the list now.", "Open <code>delete.php</code> above the code, and find the two jobs.", "Try <code>delete.php?id=99</code> in the address."), remember=REM[5]),
  true_false("A Delete link is safe if only the staff can see the page.", False,
             "A browser or a program of the staff can still open links by itself. Things that change data always need POST."),
  quiz("Where does the DELETE query go?",
       ["Inside if ($_POST !== []) { }", "At the top of the page, before every if", "On the list page, in the loop", "Under the form"],
       "The query must run only when the visitor has pressed the button, and that sends a form with POST."),
  fill("Complete the page.",
       L("if ([[$_POST]] !== []) {", '  $sql = "[[DELETE]] FROM games', '    WHERE game_id = [[:id]]";', "  " + PREP, *tab(run(("id", "$id"))), '  [[go]]("index.php");', "}"), ["$_GET", "DROP", "$id"],
       "The form was sent with POST. DELETE takes out the row, and go() sends the browser back to the list."),
  task("Spot the bug: gone too soon",
       "<p>This is <code>delete.php</code> with a bad idea in it: it deletes the game as soon as the page opens. Open the file above the code. Change it, so that it asks first. The question and the form are ready under the query.</p>"
       "<p>Put the first query and the redirect in <code>if ($_POST !== []) { }</code>, and read the ID from <code>$_POST</code> there.</p>",
       LISTD, LISTD, "In delete.php, the first lines after require must be like in the example: if ($_POST !== []) { $id = $_POST[\"id\"] ?? \"\"; ... go(\"index.php\"); }",
       path("Opening delete.php deletes nothing", "The <code>DELETE</code> query must be inside <code>if ($_POST !== []) { }</code>.", in_table("games", count=40, row={"title": "Frost Dash"}), shows("Delete Frost Dash?"), RUNS, do=[{"open": "delete.php?id=3"}]),
       path("The button deletes the game and goes back", "After the query, write <code>go(\"index.php\");</code>", in_table("games", count=39, row={"title": "Frost Dash"}, lacks=True), goes("index.php"), lacks("Frost Dash", "", ""), RUNS, do=[{"open": "delete.php?id=3", "fill": {"id": "3"}}]),
       files={**READY, "delete.php": L("<?php", *LOAD, *GETID, *DEL, BACKTO, *ONEG, '$t = e($game["title"]);', "?>", *SURE)}, solution_files={**READY, "delete.php": DELP}, address="index.php"),
  task("Your turn: customers who leave",
       "<p>A customer wants to leave the shop. The list and the question page are ready. Open <code>delete.php</code> and write the missing part at the top:</p>"
       + ul("If the form was sent, read the ID from <code>$_POST</code>.", "Delete the row in <code>customers</code> with this <code>customer_id</code>.", "Send the browser to <code>index.php</code>, and stop."),
       CLIST, CLIST, "Copy the pattern from the example. The table is customers, and the column is customer_id.",
       path("Opening the page deletes nobody", "Delete only inside <code>if ($_POST !== []) { }</code>.", in_table("customers", count=25), shows("Delete Adam?"), RUNS, do=[{"open": "delete.php?id=2"}]),
       path("The button deletes only Adam", "Use <code>DELETE FROM customers WHERE customer_id = :id</code>.", in_table("customers", count=24, row={"first_name": "Adam"}, lacks=True), RUNS, do=[{"open": "delete.php?id=2", "fill": {"id": "2"}}]),
       path("Then the browser opens the list", "Write <code>go(\"index.php\");</code>", goes("index.php"), shows("Quinn"), do=[{"open": "delete.php?id=2", "fill": {"id": "2"}}]),
       HAS_PREP | {"file": "delete.php"}, NO_JOIN | {"file": "delete.php"}, files={**READY, "delete.php": CDEL0}, solution_files={**READY, "delete.php": CDEL}, address="index.php"),
 ]})

# ---------- Lesson 6 ----------
SALE = L("<?php", *LOAD, '$g = $_GET["genre"] ?? "";', '$sql = "UPDATE games', "  SET price = price / 2", '  WHERE genre = :genre";', PREP, *run(("genre", "$g")), "$n = $stmt->rowCount();", 'echo "<p>On sale: $n</p>";')
NEWID = L("<?php", *WLOAD, *READ2, "if ($_POST !== []) {", *tab(INS), "  $id = $db->lastInsertId();", '  echo "<p>Wish no. $id</p>";', "}", "?>", *WFORM)
DELN = L("<?php", *LOAD, '$id = $_GET["id"] ?? "";', *DEL, "$n = $stmt->rowCount();", "if ($n === 0) {", '  echo "Game not found.";', "} else {", '  echo "Deleted.";', "}")
BUGC = [w.replace("$stmt->rowCount()", "$db->rowCount()") for w in SALE]
UP5 = L("<?php", *LOAD, '$id = $_POST["id"] ?? "";', "if ($_POST !== []) {", '  $sql = "UPDATE games', "    SET stock = stock + 5", '    WHERE game_id = :id";', "  " + PREP, *tab(run(("id", "$id"))), "", "}", "?>", '<form method="post">', "<p><label>Game number:", '<input name="id">', "</label></p>", "<button>Add 5 copies</button>", "</form>")
UP5S = L(*UP5[:UP5.index("")], "  $n = $stmt->rowCount();", '  $m = "No such game.";', "  if ($n === 1) {", '    $m = "Added.";', "  }", '  echo "<p>$m</p>";', *UP5[UP5.index("") + 1:])
lessons.append({"id": "what-changed", "title": "What Changed? rowCount and lastInsertId",
 "summary": "Find out how many rows a query changed, and which number a new row got.",
 "steps": [
  learn("Did it work?",
        "<p>A query can run with no error and still change nothing. Maybe there is no game with this number. How do you know?</p>"
        "<p>Ask the prepared query. <strong><code>rowCount()</code></strong> tells you how many rows it changed.</p><!--term-->",
        ["rowCount()"], image=img("php2-what-changed", ALT["count"]),
        code=SALE, files=READY, address="index.php?genre=Sport", sent="<p>On sale: 5</p>", visits=[{"get": {"genre": "Chess"}, "sent": "<p>On sale: 0</p>"}],
        after=ul("Try it and press Run. Five sport games now cost half the price. Look at them in <strong>Database</strong>.", "Change the genre to <code>Chess</code> and press Go. The query works, but it changes 0 rows.", "This page changes data with GET. That is only to keep the example short."),
        cheat=[{"code": "$stmt->rowCount()", "say": "How many rows the last INSERT, UPDATE or DELETE changed."}]),
  predict("what the page shows", DELN,
          ["Game not found.", "Deleted.", "0", "An error"],
          "No game has the number 99. The query runs, but it deletes 0 rows, so the first block runs.", files=READY, address="index.php?id=99", sent="Game not found."),
  learn("The number of the new row",
        "<p>After <code>INSERT</code>, you may need the new number. For example, to say \"Your order is number 57\", or to open the page of the new game.</p>"
        "<p>The database knows it. <strong><code>lastInsertId()</code></strong> belongs to <code>$db</code>, not to <code>$stmt</code>.</p><!--term-->",
        ["lastInsertId()"], code=NEWID, files=WISHES, address="index.php", visits=[{"post": {"name": "Ana", "game": "Star Farm"}, "sent": "<p>Wish no. 1</p>" + "\n".join(WFORM)}],
        after=ul("Try it and press Run. Send two wishes, and read the numbers.", "Ask for the number straight after <code>execute()</code>, before you send another <code>INSERT</code>."),
        cheat=[{"code": "$db->lastInsertId()", "say": "The number that the new row got."}], remember=REM[6]),
  quiz("An UPDATE runs with no error, and rowCount() is 0. What does that mean?",
       ["No row matched the WHERE", "The SQL is wrong", "The table is empty now", "The database is closed"],
       "Wrong SQL gives an error. Here, the query was fine, but there was no row to change."),
  quiz("You read rows with SELECT and fetchAll(). How do you count them?",
       ["count($games)", "$stmt->rowCount()", "$db->lastInsertId()", "strlen($games)"],
       "rowCount() is for changes. After SELECT, it does not give the right number in SQLite. Count the array."),
  true_false("lastInsertId() gives the number of the row that this page has just added.", True,
             "It looks at the last INSERT of this connection. Another visitor, who adds a row at the same moment, has another connection."),
  fill("Complete the code.",
       L("$stmt->execute([", '  "name" => $name,', '  "game" => $game,', "]);", "$n = [[$stmt]]->rowCount();", "$id = [[$db]]->[[lastInsertId]]();"), ["$sql", "fetch", "$result"],
       "The prepared query knows how many rows it changed. The database knows the number of the new row."),
  task("Spot the bug: ask the right one",
       "<p>Press <strong>Run</strong> and read the yellow box. Change one word.</p>",
       BUGC, SALE, "rowCount() belongs to the prepared query, not to the database.",
       visit("genre=Sport shows 5 games", "Write <code>$stmt->rowCount()</code>.", {"genre": "Sport"}, shows("On sale: 5"), RUNS),
       visit("genre=Racing shows 9 games", "Let the query count. Do not type the number.", {"genre": "Racing"}, shows("On sale: 9"), RUNS), files=READY, address="index.php?genre=Sport"),
  task("Your turn: five more copies",
       "<p>A box with five copies of a game arrives. The staff type the number of the game, and the page adds 5 to its stock. But the page says nothing. Under <code>execute()</code>, add a message in a paragraph:</p>"
       + ul("<code>Added.</code> if one row has changed.", "<code>No such game.</code> if no row has changed."),
       UP5, UP5S, "Write $n = $stmt->rowCount(); and then ask if ($n === 1).",
       sends("Game 3 shows: Added.", "Check <code>$stmt->rowCount()</code>.", {"id": "3"}, from_php("p", "Added.", "", ""), in_table("games", row={"title": "Frost Dash", "stock": 43}), lacks("No such", "", ""), RUNS),
       sends("Game 99 shows: No such game.", "With 0 rows, show the other message.", {"id": "99"}, from_php("p", "No such game.", "", ""), lacks("Added", "", ""), RUNS),
       code_has(r"->\s*rowCount\s*\(", "The code uses rowCount()", "Write <code>$stmt->rowCount()</code>."), lacks("No such", "The first visit shows no message", "Put the message inside <code>if ($_POST !== []) { }</code>."), files=READY, address="index.php"),
 ]})

# ---------- Lesson 7 ----------
MAN = L("<h1>Stock manager</h1>", '<p><a href="add.php">Add game', "</a></p>", "<?php", *LOAD, '$sql = "SELECT * FROM games', '  ORDER BY title";', ASK, "foreach ($result as $game) {", '  $id = $game["game_id"];', SAFE, '  $p = money($game["price"]);', '  $s = $game["stock"];', '  $a = "edit.php?id=$id";', '  $b = "delete.php?id=$id";', '  echo "<p>$t: $s, $p ";', "  echo \"<a href='$a'>\";", '  echo "Edit</a> ";', "  echo \"<a href='$b'>\";", '  echo "Delete</a></p>\\n";', "}")
CKPS = L("if (!is_numeric($p)) {", '  $errors[] = "Check price.";', "}", 'if (!ctype_digit("$s")) {', '  $errors[] = "Check stock.";', "}")
def boxes(*names):
    return [x for lab, n, v in names for x in (f"<p><label>{lab}:", f'<input name="{n}"', f' value="<?= e(${v}) ?>">', "</label></p>")]


ADDG = L("<?php", *LOAD, '$t = $_POST["title"] ?? "";', '$g = $_POST["genre"] ?? "";', '$p = $_POST["price"] ?? "";', '$s = $_POST["stock"] ?? "";', "$t = trim($t);", "$errors = [];", 'if ($t === "") {', '  $errors[] = "Check title.";', "}", *CKPS, *SENT, "if ($ok) {", '  $sql = "INSERT INTO games', "    (title, genre, platform,", "    price, stock,", "    release_date)", "    VALUES (:title, :genre,", "    'PC', :price, :stock,", "    DATE('now'))\";", "  " + PREP, *tab(run(("title", "$t"), ("genre", "$g"), ("price", "$p"), ("stock", "$s"))), "  " + BACKTO, "}", "?>", "<h1>Add a game</h1>", *IFSENT, '<form method="post">',
         *boxes(("Title", "title", "t"), ("Genre", "genre", "g"), ("Price", "price", "p"), ("Stock", "stock", "s")), "<button>Add</button>", "</form>")
EDITG = L("<?php", *LOAD, *GETID, *ONEG, "if ($game === false) {", '  echo "Game not found.";', "  exit;", "}", '$p = $_POST["price"]', '  ?? $game["price"];', '$s = $_POST["stock"]', '  ?? $game["stock"];', "$errors = [];", *CKPS, *SENT, "if ($ok) {", '  $sql = "UPDATE games', "    SET price = :price,", "    stock = :stock", '    WHERE game_id = :id";', "  " + PREP, *tab(run(("price", "$p"), ("stock", "$s"), ("id", "$id"))), "  " + BACKTO, "}", '$t = e($game["title"]);', "?>", "<h1><?= $t ?></h1>", *SHOWERR, '<form method="post">',
          *boxes(("Price", "price", "p"), ("Stock", "stock", "s")), "<button>Save</button>", "</form>")
STARTP = L("<?php", *LOAD, "", "?>")
lessons.append({"id": "section-4-quiz-and-project", "title": "Section 4 Quiz and Project",
 "summary": "Check what you know about adding, changing and deleting. Then build the page that the shop's staff use to manage the games.",
 "steps": [
  learn("Section 4 review",
        "<p>Four letters name everything that a page does with data: <strong>C</strong>reate, <strong>R</strong>ead, <strong>U</strong>pdate, <strong>D</strong>elete. In SQL, that is <code>INSERT</code>, <code>SELECT</code>, <code>UPDATE</code> and <code>DELETE</code>.</p>"
        "<p>The three changes all follow the same pattern: read the values, check them, save, send the browser on, stop.</p>",
        image=img("php2-stock-manager-plan", ALT["plan"]), remember=REM[7]),
  quiz("Which SQL word changes a row that is already there?",
       ["UPDATE", "INSERT INTO", "SELECT", "SET INTO"],
       "UPDATE changes rows, INSERT INTO adds a new one, and SELECT only reads."),
  quiz("What is the right order?",
       ["check, save, redirect, exit", "save, check, redirect, exit", "redirect, exit, check, save", "check, redirect, exit, save"],
       "Check first, so that nothing wrong is saved. After exit, nothing runs, so it must come last."),
  predict("how many games are left", L("<?php", 'require "db.php";', '$sql = "DELETE FROM games', '  WHERE stock < :min";', PREP, *run(("min", "5")), "$n = $stmt->rowCount();", "echo 40 - $n;"),
          ["35", "40", "5", "0"],
          "Five games have fewer than 5 copies. The query deletes them, so 35 are left.", files=DB, sent="35"),
  quiz("Why do you redirect after you save?",
       ["Reload does not save the row again", "The page loads faster", "The SQL is safer", "The visitor cannot go back"],
       "After the redirect, the last request was GET. Reload only shows the page again."),
  true_false("It is fine to delete a row with a link, because a link is easier to write.", False,
             "A link uses GET, and programs open links by themselves. Use a form with POST, and ask first."),
  quiz("A visitor changes the hidden field from 3 to 14 and sends the form. What happens?",
       ["The page changes game 14", "The page changes game 3", "PHP gives an error", "Nothing changes"],
       "A hidden field is not a secret and not a lock. PHP uses what it gets. In Section 5, only the staff can reach such a page."),
  fill("Complete the three queries.",
       L("[[INSERT INTO]] games (title)", "  VALUES (:title)", "UPDATE games [[SET]] stock = 0", "  WHERE game_id = :id", "DELETE [[FROM]] games", "  WHERE game_id = :id"), ["VALUES", "INTO", "SELECT"],
       "INSERT INTO, UPDATE ... SET and DELETE FROM."),
  task("Project: Stock manager",
       "<p>Build the pages that the staff use every day. The list, <code>index.php</code>, is ready. You write three pages. Press a name above the code to open the file.</p>"
       "<p><strong><code>add.php</code></strong></p><ol>"
       "<li>A form with the boxes <code>title</code>, <code>genre</code>, <code>price</code> and <code>stock</code>.</li>"
       "<li>Show <code>Check title.</code> if the title is empty, <code>Check price.</code> if the price is not a number, and <code>Check stock.</code> if the stock is not a whole number. Then save nothing, and keep the typed text.</li>"
       "<li>If all is fine, add the game. The platform is <code>'PC'</code>, and the <code>release_date</code> is <code>DATE('now')</code>: SQL for today.</li></ol>"
       "<p><strong><code>edit.php?id=3</code></strong></p><ol>"
       "<li>Show the title in an <code>h1</code>, and a form with the old <code>price</code> and <code>stock</code>.</li>"
       "<li>Use the same two checks. Then change only this game.</li></ol>"
       "<p><strong><code>delete.php?id=3</code></strong></p><ol>"
       "<li>Ask, such as <code>Delete Frost Dash?</code>, with a button that uses POST and a link <code>No</code> to the list.</li>"
       "<li>The button deletes the game.</li></ol>"
       "<p>After every change, send the browser to <code>index.php</code>. For a number that does not exist, edit.php and delete.php show <code>Game not found.</code> Do one page at a time, and test it. <strong>Extra challenge:</strong> show <code>Saved.</code> on the list after a change, with <code>?ok=1</code>.</p>",
       MAN, MAN, "add.php is Lesson 2 plus go(\"index.php\"); edit.php is Lesson 4 with two boxes. If the form has no action, it is sent to the same address, so $_GET[\"id\"] is still there. delete.php is Lesson 5.",
       path("add.php adds a game and opens the list", "Use <code>INSERT INTO games</code> with all six columns. Then redirect to <code>index.php</code>.", in_table("games", count=41, row={"title": "Star Farm", "genre": "Puzzle", "platform": "PC", "price": 9.5, "stock": 7}), goes("index.php"), shows("Star Farm"), RUNS, do=[{"open": "add.php", "fill": {"title": "Star Farm", "genre": "Puzzle", "price": "9.5", "stock": "7"}}]),
       path("add.php saves nothing if the values are wrong", "Check the three values, and save only if there are no errors.", in_table("games", count=40), shows("Check title."), shows("Check price."), shows("Check stock."), RUNS, do=[{"open": "add.php", "fill": {"title": " ", "genre": "", "price": "cheap", "stock": "-2"}}]),
       path("add.php keeps the typed text", "Write <code>value=\"<?= e($title) ?>\"</code> in the box.", {"type": "attr", "selector": "input[name=title]", "name": "value", "value": "Star & Farm", "label": "", "fail": ""}, RUNS, do=[{"open": "add.php", "fill": {"title": "Star & Farm", "genre": "", "price": "cheap", "stock": "7"}}]),
       opens("add.php", "The first visit to add.php shows no messages", "Show the messages only after the form was sent.", lacks("Check", "", ""), RUNS),
       opens("edit.php?id=3", "edit.php?id=3 shows Frost Dash with its price and stock", "Read the row, and put the old values in the boxes.", has("h1", "Frost Dash", "", ""), {"type": "attr", "selector": "input[name=price]", "name": "value", "value": "12.99", "label": "", "fail": ""}, {"type": "attr", "selector": "input[name=stock]", "name": "value", "value": "38", "label": "", "fail": ""}, RUNS),
       path("edit.php changes only this game", "Use <code>UPDATE games SET ... WHERE game_id = :id</code>, and then redirect.", in_table("games", count=40, row={"title": "Frost Dash", "price": 10, "stock": 50}), in_table("games", row={"title": "Space Racer", "price": 19.99, "stock": 12}), goes("index.php"), RUNS, do=[{"open": "edit.php?id=3", "fill": {"price": "10", "stock": "50"}}]),
       path("edit.php does not save a wrong value", "Use the same checks as in add.php.", in_table("games", row={"title": "Frost Dash", "price": 12.99, "stock": 38}), shows("Check stock."), RUNS, do=[{"open": "edit.php?id=3", "fill": {"price": "10", "stock": "many"}}]),
       path("Opening delete.php asks, and deletes nothing", "Delete only after POST. Show the title in the question.", in_table("games", count=40), shows("Delete Frost Dash?"), has("a[href='index.php']", "No", "", ""), RUNS, do=[{"open": "delete.php?id=3"}]),
       path("The button in delete.php deletes the game", "Put the <code>DELETE</code> query in <code>if ($_POST !== []) { }</code>, and then redirect. If your form has no boxes, give it a hidden field, so that <code>$_POST</code> is not empty.", in_table("games", count=39, row={"title": "Frost Dash"}, lacks=True), goes("index.php"), RUNS, do=[{"open": "delete.php?id=3", "fill": {"id": "3"}}]),
       *[opens(f"{f}?id=99", f"{f}?id=99 shows: Game not found.", "Check <code>if ($game === false)</code> after <code>fetch()</code>.", shows("Game not found."), RUNS) for f in ("edit.php", "delete.php")],
       *[HAS_PREP | {"file": f, "label": f"{f} uses prepare()"} for f in ("add.php", "edit.php", "delete.php")], *[NO_JOIN | {"file": f, "label": f"{f} joins no variable into the SQL"} for f in ("add.php", "edit.php", "delete.php")],
       files={"add.php": STARTP, "edit.php": STARTP, "delete.php": STARTP, **READY}, solution_files={"add.php": ADDG, "edit.php": EDITG, "delete.php": DELP, **READY}, address="index.php", project=True),
 ]})
set_letters(lessons, ("CABDACDBBDACDBCA" * 3)[:sum(1 for le in lessons for s in le["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    save("section-4.json", lessons)
