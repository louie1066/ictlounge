"""Builds content/php-course-2/section-6.json (PHP and SQL, Section 6 Final Project: Hotel Message Board). Run: python3 scripts/make_php2_section6.py
Test: python3 scripts/test_php_course.py --2 6. The learner builds one site in Lessons 2 to 5: hotel.db with the tables messages and staff, and the files tables.php, index.php,
login.php, logout.php and delete.php. db.php, staff.php and tools.php are ready. The finished site also runs with php -S on a computer (HOTEL is the whole site)."""
from make_php2_section5 import (ANA, ASK, BACKTO, BEN, GUARD, HAS_PREP, L, LOG_IN, LOGINP, MSG, NO_JOIN, OUTF, OUTP, PC, PREP, RUNS, STAFF_F, START, T, TFIELD, TOKEN, VERIFIES,  # noqa: F401
                                code_has, count, fill, from_php, goes, has, img, in_order, in_table, lacks, learn, none, opens, path, predict, quiz, run, save, sends, set_letters, shows, tab, task, true_false, ul)
from make_php2_section4 import GO_FN
from make_php_section9 import E_ONLY

DBH = {"db.php": L("<?php", '$dsn = "sqlite:hotel.db";', "$db = new PDO($dsn);")}
TOOLSH = {"tools.php": E_ONLY + GO_FN + LOG_IN + GUARD + TOKEN}
TABLES = L("<?php", '$sql = "CREATE TABLE IF', "  NOT EXISTS messages (", "  id INTEGER PRIMARY KEY,", "  name TEXT NOT NULL,", "  topic TEXT NOT NULL,", "  message TEXT NOT NULL,", "  posted TEXT DEFAULT", '    CURRENT_TIMESTAMP)";', "$db->query($sql);")
TAB = {"tables.php": TABLES}
SAMPLE = {"sample.php": L("<?php", '$sql = "INSERT OR IGNORE', "  INTO messages", "  (id, name, topic, message)", "  VALUES", "  (1, 'Ana', 'Pool',", "    'The water is warm.'),", "  (2, 'Kai', 'Food',", "    'Try the soup!'),", "  (3, 'Mia', 'Trips',", "    'We saw <b>fish</b>')\";", "$db->query($sql);")}
HLOAD = ['require "db.php";', 'require "tables.php";', 'require "tools.php";']
READ = L('$sql = "SELECT *', "  FROM messages", '  ORDER BY id DESC";', ASK, "$rows = $result->fetchAll();")
ITEM = L("foreach ($rows as $row) {", '  $who = e($row["name"]);', '  $about = e($row["topic"]);', '  $text = e($row["message"]);', "  $text = nl2br($text);", '  $d = $row["posted"];', "  $d = substr($d, 0, 10);", '  $h = "$who: $about";', '  echo "<h3>$h</h3>";', '  echo "<p>$text</p>";', '  echo "<p>$d</p>\\n";', "}")
NOTE = L("<p>Only you can see", "this board.</p>")
VALS = L("$all = [", '  "Food", "Pool", "Trips"', "];", '$n = $_POST["name"] ?? "";', '$t = $_POST["topic"] ?? "";', '$m = $_POST["msg"] ?? "";', "$n = trim($n);", "$m = trim($m);")
CHK = L("$errors = [];", 'if ($n === "") {', '  $errors[] = "No name.";', "}", "if (!in_array($t, $all)) {", '  $errors[] = "No topic.";', "}", 'if ($m === "") {', '  $errors[] = "No message.";', "}", "if (strlen($m) > 300) {", '  $errors[] = "Too long.";', "}")
DEC = L("$sent = token_ok();", "$ok = $sent && !$errors;", "if ($ok) {", '  $sql = "INSERT', "    INTO messages", "    (name, topic, message)", '    VALUES (:n, :t, :m)";', "  " + PREP, *tab(run(("n", "$n"), ("t", "$t"), ("m", "$m"))), "  " + BACKTO, "}")
SHOWE = L("<?php", "if ($sent) {", "  foreach ($errors as $err) {", '    echo "<p>$err</p>";', "  }", "}", "?>")
FORM = L('<form method="post">', *TFIELD, "<p><label>Name:", '<input name="name"', ' value="<?= e($n) ?>">', "</label></p>", "<p><label>Topic:", '<select name="topic">', "<?php", "foreach ($all as $o) {", '  $s = "";', "  if ($o === $t) {", '    $s = "selected";', "  }", '  echo "<option $s>";', '  echo "$o</option>";', "}", "?>", "</select></label></p>", "<p><label>Message:", '<textarea name="msg"><?=', "  e($m) ?></textarea></label>", "</p>", "<button>Post</button>", "</form>")
H1 = ["<h1>Hotel message board</h1>"]
ME = ['$me = $_SESSION["me"] ?? "";']
SHOW = L("<?php", *HLOAD, 'require "sample.php";', *READ, "?>", *H1, "<?php", *ITEM, "?>", *NOTE)
BOARD = L("<?php", START, *HLOAD, *VALS, *CHK, *DEC, *READ, "?>", *H1, *SHOWE, *FORM, "<?php", *ITEM, "?>", *NOTE)
BOARD0 = L("<?php", START, *HLOAD, *VALS, "$errors = [];", "", *DEC[:2], "", *BOARD[BOARD.index(READ[0]):])
STAFFBAR = L('<?php if ($me === "") { ?>', '<p><a href="login.php">', "Staff login</a></p>", "<?php } else { ?>", "<p>Hello, <?= e($me) ?>!</p>", *OUTF, "<?php } ?>")
HOTLOGIN = [w for x in LOGINP for w in (HLOAD if x == 'require "db.php";' else [] if x == 'require "tools.php";' else [x])]
BOARD4 = L(*BOARD[:BOARD.index(READ[0])], *ME, *BOARD[BOARD.index(READ[0]):BOARD.index(H1[0]) + 1], *STAFFBAR, *BOARD[BOARD.index(H1[0]) + 1:])
BOARD40 = L(*BOARD[:BOARD.index(READ[0])], *ME, "", *BOARD[BOARD.index(READ[0]):BOARD.index(H1[0]) + 1], "", *BOARD[BOARD.index(H1[0]) + 1:])
BOARD40 = [w for k, w in enumerate(BOARD40) if not (w == "" and BOARD40[k - 1] == ME[0])]
DELL = L('  if ($me !== "") {', '    $id = $row["id"];', '    $a = "delete.php?id=$id";', "    echo \"<p><a href='$a'>\";", '    echo "Delete</a></p>";', "  }")
BOARD5 = [w for x in BOARD4 for w in ([x, *DELL] if x == ITEM[-2] else [x])]
FINDM = L('$sql = "SELECT *', "  FROM messages", '  WHERE id = :id";', PREP, *run(("id", "$id")), "$row = $stmt->fetch();", "if ($row === false) {", '  echo "Message not found.";', "  exit;", "}")
SUREM = L("<h1>Delete this message?</h1>", "<p><?= $text ?></p>", '<form method="post">', *TFIELD, "<button>Yes, delete</button>", "</form>", '<p><a href="index.php">No', "</a></p>")
DELETE = L("<?php", START, *HLOAD, "staff_only();", '$id = $_GET["id"] ?? "";', "if (token_ok()) {", '  $sql = "DELETE', "    FROM messages", '    WHERE id = :id";', "  " + PREP, *tab(run(("id", "$id"))), "  " + BACKTO, "}", *FINDM, '$text = e($row["message"]);', "?>", *SUREM)
START_D = L("<?php", START, *HLOAD, "", "?>")
BASE = {**DBH, **TOOLSH, **STAFF_F}
HOTEL = {"index.php": BOARD5, "login.php": HOTLOGIN, "logout.php": OUTP, "delete.php": DELETE, **TAB, **BASE}   # the finished site

