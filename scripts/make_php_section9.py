"""Builds content/php-course/section-9.json (PHP Basic, Section 9 Final Project: Pixel Games Order Page). Run: python3 scripts/make_php_section9.py
Helpers and the meaning of each key: see scripts/make_php_section1.py and make_php_section8.py. The project grows in Lessons 2 to 4: each starter
holds the finished part before it (PART2, PART3 and ERRS below). Lesson 5 has the quiz, the certificate and the optional guest book.
Test every task, example and prediction in real PHP: python3 scripts/test_php_course.py 9 (after python3 generate.py)."""
import make_php_section1 as s1
from make_php_section1 import L, PC, RUNS, fill, from_php, has, img, long_lines, predict, quiz, set_letters, shows, task, true_false, ul   # noqa: F401
from make_php_section2 import code_has
from make_php_section5 import lacks
from make_php_section8 import box_holds, none, sends

# Key word cards, as approved by Mark (25 Dec 2026)
T = {
    "Page state": {"word": "Page state", "say": "One of the ways a page can look.", "eg": "form, errors, receipt"},
    "Test plan": {"word": "Test plan", "say": "A list of values to try, and what the page should show.", "eg": "qty 0: How many?", "mark": "How many?"},
    "Data file": {"word": "Data file", "say": "A file that holds only values for other pages.", "eg": 'require "games.php";', "mark": '"games.php"'},
    "ID": {"word": "ID", "say": "A short name for one record. It is never used twice.", "eg": '"maze" => [ ... ]', "mark": '"maze"'},
    "select": {"word": "<select>", "say": "A list where the visitor picks one answer.", "eg": '<select name="game">', "mark": "<select"},
    "option": {"word": "<option>", "say": "One answer in the list.", "eg": "<option>Lava Maze</option>", "mark": ["<option>", "</option>"]},
    "selected": {"word": "selected", "say": "Marks the option that is picked at the start.", "eg": "<option selected>", "mark": "selected"},
    "Tampering": {"word": "Tampering", "say": "Changing the values that a page sends.", "eg": "game=gold", "mark": "gold"},
    "file_put_contents": {"word": "file_put_contents", "say": "Saves text in a file.", "eg": 'file_put_contents("book.txt", $t)', "mark": "file_put_contents"},
    "FILE_APPEND": {"word": "FILE_APPEND", "say": "Adds to the end of the file and keeps the old text.", "eg": "FILE_APPEND", "mark": "FILE_APPEND"},
    "file": {"word": "file", "say": "Reads a file into an array, one line for each item.", "eg": 'file("book.txt")', "mark": "file("},
    "Local server": {"word": "Local server", "say": "A server that runs on your own computer.", "eg": "php -S localhost:8000", "mark": "localhost:8000"},
}

REM = {
    1: ["Plan first: what does the page get, what does it check, and what does it show?",
        "The order page has three states: the first visit, a form with errors, and a receipt.",
        "Write the test plan before the code. Include wrong values."],
    2: ["Keep the games in one file. Change a price there, and every page has the new price.",
        '<code>$games["maze"]["price"]</code> reads the ID first, then the fact.',
        'Show "Sold out" when the stock is 0.'],
    3: ["PHP gets the <code>value</code> of the option, not the words on the page.",
        "Build the options with a loop, so a new game is in the list at once.",
        "A <code>&lt;select&gt;</code> has no <code>value</code> of its own. To keep the choice, put <code>selected</code> in the right <code>&lt;option&gt;</code>."],
    4: ["A list does not protect your page. A visitor can send a game that is not in it.",
        "Look up the ID in <code>$games</code>. If it is not there, show an error.",
        "Never take the price from the form. Take it from your own data file.",
        "Work out the total only when there are no errors."],
    5: ["Build one small part, test it, and then build the next part.",
        "Check every value, and use <code>e()</code> when you show it."],
}

ALT = {
    "plan": "The plan of the order page in three boxes. Get: name, game and how many. Check: is there a name, is the game in the shop, is the number right, and are there enough in stock. Show: the errors and the form, or the receipt.",
    "states": "Three states of one page. First visit: the games and an empty form. With errors: the messages, and the form with the text still in it. All right: the receipt and no form.",
    "tests": "A test plan with five rows. Ana, maze, 2 should show a receipt for $44.50. An empty name should show: Type a name. No game should show: Pick a game. The number 0 should show: How many? Race, 9 should show: Only 3 left.",
    "data": "The data file games.php holds three games with the IDs maze, race and jump. Arrows go from it to two pages: the shop page and the order page. Both get the same names and prices.",
    "select": "A list with the words Lava Maze, Robo Race and Star Golf. The visitor picks Robo Race. The code is: option value race, Robo Race. The page shows the words Robo Race, and PHP gets race.",
    "tamper": "The list on the page has only maze and race. A visitor changes the address and sends game=gold. PHP looks for gold in $games, does not find it, and shows: Pick a game.",
    "total": "How to work out the receipt. The price $20.00 comes from games.php. The number 2 comes from the form. 20 times 2 is $40.00. The postage is $4.50, because $40.00 is less than $50.00. The total is $44.50.",
    "book": "A guest book in three steps. 1: a visitor sends Ana and Nice pool. 2: PHP adds the line Ana: Nice pool to the end of book.txt. 3: the page reads the file and shows every line in a list.",
}

GAMES = {"games.php": L("<?php", "$games = [", '  "maze" => [', '    "name" => "Lava Maze",', '    "price" => 20,', '    "stock" => 5],', '  "race" => [', '    "name" => "Robo Race",', '    "price" => 24.50,', '    "stock" => 3],',
                        '  "jump" => [', '    "name" => "Frost Jump",', '    "price" => 15,', '    "stock" => 0],', "];")}
E_ONLY = L("<?php", "function e($text) {", "  return", "    htmlspecialchars($text);", "}")
MONEY = L("function money(float $p) {", "  $t = number_format($p, 2);", '  return "$" . $t;', "}")
POSTAGE = L("function postage(float $t) {", "  if ($t >= 50) {", "    return 0;", "  }", "  return 4.50;", "}")
SHOP = {**GAMES, "tools.php": E_ONLY + MONEY + POSTAGE}

# ---------- The project, part by part ----------
LOAD = L("<?php", 'require "games.php";', 'require "tools.php";')
VALUES = L('$who = $_POST["who"] ?? "";', '$id = $_POST["game"] ?? "";', '$qty = $_POST["qty"] ?? "";')
H1 = L("<h1>Pixel Games Shop</h1>")
TABLE = L("<table>", "<tr><th>Game</th>", "<th>Price</th></tr>", "<?php", "foreach ($games as $k => $g) {", '  $n = $g["name"];', '  $p = money($g["price"]);', '  if ($g["stock"] === 0) {', '    $p = "Sold out";', "  }",
          '  echo "<tr><td>$n</td>";', '  echo "<td>$p</td></tr>";', "}", "?>", "</table>")
