"""Builds content/php-course/section-3.json (PHP Basic, Section 3 Numbers). Run: python3 scripts/make_php_section3.py
Helpers, rules for the text and the meaning of each key: see scripts/make_php_section1.py. holds, other and code_has are in make_php_section2.py.
Test every task, example and prediction in real PHP: python3 scripts/test_php_course.py 3 (after python3 generate.py)."""
import make_php_section1 as s1
from make_php_section1 import L, PC, RUNS, fill, from_php, img, long_lines, predict, quiz, set_letters, shows, task, true_false, ul, uses   # noqa: F401
from make_php_section2 import code_has, holds, other

# Key word cards, as approved by Mark (25 Dec 2026)
T = {
    "Operator": {"word": "Operator", "say": "A sign that tells PHP which sum to do.", "eg": "+ - * /"},
    "Multiply": {"word": "Multiply", "say": "Use a star, not the letter x.", "eg": "$price * 3", "mark": "*"},
    "Divide": {"word": "Divide", "say": "Use a forward slash.", "eg": "$price / 2", "mark": "/"},
    "Brackets": {"word": "Brackets", "say": "PHP works out this part first.", "eg": "(10 + 5) * 2", "mark": "(10 + 5)"},
    "intdiv": {"word": "intdiv", "say": "Divides and gives only the whole number.", "eg": "intdiv(17, 5) gives 3", "mark": "intdiv"},
    "Modulo": {"word": "Modulo", "say": "Gives what is left over after dividing.", "eg": "17 % 5 gives 2", "mark": "%"},
    "Remainder": {"word": "Remainder", "say": "The amount left over.", "eg": "17 games in boxes of 5 leaves 2", "mark": "leaves 2"},
    "Running total": {"word": "Running total", "say": "A total that changes as you add to it.", "eg": "$total += 5;", "mark": "$total"},
    "+=": {"word": "+=", "say": "Adds to the value already in the variable.", "eg": "$total += $price;", "mark": "+="},
    "-=": {"word": "-=", "say": "Takes away from the value in the variable.", "eg": "$stock -= 2;", "mark": "-="},
    "++": {"word": "++", "say": "Adds 1.", "eg": "$visits++;", "mark": "++"},
    "--": {"word": "--", "say": "Takes away 1.", "eg": "$stock--;", "mark": "--"},
    "number_format": {"word": "number_format", "say": "Writes a number neatly for people to read.", "eg": "number_format(24.9, 2) gives 24.90", "mark": "number_format"},
    "Decimal places": {"word": "Decimal places", "say": "How many digits come after the point.", "eg": "24.90 has 2", "mark": "90"},
    "round": {"word": "round", "say": "Gives the nearest whole number.", "eg": "round(4.4) gives 4", "mark": "round"},
    "round to places": {"word": "round to places", "say": "A second number sets the decimal places.", "eg": "round(3.14159, 2) gives 3.14", "mark": ", 2"},
    "random_int": {"word": "random_int", "say": "Picks a random whole number.", "eg": "random_int(1, 6)", "mark": "random_int"},
    "Range": {"word": "Range", "say": "The smallest and largest numbers it can pick.", "eg": "1 to 6"},
}

REM = {
    1: ["PHP multiplies and divides before it adds and subtracts.",
        "Put brackets around the part you want first.",
        "Do not put quote marks around a sum: <code>\"5 + 3\"</code> is only text.",
        "You cannot divide by zero."],
    2: ["<code>/</code> gives the exact answer: <code>17 / 5</code> is 3.4.",
        "<code>intdiv</code> gives the full boxes. <code>%</code> gives what is left.",
        "If <code>$n % 2</code> is 0, the number is even.",
        "Use whole numbers with <code>intdiv</code> and <code>%</code>."],
    3: ["Start a total at 0 before you add to it.",
        "<code>$total += 5;</code> does the same job as <code>$total = $total + 5;</code>",
        "Write <code>+=</code>, not <code>=+</code>. <code>=+</code> replaces the old value."],
    4: ["The 2 in <code>number_format($price, 2)</code> means two decimal places.",
        "It adds commas to big numbers: 1250 becomes 1,250.00.",
        "Do your sums first. Use <code>number_format</code> last, when you show the price.",
        "Put the currency sign outside: <code>\"$\" . number_format($price, 2)</code>"],
    5: ["Halves round up: <code>round(4.5)</code> gives 5.",
        "<code>round</code> does not add a zero at the end. Use <code>number_format</code> for prices.",
        "<code>random_int</code> can pick both end numbers.",
        "Put the smallest number first."],
    6: ["Work out the numbers at the top. Show them in the HTML below.",
        "Format the price last."],
}

