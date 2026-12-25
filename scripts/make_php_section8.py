"""Builds content/php-course/section-8.json (PHP Basic, Section 8 Forms). Run: python3 scripts/make_php_section8.py
Helpers, rules for the text and the meaning of each key: see scripts/make_php_section1.py. More checks: sections 2, 4 and 5.
The preview of these lessons is a pretend browser (js/html-course.js, js/php-run.js part 4). "address" is where it starts, such as
"index.php?game=Maze". "visits" is for the test only: what a page must answer, [{"file", "get" or "post", "sent"}].
A "submit" check fills in the learner's own form and sends it (sends() below).
Test every task, example and prediction in real PHP: python3 scripts/test_php_course.py 8 (after python3 generate.py)."""
import make_php_section1 as s1
from make_php_section1 import L, PC, RUNS, fill, from_php, img, long_lines, predict, quiz, set_letters, shows, task, true_false, ul, uses   # noqa: F401
from make_php_section2 import code_has
from make_php_section5 import lacks

# Key word cards, as approved by Mark (25 Dec 2026)
T = {
    "Form": {"word": "Form", "say": "A part of a page that visitors fill in and send.", "eg": "<form> </form>", "mark": ["<form>", "</form>"]},
    "input": {"word": "<input>", "say": "A box to type in.", "eg": '<input name="game">', "mark": "<input"},
    "name": {"word": "name", "say": "The key that PHP uses to find the value.", "eg": 'name="game"', "mark": '"game"'},
    "Submit button": {"word": "Submit button", "say": "Sends the form.", "eg": "<button>Send</button>", "mark": ["<button>", "</button>"]},
    "action": {"word": "action", "say": "The page that gets the values.", "eg": 'action="search.php"', "mark": '"search.php"'},
    "$_GET": {"word": "$_GET", "say": "An array with the values from the form.", "eg": '$_GET["game"]', "mark": "$_GET"},
    "Query string": {"word": "Query string", "say": "The values after the question mark in an address.", "eg": "?game=Maze", "mark": "game=Maze"},
    "??": {"word": "??", "say": "Gives a second value if the first one is missing.", "eg": '$_GET["game"] ?? ""', "mark": "??"},
    "isset": {"word": "isset", "say": "Asks if a value is there.", "eg": 'isset($_GET["game"])', "mark": "isset"},
    "method": {"word": "method", "say": "Says how the form sends its values.", "eg": 'method="post"', "mark": '"post"'},
    "$_POST": {"word": "$_POST", "say": "An array with the values from a POST form.", "eg": '$_POST["name"]', "mark": "$_POST"},
    "textarea": {"word": "<textarea>", "say": "A big box for longer text.", "eg": '<textarea name="msg">', "mark": "<textarea"},
    "Validate": {"word": "Validate", "say": "Check that a value is correct before you use it.", "eg": 'if ($name === "")', "mark": '$name === ""'},
    "is_numeric": {"word": "is_numeric", "say": "Asks if a value is a number.", "eg": 'is_numeric("2.5")', "mark": "is_numeric"},
    "ctype_digit": {"word": "ctype_digit", "say": "Asks if a text has only the digits 0 to 9.", "eg": 'ctype_digit("3")', "mark": "ctype_digit"},
    "filter_var": {"word": "filter_var", "say": "Checks a value, such as an email address.", "eg": "filter_var($mail, ...)", "mark": "filter_var"},
    "htmlspecialchars": {"word": "htmlspecialchars", "say": "Changes HTML signs, so the browser shows them as text.", "eg": "htmlspecialchars($msg)", "mark": "htmlspecialchars"},
    "Entity": {"word": "Entity", "say": "A code that shows a sign.", "eg": "&lt; shows <", "mark": "&lt;"},
    "XSS": {"word": "Cross-site scripting (XSS)", "say": "An attack that puts code into a page through its input.", "eg": "<script> in a message", "mark": "<script>"},
    "value": {"word": "value", "say": "The text that is in the box at the start.", "eg": 'value="Ana"', "mark": '"Ana"'},
    "Sticky form": {"word": "Sticky form", "say": "A form that keeps what the visitor typed.", "eg": 'value="<?= e($name) ?>"', "mark": "<?= e($name) ?>"},
}

REM = {
    1: ["Every box needs a <code>name</code>. Without it, PHP does not get the value.",
        "The key in <code>$_GET</code> must match the <code>name</code> exactly. Capital letters matter.",
        "With no <code>action</code>, the form sends its values to the same page."],
    2: ["On the first visit, nothing has been sent, so <code>$_GET</code> is empty.",
        "Use <code>??</code> to stop the warning about a missing key.",
        "An empty box is still sent. <code>isset</code> is true, and the value is <code>\"\"</code>.",
        "Anyone can change the values in the address bar."],
    3: ["Use GET for a search. Use POST to send a message or an order.",
        "A form with <code>method=\"post\"</code> fills <code>$_POST</code>, not <code>$_GET</code>.",
        "POST values are not in the address bar, but they are not secret. Real sites also need https.",
        "If you reload the page after a POST, the browser can send the form again."],
    4: ["A value from a form is always text, even <code>\"3\"</code>.",
        "Use <code>trim</code> first, so a name made of spaces counts as empty.",
        "<code>ctype_digit</code> accepts <code>\"0\"</code>, so also check that the number is 1 or more.",
        "<code>required</code> helps the visitor, but it can be skipped. Always check in PHP too."],
    5: ["Never show a visitor's text without <code>htmlspecialchars</code>.",
        "Use it when you show the value, not when you store it.",
        "Use it only once. Two times shows <code>&amp;amp;</code> on the page.",
        "A short function <code>e()</code> saves typing."],
    6: ["Always put quote marks around <code>value</code>, and use <code>e()</code> inside.",
        "A <code>&lt;textarea&gt;</code> has no <code>value</code>. Put the text between its tags.",
        "Show the errors and the form together, so the visitor can fix them.",
        "Show the form again only if there are errors. If not, show a thank-you message."],
    7: ["Get the values, check them, and then show the answer.",
        "Trust nothing that comes from a form."],
}

ALT = {
    "journey": "Three steps. 1: a visitor types Maze in a box called game and presses Search. 2: the browser sends game=Maze to search.php. 3: PHP reads $_GET with the key game, gets Maze, and sends back a page that says: You want Maze.",
    "parts": "The code of a form with its parts named. The form tag has the action search.php: where the values go. The input tag has the name game: the key for PHP. The button tag sends the form.",
    "query": "The address search.php?game=Maze&qty=2 in three parts. search.php is the page. After the question mark come two pairs, with an and sign between them: game=Maze and qty=2. PHP puts them in $_GET: the key game holds Maze, and the key qty holds 2.",
    "missing": "Three visits to the same page. With index.php, nothing was sent: isset is false. With ?game= the box was empty: isset is true, and the value is an empty text. With ?game=Maze, isset is true and the value is Maze.",
    "methods": "GET and POST side by side. GET puts the values in the address, fills $_GET, and is good for a search. POST sends the values inside the request, fills $_POST, and is good for a message or an order.",
    "ladder": "A value goes through checks from top to bottom. First trim the spaces. Is it empty? Then show: Type a number. Is it not only digits? Then show the same message. Is it less than 1? Then show: Order 1 or more. If it passes every check, use it.",
    "which": "Which check do you need? For any text, trim and compare with an empty text. For a number such as 2.5, use is_numeric. For a whole number such as 3, use ctype_digit. For an email address, use filter_var.",
    "danger": "A visitor types h1, Ha ha, end of h1 as a name. Without htmlspecialchars, the browser reads the tags, and the page shows Ha ha as a giant heading. With htmlspecialchars, the page shows the tags as plain text.",
    "entities": "Four signs and their entities. The less-than sign becomes &lt; and the greater-than sign becomes &gt; The and sign becomes &amp; and the double quote mark becomes &quot;",
    "sticky": "A form with a mistake, sent two times. In the first form the page comes back empty, and the visitor must type everything again. In the sticky form the name Ana is still in the box, and only the email needs a change.",
    "branch": "The form was sent. Are there errors? If yes, the page shows the errors and the form, with the text still in it. If no, the page shows a thank-you message and no form.",
    "contact": "The plan of the contact form. Step 1: get the name, the email and the message. Step 2: check them and collect the errors. Step 3: with errors, show the errors and the form again. With no errors, show the email preview.",
}

E_FILE = L("<?php", "function e($text) {", "  return", "    htmlspecialchars($text);", "}")
TOOL = {"tools.php": E_FILE}
lessons = []


def learn(title, html, terms=(), **more):
    return s1.learn(title, html, (), **more) | {"terms": [T[t] for t in terms]}


def sends(label, fail, values, *checks, start=None):
    """Fills in the learner's own form with these values, sends it, and checks the page that comes back."""
    return {"type": "submit", "fill": values, "checks": list(checks), "label": label, "fail": fail} | ({"open": start} if start else {})


def visit(label, fail, get, *checks):
    """Opens the page with these values in its address."""
    return {"type": "with", "get": get, "checks": list(checks), "label": label, "fail": fail}


def none(selector):
    return {"type": "count", "selector": selector, "min": 0, "max": 0, "label": f"No {selector}", "fail": ""}


def box_holds(name, text):
    return {"type": "attr", "selector": f"input[name={name}]", "name": "value", "value": text, "label": f"{name} keeps {text}", "fail": ""}


def in_file(name):
    return {"file": name}


FORM1 = L('<form action="search.php">', '<p><input name="game"></p>', "<button>Search</button>", "</form>")
WANT = L("<?php", '$game = $_GET["game"];', 'echo "<p>You want $game</p>";')

