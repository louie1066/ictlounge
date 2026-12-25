"""Builds content/php-course/notes-2.json (PHP Basic, Section 2 notes). Run: python3 scripts/make_php_notes2.py
Key word cards, alt text and Remember points come from make_php_section2.py. "sent" and "error" on an example are for scripts/test_php_course.py only."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_php_notes1 import task   # noqa: E402
from make_php_section2 import ALT, L, PC, REM, T, long_lines   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course/{name}.svg", "alt": ALT[key]}


def wrong(bad, why, right):
    return {"wrong": bad, "why": why, "right": right}


TRY = "<p>Click <strong>Try it</strong> and press Run. "

concepts = [
 {"id": "variables", "lesson": "variables", "title": "Variables",
  "intro": "<p>A <strong>variable</strong> is a name that holds a <strong>value</strong>. The name always starts with a <strong>dollar sign</strong>. Use <code>=</code> to <strong>assign</strong> a value. Then use the name on your page as many times as you like.</p>",
  "terms": terms("Variable", "Dollar sign", "Value", "Assign"),
  "steps": ["Type a dollar sign and a name, such as <code>$game</code>.", "Type <code>=</code>.", "Type the value. Put text in quote marks. Do not put a number in quote marks.", "End the line with a semicolon.", "Send the value with <code>echo $game;</code>."],
  "images": [im("php-variable-box", "box"), im("php-variable-change", "change")],
  "example": {"title": "a new value", "intro": TRY + "Which value does the page show?</p>",
              "code": L("<?php", "$stock = 5;", "echo $stock;", "$stock = 4;", "echo $stock;"), "sent": "54",
              "explain": ["Line 3 runs when <code>$stock</code> holds 5.", "Line 4 replaces the 5 with 4.", "The page shows <code>54</code>: first the 5, then the 4, with no space between them."]},
  "mistakes": [
    wrong('game = "Lava Maze";', "The dollar sign is missing, so PHP cannot read the line.", '$game = "Lava Maze";'),
    wrong("$game = Lava Maze;", "Text needs quote marks.", '$game = "Lava Maze";'),
    wrong('echo $game;\n$game = "Lava Maze";', "PHP reads from top to bottom. On the first line, $game has no value yet.", '$game = "Lava Maze";\necho $game;')],
  "remember": REM[1],
  "practice": [
    task("Easy", "Your first variable", "Put the text <code>Drum Planet</code> into <code>$game</code>. Then send <code>$game</code> to the page.", L("<?php"), L("<?php", '$game = "Drum Planet";', "echo $game;"),
         "The text is in quote marks. The variable in the <code>echo</code> line is not."),
    task("Medium", "One sold", "The shop sold one game. Add a line, so that <code>$stock</code> holds 11 and the page shows <code>11</code>. Do not change line 2.", L("<?php", "$stock = 12;", "echo $stock;"), L("<?php", "$stock = 12;", "$stock = 11;", "echo $stock;"),
         "The new line goes above the <code>echo</code> line.", "The 11 replaces the 12."),
    task("Challenge", "Three mistakes", "Fix the code. The page must show <code>Tiny Quest</code>.", L("<?php", "game = Tiny Quest;", "echo $Game;"), L("<?php", '$game = "Tiny Quest";', "echo $game;"),
         "Line 2 needs a dollar sign and quote marks.", "Line 3 needs a small letter in <code>$game</code>, as on line 2.")]},

 {"id": "naming-variables", "lesson": "naming-variables", "title": "Naming variables",
  "intro": "<p>After the <code>$</code>, a name can have letters, numbers and <code>_</code>. It cannot start with a number. Names are <strong>case-sensitive</strong>. For two words, use <strong>snake_case</strong> or <strong>camelCase</strong>.</p>",
  "terms": terms("Variable name", "Case-sensitive", "snake_case", "camelCase"),
  "steps": ["Ask yourself: what does the variable hold?", "Choose one or two short words that say it.", "Start with <code>$</code> and a letter.", "Put <code>_</code> between two words.", "Use exactly the same name on every line."],
  "images": [im("php-variable-names", "names"), im("php-name-styles", "styles")],
  "example": {"title": "two variables that look the same", "intro": TRY + "Look at the capital letter.</p>",
              "code": L("<?php", "$price = 5;", "$Price = 9;", "echo $price;"), "sent": "5",
              "explain": ["<code>$price</code> and <code>$Price</code> are two variables.", "This is hard to read. Do not use two names that differ only in a capital letter."]},
  "mistakes": [
    wrong("$2game = \"Frost Dash\";", "A name cannot start with a number.", "$game2 = \"Frost Dash\";"),
    wrong("$game-price = 5;", "PHP reads the hyphen as a minus sign.", "$game_price = 5;"),
    wrong("$Stock = 3;\necho $stock;", "The capital S makes it a different variable, so $stock has no value.", "$stock = 3;\necho $stock;")],
  "remember": REM[2],
  "practice": [
    task("Easy", "Fix the name", "PHP does not accept the name on line 2. Change it to <code>$game_1</code> on both lines.", L("<?php", '$1game = "Frost Dash";', "echo $1game;"), L("<?php", '$game_1 = "Frost Dash";', "echo $game_1;"),
         "A number is fine, but not at the start of the name."),
    task("Medium", "Say what it holds", "Change <code>$x</code> to <code>$box_price</code> on every line. The page stays the same.", L("<?php", "$x = 24.99;", "echo $x;"), L("<?php", "$box_price = 24.99;", "echo $box_price;"),
         "The name now says what the number means."),
    task("Challenge", "Same style everywhere", "This code mixes two styles, so it does not work. Use snake_case everywhere. The page must show <code>Lava Maze</code>.", L("<?php", '$gameTitle = "Lava Maze";', "echo $game_title;"), L("<?php", '$game_title = "Lava Maze";', "echo $game_title;"),
         "<code>$gameTitle</code> and <code>$game_title</code> are two different variables.")]},

 {"id": "joining-text", "lesson": "joining-text", "title": "Joining text with the dot",
  "intro": "<p>The <strong>dot</strong> <code>.</code> joins two pieces of text. The computing word is <strong>concatenate</strong>. The dot adds no <strong>space</strong>, so put the space inside the quote marks.</p>",
  "terms": terms("Dot", "Concatenate", "Space"),
  "steps": ["Write the first piece.", "Type a dot <code>.</code>.", "Write the next piece. Text goes in quote marks, and variables do not.", "Put any spaces inside the quote marks.", "Press Run and check the spaces."],
  "images": [im("php-join-dot", "dot"), im("php-join-space", "space")],
  "example": {"title": "a paragraph with a price", "intro": TRY + "Then open <strong>HTML sent</strong>.</p>",
              "code": L("<?php", "$price = 9.99;", 'echo "<p>Only " . $price;', 'echo " today</p>";'), "sent": "<p>Only 9.99 today</p>",
              "explain": ["The dot joins the text and the number.", "There is a space after <code>Only</code> and a space before <code>today</code>. Both are inside quote marks."]},
  "mistakes": [
    wrong('echo $game + " is new";', "The + sign is for numbers. PHP stops with a fatal error.", 'echo $game . " is new";'),
    wrong('echo $game " is new";', "The dot is missing between the two pieces.", 'echo $game . " is new";'),
    wrong('echo $game . "is new";', "There is no space before is, so the words stick together.", 'echo $game . " is new";')],
  "remember": REM[3],
  "practice": [
    task("Easy", "Say it is new", "Use a dot to send <code>Rocket Maze is new</code>. Use <code>$game</code> for the name.", L("<?php", '$game = "Rocket Maze";'), L("<?php", '$game = "Rocket Maze";', 'echo $game . " is new";'),
         "The space is inside the quote marks, before <code>is</code>."),
    task("Medium", "First name, last name", "Join the two names with a space between them. The page must show <code>Ana Lopez</code>.", L("<?php", '$first = "Ana";', '$last = "Lopez";', "echo $first . $last;"), L("<?php", '$first = "Ana";', '$last = "Lopez";', 'echo $first . " " . $last;'),
         "A space in quote marks, <code>\" \"</code>, is a piece of text too."),
    task("Challenge", "Build the heading", "Send <code>&lt;h2&gt;Star Tiles&lt;/h2&gt;</code>. Use dots to join the tags and <code>$game</code>. You can use two <code>echo</code> lines.", L("<?php", '$game = "Star Tiles";'), L("<?php", '$game = "Star Tiles";', 'echo "<h2>" . $game;', 'echo "</h2>";'),
         "HTML tags are text, so they go in quote marks.", "Open HTML sent to check the closing tag.")]},

 {"id": "double-and-single-quotes", "lesson": "double-and-single-quotes", "title": "Double and single quotes",
  "intro": "<p>In <strong>double quotes</strong>, PHP puts in the value of a variable. In <strong>single quotes</strong>, it sends the name. <strong>Curly braces</strong> show where the name ends. To <strong>escape</strong> a quote mark, put <code>\\</code> before it.</p>",
  "terms": terms("Double quotes", "Single quotes", "Curly braces", "Escape"),
  "steps": ["Is there a variable in the text? Use double quotes.", "Write the variable in the text, with its dollar sign.", "Does a letter follow the name at once? Put curly braces round the variable.", "Do you need a double quote mark in the text? Write <code>\\\"</code>.", "End the text with the same quote mark that started it."],
  "images": [im("php-quotes", "quotes"), im("php-curly-braces", "braces")],
  "example": {"title": "two kinds, two results", "intro": TRY + "Which paragraph has the number?</p>",
              "code": L("<?php", "$stock = 3;", 'echo "<p>$stock left</p>";', "echo '<p>$stock left</p>';"), "sent": "<p>3 left</p><p>$stock left</p>",
              "explain": ["Line 3 has double quotes, so it sends the value.", "Line 4 has single quotes, so it sends the name."]},
  "mistakes": [
    wrong("echo 'Play $game';", "Single quotes send the name, not the value.", 'echo "Play $game";'),
    wrong('echo "Two $items";', "PHP looks for a variable called $items. The name is $item.", 'echo "Two {$item}s";'),
    wrong('echo "<p class="new">Hi</p>";', "The second quote mark ends the text too early. Use single ones for the class.", "echo \"<p class='new'>Hi</p>\";")],
  "remember": REM[4],
  "practice": [
    task("Easy", "Show the value", "Change the quote marks, so the page shows <code>Welcome, Sam!</code>", L("<?php", '$name = "Sam";', "echo 'Welcome, $name!';"), L("<?php", '$name = "Sam";', 'echo "Welcome, $name!";'),
         "PHP looks for variables only in double quotes."),
    task("Medium", "No more dots", "Send the same paragraph with one text in double quotes, and no dots.", L("<?php", '$game = "Frost Jump";', 'echo "<p>" . $game . "</p>";'), L("<?php", '$game = "Frost Jump";', 'echo "<p>$game</p>";'),
         "Both ways send the same HTML. Use the one that is easier to read."),
    task("Challenge", "Many players", "<code>$word</code> holds <code>player</code>. Use it to send <code>4 players</code>, with one text in double quotes.", L("<?php", '$word = "player";'), L("<?php", '$word = "player";', 'echo "4 {$word}s";'),
         "The curly braces show that the name is <code>$word</code>, not <code>$words</code>.")]},

 {"id": "the-short-echo", "lesson": "the-short-echo", "title": "The short echo",
  "intro": "<p>The <strong>short echo</strong> <code>&lt;?= $game ?&gt;</code> sends one value in the middle of your HTML. An HTML page with gaps like this is a <strong>template</strong>. Get the values ready at the top, and put the HTML below.</p>",
  "terms": terms("Short echo", "Template"),
  "steps": ["Start PHP at the top of the file and set your variables.", "Stop PHP with <code class=\"pc-nb\">?&gt;</code>.", "Write the HTML.", "Where a value must go, type <code>&lt;?= $name ?&gt;</code>.", "Open HTML sent and check that each gap is filled."],
  "images": [im("php-short-echo", "short"), im("php-template", "template")],
  "example": {"title": "one template, any game", "intro": TRY + "Then change lines 2 and 3 to another game.</p>",
              "code": L("<?php", '$game = "Bubble Tower";', "$price = 7.99;", "?>", "<h2><?= $game ?></h2>", "<p>Price: <?= $price ?></p>"), "sent": "<h2>Bubble Tower</h2>\n<p>Price: 7.99</p>",
              "explain": ["The PHP part at the top sends nothing. It only gets the values ready.", "Each short echo sends one value.", "The HTML never changes, only the values."]},
  "mistakes": [
    wrong("<h2>$game</h2>", "In HTML, $game is only text. Visitors see the name.", "<h2><?= $game ?></h2>"),
    wrong("<h2><?= echo $game ?></h2>", "The short echo already means echo.", "<h2><?= $game ?></h2>"),
    wrong("<h2><?= $game </h2>", "The closing tag is missing, so PHP tries to read the HTML.", "<h2><?= $game ?></h2>")],
  "remember": REM[5],
  "practice": [
    task("Easy", "Make it short", "Change the PHP in the heading to a short echo.", L("<?php", '$game = "Lava Maze";', "?>", "<h2>", "<?php echo $game; ?>", "</h2>"), L("<?php", '$game = "Lava Maze";', "?>", "<h2>", "<?= $game ?>", "</h2>"),
         "The page is the same. The code is shorter."),
    task("Medium", "Fill the gap", "The paragraph shows <code>$stock</code>. Make it show the number.", L("<?php", "$stock = 28;", "?>", "<p>In stock: $stock</p>"), L("<?php", "$stock = 28;", "?>", "<p>In stock:", "<?= $stock ?></p>"),
         "You can put the short echo on a line of its own. The browser shows a line break as a space."),
    task("Challenge", "A page title", "Use <code>$game</code> two times: in the <code>h1</code> and in the paragraph, so it says <code>Buy Tiny Quest today</code>.", L("<?php", '$game = "Tiny Quest";', "?>", "<h1></h1>", "<p>Buy today</p>"), L("<?php", '$game = "Tiny Quest";', "?>", "<h1><?= $game ?></h1>", "<p>Buy <?= $game ?> today</p>"),
         "Now you change the name in one place, and the page changes in two.")]},

 {"id": "text-functions", "lesson": "text-functions", "title": "Text functions",
  "intro": "<p>A <strong>function</strong> is a ready-made command. Put its <strong>argument</strong> in the brackets. <code>strlen</code> counts, <code>strtoupper</code> makes capitals, <code>trim</code> removes spaces from both ends, and <code>str_replace</code> swaps text. Each one gives back a new value.</p>",
  "terms": terms("Function", "Argument", "strlen", "strtoupper", "str_replace", "trim"),
  "steps": ["Choose the function.", "Type its name and open the bracket.", "Type the argument. If there are more, put commas between them.", "Close the bracket.", "Send the result with <code>echo</code>, or keep it: <code>$t = trim($t);</code>."],
  "images": [im("php-function-parts", "function"), im("php-text-functions", "four")],
  "example": {"title": "tidy, then count", "intro": TRY + "The first number is the length with the extra spaces.</p>",
              "code": L("<?php", '$name = "  Ana ";', 'echo strlen($name) . " ";', "$name = trim($name);", 'echo strlen($name) . " ";', "echo strtoupper($name);"), "sent": "6 3 ANA",
              "explain": ["Two spaces, three letters and one space make 6 characters.", "Line 4 keeps the trimmed text, so line 5 counts 3.", "<code>strtoupper</code> gives back <code>ANA</code>. <code>$name</code> still holds <code>Ana</code>."]},
  "mistakes": [
    wrong("trim($name);\necho $name;", "trim gives back a new value, but nobody keeps it.", "$name = trim($name);\necho $name;"),
    wrong('echo "strlen($name)";', "PHP does not run a function inside quote marks.", "echo strlen($name);"),
    wrong('str_replace("a", "b");', "The third argument is missing. PHP needs the text to search.", 'str_replace("a", "b", $t);')],
  "remember": REM[6],
  "practice": [
    task("Easy", "Shout it", "Send <code>$word</code> in capital letters.", L("<?php", '$word = "sale";', "echo $word;"), L("<?php", '$word = "sale";', "echo strtoupper($word);"),
         "The variable is the argument, so it goes in the brackets."),
    task("Medium", "How long?", "Trim <code>$code</code> and keep the result. Then send its length. The page must show <code>5</code>.", L("<?php", '$code = "  AB123 ";', "echo strlen($code);"), L("<?php", '$code = "  AB123 ";', "$code = trim($code);", "echo strlen($code);"),
         "Before you trim it, the length is 8."),
    task("Challenge", "File name", "Swap each space in <code>$game</code> for a hyphen, and send <code>Star-Tiles-2.png</code>.", L("<?php", '$game = "Star Tiles 2";'), L("<?php", '$game = "Star Tiles 2";', '$f = str_replace(', '  " ", "-", $game', ");", 'echo $f . ".png";'),
         "<code>str_replace</code> swaps every space it finds, not only the first one.", "You can write the three arguments on a line of their own.")]},
]

notes = {"title": "Section 2 notes: Variables and Text",
         "summary": "Step-by-step notes for Section 2: variables and their names, joining text with the dot, double and single quotes, the short echo and text functions, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        long_lines(c["id"], [c["example"]["code"]] + [t[k] for t in c["practice"] for k in ("starter", "solution")] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error")}} for c in concepts]}
    (PC / "notes-2.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-2.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
