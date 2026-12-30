"""Builds content/php-course/section-1.json (PHP Basic, Section 1 Meet PHP). Run: python3 scripts/make_php_section1.py
Diagrams: scripts/make_php_diagrams.py. Notes: scripts/make_php_notes1.py, which reuses T, ALT, REM and the helpers here.
Test every task, example and prediction in real PHP: python3 scripts/test_php_course.py (after python3 generate.py).

Later sections can import the helpers (from make_php_section1 import *). "code", "starter" and "solution" are index.php. Code lines
stay under 30 characters (phones). The checks are explained in js/php-run.js (G.PhpRun.mark). "ask", "options", "explain", "hint" and "label"
are plain text; "html", "after", card meanings and Remember points are HTML (write &lt; &gt;); a "fail" note may use <code>.
"sent" on a prediction or an example is the exact HTML it must send, for the test only (it is not written to the JSON)."""
import json
from pathlib import Path

PC = Path(__file__).resolve().parent.parent / "content" / "php-course"
MAX = 29   # longest code line, in characters


def img(name, alt):
    return {"src": f"php-course/{name}.svg", "alt": alt, "width": 640, "height": 480}


def L(*lines):
    return list(lines)


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# ---------- steps ----------
def learn(title, html, terms=(), **more):
    return {"type": "learn", "title": title, "html": html, "terms": [T[t] for t in terms], **more}


def quiz(ask, options, explain, **more):   # the right answer first; set_letters() puts it at its letter
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, **more}


def true_false(ask, right, explain):
    return {"type": "quiz", "ask": "True or false? " + ask, "options": ["True", "False"], "answer": 0 if right else 1, "explain": explain}


def predict(what, code, options, explain, **more):
    return quiz(f"Predict {what}. Choose your answer, then run the code to check.", options, explain, predict=True, code=code, **more)


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": explain}


def task(title, html, starter, solution, hint, *checks, **more):
    return {"type": "code", "title": title, "html": html, "starter": starter, "hint": hint, "checks": list(checks), "solution": solution, **more}


def set_letters(lessons, letters):
    """Puts the right answer of each four-option quiz at the next letter: all four are used, and never three in a row."""
    fours = [s for l in lessons for s in l["steps"] if s["type"] == "quiz" and len(s["options"]) == 4]
    assert len(fours) == len(letters), f"{len(fours)} quizzes, {len(letters)} letters"
    assert not any(letters[i] == letters[i + 1] == letters[i + 2] for i in range(len(letters) - 2)), "three in a row"
    for s, letter in zip(fours, letters):
        s["pos"] = "ABCD".index(letter)


# ---------- checks ----------
RUNS = {"type": "runs", "label": "Runs with no mistakes", "fail": "PHP found a mistake. Read the yellow box to fix it."}


def shows(text, label=None, fail=None):
    return {"type": "shows", "text": text, "label": label or f"The page shows: {text}", "fail": fail or f"The page must show <code>{text}</code>. Check the spelling."}


def from_php(selector, text, label, fail):
    return {"type": "from_php", "selector": selector, "text": text, "label": label, "fail": fail}


def in_html(selector, label, fail, **more):
    return {"type": "in_html", "selector": selector, "label": label, "fail": fail, **more}


def has(selector, text, label, fail):
    return {"type": "has", "selector": selector, "text": text, "label": label, "fail": fail}


def uses(word, n, label, fail):
    return {"type": "uses", "word": word, "min": n, "label": label, "fail": fail}


def comment(label, fail, **more):
    return {"type": "comment", "label": label, "fail": fail, **more}


ALT = {
    "request": "A browser and a server. 1: the browser sends a request, GET /index.php. 2: the server finds the page and gets it ready. 3: the server sends a response, the HTML of the page. The browser then shows Pixel Games Shop.",
    "server": "Three steps from left to right. On the server, the file index.php holds PHP code. PHP runs the code and builds HTML: h1, Welcome!, end of h1. The browser gets only this HTML and shows Welcome! as a big heading. The browser never sees the PHP code.",
    "first": "The parts of a first PHP file. The opening tag starts the PHP code. echo sends text to the page. The word Hello is text, inside quote marks. A semicolon ends the line. The page shows Hello.",
    "sent": "The same run in two views. The code is echo, then h1, Hello, end of h1 in quote marks. The Page view shows Hello as a big heading. The HTML sent view shows the HTML itself, with its h1 tags.",
    "inside": "A file called index.php in three parts. An HTML heading is sent as it is. Then PHP starts, an echo line sends a paragraph, and the closing tag stops PHP. Then an HTML paragraph is sent as it is. The browser gets one page with a heading and two paragraphs.",
    "dynamic": "Two pages. A static page, about.html, is the same on Monday and on Friday: We sell games. A dynamic page, index.php, is built each time: on Monday it says Today is Monday, and on Friday it says Today is Friday.",
    "semicolon": "Two statements: echo Open, and echo Until 6 pm. Each statement is one instruction, and each one ends with a semicolon, like a full stop at the end of a sentence.",
    "comments": "Four lines of a page and what the browser gets. A PHP comment that starts with two slashes is not sent. A PHP block comment is not sent. An echo line sends Open. An HTML comment is sent, so visitors can read it in the page's code.",
    "message": "An error message in three parts. Parse error is the kind of mistake. Syntax error, unexpected token echo, is what went wrong. On line 3 is where PHP noticed it. The code under it shows that line 2 has no semicolon at the end: PHP noticed the mistake on line 3, but it is on line 2.",
    "kinds": "Three kinds of error, for a page with three lines. With a parse error PHP cannot read the code, so no line runs. With a fatal error on line 2, line 1 runs and then PHP stops. With a warning on line 2, PHP shows the warning and carries on, so lines 1 and 3 both run.",
}

