"""Builds content/php-course-2/section-5.json (PHP and SQL, Section 5 Staff Login). Run: python3 scripts/make_php2_section5.py
Test: python3 scripts/test_php_course.py --2 5. The ready file staff.php makes the table staff with two invented people: ana (maple-river-42) and ben (sunny-desk-17).
Their hashes have cost 8, so that a login check is quick on a phone. password_hash() with PASSWORD_DEFAULT takes about a second, so no page makes more than one hash.
tools.php grows: Lesson 5 adds log_in(), Lesson 6 adds staff_only(), token() and token_ok(). Section 6 uses all of them."""
from make_php2_section4 import BACKTO, READY, goes, in_table, path, tab
from make_php2_section3 import HAS_EXEC, HAS_PREP, NO_JOIN, PREP, run
from make_php2_section2 import ASK, HAS_E, L, LOAD, PC, RUNS, SAFE, T, code_has, fill, from_php, has, img, learn, opens, predict, quiz, save, set_letters, shows, task, true_false, ul   # noqa: F401
from make_php_section5 import in_order, lacks
from make_php_section8 import none, sends, visit
from make_php_section9 import count

START = "session_start();"
STAFF_F = {"staff.php": L("<?php", '$sql = "CREATE TABLE IF', "  NOT EXISTS staff (", "  staff_id INTEGER", "    PRIMARY KEY,", "  name TEXT UNIQUE,", '  hash TEXT NOT NULL)";', "$db->query($sql);", '$sql = "INSERT OR IGNORE', "  INTO staff (name, hash)", '  VALUES (:name, :hash)";', PREP,
                          "$h = '$2y$08$XZ.M0uZYn6iu';", "$h .= 'YOjSuhZJS.GiXOZ';", "$h .= '6.eSlzRA.xS69sMd';", "$h .= 'EzIHy/Ht16';", *run(("name", '"ana"'), ("hash", "$h")),
                          "$h = '$2y$08$QnB.gkyY7nKh';", "$h .= 'b1q.TAHizOalOUG';", "$h .= 'Kdg5fD8BCoitTj5i';", "$h .= 'B23iIKprGG';", *run(("name", '"ben"'), ("hash", "$h")))}
ANA, BEN = {"name": "ana", "pw": "maple-river-42"}, {"name": "ben", "pw": "sunny-desk-17"}
LOG_IN = L("function log_in($name) {", "  session_regenerate_id(", "    true", "  );", '  $_SESSION["me"] = $name;', "}")
GUARD = L("function staff_only() {", '  $me = $_SESSION["me"]', '    ?? "";', '  if ($me === "") {', '    go("login.php");', "  }", "}")
TOKEN = L("function token() {", '  $r = bin2hex(', "    random_bytes(16)", "  );", '  $_SESSION["token"] ??= $r;', '  return $_SESSION["token"];', "}", "function token_ok() {", '  $t = $_POST["token"] ?? "";', "  return", "    hash_equals(token(), $t);", "}")
STAFF = {**READY, **STAFF_F}
STAFF5 = {**STAFF, "tools.php": READY["tools.php"] + LOG_IN}
STAFF6 = {**STAFF, "tools.php": READY["tools.php"] + LOG_IN + GUARD + TOKEN}
MSG = "Wrong name or password."
READP = ['$name = $_POST["name"] ?? "";', '$pw = $_POST["pw"] ?? "";']
FIND = L('$sql = "SELECT * FROM staff', '  WHERE name = :name";', PREP, *run(("name", "$name")), "$row = $stmt->fetch();", '$hash = $row["hash"] ?? "";')
VERIFY = L("$ok = password_verify(", "  $pw, $hash", ");")
LFORM = L('<form method="post">', "<p><label>Name:", '<input name="name">', "</label></p>", "<p><label>Password:", '<input name="pw"', ' type="password">', "</label></p>", "<button>Log in</button>", "</form>")
HASHIT = L("$h = password_hash(", "  $pw, PASSWORD_DEFAULT", ");")
TFIELD = L('<input type="hidden"', ' name="token"', ' value="<?= token() ?>">')

ALT = {
    "cookie": "A cookie in three steps. 1: PHP sends a small text to the browser: visits = 1. 2: the browser keeps it. 3: with the next request, the browser sends it back: visits = 1.",
    "session": "The browser has only a number, the session ID. The server has a box with the same number, and in the box are the data: n = 3 and me = ana. The visitor cannot see or change what is in the box.",
    "bag": "Three visits to one page. Each time, PHP takes the bag out of the session, adds a game and puts the bag back. The bag has one game, then two, then three.",
    "hash": "password_hash() turns the password maple-river-42 into a long text that starts with $2y$. An arrow goes down to the hash. The arrow back is crossed out: nobody can turn the hash into the password again.",
    "thief": "Two tables that a thief has stolen. In the first, the passwords are plain text, and the thief can use them at once. In the second, there are only hashes, and the thief cannot log in with them.",
    "verify": "The visitor types a password. The database has the hash. password_verify() takes both and answers: true or false.",
    "message": "Two login pages. The first says: No such name. An attacker now knows which names exist. The second says: Wrong name or password. The attacker learns nothing.",
    "login": "The way of a login. login.php checks the name and the password. If they are right, it makes a new session number, writes the name in the session and opens index.php. logout.php empties the session and goes back to login.php.",
    "guard": "Three pages: index.php, edit.php and delete.php. Each has a guard at the top. A visitor who is not logged in is sent to login.php, also if the visitor types the address of a page.",
    "forged": "Ana is logged in to the shop. On another site she presses a button: Get my prize. The button sends a hidden form to the shop. The browser adds her cookie, so the shop thinks that Ana wants the change.",
    "token": "The shop puts a secret token in its own form and in the session. When its form comes back, both tokens are the same, and the shop saves. The form of the other site has no token, so the shop says no.",
    "plan": "The plan of the Staff room. login.php checks the password and opens index.php. index.php is only for the staff: it shows the notes and has a form with a token. logout.php ends the session and opens login.php.",
}

T.update({
    "Cookie": {"word": "Cookie", "say": "A small text that the browser keeps for your site and sends back each time.", "eg": "visits=3", "mark": "visits"},
    "setcookie()": {"word": "setcookie()", "say": "Asks the browser to keep a cookie.", "eg": 'setcookie("visits", $n);', "mark": "setcookie"},
    "Session": {"word": "Session", "say": "Data about one visitor that stays on the server.", "eg": '$_SESSION["n"]', "mark": "$_SESSION"},
    "session_start()": {"word": "session_start()", "say": "Finds the visitor's session, or starts a new one.", "eg": "session_start();", "mark": "session_start"},
    "Session ID": {"word": "Session ID", "say": "A long secret number in a cookie. It says which session is yours.", "eg": "PHPSESSID", "mark": "PHPSESSID"},
    "$_SESSION": {"word": "$_SESSION", "say": "An array that PHP keeps from page to page.", "eg": '$_SESSION["bag"] = $b;', "mark": "$_SESSION"},
    "unset()": {"word": "unset()", "say": "Takes one value out of the array.", "eg": 'unset($_SESSION["bag"]);', "mark": "unset"},
    "Hash": {"word": "Hash", "say": "A long text made from a password. Nobody can turn it back.", "eg": "$2y$08$XZ.M0u...", "mark": "$2y$"},
    "password_hash()": {"word": "password_hash()", "say": "Makes a hash that you can save.", "eg": "password_hash($pw, ...)", "mark": "password_hash"},
    "PASSWORD_DEFAULT": {"word": "PASSWORD_DEFAULT", "say": "Tells PHP to use the best way it knows today.", "eg": "PASSWORD_DEFAULT", "mark": "PASSWORD_DEFAULT"},
    "password_verify()": {"word": "password_verify()", "say": "Asks if a typed password fits a hash.", "eg": "password_verify($pw, $hash)", "mark": "password_verify"},
    "One message": {"word": "One message", "say": "Say the same for a wrong name and a wrong password.", "eg": MSG},
    "Log in": {"word": "Log in", "say": "Write the name in the session, after the password was right.", "eg": '$_SESSION["me"] = $name;', "mark": '"me"'},
    "New session ID": {"word": "New session ID", "say": "Give the visitor a new secret number at every login.", "eg": "session_regenerate_id(true);", "mark": "session_regenerate_id"},
    "session_destroy()": {"word": "session_destroy()", "say": "Deletes the session on the server. Use it to log out.", "eg": "session_destroy();", "mark": "session_destroy"},
    "Login check": {"word": "Login check", "say": "Sends everybody away who is not logged in.", "eg": "staff_only();", "mark": "staff_only"},
    "Forged form": {"word": "Forged form", "say": "A form on another site that sends data to your site in the name of a visitor.", "eg": "Get my prize!"},
    "Token": {"word": "Token", "say": "A secret text in your form. It shows that the form is yours.", "eg": 'name="token"', "mark": "token"},
    "token_ok()": {"word": "token_ok()", "say": "Our function that compares the token in the form with the one in the session.", "eg": "if (token_ok()) { }", "mark": "token_ok()"},
})

