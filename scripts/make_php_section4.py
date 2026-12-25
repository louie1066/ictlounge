"""Builds content/php-course/section-4.json (PHP Basic, Section 4 Decisions). Run: python3 scripts/make_php_section4.py
Helpers, rules for the text and the meaning of each key: see scripts/make_php_section1.py. holds and code_has are in make_php_section2.py.
Test every task, example and prediction in real PHP: python3 scripts/test_php_course.py 4 (after python3 generate.py)."""
import make_php_section1 as s1
from make_php_section1 import L, PC, RUNS, fill, from_php, img, long_lines, predict, quiz, set_letters, shows, task, true_false, ul, uses   # noqa: F401
from make_php_section2 import code_has, holds

# Key word cards, as approved by Mark (25 Dec 2026)
T = {
    "Comparison": {"word": "Comparison", "say": "A question with the answer true or false.", "eg": "$price > 20", "mark": ">"},
    "Boolean": {"word": "Boolean", "say": "A value that is only true or false.", "eg": "$open = true;", "mark": "true"},
    "===": {"word": "===", "say": "Asks if two values are the same, and the same type.", "eg": "$age === 12", "mark": "==="},
    "!==": {"word": "!==", "say": "Asks if two values are different.", "eg": '$game !== "Maze"', "mark": "!=="},
    ">=": {"word": ">= and <=", "say": "The number itself counts too.", "eg": "$age >= 12", "mark": ">="},
    "var_dump": {"word": "var_dump", "say": "Shows a value and its type.", "eg": "var_dump(5 > 3); shows bool(true)", "mark": "var_dump"},
    "if": {"word": "if", "say": "Runs code only when the answer is true.", "eg": "if ($stock > 0) { }", "mark": "if"},
    "Condition": {"word": "Condition", "say": "The question in the brackets after if.", "eg": "$stock > 0"},
    "Block": {"word": "Block", "say": "The code between { and }.", "eg": '{ echo "In stock"; }', "mark": ["{", "}"]},
    "else": {"word": "else", "say": "Runs when the condition is false.", "eg": 'else { echo "Sold out"; }', "mark": "else"},
    "elseif": {"word": "elseif", "say": "Asks another question when the ones above are false.", "eg": "elseif ($t >= 50) { }", "mark": "elseif"},
    "Boundary": {"word": "Boundary", "say": "The number where the answer changes.", "eg": "50 in $t >= 50", "mark": "50"},
    "&&": {"word": "&&", "say": "And: both sides must be true.", "eg": "$age >= 12 && $age <= 17", "mark": "&&"},
    "||": {"word": "||", "say": "Or: one true side is enough.", "eg": '$day === "Sat" || $vip', "mark": "||"},
    "!": {"word": "!", "say": "Not: turns true into false, and false into true.", "eg": "!$open", "mark": "!"},
    "match": {"word": "match", "say": "Compares one value with a list and gives back a result.", "eg": "match ($area) { }", "mark": "match"},
    "=>": {"word": "=>", "say": "Points from a value to its result.", "eg": '"city" => 3,', "mark": "=>"},
    "default": {"word": "default", "say": "The result when nothing in the list fits.", "eg": "default => 5,", "mark": "default"},
}

REM = {
    1: ["One <code>=</code> stores a value. Three <code>===</code> compare two values.",
        "<code>\"5\" === 5</code> is false: one is text, the other is a number.",
        "Capital letters matter: <code>\"Maze\" === \"maze\"</code> is false.",
        "Do not put quote marks around true and false."],
    2: ["Put the condition in round brackets and the code in curly braces.",
        "Do not put a semicolon after <code>if (...)</code>. The block would always run.",
        "<code>else</code> has no condition.",
        "Only one of the two blocks runs."],
    3: ["PHP checks from top to bottom and stops at the first true one.",
        "With <code>&gt;=</code>, put the biggest number first.",
        "<code>else</code> comes last and catches everything that is left.",
        "Test the boundary: try 49, 50 and 51."],
    4: ["Write a full comparison on each side: <code>$a &gt; 3 &amp;&amp; $a &lt; 9</code>.",
        "<code>$g === \"Maze\" || \"Race\"</code> is always true. Write <code>$g ===</code> again.",
        "When you mix <code>&amp;&amp;</code> and <code>||</code>, use brackets to show what goes together."],
    5: ["Put a comma after each line in the list.",
        "Put a semicolon after the last <code>}</code>, because match gives back a value.",
        "<code>match</code> compares like <code>===</code>, so <code>\"5\"</code> does not fit <code>5</code>.",
        "Add a <code>default</code>. Without it, a value that is not in the list gives an error."],
    6: ["Use <code>if</code> for questions such as \"50 or more\". Use <code>match</code> for a list of exact values.",
        "Test your page with different values, not just one."],
}

ALT = {
    "signs": "Six signs that compare, with $age holding 12. $age > 12, more than, is false. $age < 12, less than, is false. $age >= 12, 12 or more, is true. $age <= 12, 12 or less, is true. $age === 12, the same, is true. $age !== 12, different, is false.",
    "same": "Four pairs compared with three equals signs. 5 and 5 are the same number: true. 5 in quote marks and 5 are text and a number: false. Maze and Maze are the same text: true. Maze and maze have different capital letters: false.",
    "path": "A path that splits in two. The question is: $stock > 0? If the answer is true, PHP goes to the if block and sends In stock. If it is false, PHP goes to the else block and sends Sold out. Then both paths join, and the page carries on.",
    "parts": "The parts of if and else. The condition, $stock > 0, is in round brackets after if. The first pair of curly braces holds the if block, which runs when the condition is true. The second pair holds the else block, which runs when the condition is false.",
    "ladder": "PHP reads three choices from top to bottom, with $t holding 60. First, $t >= 100 is false, so PHP goes on. Next, $t >= 50 is true, so PHP sends 10% off and stops. PHP does not read the last part, else.",
    "boundary": "A number line for the total. Below 50 there is no discount. From 50 to 99 it is 10% off. From 100 it is 20% off. 50 and 100 are the boundaries. 49 gives no discount, and 50 gives 10% off.",
    "andor": "Two tables. With and, true and true gives true. True and false, false and true, and false and false all give false. With or, true or true, true or false, and false or true all give true. Only false or false gives false.",
    "full": "The game is Quiz, and two conditions are tested. In the wrong one, the second side is only the text Race. PHP counts text as true, so the whole condition is always true. In the right one, each side is a full comparison with $g. Both are false, so the condition is false.",
    "match": "The parts of match. match looks at the value in $area, which is island. The list has three lines: city points to 3, island points to 8, and default points to 5. The line for island fits, so $post gets 8.",
    "choose": "Which one do you need? Use if for questions such as 50 or more, or for two questions at once. Use match for a list of exact values, such as city, island and farm.",
}

