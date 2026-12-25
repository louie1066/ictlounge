"""Builds content/php-course/notes-6.json (PHP Basic, Section 6 notes). Run: python3 scripts/make_php_notes6.py
Key word cards, alt text and Remember points come from make_php_section6.py. "sent" and "error" on an example are for scripts/test_php_course.py only."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_php_notes1 import task   # noqa: E402
from make_php_section6 import ALT, L, PC, REM, SHOP, T, THREE, long_lines   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course/{name}.svg", "alt": ALT[key]}


def wrong(bad, why, right):
    return {"wrong": bad, "why": why, "right": right}


TRY = "<p>Click <strong>Try it</strong> and press Run. "

concepts = [
 {"id": "lists-and-index-0", "lesson": "lists-and-index-0", "title": "Lists and index 0",
  "intro": "<p>An <strong>array</strong> is one variable that holds many values. Each value is an <strong>item</strong>, and each item has a number, its <strong>index</strong>. The first index is 0.</p>",
  "terms": terms("Array", "Item", "Index"),
  "steps": ["Choose a name for the list, such as <code>$games</code>.", "Write the items in square brackets, with a comma between them.", "To read an item, write the index in square brackets: <code>$games[0]</code>.", "To replace an item, give it a new value: <code>$games[1] = \"Quiz\";</code>", "Check the last index. It is one less than the number of items."],
  "images": [im("php-array-boxes", "boxes")],
  "example": {"title": "a daily menu", "intro": TRY + "Then change the lunch.</p>",
              "code": L("<?php", "$menu = [", '  "eggs", "soup", "rice",', "];", '$menu[2] = "pasta";', 'echo "Lunch: $menu[1]<br>";', 'echo "Dinner: $menu[2]";'), "sent": "Lunch: soup<br>Dinner: pasta",
              "explain": ["Index 1 is the second item, soup.", "The third item was rice. Line 5 replaces it with pasta."]},
  "mistakes": [
    wrong('$games = ["Maze" "Race"];', "There is no comma between the items.", '$games = ["Maze", "Race"];'),
    wrong("echo $games;", "echo cannot send a whole array. It shows only the word Array.", "echo $games[0];"),
    wrong("echo $games(0);", "An index goes in square brackets.", "echo $games[0];")],
  "remember": REM[1],
  "practice": [
    task("Easy", "Second colour", "Send the second item of the array.", L("<?php", '$cols = ["red", "blue"];'), L("<?php", '$cols = ["red", "blue"];', "echo $cols[1];"),
         "The second item has index 1."),
    task("Medium", "Swap the winner", "The first runner was too early. Replace the first name with <code>Kai</code>, and then send all three names.", L("<?php", '$run = ["Leo", "Mia", "Zoe"];'),
         L("<?php", '$run = ["Leo", "Mia", "Zoe"];', '$run[0] = "Kai";', 'echo "$run[0] $run[1] ";', "echo $run[2];"),
         "Only index 0 changes. Mia and Zoe stay in their places."),
    task("Challenge", "A random game", "Send one game from the list by chance. Hint: use <code>random_int</code> to choose the index.", L("<?php", *THREE),
         L("<?php", *THREE, "$i = random_int(0, 2);", "echo $games[$i];"),
         "The index numbers go from 0 to 2, so use <code>random_int(0, 2)</code>.", "What happens with <code>random_int(1, 3)</code>? Sometimes there is a warning, and Maze never comes.")]},

 {"id": "the-foreach-loop", "lesson": "the-foreach-loop", "title": "The foreach loop",
  "intro": "<p>A <strong>foreach</strong> loop goes through an array from the first item to the last. The name after <strong>as</strong> holds one item in each repeat. You need no counter.</p>",
  "terms": terms("foreach", "as"),
  "steps": ["Start with an array.", "Write <code>foreach (</code> and the name of the array.", "Write <code>as</code> and a name for one item: <code>$games as $game</code>.", "Close the round bracket and open a block with a curly brace.", "In the block, use the name for one item.", "Send tags such as <code>&lt;ul&gt;</code> before and after the loop."],
  "images": [im("php-foreach-path", "each")],
  "example": {"title": "add up a bill", "intro": TRY + "Then add one more price to the list.</p>",
              "code": L("<?php", "$bill = [4, 7, 2];", "$sum = 0;", "foreach ($bill as $price) {", "  $sum += $price;", '  echo "$price coins<br>";', "}", 'echo "Total: $sum";'), "sent": "4 coins<br>7 coins<br>2 coins<br>Total: 13",
              "explain": ["The total starts at 0 before the loop.", "Each repeat adds one price and sends one line.", "The last line is after the loop, so it runs once."]},
  "mistakes": [
    wrong("foreach ($game as $games) {\n  echo $game;\n}", "The array must come first.", "foreach ($games as $game) {\n  echo $game;\n}"),
    wrong("foreach ($games as $game) {\n  echo $games;\n}", "$games is the whole array. Send one item.", "foreach ($games as $game) {\n  echo $game;\n}"),
    wrong("foreach ($games as $game); {\n  echo $game;\n}", "The semicolon ends the loop. The block runs only once, for the last item.", "foreach ($games as $game) {\n  echo $game;\n}")],
  "remember": REM[2],
  "practice": [
    task("Easy", "Say hello", "Send <code>Hello Ana! Hello Ben!</code> with one loop.", L("<?php", '$names = ["Ana", "Ben"];'), L("<?php", '$names = ["Ana", "Ben"];', "foreach ($names as $name) {", '  echo "Hello $name! ";', "}"),
         "There are two names, so the block runs two times."),
    task("Medium", "A menu of games", "Fill the drop-down menu with the games in the array.", L("<?php", *THREE, "?>", "<select>", "", "</select>"),
         L("<?php", *THREE, "?>", "<select>", "<?php", "foreach ($games as $game) {", '  echo "<option>$game";', '  echo "</option>";', "}", "?>", "</select>"),
         "Each item becomes one <code>&lt;option&gt;</code>. The <code>select</code> tags stay outside the loop."),
    task("Challenge", "The largest number", "Find the largest number in the list with a loop. Hint: start <code>$best</code> at 0, and compare each number with it.", L("<?php", "$n = [12, 45, 7, 31];", "$best = 0;"),
         L("<?php", "$n = [12, 45, 7, 31];", "$best = 0;", "foreach ($n as $x) {", "  if ($x > $best) {", "    $best = $x;", "  }", "}", "echo $best;"),
         "<code>$best</code> goes 0, 12, 45. After that no number is larger.")]},

 {"id": "add-count-and-sort", "lesson": "add-count-and-sort", "title": "Add, count and sort",
  "intro": "<p>Use empty square brackets to add an item to the end of an array. <strong>count</strong> gives the number of items. <strong>sort</strong> and <strong>rsort</strong> put the items in order.</p>",
  "terms": terms("[ ]", "count", "sort", "rsort"),
  "steps": ["To start with an empty list, write <code>$list = [];</code>", "Add an item: <code>$list[] = \"Maze\";</code>", "Count the items: <code>count($list)</code>", "Find the last index: <code>count($list) - 1</code>", "Sort the list: <code>sort($list);</code> or <code>rsort($list);</code>", "Now <code>$list[0]</code> is the smallest or the largest item."],
  "images": [im("php-array-add", "add"), im("php-array-sort", "sort")],
  "example": {"title": "race times", "intro": TRY + "Then use <code>rsort</code> to find the slowest runner.</p>",
              "code": L("<?php", "$times = [31, 28, 35];", "$times[] = 27;", "sort($times);", "$n = count($times);", 'echo "$n runners<br>";', 'echo "Best: $times[0]";'), "sent": "4 runners<br>Best: 27",
              "explain": ["In a race, the best time is the smallest number.", "After <code>sort</code>, the smallest number has index 0."]},
  "mistakes": [
    wrong('$games = "Golf";', "This replaces the whole list with one text.", '$games[] = "Golf";'),
    wrong("$games = sort($games);", "sort gives back true, so the list is lost.", "sort($games);"),
    wrong("echo $games[count($games)];", "The last index is one less than the count.", "$last = count($games) - 1;\necho $games[$last];")],
  "remember": REM[3],
  "practice": [
    task("Easy", "One more pet", "Add <code>fish</code> to the end of the list. Then send the number of pets.", L("<?php", '$pets = ["cat", "dog"];'), L("<?php", '$pets = ["cat", "dog"];', '$pets[] = "fish";', "echo count($pets);"),
         "The page shows 3."),
    task("Medium", "First and last", "Sort the words from A to Z. Then send the first word and the last word: <code>apple pear</code>.", L("<?php", "$fruit = [", '  "pear", "fig", "apple",', "];"),
         L("<?php", "$fruit = [", '  "pear", "fig", "apple",', "];", "sort($fruit);", "$last = count($fruit) - 1;", 'echo "$fruit[0] ";', "echo $fruit[$last];"),
         "After <code>sort</code> the order is apple, fig, pear."),
    task("Challenge", "Even numbers only", "Collect the even numbers in a new list, <code>$even</code>. Send how many there are and the largest one: <code>3, 18</code>.", L("<?php", "$n = [5, 8, 18, 3, 2];", "$even = [];"),
         L("<?php", "$n = [5, 8, 18, 3, 2];", "$even = [];", "foreach ($n as $x) {", "  if ($x % 2 === 0) {", "    $even[] = $x;", "  }", "}", "rsort($even);", 'echo count($even) . ", ";', "echo $even[0];"),
         "A number is even when nothing is left after dividing by 2.", "After <code>rsort</code>, the largest number is first.")]},

 {"id": "named-keys", "lesson": "named-keys", "title": "Named keys",
  "intro": "<p>A <strong>key</strong> is a name for an item. It says what the value means. An array with named keys is an <strong>associative array</strong>. With <strong>$k =&gt; $v</strong>, <code>foreach</code> gives you the key and the value.</p>",
  "terms": terms("Key", "Associative array", "kv"),
  "steps": ["Write each item as <code>\"key\" =&gt; value</code>, with commas between the items.", "Read a value with its key: <code>$price[\"Maze\"]</code>.", "Use a new key to add a value.", "Use an old key to change a value.", "To go through the array, write <code>foreach ($price as $k =&gt; $v)</code>.", "To sort by key, use <code>ksort</code>."],
  "images": [im("php-named-keys", "keys"), im("php-key-value", "kv")],
  "example": {"title": "opening times", "intro": TRY + "Then add a line for Sunday.</p>",
              "code": L("<?php", "$open = [", '  "Friday" => "10 to 8",', '  "Saturday" => "9 to 6",', "];", "foreach ($open as $k => $v) {", '  echo "$k: $v<br>";', "}"), "sent": "Friday: 10 to 8<br>Saturday: 9 to 6<br>",
              "explain": ["The key is the day and the value is the time.", "The items keep the order in which you wrote them."]},
  "mistakes": [
    wrong('$price = ["Maze" = 20];', "A key and its value need an arrow.", '$price = ["Maze" => 20];'),
    wrong("echo $price[Maze];", "The key is text, so it needs quote marks.", 'echo $price["Maze"];'),
    wrong("sort($price);", "sort throws the names away. The keys become 0, 1, 2.", "ksort($price);")],
  "remember": REM[4],
  "practice": [
    task("Easy", "How old is Ben?", "Send the age of Ben.", L("<?php", "$age = [", '  "Ana" => 12, "Ben" => 14,', "];"), L("<?php", "$age = [", '  "Ana" => 12, "Ben" => 14,', "];", 'echo $age["Ben"];'),
         "Use the key <code>\"Ben\"</code>, with a capital B."),
    task("Medium", "Who can come in?", "Send the name of everybody who is 12 or older.", L("<?php", "$age = [", '  "Ana" => 12, "Ben" => 9,', '  "Dev" => 15,', "];"),
         L("<?php", "$age = [", '  "Ana" => 12, "Ben" => 9,', '  "Dev" => 15,', "];", "foreach ($age as $k => $v) {", "  if ($v >= 12) {", '    echo "$k ";', "  }", "}"),
         "Test the value, and send the key. The page shows Ana and Dev."),
    task("Challenge", "Count the votes", "Each vote is in the list <code>$votes</code>. Count them in <code>$sum</code>, and send <code>yes: 3, no: 2</code>. Hint: the vote itself is the key.", L("<?php", "$votes = [", '  "yes", "no", "yes",', '  "yes", "no",', "];", "$sum = [", '  "yes" => 0, "no" => 0,', "];"),
         L("<?php", "$votes = [", '  "yes", "no", "yes",', '  "yes", "no",', "];", "$sum = [", '  "yes" => 0, "no" => 0,', "];", "foreach ($votes as $vote) {", "  $sum[$vote]++;", "}", 'echo "yes: " . $sum["yes"];', 'echo ", no: " . $sum["no"];'),
         "<code>$vote</code> holds yes or no, so <code>$sum[$vote]</code> is the right counter each time.")]},

 {"id": "a-list-of-games", "lesson": "a-list-of-games", "title": "A list of games",
  "intro": "<p>A <strong>record</strong> holds all the facts about one thing, with named keys. A list of records is a <strong>nested array</strong>: an array with arrays inside it. Most shops and apps keep their data in this way.</p>",
  "terms": terms("Record", "Nested array"),
  "steps": ["Write the list with <code>[</code> and <code>];</code>", "Inside it, write one record for each thing, in its own square brackets.", "Put a comma after each record.", "Go through the list: <code>foreach ($games as $game)</code>.", "In the block, put the values into variables: <code>$name = $game[\"name\"];</code>", "Use the variables in your HTML."],
  "images": [im("php-record", "record"), im("php-nested-array", "nested")],
  "example": {"title": "players and levels", "intro": TRY + "Then add a third player.</p>",
              "code": L("<?php", "$all = [", '  ["name" => "Ana",', '   "level" => 6],', '  ["name" => "Ben",', '   "level" => 9],', "];", "foreach ($all as $one) {", '  $n = $one["name"];', '  $lev = $one["level"];', '  echo "<p>$n: $lev</p>";', "}"), "sent": "<p>Ana: 6</p><p>Ben: 9</p>",
              "explain": ["<code>$all</code> is the list. <code>$one</code> is one record.", "Every record has the same keys, so one block works for all of them."]},
  "mistakes": [
    wrong('foreach ($games as $game) {\n  echo $games["name"];\n}', "$games is the whole list. One record is $game.", 'foreach ($games as $game) {\n  echo $game["name"];\n}'),
    wrong('echo "Play $game["name"]";', "The quote marks around the key end the text too early.", '$name = $game["name"];\necho "Play $name";'),
    wrong('echo $games["name"][0];', "First choose the record, and then the key.", 'echo $games[0]["name"];')],
  "remember": REM[5],
  "practice": [
    task("Easy", "The second game", "Send the name of the second game.", L("<?php", *SHOP), L("<?php", *SHOP, 'echo $games[1]["name"];'),
         "The second record has index 1."),
    task("Medium", "Games in a table", "Send one table row for each game, with its name and its price.", L("<?php", *SHOP, "?>", "<table>", "", "</table>"),
         L("<?php", *SHOP, "?>", "<table>", "<?php", "foreach ($games as $game) {", '  $n = $game["name"];', '  $p = $game["price"];', '  echo "<tr><td>$n</td>";', '  echo "<td>$p</td></tr>";', "}", "?>", "</table>"),
         "Each repeat makes one row with two cells."),
    task("Challenge", "The cheapest game", "Send the name of the cheapest game. Hint: start with the first record in <code>$best</code>, and compare the prices.", L("<?php", *SHOP, "$best = $games[0];"),
         L("<?php", *SHOP, "$best = $games[0];", "foreach ($games as $game) {", '  $p = $game["price"];', '  if ($p < $best["price"]) {', "    $best = $game;", "  }", "}", 'echo $best["name"];'),
         "<code>$best</code> holds a whole record, so at the end you can read its name.", "Test it: make Lava Maze the cheapest game.")]},

 {"id": "search-and-add-up", "lesson": "search-and-add-up", "title": "Search and add up",
  "intro": "<p><strong>in_array</strong> tells you if a value is in an array. <strong>array_sum</strong> adds up all the numbers. Divide the total by <code>count</code> to get the <strong>average</strong>.</p>",
  "terms": terms("in_array", "array_sum", "Average"),
  "steps": ["To search, write the value first and then the array: <code>in_array(\"Maze\", $games)</code>.", "Use it as the condition of an <code>if</code>.", "To add up, write <code>$sum = array_sum($scores);</code>", "For the average, write <code>$sum / count($scores)</code>.", "Do you have records? First collect the values in a new list with a loop."],
  "images": [im("php-in-array", "in"), im("php-average", "average")],
  "example": {"title": "steps in a week", "intro": TRY + "Then change 7000 to 3000.</p>",
              "code": L("<?php", "$steps = [4000, 7000, 4000];", "$sum = array_sum($steps);", "$avg = $sum / count($steps);", 'echo "Average: $avg<br>";', "if (in_array(7000, $steps)) {", '  echo "A 7000 day!";', "}"), "sent": "Average: 5000<br>A 7000 day!",
              "explain": ["The total is 15000, and there are 3 days.", "<code>in_array</code> finds 7000, so the message is sent."]},
  "mistakes": [
    wrong('in_array($games, "Maze")', "The value comes first and the array second.", 'in_array("Maze", $games)'),
    wrong('echo in_array("Tea", $all);', "The page shows 1 for true and nothing for false.", 'if (in_array("Tea", $all)) {\n  echo "Yes";\n}'),
    wrong("$avg = array_sum($n) / 3;", "This is right only for three items.", "$sum = array_sum($n);\n$avg = $sum / count($n);")],
  "remember": REM[6],
  "practice": [
    task("Easy", "Pocket money", "Send the total of the coins.", L("<?php", "$coins = [5, 10, 2, 20];"), L("<?php", "$coins = [5, 10, 2, 20];", "echo array_sum($coins);"),
         "5 + 10 + 2 + 20 is 37."),
    task("Medium", "Is the name free?", "A new player wants the name in <code>$new</code>. Send <code>Taken</code> if it is in the list. If not, add it to the list and send <code>Welcome</code>.", L("<?php", '$names = ["ana", "ben"];', '$new = "dev";'),
         L("<?php", '$names = ["ana", "ben"];', '$new = "dev";', "if (in_array($new, $names)) {", '  echo "Taken";', "} else {", "  $names[] = $new;", '  echo "Welcome";', "}"),
         "Change <code>$new</code> to <code>ben</code> to test the other answer."),
    task("Challenge", "Average price", "Send the average price of the games. Hint: collect the prices in a new list first.", L("<?php", *SHOP, "$prices = [];"),
         L("<?php", *SHOP, "$prices = [];", "foreach ($games as $game) {", '  $prices[] = $game["price"];', "}", "$sum = array_sum($prices);", "echo $sum / count($prices);"),
         "The prices are 20 and 15, so the average is 17.5.")]},
]

notes = {"title": "Section 6 notes: Arrays",
         "summary": "Step-by-step notes for Section 6: lists, foreach, adding and sorting, named keys, lists of records, searching and averages, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        long_lines(c["id"], [c["example"]["code"]] + [t[k] for t in c["practice"] for k in ("starter", "solution")] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error")}} for c in concepts]}
    (PC / "notes-6.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-6.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