# ---------- Lesson 1 ----------
lessons.append({"id": "how-a-form-sends-data", "title": "How a Form Sends Data",
 "summary": "Make a form with a box and a button, and let PHP read what the visitor typed.",
 "steps": [
  learn("A form asks a question",
        "<p>Until now, you typed every value in your code. A <strong>form</strong> lets the visitor type them.</p><!--term-->"
        "<p>A box to type in is an <strong>input</strong> tag. It has no closing tag.</p><!--term-->"
        "<p>The <strong>submit button</strong> sends the form.</p><!--term-->",
        ["Form", "input", "Submit button"],
        code=L("<form>", '<p><input name="game"></p>', "<button>Search</button>", "</form>"),
        after=ul("Try it and press Run. The preview is now a small pretend browser with an address bar.", "Type <code>Maze</code> in the box and press Search. Look at the address bar: what is new?", "The browser sent your word. But no PHP reads it yet, so the page looks the same.", "Nothing that you type in a form in this course leaves your device."),
        cheat=[{"code": '<input name="game">', "say": "A box to type in."}, {"code": "<button>Send</button>", "say": "Sends the form."}]),
  quiz("Where do the boxes and the button of a form go?",
       ["Between <form> and </form>", "Between <?php and ?>", "In the address bar", "In a file called form.txt"],
       "The browser sends the boxes that are inside the form element. A form is HTML, so it needs no PHP."),
  learn("From the box to PHP",
        "<p>Each box has a <strong>name</strong>. The visitor does not see it. PHP uses it to find the value.</p><!--term-->"
        "<p>The <strong>action</strong> says which page gets the values.</p><!--term-->"
        "<p>On that page, the values are in an array called <strong>$_GET</strong>. The name of the box is the key.</p><!--term-->",
        ["name", "action", "$_GET"], image=img("php-form-journey", ALT["journey"]),
        code=FORM1, files={"search.php": WANT}, visits=[{"file": "search.php", "get": {"game": "Maze"}, "sent": "<p>You want Maze</p>"}],
        after=ul("Try it and press Run. The form is in <code>index.php</code>, and the answer comes from <code>search.php</code>.", "Type a game and press Search. A new page opens.", "Press the back arrow and search for another game."),
        cheat=[{"code": '$_GET["game"]', "say": "The value of the box with the name game."}]),
  learn("The parts of a form",
        "<p>Look at the code again. Three words must fit together: the <code>action</code>, the file name, and the <code>name</code> with its key.</p>",
        image=img("php-form-parts", ALT["parts"])),
  quiz('A box is <input name="city">. How does PHP read its value?',
       ['$_GET["city"]', "$_GET[city]", "$city", '$_GET["input"]'],
       "The name of the box is the key. It is text, so it needs quote marks."),
  learn("Labels, and more than one box",
        "<p>A visitor must know what to type. Put the box and its words in a <code>&lt;label&gt;</code>. A click on the words then goes to the box, and screen readers read the words out.</p>"
        "<p>With two boxes, use two names. PHP gets both values.</p>",
        code=L('<form action="order.php">', "<p><label>Name:", '<input name="who">', "</label></p>", "<p><label>Game:", '<input name="game">', "</label></p>", "<button>Order</button>", "</form>"),
        files={"order.php": L("<?php", '$who = $_GET["who"];', '$game = $_GET["game"];', 'echo "$game for $who";')}, visits=[{"file": "order.php", "get": {"who": "Ana", "game": "Maze"}, "sent": "Maze for Ana"}],
        after=ul("Try it and press Run. Fill in both boxes and press Order.", "Add a third box with the name <code>qty</code>. Then show its value in <code>order.php</code>.")),
  learn("When the names do not match",
        "<p>PHP finds a value only if the key and the <code>name</code> are the same. Here, the box is called <code>game</code>, but PHP looks for <code>Game</code>.</p>",
        code=FORM1, files={"search.php": L("<?php", 'echo $_GET["Game"];')}, visits=[{"file": "search.php", "get": {"game": "Maze"}, "error": ["Warning"]}],
        after=ul("Try it, press Run and send the form. Read the yellow box.", "Repair the key in <code>search.php</code>. Press the back arrow and send the form again.", "Now delete <code>name=\"game\"</code> from the box. What does PHP get?"),
        remember=REM[1]),
  true_false("The visitor sees the name of a box on the page.", False,
             "The name is only for your code. The visitor reads the label."),
  quiz("A form has no action. Which page gets the values?",
       ["The page with the form", "The home page of the browser", "No page: the form does not work", "A page called action.php"],
       "Without an action, the form sends its values to the same page. You will use this in the next lesson."),
  fill("Make a form that sends a colour to paint.php.",
       L('<form [[action]]="paint.php">', '<input [[name]]="colour">', "<[[button]]>Paint</button>", "</form>"), ["input", "method", "key"],
       "action is the page that gets the values. name is the key for PHP. The button sends the form."),
  task("Spot the bug: the lost name",
       "<p>The page <code>hello.php</code> should say hello to the visitor, but it gets nothing. Press <strong>Run</strong>, type a name and press Send. Read the yellow box and repair the form.</p>",
       L('<form action="hello.php">', "<p><label>Your name:", "<input>", "</label></p>", "<button>Send</button>", "</form>"),
       L('<form action="hello.php">', "<p><label>Your name:", '<input name="who">', "</label></p>", "<button>Send</button>", "</form>"),
       "Open hello.php. Which key does it read? The box needs a name with the same word.",
       code_has("<input[^>]*\\bname\\s*=", "The box has a name", "Write a <code>name</code> in the <code>input</code> tag."),
       sends("Sending the name Kai shows: Hello, Kai!", "The name of the box must be the key in <code>hello.php</code>.", {"who": "Kai"}, shows("Hello, Kai!")),
       code_has("\\$_GET\\[\\s*[\"']who[\"']\\s*\\]", "hello.php is not changed", "Leave the key <code>who</code> in <code>hello.php</code>. Change the form.", file="hello.php"), RUNS,
       files={"hello.php": L("<?php", '$who = $_GET["who"];', 'echo "Hello, $who!";')}),
  task("Your turn: vote for a game",
       "<p>Pixel Games wants to know what people like.</p><ol>"
       "<li>In <code>index.php</code>, make a form that sends its values to <code>vote.php</code>.</li>"
       "<li>Add two boxes with the names <code>who</code> and <code>game</code>. Give each one a label.</li>"
       "<li>Add a button with the word <code>Vote</code>.</li>"
       "<li>In <code>vote.php</code>, show a sentence such as <code>Kai likes Star Golf</code>.</li></ol>",
       L("<h1>Best game?</h1>", ""),
       L("<h1>Best game?</h1>", '<form action="vote.php">', "<p><label>Name:", '<input name="who">', "</label></p>", "<p><label>Game:", '<input name="game">', "</label></p>", "<button>Vote</button>", "</form>"),
       "Copy the order form from this lesson and change the action. In vote.php, store the two values first. Then use them in one echo line.",
       code_has("<form[^>]*\\baction\\s*=\\s*[\"']?vote\\.php", "The form sends to vote.php", "Write <code>action=\"vote.php\"</code> in the <code>form</code> tag."),
       {"type": "count", "selector": "label", "min": 2, "label": "There are two labels", "fail": "Put each box and its words in a <code><label></code>."},
       {"type": "has", "selector": "form button", "text": "Vote", "label": "The button says Vote", "fail": "Write <code><button>Vote</button></code> inside the form."},
       sends("Kai and Star Golf shows: Kai likes Star Golf", "Check the names <code>who</code> and <code>game</code>, and the sentence in <code>vote.php</code>.", {"who": "Kai", "game": "Star Golf"}, shows("Kai likes Star Golf"), {**RUNS}),
       sends("It works for another vote", "Show the values from the form. Do not type them in your code.", {"who": "Mia", "game": "Chess"}, shows("Mia likes Chess")), RUNS,
       files={"vote.php": L("<?php", "")}, solution_files={"vote.php": L("<?php", '$who = $_GET["who"];', '$game = $_GET["game"];', 'echo "$who likes $game";')}),
 ]})

