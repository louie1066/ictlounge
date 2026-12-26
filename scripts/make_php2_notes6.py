"""Builds content/php-course-2/notes-6.json (PHP and SQL, Section 6 notes). Run: python3 scripts/make_php2_notes6.py
Key word cards, alt text and Remember points come from make_php2_section6.py. "sent", "error" and "visits" on an example are for scripts/test_php_course.py only."""
from make_php2_notes1 import task, terms
from make_php2_notes2 import swap
from make_php2_notes3 import save_notes
from make_php2_section6 import (ALT, ANA, ASK, BOARD, BOARD4, BOARD5, BSITE, DBH, DELETE, HOTEL, HS5, L, MAKE, ME, OUTF, PREP, REM, SHOW, SHOWS, START, TOOLSH, WHO, run)


def im(name, key):
    return {"src": f"php-course-2/{name}.svg", "alt": ALT[key]}


SITE = {k: v for k, v in HOTEL.items() if k != "index.php"}
COUNTT = L("<?php", 'require "db.php";', 'require "tables.php";', 'require "sample.php";', "")

concepts = [
 {"id": "make-the-tables", "lesson": "make-the-tables", "title": "Plan the site and make the table",
  "intro": "<p>First decide on the <strong>roles</strong> (guest and staff) and the <strong>features</strong>. Ask for as little <strong>personal data</strong> as you can. Then make the table. <strong><code>IF NOT EXISTS</code></strong> makes it only once. <strong><code>DEFAULT</code></strong> with <strong><code>CURRENT_TIMESTAMP</code></strong> writes down the time.</p>",
  "terms": terms("Role", "Feature", "Personal data", "IF NOT EXISTS", "DEFAULT", "CURRENT_TIMESTAMP"),
  "steps": ["Write down who uses the site, and what each person may do.", "Choose the columns of the table.", "Write <code>tables.php</code> with <code>CREATE TABLE IF NOT EXISTS</code>.", "Load it on every page with <code>require</code>.", "Test it with one row."],
  "images": [im("php2-hotel-roles", "roles"), im("php2-hotel-files", "files"), im("php2-messages-table", "table")],
  "example": {"title": "a table with default values", "intro": "<p>Click <strong>Try it</strong> and press Run. Then look at the table <code>trips</code> in <strong>Database</strong>.</p>",
              "code": MAKE, "files": DBH, "sent": "Turtle Bay: 8",
              "explain": ["The code sends only the place.", "<code>seats</code> gets 8, because this is its default value.", "<code>made</code> gets the date and the time, in world time."]},
  "mistakes": [
    {"wrong": "CREATE TABLE messages", "why": "This works only one time. The second visitor gets an error.", "right": "CREATE TABLE IF NOT EXISTS\n  messages"},
    {"wrong": "DROP TABLE messages\n(to start again)", "why": "On a real site, all the messages of the guests are gone.", "right": "Use IF NOT EXISTS"},
    {"wrong": "room TEXT", "why": "Everybody can read the board. A room number helps a thief.", "right": "Do not ask for the room"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "A bigger bus", "Change the table, so that a new trip has 20 seats.", MAKE, swap(MAKE, ("  seats INTEGER DEFAULT 8,", "  seats INTEGER DEFAULT 20,")), "The default value is in the line with <code>seats</code>.") | {"files": DBH},
    task("Medium", "How many messages?", "The table <code>messages</code> has three sample messages. Count them with SQL, and show <code>3 messages</code>.", COUNTT, L(*COUNTT[:-1], '$sql = "SELECT COUNT(*) AS n', '  FROM messages";', ASK, "$row = $result->fetch();", 'echo $row["n"];', 'echo " messages";'), "Use <code>COUNT(*) AS n</code> and <code>fetch()</code>.") | {"files": SHOWS},
    task("Challenge", "A table for the pool", "Make a table <code>towels</code> with the columns <code>id</code>, <code>colour</code> (it must have a value) and <code>clean</code> (a whole number, 1 if you send nothing). Add a blue towel, and show its colour and the number.", L("<?php", 'require "db.php";', ""),
         L("<?php", 'require "db.php";', '$sql = "CREATE TABLE IF', "  NOT EXISTS towels (", "  id INTEGER PRIMARY KEY,", "  colour TEXT NOT NULL,", '  clean INTEGER DEFAULT 1)";', "$db->query($sql);", '$sql = "INSERT INTO towels', "  (colour) VALUES ('blue')\";", "$db->query($sql);", '$sql = "SELECT *', '  FROM towels";', ASK, "$row = $result->fetch();", 'echo $row["colour"] . " ";', 'echo $row["clean"];'),
         "Look at the table <code>trips</code> in the example.", "The page shows <code>blue 1</code>.") | {"files": DBH}]},

 {"id": "show-and-post-messages", "lesson": "show-and-post-messages", "title": "Show and post messages",
  "intro": "<p>The board has two halves: a list with the newest message first, and a form. PHP checks the name, the topic and the message. <strong><code>nl2br()</code></strong> keeps the new lines of a message.</p>",
  "terms": terms("nl2br() 2"),
  "steps": ["Read and trim the three values.", "Check them, and collect the errors.", "If the token is right and there are no errors, save the message and redirect.", "Read all the messages, the newest first.", "Show the errors, the form and the list."],
  "images": [im("php2-post-a-message", "post")],
  "example": {"title": "the board for guests", "intro": "<p>Click <strong>Try it</strong> and press Run. Post two messages. In one of them, press Enter to make two lines.</p>",
              "code": BOARD, "files": BSITE, "address": "index.php",
              "explain": ["<code>$all</code> holds the allowed topics. The form and the check both use it.", "<code>token_ok()</code> is true only if our own form was sent.", "In the loop, every text goes through <code>e()</code>."]},
  "mistakes": [
    {"wrong": "$text = nl2br($text);\n$text = e($text);", "why": "e() turns the br tags into text. Use it first.", "right": "$text = e($text);\n$text = nl2br($text);"},
    {"wrong": "The list in the form\nis the only check", "why": "A visitor can send any topic without your form.", "right": "if (!in_array($t, $all)) {"},
    {"wrong": "ORDER BY name", "why": "Then the newest message can be anywhere in the list.", "right": "ORDER BY id DESC"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "The oldest first", "Show the messages in the other order: the oldest one first.", SHOW, swap(SHOW, ('  ORDER BY id DESC";', '  ORDER BY id";')), "Delete one word in the SQL.") | {"files": SHOWS},
    task("Medium", "A new topic", "Add the topic <code>Rooms</code> to the board. Post a message with it.", BOARD, swap(BOARD, ('  "Food", "Pool", "Trips"', ['  "Food", "Pool", "Trips",', '  "Rooms"'])), "You need to change only one place. The form and the check use the same list.") | {"files": BSITE, "address": "index.php"},
    task("Challenge", "Only one topic", "Let guests choose what they see. With <code>index.php?show=Food</code>, show only the messages about food. Without it, show all. Use a placeholder.", SHOW,
         swap(SHOW, ('$sql = "SELECT *', ['$s = $_GET["show"] ?? "";', '$sql = "SELECT *']), ('  ORDER BY id DESC";', ["  WHERE topic = :s", "  OR :s = ''", '  ORDER BY id DESC";']), (ASK, [PREP, *run(("s", "$s"))]), ("$rows = $result->fetchAll();", "$rows = $stmt->fetchAll();")),
         "One way: <code>WHERE topic = :s OR :s = ''</code>. The second part is true if there is no word.", "You can also use two queries and an <code>if</code>.") | {"files": SHOWS, "address": "index.php?show=Food"}]},

 {"id": "a-login-for-the-hotel", "lesson": "a-login-for-the-hotel", "title": "One board, two views",
  "intro": "<p>Guests and staff use the same page. The session says who is there, and PHP sends other HTML. But hiding a link is not a lock. Each file must check for itself.</p>",
  "terms": [],
  "steps": ["Start the session at the top of the board.", "Read the name: <code>$me = $_SESSION[\"me\"] ?? \"\";</code>", "If it is empty, show the link <code>Staff login</code>.", "If not, show the name and the <code>Log out</code> button."],
  "images": [im("php2-two-views", "views")],
  "example": {"title": "the board with a login", "intro": "<p>Click <strong>Try it</strong> and press Run. Log in as <code>ana</code> with <code>maple-river-42</code>, and log out again.</p>",
              "code": BOARD4, "files": HS5, "address": "index.php", "visits": [{"file": "login.php", "post": ANA}],
              "explain": ["The HTML between the PHP blocks is sent only if the condition is true.", "The name goes through <code>e()</code>, as every text.", "After the log out, the guest view is back."]},
  "mistakes": [
    {"wrong": '<p hidden>\n<a href="delete.php">', "why": "The link is still in the HTML. Everybody can find it there.", "right": 'if ($me !== "") {\n  // send the link\n}'},
    {"wrong": "$me = $_SESSION[\"me\"];", "why": "For a guest there is no such key, so PHP gives a warning.", "right": '$me = $_SESSION["me"]\n  ?? "";'}],
  "remember": REM[4],
  "practice": [
    task("Easy", "A friendly hello", "Change the text for guests from <code>Hello, guest!</code> to <code>Welcome to our board!</code>", WHO, swap(WHO, ("<p>Hello, guest!</p>", ["<p>Welcome to our", "board!</p>"])), "Change only the HTML in the first part.") | {"files": TOOLSH},
    task("Medium", "The name in the box", "If somebody from the staff is logged in, put their name in the box <code>Name</code> before they type. Hint: change the line that reads <code>$_POST[\"name\"]</code>.", BOARD4, swap(BOARD4, ('$n = $_POST["name"] ?? "";', ['$n = $_POST["name"]', '  ?? $_SESSION["me"] ?? "";'])), "You can write <code>??</code> two times. PHP takes the first value that is there.") | {"files": HS5, "address": "index.php"},
    task("Challenge", "Staff posts stand out", "Show the messages of <code>ana</code> and <code>ben</code> with <code>(staff)</code> after the topic. Think about it: is this safe?", BOARD4, swap(BOARD4, ('  echo "<h3>$h</h3>";', ['  $team = ["ana", "ben"];', '  $x = $row["name"];', "  if (in_array($x, $team)) {", '    $h .= " (staff)";', "  }", '  echo "<h3>$h</h3>";'])),
         "Compare the name in the row with a list.", "It is <strong>not</strong> safe: a guest can type the name <code>ana</code>. A real board has a column that only your code fills in, from the session.") | {"files": HS5, "address": "index.php"}]},

 {"id": "delete-a-post", "lesson": "delete-a-post", "title": "Delete a post, and a real site",
  "intro": "<p>Somebody must <strong>moderate</strong> a public board. The page <code>delete.php</code> asks three questions before it deletes. Before real guests use the board, you also need <strong>HTTPS</strong>, new passwords and a <strong>backup</strong>.</p>",
  "terms": terms("Moderate", "HTTPS", "Backup"),
  "steps": ["<code>staff_only();</code> stops the guests.", "<code>if (token_ok())</code>: delete one row and go back.", "If not, find the message and show the question.", "The form has a token and a button. The link <code>No</code> goes back."],
  "images": [im("php2-three-questions", "three"), im("php2-real-site", "real")],
  "example": {"title": "the finished board", "intro": "<p>Click <strong>Try it</strong> and press Run. This is the whole site. Post a message, log in as <code>ana</code> with <code>maple-river-42</code>, and delete it.</p>",
              "code": BOARD5, "files": SITE, "address": "index.php", "visits": [{"file": "login.php", "post": ANA}, {"file": "delete.php", "get": {"id": "1"}}],
              "explain": ["All the files are above the code. Read them one by one.", "The Delete link is only for the staff.", "<code>delete.php</code> checks the login again."]},
  "mistakes": [
    {"wrong": "if (token_ok()) {\n  // delete\n}\nstaff_only();", "why": "A guest has a token too, because guests can post. So the login check must come first.", "right": "staff_only();\nif (token_ok()) {\n  // delete\n}"},
    {"wrong": "DELETE FROM messages\n  WHERE name = :name", "why": "This deletes every message of this guest. Use the ID.", "right": "DELETE FROM messages\n  WHERE id = :id"},
    {"wrong": "hotel.db is in the\npublic folder", "why": "Then everybody can download your whole database.", "right": "Keep it outside that folder"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "Another word", "Change the word of the link from <code>Delete</code> to <code>Remove</code>. Log in as <code>ben</code> with <code>sunny-desk-17</code> to see it.", BOARD5, swap(BOARD5, ('    echo "Delete</a></p>";', '    echo "Remove</a></p>";')), "The word is in the loop, in the part for the staff.") | {"files": SITE, "address": "index.php"},
    task("Medium", "How many posts?", "Above the list, show the number of messages to the staff only, such as <code>Messages: 2</code>.", BOARD5, swap(BOARD5, (OUTF[-1], [OUTF[-1], "<p>Messages:", "<?= count($rows) ?></p>"])) if BOARD5.count(OUTF[-1]) == 1 else [x for k, w in enumerate(BOARD5) for x in ([w, "<p>Messages:", "<?= count($rows) ?></p>"] if w == OUTF[-1] and BOARD5[k - 1] == OUTF[-2] else [w])],
         "The array <code>$rows</code> is already there.", "Put it in the part for the staff.") | {"files": SITE, "address": "index.php"},
    task("Challenge", "Only old messages", "Make a page that deletes all the messages that are older than a day. Use this in your SQL: <code>posted &lt; DATETIME('now', '-1 day')</code>. Show how many it deleted. Only the staff may use it.", L("<?php", START, *SHOW[1:4], "staff_only();", ""),
         L("<?php", START, *SHOW[1:4], "staff_only();", "if (token_ok()) {", '  $sql = "DELETE', "    FROM messages", "    WHERE posted <", "    DATETIME('now',", "    '-1 day')\";", "  " + PREP, "  $stmt->execute([]);", "  $n = $stmt->rowCount();", '  echo "<p>Deleted: $n</p>";', "}", "?>", '<form method="post">', '<input type="hidden"', ' name="token"', ' value="<?= token() ?>">', "<button>Delete all</button>", "</form>"),
         "A form with a token and one button is enough.", "Your messages are new, so the page shows <code>Deleted: 0</code>.") | {"files": SITE, "address": "index.php"}]},
]

if __name__ == "__main__":
    save_notes(6, "Section 6 notes: Final project",
               "Step-by-step notes for Section 6: plan a site, make the tables, show and post messages, one page with two views, delete posts safely and what a real site needs, with diagrams, examples, common mistakes and practice tasks.", concepts)
