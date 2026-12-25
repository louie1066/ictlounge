"""Builds content/php-course/section-7.json (PHP Basic, Section 7 Functions). Run: python3 scripts/make_php_section7.py
Helpers, rules for the text and the meaning of each key: see scripts/make_php_section1.py. More checks: sections 2, 4 and 5.
Lessons 5 and 6 have more than one file: "code", "starter" and "solution" are index.php, and "files" / "solution_files" hold the others
({"header.php": [lines]}). A check looks at index.php, or at the file in its "file" key.
Test every task, example and prediction in real PHP: python3 scripts/test_php_course.py 7 (after python3 generate.py)."""
import make_php_section1 as s1
from make_php_section1 import L, PC, RUNS, fill, from_php, img, long_lines, predict, quiz, set_letters, shows, task, true_false, ul, uses   # noqa: F401
from make_php_section2 import code_has
from make_php_section4 import again
from make_php_section5 import in_order, lacks, once, rows

# Key word cards, as approved by Mark (25 Dec 2026)
T = {
    "function": {"word": "function", "say": "Starts a command of your own.", "eg": "function welcome() { }", "mark": "function"},
    "Call": {"word": "Call", "say": "Run a function. Write its name, then brackets.", "eg": "welcome();", "mark": "welcome()"},
    "Parameter": {"word": "Parameter", "say": "A variable in the brackets. It gets its value from the call.", "eg": "function hi($name) { }", "mark": "$name"},
    "Local variable": {"word": "Local variable", "say": "A variable that works only inside its function.", "eg": "$name inside hi", "mark": "$name"},
    "return": {"word": "return", "say": "Sends a value back and ends the function.", "eg": "return $p / 2;", "mark": "return"},
    "Return value": {"word": "Return value", "say": "The answer you get from a call.", "eg": "$new = half(20);", "mark": "half(20)"},
    "Type": {"word": "Type", "say": "Says what kind of value a parameter needs.", "eg": "int $qty", "mark": "int"},
    "string": {"word": "string", "say": "The type for text.", "eg": "string $name", "mark": "string"},
    "int": {"word": "int", "say": "The type for whole numbers.", "eg": "int $qty", "mark": "int"},
    "float": {"word": "float", "say": "The type for numbers with a decimal part, such as prices.", "eg": "float $price", "mark": "float"},
    "Default value": {"word": "Default value", "say": "The value PHP uses if you do not give one.", "eg": "$off = 10", "mark": "10"},
    "include": {"word": "include", "say": "Puts another file into the page.", "eg": 'include "header.php";', "mark": "include"},
    "require": {"word": "require", "say": "The same, but the page stops if the file is missing.", "eg": 'require "tools.php";', "mark": "require"},
}

REM = {
    1: ["A function does nothing until you call it.",
        "Write the code once, and call it as many times as you like.",
        "A function name has no dollar sign and no spaces.",
        "Do not use the name of a PHP function, such as <code>count</code> or <code>round</code>."],
    2: ["Give the values in the same order as the parameters.",
        "Give a value for every parameter. If one is missing, the page stops.",
        "A function cannot see the variables of the page. Put the value in the brackets.",
        "Changing a parameter does not change the variable outside."],
    3: ["<code>return</code> does not show anything. Use <code>echo</code>, or store the answer in a variable.",
        "PHP does not run the lines after <code>return</code>.",
        "A function without <code>return</code> gives back nothing (null).",
        "A call does not work inside quote marks. Store the answer first."],
    4: ["Write the type before the parameter: <code>int $qty</code>.",
        "<code>int</code> accepts 3 and <code>\"3\"</code>, but <code>\"three\"</code> stops the page.",
        "Use <code>float</code> for prices. It accepts whole numbers too.",
        "Put parameters with a default value last."],
    5: ["Change <code>header.php</code> once, and every page that includes it changes.",
        "Set <code>$title</code> before the <code>include</code> line, because the header uses it.",
        "A file with functions needs its own <code>&lt;?php</code> at the top.",
        "Write the file name exactly, with its ending. Capital letters matter."],
    6: ["Give each function one job.",
        "Keep functions in one file, and use them on every page."],
}

ALT = {
    "call": "A function called welcome is written once. Its block sends the word Welcome. Under it, two lines call welcome with its name and brackets. Each call runs the block, so the page shows Welcome two times.",
    "param": "The call hi, with Ana in the brackets, sends the text Ana to the function. The parameter $name is a box that now holds Ana. The page shows: Hi Ana!",
    "order": "The call tag has two values in its brackets: Maze and 20. The first value goes to the first parameter, $n. The second value goes to the second parameter, $p. The page shows Maze: 20.",
    "local": "Two separate boxes. The page has the variable $shop with the value Pixel Games. The function sign has its own space, and $shop is not in it. The value can get in only through the brackets.",
    "return": "The function half is a machine. The value 20 goes in. The function works out 20 divided by 2. The value 10 comes back and is stored in $new.",
    "echo": "Two functions. The first one uses echo: it shows 10 on the page, and the code gets nothing back. The second one uses return: it shows nothing, and the code gets 10 back to show, store or use in a sum.",
    "types": "Three types. string is for text, such as Maze. int is for whole numbers, such as 3. float is for numbers with a decimal part, such as 24.50.",
    "default": "The function sale has the parameters $p and $off, and $off has the default value 10. The call sale(20) gives only the price, so $off is 10 and the answer is 18. The call sale(20, 50) gives both, so $off is 50 and the answer is 10.",
    "include": "One file, header.php, holds the shop name. Three pages, index.php, games.php and about.php, include it. All three pages show the same header, Pixel Games Shop.",
    "missing": "What happens when a file is missing? With include, PHP shows a warning and the rest of the page is still there. With require, PHP stops, and the rest of the page is not shown. Use include for a header and require for functions.",
    "kit": "The three files of the project. header.php holds the heading of the page. tools.php holds the functions money, sale and postage. index.php includes the header, requires the tools and shows the prices.",
}

lessons = []


def learn(title, html, terms=(), **more):
    return s1.learn(title, html, (), **more) | {"terms": [T[t] for t in terms]}


def gives(fn, args, expect, fail, **more):
    """Calls the learner's function with other values, and looks at what it gives back."""
    shown = ", ".join(f'"{a}"' if isinstance(a, str) else str(a) for a in args)
    return {"type": "call", "fn": fn, "args": args, "expect": expect, "label": f"{fn}({shown}) gives back {expect}", "fail": fail, **more}


def makes(name, fail=None, **more):
    return code_has(f"\\bfunction\\s+{name}\\s*\\(", f"Makes the function {name}", fail or f"Start with <code>function {name}(</code>. Check the spelling of the name.", **more)


HALF = L("function half($p) {", "  return $p / 2;", "}")

