"""Builds content/php-course/section-6.json (PHP Basic, Section 6 Arrays). Run: python3 scripts/make_php_section6.py
Helpers, rules for the text and the meaning of each key: see scripts/make_php_section1.py. More checks: sections 2, 4 and 5.
Two square brackets together mark a gap in a fill step, so do not write [[ or ]] in PHP code here: start each record on a new line.
Test every task, example and prediction in real PHP: python3 scripts/test_php_course.py 6 (after python3 generate.py)."""
import make_php_section1 as s1
from make_php_section1 import L, PC, RUNS, fill, from_php, img, long_lines, predict, quiz, set_letters, shows, task, true_false, ul, uses   # noqa: F401
from make_php_section2 import code_has, holds
from make_php_section4 import again
from make_php_section5 import in_order, lacks, once, rows

# Key word cards, as approved by Mark (25 Dec 2026)
T = {
    "Array": {"word": "Array", "say": "One variable that holds a list of values.", "eg": '$games = ["Maze", "Race"];', "mark": ["[", "]"]},
    "Item": {"word": "Item", "say": "One value in an array.", "eg": '"Maze"', "mark": '"Maze"'},
    "Index": {"word": "Index", "say": "The number of an item's place. It starts at 0.", "eg": "$games[0]", "mark": "0"},
    "foreach": {"word": "foreach", "say": "Repeats a block, once for each item in an array.", "eg": "foreach ($games as $game) { }", "mark": "foreach"},
    "as": {"word": "as", "say": "Gives each item a name to use in the block.", "eg": "$games as $game", "mark": " as "},
    "[ ]": {"word": "[ ]", "say": "Empty brackets add an item to the end.", "eg": '$games[] = "Golf";', "mark": "[]"},
    "count": {"word": "count", "say": "Tells you how many items there are.", "eg": "count($games)", "mark": "count"},
    "sort": {"word": "sort", "say": "Puts items in order, smallest first or A to Z.", "eg": "sort($games);", "mark": "sort"},
    "rsort": {"word": "rsort", "say": "Sorts the other way, largest first or Z to A.", "eg": "rsort($games);", "mark": "rsort"},
    "Key": {"word": "Key", "say": "A name for an item, used in place of a number.", "eg": '$price["Maze"]', "mark": '"Maze"'},
    "Associative array": {"word": "Associative array", "say": "An array with named keys.", "eg": '["Maze" => 20, "Race" => 15]', "mark": "=>"},
    "kv": {"word": "$k => $v", "say": "In foreach, gives you the key and the value.", "eg": "foreach ($cart as $k => $v) { }", "mark": "$k => $v"},
    "Record": {"word": "Record", "say": "All the facts about one thing.", "eg": '["name" => "Maze", "price" => 20]', "mark": ['"name"', '"price"']},
    "Nested array": {"word": "Nested array", "say": "An array inside another array.", "eg": '$games[0]["name"]', "mark": '[0]["name"]'},
    "in_array": {"word": "in_array", "say": "Asks if a value is in an array.", "eg": 'in_array("Maze", $games)', "mark": "in_array"},
    "array_sum": {"word": "array_sum", "say": "Adds up all the numbers in an array.", "eg": "array_sum($prices)", "mark": "array_sum"},
    "Average": {"word": "Average", "say": "The total divided by how many there are.", "eg": "$sum / count($scores)", "mark": "/"},
}

REM = {
    1: ["The first item is number 0, not 1.",
        "Put square brackets around the list, and a comma between items.",
        "<code>echo $games</code> shows only the word Array and a warning. Show one item: <code>$games[0]</code>.",
        "<code>$games[1] = \"Quiz\";</code> replaces the second item."],
    2: ["Write the array first, then <code>as</code>, then the name for one item.",
        "Use <code>$games</code> for the list and <code>$game</code> for one item.",
        "Do not put a semicolon after the last round bracket. The block would run only once.",
        "<code>foreach</code> needs no counter. It stops after the last item."],
    3: ["With 4 items, the last index is 3: <code>count($games) - 1</code>.",
        "<code>sort</code> changes the array itself. Do not write <code>$games = sort($games);</code>.",
        "<code>sort</code> puts capital letters before small letters: Zoo comes before apple.",
        "<code>$games = \"Golf\";</code> replaces the whole list. To add, use <code>$games[]</code>."],
    4: ["Use <code>=&gt;</code> between a key and its value.",
        "Put quote marks around a key: <code>$price[\"Maze\"]</code>.",
        "Capital letters matter: <code>\"maze\"</code> is not <code>\"Maze\"</code>.",
        "Do not use <code>sort</code> with named keys. It throws the names away. <code>ksort</code> sorts by key and keeps them."],
    5: ["Read <code>$games[0][\"name\"]</code> from left to right: first game, then its name.",
        "In the loop, <code>$game</code> is one record. Use <code>$game[\"name\"]</code>.",
        "Put the value in a variable before you use it in text: <code>$name = $game[\"name\"];</code>",
        "Put a comma after each record."],
    6: ["In <code>in_array</code>, the value comes first and the array second.",
        "<code>in_array</code> gives true or false, so use it with <code>if</code>.",
        "It looks for the whole item, and capital letters matter.",
        "These functions do not look inside records. Collect the names or prices in a new array first."],
    7: ["Use index numbers for a list, and named keys for the facts about one thing.",
        "Start an empty list with <code>[]</code> before the loop, and add to it inside the loop."],
}

ALT = {
    "boxes": "One array called $games, drawn as three boxes in a row. They hold Maze, Race and Golf. The index numbers under the boxes are 0, 1 and 2. $games[0] is Maze, the first item.",
    "each": "foreach goes through the array $games. In repeat 1, $game holds Maze. In repeat 2, $game holds Race. In repeat 3, $game holds Golf. There are no more items, so the loop stops.",
    "add": "Adding to an array. Before, $games holds Maze and Race, and count gives 2. The line $games[] = Golf adds a box at the end with index 2. Now count gives 3, and the last index is 2.",
    "sort": "The array starts as Race, Golf, Maze. After sort it is Golf, Maze, Race, from A to Z. After rsort it is Race, Maze, Golf, from Z to A.",
    "keys": "Two arrays with the same prices. The list has the numbers 0, 1 and 2 as its keys, and you must remember which game each number is. The associative array has the names Maze, Race and Golf as its keys, with the values 20, 15 and 10.",
    "kv": "foreach with a key and a value. The array $cart holds Maze with the value 2, and Race with the value 1. In repeat 1, $k is Maze and $v is 2. In repeat 2, $k is Race and $v is 1.",
    "record": "A game card and the record that holds its facts. The key name has the value Lava Maze, the key price has the value 20, and the key stock has the value 3.",
    "nested": "How to read $games[0][\"name\"] from left to right. $games is the whole list with two records. [0] picks the first record: name Lava Maze, price 20. [\"name\"] picks one value from it: Lava Maze.",
    "in": "in_array searches the list Maze, Race, Golf. Is Race in the list? True. Is race, with a small r, in the list? False. Is Rac in the list? False.",
    "average": "Three scores: 8, 9 and 10. array_sum adds them and gives 27. count gives 3. The average is 27 divided by 3, which is 9.",
    "choose": "Which kind of array do you need? For many things of the same kind, such as names of games, use a list with index numbers. For the facts about one thing, such as a name, a price and a stock, use named keys. For many things with facts, use a list of records.",
}

lessons = []


def learn(title, html, terms=(), **more):
    return s1.learn(title, html, (), **more) | {"terms": [T[t] for t in terms]}


EACH = uses("foreach", 1, "Uses a foreach loop", "Go through the array with <code>foreach (... as ...) { }</code>.")
GAMES = '$games = ["Maze", "Race"];'
THREE = L("$games = [", '  "Maze", "Race", "Golf",', "];")


