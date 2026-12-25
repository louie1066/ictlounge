"""Builds content/php-course/notes-9.json (PHP Basic, Section 9 notes). Run: python3 scripts/make_php_notes9.py
Key word cards, alt text, data files and Remember points come from make_php_section9.py. "address" is where the pretend browser starts.
"sent", "error" and "visits" on an example are for scripts/test_php_course.py only."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_php_notes1 import task   # noqa: E402
from make_php_section9 import ALT, GAMES, L, PC, REM, SAVE, SHOP, T, long_lines   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"].replace("<", "&lt;").replace(">", "&gt;"), **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course/{name}.svg", "alt": ALT[key]}


def wrong(bad, why, right):
    return {"wrong": bad, "why": why, "right": right}


TRY = "<p>Click <strong>Try it</strong> and press Run. "
TOOLS = {"tools.php": SHOP["tools.php"]}
SIZES = L("<?php", "$sizes = [", '  "s" => "Small",', '  "m" => "Medium",', '  "l" => "Large",', "];")
LIST = L('<form method="post">', '<p><select name="size">', "<?php")
END = L("?>", "</select></p>", "<button>Send</button>", "</form>")

concepts = [
 {"id": "plan-the-order-page", "lesson": "plan-the-order-page", "title": "Plan a page",
  "intro": "<p>Plan before you code. Decide what the page gets, what it checks and what it shows. A form page has more than one <strong>page state</strong>. A <strong>test plan</strong> tells you if each one works.</p>",
  "terms": terms("Page state", "Test plan"),
  "steps": ["List the values that the visitor sends.", "Write a check for each value, with its error message.", "Decide what the page shows on the first visit, with errors, and when all is right.", "Write a test plan with right and wrong values.", "Build one part at a time, and test it before you go on."],
  "images": [im("php-order-plan", "plan"), im("php-page-states", "states"), im("php-order-tests", "tests")],
  "example": {"title": "a page with three states", "intro": TRY + "Then send an empty box, and after that a name.</p>",
              "code": L("<?php", '$name = $_POST["name"] ?? "";', "$sent = $_POST !== [];", "if (!$sent) {", '  echo "Who are you?";', '} elseif ($name === "") {', '  echo "Type a name.";', "} else {", '  echo "Welcome!";', "}", "?>", '<form method="post">', '<p><input name="name"></p>', "<button>Send</button>", "</form>"),
              "visits": [{"post": {"name": ""}, "sent": 'Type a name.<form method="post">\n<p><input name="name"></p>\n<button>Send</button>\n</form>'}],
              "explain": ["<code>$sent</code> is false on the first visit, because <code>$_POST</code> is empty.", "Each part of the <code>if</code> is one state of the page."]},
  "mistakes": [
    wrong("$sent = $_POST === [];", "This is true when nothing was sent.", "$sent = $_POST !== [];"),
    wrong("$ok = !$errors;", "On the first visit nothing was sent, so ask for both.", "$ok = $sent && !$errors;"),
    wrong("Test: 1, 2, 3", "All these values are right. They do not test your checks.", "Test: 3, 4, 0, empty, two")],
  "remember": REM[1],
  "practice": [
    task("Easy", "The right state", "The page always shows <code>Thank you</code>. Show it only after the form was sent. Before that, show <code>Vote now</code>.", L("<?php", 'echo "Thank you";', "?>", '<form method="post">', '<p><input name="v"></p>', "<button>Vote</button>", "</form>"),
         L("<?php", "$sent = $_POST !== [];", "if ($sent) {", '  echo "Thank you";', "} else {", '  echo "Vote now";', "}", "?>", '<form method="post">', '<p><input name="v"></p>', "<button>Vote</button>", "</form>"), "After Vote, <code>$_POST</code> is not an empty array."),
    task("Medium", "A test plan that runs", "The function <code>fine</code> accepts 1 to 10 copies. Test it with a loop: 0, 1, 10, 11 and an empty text. Show <code>yes</code> or <code>no</code> for each value.", L("<?php", "function fine($q) {", "  return ctype_digit($q)", "    && $q >= 1 && $q <= 10;", "}"),
         L("<?php", "function fine($q) {", "  return ctype_digit($q)", "    && $q >= 1 && $q <= 10;", "}", '$tests = ["0", "1", "10",', '  "11", ""];', "foreach ($tests as $t) {", '  $a = "no";', "  if (fine($t)) {", '    $a = "yes";', "  }", '  echo "<p>[$t]: $a</p>";', "}"),
         "You should see no, yes, yes, no, no.", "Values from a form are text, so the tests are text too."),
    task("Challenge", "Book a table", "A cafe has 6 seats at each table. Make a form with the box <code>n</code>. First visit: <code>How many people?</code> A wrong value or more than 6: <code>Type 1 to 6.</code> All right: <code>Table for 4</code>, and no form.", L("<?php"),
         L("<?php", "$sent = $_POST !== [];", '$n = $_POST["n"] ?? "";', "$fine = ctype_digit($n)", "  && $n >= 1 && $n <= 6;", "if ($fine) {", '  echo "Table for $n";', "} elseif ($sent) {", '  echo "Type 1 to 6.";', "} else {", '  echo "How many people?";', "}", "?>", "<?php if (!$fine) { ?>", '<form method="post">', '<p><input name="n"></p>', "<button>Book</button>", "</form>", "<?php } ?>"),
         "After the check, <code>$n</code> has only digits, so it is safe to show.")]},

 {"id": "show-the-games", "lesson": "show-the-games", "title": "A data file with IDs",
  "intro": "<p>A <strong>data file</strong> holds the values that many pages need. Each record has an <strong>ID</strong> as its key. With the ID you find one record. With a loop you go through all of them.</p>",
  "terms": terms("Data file", "ID"),
  "steps": ["Put the array in its own file, such as <code>games.php</code>. Start the file with <code>&lt;?php</code>.", "Give each record a short ID that is never used twice.", "Load the file with <code>require</code>.", "Read one fact: <code>$games[\"maze\"][\"price\"]</code>", "Go through all records: <code>foreach ($games as $k =&gt; $g)</code>"],
  "images": [im("php-data-file", "data")],
  "example": {"title": "how many copies are there?", "intro": TRY + "Then change a stock number in <code>games.php</code>.</p>",
              "code": L("<?php", 'require "games.php";', "$all = 0;", "foreach ($games as $k => $g) {", '  $all += $g["stock"];', '  echo "<p>$k: ";', '  echo $g["stock"] . "</p>";', "}", 'echo "<p>All: $all</p>";'), "files": GAMES, "sent": "<p>maze: 5</p><p>race: 3</p><p>jump: 0</p><p>All: 8</p>",
              "explain": ["<code>$k</code> is the ID, and <code>$g</code> is the record.", "The page has no game names in it. They all come from the data file."]},
  "mistakes": [
    wrong('$games[0]["name"]', "The keys are IDs, not numbers.", '$games["maze"]["name"]'),
    wrong('$games["name"]["maze"]', "First the ID, then the fact.", '$games["maze"]["name"]'),
    wrong('"maze" => [...],\n"maze" => [...]', "The second record takes the place of the first. Each ID must be different.", '"maze" => [...],\n"maze2" => [...]')],
  "remember": REM[2],
  "practice": [
    task("Easy", "The price of one game", "Show the price of Robo Race with <code>money()</code>.", L("<?php", 'require "games.php";', 'require "tools.php";'), L("<?php", 'require "games.php";', 'require "tools.php";', 'echo money(', '  $games["race"]["price"]', ");"), "Its ID is <code>race</code>.") | {"files": SHOP},
    task("Medium", "Almost gone", "Show the names of all games with fewer than 5 copies, but not the ones that are sold out.", L("<?php", 'require "games.php";'),
         L("<?php", 'require "games.php";', "foreach ($games as $k => $g) {", '  $s = $g["stock"];', "  if ($s > 0 && $s < 5) {", '    echo $g["name"];', "  }", "}"), "Only Robo Race has 1 to 4 copies.") | {"files": GAMES},
    task("Challenge", "One page for every game", "Make a link for each game, such as <code>?id=maze</code>. If an ID is in the address and in <code>$games</code>, show the name and the stock of this game under the links.", L("<?php", 'require "games.php";'),
         L("<?php", 'require "games.php";', "foreach ($games as $k => $g) {", '  $n = $g["name"];', "  echo \"<p>\";", "  echo \"<a href='?id=$k'>\";", '  echo "$n</a></p>";', "}", '$id = $_GET["id"] ?? "";', "$g = $games[$id] ?? [];", "if ($g) {", '  echo "<h2>";', '  echo $g["name"] . "</h2>";', '  echo "In stock: ";', '  echo $g["stock"];', "}"),
         "One file now shows a page for each game.") | {"files": GAMES}]},

 {"id": "the-order-form", "lesson": "the-order-form", "title": "Lists in a form",
  "intro": "<p>With <strong>select</strong>, a visitor picks one <strong>option</strong> and cannot make a spelling mistake. PHP writes the options with a loop. The word <strong>selected</strong> keeps the choice.</p>",
  "terms": terms("select", "option", "selected"),
  "steps": ["Write a <code>&lt;select&gt;</code> with a <code>name</code>.", "Start with an option <code>Choose</code> that has an empty value.", "Use a loop to write one option for each record, with the ID as its value.", "Compare each ID with the ID that was sent.", "If they are the same, put <code>selected</code> in the option."],
  "images": [im("php-select-value", "select")],
  "example": {"title": "a list of sizes", "intro": TRY + "Pick a size and press Send. The page shows what PHP gets.</p>",
              "code": L(*SIZES, 'echo $_POST["size"] ?? "";', "?>", *LIST, "foreach ($sizes as $k => $w) {", "  echo \"<option value='$k'>\";", '  echo "$w</option>";', "}", *END),
              "visits": [{"post": {"size": "m"}, "sent": "m<form method=\"post\">\n<p><select name=\"size\">\n<option value='s'>Small</option><option value='m'>Medium</option><option value='l'>Large</option></select></p>\n<button>Send</button>\n</form>"}],
              "explain": ["The visitor reads <code>Medium</code>, but PHP gets <code>m</code>.", "The list does not keep the choice yet. That is the first practice task."]},
  "mistakes": [
    wrong('<option name="game">', "The name goes on the select tag.", '<select name="game">'),
    wrong('<select value="race">', "HTML does not use a value on select.", '<option selected\n value="race">'),
    wrong('echo "<option value="$k">";', "The quote mark before $k ends the text. Use single quotes inside.", "echo \"<option value='$k'>\";")],
  "remember": REM[3],
  "practice": [
    task("Easy", "Keep the size", "After Send, the list goes back to Small. Keep the size that was picked.", L(*SIZES, '$id = $_POST["size"] ?? "";', "?>", *LIST, "foreach ($sizes as $k => $w) {", "  echo \"<option value='$k'>\";", '  echo "$w</option>";', "}", *END),
         L(*SIZES, '$id = $_POST["size"] ?? "";', "?>", *LIST, "foreach ($sizes as $k => $w) {", '  $s = "";', "  if ($k === $id) {", '    $s = "selected";', "  }", '  echo "<option $s";', "  echo \" value='$k'>\";", '  echo "$w</option>";', "}", *END), "Compare the key with the value that was sent."),
    task("Medium", "How old are you?", "Make a list with the ages 9 to 15. Use a <code>for</code> loop. After Send, show <code>You are 14</code>.", L('<form method="post">', '<p><select name="age">', "</select></p>", "<button>Send</button>", "</form>"),
         L('<form method="post">', '<p><select name="age">', "<?php", "for ($i = 9; $i <= 15; $i++) {", '  echo "<option>$i</option>";', "}", "?>", "</select></p>", "<button>Send</button>", "</form>", "<?php", '$age = $_POST["age"] ?? "";', "if (ctype_digit($age)) {", '  echo "You are $age";', "}"),
         "With no <code>value</code>, an option sends its own words. For numbers that is fine."),
    task("Challenge", "Filter the shop", "Make a GET form with a list called <code>max</code>: <code>$15</code>, <code>$20</code> and <code>$25</code>, with the values 15, 20 and 25. Show the names of the games that cost this much or less.", L("<?php", 'require "games.php";', "?>"),
         L("<?php", 'require "games.php";', "?>", "<form>", '<p><select name="max">', "<?php", "foreach ([15, 20, 25] as $p) {", "  echo \"<option value='$p'>\";", '  echo "\\$$p</option>";', "}", "?>", "</select></p>", "<button>Show</button>", "</form>", "<?php", '$max = $_GET["max"] ?? 0;', "foreach ($games as $k => $g) {", '  if ($g["price"] <= $max) {', '    echo "<p>";', '    echo $g["name"] . "</p>";', "  }", "}"),
         "A filter only looks something up, so GET is right.") | {"files": GAMES}]},

 {"id": "check-the-order", "lesson": "check-the-order", "title": "Safe orders and receipts",
  "intro": "<p>A visitor can change every value that the page sends. This is <strong>tampering</strong>. So look up each ID, take the price from your own data, and do the sums only when there are no errors.</p>",
  "terms": terms("Tampering"),
  "steps": ["Look up the game: <code>$game = $games[$id] ?? [];</code>", "If <code>$game</code> is empty, add an error.", "Check that the number has only digits, is 1 or more, and is not more than the stock.", "Work out <code>$ok</code>: sent, and no errors.", "If <code>$ok</code> is true, take the price from <code>$game</code> and work out the total.", "Show the receipt in place of the form."],
  "images": [im("php-tampering", "tamper"), im("php-order-total", "total")],
  "example": {"title": "an order in the address", "intro": TRY + "Then change the values in the address bar, and press Go.</p>",
              "code": L("<?php", 'require "games.php";', 'require "tools.php";', '$id = $_GET["id"] ?? "";', '$qty = $_GET["qty"] ?? "";', "$g = $games[$id] ?? [];", '$max = $g["stock"] ?? 0;', "if (!ctype_digit($qty)", "  || $qty < 1", "  || $qty > $max) {", '  echo "Not possible";', "} else {", '  $p = $g["price"];', '  echo money($p * $qty);', "}"), "files": SHOP, "address": "index.php?id=race&qty=3", "sent": "$73.50",
              "explain": ["A made-up ID gives an empty array, so <code>$max</code> is 0 and the order is not possible.", "The price never comes from the address."]},
  "mistakes": [
    wrong("$game = $games[$id];", "A made-up ID gives a warning.", "$game = $games[$id] ?? [];"),
    wrong('$p = $_POST["price"];', "The visitor can send any price.", '$p = $game["price"];'),
    wrong("if ($qty >= $max)", "This stops an order for the last copies.", "if ($qty > $max)")],
  "remember": REM[4],
  "practice": [
    task("Easy", "No such game", "The page gives a warning for an ID that is not in the shop. Show <code>No such game</code> in its place.", L("<?php", 'require "games.php";', '$id = $_GET["id"] ?? "";', "$g = $games[$id];", 'echo $g["name"];'), L("<?php", 'require "games.php";', '$id = $_GET["id"] ?? "";', "$g = $games[$id] ?? [];", 'echo $g["name"]', '  ?? "No such game";'),
         "The first <code>??</code> gives an empty array. The second one gives the message.") | {"files": GAMES, "address": "index.php?id=gold"},
    task("Medium", "Three for less", "Orders of 3 or more copies get 10% off. Show the total for Lava Maze. The number is in the address.", L("<?php", 'require "tools.php";', '$qty = $_GET["qty"] ?? "";', "$sum = 0;", "if (ctype_digit($qty)) {", "  $sum = 20 * $qty;", "}", "echo money($sum);"),
         L("<?php", 'require "tools.php";', '$qty = $_GET["qty"] ?? "";', "$sum = 0;", "if (ctype_digit($qty)) {", "  $sum = 20 * $qty;", "  if ($qty >= 3) {", "    $sum = $sum * 0.9;", "  }", "}", "echo money($sum);"), "3 copies cost $60.00, and 10% off gives $54.00.") | {"files": TOOLS, "address": "index.php?qty=3"},
    task("Challenge", "A visit counter", "Each visit adds one line to <code>log.txt</code>. The page shows how many visits there were, and a link to visit it again. The extra challenge in the last lesson explains the file functions.", L("<?php", '$file = "log.txt";'),
         SAVE, "Click the link a few times. Run starts with no saved files, so the number is 1 again.")]},
]

notes = {"title": "Section 9 notes: Final project",
         "summary": "Step-by-step notes for Section 9: planning a page, data files with IDs, lists in a form, safe orders and receipts, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        steps = [c["example"], *c["practice"]]
        long_lines(c["id"], [s.get(k) for s in steps for k in ("code", "starter", "solution")] + [body for s in steps for k in ("files", "solution_files") for body in s.get(k, {}).values()] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error", "visits")}} for c in concepts]}
    (PC / "notes-9.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-9.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