# ---------- Lesson 1 ----------
lessons.append({"id": "make-a-function", "title": "Make a Function",
 "summary": "Put lines of code under one name, and run them again with a single line.",
 "steps": [
  learn("Your own command",
        "<p>You have used many ready-made functions, such as <code>strlen</code> and <code>round</code>. Now you will make your own.</p>"
        "<p>Start with the word <strong>function</strong>. Then write a name, round brackets and a block. The block holds the code of your function.</p><!--term-->"
        "<p>To run the block, <strong>call</strong> the function: write its name and brackets.</p><!--term-->",
        ["function", "Call"], image=img("php-make-and-call", ALT["call"]),
        code=L("<?php", "function welcome() {", '  echo "<p>Welcome!</p>";', "}", "welcome();", "welcome();"), sent="<p>Welcome!</p><p>Welcome!</p>",
        after=ul("Try it and press Run. There are two calls, so the page shows two paragraphs.", "Add one more <code>welcome();</code> at the end and run it again.", "Delete all the calls. What does the page show now?"),
        cheat=[{"code": "function welcome() { }", "say": "Makes a function. Its code goes in the block."}, {"code": "welcome();", "say": "Calls the function: runs its code."}]),
  quiz("A page has a function, but no line calls it. What happens to the code in its block?",
       ["It does not run", "It runs one time", "It runs at the end of the page", "PHP shows an error"],
       "Making a function only teaches PHP a new command. The code runs when you call it."),
  learn("PHP jumps to the function",
        "<p>PHP goes down the page line by line. At a call, it jumps to the function and runs the block. Then it comes back and goes on with the next line.</p>"
        "<p>So the order of the <strong>calls</strong> is important, not the place of the function.</p>",
        code=L("<?php", "function line() {", '  echo "<hr>";', "}", 'echo "Games";', "line();", 'echo "Prices";', "line();"), sent="Games<hr>Prices<hr>",
        after=ul("Try it and press Run. <code>&lt;hr&gt;</code> is the HTML tag for a line across the page.", "Move the last <code>line();</code> to the place above <code>echo \"Games\";</code> and run it again.")),
  learn("Change it in one place",
        "<p>The opening times are at the top and at the bottom of this page. They are typed only once, in the function.</p>"
        "<p>When the times change, you change one line. You cannot forget the second place.</p>",
        code=L("<?php", "function times() {", '  echo "<p>Open 10 to 6</p>";', "}", "?>", "<h1>Pixel Games</h1>", "<?php times(); ?>", "<p>We sell games.</p>", "<?php times(); ?>"),
        sent="<h1>Pixel Games</h1>\n<p>Open 10 to 6</p><p>We sell games.</p>\n<p>Open 10 to 6</p>",
        after=ul("Try it and press Run.", "Change <code>10 to 6</code> to <code>9 to 5</code> and run it again. Both lines change.")),
  learn("Choose a good name",
        "<p>The name should say what the function does, such as <code>welcome</code> or <code>show_price</code>. The rules are the same as for a variable, but there is no dollar sign.</p>"
        "<p>Each name can be used only once. PHP already has its own functions, so you cannot take their names.</p>",
        code=L("<?php", "function count() {", '  echo "1 2 3";', "}", "count();"), error="Fatal error",
        after=ul("Try it and press Run. Read the yellow box: PHP already has a <code>count</code>.", "Change the name to <code>count_up</code> in both places and run it again."),
        remember=REM[1]),
  predict("what the page shows", L("<?php", "function dot() {", '  echo "*";', "}", 'echo "A";', "dot();", "dot();", 'echo "B";'),
          ["A**B", "*A*B", "**AB", "AB**"],
          "PHP shows A, then calls dot two times, and then shows B.", sent="A**B"),
  predict("what the page shows", L("<?php", "function a() {", '  echo "1";', "}", "function b() {", '  echo "2";', "}", "b();", "a();", "b();"),
          ["212", "121", "122", "12"],
          "The calls are in the order b, a, b. It does not matter that a is written first.", sent="212"),
  true_false("You must type the block again each time you want to use a function.", False,
             "You write the block once. After that, one short line calls it."),
  quiz("Which line calls the function hello?",
       ["hello();", "function hello();", "$hello();", "echo hello;"],
       "To call a function, write only its name and round brackets."),
  fill("Make a function that shows a star, and call it.",
       L("<?php", "[[function]] star[[()]] {", '  echo "*";', "}", "[[star]]();"), ["$star", "[]", "echo"],
       "Start with the word function, then the name and round brackets. The call has the name and brackets, with no dollar sign."),
  task("Spot the bug: an empty page",
       "<p>The page should show <code>Sale today!</code>, but it is empty. There is no error message. Press <strong>Run</strong>, read the tip and add one line at the end.</p>",
       L("<?php", "function sale() {", '  echo "<p>Sale today!</p>";', "}", ""), L("<?php", "function sale() {", '  echo "<p>Sale today!</p>";', "}", "sale();"),
       "The function is right, but nothing calls it.",
       makes("sale"), code_has("\\bsale\\s*\\(\\s*\\)\\s*(;|\\?>)", "Calls the function", "Write <code>sale();</code> under the function."), shows("Sale today!"),
       once("Sale today", "The text is typed only once", "Do not add another <code>echo</code>. Call the function."), RUNS),
  task("Your turn: a banner",
       "<p>The shop wants the same banner above and below its list of games.</p><ol>"
       "<li>At the top, make a function called <code>banner</code>. It sends this paragraph: <code>&lt;p&gt;Free postage today&lt;/p&gt;</code></li>"
       "<li>Call the function above the list.</li>"
       "<li>Call it again below the list.</li></ol>",
       L("<?php", "// Make the function here", "", "?>", "<h1>Games</h1>", "", "<ul>", "  <li>Lava Maze</li>", "  <li>Robo Race</li>", "</ul>", ""),
       L("<?php", "function banner() {", '  echo "<p>Free postage";', '  echo " today</p>";', "}", "?>", "<h1>Games</h1>", "<?php banner(); ?>", "<ul>", "  <li>Lava Maze</li>", "  <li>Robo Race</li>", "</ul>", "<?php banner(); ?>"),
       "In the HTML, PHP needs its tags again: <?php banner(); ?>",
       makes("banner"), code_has("\\bbanner\\s*\\(\\s*\\)\\s*(;|\\?>)", "Calls banner two times", "Write <code><?php banner(); ?></code> above the list and below it.", min=2),
       rows("p", 2, "The page has two paragraphs", "Each call must send one paragraph. The function sends it with <code>echo</code>."),
       in_order(["Free postage today", "Lava Maze", "Robo Race", "Free postage today"], "The banner is above and below the list", "One call goes above <code><ul></code>, and one goes below <code></ul></code>."),
       once("Free postage", "The text is typed only once", "Type the text only in the function."), RUNS),
 ]})