REM = {
    1: ["A cookie is in the visitor's browser. The visitor can read it, change it and delete it.",
        "Session data is on the server. The browser has only the session ID.",
        "<code>session_start();</code> goes at the very top, before any HTML.",
        "Never put a password or a price in a cookie."],
    2: ["Take the value out of <code>$_SESSION</code>, change it and put it back.",
        "Use <code>??</code> for the first visit, when the session is empty.",
        "Every page that uses <code>$_SESSION</code> needs <code>session_start();</code>.",
        "The session is for one visitor. The database is for everybody."],
    3: ["Never save a password. Save only its hash.",
        "Use <code>password_hash()</code>. Do not build your own way.",
        "The same password gives another hash each time. That is right.",
        "A long password is better than a short one with strange signs."],
    4: ["Find the row by the name. Then ask <code>password_verify()</code>.",
        "You cannot compare two hashes with <code>===</code>.",
        "Say only <code>Wrong name or password.</code>",
        "Send a password with POST, never in the address."],
    5: ["Logged in means: there is a name in the session.",
        "Make a new session ID at every login.",
        "Log out with a form and POST. Empty the session, and then delete it."],
    6: ["Every staff page needs the login check at its top. It is not enough to hide the link.",
        "Every form that changes data needs a token.",
        "Check on the server, before anything is changed.",
        "A real login page also needs <code>https</code>, so nobody can read the password on its way."],
    7: ["Hash for the password, session for the login, check on every page, token in every form.",
        "A visitor can type any address and send any form. Your PHP decides."],
}

VERIFIES = code_has(r"\bpassword_verify\s*\(", "The code uses password_verify()", "Write <code>password_verify($pw, $hash)</code>. It gives true or false.")
HASHES = code_has(r"\bpassword_hash\s*\(", "The code uses password_hash()", "Write <code>$h = password_hash($pw, PASSWORD_DEFAULT);</code>")
STARTS = code_has(r"\bsession_start\s*\(", "The page starts the session", "Write <code>session_start();</code> under <code><?php</code>.")

lessons = []

# ---------- Lesson 1 ----------
COOKIE = L("<?php", '$n = $_COOKIE["visits"] ?? 0;', "$n = (int) $n + 1;", 'setcookie("visits", $n);', 'echo "<p>Visit $n</p>";')
SESS = L("<?php", START, '$n = $_SESSION["n"] ?? 0;', "$n = $n + 1;", '$_SESSION["n"] = $n;', 'echo "<p>Visit $n</p>";')
LATEC = L("<h1>Hello!</h1>", "<?php", '$n = $_COOKIE["visits"] ?? 0;', "$n = (int) $n + 1;", 'setcookie("visits", $n);', 'echo "<p>Visit $n</p>";')
SOONC = L(*COOKIE[:4], "?>", "<h1>Hello!</h1>", "<?php", COOKIE[4])
BACKW = L("<?php", START, '$n = $_SESSION["n"] ?? 0;', "$n = $n + 1;", '$_SESSION["n"] = $n;', "if ($n === 1) {", '  echo "<p>Welcome!</p>";', "} else {", '  $m = "Welcome back!";', '  echo "<p>$m</p>";', '  echo "<p>Visit $n</p>";', "}")
lessons.append({"id": "cookies-and-sessions", "title": "Cookies and Sessions",
 "summary": "Find out how a site knows that you are the same visitor as a moment ago.",
 "steps": [
  learn("PHP forgets you",
        "<p>Each time a browser asks for a page, PHP starts again. It does not know if you were here a second ago. So how can a site keep you logged in?</p>"
        "<p>It gives your browser a small text to keep: a <strong>cookie</strong>. With every request, the browser sends the cookie back.</p><!--term-->"
        "<p>In PHP, <strong><code>setcookie()</code></strong> sends one. The browser's cookies are in <code>$_COOKIE</code>.</p><!--term-->",
        ["Cookie", "setcookie()"], image=img("php2-cookie", ALT["cookie"]),
        code=COOKIE, address="index.php", sent="<p>Visit 1</p>",
        after=ul("Try it and press Run. Then press <strong>↻</strong> (Reload) a few times.", "Under the page, you can see the cookie that the browser keeps.", "Press Run again. In this course, Run is like a new visitor with no cookies."),
        cheat=[{"code": 'setcookie("visits", $n);', "say": "Asks the browser to keep a cookie. Write it before any HTML."}]),
  quiz("Where is a cookie kept?",
       ["In the visitor's browser", "In the database", "In the PHP file", "In the address"],
       "The server sends it, but the browser keeps it. So the visitor can read it, change it and delete it."),
  learn("Data that stays with you",
        "<p>A visitor can open a cookie and change it. So a cookie like <code>staff=yes</code> would be a very bad login.</p>"
        "<p>A <strong>session</strong> is safer. The data stays on the server. The browser gets only a cookie with a long secret number, the <strong>session ID</strong>. It is like a ticket for a coat: the ticket has a number, and the coat stays behind the desk.</p><!--term--><!--term-->"
        "<p><strong><code>session_start()</code></strong> looks at the number and finds the right box.</p><!--term-->",
        ["Session", "Session ID", "session_start()"], image=img("php2-session", ALT["session"]),
        code=SESS, address="index.php", sent="<p>Visit 1</p>",
        after=ul("Try it and press Run. Press <strong>↻</strong> a few times. The number grows, as before.", "Look at the cookie now. <code>PHPSESSID</code> has only a secret number. The visits are not in it."),
        cheat=[{"code": START, "say": "Finds the visitor's session. The first line of the page."}], remember=REM[1]),
  quiz("What does the browser get when you use a session?",
       ["Only a secret number", "All the session data", "The password", "A copy of the database"],
       "The number says which box on the server is yours. What is in the box stays on the server."),
  true_false("You can write session_start() after the first line of HTML.", False,
             "It sends a cookie, and cookies must go before the page. Write it at the very top."),
  quiz("Which of these can be in a cookie with no problem?",
       ["The language that the visitor likes", "The price of a game in the basket", "The words staff=yes", "The visitor's password"],
       "A visitor can change a cookie. For the language, that does no harm. For a price or a login, it does."),
  fill("Complete the counter with a session.",
       L("<?php", "[[session_start]]();", '$n = [[$_SESSION]]["n"] ?? 0;', "$n = $n + 1;", '$_SESSION["n"] = [[$n]];'), ["setcookie", "$_POST", "0"],
       "First find the session. Then take the number out, add 1 and put it back."),
  task("Spot the bug: the cookie that never comes",
       "<p>Press <strong>Run</strong> and then <strong>↻</strong>. The number is always 1. Read the yellow box, and move one line.</p>",
       LATEC, SOONC, "The heading is sent before the cookie. Move the h1 line down, so that <?php is the first line. You need ?> before the heading.",
       path("The third visit shows Visit 3", "<code>setcookie()</code> must run before any HTML. Put the heading under it.", shows("Visit 3"), has("h1", "Hello!", "", ""), RUNS, do=[{"open": "index.php"}] * 3), has("h1", "Hello!", "The page still has its heading", "Do not delete the heading. Move it."), RUNS, address="index.php"),
  task("Your turn: welcome back",
       "<p>Make a page that knows a visitor. Use a session, not a cookie:</p>"
       + ul("On the first visit, show <code>Welcome!</code> in a paragraph.", "On every later visit, show <code>Welcome back!</code> in a paragraph, and the number, such as <code>Visit 2</code>, in another one."),
       L("<?php", ""), BACKW, "Count the visits as in the example. Then ask: if ($n === 1).",
       STARTS, path("The first visit shows: Welcome!", "Show it if <code>$n === 1</code>.", from_php("p", "Welcome!", "", ""), lacks("back", "", ""), RUNS, do=[{"open": "index.php"}]),
       path("The second visit shows: Welcome back! and Visit 2", "Put the new number back into <code>$_SESSION</code>.", from_php("p", "Welcome back!", "", ""), shows("Visit 2"), RUNS, do=[{"open": "index.php"}] * 2),
       path("The fourth visit shows: Visit 4", "Add 1 on each visit.", shows("Visit 4"), RUNS, do=[{"open": "index.php"}] * 4), address="index.php"),
 ]})

