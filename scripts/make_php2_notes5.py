"""Builds content/php-course-2/notes-5.json (PHP and SQL, Section 5 notes). Run: python3 scripts/make_php2_notes5.py
Key word cards, alt text and Remember points come from make_php2_section5.py. "sent", "error" and "visits" on an example are for scripts/test_php_course.py only."""
from make_php2_notes1 import task, terms
from make_php2_notes2 import swap
from make_php2_notes3 import save_notes
from make_php2_section5 import (ALT, ANA, ASK, BACKTO, BAG, CHECK, COOKIE, EQUAL, HASHIT, HOME, L, LFORM, LOAD, MSG, NEWS, NEWSP, NEWSP0, NSITE, OPENP, PREP, READY, REM, SESS, SHOWH, SITE5, SITE6B, STAFF, START, STRONG, THEME, WEAK, run)


def im(name, key):
    return {"src": f"php-course-2/{name}.svg", "alt": ALT[key]}


ASKC = L("<?php", '$name = $_COOKIE["name"]', '  ?? "";', 'if (isset($_GET["name"])) {', '  $name = $_GET["name"];', '  setcookie("name", $name);', "}", "$h = htmlspecialchars($name);", "?>", "<p>Hello, <?= $h ?>!</p>", "<form>", "<p><label>Name:", '<input name="name">', "</label></p>", "<button>Keep it</button>", "</form>")
TRY3 = L("<?php", START, 'require "tools.php";', '$n = $_SESSION["n"] ?? 0;', 'if ($_POST !== []) {', "  $n = $n + 1;", '  $_SESSION["n"] = $n;', "}", "?>", "<p>Tries: <?= $n ?></p>", '<form method="post">', '<input type="hidden"', ' name="try" value="1">', "<button>Try</button>", "</form>")
ONEH = L("<?php", '$pw = "green-kite-2026";', "echo $pw;")