# ---------- Lesson 2 ----------
LOOK = L("<?php", '$game = $_GET["game"] ?? "";', 'if ($game === "") {', '  echo "Type a game.";', "} else {", '  echo "We look for $game";', "}")
lessons.append({"id": "get-and-the-address-bar", "title": "GET and the Address Bar",
 "summary": "See how values travel in the address of a page, and stop the warning on the first visit.",
 "steps": [
  learn("Values in the address",
        "<p>A form puts its values in the address of the next page. This part is called the <strong>query string</strong>. It starts with a question mark.</p><!--term-->"
        "<p>Each value has its name in front: <code>game=Maze</code>. Between two values there is an <code>&amp;</code> sign.</p>",
        ["Query string"], image=img("php-query-string", ALT["query"]),
        code=L("<?php", '$game = $_GET["game"];', '$qty = $_GET["qty"];', 'echo "$qty x $game";'), address="index.php?game=Maze&qty=2", sent="2 x Maze",
        after=ul("Try it and press Run. The values are already in the address bar.", "Change <code>Maze</code> to <code>Race</code> in the address bar and press Go. You need no form.", "Type a name with a space in it. The page still gets the full name.")),
  predict("what the page shows", L("<?php", 'echo $_GET["b"];', 'echo $_GET["a"];'),
          ["52", "25", "7", "ba"],
          "The code shows b first, and b is 5. Then it shows a, and a is 2.", address="index.php?a=2&b=5", sent="52"),
  learn("The first visit",
        "<p>Most pages hold the form <strong>and</strong> the answer. But on the first visit nobody has sent anything. The key is missing, so PHP gives a warning.</p>"
        "<p>Two question marks repair this. <code>??</code> gives a second value if the first one is missing.</p><!--term-->",
        ["??"],
        code=L("<?php", '$game = $_GET["game"] ?? "";', 'echo "Game: [$game]";'), sent="Game: []",
        after=ul("Try it and press Run. There is no warning, and <code>$game</code> is an empty text.", "Add <code>?game=Golf</code> to the address and press Go.", "Now delete <code>?? \"\"</code> and the space before it. Take the query string out of the address and run the page again. Read the yellow box."),
        cheat=[{"code": '$_GET["game"] ?? ""', "say": "The value, or an empty text if it was not sent."}]),
  learn("A page that answers itself",
        "<p>To show a part of the page only after the form was sent, ask with <strong>isset</strong>. It gives true if the value is there.</p><!--term-->",
        ["isset"],
        code=L("<form>", '<p><input name="game"></p>', "<button>Search</button>", "</form>", "<?php", 'if (isset($_GET["game"])) {', '  $game = $_GET["game"];', '  echo "<p>Look: $game</p>";', "}"),
        visits=[{"get": {"game": "Maze"}, "sent": '<form>\n<p><input name="game"></p>\n<button>Search</button>\n</form>\n<p>Look: Maze</p>'}],
        after=ul("Try it and press Run. The page shows only the form.", "Search for a game. The same page now shows the form and the answer.", "The form has no <code>action</code>, so it sends to its own page."),
        cheat=[{"code": 'if (isset($_GET["game"])) { }', "say": "Runs the block only if game was sent."}]),
  learn("Missing or empty?",
        "<p>These are two different things. On the first visit the value is <strong>missing</strong>. If the visitor sends an empty box, the value is there, but it is <strong>empty</strong>.</p>"
        "<p>With <code>?? \"\"</code> both become an empty text, so one question is enough: <code>$game === \"\"</code></p>",
        image=img("php-missing-or-empty", ALT["missing"]),
        code=LOOK, address="index.php?game=", sent="Type a game.",
        after=ul("Try it and press Run. The address has the name, but no value.", "Type <code>Maze</code> after the equals sign and press Go.", "Delete everything after <code>index.php</code> and press Go. The page still works."),
        remember=REM[2]),
  learn("Links can send values too",
        "<p>You can write a query string in a link. Shops use this for their menus: one page, and each link sends another value.</p>",
        code=L('<a href="?c=new">New</a>', '<a href="?c=sale">Sale</a>', "<?php", '$c = $_GET["c"] ?? "all";', 'echo "<h1>Games: $c</h1>";'), sent='<a href="?c=new">New</a>\n<a href="?c=sale">Sale</a>\n<h1>Games: all</h1>',
        visits=[{"get": {"c": "new"}, "sent": '<a href="?c=new">New</a>\n<a href="?c=sale">Sale</a>\n<h1>Games: new</h1>'}],
        after=ul("Try it, press Run and click the links. Look at the address each time.", "Add a link for <code>kids</code>.")),
  predict("what the page shows. Look at the address", L("<?php", '$n = $_GET["n"] ?? "Sam";', 'echo "Hi [$n]";'),
          ["Hi []", "Hi [Sam]", "Hi [n]", "A warning"],
          "The value n was sent, but it is empty. ?? helps only if the value is missing.", address="index.php?n=", sent="Hi []"),
  predict("what the page shows. Look at the address", L("<?php", '$n = $_GET["n"] ?? "Sam";', 'echo "Hi [$n]";'),
          ["Hi [Sam]", "Hi []", "Hi [n]", "A warning"],
          "There is no n in the address, so PHP uses the second value.", address="index.php", sent="Hi [Sam]"),
  true_false("A visitor can change a price that you put in the address, such as ?price=20.", True,
             "Anyone can type in the address bar. Never trust a price from the address: look it up in your own code."),
  fill("Get the city, with an empty text for the first visit. Then ask if it was sent.",
       L("<?php", '$city = [[$_GET]]["city"] [[??]] "";', 'if ([[isset]]($_GET["city"])) {', '  echo "City: $city";', "}"), ["&&", "$GET", "is"],
       "$_GET has an underscore and capital letters. ?? gives the second value. isset asks if the value is there.") | {"address": "index.php"},
  task("Spot the bug: a warning for every new visitor",
       "<p>The search works, but the first visit shows a warning. Press <strong>Run</strong> to see it. Change one line, so that the page starts with <code>Type a game.</code></p>",
       L("<form>", '<p><input name="game"></p>', "<button>Search</button>", "</form>", "<?php", '$game = $_GET["game"];', *LOOK[2:]),
       L("<form>", '<p><input name="game"></p>', "<button>Search</button>", "</form>", *LOOK),
       "On the first visit the key game is missing. Give PHP a second value: an empty text.",
       RUNS, shows("Type a game."),
       sends("Searching for Maze still works", "Keep the form and the <code>if</code> as they are.", {"game": "Maze"}, shows("We look for Maze"), lacks("Type a game", "", ""))),
  task("Your turn: search the shop",
       "<p>Visitors want to know if the shop has a game. The array is ready.</p><ol>"
       "<li>Make a form with a box called <code>game</code> and a button. The form sends to the same page.</li>"
       "<li>Before the first search, the page shows only the form.</li>"
       "<li>After a search, look in <code>$games</code>. If the game is there, show <code>Yes, we have Maze</code>, with the name of the game.</li>"
       "<li>If not, show <code>Sorry, no Chess</code>.</li></ol>",
       L("<?php", "$games = [", '  "Maze", "Race", "Golf"', "];", "?>", ""),
       L("<?php", "$games = [", '  "Maze", "Race", "Golf"', "];", "?>", "<form>", '<p><input name="game"></p>', "<button>Search</button>", "</form>", "<?php", 'if (isset($_GET["game"])) {', '  $g = $_GET["game"];', "  if (in_array($g, $games)) {", '    echo "Yes, we have $g";', "  } else {", '    echo "Sorry, no $g";', "  }", "}"),
       "First the form, then PHP. Use isset for the first visit. Inside that block, use in_array($g, $games) with if and else.",
       RUNS, {"type": "has", "selector": "form", "label": "The page has a form", "fail": "Write a <code>form</code> element with a box and a button."},
       lacks("Sorry", "The first visit shows only the form", "Put the answer in a block with <code>if (isset($_GET[\"game\"])) {</code>"),
       sends("Searching for Maze shows: Yes, we have Maze", "Use <code>in_array</code> to look in <code>$games</code>.", {"game": "Maze"}, shows("Yes, we have Maze"), {**RUNS}),
       sends("Searching for Golf shows: Yes, we have Golf", "Show the name that the visitor typed.", {"game": "Golf"}, shows("Yes, we have Golf")),
       sends("Searching for Chess shows: Sorry, no Chess", "Use <code>else</code> for a game that is not in the array.", {"game": "Chess"}, shows("Sorry, no Chess"), lacks("Yes", "", ""))),
 ]})