ALT = {
    "roles": "Two groups. Guests can read the messages and post a message. The staff can do the same, and they can also log in, delete a message and log out.",
    "files": "The files of the board. The visitor opens index.php, login.php, logout.php and delete.php. These pages load four helpers: db.php opens the database, tables.php makes the tables, staff.php holds the staff and tools.php has the functions.",
    "table": "The table messages with its five columns: id, name, topic, message and posted. PHP sends the name, the topic and the message. The database fills in the id and the time.",
    "post": "The way of a message. The guest presses Post. PHP asks: is the token right? Are there errors? If all is fine, it saves the message and opens the board again. If not, it shows the errors and keeps the typed text.",
    "views": "The same board seen by two people. The guest sees the messages and a link Staff login. Ana from the staff sees the same messages, but each one has a Delete link, and there is a Log out button.",
    "three": "Three questions before a message is deleted. Is somebody logged in? Did the form have the right token? Does the message exist? Only after three times yes, the message is deleted.",
    "real": "From practice to a real site. In this course, only you can see the board. A real site also needs PHP hosting, https, a new password for each person, backups and somebody who reads the posts.",
}

T.update({
    "Role": {"word": "Role", "say": "A group of people who may do the same things on a site.", "eg": "guest, staff"},
    "Feature": {"word": "Feature", "say": "One thing that a site can do.", "eg": "post a message"},
    "Personal data": {"word": "Personal data", "say": "Facts about a real person. Show as little of it as you can.", "eg": "a room number"},
    "IF NOT EXISTS": {"word": "IF NOT EXISTS", "say": "Makes the table only the first time.", "eg": "CREATE TABLE IF NOT EXISTS", "mark": "IF NOT EXISTS"},
    "DEFAULT": {"word": "DEFAULT", "say": "The value that a column gets if you send none.", "eg": "posted TEXT DEFAULT ...", "mark": "DEFAULT"},
    "CURRENT_TIMESTAMP": {"word": "CURRENT_TIMESTAMP", "say": "The date and the time now, in world time (UTC).", "eg": "2026-12-26 09:30:00"},
    "nl2br() 2": {"word": "nl2br()", "say": "Puts a br tag at each new line. Use it after e().", "eg": "nl2br(e($text))", "mark": "nl2br"},
    "Moderate": {"word": "Moderate", "say": "Read what people post, and delete what does not belong there.", "eg": "delete.php"},
    "HTTPS": {"word": "HTTPS", "say": "Locks the data on its way between the browser and the server.", "eg": "https://", "mark": "https"},
    "Backup": {"word": "Backup", "say": "A copy of your data in another safe place.", "eg": "a copy of hotel.db"},
})

REM = {
    1: ["Write down who uses the site and what each person may do.",
        "Build in small steps, and test after each one.",
        "Do not ask for data that you do not need.",
        "Never show a room number on a public page. A stranger could learn who is in which room."],
    2: ["<code>IF NOT EXISTS</code> makes a file safe to load on every page.",
        "Let the database fill in the ID and the time.",
        "Use <code>NOT NULL</code> for a column that must have a value."],
    3: ["Check on the server that the topic is on your list. A visitor can send any word.",
        "First <code>e()</code>, then <code>nl2br()</code>.",
        "Save only if the token is right and there are no errors. Then redirect."],
    4: ["The board is one page for everybody. The session decides what each person sees.",
        "What a page does not show can still be sent. So the check belongs in each file."],
    5: ["Hiding the Delete link is only for the eye. <code>staff_only()</code> in <code>delete.php</code> is the lock.",
        "Ask, check the token, delete only one row, and go back."],
    6: ["Read data with a prepared query, and show it with <code>e()</code>.",
        "Change data only with POST, a token and a redirect.",
        "Save hashes, not passwords.",
        "Check on every page who is there."],
}