# ---------- Lesson 2 ----------
BFORM = L('<form method="post">', "<p><label>Game:", '<input name="game">', "</label></p>", "<button>Add</button>", "</form>")
BLIST = L("<ul>", "<?php", "foreach ($b as $game) {", "  $t = e($game);", '  echo "<li>$t</li>";', "}", "?>", "</ul>")
BAG = L("<?php", START, 'require "tools.php";', '$b = $_SESSION["bag"] ?? [];', '$game = $_POST["game"] ?? "";', 'if ($game !== "") {', "  $b[] = $game;", '  $_SESSION["bag"] = $b;', "  " + BACKTO, "}", "?>", *BFORM, *BLIST)
NOBACK = [w for w in BAG if w != '  $_SESSION["bag"] = $b;']
THEME = L("<?php", START, '$m = $_GET["mode"] ?? "";', 'if ($m !== "") {', '  $_SESSION["mode"] = $m;', "}", '$mode = $_SESSION["mode"]', '  ?? "light";', '$c = "#fff";', 'if ($mode === "dark") {', '  $c = "#9ad";', "}", "?>", '<div style="background:', ' <?= $c ?>">', "<p>Mode: light or dark</p>", "</div>", '<p><a href="?mode=dark">', "Dark</a>", '<a href="?mode=light">', "Light</a></p>")
CLR = L('<form method="post">', '<input type="hidden"', ' name="clear" value="1">', "<button>Empty bag</button>", "</form>")
BAGC0 = L(*BAG, *CLR)
BAGC = L(*BAG[:5], 'if (isset($_POST["clear"])) {', '  unset($_SESSION["bag"]);', "  " + BACKTO, "}", *BAG[5:], *CLR)
lessons.append({"id": "keep-data-in-a-session", "title": "Keep Data in a Session",
 "summary": "Build a shopping bag that stays full while a visitor goes from page to page.",
 "steps": [
  learn("A bag for each visitor",
        "<p>Ten visitors are in the shop, and each has a bag. The bags are not for the database yet, because nobody has bought anything. They belong in the session.</p>"
        "<p><strong><code>$_SESSION</code></strong> is an array. You choose the keys. A value can be a number, a text or another array.</p><!--term-->"
        "<p>There are always three steps: take the bag out, change it, put it back.</p>",
        ["$_SESSION"], image=img("php2-session-bag", ALT["bag"]),
        code=BAG, files=READY, address="index.php", visits=[{"post": {"game": "Lava Maze"}, "sent": "\n".join(BFORM) + "\n<ul>\n<li>Lava Maze</li></ul>"}],
        after=ul("Try it and press Run. Add <code>Lava Maze</code>, and then two more games.", "Press <strong>↻</strong>. The bag is still full. Nothing is in the database.", "Line 4 takes the bag out. On the first visit there is no bag, so it starts with <code>[]</code>.", "Line 8 puts the bag back."),
        cheat=[{"code": '$b = $_SESSION["bag"] ?? [];', "say": "Takes the bag out of the session, or starts an empty one."}, {"code": '$_SESSION["bag"] = $b;', "say": "Puts the bag back into the session."}]),
  quiz("Two visitors add games at the same time. What does each one see?",
       ["Only their own games", "The games of both", "Only the last game", "An empty bag"],
       "Each browser has its own session ID, so each visitor has their own data."),
  learn("Remember a choice",
        "<p>A session is also good for small choices, such as a colour. The visitor chooses once, and every page can use it.</p>"
        "<p>This changes only what this visitor sees, so a link with GET is fine.</p>",
        code=THEME, address="index.php", visits=[{"get": {"mode": "dark"}}],
        after=ul("Try it and press Run. Press <strong>Dark</strong>. Then type only <code>index.php</code> in the address and press Go. The colour stays.", "The visitor's word never goes on the page. The code only compares it with <code>dark</code>.")),
  learn("Take something out",
        "<p><strong><code>unset()</code></strong> takes one key out of the session. The other keys stay.</p><!--term-->"
        "<p>A session does not live for ever. When the visitor closes the browser, the cookie is gone. And PHP deletes sessions that nobody uses for some time.</p>",
        ["unset()"], code=L("<?php", START, '$_SESSION["bag"] = ["Golf"];', '$_SESSION["mode"] = "dark";', 'unset($_SESSION["bag"]);', "echo count($_SESSION);", 'echo $_SESSION["mode"];'), sent="1dark",
        after=ul("Try it and press Run. The session had two keys, and now it has one."), cheat=[{"code": 'unset($_SESSION["bag"]);', "say": "Takes one value out of the session."}], remember=REM[2]),
  predict("what the page shows on the first visit", L("<?php", START, '$b = $_SESSION["bag"] ?? [];', '$b[] = "Golf";', '$b[] = "Chess";', '$_SESSION["bag"] = $b;', "echo count($b);"),
          ["2", "1", "0", "Golf"],
          "On the first visit, the bag is empty. The code adds two games. On the second visit, the number is 4.", sent="2"),
  quiz("Where do you keep the reviews that all visitors can read?",
       ["In the database", "In the session", "In a cookie", "In a variable"],
       "A session is only for one visitor, and it ends. Reviews are for everybody, and they must stay."),
  true_false("If page 1 has session_start(), page 2 does not need it.", False,
             "Every page starts with no memory. Each page that uses $_SESSION must call session_start() itself."),
  fill("Complete the three steps.",
       L('$b = $_SESSION["bag"] [[??]] [];', "[[$b[]]] = $game;", '$_SESSION["bag"] = [[$b]];'), ["===", "$game", "$_POST"],
       "Take the bag out, add the game and put the bag back."),
  task("Spot the bug: the empty bag",
       "<p>Press <strong>Run</strong> and add a game. The bag stays empty. There is no error. One of the three steps is missing. Write it.</p>",
       NOBACK, BAG, 'The code adds the game to $b, but it never puts $b back. Write $_SESSION["bag"] = $b; before go().',
       path("One game is in the bag after Add", "Write <code>$_SESSION[\"bag\"] = $b;</code> under the line that adds the game.", count("li", 1), has("li", "Golf", "", ""), RUNS, do=[{"open": "index.php", "fill": {"game": "Golf"}}]),
       path("Two games are in the bag after two times Add", "Put the whole bag back, not only the new game.", count("li", 2), in_order(["Golf", "Chess"], "", ""), RUNS, do=[{"open": "index.php", "fill": {"game": "Golf"}}, {"fill": {"game": "Chess"}}]), files=READY, address="index.php"),
  task("Your turn: empty the bag",
       "<p>The page has a new button, <code>Empty bag</code>. It sends the hidden field <code>clear</code>, but nothing happens yet. Above the line <code>if ($game !== \"\")</code>, write this:</p>"
       + ul("If <code>$_POST[\"clear\"]</code> is there, take <code>bag</code> out of the session.", "Then send the browser to <code>index.php</code> with <code>go()</code>."),
       BAGC0, BAGC, 'Ask with isset($_POST["clear"]). Then use unset($_SESSION["bag"]);',
       path("The button empties the bag", "Write <code>unset($_SESSION[\"bag\"]);</code> in an <code>if</code> block.", count("li", 0), RUNS, do=[{"open": "index.php", "fill": {"game": "Golf"}}, {"fill": {"clear": "1"}}]),
       path("After that, the browser is on index.php", "Write <code>go(\"index.php\");</code> in the block.", goes("index.php"), do=[{"open": "index.php", "fill": {"clear": "1"}}]),
       path("Add still works", "Do not change the other block.", count("li", 1), RUNS, do=[{"open": "index.php", "fill": {"clear": "1"}}, {"fill": {"game": "Golf"}}]), files=READY, address="index.php"),
 ]})