# ---------- Lesson 3 ----------
HI_POST = L('<form method="post">', '<p><input name="name"></p>', "<button>Send</button>", "</form>", "<?php", 'if (isset($_POST["name"])) {', '  $name = $_POST["name"];', '  echo "<p>Hi, $name!</p>";', "}")
lessons.append({"id": "post", "title": "POST",
 "summary": "Send messages and orders with POST, use a big text box, and choose between GET and POST.",
 "steps": [
  learn("Send without the address bar",
        "<p>A message does not belong in the address. For this, the form gets a <strong>method</strong>.</p><!--term-->"
        "<p>With <code>method=\"post\"</code>, the browser sends the values inside the request. PHP puts them in another array: <strong>$_POST</strong>.</p><!--term-->",
        ["method", "$_POST"], image=img("php-get-or-post", ALT["methods"]),
        code=HI_POST, visits=[{"post": {"name": "Ana"}, "sent": '<form method="post">\n<p><input name="name"></p>\n<button>Send</button>\n</form>\n<p>Hi, Ana!</p>'}],
        after=ul("Try it, press Run and send a name. The address does not change.", "Look under the page. The pretend browser shows what was sent with POST. A real browser does not show this line.", "Delete <code>method=\"post\"</code> and send a name again. Read the yellow box."),
        cheat=[{"code": '<form method="post">', "say": "Sends the values inside the request."}, {"code": '$_POST["name"]', "say": "The value of the box name, from a POST form."}]),
  quiz('A form has method="post" and a box with the name city. Where is the value?',
       ['$_POST["city"]', '$_GET["city"]', '$_POST["post"]', '$POST["city"]'],
       "A POST form fills $_POST. The name of the box is the key, as before."),
  learn("A big box for a message",
        "<p>An <code>input</code> has only one line. For a message, use a <strong>textarea</strong>. The visitor can press Enter in it.</p><!--term-->"
        "<p>It needs a closing tag, and it has a <code>name</code> like every other box.</p>",
        ["textarea"],
        code=L('<form method="post">', "<p><label>Message:", '<textarea name="msg">', "</textarea></label></p>", "<button>Send</button>", "</form>", "<?php", '$msg = $_POST["msg"] ?? "";', '$n = strlen($msg);', 'echo "<p>Letters: $n</p>";'),
        visits=[{"post": {"msg": "Hello"}, "sent": '<form method="post">\n<p><label>Message:\n<textarea name="msg">\n</textarea></label></p>\n<button>Send</button>\n</form>\n<p>Letters: 5</p>'}],
        after=ul("Try it, press Run and send a short message.", "<code>strlen</code> counts spaces too. An Enter counts as two."),
        cheat=[{"code": '<textarea name="msg"></textarea>', "say": "A box with more than one line."}]),
  learn("GET or POST?",
        "<p>Ask yourself: does the form only <strong>look something up</strong>, or does it <strong>do something</strong>?</p>"
        "<ul><li><strong>GET</strong> looks something up. You can save the address of a search, or send it to a friend.</li>"
        "<li><strong>POST</strong> does something, such as an order. You do not want a saved link that orders the game again.</li></ul>"),
  quiz("Which form should use GET?",
       ["A search for games under $20", "An order for two games", "A message to the shop", "A new password"],
       "A search only looks something up, and people like to save or share its address."),
  quiz("Which form should use POST?",
       ["A form that orders a game", "A search box", "A menu that shows new games", "A box to choose page 2 of a list"],
       "An order does something. It should not happen again when somebody opens a saved link."),
  learn("Not in the address, but not secret",
        "<p>POST values are not in the address bar, so nobody reads them over your shoulder. But they are sent as plain text. Only <strong>https</strong> locks them on the way.</p>"
        "<p>A box with <code>type=\"password\"</code> shows dots on the screen. It does not lock the value.</p>",
        code=L('<form method="post">', '<p><input type="password"', ' name="pin"></p>', "<button>Send</button>", "</form>"),
        after=ul("Try it and press Run. Send a made-up word, never a real password.", "The box shows dots. Now read the line under the page.", "Press the reload arrow. The browser sends the form again."),
        remember=REM[3]),
  true_false("After an order with POST, a reload can send the order again.", True,
             "The browser repeats the last request. A real browser asks you first, and real shops check for double orders."),
  true_false('A box with type="password" makes the value safe to send without https.', False,
             "It only hides the letters on your screen. The value is still sent as plain text."),
  fill("Finish the message form.",
       L('<form [[method]]="post">', '<[[textarea]] name="msg">', "</textarea>", "<button>Send</button>", "</form>", "<?php", 'echo [[$_POST]]["msg"] ?? "";'), ["$_GET", "action", "input"],
       "method says how the values are sent. A textarea has a closing tag. A POST form fills $_POST."),
  task("Spot the bug: the empty hello",
       "<p>The form sends a name, but the page never says hello. There is no error message. Press <strong>Run</strong>, send a name and read the tip. Change only the PHP code: the form must keep POST.</p>",
       L(*HI_POST[:5], '$name = $_GET["name"] ?? "";', 'if ($name !== "") {', '  echo "<p>Hi, $name!</p>";', "}"),
       L(*HI_POST[:5], '$name = $_POST["name"] ?? "";', 'if ($name !== "") {', '  echo "<p>Hi, $name!</p>";', "}"),
       "The form uses POST. Which array holds the values?",
       code_has("<form[^>]*\\bmethod\\s*=\\s*[\"']?(post|POST)\\b", "The form uses POST", "Keep <code>method=\"post\"</code> in the <code>form</code> tag."),
       sends("Sending Kai shows: Hi, Kai!", "Read the name from the array for POST forms.", {"name": "Kai"}, shows("Hi, Kai!")), lacks("Hi,", "The first visit shows no hello", "Keep the <code>if</code>."), RUNS),
  task("Your turn: review a game",
       "<p>Players can write a review of Lava Maze.</p><ol>"
       "<li>Make a form that uses <strong>POST</strong> and sends to the same page.</li>"
       "<li>Add an <code>input</code> with the name <code>who</code>, a <code>textarea</code> with the name <code>text</code>, and a button.</li>"
       "<li>After the form was sent, show who wrote it and how many letters the review has, such as <code>Kai: 9 letters</code>. Use <code>strlen</code>.</li>"
       "<li>Before that, show only the form.</li></ol>",
       L("<h1>Lava Maze</h1>", ""),
       L("<h1>Lava Maze</h1>", '<form method="post">', "<p><label>Name:", '<input name="who">', "</label></p>", "<p><label>Review:", '<textarea name="text">', "</textarea></label></p>", "<button>Send</button>", "</form>", "<?php", 'if (isset($_POST["who"])) {', '  $who = $_POST["who"];', '  $text = $_POST["text"];', '  $n = strlen($text);', '  echo "$who: $n letters";', "}"),
       'Start with the message form from this lesson and add an input. In PHP, use if (isset($_POST["who"])) { and store the number of letters in a variable.',
       RUNS, code_has("<form[^>]*\\bmethod\\s*=\\s*[\"']?(post|POST)\\b", "The form uses POST", "Write <code>method=\"post\"</code> in the <code>form</code> tag."),
       {"type": "has", "selector": "form textarea[name=text]", "label": "There is a textarea with the name text", "fail": "Write <code><textarea name=\"text\"></textarea></code> inside the form."},
       lacks("letters", "The first visit shows only the form", "Put the answer in a block with <code>isset</code>."),
       sends("Kai and Great fun shows: Kai: 9 letters", "Count the letters of the review with <code>strlen</code>.", {"who": "Kai", "text": "Great fun"}, shows("Kai: 9 letters"), {**RUNS}),
       sends("It works for another review", "Use the values from <code>$_POST</code>.", {"who": "Mia", "text": "Hard!"}, shows("Mia: 5 letters"))),
 ]})