ALT = {
    "operators": "The four signs for sums in PHP. Plus adds: 10 + 5 is 15. A minus sign takes away: 10 - 5 is 5. A star multiplies: 10 * 5 is 50. A forward slash divides: 10 / 5 is 2.",
    "order": "The same numbers in two sums. Without brackets, in 10 + 5 * 2, PHP first works out 5 * 2, which is 10. Then 10 + 10 gives 20. With brackets, in (10 + 5) * 2, PHP first works out 10 + 5, which is 15. Then 15 * 2 gives 30.",
    "three": "Three ways to divide 17 by 5. 17 / 5 gives the exact answer, 3.4. intdiv(17, 5) gives the full boxes, 3. 17 % 5 gives what is left over, 2.",
    "boxes": "17 games are packed in boxes of 5. Three boxes are full, with 5 games in each. 2 games are left over. intdiv(17, 5) is 3 and 17 % 5 is 2.",
    "total": "A running total in three steps. $total = 0 starts at 0. $total += 20 adds 20, so $total holds 20. $total += 15 adds 15, so $total holds 35.",
    "short": "Four short ways to change a variable that holds 5. $n += 2 gives 7. $n -= 2 gives 3. $n++ adds 1 and gives 6. $n-- takes away 1 and gives 4.",
    "format": "The parts of number_format(1250, 2). 1250 is the number, and 2 is the number of decimal places. The result is 1,250.00, with a comma after the 1 and two digits after the point.",
    "last": "Three steps in order. First, do the sums: 24.9 times 3 is 74.7. Next, format the result: number_format gives 74.70. Last, show it on the page with a dollar sign: $74.70.",
    "round": "A number line from 4 to 5. 4.4 is nearer to 4, so it rounds to 4. 4.5 is in the middle, and halves round up, so it rounds to 5. 4.8 is nearer to 5, so it rounds to 5.",
    "random": "random_int(1, 6) can pick 1, 2, 3, 4, 5 or 6. The smallest number is written first and the largest number second. Both end numbers can be picked. In this run, it picked 4.",
}

lessons = []


def learn(title, html, terms=(), **more):
    return s1.learn(title, html, (), **more) | {"terms": [T[t] for t in terms]}


def again(label, fail, values, *checks):
    """Runs the page again with other start values, so typed answers fail."""
    return {"type": "with", "set": values, "checks": list(checks), "label": label, "fail": fail}