concepts = [
 {"id": "cookies-and-sessions", "lesson": "cookies-and-sessions", "title": "Cookies and sessions",
  "intro": "<p>PHP forgets a visitor after each page. A <strong>cookie</strong> is a small text that the browser keeps and sends back. <strong><code>setcookie()</code></strong> makes one. A <strong>session</strong> keeps the data on the server. The browser has only the <strong>session ID</strong>. <strong><code>session_start()</code></strong> finds the right session.</p>",
  "terms": terms("Cookie", "setcookie()", "Session", "Session ID", "session_start()"),
  "steps": ["The visitor opens a page for the first time.", "<code>session_start()</code> makes a session and sends its number in a cookie.", "PHP writes data in the session.", "With the next page, the browser sends the number.", "<code>session_start()</code> finds the data again."],
  "images": [im("php2-cookie", "cookie"), im("php2-session", "session")],
  "example": {"title": "count the visits", "intro": "<p>Click <strong>Try it</strong> and press Run. Then press <strong>↻</strong> (Reload), and look at the cookie under the page.</p>",
              "code": SESS, "address": "index.php", "sent": "<p>Visit 1</p>",
              "explain": ["Line 2 finds the session of this visitor.", "Line 3 takes the number out. On the first visit, it is 0.", "Line 5 puts the new number back."]},
  "mistakes": [
    {"wrong": "<h1>Shop</h1>\n<?php session_start();", "why": "The cookie must go before the page. Start the session first.", "right": "<?php session_start(); ?>\n<h1>Shop</h1>"},
    {"wrong": 'setcookie("staff", "yes");', "why": "A visitor can write this cookie too, and is then a member of the staff.", "right": "Keep the login in the session"},
    {"wrong": 'setcookie("n", 5);\necho $_COOKIE["n"];', "why": "The new cookie comes back only with the next page. Now it is not there yet.", "right": "Use your own variable here"}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Start at 100", "Change the counter, so that the first visit shows <code>Visit 101</code>.", SESS, swap(SESS, ('$n = $_SESSION["n"] ?? 0;', '$n = $_SESSION["n"] ?? 100;')), "The number after <code>??</code> is used on the first visit.") | {"address": "index.php"},
    task("Medium", "From a cookie to a session", "This counter uses a cookie, so the visitor can change the number. Rewrite it with a session.", COOKIE, SESS, "You need <code>session_start();</code> at the top.", "Then there are two lines to change: the one that reads the number, and the one that keeps it.") | {"address": "index.php"},
    task("Challenge", "Forget me", "The page keeps a name in a cookie. If the visitor sends an empty name, delete the cookie. To delete one, give it a time in the past: <code>setcookie(\"name\", \"\", 1);</code>", ASKC, swap(ASKC, ('  setcookie("name", $name);', ['  if ($name === "") {', '    setcookie("name", "", 1);', "  } else {", '    setcookie("name", $name);', "  }"])),
         "The third value is the time when the cookie ends. The number 1 is a second in the year 1970.", "Look under the page: the cookie is gone.") | {"address": "index.php?name=Ana"}]},

 {"id": "keep-data-in-a-session", "lesson": "keep-data-in-a-session", "title": "Keep data in a session",
  "intro": "<p><strong><code>$_SESSION</code></strong> is an array for one visitor. Take a value out, change it and put it back. <strong><code>unset()</code></strong> takes a key away. Use the session for things that belong to one visit, such as a shopping bag. Use the database for things that must stay.</p>",
  "terms": terms("$_SESSION", "unset()"),
  "steps": ["Start the session.", "Take the bag out: <code>$b = $_SESSION[\"bag\"] ?? [];</code>", "Add a game: <code>$b[] = $game;</code>", "Put the bag back: <code>$_SESSION[\"bag\"] = $b;</code>"],
  "images": [im("php2-session-bag", "bag")],
  "example": {"title": "a shopping bag", "intro": "<p>Click <strong>Try it</strong> and press Run. Add three games. Then press <strong>↻</strong>.</p>",
              "code": BAG, "files": READY, "address": "index.php", "visits": [{"post": {"game": "Golf"}}],
              "explain": ["The bag is an array in the session.", "After Add, <code>go()</code> opens the page again, so Reload does not add the game twice.", "The names were typed by a visitor, so the loop uses <code>e()</code>."]},
  "mistakes": [
    {"wrong": "$b[] = $game;\n(and nothing else)", "why": "$b is only a copy. Put it back into the session.", "right": "$b[] = $game;\n$_SESSION[\"bag\"] = $b;"},
    {"wrong": '$_SESSION["bag"] = $game;', "why": "This throws the old bag away and keeps only one game.", "right": '$_SESSION["bag"][] = $game;'},
    {"wrong": "Orders in the session", "why": "The session ends, and only one visitor can see it.", "right": "Save orders in the database"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "How many games?", "Above the list, show how many games are in the bag, such as <code>In the bag: 2</code>.", BAG, swap(BAG, ("<ul>", ["<p>In the bag:", "<?= count($b) ?></p>", "<ul>"])), "<code>count($b)</code> gives the number.") | {"files": READY, "address": "index.php"},
    task("Medium", "Night mode first", "The page starts in light mode. Change it, so that a new visitor sees the dark mode.", THEME, swap(THEME, ('  ?? "light";', '  ?? "dark";')), "Look for the value that is used when the session is empty.") | {"address": "index.php"},
    task("Challenge", "Three tries", "The page counts how often a visitor presses the button. After 3 tries, show <code>Come back later.</code> in place of the form.", TRY3, L(*TRY3[:TRY3.index('<form method="post">')], "<?php if ($n >= 3) { ?>", "<p>Come back later.</p>", "<?php } else { ?>", *TRY3[TRY3.index('<form method="post">'):], "<?php } ?>"),
         "Put the form in the <code>else</code> part.", "Real login pages do this too. But an attacker can delete the cookie and start again, so they also count in the database.") | {"files": READY, "address": "index.php"}]},

 {"id": "never-store-a-password", "lesson": "never-store-a-password", "title": "Never store a password",
  "intro": "<p>Save a <strong>hash</strong>, not the password. <strong><code>password_hash()</code></strong> makes it, and <strong><code>PASSWORD_DEFAULT</code></strong> chooses the best way. Nobody can turn a hash back into the password. So a stolen table is much less useful to a thief.</p>",
  "terms": terms("Hash", "password_hash()", "PASSWORD_DEFAULT"),
  "steps": ["Read the password from <code>$_POST</code>.", "Check that it is long enough.", "Make the hash.", "Save the name and the hash.", "Forget the password. Do not show it, and do not write it in a file."],
  "images": [im("php2-stolen-table", "thief"), im("php2-password-hash", "hash")],
  "example": {"title": "a new member of the staff", "intro": "<p>Click <strong>Try it</strong> and press Run. Add <code>cleo</code> with a password of 12 or more characters. Do not use a real password. Then look at the table <code>staff</code>.</p>",
              "code": NEWS, "files": STAFF, "address": "index.php", "visits": [{"post": {"name": "cleo", "pw": "abc"}}],
              "explain": ["The two checks come first.", "<code>$h</code> holds the hash. Only this goes into the table.", "The column has the name <code>hash</code>, so nobody thinks that it is a password."]},
  "mistakes": [
    {"wrong": '"hash" => $pw', "why": "This saves the password itself.", "right": '"hash" => $h'},
    {"wrong": "$h = md5($pw);", "why": "md5 is old and very fast. A thief can try billions of passwords in a short time.", "right": "$h = password_hash(\n  $pw, PASSWORD_DEFAULT\n);"},
    {"wrong": "Password: max 8 letters", "why": "A long password is much harder to guess. Ask for more characters, not for fewer.", "right": "12 characters or more"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Show a hash", "This page shows the password. Show its hash in place of it.", ONEH, L(ONEH[0], ONEH[1], *HASHIT, "echo $h;"), "Put the hash in <code>$h</code>, and echo <code>$h</code>."),
    task("Medium", "A longer password", "Change the page for new staff, so that the password needs 15 characters.", NEWS, swap(NEWS, ("if (strlen($pw) < 12) {", "if (strlen($pw) < 15) {")), "Only one number changes.") | {"files": STAFF, "address": "index.php"},
    task("Challenge", "No easy words", "Some passwords are long, but everybody knows them. Show <code>Too easy.</code> if the password is <code>passwordpassword</code> or <code>123456789012</code>.", NEWS, swap(NEWS, ("$sent = $_POST !== [];", ['$bad = ["123456789012"];', '$bad[] = "passwordpassword";', "if (in_array($pw, $bad)) {", '  $errors[] = "Too easy.";', "}", "$sent = $_POST !== [];"])), "Use a list and <code>in_array()</code>.", "Real sites use lists with millions of stolen passwords.") | {"files": STAFF, "address": "index.php"}]},

 {"id": "check-a-password", "lesson": "check-a-password", "title": "Check a password",
  "intro": "<p>Find the row by the name. Then <strong><code>password_verify()</code></strong> says if the typed password fits the hash. Show <strong>one message</strong> for a wrong name and for a wrong password.</p>",
  "terms": terms("password_verify()", "One message"),
  "steps": ["Read the name and the password from <code>$_POST</code>.", "Find the row: <code>WHERE name = :name</code>", "Take the hash, or an empty text if there is no row.", "Ask <code>password_verify($pw, $hash)</code>.", "If it is false, show <code>" + MSG + "</code>"],
  "images": [im("php2-password-verify", "verify"), im("php2-one-message", "message")],
  "example": {"title": "is it right?", "intro": "<p>Click <strong>Try it</strong> and press Run. Use <code>ana</code> and <code>maple-river-42</code>. Then try something wrong.</p>",
              "code": CHECK, "files": STAFF, "address": "index.php", "visits": [{"post": ANA}],
              "explain": ["The query looks only for the name.", "<code>?? \"\"</code> gives an empty hash if there is no such person. No password fits an empty hash.", "The message is the same in both cases."]},
  "mistakes": [
    {"wrong": "$ok = $pw === $hash;", "why": "The password and its hash are never the same text.", "right": "$ok = password_verify(\n  $pw, $hash\n);"},
    {"wrong": "$h = password_hash(...);\nWHERE hash = :h", "why": "Each hash is different, so this never finds the row.", "right": "WHERE name = :name"},
    {"wrong": "No such name.", "why": "An attacker learns which names exist.", "right": MSG}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Hello, ana", "After a right password, show <code>Welcome, ana!</code>, with the name from the form. Use <code>e()</code>.", CHECK, swap(CHECK, ('  echo "<p>Welcome!</p>";', ["  $n = e($name);", '  echo "<p>Welcome, $n!</p>";'])), "Change only the first block of the <code>if</code>.") | {"files": STAFF, "address": "index.php"},
    task("Medium", "Repair the check", "Nobody can log in on this page. Repair the comparison.", EQUAL, CHECK, "Use <code>password_verify()</code>. It needs the typed password first, and then the hash.") | {"files": STAFF, "address": "index.php"},
    task("Challenge", "Spaces and capitals", "Ana types <code> Ana </code> with a capital letter and spaces, and cannot log in. Make the <strong>name</strong> small and trim it before the query. Do not change the password.", CHECK, swap(CHECK, ('$pw = $_POST["pw"] ?? "";', ['$pw = $_POST["pw"] ?? "";', "$name = trim($name);", "$name = strtolower($name);"])), "<code>strtolower()</code> makes all letters small.", "A space or a capital letter can be a part of a password. So leave it as it was typed.") | {"files": STAFF, "address": "index.php"}]},

 {"id": "log-in-and-log-out", "lesson": "log-in-and-log-out", "title": "Log in and log out",
  "intro": "<p>To <strong>log in</strong> somebody, write the name in the session and give a <strong>new session ID</strong>. To log out, empty the session and use <strong><code>session_destroy()</code></strong>. Our function <code>log_in()</code> in <code>tools.php</code> does the first part.</p>",
  "terms": terms("Log in", "New session ID", "session_destroy()"),
  "steps": ["<code>login.php</code> checks the password.", "If it is right: <code>log_in($name);</code> and <code>go(\"index.php\");</code>", "<code>index.php</code> looks for the name in the session.", "<code>logout.php</code> empties and deletes the session."],
  "images": [im("php2-login-flow", "login")],
  "example": {"title": "in and out", "intro": "<p>Click <strong>Try it</strong> and press Run. Log in as <code>ben</code> with <code>sunny-desk-17</code>, and log out again. Look at all the files above the code.</p>",
              "code": HOME, "files": SITE5, "address": "index.php", "visits": [{"file": "login.php", "post": ANA}],
              "explain": ["Line 4 reads the name from the session.", "If there is no name, the browser goes to <code>login.php</code>.", "The Log out button sends a form with POST."]},
  "mistakes": [
    {"wrong": '$_SESSION["pw"] = $pw;', "why": "Nobody needs the password after the check. Do not keep it.", "right": '$_SESSION["me"] = $name;'},
    {"wrong": "logout.php:\ngo(\"login.php\");", "why": "The page changes, but the session is still there. The next person at the computer is logged in.", "right": "$_SESSION = [];\nsession_destroy();\ngo(\"login.php\");"},
    {"wrong": '<a href="logout.php">', "why": "Another site can send people to this link. Use a form with POST.", "right": '<form action="logout.php"\n method="post">'}],
  "remember": REM[5],
  "practice": [
    task("Easy", "Good to see you", "Change the greeting to <code>Good to see you, ana!</code>", HOME, swap(HOME, ("<p>Hello, <?= e($me) ?>!</p>", ["<p>Good to see you,", "<?= e($me) ?>!</p>"])), "Change only the HTML line.") | {"files": SITE5, "address": "index.php"},
    task("Medium", "Only for Ana", "Under the greeting, show <code>You can close the shop.</code>, but only if <code>ana</code> is logged in.", HOME, swap(HOME, ("<p>Hello, <?= e($me) ?>!</p>", ["<p>Hello, <?= e($me) ?>!</p>", '<?php if ($me === "ana") { ?>', "<p>You can close the", "shop.</p>", "<?php } ?>"])), "Compare the name in the session with <code>ana</code>.") | {"files": SITE5, "address": "index.php"},
    task("Challenge", "Since when?", "Show how many pages the person has opened since the login, such as <code>Pages: 3</code>. Keep the number in the session.", HOME, swap(HOME, ("?>", ['$n = $_SESSION["pages"]', "  ?? 0;", "$n = $n + 1;", '$_SESSION["pages"] = $n;', "?>", "<p>Pages: <?= $n ?></p>"])), "It is the counter from Lesson 1.", "After the log out, the number starts again, because the session is gone.") | {"files": SITE5, "address": "index.php"}]},

 {"id": "protect-pages-and-forms", "lesson": "protect-pages-and-forms", "title": "Protect pages and forms",
  "intro": "<p>Every staff page starts with a <strong>login check</strong>: <code>staff_only();</code>. A <strong>forged form</strong> on another site can use the login of a real person. A secret <strong>token</strong> in your own form stops it. <strong><code>token_ok()</code></strong> compares it with the one in the session.</p>",
  "terms": terms("Login check", "Forged form", "Token", "token_ok()"),
  "steps": ["Start the session and load <code>tools.php</code>.", "Call <code>staff_only();</code>", "Put the token in the form as a hidden field.", "Change data only inside <code>if (token_ok()) { }</code>."],
  "images": [im("php2-login-check", "guard"), im("php2-forged-form", "forged"), im("php2-token", "token")],
  "example": {"title": "a safe staff page", "intro": "<p>Click <strong>Try it</strong> and press Run. Log in as <code>ana</code> with <code>maple-river-42</code>, and add 5 copies. Then find the token in <strong>HTML sent</strong>.</p>",
              "code": STRONG[:-2], "files": SITE6B, "address": "index.php", "visits": [{"file": "login.php", "post": ANA}],
              "explain": ["<code>staff_only()</code> is above everything that reads or changes data.", "The form has a hidden field with the token.", "Without the right token, the stock does not change."]},
  "mistakes": [
    {"wrong": "Hide the link to edit.php", "why": "Anybody can type the address.", "right": "edit.php: staff_only();"},
    {"wrong": "if ($_POST !== []) {\n  // change\n}\nstaff_only();", "why": "The data has already changed when the check runs.", "right": "staff_only();\nif (token_ok()) {\n  // change\n}"},
    {"wrong": 'value="secret123"', "why": "Everybody who looks at your HTML knows this token. It must be random, and new for each session.", "right": 'value="<?= token() ?>"'}],
  "remember": REM[6],
  "practice": [
    task("Easy", "Lock the door", "Everybody can open this page and change the stock. Add the login check.", OPENP, [x for w in OPENP for x in ([w, "staff_only();"] if w == 'require "tools.php";' else [w])], "One line under the <code>require</code> lines is enough.") | {"files": SITE6B, "address": "index.php"},
    task("Medium", "Add the token", "This page has a login check, but its form has no token. Add the hidden field, and use <code>token_ok()</code>.", NEWSP0, NEWSP, "The field goes in the form. The check is in the <code>if</code> at the top.") | {"files": NSITE, "address": "index.php"},
    task("Challenge", "Who was it?", "Only Ana may change the stock. If somebody else presses the button, show <code>Ask Ana.</code> and change nothing.", WEAK[:-2], swap(WEAK[:-2], ("if ($_POST !== []) {", ['$me = $_SESSION["me"];', 'if ($me !== "ana") {', "  if ($_POST !== []) {", '    echo "<p>Ask Ana.</p>";', "  }", "} elseif ($_POST !== []) {"])),
         "The name of the person is in <code>$_SESSION[\"me\"]</code>.", "Being logged in does not mean that you may do everything. Big sites check both.") | {"files": SITE6B, "address": "index.php"}]},
]

if __name__ == "__main__":
    save_notes(5, "Section 5 notes: Staff Login",
               "Step-by-step notes for Section 5: cookies and sessions, password hashes, checking a password, log in and log out, login checks and form tokens, with diagrams, examples, common mistakes and practice tasks.", concepts)
