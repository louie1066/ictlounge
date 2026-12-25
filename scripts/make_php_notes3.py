"""Builds content/php-course/notes-3.json (PHP Basic, Section 3 notes). Run: python3 scripts/make_php_notes3.py
Key word cards, alt text and Remember points come from make_php_section3.py. "sent" and "error" on an example are for scripts/test_php_course.py only."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_php_notes1 import task   # noqa: E402
from make_php_section3 import ALT, L, PC, REM, T, long_lines   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], **{k: v for k, v in T[n].items() if k != "word"}} for n in names]


def im(name, key):
    return {"src": f"php-course/{name}.svg", "alt": ALT[key]}


def wrong(bad, why, right):
    return {"wrong": bad, "why": why, "right": right}


TRY = "<p>Click <strong>Try it</strong> and press Run. "

concepts = [
 {"id": "sums-and-brackets", "lesson": "sums-and-brackets", "title": "Sums and brackets",
  "intro": "<p>An <strong>operator</strong> is the sign in a sum. Use <code>+</code> and <code>-</code> as in maths. Use <code>*</code> to <strong>multiply</strong> and <code>/</code> to <strong>divide</strong>. PHP multiplies and divides first. <strong>Brackets</strong> change that: PHP starts with the part inside them.</p>",
  "terms": terms("Operator", "Multiply", "Divide", "Brackets"),
  "steps": ["Put the numbers you need into variables.", "Write the sum with <code>+ - * /</code>, and no quote marks.", "Ask yourself: which part must come first? Put brackets around it.", "Keep the answer in a variable, such as <code>$total</code>.", "Send it with <code>echo</code>, and check it by hand once."],
  "images": [im("php-operators", "operators"), im("php-order-of-sums", "order")],
  "example": {"title": "two games and a case", "intro": TRY + "Why are the two answers different?</p>",
              "code": L("<?php", "$game = 20;", "$case = 5;", "echo $game + $case * 2;", 'echo " ";', "echo ($game + $case) * 2;"), "sent": "30 50",
              "explain": ["Line 4 is one game and two cases: <code>5 * 2</code> comes first, and then PHP adds 20.", "Line 6 is two games and two cases: <code>20 + 5</code> comes first, and then PHP multiplies by 2."]},
  "mistakes": [
    wrong("$total = $price x 3;", "The letter x is not a sign for sums.", "$total = $price * 3;"),
    wrong('echo "5 + 3";', "In quote marks, the sum is only text. The page shows 5 + 3.", "echo 5 + 3;"),
    wrong("$half = $a + $b / 2;", "PHP divides only $b by 2.", "$half = ($a + $b) / 2;")],
  "remember": REM[1],
  "practice": [
    task("Easy", "Four games", "One game costs 12. Send the cost of 4 games. Use <code>$price</code> in the sum.", L("<?php", "$price = 12;"), L("<?php", "$price = 12;", "echo $price * 4;"),
         "The star multiplies. The page shows <code>48</code>."),
    task("Medium", "Share the cost", "Three friends buy a console for 270 and a game for 30. Send the amount that each one pays.", L("<?php", "$box = 270;", "$game = 30;"), L("<?php", "$box = 270;", "$game = 30;", "echo ($box + $game) / 3;"),
         "Add first, in brackets. Then divide by 3. The page shows <code>100</code>."),
    task("Challenge", "Average score", "Fix the sum, so it gives the average of the three scores: <code>8</code>.", L("<?php", "$a = 7;", "$b = 9;", "$c = 8;", "echo $a + $b + $c / 3;"), L("<?php", "$a = 7;", "$b = 9;", "$c = 8;", "echo ($a + $b + $c) / 3;"),
         "Without brackets, PHP divides only <code>$c</code> by 3.", "7 + 9 + 8 is 24, and 24 / 3 is 8.")]},

 {"id": "whole-boxes-and-leftovers", "lesson": "whole-boxes-and-leftovers", "title": "Whole boxes and leftovers",
  "intro": "<p>Some things cannot be cut into parts, such as boxes. <strong>intdiv</strong> divides and gives only the whole number. The sign <code>%</code>, called <strong>modulo</strong>, gives the <strong>remainder</strong>: what is left over.</p>",
  "terms": terms("intdiv", "Modulo", "Remainder"),
  "steps": ["Find the two numbers: how many things there are, and how many go in one box.", "For the full boxes, write <code>intdiv($games, 5)</code>.", "For the games left over, write <code>$games % 5</code>.", "Check: boxes times 5, plus what is left, must give the number you started with."],
  "images": [im("php-divide-three-ways", "three"), im("php-boxes-left", "boxes")],
  "example": {"title": "minutes to hours", "intro": TRY + "Then try 60 minutes and 45 minutes.</p>",
              "code": L("<?php", "$mins = 135;", "$h = intdiv($mins, 60);", "$m = $mins % 60;", 'echo "$h h $m min";'), "sent": "2 h 15 min",
              "explain": ["60 goes into 135 two times, so there are 2 full hours.", "2 hours are 120 minutes. From 120 to 135 there are 15 minutes left."]},
  "mistakes": [
    wrong("$boxes = $games / 5;", "This gives 3.4 boxes. You need only the whole number.", "$boxes = intdiv($games, 5);"),
    wrong("$boxes = $games % 5;", "% gives what is left, not the number of boxes.", "$boxes = intdiv($games, 5);"),
    wrong("echo 7.5 % 2;", "% needs whole numbers. PHP drops the .5 and shows a message.", "echo 7 % 2;")],
  "remember": REM[2],
  "practice": [
    task("Easy", "Full shelves", "One shelf holds 9 games. Send the number of full shelves for 40 games.", L("<?php", "$games = 40;"), L("<?php", "$games = 40;", "echo intdiv($games, 9);"),
         "4 shelves hold 36 games. The page shows <code>4</code>."),
    task("Medium", "Weeks and days", "Change 25 days to weeks and days. The page must show <code>3 weeks, 4 days</code>.", L("<?php", "$days = 25;"), L("<?php", "$days = 25;", "$w = intdiv($days, 7);", "$d = $days % 7;", 'echo "$w weeks, $d days";'),
         "A week has 7 days, so divide by 7.", "3 weeks are 21 days, and 4 days are left."),
    task("Challenge", "The last digit", "Send the last digit of <code>$code</code> with one sum: <code>7</code>. Hint: what is left when you divide by 10?", L("<?php", "$code = 4827;"), L("<?php", "$code = 4827;", "echo $code % 10;"),
         "10 goes into 4827 many times, and 7 is left over.", "This works for every whole number that is 0 or more.")]},

 {"id": "adding-to-a-total", "lesson": "adding-to-a-total", "title": "Adding to a total",
  "intro": "<p>A <strong>running total</strong> changes as you add to it. <code>+=</code> adds to the value in a variable, and <code>-=</code> takes away from it. <code>++</code> adds 1, and <code>--</code> takes away 1.</p>",
  "terms": terms("Running total", "+=", "-=", "++", "--"),
  "steps": ["Start the total at 0: <code>$total = 0;</code>", "Add each price: <code>$total += $price;</code>", "To count the games, write <code>$count++;</code> after each one.", "Take off a discount with <code>-=</code>.", "Send the total at the end."],
  "images": [im("php-running-total", "total"), im("php-short-sums", "short")],
  "example": {"title": "a day in the shop", "intro": TRY + "Follow the value of <code>$stock</code> line by line.</p>",
              "code": L("<?php", "$stock = 10;", "$stock--;", "$stock -= 3;", "$stock += 20;", "echo $stock;"), "sent": "26",
              "explain": ["Line 3 sells one game: 9 are left.", "Line 4 sells three games: 6 are left.", "Line 5 adds a new box of 20 games: 26."]},
  "mistakes": [
    wrong("$total =+ 5;", "This puts 5 into $total, and the old total is lost. There is no error message.", "$total += 5;"),
    wrong("$total + 5;", "PHP works out the answer, but nobody keeps it.", "$total += 5;"),
    wrong("$total += 5;\n$total = 0;", "The total goes back to 0 at the end. Start at 0 before you add.", "$total = 0;\n$total += 5;")],
  "remember": REM[3],
  "practice": [
    task("Easy", "One more visitor", "Add one line that adds 1 to <code>$visits</code>. The page must show <code>100</code>.", L("<?php", "$visits = 99;", "echo $visits;"), L("<?php", "$visits = 99;", "$visits++;", "echo $visits;"),
         "The new line goes above the <code>echo</code> line."),
    task("Medium", "Use the gift card", "Start <code>$total</code> at 0. Add 35 and add 18. Then take away a gift card of 10. Send the total.", L("<?php"), L("<?php", "$total = 0;", "$total += 35;", "$total += 18;", "$total -= 10;", "echo $total;"),
         "The total goes from 0 to 35, to 53, and then to 43."),
    task("Challenge", "Points and lives", "A player starts with 0 points and 3 lives. The player finds a coin (10 points), loses a life, then finds a star (50 points). Send <code>60 points, 2 lives</code>.", L("<?php", "$points = 0;", "$lives = 3;"),
         L("<?php", "$points = 0;", "$lives = 3;", "$points += 10;", "$lives--;", "$points += 50;", 'echo "$points points, ";', 'echo "$lives lives";'),
         "Each event is one line, in the order of the story.")]},

 {"id": "showing-prices", "lesson": "showing-prices", "title": "Showing prices",
  "intro": "<p><strong>number_format</strong> writes a number neatly for people to read. Tell it how many <strong>decimal places</strong> you want. A price needs 2. It also puts commas in big numbers.</p>",
  "terms": terms("number_format", "Decimal places"),
  "steps": ["Do all the sums first.", "Write <code>number_format</code> and open the bracket.", "Type the number, a comma and <code>2</code>. Close the bracket.", "Keep the result in a new variable, such as <code>$show</code>.", "Send the currency sign, then <code>$show</code>."],
  "images": [im("php-number-format", "format"), im("php-format-last", "last")],
  "example": {"title": "a price in the HTML", "intro": TRY + "Then change the price to 1500.</p>",
              "code": L("<?php", "$price = 19.5;", "$show = number_format(", "  $price, 2", ");", "?>", "<p>Only $<?= $show ?></p>"), "sent": "<p>Only $19.50</p>",
              "explain": ["Lines 3 to 5 are one statement. You can also write it on one line.", "The dollar sign on line 7 is in the HTML, so it is sent as it is.", "<code>$price</code> still holds the number 19.5, so you can use it in another sum."]},
  "mistakes": [
    wrong("number_format($p, 2);\necho $p;", "number_format gives back a new value, but nobody keeps it.", "echo number_format($p, 2);"),
    wrong("$p = number_format(1250, 2);\necho $p + 5;", "$p now holds text with a comma. PHP reads only the 1.", "$p = 1250 + 5;\necho number_format($p, 2);"),
    wrong('echo "number_format($p, 2)";', "PHP does not run a function inside quote marks.", "echo number_format($p, 2);")],
  "remember": REM[4],
  "practice": [
    task("Easy", "Add the zero", "The page shows <code>7.5</code>. Make it show <code>7.50</code>.", L("<?php", "$cost = 7.5;", "echo $cost;"), L("<?php", "$cost = 7.5;", "echo number_format($cost, 2);"),
         "The 2 is the number of decimal places."),
    task("Medium", "Ten tickets", "One ticket costs 125.5. Send the cost of 10 tickets, with a dollar sign: <code>$1,255.00</code>.", L("<?php", "$price = 125.5;"), L("<?php", "$price = 125.5;", "$cost = $price * 10;", 'echo "$";', "echo number_format($cost, 2);"),
         "The sum comes first, and <code>number_format</code> comes last.", "You can also join the dollar sign with a dot."),
    task("Challenge", "Before and now", "A game was 40. Take off 25%, which is the price times 0.25. Send <code>Was 40.00, now 30.00</code>.", L("<?php", "$was = 40;"),
         L("<?php", "$was = 40;", "$now = $was - $was * 0.25;", '$a = number_format($was, 2);', '$b = number_format($now, 2);', 'echo "Was $a, now $b";'),
         "PHP multiplies first: 40 * 0.25 is 10. Then 40 - 10 is 30.", "Both prices are formatted at the end, in new variables.")]},

 {"id": "rounding-and-random-numbers", "lesson": "rounding-and-random-numbers", "title": "Rounding and random numbers",
  "intro": "<p><strong>round</strong> gives the nearest whole number. With a second number, it rounds to decimal places. <strong>random_int</strong> picks a whole number from a <strong>range</strong>, and it can pick both ends of the range too.</p>",
  "terms": terms("round", "round to places", "random_int", "Range"),
  "steps": ["To round to a whole number, write <code>round($n)</code>.", "To keep one decimal place, write <code>round($n, 1)</code>.", "For a random number, choose the smallest and the largest number.", "Write <code>random_int(1, 6)</code>, with the smallest number first.", "Keep it in a variable if you need it more than once."],
  "images": [im("php-round-line", "round"), im("php-random-range", "random")],
  "example": {"title": "two dice", "intro": TRY + "Run it a few times. Is the total always right?</p>",
              "code": L("<?php", "$a = random_int(1, 6);", "$b = random_int(1, 6);", "$sum = $a + $b;", 'echo "$a and $b: $sum";'),
              "explain": ["Each line with <code>random_int</code> rolls one dice.", "The numbers stay in <code>$a</code> and <code>$b</code>, so the total fits the dice you see.", "The total is always from 2 to 12."]},
  "mistakes": [
    wrong("random_int(6, 1)", "The smallest number must come first. PHP stops with a fatal error.", "random_int(1, 6)"),
    wrong("echo round(12.50, 2);", "round gives a number, so the page shows 12.5.", "echo number_format(12.50, 2);"),
    wrong("round($stars);\necho $stars;", "round gives back a new value, but nobody keeps it.", "$stars = round($stars);\necho $stars;")],
  "remember": REM[5],
  "practice": [
    task("Easy", "Whole stars", "Send <code>$stars</code> as a whole number.", L("<?php", "$stars = 3.7;", "echo $stars;"), L("<?php", "$stars = 3.7;", "echo round($stars);"),
         "3.7 is nearer to 4 than to 3."),
    task("Medium", "Average with one decimal", "Three scores add up to 25. Send the average with one decimal place: <code>8.3</code>.", L("<?php", "$sum = 25;", "echo $sum / 3;"), L("<?php", "$sum = 25;", "echo round($sum / 3, 1);"),
         "You can put a sum in the brackets. PHP works it out first, and then rounds the answer."),
    task("Challenge", "Mystery discount", "Pick a random whole number from 5 to 20 and keep it in <code>$off</code>. Take it away from the price of 50. Send a text such as <code>You save 12 and pay 38</code>.", L("<?php", "$price = 50;"),
         L("<?php", "$price = 50;", "$off = random_int(5, 20);", "$pay = $price - $off;", 'echo "You save $off ";', 'echo "and pay $pay";'),
         "Keep the random number in a variable. If you call <code>random_int</code> two times, you can get two different numbers.")]},
]

notes = {"title": "Section 3 notes: Numbers",
         "summary": "Step-by-step notes for Section 3: sums and brackets, intdiv and %, running totals, prices with number_format, rounding and random numbers, with diagrams, examples, common mistakes and practice tasks.",
         "concepts": concepts}

if __name__ == "__main__":
    for c in concepts:
        long_lines(c["id"], [c["example"]["code"]] + [t[k] for t in c["practice"] for k in ("starter", "solution")] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {**notes, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error")}} for c in concepts]}
    (PC / "notes-3.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-3.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")