OPTIONS = L("<?php", "foreach ($games as $k => $g) {", '  $n = $g["name"];', '  $s = "";', "  if ($k === $id) {", '    $s = "selected";', "  }", '  if ($g["stock"] > 0) {', '    echo "<option $s";', "    echo \" value='$k'>\";", '    echo "$n</option>";', "  }", "}", "?>")
FORM = L('<form method="post">', "<p><label>Name:", '<input name="who"', ' value="<?= e($who) ?>">', "</label></p>", "<p><label>Game:", '<select name="game">', '<option value="">Choose', "</option>", *OPTIONS, "</select></label></p>",
         "<p><label>Number:", '<input name="qty"', ' type="number" min="1"', ' value="<?= e($qty) ?>">', "</label></p>", "<button>Order</button>", "</form>")
CHECKS = L("$who = trim($who);", "$sent = $_POST !== [];", "$errors = [];", "$game = $games[$id] ?? [];", '$max = $game["stock"] ?? 0;', 'if ($who === "") {', '  $errors[] = "Type a name.";', "}", "if (!$game) {", '  $errors[] = "Pick a game.";', "}",
           "if (!ctype_digit($qty)", "  || $qty < 1) {", '  $errors[] = "How many?";', "} elseif ($game", "  && $qty > $max) {", '  $left = "Only $max left.";', "  $errors[] = $left;", "}")
SHOW_ERRORS = L("<?php", "if ($sent) {", "  foreach ($errors as $err) {", '    echo "<p>$err</p>";', "  }", "}", "?>")
TOTAL = L("$ok = $sent && !$errors;", "if ($ok) {", '  $sum = $game["price"];', "  $sum = $sum * $qty;", "  $post = postage($sum);", "  $total = $sum + $post;", "}")
RECEIPT = L("<h2>Receipt</h2>", "<p>Name: <?= e($who) ?></p>", '<p><?= $game["name"] ?>', " x <?= $qty ?>:", "<?= money($sum) ?></p>", "<p>Postage:", "<?= money($post) ?></p>", "<p>Total:", "<?= money($total) ?></p>", '<p><a href="index.php">', "New order</a></p>")
PART2 = L(*LOAD, "?>", *H1, *TABLE)
PART3 = L(*LOAD, *VALUES, "?>", *H1, *TABLE, *FORM)
ERRS = L(*LOAD, *VALUES, *CHECKS, "?>", *H1, *TABLE, *SHOW_ERRORS, *FORM)
DONE = L(*LOAD, *VALUES, *CHECKS, *TOTAL, "?>", *H1, "<?php if ($ok) { ?>", *RECEIPT, "<?php } else { ?>", *TABLE, *SHOW_ERRORS, *FORM, "<?php } ?>")
GOOD = {"who": "Ana", "game": "maze", "qty": "2"}
IS_POST = code_has("<form[^>]*\\bmethod\\s*=\\s*[\"']?(post|POST)\\b", "The form uses POST", "Write <code>method=\"post\"</code> in the <code>form</code> tag.")
FIRST = lacks("Type a name", "The first visit shows no errors", "Show the errors only after the form was sent: <code>if ($sent)</code>")
lessons = []


def learn(title, html, terms=(), **more):
    return s1.learn(title, html, (), **more) | {"terms": [T[t] for t in terms]}


def count(selector, n, label="", fail=""):
    return {"type": "count", "selector": selector, "min": n, "max": n, "label": label or f"{n} x {selector}", "fail": fail}


# ---------- Lesson 1 ----------
STATE = L("<?php", '$who = $_POST["who"] ?? "";', "$sent = $_POST !== [];", 'if (!$sent) {', '  echo "State 1: new visit";', '} elseif ($who === "") {', '  echo "State 2: errors";', "} else {", '  echo "State 3: receipt";', "}", "?>", '<form method="post">', '<p><input name="who"></p>', "<button>Order</button>", "</form>")
SNACK = L('<form method="post">', '<p><input name="snack"></p>', "<button>Order</button>", "</form>")
lessons.append({"id": "plan-the-order-page", "title": "Plan the Order Page",
 "summary": "Decide what the order page gets, checks and shows, and write a test plan before you write the code.",
 "steps": [
  learn("Your final project",
        "<p>In this section you build the order page of Pixel Games Shop. It shows the games, takes an order, finds mistakes and gives a receipt.</p>"
        "<p>You already know almost every part. The new work is to put the parts together. A plan makes this easier. Answer three questions:</p>"
        + ul("What does the page <strong>get</strong> from the visitor?", "What must it <strong>check</strong>?", "What does it <strong>show</strong>?")
        + "<p>You build one part in each lesson. Every lesson starts with the finished part before it.</p>",
        image=img("php-order-plan", ALT["plan"])),
  quiz("Which value should the order page NOT get from the visitor?",
       ["The price of the game", "The name of the visitor", "The game", "How many copies"],
       "The shop knows its own prices. If the visitor could send the price, a game could cost 1 cent."),
  learn("Three ways to look",
        "<p>One file, <code>index.php</code>, does all the work. But the page does not always look the same. Each way it can look is a <strong>page state</strong>.</p><!--term-->",
        ["Page state"], image=img("php-page-states", ALT["states"]),
        code=STATE, visits=[{"post": {"who": ""}, "sent": 'State 2: errors<form method="post">\n<p><input name="who"></p>\n<button>Order</button>\n</form>'}, {"post": {"who": "Ana"}, "sent": 'State 3: receipt<form method="post">\n<p><input name="who"></p>\n<button>Order</button>\n</form>'}],
        after=ul("Try it and press Run. This is the first visit.", "Press Order with an empty box. Then type a name and press Order again.", "<code>$sent</code> is true if the form was sent. You know this line from Section 8.")),
  quiz("A visitor sends the form with an empty name. What should the page show?",
       ["The errors, and the form with the other values", "The receipt, with a blank space for the name", "An empty form, so they can start all over again", "The errors only, with no form to fill in again"],
       "The visitor must see what is wrong, and repair only that box."),
  learn("Write a test plan",
        "<p>How do you know that your page works? You try it. A <strong>test plan</strong> says which values you try, and what the page should show.</p><!--term-->"
        "<p>Write it before the code. Then you think about the mistakes early.</p>"
        "<p>Do not test only right orders. Most bugs hide in the strange ones: an empty box, the number 0, or more copies than the shop has.</p>",
        ["Test plan"], image=img("php-order-tests", ALT["tests"]), remember=REM[1]),
  true_false("A good test plan has only values that are right.", False,
             "Wrong values are the best tests. They show if your checks work."),
  quiz("The shop has 3 copies. Which numbers test this limit best?",
       ["3 and 4", "1 and 2", "50 and 100", "2 and 50"],
       "Test on both sides of the limit. 3 must work, and 4 must show an error."),
  predict("what the page shows on the first visit", L("<?php", "$sent = $_POST !== [];", "if ($sent) {", '  echo "Thanks";', "} else {", '  echo "Please order";', "}"),
          ["Please order", "Thanks", "true", "A warning"],
          "Nothing was sent, so $_POST is an empty array and $sent is false.", sent="Please order"),
  fill("Choose the right state.",
       L("<?php", "$sent = $_POST [[!==]] [];", '$errors = ["How many?"];', "if (![[$sent]]) {", '  echo "First visit";', "} elseif ([[$errors]]) {", '  echo "Errors";', "} [[else]] {", '  echo "Receipt";', "}"), ["===", "$_GET", "foreach"],
       "$_POST is not empty after a send. An array with an item counts as true, so elseif ($errors) asks if there are errors."),
  task("Spot the bug: a receipt for nobody",
       "<p>The page shows <code>Receipt</code> on the first visit, before anybody has ordered. Repair the condition. The page must show <code>Welcome!</code> first.</p>",
       L("<?php", '$who = $_POST["who"] ?? "";', "$sent = $_POST === [];", "if ($sent) {", '  echo "Receipt for $who";', "} else {", '  echo "Welcome!";', "}", "?>", *STATE[11:]),
       L("<?php", '$who = $_POST["who"] ?? "";', "$sent = $_POST !== [];", "if ($sent) {", '  echo "Receipt for $who";', "} else {", '  echo "Welcome!";', "}", "?>", *STATE[11:]),
       "On the first visit $_POST is an empty array. $sent should be true when it is NOT empty.",
       RUNS, shows("Welcome!", "The first visit shows: Welcome!", "Look at the line that sets <code>$sent</code>."), lacks("Receipt", "The first visit shows no receipt", "Look at the line that sets <code>$sent</code>."),
       sends("Sending Ana shows: Receipt for Ana", "Keep the <code>if</code> and the <code>else</code>.", {"who": "Ana"}, shows("Receipt for Ana"), lacks("Welcome", "", ""))),
  task("Your turn: three states",
       "<p>A snack bar takes orders. The form is ready. Show the right words for each state, above the form:</p>"
       + ul("First visit: <code>What can I get you?</code>", "Sent with an empty box: <code>Type a snack.</code>", "Sent with a snack: <code>One soup, please!</code>, with the word that the visitor typed. Make it safe with <code>e()</code>.")
       + "<p>Spaces do not count as a snack.</p>",
       L("<?php", 'require "tools.php";', "", "?>", *SNACK),
       L("<?php", 'require "tools.php";', "$sent = $_POST !== [];", '$s = $_POST["snack"] ?? "";', "$s = trim($s);", "if (!$sent) {", '  echo "What can I get you?";', '} elseif ($s === "") {', '  echo "Type a snack.";', "} else {", "  $s = e($s);", '  echo "One $s, please!";', "}", "?>", *SNACK),
       "Get the value with ?? and trim it. Set $sent. Then use if, elseif and else, one for each state.",
       RUNS, shows("What can I get you?", "The first visit shows: What can I get you?"), lacks("Type a snack", "The first visit shows no error", "Ask first if the form was sent."),
       sends("An empty box shows: Type a snack.", "Compare the value with <code>\"\"</code>.", {"snack": ""}, shows("Type a snack."), lacks("What can I get you", "", "")),
       sends("Three spaces show: Type a snack.", "Use <code>trim</code> before you compare.", {"snack": "   "}, shows("Type a snack.")),
       sends("soup shows: One soup, please!", "Check the words and the comma.", {"snack": "soup"}, shows("One soup, please!"), lacks("Type a snack", "", ""), lacks("What can I get you", "", "")),
       sends("HTML stays text", "Use <code>e()</code> when you show the snack.", {"snack": "<b>pie</b>"}, shows("<b>pie</b>"), none("b")),
       files={"tools.php": E_ONLY}),
 ]})