# ---------- Lesson 4 ----------
NAME = L("<?php", '$name = $_GET["name"] ?? "";', "$name = trim($name);", 'if ($name === "") {', '  echo "Type a name.";', "} else {", '  echo "Hi, $name!";', "}")
QTY = L("<?php", '$qty = $_GET["qty"] ?? "";', "if (!ctype_digit($qty)) {", '  echo "Type a number.";', "} elseif ($qty < 1) {", '  echo "Order 1 or more.";', "} else {", '  echo "Total: " . $qty * 20;', "}")
MAIL = L("<?php", '$mail = $_GET["mail"] ?? "";', "$ok = filter_var(", "  $mail,", "  FILTER_VALIDATE_EMAIL", ");", "if ($ok) {", '  echo "Thank you!";', "} else {", '  echo "Check the email.";', "}")
ERRS = L("<?php", '$name = $_GET["name"] ?? "";', '$qty = $_GET["qty"] ?? "";', "$errors = [];", 'if (trim($name) === "") {', '  $errors[] = "Type a name.";', "}", "if (!ctype_digit($qty)) {", '  $errors[] = "How many?";', "}", "foreach ($errors as $err) {", '  echo "<p>$err</p>";', "}")
lessons.append({"id": "check-the-input", "title": "Check the Input",
 "summary": "Find empty boxes, words in place of numbers and wrong email addresses before they break your page.",
 "steps": [
  learn("Visitors type anything",
        "<p>People leave boxes empty, type <code>two</code> in place of 2, or make a mistake in their email. So <strong>validate</strong> each value before you use it.</p><!--term-->"
        "<p>Start with <code>trim</code>. It takes away the spaces at both ends. Then ask if the text is empty.</p>",
        ["Validate"],
        code=NAME, address="index.php?name=Ana", sent="Hi, Ana!",
        after=ul("Try it and press Run. In this lesson you test with the address bar. It is faster than a form.", "Delete <code>Ana</code> from the address and press Go.", "Type a few spaces after the equals sign and press Go. Thanks to <code>trim</code>, they count as empty.")),
  learn("Is it a number?",
        "<p>A form sends only text. If the visitor types 3, PHP gets the text <code>\"3\"</code>. It can do maths with it, but the text <code>\"three\"</code> stops the page.</p>"
        "<p><strong>is_numeric</strong> asks if a value is a number. It accepts prices such as 2.5 too.</p><!--term-->",
        ["is_numeric"],
        code=L("<?php", '$p = $_GET["price"] ?? "";', "if (is_numeric($p)) {", "  echo $p / 2;", "} else {", '  echo "Type a number.";', "}"), address="index.php?price=2.5", sent="1.25",
        after=ul("Try it and press Run.", "Test the page with <code>10</code>, <code>three</code> and <code>-4</code>. It accepts -4, because that is a number too.")),
  quiz('The visitor types 3 in a box called qty. What does $_GET["qty"] === 3 give?',
       ["false", "true", "3", "An error"],
       'The value is the text "3", and === also compares the type. Text and a number are not the same type.'),
  learn("A whole number, please",
        "<p>Nobody can order 2.5 games. <strong>ctype_digit</strong> asks if a text has only the digits 0 to 9. A minus sign, a dot or an empty text gives false.</p><!--term-->"
        "<p>It accepts <code>\"0\"</code>, so ask one more question: is the number 1 or more?</p>",
        ["ctype_digit"], image=img("php-check-ladder", ALT["ladder"]),
        code=QTY, address="index.php?qty=3", sent="Total: 60",
        after=ul("Try it and press Run.", "Test the page with <code>0</code>, <code>-5</code>, <code>2.5</code>, <code>two</code> and nothing.")),
  learn("Is it an email address?",
        "<p>An email address has many rules. PHP knows them. Give <strong>filter_var</strong> the text and the name of the check: <code>FILTER_VALIDATE_EMAIL</code></p><!--term-->"
        "<p>It gives back the address if it is right, and false if it is not. The check looks only at the form of the address. It does not know if the mailbox is real.</p>",
        ["filter_var"], image=img("php-which-check", ALT["which"]),
        code=MAIL, address="index.php?mail=ana@example.com", sent="Thank you!",
        after=ul("Try it and press Run.", "Test the page with <code>ana</code>, <code>ana@</code> and <code>ana@example</code>."),
        cheat=[{"code": "filter_var($mail, FILTER_VALIDATE_EMAIL)", "say": "The address if it is right, or false."}]),
  learn("Collect all the errors",
        "<p>A form with three mistakes should show three messages, not one at a time. Start with an empty array. Each check adds its own message. At the end, a loop shows them all.</p>",
        code=ERRS, address="index.php?name=&qty=two", sent="<p>Type a name.</p><p>How many?</p>",
        after=ul("Try it and press Run. There are two mistakes, so there are two messages.", "Repair the values in the address one by one.", "Why do we not use <code>elseif</code>? With it, only the first message shows.")),
  learn("The browser can help",
        "<p>Write <code>required</code> in a box, and the browser does not send the form while the box is empty.</p>"
        "<p>But a visitor can go around the form and type in the address bar. So <code>required</code> is only a help. The real check is in PHP.</p>",
        code=L("<form>", '<p><input name="n" required>', "</p>", "<button>Send</button>", "</form>", "<?php", '$n = $_GET["n"] ?? "-";', 'if (trim($n) === "") {', '  echo "Type a name.";', "}"),
        after=ul("Try it, press Run and send the empty form. The browser stops you.", "Now add <code>?n=</code> to the address and press Go. You went around <code>required</code>, but PHP still finds the empty name."),
        remember=REM[4]),
  predict("what the page shows. Look at the address", L("<?php", '$n = $_GET["n"] ?? "";', "if (ctype_digit($n)) {", '  echo "yes";', "} else {", '  echo "no";', "}"),
          ["no", "yes", "4.5", "An error"],
          "4.5 has a dot in it, and ctype_digit accepts only digits.", address="index.php?n=4.5", sent="no"),
  predict("what the page shows. Look at the address", L("<?php", '$n = $_GET["n"] ?? "";', "if (is_numeric($n)) {", '  echo "yes";', "} else {", '  echo "no";', "}"),
          ["yes", "no", "4.5", "An error"],
          "is_numeric accepts numbers with a decimal part.", address="index.php?n=4.5", sent="yes"),
  true_false("If a box is required, you do not need to check it in PHP.", False,
             "A visitor can send values without your form. Only the check in PHP always runs."),
  fill("Take away the spaces, and check that the age has only digits.",
       L("<?php", '$age = $_GET["age"] ?? "";', "$age = [[trim]]($age);", "if (![[ctype_digit]]($age)) {", '  echo "Type [[a number]].";', "}"), ["is_string", "count", "filter_var"],
       "trim removes the spaces at both ends. ctype_digit asks if there are only digits."),
  task("Spot the bug: the visitor with no name",
       "<p>The page finds an empty name, but it accepts a name that is made of spaces. Add <code>trim</code>, so that three spaces also show <code>Type a name.</code></p>",
       L("<form>", '<p><input name="name"></p>', "<button>Send</button>", "</form>", "<?php", '$name = $_GET["name"] ?? "";', 'if ($name === "") {', *NAME[4:]),
       L("<form>", '<p><input name="name"></p>', "<button>Send</button>", "</form>", *NAME),
       "Put a new line above the if: the trimmed name goes back into $name.",
       sends("Three spaces show: Type a name.", "Write <code>$name = trim($name);</code> above the <code>if</code>.", {"name": "   "}, shows("Type a name.")),
       sends("An empty box shows: Type a name.", "Keep the <code>if</code>.", {"name": ""}, shows("Type a name.")),
       sends("Kai shows: Hi, Kai!", "Keep the <code>else</code> part.", {"name": "Kai"}, shows("Hi, Kai!"), lacks("Type a name", "", "")), RUNS),
  task("Your turn: order 1 to 10",
       "<p>A customer can order 1 to 10 copies of Robo Race. One copy costs $20. The form is ready.</p><ol>"
       "<li>Get <code>qty</code>, with an empty text for the first visit.</li>"
       "<li>If it is not a whole number, show <code>Type a number.</code></li>"
       "<li>If it is less than 1 or more than 10, show <code>Order 1 to 10.</code></li>"
       "<li>If not, show the total, such as <code>Total: 60</code></li></ol>"
       "<p>On the first visit, the page may show <code>Type a number.</code></p>",
       L("<form>", '<p><input name="qty"></p>', "<button>Order</button>", "</form>", "<?php", ""),
       L("<form>", '<p><input name="qty"></p>', "<button>Order</button>", "</form>", "<?php", '$qty = $_GET["qty"] ?? "";', "if (!ctype_digit($qty)) {", '  echo "Type a number.";', "} elseif ($qty < 1", "  || $qty > 10) {", '  echo "Order 1 to 10.";', "} else {", '  echo "Total: " . $qty * 20;', "}"),
       "Use if, elseif and else. The first question is !ctype_digit($qty). The second one joins two comparisons with ||.",
       RUNS, sends("3 shows: Total: 60", "Multiply <code>$qty</code> by 20.", {"qty": "3"}, shows("Total: 60")),
       sends("two and 2.5 show: Type a number.", "Use <code>ctype_digit</code> for the first question.", {"qty": "two"}, shows("Type a number."), lacks("Total", "", ""), {**RUNS}),
       sends("2.5 is not a whole number", "<code>is_numeric</code> accepts 2.5. Use <code>ctype_digit</code>.", {"qty": "2.5"}, shows("Type a number.")),
       sends("0 shows: Order 1 to 10.", "Check that <code>$qty</code> is not less than 1.", {"qty": "0"}, shows("Order 1 to 10."), lacks("Total", "", "")),
       sends("11 shows: Order 1 to 10.", "Check that <code>$qty</code> is not more than 10.", {"qty": "11"}, shows("Order 1 to 10."), lacks("Total", "", "")),
       sends("10 is allowed", "The customer can order exactly 10.", {"qty": "10"}, shows("Total: 200")),
       sends("1 is allowed", "The customer can order exactly 1.", {"qty": "1"}, shows("Total: 20"))),
 ]})