# ---------- Lesson 1 ----------
lessons.append({"id": "sums-and-brackets", "title": "Sums and Brackets",
 "summary": "Add, subtract, multiply and divide in PHP, and use brackets to choose what comes first.",
 "steps": [
  learn("PHP does the sums",
        "<p>A shop needs sums: a total, a discount, half the price. You write the sum, and PHP works it out.</p>"
        "<p>Each sum needs an <strong>operator</strong>. You know <code>+</code> and <code>-</code> from maths.</p><!--term-->"
        "<p>To <strong>multiply</strong>, use a star: <code>*</code>.</p><!--term-->"
        "<p>To <strong>divide</strong>, use a forward slash: <code>/</code>.</p><!--term-->",
        ["Operator", "Multiply", "Divide"], image=img("php-operators", ALT["operators"]),
        code=L("<?php", "$price = 10;", 'echo $price + 5 . " ";', 'echo $price * 3 . " ";', "echo $price / 4;"), sent="15 30 2.5",
        after=ul("Try it and press Run. The page shows three answers.", "PHP does the sum first. Then the dot joins a space to the answer.", "Change <code>$price</code> to 20 and run it again. All three answers change."),
        cheat=[{"code": "$price * 3", "say": "Multiplies $price by 3."}, {"code": "$price / 2", "say": "Divides $price by 2."}]),
  quiz("One game costs $price. Which one gives the cost of 4 games?",
       ["$price * 4", "$price x 4", "$price / 4", "$price . 4"],
       "The star multiplies. PHP does not know the letter x as a sign, and the dot joins text."),
  learn("Which part comes first?",
        "<p>PHP does not always go from left to right. It multiplies and divides first. Then it adds and subtracts.</p>"
        "<p>Do you want another part first? Put that part in <strong>brackets</strong>.</p><!--term-->"
        "<p>One sum has no answer: you cannot divide by zero. PHP stops with a fatal error.</p>",
        ["Brackets"], image=img("php-order-of-sums", ALT["order"]),
        code=L("<?php", "echo 10 + 5 * 2;", 'echo " ";', "echo (10 + 5) * 2;"), sent="20 30",
        after=ul("Try it and press Run. The page shows <code>20 30</code>.", "Line 2: PHP works out <code>5 * 2</code> first, and then adds 10.", "Line 4: PHP works out <code>10 + 5</code> first, and then multiplies by 2."),
        cheat=[{"code": "(10 + 5) * 2", "say": "Brackets: PHP works out this part first."}],
        remember=REM[1]),
  predict("what the page shows", L("<?php", "echo 20 - 2 * 5;"),
          ["10", "90", "50", "20 - 2 * 5"],
          "PHP multiplies first: 2 * 5 is 10. Then 20 - 10 is 10.", sent="10"),
  predict("what the page shows", L("<?php", 'echo "5 + 3";'),
          ["5 + 3", "8", "53", "An error message"],
          "The sum is in quote marks, so PHP sees only text. It does not work it out.", sent="5 + 3"),
  quiz("A game costs $price and a case costs $box. You buy both, two times. Which sum is right?",
       ["($price + $box) * 2", "$price + $box * 2", "$price * 2 + $box", "($price * $box) + 2"],
       "Add the two prices first, in brackets. Then multiply by 2. Without brackets, PHP multiplies only $box."),
  fill("Add 4 to $a first. Then multiply by 2. The page must show 20.",
       L("<?php", "$a = 6;", "$sum = [[(]]$a + 4[[)]] [[*]] 2;", "echo $sum;"), ["x", "/"],
       "The brackets make PHP add first: 6 + 4 is 10. Then 10 * 2 is 20."),
  task("Spot the bug: the wrong sign",
       "<p>This page should show the cost of 3 games. Press <strong>Run</strong> and read the yellow box. Change one sign.</p>",
       L("<?php", "$price = 15;", "$total = $price x 3;", "echo $total;"), L("<?php", "$price = 15;", "$total = $price * 3;", "echo $total;"),
       "Which sign multiplies in PHP? It is not the letter x.",
       RUNS, holds("$total", 45), shows("45"),
       again("It works for another price too", "Use <code>$price</code> in the sum. Do not type the answer.", {"$price": 20}, shows("60"))),
  task("Your turn: half price",
       "<p>Today, everything is half price. A customer buys two games.</p>"
       + ul("Make <code>$total</code>. Add <code>$lava</code> and <code>$star</code>, then divide by 2.", "Do it in <strong>one sum</strong>. Which part must come first?", "Send <code>$total</code>. The page must show <code>17</code>."),
       L("<?php", "$lava = 20;", "$star = 14;"), L("<?php", "$lava = 20;", "$star = 14;", "$total = ($lava + $star) / 2;", "echo $total;"),
       "Put $lava + $star in brackets. Then write / 2 after the brackets.",
       holds("$total", 17, "$total holds half of both prices", "At the end, <code>$total</code> must hold 17. Did you put <code>$lava + $star</code> in brackets?"),
       shows("17"),
       again("It works for other prices too", "Use <code>$lava</code> and <code>$star</code> in the sum. Do not type the prices or the answer.", {"$lava": 30, "$star": 21}, shows("25.5")), RUNS),
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "whole-boxes-and-leftovers", "title": "Whole Boxes and Leftovers",
 "summary": "Divide into whole numbers with intdiv, and find what is left over with %.",
 "steps": [
  learn("How many full boxes?",
        "<p>The shop has 17 games. One box holds 5 games. How many boxes are full?</p>"
        "<p><code>17 / 5</code> gives <code>3.4</code>. But you cannot fill 3.4 boxes!</p>"
        "<p>The function <strong>intdiv</strong> divides and gives only the whole number. Its name is short for integer division. An integer is a whole number.</p><!--term-->",
        ["intdiv"], image=img("php-divide-three-ways", ALT["three"]),
        code=L("<?php", "$games = 17;", 'echo $games / 5 . " ";', "echo intdiv($games, 5);"), sent="3.4 3",
        after=ul("Try it and press Run. The page shows <code>3.4 3</code>.", "<code>intdiv</code> needs two numbers: what you divide, then what you divide by.", "Change 17 to 19 and run it again. <code>19 / 5</code> is 3.8, but there are still only 3 full boxes."),
        cheat=[{"code": "intdiv($games, 5)", "say": "Divides $games by 5 and gives only the whole number."}]),
  quiz("What does intdiv(20, 6) give?",
       ["3", "3.33", "4", "2"],
       "6 goes into 20 three times: 3 * 6 is 18. intdiv drops the rest. It does not round up."),
  learn("How many are left?",
        "<p>Three boxes of 5 hold 15 games. So 2 of the 17 games are left over.</p>"
        "<p>The sign <code>%</code> finds this number. It is called <strong>modulo</strong>. It has nothing to do with percent.</p><!--term-->"
        "<p>The number left over is the <strong>remainder</strong>.</p><!--term-->",
        ["Modulo", "Remainder"], image=img("php-boxes-left", ALT["boxes"]),
        code=L("<?php", "$games = 17;", "$boxes = intdiv($games, 5);", "$left = $games % 5;", 'echo "$boxes boxes, ";', 'echo "$left left";'), sent="3 boxes, 2 left",
        after=ul("Try it and press Run.", "Change 17 to 23 and run it again. How many boxes are full, and how many games are left?"),
        cheat=[{"code": "$games % 5", "say": "Gives what is left over after dividing $games by 5."}]),
  predict("what the page shows", L("<?php", "echo 14 % 4;"),
          ["2", "3", "3.5", "0.14"],
          "4 goes into 14 three times: 3 * 4 is 12. From 12 to 14 there are 2 left.", sent="2"),
  learn("When nothing is left",
        "<p>Sometimes all the games fit. Then <code>%</code> gives 0. For example, <code>20 % 5</code> is 0.</p>"
        "<p>This helps you find even numbers. An even number divides by 2 with nothing left, so <code>$n % 2</code> is 0. For an odd number, it is 1.</p>"
        "<p>What if there are not enough games for one box? With 3 games and boxes of 5, there are 0 full boxes, and all 3 games are left.</p>",
        code=L("<?php", 'echo 20 % 5 . " ";', 'echo 8 % 2 . " ";', 'echo 7 % 2 . " ";', "echo 3 % 5;"), sent="0 0 1 3",
        after=ul("Try it and press Run. The page shows <code>0 0 1 3</code>.", "Line 3: 8 is even. Line 4: 7 is odd.", "Line 5: 5 does not go into 3, so all 3 are left."),
        cheat=[{"code": "$n % 2", "say": "Gives 0 for an even number and 1 for an odd number."}],
        remember=REM[2]),
  quiz("For which number does $n % 2 give 0?",
       ["36", "15", "21", "7"],
       "36 is even, so it divides by 2 with nothing left. The other three are odd, so they leave 1."),
  true_false("If 24 games go into boxes of 6, then 24 % 6 is 0.", True,
             "4 boxes of 6 hold all 24 games. Nothing is left over."),
  fill("A game lasts 90 minutes. Find the full hours and the minutes left.",
       L("<?php", "$mins = 90;", "$h = [[intdiv]]($mins, 60);", "$m = $mins [[%]] 60;", 'echo "$h h $m min";'), ["round", "/"],
       "intdiv gives 1 full hour. % gives the 30 minutes that are left."),
  task("Spot the bug: part of a box",
       "<p>The shop packs 20 games in boxes of 6. The page should show the number of <strong>full</strong> boxes: <code>3</code>. Press <strong>Run</strong> to see what it shows. Then fix line 3.</p>",
       L("<?php", "$games = 20;", "$boxes = $games / 6;", "echo $boxes;"), L("<?php", "$games = 20;", "$boxes = intdiv($games, 6);", "echo $boxes;"),
       "Which function divides and gives only the whole number? Put $games and 6 in its brackets, with a comma between them.",
       holds("$boxes", 3), uses("intdiv", 1, "Uses intdiv", "Use <code>intdiv($games, 6)</code> to get only the whole number."),
       again("It works for another number of games", "Use <code>$games</code> in the brackets. Do not type the answer.", {"$games": 35}, holds("$boxes", 5)), RUNS),
  task("Your turn: pack the cards",
       "<p>The shop has 50 cards. One pack holds 8 cards.</p>"
       + ul("<code>$packs</code> holds the number of full packs.", "<code>$left</code> holds the number of cards left over.", "Send both, so the page shows <code>6 packs, 2 left</code>."),
       L("<?php", "$cards = 50;"), L("<?php", "$cards = 50;", "$packs = intdiv($cards, 8);", "$left = $cards % 8;", 'echo "$packs packs, ";', 'echo "$left left";'),
       "Use intdiv($cards, 8) for the packs and $cards % 8 for the cards that are left.",
       holds("$packs", 6), holds("$left", 2), shows("6 packs, 2 left"),
       again("It works for another number of cards", "Use <code>$cards</code> in both sums, and send <code>$packs</code> and <code>$left</code>. Do not type the answers.", {"$cards": 77}, shows("9 packs, 5 left")), RUNS),
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "adding-to-a-total", "title": "Adding to a Total",
 "summary": "Keep a running total with +=, and count up and down with ++ and --.",
 "steps": [
  learn("A total that grows",
        "<p>A customer puts one game after another in the basket. After each game, the total goes up. This is a <strong>running total</strong>.</p><!--term-->"
        "<p>The sign <code>+=</code> adds a number to the value that is already in the variable.</p><!--term-->"
        "<p>Start the total at 0, so there is a value to add to.</p>",
        ["Running total", "+="], image=img("php-running-total", ALT["total"]),
        code=L("<?php", "$total = 0;", "$total += 20;", "$total += 15;", "echo $total;"), sent="35",
        after=ul("Try it and press Run. The page shows <code>35</code>.", "<code>$total += 20;</code> is a short way to write <code>$total = $total + 20;</code>", "Add one more line, <code>$total += 5;</code>, above the <code>echo</code> line. Run it again."),
        cheat=[{"code": "$total += 5;", "say": "Adds 5 to the value in $total."}]),
  predict("what the page shows", L("<?php", "$total = 10;", "$total += 5;", "$total += 5;", "echo $total;"),
          ["20", "15", "5", "1055"],
          "The total starts at 10. It grows to 15, and then to 20.", sent="20"),
  learn("Take away, and count",
        "<p><code>-=</code> takes a number away from the value in the variable. Use it for stock or a discount.</p><!--term-->"
        "<p>Adding 1 is so common that it has its own sign: <code>++</code>. Use it to count things.</p><!--term-->"
        "<p><code>--</code> takes away 1.</p><!--term-->",
        ["-=", "++", "--"], image=img("php-short-sums", ALT["short"]),
        code=L("<?php", "$stock = 10;", "$stock -= 4;", "$stock++;", "$stock--;", "$stock--;", "echo $stock;"), sent="5",
        after=ul("Try it and press Run. The page shows <code>5</code>.", "Follow the value line by line: 10, 6, 7, 6, 5.", "Be careful with <code>=+</code>. It gives no error, but it puts a new value in. The old total is lost."),
        cheat=[{"code": "$stock -= 2;", "say": "Takes 2 away from the value in $stock."}, {"code": "$visits++;", "say": "Adds 1 to $visits."}, {"code": "$stock--;", "say": "Takes 1 away from $stock."}],
        remember=REM[3]),
  quiz("The shop sells one game. Which line takes 1 away from $stock?",
       ["$stock--;", "$stock - 1;", "$stock++;", "--1 $stock;"],
       "$stock--; changes the variable. $stock - 1; works out an answer, but nobody keeps it."),
  predict("what the page shows", L("<?php", "$total = 8;", "$total =+ 3;", "echo $total;"),
          ["3", "11", "8", "5"],
          "Look at the sign: it is =+, not +=. It puts the number 3 into $total, and the 8 is gone.", sent="3"),
  true_false("$count++; does the same job as $count = $count + 1;", True,
             "Both add 1 to the value in $count and keep the new value."),
  fill("Add a game to the basket: add its price to the total and count it.",
       L("<?php", "$total = 20;", "$count = 1;", "$total [[+=]] 12;", "$count[[++]];", 'echo "$count, $total";'), ["=+", "--"],
       "+= adds 12 to the total, so it is 32. ++ adds 1 to the count, so it is 2."),
  task("Spot the bug: the first game is free",
       "<p>The basket has two games, 24 and 10. The page should show <code>34</code>, but the first game is lost. There is no error message. Press <strong>Run</strong>, read the tip and fix one sign.</p>",
       L("<?php", "$total = 0;", "$total += 24;", "$total =+ 10;", "echo $total;"), L("<?php", "$total = 0;", "$total += 24;", "$total += 10;", "echo $total;"),
       "Compare line 3 and line 4. The plus sign comes first.",
       holds("$total", 34), shows("34"), uses("+=", 2, "Uses += two times", "Use <code>+=</code> on line 3 and on line 4."), RUNS),
  task("Your turn: a full basket",
       "<p>Fill the basket with two games. The variables <code>$total</code> and <code>$count</code> start at 0.</p><ol>"
       "<li>Add <code>$lava</code> to <code>$total</code>, and add 1 to <code>$count</code>.</li>"
       "<li>Add <code>$frost</code> to <code>$total</code>, and add 1 to <code>$count</code>.</li>"
       "<li>Take a discount of 5 away from <code>$total</code>.</li>"
       "<li>Send both, so the page shows <code>2 games: 30</code>.</li></ol>",
       L("<?php", "$lava = 20;", "$frost = 15;", "$total = 0;", "$count = 0;"),
       L("<?php", "$lava = 20;", "$frost = 15;", "$total = 0;", "$count = 0;", "$total += $lava;", "$count++;", "$total += $frost;", "$count++;", "$total -= 5;", 'echo "$count games: $total";'),
       "Use += for the prices, ++ for the count and -= for the discount. Then send \"$count games: $total\".",
       uses("+=", 1, "Uses +=", "Add each price with <code>+=</code>."),
       {"type": "uses", "any": ["++", "+="], "min": 4, "label": "Adds to $total and $count for each game", "fail": "For each game, write one line that adds the price and one line, <code>$count++;</code>, that counts it."},
       uses("-=", 1, "Uses -=", "Take the discount away with <code>$total -= 5;</code>"),
       holds("$count", 2), holds("$total", 30), shows("2 games: 30"),
       again("It works for other prices too", "Add <code>$lava</code> and <code>$frost</code> to the total. Do not type the prices.", {"$lava": 40, "$frost": 32}, shows("2 games: 67")), RUNS),
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "showing-prices", "title": "Showing Prices",
 "summary": "Show prices with two decimal places, commas and a currency sign.",
 "steps": [
  learn("A price needs two digits",
        "<p>Put the number 24.90 into a variable and send it. The page shows <code>24.9</code>. For PHP, the zero at the end means nothing. For a price, it looks wrong.</p>"
        "<p>The function <strong>number_format</strong> writes a number neatly for people to read.</p><!--term-->"
        "<p>It needs two arguments: the number, and how many <strong>decimal places</strong> you want.</p><!--term-->",
        ["number_format", "Decimal places"], image=img("php-number-format", ALT["format"]),
        code=L("<?php", "$cost = 24.90;", 'echo $cost . " ";', "echo number_format($cost, 2);"), sent="24.9 24.90",
        after=ul("Try it and press Run. The page shows <code>24.9 24.90</code>.", "Change the 2 to a 0 and run it again. Now there are no decimal places, and PHP rounds to 25."),
        cheat=[{"code": "number_format($price, 2)", "say": "Writes the price with two decimal places, such as 24.90."}]),
  predict("what the page shows", L("<?php", "echo number_format(5, 2);"),
          ["5.00", "5", "5.2", "52"],
          "The 2 means two decimal places, so PHP adds a point and two zeros.", sent="5.00"),
  learn("Big prices and the currency sign",
        "<p><code>number_format</code> also puts a comma in big numbers: 1250 becomes <code>1,250.00</code>.</p>"
        "<p>Now the result is text for people, not a number for sums. So do all your sums first, and format the price last.</p>"
        "<p>Join the currency sign with a dot. You can use <code>\"&euro;\"</code> or <code>\"&pound;\"</code> in the same way.</p>",
        image=img("php-format-last", ALT["last"]),
        code=L("<?php", "$price = 1250;", 'echo "$" .', "  number_format($price, 2);"), sent="$1,250.00",
        after=ul("Try it and press Run. The page shows <code>$1,250.00</code>.", "Lines 3 and 4 are one statement. PHP reads on until the semicolon.", "A dollar sign alone in quote marks is only text. It is not a variable."),
        cheat=[{"code": '"$" . number_format($price, 2)', "say": "Puts a dollar sign in front of the price."}],
        remember=REM[4]),
  quiz("$p holds 7.5. Which one gives $7.50?",
       ['"$" . number_format($p, 2)', 'number_format("$" . $p, 2)', '"$number_format($p, 2)"', '"$" + number_format($p, 2)'],
       "Format the number first, then join the sign with a dot. number_format needs a number, and a function does not run inside quote marks."),
  quiz("$t = number_format(1250, 2); Why is $t + 5 a mistake?",
       ["$t holds text with a comma, not a plain number", "$t is too big", "number_format gives back 0", "You cannot use + with a variable"],
       "PHP reads only the 1 before the comma and gives a warning. Do the sum first, then format the answer."),
  true_false("number_format($price, 2); changes the value in $price.", False,
             "It gives back a new value, as strtoupper and trim do. $price stays the same."),
  fill("Format the price with two decimal places, then add a dollar sign.",
       L("<?php", "$price = 39.5;", "$show = [[number_format]](", "  $price, [[2]]", ");", 'echo [["$"]] . $show;'), ["round", "39.50"],
       "number_format gives 39.50. The dollar sign is text, so it goes in quote marks."),
  task("Spot the bug: formatted too early",
       "<p>A console costs 1250 and the postage is 5. The page should show <code>1,255.00</code>. Press <strong>Run</strong> and look at the answer. Then put lines 3 and 4 in the right order.</p>",
       L("<?php", "$p = 1250;", "$p = number_format($p, 2);", "$p += 5;", "echo $p;"), L("<?php", "$p = 1250;", "$p += 5;", "$p = number_format($p, 2);", "echo $p;"),
       "Do the sum first. Format the price just before you send it.",
       RUNS, shows("1,255.00"), uses("number_format", 1, "Uses number_format", "Keep <code>number_format</code>, but use it after the sum."),
       again("It works for another price too", "Add 5 to <code>$p</code>, then format <code>$p</code>. Do not type the answer.", {"$p": 2000}, shows("2,005.00"))),
  task("Your turn: a neat total",
       "<p>The page shows a total, but the gap is empty.</p><ol>"
       "<li>Put the cost of all the games into <code>$total</code>: price times quantity.</li>"
       "<li>Format it with two decimal places and keep the result in <code>$show</code>.</li>"
       "<li>Fill the gap with a short echo, after the dollar sign. The page must show <code>Total: $25.50</code>.</li></ol>",
       L("<?php", "$price = 8.5;", "$qty = 3;", "", "?>", "<p>Total: $</p>"),
       L("<?php", "$price = 8.5;", "$qty = 3;", "$total = $price * $qty;", "$show = number_format(", "  $total, 2", ");", "?>", "<p>Total: $<?= $show ?></p>"),
       "Use $total = $price * $qty; and $show = number_format($total, 2); Then put <?= $show ?> after the dollar sign.",
       holds("$total", 25.5), uses("number_format", 1, "Uses number_format", "Use <code>number_format($total, 2)</code>."),
       from_php("p", "Total: $25.50", "The paragraph shows: Total: $25.50", "Put <code><?= $show ?></code> after <code>Total: $</code>"),
       again("It works for other numbers too", "Use <code>$price</code> and <code>$qty</code> in the sum, and send <code>$show</code>.", {"$price": 9.99, "$qty": 200}, shows("Total: $1,998.00")), RUNS),
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "rounding-and-random-numbers", "title": "Rounding and Random Numbers",
 "summary": "Round a number, and let PHP pick a random one.",
 "steps": [
  learn("The nearest number",
        "<p>Players give a game 4.4 stars. You want to show whole stars. The function <strong>round</strong> gives the nearest whole number.</p><!--term-->"
        "<p>You can also <strong>round to decimal places</strong>. Add a second number: <code>round(3.14159, 2)</code> gives <code>3.14</code>.</p><!--term-->"
        "<p>What about 4.5? It is exactly in the middle. PHP rounds it up to 5.</p>",
        ["round", "round to places"], image=img("php-round-line", ALT["round"]),
        code=L("<?php", 'echo round(4.4) . " ";', 'echo round(4.5) . " ";', "echo round(3.14159, 2);"), sent="4 5 3.14",
        after=ul("Try it and press Run. The page shows <code>4 5 3.14</code>.", "Change 4.4 to 4.8 and run it again."),
        cheat=[{"code": "round($stars)", "say": "Gives the nearest whole number."}, {"code": "round($stars, 1)", "say": "Rounds to one decimal place."}]),
  predict("what the page shows", L("<?php", "echo round(7.2) + round(2.5);"),
          ["10", "9", "9.7", "7.2 + 2.5"],
          "round(7.2) gives 7 and round(2.5) gives 3. Then 7 + 3 is 10.", sent="10"),
  quiz("$price holds 12.5. Which one shows 12.50?",
       ["number_format($price, 2)", "round($price, 2)", "round($price)", "$price * 2"],
       "round works with numbers, so it gives 12.5 with no zero at the end. number_format writes a price for people."),
  learn("Pick a number",
        "<p>A game needs surprises: a dice, a lucky number, a mystery prize. The function <strong>random_int</strong> picks a whole number for you.</p><!--term-->"
        "<p>Give it a <strong>range</strong>: the smallest number, then the largest one. It can pick both of these too.</p><!--term-->"
        "<p>PHP picks again each time the page is built. Two visitors can get two different numbers.</p>",
        ["random_int", "Range"], image=img("php-random-range", ALT["random"]),
        code=L("<?php", "$dice = random_int(1, 6);", 'echo "You rolled $dice";'),
        after=ul("Try it and press Run five times. Which numbers do you get?", "Sometimes you get the same number twice. That is normal for a dice too.", "Change 6 to 20 and run it again."),
        cheat=[{"code": "random_int(1, 6)", "say": "Picks a random whole number from 1 to 6."}],
        remember=REM[5]),
  quiz("Which numbers can random_int(1, 3) pick?",
       ["1, 2 or 3", "Only 2", "1 or 2", "Any number from 0 to 3"],
       "It can pick both end numbers and every whole number between them."),
  true_false("random_int(1, 6) never gives the same number two times in a row.", False,
             "Each time, all six numbers have the same chance. So the same number can come again."),
  fill("Pick a lucky number from 1 to 50.",
       L("<?php", "$n = [[random_int]]([[1]], [[50]]);", "echo $n;"), ["round", "0"],
       "The smallest number comes first, then the largest number."),
  task("Spot the bug: the wrong order",
       "<p>This page should pick a prize from 1 to 10. Press <strong>Run</strong> and read the yellow box. Then fix line 2.</p>",
       L("<?php", "$prize = random_int(10, 1);", 'echo "Prize $prize";'), L("<?php", "$prize = random_int(1, 10);", 'echo "Prize $prize";'),
       "The smallest number goes first in the brackets.",
       RUNS, code_has("random_int\\s*\\(\\s*1\\s*,\\s*10\\s*\\)", "Picks from 1 to 10", "Write <code>random_int(1, 10)</code>: the smallest number first."), shows("Prize")),
  task("Your turn: stars and luck",
       "<p>Finish this page for a game:</p><ol>"
       "<li>Round <code>$stars</code> to <strong>one</strong> decimal place and keep the result in <code>$show</code>.</li>"
       "<li>Send a paragraph that says <code>4.3 stars</code>, with <code>$show</code>.</li>"
       "<li>Put a random number from 1 to 50 into <code>$lucky</code>.</li>"
       "<li>Send a paragraph such as <code>Lucky number: 27</code>, with <code>$lucky</code>.</li></ol>",
       L("<?php", "$stars = 4.26;"),
       L("<?php", "$stars = 4.26;", "$show = round($stars, 1);", 'echo "<p>$show stars</p>";', "$lucky = random_int(1, 50);", 'echo "<p>Lucky number: ";', 'echo "$lucky</p>";'),
       "Use $show = round($stars, 1); and $lucky = random_int(1, 50); Then put each variable in a paragraph, in double quotes.",
       holds("$show", 4.3, "$show holds 4.3, made with round", "Write <code>$show = round($stars, 1);</code>"), uses("round", 1, "Uses round", "Use <code>round</code> with two arguments: <code>$stars</code> and 1."),
       from_php("p", "4.3 stars", "PHP sends the paragraph: 4.3 stars", "Send a paragraph with <code>$show</code> and the word <code>stars</code>."),
       code_has("\\$lucky\\s*=\\s*random_int\\s*\\(\\s*1\\s*,\\s*50\\s*\\)", "$lucky gets a random number from 1 to 50", "Write <code>$lucky = random_int(1, 50);</code>"),
       again("The page shows $show and $lucky", "Use <code>$show</code> and <code>$lucky</code> in the paragraphs. Do not type the numbers.", {"$stars": 3.88, "$lucky": 33}, shows("3.9 stars"), from_php("p", "Lucky number: 33", "", "")), RUNS),
 ]})

# ---------- Lesson 6 ----------
H = L("<h2>Receipt </h2>", "<p>Total: $</p>", "<p>Points: </p>", "<p>Boxes: </p>", "<p>Left: </p>")
lessons.append({"id": "section-3-quiz-and-project", "title": "Section 3 Quiz and Project",
 "summary": "Check what you know about sums, totals, prices, rounding and random numbers. Then build a shop receipt.",
 "steps": [
  learn("Section 3 review",
        "<p>Time to check what you have learned in Section 3.</p><ol><li>Answer eight quiz questions.</li><li>Fill in the gaps in two pieces of code.</li><li>Build the section project: Shop receipt.</li></ol>"
        "<p>Look at the picture. Why does <code>number_format</code> come after the sum?</p>",
        image=img("php-format-last", ALT["last"]), remember=REM[6]),
  predict("what the page shows", L("<?php", "echo 2 + 3 * 4;"),
          ["14", "20", "24", "9"],
          "PHP multiplies first: 3 * 4 is 12. Then 2 + 12 is 14.", sent="14"),
  quiz("30 games go into boxes of 8. Which one gives the number of full boxes?",
       ["intdiv(30, 8)", "30 % 8", "30 / 8", "round(30 / 8)"],
       "intdiv gives 3, the full boxes. 30 % 8 gives the 6 that are left, 30 / 8 gives 3.75, and round gives 4, but the fourth box is not full."),
  predict("what the page shows", L("<?php", "$n = 5;", "$n += 3;", "$n--;", "echo $n;"),
          ["7", "8", "9", "2"],
          "5 + 3 is 8. Then -- takes away 1, so $n holds 7.", sent="7"),
  quiz("Which line adds $price to $total and keeps the new total?",
       ["$total += $price;", "$total =+ $price;", "$total + $price;", "$total++ $price;"],
       "+= adds and keeps the result. =+ loses the old total, and $total + $price; does not keep the answer."),
  quiz("What does number_format(1999.5, 2) give?",
       ["1,999.50", "1999.50", "1,999.5", "2,000"],
       "It adds a comma and shows exactly two decimal places."),
  true_false("17 % 5 gives 3.", False,
             "5 goes into 17 three times, but % gives what is left over: 17 - 15 is 2."),
  quiz("Which one picks a number from 1 to 100, with 1 and 100 too?",
       ["random_int(1, 100)", "random_int(0, 101)", "random_int(100, 1)", "random_int(100)"],
       "Give the smallest number, then the largest one. Both of them can be picked."),
  quiz("$n % 2 gives 1. What do you know about $n?",
       ["It is an odd number", "It is an even number", "It is 1", "It is smaller than 2"],
       "An odd number leaves 1 when you divide it by 2. An even number leaves 0."),
  fill("Take a discount of 4 away, then show the price with two decimal places.",
       L("<?php", "$p = 20;", "$p [[-=]] 4;", "echo [[number_format]](", "  $p, [[2]]", ");"), ["=-", "round", "0"],
       "-= takes 4 away, so $p holds 16. number_format writes it as 16.00."),
  fill("A box holds 12 eggs. Find the full boxes and the eggs left.",
       L("<?php", "$eggs = 40;", "$b = [[intdiv]]($eggs, 12);", "$left = $eggs [[%]] 12;", 'echo "$b boxes, $left left";'), ["/", "round"],
       "intdiv gives 3 full boxes. % gives the 4 eggs that are left."),
  task("Project: Shop receipt",
       "<p>Build a receipt for one order. The price, the quantity and the postage are ready. Work out the numbers at the top. Then put each one in its gap in the HTML, with a short echo.</p><ol>"
       "<li><code>$total</code>: the price times the quantity.</li>"
       "<li>Add the postage to <code>$total</code> with <code>+=</code>.</li>"
       "<li><code>$points</code>: 1 point for each dollar. Round <code>$total</code> to a whole number.</li>"
       "<li>One box holds 2 games. <code>$boxes</code> holds the number of full boxes, and <code>$left</code> the games left over.</li>"
       "<li><code>$no</code>: a random receipt number from 100 to 999.</li>"
       "<li>Show the total with two decimal places, after the dollar sign.</li></ol>"
       "<p>The page must show a total of <code>$79.20</code>, 79 points, 1 box and 1 game left. Press Run after each job.</p>"
       "<p><strong>Extra challenge:</strong> when all the checks pass, change the quantity to 50 and look at the receipt.</p>",
       L("<?php", "$price = 24.9;", "$qty = 3;", "$post = 4.5;", "", "?>", *H),
       L("<?php", "$price = 24.9;", "$qty = 3;", "$post = 4.5;", "$total = $price * $qty;", "$total += $post;", "$points = round($total);", "$boxes = intdiv($qty, 2);", "$left = $qty % 2;",
         "$no = random_int(100, 999);", "$show = number_format(", "  $total, 2", ");", "?>",
         "<h2>Receipt <?= $no ?></h2>", "<p>Total: $<?= $show ?></p>", "<p>Points: <?= $points ?></p>", "<p>Boxes: <?= $boxes ?></p>", "<p>Left: <?= $left ?></p>"),
       "Do the jobs in order, above the closing tag. Use intdiv($qty, 2) for the boxes and $qty % 2 for the games left. Keep the formatted total in a new variable, such as $show.",
       holds("$total", 79.2, "$total holds the price times the quantity, plus the postage", "<code>$total</code> must hold 79.2: price times quantity, then <code>+= $post</code>. Keep the formatted price in another variable, such as <code>$show</code>."),
       uses("+=", 1, "Adds the postage with +=", "Write <code>$total += $post;</code>"),
       holds("$points", 79, "$points holds the total, rounded", "Write <code>$points = round($total);</code> after you add the postage."), uses("round", 1, "Uses round", "Use <code>round</code> for the points."),
       holds("$boxes", 1, "$boxes holds the full boxes", "Write <code>$boxes = intdiv($qty, 2);</code>"),
       holds("$left", 1, "$left holds the games left over", "Write <code>$left = $qty % 2;</code>"),
       code_has("\\$no\\s*=\\s*random_int\\s*\\(\\s*100\\s*,\\s*999\\s*\\)", "$no gets a random number from 100 to 999", "Write <code>$no = random_int(100, 999);</code>"),
       from_php("p", "Total: $79.20", "The receipt shows: Total: $79.20", "Use <code>number_format</code> with two decimal places, and put the result after <code>Total: $</code>"),
       again("The heading shows the receipt number", "Put <code><?= $no ?></code> in the <code>h2</code>, after <code>Receipt</code>.", {"$no": 555}, from_php("h2", "Receipt 555", "", "")),
       from_php("p", "Points: 79", "The receipt shows: Points: 79", "Put <code><?= $points ?></code> after <code>Points: </code>"),
       again("The receipt works for another order too", "Use the variables in every sum and in every gap. Do not type the answers.", {"$qty": 50},
             shows("Total: $1,249.50"), shows("Points: 1250"), shows("Boxes: 25"), shows("Left: 0")),
       RUNS, project=True),
 ]})
LETTERS = "CADBBDACDBACADCBDACBDBCADCABDCBA"
set_letters(lessons, LETTERS[:sum(1 for l in lessons for s in l["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    s1.save("section-3.json", lessons)
