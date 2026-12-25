"""Builds content/php-course/notes-1.json (PHP Basic, Section 1 notes). Run: python3 scripts/make_php_notes1.py
Key word cards, alt text and Remember points come from make_php_section1.py. "sent" and "error" on an example are for scripts/test_php_course.py only."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_php_section1 import ALT, L, PC, REM, T, long_lines   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"].replace("&", "&amp;"), **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course/{name}.svg", "alt": ALT[key]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def task(level, title, text, starter, solution, *explain):
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": starter, "solution": solution, "explain": pts(*explain)}


concepts = [
 {"id": "what-a-server-does", "lesson": "what-a-server-does", "title": "What a server does",
  "intro": "<p>A web page comes from a <strong>server</strong>, a computer that sends pages to people who ask. Your <strong>browser</strong> asks with a <strong>request</strong>. The server answers with a <strong>response</strong>, most often the HTML of a page. <strong>PHP</strong> runs on the server. It builds the page before the page is sent.</p>",
  "terms": terms("Server", "Browser", "Request", "Response", "PHP"),
  "steps": ["You open a page or press a link.", "The browser sends a request to the server.", "The server runs the PHP code in the page. The code makes HTML.", "The server sends the HTML back.", "The browser shows the page."],
  "images": [im("php-request-response", "request"), im("php-on-the-server", "server")],
  "example": {"title": "PHP builds a part of the page", "intro": "<p>Click <strong>Try it</strong> and press Run. Look at <strong>Page</strong>, then at <strong>HTML sent</strong>.</p>",
              "code": L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "Welcome to our shop!";', "?>"), "sent": "<h1>Pixel Games Shop</h1>\nWelcome to our shop!",
              "explain": ["The heading is HTML, so it is sent as it is.", "PHP runs the <code>echo</code> line and sends the words.", "HTML sent has no PHP code in it."]},
  "mistakes": [
    {"wrong": "Double-click index.php\nto open it", "why": "The browser cannot run PHP. On your own computer, a PHP file needs a server program. In this course, press Run.", "right": "Press ▶ Run"},
    {"wrong": "<!-- password: cat123 -->", "why": "Everything in the HTML is sent, so visitors can read it. Never put a secret in HTML.", "right": "Keep secrets out of the HTML"}],
  "remember": REM[1],
  "practice": [
    task("Easy", "New shop name", "Change the heading to <code>Pixel Games Shop</code>.", L("<h1>My shop</h1>", "<?php", 'echo "Hello!";', "?>"), L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "Hello!";', "?>"),
         "The heading is normal HTML.", "Nothing else needs to change."),
    task("Medium", "New words from PHP", "Change the words that PHP sends to <code>Games for all ages</code>.", L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "Hello!";', "?>"), L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "Games for all ages";', "?>"),
         "The words after <code>echo</code> are inside quote marks.", "Keep the quote marks and the semicolon."),
    task("Challenge", "HTML or PHP?", "Move the word <code>Welcome!</code> from the HTML paragraph into PHP. The page must look almost the same.", L("<h1>Pixel Games Shop</h1>", "<p>Welcome!</p>"), L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "<p>Welcome!</p>";', "?>"),
         "Now PHP makes the paragraph on the server.", "The browser still gets the same HTML, so visitors see no difference.")]},

 {"id": "your-first-php", "lesson": "your-first-php", "title": "Your first PHP",
  "intro": "<p>PHP code starts with a <strong>PHP tag</strong>, <code>&lt;?php</code>. The word <code>echo</code> sends <strong>text</strong> to the page. Text goes inside quote marks. After Run, <strong>Page</strong> shows how it looks, and <strong>HTML sent</strong> shows what the browser gets.</p>",
  "terms": terms("PHP tags", "echo", "Text", "HTML sent"),
  "steps": ["Type <code>&lt;?php</code> on the first line.", "On the next line, type <code>echo</code> and a space.", "Type your words inside quote marks.", "End the line with a semicolon <code>;</code>.", "Press Run."],
  "images": [im("php-first-line", "first"), im("php-page-and-sent", "sent")],
  "example": {"title": "two words, one line", "intro": "<p>Click <strong>Try it</strong> and press Run. Then delete the space after Pixel and run it again.</p>",
              "code": L("<?php", 'echo "Pixel ";', 'echo "Games";'), "sent": "Pixel Games",
              "explain": ["Each <code>echo</code> sends its own text.", "PHP adds no space and no new line. The space is inside the quote marks."]},
  "mistakes": [
    {"wrong": "echo \"Hello\";", "why": "There is no <?php tag, so PHP never starts. The page shows the code itself.", "right": "<?php\necho \"Hello\";"},
    {"wrong": "<?php\necho Hello;", "why": "Hello has no quote marks, so PHP does not know that it is text.", "right": "<?php\necho \"Hello\";"},
    {"wrong": "<?php\necho \"Hello';", "why": "The text starts with \" but ends with '. Use the same quote mark at both ends.", "right": "<?php\necho \"Hello\";"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "Say hello", "Send the words <code>Hello, players!</code> to the page.", L("<?php"), L("<?php", 'echo "Hello, players!";'), "The comma and the exclamation mark are part of the text."),
    task("Medium", "Mind the gap", "The page shows <code>StarRacer</code>. Make it show <code>Star Racer</code>, with a space.", L("<?php", 'echo "Star";', 'echo "Racer";'), L("<?php", 'echo "Star ";', 'echo "Racer";'),
         "Put the space inside the quote marks.", "You can also put it before Racer."),
    task("Challenge", "Three mistakes", "Fix the code. It must show <code>Maze Cat is new</code>.", L("<php", "echo Maze Cat ;", 'print it "is new";'), L("<?php", 'echo "Maze Cat ";', 'echo "is new";'),
         "Line 1 needs a question mark.", "Line 2 needs quote marks round the text.", "Line 3 needs the word <code>echo</code>.")]},

 {"id": "php-inside-html", "lesson": "php-inside-html", "title": "PHP inside HTML",
  "intro": "<p>A page with PHP in it has a name that ends in .php, such as <strong>index.php</strong>. Write normal HTML in it. Start PHP where you need it, and stop it with the <strong>closing tag</strong> <code class=\"pc-nb\">?&gt;</code>. A <strong>static page</strong> is the same every time. A <strong>dynamic page</strong> is built by PHP each time someone asks for it.</p>",
  "terms": terms("index.php", "Closing tag", "Static page", "Dynamic page"),
  "steps": ["Write the HTML at the top of the page.", "Start PHP with <code>&lt;?php</code>.", "Send HTML with <code>echo</code>. Put the tags inside the quote marks.", "Stop PHP with <code class=\"pc-nb\">?&gt;</code>.", "Carry on with HTML."],
  "images": [im("php-inside-html", "inside"), im("php-static-dynamic", "dynamic")],
  "example": {"title": "start PHP two times", "intro": "<p>Click <strong>Try it</strong>, press Run and open <strong>HTML sent</strong>. PHP starts and stops two times in this file.</p>",
              "code": L("<h1>Pixel Games Shop</h1>", "<?php", 'echo "<p>Welcome!</p>";', "?>", "<h2>Today</h2>", "<?php", 'echo date("l");', "?>"),
              "explain": ["The two headings are HTML.", "<code>date(\"l\")</code> gives the name of the day. It is a small letter L.",
                          "Some tags share one line, because PHP removes the line break straight after <code class=\"pc-nb\">?&gt;</code>. The page looks the same."]},
  "mistakes": [
    {"wrong": "<?php\necho \"Hi\";\n<p>Bye</p>", "why": "PHP is still running when it gets to the paragraph, and it cannot read HTML. Stop PHP first.", "right": "<?php\necho \"Hi\";\n?>\n<p>Bye</p>"},
    {"wrong": "<?php\n<p>Hello</p>\n?>", "why": "Inside PHP you cannot type HTML on its own. Send it with echo.", "right": "<?php\necho \"<p>Hello</p>\";\n?>"},
    {"wrong": "page.html\nwith PHP code in it", "why": "Most servers run PHP only in files that end in .php.", "right": "page.php"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Send a heading", "Use <code>echo</code> to send the heading <code>&lt;h1&gt;Games&lt;/h1&gt;</code>.", L("<?php"), L("<?php", 'echo "<h1>Games</h1>";'), "The tags are inside the quote marks, with the text."),
    task("Medium", "Stop in time", "Add the missing line, so the page shows both paragraphs.", L("<?php", 'echo "<p>From PHP</p>";', "<p>From HTML</p>"), L("<?php", 'echo "<p>From PHP</p>";', "?>", "<p>From HTML</p>"), "The closing tag stops PHP before the HTML paragraph."),
    task("Challenge", "Today's page", "Make a page with the HTML heading <code>Today</code>, then the name of the day from PHP, then an HTML paragraph <code>Have fun!</code>", L("<h1>Today</h1>"), L("<h1>Today</h1>", "<?php", 'echo date("l");', "?>", "<p>Have fun!</p>"),
         "This is a dynamic page. It changes every day.")]},

 {"id": "semicolons-and-comments", "lesson": "semicolons-and-comments", "title": "Semicolons and comments",
  "intro": "<p>One instruction for PHP is a <strong>statement</strong>. It ends with a <strong>semicolon</strong>. A <strong>comment</strong> is a note for people, and PHP skips it. Use <code>//</code> for one line. Use a <strong>block comment</strong>, <code>/* */</code>, for many lines.</p>",
  "terms": terms("Statement", "Semicolon", "Comment", "Block comment"),
  "steps": ["Write one statement on each line.", "End each statement with <code>;</code>.", "Write a short comment above code that needs a note.", "To switch a line off, put <code>//</code> in front of it.", "Delete the <code>//</code> to switch it on again."],
  "images": [im("php-semicolons", "semicolon"), im("php-comments", "comments")],
  "example": {"title": "notes that visitors never see", "intro": "<p>Click <strong>Try it</strong>, press Run and open <strong>HTML sent</strong>. Can you find the comments?</p>",
              "code": L("<?php", "/* Welcome page", "   by Ana */", 'echo "<p>Open</p>";', "// no sale today", '// echo "<p>Sale</p>";'), "sent": "<p>Open</p>",
              "explain": ["The block comment covers lines 2 and 3.", "Line 6 is switched off, so there is no Sale paragraph.", "HTML sent has no PHP comments in it."]},
  "mistakes": [
    {"wrong": "echo \"A\"\necho \"B\";", "why": "The first statement has no semicolon. PHP reports the mistake on the next line.", "right": "echo \"A\";\necho \"B\";"},
    {"wrong": "/* a long note\necho \"Hi\";", "why": "The block comment never ends, so PHP skips the rest of the code.", "right": "/* a long note */\necho \"Hi\";"},
    {"wrong": "<!-- staff only: 1234 -->", "why": "HTML comments are sent to every visitor. A PHP comment is not.", "right": "// a note for the team"}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Add a note", "Add the comment <code>welcome text</code> above the <code>echo</code> line.", L("<?php", 'echo "<p>Hello!</p>";'), L("<?php", "// welcome text", 'echo "<p>Hello!</p>";'), "The page does not change, because PHP skips the comment."),
    task("Medium", "Switch it off", "Switch off the line about the sale. Do not delete it.", L("<?php", 'echo "<p>New games</p>";', 'echo "<p>Big sale</p>";'), L("<?php", 'echo "<p>New games</p>";', '// echo "<p>Big sale</p>";'), "Two slashes turn the line into a comment.", "You can switch it on again later."),
    task("Challenge", "Secret note", "The HTML comment is sent to visitors. Turn it into a PHP comment inside the PHP part.", L("<!-- call Ana about price -->", "<?php", 'echo "<p>Maze Cat</p>";'), L("<?php", "// call Ana about price", 'echo "<p>Maze Cat</p>";'),
         "Open HTML sent to check. The note is gone.")]},

 {"id": "reading-an-error-message", "lesson": "reading-an-error-message", "title": "Reading an error message",
  "intro": "<p>An <strong>error message</strong> says what went wrong and on which line. A <strong>parse error</strong> means that PHP cannot read the code, so nothing runs. A <strong>fatal error</strong> stops PHP at one line. After a <strong>warning</strong>, PHP carries on.</p>",
  "terms": terms("Error message", "Parse error", "Fatal error", "Warning"),
  "steps": ["Read the line number at the end of the message.", "Look at that line. Is the spelling right? Are the quote marks there?", "If the line looks right, look at the line above it. Is there a semicolon?", "Fix one mistake.", "Press Run again."],
  "images": [im("php-error-message", "message"), im("php-error-kinds", "kinds")],
  "example": {"title": "PHP stops at line 3", "intro": "<p>Click <strong>Try it</strong> and press Run. Read the message, then fix the spelling of <code>datte</code>.</p>",
              "code": L("<?php", 'echo "<h1>Today</h1>";', 'echo datte("l");', 'echo "<p>Bye</p>";'), "error": "Fatal error",
              "explain": ["Line 2 runs, so the heading is there.", "PHP does not know <code>datte</code>. It stops at line 3.", "Line 4 never runs."]},
  "mistakes": [
    {"wrong": "Fix five things at once", "why": "One mistake can hide another. Fix one, then let PHP check again.", "right": "Fix one mistake, then Run"},
    {"wrong": "Look only at the line\nin the message", "why": "PHP often notices a missing semicolon on the next line.", "right": "Look at the line above too"}],
  "remember": REM[5],
  "practice": [
    task("Easy", "One small sign", "Press Run, read the message and fix the code.", L("<?php", 'echo "<p>Star Racer</p>"', 'echo "<p>Maze Cat</p>";'), L("<?php", 'echo "<p>Star Racer</p>";', 'echo "<p>Maze Cat</p>";'),
         "The message says line 3, but the semicolon is missing on line 2."),
    task("Medium", "A spelling mistake", "Press Run, read the message and fix the code. The page must show the name of today.", L("<?php", 'echo "<h1>Today</h1>";', 'echo daet("l");'), L("<?php", 'echo "<h1>Today</h1>";', 'echo date("l");'),
         "This is a fatal error. The heading was sent before PHP stopped."),
    task("Challenge", "Three to find", "Fix three mistakes. The page must show a heading and two paragraphs.", L("<?php", 'echo "<h1>Games</h1>"', 'echo "<p>Maze Cat</p>;', 'ecko "<p>Drum Planet</p>";'), L("<?php", 'echo "<h1>Games</h1>";', 'echo "<p>Maze Cat</p>";', 'echo "<p>Drum Planet</p>";'),
         "Line 2 has no semicolon.", "Line 3 has no closing quote mark.", "Line 4 has a spelling mistake in <code>echo</code>.")]},
]

notes = {"title": "Section 1 notes: Meet PHP",
         "summary": "Step-by-step notes for Section 1: servers and browsers, echo, PHP inside HTML, semicolons, comments and error messages, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        long_lines(c["id"], [c["example"]["code"]] + [t[k] for t in c["practice"] for k in ("starter", "solution")] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error")}} for c in concepts]}
    (PC / "notes-1.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-1.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