GUEST = {"name": "Leo", "topic": "Pool", "msg": "Is the pool open?"}
lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "plan-the-board", "title": "Plan the Message Board",
 "summary": "Decide what guests and staff can do on the board, and which files and tables you need.",
 "steps": [
  learn("A board for a hotel",
        "<p>The Sea View Hotel wants a page where guests write to each other: about the food, the pool and trips. The staff want to delete messages that do not belong there.</p>"
        "<p>You know everything that you need. In this section, you build the whole site: first the table, then the board, the login and the delete page.</p>"
        "<p>Start with the people. A <strong>role</strong> is a group that may do the same things. A <strong>feature</strong> is one thing that the site can do.</p><!--term--><!--term-->",
        ["Role", "Feature"], image=img("php2-hotel-roles", ALT["roles"])),
  quiz("Which feature is only for the staff?",
       ["Delete a message", "Read the messages", "Post a message", "Choose a topic"],
       "Guests can read and post. Only the staff can delete, so this feature needs a login."),
  learn("What do you ask for?",
        "<p>Somebody at the hotel has an idea: \"Let the guests type their room number, so we know who wrote it.\" Is that good?</p>"
        "<p>No! Everybody can read the board. A stranger could learn that Ana is in room 214, and that she is on a trip today. A name and a room number are <strong>personal data</strong>.</p><!--term-->"
        "<p>So the board asks for only three things: a first name, a topic and the message.</p>",
        ["Personal data"]),
  quiz("Which question belongs in the form of a public board?",
       ["What is the topic?", "What is your room number?", "When do you leave the hotel?", "What is your phone number?"],
       "The topic helps the readers, and it tells nothing about the guest. The other three can help a thief."),
  learn("The files",
        "<p>One file for each job makes a big site easy to read. Four files are pages that a browser opens. The other four are helpers that the pages load.</p>"
        + ul("Ready: <code>db.php</code>, <code>staff.php</code> and <code>tools.php</code>. You know them from Section 5. This <code>db.php</code> opens a new database, <code>hotel.db</code>.", "You write: <code>tables.php</code>, <code>index.php</code>, <code>login.php</code>, <code>logout.php</code> and <code>delete.php</code>."),
        image=img("php2-hotel-files", ALT["files"]), remember=REM[1]),
  true_false("tables.php is a page that the guests open.", False,
             "It is a helper. The pages load it with require. Guests open index.php."),
  fill("Match each job with its file.",
       L("The board:      [[index]].php", "Check password: [[login]].php", "Delete a post:  [[delete]].php", "Open database:  [[db]].php"), ["tools", "tables"],
       "Each file has one job, so you know where to look when something is wrong."),
  quiz("In which order is it best to build?",
       ["The table, the board, the login, the delete page", "The delete page, the login, the board, the table", "All files at once, and then test", "The login, the delete page, the table, the board"],
       "Each step uses the one before it, and you can test after each step. You cannot delete a message before there are messages."),
 ]})

# ---------- Lesson 2 ----------
NEWROW = L('$sql = "INSERT', "  INTO messages", "  (name, topic, message)", '  VALUES (:n, :t, :m)";', PREP, *run(("n", '"Ana"'), ("t", '"Pool"'), ("m", '"Hello!"')))
TWICE = L("<?php", 'require "db.php";', '$sql = "CREATE TABLE trips', '  (id INTEGER, place TEXT)";', "$db->query($sql);", "$db->query($sql);", 'echo "Done";')
TRYT = L("<?php", 'require "db.php";', 'require "tables.php";', *NEWROW, '$sql = "SELECT *', '  FROM messages";', ASK, "$row = $result->fetch();", 'echo $row["id"] . ": ";', 'echo $row["name"];')
MAKE = L("<?php", 'require "db.php";', '$sql = "CREATE TABLE IF', "  NOT EXISTS trips (", "  id INTEGER PRIMARY KEY,", "  place TEXT NOT NULL,", "  seats INTEGER DEFAULT 8,", "  made TEXT DEFAULT", '    CURRENT_TIMESTAMP)";', "$db->query($sql);", '$sql = "INSERT INTO trips', "  (place) VALUES (:p)\";", PREP, *run(("p", '"Turtle Bay"')), '$sql = "SELECT * FROM trips";', ASK, "$row = $result->fetch();", 'echo $row["place"] . ": ";', 'echo $row["seats"];')
SHOWT = L("<?php", 'require "db.php";', 'require "tables.php";', *NEWROW, 'echo "Saved.";')
lessons.append({"id": "make-the-tables", "title": "Make the Tables",
 "summary": "Write the file that makes the table for the messages, and let the database add the number and the time.",
 "steps": [
  learn("A table with help",
        "<p>You know <code>CREATE TABLE</code> from SQL Basic. Here it runs from PHP. There are two new parts.</p>"
        "<p>With <strong><code>DEFAULT</code></strong>, a column gets a value if you send none. And <strong><code>CURRENT_TIMESTAMP</code></strong> is the date and the time now. Together, they write down when a message was posted.</p><!--term--><!--term-->",
        ["DEFAULT", "CURRENT_TIMESTAMP"], image=img("php2-messages-table", ALT["table"]),
        code=MAKE, files=DBH, sent="Turtle Bay: 8",
        after=ul("Try it and press Run. The code sends only the place. Look at the table <code>trips</code> in <strong>Database</strong>.", "The database has filled in the ID, the 8 seats and the time.", "The time is world time (UTC). It can be some hours different from your clock."),
        cheat=[{"code": "posted TEXT DEFAULT CURRENT_TIMESTAMP", "say": "SQL. The database writes the date and the time itself."}]),
  learn("Only the first time",
        "<p>Every page of the site needs the table, so every page loads <code>tables.php</code>. But a table can be made only once. The second time, there is an error.</p>"
        "<p><strong><code>IF NOT EXISTS</code></strong> repairs this. If the table is already there, SQL does nothing, and your messages stay.</p><!--term-->",
        ["IF NOT EXISTS"], code=TWICE, files=DBH, error="Fatal error",
        after=ul("Try it and press Run. The code makes the same table two times. Read the yellow box.", "Change the first line of the SQL to <code>CREATE TABLE IF NOT</code>, and put <code>EXISTS trips</code> in the next line. Now it works."), remember=REM[2]),
  quiz("What does CREATE TABLE IF NOT EXISTS do when the table is already there?",
       ["Nothing, and the rows stay", "It deletes the rows", "It gives an error", "It makes a second table"],
       "So you can load the file on every page. The table is made only the first time."),
  quiz("A guest posts a message. Which values does your PHP send?",
       ["The name, the topic and the message", "All five values", "Only the message", "The ID and the time"],
       "The database fills in the other two: the ID and the time."),
  true_false("NOT NULL stops an empty text, such as \"\".", False,
             "An empty text is still a value. NOT NULL stops only a missing value. So PHP must check for an empty text."),
  fill("Complete the table.",
       L("CREATE TABLE IF NOT [[EXISTS]]", "  messages (", "  id INTEGER [[PRIMARY]] KEY,", "  name TEXT NOT [[NULL]],", "  posted TEXT [[DEFAULT]]", "    CURRENT_TIMESTAMP)"), ["VALUES", "SET", "THERE"],
       "PRIMARY KEY gives each row its number, and DEFAULT gives the time."),
  task("Build it: tables.php",
       "<p>Now the first file of your project. Open <code>tables.php</code> above the code, and make the table <code>messages</code>. It must be safe to load the file on every page. These are the columns:</p>"
       + ul("<code>id</code>: a whole number, the primary key.", "<code>name</code>, <code>topic</code> and <code>message</code>: texts that must have a value.", "<code>posted</code>: a text. If there is no value, it is the date and the time now.")
       + "<p>Do not forget to send the SQL with <code>query()</code>. The page <code>index.php</code> is ready. It saves one message to test your table.</p>",
       SHOWT, SHOWT, "Look at the table trips in the example. The variable $db comes from db.php, so you do not open the database again.",
       in_table("messages", "The table messages has the test message", "Make the table with the columns <code>id</code>, <code>name</code>, <code>topic</code>, <code>message</code> and <code>posted</code>.", count=1, row={"id": 1, "name": "Ana", "topic": "Pool", "message": "Hello!"}),
       in_table("messages", "The database writes the time in posted", "Write <code>posted TEXT DEFAULT CURRENT_TIMESTAMP</code>.", match={"posted": "^\\d{4}-\\d\\d-\\d\\d \\d\\d:\\d\\d"}),
       path("The page works a second time, and the messages stay", "Write <code>CREATE TABLE IF NOT EXISTS messages</code>.", in_table("messages", count=2), RUNS, do=[{"open": "index.php"}] * 2),
       code_has(r"name\s+TEXT\s+NOT\s+NULL[\s\S]*topic\s+TEXT\s+NOT\s+NULL[\s\S]*message\s+TEXT\s+NOT\s+NULL", "The three texts must have a value", "Write <code>TEXT NOT NULL</code> for <code>name</code>, <code>topic</code> and <code>message</code>.", file="tables.php"), RUNS,
       files={"tables.php": L("<?php", ""), **DBH}, solution_files={**TAB, **DBH}),
 ]})