# ---------- Lesson 5 ----------
RAW = L("<?php", '$name = $_GET["name"] ?? "";', 'echo "<p>Hi, $name!</p>";')
lessons.append({"id": "show-input-safely", "title": "Show Input Safely",
 "summary": "See what happens when a visitor types HTML, and make every value safe before you show it.",
 "steps": [
  learn("A visitor types HTML",
        "<p>Your page puts the visitor's text into its HTML. But what if this text has tags in it? The browser cannot know who wrote them. It reads them like your own.</p>",
        image=img("php-html-danger", ALT["danger"]),
        code=RAW, address="index.php?name=<h1>Ha ha</h1>", sent="<p>Hi, <h1>Ha ha</h1>!</p>",
        after=ul("Try it and press Run. A visitor made a giant heading on your page.", "Type your own name in the address. With normal text, everything looks fine.")),
  learn("Make it safe",
        "<p><strong>htmlspecialchars</strong> changes the signs that start HTML. The browser then shows them as text.</p><!--term-->"
        "<p>It puts an <strong>entity</strong> in the place of each sign. The browser shows <code>&amp;lt;</code> as a less-than sign, and does not start a tag.</p><!--term-->",
        ["htmlspecialchars", "Entity"], image=img("php-entities", ALT["entities"]),
        code=L("<?php", '$n = $_GET["name"] ?? "";', "$safe = htmlspecialchars($n);", 'echo "<p>Hi, $safe!</p>";'), address="index.php?name=<h1>Ha ha</h1>", sent="<p>Hi, &lt;h1&gt;Ha ha&lt;/h1&gt;!</p>",
        after=ul("Try it and press Run. The visitor's tags are now harmless text.", "Click <strong>HTML sent</strong> and find the entities."),
        cheat=[{"code": "htmlspecialchars($text)", "say": "Makes text safe to show in HTML."}]),
  learn("Why this matters",
        "<p>A giant heading is only a joke. But a visitor can also send a <code>&lt;script&gt;</code>. Then the code runs in the browser of everybody who opens the page. It can change the page or steal data. This attack is called <strong>cross-site scripting</strong>, or XSS.</p><!--term-->"
        "<p>It is one of the most common mistakes on the web. One function call stops it here. (The preview in this course does not run scripts, so you are safe.)</p>",
        ["XSS"]),
  quiz("Which text needs htmlspecialchars before you show it?",
       ["A message from a visitor", "A heading that you typed in your HTML", "The number from count($games)", "The word Total in your code"],
       "You know your own text. You never know what a visitor typed."),
  learn("A short name for a long function",
        "<p>You will need <code>htmlspecialchars</code> all the time. So make a function with a very short name. Many PHP programmers call it <code>e</code>, for escape.</p>"
        "<p>Keep it in <code>tools.php</code>. Then <code>&lt;?= e($name) ?&gt;</code> is all you type.</p>",
        code=L("<?php", 'require "tools.php";', '$name = $_GET["name"] ?? "";', "?>", "<p>Hi, <?= e($name) ?>!</p>"), files=TOOL, address="index.php?name=<b>Ana</b>", sent="<p>Hi, &lt;b&gt;Ana&lt;/b&gt;!</p>",
        after=ul("Try it and press Run. Then look at <code>tools.php</code>. The word <code>return</code> can stand on its own line.", "Delete the <code>e</code> and its brackets, but leave <code>$name</code>. Run it again and read the tip."),
        cheat=[{"code": "<?= e($name) ?>", "say": "Shows a value safely, with your own function e."}]),
  learn("Once is enough",
        "<p>Use the function at the moment when you <strong>show</strong> the value. Keep the real text in your variable. You may need it for an email or a file, where entities look wrong.</p>"
        "<p>If you use it two times, the visitor sees the entities.</p>",
        code=L("<?php", '$shop = "Maze & Co";', "$a = htmlspecialchars($shop);", "echo htmlspecialchars($a);"), sent="Maze &amp;amp; Co",
        after=ul("Try it and press Run. The page shows <code>&amp;amp;</code> in the name.", "Change the last line to <code>echo $a;</code> and run it again."),
        remember=REM[5]),
  learn("Keep the line breaks",
        "<p>HTML does not show an Enter from a text box. The function <code>nl2br</code> adds a <code>&lt;br&gt;</code> tag at the end of each line.</p>"
        "<p>First make the text safe, and then add the tags: <code>nl2br(e($msg))</code>. In the other order, your own <code>&lt;br&gt;</code> tags become text.</p>",
        code=L("<?php", 'require "tools.php";', '$msg = "Hi!\\nI like <Maze>.";', "echo nl2br(e($msg));"), files=TOOL, sent="Hi!<br />\nI like &lt;Maze&gt;.",
        after=ul("Try it and press Run.", "Change the last line to <code>echo e(nl2br($msg));</code> and compare."),
        cheat=[{"code": "nl2br(e($msg))", "say": "Safe text that keeps its line breaks."}]),
  predict("which HTML is sent", L("<?php", '$t = "<i>new</i>";', "echo htmlspecialchars($t);"),
          ["&lt;i&gt;new&lt;/i&gt;", "<i>new</i>", "new", "&lt;new&gt;"],
          "Each < becomes &lt; and each > becomes &gt; The browser shows them as text.", sent="&lt;i&gt;new&lt;/i&gt;"),
  true_false("htmlspecialchars takes the tags out of the text.", False,
             "Nothing is taken out. The tags stay in the text, but the browser shows them and does not follow them."),
  quiz("You store a message and show it later. When do you use htmlspecialchars?",
       ["When you show it", "Before you store it", "Both times", "Only if it has a < in it"],
       "Keep the real text, and make it safe at the moment when you put it into HTML."),
  fill("Make the function e, and show the comment safely.",
       L("<?php", "[[function]] e($t) {", "  [[return]]", "    [[htmlspecialchars]]($t);", "}", '$c = "<b>Wow</b>";', "echo [[e]]($c);"), ["nl2br", "echo", "include"],
       "The function returns the safe text. echo shows what comes back."),
  task("Spot the bug: one value is not safe",
       "<p>The page shows a game and a comment. Somebody typed HTML in both, and one of them changes the page. Press <strong>Run</strong> to see it. Repair one line in <code>index.php</code>.</p>",
       L("<?php", 'require "tools.php";', '$game = $_GET["game"] ?? "";', '$c = $_GET["c"] ?? "";', "?>", "<h2><?= e($game) ?></h2>", "<p><?= $c ?></p>"),
       L("<?php", 'require "tools.php";', '$game = $_GET["game"] ?? "";', '$c = $_GET["c"] ?? "";', "?>", "<h2><?= e($game) ?></h2>", "<p><?= e($c) ?></p>"),
       "Which value does not go through the function e?",
       visit("HTML in the comment stays text", "Show the comment with <code><?= e($c) ?></code>", {"game": "Maze", "c": "<b>Wow</b>"}, shows("<b>Wow</b>"), none("b")),
       visit("HTML in the game stays text", "Keep <code>e($game)</code>.", {"game": "<i>Maze</i>", "c": "ok"}, shows("<i>Maze</i>"), none("i")),
       visit("Normal text is not changed", "Use <code>e()</code> only once for each value.", {"game": "Maze & Co", "c": "Good"}, shows("Maze & Co"), shows("Good")), RUNS,
       files=TOOL, address="index.php?game=<i>Maze</i>&c=<b>Wow</b>"),
  task("Your turn: a safe message board",
       "<p>Visitors can post a message. The form is ready, and <code>e</code> is in <code>tools.php</code>.</p><ol>"
       "<li>Load <code>tools.php</code> at the top.</li>"
       "<li>After the form was sent, show the name in an <code>h2</code> and the message in a <code>p</code>, under the form.</li>"
       "<li>Make both values safe.</li>"
       "<li>Keep the line breaks of the message with <code>nl2br</code>.</li></ol>"
       "<p>Test your page: send <code>&lt;b&gt;Hi&lt;/b&gt;</code> and a message with two lines.</p>",
       L("<?php", "", "?>", '<form method="post">', '<p><input name="who"></p>', '<p><textarea name="msg">', "</textarea></p>", "<button>Post</button>", "</form>", "<?php", ""),
       L("<?php", 'require "tools.php";', "?>", '<form method="post">', '<p><input name="who"></p>', '<p><textarea name="msg">', "</textarea></p>", "<button>Post</button>", "</form>", "<?php", 'if (isset($_POST["who"])) {', '  $who = e($_POST["who"]);', '  $msg = e($_POST["msg"]);', "  $msg = nl2br($msg);", '  echo "<h2>$who</h2>";', '  echo "<p>$msg</p>";', "}"),
       'Use if (isset($_POST["who"])) { for the first visit. Put each safe value in a variable, and then use the variables in echo.',
       RUNS, {"type": "count", "selector": "h2", "min": 0, "max": 0, "label": "The first visit shows only the form", "fail": "Put the <code>h2</code> and the <code>p</code> in a block with <code>isset</code>."},
       sends("The name and the message are on the page", "Show the name in an <code>h2</code> and the message in a <code>p</code>.", {"who": "Kai", "msg": "Nice shop"}, from_php("h2", "Kai", "", ""), from_php("p", "Nice shop", "", ""), {**RUNS}),
       sends("HTML in the name stays text", "Use <code>e()</code> for the name.", {"who": "<b>Kai</b>", "msg": "Hi"}, shows("<b>Kai</b>"), none("b")),
       sends("HTML in the message stays text", "Use <code>e()</code> for the message.", {"who": "Kai", "msg": "<b>Hi</b>"}, shows("<b>Hi</b>"), none("b")),
       sends("The message keeps its line breaks", "Use <code>nl2br</code> after <code>e()</code>.", {"who": "Kai", "msg": "One\nTwo"}, {"type": "count", "selector": "p br", "min": 1, "label": "", "fail": ""}, lacks("<br", "", "")),
       files=TOOL),
 ]})