# ---------- Lesson 2 ----------
LOOP = L("<?php", 'require "games.php";', "foreach ($games as $k => $g) {", '  $n = $g["name"];', '  echo "<p>$k: $n</p>";', "}")
lessons.append({"id": "show-the-games", "title": "Show the Games",
 "summary": "Keep all the games in one data file, find a game by its ID, and build the table of the shop.",
 "steps": [
  learn("One file for all the games",
        "<p>Many pages of a shop need the same games. So put them in a <strong>data file</strong>. It holds only values. It shows nothing.</p><!--term-->"
        "<p>Each game gets a short <strong>ID</strong>, such as <code>maze</code>. The ID is the key of the game in the array.</p><!--term-->",
        ["Data file", "ID"], image=img("php-data-file", ALT["data"]),
        code=L("<?php", 'require "games.php";', 'echo $games["race"]["name"];'), files=GAMES, sent="Robo Race",
        after=ul("Try it and open the tab <code>games.php</code>. Find the three IDs.", "Press Run. Then show the price in place of the name.", "Change <code>race</code> to <code>maze</code> and run it again."),
        cheat=[{"code": '$games["maze"]["price"]', "say": "The price of the game with the ID maze."}]),
  quiz("Why does a game need an ID, when it already has a name?",
       ["The ID is short, and it stays the same if the name changes", "The ID is secret, so visitors cannot find out the game's price", "PHP cannot use a name as a key if the name has spaces in it", "The ID is needed because two visitors may have the same name"],
       "You can write Lava Maze 2 on the page, and the ID maze still finds the game."),
  learn("Find one game",
        "<p>If you know the ID, you do not need a loop. The ID goes in the first brackets, and the fact goes in the second.</p>",
        code=L("<?php", 'require "games.php";', '$id = $_GET["id"] ?? "maze";', "$g = $games[$id];", 'echo $g["name"];'), files=GAMES, address="index.php?id=race", sent="Robo Race",
        after=ul("Try it and press Run.", "Change the ID in the address to <code>jump</code> and press Go.", "What happens with <code>?id=gold</code>? Read the yellow box. You repair this in Lesson 4.")),
  learn("Go through every game",
        "<p>For the whole shop, use <code>foreach</code>. Here <code>$k</code> is the ID (the key), and <code>$g</code> is the record of the game.</p>",
        code=LOOP, files=GAMES, sent="<p>maze: Lava Maze</p><p>race: Robo Race</p><p>jump: Frost Jump</p>",
        after=ul("Try it and press Run.", "Add a game of your own to <code>games.php</code>. The page shows it, and you did not change <code>index.php</code>."),
        cheat=[{"code": "foreach ($games as $k => $g) { }", "say": "Goes through all games. $k is the ID, and $g is the record."}]),
  predict("what the page shows", L("<?php", "$pets = [", '  "cat" => ["age" => 4],', '  "dog" => ["age" => 7],', "];", 'echo $pets["dog"]["age"];'),
          ["7", "4", "dog", "age"], "First PHP finds the record with the key dog. Then it reads the age in it.", sent="7"),
  learn("Sold out",
        "<p>A game with no stock should not show a price. Set the price first. Then change it if the stock is 0.</p>"
        "<p>The function <code>money</code> from Section 7 is ready in <code>tools.php</code>.</p>",
        code=L(*LOAD, "foreach ($games as $k => $g) {", '  $p = money($g["price"]);', '  if ($g["stock"] === 0) {', '    $p = "Sold out";', "  }", '  echo "<p>$k: $p</p>";', "}"), files=SHOP, sent="<p>maze: $20.00</p><p>race: $24.50</p><p>jump: Sold out</p>",
        after=ul("Try it and press Run.", "Set the stock of <code>race</code> to 0 in <code>games.php</code>. Run it again."),
        remember=REM[2]),
  true_false("If you change a price in games.php, you must also change it on every page.", False,
             "Every page that loads games.php gets the new price. That is why the data has its own file."),
  fill("Show the name of every game that is in stock.",
       L("<?php", '[[require]] "games.php";', "foreach ($games as $k => [[$g]]) {", '  if ($g["[[stock]]"] > 0) {', '    echo [[$g["name"]]];', '    echo "<br>";', "  }", "}"), ["$games", "$k", "price"],
       "require loads the data file. In the loop, $g is one record with the keys name, price and stock.") | {"test_files": GAMES},
  task("Spot the bug: no game number 0",
       "<p>The page should show the first game of the shop, <code>Lava Maze</code>, but PHP gives a warning. Press <strong>Run</strong> and read the yellow box. Repair <code>index.php</code>.</p>",
       L("<?php", 'require "games.php";', "$g = $games[0];", '$n = $g["name"] ?? "";', 'echo "Game of the week: $n";'),
       L("<?php", 'require "games.php";', '$g = $games["maze"];', '$n = $g["name"] ?? "";', 'echo "Game of the week: $n";'),
       "This array has names as keys, not numbers. Which ID does Lava Maze have in games.php?",
       RUNS, shows("Game of the week: Lava Maze"), code_has("\\$games\\[", "The name comes from $games", "Read the game from <code>$games</code>. Do not type its name."),
       {"type": "code_lacks", "pattern": "Lava Maze", "label": "The name is not typed in index.php", "fail": "Take the name from <code>$games</code>."}, files=GAMES),
  task("Project, part 1: the table of games",
       "<p>Start your order page. Both files that you need are loaded.</p><ol>"
       "<li>Under the heading, make a table with the headings <code>Game</code> and <code>Price</code>. Use <code>&lt;th&gt;</code>.</li>"
       "<li>Add one row for each game in <code>$games</code>, with its name and its price. Use <code>money()</code>, so that the price looks like <code>$24.50</code>.</li>"
       "<li>If the stock is 0, show <code>Sold out</code> in place of the price.</li></ol>",
       L(*LOAD, "?>", *H1, ""), PART2,
       "Write the table tags and the heading row in HTML. Between them, start PHP and use the loop from this lesson. Each turn sends one tr with two td cells.",
       RUNS, {"type": "count", "selector": "table th", "min": 2, "label": "The table has two headings", "fail": "Write a row with <code><th>Game</th></code> and <code><th>Price</th></code>."},
       from_php("td", "Lava Maze", "PHP writes Lava Maze in a cell", "Use the name from <code>$g[\"name\"]</code> in a <code>td</code>."),
       from_php("td", "$20.00", "Lava Maze costs $20.00", "Use <code>money($g[\"price\"])</code>."), from_php("td", "$24.50", "Robo Race costs $24.50", "Use <code>money($g[\"price\"])</code>."),
       from_php("td", "Sold out", "Frost Jump is sold out", "If the stock is 0, show <code>Sold out</code>."),
       lacks("15.00", "Frost Jump shows no price", "Show <code>Sold out</code> <strong>in place of</strong> the price."),
       {"type": "count", "selector": "td", "min": 6, "max": 6, "label": "Three games give six cells", "fail": "Each game needs one row with two <code>td</code> cells."},
       files=SHOP, project=True),
 ]})