lessons = []


def learn(title, html, terms=(), **more):
    return s1.learn(title, html, (), **more) | {"terms": [T[t] for t in terms]}


def again(label, fail, values, *checks):
    """Runs the page again with other start values, so typed answers fail."""
    return {"type": "with", "set": values, "checks": list(checks), "label": label, "fail": fail}


def is_true(name, fail):
    return holds(name, True, f"{name} holds true", fail)


def is_false(name):
    return holds(name, False, f"{name} holds false", "")


ELSEIF = code_has("else\\s*if\\b", "Uses elseif", "Ask the second question with <code>elseif (...)</code>.")

# ---------- Lesson 1 ----------
lessons.append({"id": "comparing-values", "title": "Comparing Values",
 "summary": "Ask PHP questions with the answer true or false, and learn why three equals signs are safer.",
 "steps": [
  learn("True or false?",
        "<p>Is the game cheap? Is it sold out? Before a page can decide, it must ask a question.</p>"
        "<p>In PHP, such a question is a <strong>comparison</strong>. <code>&gt;</code> means more than, and <code>&lt;</code> means less than.</p><!--term-->"
        "<p>The answer is a <strong>Boolean</strong>. There are only two: <code>true</code> and <code>false</code>.</p><!--term-->"
        "<p>To see a Boolean, use <strong>var_dump</strong>. It shows <code>bool</code>, short for Boolean, and the answer in brackets.</p><!--term-->",
        ["Comparison", "Boolean", "var_dump"],
        code=L("<?php", "$price = 25;", "var_dump($price > 20);", "var_dump($price < 20);"), sent="bool(true)\nbool(false)\n",
        after=ul("Try it and press Run. 25 is more than 20, so the first answer is true.", "Change <code>$price</code> to 15 and run it again. Both answers change.", "Why not use <code>echo</code>? It shows true as 1, and it shows nothing at all for false."),
        cheat=[{"code": "$price > 20", "say": "Asks if $price is more than 20."}, {"code": "var_dump($open);", "say": "Shows the value and its type, such as bool(true)."}]),
  quiz("Which line puts a Boolean into $open?",
       ["$open = true;", '$open = "true";', '$open = "yes";', "$open === true;"],
       "true is a Boolean when it has no quote marks. With quote marks it is text. The last line only compares. It stores nothing."),
  learn("Does the number itself count?",
        "<p>A game is for players who are 12 <strong>or older</strong>. Ana is exactly 12. Can she play?</p>"
        "<p><code>$age &gt; 12</code> says no, because 12 is not more than 12. You need <code>&gt;=</code>, more than or the same.</p>"
        "<p><code>&lt;=</code> means less than or the same.</p><!--term-->",
        [">="], image=img("php-comparison-signs", ALT["signs"]),
        code=L("<?php", "$age = 12;", "var_dump($age > 12);", "var_dump($age >= 12);"), sent="bool(false)\nbool(true)\n",
        after=ul("Try it and press Run. Only the second answer is true.", "The equals sign comes last: <code>&gt;=</code>, not <code>=&gt;</code>."),
        cheat=[{"code": "$age >= 12", "say": "Asks if $age is 12 or more."}, {"code": "$age <= 17", "say": "Asks if $age is 17 or less."}]),
  quiz("A bag holds 5 games at most. Which comparison is true when the games fit?",
       ["$games <= 5", "$games < 5", "$games >= 5", "$games > 5"],
       "5 games still fit, so 5 must count too. $games < 5 would say no to exactly 5 games."),
  learn("The same, or different?",
        "<p>One <code>=</code> already has a job: it stores a value. To ask if two values are the same, write three: <code>===</code>.</p><!--term-->"
        "<p>To ask if they are different, write <code>!==</code>.</p><!--term-->"
        "<p>In other people's code you may see two signs, <code>==</code>. It is less strict: for <code>==</code>, the text <code>\"5\"</code> and the number 5 are the same. <code>===</code> also checks the type, so it gives fewer surprises. In this course we use <code>===</code>.</p>",
        ["===", "!=="], image=img("php-same-and-type", ALT["same"]),
        code=L("<?php", '$game = "Maze";', 'var_dump($game === "Maze");', 'var_dump($game === "maze");', 'var_dump($game !== "Race");'), sent="bool(true)\nbool(false)\nbool(true)\n",
        after=ul("Try it and press Run.", "Line 4 is false, because M and m are different letters for PHP.", "Line 5 is true: Maze and Race <strong>are</strong> different."),
        cheat=[{"code": '$game === "Maze"', "say": "Asks if $game is exactly Maze."}, {"code": '$game !== "Maze"', "say": "Asks if $game is anything but Maze."}]),
  predict("what the page shows", L("<?php", 'var_dump("5" === 5);'),
          ["bool(false)", "bool(true)", "5", "An error message"],
          '"5" is text and 5 is a number. The types are different, so === gives false.', sent="bool(false)\n"),
  learn("Be careful with decimals",
        "<p><code>round(4.4)</code> gives 4. So is it <code>=== 4</code>? No! PHP has two types of number: whole numbers (<code>int</code>) and numbers with a decimal point (<code>float</code>). <code>round</code> gives back a float, even when nothing comes after the point.</p>"
        "<p>So use <code>===</code> for text and whole numbers. For other numbers, <code>&gt;=</code> and <code>&lt;</code> work well.</p>",
        code=L("<?php", "$stars = round(4.4);", "var_dump($stars);", "var_dump($stars === 4);", "var_dump($stars >= 4);"), sent="float(4)\nbool(false)\nbool(true)\n",
        after=ul("Try it and press Run. The first line shows <code>float(4)</code>: that is the type and the value.", "Line 4 is false, because a float and an int are different types.", "Line 5 is true. <code>&gt;=</code> compares only the size."),
        remember=REM[1]),
  true_false("$game = \"Maze\"; asks if $game is Maze.", False,
             "One = stores a value. To ask the question, write $game === \"Maze\"."),
  fill("Ask two questions: is the price 20 or less, and is the game not Race?",
       L("<?php", "$price = 20;", '$game = "Maze";', "var_dump($price [[<=]] 20);", 'var_dump($game [[!==]] "Race");'), ["=", "=<", "==="],
       "<= counts 20 too. !== asks if the two texts are different. Both answers are true."),
  task("Spot the bug: 12 is not 12",
       "<p>Is the player 12? The page says <code>bool(false)</code>, but it should say <code>bool(true)</code>. There is no error message. Press <strong>Run</strong>, then look at the type of <code>$age</code>.</p>",
       L("<?php", '$age = "12";', "$ok = $age === 12;", "var_dump($ok);"), L("<?php", "$age = 12;", "$ok = $age === 12;", "var_dump($ok);"),
       "$age holds text. How do you write a number?",
       holds("$age", 12, "$age holds the number 12", "Make <code>$age</code> a number: no quote marks."),
       is_true("$ok", "Keep the comparison on line 3: <code>$ok = $age === 12;</code>"), shows("bool(true)"),
       again("It is false for another age", "Compare <code>$age</code> with 12. Do not type true.", {"$age": 13}, shows("bool(false)")), RUNS),
  task("Your turn: three questions",
       "<p>Keep the answers to three questions in variables. Compare, and do not type true or false.</p><ol>"
       "<li><code>$cheap</code>: is <code>$price</code> less than 20?</li>"
       "<li><code>$many</code>: is <code>$stock</code> 10 or more?</li>"
       "<li><code>$other</code>: is <code>$game</code> different from <code>\"Race\"</code>?</li></ol>"
       "<p>Then show each one with <code>var_dump</code>. All three must be true.</p>",
       L("<?php", "$price = 15;", "$stock = 10;", '$game = "Maze";'),
       L("<?php", "$price = 15;", "$stock = 10;", '$game = "Maze";', "$cheap = $price < 20;", "$many = $stock >= 10;", '$other = $game !== "Race";', "var_dump($cheap);", "var_dump($many);", "var_dump($other);"),
       "The first line is $cheap = $price < 20; Write the other two in the same way, with >= and !==.",
       is_true("$cheap", "Write <code>$cheap = $price < 20;</code>"), is_true("$many", "10 must count too: <code>$many = $stock >= 10;</code>"),
       is_true("$other", "Write <code>$other = $game !== \"Race\";</code>"), uses("var_dump", 3, "Shows all three with var_dump", "Write one <code>var_dump</code> line for each variable."),
       again("The answers change when the values change", "Compare <code>$price</code>, <code>$stock</code> and <code>$game</code>. Do not type true.", {"$price": 20, "$stock": 9, "$game": "Race"},
             is_false("$cheap"), is_false("$many"), is_false("$other")), RUNS),
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "if-and-else", "title": "if and else",
 "summary": "Run code only when a condition is true, and choose what happens when it is false.",
 "steps": [
  learn("Only when it is true",
        "<p>You can ask a question. Now let the page act on the answer. The word <strong>if</strong> runs code only when the answer is true.</p><!--term-->"
        "<p>After <code>if</code> comes the question, in round brackets. It is called the <strong>condition</strong>.</p><!--term-->"
        "<p>Then comes a <strong>block</strong>: the code in curly braces. PHP runs the block or skips it.</p><!--term-->",
        ["if", "Condition", "Block"],
        code=L("<?php", "$stock = 4;", "if ($stock > 0) {", '  echo "In stock";', "}"), sent="In stock",
        after=ul("Try it and press Run. The page shows <code>In stock</code>.", "Change <code>$stock</code> to 0 and run it again. PHP skips the block, so the page is empty.", "The two spaces before <code>echo</code> are for people. They show what is inside the block."),
        cheat=[{"code": "if ($stock > 0) { }", "say": "Runs the block only when $stock is more than 0."}]),
  quiz("Which line starts an if in the right way?",
       ["if ($age >= 12) {", "if $age >= 12 {", "if ($age >= 12); {", "if {$age >= 12} ("],
       "The condition goes in round brackets, and the block starts with a curly brace. There is no semicolon between them."),
  learn("Two paths",
        "<p>What should the page say when nothing is left? Add <strong>else</strong>. Its block runs when the condition is false.</p><!--term-->"
        "<p>PHP always takes one of the two paths, and never both.</p>",
        ["else"], image=img("php-if-else-path", ALT["path"]),
        code=L("<?php", "$stock = 0;", "if ($stock > 0) {", '  echo "In stock";', "} else {", '  echo "Sold out";', "}"), sent="Sold out",
        after=ul("Try it and press Run. The page shows <code>Sold out</code>.", "Change <code>$stock</code> to 3 and run it again. Now PHP takes the first path."),
        cheat=[{"code": "else { }", "say": "Runs its block when the condition is false."}]),
  predict("what the page shows", L("<?php", "$age = 12;", "if ($age > 12) {", '  echo "Play";', "} else {", '  echo "Wait";', "}"),
          ["Wait", "Play", "PlayWait", "Nothing"],
          "12 is not more than 12, so the condition is false and the else block runs.", sent="Wait"),
  learn("Decide first, show later",
        "<p>You do not have to use <code>echo</code> in a block. You can store a value there. Then the HTML below shows it. This keeps the decision and the page apart.</p>"
        "<p>Does a variable already hold true or false? Then it can be the condition on its own: <code>if ($open)</code>.</p>",
        image=img("php-if-else-parts", ALT["parts"]),
        code=L("<?php", "$open = true;", "if ($open) {", '  $sign = "Come in!";', "} else {", '  $sign = "Closed";', "}", "?>", "<h2><?= $sign ?></h2>"), sent="<h2>Come in!</h2>",
        after=ul("Try it and press Run. The heading says <code>Come in!</code>", "Change <code>true</code> to <code>false</code> and run it again.", "Do not write <code>\"false\"</code>. With quote marks it is text, and PHP counts that text as true."),
        cheat=[{"code": "if ($open) { }", "say": "Runs the block when $open holds true."}],
        remember=REM[2]),
  predict("what the page shows. Look closely at line 3", L("<?php", "$stock = 0;", "if ($stock > 0);", "{", '  echo "In stock";', "}"),
          ["In stock", "Nothing", "Sold out", "An error message"],
          "The semicolon ends the if too early. The block no longer belongs to it, so it always runs.", sent="In stock"),
  true_false("When the condition is true, PHP runs the if block and then the else block.", False,
             "PHP runs only one of them. When the condition is true, it skips the else block."),
  fill("Show Free when the price is 0. Show Buy for any other price.",
       L("<?php", "$price = 0;", "[[if]] ($price [[===]] 0) {", '  echo "Free";', "} [[else]] {", '  echo "Buy";', "}"), ["=", "then"],
       "=== asks if the price is 0. It is, so the page shows Free. else has no condition."),
  task("Spot the bug: always on sale",
       "<p>The price is 50, so the page should show only <code>Price: 50</code>. But it also says <code>Sale!</code>. Press <strong>Run</strong>, read the tip and delete one sign.</p>",
       L("<?php", "$price = 50;", "if ($price < 20); {", '  echo "Sale! ";', "}", 'echo "Price: $price";'), L("<?php", "$price = 50;", "if ($price < 20) {", '  echo "Sale! ";', "}", 'echo "Price: $price";'),
       "Look between the round bracket and the curly brace on line 3.",
       RUNS, shows("Price: 50"), {"type": "shows", "lacks": "Sale", "label": "The page does not say Sale", "fail": "The block still runs. Delete the semicolon after the condition."},
       again("It says Sale for a low price", "Keep the <code>if</code> and its block. Delete only the semicolon.", {"$price": 10}, shows("Sale! Price: 10"))),
  task("Your turn: free delivery",
       "<p>Orders of 40 or more get free delivery. The variable <code>$total</code> holds 45.</p><ol>"
       "<li>If <code>$total</code> is 40 or more, put <code>\"Free delivery\"</code> into <code>$note</code>.</li>"
       "<li>If not, put <code>\"Delivery costs 5\"</code> into <code>$note</code>.</li>"
       "<li>Show <code>$note</code> in the paragraph, with a short echo.</li></ol>",
       L("<?php", "$total = 45;", "", "?>", "<p></p>"),
       L("<?php", "$total = 45;", "if ($total >= 40) {", '  $note = "Free delivery";', "} else {", '  $note = "Delivery costs 5";', "}", "?>", "<p><?= $note ?></p>"),
       "Start with if ($total >= 40) { and store a text in $note in each block.",
       uses("if", 1, "Uses if", "Ask the question with <code>if (...)</code>."), uses("else", 1, "Uses else", "Add <code>else</code> with its own block."),
       holds("$note", "Free delivery"), from_php("p", "Free delivery", "The paragraph shows $note", "Put <code><?= $note ?></code> between the <code>p</code> tags."),
       again("It works for a total of 39", "In the <code>else</code> block, store <code>\"Delivery costs 5\"</code> in <code>$note</code>.", {"$total": 39}, shows("Delivery costs 5")),
       again("It works for a total of exactly 40", "40 must count too. Use <code>>=</code>.", {"$total": 40}, shows("Free delivery")), RUNS),
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "more-choices-with-elseif", "title": "More Choices with elseif",
 "summary": "Choose between three or more paths with elseif, and put the questions in the right order.",
 "steps": [
  learn("A third path",
        "<p>The shop has a bigger discount for a bigger order: 20% from 100, 10% from 50, and nothing below that. That makes three paths.</p>"
        "<p>Put <strong>elseif</strong> between <code>if</code> and <code>else</code>. It asks another question, but only when the ones above are false.</p><!--term-->"
        "<p>You can use as many <code>elseif</code> parts as you need.</p>",
        ["elseif"], image=img("php-elseif-ladder", ALT["ladder"]),
        code=L("<?php", "$t = 60;", "if ($t >= 100) {", '  echo "20% off";', "} elseif ($t >= 50) {", '  echo "10% off";', "} else {", '  echo "No discount";', "}"), sent="10% off",
        after=ul("Try it and press Run. The page shows <code>10% off</code>.", "Try 120 and then 30. Each time, PHP runs only one block."),
        cheat=[{"code": "elseif ($t >= 50) { }", "say": "Asks another question when the ones above are false."}]),
  quiz("$t holds 120. Both $t >= 100 and $t >= 50 are true. What does the example above show?",
       ["20% off", "10% off", "20% off and 10% off", "No discount"],
       "PHP stops at the first true question. It never gets to $t >= 50."),
  learn("The order matters",
        "<p>PHP reads from top to bottom and stops at the first true question. So what happens when the smaller number comes first?</p>"
        "<p>An order of 120 is also 50 or more. PHP stops there, and the customer gets the smaller discount. There is no error message.</p>"
        "<p>With <code>&gt;=</code>, start with the biggest number.</p>",
        code=L("<?php", "$t = 120;", "if ($t >= 50) {", '  echo "10% off";', "} elseif ($t >= 100) {", '  echo "20% off";', "}"), sent="10% off",
        after=ul("Try it and press Run. The page shows <code>10% off</code>, but it should be 20%.", "Change the order: put 100 with <code>20% off</code> first. Run it again.")),
  learn("Test the boundary",
        "<p>A <strong>boundary</strong> is the number where the answer changes. In the shop, 50 and 100 are boundaries.</p><!--term-->"
        "<p>Many mistakes hide there, such as <code>&gt;</code> in place of <code>&gt;=</code>. So test the number just below, the number itself and the number just above.</p>",
        ["Boundary"], image=img("php-boundary-line", ALT["boundary"]),
        code=L("<?php", "$t = 50;", "if ($t >= 50) {", '  echo "$t: 10% off";', "} else {", '  echo "$t: no discount";', "}"), sent="50: 10% off",
        after=ul("Try it and press Run. 50 gets the discount.", "Now test 49 and 51.", "Change <code>&gt;=</code> to <code>&gt;</code> and test 50 again. What is different?"),
        remember=REM[3]),
  predict("what the page shows", L("<?php", "$s = 3;", "if ($s >= 5) {", '  echo "Great";', "} elseif ($s >= 3) {", '  echo "Good";', "} else {", '  echo "Weak";', "}"),
          ["Good", "Great", "Weak", "GoodWeak"],
          "3 is not 5 or more. But it is 3 or more, so PHP shows Good and stops.", sent="Good"),
  quiz("A game is free for players under 6. The condition is $age < 6. Which three ages test the boundary best?",
       ["5, 6 and 7", "1, 2 and 3", "6, 16 and 60", "0, 10 and 20"],
       "The answer changes at 6. Test the number just below it, the number itself and the number just above it."),
  true_false("An elseif can come after the else.", False,
             "else comes last, because it catches everything that is left. PHP gives an error if an elseif comes after it."),
  fill("Show Hot from 25 degrees, Warm from 15 degrees, and Cold below that.",
       L("<?php", "$c = 15;", "if ($c >= [[25]]) {", '  echo "Hot";', "} [[elseif]] ($c >= [[15]]) {", '  echo "Warm";', "} [[else]] {", '  echo "Cold";', "}"), ["elif", "14"],
       "The biggest number comes first. 15 is the boundary for Warm, and >= counts it too."),
  task("Spot the bug: nobody gets gold",
       "<p>Players with 100 points or more get Gold. This player has 150 points, but the page says <code>Silver</code>. Press <strong>Run</strong>. Then put the two questions in the right order.</p>",
       L("<?php", "$points = 150;", "if ($points >= 50) {", '  echo "Silver";', "} elseif ($points >= 100) {", '  echo "Gold";', "} else {", '  echo "Bronze";', "}"),
       L("<?php", "$points = 150;", "if ($points >= 100) {", '  echo "Gold";', "} elseif ($points >= 50) {", '  echo "Silver";', "} else {", '  echo "Bronze";', "}"),
       "Which number should PHP check first? Remember to move the words too.",
       shows("Gold"),
       again("60 points still give Silver", "50 or more must give Silver, after the question about 100.", {"$points": 60}, shows("Silver")),
       again("10 points still give Bronze", "Keep the <code>else</code> block with Bronze.", {"$points": 10}, shows("Bronze")), RUNS),
  task("Your turn: how much is left?",
       "<p>Show visitors how many games are left. Put one text into <code>$msg</code>:</p>"
       + ul("20 or more: <code>Plenty</code>", "1 to 19: <code>Hurry</code>", "0: <code>Sold out</code>")
       + "<p>Then show <code>$msg</code> in the paragraph. The page must show <code>Hurry</code>. Test 20, 19, 1 and 0 too.</p>",
       L("<?php", "$stock = 8;", "", "?>", "<p></p>"),
       L("<?php", "$stock = 8;", "if ($stock >= 20) {", '  $msg = "Plenty";', "} elseif ($stock >= 1) {", '  $msg = "Hurry";', "} else {", '  $msg = "Sold out";', "}", "?>", "<p><?= $msg ?></p>"),
       "Start with the biggest number: if ($stock >= 20). Then elseif ($stock >= 1). else catches 0.",
       ELSEIF, holds("$msg", "Hurry"), from_php("p", "Hurry", "The paragraph shows $msg", "Put <code><?= $msg ?></code> between the <code>p</code> tags."),
       again("20 gives Plenty", "20 must count too. Use <code>>=</code>.", {"$stock": 20}, shows("Plenty")),
       again("19 and 1 give Hurry", "From 1 to 19, <code>$msg</code> must hold <code>Hurry</code>.", {"$stock": 19}, shows("Hurry"), again("", "", {"$stock": 1}, shows("Hurry"))),
       again("0 gives Sold out", "In the last block, store <code>\"Sold out\"</code>.", {"$stock": 0}, shows("Sold out")), RUNS),
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "and-or-not", "title": "And, Or, Not",
 "summary": "Join two questions with && and ||, and turn an answer around with !.",
 "steps": [
  learn("Both must be true",
        "<p>A club is for players from 12 to 17. That is two questions: is the player 12 or older, <strong>and</strong> 17 or younger?</p>"
        "<p>Join them with <code>&amp;&amp;</code>. The answer is true only when both sides are true.</p><!--term-->",
        ["&&"], image=img("php-and-or-tables", ALT["andor"]),
        code=L("<?php", "$a = 15;", "if ($a >= 12 && $a <= 17) {", '  echo "Welcome to the club";', "} else {", '  echo "Not this club";', "}"), sent="Welcome to the club",
        after=ul("Try it and press Run.", "Try 11 and 18. Each time, one side is false, so the whole condition is false.", "Write <code>$a</code> on both sides. <code>$a &gt;= 12 &amp;&amp; &lt;= 17</code> gives an error."),
        cheat=[{"code": "$a >= 12 && $a <= 17", "say": "True when both sides are true."}]),
  learn("One is enough",
        "<p>Delivery is free at the weekend. The day can be Saturday <strong>or</strong> Sunday.</p>"
        "<p>Join the questions with <code>||</code>. The answer is true when one side is true, or both.</p><!--term-->"
        "<p>You find the <code>|</code> key near Enter or Shift on most keyboards. On a phone, look on the second page of signs.</p>",
        ["||"],
        code=L("<?php", '$d = "Sun";', '$we = $d === "Sat"', '  || $d === "Sun";', "var_dump($we);"), sent="bool(true)\n",
        after=ul("Try it and press Run. The second side is true, and that is enough.", "Lines 3 and 4 are one statement, so the semicolon comes at the end of line 4.", "Change the day to <code>\"Mon\"</code> and run it again."),
        cheat=[{"code": '$d === "Sat" || $vip', "say": "True when at least one side is true."}]),
  quiz("$age holds 20 and $vip holds true. Which one is true?",
       ["$age < 18 || $vip", "$age < 18 && $vip", "$age < 18", "$age >= 21 && $vip"],
       "$age < 18 is false, but $vip is true. With ||, one true side is enough. With &&, both must be true."),
  learn("Turn it around",
        "<p>An exclamation mark means <strong>not</strong>. It turns true into false, and false into true.</p><!--term-->"
        "<p>So <code>if (!$open)</code> means: if the shop is not open.</p>",
        ["!"],
        code=L("<?php", "$open = false;", "if (!$open) {", '  echo "We are closed";', "}"), sent="We are closed",
        after=ul("Try it and press Run. <code>$open</code> is false, so <code>!$open</code> is true.", "Change <code>false</code> to <code>true</code> and run it again. The page is empty."),
        cheat=[{"code": "!$open", "say": "True when $open is false."}]),
  learn("Two traps",
        "<p><strong>Trap 1: half a question.</strong> In English you say: if the game is Maze or Race. In PHP, <code>$g === \"Maze\" || \"Race\"</code> does not work. The second side is only the text Race. PHP counts it as true, so the condition is always true. Write <code>$g ===</code> again.</p>"
        "<p><strong>Trap 2: a mix.</strong> When you use <code>&amp;&amp;</code> and <code>||</code> together, PHP does <code>&amp;&amp;</code> first, just as it multiplies before it adds. Use brackets to show what goes together.</p>",
        image=img("php-full-comparison", ALT["full"]),
        code=L("<?php", "$vip = true;", "$sale = false;", "$big = false;", "$a = $vip || $sale && $big;", "$b = ($vip || $sale) && $big;", "var_dump($a);", "var_dump($b);"), sent="bool(true)\nbool(false)\n",
        after=ul("Try it and press Run. The two answers are different.", "Line 5: PHP does <code>$sale &amp;&amp; $big</code> first. A VIP then gets true, even with a small order.", "Line 6: a VIP or a sale, <strong>and</strong> the order must be big. It is not, so the answer is false."),
        remember=REM[4]),
  predict("what the page shows", L("<?php", '$g = "Chess";', 'if ($g === "Go" || "Ludo") {', '  echo "Found";', "} else {", '  echo "Not found";', "}"),
          ["Found", "Not found", "Chess", "An error message"],
          'The second side is only the text "Ludo", and PHP counts it as true. So the page shows Found for every game.', sent="Found"),
  true_false("false || false gives true.", False,
             "With ||, at least one side must be true. Here both are false."),
  fill("A game costs from 10 to 20, and it is not sold out. Finish the condition.",
       L("<?php", "$p = 15;", "$out = false;", "$ok = $p >= 10 [[&&]] $p [[<=]] 20;", "if ($ok && [[!]]$out) {", '  echo "Buy it";', "}"), ["||", "=<"],
       "Both sides must be true, so use &&. $out is false, so !$out is true."),
  task("Spot the bug: every game is on sale",
       "<p>Only Maze and Race are on sale. The page should show <code>Full price</code> for Quiz, but it says <code>Sale</code>. Press <strong>Run</strong>, read the tip and fix line 4.</p>",
       L("<?php", '$g = "Quiz";', '$sale = $g === "Maze"', '  || "Race";', "if ($sale) {", '  echo "Sale";', "} else {", '  echo "Full price";', "}"),
       L("<?php", '$g = "Quiz";', '$sale = $g === "Maze"', '  || $g === "Race";', "if ($sale) {", '  echo "Sale";', "} else {", '  echo "Full price";', "}"),
       "Each side of || needs a full comparison. What is missing before \"Race\"?",
       shows("Full price"), again("Race is on sale", "Compare <code>$g</code> with <code>\"Race\"</code> after the <code>||</code>.", {"$g": "Race"}, shows("Sale")),
       again("Maze is on sale", "Keep the first comparison, <code>$g === \"Maze\"</code>.", {"$g": "Maze"}, shows("Sale")), RUNS),
  task("Your turn: who can come in?",
       "<p>The shop has a games night. A visitor needs a ticket <strong>or</strong> must be a VIP. The visitor must also be 12 or older.</p><ol>"
       "<li><code>$pass</code> holds true if the visitor has a ticket or is a VIP. Use <code>||</code>.</li>"
       "<li>If <code>$pass</code> is true <strong>and</strong> <code>$age</code> is 12 or more, show <code>Come in</code>. Use <code>&amp;&amp;</code>.</li>"
       "<li>If not, show <code>Sorry</code>.</li></ol>",
       L("<?php", "$age = 12;", "$ticket = false;", "$vip = true;"),
       L("<?php", "$age = 12;", "$ticket = false;", "$vip = true;", "$pass = $ticket || $vip;", "if ($pass && $age >= 12) {", '  echo "Come in";', "} else {", '  echo "Sorry";', "}"),
       "Write $pass = $ticket || $vip; Then use $pass && $age >= 12 as the condition.",
       code_has("\\|\\||\\bor\\b", "Uses ||", "Join the ticket and the VIP with <code>||</code>."), code_has("&&|\\band\\b", "Uses &&", "Join <code>$pass</code> and the age with <code>&&</code>."),
       is_true("$pass", "Write <code>$pass = $ticket || $vip;</code>"), shows("Come in"),
       again("A ticket works too", "One of the two is enough: a ticket or VIP.", {"$ticket": True, "$vip": False}, shows("Come in")),
       again("No ticket and no VIP: Sorry", "In the <code>else</code> block, show <code>Sorry</code>.", {"$vip": False}, shows("Sorry")),
       again("An 11-year-old VIP: Sorry", "The age must be 12 or more, for VIPs too.", {"$age": 11}, shows("Sorry")), RUNS),
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "choosing-with-match", "title": "Choosing with match",
 "summary": "Pick a result from a list of exact values with match, => and default.",
 "steps": [
  learn("A list of answers",
        "<p>The price of postage depends on the area: city 3, island 8. You could write a long <code>if</code> and <code>elseif</code>. With a list of exact values, <strong>match</strong> is shorter.</p><!--term-->"
        "<p>Each line has a value, then an arrow, then a result. The arrow is <code>=&gt;</code>.</p><!--term-->"
        "<p>What if the area is not in the list? Then PHP takes the line that starts with <strong>default</strong>.</p><!--term-->",
        ["match", "=>", "default"], image=img("php-match-parts", ALT["match"]),
        code=L("<?php", '$area = "island";', "$post = match ($area) {", '  "city" => 3,', '  "island" => 8,', "  default => 5,", "};", 'echo "Postage: $post";'), sent="Postage: 8",
        after=ul("Try it and press Run. The page shows <code>Postage: 8</code>.", "Change <code>\"island\"</code> on line 2 to <code>\"city\"</code>, and then to <code>\"farm\"</code>.", "<code>match</code> gives back the result, and <code>$post</code> keeps it. That is why there is a semicolon at the end."),
        cheat=[{"code": "$post = match ($area) { };", "say": "Finds the line that fits $area and gives back its result."}, {"code": "default => 5,", "say": "The result when no other line fits."}]),
  quiz("In the example, $area holds \"farm\". What does the page show?",
       ["Postage: 5", "Postage: 3", "Postage: 0", "An error message"],
       "farm is not in the list, so PHP takes the default line, 5."),
  learn("Exact, and no surprises",
        "<p><code>match</code> compares like <code>===</code>. The type and the capital letters must be the same. <code>\"City\"</code> does not fit <code>\"city\"</code>.</p>"
        "<p>Do two values have the same result? Put them on one line, with a comma between them.</p>"
        "<p>Did you forget the <code>default</code> line? Then PHP stops with a fatal error when nothing fits.</p>",
        code=L("<?php", '$day = "Sun";', "$opens = match ($day) {", '  "Sat", "Sun" => 10,', '  "Mon" => 14,', "  default => 9,", "};", 'echo "We open at $opens";'), sent="We open at 10",
        after=ul("Try it and press Run. Sat and Sun share one line.", "Change the day to <code>\"sun\"</code> with a small s. Now PHP takes the default line."),
        cheat=[{"code": '"Sat", "Sun" => 10,', "say": "Two values with the same result."}]),
  learn("if or match?",
        "<p>Look at the question. Is it about a range, such as 50 or more? Use <code>if</code>. Is it a list of exact values, such as names or codes? Use <code>match</code>.</p>"
        "<p>You can use both on the same page.</p>",
        image=img("php-if-or-match", ALT["choose"]), remember=REM[5]),
  predict("what the page shows", L("<?php", '$n = "5";', "echo match ($n) {", '  5 => "number",', '  "5" => "text",', '  default => "other",', "};"),
          ["text", "number", "other", "numbertext"],
          '$n holds the text "5". match checks the type too, so the line with the number 5 does not fit.', sent="text"),
  quiz("Which job is best for match?",
       ["Turn a country code into a country name", "Check if a price is under 20", "Check if a player is from 12 to 17", "Add 5 to a total"],
       "Country codes are a list of exact values. The next two are questions about a range, so they need if. The last one is only a sum."),
  true_false("Without a default line, match gives an error when nothing fits.", True,
             "PHP stops with a fatal error. A default line gives a result for every other value."),
  fill("Give each size its price. Any other size costs 20.",
       L("<?php", '$size = "L";', "$cost = [[match]] ($size) {", '  "S" [[=>]] 10,', '  "L" => 15,', "  [[default]] => 20,", "[[};]]", "echo $cost;"), ["->", "else", "}"],
       "=> points from the size to its price. match gives back a value, so the statement ends with a semicolon after the last curly brace."),
  task("Spot the bug: an unknown code",
       "<p>The code <code>A9</code> is not in the list. The page should show <code>Discount: 0</code>. Press <strong>Run</strong> and read the yellow box. Then add one line to the list.</p>",
       L("<?php", '$code = "A9";', "$off = match ($code) {", '  "A5" => 5,', '  "B10" => 10,', "};", 'echo "Discount: $off";'),
       L("<?php", '$code = "A9";', "$off = match ($code) {", '  "A5" => 5,', '  "B10" => 10,', "  default => 0,", "};", 'echo "Discount: $off";'),
       "Which line catches every value that is not in the list? Its result must be 0.",
       RUNS, uses("default", 1, "Has a default line", "Add <code>default => 0,</code> before the last curly brace."), shows("Discount: 0"),
       again("The code B10 still works", "Keep the lines for <code>A5</code> and <code>B10</code>.", {"$code": "B10"}, shows("Discount: 10")),
       again("Any other code gives 0", "Use <code>default</code>, not a line for A9 only.", {"$code": "ZZ"}, shows("Discount: 0"))),
  task("Your turn: find the shelf",
       "<p>Each type of game has its own shelf. Use <code>match</code> to put the shelf into <code>$shelf</code>:</p>"
       + ul('<code>"Puzzle"</code> is on shelf <code>"A"</code>.', '<code>"Racing"</code> is on shelf <code>"B"</code>.', 'Every other type is on shelf <code>"C"</code>.')
       + "<p>Then show the shelf in the paragraph: <code>Shelf B</code>.</p>",
       L("<?php", '$type = "Racing";', "", "?>", "<p>Shelf </p>"),
       L("<?php", '$type = "Racing";', "$shelf = match ($type) {", '  "Puzzle" => "A",', '  "Racing" => "B",', '  default => "C",', "};", "?>", "<p>Shelf <?= $shelf ?></p>"),
       'Start with $shelf = match ($type) { and write one line for each type, such as "Puzzle" => "A", End with };',
       uses("match", 1, "Uses match", "Choose the shelf with <code>match ($type)</code>."), holds("$shelf", "B"),
       from_php("p", "Shelf B", "The paragraph shows: Shelf B", "Put <code><?= $shelf ?></code> after <code>Shelf</code>."),
       again("Puzzle is on shelf A", "Add the line <code>\"Puzzle\" => \"A\",</code>", {"$type": "Puzzle"}, shows("Shelf A")),
       again("Every other type is on shelf C", "Add the line <code>default => \"C\",</code>", {"$type": "Sport"}, shows("Shelf C")), RUNS),
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "section-4-quiz-and-project", "title": "Section 4 Quiz and Project",
 "summary": "Check what you know about comparing, if, elseif, &&, || and match. Then build a discount checker.",
 "steps": [
  learn("Section 4 review",
        "<p>Time to check what you have learned in Section 4.</p><ol><li>Answer eight quiz questions.</li><li>Fill in the gaps in two pieces of code.</li><li>Build the section project: Discount checker.</li></ol>"
        "<p>Look at the picture. In a shop, which questions need <code>if</code>, and which ones need <code>match</code>?</p>",
        image=img("php-if-or-match", ALT["choose"]), remember=REM[6]),
  quiz("Which one asks if $n is the number 8?",
       ["$n === 8", "$n = 8", '$n === "8"', "$n => 8"],
       "Three equals signs compare. One = stores a value, \"8\" is text, and => belongs in a match."),
  predict("what the page shows", L("<?php", "$t = 100;", "if ($t > 100) {", '  echo "A";', "} elseif ($t >= 50) {", '  echo "B";', "} else {", '  echo "C";', "}"),
          ["B", "A", "C", "AB"],
          "100 is not more than 100, so the first question is false. 100 is 50 or more, so the page shows B.", sent="B"),
  true_false('"Lava" === "lava" is true.', False,
             "Capital and small letters are different for PHP, so the answer is false."),
  quiz("A ride is for people who are 120 cm or taller. Which condition is right?",
       ["$cm >= 120", "$cm > 120", "$cm <= 120", "$cm === 120"],
       "A person of exactly 120 cm can ride too, so use >=."),
  predict("what the page shows", L("<?php", "$rain = false;", "$cold = true;", "if ($rain || $cold) {", '  echo "Coat ";', "}", "if ($rain && $cold) {", '  echo "Umbrella";', "}"),
          ["Coat", "Umbrella", "Coat Umbrella", "Nothing"],
          "With ||, one true side is enough. With &&, both sides must be true, and $rain is false.", sent="Coat "),
  quiz('Which condition is true only for the games "Maze" and "Race"?',
       ['$g === "Maze" || $g === "Race"', '$g === "Maze" || "Race"', '$g === "Maze" && $g === "Race"', '$g !== "Maze" || $g !== "Race"'],
       "Each side needs a full comparison. With &&, the game would have to be both at the same time."),
  quiz("Where does a match need a semicolon?",
       ["After the last curly brace", "After each line in the list", "After match ($area)", "Nowhere"],
       "match gives back a value, so the statement ends after the last curly brace. The lines in the list end with a comma."),
  quiz("Your page gives a discount from 50. Which values should you test first?",
       ["49, 50 and 51", "Only 50", "10, 20 and 30", "100, 200 and 300"],
       "Mistakes often hide at the boundary. Test just below it, on it and just above it."),
  fill("Show Open from 9 to 17, but not on a holiday.",
       L("<?php", "$h = 10;", "$holiday = false;", "$ok = $h >= 9 [[&&]] $h <= 17;", "if ($ok && [[!]]$holiday) {", '  echo "Open";', "} [[else]] {", '  echo "Closed";', "}"), ["||", "elseif"],
       "Both questions about the hour must be true. ! turns false into true, because it is not a holiday."),
  fill("Give each prize its name. All other places get Thanks.",
       L("<?php", "$place = 2;", "$prize = [[match]] ($place) {", '  1 => "Gold",', '  2 [[=>]] "Silver",', '  [[default]] => "Thanks",', "};", "echo $prize;"), ["if", "=", "else"],
       "match finds the line for 2, so $prize holds Silver. default catches every other place."),
  task("Project: Discount checker",
       "<p>Build a page that works out what a customer pays. The total, the customer and the area are ready. Decide everything at the top. Then fill the gaps in the HTML.</p><ol>"
       "<li><code>$off</code> is the discount in percent: 20 for a total of 100 or more, 10 for 50 or more, and 0 for less.</li>"
       "<li>Add 5 to <code>$off</code> if <code>$vip</code> is true <strong>or</strong> <code>$code</code> is <code>\"A5\"</code>.</li>"
       "<li>Take the discount off. Copy these two lines:<br><code>$cut = $total * $off / 100;</code><br><code>$pay = $total - $cut;</code><br>The first line works out the discount in dollars.</li>"
       "<li><code>$post</code> is the postage. Use <code>match</code>: <code>\"city\"</code> is 3, <code>\"island\"</code> is 8, and every other area is 5.</li>"
       "<li>If the customer is a VIP <strong>and</strong> <code>$pay</code> is 60 or more, set <code>$post</code> to 0.</li>"
       "<li>Add <code>$post</code> to <code>$pay</code>. Show the discount, the postage and the price to pay. The price needs two decimal places.</li></ol>"
       "<p>The page must show a discount of 15%, postage of $0 and <code>$68.00</code> to pay. Press Run after each job.</p>"
       "<p><strong>Extra challenge:</strong> when all the checks pass, change <code>$vip</code> to false and the area to <code>\"island\"</code>. What does the customer pay now?</p>",
       L("<?php", "$total = 80;", "$vip = true;", '$code = "";', '$area = "city";', "", "?>", "<h2>Discount checker</h2>", "<p>Discount: %</p>", "<p>Postage: $</p>", "<p>To pay: $</p>"),
       L("<?php", "$total = 80;", "$vip = true;", '$code = "";', '$area = "city";',
         "if ($total >= 100) {", "  $off = 20;", "} elseif ($total >= 50) {", "  $off = 10;", "} else {", "  $off = 0;", "}",
         'if ($vip || $code === "A5") {', "  $off += 5;", "}",
         "$cut = $total * $off / 100;", "$pay = $total - $cut;",
         "$post = match ($area) {", '  "city" => 3,', '  "island" => 8,', "  default => 5,", "};",
         "if ($vip && $pay >= 60) {", "  $post = 0;", "}",
         "$pay += $post;", "$show = number_format(", "  $pay, 2", ");", "?>",
         "<h2>Discount checker</h2>", "<p>Discount: <?= $off ?>%</p>", "<p>Postage: $<?= $post ?></p>", "<p>To pay: $<?= $show ?></p>"),
       "Do the jobs in order. Job 1 needs if, elseif and else. Jobs 2 and 5 each need their own if, with no else. Keep the formatted price in a new variable, such as $show.",
       ELSEIF, holds("$off", 15, "$off holds 15", "At the end, <code>$off</code> must hold 15: 10 for the total, and 5 more for the VIP."),
       uses("match", 1, "Uses match for the postage", "Choose the postage with <code>match ($area)</code>."),
       holds("$post", 0, "$post holds 0: free postage", "This VIP pays 68, which is 60 or more. So set <code>$post = 0;</code> in an <code>if</code>, after the <code>match</code>."),
       holds("$pay", 68, "$pay holds 68", "<code>$pay</code> must hold 68. Copy the two lines from job 3, then add <code>$post</code>. Keep the formatted price in another variable, such as <code>$show</code>."),
       from_php("p", "Discount: 15%", "The page shows: Discount: 15%", "Put <code><?= $off ?></code> before the <code>%</code> sign."),
       from_php("p", "Postage: $0", "The page shows: Postage: $0", "Put <code><?= $post ?></code> after <code>Postage: $</code>"),
       from_php("p", "To pay: $68.00", "The page shows: To pay: $68.00", "Use <code>number_format</code> with two decimal places, and put the result after <code>To pay: $</code>"),
       again("The code A5 works without VIP", "Job 2: the discount grows for a VIP <strong>or</strong> for the code A5. Job 5: only a VIP gets free postage.", {"$vip": False, "$code": "A5"}, shows("Discount: 15%"), shows("Postage: $3"), shows("To pay: $71.00")),
       again("A total of exactly 50 gets 10%", "50 must count too. For this small order, a VIP still pays postage.", {"$total": 50}, shows("Discount: 15%"), shows("Postage: $3"), shows("To pay: $45.50")),
       again("A total of exactly 100 gets 20%", "100 must count too, and any other area costs 5.", {"$total": 100, "$vip": False, "$area": "town"}, shows("Discount: 20%"), shows("Postage: $5"), shows("To pay: $85.00")),
       again("A small order gets no discount", "In the <code>else</code> block, set <code>$off</code> to 0. The island costs 8.", {"$total": 40, "$vip": False, "$area": "island"}, shows("Discount: 0%"), shows("Postage: $8"), shows("To pay: $48.00")),
       RUNS, project=True),
 ]})
LETTERS = "BDACBDCABDCBADBCADBCDABCADCBDACB"
set_letters(lessons, LETTERS[:sum(1 for l in lessons for s in l["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    s1.save("section-4.json", lessons)