# ---------- Lesson 3 ----------
SHOWH = L("<?php", '$pw = "maple-river-42";', *HASHIT, 'echo "<p>$h</p>";', "$n = strlen($h);", 'echo "<p>$n characters</p>";')
SEES = L("<?php", *LOAD, 'require "staff.php";', '$sql = "SELECT *', '  FROM staff";', ASK, "foreach ($result as $row) {", '  $n = e($row["name"]);', '  $h = e($row["hash"]);', '  echo "<p>$n: $h</p>";', "}")
NFORM = [w.replace("Log in", "Save") for w in LFORM]
NEWS = L("<?php", *LOAD, 'require "staff.php";', *READP, "$errors = [];", 'if (trim($name) === "") {', '  $errors[] = "Type a name.";', "}", "if (strlen($pw) < 12) {", '  $errors[] = "Too short.";', "}", "$sent = $_POST !== [];", "$ok = $sent && !$errors;", "if ($ok) {", *tab(HASHIT), '  $sql = "INSERT INTO staff', "    (name, hash)", '    VALUES (:name, :hash)";', "  " + PREP, *tab(run(("name", "$name"), ("hash", "$h"))), "  " + BACKTO, "}", "if ($sent) {", "  foreach ($errors as $err) {", '    echo "<p>$err</p>";', "  }", "}", "?>", *NFORM)
PLAIN = [w.replace('"hash" => $h', '"hash" => $pw') for w in NEWS]
CHPW0 = L("<?php", *LOAD, 'require "staff.php";', '$pw = $_POST["pw"] ?? "";', "", "?>", "<h1>New password for ben</h1>", '<form method="post">', "<p><label>Password:", '<input name="pw"', ' type="password">', "</label></p>", "<button>Save</button>", "</form>")
CHPW = [x for w in CHPW0 for x in (L("$long = strlen($pw) >= 12;", "if ($_POST !== [] && $long) {", *tab(HASHIT), '  $sql = "UPDATE staff', "    SET hash = :hash", "    WHERE name = 'ben'\";", "  " + PREP, *tab(run(("hash", "$h"))), '  echo "<p>Saved.</p>";', "} elseif ($_POST !== []) {", '  echo "<p>Too short.</p>";', "}") if w == "" else [w])]
lessons.append({"id": "never-store-a-password", "title": "Never Store a Password",
 "summary": "Turn a password into a hash before you save it, so that a thief who steals the table cannot use it.",
 "steps": [
  learn("If somebody steals the table",
        "<p>Every year, thieves steal the databases of big companies. If the passwords are in the table as plain text, the thief can log in as everybody. And many people use the same password for their email.</p>"
        "<p>So there is one rule for every site in the world: <strong>never save a password</strong>. Not even you may be able to read it.</p>",
        image=img("php2-stolen-table", ALT["thief"])),
  quiz("Why is a plain password in the table a danger for other sites too?",
       ["Many people use one password for many sites", "All sites share one database", "The browser sends it to every site", "Sites copy each other's tables"],
       "A thief tries the same name and password on email, games and banks. So a stolen table hurts people in many places."),
  learn("Make a hash",
        "<p>A <strong>hash</strong> is a long text that is made from the password. It works in one direction only. You can make the hash from the password, but not the password from the hash.</p><!--term-->"
        "<p>In PHP, <strong><code>password_hash()</code></strong> does the work. <strong><code>PASSWORD_DEFAULT</code></strong> tells it to use the best way that PHP knows today.</p><!--term--><!--term-->",
        ["Hash", "password_hash()", "PASSWORD_DEFAULT"], image=img("php2-password-hash", ALT["hash"]),
        code=SHOWH,
        after=ul("Try it and press Run. It can take a second or two. This is by design: a thief who wants to try a million passwords needs a very long time.", "Press Run again. The same password gives another hash. PHP adds some random letters each time, so two people with the same password have different hashes."),
        cheat=[{"code": "password_hash($pw, PASSWORD_DEFAULT)", "say": "Makes a hash from a password."}]),
  true_false("The same password always gives the same hash with password_hash().", False,
             "PHP mixes in random letters, called a salt. So a thief cannot see who has the same password."),
  learn("The staff table",
        "<p>The ready file <code>staff.php</code> makes a table with two people who work in the shop, <code>ana</code> and <code>ben</code>. It has a column <code>hash</code>, not a column <code>password</code>.</p>"
        "<p>For this course, their passwords are <code>maple-river-42</code> and <code>sunny-desk-17</code>. Can you find them in the table?</p>",
        code=SEES, files=STAFF,
        after=ul("Try it and press Run. You see only the hashes. You own the database, and you cannot read the passwords.", "This page is only for the lesson. Never show hashes on a real page."), remember=REM[3]),
  learn("A new person",
        "<p>Now add somebody. Check the password first: it needs 12 or more characters. Then make the hash, and save the hash.</p>"
        "<p>The variable <code>$pw</code> is gone when the page has finished. Nobody has kept the password.</p>",
        code=NEWS, files=STAFF, address="index.php", visits=[{"post": {"name": "cleo", "pw": "short"}, "sent": "<p>Too short.</p>" + "\n".join(NFORM)}],
        after=ul("Try it and press Run. Add the name <code>cleo</code> with a short password, and then with a long one.", "Do not use a real password of yours here.", "Look at the table <code>staff</code> in <strong>Database</strong>."),
        cheat=[{"code": "if (strlen($pw) < 12) { }", "say": "Runs the block if the password is too short."}]),
  quiz("A colleague says: I forgot my password. What can you do?",
       ["Let them choose a new one", "Read it in the table", "Turn the hash back", "Send them the hash"],
       "Nobody can turn the hash back. A good site never sends you your old password. It lets you choose a new one."),
  fill("Complete the code.",
       L("$h = [[password_hash]](", "  [[$pw]], PASSWORD_DEFAULT", ");", "$stmt->execute([", '  "name" => $name,', '  "hash" => [[$h]],', "]);"), ["strlen", "$name", "e"],
       "The function gets the typed password. The table gets the hash."),
  task("Spot the bug: the wrong value",
       "<p>Press <strong>Run</strong> and add <code>cleo</code> with the password <code>green-kite-2026</code>. Then look at the table <code>staff</code> in <strong>Database</strong>. Oh no! Repair one line.</p>",
       PLAIN, NEWS, "The page makes the hash in $h, but it saves $pw.",
       sends("The table has a hash for cleo", "Write <code>\"hash\" => $h</code>.", {"name": "cleo", "pw": "green-kite-2026"}, in_table("staff", count=3, row={"name": "cleo"}, match={"hash": "^\\$2y\\$"}), RUNS),
       sends("A short password is not saved", "Do not change the checks.", {"name": "cleo", "pw": "short"}, in_table("staff", count=2), shows("Too short."), RUNS), HASHES, files=STAFF, address="index.php"),
  task("Your turn: a new password for Ben",
       "<p>Ben has forgotten his password, so he chooses a new one. The form is ready, and the password is in <code>$pw</code>. Write the part in the middle:</p>"
       + ul("If the form was sent and the password has fewer than 12 characters, show <code>Too short.</code> in a paragraph.", "If it is long enough, make a hash. Save it with <code>UPDATE staff SET hash = :hash WHERE name = 'ben'</code>. Then show <code>Saved.</code>"),
       CHPW0, CHPW, "Make the hash as in the example. Then prepare the UPDATE and send \"hash\" => $h.",
       sends("A long password gives Ben a new hash", "Use <code>password_hash()</code> and then <code>UPDATE</code>.", {"pw": "blue-boat-3000"}, in_table("staff", count=2, row={"name": "ben"}, match={"hash": "^\\$2y\\$(?!08\\$QnB)"}), shows("Saved."), RUNS),
       sends("Ana keeps her old hash", "The <code>UPDATE</code> needs <code>WHERE name = 'ben'</code>.", {"pw": "blue-boat-3000"}, in_table("staff", row={"name": "ana"}, match={"hash": "^\\$2y\\$08\\$XZ"}), RUNS),
       sends("A short password changes nothing", "Check <code>strlen($pw)</code> first.", {"pw": "boat"}, in_table("staff", row={"name": "ben"}, match={"hash": "^\\$2y\\$08\\$QnB"}), shows("Too short."), lacks("Saved", "", ""), RUNS), HASHES, lacks("short", "The first visit shows no message", "Show a message only if the form was sent."), files=STAFF, address="index.php"),
 ]})