# ---------- Lesson 2 ----------
TAG = L("function tag($n, $p) {", '  echo "<p>$n: $p</p>";', "}")
lessons.append({"id": "parameters", "title": "Parameters",
 "summary": "Give values to your function, so that one function can do the same job for different things.",
 "steps": [
  learn("A gap in the function",
        "<p>The function <code>welcome</code> always says the same thing. What if it could say hello to Ana, and then to Ben?</p>"
        "<p>Put a variable in the brackets of the function. This is a <strong>parameter</strong>. It is like a gap that each call fills in.</p><!--term-->"
        "<p>The value goes in the brackets of the call. You know this from Section 2: it is an argument.</p>",
        ["Parameter"], image=img("php-parameter", ALT["param"]),
        code=L("<?php", "function hi($name) {", '  echo "<p>Hi $name!</p>";', "}", 'hi("Ana");', 'hi("Ben");'), sent="<p>Hi Ana!</p><p>Hi Ben!</p>",
        after=ul("Try it and press Run. In the first call <code>$name</code> holds Ana, and in the second it holds Ben.", "Add a call with your own name and run it again."),
        cheat=[{"code": "function hi($name) { }", "say": "A function with one parameter."}, {"code": 'hi("Ana");', "say": "Calls it. $name gets the value Ana."}]),
  quiz("In the call hi(\"Zoe\"); what is \"Zoe\"?",
       ["The value that $name gets", "The name of the function", "The name of the parameter", "A new variable"],
       "The function is hi, and its parameter is $name. The call gives it the value Zoe."),
  learn("Two values",
        "<p>A function can have more than one parameter. Put a comma between them, and a comma between the values in the call too.</p>"
        "<p>The first value goes to the first parameter, and the second value goes to the second one. PHP looks only at the order.</p>",
        image=img("php-values-in-order", ALT["order"]),
        code=L("<?php", *TAG, 'tag("Maze", 20);', 'tag("Race", 15);'), sent="<p>Maze: 20</p><p>Race: 15</p>",
        after=ul("Try it and press Run.", "Change the last line to <code>tag(15, \"Race\");</code> and run it again. There is no error, but the page is wrong."),
        cheat=[{"code": "function tag($n, $p) { }", "say": "Two parameters, with a comma between them."}]),
  learn("A value is missing",
        "<p>The function needs two values, but this call gives only one. PHP does not guess. It stops the page.</p>"
        "<p>The yellow box tells you how many values the function needs, and the line of the call.</p>",
        code=L("<?php", *TAG, 'tag("Maze");'), error="Fatal error",
        after=ul("Try it and press Run. Read the yellow box.", "Put a second value in the brackets and run it again.")),
  learn("Its own space",
        "<p>A function has its own space for variables. A parameter is a <strong>local variable</strong>. It works only inside the function.</p><!--term-->"
        "<p>It is the same the other way round. The function cannot see the variables of your page. The value must come in through the brackets.</p>",
        ["Local variable"], image=img("php-local-variable", ALT["local"]),
        code=L("<?php", '$shop = "Pixel Games";', "function sign() {", '  echo "Shop: $shop";', "}", "sign();"), error="Warning",
        after=ul("Try it and press Run. The function does not know <code>$shop</code>.", "Repair it. Write <code>function sign($shop) {</code> in line 3, and <code>sign($shop);</code> in the last line.")),
  learn("The value outside is safe",
        "<p>A parameter is a copy. The function can change its copy, but the variable of your page stays the same.</p>",
        code=L("<?php", "function add($n) {", "  $n++;", '  echo "Inside: $n<br>";', "}", "$a = 5;", "add($a);", 'echo "Outside: $a";'), sent="Inside: 6<br>Outside: 5",
        after=ul("Try it and press Run. The copy is 6, and <code>$a</code> is still 5.", "The names can be different too. Here <code>$a</code> gives its value to <code>$n</code>."),
        remember=REM[2]),
  predict("what the page shows", L("<?php", "function box($w, $h) {", "  echo $w * $h;", '  echo " ";', "}", "box(2, 5);", "box(3, 3);"),
          ["10 9", "7 6", "10 10", "9 10"],
          "The first call works out 2 * 5, and the second call works out 3 * 3.", sent="10 9 "),
  predict("what the page shows", L("<?php", "function minus($a, $b) {", "  echo $a - $b;", "}", "minus(3, 10);"),
          ["-7", "7", "13", "310"],
          "The first value, 3, goes to $a. The second value, 10, goes to $b. 3 - 10 is -7.", sent="-7"),
  true_false("A function can use every variable of your page.", False,
             "A function has its own space. Give it the value in the brackets."),
  quiz("Which line makes a function with two parameters?",
       ["function add($a, $b) {", "function add($a $b) {", 'function add("a", "b") {', "add($a, $b);"],
       "Parameters are variables with a comma between them. The last line is a call."),
  fill("Show the points of two players.",
       L("<?php", "function row($who[[,]] $pts) {", '  echo "<p>[[$who]]: $pts</p>";', "}", '[[row]]("Ana", 8);', 'row("Ben", 5);'), [";", "$row", "Ana"],
       "A comma goes between the parameters. In the block, use the parameter $who. The call starts with the name of the function."),
  task("Spot the bug: the wrong way round",
       "<p>The page should show <code>3 x Lava Maze</code>, but it shows <code>Lava Maze x 3</code>. There is no error message. Change only the last line.</p>",
       L("<?php", "function order($qty, $game) {", '  echo "$qty x $game";', "}", 'order("Lava Maze", 3);'), L("<?php", "function order($qty, $game) {", '  echo "$qty x $game";', "}", 'order(3, "Lava Maze");'),
       "Look at the first parameter. Which value should come first in the call?",
       code_has("function\\s+order\\s*\\(\\s*\\$qty\\s*,\\s*\\$game\\s*\\)", "The function is the same as before", "Change only the call. The function starts with <code>function order($qty, $game) {</code>."),
       shows("3 x Lava Maze"), RUNS),
  task("Your turn: game cards",
       "<p>Each game needs a card with its name and its price.</p><ol>"
       "<li>Make a function <code>card</code> with two parameters: first the name, then the price.</li>"
       "<li>It sends one list item, such as <code>&lt;li&gt;Lava Maze: $20&lt;/li&gt;</code></li>"
       "<li>Between the <code>ul</code> tags, use <code>foreach</code> to call <code>card</code> once for each game in <code>$list</code>. The key is the name, and the value is the price.</li></ol>",
       L("<?php", "$list = [", '  "Lava Maze" => 20,', '  "Robo Race" => 15,', "];", "// Make the function here", "", "?>", "<ul>", "", "</ul>"),
       L("<?php", "$list = [", '  "Lava Maze" => 20,', '  "Robo Race" => 15,', "];", "function card($n, $p) {", '  echo "<li>$n: $$p</li>";', "}", "?>", "<ul>", "<?php", "foreach ($list as $k => $v) {", "  card($k, $v);", "}", "?>", "</ul>"),
       "The function: function card($n, $p) { with one echo line. In the loop, foreach ($list as $k => $v) { write card($k, $v); To show a dollar sign before the price, write $$p in the text.",
       makes("card"), uses("foreach", 1, "Uses a foreach loop", "Go through the games with <code>foreach ($list as $k => $v) { }</code>."),
       code_has("\\bcard\\s*\\(\\s*\\$\\w+\\s*,\\s*\\$\\w+\\s*\\)\\s*(;|\\?>)", "Calls card with two variables", "In the loop, write <code>card($k, $v);</code>"),
       rows("ul > li", 2, "The list has 2 items", "Each call must send one <code><li></code>, between the <code>ul</code> tags."), shows("Lava Maze: $20"), shows("Robo Race: $15"),
       again("It works for other games", "Use the parameters in the function. Do not type the names or the prices.", {"$list": {"Star Golf": 10, "Frost Jump": 12, "Moon Cafe": 30}}, rows("ul > li", 3, "", ""), shows("Star Golf: $10"), shows("Moon Cafe: $30")), RUNS),
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "return-a-value", "title": "Return a Value",
 "summary": "Get an answer back from your function, and use it in sums, text and decisions.",
 "steps": [
  learn("Get an answer back",
        "<p><code>strlen(\"Maze\")</code> gives you an answer: 4. You choose what to do with it. Your own functions can do this too.</p>"
        "<p>The word <strong>return</strong> sends a value back to the place of the call. Then the function ends.</p><!--term-->"
        "<p>The answer is called the <strong>return value</strong>. Store it in a variable, or show it.</p><!--term-->",
        ["return", "Return value"], image=img("php-return-value", ALT["return"]),
        code=L("<?php", *HALF, "$new = half(20);", 'echo "New price: $new";'), sent="New price: 10",
        after=ul("Try it and press Run. The call gives back 10, and <code>$new</code> holds it.", "Change 20 to 30 and run it again.", "Delete the last line. The page is empty, because <code>return</code> does not show anything."),
        cheat=[{"code": "return $p / 2;", "say": "Sends the answer back and ends the function."}, {"code": "$new = half(20);", "say": "Calls the function and stores the answer."}]),
  quiz("What does return do?",
       ["It sends a value back to the call", "It shows a value on the page", "It starts the function again", "It goes back to the first line"],
       "return gives the value to the line that called the function. To show it, you need echo."),
  learn("echo or return?",
        "<p>With <code>echo</code>, the function shows its answer at once, and you cannot use it again. With <code>return</code>, you get the answer and you decide.</p>"
        "<p>You can use a call in a sum, just like a number.</p>",
        image=img("php-echo-or-return", ALT["echo"]),
        code=L("<?php", *HALF, "$sum = half(20) + half(8);", 'echo "Both games: $sum";'), sent="Both games: 14",
        after=ul("Try it and press Run. The sum is 10 + 4.", "Change <code>return</code> to <code>echo</code> in the function and run it again. The sum no longer works, because the function gives back nothing.")),
  learn("return ends the function",
        "<p>After <code>return</code>, PHP leaves the function. It does not run the lines below it.</p>"
        "<p>So you can use <code>return</code> inside an <code>if</code>. If the stock is 0, the function ends there. If not, PHP goes on to the last line.</p>",
        code=L("<?php", "function stock($n) {", "  if ($n === 0) {", '    return "Sold out";', "  }", '  return "In stock";', "}", 'echo stock(0) . "<br>";', "echo stock(3);"), sent="Sold out<br>In stock",
        after=ul("Try it and press Run. Each call runs only one <code>return</code>.", "You do not need <code>else</code> here. Can you say why?")),
  learn("Functions work together",
        "<p>The answer of one function can go straight into another. PHP starts with the inside brackets.</p>"
        "<p>Here <code>half(25)</code> gives 12.5. Then <code>money</code> turns 12.5 into a price with two decimal places.</p>",
        code=L("<?php", *HALF, "function money($p) {", "  $t = number_format($p, 2);", '  return "$" . $t;', "}", "echo money(half(25));"), sent="$12.50",
        after=ul("Try it and press Run.", "Now show the price <strong>before</strong> the sale too: add <code>echo money(25);</code> at the end."),
        cheat=[{"code": "echo money(half(25));", "say": "First half, then money, then echo."}]),
  learn("Calls and quote marks",
        "<p>In double quotes, PHP swaps a variable for its value. It does not call a function there. It sends the letters as they are.</p>"
        "<p>Store the answer in a variable first, and use the variable in the text.</p>",
        code=L("<?php", *HALF, 'echo "Now half(20)<br>";', "$x = half(20);", 'echo "Now $x";'), sent="Now half(20)<br>Now 10",
        after=ul("Try it and press Run. Look at the first line of the page, and read the tip."),
        remember=REM[3]),
  predict("what the page shows", L("<?php", "function twice($n) {", "  return $n * 2;", "}", "$a = twice(4);", "echo $a + 1;"),
          ["9", "8", "5", "41"],
          "twice(4) gives back 8. Then 8 + 1 is 9.", sent="9"),
  predict("what the page shows", L("<?php", "function age($n) {", "  if ($n < 13) {", '    return "child";', "  }", '  return "teen";', "}", "echo age(13);"),
          ["teen", "child", "childteen", "13"],
          "13 is not less than 13, so PHP goes on to the last return.", sent="teen"),
  true_false("PHP runs the line under return $x; in the same block.", False,
             "return ends the function, so the lines after it do not run."),
  quiz("The function area returns a number. Which line shows the number?",
       ["echo area(3, 4);", "area(3, 4);", 'echo "area(3, 4)";', "return area(3, 4);"],
       "return only gives the value back, so you need echo. Inside quote marks, PHP does not call the function."),
  fill("Work out the price of two tickets.",
       L("<?php", "function price($n) {", "  [[return]] $n * 6;", "}", "$cost = [[price]](2);", 'echo "Pay [[$cost]]";'), ["echo", "price(2)", "$n"],
       "return sends the answer back. The call price(2) gives 12, and $cost holds it. In the text, use the variable."),
  task("Spot the bug: no answer",
       "<p>The page should show <code>Area: 12</code>, but the number is missing. There is no error message. Press <strong>Run</strong>, read the tip and change one word.</p>",
       L("<?php", "function area($w, $h) {", "  $a = $w * $h;", "}", "$x = area(3, 4);", 'echo "Area: $x";'), L("<?php", "function area($w, $h) {", "  return $w * $h;", "}", "$x = area(3, 4);", 'echo "Area: $x";'),
       "The function works out the answer, but it does not send it back. You can change $a = to return, or add a line: return $a;",
       uses("return", 1, "Uses return", "Send the answer back with <code>return</code>."), shows("Area: 12"),
       gives("area", [5, 6], 30, "The function must give back <code>$w * $h</code>."), RUNS),
  task("Your turn: cinema tickets",
       "<p>Pixel Games has a film night. Children under 12 pay 5. Everybody else pays 8.</p><ol>"
       "<li>Make a function <code>ticket</code> with one parameter, the age. It <strong>returns</strong> 5 or 8.</li>"
       "<li>Use it for <code>$ana</code> and for <code>$ben</code>, and show the prices: <code>Ana: 5</code> and <code>Ben: 8</code></li>"
       "<li>Show the price for both together: <code>Total: 13</code></li></ol>",
       L("<?php", "$ana = 9;", "$ben = 12;", ""),
       L("<?php", "$ana = 9;", "$ben = 12;", "function ticket($age) {", "  if ($age < 12) {", "    return 5;", "  }", "  return 8;", "}", "$a = ticket($ana);", "$b = ticket($ben);", "$sum = $a + $b;", 'echo "<p>Ana: $a</p>";', 'echo "<p>Ben: $b</p>";', 'echo "<p>Total: $sum</p>";'),
       "In the function, use if ($age < 12) { return 5; } and then return 8; Store each answer: $a = ticket($ana);",
       makes("ticket"), gives("ticket", [11], 5, "A child of 11 pays 5. Use <code>return</code>, not <code>echo</code>."), gives("ticket", [12], 8, "At 12 the price is 8. Use <code>if ($age < 12)</code>."),
       gives("ticket", [40], 8, "Everybody who is 12 or older pays 8."), shows("Ana: 5"), shows("Ben: 8"), shows("Total: 13"),
       again("It works for other ages", "Call <code>ticket</code> with <code>$ana</code> and <code>$ben</code>, and add the two answers.", {"$ana": 30, "$ben": 15}, shows("Ana: 8"), shows("Ben: 8"), shows("Total: 16")), RUNS),
 ]})

ORDER = L("function order(", "  string $name,", "  int $qty", ") {", '  echo "$qty x $name";', "}")
SALE = L("function sale(", "  $p, $off = 10", ") {", "  $cut = $p * $off / 100;", "  return $p - $cut;", "}")

# ---------- Lesson 4 ----------
lessons.append({"id": "types-and-default-values", "title": "Types and Default Values",
 "summary": "Say what kind of value a function needs, and choose a value for it to use when you give none.",
 "steps": [
  learn("Say what you need",
        "<p>Somebody calls your function with a word where you need a number. How can you stop this mistake early?</p>"
        "<p>Write a <strong>type</strong> before the parameter. It tells PHP what kind of value is allowed.</p><!--term-->"
        "<p>Use <strong>string</strong> for text and <strong>int</strong> for whole numbers. The word int is short for integer, which means whole number.</p><!--term--><!--term-->",
        ["Type", "string", "int"], image=img("php-types", ALT["types"]),
        code=L("<?php", *ORDER, 'order("Lava Maze", 3);'), sent="3 x Lava Maze",
        after=ul("Try it and press Run.", "The parameters are on their own lines only to fit on a small screen. PHP does not mind.", "Change 3 to <code>\"3\"</code> and run it again. PHP can turn this text into the number 3, so it still works."),
        cheat=[{"code": "string $name", "say": "This parameter must be text."}, {"code": "int $qty", "say": "This parameter must be a whole number."}]),
  learn("The wrong type",
        "<p>PHP cannot turn the word three into a number. It stops the page and tells you which value is wrong.</p>"
        "<p>This is good. You find the mistake at once, and your customer does not get a wrong price.</p>",
        code=L("<?php", *ORDER, 'order("Lava Maze", "three");'), error="Fatal error",
        after=ul("Try it and press Run. The yellow box gives the line of the call, because the mistake is there.", "Repair the call and run it again.")),
  learn("A type for prices",
        "<p>Prices such as 24.50 have a decimal part. The type <code>int</code> is wrong for them, because PHP cuts off the cents.</p>"
        "<p>Use <strong>float</strong>. It takes whole numbers too.</p><!--term-->",
        ["float"],
        code=L("<?php", "function half(float $p) {", "  return $p / 2;", "}", 'echo half(24.50) . "<br>";', "echo half(20);"), sent="12.25<br>10",
        after=ul("Try it and press Run.", "Change <code>float</code> to <code>int</code> and run it again. PHP shows a message, and the first answer is 12, not 12.25."),
        cheat=[{"code": "float $price", "say": "A number that can have a decimal part."}]),
  quiz("A function gets the number of players. Which type fits best?",
       ["int $players", "float $players", "string $players", "$players int"],
       "You cannot have half a player, so int is best. The type comes before the parameter."),
  learn("A value for lazy days",
        "<p>Most sales in the shop are 10% off. Must you type 10 in every call? No. Give the parameter a <strong>default value</strong>.</p><!--term-->"
        "<p>If the call has no second value, PHP uses 10. If it has one, PHP uses that.</p>",
        ["Default value"], image=img("php-default-value", ALT["default"]),
        code=L("<?php", *SALE, 'echo sale(20) . "<br>";', "echo sale(20, 50);"), sent="18<br>10",
        after=ul("Try it and press Run. The first call takes away 10%, and the second takes away 50%.", "Change <code>$off = 10</code> to <code>$off = 25</code> and run it again. Only the first answer changes."),
        cheat=[{"code": "function sale($p, $off = 10) { }", "say": "$off is 10 if the call does not give a value."}]),
  learn("A type for the answer",
        "<p>You can also say what the function gives back. Write a colon and a type after the round brackets: <code>: string</code>.</p>"
        "<p>You do not have to do this, but you will often see it in the code of other people.</p>",
        code=L("<?php", "function money(", "  float $p", "): string {", "  $t = number_format($p, 2);", '  return "$" . $t;', "}", "echo money(4.5);"), sent="$4.50",
        after=ul("Try it and press Run. The function promises to give back text."),
        remember=REM[4]),
  predict("what the page shows", L("<?php", "function star($n = 3) {", '  echo str_repeat("*", $n);', '  echo " ";', "}", "star();", "star(1);"),
          ["*** *", "* ***", "*** ***", "3 1"],
          "The first call gives no value, so $n is 3. In the second call, $n is 1. str_repeat repeats a text.", sent="*** * "),
  predict("what the page shows", L("<?php", "function add(", "  int $a, int $b", ") {", "  return $a + $b;", "}", 'echo add("2", 3);'),
          ["5", "23", "An error", "2"],
          "PHP can turn the text \"2\" into the number 2. So the sum is 2 + 3.", sent="5"),
  true_false("A parameter with a default value should come before the others.", False,
             "It should come last. Then you can leave out its value at the end of the call."),
  quiz("function gift($who, $what = \"card\") Which call stops the page?",
       ["gift();", 'gift("Ana");', 'gift("Ana", "game");', 'gift("card");'],
       "$who has no default value, so every call must give it. Only $what can be left out."),
  fill("Make a function for a message, with types and a default value.",
       L("<?php", "function hi([[string]] $who, ", "  [[int]] $n = 1) {", '  echo str_repeat("Hi ", $n);', "  echo $who;", "}", '[[hi("Ana")]];'), ["float", "hi(2)", "text"],
       "$who is text, so its type is string. $n is a whole number. The call gives only the name, so $n is 1."),
  task("Spot the bug: where are the cents?",
       "<p>Three games at 24.50 cost 73.50, but the page shows 72. Press <strong>Run</strong>, read the yellow box and change one word in the function.</p>",
       L("<?php", "function cost(", "  int $price,", "  int $qty", ") {", "  return $price * $qty;", "}", "$sum = cost(24.50, 3);", 'echo "Total: $sum";'),
       L("<?php", "function cost(", "  float $price,", "  int $qty", ") {", "  return $price * $qty;", "}", "$sum = cost(24.50, 3);", 'echo "Total: $sum";'),
       "Which parameter holds a price? Which type is right for a price?",
       code_has("\\bfloat\\s+\\$price", "The price has the type float", "Write <code>float $price</code>."), code_has("\\bint\\s+\\$qty", "The quantity is still an int", "Leave <code>int $qty</code> as it is."),
       shows("Total: 73.5"), gives("cost", [9.99, 2], 19.98, "The function must give back price times quantity, with the cents."), RUNS),
  task("Your turn: gift labels",
       "<p>The shop prints a label for every gift, such as <code>3 x Robo Race</code>.</p><ol>"
       "<li>Make a function <code>label</code> with two parameters: <code>$name</code>, which is text, and <code>$qty</code>, which is a whole number. Give both a type.</li>"
       "<li>Most people buy one game. Give <code>$qty</code> the default value 1.</li>"
       "<li><strong>Return</strong> the text of the label: the quantity, then <code>x</code>, then the name.</li>"
       "<li>Show two labels: <code>1 x Lava Maze</code>, without giving the quantity, and <code>3 x Robo Race</code>.</li></ol>",
       L("<?php", ""),
       L("<?php", "function label(", "  string $name,", "  int $qty = 1", ") {", '  return "$qty x $name";', "}", 'echo label("Lava Maze");', 'echo "<br>";', 'echo label("Robo Race", 3);'),
       'Start with function label( and put string $name, and int $qty = 1 on their own lines. In the block: return "$qty x $name";',
       makes("label"), code_has("\\bstring\\s+\\$name", "$name has the type string", "Write <code>string $name</code>."), code_has("\\bint\\s+\\$qty\\s*=\\s*1\\b", "$qty is an int with the default value 1", "Write <code>int $qty = 1</code>."),
       gives("label", ["Star Golf"], "1 x Star Golf", "Without a quantity, the label must start with 1. Use <code>return</code>, not <code>echo</code>."), gives("label", ["Star Golf", 12], "12 x Star Golf", "Put both parameters in the text: <code>\"$qty x $name\"</code>."),
       code_has("\\blabel\\s*\\(\\s*([\"'])Lava Maze\\1\\s*\\)", "Lava Maze is called with no quantity", "Write <code>label(\"Lava Maze\")</code>. The default value does the rest."), shows("1 x Lava Maze"), shows("3 x Robo Race"), RUNS),
 ]})

HEAD = L("<header>", "  <h1><?= $title ?></h1>", "</header>")
TOOLS = L("<?php", *HALF)

# ---------- Lesson 5 ----------
lessons.append({"id": "one-header-for-every-page", "title": "One Header for Every Page",
 "summary": "Keep the parts that every page needs in their own files, and load them with one line.",
 "steps": [
  learn("Share a file",
        "<p>A shop has many pages, and each one starts with the same header. If you copy it into 50 pages, you must change 50 files when the shop gets a new name.</p>"
        "<p>Put the header in its own file. Then <strong>include</strong> loads it into each page.</p><!--term-->"
        "<p>PHP puts the file into the page on the server. The browser gets one finished page.</p>",
        ["include"], image=img("php-include", ALT["include"]),
        code=L("<?php", 'include "header.php";', "?>", "<p>Our games</p>"), files={"header.php": L("<h1>Pixel Games Shop</h1>", "<p>Open 10 to 6</p>")}, sent="<h1>Pixel Games Shop</h1>\n<p>Open 10 to 6</p><p>Our games</p>",
        after=ul("Try it and press Run. Above the code there are now two tabs, one for each file.", "Click <code>header.php</code>, change the opening times and run the page again.", "Look at <strong>HTML sent</strong>. The word include is not there."),
        cheat=[{"code": 'include "header.php";', "say": "Puts the file header.php here."}]),
  quiz("Your site has 20 pages with include \"header.php\"; The shop gets a new name. How many files do you change?",
       ["1", "20", "21", "0"],
       "The name is only in header.php. Every page that includes this file shows the new name."),
  learn("The same header, another title",
        "<p>Each page needs its own title. The header can use a variable, just like a template.</p>"
        "<p>An included file sees the variables of the page. But PHP works from top to bottom, so give <code>$title</code> its value <strong>before</strong> the <code>include</code> line.</p>",
        code=L("<?php", '$title = "Our Games";', 'include "header.php";', "?>", "<p>Lava Maze</p>"), files={"header.php": HEAD}, sent="<header>\n  <h1>Our Games</h1>\n</header><p>Lava Maze</p>",
        after=ul("Try it and press Run.", "Change the title in <code>index.php</code> and run it again. You did not touch the header.", "Now put the <code>$title</code> line under the <code>include</code> line. What does the yellow box say?")),
  learn("A file for your functions",
        "<p>Functions can live in their own file too. Then every page of your site can use them.</p>"
        "<p>For this, use <strong>require</strong>. It does the same as <code>include</code>, but the page stops if the file is missing.</p><!--term-->"
        "<p>The file starts with its own <code>&lt;?php</code>. Without it, PHP sends your code to the page as text.</p>",
        ["require"],
        code=L("<?php", 'require "tools.php";', "$p = half(20);", 'echo "Now $p";'), files={"tools.php": TOOLS}, sent="Now 10",
        after=ul("Try it and press Run. The function is in <code>tools.php</code>, and the call is in <code>index.php</code>.", "Click <code>tools.php</code> and add a second function, <code>double</code>. Then call it in <code>index.php</code>."),
        cheat=[{"code": 'require "tools.php";', "say": "Loads a file that the page cannot work without."}]),
  learn("When the file is not there",
        "<p>A header is nice to have. If it is missing, visitors can still read the page, so <code>include</code> is fine: you get a warning, and the page goes on.</p>"
        "<p>Functions are different. Without them the page cannot work, so it is better to stop with <code>require</code>.</p>",
        image=img("php-include-or-require", ALT["missing"]),
        code=L("<?php", 'include "heder.php";', "?>", "<p>Our games</p>"), files={"header.php": L("<h1>Pixel Games Shop</h1>")}, error=["Warning", "Warning"],
        after=ul("Try it and press Run. The name of the file is not right, but <code>Our games</code> is still on the page.", "Change <code>include</code> to <code>require</code> and run it again. Now <code>Our games</code> is gone.", "Repair the name of the file.")),
  learn("Load functions only once",
        "<p>You cannot make the same function twice. So if a page loads <code>tools.php</code> two times, it stops with an error.</p>"
        "<p>On a big site this can happen by accident. Use <code>require_once</code>. If the file is already loaded, PHP skips the line.</p>",
        code=L("<?php", 'require_once "tools.php";', 'require_once "tools.php";', "echo half(9);"), files={"tools.php": TOOLS}, sent="4.5",
        after=ul("Try it and press Run.", "Delete <code>_once</code> in both lines and run it again. Read the yellow box."),
        cheat=[{"code": 'require_once "tools.php";', "say": "Loads the file, but never two times."}],
        remember=REM[5]),
  predict("what the page shows", L("<?php", 'echo "A";', 'include "part.php";', 'echo "C";'),
          ["ABC", "BAC", "ACB", "AC"],
          "PHP shows A, then the file with B, and then C.", files={"part.php": L("B")}, sent="ABC"),
  predict("what the page shows", L("<?php", "$n = 5;", 'include "part.php";', "$n = 8;"),
          ["5", "8", "58", "$n"],
          "The file is loaded when $n is 5. The new value comes too late.", files={"part.php": L("<?= $n ?>")}, sent="5"),
  true_false("The browser must download header.php as a second file.", False,
             "PHP puts the file into the page on the server. The browser gets one page."),
  quiz("The page cannot work without the functions in shop.php. Which line is best?",
       ['require "shop.php";', 'include "shop.php";', "require shop.php;", 'require "shop";'],
       "require stops the page if the file is missing. The file name needs quote marks and its ending."),
  fill("Load the functions and the header, with the title in the right place.",
       L("<?php", '[[require]] "tools.php";', '[[$title]] = "Prices";', 'include [["header.php"]];', "echo half(50);"), ["title", "header", "echo"],
       "Use require for functions. The title is a variable, and it gets its value before the header. The file name is in quote marks.") | {"test_files": {"tools.php": TOOLS, "header.php": HEAD}},
  task("Spot the bug: no title",
       "<p>The header should show <code>Our Shop</code>, but there is a warning. Press <strong>Run</strong> and read the yellow box. Then move one line in <code>index.php</code>.</p>",
       L("<?php", 'include "header.php";', '$title = "Our Shop";', "?>", "<p>Open every day</p>"), L("<?php", '$title = "Our Shop";', 'include "header.php";', "?>", "<p>Open every day</p>"),
       "PHP works from top to bottom. When it loads the header, $title must already have a value.",
       code_has("\\binclude|\\brequire", "Loads header.php", "Keep the line <code>include \"header.php\";</code>"), from_php("h1", "Our Shop", "The header shows Our Shop", "Move the <code>$title</code> line above the <code>include</code> line."),
       code_has("<h1>\\s*<\\?=\\s*\\$title", "header.php still uses $title", "Leave <code><?= $title ?></code> in <code>header.php</code>.", file="header.php"), shows("Open every day"), RUNS, files={"header.php": HEAD}),
  task("Your turn: add a footer",
       "<p>Give the page a header and a footer. You need to change <code>index.php</code> and <code>footer.php</code>. Use the tabs above the code.</p><ol>"
       "<li>In <code>index.php</code>, include <code>header.php</code>. Put the line under the line with <code>$title</code>.</li>"
       "<li>In <code>footer.php</code>, write a <code>footer</code> element with this paragraph in it: <code>&lt;p&gt;Pixel Games Shop&lt;/p&gt;</code></li>"
       "<li>At the end of <code>index.php</code>, include <code>footer.php</code>.</li></ol>",
       L("<?php", '$title = "Our Games";', "", "?>", "<p>Lava Maze</p>", "<p>Robo Race</p>", ""),
       L("<?php", '$title = "Our Games";', 'include "header.php";', "?>", "<p>Lava Maze</p>", "<p>Robo Race</p>", "<?php", 'include "footer.php";'),
       "At the end of index.php, PHP needs its tag again: write <?php on one line and include \"footer.php\"; on the next. footer.php holds only HTML, so it needs no <?php.",
       code_has("\\b(include|require)(_once)?\\s*\\(?\\s*[\"']header\\.php[\"']", "index.php loads header.php", "Write <code>include \"header.php\";</code> under the <code>$title</code> line."),
       from_php("h1", "Our Games", "The page has the title Our Games", "Include the header after <code>$title</code> gets its value."),
       code_has("<footer\\b[\\s\\S]*</footer>", "footer.php has a footer element", "Click the tab <code>footer.php</code>, and write <code><footer></code> and <code></footer></code>.", file="footer.php"),
       code_has("\\b(include|require)(_once)?\\s*\\(?\\s*[\"']footer\\.php[\"']", "index.php loads footer.php", "Write <code>include \"footer.php\";</code> at the end of <code>index.php</code>."),
       from_php("footer p", "Pixel Games Shop", "The footer is on the page", "The paragraph <code><p>Pixel Games Shop</p></code> goes inside the <code>footer</code> element, in <code>footer.php</code>."),
       in_order(["Our Games", "Lava Maze", "Robo Race", "Pixel Games Shop"], "The parts are in the right order", "First the header, then the games, and then the footer."), RUNS,
       files={"header.php": HEAD, "footer.php": L("")}, solution_files={"header.php": HEAD, "footer.php": L("<footer>", "  <p>Pixel Games Shop</p>", "</footer>")}),
 ]})

# ---------- Lesson 6 ----------
KIT = L("<?php", "function money(float $p) {", "  $t = number_format($p, 2);", '  return "$" . $t;', "}", "", "function sale(", "  float $p, int $off = 10", ") {", "  $cut = $p * $off / 100;", "  return $p - $cut;", "}", "",
        "function postage(float $t) {", "  if ($t >= 50) {", "    return 0;", "  }", "  return 4.50;", "}")
START = L("<?php", '$title = "Price toolkit";', '$game = "Robo Race";', "$price = 24.50;", "$qty = 2;", "$off = 20;")
IN_TOOLS = {"file": "tools.php"}
lessons.append({"id": "section-7-quiz-and-project", "title": "Section 7 Quiz and Project",
 "summary": "Check what you know about functions, parameters, return, types and include. Then build a price toolkit for the shop.",
 "steps": [
  learn("Section 7 review",
        "<p>Time to check what you have learned in Section 7.</p><ol><li>Answer eight quiz questions.</li><li>Fill in the gaps in two pieces of code.</li><li>Build the section project: Price toolkit.</li></ol>"
        "<p>Look at the picture. It shows the three files of the project. Which file will you need again on the next page of the shop?</p>",
        image=img("php-toolkit-files", ALT["kit"]), remember=REM[6]),
  predict("what the page shows", L("<?php", "function a($n) {", "  return $n + 1;", "}", "echo a(a(5));"),
          ["7", "6", "11", "55"],
          "PHP starts with the inside brackets. a(5) gives 6, and a(6) gives 7.", sent="7"),
  quiz("What is the difference between echo and return in a function?",
       ["echo shows a value, and return gives it back", "echo gives a value back, and return shows it", "return works only with numbers", "There is no difference"],
       "With return, the line that called the function gets the value and can use it."),
  predict("what the page shows", L("<?php", "function f($n) {", "  $n = $n * 10;", "}", "$n = 3;", "f($n);", "echo $n;"),
          ["3", "30", "0", "310"],
          "The function changes only its own copy. The $n of the page is still 3.", sent="3"),
  true_false("function pay(int $n = 2) can be called with pay();", True,
             "$n has a default value, so you can leave it out."),
  quiz("Which line makes a function that needs a price?",
       ["function tax(float $price) {", "function tax($price float) {", 'function tax("price") {', "function $tax($price) {"],
       "The type comes before the parameter, and the name of a function has no dollar sign."),
  quiz("The function vat is in tools.php, but PHP does not know it. What did you forget?",
       ['require "tools.php";', "echo tools.php;", "return tools.php;", "function vat();"],
       "A page can use the functions of another file only after it loads that file."),
  true_false("The lines in a function run when PHP reads the function for the first time.", False,
             "They run only when you call the function."),
  quiz("$x = total(5, 2); Now $x is empty. What is probably wrong?",
       ["The function has no return", "The function has two parameters", "$x has the wrong name", "The call needs quote marks"],
       "A function without return gives back nothing, so $x holds null."),
  fill("Make a function that gives back the longer price tag.",
       L("<?php", "function tag([[string]] $n, ", "  float $p = 5) {", '  [[return]] "$n: $p";', "}", 'echo [[tag]]("Pen");'), ["int", "$tag", "require"],
       "$n is text, so its type is string. return sends the text back. The call uses the name of the function. The page shows Pen: 5."),
  fill("Set the title, load the header, and load the functions.",
       L("<?php", '[[$title]] = "Sale";', '[[include]] "header.php";', '[[require]] "tools.php";'), ["return", "title", "function"],
       "The title comes first. Use include for the header, and require for the functions.") | {"test_files": {"tools.php": TOOLS, "header.php": HEAD}},
  task("Project: Price toolkit",
       "<p>Build a page that works out what a customer pays. The functions go in <code>tools.php</code>, so that every page of the shop can use them. Use the tabs above the code.</p><ol>"
       "<li>In <code>tools.php</code>, make the function <code>money</code>. It gets a price and <strong>returns</strong> it with a dollar sign and two decimal places. <code>money(24.5)</code> gives <code>$24.50</code></li>"
       "<li>In <code>tools.php</code>, make the function <code>sale</code>. It gets a price and a percentage, and returns the price after the discount. The default percentage is 10. <code>sale(20)</code> gives 18, and <code>sale(20, 50)</code> gives 10.</li>"
       "<li>In <code>tools.php</code>, make the function <code>postage</code>. It gets a total. It returns 0 if the total is 50 or more. If not, it returns 4.50.</li>"
       "<li>In <code>index.php</code>, under <code>$off</code>, include <code>header.php</code> and require <code>tools.php</code>.</li>"
       "<li>Show the price, the club price (use <code>sale</code> with its default 10%) and the sale price (use <code>sale</code> with <code>$off</code>). Use <code>money</code> for each one.</li>"
       "<li>The customer pays the sale price times <code>$qty</code>. Show the postage for this amount. Then show the total with the postage.</li></ol>"
       "<p>The total is $43.70. Press Run after each job.</p>"
       "<p><strong>Extra challenge:</strong> when all the checks pass, change <code>$qty</code> to 3. Why does the postage change?</p>",
       L(*START, "", "?>", "<h2><?= $game ?></h2>", "<p>Price: </p>", "<p>Club price: </p>", "<p>Sale price: </p>", "<p>Postage: </p>", "<p>Total: </p>"),
       L(*START, 'include "header.php";', 'require "tools.php";', "$club = sale($price);", "$now = sale($price, $off);", "$sum = $now * $qty;", "$post = postage($sum);", "$total = $sum + $post;", "?>", "<h2><?= $game ?></h2>",
         "<p>Price:", "<?= money($price) ?></p>", "<p>Club price:", "<?= money($club) ?></p>", "<p>Sale price:", "<?= money($now) ?></p>", "<p>Postage:", "<?= money($post) ?></p>", "<p>Total:", "<?= money($total) ?></p>"),
       "Do one job at a time. For the discount: $cut = $p * $off / 100; and then return $p - $cut; In index.php, store each answer in a variable before you show it, such as $now = sale($price, $off);",
       makes("money", **IN_TOOLS), makes("sale", **IN_TOOLS), makes("postage", **IN_TOOLS),
       code_has("\\brequire(_once)?\\s*\\(?\\s*[\"']tools\\.php[\"']", "index.php requires tools.php", "Write <code>require \"tools.php\";</code> under <code>$off</code>."),
       from_php("h1", "Price toolkit", "The page shows the header", "Write <code>include \"header.php\";</code> after the line with <code>$title</code>."),
       gives("money", [1250], "$1,250.00", "Use <code>number_format($p, 2)</code> and put a dollar sign in front. Send the text back with <code>return</code>.", **IN_TOOLS),
       gives("sale", [20], 18, "Give the second parameter the default value 10. Take the discount away from the price.", **IN_TOOLS), gives("sale", [40, 25], 30, "Use the percentage from the brackets: <code>$p * $off / 100</code> is the discount.", **IN_TOOLS),
       gives("postage", [49.99], 4.5, "A total under 50 costs 4.50 to post.", **IN_TOOLS), gives("postage", [50], 0, "From 50, postage is free. Use <code>>= 50</code>.", **IN_TOOLS),
       from_php("p", "Price: $24.50", "The page shows: Price: $24.50", "Put <code><?= money($price) ?></code> after <code>Price:</code>"),
       from_php("p", "Club price: $22.05", "The page shows: Club price: $22.05", "Use <code>sale($price)</code> with no second value, and then <code>money</code>."),
       from_php("p", "Sale price: $19.60", "The page shows: Sale price: $19.60", "Use <code>sale($price, $off)</code>, and then <code>money</code>."),
       from_php("p", "Postage: $4.50", "The page shows: Postage: $4.50", "First work out the sale price times <code>$qty</code>. Then use <code>postage</code> with that amount."),
       from_php("p", "Total: $43.70", "The page shows: Total: $43.70", "Add the postage to the sale price times <code>$qty</code>."),
       again("The page works for another game", "Use <code>$price</code>, <code>$qty</code> and <code>$off</code> in <code>index.php</code>. Do not type the numbers.", {"$price": 30, "$qty": 2, "$off": 50},
             shows("Club price: $27.00"), shows("Sale price: $15.00"), shows("Postage: $4.50"), shows("Total: $34.50")),
       again("Postage is free when the customer pays exactly $50", "The amount for <code>postage</code> is the sale price times <code>$qty</code>.", {"$price": 62.5, "$qty": 1, "$off": 20},
             shows("Sale price: $50.00"), shows("Postage: $0.00"), shows("Total: $50.00")),
       again("Postage looks at the amount for all the games", "Give <code>postage</code> the sale price times <code>$qty</code>, not the price of one game.", {"$price": 30, "$qty": 2, "$off": 10},
             shows("Sale price: $27.00"), shows("Postage: $0.00"), shows("Total: $54.00")),
       RUNS, project=True, files={"header.php": HEAD, "tools.php": L("<?php", "")}, solution_files={"header.php": HEAD, "tools.php": KIT}),
 ]})
LETTERS = "CADBDBACBDCADBCADACBDBCADCBADBCA"
set_letters(lessons, LETTERS[:sum(1 for l in lessons for s in l["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    s1.save("section-7.json", lessons)
