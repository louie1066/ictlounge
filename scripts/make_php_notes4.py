"""Builds content/php-course/notes-4.json (PHP Basic, Section 4 notes). Run: python3 scripts/make_php_notes4.py
Key word cards, alt text and Remember points come from make_php_section4.py. "sent" and "error" on an example are for scripts/test_php_course.py only."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_php_notes1 import task   # noqa: E402
from make_php_section4 import ALT, L, PC, REM, T, long_lines   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course/{name}.svg", "alt": ALT[key]}


def wrong(bad, why, right):
    return {"wrong": bad, "why": why, "right": right}


TRY = "<p>Click <strong>Try it</strong> and press Run. "

concepts = [
 {"id": "comparing-values", "lesson": "comparing-values", "title": "Comparing values",
  "intro": "<p>A <strong>comparison</strong> is a question. The answer is a <strong>Boolean</strong>: <code>true</code> or <code>false</code>. Use <code>===</code> to ask if two values are the same, and <code>!==</code> to ask if they are different. For numbers, use <code>&gt;</code>, <code>&lt;</code>, <code>&gt;=</code> and <code>&lt;=</code>. <strong>var_dump</strong> shows you the answer.</p>",
  "terms": terms("Comparison", "Boolean", "===", "!==", ">=", "var_dump"),
  "steps": ["Say your question in words: is the player 12 or older?", "Choose the sign. Does the number itself count? Then use <code>&gt;=</code> or <code>&lt;=</code>.", "Write the comparison: <code>$age &gt;= 12</code>.", "Show the answer with <code>var_dump</code>.", "Change the value and run the page again. The answer must change at the right number."],
  "images": [im("php-comparison-signs", "signs"), im("php-same-and-type", "same")],
  "example": {"title": "is the bag full?", "intro": TRY + "Then change 5 to 4.</p>",
              "code": L("<?php", "$games = 5;", "$full = $games === 5;", "var_dump($full);", "var_dump($games < 5);"), "sent": "bool(true)\nbool(false)\n",
              "explain": ["Line 3 has two jobs. PHP compares first, with <code>===</code>. Then <code>=</code> stores the answer in <code>$full</code>.", "Line 5 is false, because 5 is not less than 5."]},
  "mistakes": [
    wrong("var_dump($age = 12);", "One = stores 12 in $age. It does not ask a question.", "var_dump($age === 12);"),
    wrong("$ok = $age => 12;", "The equals sign must come last.", "$ok = $age >= 12;"),
    wrong('$open = "false";', "With quote marks this is text, and PHP counts it as true.", "$open = false;")],
  "remember": REM[1],
  "practice": [
    task("Easy", "Old enough?", "Use <code>var_dump</code> to show if <code>$age</code> is 18 or more.", L("<?php", "$age = 18;"), L("<?php", "$age = 18;", "var_dump($age >= 18);"),
         "18 must count too, so use <code>&gt;=</code>. The page shows <code>bool(true)</code>."),
    task("Medium", "Is it a new game?", "Put the answer to this question into <code>$new</code>: is <code>$game</code> different from <code>\"Maze\"</code>? Then show <code>$new</code>.", L("<?php", '$game = "Frost";'), L("<?php", '$game = "Frost";', '$new = $game !== "Maze";', "var_dump($new);"),
         "<code>!==</code> asks if two values are different. Frost is not Maze, so the page shows <code>bool(true)</code>."),
    task("Challenge", "Is it even?", "An even number divides by 2 with nothing left. Use <code>%</code> and <code>===</code> to show if <code>$n</code> is even.", L("<?php", "$n = 14;"), L("<?php", "$n = 14;", "var_dump($n % 2 === 0);"),
         "PHP does the sum first: 14 % 2 is 0. Then it compares 0 with 0.", "Try 15 too. The page then shows <code>bool(false)</code>.")]},

 {"id": "if-and-else", "lesson": "if-and-else", "title": "if and else",
  "intro": "<p><strong>if</strong> runs a <strong>block</strong> of code only when its <strong>condition</strong> is true. <strong>else</strong> has a second block, for when the condition is false. PHP runs one of the two blocks, and never both.</p>",
  "terms": terms("if", "Condition", "Block", "else"),
  "steps": ["Write <code>if</code> and put the condition in round brackets.", "Open a curly brace. Write the code for true, with two spaces before each line.", "Close the curly brace and write <code>else</code>.", "Open a new curly brace, write the code for false, and close it.", "Test the page two times: once for true and once for false."],
  "images": [im("php-if-else-path", "path"), im("php-if-else-parts", "parts")],
  "example": {"title": "member price", "intro": TRY + "Then change <code>true</code> to <code>false</code>.</p>",
              "code": L("<?php", "$member = true;", "if ($member) {", "  $price = 15;", "} else {", "  $price = 20;", "}", "?>", "<p>You pay $<?= $price ?></p>"), "sent": "<p>You pay $15</p>",
              "explain": ["<code>$member</code> holds true, so it can be the condition on its own.", "Both blocks give <code>$price</code> a value, so the paragraph always has something to show."]},
  "mistakes": [
    wrong("if ($n > 5); {\n  echo \"Big\";\n}", "The semicolon ends the if. The block always runs.", "if ($n > 5) {\n  echo \"Big\";\n}"),
    wrong("if $n > 5 {\n  echo \"Big\";\n}", "The condition needs round brackets.", "if ($n > 5) {\n  echo \"Big\";\n}"),
    wrong("} else ($n <= 5) {", "else has no condition.", "} else {")],
  "remember": REM[2],
  "practice": [
    task("Easy", "New high score", "If <code>$score</code> is more than <code>$best</code>, send <code>New record!</code>", L("<?php", "$score = 90;", "$best = 75;"), L("<?php", "$score = 90;", "$best = 75;", "if ($score > $best) {", '  echo "New record!";', "}"),
         "You can compare two variables. You do not need <code>else</code> here."),
    task("Medium", "One game or more", "The page says <code>1 games</code>, which is not good English. If <code>$n</code> is 1, put <code>\"game\"</code> into <code>$word</code>. If not, put <code>\"games\"</code> into it. Then send <code>1 game</code>.", L("<?php", "$n = 1;", 'echo "$n games";'),
         L("<?php", "$n = 1;", "if ($n === 1) {", '  $word = "game";', "} else {", '  $word = "games";', "}", 'echo "$n $word";'),
         "The word changes, and the last line stays the same for every number."),
    task("Challenge", "Even or odd", "Send <code>7 is odd</code>. For an even number, the page must say <code>even</code>. Hint: use <code>% 2</code>.", L("<?php", "$n = 7;"),
         L("<?php", "$n = 7;", "if ($n % 2 === 0) {", '  echo "$n is even";', "} else {", '  echo "$n is odd";', "}"),
         "An even number leaves 0 when you divide it by 2.", "Test 8 and 0 too. Both are even.")]},

 {"id": "more-choices-with-elseif", "lesson": "more-choices-with-elseif", "title": "More choices with elseif",
  "intro": "<p><strong>elseif</strong> adds another question between <code>if</code> and <code>else</code>. PHP reads from top to bottom, runs the first block with a true condition, and skips the rest. The number where the answer changes is a <strong>boundary</strong>.</p>",
  "terms": terms("elseif", "Boundary"),
  "steps": ["Write down the groups, such as 100 or more, 50 to 99, and below 50.", "Start with the biggest number: <code>if ($t &gt;= 100)</code>.", "Add an <code>elseif</code> for each group in the middle.", "Let <code>else</code> catch everything that is left.", "Test each boundary: just below it, on it and just above it."],
  "images": [im("php-elseif-ladder", "ladder"), im("php-boundary-line", "boundary")],
  "example": {"title": "good morning", "intro": TRY + "Then test 11, 12, 17 and 18.</p>",
              "code": L("<?php", "$hour = 14;", "if ($hour < 12) {", '  echo "Good morning";', "} elseif ($hour < 18) {", '  echo "Good afternoon";', "} else {", '  echo "Good evening";', "}"), "sent": "Good afternoon",
              "explain": ["With <code>&lt;</code> it is the other way round: start with the smallest number.", "PHP gets to line 5 only when the hour is 12 or more. So line 5 means from 12 to 17."]},
  "mistakes": [
    wrong("if ($t >= 50) {\n  $off = 10;\n} elseif ($t >= 100) {\n  $off = 20;\n}", "120 is also 50 or more, so nobody gets 20.", "if ($t >= 100) {\n  $off = 20;\n} elseif ($t >= 50) {\n  $off = 10;\n}"),
    wrong("} elif ($t >= 50) {", "This is Python. PHP uses the whole word.", "} elseif ($t >= 50) {"),
    wrong("if ($t >= 100) {\n  $off = 20;\n}\nif ($t >= 50) {\n  $off = 10;\n}", "These are two separate questions. For 120, the second one changes 20 back to 10.", "if ($t >= 100) {\n  $off = 20;\n} elseif ($t >= 50) {\n  $off = 10;\n}")],
  "remember": REM[3],
  "practice": [
    task("Easy", "Traffic light", "Finish the code. For any other colour, send <code>Get ready</code>.", L("<?php", '$c = "yellow";', 'if ($c === "red") {', '  echo "Stop";', '} elseif ($c === "green") {', '  echo "Go";', "}"),
         L("<?php", '$c = "yellow";', 'if ($c === "red") {', '  echo "Stop";', '} elseif ($c === "green") {', '  echo "Go";', "} else {", '  echo "Get ready";', "}"),
         "<code>else</code> catches every colour that is not red or green."),
    task("Medium", "Test result", "80 or more is <code>Excellent</code>, 50 or more is <code>Pass</code>, and less is <code>Try again</code>. Send the right words for <code>$mark</code>.", L("<?php", "$mark = 80;"),
         L("<?php", "$mark = 80;", "if ($mark >= 80) {", '  echo "Excellent";', "} elseif ($mark >= 50) {", '  echo "Pass";', "} else {", '  echo "Try again";', "}"),
         "Start with 80, the biggest number.", "Test 79, 80, 49 and 50."),
    task("Challenge", "Who wins?", "Compare two scores. Send <code>Ana wins</code>, <code>Ben wins</code> or <code>A draw</code>. A draw means that the scores are the same.", L("<?php", "$ana = 12;", "$ben = 12;"),
         L("<?php", "$ana = 12;", "$ben = 12;", "if ($ana > $ben) {", '  echo "Ana wins";', "} elseif ($ben > $ana) {", '  echo "Ben wins";', "} else {", '  echo "A draw";', "}"),
         "If nobody has more points, the scores must be the same. So <code>else</code> is the draw.")]},

 {"id": "and-or-not", "lesson": "and-or-not", "title": "And, or, not",
  "intro": "<p>Join two comparisons with <code>&amp;&amp;</code> (and) or <code>||</code> (or). With <code>&amp;&amp;</code>, both sides must be true. With <code>||</code>, one true side is enough. The sign <code>!</code> (not) turns an answer around.</p>",
  "terms": terms("&&", "||", "!"),
  "steps": ["Say the rule in words. Do you say and, or do you say or?", "Write a full comparison for the first part.", "Add <code>&amp;&amp;</code> or <code>||</code>.", "Write a full comparison for the second part, with the variable again.", "Do you mix the two signs? Put brackets around the parts that go together."],
  "images": [im("php-and-or-tables", "andor"), im("php-full-comparison", "full")],
  "example": {"title": "can we deliver?", "intro": TRY + "Then change <code>$paid</code> to false.</p>",
              "code": L("<?php", "$paid = true;", "$stock = 3;", "if ($paid && $stock > 0) {", '  echo "On its way";', "}", "if (!$paid || $stock === 0) {", '  echo "Please wait";', "}"), "sent": "On its way",
              "explain": ["Line 4 needs both: the order is paid, and there is a game to send.", "Line 7 asks the opposite question: not paid, or no games left."]},
  "mistakes": [
    wrong("if ($a === 1 || 2) {", "2 on its own is not a question. The condition is always true.", "if ($a === 1 || $a === 2) {"),
    wrong("if ($a > 3 && < 9) {", "The second side has no value to compare.", "if ($a > 3 && $a < 9) {"),
    wrong("if (3 < $a < 9) {", "PHP cannot compare three values at once.", "if ($a > 3 && $a < 9) {")],
  "remember": REM[4],
  "practice": [
    task("Easy", "Teen club", "Send <code>Teen</code> if <code>$age</code> is from 13 to 19.", L("<?php", "$age = 19;"), L("<?php", "$age = 19;", "if ($age > 12 && $age < 20) {", '  echo "Teen";', "}"),
         "You can also write <code>$age &gt;= 13 &amp;&amp; $age &lt;= 19</code>. Both ways count 13 and 19."),
    task("Medium", "Free postage", "Postage is free for a VIP, or for a total of 50 or more. Send <code>Free</code> or <code>Pay 5</code>.", L("<?php", "$vip = false;", "$total = 60;"),
         L("<?php", "$vip = false;", "$total = 60;", "if ($vip || $total >= 50) {", '  echo "Free";', "} else {", '  echo "Pay 5";', "}"),
         "One true side is enough, so use <code>||</code>.", "Test all four cases: VIP or not, 60 or 40."),
    task("Challenge", "Safe to play", "The game starts when the player is ready, is <strong>not</strong> banned, and has 1 life or more. Send <code>Start</code> or <code>Stop</code>.", L("<?php", "$ready = true;", "$ban = false;", "$lives = 3;"),
         L("<?php", "$ready = true;", "$ban = false;", "$lives = 3;", "$ok = $ready && !$ban;", "if ($ok && $lives >= 1) {", '  echo "Start";', "} else {", '  echo "Stop";', "}"),
         "You can store the first part in a variable. That keeps the lines short.", "Change one value at a time and check that the page says <code>Stop</code>.")]},

 {"id": "choosing-with-match", "lesson": "choosing-with-match", "title": "Choosing with match",
  "intro": "<p><strong>match</strong> compares one value with a list of exact values. The arrow <code>=&gt;</code> points from each value to its result. The line that starts with <strong>default</strong> is for all other values. You keep the result in a variable.</p>",
  "terms": terms("match", "=>", "default"),
  "steps": ["Write the variable for the result, then <code>= match</code>.", "Put the value you want to look up in round brackets, and open a curly brace.", "Write one line for each value: the value, <code>=&gt;</code>, the result and a comma.", "Add a <code>default</code> line at the end.", "Close with <code>};</code>. Do not forget the semicolon."],
  "images": [im("php-match-parts", "match"), im("php-if-or-match", "choose")],
  "example": {"title": "say hello", "intro": TRY + "Then try <code>\"es\"</code> and <code>\"xx\"</code>.</p>",
              "code": L("<?php", '$lang = "fr";', "$hello = match ($lang) {", '  "fr" => "Bonjour",', '  "es" => "Hola",', '  default => "Hello",', "};", "?>", "<h1><?= $hello ?></h1>"), "sent": "<h1>Bonjour</h1>",
              "explain": ["<code>$lang</code> holds <code>\"fr\"</code>, so the first line fits.", "For every other language, the page says Hello."]},
  "mistakes": [
    wrong("$n = match ($a) {\n  1 => 5,\n  default => 0,\n}", "match gives back a value, so the statement needs a semicolon.", "$n = match ($a) {\n  1 => 5,\n  default => 0,\n};"),
    wrong("$n = match ($a) {\n  1 => 5;\n  default => 0;\n};", "The lines in the list end with a comma.", "$n = match ($a) {\n  1 => 5,\n  default => 0,\n};"),
    wrong("$n = match ($a) {\n  1 => 5,\n  else => 0,\n};", "else belongs to if. In a match, use default.", "$n = match ($a) {\n  1 => 5,\n  default => 0,\n};")],
  "remember": REM[5],
  "practice": [
    task("Easy", "One more line", "Add a line to the list: the size <code>\"M\"</code> costs 12.", L("<?php", '$size = "M";', "$cost = match ($size) {", '  "S" => 10,', "  default => 15,", "};", "echo $cost;"),
         L("<?php", '$size = "M";', "$cost = match ($size) {", '  "S" => 10,', '  "M" => 12,', "  default => 15,", "};", "echo $cost;"),
         "The page shows <code>12</code>. Before your change, it showed 15."),
    task("Medium", "Medals", "Place 1 is Gold, 2 is Silver, 3 is Bronze. Every other place gets <code>No medal</code>. Send the right words for <code>$place</code>.", L("<?php", "$place = 3;"),
         L("<?php", "$place = 3;", "$medal = match ($place) {", '  1 => "Gold",', '  2 => "Silver",', '  3 => "Bronze",', '  default => "No medal",', "};", "echo $medal;"),
         "<code>$place</code> holds a number, so the values in the list have no quote marks."),
    task("Challenge", "School or weekend", "Send <code>Weekend</code> for Sat and Sun, <code>Half day</code> for Wed, and <code>School</code> for every other day. Use one line for Sat and Sun.", L("<?php", '$day = "Sat";'),
         L("<?php", '$day = "Sat";', "echo match ($day) {", '  "Sat", "Sun" => "Weekend",', '  "Wed" => "Half day",', '  default => "School",', "};"),
         "Two values with the same result can share a line, with a comma between them.", "You can send the result with <code>echo</code>, without a variable.")]},
]

notes = {"title": "Section 4 notes: Decisions",
         "summary": "Step-by-step notes for Section 4: comparing values, if and else, elseif, and, or and not, and match, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        long_lines(c["id"], [c["example"]["code"]] + [t[k] for t in c["practice"] for k in ("starter", "solution")] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error")}} for c in concepts]}
    (PC / "notes-4.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-4.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