# ---------- Lesson 6 ----------
STICKY = L("<?php", 'require "tools.php";', '$name = $_POST["name"] ?? "";', "?>", '<form method="post">', '<p><input name="name"', ' value="<?= e($name) ?>"></p>', "<button>Send</button>", "</form>")
AREA = L("<?php", 'require "tools.php";', '$msg = $_POST["msg"] ?? "";', "?>", '<form method="post">', '<p><textarea name="msg"><?=', "  e($msg) ?></textarea></p>", "<button>Send</button>", "</form>")
BRANCH = L("<?php", 'require "tools.php";', '$name = $_POST["name"] ?? "";', "$name = trim($name);", '$sent = $_POST !== [];', '$ok = $sent && $name !== "";', "?>", "<?php if ($ok) { ?>", "<p>Hi, <?= e($name) ?>!</p>", "<?php } else { ?>", '<form method="post">', '<p><input name="name"></p>', "<button>Send</button>", "</form>", "<?php } ?>")
lessons.append({"id": "keep-what-was-typed", "title": "Keep What Was Typed",
 "summary": "Bring a form back with its text still in it, show the errors above it, and say thank you when all is right.",
 "steps": [
  learn("Text in the box at the start",
        "<p>A box can have text in it when the page opens. This text is its <strong>value</strong>.</p><!--term-->",
        ["value"],
        code=L("<form>", '<p><input name="city"', ' value="Macau"></p>', "<button>Send</button>", "</form>"),
        after=ul("Try it and press Run. The box is not empty.", "Change <code>Macau</code> to another city in the code and run it again.", "Now type a third city in the box and press Send. The page comes back with the city from your code.")),
  learn("A sticky form",
        "<p>You typed ten answers, and one was wrong. The page comes back, and every box is empty. How annoying!</p>"
        "<p>A <strong>sticky form</strong> puts the text of the visitor back into the box. PHP writes it in the <code>value</code>.</p><!--term-->",
        ["Sticky form"], image=img("php-sticky-form", ALT["sticky"]),
        code=STICKY, files=TOOL, visits=[{"post": {"name": 'A "B"'}, "sent": '<form method="post">\n<p><input name="name"\n value="A &quot;B&quot;"></p>\n<button>Send</button>\n</form>'}],
        after=ul("Try it, press Run and send a name. It is still in the box.", "Send a name with double quotes, such as <code>Ana \"Ace\" Li</code>. It still works.", "Now change <code>e($name)</code> to <code>$name</code> and send the same name. The first quote mark ends the value."),
        cheat=[{"code": 'value="<?= e($name) ?>"', "say": "Puts the visitor's text back in the box."}]),
  quiz('Why does value="<?= e($name) ?>" need the function e?',
       ["A quote mark in the name would end the value", "A name is too long for a box", "PHP cannot show text without it", "It takes away the spaces"],
       'e changes " into &quot; so the text stays inside the quote marks. It also stops an attack.'),
  learn("A textarea is different",
        "<p>A <code>textarea</code> has no <code>value</code>. Its text stands between the two tags.</p>"
        "<p>Every space and every new line between the tags is part of the text. So the opening tag, the PHP code and the closing tag must touch.</p>",
        code=AREA, files=TOOL, visits=[{"post": {"msg": "a </textarea>"}, "sent": '<form method="post">\n<p><textarea name="msg">a &lt;/textarea&gt;</textarea></p>\n<button>Send</button>\n</form>'}],
        after=ul("Try it, press Run and send a message.", "The line break is <strong>inside</strong> the PHP tags, so it is not part of the text.")),
  learn("The form or a thank-you?",
        "<p>When everything is right, the visitor does not need the form any more. Use <code>if</code> and <code>else</code> around whole parts of your HTML.</p>"
        "<p>Close PHP after the curly brace, write normal HTML, and open PHP again for the next brace.</p>",
        image=img("php-form-or-thanks", ALT["branch"]),
        code=BRANCH, files=TOOL, visits=[{"post": {"name": "Ana"}, "sent": "<p>Hi, Ana!</p>\n"}],
        after=ul("Try it, press Run and send a name. The form is gone.", "Go back and send an empty box. The form stays.", "<code>$_POST !== []</code> asks if anything was sent."),
        cheat=[{"code": "<?php if ($ok) { ?>", "say": "Shows the HTML under it only if $ok is true."}, {"code": "<?php } else { ?>", "say": "Starts the HTML for all other cases."}]),
  learn("Errors and form together",
        "<p>Now join the parts. Collect the errors in an array, as in Lesson 4. An empty array counts as false, so <code>!$errors</code> means: there are no errors.</p>"
        "<p>Show the errors only after the form was sent. A new visitor has made no mistakes yet.</p>",
        code=L("<?php", 'require "tools.php";', '$qty = $_POST["qty"] ?? "";', "$sent = $_POST !== [];", "$errors = [];", "if (!ctype_digit($qty)) {", '  $errors[] = "How many?";', "}", "$ok = $sent && !$errors;", "?>", "<?php if ($ok) { ?>", "<p>Thank you!</p>", "<?php } else { ?>", "<?php if ($sent) { ?>", "<p><?= $errors[0] ?></p>", "<?php } ?>", '<form method="post">', '<p><input name="qty"', ' value="<?= e($qty) ?>"></p>', "<button>Order</button>", "</form>", "<?php } ?>"),
        files=TOOL, visits=[{"post": {"qty": "two"}, "sent": '<p>How many?</p>\n<form method="post">\n<p><input name="qty"\n value="two"></p>\n<button>Order</button>\n</form>\n'}, {"post": {"qty": "2"}, "sent": "<p>Thank you!</p>\n"}],
        after=ul("Try it and press Run. There is no error yet.", "Send <code>two</code>. You see the error, and your word is still in the box.", "Repair it and send it again."),
        remember=REM[6]),
  true_false("An empty array counts as false in an if.", True,
             "That is why !$errors is true when there are no errors. You can also write count($errors) === 0."),
  quiz("A visitor opens the page for the first time. What should it show?",
       ["The empty form with no errors", "The form with all the errors", "The thank-you message", "A blank page"],
       "Nothing was sent yet, so there is nothing to check."),
  predict("what the page shows", L("<?php", "$sent = true;", "$errors = [];", "$ok = $sent && !$errors;", "?>", "<?php if ($ok) { ?>", "<p>Thanks</p>", "<?php } else { ?>", "<p>Form</p>", "<?php } ?>"),
          ["Thanks", "Form", "Thanks and Form", "Nothing"],
          "The form was sent, and the array of errors is empty. So $ok is true.", sent="<p>Thanks</p>\n"),
  fill("Keep the email in its box.",
       L("<?php", 'require "tools.php";', '$m = $_POST["mail"] ?? "";', "?>", '<input name="[[mail]]"', ' [[value]]="<?= [[e]]($m) ?>">'), ["text", "echo", "m"],
       "The name is the key that PHP reads. The value holds the text, and e makes it safe.") | {"test_files": TOOL},
  task("Spot the bug: the message is gone",
       "<p>The name stays in its box, but the message is lost every time. Press <strong>Run</strong>, fill in both boxes and press Send. Repair the <code>textarea</code>. The value from the visitor is already in <code>$msg</code>.</p>",
       L("<?php", 'require "tools.php";', '$who = $_POST["who"] ?? "";', '$msg = $_POST["msg"] ?? "";', "?>", '<form method="post">', '<p><input name="who"', ' value="<?= e($who) ?>"></p>', '<p><textarea name="msg"', ' value="<?= e($msg) ?>">', "</textarea></p>", "<button>Send</button>", "</form>"),
       L("<?php", 'require "tools.php";', '$who = $_POST["who"] ?? "";', '$msg = $_POST["msg"] ?? "";', "?>", '<form method="post">', '<p><input name="who"', ' value="<?= e($who) ?>"></p>', '<p><textarea name="msg"><?=', "  e($msg) ?></textarea></p>", "<button>Send</button>", "</form>"),
       "A textarea has no value. Its text goes between the opening tag and the closing tag.",
       sends("The message is still in the textarea", "Put <code><?= e($msg) ?></code> between the two <code>textarea</code> tags.", {"who": "Kai", "msg": "Where is my game?"}, {"type": "has", "selector": "textarea", "text": "Where is my game?", "label": "", "fail": ""}, box_holds("who", "Kai")),
       sends("HTML in the message stays text", "Use <code>e($msg)</code>.", {"who": "Kai", "msg": "</textarea><b>Hi</b>"}, none("b"), {"type": "has", "selector": "textarea", "text": "<b>Hi</b>", "label": "", "fail": ""}), RUNS,
       files=TOOL),
  task("Your turn: join the club",
       "<p>Build the form for the Pixel Games club. The form is ready, but it forgets everything.</p><ol>"
       "<li>Get <code>who</code> and <code>age</code> from <code>$_POST</code>.</li>"
       "<li>If the name is empty, the error is <code>Type a name.</code></li>"
       "<li>If the age is not a whole number, the error is <code>Type an age.</code></li>"
       "<li>After Send, show the errors above the form, and keep both values in their boxes.</li>"
       "<li>If there are no errors, show <code>Welcome, Kai!</code> in place of the form.</li></ol>",
       L("<?php", 'require "tools.php";', "", "?>", '<form method="post">', "<p><label>Name:", '<input name="who">', "</label></p>", "<p><label>Age:", '<input name="age">', "</label></p>", "<button>Join</button>", "</form>"),
       L("<?php", 'require "tools.php";', '$who = $_POST["who"] ?? "";', '$age = $_POST["age"] ?? "";', "$sent = $_POST !== [];", "$errors = [];", 'if (trim($who) === "") {', '  $errors[] = "Type a name.";', "}", "if (!ctype_digit($age)) {", '  $errors[] = "Type an age.";', "}", "$ok = $sent && !$errors;", "?>", "<?php if ($ok) { ?>", "<p>Welcome,", "<?= e($who) ?>!</p>", "<?php } else { ?>", "<?php", "if ($sent) {", "  foreach ($errors as $err) {", '    echo "<p>$err</p>";', "  }", "}", "?>", '<form method="post">', "<p><label>Name:", '<input name="who"', ' value="<?= e($who) ?>">', "</label></p>", "<p><label>Age:", '<input name="age"', ' value="<?= e($age) ?>">', "</label></p>", "<button>Join</button>", "</form>", "<?php } ?>"),
       "Work from top to bottom. First the values and the checks. Then if ($ok) with the welcome text, and else with the errors and the form.",
       RUNS, {"type": "has", "selector": "form", "label": "The first visit shows the form", "fail": "Show the form when nothing was sent."},
       lacks("Type", "The first visit shows no errors", "Show the errors only if <code>$_POST</code> is not empty."),
       sends("An empty form shows both errors", "Use two separate <code>if</code> lines, and a loop to show the errors.", {"who": "", "age": ""}, shows("Type a name."), shows("Type an age."), {"type": "has", "selector": "form", "label": "", "fail": ""}),
       sends("After a mistake, the name is still there", "Write the value back: <code>value=\"<?= e($who) ?>\"</code>", {"who": "Kai", "age": "ten"}, box_holds("who", "Kai"), box_holds("age", "ten"), shows("Type an age."), lacks("Type a name", "", "")),
       sends("12.5 is not a whole number", "Use <code>ctype_digit</code> for the age.", {"who": "Kai", "age": "12.5"}, shows("Type an age.")),
       sends("A right form shows: Welcome, Kai!", "Use <code>if</code> and <code>else</code>: the welcome text or the form.", {"who": "Kai", "age": "12"}, shows("Welcome, Kai!"), none("form"), lacks("Type", "", "")),
       sends("HTML in the name stays text", "Use <code>e()</code> each time you show the name.", {"who": "<b>Kai</b>", "age": "12"}, shows("<b>Kai</b>"), none("b")),
       sends("Quote marks in the name are safe", "Use <code>e()</code> inside <code>value</code>.", {"who": 'Kai "K" Li', "age": "x"}, box_holds("who", 'Kai "K" Li')),
       files=TOOL),
 ]})

# ---------- Lesson 7 ----------
FORM = L("<p><label>Name:", '<input name="name">', "</label></p>", "<p><label>Email:", '<input name="mail">', "</label></p>", "<p><label>Message:", '<textarea name="msg">', "</textarea></label></p>", "<button>Send</button>", "</form>")
NOTE = L("<p>Practice page:", "no email is sent.</p>")
SOL = L("<?php", 'require "tools.php";', '$name = $_POST["name"] ?? "";', '$mail = $_POST["mail"] ?? "";', '$msg = $_POST["msg"] ?? "";', "$name = trim($name);", "$mail = trim($mail);", "$msg = trim($msg);", "$sent = $_POST !== [];", "$errors = [];",
        'if ($name === "") {', '  $errors[] = "Type a name.";', "}", "$valid = filter_var(", "  $mail,", "  FILTER_VALIDATE_EMAIL", ");", "if (!$valid) {", '  $errors[] = "Check email.";', "}", "if (strlen($msg) < 10) {", '  $errors[] = "Write more.";', "}", "$ok = $sent && !$errors;", "?>",
        "<h1>Contact us</h1>", "<?php if ($ok) { ?>", "<h2>Email preview</h2>", "<p>To: shop@example.com</p>", "<p>Reply to:", "<?= e($mail) ?></p>", "<p>Subject: Message from", "<?= e($name) ?></p>", "<p><?= nl2br(e($msg)) ?></p>", "<?php } else { ?>",
        "<?php", "if ($sent) {", "  foreach ($errors as $err) {", '    echo "<p>$err</p>";', "  }", "}", "?>", '<form method="post">', "<p><label>Name:", '<input name="name"', ' value="<?= e($name) ?>">', "</label></p>", "<p><label>Email:", '<input name="mail"', ' value="<?= e($mail) ?>">', "</label></p>",
        "<p><label>Message:", '<textarea name="msg"><?=', "  e($msg) ?></textarea>", "</label></p>", "<button>Send</button>", "</form>", "<?php } ?>", *NOTE)