# Key word cards, as approved by Mark (25 Dec 2026)
T = {
    "Server": {"word": "Server", "say": "A computer that sends web pages to people who ask for them.", "eg": "computelounge.com", "mark": "computelounge.com"},
    "Browser": {"word": "Browser", "say": "The program that asks for a page and shows it.", "eg": "Chrome, Safari, Firefox"},
    "Request": {"word": "Request", "say": "The message a browser sends to ask for a page.", "eg": "GET /index.php", "mark": "/index.php"},
    "Response": {"word": "Response", "say": "What the server sends back, such as a page.", "eg": "<h1>Pixel Games Shop</h1>"},
    "PHP": {"word": "PHP", "say": "A language that runs on the server and builds pages.", "eg": "echo \"Hello\";", "mark": "echo"},
    "PHP tags": {"word": "PHP tags", "say": "The marks that show where PHP code starts and ends.", "eg": "<?php ... ?>", "mark": ["<?php", "?>"]},
    "echo": {"word": "echo", "say": "Sends text to the page.", "eg": "echo \"Hello\";", "mark": "echo"},
    "Text": {"word": "Text (string)", "say": "Words inside quote marks.", "eg": "\"Hello\"", "mark": "\"Hello\""},
    "HTML sent": {"word": "HTML sent", "say": "What the server sends to the browser after your PHP has run.", "eg": "Hello", "mark": "Hello"},
    "index.php": {"word": "index.php", "say": "A page with PHP in it. Its name ends in .php, not .html.", "eg": "index.php", "mark": ".php"},
    "Closing tag": {"word": "Closing tag", "say": "Ends the PHP part, so HTML can carry on.", "eg": "?>", "mark": "?>"},
    "Dynamic page": {"word": "Dynamic page", "say": "A page that PHP builds each time someone asks for it.", "eg": "echo date(\"l\");", "mark": "date(\"l\")"},
    "Static page": {"word": "Static page", "say": "A page that is the same every time, until someone edits the file.", "eg": "about.html", "mark": ".html"},
    "Statement": {"word": "Statement", "say": "One instruction for PHP.", "eg": "echo \"Open\";", "mark": "echo \"Open\";"},
    "Semicolon": {"word": "Semicolon", "say": "The ; that ends a statement.", "eg": "echo \"Open\";", "mark": ";"},
    "Comment": {"word": "Comment", "say": "A note for people. PHP skips it.", "eg": "// opening times", "mark": "//"},
    "Block comment": {"word": "Block comment", "say": "A comment that can cover many lines.", "eg": "/* Shop page */", "mark": ["/*", "*/"]},
    "Error message": {"word": "Error message", "say": "Says what went wrong, and on which line.", "eg": "on line 3", "mark": "line 3"},
    "Parse error": {"word": "Parse error", "say": "PHP cannot read the code, so nothing on the page runs.", "eg": "Parse error: syntax error", "mark": "Parse error"},
    "Fatal error": {"word": "Fatal error", "say": "PHP had to stop at this line.", "eg": "Call to undefined function", "mark": "undefined function"},
    "Warning": {"word": "Warning", "say": "Something is wrong, but PHP carries on.", "eg": "Warning: Undefined variable", "mark": "Warning"},
}

REM = {
    1: ["The browser asks for a page. The server sends it.",
        "PHP runs on the server, before the page is sent.",
        "The browser gets HTML. It never sees your PHP code.",
        "In this course, a small copy of PHP runs inside your browser, so you need no server."],
    2: ["PHP code starts with <code>&lt;?php</code>.",
        "<code>echo</code> sends text to the page.",
        "Text goes inside quote marks."],
    3: ["HTML outside the PHP tags is sent just as it is.",
        "You can start and stop PHP many times in one file.",
        "<code>echo</code> can send HTML tags too: <code>echo \"&lt;h1&gt;Hi&lt;/h1&gt;\";</code>"],
    4: ["End every statement with a semicolon.",
        "<code>//</code> makes the rest of the line a comment.",
        "PHP comments are never sent to the browser. HTML comments are."],
    5: ["Read the line number first.",
        "If that line looks right, check the line above it.",
        "A missing semicolon is often reported on the next line.",
        "Fix one mistake, then run again."],
    6: ["PHP builds the page on the server. The browser shows the HTML it gets.",
        "Start with <code>&lt;?php</code>, send text with <code>echo</code>, end with <code>;</code>."],
}

# Mark's own words, 25 Dec 2026 (Lesson 3, under the first example)
SAME_LINE = ("<p class=\"pc-python\"><strong>Why are some tags on the same line?</strong> PHP removes the line break straight after <code class=\"pc-nb\">?&gt;</code>, "
             "and <code>echo</code> does not add one. This is normal. Your page looks the same.</p>")

lessons = []