# ---------- Lesson 4 ----------
ANSWER = L("if ($ok) {", '  echo "<p>Welcome!</p>";', "} elseif ($_POST !== []) {", '  $m = "Wrong name or";', '  echo "<p>$m password.</p>";', "}")
CHECK = L("<?php", *LOAD, 'require "staff.php";', *READP, *FIND, *VERIFY, *ANSWER, "?>", *LFORM)
EQUAL = [x for w in CHECK for x in (["$ok = $pw === $hash;"] if w == VERIFY[0] else [] if w in VERIFY[1:] else [w])]
SMALL = L("<?php", *LOAD, 'require "staff.php";', '$name = "ana";', *FIND, "$ok = password_verify(", '  "Maple-River-42", $hash', ");", "if ($ok) {", '  echo "Welcome!";', "} else {", '  echo "No.";', "}")
CHECK0 = L("<?php", *LOAD, 'require "staff.php";', *READP, "", "?>", *LFORM)
TELL = L("<?php", *LOAD, 'require "staff.php";', *READP, *FIND, "if ($_POST === []) {", '  echo "Log in:";', "} elseif ($row === false) {", '  echo "No such name.";', "} else {", '  echo "Wrong password.";', "}", "?>", *LFORM)
lessons.append({"id": "check-a-password", "title": "Check a Password",
 "summary": "Compare what a visitor types with the hash in the table, and give away nothing to an attacker.",
 "steps": [
  learn("Does it fit?",
        "<p>Ana types her password. The table has only a hash. How do you compare them?</p>"
        "<p><strong><code>password_verify()</code></strong> does it for you. It gets the typed password and the hash, and answers <code>true</code> or <code>false</code>.</p><!--term-->"
        "<p>First find the row by the name. If there is no such name, use an empty text as the hash. Then the answer is <code>false</code>.</p>",
        ["password_verify()"], image=img("php2-password-verify", ALT["verify"]),
        code=CHECK, files=STAFF, address="index.php", visits=[{"post": ANA, "sent": "<p>Welcome!</p>" + "\n".join(LFORM)}, {"post": {"name": "ana", "pw": "x"}, "sent": f"<p>{MSG}</p>" + "\n".join(LFORM)}, {"post": {"name": "zoe", "pw": "x"}, "sent": f"<p>{MSG}</p>" + "\n".join(LFORM)}],
        after=ul("Try it and press Run. Log in as <code>ana</code> with <code>maple-river-42</code>.", "Then try a wrong password, and a name that is not in the table.", "The box has <code>type=\"password\"</code>, so nobody behind the visitor can read it.", "This page only checks. It does not remember you yet."),
        cheat=[{"code": "password_verify($pw, $hash)", "say": "true if the password fits the hash."}]),
  quiz("What does password_verify() need?",
       ["The typed password and the hash", "Two hashes", "The name and the password", "Only the hash"],
       "It takes the typed password, does the same work again and looks if the result fits the hash."),
  predict("what the page shows", SMALL,
          ["No.", "Welcome!", "An error", "Nothing"],
          "The real password has only small letters. For a password, a capital letter is another letter, so it does not fit.", files=STAFF, sent="No."),
  learn("Do not help an attacker",
        "<p>This page wants to be friendly. It says exactly what is wrong. But look at it as an attacker: you can try a hundred names, and the page tells you which ones exist. Then you need only the password.</p>"
        "<p>So use <strong>one message</strong> for both: <code>Wrong name or password.</code></p><!--term-->",
        ["One message"], image=img("php2-one-message", ALT["message"]),
        code=TELL, files=STAFF, address="index.php", visits=[{"post": {"name": "zoe", "pw": "x"}}, {"post": {"name": "ben", "pw": "x"}}],
        after=ul("Try it and press Run. Send the name <code>zoe</code> with any password, and then <code>ben</code>.", "Now you know that Ben works in the shop. The page should not tell you that."), remember=REM[4]),
  true_false("$pw === $hash tells you if the password is right.", False,
             "The typed password and the hash are two different texts, so they are never the same. Use password_verify()."),
  quiz("Which form is right for a login?",
       ["A form with method=\"post\"", "A form with method=\"get\"", "A link with ?pw=...", "A form with no method"],
       "With GET, the password is in the address. It stays in the history of the browser, where the next person can read it."),
  fill("Complete the check.",
       L("$row = $stmt->fetch();", '$hash = $row["[[hash]]"] ?? "";', "$ok = [[password_verify]](", "  [[$pw]], $hash", ");"), ["password", "password_hash", "$row"],
       "The hash comes from the table, and $pw comes from the visitor. The function compares them."),
  task("Spot the bug: nobody can log in",
       "<p>Press <strong>Run</strong> and log in as <code>ana</code> with <code>maple-river-42</code>. The password is right, but the page says no. Repair the line that compares.</p>",
       EQUAL, CHECK, "A hash and a password are never the same text. Use $ok = password_verify($pw, $hash);",
       VERIFIES, sends("ana with maple-river-42 shows: Welcome!", "Write <code>$ok = password_verify($pw, $hash);</code>", ANA, shows("Welcome!"), lacks("Wrong", "", ""), RUNS),
       sends("A wrong password shows the message", "Keep the <code>if</code> and the <code>elseif</code>.", {"name": "ana", "pw": "sunny-desk-17"}, shows(MSG), lacks("Welcome", "", ""), RUNS), files=STAFF, address="index.php"),
  task("Your turn: write the check",
       "<p>The form and the two values are ready. Write the middle part from the start:</p>"
       + ul("Find the row in <code>staff</code> with this name. Use <code>prepare()</code>.", "Check the password with <code>password_verify()</code>.", "If it is right, show <code>Welcome!</code> in a paragraph.", "If the form was sent and it is wrong, show <code>Wrong name or password.</code> in a paragraph."),
       CHECK0, CHECK, "There are three parts: the query, password_verify() and the if with an elseif. For a missing row, use $hash = $row[\"hash\"] ?? \"\";",
       sends("ben with sunny-desk-17 shows: Welcome!", "Check the hash of the row that you found.", BEN, from_php("p", "Welcome!", "", ""), lacks("Wrong", "", ""), RUNS),
       sends("ben with the password of ana shows the message", "Each person has their own hash. Use <code>WHERE name = :name</code>.", {"name": "ben", "pw": ANA["pw"]}, from_php("p", MSG, "", ""), lacks("Welcome", "", ""), RUNS),
       sends("A name that does not exist shows the same message", "Use <code>?? \"\"</code> for the hash, so there is no warning.", {"name": "zoe", "pw": "abc"}, from_php("p", MSG, "", ""), RUNS),
       sends("The attack text does not log in", "Send the name with <code>execute()</code>.", {"name": "x' OR 'a' = 'a", "pw": ANA["pw"]}, shows(MSG), lacks("Welcome", "", ""), RUNS),
       lacks("Wrong", "The first visit shows no message", "Show it only if <code>$_POST !== []</code>."), VERIFIES, HAS_PREP, NO_JOIN, files=STAFF, address="index.php"),
 ]})