# ---------- Lesson 3 ----------
PICK = L('<form method="post">', '<p><select name="game">', '<option value="maze">', "Lava Maze</option>", '<option value="race">', "Robo Race</option>", "</select></p>", "<button>Order</button>", "</form>")
STICK = L("<?php", 'require "games.php";', '$id = $_POST["game"] ?? "";', "?>", '<form method="post">', '<p><select name="game">', "<?php", "foreach ($games as $k => $g) {", '  $n = $g["name"];', '  $s = "";', "  if ($k === $id) {", '    $s = "selected";', "  }", '  echo "<option $s";', "  echo \" value='$k'>\";", '  echo "$n</option>";', "}", "?>", "</select></p>", "<button>Order</button>", "</form>")
swap = lambda lines, a, b: [b if x == a else x for x in lines]   # noqa: E731
lessons.append({"id": "the-order-form", "title": "The Order Form",
 "summary": "Let visitors pick a game from a list, build the list with PHP, and keep their choice after a mistake.",
 "steps": [
  learn("A list to pick from",
        "<p>If a visitor types the name of a game, there will be spelling mistakes. A list is better. In HTML it is called <strong>select</strong>.</p><!--term-->"
        "<p>Each answer in the list is an <strong>option</strong>.</p><!--term-->"
        "<p>The <code>name</code> is on the <code>select</code> tag. The <code>value</code> is on each option.</p>",
        ["select", "option"], image=img("php-select-value", ALT["select"]),
        code=L(*PICK, "<?php", 'echo $_POST["game"] ?? "";'), visits=[{"post": {"game": "race"}, "sent": "\n".join(PICK) + "\nrace"}],
        after=ul("Try it and press Run. Pick Robo Race and press Order.", "The page shows <code>race</code>. This is the ID, not the words in the list.", "Add an option for Frost Jump."),
        cheat=[{"code": '<select name="game"> </select>', "say": "A list to pick from."}, {"code": '<option value="race">Robo Race</option>', "say": "One answer. PHP gets race."}]),
  quiz('The visitor picks <option value="s">Small</option> in <select name="size">. What is $_POST["size"]?',
       ['"s"', '"Small"', '"size"', '"option"'],
       "PHP gets the value of the option. The word Small is only for the visitor."),
  learn("Let PHP write the list",
        "<p>You have the games in <code>games.php</code>. So do not type the options. A loop can write them.</p>"
        "<p>The text of <code>echo</code> is in double quotes. So use single quotes around the value: <code>value='$k'</code>. HTML accepts both.</p>",
        code=L("<?php", 'require "games.php";', "?>", '<form method="post">', '<p><select name="game">', "<?php", "foreach ($games as $k => $g) {", '  $n = $g["name"];', "  echo \"<option value='$k'>\";", '  echo "$n</option>";', "}", "?>", "</select></p>", "</form>"), files=GAMES,
        sent="<form method=\"post\">\n<p><select name=\"game\">\n<option value='maze'>Lava Maze</option><option value='race'>Robo Race</option><option value='jump'>Frost Jump</option></select></p>\n</form>",
        after=ul("Try it and press Run. Open the list.", "Look at <strong>HTML sent</strong>. Each option has the ID as its value.", "Nobody should order a game that is sold out. Put the two echo lines in <code>if ($g[\"stock\"] &gt; 0) { }</code>")),
  learn("Start with Choose",
        "<p>The browser always picks the first option. So a visitor can order Lava Maze by mistake. Put an option with an <strong>empty value</strong> at the top.</p>"
        "<p>If the visitor does not pick a game, PHP gets an empty text. Your check can find that.</p>",
        code=L('<form method="post">', '<p><select name="game">', '<option value="">Choose', "</option>", '<option value="maze">', "Lava Maze</option>", "</select></p>", "<button>Order</button>", "</form>", "<?php", '$id = $_POST["game"] ?? "-";', 'echo "Game: [$id]";'),
        after=ul("Try it and press Run. Press Order and pick nothing. PHP gets an empty text.", "Now pick Lava Maze and send it.")),
  learn("Keep the choice",
        "<p>After a mistake, the list should still show the same game. The word <strong>selected</strong> in an option marks it as picked.</p><!--term-->"
        "<p>In the loop, compare each ID with the ID that was sent.</p>",
        ["selected"], code=STICK, files=GAMES,
        after=ul("Try it and press Run. Pick Robo Race and press Order. The list still shows Robo Race.", "Look at <strong>HTML sent</strong>. Only one option has the word <code>selected</code>.", "<code>$s</code> is empty for all the other games."),
        cheat=[{"code": "<option selected value=\"race\">", "say": "This option is picked at the start."}]),
  learn("A box for a number",
        "<p>With <code>type=\"number\"</code>, the browser accepts only numbers. A phone shows its number keys. <code>min=\"1\"</code> stops 0 and minus numbers.</p>"
        "<p>This is a help for the visitor, like <code>required</code>. The value that PHP gets is still text, and you still check it in PHP.</p>",
        code=L('<form method="post">', "<p><label>Number:", '<input name="qty"', ' type="number" min="1">', "</label></p>", "<button>Order</button>", "</form>", "<?php", 'var_dump($_POST["qty"] ?? 0);'),
        after=ul("Try it and press Run. Send 3. <code>var_dump</code> shows that PHP gets text.", "Send 0. The browser stops you.", "Send an empty box. The browser lets it through, so PHP must find it."),
        remember=REM[3]),
  true_false('To keep the choice, write value="race" in the select tag.', False,
             "A select has no value of its own in HTML. Put the word selected in the right option."),
  quiz("The shop gets a new game in games.php. What must you change in a list that is made with a loop?",
       ["Nothing", "Add an option", "Change the select tag", "Count the games again"],
       "The loop goes through all the games, so the new one is there at once."),
  predict("which option is picked", L("<?php", '$id = "b";', 'foreach (["a", "b"] as $k) {', '  $s = "";', "  if ($k === $id) {", '    $s = "selected";', "  }", '  echo "[$k $s]";', "}"),
          ["[a ][b selected]", "[a selected][b ]", "[a selected][b selected]", "[a ][b ]"],
          "$s is empty at the start of every turn. It gets the word selected only when the key is b.", sent="[a ][b selected]"),
  fill("Write the options, and keep the choice.",
       L("foreach ($games as $k => $g) {", '  $n = $g["name"];', '  $s = "";', "  if ([[$k]] === $id) {", '    $s = "[[selected]]";', "  }", '  echo "<[[option]] $s";', "  echo \" [[value]]='$k'>\";", '  echo "$n</option>";', "}"), ["$n", "select", "name"],
       "The value holds the ID, so compare the ID and not the name."),
  task("Spot the bug: the list forgets",
       "<p>Pick <code>Robo Race</code> and press Order. The list goes back to Lava Maze, and there is no error message. Find the comparison that is never true.</p>",
       swap(STICK, "  if ($k === $id) {", "  if ($n === $id) {"), STICK,
       "What is in $id after the send: the name of the game or its ID? Compare it with the same kind of value.",
       RUNS, sends("Robo Race stays picked", "The form sends the ID. Compare <code>$id</code> with the key <code>$k</code>.", {"game": "race"}, count("option[value=race][selected]", 1), count("option[selected]", 1)),
       sends("Frost Jump stays picked", "The form sends the ID. Compare <code>$id</code> with the key <code>$k</code>.", {"game": "jump"}, count("option[value=jump][selected]", 1), count("option[selected]", 1)), files=GAMES),
  task("Project, part 2: the order form",
       "<p>Your page shows the games. Now add the form under the table.</p><ol>"
       "<li>At the top, get <code>who</code>, <code>game</code> and <code>qty</code> from <code>$_POST</code>. Use <code>??</code>.</li>"
       "<li>Make a form that uses POST and sends to the same page. Give it a button with the word <code>Order</code>.</li>"
       "<li>Add a box called <code>who</code> for the name.</li>"
       "<li>Add a list called <code>game</code>. The first option is <code>Choose</code>, with an empty value. A loop writes the other options, with the ID as the value. Leave out games with no stock.</li>"
       "<li>Add a box called <code>qty</code>, with the label <code>Number</code>.</li>"
       "<li>After Order, keep the name, the game and the number in the form. Use <code>e()</code> for the two boxes.</li></ol>",
       PART2, PART3,
       "Do one box at a time, and press Run after each one. For the list, use the loop from Keep the choice and add an if for the stock.",
       RUNS, IS_POST, {"type": "has", "selector": "form button", "text": "Order", "label": "The button says Order", "fail": "Write <code><button>Order</button></code> inside the form."},
       has("form select[name=game] option[value='']", "Choose", "The list starts with Choose", "Write <code><option value=\"\">Choose</option></code> above the loop."),
       {"type": "from_php", "selector": "select option[value=maze]", "text": "Lava Maze", "label": "PHP writes the option Lava Maze with the value maze", "fail": "In the loop, use <code>value='$k'</code> and the name of the game."},
       count("select option", 3, "The list has Choose and the two games in stock", "Leave out a game if its stock is 0."),
       sends("The name keeps its text, with quote marks too", "Use <code>value=\"<?= e($who) ?>\"</code> in the box.", {"who": 'Al "Ace"', "game": "maze", "qty": "2"}, box_holds("who", 'Al "Ace"')),
       sends("The number stays in its box", "Use <code>value=\"<?= e($qty) ?>\"</code> in the box.", {"who": "Ana", "game": "maze", "qty": "2"}, box_holds("qty", "2")),
       sends("Robo Race stays picked", "Put <code>selected</code> in the option if <code>$k === $id</code>.", {"who": "Ana", "game": "race", "qty": "2"}, count("option[value=race][selected]", 1), count("option[value=maze][selected]", 0), {**RUNS}),
       files=SHOP, project=True),
 ]})

