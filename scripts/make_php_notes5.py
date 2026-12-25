"""Builds content/php-course/notes-5.json (PHP Basic, Section 5 notes). Run: python3 scripts/make_php_notes5.py
Key word cards, alt text and Remember points come from make_php_section5.py. "sent" and "error" on an example are for scripts/test_php_course.py only."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_php_notes1 import task   # noqa: E402
from make_php_section5 import ALT, L, PC, REM, T, TR, long_lines   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course/{name}.svg", "alt": ALT[key]}


def wrong(bad, why, right):
    return {"wrong": bad, "why": why, "right": right}


TRY = "<p>Click <strong>Try it</strong> and press Run. "
F5 = "for ($i = 1; $i <= 5; $i++) {"

concepts = [
 {"id": "the-for-loop", "lesson": "the-for-loop", "title": "The for loop",
  "intro": "<p>A <strong>loop</strong> runs the same code again and again. A <strong>for</strong> loop has a <strong>counter</strong> and three parts in its round brackets: a start, a condition and a <strong>step</strong>. Use it when you know how many repeats you need.</p>",
  "terms": terms("Loop", "for", "Counter", "Step"),
  "steps": ["Decide on the first number, the last number and the step.", "Write the start: <code>$i = 1;</code>", "Write the condition: <code>$i &lt;= 5;</code> The loop repeats while this is true.", "Write the step: <code>$i++</code>, with no semicolon after it.", "Put the code to repeat in curly braces. Use <code>$i</code> in it.", "Run the page. Check the first and the last number."],
  "images": [im("php-why-loops", "why"), im("php-for-parts", "parts"), im("php-for-path", "path")],
  "example": {"title": "seat numbers", "intro": TRY + "Then change 6 to 1.</p>",
              "code": L("<?php", "for ($i = 6; $i <= 9; $i++) {", '  echo "Seat $i<br>";', "}"), "sent": "Seat 6<br>Seat 7<br>Seat 8<br>Seat 9<br>",
              "explain": ["The counter does not have to start at 1. This loop counts from 6 to 9.", "The block runs 4 times, for 6, 7, 8 and 9."]},
  "mistakes": [
    wrong("for ($i = 1, $i <= 5, $i++) {\n  echo $i;\n}", "The three parts need semicolons between them, not commas.", F5 + "\n  echo $i;\n}"),
    wrong("for ($i = 1; $i <= 5; $i++); {\n  echo $i;\n}", "The last semicolon ends the loop. The block runs only once and shows 6.", F5 + "\n  echo $i;\n}"),
    wrong("for ($i = 5; $i <= 1; $i--) {\n  echo $i;\n}", "5 is not 1 or less, so the block never runs. To count down, test with >=.", "for ($i = 5; $i >= 1; $i--) {\n  echo $i;\n}")],
  "remember": REM[1],
  "practice": [
    task("Easy", "Eight doors", "Use a loop to send <code>Door 1</code> to <code>Door 8</code>, each in its own paragraph.", L("<?php"), L("<?php", "for ($i = 1; $i <= 8; $i++) {", '  echo "<p>Door $i</p>";', "}"),
         "The condition uses <code>&lt;=</code>, so 8 counts too."),
    task("Medium", "Down in tens", "Send the numbers <code>50 40 30 20 10</code> with one loop.", L("<?php"), L("<?php", "for ($i = 50; $i >= 10; ", "     $i -= 10) {", '  echo "$i ";', "}"),
         "Start at 50, test with <code>&gt;=</code> and take away 10 in the step."),
    task("Challenge", "Only the threes", "Count from 1 to 9, but send only the numbers that divide by 3 with nothing left. The page must show <code>3 6 9</code>. Hint: use <code>if</code> in the loop.", L("<?php", "for ($i = 1; $i <= 9; $i++) {", '  echo "$i ";', "}"),
         L("<?php", "for ($i = 1; $i <= 9; $i++) {", "  if ($i % 3 === 0) {", '    echo "$i ";', "  }", "}"),
         "PHP asks the question in <code>if</code> again on every repeat. The answer is true three times.", "You can also start at 3 and use the step <code>$i += 3</code>.")]},

 {"id": "the-while-loop", "lesson": "the-while-loop", "title": "The while loop",
  "intro": "<p>A <strong>while</strong> loop repeats its block as long as its condition is true. Use it when you do not know the number of repeats before you start. The block needs an <strong>update</strong>: a line that changes the value being tested.</p>",
  "terms": terms("while", "Update"),
  "steps": ["Give the variable a start value, above the loop.", "Ask: when must the loop go on? Write that as the condition.", "Write the block.", "Add the update, such as <code>$saved += 15;</code>", "Test the page with a value that makes the condition false at once."],
  "images": [im("php-while-saving", "saving"), im("php-for-or-while", "choose")],
  "example": {"title": "a growing number of fans", "intro": TRY + "Then change 1000 to 5000.</p>",
              "code": L("<?php", "$fans = 100;", "$days = 0;", "while ($fans < 1000) {", "  $fans = $fans * 2;", "  $days++;", "}", 'echo "$days days: $fans";'), "sent": "4 days: 1600",
              "explain": ["The fans double every day: 100, 200, 400, 800, 1600.", "800 is less than 1000, so the block runs once more. 1600 is not, so the loop ends."]},
  "mistakes": [
    wrong("while $n < 5 {\n  $n++;\n}", "The condition needs round brackets.", "while ($n < 5) {\n  $n++;\n}"),
    wrong("while ($n < 5) {\n  $n++;\n}\n$n = 0;", "The start value must come before the loop.", "$n = 0;\nwhile ($n < 5) {\n  $n++;\n}"),
    wrong("while ($n < 5); {\n  $n++;\n}", "The semicolon ends the loop. The update never runs, so PHP repeats nothing for ever.", "while ($n < 5) {\n  $n++;\n}")],
  "remember": REM[2],
  "practice": [
    task("Easy", "Eat the pizza", "There are 8 slices. In each repeat, take away 2 and add 1 to <code>$rounds</code>. The page must show <code>4</code>.", L("<?php", "$slices = 8;", "$rounds = 0;", "", "echo $rounds;"),
         L("<?php", "$slices = 8;", "$rounds = 0;", "while ($slices > 0) {", "  $slices -= 2;", "  $rounds++;", "}", "echo $rounds;"),
         "The slices go 8, 6, 4, 2, 0. When there are 0 left, the loop ends."),
    task("Medium", "Charge the phone", "The battery is at 35 percent. It gains 20 every hour. Count the hours until it is 100 or more, and send <code>4 hours</code>.", L("<?php", "$battery = 35;"),
         L("<?php", "$battery = 35;", "$hours = 0;", "while ($battery < 100) {", "  $battery += 20;", "  $hours++;", "}", 'echo "$hours hours";'),
         "The values are 35, 55, 75, 95 and 115. That is 4 repeats.", "A real battery stops at 100. How can you use <code>if</code> to show 100, not 115?"),
    task("Challenge", "Two sixes", "Roll a dice until you have <strong>two</strong> sixes. Count the rolls and the sixes, and send both numbers. Hint: use <code>if</code> in the loop.", L("<?php", "$sixes = 0;", "$rolls = 0;"),
         L("<?php", "$sixes = 0;", "$rolls = 0;", "while ($sixes < 2) {", "  $dice = random_int(1, 6);", "  $rolls++;", "  if ($dice === 6) {", "    $sixes++;", "  }", "}", 'echo "$rolls rolls, ";', 'echo "$sixes sixes";'),
         "The condition tests the number of sixes, not the dice. The number of rolls changes each time you run the page.")]},

 {"id": "stopping-an-endless-loop", "lesson": "stopping-an-endless-loop", "title": "Stopping an endless loop",
  "intro": "<p>An <strong>endless loop</strong> never stops, because its condition never becomes false. Here the course stops it for you. To find the mistake, write a <strong>trace table</strong>: the values, one repeat at a time.</p>",
  "terms": terms("Endless loop", "Trace table"),
  "steps": ["Press <strong>Stop</strong> if the code is still running.", "Find the condition. Which variable does it test?", "Find the line that changes this variable. Is there one, and is it in the loop?", "Trace the first three or four values. Do they move towards the end?", "Can the counter jump over the end? Then use <code>&lt;</code> or <code>&lt;=</code>."],
  "images": [im("php-trace-table", "trace"), im("php-endless-causes", "causes")],
  "example": {"title": "a loop that shows its own trace", "intro": TRY + "Read the values line by line.</p>",
              "code": L("<?php", "$n = 20;", "while ($n > 1) {", '  echo "$n<br>";', "  $n = intdiv($n, 2);", "}", 'echo "End: $n";'), "sent": "20<br>10<br>5<br>2<br>End: 1",
              "explain": ["An <code>echo</code> in the loop is a quick way to trace a value.", "The numbers move towards 1, so the loop must end."]},
  "mistakes": [
    wrong("$i = 1;\nwhile ($i <= 5) {\n  echo $i;\n}\n$i++;", "The update is after the loop, so PHP never gets to it.", "$i = 1;\nwhile ($i <= 5) {\n  echo $i;\n  $i++;\n}"),
    wrong("for ($i = 1; $i <= 5; $i--) {\n  echo $i;\n}", "The counter goes the wrong way: 1, 0, -1.", F5 + "\n  echo $i;\n}"),
    wrong("$i = 1;\nwhile ($i !== 10) {\n  $i += 2;\n}", "The counter goes from 9 to 11. It is never 10.", "$i = 1;\nwhile ($i < 10) {\n  $i += 2;\n}")],
  "remember": REM[3],
  "practice": [
    task("Easy", "Add the update", "This loop never ends. Add one line, so that the page shows <code>3 2 1</code>.", L("<?php", "$n = 3;", "while ($n > 0) {", '  echo "$n ";', "}"),
         L("<?php", "$n = 3;", "while ($n > 0) {", '  echo "$n ";', "  $n--;", "}"),
         "The condition tests <code>$n</code>. Now it goes 3, 2, 1, 0, and the loop ends."),
    task("Medium", "The jump", "This loop never ends. Trace <code>$n</code> on paper. Then change the condition, so that the page shows <code>0 4 8</code>.", L("<?php", "$n = 0;", "while ($n !== 10) {", '  echo "$n ";', "  $n += 4;", "}"),
         L("<?php", "$n = 0;", "while ($n < 10) {", '  echo "$n ";', "  $n += 4;", "}"),
         "The values are 0, 4, 8, 12. <code>$n</code> jumps over 10, so test with <code>&lt;</code>."),
    task("Challenge", "A safety stop", "This player always rolls a 1, so a 6 never comes. Add a counter <code>$tries</code>. The loop must also stop after 10 tries. Send <code>Tries: 10</code>.", L("<?php", "$dice = 1;", "while ($dice !== 6) {", "  $dice = 1;", "}"),
         L("<?php", "$dice = 1;", "$tries = 0;", "while ($dice !== 6", "  && $tries < 10) {", "  $dice = 1;", "  $tries++;", "}", 'echo "Tries: $tries";'),
         "With <code>&amp;&amp;</code>, the loop goes on only while both sides are true. After 10 tries the second side is false.")]},

 {"id": "loops-that-build-a-list", "lesson": "loops-that-build-a-list", "title": "Loops that build a list",
  "intro": "<p>A loop can <strong>generate</strong> HTML that repeats, such as the items of a list. What you need once goes outside the loop. What repeats goes inside. End each item with <code>\\n</code> to keep the HTML easy to read.</p>",
  "terms": terms("Generate", "\\n"),
  "steps": ["Write the HTML by hand for two items. What is the same, and what changes?", "Put <code>&lt;ul&gt;</code> above the PHP part and <code>&lt;/ul&gt;</code> below it.", "Write the loop between them.", "Send one <code>&lt;li&gt;</code> in the block. Use <code>$i</code> for the part that changes.", "Look at <strong>HTML sent</strong>, and count the items."],
  "images": [im("php-list-inside-outside", "list")],
  "example": {"title": "best players", "intro": TRY + "Then change <code>ol</code> to <code>ul</code> in both tags.</p>",
              "code": L("<ol>", "<?php", "for ($i = 1; $i <= 3; $i++) {", "  $points = 400 - $i * 100;", '  echo "<li>$points</li>\\n";', "}", "?>", "</ol>"), "sent": "<ol>\n<li>300</li>\n<li>200</li>\n<li>100</li>\n</ol>",
              "explain": ["An <code>ol</code> list writes the numbers 1, 2 and 3 for you.", "The sum uses <code>$i</code>, so each item has fewer points than the one before."]},
  "mistakes": [
    wrong(F5 + "\n  echo \"<ul>\";\n  echo \"<li>$i</li>\";\n  echo \"</ul>\";\n}", "This makes five lists with one item each.", 'echo "<ul>";\n' + F5 + "\n  echo \"<li>$i</li>\";\n}\necho \"</ul>\";"),
    wrong("echo '<li>Level $i</li>';", "Single quotes show the name $i, not its value.", 'echo "<li>Level $i</li>";'),
    wrong('echo "<li class="new">";', "The second double quote ends the text too early. Use single quotes inside.", "echo \"<li class='new'>\";")],
  "remember": REM[4],
  "practice": [
    task("Easy", "Ten guests", "Build a list with the items <code>Guest 1</code> to <code>Guest 10</code>.", L("<ul>", "", "</ul>"), L("<ul>", "<?php", "for ($i = 1; $i <= 10; $i++) {", '  echo "<li>Guest $i</li>\\n";', "}", "?>", "</ul>"),
         "The <code>ul</code> tags are HTML, outside PHP. The loop sends only the items."),
    task("Medium", "Choose a year", "Fill the drop-down menu with the years 2020 to 2026.", L("<select>", "", "</select>"), L("<select>", "<?php", "$y = 2020;", "while ($y <= 2026) {", '  echo "<option>$y</option>";', "  $y++;", "}", "?>", "</select>"),
         "This answer uses <code>while</code>. A <code>for</code> loop that starts at 2020 works too."),
    task("Challenge", "Star rating", "The game has 3 of 5 stars. Send 5 signs: <code>*</code> for each star, and <code>-</code> for the rest. The page must show <code>***--</code>.", L("<?php", "$stars = 3;"),
         L("<?php", "$stars = 3;", F5, "  if ($i <= $stars) {", '    echo "*";', "  } else {", '    echo "-";', "  }", "}"),
         "The loop always repeats 5 times. The <code>if</code> chooses the sign on each repeat.", "Test 0 and 5 stars too.")]},

 {"id": "loops-that-build-a-table", "lesson": "loops-that-build-a-table", "title": "Loops that build a table",
  "intro": "<p>Each repeat of a loop can make one row of a table. <code>&lt;tr&gt;</code> is a row, <code>&lt;td&gt;</code> is a cell and <code>&lt;th&gt;</code> is a heading cell. Do your sums first, and then send the row. A total starts at 0 before the loop.</p>",
  "terms": terms("tr", "td", "th"),
  "steps": ["Write <code>&lt;table&gt;</code> and the heading row in HTML.", "Open PHP and start the loop.", "Work out the values for this row.", "Send <code>&lt;tr&gt;</code>, then one <code>&lt;td&gt;</code> for each value, then <code>&lt;/tr&gt;</code>.", "Close the loop, stop PHP, and write <code>&lt;/table&gt;</code>.", "Check the first row and the last row."],
  "images": [im("php-table-row", "row"), im("php-total-in-loop", "total")],
  "example": {"title": "savings table", "intro": TRY + "Then change 12 to another number.</p>",
              "code": L("<table>", "<tr><th>Week</th>", "<th>Saved</th></tr>", "<?php", "$sum = 0;", "for ($i = 1; $i <= 4; $i++) {", "  $sum += 12;", '  echo "<tr><td>$i</td>";', '  echo "<td>$sum</td></tr>";', "}", "?>", "</table>"),
              "sent": "<table>\n<tr><th>Week</th>\n<th>Saved</th></tr>\n" + "".join(TR(i, i * 12) for i in range(1, 5)) + "</table>",
              "explain": ["<code>$sum</code> is a running total. Each row shows the total up to that week.", "One <code>echo</code> can send a tag and a cell together."]},
  "mistakes": [
    wrong('echo "<td>$i * 7</td>";', "In quotes, this is only text. The cell shows 1 * 7.", '$ans = $i * 7;\necho "<td>$ans</td>";'),
    wrong(F5 + "\n  $sum = 0;\n  $sum += $i;\n}", "The total starts again at 0 on every repeat.", "$sum = 0;\n" + F5 + "\n  $sum += $i;\n}"),
    wrong('echo "<td>$i</td>";\necho "<td>$cost</td>";', "There is no row around the cells, so they are all in one row.", 'echo "<tr><td>$i</td>";\necho "<td>$cost</td></tr>";')],
  "remember": REM[5],
  "practice": [
    task("Easy", "One more column", "Add a third cell to each row. It shows three times <code>$i</code>.", L("<table>", "<?php", F5, "  $two = $i * 2;", '  echo "<tr><td>$i</td>";', '  echo "<td>$two</td>";', '  echo "</tr>";', "}", "?>", "</table>"),
         L("<table>", "<?php", F5, "  $two = $i * 2;", "  $three = $i * 3;", '  echo "<tr><td>$i</td>";', '  echo "<td>$two</td>";', '  echo "<td>$three</td>";', '  echo "</tr>";', "}", "?>", "</table>"),
         "Do the sum first, and send the new cell before <code>&lt;/tr&gt;</code>."),
    task("Medium", "Square numbers", "A square number is a number times itself, such as 3 times 3. Build a table with the numbers 1 to 6 and their squares.", L("<table>", "<tr><th>Number</th>", "<th>Square</th></tr>", "", "</table>"),
         L("<table>", "<tr><th>Number</th>", "<th>Square</th></tr>", "<?php", "for ($i = 1; $i <= 6; $i++) {", "  $sq = $i * $i;", '  echo "<tr><td>$i</td>";', '  echo "<td>$sq</td></tr>";', "}", "?>", "</table>"),
         "The last row must show 6 and 36."),
    task("Challenge", "Buy more, pay less", "One game costs 20. From 3 games, the whole order is 10 less. Build a table for 1 to 5 games, with the number and the price to pay.", L("<table>", "<tr><th>Games</th>", "<th>Pay</th></tr>", "", "</table>"),
         L("<table>", "<tr><th>Games</th>", "<th>Pay</th></tr>", "<?php", F5, "  $pay = $i * 20;", "  if ($i >= 3) {", "    $pay -= 10;", "  }", '  echo "<tr><td>$i</td>";', '  echo "<td>$pay</td></tr>";', "}", "?>", "</table>"),
         "The prices are 20, 40, 50, 70 and 90. Work out the price, change it with <code>if</code>, and only then send the row.")]},
]

notes = {"title": "Section 5 notes: Loops",
         "summary": "Step-by-step notes for Section 5: for loops, while loops, endless loops, and loops that build lists and tables, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        long_lines(c["id"], [c["example"]["code"]] + [t[k] for t in c["practice"] for k in ("starter", "solution")] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error")}} for c in concepts]}
    (PC / "notes-5.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-5.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