GOOD = {"name": "Ana", "mail": "ana@example.com", "msg": "Do you sell Lava Maze?"}
lessons.append({"id": "section-8-quiz-and-project", "title": "Section 8 Quiz and Project",
 "summary": "Check what you know about forms, GET, POST, checks and safe output. Then build a contact form for the shop.",
 "steps": [
  learn("Section 8 review",
        "<p>Time to check what you have learned in Section 8.</p><ol><li>Answer eight quiz questions.</li><li>Fill in the gaps in two pieces of code.</li><li>Build the section project: Contact form.</li></ol>"
        "<p>Look at the picture. It shows the plan of the project.</p>",
        image=img("php-contact-plan", ALT["contact"]), remember=REM[7]),
  quiz('A box is <input name="age"> in a form with method="post". Which line reads it?',
       ['$_POST["age"]', '$_GET["age"]', '$_POST["input"]', "$_POST[age]"],
       "The method decides the array, and the name of the box is the key."),
  predict("what the page shows. Look at the address", L("<?php", '$a = $_GET["a"] ?? "none";', '$b = $_GET["b"] ?? "none";', 'echo "$a and $b";'),
          ["7 and none", "7 and b", "none and none", "a and none"],
          "a was sent with the value 7. b is missing, so PHP uses the second value.", address="index.php?a=7", sent="7 and none"),
  quiz("Which form should use GET?",
       ["A search in a list of books", "A form to pay for a book", "A form to change your address", "A comment under a photo"],
       "A search only looks something up. The other forms do something, so they use POST."),
  true_false("isset gives true for a box that was sent empty.", True,
             'The value is there. It is an empty text, so also compare it with "".'),
  quiz("Which check accepts 12 but not 1.5?",
       ["ctype_digit", "is_numeric", "isset", "trim"],
       "ctype_digit accepts only digits. is_numeric accepts both numbers."),
  quiz("A visitor sends <h1>Hi</h1> as a name. What stops the giant heading?",
       ["htmlspecialchars($name)", "trim($name)", 'method="post"', "isset($name)"],
       "It turns the signs of the tags into entities, so the browser shows them as text."),
  predict("which HTML is sent", L("<?php", '$q = "5 > 3";', "echo htmlspecialchars($q);"),
          ["5 &gt; 3", "5 > 3", "5 &lt; 3", "true"],
          "The sign > becomes the entity &gt; The browser shows it as > again.", sent="5 &gt; 3"),
  true_false('A sticky textarea keeps its text with value="...".', False,
             "A textarea has no value. The text goes between its two tags."),
  fill("Get the message, trim it, and check its length.",
       L("<?php", '$msg = $_POST["msg"] [[??]] "";', "$msg = [[trim]]($msg);", "if ([[strlen]]($msg) < 10) {", '  [[$errors[]]] = "Write more.";', "}"), ["count", "isset", "&&"],
       "?? is for the first visit. trim takes away the spaces, and strlen counts the letters. Empty brackets add an item to the array."),
  fill("Show the thank-you message or the form.",
       L("<?php", "$sent = $_POST [[!==]] [];", "$errors = [];", "$ok = $sent && [[!]]$errors;", "?>", "<?php if ([[$ok]]) { ?>", "<p>Thank you!</p>", "<?php } [[else]] { ?>", '<form method="post">', "<button>Send</button>", "</form>", "<?php } ?>"), ["===", "$sent", "elseif"],
       "$_POST is not empty after the form was sent. With no errors, !$errors is true."),
  task("Project: Contact form",
       "<p>Build the contact page of Pixel Games. It checks the message and shows a <strong>preview</strong> of the email. No real email is sent: that needs a server and a mail service.</p>"
       "<p>The form is ready in <code>index.php</code>, and the function <code>e</code> is in <code>tools.php</code>.</p><ol>"
       "<li>Get <code>name</code>, <code>mail</code> and <code>msg</code> from <code>$_POST</code>. Use <code>??</code>, and trim them.</li>"
       "<li>If the name is empty, add the error <code>Type a name.</code></li>"
       "<li>If the email address is not right, add the error <code>Check email.</code></li>"
       "<li>If the message has fewer than 10 characters, add the error <code>Write more.</code></li>"
       "<li>After Send, show the errors above the form, and keep what the visitor typed in all three boxes.</li>"
       "<li>If there are no errors, show the email preview <strong>in place of</strong> the form. Make every value safe with <code>e()</code>. For the message, use <code>nl2br</code> too.</li></ol>"
       "<p>The preview for a message from Ana:</p><ul><li>An <code>h2</code> with <code>Email preview</code></li><li><code>To: shop@example.com</code></li><li><code>Reply to: ana@example.com</code></li><li><code>Subject: Message from Ana</code></li><li>The message</li></ul>"
       "<p>Press Run after each job, and test it with right and wrong values.</p>"
       "<p><strong>Extra challenge:</strong> when all the checks pass, show how many letters the message still needs.</p>",
       L("<?php", 'require "tools.php";', "$errors = [];", "", "?>", "<h1>Contact us</h1>", '<form method="post">', *FORM, *NOTE), SOL,
       "Do one job at a time. First the values and the three checks. Then $ok = $sent && !$errors; At the end, put if ($ok) with the preview and else with the errors and the form.",
       RUNS, {"type": "has", "selector": "form textarea[name=msg]", "label": "The first visit shows the form", "fail": "Show the form when nothing was sent."},
       code_has("<form[^>]*\\bmethod\\s*=\\s*[\"']?(post|POST)\\b", "The form uses POST", "Keep <code>method=\"post\"</code> in the <code>form</code> tag, and read the values from <code>$_POST</code>."),
       {"type": "shows", "lacks": "Type a name", "label": "The first visit shows no errors", "fail": "Show the errors only after the form was sent: <code>$_POST !== []</code>"},
       sends("A name made of spaces shows: Type a name.", "Use <code>trim</code>, and then compare the name with <code>\"\"</code>.", {**GOOD, "name": "   "}, shows("Type a name."), lacks("Check email", "", ""), lacks("Write more", "", "")),
       sends("The address ana@ shows: Check email.", "Use <code>filter_var</code> with <code>FILTER_VALIDATE_EMAIL</code>.", {**GOOD, "mail": "ana@"}, shows("Check email."), lacks("Type a name", "", "")),
       sends("A message with 9 letters shows: Write more.", "Use <code>strlen($msg) < 10</code>.", {**GOOD, "msg": "123456789"}, shows("Write more.")),
       sends("An empty form shows all three errors", "Use three separate <code>if</code> lines, and a loop to show the errors.", {"name": "", "mail": "", "msg": ""}, shows("Type a name."), shows("Check email."), shows("Write more.")),
       sends("After a mistake, all three boxes keep their text", "Use <code>value=\"<?= e($name) ?>\"</code> for the inputs. In the <code>textarea</code>, the text goes between the tags.", {"name": 'Ana "Ace"', "mail": "ana@", "msg": "Is it <b>open</b> today?"},
             box_holds("name", 'Ana "Ace"'), box_holds("mail", "ana@"), {"type": "has", "selector": "textarea", "text": "Is it <b>open</b> today?", "label": "", "fail": ""}),
       sends("A right form shows the email preview", "Check the five parts of the preview, and their words.", GOOD, {"type": "has", "selector": "h2", "text": "Email preview", "label": "", "fail": ""}, shows("To: shop@example.com"), shows("Reply to: ana@example.com"), shows("Subject: Message from Ana"), shows("Do you sell Lava Maze?"), {**RUNS}),
       sends("The preview takes the place of the form", "Put the form in the <code>else</code> part.", GOOD, none("form")),
       sends("A message with 10 letters is long enough", "The error is only for <strong>fewer</strong> than 10.", {**GOOD, "msg": "1234567890"}, shows("Email preview"), lacks("Write more", "", "")),
       sends("HTML in the preview stays text", "Use <code>e()</code> for the name, the email and the message.", {**GOOD, "name": "<b>Ana</b>", "msg": "<i>Hello</i> there!"}, shows("<b>Ana</b>"), shows("<i>Hello</i> there!"), none("b"), none("i")),
       sends("The message keeps its line breaks", "Use <code>nl2br(e($msg))</code>.", {**GOOD, "msg": "First line\nSecond line"}, {"type": "count", "selector": "p br", "min": 1, "label": "", "fail": ""}, lacks("<br", "", "")),
       project=True, files=TOOL),
 ]})
LETTERS = "BDACBDCADBACDBCADCBADBCADBCACBDADCBA"
set_letters(lessons, LETTERS[:sum(1 for l in lessons for s in l["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    s1.save("section-8.json", lessons)