def li(*items):
    return "".join(f"<li>{i}</li>" for i in items)


# ---------- Lesson 1 ----------
lessons.append({"id": "lists-and-index-0", "title": "Lists and Index 0",
 "summary": "Keep many values in one array, and read or change one item by its number.",
 "steps": [
  learn("One name for many values",
        "<p>The shop sells hundreds of games. Do you need <code>$game1</code>, <code>$game2</code>, <code>$game3</code> and so on? No. One <strong>array</strong> can hold them all.</p><!--term-->"
        "<p>Write the values in square brackets, with a comma between them. Each value is called an <strong>item</strong>.</p><!--term-->",
        ["Array", "Item"], image=img("php-array-boxes", ALT["boxes"]),
        code=L("<?php", *THREE, "echo $games[0];"), sent="Maze",
        after=ul("Try it and press Run. The page shows the first item.", "Change <code>0</code> to <code>2</code> and run it again. Now you see the last item.", "The comma after the last item is allowed. It makes it easy to add a new line later."),
        cheat=[{"code": GAMES, "say": "Makes an array with two items."}]),
  learn("Counting starts at 0",
        "<p>Each item has a number, its <strong>index</strong>. PHP starts at 0, not at 1. So the first item is <code>$games[0]</code>, and the second is <code>$games[1]</code>.</p><!--term-->"
        "<p>You can also use an item in double quotes. PHP swaps it for its value.</p>",
        ["Index"],
        code=L("<?php", "$scores = [8, 5, 9];", 'echo "First: $scores[0]<br>";', 'echo "Last: $scores[2]<br>";', "echo $scores[0] + $scores[1];"), sent="First: 8<br>Last: 9<br>13",
        after=ul("Try it and press Run. An array can hold numbers too. Numbers need no quote marks.", "The last line adds the first two items: 8 + 5."),
        cheat=[{"code": "$games[0]", "say": "The first item."}, {"code": "$games[2]", "say": "The third item."}]),
  quiz("$games holds four items. What is the index of the last one?",
       ["3", "4", "0", "1"],
       "The items have the numbers 0, 1, 2 and 3. The last number is always one less than the number of items."),
  learn("An item that is not there",
        "<p>What happens if you ask for number 3 in a list with three items? There is no such item. PHP shows a warning and carries on.</p>"
        "<p>You also get a warning if you try to show the whole array with <code>echo</code>. <code>echo</code> can only send one value at a time.</p>",
        code=L("<?php", *THREE, "echo $games[3];"), error="Warning",
        after=ul("Try it and press Run. Read the yellow box.", "Change the last line to <code>echo $games;</code> and run it again. The page shows only the word <code>Array</code> and a warning.")),
  learn("Change one item",
        "<p>An item works like a variable. Put its index in the brackets and give it a new value with <code>=</code>.</p>"
        "<p>The old value is gone, and the other items stay the same.</p>",
        code=L("<?php", *THREE, '$games[1] = "Quiz";', 'echo "$games[0], $games[1]";'), sent="Maze, Quiz",
        after=ul("Try it and press Run. <code>Quiz</code> has taken the place of <code>Race</code>.", "Change <code>[1]</code> to <code>[0]</code> in the line with <code>Quiz</code>. What does the page show now?"),
        cheat=[{"code": '$games[1] = "Quiz";', "say": "Replaces the second item."}],
        remember=REM[1]),
  predict("what the page shows", L("<?php", '$c = ["red", "blue", "tan"];', "echo $c[1];"),
          ["blue", "red", "tan", "1"],
          "Index 0 is red, so index 1 is blue.", sent="blue"),
  predict("what the page shows", L("<?php", "$n = [4, 7, 2];", "$n[0] = 10;", "echo $n[0] + $n[2];"),
          ["12", "6", "17", "10"],
          "The first item is now 10. 10 + 2 is 12.", sent="12"),
  true_false("$games[1] is the first item of the array.", False,
             "Counting starts at 0, so $games[1] is the second item."),
  quiz("Which line makes an array?",
       ['$pets = ["cat", "dog"];', '$pets = "cat", "dog";', '$pets = {"cat", "dog"};', '$pets = "[cat, dog]";'],
       "An array needs square brackets around the items. The last line is only one text, because the quote marks are outside."),
  fill("Show the first and the third day.",
       L("<?php", '$d = ["Mon"[[,]] "Tue", "Wed"];', "$a = [[0]];", "$b = [[2]];", 'echo "$d[$a] $d[$b]";'), [";", "1", "3"],
       "A comma goes between the items. The first item has index 0, and the third has index 2. The index can be in a variable."),
  task("Spot the bug: the last game",
       "<p>The page should show the <strong>last</strong> game, <code>Golf</code>. Press <strong>Run</strong>, read the yellow box and change one number.</p>",
       L("<?php", *THREE, 'echo "Last: $games[3]";'), L("<?php", *THREE, 'echo "Last: $games[2]";'),
       "There are three items. Their numbers are 0, 1 and 2.",
       shows("Last: Golf"), code_has("\\$games\\s*\\[", "Reads the item from the array", "Use <code>$games[2]</code> in the <code>echo</code> line."),
       RUNS),
  task("Your turn: top three",
       "<p>Show the three best players of the week.</p><ol>"
       "<li>Make an array <code>$top</code> with three names: <code>Ana</code>, <code>Ben</code> and <code>Cy</code>.</li>"
       "<li>Cy was not in the game. Replace the third item with <code>Dev</code>. Use its index.</li>"
       "<li>Show the first and the third player: <code>1st: Ana, 3rd: Dev</code></li></ol>",
       L("<?php", "// Make the array here", ""),
       L("<?php", '$top = ["Ana", "Ben", "Cy"];', '$top[2] = "Dev";', 'echo "1st: $top[0], ";', 'echo "3rd: $top[2]";'),
       'Start with $top = ["Ana", "Ben", "Cy"]; The third item has index 2, so write $top[2] = "Dev";',
       holds("$top", ["Ana", "Ben", "Dev"], "$top holds Ana, Ben and Dev", "At the end, <code>$top</code> must hold Ana, Ben and Dev, in this order."),
       code_has("\\$top\\s*\\[\\s*2\\s*\\]\\s*=", "Replaces the third item by its index", "Write <code>$top[2] = \"Dev\";</code> on its own line."),
       code_has("Cy", "The list starts with Cy in it", "Put all three names in the array first: Ana, Ben and Cy."),
       shows("1st: Ana, 3rd: Dev"), code_has("\\$top\\s*\\[\\s*0", "Reads the names from the array", "Use <code>$top[0]</code> and <code>$top[2]</code> in the <code>echo</code> line."), RUNS),
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "the-foreach-loop", "title": "The foreach Loop",
 "summary": "Do the same job for every item in an array, with no counter.",
 "steps": [
  learn("Once for each item",
        "<p>You want to show every game. You can write one <code>echo</code> line for each index, but what if the shop gets more games?</p>"
        "<p><strong>foreach</strong> goes through an array from the first item to the last. It runs its block once for each item.</p><!--term-->"
        "<p>After <strong>as</strong>, you choose a name. In each repeat, this variable holds the next item.</p><!--term-->",
        ["foreach", "as"], image=img("php-foreach-path", ALT["each"]),
        code=L("<?php", *THREE, "foreach ($games as $game) {", '  echo "<p>$game</p>";', "}"), sent="<p>Maze</p><p>Race</p><p>Golf</p>",
        after=ul("Try it and press Run. There are three items, so the block runs three times.", "Add <code>\"Quiz\",</code> on a new line under <code>\"Golf\",</code> and run it again. You did not change the loop."),
        cheat=[{"code": "foreach ($games as $game) { }", "say": "Runs the block once for each item. $game holds the item."}]),
  quiz("In foreach ($games as $game), what does $game hold?",
       ["One item, a new one in each repeat", "The whole list, again in each repeat", "The number of items in the list so far", "The position of the item in the list"],
       "$games is the whole list. In each repeat, $game holds the next item."),
  learn("Build a list from an array",
        "<p>In Section 5 you built HTML lists with a counter. Now the words can come from an array. The rule is the same: <code>&lt;ul&gt;</code> goes before the loop, and <code>&lt;/ul&gt;</code> goes after it.</p>"
        "<p>Good names help you. Use a word for many things, <code>$pets</code>, for the array, and a word for one thing, <code>$pet</code>, for the item.</p>",
        code=L("<?php", '$pets = [', '  "cat", "dog", "fish",', "];", "?>", "<ul>", "<?php", "foreach ($pets as $pet) {", '  echo "<li>$pet</li>";', "}", "?>", "</ul>"), sent="<ul>\n" + li("cat", "dog", "fish") + "</ul>",
        after=ul("Try it and press Run. Look at <strong>HTML sent</strong> too.", "Change the list so that it holds only <code>\"cat\",</code> and run it again. One item, one repeat.")),
  learn("Ask a question about each item",
        "<p>You can use everything you know in the block: sums, <code>if</code> and running totals.</p>"
        "<p>This code looks at each price and counts the cheap games.</p>",
        code=L("<?php", "$prices = [20, 8, 15, 5];", "$cheap = 0;", "foreach ($prices as $price) {", "  if ($price < 10) {", "    $cheap++;", "  }", "}", 'echo "$cheap cheap games";'), sent="2 cheap games",
        after=ul("Try it and press Run. The question is true for 8 and for 5.", "Change 10 to 16 and run it again.")),
  learn("$game is a copy",
        "<p>In each repeat, PHP copies the item into <code>$game</code>. You can change <code>$game</code> in the block, but the array stays the same.</p>"
        "<p>This is safe: you cannot break the list by accident.</p>",
        code=L("<?php", *THREE, "foreach ($games as $game) {", "  $game = strtoupper($game);", '  echo "$game ";', "}", 'echo "<br>$games[0]";'), sent="MAZE RACE GOLF <br>Maze",
        after=ul("Try it and press Run. The first line has capital letters. The array still holds <code>Maze</code>."),
        remember=REM[2]),
  predict("what the page shows", L("<?php", "$n = [3, 1, 2];", "foreach ($n as $x) {", "  echo $x * 2;", '  echo " ";', "}"),
          ["6 2 4", "2 4 6", "3 1 2", "6"],
          "foreach keeps the order of the array. It doubles 3, then 1, then 2.", sent="6 2 4 "),
  quiz("Which line is right?",
       ["foreach ($cars as $car) {", "foreach ($car as $cars) {", "foreach ($car in $cars) {", "for ($cars as $car) {"],
       "The array comes first, then as, then the name for one item. PHP does not use the word in here."),
  true_false("A foreach loop needs a counter such as $i.", False,
             "foreach finds the next item by itself and stops after the last one."),
  fill("Show every colour in a paragraph.",
       L("<?php", '$cols = ["red", "blue"];', "[[foreach]] ($cols [[as]] $col) {", '  echo "<p>[[$col]]</p>";', "}"), ["for", "in", "$cols"],
       "foreach goes through the array $cols. In the block, use $col, the name for one item."),
  task("Spot the bug: only the last game",
       "<p>The page should show all three games, but it shows only <code>Golf</code>. There is no error message. Press <strong>Run</strong>, read the tip and delete one sign.</p>",
       L("<?php", *THREE, "foreach ($games as $game); {", '  echo "<p>$game</p>";', "}"), L("<?php", *THREE, "foreach ($games as $game) {", '  echo "<p>$game</p>";', "}"),
       "Look between the last round bracket and the curly brace.",
       EACH, shows("Maze Race Golf", "The page shows Maze, Race and Golf", "The block must run once for each item. Delete the semicolon after the round brackets."),
       once("\\becho\\b", "The loop does the repeating", "Use only one <code>echo</code> line."), RUNS),
  task("Your turn: long names",
       "<p>The names on the new game boxes must be short. Show every name as an item of the list, and count the long names.</p><ol>"
       "<li>Between the <code>ul</code> tags, use <code>foreach</code> to send one <code>li</code> for each name.</li>"
       "<li>In the block, add 1 to <code>$long</code> if the name has more than 6 letters. Use <code>strlen</code>.</li>"
       "<li>Under the list, the page shows the number of long names. This line is ready.</li></ol>",
       L("<?php", "$names = [", '  "Golf", "Volcano", "Quiz",', '  "Dragons",', "];", "$long = 0;", "?>", "<ul>", "", "</ul>", "<p>Long: <?= $long ?></p>"),
       L("<?php", "$names = [", '  "Golf", "Volcano", "Quiz",', '  "Dragons",', "];", "$long = 0;", "?>", "<ul>", "<?php", "foreach ($names as $name) {", '  echo "<li>$name</li>";', "  if (strlen($name) > 6) {", "    $long++;", "  }", "}", "?>", "</ul>", "<p>Long: <?= $long ?></p>"),
       "Write <?php on a new line under <ul>, then foreach ($names as $name) { In the block: one echo line, and if (strlen($name) > 6) { $long++; }",
       EACH, rows("ul > li", 4, "The list has 4 items", "Send one <code><li></code> for each name, between the <code>ul</code> tags."),
       in_order(["Golf", "Volcano", "Quiz", "Dragons"], "The names are in the right order", "Send <code>$name</code> in each repeat."),
       from_php("li", "Volcano", "PHP sends the items", "Send the items with <code>echo</code>. Do not type the names in the HTML."),
       shows("Long: 2", None, "Volcano and Dragons have 7 letters. Add 1 to <code>$long</code> when <code>strlen</code> is more than 6."),
       again("It works for other names", "Use the array in the loop, and test each name with <code>strlen</code>. A name with exactly 6 letters is not long.", {"$names": ["Castle", "Moonwalk", "Ice"]}, rows("ul > li", 3, "", ""), shows("Castle Moonwalk Ice Long: 1")), RUNS),
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "add-count-and-sort", "title": "Add, Count and Sort",
 "summary": "Add items to the end of an array, count them, and put them in order.",
 "steps": [
  learn("Add to the end",
        "<p>A new game arrives. Write the array with <strong>empty square brackets</strong>, and PHP adds the value at the end. It chooses the next index for you.</p><!--term-->"
        "<p><strong>count</strong> tells you how many items there are.</p><!--term-->",
        ["[ ]", "count"], image=img("php-array-add", ALT["add"]),
        code=L("<?php", GAMES, '$games[] = "Golf";', "echo count($games);", 'echo ": $games[2]";'), sent="3: Golf",
        after=ul("Try it and press Run. The new item has index 2.", "Add one more line: <code>$games[] = \"Quiz\";</code> Put it before the <code>echo</code> lines and run the page again."),
        cheat=[{"code": '$games[] = "Golf";', "say": "Adds an item to the end."}, {"code": "count($games)", "say": "Gives the number of items."}]),
  quiz("$games holds 5 items. You run $games[] = \"Golf\"; What is the index of Golf?",
       ["5", "6", "0", "4"],
       "The old items have the numbers 0 to 4. The next number is 5."),
  learn("Find the last item",
        "<p>You often want the last item, but you do not always know how long the list is. Use <code>count</code>.</p>"
        "<p>With 3 items, the last index is 2. So take away 1.</p>",
        code=L("<?php", "$week = [12, 30, 25];", "$week[] = 41;", "$last = count($week) - 1;", 'echo "Last: $week[$last]";'), sent="Last: 41",
        after=ul("Try it and press Run. <code>count</code> gives 4, so <code>$last</code> is 3.", "Delete the line <code>$week[] = 41;</code> and run it again. The code still finds the last item.")),
  learn("Fill an empty array",
        "<p>An array can start empty: <code>$list = [];</code> Then a loop can fill it, item by item.</p>"
        "<p>This is very useful. You can go through one array and collect what you need in a new one.</p>",
        code=L("<?php", "$prices = [20, 8, 15, 5];", "$cheap = [];", "foreach ($prices as $price) {", "  if ($price < 10) {", "    $cheap[] = $price;", "  }", "}", "echo count($cheap);", 'echo ": $cheap[0] $cheap[1]";'), sent="2: 8 5",
        after=ul("Try it and press Run. The new array holds only 8 and 5. The old array has not changed."),
        cheat=[{"code": "$list = [];", "say": "Makes an empty array."}]),
  learn("Put items in order",
        "<p><strong>sort</strong> puts numbers from small to large, and text from A to Z. <strong>rsort</strong> does the opposite. The r is for reverse.</p><!--term--><!--term-->"
        "<p>These functions change the array itself. You do not need <code>=</code>.</p>",
        ["sort", "rsort"], image=img("php-array-sort", ALT["sort"]),
        code=L("<?php", "$games = [", '  "Race", "Golf", "Maze",', "];", "sort($games);", "foreach ($games as $game) {", '  echo "$game ";', "}"), sent="Golf Maze Race ",
        after=ul("Try it and press Run. The games are in order from A to Z.", "Change <code>sort</code> to <code>rsort</code> and run it again.", "Write <code>maze</code> with a small letter and use <code>sort</code>. It goes to the end, because capital letters come first."),
        cheat=[{"code": "sort($games);", "say": "Smallest first, or A to Z."}, {"code": "rsort($games);", "say": "Largest first, or Z to A."}],
        remember=REM[3]),
  predict("what the page shows", L("<?php", "$n = [30, 4, 100];", "sort($n);", "echo $n[0];"),
          ["4", "30", "100", "1"],
          "sort puts the smallest number first: 4, 30, 100.", sent="4"),
  predict("what the page shows", L("<?php", '$a = ["x", "y"];', '$a[] = "z";', '$a[0] = "w";', 'echo count($a) . $a[0];'),
          ["3w", "4w", "3x", "4z"],
          "[] adds one item, so there are 3. $a[0] = only replaces the first item.", sent="3w"),
  quiz("Which line puts the best score first?",
       ["rsort($scores);", "sort($scores);", "$scores = rsort($scores);", "rsort[$scores];"],
       "rsort puts the largest number first. It changes the array itself, so do not store what it gives back."),
  true_false("$games = \"Golf\"; adds Golf to the array $games.", False,
             "It replaces the whole array with one text. To add an item, write $games[] = \"Golf\";"),
  fill("Add a score, sort with the best first, and show how many scores there are.",
       L("<?php", "$scores = [40, 90];", "[[$scores]][] = 75;", "[[rsort]]($scores);", "echo [[count]]($scores);"), ["sort", "sum", "$score"],
       "Empty brackets add an item, rsort puts the largest first, and count gives 3."),
  task("Spot the bug: the list is gone",
       "<p>The page should show the games from A to Z: <code>Golf Maze Race</code>. Press <strong>Run</strong> and read the yellow box. Then fix one line.</p>",
       L("<?php", "$games = [", '  "Race", "Golf", "Maze",', "];", "$games = sort($games);", "foreach ($games as $game) {", '  echo "$game ";', "}"),
       L("<?php", "$games = [", '  "Race", "Golf", "Maze",', "];", "sort($games);", "foreach ($games as $game) {", '  echo "$game ";', "}"),
       "sort changes the array itself. It needs nothing in front of it.",
       uses("sort", 1, "Uses sort", "Keep <code>sort($games);</code>"), EACH, shows("Golf Maze Race"),
       holds("$games", ["Golf", "Maze", "Race"], "$games holds the sorted list", "Write only <code>sort($games);</code>"), RUNS),
  task("Your turn: high scores",
       "<p>Show the high scores of the shop's game night.</p><ol>"
       "<li>Add the new score, <code>$new</code>, to the end of <code>$scores</code>.</li>"
       "<li>Sort the scores, with the highest first.</li>"
       "<li>Show the best score: <code>Best: 95</code></li>"
       "<li>Show how many scores there are: <code>Scores: 5</code></li></ol>",
       L("<?php", "$scores = [60, 85, 40, 70];", "$new = 95;", ""),
       L("<?php", "$scores = [60, 85, 40, 70];", "$new = 95;", "$scores[] = $new;", "rsort($scores);", "$n = count($scores);", 'echo "Best: $scores[0]<br>";', 'echo "Scores: $n";'),
       "Write $scores[] = $new; and then rsort($scores); Now the best score is $scores[0]. Put count($scores) in a variable before you show it.",
       code_has("\\$scores\\s*\\[\\s*\\]\\s*=|array_push", "Adds the new score", "Write <code>$scores[] = $new;</code>"),
       holds("$scores", [95, 85, 70, 60, 40], "The scores are in order, highest first", "Add <code>$new</code> first, and then use <code>rsort($scores);</code>"),
       shows("Best: 95"), shows("Scores: 5"),
       again("It works for other scores", "Read the best score from the array, and use <code>count</code>. Do not type the numbers.", {"$scores": [30, 99], "$new": 50}, shows("Best: 99"), shows("Scores: 3")), RUNS),
 ]})

PRICE = L("$price = [", '  "Maze" => 20,', '  "Race" => 15,', "];")

# ---------- Lesson 4 ----------
lessons.append({"id": "named-keys", "title": "Named Keys",
 "summary": "Use words in place of index numbers, and go through the keys and values together.",
 "steps": [
  learn("Names, not numbers",
        "<p>Look at this list of prices: <code>[20, 15, 10]</code>. Which game costs 15? You cannot tell.</p>"
        "<p>You can give each value a name of your own. This name is a <strong>key</strong>.</p><!--term-->"
        "<p>Write the key, then an arrow <code>=&gt;</code>, then the value. An array with named keys is an <strong>associative array</strong>.</p><!--term-->",
        ["Key", "Associative array"], image=img("php-named-keys", ALT["keys"]),
        code=L("<?php", *PRICE, 'echo $price["Race"];'), sent="15",
        after=ul("Try it and press Run. The key goes in the square brackets, in quote marks.", "Change <code>\"Race\"</code> in the last line to <code>\"Maze\"</code> and run it again.", "Now try <code>\"maze\"</code>, with a small letter. PHP cannot find it, because capital letters matter."),
        cheat=[{"code": '["Maze" => 20]', "say": "An array with the key Maze and the value 20."}, {"code": '$price["Maze"]', "say": "The value with the key Maze."}]),
  quiz("Which line shows the price of Maze?",
       ['echo $price["Maze"];', "echo $price[Maze];", 'echo $price("Maze");', 'echo $price["20"];'],
       "Put the key in quote marks, inside square brackets."),
  learn("Add and change",
        "<p>To add a value, use a new key. To change a value, use a key that is already there.</p>"
        "<p>Each key can be in the array only once.</p>",
        code=L("<?php", *PRICE, '$price["Golf"] = 10;', '$price["Maze"] = 18;', "echo count($price);", 'echo " " . $price["Maze"];'), sent="3 18",
        after=ul("Try it and press Run. <code>Golf</code> is new, so now there are 3 items. <code>Maze</code> was there already, so only its value changed."),
        cheat=[{"code": '$price["Golf"] = 10;', "say": "Adds the key Golf, or changes its value."}]),
  learn("Key and value together",
        "<p><code>foreach</code> can give you the key as well as the value. Write two variables with an arrow between them: <strong>$k =&gt; $v</strong>.</p><!--term-->"
        "<p>We use <code>$k</code> for key and <code>$v</code> for value. You can choose other names.</p>",
        ["kv"], image=img("php-key-value", ALT["kv"]),
        code=L("<?php", "$cart = [", '  "Maze" => 2,', '  "Race" => 1,', "];", "foreach ($cart as $k => $v) {", '  echo "<p>$k: $v</p>";', "}"), sent="<p>Maze: 2</p><p>Race: 1</p>",
        after=ul("Try it and press Run. The page shows what is in the shopping cart.", "Change <code>$k =&gt; $v</code> to only <code>$v</code>, and <code>$k: $v</code> to <code>$v</code>. Now you get the values without the keys."),
        cheat=[{"code": "foreach ($cart as $k => $v) { }", "say": "Goes through the keys and the values."}]),
  learn("Sort by key",
        "<p>Be careful: <code>sort</code> gives every item a new number, so your named keys are lost.</p>"
        "<p>Use <code>ksort</code>. It puts the keys in order from A to Z and keeps each value with its key.</p>",
        code=L("<?php", "$cart = [", '  "Race" => 1,', '  "Golf" => 5,', "];", "ksort($cart);", "foreach ($cart as $k => $v) {", '  echo "$k: $v ";', "}"), sent="Golf: 5 Race: 1 ",
        after=ul("Try it and press Run. Golf comes first, and it still has the value 5.", "Change <code>ksort</code> to <code>sort</code> and run it again. The names are gone. You see 0 and 1."),
        cheat=[{"code": "ksort($cart);", "say": "Sorts by key and keeps the keys."}],
        remember=REM[4]),
  predict("what the page shows", L("<?php", '$age = ["Ana" => 12];', '$age["Ben"] = 14;', '$age["Ana"] = 13;', 'echo $age["Ana"];', "echo count($age);"),
          ["132", "123", "122", "133"],
          "Ana's value changes from 12 to 13. There are two keys, Ana and Ben. So the page shows 13 and then 2.", sent="132"),
  predict("what the page shows", L("<?php", "$n = [", '  "pens" => 3, "cups" => 2,', "];", "foreach ($n as $k => $v) {", '  echo "$v $k ";', "}"),
          ["3 pens 2 cups", "pens 3 cups 2", "0 3 1 2", "3 2 pens cups"],
          "$v is the value and $k is the key. The text shows the value first.", sent="3 pens 2 cups "),
  quiz("What goes between a key and its value in an array?",
       ["=>", "=", ":", "->"],
       "It is the same arrow as in match. It points from the key to the value."),
  true_false("$price[\"Maze\"] and $price[\"maze\"] are the same item.", False,
             "Capital letters matter in a key, so they are two different keys."),
  fill("Show the name and the points of each player.",
       L("<?php", "$pts = [", '  "Ana" [[=>]] 9, "Ben" => 7,', "];", "foreach ($pts as $k => [[$v]]) {", '  echo "[[$k]] has $v. ";', "}"), ["=", "$pts", "->"],
       "The arrow joins a key and its value. In the loop, $k holds the name and $v holds the points."),
  task("Spot the bug: no price",
       "<p>The page should show <code>Golf costs 10</code>. Press <strong>Run</strong>. There are two mistakes. Read the yellow box, fix one, and run it again.</p>",
       L("<?php", "$price = [", '  "Maze" => 20,', '  "Golf" = 10,', "];", '$p = $price["golf"];', 'echo "Golf costs $p";'),
       L("<?php", "$price = [", '  "Maze" => 20,', '  "Golf" => 10,', "];", '$p = $price["Golf"];', 'echo "Golf costs $p";'),
       "Line 4 needs an arrow. The key in line 6 must be the same as the key in the array.",
       RUNS, holds("$price", {"Maze": 20, "Golf": 10}, "$price holds two prices", "The array needs <code>\"Maze\" => 20</code> and <code>\"Golf\" => 10</code>."),
       shows("Golf costs 10"), again("The price comes from the array", "Read the price with <code>$price[\"Golf\"]</code>.", {"$price": {"Maze": 20, "Golf": 12}}, shows("Golf costs 12"))),
  task("Your turn: stock list",
       "<p>The shop wants a table of its stock. The array and the heading row are ready.</p><ol>"
       "<li>At the end of the first PHP part, add the key <code>Quiz</code> with the value <code>4</code> to <code>$stock</code>.</li>"
       "<li>Under the heading row, use <code>foreach</code> to send one row for each game. The first cell shows the key, and the second shows the value.</li></ol>",
       L("<?php", "$stock = [", '  "Maze" => 3,', '  "Race" => 0,', "];", "", "?>", "<table>", "<tr><th>Game</th>", "<th>Stock</th></tr>", "", "</table>"),
       L("<?php", "$stock = [", '  "Maze" => 3,', '  "Race" => 0,', "];", '$stock["Quiz"] = 4;', "?>", "<table>", "<tr><th>Game</th>", "<th>Stock</th></tr>", "<?php", "foreach (", "  $stock as $k => $v", ") {", '  echo "<tr><td>$k</td>";', '  echo "<td>$v</td></tr>";', "}", "?>", "</table>"),
       'Write $stock["Quiz"] = 4; Then use foreach ($stock as $k => $v) { You can write it on three lines. Send <tr><td>$k</td><td>$v</td></tr> in the block.',
       holds("$stock", {"Maze": 3, "Race": 0, "Quiz": 4}, "$stock holds Quiz with the value 4", "Write <code>$stock[\"Quiz\"] = 4;</code> after the array."),
       EACH, rows("tr", 4, "The table has 4 rows: the headings and 3 more", "Send one <code><tr></code> for each game. Keep the heading row."),
       in_order(["Maze 3", "Race 0", "Quiz 4"], "Each row shows a game and its stock", "Send <code>$k</code> in the first cell and <code>$v</code> in the second."),
       from_php("td", "Maze", "PHP sends the cells", "Send the cells with <code>echo</code>."),
       again("It works for other games", "Use the array in the loop. Do not type the names.", {"$stock": {"Golf": 7}}, shows("Golf 7 Quiz 4")), RUNS),
 ]})

SHOP = L("$games = [", '  ["name" => "Lava Maze",', '   "price" => 20],', '  ["name" => "Robo Race",', '   "price" => 15],', "];")

# ---------- Lesson 5 ----------
lessons.append({"id": "a-list-of-games", "title": "A List of Games",
 "summary": "Keep all the facts about each game together, and show the whole shop with one loop.",
 "steps": [
  learn("All the facts about one game",
        "<p>A game has a name, a price and a number in stock. These facts belong together, so put them in one array with named keys.</p>"
        "<p>An array that holds all the facts about one thing is a <strong>record</strong>.</p><!--term-->",
        ["Record"], image=img("php-record", ALT["record"]),
        code=L("<?php", "$game = [", '  "name" => "Lava Maze",', '  "price" => 20,', '  "stock" => 3,', "];", '$name = $game["name"];', '$price = $game["price"];', 'echo "$name costs $price";'), sent="Lava Maze costs 20",
        after=ul("Try it and press Run.", "Lines 7 and 8 put two values into variables. Then they are easy to use in text.", "Add a line that shows the stock."),
        cheat=[{"code": '$game["name"]', "say": "The name in the record $game."}]),
  learn("A list of records",
        "<p>The shop has more than one game. So make a list, and let each item be a record. An array inside another array is a <strong>nested array</strong>.</p><!--term-->"
        "<p>You need two pairs of brackets to read one value. Read them from left to right: <code>$games[0][\"name\"]</code> means the first game, and then its name.</p>",
        ["Nested array"], image=img("php-nested-array", ALT["nested"]),
        code=L("<?php", *SHOP, 'echo $games[0]["name"];', 'echo ", ";', 'echo $games[1]["price"];'), sent="Lava Maze, 15",
        after=ul("Try it and press Run. Line 8 reads the name of the first game. Line 10 reads the price of the second game.", "Change line 8 to show the name of the second game.", "Each record has its own brackets, and there is a comma after each one."),
        cheat=[{"code": '$games[0]["name"]', "say": "The name of the first game."}]),
  quiz("What does $games[1][\"price\"] give you?",
       ["The price of the second game", "The price of the first game", "The second price of a game", "The number of games"],
       "[1] is the second record, because counting starts at 0. [\"price\"] picks its price."),
  learn("Show the whole shop",
        "<p>Go through the list with <code>foreach</code>. In each repeat, <code>$game</code> is one record. Read its values with their keys.</p>"
        "<p>Why use <code>$name</code> and <code>$price</code>? Inside double quotes, <code>$game[\"name\"]</code> gives an error, because its quote marks end the text too early.</p>",
        code=L("<?php", *SHOP, "foreach ($games as $game) {", '  $name = $game["name"];', '  $price = $game["price"];', '  echo "<h3>$name</h3>";', '  echo "<p>$price coins</p>";', "}"),
        sent="<h3>Lava Maze</h3><p>20 coins</p><h3>Robo Race</h3><p>15 coins</p>",
        after=ul("Try it and press Run. Two records make two game cards.", "Add a third record above <code>];</code> with a game of your own. You do not need to change the loop."),
        cheat=[{"code": '$name = $game["name"];', "say": "In the loop: the name of this game, ready to use in text."}]),
  learn("Add or change a record",
        "<p>Empty brackets add a record to the end of the list, as they do with any item.</p>"
        "<p>To change one fact, use both pairs of brackets.</p>",
        code=L("<?php", *SHOP, "$games[] = [", '  "name" => "Star Golf",', '  "price" => 10,', "];", '$games[0]["price"] = 18;', "echo count($games);", 'echo " records<br>";', 'echo $games[0]["price"];'), sent="3 records<br>18",
        after=ul("Try it and press Run. The list has 3 records now. The first game costs 18, not 20."),
        cheat=[{"code": '$games[0]["price"] = 18;', "say": "Changes the price of the first game."}],
        remember=REM[5]),
  predict("what the page shows", L("<?php", "$pets = [", '  ["name" => "Rex",', '   "age" => 4],', '  ["name" => "Mia",', '   "age" => 7],', "];", 'echo $pets[1]["name"];'),
          ["Mia", "Rex", "7", "name"],
          "[1] is the second record, and its name is Mia.", sent="Mia"),
  quiz("In foreach ($pets as $pet), how do you read the age of one pet?",
       ['$pet["age"]', '$pets["age"]', '$pet[0]["age"]', "$age"],
       "$pet is already one record, so it needs only the key. $pets is the whole list."),
  true_false("count($games) gives the number of facts in each record.", False,
             "It counts the items of the list, and each item is one record. So it gives the number of games."),
  fill("Show the name and the level of each player.",
       L("<?php", "$all = [", '  ["name" => "Ana",', '   "level" => 6],', '  ["name" => "Ben",', '   "level" => 9],', "];", "foreach ($all as $one) {", '  $n = $one["[[name]]"];', '  $lev = [[$one]]["level"];', '  echo "[[$n]]: $lev<br>";', "}"), ["$all", "0", "$name"],
       "$one is one record. Read each value with its key, and then use the variables in the text."),
  task("Spot the bug: names please",
       "<p>The page should show <code>Lava Maze</code> and <code>Robo Race</code>. Press <strong>Run</strong> and read the yellow box. Then fix the line in the loop.</p>",
       L("<?php", *SHOP, "foreach ($games as $game) {", '  $name = $games["name"];', '  echo "<p>$name</p>";', "}"),
       L("<?php", *SHOP, "foreach ($games as $game) {", '  $name = $game["name"];', '  echo "<p>$name</p>";', "}"),
       "Which variable holds one record: $games or $game?",
       RUNS, EACH, rows("p", 2, "The page has two paragraphs", "Send one paragraph in each repeat."), in_order(["Lava Maze", "Robo Race"], "The page shows both names", "Read the name from one record: <code>$game[\"name\"]</code>."),
       once("\\becho\\b", "The loop does the repeating", "Use only one <code>echo</code> line.")),
  task("Your turn: sale list",
       "<p>Everything is 5 coins off today. Show the new prices.</p><ol>"
       "<li>Add a third record to the end of <code>$games</code>: the name <code>Star Golf</code> and the price <code>10</code>.</li>"
       "<li>Between the <code>ul</code> tags, use <code>foreach</code> to send one <code>li</code> for each game.</li>"
       "<li>Each item shows the name and the price minus 5, such as <code>Lava Maze: 15</code></li></ol>",
       L("<?php", *SHOP, "", "?>", "<ul>", "", "</ul>"),
       L("<?php", *SHOP, "$games[] = [", '  "name" => "Star Golf",', '  "price" => 10,', "];", "?>", "<ul>", "<?php", "foreach ($games as $game) {", '  $n = $game["name"];', '  $new = $game["price"] - 5;', '  echo "<li>$n: $new</li>";', "}", "?>", "</ul>"),
       'Start the new record with $games[] = [ and end it with ]; In the loop: $name = $game["name"]; and $new = $game["price"] - 5;',
       EACH, rows("ul > li", 3, "The list has 3 items", "Send one <code><li></code> for each record, and add the third record."),
       shows("Lava Maze: 15"), shows("Robo Race: 10"), shows("Star Golf: 5"),
       from_php("li", "Star Golf", "PHP sends the items", "Send the items with <code>echo</code>."),
       again("It works for other games", "Read each name and price from the record. Add the third record after the array, with <code>$games[]</code>.", {"$games": [{"name": "Moon Cafe", "price": 30}]}, rows("ul > li", 2, "", ""), shows("Moon Cafe: 25"), shows("Star Golf: 5")), RUNS),
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "search-and-add-up", "title": "Search and Add Up",
 "summary": "Find out if a value is in an array, add up numbers and work out an average.",
 "steps": [
  learn("Is it in the list?",
        "<p>A customer asks for a game. You could look at each item with a loop. But PHP has a function for this job: <strong>in_array</strong>.</p><!--term-->"
        "<p>Give it the value first, and then the array. It gives back <code>true</code> or <code>false</code>, so it fits well in <code>if</code>.</p>",
        ["in_array"], image=img("php-in-array", ALT["in"]),
        code=L("<?php", *THREE, '$ask = "Race";', "if (in_array($ask, $games)) {", '  echo "Yes, we have $ask";', "} else {", '  echo "Sorry, no $ask";', "}"), sent="Yes, we have Race",
        after=ul("Try it and press Run.", "Change <code>\"Race\"</code> in the line with <code>$ask</code> to <code>\"race\"</code> and run it again. Capital letters matter.", "Try <code>\"Rac\"</code> too. PHP looks for the whole item, not a part of it."),
        cheat=[{"code": 'in_array("Maze", $games)', "say": "true if Maze is in the array."}]),
  quiz("Which code asks if blue is in $cols?",
       ['in_array("blue", $cols)', 'in_array($cols, "blue")', '$cols("blue")', 'count("blue", $cols)'],
       "The value comes first and the array second."),
  learn("Text or number?",
        "<p><code>in_array</code> is not as strict as <code>===</code>. It says that the text <code>\"5\"</code> and the number <code>5</code> are the same.</p>"
        "<p>If you want a strict test, add <code>true</code> as a third value. Then the type must be the same too.</p>",
        code=L("<?php", "$a = [5, 8];", 'var_dump(in_array("5", $a));', "var_dump(in_array(", '  "5", $a, true', "));"), sent="bool(true)\nbool(false)\n",
        after=ul("Try it and press Run. The first answer is true. The second is false, because <code>\"5\"</code> is text.", "For lists of names you do not need the third value.")),
  learn("Add up and find the average",
        "<p><strong>array_sum</strong> adds up all the numbers in an array. You do not need a loop.</p><!--term-->"
        "<p>For the <strong>average</strong>, divide the total by the number of items. You know how to count them.</p><!--term-->",
        ["array_sum", "Average"], image=img("php-average", ALT["average"]),
        code=L("<?php", "$scores = [8, 9, 10];", "$sum = array_sum($scores);", "$avg = $sum / count($scores);", 'echo "Sum: $sum<br>";', 'echo "Average: $avg";'), sent="Sum: 27<br>Average: 9",
        after=ul("Try it and press Run. 27 divided by 3 is 9.", "Add the score 3 and run it again.", "An empty array has 0 items, and you cannot divide by 0. So check <code>count</code> first if a list can be empty."),
        cheat=[{"code": "array_sum($prices)", "say": "Adds up all the numbers."}, {"code": "$sum / count($scores)", "say": "The average."}]),
  learn("Collect first, then search",
        "<p><code>in_array</code> and <code>array_sum</code> do not look inside records. So first collect the values you need in a new, simple list.</p>"
        "<p>One loop can fill two lists: one for the names and one for the prices.</p>",
        code=L("<?php", *SHOP, "$names = [];", "$prices = [];", "foreach ($games as $game) {", '  $names[] = $game["name"];', '  $prices[] = $game["price"];', "}", "echo array_sum($prices);", 'if (in_array("Robo Race",', "    $names)) {", '  echo " and we have it";', "}"), sent="35 and we have it",
        after=ul("Try it and press Run. <code>$prices</code> holds 20 and 15, so the total is 35.", "The question in <code>if</code> is on two lines only to fit on a small screen."),
        remember=REM[6]),
  predict("what the page shows", L("<?php", "$n = [2, 4, 6];", "$n[] = 8;", "echo array_sum($n);"),
          ["20", "12", "4", "2468"],
          "The list is now 2, 4, 6, 8. The sum is 20.", sent="20"),
  predict("what the page shows", L("<?php", '$a = ["Tea", "Milk"];', 'if (in_array("tea", $a)) {', '  echo "Yes";', "} else {", '  echo "No";', "}"),
          ["No", "Yes", "Tea", "Nothing"],
          "tea with a small t is not the same as Tea.", sent="No"),
  quiz("$marks holds 6, 7 and 8. Which code gives the average?",
       ["array_sum($marks) / count($marks)", "count($marks) / array_sum($marks)", "array_sum($marks) / 2", "$marks / 3"],
       "The total is 21 and there are 3 marks. 21 / 3 is 7."),
  true_false("in_array gives back the index of the item.", False,
             "It gives back only true or false."),
  fill("Show the total only if the code is in the list.",
       L("<?php", '$codes = ["A5", "B7"];', "$bill = [12, 30];", 'if ([[in_array]]("B7", [[$codes]])) {', "  echo [[array_sum]]($bill);", "}"), ["count", "$bill", "sort"],
       "in_array takes the value first and then the list of codes. array_sum adds 12 and 30."),
  task("Spot the bug: it is in the shop",
       "<p>The shop has <code>Lava Maze</code>, but the page says <code>No</code>. Press <strong>Run</strong> and read the tip. The array <code>$names</code> is ready for you. Change one word.</p>",
       L("<?php", *SHOP, '$ask = "Lava Maze";', "$names = [];", "foreach ($games as $game) {", '  $names[] = $game["name"];', "}", "if (in_array($ask, $games)) {", '  echo "Yes";', "} else {", '  echo "No";', "}"),
       L("<?php", *SHOP, '$ask = "Lava Maze";', "$names = [];", "foreach ($games as $game) {", '  $names[] = $game["name"];', "}", "if (in_array($ask, $names)) {", '  echo "Yes";', "} else {", '  echo "No";', "}"),
       "in_array does not look inside records. Which array holds only the names?",
       uses("in_array", 1, "Uses in_array", "Keep <code>in_array</code> in the question."), shows("Yes"),
       again("The page says No for a game that is not there", "Search for <code>$ask</code> in <code>$names</code>.", {"$ask": "Moon Cafe"}, shows("No"), lacks("Yes", "", "")), RUNS),
  task("Your turn: test marks",
       "<p>Write a page about a class test. The marks are in <code>$marks</code>.</p><ol>"
       "<li>Show the total: <code>Total: 30</code></li>"
       "<li>Show the average: <code>Average: 7.5</code></li>"
       "<li>Did somebody get 10? Show <code>Top mark!</code> if 10 is in the array. If not, show <code>No 10 yet</code></li></ol>",
       L("<?php", "$marks = [6, 9, 5, 10];", ""),
       L("<?php", "$marks = [6, 9, 5, 10];", "$sum = array_sum($marks);", "$avg = $sum / count($marks);", 'echo "<p>Total: $sum</p>";', 'echo "<p>Average: $avg</p>";', "if (in_array(10, $marks)) {", '  echo "<p>Top mark!</p>";', "} else {", '  echo "<p>No 10 yet</p>";', "}"),
       "Put array_sum($marks) in $sum. Then $avg = $sum / count($marks); For the last job, use if (in_array(10, $marks)) {",
       uses("array_sum", 1, "Uses array_sum", "Add up the marks with <code>array_sum($marks)</code>."), uses("in_array", 1, "Uses in_array", "Look for 10 with <code>in_array(10, $marks)</code>."),
       shows("Total: 30"), shows("Average: 7.5"), shows("Top mark"), lacks("No 10 yet", "It does not show both messages", "Use <code>if</code> and <code>else</code>, so that only one message is shown."),
       again("It works for other marks", "Use <code>count($marks)</code> to divide, and an <code>else</code> part for the last message.", {"$marks": [4, 8]}, shows("Total: 12"), shows("Average: 6"), shows("No 10 yet"), lacks("Top mark", "", "")), RUNS),
 ]})

STOCK = L("$games = [", '  ["name" => "Lava Maze",', '   "price" => 20,', '   "stock" => 3],', '  ["name" => "Frost Jump",', '   "price" => 15,', '   "stock" => 0],', '  ["name" => "Robo Race",', '   "price" => 24.50,', '   "stock" => 2],', "];", '$ask = "Robo Race";')
SHELF = lambda *g: [{"name": n, "price": p, "stock": s} for n, p, s in g]   # noqa: E731

# ---------- Lesson 7 ----------
lessons.append({"id": "section-6-quiz-and-project", "title": "Section 6 Quiz and Project",
 "summary": "Check what you know about lists, foreach, named keys and records. Then build the game shelf of the shop.",
 "steps": [
  learn("Section 6 review",
        "<p>Time to check what you have learned in Section 6.</p><ol><li>Answer eight quiz questions.</li><li>Fill in the gaps in two pieces of code.</li><li>Build the section project: Game shelf.</li></ol>"
        "<p>Look at the picture. Which kind of array fits a list of your friends and their birthdays?</p>",
        image=img("php-which-array", ALT["choose"]), remember=REM[7]),
  predict("what the page shows", L("<?php", '$d = ["Mon", "Tue", "Wed"];', "$d[1] = \"Fri\";", 'echo "$d[0] $d[1]";'),
          ["Mon Fri", "Fri Tue", "Mon Tue", "Tue Fri"],
          "Index 1 is the second item, so Fri replaces Tue.", sent="Mon Fri"),
  quiz("What does count($list) - 1 give you?",
       ["The index of the last item", "The number of items", "The last item", "The list without its last item"],
       "Counting starts at 0, so the last index is one less than the number of items."),
  true_false("After sort($n); the array $n itself is in a new order.", True,
             "sort changes the array. You do not store what it gives back."),
  quiz("Which array is best for the facts about one book?",
       ['["title" => "Sky", "pages" => 90]', '["Sky", 90]', '"Sky, 90"', '["Sky" => 90 => "pages"]'],
       "Named keys say what each value means: the title and the pages."),
  predict("what the page shows", L("<?php", '$b = ["x" => 2, "y" => 5];', "$t = 0;", "foreach ($b as $k => $v) {", "  $t += $v;", "}", 'echo "$t $k";'),
          ["7 y", "7 x", "2 x", "5 y"],
          "The loop adds 2 and 5. After the loop, $k still holds the last key, y.", sent="7 y"),
  quiz("$cars is a list of records. How do you read the colour of the first car?",
       ['$cars[0]["colour"]', '$cars["colour"][0]', '$cars[1]["colour"]', '$cars["colour"]'],
       "First pick the record with its index, 0. Then pick the value with its key."),
  quiz("What is wrong with if (in_array($names, \"Ana\"))?",
       ["The value must come first", "in_array needs no brackets", "Ana needs no quote marks", "in_array works only with numbers"],
       "Write in_array(\"Ana\", $names): first the value, then the array."),
  true_false("array_sum adds up the prices in a list of records.", False,
             "It adds only simple numbers. Collect the prices in a new array first."),
  fill("Collect the long words in a new list and count them.",
       L("<?php", '$w = ["sun", "earth", "sky"];', "$big = [];", "foreach ($w [[as]] $x) {", "  if (strlen($x) > 4) {", "    [[$big]][] = $x;", "  }", "}", "echo [[count]]($big);"), ["in", "$w", "sort"],
       "Go through $w, add each long word to $big, and count the new list. The page shows 1."),
  fill("Show each country and its capital.",
       L("<?php", "$caps = [", '  "Peru" [[=>]] "Lima",', '  "Mali" => "Bamako",', "];", "foreach ($caps as [[$k]] => $v) {", '  echo "$k: [[$v]]<br>";', "}"), ["=", "$caps", "->"],
       "The key is the country and the value is the capital."),
  task("Project: Game shelf",
       "<p>Build the page that shows every game in the shop. The games are in <code>$games</code>, and the HTML is ready, with gaps.</p><ol>"
       "<li>Under <code>$ask</code>, add a fourth record to the end of <code>$games</code>: the name <code>Star Golf</code>, the price <code>10</code> and the stock <code>4</code>.</li>"
       "<li>Show the number of games after <code>Games:</code></li>"
       "<li>Between the <code>ul</code> tags, use <code>foreach</code> to send one <code>li</code> for each game: the name and the price with two decimal places, such as <code>Lava Maze: $20.00</code></li>"
       "<li>If the stock is 0, show <code>Sold out</code> and not the price: <code>Frost Jump: Sold out</code></li>"
       "<li>What are all the games on the shelf worth? In the loop, add price times stock to a list called <code>$worth</code>. Then use <code>array_sum</code>, and show the total with two decimal places after <code>Worth: $</code></li>"
       "<li>In the loop, collect the names in <code>$names</code>. Then sort them, and show the first name after <code>First:</code></li>"
       "<li>Is the game in <code>$ask</code> in the shop? Show <code>Yes</code> or <code>No</code> after <code>In the shop:</code></li></ol>"
       "<p>All the games are worth $149.00. Press Run after each job.</p>"
       "<p><strong>Extra challenge:</strong> when all the checks pass, add a game of your own. What will the total be?</p>",
       L("<?php", *STOCK, "", "?>", "<h2>Game shelf</h2>", "<p>Games: </p>", "<ul>", "", "</ul>", "<p>Worth: $</p>", "<p>First: </p>", "<p>In the shop: </p>"),
       L("<?php", *STOCK, "$games[] = [", '  "name" => "Star Golf",', '  "price" => 10,', '  "stock" => 4,', "];", "$count = count($games);", "$names = [];", "$worth = [];", "?>",
         "<h2>Game shelf</h2>", "<p>Games: <?= $count ?></p>", "<ul>", "<?php", "foreach ($games as $game) {", '  $n = $game["name"];', '  $p = $game["price"];', '  $s = $game["stock"];',
         "  $names[] = $n;", "  $worth[] = $p * $s;", '  $show = "Sold out";', "  if ($s > 0) {", "    $show = number_format(", "      $p, 2", "    );", '    $show = "$" . $show;', "  }", '  echo "<li>$n: $show</li>";', "}",
         "sort($names);", "$sum = array_sum($worth);", "$sum = number_format(", "  $sum, 2", ");", '$has = "No";', "if (in_array($ask, $names)) {", '  $has = "Yes";', "}", "?>", "</ul>",
         "<p>Worth: $<?= $sum ?></p>", "<p>First: <?= $names[0] ?>", "</p>", "<p>In the shop: <?= $has ?>", "</p>"),
       "Do one job at a time. Before the loop, make two empty lists: $names = []; and $worth = []; In the loop, read the name, the price and the stock into variables. After the loop, use sort, array_sum and in_array.",
       holds("$games", SHELF(("Lava Maze", 20, 3), ("Frost Jump", 15, 0), ("Robo Race", 24.5, 2), ("Star Golf", 10, 4)), "$games holds four records", "Write <code>$games[] = [</code>, then the keys <code>name</code>, <code>price</code> and <code>stock</code> with their values, then <code>];</code>"),
       from_php("p", "Games: 4", "The page shows: Games: 4", "Put <code>count($games)</code> after <code>Games:</code>"), EACH,
       rows("ul > li", 4, "The list has 4 items", "Send one <code><li></code> for each game, between the <code>ul</code> tags."),
       shows("Lava Maze: $20.00", None, "Show the name and <code>number_format</code> of the price, with a <code>$</code> in front."), shows("Robo Race: $24.50", None, "Use <code>number_format</code> with 2 decimal places."),
       shows("Frost Jump: Sold out", None, "Use <code>if</code> with the stock. When it is 0, show <code>Sold out</code>."),
       uses("array_sum", 1, "Uses array_sum", "Add up the list <code>$worth</code> with <code>array_sum</code>."),
       from_php("p", "Worth: $149.00", "The page shows: Worth: $149.00", "In the loop, add price times stock to <code>$worth</code> with <code>$worth[] = </code>. Add up the list after the loop."),
       from_php("p", "First: Frost Jump", "The page shows: First: Frost Jump", "Use <code>sort($names);</code> after the loop, and show <code>$names[0]</code>."),
       uses("in_array", 1, "Uses in_array", "Search for <code>$ask</code> with <code>in_array</code>."),
       from_php("p", "In the shop: Yes", "The page shows: In the shop: Yes", "Use <code>if (in_array($ask, $names))</code>. Show <code>Yes</code> or <code>No</code>."),
       again("The page works for another shelf", "Read every value from the array. Add Star Golf after the array, with <code>$games[]</code>.", {"$games": SHELF(("Zoo Quest", 8, 1), ("Ant Race", 12.75, 2)), "$ask": "Lava Maze"},
             shows("Games: 3"), shows("Ant Race: $12.75"), shows("Worth: $73.50"), shows("First: Ant Race"), shows("In the shop: No")),
       again("The page works when the only old game is sold out", "Test the stock of each game with <code>if</code>.", {"$games": SHELF(("Moon Cafe", 30, 0)), "$ask": "Moon Cafe"},
             shows("Moon Cafe: Sold out"), shows("Worth: $40.00"), shows("In the shop: Yes")),
       RUNS, project=True),
 ]})
LETTERS = "BDACDBACBDCADBBCADCABDCBADCDABCA"
set_letters(lessons, LETTERS[:sum(1 for l in lessons for s in l["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    s1.save("section-6.json", lessons)