# ---------- Lesson 1 ----------
lessons.append({"id": "what-a-server-does", "title": "What a Server Does",
 "summary": "Follow a web page from the server to your screen, and find out where PHP does its work.",
 "steps": [
  learn("Who sends the page?",
        "<p>You type a web address. A page appears. Where did it come from?</p>"
        "<p>It came from another computer, called a <strong>server</strong>. A server is switched on day and night. It waits for people to ask for pages.</p><!--term-->"
        "<p>You ask with your <strong>browser</strong>. It gets the page and shows it on your screen.</p><!--term-->",
        ["Server", "Browser"], image=img("php-request-response", ALT["request"])),
  quiz("Which computer keeps the pages of a website and sends them out?",
       ["The server", "The browser", "The keyboard", "The visitor's phone"],
       "The server keeps the pages and sends them. The browser runs on the visitor's phone or computer. It asks for a page and shows it."),
  learn("Ask and answer",
        "<p>The browser and the server talk in turns.</p>"
        "<p>First the browser sends a <strong>request</strong>. It says: please send me this page.</p><!--term-->"
        "<p>Then the server sends a <strong>response</strong>. Most of the time, it is the HTML of the page.</p><!--term-->"
        "<p>This happens each time you open a page or press a link.</p>",
        ["Request", "Response"],
        cheat=[{"code": "GET /index.php", "say": "A request. It asks for the page index.php."}]),
  fill("Put the words in the right place.",
       L("The browser sends", "a [[request]].", "The server sends", "a [[response]]."), ["server", "browser"],
       "The browser asks with a request. The server answers with a response."),
  learn("Where PHP works",
        "<p>A server can send a page that is already finished. It can also build the page first.</p>"
        "<p><strong>PHP</strong> is a language for building pages. It runs on the server, before the page is sent. It can add today's date, the price of a game or your name.</p><!--term-->"
        "<p>PHP turns your code into HTML. The browser gets only the HTML. Nobody can read your PHP code in their browser.</p>"
        "<p>In this course you build pages for a made-up shop, <strong>Pixel Games Shop</strong>.</p>",
        ["PHP"], image=img("php-on-the-server", ALT["server"]),
        code=L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "Welcome to our shop!";', "?>"),
        sent="<h1>Pixel Games Shop</h1>\nWelcome to our shop!",
        after=ul("Click <strong>Try it</strong>, then press <strong>Run</strong>. The first time, PHP has to download. This takes a few seconds.",
                 "<strong>Page</strong> shows how the page looks.",
                 "<strong>HTML sent</strong> shows what the browser gets. Your PHP code is not in it."),
        cheat=[{"code": 'echo "Hello";', "say": "PHP. Sends Hello to the page."}],
        remember=REM[1]),
  predict("what the browser gets", L("<h1>Games</h1>", "<?php", 'echo "Open today";', "?>"),
          ["The heading Games and the words Open today", "The heading Games and the PHP code", "Only the PHP code", "Nothing, because PHP is on the server"],
          "PHP runs first, so the browser gets the heading and the text Open today. It never gets the PHP code.", sent="<h1>Games</h1>\nOpen today"),
  quiz("Sam says: \"My password is safe on this page, because I typed it in the HTML.\" What is wrong?",
       ["The browser gets the HTML, so visitors can read it", "Passwords do not work in HTML", "The server cannot send HTML", "PHP deletes everything in the HTML"],
       "All the HTML is sent to the browser, and any visitor can look at it. PHP code stays on the server."),
  task("Your turn: change the page",
       "<p>This page is from another shop. Change the words to make it yours:</p>"
       + ul("Change the heading to <code>Pixel Games Shop</code>.", "Change the text after <code>echo</code> to <code>Welcome, players!</code> Keep the quote marks.")
       + "<p>Press <strong>Run</strong> to look at your page. Then press <strong>Submit</strong>.</p>",
       L("<h1>Shoe Shop</h1>", "<?php", 'echo "Welcome, walkers!";', "?>"),
       L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "Welcome, players!";', "?>"),
       "Change only the words. Leave the tags, the quote marks and the semicolon as they are.",
       has("h1", "Pixel Games Shop", "The heading says Pixel Games Shop", "Change the words between <code><h1></code> and <code></h1></code> to Pixel Games Shop."),
       shows("Welcome, players"), RUNS),
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "your-first-php", "title": "Your First PHP",
 "summary": "Write your first line of PHP with echo, and see the page and the HTML that your code sends.",
 "steps": [
  learn("Start PHP and send text",
        "<p>PHP needs to know where your code starts. You tell it with a <strong>PHP tag</strong>: <code>&lt;?php</code>.</p><!--term-->"
        "<p>The word <code>echo</code> sends something to the page.</p><!--term-->"
        "<p>Put your words inside quote marks. Words in quote marks are called <strong>text</strong>, or a <strong>string</strong>.</p><!--term-->"
        "<p>The line ends with a semicolon <code>;</code>. More about that in Lesson 4.</p>",
        ["PHP tags", "echo", "Text"], image=img("php-first-line", ALT["first"]),
        code=L("<?php", 'echo "Hello";'), sent="Hello",
        after=ul("Try it and press Run. The page shows <code>Hello</code>, with no quote marks.", "Change <code>Hello</code> to your name and run it again."),
        cheat=[{"code": "<?php", "say": "Starts the PHP code."}, {"code": 'echo "Hello";', "say": "Sends the text Hello to the page."}]),
  quiz("Which line sends the word Games to the page?",
       ['echo "Games";', "Games;", 'send "Games";', '"echo Games";'],
       "echo sends text, and the text goes inside quote marks. PHP has no word called send."),
  learn("Page and HTML sent",
        "<p>After Run, you can look at your work in two ways:</p>"
        + ul("<strong>Page</strong> shows how it looks in a browser.", "<strong>HTML sent</strong> shows what your PHP made.") +
        "<!--term--><p>When something looks strange, open HTML sent. It shows what really happened.</p>"
        "<p><code>echo</code> sends only what you give it. It adds no space and no new line.</p>",
        ["HTML sent"], image=img("php-page-and-sent", ALT["sent"]),
        code=L("<?php", 'echo "Pixel ";', 'echo "Games";'), sent="Pixel Games",
        after=ul("Try it, press Run and open <strong>HTML sent</strong>. Both words are on one line.", "Delete the space after <code>Pixel</code> and run it again. Now it says <code>PixelGames</code>."),
        cheat=[{"code": 'echo "Pixel ";\necho "Games";', "say": "Sends Pixel Games. The space is inside the quote marks."}],
        remember=REM[2]),
  predict("what the page shows", L("<?php", 'echo "Star";', 'echo "Racer";'),
          ["StarRacer", "Star Racer", "Star on one line and Racer on the next", "echo Star echo Racer"],
          "echo adds no space and no new line, so the second word follows the first one at once.", sent="StarRacer"),
  fill("Complete the code. It must send Open now to the page.",
       L("[[<?php]]", '[[echo]] [["Open now"]];'), ["<php>", "print it", "Open now"],
       "PHP code starts with <?php. Then echo sends the text, and the text is inside quote marks."),
  task("Spot the bug: PHP never starts",
       "<p>The page should show <code>New games today</code>. But it shows the code itself! Press <strong>Run</strong> and read the yellow box. Then fix the first line.</p>",
       L("<php", 'echo "New games today";'), L("<?php", 'echo "New games today";'),
       "One sign is missing in the first line. PHP code starts with <?php, with a question mark.",
       {"type": "uses", "word": "echo", "label": "PHP starts and runs the echo line", "fail": "PHP has not started. The first line must be <code><?php</code>."},
       shows("New games today"), RUNS),
  task("Your turn: two lines",
       "<p>Write a page for the shop with <strong>two</strong> <code>echo</code> lines:</p>"
       + ul("The first one sends <code>Pixel Games Shop: </code> with a space at the end.", "The second one sends <code>games for everyone</code>."),
       L("<?php"), L("<?php", 'echo "Pixel Games Shop: ";', 'echo "games for everyone";'),
       'Write echo "Pixel Games Shop: "; on line 2. Write one more echo line under it.',
       uses("echo", 2, "Uses echo two times", "Write two lines that start with <code>echo</code>."),
       shows("Pixel Games Shop: games for everyone", label="The page shows: Pixel Games Shop: games for everyone",
             fail="The page must show <code>Pixel Games Shop: games for everyone</code>. Is there a space after the colon?"), RUNS),
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "php-inside-html", "title": "PHP Inside HTML",
 "summary": "Mix HTML and PHP in one file, and see the difference between a page that never changes and one that PHP builds.",
 "steps": [
  learn("One file, two languages",
        "<p>A page with PHP in it has a name that ends in <strong>.php</strong>. The first page of a website is often <code>index.php</code>.</p><!--term-->"
        "<p>You can write normal HTML in this file. When you need PHP, start it with <code>&lt;?php</code>. Stop it with the <strong>closing tag</strong> <code class=\"pc-nb\">?&gt;</code>. Then HTML carries on.</p><!--term-->",
        ["index.php", "Closing tag"], image=img("php-inside-html", ALT["inside"]),
        code=L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "<p>Welcome!</p>";', "?>", "<p>Open every day.</p>"),
        sent="<h1>Pixel Games Shop</h1>\n<p>Welcome!</p><p>Open every day.</p>",
        after=ul("Try it, press Run and open <strong>HTML sent</strong>.", "The heading and the last paragraph were sent as they are.", "The <code>echo</code> line sent the paragraph in the middle, with its tags.") + SAME_LINE,
        cheat=[{"code": "?>", "say": "Stops the PHP code, so HTML can carry on."}, {"code": 'echo "<p>Hi</p>";', "say": "Sends a whole paragraph, with its tags."}]),
  quiz("What does ?> do?",
       ["It stops the PHP code, so HTML can carry on", "It starts the PHP code", "It asks the visitor a question", "It ends the whole page"],
       "?> is the closing tag. After it, everything is normal HTML again. You can start PHP again later in the file."),
  learn("Pages that build themselves",
        "<p>A file such as <code>about.html</code> is a <strong>static page</strong>. Every visitor gets the same words, until someone edits the file.</p><!--term-->"
        "<p>A page with PHP can be different each time. It is a <strong>dynamic page</strong>. PHP builds it when someone asks for it.</p><!--term-->"
        "<p>PHP knows the date. <code>date(\"l\")</code> gives the name of the day. That is a small letter L, not the number 1.</p>",
        ["Static page", "Dynamic page"], image=img("php-static-dynamic", ALT["dynamic"]),
        code=L("<h1>Pixel Games Shop</h1>", "<p>Today is", '<?php echo date("l"); ?>', "</p>"),
        after=ul("Try it and press Run. The page shows the name of today.", "Run it again tomorrow. The code is the same, but the page is not.",
                 "This PHP uses world time (UTC), so the day can be different from yours for a few hours."),
        cheat=[{"code": 'echo date("l");', "say": "Sends the name of today, such as Friday."}],
        remember=REM[3]),
  predict("which HTML is sent", L("<h2>Games</h2>", "<?php", 'echo "<p>Maze Cat</p>";', "?>"),
          ["<h2>Games</h2> and <p>Maze Cat</p>", "<h2>Games</h2> only", "<p>Maze Cat</p> only", "<h2>Games</h2> and the word echo"],
          "The heading is outside PHP, so it is sent as it is. Then echo sends the paragraph.", sent="<h2>Games</h2>\n<p>Maze Cat</p>"),
  quiz("Which page is dynamic?",
       ["A page that shows today's special offer with PHP", "A page called rules.html that never changes", "A photo of the shop", "A printed poster"],
       "PHP builds a dynamic page each time someone asks for it, so it can show a new offer each day."),
  fill("Complete the page: start PHP, then stop it before the HTML footer.",
       L("[[<?php]]", 'echo "<p>Sale today</p>";', "[[?>]]", "<footer>Thank you</footer>"), ["</php>", "<?>", "</p>"],
       "<?php starts the PHP code and ?> stops it. PHP has no </php> tag."),
  task("Spot the bug: PHP does not stop",
       "<p>The last line is HTML, but PHP is still running when it gets there. PHP cannot read HTML. Press <strong>Run</strong>, then add the missing line.</p>",
       L("<?php", 'echo "<h1>Games</h1>";', "<p>Open today.</p>"), L("<?php", 'echo "<h1>Games</h1>";', "?>", "<p>Open today.</p>"),
       "Add a new line with ?> between the echo line and the paragraph.",
       in_html("p", "The paragraph is normal HTML, after the closing tag", "Keep the paragraph as HTML, and put <code>?></code> on the line above it.", text="Open today", after=True),
       from_php("h1", "Games", "PHP sends the heading Games", "Keep the <code>echo</code> line that sends the heading."), RUNS),
  task("Your turn: a page in three parts",
       "<p>Build a page with three parts, in this order:</p>"
       + ul("An HTML heading: <code>&lt;h1&gt;Pixel Games Shop&lt;/h1&gt;</code>", "PHP that uses <code>echo</code> to send a paragraph with the words <code>Game of the week: Star Racer</code>", "An HTML paragraph with the words <code>See you soon!</code>"),
       L("<h1>Pixel Games Shop</h1>", "<?php", "", "?>"),
       L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "<p>Game of the week: ";', 'echo "Star Racer</p>";', "?>", "<p>See you soon!</p>"),
       'You can use two echo lines: echo "<p>Game of the week: "; and echo "Star Racer</p>"; Put the last paragraph under the ?> line.',
       in_html("h1", "The heading is HTML", "Keep the heading above <code><?php</code>.", text="Pixel Games Shop"),
       from_php("p", "Game of the week: Star Racer", "PHP sends a paragraph with Game of the week: Star Racer", "Between <code><?php</code> and <code>?></code>, use <code>echo</code> to send a paragraph with its <code><p></code> and <code></p></code> tags."),
       in_html("p", "The last paragraph is HTML, after the closing tag", "Write <code><p>See you soon!</p></code> under the <code>?></code> line.", text="See you soon", after=True), RUNS),
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "semicolons-and-comments", "title": "Semicolons and Comments",
 "summary": "End each instruction with a semicolon, and leave notes in your code that visitors never see.",
 "steps": [
  learn("One instruction at a time",
        "<p>Each instruction for PHP is called a <strong>statement</strong>. PHP runs your statements one after another, from top to bottom.</p><!--term-->"
        "<p>Every statement ends with a <strong>semicolon</strong> <code>;</code>. It works like the full stop at the end of a sentence.</p><!--term-->"
        "<p>Start each statement on a new line. PHP does not need this, but people do. It makes your code easy to read.</p>",
        ["Statement", "Semicolon"], image=img("php-semicolons", ALT["semicolon"]),
        code=L("<?php", 'echo "<p>Open</p>";', 'echo "<p>Until 6 pm</p>";'), sent="<p>Open</p><p>Until 6 pm</p>",
        after=ul("Try it and press Run. Two statements send two paragraphs.", "Delete the first semicolon and run it again. PHP cannot tell where the first statement ends."),
        cheat=[{"code": ";", "say": "Ends every statement."}]),
  quiz("Which line is a complete statement?",
       ['echo "Sale";', 'echo "Sale"', 'echo "Sale":', '"Sale";echo'],
       "A statement ends with a semicolon. The others have no semicolon at the end, or a colon, or the words in the wrong order."),
  learn("Notes for people",
        "<p>A <strong>comment</strong> is a note in your code. PHP skips it. Two slashes <code>//</code> start a comment. It ends at the end of the line.</p><!--term-->"
        "<p>A <strong>block comment</strong> starts with <code>/*</code> and ends with <code>*/</code>. It can cover many lines.</p><!--term-->"
        "<p>PHP comments stay on the server. An HTML comment <code>&lt;!-- --&gt;</code> is different. It is sent, so visitors can find it.</p>",
        ["Comment", "Block comment"], image=img("php-comments", ALT["comments"]),
        code=L("<!-- HTML comment -->", "<?php", "// PHP comment", "/* Shop page", "   by Ana */", 'echo "<p>Open</p>";'),
        sent="<!-- HTML comment -->\n<p>Open</p>",
        after=ul("Try it, press Run and open <strong>HTML sent</strong>.", "The HTML comment is there. The two PHP comments are not.", "Put <code>//</code> in front of the <code>echo</code> line and run it again. The line is switched off."),
        cheat=[{"code": "// a note", "say": "A comment, to the end of the line. It is not sent."}, {"code": "/* a note\n   on two lines */", "say": "A block comment. It is not sent."}],
        remember=REM[4]),
  predict("what the page shows", L("<?php", 'echo "A";', '// echo "B";', 'echo "C";'),
          ["AC", "ABC", "A // echo B C", "Only A"],
          "Line 3 starts with //, so PHP skips it. Only A and C are sent.", sent="AC"),
  true_false("A visitor can read your PHP comments in the browser.", False,
             "PHP comments are never sent. HTML comments are sent, so do not put secrets in those."),
  fill("Complete the comments and the statement.",
       L("<?php", "[[//]] opening times", "[[/*]] Shop page", "   by Ana [[*/]]", 'echo "Open"[[;]]'), ["<!--", "-->", ":"],
       "// starts a comment on one line. /* and */ go round a block comment. The statement ends with a semicolon."),
  task("Spot the bug: something is missing",
       "<p>This page should show two paragraphs. Press <strong>Run</strong> and read the yellow box. One small sign is missing. Add it.</p>",
       L("<?php", 'echo "<p>Monday: open</p>"', 'echo "<p>Sunday: closed</p>";'), L("<?php", 'echo "<p>Monday: open</p>";', 'echo "<p>Sunday: closed</p>";'),
       "Look at the end of line 2. What is at the end of line 3?",
       RUNS, has("p", "Monday: open", "The page has the Monday paragraph", "Keep the paragraph with <code>Monday: open</code>."),
       has("p", "Sunday: closed", "The page has the Sunday paragraph", "Keep the paragraph with <code>Sunday: closed</code>.")),
  task("Your turn: tidy the code",
       "<p>Make this code easy to understand, and switch one line off:</p>"
       + ul("Add a comment with <code>//</code> on a line of its own. It must say <code>opening times</code>.", "The shop has no sale today. Put <code>//</code> in front of the Sale line. Do not delete it.")
       + "<p>The page must still show the opening times.</p>",
       L("<?php", 'echo "<p>Open 10 to 6</p>";', 'echo "<p>Sale today!</p>";'), L("<?php", "// opening times", 'echo "<p>Open 10 to 6</p>";', '// echo "<p>Sale today!</p>";'),
       "Write // opening times under the first line. Then type // at the start of the Sale line.",
       comment("A comment says opening times", "Add a line such as <code>// opening times</code>.", text="opening times"),
       comment("The Sale line is switched off with a comment", "Put <code>//</code> in front of the line that sends <code>Sale today!</code> Keep the line.", text="Sale today"),
       shows("Open 10 to 6"),
       {"type": "shows", "lacks": "Sale today", "label": "The page does not show the sale", "fail": "The page still shows the sale. Switch that line off with <code>//</code>."}, RUNS),
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "reading-an-error-message", "title": "Reading an Error Message",
 "summary": "Find a mistake fast: read the line number, see what kind of error it is, fix it and run again.",
 "steps": [
  learn("PHP tells you where to look",
        "<p>Everyone makes mistakes in code. When PHP finds one, it sends an <strong>error message</strong>. It shows on the page.</p><!--term-->"
        "<p>If PHP cannot read your code at all, you get a <strong>parse error</strong>. Then nothing on the page runs, not even the lines that are right.</p><!--term-->"
        "<p>Read the line number first. If that line looks right, check the line above it. PHP often notices a missing semicolon one line too late.</p>",
        ["Error message", "Parse error"], image=img("php-error-message", ALT["message"]),
        code=L("<?php", 'echo "<h1>Games</h1>"', 'echo "<p>Open</p>";'), sent=None, error="Parse error",
        after=ul("Try it and press Run. The message on the page says <code>on line 3</code>.", "Line 3 is right. The semicolon is missing at the end of line 2.", "The yellow box says it in plain words. Fix line 2 and run it again."),
        cheat=[{"code": "Parse error: ... on line 3", "say": "PHP cannot read the code. Look at line 3, then at line 2."}]),
  quiz("A message ends with: on line 5. Line 5 looks right. What do you do next?",
       ["Check line 4", "Delete line 5", "Check the last line of the file", "Start again with a new file"],
       "PHP often notices a mistake one line too late. A missing semicolon on line 4 is reported on line 5."),
  learn("Stop, or carry on?",
        "<p>Sometimes PHP can read your code, but a line cannot work.</p>"
        "<p>With a <strong>fatal error</strong>, PHP stops at that line. The lines above it have already run. The lines under it never run.</p><!--term-->"
        "<p>With a <strong>warning</strong>, PHP tells you that something is wrong. Then it carries on with the next line.</p><!--term-->"
        "<p>In the code below, <code>datte</code> should be <code>date</code>. PHP does not know <code>datte</code>.</p>",
        ["Fatal error", "Warning"], image=img("php-error-kinds", ALT["kinds"]),
        code=L("<?php", 'echo "<h1>Today</h1>";', 'echo datte("l");', 'echo "<p>Bye</p>";'), sent=None, error="Fatal error",
        after=ul("Try it and press Run. The heading is there, but <code>Bye</code> is not. PHP stopped at line 3.", "Change line 3 to <code>echo $day;</code> and run it again. Now you get a warning, and <code>Bye</code> is there.",
                 "<code>$day</code> is a variable. You learn about variables in Section 2."),
        cheat=[{"code": "Fatal error: ... on line 3", "say": "PHP stopped at line 3."}, {"code": "Warning: ... on line 3", "say": "Something is wrong on line 3, but PHP carried on."}],
        remember=REM[5]),
  predict("what the page shows", L("<?php", 'echo "One ";', 'echo datte("l");', 'echo "Three";'),
          ["One, then a fatal error", "One and Three, with a warning between them", "Only a parse error", "One and Three, with no error"],
          "PHP can read the code, so line 2 runs. PHP does not know datte, so it stops at line 3. Line 4 never runs.", error="Fatal error"),
  quiz("The page shows only an error message. Nothing else was sent. Which error is it most likely to be?",
       ["A parse error", "A warning", "An HTML comment", "A static page"],
       "With a parse error, PHP cannot read the code, so nothing on the page runs. After a warning, PHP carries on."),
  fill("Fix both mistakes in this code.",
       L("<?php", 'echo "<h1>Today</h1>"[[;]]', "echo [[date]](\"l\");"), ["datte", ":", "."],
       "The first statement needs a semicolon. The name of the day comes from date, with one t."),
  task("Spot the bug: two mistakes",
       "<p>This code has two mistakes. It should show a heading and the name of today.</p>"
       + ul("Press Run. Fix the first mistake.", "Press Run again. Now PHP finds the second one. Fix it too."),
       L("<?php", 'echo "<h1>Today is</h1>"', 'echo datte("l");'), L("<?php", 'echo "<h1>Today is</h1>";', 'echo date("l");'),
       "Line 2 needs a semicolon at the end. On line 3, the word is date, with one t.",
       has("h1", "Today is", "The page has the heading Today is", "Keep the heading <code>Today is</code>. Does line 2 end with a semicolon?"),
       {"type": "code_has", "pattern": "\\bdate\\s*\\(\\s*[\"']l[\"']\\s*\\)", "flags": "", "label": "PHP finds the name of today with date", "fail": "Use <code>date(\"l\")</code>, with a small letter L in the quote marks."}, RUNS),
  task("Your turn: repair and add",
       "<p>Someone left this page broken.</p>"
       + ul("Press Run and fix every mistake. There are two.", "Then add one more <code>echo</code> line at the end. It must send a paragraph with the words <code>Sunday: closed</code>."),
       L("<?php", 'echo "<h1>Our times</h1>"', 'ecko "<p>Open 10 to 6</p>";'), L("<?php", 'echo "<h1>Our times</h1>";', 'echo "<p>Open 10 to 6</p>";', 'echo "<p>Sunday: closed</p>";'),
       "Line 2 has no semicolon. Line 3 has a spelling mistake in echo.",
       has("h1", "Our times", "The page has the heading Our times", "Keep the heading <code>Our times</code>."),
       from_php("p", "Open 10 to 6", "PHP sends the paragraph Open 10 to 6", "Fix the spelling of <code>echo</code> on line 3."),
       from_php("p", "Sunday: closed", "PHP sends a new paragraph: Sunday: closed", "Add a line that uses <code>echo</code> to send <code><p>Sunday: closed</p></code>."), RUNS),
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
 "summary": "Check what you know about servers, echo, PHP tags, comments and errors. Then build the welcome page of a shop.",
 "steps": [
  learn("Section 1 review",
        "<p>Time to check what you have learned in Section 1.</p><ol><li>Answer seven quiz questions.</li><li>Fill in the gaps in two pieces of code.</li><li>Build the section project: Shop welcome page.</li></ol>"
        "<p>Look at the picture. Can you explain each step?</p>",
        image=img("php-on-the-server", ALT["server"]), remember=REM[6]),
  quiz("Where does PHP code run on a real website?",
       ["On the server", "In the browser", "On the visitor's phone", "In the search engine"],
       "PHP runs on the server, before the page is sent. In this course, a small copy of PHP runs inside your browser."),
  quiz("What does the browser get from the server?",
       ["The HTML that PHP made", "The PHP code", "The PHP code and the HTML", "Only the comments"],
       "PHP runs first and makes HTML. Only that HTML is sent to the browser."),
  true_false("HTML outside the PHP tags is sent just as it is.", True,
             "PHP only looks at the code between <?php and ?>. Everything else is sent as it is."),
  predict("which HTML is sent", L("<?php", 'echo "<p>Cat</p>";', "// a note", 'echo "<p>Dog</p>";'),
          ["Two paragraphs: Cat and Dog", "Two paragraphs with the note between them", "One paragraph: Cat", "Nothing, because of the note"],
          "PHP skips the comment, so it is not sent. The two echo lines send two paragraphs.", sent="<p>Cat</p><p>Dog</p>"),
  quiz("Which note is sent to the browser?",
       ["<!-- by Ana -->", "// by Ana", "/* by Ana */", "<?php # by Ana ?>"],
       "<!-- --> is an HTML comment. HTML is sent as it is, so visitors can find it. PHP comments are not sent."),
  quiz("PHP says: Parse error, on line 4. Line 4 is right. What is a likely mistake?",
       ["Line 3 has no semicolon", "Line 5 has no semicolon", "The page has too many comments", "The server is switched off"],
       "PHP notices a missing semicolon when it reads the next line. So check the line above."),
  quiz("Which page is static?",
       ["about.html, which is the same every time", "A page that shows the time with PHP", "A page that shows your name after you log in", "A page that shows how many games are left"],
       "A static page stays the same until someone edits the file. The other pages change, so they are dynamic."),
  fill("Complete the page.",
       L("<h1>Games</h1>", "[[<?php]]", '[[echo]] "<p>Open</p>"[[;]]', "[[?>]]", "<footer>Bye</footer>"), ["</php>", ":", "send"],
       "Start PHP, send the paragraph with echo, end the statement with a semicolon, and stop PHP before the HTML footer."),
  fill("Complete the code. The first line of PHP is a note that nobody else sees.",
       L("<?php", "[[//]] made by Ana", "echo [[\"Hello\"]];"), ["<!--", "Hello", "##"],
       "// starts a PHP comment, and text goes inside quote marks."),
  task("Project: Shop welcome page",
       "<p>Build the welcome page of Pixel Games Shop in one file, <code>index.php</code>. It needs:</p><ol>"
       "<li>The shop name, <code>Pixel Games Shop</code>, in an <code>h1</code>.</li>"
       "<li>A paragraph sent with <code>echo</code> that starts with the word <code>Welcome</code>.</li>"
       "<li>A paragraph sent with <code>echo</code> with today's opening times. It must have the word <code>Open</code> in it, such as <code>Open 10 to 6</code>.</li>"
       "<li>A PHP comment that says who made the page, such as <code>// made by Sam</code>.</li>"
       "<li>An HTML <code>footer</code> after the PHP part, such as <code>&lt;footer&gt;Thank you!&lt;/footer&gt;</code>.</li></ol>"
       "<p>Press Run after each part. <strong>Extra challenge:</strong> show the name of today with <code>date(\"l\")</code>.</p>",
       L("<h1></h1>", "<?php", "", "?>"),
       L("<h1>Pixel Games Shop</h1>", "<?php", "// made by Sam", 'echo "<p>Welcome!</p>";', 'echo "<p>Open 10 to 6</p>";', "?>", "<footer>Thank you!</footer>"),
       "Put the shop name between the h1 tags. Write the comment and the two echo lines between <?php and ?>. Write the footer on the last line.",
       has("h1", "Pixel Games Shop", "The shop name is in an h1", "Write Pixel Games Shop between <code><h1></code> and <code></h1></code>."),
       from_php("p", "Welcome", "PHP sends a welcome paragraph", "Use <code>echo</code> to send a paragraph with the word Welcome, such as <code>echo \"<p>Welcome!</p>\";</code>"),
       from_php("p", "Open", "PHP sends a paragraph with the opening times", "Use <code>echo</code> to send a paragraph with the word Open, such as <code>echo \"<p>Open 10 to 6</p>\";</code>"),
       comment("A PHP comment says who made the page", "Add a comment with the words made by and a name, such as <code>// made by Sam</code>.", pattern="made by\\W*[a-z0-9]"),
       in_html("footer", "An HTML footer comes after the PHP part", "Under the <code>?></code> line, write a footer with some words in it.", after=True), RUNS, project=True),
 ]})
set_letters(lessons, "BDACBDACDBACBDCADBC")


def long_lines(name, blocks, limit=MAX):
    for block in blocks:
        for line in block or []:
            if len(line.replace("[[", "").replace("]]", "")) > limit + (line.lstrip(" [").startswith(("for (", "foreach ("))):   # Mark allows 30 for a line such as for ($i = 1; $i <= 10; $i++) { and foreach ($games as $k => $g) {
                print("LONG", name, repr(line))


def save(name, lessons):
    """Writes a section file, without the keys that only the test script needs."""
    for l in lessons:
        long_lines(l["id"], [s.get(k) for s in l["steps"] for k in ("code", "starter", "solution")] + [body for s in l["steps"] for k in ("files", "solution_files") for body in s.get(k, {}).values()])
        cards, marks = sum(len(s.get("terms", [])) for s in l["steps"]), sum((s.get("html", "") + s.get("after", "")).count("<!--term-->") for s in l["steps"])
        assert cards == marks, f"{l['id']}: {cards} cards, {marks} markers"
    out = [{**l, "steps": [{k: v for k, v in s.items() if k not in ("sent", "error", "ended", "test_files", "visits") and v != []} for s in l["steps"]]} for l in lessons]
    (PC / name).write_text(json.dumps({"lessons": out}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(name, len(lessons), "lessons,", sum(len(l["steps"]) for l in lessons), "steps")


if __name__ == "__main__":
    save("section-1.json", lessons)
