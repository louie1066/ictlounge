"""Builds content/php-course/section-5.json (PHP Basic, Section 5 Loops). Run: python3 scripts/make_php_section5.py
Helpers, rules for the text and the meaning of each key: see scripts/make_php_section1.py. holds and code_has are in make_php_section2.py.
"ended" on an example that never stops says how the engine ends it, for the test only.
Test every task, example and prediction in real PHP: python3 scripts/test_php_course.py 5 (after python3 generate.py)."""
import make_php_section1 as s1
from make_php_section1 import L, PC, RUNS, fill, from_php, img, long_lines, predict, quiz, set_letters, shows, task, true_false, ul, uses   # noqa: F401
from make_php_section2 import code_has, holds
from make_php_section4 import again

# Key word cards, as approved by Mark (25 Dec 2026)
T = {
    "Loop": {"word": "Loop", "say": "Code that runs again and again.", "eg": "for (...) { }", "mark": "for"},
    "for": {"word": "for", "say": "Repeats a block, using a start, a condition and a step.", "eg": "for ($i = 1; $i <= 5; $i++) { }", "mark": "for"},
    "Counter": {"word": "Counter", "say": "The variable that counts the repeats.", "eg": "$i = 1", "mark": "$i"},
    "Step": {"word": "Step", "say": "The part that changes the counter after each repeat.", "eg": "$i++", "mark": "$i++"},
    "while": {"word": "while", "say": "Repeats a block as long as the condition is true.", "eg": "while ($saved < 60) { }", "mark": "while"},
    "Update": {"word": "Update", "say": "The line in the loop that changes the value being tested.", "eg": "$saved += 15;", "mark": "+="},
    "Endless loop": {"word": "Endless loop", "say": "A loop that never stops, because its condition never becomes false.", "eg": "while (true) { }", "mark": "true"},
    "Trace table": {"word": "Trace table", "say": "A table that shows each value, one repeat at a time.", "eg": "$i: 1, 2, 3", "mark": "1, 2, 3"},
    "Generate": {"word": "Generate", "say": "Make HTML with code, not by typing it.", "eg": 'echo "<li>Level $i</li>";', "mark": "echo"},
    "\\n": {"word": "\\n", "say": "Starts a new line in the HTML sent.", "eg": '"</li>\\n"', "mark": "\\n"},
    "tr": {"word": "<tr>", "say": "One row of a table.", "eg": 'echo "<tr>";', "mark": "<tr>"},
    "td": {"word": "<td>", "say": "One cell in a row.", "eg": 'echo "<td>$i</td>";', "mark": ["<td>", "</td>"]},
    "th": {"word": "<th>", "say": "A heading cell.", "eg": "<th>Price</th>", "mark": ["<th>", "</th>"]},
}

REM = {
    1: ["Put semicolons between the three parts: start, condition, step.",
        "Do not put a semicolon after the last round bracket. The block would run only once.",
        "<code>$i &lt;= 5</code> includes 5. <code>$i &lt; 5</code> stops at 4.",
        "To count down, use <code>&gt;=</code> and <code>$i--</code>."],
    2: ["Use <code>for</code> when you know how many repeats you need. Use <code>while</code> when you do not.",
        "Give the variable a start value before the loop.",
        "If the condition is false at the start, the block never runs."],
    3: ["Something in the loop must change the value being tested.",
        "Check the direction: <code>$i--</code> never gets up to 5.",
        "Test with <code>&lt;</code> or <code>&lt;=</code>, not <code>!==</code>. A loop can jump over the exact number.",
        "If your code does not stop, press the Stop button."],
    4: ["Put <code>&lt;ul&gt;</code> before the loop and <code>&lt;/ul&gt;</code> after it. Only <code>&lt;li&gt;</code> goes inside.",
        "Use double quotes, so that <code>$i</code> becomes its number.",
        "<code>\\n</code> also needs double quotes. It does not change how the page looks."],
    5: ["Each repeat makes one row: open <code>&lt;tr&gt;</code>, send the cells, close <code>&lt;/tr&gt;</code>.",
        "Put the heading row before the loop.",
        "Do the sum first: in quotes, <code>\"$i * 7\"</code> is only text.",
        "Set a total to 0 before the loop, not inside it."],
    6: ["Check the first and last rows. Loops often run one time too many or too few.",
        "Put a line inside the loop to repeat it, and outside to run it once."],
}

ALT = {
    "why": "Two ways to send Level 1 to Level 5. Without a loop there are five echo lines. With a loop there are three lines: for with the counter $i from 1 to 5, one echo line, and a closing curly brace. Both send the same five levels.",
    "parts": "The three parts of a for loop, with semicolons between them. Start: $i = 1 runs once. Condition: $i <= 5 is checked before each repeat. Step: $i++ runs after each repeat.",
    "path": "The path of a for loop. First the start, $i = 1. Then the question, $i <= 5? If the answer is true, PHP runs the block, then does the step, $i++, and goes back to the question. If it is false, the page carries on after the loop.",
    "saving": "Saving 15 a week for a game that costs 60. After week 1 there is 15, after week 2 there is 30, after week 3 there is 45, and after week 4 there is 60. The condition $saved < 60 is now false, so the loop stops.",
    "choose": "Which loop do you need? Use for when you know how many repeats you need: 10 rows, 5 stars, or 7 days. Use while when you do not know: until there is enough money, until the dice shows 6, or until the stock is 0.",
    "trace": "A trace table for a loop that starts at 1, adds 2 each time, and has the condition $i <= 5. $i is 1: true, sends 1. $i is 3: true, sends 3. $i is 5: true, sends 5. $i is 7: false, so the loop stops.",
    "causes": "Three causes of an endless loop, and how to fix them. No update: add $i++. The wrong direction, $i-- with $i <= 5: use $i++. The counter jumps over 10, with the condition $i !== 10: use $i < 10.",
    "list": "What goes inside the loop? The opening ul tag is before the loop and is sent once. The li line is inside the loop and is sent three times: Level 1, Level 2, Level 3. The closing ul tag is after the loop and is sent once.",
    "row": "One repeat makes one row. The code sends an opening tr tag, a cell with $i, a cell with $cost, and a closing tr tag. In the table, the headings Games and Cost come first. Then the rows are 1 and 20, 2 and 40, 3 and 60.",
    "total": "A running total in a loop. $sum starts at 0 before the loop. When $i is 1, $sum is 1. When $i is 2, $sum is 3. When $i is 3, $sum is 6. When $i is 4, $sum is 10. After the loop, the page shows 10.",
}

lessons = []