# ---------- Lesson 5 ----------
LOGINP = L("<?php", START, *LOAD, 'require "staff.php";', *READP, *FIND, *VERIFY, "if ($ok) {", "  log_in($name);", "  " + BACKTO, "}", "?>", "<?php if ($_POST !== []) { ?>", "<p>Wrong name or password.", "</p>", "<?php } ?>", *LFORM)
OUTF = L('<form action="logout.php"', ' method="post">', "<button>Log out</button>", "</form>")
HOME = L("<?php", START, 'require "tools.php";', '$me = $_SESSION["me"] ?? "";', 'if ($me === "") {', '  go("login.php");', "}", "?>", "<h1>Staff room</h1>", "<p>Hello, <?= e($me) ?>!</p>", *OUTF)
OUTP = L("<?php", START, 'require "tools.php";', "$_SESSION = [];", "session_destroy();", 'go("login.php");')
SITE5 = {**STAFF5, "login.php": LOGINP, "logout.php": OUTP}
LOGINP0 = L(*LOGINP[:LOGINP.index("if ($ok) {")], "", *LOGINP[LOGINP.index("?>"):])
OUTBAD = L("<?php", START, 'require "tools.php";', 'go("login.php");')
INP = L("<?php", START, 'require "tools.php";', '$me = $_SESSION["me"] ?? "";', "?>", "<h1>Pixel Games Shop</h1>", '<?php if ($me === "") { ?>', '<p><a href="login.php">', "Log in</a></p>", "<?php } else { ?>", "<p>Hello, <?= e($me) ?>!</p>", *OUTF, "<?php } ?>")
lessons.append({"id": "log-in-and-log-out", "title": "Log In and Log Out",
 "summary": "Remember who is logged in, give them a new session number and let them log out again.",
 "steps": [
  learn("Write the name in the session",
        "<p>The password was right. Now the site must remember it. So write the name in the session: <code>$_SESSION[\"me\"] = $name;</code>. That is all that <strong>log in</strong> means.</p><!--term-->"
        "<p>There are three pages. <code>login.php</code> checks the password. <code>index.php</code> is the staff room. <code>logout.php</code> ends the visit.</p>",
        ["Log in"], image=img("php2-login-flow", ALT["login"]),
        code=HOME, files=SITE5, address="index.php", visits=[{"file": "login.php", "post": ANA, "sent": "<h1>Staff room</h1>\n<p>Hello, ana!</p>\n" + "\n".join(OUTF)}],
        after=ul("Try it and press Run. You asked for <code>index.php</code>, but you are not logged in. So the page sends you to <code>login.php</code>.", "Log in as <code>ana</code> with <code>maple-river-42</code>.", "Press <strong>↻</strong>. The site still knows you. Then press <strong>Log out</strong>, and type <code>index.php</code> in the address."),
        cheat=[{"code": '$_SESSION["me"] = $name;', "say": "Remembers who is logged in."}, {"code": '$me = $_SESSION["me"] ?? "";', "say": "The name of the person who is logged in, or an empty text."}]),
  quiz("How does index.php know that Ana is logged in?",
       ["Her name is in the session", "Her password is in a cookie", "Her name is in the address", "The database has a list of visitors"],
       "login.php wrote the name in the session after the password was right. Each page can look there."),
  learn("A new number at the door",
        "<p>Before the login, Ana was only a visitor, but she already had a session ID. What if an attacker knew that number? After the login, the attacker would be Ana too.</p>"
        "<p>So give her a <strong>new session ID</strong> at the moment she logs in. The old number then opens nothing. The word <code>true</code> deletes the old session.</p><!--term-->"
        "<p>Our function <code>log_in()</code> in <code>tools.php</code> does both things.</p>",
        ["New session ID"], code=L("<?php", START, "$old = session_id();", "session_regenerate_id(true);", "$new = session_id();", "if ($old === $new) {", '  echo "The same number";', "} else {", '  echo "A new number";', "}"), sent="A new number",
        after=ul("Try it and press Run. The session is the same, but its number is new.", "In the first example of this lesson, open <code>tools.php</code> and find the function <code>log_in()</code>."),
        cheat=[{"code": "session_regenerate_id(true);", "say": "Gives the visitor a new session ID. Use it at every login."}]),
  learn("Leave the room",
        "<p>To log out, empty the session and delete it. <strong><code>session_destroy()</code></strong> deletes the box on the server.</p><!--term-->"
        "<p>On a computer that many people use, this is very important. And it changes something, so use a button with POST, not a link.</p>",
        ["session_destroy()"], code=L("<?php", START, '$_SESSION["me"] = "ana";', "$_SESSION = [];", "session_destroy();", '$me = $_SESSION["me"] ?? "";', 'if ($me === "") {', '  echo "Not logged in.";', "}"), sent="Not logged in.",
        after=ul("Try it and press Run. Line 4 empties the array, and line 5 deletes the session on the server.", "You need both lines. Without line 4, this page would still know the name until it has finished."),
        cheat=[{"code": "$_SESSION = [];", "say": "Empties the session."}, {"code": "session_destroy();", "say": "Deletes the session on the server."}], remember=REM[5]),
  true_false("After a login, the session can keep the password, so that every page can check it again.", False,
             "Nobody needs the password after the check. Keep only the name. What you do not keep, nobody can steal."),
  quiz("When do you make a new session ID?",
       ["Straight after a right password", "On every page", "Only at the log out", "When the password is wrong"],
       "At the login, a visitor becomes a member of the staff. That is the moment when an old number is dangerous."),
  fill("Put the log out together.",
       L("<?php", "[[session_start]]();", "[[$_SESSION]] = [];", "[[session_destroy]]();"), ["password_verify", "$_POST", "unset"],
       "First find the session. Then empty it, and delete it."),
  task("Spot the bug: you can never leave",
       "<p>Press <strong>Run</strong> and log in as <code>ben</code> with <code>sunny-desk-17</code>. Press <strong>Log out</strong>. Then type <code>index.php</code> in the address. Ben is still logged in! Open <code>logout.php</code> and add the two missing lines.</p>",
       HOME, HOME, "logout.php only opens another page. It must first do $_SESSION = []; and session_destroy();",
       path("After Log out, index.php opens the login page", "In logout.php, write <code>$_SESSION = [];</code> and <code>session_destroy();</code> above <code>go()</code>.", goes("login.php"), has("button", "Log in", "", ""), lacks("Hello", "", ""), RUNS, do=[{"open": "login.php", "fill": BEN}, {"post": "logout.php"}, {"open": "index.php"}]),
       path("Log out opens login.php", "Keep the line <code>go(\"login.php\");</code> at the end.", goes("login.php"), RUNS, do=[{"open": "login.php", "fill": BEN}, {"post": "logout.php"}]),
       path("Ben can still log in", "Change only logout.php.", shows("Hello, ben!"), RUNS, do=[{"open": "login.php", "fill": BEN}]),
       files={**SITE5, "logout.php": OUTBAD}, solution_files=SITE5, address="index.php"),
  task("Your turn: open the door",
       "<p>In this site, <code>login.php</code> checks the password, but then nothing happens. The answer is in <code>$ok</code>. Open <code>login.php</code> and write the missing block:</p>"
       + ul("If <code>$ok</code> is true, call <code>log_in()</code> with the name.", "Then send the browser to <code>index.php</code>."),
       INP, INP, "The block has two lines: log_in($name); and go(\"index.php\");",
       path("ana can log in and sees her name", "Write <code>if ($ok) { }</code> with <code>log_in($name);</code> in it.", goes("index.php"), shows("Hello, ana!"), RUNS, do=[{"open": "login.php", "fill": ANA}]),
       path("A wrong password does not open the door", "Log in only inside <code>if ($ok)</code>.", lacks("Hello", "", ""), has("a[href='login.php']", "Log in", "", ""), RUNS, do=[{"open": "login.php", "fill": {"name": "ana", "pw": "abc"}}, {"open": "index.php"}]),
       path("The name stays on the next visit", "<code>log_in()</code> writes the name in the session.", shows("Hello, ben!"), RUNS, do=[{"open": "login.php", "fill": BEN}, {"open": "index.php"}]),
       path("Log out works", "Do not change logout.php.", lacks("Hello", "", ""), RUNS, do=[{"open": "login.php", "fill": BEN}, {"post": "logout.php"}, {"open": "index.php"}]),
       files={**SITE5, "login.php": LOGINP0}, solution_files=SITE5, address="index.php"),
 ]})