# ---------- Lesson 3 ----------
BR = L("<?php", 'require "tools.php";', '$text = "Pools:\\n<b>big</b>";', "$a = e($text);", "$a = nl2br($a);", 'echo "<p>$a</p>";')
SHOW0 = L("<?php", *HLOAD, 'require "sample.php";', "", "?>", *H1, "<?php", "", "?>", *NOTE)
SHOWS = {**DBH, **TAB, **TOOLSH, **SAMPLE}
BSITE = {**TAB, **BASE}
lessons.append({"id": "show-and-post-messages", "title": "Show and Post Messages",
 "summary": "Build the board: a list with the newest message first, and a form that checks and saves a new one.",
 "steps": [
  learn("Lines in a message",
        "<p>A guest can press Enter in a message. The database keeps the new line, but HTML shows it as a space.</p>"
        "<p><strong><code>nl2br()</code></strong> puts a <code>&lt;br&gt;</code> tag at each new line. Use it <strong>after</strong> <code>e()</code>. If you use it before, <code>e()</code> turns your own <code>&lt;br&gt;</code> into text.</p><!--term-->",
        ["nl2br() 2"], code=BR, files=TOOLSH, sent="<p>Pools:<br />\n&lt;b&gt;big&lt;/b&gt;</p>",
        after=ul("Try it and press Run. The message has two lines, and the <code>&lt;b&gt;</code> tag is only text.", "Change the order: first <code>nl2br()</code>, then <code>e()</code>. Now you see the tag <code>&lt;br /&gt;</code> on the page."),
        cheat=[{"code": "nl2br(e($text))", "say": "Safe text that keeps its new lines."}]),
  task("Build it: show the messages",
       "<p>Start with the easy half: only show the board. The file <code>sample.php</code> puts three messages in the table, so you have something to look at. Write the two missing parts of <code>index.php</code>:</p>"
       + ul("At the top: read all the rows of <code>messages</code>, the newest first. Sort by <code>id</code>.", "Under the heading: for each message, show the name and the topic in an <code>h3</code>, such as <code>Kai: Food</code>. Under it, show the message in a paragraph, with <code>e()</code> and <code>nl2br()</code>.", "Then show the date in a paragraph, such as <code>2026-12-26</code>. These are the first 10 characters of <code>posted</code>: <code>substr($d, 0, 10)</code>."),
       SHOW0, SHOW, "Use query() and fetchAll(), because there is no value from a visitor. In the loop, make each text safe first, and then echo it.",
       in_order(["Mia: Trips", "Kai: Food", "Ana: Pool"], "The newest message is first", "Add <code>ORDER BY id DESC</code> to the SQL."), count("h3", 3, "Each message has a heading", "Send one <code><h3></code> with the name and the topic for each row."),
       from_php("p", "Try the soup!", "The messages are in paragraphs", "Send <code>$row[\"message\"]</code> in a paragraph."), none("p b") | {"label": "HTML in a message is shown as text", "fail": "Use <code>e()</code> for the message."},
       {"type": "with", "get": {}, "checks": [{"type": "count", "selector": "p", "min": 7, "label": "", "fail": ""}, {"type": "code_has", "pattern": r"substr\s*\(", "min": 1, "label": "", "fail": ""}], "label": "Each message has its date", "fail": "Take the first 10 characters of <code>posted</code> with <code>substr()</code>, and show them in a paragraph."}, RUNS,
       files=SHOWS),
  learn("The form",
        "<p>Now the other half. The form has a list with three topics. But a visitor can send any word, also without your form. So <code>$all</code> holds the allowed topics, and PHP checks the word with <code>in_array()</code>.</p>"
        "<p>The form changes data, so it needs a token. Then <code>token_ok()</code> also tells you if the form was sent.</p>",
        image=img("php2-post-a-message", ALT["post"]), remember=REM[3]),
  quiz("The form has a list with three topics. Why does PHP check the topic again?",
       ["A visitor can send any word without the list", "The list can be empty", "The browser changes the words", "The database has no topics"],
       "The list helps honest visitors. Only the check in PHP stops the others."),
  quiz("A guest writes the message and forgets the name. What should the page do?",
       ["Show an error and keep the message in the box", "Save the message with no name", "Show an empty form", "Open the login page"],
       "Nobody wants to type a long message twice. Show what is missing, and keep the rest."),
  fill("Complete the decision.",
       L("$sent = [[token_ok]]();", "$ok = $sent && [[!]]$errors;", "if ([[$ok]]) {", "  // save the message", '  [[go]]("index.php");', "}"), ["$sent", "staff_only", "==="],
       "The form was sent with the right token, and there are no errors. Then save and redirect."),
  task("Build it: post a message",
       "<p>This is the real <code>index.php</code>, with no sample messages. The form, the values and the list are ready. Two parts are missing. Write the checks first:</p>"
       + ul("An empty name: <code>No name.</code>", "A topic that is not in <code>$all</code>: <code>No topic.</code>", "An empty message: <code>No message.</code>", "A message with more than 300 characters: <code>Too long.</code>")
       + "<p>Then, under the line with <code>$ok</code>: if <code>$ok</code> is true, save the message and open <code>index.php</code> again. The columns are <code>name</code>, <code>topic</code> and <code>message</code>. The values are in <code>$n</code>, <code>$t</code> and <code>$m</code>.</p>",
       BOARD0, BOARD, 'Each check adds a message: $errors[] = "No name."; The second part is INSERT INTO with prepare() and execute(), and then go("index.php");',
       lacks("No name", "The first visit shows no errors", "Leave the block <code>if ($sent)</code> as it is."),
       sends("A good message is saved and shown", "Use <code>INSERT INTO messages (name, topic, message)</code>, and send the three values.", GUEST, in_table("messages", count=1, row={"name": "Leo", "topic": "Pool", "message": "Is the pool open?"}), has("h3", "Leo: Pool", "", ""), RUNS),
       sends("After Post, the browser opens the board again", "Write <code>go(\"index.php\");</code> under <code>execute()</code>.", GUEST, goes("index.php"), RUNS),
       sends("An empty name and an empty message are not saved", "Check <code>$n</code> and <code>$m</code>, and save only if <code>$ok</code> is true.", {"name": " ", "topic": "Food", "msg": ""}, in_table("messages", count=0), shows("No name."), shows("No message."), RUNS),
       sends("A wrong topic is not saved", "Check with <code>in_array($t, $all)</code>.", {**GUEST, "topic": "Money"}, in_table("messages", count=0), shows("No topic."), RUNS),
       sends("A message with 301 characters is not saved", "Check <code>strlen($m) > 300</code>.", {**GUEST, "msg": "a" * 301}, in_table("messages", count=0), shows("Too long."), RUNS),
       sends("A message with 300 characters is fine", "Only more than 300 is too long.", {**GUEST, "msg": "a" * 300}, in_table("messages", count=1), RUNS),
       path("A form with no token saves nothing", "Do not change the line with <code>token_ok()</code>.", in_table("messages", count=0), RUNS, do=[{"open": "index.php"}, {"post": "index.php", "send": GUEST}]),
       sends("A quote mark in a message works", "Send the values with <code>execute()</code>.", {**GUEST, "msg": "It's great"}, in_table("messages", count=1, row={"message": "It's great"}), RUNS), HAS_PREP, NO_JOIN, files=BSITE, address="index.php"),
 ]})