def learn(title, html, terms=(), **more):
    return s1.learn(title, html, (), **more) | {"terms": [T[t] for t in terms]}


def lacks(text, label, fail):
    return {"type": "shows", "lacks": text, "label": label, "fail": fail}


def in_order(texts, label, fail):
    """These texts are on the page in this order. The sum in the first cell can be 7 x 1, 7x1 or 7 * 1: only its last number is checked."""
    return {"type": "shows", "texts": texts, "label": label, "fail": fail}


def once(pattern, label, fail):
    """The code has this at most one time, so the loop does the repeating."""
    return {"type": "code_lacks", "pattern": f"{pattern}[\\s\\S]*{pattern}", "label": label, "fail": fail}


def rows(selector, n, label, fail):
    """Exactly n of these elements are on the page."""
    return {"type": "count", "selector": selector, "min": n, "max": n, "label": label, "fail": fail}


FOR = uses("for", 1, "Uses a for loop", "Repeat the line with <code>for (...) { }</code>.")
WHILE = uses("while", 1, "Uses a while loop", "Repeat the block with <code>while (...) { }</code>.")
ONE_ECHO = once("\\becho\\b", "The loop does the repeating", "Use only one <code>echo</code> line. Let the loop repeat it.")

# ---------- Lesson 1 ----------
lessons.append({"id": "the-for-loop", "title": "The for Loop",
 "summary": "Repeat code with a for loop, and count up, down and in bigger steps.",
 "steps": [
  learn("Write it once",
        "<p>A game has 5 levels, and the page must show them all. You can write five <code>echo</code> lines. But what about 100 levels?</p>"
        "<p>Computers are good at repeating things. A <strong>loop</strong> runs the same code again and again.</p><!--term-->"
        "<p>One kind of loop starts with the word <strong>for</strong>. The code to repeat goes in a block, in curly braces.</p><!--term-->",
        ["Loop", "for"], image=img("php-why-loops", ALT["why"]),
        code=L("<?php", "for ($i = 1; $i <= 5; $i++) {", '  echo "<p>Level $i</p>";', "}"), sent="".join(f"<p>Level {i}</p>" for i in range(1, 6)),
        after=ul("Try it and press Run. One <code>echo</code> line sends five paragraphs.", "Change <code>$i &lt;= 5</code> to <code>$i &lt;= 20</code> and run it again. You changed one number, and the page has 20 levels."),
        cheat=[{"code": "for ($i = 1; $i <= 5; $i++) { }", "say": "Runs the block 5 times. $i counts from 1 to 5."}]),
  learn("Three parts",
        "<p>The round brackets hold three parts, with semicolons between them:</p><ol>"
        "<li><strong>Start:</strong> <code>$i = 1</code> makes the <strong>counter</strong>. This happens once.</li>"
        "<li><strong>Condition:</strong> <code>$i &lt;= 5</code> is a question, as in <code>if</code>. PHP asks it before each repeat.</li>"
        "<li><strong>Step:</strong> <code>$i++</code> adds 1. This happens after each repeat.</li></ol><!--term--><!--term-->"
        "<p>Many programmers call the counter <code>$i</code>, but you can choose another name.</p>",
        ["Counter", "Step"], image=img("php-for-parts", ALT["parts"]),
        code=L("<?php", "for ($i = 1; $i <= 3; $i++) {", '  echo "Tick $i. ";', "}", 'echo "Boom!";'), sent="Tick 1. Tick 2. Tick 3. Boom!",
        after=ul("Try it and press Run. The last <code>echo</code> is after the curly brace, so it runs only once.", "Change the start to <code>$i = 0</code>. How many ticks are there now?"),
        cheat=[{"code": "$i = 1", "say": "The start: the first number of the counter."}, {"code": "$i <= 5", "say": "The condition: the loop repeats while this is true."}, {"code": "$i++", "say": "The step: adds 1 after each repeat."}]),
  quiz("Which part of a for loop happens only once?",
       ["The start", "The condition", "The step", "The block"],
       "PHP does the start one time. Then it goes round: condition, block, step, condition, block, step."),
  learn("Round and round",
        "<p>Follow the arrows in the picture. PHP asks the question first. If the answer is true, it runs the block and does the step. Then it asks again.</p>"
        "<p>When the answer is false, the loop ends, and the page carries on.</p>"
        "<p>So look carefully at the sign. <code>&lt;=</code> counts the last number too, and <code>&lt;</code> does not.</p>",
        image=img("php-for-path", ALT["path"]),
        code=L("<?php", "for ($i = 1; $i < 5; $i++) {", '  echo "$i ";', "}"), sent="1 2 3 4 ",
        after=ul("Try it and press Run. The loop stops at 4, because 5 is not less than 5.", "Change <code>&lt;</code> to <code>&lt;=</code> and run it again. Now the page shows 5 too.")),
  predict("what the page shows", L("<?php", "for ($i = 3; $i <= 6; $i++) {", '  echo "$i ";', "}"),
          ["3 4 5 6", "3 4 5", "1 2 3 4 5 6", "3 6"],
          "The counter starts at 3. The condition uses <=, so 6 counts too.", sent="3 4 5 6 "),
  learn("Down, and in bigger steps",
        "<p>A counter can also go down. Start high, test with <code>&gt;=</code>, and take away 1 with <code>$i--</code>.</p>"
        "<p>The step can be bigger than 1. <code>$i += 5</code> adds 5 after each repeat.</p>",
        code=L("<?php", "for ($i = 3; $i >= 1; $i--) {", '  echo "$i ";', "}", 'echo "Go! ";', "for ($i = 5; $i <= 25; ", "     $i += 5) {", '  echo "$i ";', "}"), sent="3 2 1 Go! 5 10 15 20 25 ",
        after=ul("Try it and press Run. The first loop counts down. The second one counts in fives.", "The second <code>for</code> is on two lines only to fit on a small screen. PHP reads it as one."),
        cheat=[{"code": "for ($i = 3; $i >= 1; $i--) { }", "say": "Counts down: 3, 2, 1."}, {"code": "$i += 5", "say": "A step of 5."}],
        remember=REM[1]),
  quiz("Which loop counts 10, 9, 8 and so on, down to 1?",
       ["for ($i = 10; $i >= 1; $i--)", "for ($i = 10; $i <= 1; $i--)", "for ($i = 1; $i <= 10; $i--)", "for ($i = 10; $i >= 1; $i++)"],
       "Start at 10, repeat while $i is 1 or more, and take away 1. In the second loop, 10 <= 1 is false at once, so the block never runs."),
  true_false("for ($i = 5; $i <= 1; $i++) runs its block 5 times.", False,
             "PHP asks the question before the first repeat. 5 is not 1 or less, so the block never runs."),
  fill("Show the even numbers 2 4 6 8.",
       L("<?php", "[[for]] ($i = [[2]]; $i <= 8; ", "     $i [[+=]] 2) {", '  echo "$i ";', "}"), ["if", "1", "=+"],
       "Start at 2 and add 2 after each repeat. += adds to the counter."),
  task("Spot the bug: only one star",
       "<p>The page should show 5 stars, but it shows only one. There is no error message. Press <strong>Run</strong>, read the tip and delete one sign.</p>",
       L("<?php", "for ($i = 1; $i <= 5; $i++); {", '  echo "* ";', "}"), L("<?php", "for ($i = 1; $i <= 5; $i++) {", '  echo "* ";', "}"),
       "Look between the last round bracket and the curly brace on line 2.",
       FOR, ONE_ECHO, shows("* * * * *", "The page shows 5 stars", "The block must run 5 times. Delete the semicolon after the round brackets."),
       lacks("* * * * * *", "There are no more than 5 stars", "Keep the condition <code>$i <= 5</code>."), RUNS),
  task("Your turn: countdown to the sale",
       "<p>The big sale starts soon. Show this countdown:</p><p><code>5 4 3 2 1 Sale!</code></p><ol>"
       "<li>Write a <code>for</code> loop that starts at 5 and counts down to 1.</li>"
       "<li>In the block, send <code>$i</code> and a space.</li>"
       "<li>After the loop, send <code>Sale!</code></li></ol>",
       L("<?php", "// Write your loop here", "", 'echo "Sale!";'),
       L("<?php", "for ($i = 5; $i >= 1; $i--) {", '  echo "$i ";', "}", 'echo "Sale!";'),
       "Start with for ($i = 5; $i >= 1; $i--) { and do not forget the } before the last echo.",
       FOR, shows("5 4 3 2 1 Sale!"), {"type": "code_lacks", "pattern": "(\\becho\\b[\\s\\S]*){5}", "label": "The loop does the repeating", "fail": "Use one <code>echo</code> in the loop and one after it."},
       lacks("0", "The countdown stops at 1", "0 must not be on the page. Test with <code>$i >= 1</code>."), RUNS),
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "the-while-loop", "title": "The while Loop",
 "summary": "Repeat code with while when you do not know how many repeats you need.",
 "steps": [
  learn("As long as it is true",
        "<p>A game costs 60. You save 15 every week. How many weeks do you need? You do not know yet, so you cannot write the number in a <code>for</code> loop.</p>"
        "<p><strong>while</strong> repeats its block as long as the condition is true. It has only a condition in its round brackets.</p><!--term-->"
        "<p>The line that changes the tested value is the <strong>update</strong>. It goes in the block. Without it, the loop never ends.</p><!--term-->",
        ["while", "Update"], image=img("php-while-saving", ALT["saving"]),
        code=L("<?php", "$saved = 0;", "$weeks = 0;", "while ($saved < 60) {", "  $saved += 15;", "  $weeks++;", "}", 'echo "$weeks weeks";'), sent="4 weeks",
        after=ul("Try it and press Run. After 4 weeks, <code>$saved</code> is 60. 60 is not less than 60, so the loop ends.", "Change 15 to 25 and run it again. 25, 50, 75: three weeks, with some money left."),
        cheat=[{"code": "while ($saved < 60) { }", "say": "Repeats the block as long as $saved is less than 60."}]),
  quiz("Which line in the example is the update?",
       ["$saved += 15;", "$saved = 0;", "while ($saved < 60) {", 'echo "$weeks weeks";'],
       "The condition tests $saved, and $saved += 15 changes it. $saved = 0 is the start value."),
  learn("Maybe never",
        "<p>PHP asks the question <strong>before</strong> the first repeat. If the answer is false at once, PHP skips the block. That is often what you want.</p>"
        "<p>Here the shop sells its last games. When nothing is left, there is nothing to sell.</p>",
        code=L("<?php", "$stock = 3;", "while ($stock > 0) {", '  echo "<p>$stock left</p>";', "  $stock--;", "}", 'echo "<p>Sold out</p>";'), sent="<p>3 left</p><p>2 left</p><p>1 left</p><p>Sold out</p>",
        after=ul("Try it and press Run. The loop counts down: 3, 2, 1.", "Change <code>$stock</code> to 0 and run it again. The block never runs, so the page shows only <code>Sold out</code>.")),
  learn("Until you get lucky",
        "<p>Sometimes nobody can know the number of repeats. Roll a dice until you get a 6: it can take 1 roll or 20 rolls.</p>"
        "<p><code>$dice</code> starts at 0. That is not 6, so the loop can begin.</p>",
        code=L("<?php", "$dice = 0;", "$rolls = 0;", "while ($dice !== 6) {", "  $dice = random_int(1, 6);", "  $rolls++;", "}", 'echo "$rolls rolls";'),
        after=ul("Try it and press Run a few times. The page shows how many rolls it took to get a 6.", "The update is line 5: each repeat puts a new number into <code>$dice</code>.")),
  learn("for or while?",
        "<p>Ask yourself: do I know the number of repeats before the loop starts?</p>"
        + ul("Yes, such as 10 rows or 7 days: use <code>for</code>.", "No, such as until there is enough money: use <code>while</code>."),
        image=img("php-for-or-while", ALT["choose"]), remember=REM[2]),
  predict("what the page shows", L("<?php", "$n = 1;", "while ($n < 20) {", "  $n = $n * 3;", "}", "echo $n;"),
          ["27", "9", "20", "18"],
          "$n goes 1, 3, 9, 27. PHP tests only before each repeat. 9 is less than 20, so the block runs once more and gives 27.", sent="27"),
  quiz("Which job needs while, not for?",
       ["Buy games until the money is gone", "Show 10 table rows", "Count from 1 to 100", "Send the word Hello 5 times"],
       "For the first job you do not know the number of repeats. For the others you do."),
  true_false("The block of a while loop always runs at least once.", False,
             "PHP asks the question first. If the answer is false at the start, the block never runs."),
  fill("A box holds 6 games. How many boxes do you need for 20 games?",
       L("<?php", "$boxes = [[0]];", "[[while]] ($boxes * 6 < 20) {", "  [[$boxes++]];", "}", 'echo "$boxes boxes";'), ["$boxes--", "if", "20"],
       "Start with no boxes. Add one box as long as there is not enough room. 4 boxes hold 24 games."),
  task("Spot the bug: the shop sells too much",
       "<p>There are 3 games. The page should show <code>Sold</code> three times, but it shows it four times. Press <strong>Run</strong>. Then fix the condition.</p>",
       L("<?php", "$stock = 3;", "while ($stock >= 0) {", '  echo "Sold ";', "  $stock--;", "}"), L("<?php", "$stock = 3;", "while ($stock > 0) {", '  echo "Sold ";', "  $stock--;", "}"),
       "Can the shop sell a game when $stock is 0?",
       WHILE, shows("Sold Sold Sold", "The page shows Sold three times"), lacks("Sold Sold Sold Sold", "It does not show Sold four times", "When <code>$stock</code> is 0, the loop must stop. Use <code>></code>."),
       again("With no games, nothing is sold", "Test <code>$stock</code> in the condition, before anything is sold.", {"$stock": 0}, lacks("Sold", "", "")), RUNS),
  task("Your turn: how many games?",
       "<p>You have a gift card. Each game costs 20. How many games can you buy?</p><ol>"
       "<li>Set <code>$games</code> to 0 before the loop.</li>"
       "<li>Repeat while <code>$money</code> is 20 or more.</li>"
       "<li>In the block, take 20 away from <code>$money</code> and add 1 to <code>$games</code>.</li>"
       "<li>After the loop, show both numbers: <code>Games: 4, left: 10</code></li></ol>",
       L("<?php", "$money = 90;", ""),
       L("<?php", "$money = 90;", "$games = 0;", "while ($money >= 20) {", "  $money -= 20;", "  $games++;", "}", 'echo "Games: $games, ";', 'echo "left: $money";'),
       "Start with $games = 0; Then write while ($money >= 20) { The block needs two lines: $money -= 20; and $games++;",
       WHILE, holds("$games", 4), holds("$money", 10), shows("Games: 4, left: 10"),
       again("With 20 you can buy exactly 1 game", "20 is enough for a game. Use <code>>=</code>.", {"$money": 20}, shows("Games: 1, left: 0")),
       again("With 19 you cannot buy a game", "The loop must not run when the money is not enough.", {"$money": 19}, shows("Games: 0, left: 19")), RUNS),
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "stopping-an-endless-loop", "title": "Stopping an Endless Loop",
 "summary": "Find out why some loops never stop, and use a trace table to find the mistake.",
 "steps": [
  learn("A loop that never stops",
        "<p>Every programmer writes one some day: an <strong>endless loop</strong>. Its condition never becomes false, so PHP goes round and round.</p><!--term-->"
        "<p>Do not worry. You cannot break anything here. The course stops the code for you after 5 seconds, or sooner when it sends too much. You can also press <strong>Stop</strong>.</p>"
        "<p>A real web server has a limit too. PHP's normal limit is 30 seconds.</p>",
        ["Endless loop"],
        code=L("<?php", "$i = 1;", "while ($i <= 5) {", '  echo "Level $i ";', "}"), ended="flood",
        after=ul("Try it and press Run. The page fills with <code>Level 1</code>, and the yellow box tells you why.", "<code>$i</code> is always 1. Add the line <code>$i++;</code> after the <code>echo</code> line, and run it again.")),
  quiz("In the example, why does the loop never stop?",
       ["$i never changes", "$i is too big", "The echo line is wrong", "5 is too many repeats"],
       "The condition tests $i, but nothing in the block changes it. So 1 <= 5 stays true for ever."),
  learn("Follow the values",
        "<p>Is a loop doing something strange? Be the computer. Write down the values, one repeat at a time. This is a <strong>trace table</strong>.</p><!--term-->"
        "<p>Write one row for each time PHP asks the question. Stop at the first false.</p>",
        ["Trace table"], image=img("php-trace-table", ALT["trace"]),
        code=L("<?php", "$i = 1;", "while ($i <= 5) {", '  echo "$i ";', "  $i += 2;", "}", 'echo "End: $i";'), sent="1 3 5 End: 7",
        after=ul("Try it and press Run. Compare the page with the table in the picture.", "After the loop, <code>$i</code> is 7: the first value that made the condition false."),
        cheat=[{"code": "$i: 1, 3, 5, 7", "say": "A trace: the values of $i, one repeat at a time."}]),
  learn("Three usual causes",
        "<p>Most endless loops have one of these causes:</p><ol>"
        "<li><strong>No update.</strong> Nothing changes the value being tested.</li>"
        "<li><strong>The wrong direction.</strong> The counter moves away from the end.</li>"
        "<li><strong>A jump over the end.</strong> The condition waits for one exact number, but the counter never has that number.</li></ol>"
        "<p>The example shows a safe way to write cause 3: with <code>&lt;</code>, it does not matter if the counter jumps over 10.</p>",
        image=img("php-endless-causes", ALT["causes"]),
        code=L("<?php", "$i = 1;", "while ($i < 10) {", '  echo "$i ";', "  $i += 2;", "}"), sent="1 3 5 7 9 ",
        after=ul("Try it and press Run. The loop stops when <code>$i</code> is 11.", "Change <code>&lt;</code> to <code>!==</code> and run it again. <code>$i</code> goes from 9 to 11 and is never 10. The loop does not stop."),
        remember=REM[3]),
  predict("what $i holds at the end", L("<?php", "$i = 10;", "while ($i > 0) {", "  $i -= 4;", "}", "echo $i;"),
          ["-2", "0", "2", "The loop never ends"],
          "Trace it: 10, 6, 2, -2. 2 is more than 0, so the block runs once more. -2 is not more than 0, so the loop ends.", sent="-2"),
  quiz("Which loop never ends?",
       ["for ($i = 1; $i <= 9; $i--)", "for ($i = 9; $i >= 1; $i--)", "for ($i = 1; $i <= 9; $i += 3)", "for ($i = 9; $i <= 1; $i++)"],
       "It starts at 1 and counts down: 0, -1, -2. That is always less than 9. The last loop never starts, because 9 <= 1 is false."),
  quiz("Your code does not stop. What do you do first?",
       ["Press Stop, then look at the condition and the update", "Press Run again, then wait longer for the code to finish", "Delete the whole loop, then type it again from the start", "Turn off the computer, then open your code and run it again"],
       "Stop ends the code. Then ask: which value does the condition test, and which line changes it?"),
  true_false("A loop with the condition $i !== 10 is safe when $i goes 0, 3, 6, 9, 12.", False,
             "$i is never exactly 10, so the condition stays true. Use $i < 10."),
  fill("Fix the loop so that it shows 10 20 30.",
       L("<?php", "$n = 10;", "while ($n [[<=]] 30) {", '  echo "$n ";', "  [[$n += 10]];", "}"), [">=", "$n + 10", "$n = 10"],
       "The update must change $n. $n + 10 only does a sum, and $n = 10 puts the old value back."),
  task("Spot the bug: endless levels",
       "<p>The page should show <code>1 2 3 4 5</code>, but the loop never ends. Press <strong>Run</strong>. The course stops it for you. Read the yellow box and change one sign.</p>",
       L("<?php", "for ($i = 1; $i <= 5; $i--) {", '  echo "$i ";', "}"), L("<?php", "for ($i = 1; $i <= 5; $i++) {", '  echo "$i ";', "}"),
       "The counter starts at 1 and must get to 5. Does $i-- go the right way?",
       RUNS, FOR, ONE_ECHO, shows("1 2 3 4 5"), lacks("6", "The loop stops at 5", "Keep the condition <code>$i <= 5</code>.")),
  task("Your turn: fix the savings plan",
       "<p>You save 25 a week for a console that costs 160. This code never ends, because <code>$saved</code> is never exactly 160.</p><ol>"
       "<li>Trace <code>$saved</code> on paper: 0, 25, 50 and so on.</li>"
       "<li>Change the condition, so that the loop repeats while <code>$saved</code> is less than <code>$cost</code>.</li>"
       "<li>Add an update that counts the weeks in <code>$weeks</code>.</li></ol>"
       "<p>The page must show <code>7 weeks</code>.</p>",
       L("<?php", "$cost = 160;", "$saved = 0;", "$weeks = 0;", "while ($saved !== $cost) {", "  $saved += 25;", "}", 'echo "$weeks weeks";'),
       L("<?php", "$cost = 160;", "$saved = 0;", "$weeks = 0;", "while ($saved < $cost) {", "  $saved += 25;", "  $weeks++;", "}", 'echo "$weeks weeks";'),
       "Use < in place of !==. Then add $weeks++; inside the block.",
       RUNS, WHILE, holds("$saved", 175), holds("$weeks", 7), shows("7 weeks"),
       again("It works for a cost of 100", "Compare <code>$saved</code> with <code>$cost</code>. At exactly 100, the loop must stop.", {"$cost": 100}, shows("4 weeks"))),
 ]})

LI = lambda a, b, w="Level ": "".join(f"<li>{w}{i}</li>" for i in range(a, b + 1))   # noqa: E731

# ---------- Lesson 4 ----------
lessons.append({"id": "loops-that-build-a-list", "title": "Loops That Build a List",
 "summary": "Let PHP write the items of an HTML list, and decide what goes inside the loop.",
 "steps": [
  learn("Let PHP write the HTML",
        "<p>An HTML list has one <code>&lt;ul&gt;</code> and many <code>&lt;li&gt;</code> items. The items look almost the same, so a loop can write them.</p>"
        "<p>When code makes HTML for you, we say that it <strong>generates</strong> the HTML.</p><!--term-->"
        "<p>The list starts once and ends once. So <code>&lt;ul&gt;</code> goes before the loop, and <code>&lt;/ul&gt;</code> goes after it.</p>",
        ["Generate"], image=img("php-list-inside-outside", ALT["list"]),
        code=L("<h2>Levels</h2>", "<ul>", "<?php", "for ($i = 1; $i <= 3; $i++) {", '  echo "<li>Level $i</li>";', "}", "?>", "</ul>"), sent="<h2>Levels</h2>\n<ul>\n" + LI(1, 3) + "</ul>",
        after=ul("Try it and press Run. Look at <strong>Page</strong>, and then at <strong>HTML sent</strong>. The browser gets a normal list.", "Change 3 to 9 and run it again.", "PHP starts after <code>&lt;ul&gt;</code> and stops before <code>&lt;/ul&gt;</code>."),
        cheat=[{"code": 'echo "<li>Level $i</li>";', "say": "Sends one list item with the number in $i."}]),
  quiz("Where does the opening <ul> tag go?",
       ["Before the loop", "Inside the loop", "After the loop", "Inside the round brackets"],
       "The list starts only once. Inside the loop, <ul> would start a new list for every item."),
  learn("Tidy HTML with \\n",
        "<p>Look at HTML sent in the last example. All the items are on one long line. The browser does not mind, but it is hard for people to read.</p>"
        "<p>Put <code>\\n</code> at the end of the text. It starts a <strong>new line</strong> in the HTML.</p><!--term-->"
        "<p>It does not change the page. For a new line on the page you still need HTML, such as <code>&lt;br&gt;</code> or a new <code>&lt;li&gt;</code>.</p>",
        ["\\n"],
        code=L("<ul>", "<?php", "for ($i = 1; $i <= 3; $i++) {", '  echo "<li>Seat $i</li>\\n";', "}", "?>", "</ul>"), sent="<ul>\n<li>Seat 1</li>\n<li>Seat 2</li>\n<li>Seat 3</li>\n</ul>",
        after=ul("Try it and press Run. In <strong>HTML sent</strong>, each item has its own line. <strong>Page</strong> looks the same as before.", "Type a backslash <code>\\</code>, not a slash <code>/</code>."),
        cheat=[{"code": '"</li>\\n"', "say": "Starts a new line in the HTML sent."}]),
  learn("Not only lists",
        "<p>A loop can generate any HTML that repeats. A drop-down menu has many <code>&lt;option&gt;</code> tags. The shop can use one to ask how many games you want.</p>"
        "<p>You can also use <code>if</code> inside a loop. PHP asks its question again on every repeat.</p>",
        code=L("<ul>", "<?php", "for ($i = 1; $i <= 4; $i++) {", "  if ($i === 4) {", '    echo "<li>The boss</li>";', "  } else {", '    echo "<li>Level $i</li>";', "  }", "}", "?>", "</ul>", "<select>", "<?php", "for ($i = 1; $i <= 9; $i++) {", '  echo "<option>$i</option>";', "}", "?>", "</select>"),
        sent="<ul>\n" + LI(1, 3) + "<li>The boss</li></ul>\n<select>\n" + "".join(f"<option>{i}</option>" for i in range(1, 10)) + "</select>",
        after=ul("Try it and press Run. The last item is different, because <code>$i === 4</code> is true only once.", "Open the menu on the page. PHP wrote all nine numbers."),
        remember=REM[4]),
  predict("how many bullet points the list has", L("<ul>", "<?php", "for ($i = 0; $i < 3; $i++) {", '  echo "<li>Game $i</li>";', "}", "?>", "</ul>"),
          ["3", "2", "4", "1"],
          "The counter goes 0, 1, 2. That makes three items: Game 0, Game 1 and Game 2.", sent="<ul>\n<li>Game 0</li><li>Game 1</li><li>Game 2</li></ul>"),
  predict("what the page shows", L("<?php", "for ($i = 1; $i <= 2; $i++) {", "  echo '<p>Shelf $i</p>';", "}"),
          ["Shelf $i, two times", "Shelf 1 and Shelf 2", "Shelf 2, two times", "An error message"],
          "In single quotes, PHP does not swap $i for its value. Use double quotes.", sent="<p>Shelf $i</p><p>Shelf $i</p>"),
  true_false("\\n makes a new line that visitors can see on the page.", False,
             "\\n is only a new line in the HTML. Browsers show it as a space."),
  fill("Build a numbered list with 5 steps.",
       L("[[<ol>]]", "<?php", "for ($i = 1; $i <= 5; $i++) {", '  echo "[[<li>]]Step $i</li>[[\\n]]";', "}", "?>", "[[</ol>]]"), ["/n", "<ul>"],
       "The list opens before the loop and closes after it. Each repeat sends one item and a new line."),
  task("Spot the bug: four lists, not one",
       "<p>The page looks almost right. But look at <strong>HTML sent</strong>: there are four lists with one item each. Move two lines, so that there is one list with four items.</p>",
       L("<?php", "for ($i = 1; $i <= 4; $i++) {", '  echo "<ul>";', '  echo "<li>Level $i</li>";', '  echo "</ul>";', "}"),
       L("<?php", 'echo "<ul>";', "for ($i = 1; $i <= 4; $i++) {", '  echo "<li>Level $i</li>";', "}", 'echo "</ul>";'),
       "What must happen only once? Put it before or after the loop.",
       FOR, rows("ul", 1, "There is one list", "Send <code><ul></code> only once, before the loop."), rows("ul > li", 4, "The list has four items", "The <code><li></code> line stays inside the loop, and it must be inside the list."),
       code_has("\\}[^{]*</ul>", "The list closes after the loop", "Send <code></ul></code> after the curly brace that ends the loop."), shows("Level 1 Level 2 Level 3 Level 4"), RUNS),
  task("Your turn: pages of games",
       "<p>The shop has many pages of games. Build the list of pages. The variable <code>$n</code> holds the number of pages.</p><ol>"
       "<li>Between the <code>ul</code> tags, open PHP and write a <code>for</code> loop from 1 to <code>$n</code>.</li>"
       "<li>Each repeat sends one item: <code>Page 1</code>, <code>Page 2</code> and so on.</li>"
       "<li>End each item with <code>\\n</code>.</li></ol>",
       L("<?php", "$n = 6;", "?>", "<h2>All games</h2>", "<ul>", "", "</ul>"),
       L("<?php", "$n = 6;", "?>", "<h2>All games</h2>", "<ul>", "<?php", "for ($i = 1; $i <= $n; $i++) {", '  echo "<li>Page $i</li>\\n";', "}", "?>", "</ul>"),
       "Write <?php on a new line under <ul>, then for ($i = 1; $i <= $n; $i++) { Close with } and ?>",
       FOR, rows("ul > li", 6, "The list has 6 items", "Repeat from 1 to <code>$n</code>, and send one <code><li></code> each time, between the <code>ul</code> tags."),
       from_php("li", "Page 6", "PHP sends the items", "Send <code><li>Page $i</li></code> with <code>echo</code>, in double quotes."), shows("Page 1 Page 2 Page 3"),
       code_has("\\\\n", "Uses \\n", "Put <code>\\n</code> after <code></li></code>, inside the double quotes."),
       again("The list grows when $n is 9", "Use <code>$n</code> in the condition, not the number 6.", {"$n": 9}, rows("ul > li", 9, "", ""), shows("Page 9")), RUNS),
 ]})

TR = lambda *cells: "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"   # noqa: E731

# ---------- Lesson 5 ----------
lessons.append({"id": "loops-that-build-a-table", "title": "Loops That Build a Table",
 "summary": "Make one table row on each repeat, work out sums and add up a total.",
 "steps": [
  learn("One repeat, one row",
        "<p>A price table has many rows, and each row is built in the same way. That is a job for a loop.</p>"
        "<p>In HTML, <code>&lt;tr&gt;</code> is a <strong>row</strong>, <code>&lt;td&gt;</code> is a <strong>cell</strong> and <code>&lt;th&gt;</code> is a <strong>heading cell</strong>.</p><!--term--><!--term--><!--term-->"
        "<p>Each repeat opens a row, sends the cells, and closes the row. The heading row comes only once, so it goes before the loop.</p>",
        ["tr", "td", "th"], image=img("php-table-row", ALT["row"]),
        code=L("<table>", "<tr><th>Games</th>", "<th>Cost</th></tr>", "<?php", "for ($i = 1; $i <= 3; $i++) {", "  $cost = $i * 20;", '  echo "<tr>";', '  echo "<td>$i</td>";', '  echo "<td>$cost</td>";', '  echo "</tr>";', "}", "?>", "</table>"),
        sent="<table>\n<tr><th>Games</th>\n<th>Cost</th></tr>\n" + "".join(TR(i, i * 20) for i in (1, 2, 3)) + "</table>",
        after=ul("Try it and press Run. The table has a heading row and three more rows.", "Look at <strong>HTML sent</strong> and find the three <code>&lt;tr&gt;</code> tags that PHP made.", "Change 3 to 8 and run it again."),
        cheat=[{"code": 'echo "<tr>";', "say": "Opens a table row."}, {"code": 'echo "<td>$cost</td>";', "say": "Sends one cell with a value."}, {"code": "<th>Cost</th>", "say": "A heading cell."}]),
  quiz("A table has a heading row and 12 rows with prices. How many times does the loop repeat?",
       ["12", "13", "1", "24"],
       "Each repeat makes one row with prices. The heading row is before the loop."),
  learn("Do the sum first",
        "<p>Double quotes swap <code>$i</code> for its value, but they do not do sums. <code>\"$i * 7\"</code> shows <code>1 * 7</code>, not 7.</p>"
        "<p>So do the sum on its own line, keep the answer in a variable, and send that variable.</p>",
        code=L("<?php", "for ($i = 1; $i <= 3; $i++) {", "  $ans = $i * 7;", '  echo "$i * 7 = $ans<br>";', "}"), sent="1 * 7 = 7<br>2 * 7 = 14<br>3 * 7 = 21<br>",
        after=ul("Try it and press Run. The sum in the quotes is only text. The answer comes from <code>$ans</code>.", "Change 7 to 9 in <strong>both</strong> lines and run it again.")),
  learn("Add up as you go",
        "<p>You know a running total from Section 3. In a loop, it can add up many numbers for you.</p><ol>"
        "<li>Before the loop, set the total to 0.</li>"
        "<li>In the loop, add the new number with <code>+=</code>.</li>"
        "<li>After the loop, show the total.</li></ol>",
        image=img("php-total-in-loop", ALT["total"]),
        code=L("<?php", "$sum = 0;", "for ($i = 1; $i <= 4; $i++) {", "  $sum += $i;", "}", 'echo "Total: $sum";'), sent="Total: 10",
        after=ul("Try it and press Run. 1 + 2 + 3 + 4 is 10.", "Move <code>$sum = 0;</code> into the block, above <code>$sum += $i;</code>. The page now shows 4. The total starts again at 0 on every repeat, so only the last number is left."),
        cheat=[{"code": "$sum += $i;", "say": "In a loop: adds each number to the total."}],
        remember=REM[5]),
  predict("what the page shows", L("<?php", "$t = 0;", "for ($i = 1; $i <= 3; $i++) {", "  $t += 10;", "}", "echo $t;"),
          ["30", "10", "3", "10 20 30"],
          "The loop adds 10 three times. The echo line is after the loop, so the page shows only the last total.", sent="30"),
  quiz("The code is echo \"<td>$i * 2</td>\"; and $i holds 5. What is in the cell?",
       ["5 * 2", "10", "$i * 2", "52"],
       "Double quotes swap $i for 5, but they do not do the sum. The star and the 2 are only text."),
  true_false("$sum = 0; belongs inside the loop.", False,
             "Inside the loop, the total would start again at 0 on every repeat. Put the line before the loop."),
  fill("Each repeat makes one row with a number and its double.",
       L("<table>", "<?php", "for ($i = 1; $i <= 5; $i++) {", "  $d = [[$i * 2]];", '  echo "[[<tr>]]<td>$i</td>";', '  echo "<td>[[$d]]</td>[[</tr>]]";', "}", "?>", "</table>"), ["<td>", "$i + 2"],
       "Do the sum first and keep it in $d. The row opens before the first cell and closes after the last one."),
  task("Spot the bug: a total that forgets",
       "<p>Five players pay 1, 2, 3, 4 and 5 coins. The total should be 15, but the page shows 5. Press <strong>Run</strong>, and then move one line.</p>",
       L("<?php", "for ($i = 1; $i <= 5; $i++) {", "  $sum = 0;", "  $sum += $i;", "}", 'echo "Total: $sum";'), L("<?php", "$sum = 0;", "for ($i = 1; $i <= 5; $i++) {", "  $sum += $i;", "}", 'echo "Total: $sum";'),
       "Which line must run only once, before the loop starts?",
       FOR, uses("+=", 1, "Adds with +=", "Keep the line <code>$sum += $i;</code> in the loop."), holds("$sum", 15, None, "Move <code>$sum = 0;</code> above the loop."), shows("Total: 15"), RUNS),
  task("Your turn: price table",
       "<p>Show what 1 to 5 games cost. One game costs <code>$price</code>. The heading row is ready.</p><ol>"
       "<li>Under the heading row, open PHP and write a loop from 1 to 5.</li>"
       "<li>Work out <code>$cost</code>: the price times <code>$i</code>.</li>"
       "<li>Send one row with two cells: <code>$i</code> and <code>$cost</code>.</li></ol>"
       "<p>The last row must show 5 and 75.</p>",
       L("<?php", "$price = 15;", "?>", "<table>", "<tr><th>Games</th>", "<th>Cost</th></tr>", "", "</table>"),
       L("<?php", "$price = 15;", "?>", "<table>", "<tr><th>Games</th>", "<th>Cost</th></tr>", "<?php", "for ($i = 1; $i <= 5; $i++) {", "  $cost = $price * $i;", '  echo "<tr>";', '  echo "<td>$i</td>";', '  echo "<td>$cost</td>";', '  echo "</tr>";', "}", "?>", "</table>"),
       "In the loop: $cost = $price * $i; Then four echo lines: <tr>, the cell with $i, the cell with $cost, and </tr>.",
       FOR, rows("tr", 6, "The table has 6 rows: the headings and 5 more", "Each repeat must send one <code><tr></code> and close it with <code></tr></code>. Keep the heading row."),
       rows("td", 10, "There are 10 cells", "Each row needs two <code><td></code> cells."), from_php("tr", "15", "PHP sends the rows", "Send the rows with <code>echo</code>."),
       shows("1 15 2 30 3 45 4 60 5 75", "The rows go from 1 and 15 to 5 and 75", "Work out <code>$cost = $price * $i;</code> in the loop. Then send <code>$i</code> and <code>$cost</code>."),
       again("It works for another price", "Use <code>$price</code> in the sum, not the number 15.", {"$price": 8}, shows("1 8 2 16 3 24 4 32 5 40")), RUNS),
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "section-5-quiz-and-project", "title": "Section 5 Quiz and Project",
 "summary": "Check what you know about for, while, endless loops, lists and tables. Then build a times table page.",
 "steps": [
  learn("Section 5 review",
        "<p>Time to check what you have learned in Section 5.</p><ol><li>Answer eight quiz questions.</li><li>Fill in the gaps in two pieces of code.</li><li>Build the section project: Times table page.</li></ol>"
        "<p>Look at the picture. Can you think of one more job for each loop?</p>",
        image=img("php-for-or-while", ALT["choose"]), remember=REM[6]),
  quiz("Which line repeats its block 8 times?",
       ["for ($i = 1; $i <= 8; $i++) {", "for ($i = 1; $i < 8; $i++) {", "for ($i = 0; $i <= 8; $i++) {", "for ($i = 1, $i <= 8, $i++) {"],
       "It counts from 1 to 8. The second one stops at 7, the third one repeats 9 times, and the last one needs semicolons."),
  predict("what the page shows", L("<?php", "for ($i = 9; $i > 6; $i--) {", '  echo "$i ";', "}"),
          ["9 8 7", "9 8 7 6", "8 7 6", "Nothing"],
          "The counter goes down from 9. 6 is not more than 6, so the loop ends after 7.", sent="9 8 7 "),
  true_false("A while loop needs a line that changes the value in its condition.", True,
             "Without that update, the condition stays true and the loop never ends."),
  predict("what the page shows", L("<?php", "$n = 50;", "$c = 0;", "while ($n >= 10) {", "  $n -= 20;", "  $c++;", "}", 'echo "$c, $n";'),
          ["3, -10", "2, 10", "3, 10", "2, -10"],
          "Trace $n: 50, 30, 10, -10. 10 is still 10 or more, so the block runs a third time.", sent="3, -10"),
  quiz("Which loop never ends?",
       ["$i = 1; while ($i > 0) { $i++; }", "$i = 5; while ($i > 0) { $i--; }", "$i = 0; while ($i > 0) { $i++; }", "$i = 1; while ($i < 9) { $i += 3; }"],
       "The counter starts at 1 and grows, so it stays more than 0. The third loop never starts."),
  quiz("Which line goes inside the loop that builds a list?",
       ['echo "<li>$i</li>";', 'echo "<ul>";', 'echo "</ul>";', 'echo "<h2>Games</h2>";'],
       "The items repeat. The heading and the ul tags are sent only once."),
  predict("what the page shows", L("<?php", "$s = 0;", "for ($i = 2; $i <= 4; $i++) {", "  $s += $i;", "}", "echo $s;"),
          ["9", "4", "6", "10"],
          "The loop adds 2, 3 and 4. That makes 9.", sent="9"),
  quiz("You want a table cell with the answer of $i times 6. Which code is right?",
       ['$a = $i * 6; echo "<td>$a</td>";', 'echo "<td>$i * 6</td>";', "echo '<td>$a</td>';", 'echo "<td>" + $i * 6;'],
       "Do the sum first and send the variable in double quotes. In quotes, $i * 6 is only text, and + does not join text."),
  fill("Show the 4 seats of a row as a list.",
       L("<ul>", "<?php", "for ($i = 1; $i [[<=]] 4; $i++) {", '  echo "<li>Seat [[$i]]</li>";', "}", "?>", "[[</ul>]]"), ["<ul>", ">=", "$i++"],
       "The counter goes from 1 to 4, and each repeat sends one item. The list closes once, after the loop."),
  fill("How many times can you double 1 before it is 100 or more?",
       L("<?php", "$n = 1;", "$times = [[0]];", "[[while]] ($n [[<]] 100) {", "  $n = $n * 2;", "  [[$times++]];", "}", "echo $times;"), ["for", ">", "$n++"],
       "Repeat while $n is less than 100, and count each repeat. $n goes 1, 2, 4, 8, 16, 32, 64, 128, so the page shows 7."),
  task("Project: Times table page",
       "<p>Build a page that shows any times table. The number is in <code>$n</code>. The HTML is ready, with gaps.</p><ol>"
       "<li>Show <code>$n</code> in the heading, after <code>Table of</code>.</li>"
       "<li>Between the <code>table</code> tags, use a <code>for</code> loop to make 10 rows. The first cell shows the sum, such as <code>7 x 1</code>. The second cell shows the answer.</li>"
       "<li>Add a third cell to each row: <code>even</code> or <code>odd</code>. Use <code>if</code> and <code>% 2</code> with the answer.</li>"
       "<li>Add up all ten answers in <code>$sum</code>. Show it after <code>Sum:</code></li>"
       "<li>Which number takes the answer to 50 or more? Start <code>$k</code> at 1. Use a <code>while</code> loop that adds 1 to <code>$k</code> while <code>$n * $k</code> is less than 50. Show <code>$k</code> after <code>Reaches 50 at:</code></li></ol>"
       "<p>For 7, the sum is 385, and the table reaches 50 at 8. Press Run after each job.</p>"
       "<p><strong>Extra challenge:</strong> when all the checks pass, change <code>$n</code> to 12. Can you say the sum before you press Run?</p>",
       L("<?php", "$n = 7;", "", "?>", "<h2>Table of </h2>", "<table>", "", "</table>", "<p>Sum: </p>", "<p>Reaches 50 at: </p>"),
       L("<?php", "$n = 7;", "$sum = 0;", "$k = 1;", "while ($n * $k < 50) {", "  $k++;", "}", "?>", "<h2>Table of <?= $n ?></h2>", "<table>", "<?php",
         "for ($i = 1; $i <= 10; $i++) {", "  $ans = $n * $i;", "  $sum += $ans;", "  if ($ans % 2 === 0) {", '    $type = "even";', "  } else {", '    $type = "odd";', "  }",
         '  echo "<tr>";', '  echo "<td>$n x $i</td>";', '  echo "<td>$ans</td>";', '  echo "<td>$type</td>";', '  echo "</tr>";', "}", "?>", "</table>",
         "<p>Sum: <?= $sum ?></p>", "<p>", "Reaches 50 at: <?= $k ?>", "</p>"),
       "Do one job at a time. Set $sum to 0 at the top. In the loop: work out $ans, add it to $sum, choose $type with if, then send the row. For job 5, write while ($n * $k < 50) { $k++; } at the top.",
       from_php("h2", "Table of 7", "The heading shows: Table of 7", "Put <code><?= $n ?></code> after <code>Table of</code>."), FOR,
       rows("table tr", 10, "The table has 10 rows", "Repeat from 1 to 10. Send <code><tr></code> and <code></tr></code> in each repeat."),
       in_order(["1 7 odd", "2 14 even"], "The first two rows are right", "The first row needs three cells: <code>7 x 1</code>, <code>7</code> and <code>odd</code>."),
       in_order(["10 70 even"], "The last row is right", "The last row needs three cells: <code>7 x 10</code>, <code>70</code> and <code>even</code>."),
       rows("table td", 30, "Each row has three cells", "Send three <code><td></code> cells in each row, and close each one."),
       from_php("p", "Sum: 385", "The page shows: Sum: 385", "Set <code>$sum</code> to 0 before the loop, and add <code>$ans</code> in the loop. Show it after <code>Sum:</code>"),
       WHILE, holds("$k", 8, "$k holds 8", "Start <code>$k</code> at 1. Use <code>while ($n * $k < 50)</code>, with <code>$k++;</code> in the block."),
       from_php("p", "Reaches 50 at: 8", "The page shows: Reaches 50 at: 8", "Put <code><?= $k ?></code> after <code>Reaches 50 at:</code>"),
       again("The page works for 3", "Use <code>$n</code> in every sum. Do not type 7.", {"$n": 3}, shows("Table of 3"), shows("10 30 even"), shows("Sum: 165"), shows("Reaches 50 at: 17")),
       again("The page works for 10", "10 x 5 is exactly 50, so <code>$k</code> must stop at 5. Use <code><</code>, not <code><=</code>.", {"$n": 10}, shows("10 100 even"), shows("Sum: 550"), shows("Reaches 50 at: 5")),
       RUNS, project=True),
 ]})
LETTERS = "CADBBDACDBCABDCADCBADBCA"
set_letters(lessons, LETTERS[:sum(1 for l in lessons for s in l["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    s1.save("section-5.json", lessons)