# ---------- Lesson 4 ----------
LOOKUP = L("<?php", 'require "games.php";', '$id = $_GET["game"] ?? "";', "$game = $games[$id] ?? [];", "if ($game) {", '  echo $game["name"];', "} else {", '  echo "Pick a game.";', "}")
STOCK = L("<?php", 'require "games.php";', '$qty = $_GET["qty"] ?? "";', '$g = $games["race"];', '$max = $g["stock"];', "if (!ctype_digit($qty)", "  || $qty < 1) {", '  echo "How many?";', "} elseif ($qty > $max) {", '  echo "Only $max left.";', "} else {", '  echo "Fine!";', "}")
SUMS = L("<?php", 'require "tools.php";', "$price = 20;", '$qty = $_GET["qty"] ?? "2";', "$sum = $price * $qty;", "$post = postage($sum);", "$total = $sum + $post;", "echo money($sum);", 'echo " + ";', "echo money($post);", 'echo " = ";', "echo money($total);")
CHEAP = L("<?php", *LOAD[1:], '$id = $_GET["game"] ?? "";', '$p = $_GET["price"] ?? "20";', "echo money($p);")
lessons.append({"id": "check-the-order", "title": "Check the Order and Show a Receipt",
 "summary": "Find wrong and changed orders, work out the total safely, and show a receipt.",
 "steps": [
  learn("The list is not a lock",
        "<p>Your list has only games that you sell. So the visitor can send only those, right? No. Anyone can change what the browser sends. This is called <strong>tampering</strong>.</p><!--term-->"
        "<p>So look up the ID in <code>$games</code>. If it is not there, <code>?? []</code> gives an empty array, and an empty array counts as false.</p>",
        ["Tampering"], image=img("php-tampering", ALT["tamper"]),
        code=LOOKUP, files=GAMES, address="index.php?game=gold", sent="Pick a game.",
        after=ul("Try it and press Run. The shop has no game with the ID <code>gold</code>.", "Change <code>gold</code> to <code>race</code> in the address and press Go.", "This example uses GET, so that you can change the address. POST values can be changed too, with other tools."),
        cheat=[{"code": "$game = $games[$id] ?? [];", "say": "The record of the game, or an empty array if there is no such game."}]),
  true_false("A select list makes sure that PHP gets only the values in the list.", False,
             "A visitor can change the page or send values without it. PHP must look up every ID."),
  learn("Your price, not theirs",
        "<p>Some pages send the price along with the order. That is a big mistake. A visitor can change 20 to 1.</p>"
        "<p>The form sends only the <strong>ID</strong> and the <strong>number</strong>. The price comes from <code>games.php</code>.</p>",
        code=L("<?php", *LOAD[1:], '$id = $_GET["game"] ?? "";', "$game = $games[$id] ?? [];", '$p = $game["price"] ?? 0;', "echo money($p);"), files=SHOP, address="index.php?game=maze&price=1", sent="$20.00",
        after=ul("Try it and press Run. The visitor sent <code>price=1</code>, but the page does not read it.")),
  quiz("Which values does the order form need to send?",
       ["The name, the ID of the game and the number", "The ID of the game and its price", "The total and the postage", "The whole array of games"],
       "The shop works out everything else from its own data."),
  learn("Are there enough?",
        "<p>The shop has 3 copies of Robo Race. An order for 4 must show an error. First check that the number is a number. Then compare it with the stock.</p>",
        code=STOCK, files=GAMES, address="index.php?qty=4", sent="Only 3 left.",
        after=ul("Try it and press Run.", "Test 3, 0, -1, 1.5 and an empty value in the address.", "Only one message can be right here, so this check uses <code>elseif</code>.")),
  learn("Work out the total",
        "<p>The total has two parts: price times number, and the postage. The function <code>postage</code> from Section 7 gives 0 if the sum is $50 or more.</p>",
        image=img("php-order-total", ALT["total"]), code=SUMS, files={"tools.php": SHOP["tools.php"]}, sent="$40.00 + $4.50 = $44.50",
        after=ul("Try it and press Run.", "Add <code>?qty=3</code> to the address and press Go. The postage is free.", "Try <code>?qty=two</code>. The page stops with an error. So do the sums only after the checks."),
        remember=REM[4]),
  predict("what the page shows", L("<?php", "$errors = [];", "$sent = true;", "$ok = $sent && !$errors;", "if ($ok) {", '  echo "Receipt";', "} else {", '  echo "Form";', "}"),
          ["Receipt", "Form", "true", "Nothing"], "An empty array counts as false, so !$errors is true. The form was sent, so both sides are true.", sent="Receipt"),
  quiz("What does the page do if there are three mistakes in the order?",
       ["It shows three messages, and no total", "It shows the first message only", "It shows the total and three messages", "It stops with a fatal error"],
       "Each check adds its own message to $errors. The total is worked out only when $errors is empty."),
  fill("Look up the game, and check the stock.",
       L("<?php", 'require "games.php";', '$id = $_GET["game"] ?? "";', "$g = $games[$id] [[??]] [];", '$max = $g["[[stock]]"] ?? 0;', "if (![[$g]]) {", '  echo "Pick a game.";', "} elseif (2 [[>]] $max) {", '  echo "Only $max left.";', "}"), ["<", "&&", "price"],
       "?? [] gives an empty array for an ID that is not there. An empty array counts as false, so !$g finds it.") | {"test_files": GAMES},
  task("Spot the bug: a game for one dollar",
       "<p>Somebody found a way to buy Lava Maze for $1. Press <strong>Run</strong> and look at the address. Repair the page, so that the price comes from <code>games.php</code>.</p>",
       CHEAP, swap(CHEAP, '$p = $_GET["price"] ?? "20";', '$p = $games[$id]["price"];'),
       "The ID is in $id. Read the price from $games with this ID.",
       RUNS, {"type": "with", "get": {"game": "maze", "price": "1"}, "checks": [shows("$20.00"), lacks("$1.00", "", "")], "label": "price=1 in the address does not change the price", "fail": "Do not read <code>price</code> from <code>$_GET</code>."},
       {"type": "with", "get": {"game": "race"}, "checks": [shows("$24.50")], "label": "Robo Race costs $24.50", "fail": "Use <code>$games[$id][\"price\"]</code>. It works for every game."},
       {"type": "with", "get": {"game": "maze"}, "checks": [shows("$20.00")], "label": "Lava Maze costs $20.00", "fail": "Use <code>$games[$id][\"price\"]</code>."},
       files=SHOP, address="index.php?game=maze&price=1"),
  task("Project, part 3: find the mistakes",
       "<p>The form works, but it accepts everything. Add the checks at the top of the page, and collect the messages in <code>$errors</code>.</p><ol>"
       "<li>Trim the name. If it is empty, add <code>Type a name.</code></li>"
       "<li>Look up the game in <code>$games</code>. If it is not there, add <code>Pick a game.</code></li>"
       "<li>If the number is not a whole number of 1 or more, add <code>How many?</code></li>"
       "<li>If the shop does not have enough copies, add <code>Only 3 left.</code>, with the right number.</li>"
       "<li>After Order, show the messages between the table and the form. The first visit shows none.</li></ol>"
       "<p>Test your page with your test plan from Lesson 1.</p>",
       PART3, ERRS,
       "Use $game = $games[$id] ?? []; and $max = $game[\"stock\"] ?? 0; Then write three if blocks. The stock check is an elseif after How many. Show the errors in a loop inside if ($sent).",
       RUNS, FIRST, lacks("Pick a game", "The first visit does not say: Pick a game.", "Put the loop in <code>if ($sent)</code>."),
       sends("A name made of spaces shows: Type a name.", "Use <code>trim</code>, and then compare with <code>\"\"</code>.", {**GOOD, "who": "   "}, shows("Type a name."), lacks("Pick a game", "", "")),
       sends("No game shows: Pick a game.", "Use <code>$games[$id] ?? []</code> and <code>if (!$game)</code>.", {**GOOD, "game": ""}, shows("Pick a game."), lacks("Type a name", "", ""), {**RUNS}),
       sends("A made-up game shows: Pick a game.", "Look for the ID in <code>$games</code>. Do not only ask if it is empty.", {**GOOD, "game": "gold"}, shows("Pick a game."), {**RUNS}),
       *[sends(f"The number {q or 'left empty'} shows: How many?", "Use <code>ctype_digit</code>, and check that the number is 1 or more.", {**GOOD, "qty": q}, has("p", "How many?", "", "")) for q in ("", "0", "-1", "1.5")],
       sends("4 copies of Robo Race shows: Only 3 left.", "Compare the number with the stock of the game.", {**GOOD, "game": "race", "qty": "4"}, shows("Only 3 left.")),
       sends("6 copies of Lava Maze shows: Only 5 left.", "Take the number from the stock. Do not type it.", {**GOOD, "qty": "6"}, shows("Only 5 left.")),
       sends("An empty form shows three messages", "Use a separate <code>if</code> for each value.", {"who": "", "game": "", "qty": ""}, shows("Type a name."), shows("Pick a game."), has("p", "How many?", "", "")),
       sends("3 copies of Robo Race give no message", "3 is not more than 3, so use <code>&gt;</code> and not <code>&gt;=</code>.", {**GOOD, "game": "race", "qty": "3"}, lacks("left.", "", ""), lacks("Type a name", "", ""), lacks("Pick a game", "", ""), {**RUNS}),
       files=SHOP, project=True),
  task("Project, part 4: the receipt",
       "<p>The last part. If the form was sent and there are no errors, show a receipt <strong>in place of</strong> the table and the form.</p><ol>"
       "<li>Under the checks, make <code>$ok</code>. It is true if the form was sent and there are no errors.</li>"
       "<li>If <code>$ok</code> is true, work out the sum, the postage and the total. Take the price from <code>$game</code>. Use <code>postage()</code>.</li>"
       "<li>Show the receipt. Use <code>money()</code> for the prices and <code>e()</code> for the name.</li>"
       "<li>Add a link with the words <code>New order</code>. It goes to <code>index.php</code>.</li></ol>"
       "<p>The receipt for 2 copies of Lava Maze for Ana:</p>"
       + ul("An <code>h2</code> with <code>Receipt</code>", "<code>Name: Ana</code>", "<code>Lava Maze x 2: $40.00</code>", "<code>Postage: $4.50</code>", "<code>Total: $44.50</code>"),
       ERRS, DONE,
       "Write <?php if ($ok) { ?> under the h1, then the receipt, then <?php } else { ?> above the table. The last line of the page is <?php } ?>",
       RUNS, {"type": "has", "selector": "form select[name=game]", "label": "The first visit shows the form", "fail": "Show the table and the form in the <code>else</code> part."}, FIRST,
       lacks("Receipt", "The first visit shows no receipt", "Use <code>$ok = $sent && !$errors;</code>"),
       sends("2 copies of Lava Maze give the right receipt", "Check the five parts of the receipt, and their words.", GOOD, has("h2", "Receipt", "", ""), shows("Name: Ana"), shows("Lava Maze x 2: $40.00"), shows("Postage: $4.50"), shows("Total: $44.50"), {**RUNS}),
       sends("From $50, the postage is free", "Use <code>postage($sum)</code>.", {**GOOD, "game": "race", "qty": "3"}, shows("Robo Race x 3: $73.50"), shows("Postage: $0.00"), shows("Total: $73.50")),
       sends("At $49, the postage is $4.50", "Use <code>postage($sum)</code>.", {**GOOD, "game": "race"}, shows("Postage: $4.50"), shows("Total: $53.50")),
       sends("The receipt takes the place of the form", "Put the table, the errors and the form in the <code>else</code> part.", GOOD, none("form"), none("table")),
       sends("The receipt has a link New order", "Write <code><a href=\"index.php\">New order</a></code>.", GOOD, has("a[href='index.php']", "New order", "", "")),
       sends("HTML in the name stays text", "Use <code>e($who)</code>.", {**GOOD, "who": "<b>Ana</b>"}, shows("<b>Ana</b>"), none("b")),
       sends("A wrong order still shows the form, and no receipt", "Use <code>$ok = $sent && !$errors;</code>", {**GOOD, "qty": "9"}, shows("Only 5 left."), none("h2"), {"type": "has", "selector": "form", "label": "", "fail": ""}, {**RUNS}),
       files=SHOP, project=True),
 ]})