# ---------- Lesson 4 ----------
HL0 = L("<?php", START, *HLOAD, 'require "staff.php";', "", "?>", *LOGINP[LOGINP.index("?>") + 1:])
HS4 = {"login.php": HOTLOGIN, "logout.php": OUTP, **BSITE}
WHO = L("<?php", START, 'require "tools.php";', *ME, "?>", '<?php if ($me === "") { ?>', "<p>Hello, guest!</p>", "<?php } else { ?>", "<p>Hello, <?= e($me) ?>!</p>", "<p>You can delete posts.</p>", "<?php } ?>")
lessons.append({"id": "a-login-for-the-hotel", "title": "A Login for the Hotel Staff",
 "summary": "Let the staff log in, and show them more on the same board.",
 "steps": [
  learn("One board, two views",
        "<p>Guests and staff use the same page. But the staff see a little more: their name, a Log out button and later the Delete links.</p>"
        "<p>You do not need a second page for this. Ask the session who is there, and send other HTML. HTML between two PHP blocks is sent only if the condition is true.</p>",
        image=img("php2-two-views", ALT["views"]),
        code=WHO, files=TOOLSH, sent="<p>Hello, guest!</p>\n",
        after=ul("Try it and press Run. Nobody is logged in, so you see the first part.", "Add the line <code>$me = \"ana\";</code> above <code>?&gt;</code> and run it again. Now you see the other part.", "Open <strong>HTML sent</strong>. The part that is not for you is not there at all."), remember=REM[4]),
  quiz("A guest looks at the HTML of the board. Can the guest see the Delete links?",
       ["No, PHP does not send them", "Yes, but they are grey", "Yes, in a comment", "Only with the right browser"],
       "PHP decides before the page is sent. What it does not send, nobody can find in the HTML."),
  quiz("So is the message safe, because guests have no Delete link?",
       ["No, they can still type the address of delete.php", "Yes, nobody can delete now", "Yes, if the link is secret", "No, because the link is slow"],
       "delete.php must check the login itself. You write that in the next lesson."),
  task("Build it: login.php and logout.php",
       "<p>Two files at once. You have written both before, in Section 5. The staff table and the form are ready.</p>"
       "<p><strong><code>login.php</code></strong>: find the person, check the password, call <code>log_in($name)</code> and open <code>index.php</code>. The values come from <code>$_POST[\"name\"]</code> and <code>$_POST[\"pw\"]</code>. The message for a wrong login is already there.</p>"
       "<p><strong><code>logout.php</code></strong>: empty the session, delete it and open <code>index.php</code>. The guests can stay on the board.</p>"
       "<p>Open the two files above the code. The page <code>index.php</code> here is small and only shows who is logged in.</p>",
       L(*WHO, *OUTF, '<p><a href="login.php">', "Staff login</a></p>"), L(*WHO, *OUTF, '<p><a href="login.php">', "Staff login</a></p>"),
       "login.php has four parts: read the two values, the query, password_verify() and the if block. logout.php has three lines under require.",
       path("ana can log in with maple-river-42", "Check the password with <code>password_verify()</code>. Then call <code>log_in($name)</code> and <code>go(\"index.php\")</code>.", goes("index.php"), shows("Hello, ana!"), RUNS, do=[{"open": "login.php", "fill": ANA}]),
       path("A wrong password shows the message", "Log in only if <code>password_verify()</code> gives true.", shows(MSG), RUNS, do=[{"open": "login.php", "fill": {"name": "ana", "pw": "abc"}}]),
       path("A name that does not exist gives no warning", "Use <code>$row[\"hash\"] ?? \"\"</code>.", shows(MSG), RUNS, do=[{"open": "login.php", "fill": {"name": "zoe", "pw": "abc"}}]),
       path("Log out ends the session and opens index.php", "Write <code>$_SESSION = [];</code>, <code>session_destroy();</code> and <code>go(\"index.php\");</code>", goes("index.php"), shows("Hello, guest!"), RUNS, do=[{"open": "login.php", "fill": BEN}, {"post": "logout.php"}]),
       VERIFIES | {"file": "login.php"}, HAS_PREP | {"file": "login.php", "label": "login.php uses prepare()"}, NO_JOIN | {"file": "login.php"},
       files={"login.php": HL0, "logout.php": L("<?php", START, 'require "tools.php";', ""), **BSITE}, solution_files={**HS4, "logout.php": [w.replace("login.php", "index.php") for w in OUTP]}, address="index.php"),
  task("Build it: the board knows you",
       "<p>Now put it on the board. The name is in <code>$me</code>. Under the heading, add this:</p>"
       + ul("If nobody is logged in: a link to <code>login.php</code> with the words <code>Staff login</code>.", "If somebody is logged in: <code>Hello, ana!</code> with the right name, and a button <code>Log out</code>. It sends a form with POST to <code>logout.php</code>."),
       BOARD40, BOARD4, 'Use the pattern from the first step of this lesson: <?php if ($me === "") { ?> ... <?php } else { ?> ... <?php } ?>',
       has("a[href='login.php']", "Staff login", "A guest sees the link Staff login", "Write <code><a href=\"login.php\">Staff login</a></code> in the first part."), lacks("Log out", "A guest sees no Log out button", "The button belongs in the <code>else</code> part."),
       path("ana sees her name and a Log out button", "Show <code>Hello, <?= e($me) ?>!</code> and the form in the <code>else</code> part.", shows("Hello, ana!"), {"type": "count", "selector": "form[action='logout.php'][method=post i] button", "min": 1, "label": "", "fail": ""}, lacks("Staff login", "", ""), RUNS, do=[{"open": "login.php", "fill": ANA}]),
       path("ana can still post a message", "Do not change the form for messages.", has("h3", "Leo: Pool", "", ""), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}]),
       code_has(r"\be\s*\(\s*\$me\s*\)", "The name goes through e()", "Write <code><?= e($me) ?></code>."), RUNS,
       files={**HS4, "logout.php": [w.replace("login.php", "index.php") for w in OUTP]}, address="index.php"),
 ]})
