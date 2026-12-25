"""Builds content/php-course/notes-7.json (PHP Basic, Section 7 notes). Run: python3 scripts/make_php_notes7.py
Key word cards, alt text and Remember points come from make_php_section7.py. "sent" and "error" on an example are for scripts/test_php_course.py only.
"files" and "solution_files" hold the other files of an example or a task, such as header.php."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_php_notes1 import task   # noqa: E402
from make_php_section7 import ALT, HALF, HEAD, L, PC, REM, T, TOOLS, long_lines   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course/{name}.svg", "alt": ALT[key]}


def wrong(bad, why, right):
    return {"wrong": bad, "why": why, "right": right}


TRY = "<p>Click <strong>Try it</strong> and press Run. "

concepts = [
 {"id": "make-a-function", "lesson": "make-a-function", "title": "Make a function",
  "intro": "<p>A function is a block of code with a name. You make it once with the word <strong>function</strong>. To run it, you <strong>call</strong> it: write its name and round brackets.</p>",
  "terms": terms("function", "Call"),
  "steps": ["Write <code>function</code> and a name that says what it does.", "Write round brackets, and open a block with a curly brace.", "Put the code in the block, and close the curly brace.", "Call the function: <code>welcome();</code>", "Call it again in every place where you need it."],
  "images": [im("php-make-and-call", "call")],
  "example": {"title": "a line between two parts", "intro": TRY + "Then change the stars in one place.</p>",
              "code": L("<?php", "function stars() {", '  echo "<p>* * * * *</p>";', "}", "stars();", 'echo "<h1>Game Night</h1>";', "stars();"), "sent": "<p>* * * * *</p><h1>Game Night</h1><p>* * * * *</p>",
              "explain": ["Lines 2 to 4 make the function. They show nothing yet.", "Each <code>stars();</code> runs the block once."]},
  "mistakes": [
    wrong("function hi {\n  echo \"Hi\";\n}", "The round brackets are missing. A function always needs them.", "function hi() {\n  echo \"Hi\";\n}"),
    wrong("hi;", "A call needs round brackets.", "hi();"),
    wrong("function $hi() { }", "The name of a function has no dollar sign.", "function hi() { }")],
  "remember": REM[1],
  "practice": [
    task("Easy", "Call it three times", "Show the word <code>Hip!</code> three times. The function is ready.", L("<?php", "function hip() {", '  echo "Hip! ";', "}"), L("<?php", "function hip() {", '  echo "Hip! ";', "}", "hip();", "hip();", "hip();"),
         "Three calls run the block three times."),
    task("Medium", "Make your own", "Make a function <code>bye</code> that sends the paragraph <code>See you!</code> Then call it.", L("<?php"), L("<?php", "function bye() {", '  echo "<p>See you!</p>";', "}", "bye();"),
         "Did the page stay empty? Then you forgot the call."),
    task("Challenge", "A function in a loop", "Make a function <code>row</code> that sends five stars and <code>&lt;br&gt;</code>. Call it in a loop, so that the page shows four rows.", L("<?php"),
         L("<?php", "function row() {", '  echo "*****<br>";', "}", "for ($i = 1; $i <= 4; $i++) {", "  row();", "}"),
         "The function is outside the loop. Only the call is inside it.")]},

 {"id": "parameters", "lesson": "parameters", "title": "Parameters",
  "intro": "<p>A <strong>parameter</strong> is a variable in the brackets of a function. Each call gives it a value. So one function can do the same job for many different things.</p>",
  "terms": terms("Parameter", "Local variable"),
  "steps": ["Decide what changes from one call to the next.", "Write a parameter for it in the brackets: <code>function hi($name) {</code>", "Use the parameter in the block.", "Put the value in the brackets of the call: <code>hi(\"Ana\");</code>", "For more than one, put commas between them, and keep the same order."],
  "images": [im("php-parameter", "param"), im("php-values-in-order", "order"), im("php-local-variable", "local")],
  "example": {"title": "a message for each player", "intro": TRY + "Then add a third player.</p>",
              "code": L("<?php", "function score($who, $pts) {", '  echo "<p>$who: $pts</p>";', "}", 'score("Ana", 12);', 'score("Ben", 9);'), "sent": "<p>Ana: 12</p><p>Ben: 9</p>",
              "explain": ["In the first call, <code>$who</code> is Ana and <code>$pts</code> is 12.", "The names <code>$who</code> and <code>$pts</code> work only inside the function."]},
  "mistakes": [
    wrong("function hi(name) { }", "A parameter is a variable, so it needs a dollar sign.", "function hi($name) { }"),
    wrong("function add($a $b) { }", "There is no comma between the parameters.", "function add($a, $b) { }"),
    wrong("$shop = \"Pixel\";\nfunction sign() {\n  echo $shop;\n}", "The function cannot see a variable of the page.", "function sign($shop) {\n  echo $shop;\n}\nsign(\"Pixel\");")],
  "remember": REM[2],
  "practice": [
    task("Easy", "Say hello to a friend", "Call the function with the name <code>Kai</code>.", L("<?php", "function hi($name) {", '  echo "Hello, $name!";', "}"), L("<?php", "function hi($name) {", '  echo "Hello, $name!";', "}", 'hi("Kai");'),
         "The name is text, so it needs quote marks."),
    task("Medium", "Headings of every size", "Make a function <code>head</code> with two parameters: a text and a size from 1 to 6. <code>head(\"Games\", 2)</code> sends <code>&lt;h2&gt;Games&lt;/h2&gt;</code>. Call it for sizes 2 and 4.", L("<?php"),
         L("<?php", "function head($t, $n) {", '  echo "<h$n>$t</h$n>";', "}", 'head("Games", 2);', 'head("New games", 4);'),
         "The number goes in the opening tag and in the closing tag."),
    task("Challenge", "A bar chart", "Make a function <code>bar</code> that gets a name and a number, and sends the name with that many stars. Use it for every item of <code>$poll</code>. Hint: <code>str_repeat(\"*\", 3)</code> gives three stars.", L("<?php", "$poll = [", '  "Maze" => 5, "Race" => 3,', "];"),
         L("<?php", "$poll = [", '  "Maze" => 5, "Race" => 3,', "];", "function bar($name, $n) {", '  $bar = str_repeat("*", $n);', '  echo "<p>$name $bar</p>";', "}", "foreach ($poll as $k => $v) {", "  bar($k, $v);", "}"),
         "The loop gives a new key and value to the function each time.")]},

 {"id": "return-a-value", "lesson": "return-a-value", "title": "Return a value",
  "intro": "<p>With <strong>return</strong>, a function gives its answer back to the line that called it. You can store this <strong>return value</strong>, show it, or use it in a sum or in an <code>if</code>.</p>",
  "terms": terms("return", "Return value"),
  "steps": ["Work out the answer in the function.", "Send it back: <code>return $answer;</code>", "Store the answer: <code>$new = half(20);</code>", "Or show it at once: <code>echo half(20);</code>", "For two different answers, use <code>if</code> with a <code>return</code> in it, and another <code>return</code> below."],
  "images": [im("php-return-value", "return"), im("php-echo-or-return", "echo")],
  "example": {"title": "pass or fail", "intro": TRY + "Then try the marks 50 and 49.</p>",
              "code": L("<?php", "function result($mark) {", "  if ($mark >= 50) {", '    return "pass";', "  }", '  return "try again";', "}", "$r = result(72);", 'echo "Your result: $r";'), "sent": "Your result: pass",
              "explain": ["72 is more than 50, so the function ends at the first <code>return</code>.", "The answer goes into <code>$r</code>, and then into the text."]},
  "mistakes": [
    wrong("function half($p) {\n  $p / 2;\n}", "The answer is worked out, but it is not sent back.", "function half($p) {\n  return $p / 2;\n}"),
    wrong("half(20);", "The answer comes back, but nobody uses it.", "echo half(20);"),
    wrong('echo "Now half(20)";', "PHP does not call a function inside quote marks.", '$x = half(20);\necho "Now $x";')],
  "remember": REM[3],
  "practice": [
    task("Easy", "Show the answer", "Use the function to show half of 90.", L("<?php", *HALF), L("<?php", *HALF, "echo half(90);"),
         "The page shows 45."),
    task("Medium", "The area of a room", "Make a function <code>area</code> that returns the length times the width. Show the area of both rooms together: 4 by 5 and 3 by 6.", L("<?php"),
         L("<?php", "function area($a, $b) {", "  return $a * $b;", "}", "$a = area(4, 5);", "$b = area(3, 6);", "echo $a + $b;"),
         "20 + 18 is 38. With <code>echo</code> in the function, you could not add the answers."),
    task("Challenge", "Even or odd", "Make a function <code>is_even</code> that returns <code>true</code> or <code>false</code>. Use it to show only the even numbers in the list.", L("<?php", "$list = [7, 12, 4, 9, 30];"),
         L("<?php", "$list = [7, 12, 4, 9, 30];", "function is_even($n) {", "  return $n % 2 === 0;", "}", "foreach ($list as $n) {", "  if (is_even($n)) {", '    echo "$n ";', "  }", "}"),
         "A comparison is already true or false, so you can return it.", "The page shows 12 4 30.")]},

 {"id": "types-and-default-values", "lesson": "types-and-default-values", "title": "Types and default values",
  "intro": "<p>A <strong>type</strong> says what kind of value a parameter needs. If a call gives the wrong kind, PHP tells you at once. A <strong>default value</strong> is used when a call gives no value.</p>",
  "terms": terms("Type", "string", "int", "float", "Default value"),
  "steps": ["Choose the type: <code>string</code> for text, <code>int</code> for whole numbers, <code>float</code> for prices.", "Write it before the parameter: <code>int $qty</code>.", "Is one value nearly always the same? Make it the default: <code>int $qty = 1</code>.", "Put the parameters with a default value last.", "Call the function with the value, or without it."],
  "images": [im("php-types", "types"), im("php-default-value", "default")],
  "example": {"title": "pizza slices", "intro": TRY + "Then call the function for 5 pizzas.</p>",
              "code": L("<?php", "function slices(", "  int $pizzas, int $cut = 8", ") {", "  return $pizzas * $cut;", "}", 'echo slices(3) . "<br>";', "echo slices(3, 6);"), "sent": "24<br>18",
              "explain": ["The first call gives only the pizzas, so each one has 8 slices.", "The second call cuts each pizza into 6."]},
  "mistakes": [
    wrong("function pay($p float) { }", "The type comes before the parameter.", "function pay(float $p) { }"),
    wrong("function f($n = 1, $who) { }", "The parameter with a default value must come last.", "function f($who, $n = 1) { }"),
    wrong("function pay(int $cost) { }", "int loses the cents of a price such as 9.99.", "function pay(float $cost) { }")],
  "remember": REM[4],
  "practice": [
    task("Easy", "Use the default", "Show the price with the normal tip, and then with a tip of 5.", L("<?php", "function bill($p, $tip = 2) {", "  return $p + $tip;", "}"), L("<?php", "function bill($p, $tip = 2) {", "  return $p + $tip;", "}", 'echo bill(30) . "<br>";', "echo bill(30, 5);"),
         "The page shows 32 and 35."),
    task("Medium", "Add the types", "Give each parameter the right type. The name is text, the age is a whole number, and the height is in metres, such as 1.62.", L("<?php", "function info(", "  $n,", "  $age,", "  $height", ") {", '  echo "$n, $age, $height";', "}", 'info("Zoe", 13, 1.62);'),
         L("<?php", "function info(", "  string $n,", "  int $age,", "  float $height", ") {", '  echo "$n, $age, $height";', "}", 'info("Zoe", 13, 1.62);'),
         "The page looks the same. But now PHP finds a call with the wrong kind of value."),
    task("Challenge", "Minutes and hours", "Make a function <code>minutes</code>. It gets the hours, and also extra minutes with the default value 0. It returns all the minutes. Show the answers for 2 hours, and for 1 hour and 30 minutes.", L("<?php"),
         L("<?php", "function minutes(", "  int $h, int $m = 0", ") {", "  return $h * 60 + $m;", "}", 'echo minutes(2) . "<br>";', "echo minutes(1, 30);"),
         "The answers are 120 and 90.")]},

 {"id": "include-a-header", "lesson": "one-header-for-every-page", "title": "Include a header",
  "intro": "<p>Every page of a site has the same header and footer. Keep them in their own files. <strong>include</strong> puts a file into the page, so you change it in one place only.</p>",
  "terms": terms("include"),
  "steps": ["Make a file for the shared part, such as <code>header.php</code>.", "Put a variable in it where the pages are different: <code>&lt;?= $title ?&gt;</code>", "In the page, give the variable its value first.", "Then load the file: <code>include \"header.php\";</code>", "Do the same with <code>footer.php</code> at the end of the page."],
  "images": [im("php-include", "include")],
  "example": {"title": "a page with a header", "intro": TRY + "Then click the tab <code>header.php</code> and change the header.</p>",
              "code": L("<?php", '$title = "Contact";', 'include "header.php";', "?>", "<p>Call us any time.</p>"), "files": {"header.php": HEAD}, "sent": "<header>\n  <h1>Contact</h1>\n</header><p>Call us any time.</p>",
              "explain": ["PHP loads the header after <code>$title</code> has its value.", "The browser gets one page. It does not know that there were two files."]},
  "mistakes": [
    wrong("include header.php;", "The name of the file is text, so it needs quote marks.", 'include "header.php";'),
    wrong('include "header.php";\n$title = "Games";', "The title gets its value too late.", '$title = "Games";\ninclude "header.php";'),
    wrong('include "Header.php";', "Capital letters matter in file names on most servers.", 'include "header.php";')],
  "remember": [REM[5][0], REM[5][1], REM[5][3]],
  "practice": [
    task("Easy", "Load the header", "Load <code>header.php</code> at the top of the page.", L("<?php", "", "?>", "<p>Lava Maze</p>"), L("<?php", 'include "header.php";', "?>", "<p>Lava Maze</p>"),
         "The heading is now above the game.") | {"files": {"header.php": L("<h1>Pixel Games Shop</h1>")}},
    task("Medium", "A title for this page", "The header needs a title. Make it <code>New Games</code>.", L("<?php", 'include "header.php";', "?>", "<p>Star Golf</p>"), L("<?php", '$title = "New Games";', 'include "header.php";', "?>", "<p>Star Golf</p>"),
         "The line with <code>$title</code> goes above the <code>include</code> line.") | {"files": {"header.php": HEAD}},
    task("Challenge", "Show who is here", "Change <code>header.php</code>, so that it says <code>Hi, Ana!</code> under the title. If <code>$user</code> is an empty text, it must say <code>Log in</code>.", L("<?php", '$title = "Home";', '$user = "Ana";', 'include "header.php";'), L("<?php", '$title = "Home";', '$user = "Ana";', 'include "header.php";'),
         "An included file can hold PHP code too, such as <code>if</code>.", "Test it: change <code>$user</code> to <code>\"\"</code>.")
    | {"files": {"header.php": L("<h1><?= $title ?></h1>")}, "solution_files": {"header.php": L("<h1><?= $title ?></h1>", "<?php", 'if ($user === "") {', '  echo "<p>Log in</p>";', "} else {", '  echo "<p>Hi, $user!</p>";', "}")}}]},

 {"id": "a-file-of-functions", "lesson": "one-header-for-every-page", "title": "A file of functions",
  "intro": "<p>Keep your functions in one file, and use them on every page. Load the file with <strong>require</strong>: if it is missing, the page stops. This is safer, because the page cannot work without its functions.</p>",
  "terms": terms("require"),
  "steps": ["Make a file for your functions, such as <code>tools.php</code>.", "Start it with <code>&lt;?php</code>.", "Write the functions in it. Give each one a single job.", "Load the file at the top of the page: <code>require \"tools.php\";</code>", "Now call the functions in the page.", "Is the file loaded in more than one place? Use <code>require_once</code>."],
  "images": [im("php-include-or-require", "missing"), im("php-toolkit-files", "kit")],
  "example": {"title": "two pages, one toolkit", "intro": TRY + "Then look at both files.</p>",
              "code": L("<?php", 'require "tools.php";', "$p = half(36);", 'echo "Sale price: $p";'), "files": {"tools.php": TOOLS}, "sent": "Sale price: 18",
              "explain": ["The page loads the functions first, and then it calls <code>half</code>.", "Another page can load the same file."]},
  "mistakes": [
    wrong('echo half(20);\nrequire "tools.php";', "PHP does not know the function yet.", 'require "tools.php";\necho half(20);'),
    wrong('require "tools";', "The ending of the file name is missing.", 'require "tools.php";'),
    wrong('require "tools.php";\nrequire "tools.php";', "The functions are made two times, so the page stops.", 'require_once "tools.php";')],
  "remember": [REM[5][2], REM[5][3], *REM[6]],
  "practice": [
    task("Easy", "Load the tools", "The page calls <code>half</code>, but there is an error. Add the missing line.", L("<?php", "echo half(12);"), L("<?php", 'require "tools.php";', "echo half(12);"),
         "The line with <code>require</code> must come before the call.") | {"files": {"tools.php": TOOLS}},
    task("Medium", "One more tool", "Add a function <code>third</code> to <code>tools.php</code>. It returns the price divided by 3. Use it in <code>index.php</code> with 60.", L("<?php", 'require "tools.php";'), L("<?php", 'require "tools.php";', "echo third(60);"),
         "The page shows 20. The new function goes in the same file, under <code>half</code>.") | {"files": {"tools.php": TOOLS}, "solution_files": {"tools.php": L(*TOOLS, "function third($p) {", "  return $p / 3;", "}")}},
    task("Challenge", "The best price", "Make a function <code>cheapest</code> in <code>tools.php</code>. It gets an array of prices and returns the smallest one. Use it with <code>$prices</code>. Hint: <code>sort</code> puts the smallest number first.", L("<?php", 'require "tools.php";', "$prices = [24, 9, 15];"), L("<?php", 'require "tools.php";', "$prices = [24, 9, 15];", "echo cheapest($prices);", 'echo "<br>$prices[0]";'),
         "The function sorts its own copy. The last line shows that <code>$prices</code> still starts with 24.") | {"files": {"tools.php": L("<?php", "")}, "solution_files": {"tools.php": L("<?php", "function cheapest($list) {", "  sort($list);", "  return $list[0];", "}")}}]},
]

notes = {"title": "Section 7 notes: Functions",
         "summary": "Step-by-step notes for Section 7: making functions, parameters, return, types and default values, include and require, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        steps = [c["example"], *c["practice"]]
        long_lines(c["id"], [s.get(k) for s in steps for k in ("code", "starter", "solution")] + [body for s in steps for k in ("files", "solution_files") for body in s.get(k, {}).values()] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error")}} for c in concepts]}
    (PC / "notes-7.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-7.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
