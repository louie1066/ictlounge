"""Builds content/php-course/notes-8.json (PHP Basic, Section 8 notes). Run: python3 scripts/make_php_notes8.py
Key word cards, alt text and Remember points come from make_php_section8.py. "address" is where the pretend browser starts.
"sent", "error" and "visits" on an example are for scripts/test_php_course.py only."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_php_notes1 import task   # noqa: E402
from make_php_section8 import ALT, L, PC, REM, T, TOOL, long_lines   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"), **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course/{name}.svg", "alt": ALT[key]}


def wrong(bad, why, right):
    return {"wrong": bad, "why": why, "right": right}


TRY = "<p>Click <strong>Try it</strong> and press Run. "

concepts = [
 {"id": "how-a-form-sends-data", "lesson": "how-a-form-sends-data", "title": "How a form sends data",
  "intro": "<p>A <strong>form</strong> lets a visitor send values to your page. Each box has a <strong>name</strong>. PHP finds the value in the array <strong>$_GET</strong>, with this name as the key.</p>",
  "terms": terms("Form", "input", "name", "Submit button", "action", "$_GET"),
  "steps": ["Write a <code>&lt;form&gt;</code> element. Its <code>action</code> is the page that gets the values.", "Add an <code>&lt;input&gt;</code> for each value, and give it a <code>name</code>.", "Put each box and its words in a <code>&lt;label&gt;</code>.", "Add a <code>&lt;button&gt;</code> to send the form.", "On the other page, read each value: <code>$_GET[\"game\"]</code>"],
  "images": [im("php-form-journey", "journey"), im("php-form-parts", "parts")],
  "example": {"title": "a greeting on a second page", "intro": TRY + "Type a name in the preview and press Send.</p>",
              "code": L('<form action="hello.php">', "<p><label>Name:", '<input name="who">', "</label></p>", "<button>Send</button>", "</form>"), "files": {"hello.php": L("<?php", '$who = $_GET["who"];', 'echo "Hello, $who!";')},
              "visits": [{"file": "hello.php", "get": {"who": "Ana"}, "sent": "Hello, Ana!"}],
              "explain": ["The browser sends <code>who=Ana</code> to <code>hello.php</code>.", "The name of the box and the key in <code>$_GET</code> are the same word."]},
  "mistakes": [
    wrong("<input>", "The box has no name, so its value is not sent.", '<input name="game">'),
    wrong('<input name="game">\n$_GET["Game"]', "The key must match the name exactly. Capital letters matter.", '<input name="game">\n$_GET["game"]'),
    wrong("</form>\n<button>Send</button>", "The button is outside the form, so it sends nothing.", "<button>Send</button>\n</form>")],
  "remember": REM[1],
  "practice": [
    task("Easy", "Give the box a name", "The page <code>city.php</code> shows a city, but it gets nothing. Repair the form.", L('<form action="city.php">', "<p><input></p>", "<button>Send</button>", "</form>"), L('<form action="city.php">', '<p><input name="city"></p>', "<button>Send</button>", "</form>"),
         "Look in <code>city.php</code> to find the key.") | {"files": {"city.php": L("<?php", '$city = $_GET["city"];', 'echo "You live in $city";')}},
    task("Medium", "First name and last name", "Make a form with the boxes <code>first</code> and <code>last</code>. The page <code>name.php</code> shows the full name with a space in it.", L("<h1>Your name</h1>"),
         L("<h1>Your name</h1>", '<form action="name.php">', '<p><input name="first"></p>', '<p><input name="last"></p>', "<button>Send</button>", "</form>"),
         "Each box has its own name, and each name is a key in <code>$_GET</code>.") | {"files": {"name.php": L("<?php", "")}, "solution_files": {"name.php": L("<?php", '$a = $_GET["first"];', '$b = $_GET["last"];', 'echo "$a $b";')}},
    task("Challenge", "A tiny story", "Ask for an animal and a food. The page <code>story.php</code> uses each word two times in a short story.", L("<h1>Story maker</h1>"),
         L("<h1>Story maker</h1>", '<form action="story.php">', "<p><label>Animal:", '<input name="pet">', "</label></p>", "<p><label>Food:", '<input name="food">', "</label></p>", "<button>Tell me</button>", "</form>"),
         "Store each value in a variable. Then you can use it as often as you like.") | {"files": {"story.php": L("<?php", "")}, "solution_files": {"story.php": L("<?php", '$pet = $_GET["pet"];', '$food = $_GET["food"];', 'echo "<p>A $pet had $food.";', 'echo " No more $food!";', 'echo " Poor $pet.</p>";')}}]},

 {"id": "get-and-the-address-bar", "lesson": "get-and-the-address-bar", "title": "GET and the address bar",
  "intro": "<p>A GET form puts its values in the address, after a question mark. This is the <strong>query string</strong>. On the first visit there are no values, so your page must work without them.</p>",
  "terms": terms("Query string", "??", "isset"),
  "steps": ["Get the value with a second value for the first visit: <code>$_GET[\"game\"] ?? \"\"</code>", "Ask if it is empty: <code>if ($game === \"\")</code>", "Or ask if the form was sent: <code>if (isset($_GET[\"game\"]))</code>", "Test the page three times: with no value, with an empty value and with a real value."],
  "images": [im("php-query-string", "query"), im("php-missing-or-empty", "missing")],
  "example": {"title": "a page with two values", "intro": TRY + "Then change the values in the address bar and press Go.</p>",
              "code": L("<?php", '$game = $_GET["game"] ?? "?";', '$level = $_GET["lv"] ?? "1";', 'echo "$game, level $level";'), "address": "index.php?game=Maze&lv=4", "sent": "Maze, level 4",
              "explain": ["The <code>&amp;</code> sign stands between two values.", "Delete <code>&amp;lv=4</code> from the address. The page shows level 1, the second value."]},
  "mistakes": [
    wrong('$g = $_GET["game"];', "On the first visit the key is missing, and PHP shows a warning.", '$g = $_GET["game"] ?? "";'),
    wrong('$_get["game"]', "The name has capital letters.", '$_GET["game"]'),
    wrong("index.php?game=Maze?qty=2", "Only the first value has a question mark in front.", "index.php?game=Maze&qty=2")],
  "remember": REM[2],
  "practice": [
    task("Easy", "No more warning", "The first visit shows a warning. Use <code>??</code>, so that the page says <code>Hi, you!</code> if no name was sent.", L("<?php", '$n = $_GET["name"];', 'echo "Hi, $n!";'), L("<?php", '$n = $_GET["name"] ?? "you";', 'echo "Hi, $n!";'),
         "The second value can be any text."),
    task("Medium", "Links for three levels", "Make three links on the page: Easy, Normal and Hard. Each one sends another value for <code>lv</code>. The page shows the level, or <code>Choose a level</code> on the first visit.", L("<?php"),
         L('<a href="?lv=Easy">Easy</a>', '<a href="?lv=Normal">', "Normal</a>", '<a href="?lv=Hard">Hard</a>', "<?php", '$lv = $_GET["lv"] ?? "";', 'if ($lv === "") {', '  echo "Choose a level";', "} else {", '  echo "<p>Level: $lv</p>";', "}"),
         "A link with <code>?lv=Easy</code> opens the same page with this value."),
    task("Challenge", "Price search", "Make a form with a box called <code>max</code>. The page lists every game that costs this price or less.", L("<?php", "$all = [", '  "Maze" => 20,', '  "Race" => 35,', '  "Golf" => 15,', "];", "?>"),
         L("<?php", "$all = [", '  "Maze" => 20,', '  "Race" => 35,', '  "Golf" => 15,', "];", "?>", "<form>", '<p><input name="max"></p>', "<button>Search</button>", "</form>", "<?php", '$max = $_GET["max"] ?? 0;', "foreach ($all as $g => $p) {", "  if ($p <= $max) {", '    echo "<p>$g: $p</p>";', "  }", "}"),
         "The second value is 0, so the first visit lists no games.", "What happens if somebody types <code>cheap</code>? The next lessons show how to check this.")]},

 {"id": "post", "lesson": "post", "title": "POST",
  "intro": "<p>With <code>method=\"post\"</code>, the browser sends the values inside the request and not in the address. PHP puts them in <strong>$_POST</strong>. Use it for everything that does something, such as an order or a message.</p>",
  "terms": terms("method", "$_POST", "textarea"),
  "steps": ["Does the form only look something up? Use GET.", "Does it do something? Write <code>method=\"post\"</code> in the form tag.", "Read the values from <code>$_POST</code>.", "For a long text, use a <code>&lt;textarea&gt;</code> with a name and a closing tag."],
  "images": [im("php-get-or-post", "methods")],
  "example": {"title": "a message with its length", "intro": TRY + "Send a message, and read the line under the page.</p>",
              "code": L('<form method="post">', '<p><textarea name="msg">', "</textarea></p>", "<button>Send</button>", "</form>", "<?php", 'if (isset($_POST["msg"])) {', '  echo strlen($_POST["msg"]);', '  echo " letters";', "}"),
              "visits": [{"post": {"msg": "Hello"}, "sent": '<form method="post">\n<p><textarea name="msg">\n</textarea></p>\n<button>Send</button>\n</form>\n5 letters'}],
              "explain": ["The address does not change when you press Send.", "Only the pretend browser shows the POST values. They are not a secret for the server, or for anybody on the way without https."]},
  "mistakes": [
    wrong('<form method="post">\n$_GET["msg"]', "A POST form fills another array.", '<form method="post">\n$_POST["msg"]'),
    wrong('<textarea name="msg">', "A textarea needs a closing tag. Without it, the rest of the page is in the box.", '<textarea name="msg">\n</textarea>'),
    wrong('<form action="post">', "This sends the values to a page with the name post.", '<form method="post">')],
  "remember": REM[3],
  "practice": [
    task("Easy", "Hide it from the address", "Change this form and the PHP code, so that the word is sent with POST.", L("<form>", '<p><input name="word"></p>', "<button>Send</button>", "</form>", "<?php", 'echo $_GET["word"] ?? "";'),
         L('<form method="post">', '<p><input name="word"></p>', "<button>Send</button>", "</form>", "<?php", 'echo $_POST["word"] ?? "";'), "You need to change two places: the form tag and the array."),
    task("Medium", "Guess the number", "The secret number is 7. Make a POST form with a box called <code>n</code>. The page answers <code>Right!</code>, <code>Too low</code> or <code>Too high</code>.", L("<?php"),
         L('<form method="post">', '<p><input name="n"></p>', "<button>Guess</button>", "</form>", "<?php", '$n = $_POST["n"] ?? "";', 'if ($n === "") {', '  echo "Guess!";', '} elseif ($n === "7") {', '  echo "Right!";', "} elseif ($n < 7) {", '  echo "Too low";', "} else {", '  echo "Too high";', "}"),
         "The value is text, so compare it with <code>\"7\"</code>. The signs <code>&lt;</code> and <code>&gt;</code> work with a number in quote marks too."),
    task("Challenge", "A secret word", "Make a form with a <code>password</code> box. If the visitor types <code>pixel</code>, the page shows <code>Welcome!</code>. If not, it shows <code>Wrong word</code>. The first visit shows only the form.", L("<?php"),
         L('<form method="post">', '<p><input type="password"', ' name="word"></p>', "<button>Enter</button>", "</form>", "<?php", 'if (isset($_POST["word"])) {', '  $w = $_POST["word"];', '  if ($w === "pixel") {', '    echo "Welcome!";', "  } else {", '    echo "Wrong word";', "  }", "}"),
         "This is only for practice. A real site never writes a password in its code.")]},

 {"id": "check-the-input", "lesson": "check-the-input", "title": "Check the input",
  "intro": "<p>Visitors leave boxes empty and make mistakes. <strong>Validate</strong> every value before you use it. The value is always text, so ask what kind of text it is.</p>",
  "terms": terms("Validate", "is_numeric", "ctype_digit", "filter_var"),
  "steps": ["Get the value, and use <code>trim</code> to take away the spaces.", "Is it empty? Compare it with <code>\"\"</code>.", "Is it the right kind? Use <code>ctype_digit</code>, <code>is_numeric</code> or <code>filter_var</code>.", "Is it in the right range, such as 1 to 10?", "Add a message to <code>$errors</code> for each mistake.", "Show all the messages with a loop."],
  "images": [im("php-which-check", "which"), im("php-check-ladder", "ladder")],
  "example": {"title": "a check of an age", "intro": TRY + "Then test it with <code>200</code>, <code>-1</code> and <code>ten</code> in the address bar.</p>",
              "code": L("<?php", '$age = $_GET["age"] ?? "";', "if (!ctype_digit($age)) {", '  echo "Type a number.";', "} elseif ($age > 120) {", '  echo "Is that right?";', "} else {", '  echo "Thank you!";', "}"), "address": "index.php?age=14", "sent": "Thank you!",
              "explain": ["<code>ctype_digit</code> stops an empty text, words, minus signs and dots.", "After that, PHP can compare the value with a number."]},
  "mistakes": [
    wrong('if ($_GET["qty"] === 3)', "The value is text, so this is never true.", 'if ($_GET["qty"] === "3")'),
    wrong("filter_var($m, EMAIL)", "This is not the name of the check.", "filter_var(\n  $m,\n  FILTER_VALIDATE_EMAIL\n)"),
    wrong('<input name="n" required>', "Without a check in PHP too, a visitor can still send an empty value.", '<input name="n" required>\nif (trim($n) === "")')],
  "remember": REM[4],
  "practice": [
    task("Easy", "Price or no price", "Show <code>Price is fine</code> if the price is a number. If not, show <code>Not a price</code>. Prices such as 24.50 are fine.", L("<?php", '$p = $_GET["price"] ?? "";'), L("<?php", '$p = $_GET["price"] ?? "";', "if (is_numeric($p)) {", '  echo "Price is fine";', "} else {", '  echo "Not a price";', "}"),
         "<code>ctype_digit</code> does not accept the dot, so use <code>is_numeric</code>.") | {"address": "index.php?price=24.50"},
    task("Medium", "Five stars", "A review has 1 to 5 stars. Check the value <code>stars</code>. If it is right, show that many stars. If not, show <code>Give 1 to 5 stars</code>.", L("<?php", '$n = $_GET["stars"] ?? "";'),
         L("<?php", '$n = $_GET["stars"] ?? "";', "if (!ctype_digit($n)", "  || $n < 1 || $n > 5) {", '  echo "Give 1 to 5 stars";', "} else {", '  echo str_repeat("*", $n);', "}"),
         "PHP looks at the first question first. If it is true, it does not ask the others.") | {"address": "index.php?stars=4"},
    task("Challenge", "Three checks, three messages", "Check a name, an email address and an age of 12 or more. Collect the messages in <code>$errors</code> and show them in a list. If there are none, show <code>All good!</code>", L("<?php", '$name = $_GET["name"] ?? "";', '$mail = $_GET["mail"] ?? "";', '$age = $_GET["age"] ?? "";', "$errors = [];"),
         L("<?php", '$name = $_GET["name"] ?? "";', '$mail = $_GET["mail"] ?? "";', '$age = $_GET["age"] ?? "";', "$errors = [];", 'if (trim($name) === "") {', '  $errors[] = "No name";', "}", "$ok = filter_var(", "  $mail,", "  FILTER_VALIDATE_EMAIL", ");", "if (!$ok) {", '  $errors[] = "Wrong email";', "}", "if (!ctype_digit($age)", "  || $age < 12) {", '  $errors[] = "Wrong age";', "}", 'echo "<ul>";', "foreach ($errors as $err) {", '  echo "<li>$err</li>";', "}", 'echo "</ul>";', "if (count($errors) === 0) {", '  echo "All good!";', "}"),
         "Each check has its own <code>if</code>, so the visitor sees all the messages at once.") | {"address": "index.php?name=&mail=ana@&age=9"}]},

 {"id": "show-input-safely", "lesson": "show-input-safely", "title": "Show input safely",
  "intro": "<p>A visitor can type HTML or a script. If you show it as it is, it becomes a part of your page. <strong>htmlspecialchars</strong> turns the signs into <strong>entities</strong>, so the browser shows them as text.</p>",
  "terms": terms("htmlspecialchars", "Entity", "XSS"),
  "steps": ["Make a short function <code>e</code> in <code>tools.php</code>. It returns <code>htmlspecialchars($text)</code>.", "Load the file with <code>require</code>.", "Show each value from a visitor with <code>&lt;?= e($name) ?&gt;</code>", "For a text with more lines, write <code>nl2br(e($msg))</code>.", "Test the page: type <code>&lt;b&gt;Hi&lt;/b&gt;</code> in every box."],
  "images": [im("php-html-danger", "danger"), im("php-entities", "entities")],
  "example": {"title": "a safe comment", "intro": TRY + "Look at <strong>Page</strong>, and then at <strong>HTML sent</strong>.</p>",
              "code": L("<?php", 'require "tools.php";', '$c = $_GET["c"] ?? "";', "?>", "<p>Comment:", "<?= e($c) ?></p>"), "files": TOOL, "address": "index.php?c=I <3 games", "sent": "<p>Comment:\nI &lt;3 games</p>",
              "explain": ["The browser shows the heart just as it was typed.", "In HTML sent, the less-than sign is an entity."]},
  "mistakes": [
    wrong("<p><?= $name ?></p>", "The text of a visitor goes into the page as HTML.", "<p><?= e($name) ?></p>"),
    wrong("e(nl2br($msg))", "Your own br tags become text too.", "nl2br(e($msg))"),
    wrong("$n = e($n);\necho e($n);", "The function runs two times, so the visitor sees entities.", "echo e($n);")],
  "remember": REM[5],
  "practice": [
    task("Easy", "Repair the heading", "Make the title safe. The function <code>e</code> is in <code>tools.php</code>.", L("<?php", 'require "tools.php";', '$t = $_GET["t"] ?? "";', "?>", "<h1><?= $t ?></h1>"), L("<?php", 'require "tools.php";', '$t = $_GET["t"] ?? "";', "?>", "<h1><?= e($t) ?></h1>"),
         "Only the line that shows the value changes.") | {"files": TOOL, "address": "index.php?t=<i>Sale</i>"},
    task("Medium", "A list of comments", "Show every comment in a list, and make each one safe.", L("<?php", 'require "tools.php";', "$all = [", '  "Nice!",', '  "I <3 <b>Maze</b>",', '  "5 > 4 stars",', "];"),
         L("<?php", 'require "tools.php";', "$all = [", '  "Nice!",', '  "I <3 <b>Maze</b>",', '  "5 > 4 stars",', "];", 'echo "<ul>";', "foreach ($all as $c) {", "  $safe = e($c);", '  echo "<li>$safe</li>";', "}", 'echo "</ul>";'),
         "The tags in your own echo lines are not changed. Only the comments go through <code>e</code>.") | {"files": TOOL},
    task("Challenge", "A poem with lines", "Make a POST form with a <code>textarea</code> called <code>poem</code>. Show the poem under the form. It must be safe, and it must keep its lines.", L("<?php", 'require "tools.php";', "?>"),
         L("<?php", 'require "tools.php";', "?>", '<form method="post">', '<p><textarea name="poem">', "</textarea></p>", "<button>Show</button>", "</form>", "<?php", '$poem = $_POST["poem"] ?? "";', "echo nl2br(e($poem));"),
         "First <code>e</code>, and then <code>nl2br</code>.") | {"files": TOOL}]},

 {"id": "keep-what-was-typed", "lesson": "keep-what-was-typed", "title": "Keep what was typed",
  "intro": "<p>After a mistake, a good form comes back with the visitor's text still in it. This is a <strong>sticky form</strong>. It shows the errors above the boxes, and it goes away when everything is right.</p>",
  "terms": terms("value", "Sticky form"),
  "steps": ["Get every value with <code>??</code>, so the boxes are empty on the first visit.", "Write the value back: <code>value=\"&lt;?= e($name) ?&gt;\"</code>", "In a <code>textarea</code>, put the text between the tags.", "Check the values, and collect the errors.", "Work out <code>$ok</code>: the form was sent, and there are no errors.", "Use <code>if ($ok)</code> for the thank-you message, and <code>else</code> for the errors and the form."],
  "images": [im("php-sticky-form", "sticky"), im("php-form-or-thanks", "branch"), im("php-contact-plan", "contact")],
  "example": {"title": "a form that remembers", "intro": TRY + "Send a name, and look at the box.</p>",
              "code": L("<?php", 'require "tools.php";', '$n = $_POST["n"] ?? "";', "?>", '<form method="post">', '<p><input name="n"', ' value="<?= e($n) ?>"></p>', "<button>Send</button>", "</form>"), "files": TOOL,
              "visits": [{"post": {"n": "Ana"}, "sent": '<form method="post">\n<p><input name="n"\n value="Ana"></p>\n<button>Send</button>\n</form>'}],
              "explain": ["On the first visit, <code>$n</code> is an empty text, so the box is empty.", "After Send, PHP writes the name into the new page."]},
  "mistakes": [
    wrong("value=<?= e($n) ?>", "Without quote marks, the value ends at the first space.", 'value="<?= e($n) ?>"'),
    wrong('<textarea name="m"\n value="<?= e($m) ?>">', "A textarea does not use value.", '<textarea name="m"><?=\n  e($m) ?></textarea>'),
    wrong("$ok = !$errors;", "The first visit is not a sent form. Ask for both.", "$ok = $sent && !$errors;")],
  "remember": REM[6],
  "practice": [
    task("Easy", "Remember the search", "The search box is empty after each search. Keep the word in the box.", L("<?php", 'require "tools.php";', '$q = $_GET["q"] ?? "";', "?>", "<form>", '<p><input name="q"></p>', "<button>Search</button>", "</form>"),
         L("<?php", 'require "tools.php";', '$q = $_GET["q"] ?? "";', "?>", "<form>", '<p><input name="q"', ' value="<?= e($q) ?>"></p>', "<button>Search</button>", "</form>"),
         "This works for GET forms too.") | {"files": TOOL, "address": "index.php?q=maze"},
    task("Medium", "Thank you, and no form", "After the visitor sends an answer, show <code>Thank you!</code> in place of the form. An empty answer does not count.", L("<?php", '$a = $_POST["a"] ?? "";', "?>", '<form method="post">', "<p>Your favourite game?</p>", '<p><input name="a"></p>', "<button>Send</button>", "</form>"),
         L("<?php", '$a = $_POST["a"] ?? "";', '$done = trim($a) !== "";', "?>", "<?php if ($done) { ?>", "<p>Thank you!</p>", "<?php } else { ?>", '<form method="post">', "<p>Your favourite game?</p>", '<p><input name="a"></p>', "<button>Send</button>", "</form>", "<?php } ?>"),
         "Do not forget the last curly brace, in its own PHP tags."),
    task("Challenge", "An order with an error", "Finish the order form. The number must be 1 or more. After a mistake, show <code>How many?</code> above the form and keep the text in the box. After a right order, show <code>Order: 3</code> in place of the form.", L("<?php", 'require "tools.php";', "?>", '<form method="post">', '<p><input name="qty"></p>', "<button>Order</button>", "</form>"),
         L("<?php", 'require "tools.php";', '$q = $_POST["qty"] ?? "";', "$sent = $_POST !== [];", "$fine = ctype_digit($q)", "  && $q >= 1;", "?>", "<?php if ($fine) { ?>", "<p>Order: <?= e($q) ?></p>", "<?php } else { ?>", "<?php if ($sent) { ?>", "<p>How many?</p>", "<?php } ?>", '<form method="post">', '<p><input name="qty"', ' value="<?= e($q) ?>"></p>', "<button>Order</button>", "</form>", "<?php } ?>"),
         "There are two questions: is the order fine, and was anything sent?") | {"files": TOOL}]},
]

notes = {"title": "Section 8 notes: Forms",
         "summary": "Step-by-step notes for Section 8: how forms send data, GET, POST, checking the input, safe output and sticky forms, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        steps = [c["example"], *c["practice"]]
        long_lines(c["id"], [s.get(k) for s in steps for k in ("code", "starter", "solution")] + [body for s in steps for k in ("files", "solution_files") for body in s.get(k, {}).values()] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error", "visits")}} for c in concepts]}
    (PC / "notes-8.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-8.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