OUTH = [w.replace("login.php", "index.php") for w in OUTP]
HOTEL["logout.php"] = OUTH
HS5 = {"login.php": HOTLOGIN, "logout.php": OUTH, **BSITE}

# ---------- Lesson 5 ----------
FIRSTM = {"first.php": L("<?php", '$sql = "INSERT OR IGNORE', "  INTO messages", "  (id, name, topic, message)", "  VALUES", "  (1, 'Max', 'Food',", "    'Buy cheap watches!')\";", "$db->query($sql);")}
BOARDX = [w for x in BOARD4 for w in ([x, ""] if x == ITEM[-2] else [x])]
ORDERQ = L("staff_only();", "if ([[token_ok]]()) {", '  $sql = "[[DELETE]]', "    FROM messages", '    WHERE [[id]] = :id";')
lessons.append({"id": "delete-a-post", "title": "Delete a Post",
 "summary": "Give the staff a Delete link and a safe page behind it. Then the board is finished.",
 "steps": [
  learn("Somebody must read the posts",
        "<p>\"Buy cheap watches!\" On every public board, some people post adverts, or say bad things about others. So somebody must <strong>moderate</strong> it: read the posts, and delete what does not belong there.</p><!--term-->"
        "<p>You need two things: a link for the staff on the board, and the page <code>delete.php</code> behind it. This page asks three questions before it deletes.</p>",
        ["Moderate"], image=img("php2-three-questions", ALT["three"]), remember=REM[5]),
  quiz("Which line comes first in delete.php, after the require lines?",
       ["staff_only();", "if (token_ok()) {", "$stmt->execute(...);", 'go("index.php");'],
       "First ask who is there. If it is a guest, nothing else on this page may run."),
  quiz("Why does the Delete link open a question, and not delete at once?",
       ["A link uses GET, and GET must change nothing", "The question makes the page faster", "The database needs the question", "Guests want to see the question"],
       "Programs open links by themselves. And a finger can slip. So the button with POST does the work."),
  fill("Complete the start of the page.", ORDERQ, ["staff_only", "UPDATE", "name"],
       "The login check, the token check and then a DELETE for exactly one row."),
  task("Build it: the Delete link",
       "<p>On the board, each message gets a link for the staff. In the loop, under the date, write this:</p>"
       + ul("If somebody is logged in, show a link with the word <code>Delete</code>. It opens <code>delete.php?id=...</code> with the ID of this message.", "Guests must not see it."),
       BOARDX, BOARD5, 'In the loop: if ($me !== "") { ... } The ID is in $row["id"]. Build the address first: $a = "delete.php?id=$id";',
       path("A guest sees no Delete link", "Put the link in <code>if ($me !== \"\") { }</code>.", count("a[href*='delete.php']", 0), RUNS, do=[{"open": "index.php", "fill": GUEST}]),
       path("ana sees a Delete link with the right ID", "Take the ID from the row: <code>$row[\"id\"]</code>", has("a[href$='delete.php?id=1']", "Delete", "", ""), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}]),
       path("Each message has its own link", "Write the link inside the loop.", count("a[href*='delete.php?id=']", 2), has("a[href$='delete.php?id=2']", "Delete", "", ""), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}, {"fill": GUEST}]), files=HS5, address="index.php"),
  task("Build it: delete.php",
       "<p>The last file. Open <code>delete.php</code> above the code and write it:</p><ol>"
       "<li>Only the staff can open it.</li>"
       "<li>Read the ID from the address.</li>"
       "<li>If the form was sent with the right token, delete this one message and open <code>index.php</code>.</li>"
       "<li>If not, find the message. If it does not exist, show <code>Message not found.</code> and stop.</li>"
       "<li>Show the question <code>Delete this message?</code> in an <code>h1</code>, and the message in a paragraph.</li>"
       "<li>Add a form with POST, a token and the button <code>Yes, delete</code>. Add a link <code>No</code> to the board.</li></ol>"
       "<p>Then test the whole site: post as a guest, log in, delete, log out. Well done!</p>",
       BOARD5, BOARD5, "Take the page from Section 4, Lesson 5, and add staff_only() and token_ok(). The form needs no hidden ID, because it goes to the same address, with ?id=... in it.",
       path("A guest who types the address is sent to login.php", "Write <code>staff_only();</code> under the <code>require</code> lines.", goes("login.php"), lacks("Delete this", "", ""), RUNS, do=[{"open": "index.php", "fill": GUEST}, {"open": "delete.php?id=1"}]),
       path("ana sees the question and the message, and nothing is deleted yet", "Delete only inside <code>if (token_ok()) { }</code>.", has("h1", "Delete this message?", "", ""), shows("Is the pool open?"), has("a[href='index.php']", "No", "", ""), in_table("messages", count=1), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}, {"open": "delete.php?id=1"}]),
       path("The button deletes only this message", "Use <code>DELETE FROM messages WHERE id = :id</code>.", in_table("messages", count=1, row={"message": "Second"}), goes("index.php"), lacks("Is the pool open", "", ""), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}, {"fill": {**GUEST, "msg": "Second"}}, {"open": "delete.php?id=1", "fill": {}}]),
       path("A form with no token deletes nothing", "Check <code>token_ok()</code> before you delete.", in_table("messages", count=1), do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}, {"post": "delete.php?id=1", "send": {"yes": "1"}}]),
       path("A guest cannot delete with a form", "<code>staff_only();</code> must be above the delete block.", in_table("messages", count=1), do=[{"open": "index.php", "fill": GUEST}, {"post": "delete.php?id=1", "send": {"yes": "1"}}]),
       path("A number that does not exist shows: Message not found.", "Check <code>if ($row === false)</code> after <code>fetch()</code>.", shows("Message not found."), RUNS, do=[{"open": "login.php", "fill": ANA}, {"open": "delete.php?id=99"}]),
       path("HTML in the message is shown as text", "Use <code>e()</code> for the message.", none("p b"), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": {**GUEST, "msg": "<b>Hi</b>"}}, {"open": "delete.php?id=1"}]),
       HAS_PREP | {"file": "delete.php", "label": "delete.php uses prepare()"}, NO_JOIN | {"file": "delete.php"},
       files={"delete.php": START_D, **HS5}, solution_files={"delete.php": DELETE, **HS5}, address="index.php", project=True),
 ]})