# ---------- Lesson 5 ----------
BOOK_FORM = L("<h1>Hotel guest book</h1>", '<form method="post">', "<p><label>Name:", '<input name="who">', "</label></p>", "<p><label>Message:", '<textarea name="msg">', "</textarea></label></p>", "<button>Sign</button>", "</form>")
BOOK_TOP = L("<?php", 'require "tools.php";', '$file = "book.txt";', '$who = $_POST["who"] ?? "";', '$msg = $_POST["msg"] ?? "";', "$who = trim($who);", "$msg = trim($msg);", "$msg = str_replace(", '  "\\r\\n", " ", $msg', ");")
BOOK_NOTE = L("<p>Only you can see", "this guest book.</p>")
SAVE = L("<?php", '$file = "log.txt";', "file_put_contents(", '  $file, "Ana was here\\n",', "  FILE_APPEND", ");", "$rows = file($file);", "echo count($rows);", 'echo " visits";', "?>", '<p><a href="index.php">', "Visit again</a></p>")
SENT_LOG = '1 visits<p><a href="index.php">\nVisit again</a></p>'
lessons.append({"id": "final-quiz-and-certificate", "title": "Final Quiz and Certificate",
 "summary": "Check what you learned in the whole course, print your certificate, and try the hotel guest book.",
 "certificate": True, "certificate_text": "and built an order page with PHP: a list of games, a form, checks and a receipt.",
 "steps": [
  learn("Final review",
        "<p>You planned an order page and built it in four parts. Well done!</p><ol><li>Answer ten questions about the whole course.</li><li>Fill in the gaps in two pieces of code.</li><li>If you like, try the extra challenge: a guest book for a hotel.</li><li>Print your certificate.</li></ol>",
        remember=REM[5]),
  quiz("Where does PHP code run?",
       ["On the server, before the page is sent", "In the browser of the visitor", "In the address bar", "In the HTML file on the phone"],
       "The server runs the code and sends the finished HTML. In this course, a copy of PHP in your browser plays the server."),
  predict("what the page shows", L("<?php", "$n = 3;", 'echo "$n games";', "echo '$n games';"),
          ["3 games$n games", "3 games3 games", "$n games$n games", "An error"],
          "Double quotes put in the value of the variable. Single quotes show the text just as it is.", sent="3 games$n games"),
  quiz("Which line shows 24.5 as 24.50?",
       ["echo number_format(24.5, 2);", "echo round(24.5, 2);", "echo 24.5 . 2;", "echo intdiv(24.5, 2);"],
       "number_format always shows the decimal places that you ask for. round gives 24.5, and PHP shows no extra zero."),
  predict("what the page shows", L("<?php", "$age = 12;", "if ($age > 12) {", '  echo "A";', "} elseif ($age >= 10) {", '  echo "B";', "} else {", '  echo "C";', "}"),
          ["B", "A", "C", "BC"], "12 is not more than 12, so PHP asks the next question. 12 is 10 or more.", sent="B"),
  predict("what the page shows", L("<?php", "$t = 0;", "foreach ([5, 2, 4] as $x) {", "  $t += $x;", "}", "echo $t;"),
          ["11", "4", "524", "3"], "The loop adds each number to the total: 5, then 7, then 11.", sent="11"),
  quiz('$pet = ["name" => "Rex", "age" => 4]; How do you read the age?',
       ['$pet["age"]', "$pet[1]", "$pet->age", '$age["pet"]'],
       "This array has names as keys, so use the key age in quote marks."),
  predict("what the page shows", L("<?php", "function twice(int $n) {", "  return $n * 2;", "}", "echo twice(twice(3));"),
          ["12", "6", "9", "33"], "The inner call gives 6. The outer call gets this 6 and gives 12.", sent="12"),
  quiz("What is the safe way to show a name from a form?",
       ["echo htmlspecialchars($name);", "echo $name;", "echo trim($name);", "echo strtoupper($name);"],
       "htmlspecialchars turns the signs of HTML into text. Your short function e() does the same."),
  true_false("If a form has a list and required boxes, PHP does not need to check the values.", False,
             "A visitor can send any value without your form. The check in PHP always runs."),
  quiz("A page shows: Undefined array key \"game\". What is the most likely reason?",
       ["The form was not sent yet, and the code does not use ??", "The code uses double quotes where only single quotes work", "The visitor chose a game that costs more than they can pay", "The page has no HTML form, so PHP cannot make any arrays"],
       'On the first visit, $_POST is empty. Give a second value: $_POST["game"] ?? ""'),
  fill("Add up the prices of all the games in stock.",
       L("<?php", 'require "games.php";', "$t = 0;", "foreach ($games [[as]] $k => $g) {", '  if ($g["stock"] [[>]] 0) {', '    $t [[+=]] $g["price"];', "  }", "}", "echo [[number_format]]($t, 2);"), ["in", "<", "round"],
       "The loop goes through every record. += adds the price to the total, and number_format shows two decimal places.") | {"test_files": GAMES},
  fill("Check a name from a POST form, and show it safely.",
       L("<?php", '$n = [[$_POST]]["n"] ?? "";', "$n = [[trim]]($n);", 'if ($n [[===]] "") {', '  echo "Type a name.";', "} else {", "  echo [[htmlspecialchars]]($n);", "}"), ["$_GET", "count", "!=="],
       "Get the value, trim it, check it, and make it safe when you show it."),
  learn("PHP on your own computer",
        "<p>You can use PHP outside this course too. This step is extra, and you need a computer.</p>"
        "<p>PHP has a small <strong>local server</strong> inside.</p><!--term-->"
        "<ol><li>Install PHP. The website <code>php.net</code> shows how.</li><li>Put your .php files in one folder.</li><li>Open a terminal window in this folder. Type <code>php -S localhost:8000</code> and press Enter.</li><li>Open <code>http://localhost:8000</code> in your browser.</li><li>To stop the server, press Ctrl and C in the terminal window.</li></ol>"
        "<p>Your order page works there with no changes. This server is only for practice. Never use it for a real website.</p>",
        ["Local server"]),
  learn("Before the challenge: save a line",
        "<p>Until now, your pages forgot everything after each visit. A file can remember.</p>"
        "<p><strong>file_put_contents</strong> saves text in a file. If there is no file yet, PHP makes it.</p><!--term-->"
        "<p>On its own it writes over the old text. With <strong>FILE_APPEND</strong> it adds the new text at the end.</p><!--term-->"
        "<p><strong>file</strong> reads the file back. You get an array with one item for each line.</p><!--term-->",
        ["file_put_contents", "FILE_APPEND", "file"], image=img("php-guest-book", ALT["book"]),
        code=SAVE, sent=SENT_LOG,
        after=ul("Try it and press Run. Then click <code>Visit again</code> a few times. The number grows.", "<code>\\n</code> ends the line, so the next visit starts on a new one.", "Press Run again. Run starts with no saved files, so the number is 1 again.", "The file is only in the memory of your browser. Nobody else can see it."),
        cheat=[{"code": "file_put_contents($file, $t, FILE_APPEND);", "say": "Adds the text $t to the end of the file."}, {"code": "file($file)", "say": "An array with the lines of the file."}]),
  task("Challenge (optional): hotel guest book",
       "<p>This task is extra. You can go on without it and still get your certificate.</p>"
       "<p>Guests of a hotel leave a message. The form is ready, and the values are trimmed for you. A line break in the message becomes a space.</p><ol>"
       "<li>If the name <strong>and</strong> the message are not empty, add one line to <code>book.txt</code>, such as <code>Ana: Nice pool</code>. End it with <code>\\n</code>.</li>"
       "<li>If there is a file, read it. <code>file_exists($file)</code> asks if it is there.</li>"
       "<li>Under the form, show every message in a list, one <code>li</code> for each line. Make it safe with <code>e()</code>.</li></ol>"
       "<p>Press Run and sign the book a few times. Run starts an empty book, and Sign keeps the messages.</p>",
       L(*BOOK_TOP, "", "?>", *BOOK_FORM, *BOOK_NOTE),
       L(*BOOK_TOP, 'if ($who !== ""', '  && $msg !== "") {', "  file_put_contents(", '    $file, "$who: $msg\\n",', "    FILE_APPEND", "  );", "}", "$rows = [];", "if (file_exists($file)) {", "  $rows = file($file);", "}", "?>", *BOOK_FORM, "<ul>", "<?php", "foreach ($rows as $row) {", "  $row = e(trim($row));", '  echo "<li>$row</li>";', "}", "?>", "</ul>", *BOOK_NOTE),
       "Start with $rows = []; so that the loop works on the first visit too. Save the new line before you read the file.",
       RUNS, count("li", 0, "The first visit shows no messages", "Start with an empty array: <code>$rows = [];</code>"), shows("Only you can see this guest book.", "The page still says: Only you can see this guest book.", "Leave the last lines of the page as they are."),
       sends("One message shows in the list: Ana: Nice pool", "Save the line, read the file, and show each line in a <code>li</code>.", {"who": "Ana", "msg": "Nice pool"}, has("li", "Ana: Nice pool", "", ""), count("li", 1), {**RUNS}),
       sends("The second message does not delete the first", "Use <code>FILE_APPEND</code>, and end each line with <code>\\n</code>.", {"who": "Kai", "msg": "Good soup"}, has("li", "Ana: Nice pool", "", ""), has("li", "Kai: Good soup", "", ""), count("li", 2)) | {"first": [{"who": "Ana", "msg": "Nice pool"}]},
       sends("An empty name or message is not saved", "Check both values with <code>&amp;&amp;</code>.", {"who": "Kai", "msg": ""}, count("li", 0)) | {"first": [{"who": "  ", "msg": "Hello"}]},
       sends("A message with two lines is one item", "Keep the lines with <code>str_replace</code>.", {"who": "Mia", "msg": "Thank you\nand goodbye"}, count("li", 1)),
       sends("HTML in a message stays text", "Use <code>e()</code> when you show the line.", {"who": "Ana", "msg": "<b>Wow</b>"}, shows("<b>Wow</b>"), none("li b")),
       files={"tools.php": E_ONLY}, optional=True),
  learn("What next?",
        "<p>Well done! You finished PHP Basic. You can now write pages that build themselves, check what a visitor sends, and answer.</p><ul>"
        "<li>Go on to <a href=\"../sql-course/index.html\">SQL Basic</a> to work with databases. Then take <a href=\"../php-course-2/index.html\">PHP and SQL</a> and join the two. Real shops keep their games and orders in a database.</li>"
        "<li>Try <a href=\"../js-course/index.html\">JavaScript Basic</a>. JavaScript changes a page in the browser, after PHP has sent it.</li>"
        "<li>Make your pages look good with <a href=\"../css-course/index.html\">CSS Basic</a>.</li>"
        "<li>Use the <a href=\"section-9-notes.html\">Section 9 notes</a> for more practice.</li></ul>"
        "<p>Keep practising: put your own games in <code>games.php</code>, or change the shop into a pizza bar.</p>"
        "<p>Press <strong>Finish lesson</strong> to print your certificate.</p>"),
 ]})
LETTERS = "CADBBACDADCBDABCCDBADBCA"
set_letters(lessons, LETTERS[:sum(1 for l in lessons for s in l["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    s1.save("section-9.json", lessons)