# ---------- Lesson 6 ----------
PLUS = L('$sql = "UPDATE games', "  SET stock = stock + 5", '  WHERE game_id = 3";', "$db->query($sql);", BACKTO)
STOCK = L('$sql = "SELECT * FROM games', '  WHERE game_id = 3";', ASK, "$game = $result->fetch();", '$s = $game["stock"];')
PFORM = L("<p>Frost Dash: <?= $s ?></p>", '<form method="post">', '<input type="hidden"', ' name="add" value="5">', "<button>Add 5 copies</button>", "</form>")
PRIZE = L("<h1>You win!</h1>", '<form action="index.php"', ' method="post">', '<input type="hidden"', ' name="add" value="5">', "<button>Get my prize</button>", "</form>")
PLINK = L('<p><a href="prize.php">', "Open another site</a></p>")
WEAK = L("<?php", START, *LOAD, "staff_only();", "if ($_POST !== []) {", *tab(PLUS), "}", *STOCK, "?>", *PFORM, *PLINK)
STRONG = L("<?php", START, *LOAD, "staff_only();", "if (token_ok()) {", *tab(PLUS), "}", *STOCK, "?>", PFORM[0], PFORM[1], *TFIELD, *PFORM[2:], *PLINK)
OPENP = [w for w in WEAK if w != "staff_only();"][:-2]
SITE6 = {**STAFF6, "login.php": LOGINP, "logout.php": OUTP, "prize.php": PRIZE}
SITE6B = {k: v for k, v in SITE6.items() if k != "prize.php"}
SHOWT = L("<?php", START, 'require "tools.php";', "$a = token();", "$b = token();", "$n = strlen($a);", 'echo "<p>$n letters</p>";', "if ($a === $b) {", '  echo "<p>The same</p>";', "}")
NOTE_T = {"news.php": L("<?php", '$sql = "CREATE TABLE IF', "  NOT EXISTS news (", "  news_id INTEGER", "    PRIMARY KEY,", '  text TEXT NOT NULL)";', "$db->query($sql);")}
NEWSP = L("<?php", START, *LOAD, 'require "news.php";', "staff_only();", '$text = $_POST["text"] ?? "";', "if (token_ok()) {", '  $sql = "INSERT INTO news', '    (text) VALUES (:text)";', "  " + PREP, *tab(run(("text", "$text"))), "  " + BACKTO, "}", '$sql = "SELECT * FROM news";', ASK, "$rows = $result->fetchAll();", "$n = count($rows);", "?>", "<p>News: <?= $n ?></p>", '<form method="post">', *TFIELD, "<p><label>Text:", '<input name="text">', "</label></p>", "<button>Post</button>", "</form>")
NEWSP0 = [w.replace("if (token_ok()) {", "if ($_POST !== []) {") for w in NEWSP if w not in TFIELD]
NSITE = {**SITE6B, **NOTE_T}
lessons.append({"id": "protect-pages-and-forms", "title": "Protect Pages and Forms",
 "summary": "Keep strangers off the staff pages, and stop forms that come from another site.",
 "steps": [
  learn("Hidden is not locked",
        "<p>Here is a staff page. Only the staff know its address, and no other page has a link to it. Is it safe?</p>"
        "<p>No. Anybody can type an address or guess it. A page is safe only if the page itself asks who is there.</p>",
        code=OPENP, files=SITE6B, address="index.php", visits=[{"post": {"add": "5"}}],
        after=ul("Try it and press Run. You are not logged in. But press <strong>Add 5 copies</strong>, and the stock changes.")),
  learn("A guard on every page",
        "<p>So write a <strong>login check</strong> at the top of every staff page. We have a function for it in <code>tools.php</code>: <code>staff_only();</code>.</p><!--term-->"
        "<p>If there is no name in the session, it sends the visitor to <code>login.php</code> and stops the page. Nothing under it runs.</p>",
        ["Login check"], image=img("php2-login-check", ALT["guard"]),
        code=WEAK[:-2], files=SITE6B, address="index.php", visits=[{"file": "login.php", "post": ANA}],
        after=ul("Try it and press Run. Now you see the login page. Log in as <code>ana</code> with <code>maple-river-42</code>.", "Open <code>tools.php</code> and read <code>staff_only()</code>.", "The check goes above the code that changes data. If it is under it, it comes too late."),
        cheat=[{"code": "staff_only();", "say": "Our function: sends everybody to login.php who is not logged in."}]),
  quiz("Your list has no Delete link for visitors. Does delete.php still need the login check?",
       ["Yes, because anyone can type its address", "No, because nobody can find it", "Only if it uses GET", "No, because the list has the check"],
       "A visitor does not need a link to open a page. Every page that only the staff may use must check for itself."),
  learn("A trick from another site",
        "<p>Ana is logged in to the shop. In another tab, she opens a page that says \"You win a prize!\". She presses the button. But the button sends a hidden form to <strong>your</strong> shop.</p>"
        "<p>The browser may send her cookie with it. Then your page thinks: this is Ana, and she wants five more copies. This is a <strong>forged form</strong>. The attack is called <strong>cross-site request forgery</strong> (CSRF).</p><!--term-->"
        "<p>Our pretend browser has only one site, so the file <code>prize.php</code> plays the other one.</p>",
        ["Forged form"], image=img("php2-forged-form", ALT["forged"]),
        code=WEAK, files=SITE6, address="index.php", visits=[{"file": "prize.php"}],
        after=ul("Try it and press Run. Log in as <code>ana</code>. The stock is 38.", "Press <strong>Open another site</strong>, and then <strong>Get my prize</strong>. Look at the stock.", "Many browsers now stop some of these forms. But do not trust the browser of every visitor. Your page must check.")),
  learn("A secret in your form",
        "<p>How can your page know that a form is its own? Put a secret text in it: a <strong>token</strong>. PHP keeps the same text in the session. The other site cannot read your page, so it does not know the token.</p><!--term-->"
        "<p>There are two functions in <code>tools.php</code>. <code>token()</code> gives the secret. It makes a new one for each session. <strong><code>token_ok()</code></strong> compares the token in the form with the one in the session.</p><!--term-->",
        ["Token", "token_ok()"], image=img("php2-token", ALT["token"]),
        code=STRONG, files=SITE6, address="index.php", visits=[{"file": "login.php", "post": BEN}],
        after=ul("Try it and press Run. Log in, and press <strong>Add 5 copies</strong>. It works.", "Now try the prize. The stock does not change, because that form has no token.", "Open <strong>HTML sent</strong> and find the token in the form.", "Without a form, <code>token_ok()</code> gives <code>false</code>. So you do not need <code>$_POST !== []</code> here."),
        cheat=[{"code": 'value="<?= token() ?>"', "say": "Puts the secret token in a hidden field with the name token."}, {"code": "if (token_ok()) { }", "say": "Runs the block only if the form is really yours."}], remember=REM[6]),
  predict("what the page shows", SHOWT,
          ["32 letters, The same", "32 letters", "16 letters, The same", "0 letters"],
          "token() makes 16 random bytes and writes each one with two letters or digits. The second call gives the same token, because it is in the session.", files=STAFF6, sent="<p>32 letters</p><p>The same</p>"),
  quiz("Why does the form of the other site not have the right token?",
       ["The other site cannot read your page or your session", "The other site is too slow", "Tokens work only with GET", "The browser deletes the token"],
       "The token is only in your form and in the session on your server. The other site can only guess, and it has 32 letters."),
  true_false("A search form with GET needs a token.", False,
             "A search changes nothing, so a forged search does no harm. Use a token for every form that changes data."),
  fill("Complete the safe page.",
       L("<?php", "session_start();", 'require "tools.php";', "[[staff_only]]();", "if ([[token_ok]]()) {", "  // change the data", "}", "?>", '<form method="[[post]]">', '<input type="hidden"', ' name="token"', ' value="<?= [[token]]() ?>">'), ["get", "log_in", "exit"],
       "First the login check, then the token check. The form uses POST and holds the token.") | {"test_files": SITE6B},
  task("Spot the bug: the guard is missing",
       "<p>Press <strong>Run</strong>. You are not logged in, but you can change the stock. Add one line in the right place.</p>",
       [w for w in STRONG[:-2] if w != "staff_only();"], STRONG[:-2], "Write staff_only(); under the require lines. It must be above the block that changes the stock.",
       path("A stranger is sent to login.php", "Write <code>staff_only();</code> under the <code>require</code> lines.", goes("login.php"), lacks("Frost Dash", "", ""), RUNS, do=[{"open": "index.php"}]),
       path("ana can open the page and add 5 copies", "The check goes above the change, and the change stays as it is.", shows("Frost Dash: 43"), in_table("games", row={"title": "Frost Dash", "stock": 43}), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": {"add": "5"}}]),
       path("A form from a stranger changes nothing", "The login check must come before <code>if (token_ok())</code>.", in_table("games", row={"title": "Frost Dash", "stock": 38}), RUNS, do=[{"post": "index.php", "send": {"add": "5"}}]), files=SITE6B, address="index.php"),
  task("Your turn: a token for the news",
       "<p>The staff write short news on this page. The login check is there, but the form has no token. Add both parts:</p>"
       + ul("In the form: a hidden field with the name <code>token</code> and the value <code>&lt;?= token() ?&gt;</code>.", "At the top: save the news only if <code>token_ok()</code> is true."),
       NEWSP0, NEWSP, "The hidden field is like the ID in Section 4. Then change if ($_POST !== []) to if (token_ok()).",
       path("The form has a token", "Write <code><input type=\"hidden\" name=\"token\" value=\"<?= token() ?>\"></code> in the form.", {"type": "count", "selector": "form input[name=token][type=hidden][value]:not([value=''])", "min": 1, "label": "", "fail": ""}, RUNS, do=[{"open": "login.php", "fill": ANA}]),
       path("ana can post news", "Change only the condition, not the query.", shows("News: 1"), in_table("news", count=1, row={"text": "New games today"}), RUNS, do=[{"open": "login.php", "fill": ANA}, {"fill": {"text": "New games today"}}]),
       path("A form with no token saves nothing", "Write <code>if (token_ok()) { }</code> around the query.", in_table("news", count=0), shows("News: 0"), RUNS, do=[{"open": "login.php", "fill": ANA}, {"post": "index.php", "send": {"text": "Free games"}}]),
       path("A wrong token saves nothing", "Compare the token with <code>token_ok()</code>.", in_table("news", count=0), do=[{"open": "login.php", "fill": ANA}, {"post": "index.php", "send": {"text": "Free games", "token": "abc"}}]), files=NSITE, address="index.php"),
 ]})

# ---------- Lesson 7 ----------
NOTES_F = {"notes.php": L("<?php", '$sql = "CREATE TABLE IF', "  NOT EXISTS notes (", "  note_id INTEGER", "    PRIMARY KEY,", "  name TEXT NOT NULL,", '  note TEXT NOT NULL)";', "$db->query($sql);")}
ROOM = L("<?php", START, *LOAD, 'require "notes.php";', "staff_only();", '$me = $_SESSION["me"];', '$note = $_POST["note"] ?? "";', "$note = trim($note);", 'if (token_ok() && $note !== "") {', '  $sql = "INSERT INTO notes', "    (name, note)", '    VALUES (:name, :note)";', "  " + PREP, *tab(run(("name", "$me"), ("note", "$note"))), "  " + BACKTO, "}", '$sql = "SELECT * FROM notes', '  ORDER BY note_id DESC";', ASK, "$rows = $result->fetchAll();", "?>", "<h1>Staff room</h1>", "<p>Hello, <?= e($me) ?>!</p>", *OUTF, '<form method="post">', *TFIELD, "<p><label>Note:", '<input name="note">', "</label></p>", "<button>Post</button>", "</form>", "<ul>", "<?php", "foreach ($rows as $row) {", '  $n = e($row["name"]);', '  $t = e($row["note"]);', '  echo "<li>$n: $t</li>";', "}", "?>", "</ul>")
ROOM = [x for w in ROOM for x in (['$ok = $note !== "";', "if (token_ok() && $ok) {"] if w.startswith("if (token_ok() &&") else [w])]
ROOM0 = L("<?php", START, *LOAD, 'require "notes.php";', "", "?>", "<h1>Staff room</h1>")
LOGIN0 = L("<?php", START, *LOAD, 'require "staff.php";', "", "?>")
OUT0 = L("<?php", START, 'require "tools.php";', "")
BASE7 = {**STAFF6, **NOTES_F}
lessons.append({"id": "section-5-quiz-and-project", "title": "Section 5 Quiz and Project",
 "summary": "Check what you know about sessions, passwords and tokens. Then build a staff room with a real login.",
 "steps": [
  learn("Section 5 review",
        "<p>A login has four parts, and you need all of them:</p>"
        + ul("The table has a <strong>hash</strong>, not a password.", "The <strong>session</strong> remembers who is logged in.", "Every staff page has a <strong>login check</strong> at its top.", "Every form that changes data has a <strong>token</strong>."),
        image=img("php2-staff-room-plan", ALT["plan"]), remember=REM[7]),
  quiz("What is in the staff table?",
       ["A name and a hash", "A name and a password", "A name and a session ID", "Only names"],
       "The password itself is nowhere. password_verify() can check it with the hash."),
  quiz("What does the browser keep after a login?",
       ["A cookie with the session ID", "A cookie with the password", "A copy of the session", "The hash"],
       "The browser has only the secret number. Everything else is on the server."),
  predict("what a visitor sees who is not logged in", L("<?php", START, '$me = $_SESSION["me"] ?? "";', 'if ($me === "") {', '  echo "Please log in.";', "  exit;", "}", 'echo "Hello, $me!";'),
          ["Please log in.", "Hello, !", "Please log in.Hello, !", "A warning"],
          "There is no name in the session, so the first block runs. exit stops the page before the greeting.", sent="Please log in."),
  quiz("The name is right, but the password is wrong. What does the page say?",
       [MSG, "Wrong password.", "The name is right.", "No such name."],
       "One message for both cases gives nothing away."),
  true_false("The token makes the login check unnecessary.", False,
             "They stop two different things. The login check stops strangers. The token stops forged forms that use the login of a real person."),
  quiz("Which line belongs in logout.php?",
       ["session_destroy();", "session_regenerate_id(true);", "password_verify();", "setcookie();"],
       "It deletes the session on the server. Then the old number opens nothing."),
  fill("Put the right function in each place.",
       L("// a new staff member", "[[password_hash]]($pw, ...)", "// at the login", "[[password_verify]]($pw, $h)", "// at the top of a staff page", "[[staff_only]]();", "// before a change", "if ([[token_ok]]()) {", "}"), ["session_id", "htmlspecialchars", "count"],
       "Hash when you save, verify when you check, guard the page and check the form."),
  task("Project: Staff room",
       "<p>Build a room for the shop's staff, where they leave notes for each other. You write three pages. These files are ready: <code>staff.php</code> (the staff table), <code>notes.php</code> (a table <code>notes</code> with the columns <code>name</code> and <code>note</code>) and <code>tools.php</code> with <code>e()</code>, <code>go()</code>, <code>log_in()</code>, <code>staff_only()</code>, <code>token()</code> and <code>token_ok()</code>.</p>"
       "<p><strong><code>login.php</code></strong></p><ol>"
       "<li>A form with the boxes <code>name</code> and <code>pw</code>. The password box has <code>type=\"password\"</code>.</li>"
       "<li>If the password is right, log in and open <code>index.php</code>.</li>"
       "<li>If not, show <code>Wrong name or password.</code></li></ol>"
       "<p><strong><code>index.php</code></strong></p><ol>"
       "<li>Only the staff can open it.</li>"
       "<li>Show <code>Hello, ana!</code>, with the name from the session.</li>"
       "<li>A form with the box <code>note</code> and a token. It saves the note with the name from the session. An empty note is not saved. Then it opens <code>index.php</code> again.</li>"
       "<li>Show the notes in a list, the newest first, such as <code>ana: The door is open</code>.</li>"
       "<li>A button <code>Log out</code> that sends a form with POST to <code>logout.php</code>.</li></ol>"
       "<p><strong><code>logout.php</code></strong> ends the session and opens <code>login.php</code>.</p>"
       "<p>Start with login.php. To test, use <code>ana</code> with <code>maple-river-42</code> and <code>ben</code> with <code>sunny-desk-17</code>. <strong>Extra challenge:</strong> let people delete their own notes, but not the notes of others.</p>",
       ROOM0, ROOM, "login.php is in Lesson 5, and so is logout.php. In index.php, the order is: session_start, require, staff_only, save if token_ok, read the notes, HTML.",
       path("A stranger who opens index.php is sent to login.php", "Write <code>staff_only();</code> under the <code>require</code> lines.", goes("login.php"), RUNS, do=[{"open": "index.php"}]),
       opens("login.php", "login.php has a form with a password box", "Write <code><input name=\"pw\" type=\"password\"></code> in the form.", {"type": "count", "selector": "form input[name=pw][type=password]", "min": 1, "label": "", "fail": ""}, lacks("Wrong", "", ""), RUNS),
       path("ana can log in and sees: Hello, ana!", "Check the password, call <code>log_in($name)</code> and open <code>index.php</code>.", goes("index.php"), shows("Hello, ana!"), RUNS, do=[{"open": "login.php", "fill": ANA}]),
       path("A wrong password shows the message", "Show it if the form was sent and the password does not fit.", shows(MSG), lacks("Hello", "", ""), RUNS, do=[{"open": "login.php", "fill": {"name": "ana", "pw": "abc"}}]),
       path("A wrong name shows the same message", "Use <code>$row[\"hash\"] ?? \"\"</code>.", shows(MSG), RUNS, do=[{"open": "login.php", "fill": {"name": "zoe", "pw": "abc"}}]),
       path("A note is saved with the name from the session", "Use <code>INSERT INTO notes (name, note)</code>. The name is <code>$_SESSION[\"me\"]</code>.", in_table("notes", count=1, row={"name": "ben", "note": "The door is open"}), has("li", "ben: The door is open", "", ""), goes("index.php"), RUNS, do=[{"open": "login.php", "fill": BEN}, {"fill": {"note": "The door is open"}}]),
       path("The newest note is first", "Sort by <code>note_id DESC</code>.", in_order(["Second note", "First note"], "", ""), RUNS, do=[{"open": "login.php", "fill": BEN}, {"fill": {"note": "First note"}}, {"fill": {"note": "Second note"}}]),
       path("An empty note is not saved", "Use <code>trim()</code>, and check for an empty text.", in_table("notes", count=0), RUNS, do=[{"open": "login.php", "fill": BEN}, {"fill": {"note": "  "}}]),
       path("A note with HTML in it is shown as text", "Use <code>e()</code> for the name and for the note.", none("li b"), RUNS, do=[{"open": "login.php", "fill": BEN}, {"fill": {"note": "<b>Big</b>"}}]),
       path("A forged form saves nothing", "Save only if <code>token_ok()</code> is true.", in_table("notes", count=0), do=[{"open": "login.php", "fill": BEN}, {"post": "index.php", "send": {"note": "Free games"}}]),
       path("Log out opens login.php and ends the session", "In logout.php: <code>$_SESSION = [];</code>, <code>session_destroy();</code> and <code>go(\"login.php\");</code>", goes("login.php"), lacks("Hello", "", ""), RUNS, do=[{"open": "login.php", "fill": BEN}, {"post": "logout.php"}, {"open": "index.php"}]),
       path("index.php has a Log out button with POST", "Write a form with <code>action=\"logout.php\" method=\"post\"</code> and the button <code>Log out</code>.", {"type": "count", "selector": "form[action='logout.php'][method=post i] button", "min": 1, "label": "", "fail": ""}, do=[{"open": "login.php", "fill": BEN}]),
       VERIFIES | {"file": "login.php"}, HAS_PREP | {"label": "index.php uses prepare()"}, NO_JOIN,
       files={"login.php": LOGIN0, "logout.php": OUT0, **BASE7}, solution_files={"login.php": LOGINP, "logout.php": OUTP, **BASE7}, address="index.php", project=True),
 ]})
set_letters(lessons, ("DBCABDACCADBBCDA" * 3)[:sum(1 for le in lessons for s in le["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    save("section-5.json", lessons)