# ---------- Lesson 6 ----------
TABLESX = [w for x in TABLES for w in ([x, "  shown INTEGER DEFAULT 0,"] if x == "  message TEXT NOT NULL," else [x])]
WAIT0 = L("<?php", START, *HLOAD, "staff_only();", "", "?>", "<h1>Waiting</h1>")
WAITS = L("<?php", START, *HLOAD, "staff_only();", '$id = $_POST["id"] ?? "";', "if (token_ok()) {", '  $sql = "UPDATE messages', "    SET shown = 1", '    WHERE id = :id";', "  " + PREP, *tab(run(("id", "$id"))), '  go("wait.php");', "}", '$sql = "SELECT *', "  FROM messages", '  WHERE shown = 0";', ASK, "$rows = $result->fetchAll();", "?>", "<h1>Waiting</h1>", "<?php", "foreach ($rows as $r) {", '  $m = e($r["message"]);', '  $id = $r["id"];', "?>", "<p><?= $m ?></p>", '<form method="post">', *TFIELD, '<input type="hidden"', ' name="id"', ' value="<?= $id ?>">', "<button>Show it</button>", "</form>", "<?php } ?>")
BOARDW = [w for x in BOARD5 for w in ([x, "  WHERE shown = 1"] if x == READ[1] else [x])]
lessons.append({"id": "php-and-sql-final-quiz", "title": "Final Quiz and Certificate",
 "summary": "Check what you learned in the whole course, print your certificate and see what a real site needs.",
 "certificate": True, "certificate_text": "and built a hotel message board with PHP and SQL: messages in a database, a staff login and a safe way to delete posts.",
 "steps": [
  learn("Final review",
        "<p>You built a site that remembers. That is what most of the web does: shops, boards, schools and banks. Well done!</p><ol><li>Answer ten questions about the whole course.</li><li>Fill in the gaps in one piece of code.</li><li>See how to run your board on your own computer. This is extra.</li><li>Try the last challenge, if you like.</li><li>Print your certificate.</li></ol>",
        remember=REM[6]),
  quiz("Which line opens a database?",
       ['$db = new PDO("sqlite:hotel.db");', '$db = open("hotel.db");', '$db->query("hotel.db");', '$db = require "hotel.db";'],
       "PDO is the class that works with databases. The text says which kind it is and where the file is."),
  quiz("A query finds 12 rows. Which line gives you all of them in an array?",
       ["$rows = $stmt->fetchAll();", "$rows = $stmt->fetch();", "$rows = $stmt->rowCount();", "$rows = $db->lastInsertId();"],
       "fetch() gives one row, and fetchAll() gives all that are left."),
  predict("what the page shows for index.php?id=2", L("<?php", 'require "db.php";', 'require "tables.php";', 'require "sample.php";', '$id = $_GET["id"] ?? "";', '$sql = "SELECT *', "  FROM messages", '  WHERE id = :id";', PREP, *run(("id", "$id")), "$row = $stmt->fetch();", '$n = $row["name"] ?? "No";', "echo $n;"),
          ["Kai", "No", "2", "An error"],
          "The value 2 goes to :id, and the query finds the message of Kai.", files=SHOWS, address="index.php?id=2", sent="Kai"),
  quiz("What stops SQL injection?",
       ["prepare() and execute()", "htmlspecialchars()", "A longer password", "A redirect"],
       "The SQL and the value go to the database apart, so the value can never become SQL."),
  quiz("What stops HTML in a message from working on your page?",
       ["e() when you show it", "prepare() when you save it", "trim() when you read it", "NOT NULL in the table"],
       "The placeholder protects the query. e() protects the page. You need both."),
  true_false("After a successful save, you should send the browser to another page.", True,
             "Then Reload does not send the form again, and the row is not saved twice."),
  quiz("What is wrong with DELETE FROM messages?",
       ["It has no WHERE, so it deletes everything", "It needs a star", "It must be SELECT", "The table name needs quotes"],
       "Without WHERE, every row matches, and there is no way back."),
  quiz("What do you save for a password?",
       ["The text from password_hash()", "The password in capital letters", "The password backwards", "The session ID"],
       "A hash cannot be turned back. password_verify() checks a typed password with it."),
  quiz("Where does the site remember that Ana is logged in?",
       ["In the session on the server", "In the HTML of the page", "In the address", "In tools.php"],
       "The browser has only the session ID. The name is on the server."),
  quiz("Ana is logged in, and another site sends a form to your page. What stops it?",
       ["The token", "The hash", "The login check", "The placeholder"],
       "The login check says yes, because it is really Ana's browser. Only the token shows that the form is not yours."),
  fill("Complete a safe page that changes data.",
       L("[[session_start]]();", 'require "tools.php";', "[[staff_only]]();", "if (token_ok()) {", "  $stmt = $db->[[prepare]]($sql);", "  $stmt->execute([$id]);", '  [[go]]("index.php");', "}"), ["query", "echo", "session_destroy"],
       "Start the session, check who is there, check the token, change the row and send the browser on."),
  learn("Run it on your own computer",
        "<p>This step is extra, and you need a computer. Your board is real PHP, so it runs outside this course too.</p>"
        "<ol><li>Go back to the last task of Lesson 5. Press <strong>Save</strong>. You get a ZIP file with all your files.</li><li>Open the ZIP file, and put the files in one folder.</li><li>Install PHP from <code>php.net</code>.</li><li>Open a terminal window in the folder. Type <code>php -S localhost:8000</code> and press Enter.</li><li>Open <code>http://localhost:8000</code> in your browser.</li></ol>"
        "<p>If PHP says <code>could not find driver</code>, the part for SQLite is switched off. Open the file <code>php.ini</code>, find the line <code>;extension=pdo_sqlite</code> and delete the semicolon.</p>"
        "<p>PHP makes the file <code>hotel.db</code> in your folder. Your messages are still there tomorrow.</p>"),
  learn("From practice to a real site",
        "<p>Only you can see your board now. Before real guests can use it, a hotel needs more:</p>"
        + ul("A web host that runs PHP. The database file must be outside the public folder, so nobody can download it.", "<strong>HTTPS</strong>, so nobody can read a password on its way.", "A new password for each member of the staff. Everybody who takes this course knows the ones in <code>staff.php</code>.", "A <strong>backup</strong> every day.", "Somebody who reads the posts.")
        + "<!--term--><!--term--><p>Many companies use another database, MySQL or MariaDB. Then the text for <code>new PDO</code> is different, and some SQL words too. But <code>prepare()</code>, <code>execute()</code> and <code>fetchAll()</code> are the same.</p>",
        ["HTTPS", "Backup"], image=img("php2-real-site", ALT["real"])),
  task("Challenge (optional): wait for a yes",
       "<p>This task is extra. You can go on without it and still get your certificate.</p>"
       "<p>The hotel wants to read each message before the guests see it. The table now has a new column, <code>shown</code>. It is 0 for a new message, and the board shows only messages with a 1. Both files are ready.</p>"
       "<p>Write the new page <code>wait.php</code>:</p><ol>"
       "<li>Only the staff can open it.</li>"
       "<li>Show every message with <code>shown = 0</code> in a paragraph.</li>"
       "<li>Under each one, put a form with POST, a token, a hidden field <code>id</code> and the button <code>Show it</code>.</li>"
       "<li>The button sets <code>shown</code> to 1 for this message, and opens <code>wait.php</code> again.</li></ol>",
       BOARDW, BOARDW, "This is an UPDATE with a WHERE. The page is like delete.php, but with a loop and one small form for each message.",
       path("A new message is not on the board yet", "Do not change index.php.", count("h3", 0), in_table("messages", count=1), RUNS, do=[{"open": "index.php", "fill": GUEST}]),
       path("A guest cannot open wait.php", "Write <code>staff_only();</code> at the top.", goes("login.php"), RUNS, do=[{"open": "wait.php"}]),
       path("wait.php shows the message to ana", "Read the rows with <code>WHERE shown = 0</code>.", shows("Is the pool open?"), has("form button", "Show it", "", ""), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}, {"open": "wait.php"}]),
       path("After Show it, the message is on the board", "Use <code>UPDATE messages SET shown = 1 WHERE id = :id</code>.", has("h3", "Leo: Pool", "", ""), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}, {"open": "wait.php", "fill": {"id": "1"}}, {"open": "index.php"}]),
       path("The other messages still wait", "The <code>UPDATE</code> needs a <code>WHERE</code>.", in_table("messages", row={"id": 2, "shown": 0}), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}, {"fill": GUEST}, {"open": "wait.php", "fill": {"id": "1"}}]),
       path("A form with no token changes nothing", "Check <code>token_ok()</code>.", in_table("messages", row={"id": 1, "shown": 0}), do=[{"open": "login.php", "fill": ANA}, {"fill": GUEST}, {"post": "wait.php", "send": {"id": "1"}}]),
       files={"wait.php": WAIT0, "delete.php": DELETE, **HS5, "tables.php": TABLESX}, solution_files={"wait.php": WAITS, "delete.php": DELETE, **HS5, "tables.php": TABLESX}, address="index.php", optional=True),
  learn("What next?",
        "<p>You finished PHP and SQL. You can build a site with a database, a login and safe forms. That is a big step.</p><ul>"
        "<li>Learn to join tables with <a href=\"../sql-course-2/index.html\">SQL Intermediate</a>. Then your board can count the messages of each guest.</li>"
        "<li>Add <a href=\"../js-course/index.html\">JavaScript Basic</a>, and your pages can react without a reload.</li>"
        "<li>Make the board look good with <a href=\"../css-course/index.html\">CSS Basic</a>.</li>"
        "<li>Use the <a href=\"section-6-notes.html\">Section 6 notes</a> for more practice.</li></ul>"
        "<p>Or change the board into something of your own: a book club, a sports team or a recipe box. The pattern stays the same.</p>"
        "<p>Press <strong>Finish lesson</strong> to print your certificate.</p>"),
 ]})
set_letters(lessons, ("ACBDCABDBDACDCBA" * 3)[:sum(1 for le in lessons for s in le["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    save("section-6.json", lessons)
