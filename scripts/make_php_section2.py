"""Builds content/php-course/section-2.json (PHP Basic, Section 2 Variables and Text). Run: python3 scripts/make_php_section2.py
Helpers, rules for the text and the meaning of each key: see scripts/make_php_section1.py.
Test every task, example and prediction in real PHP: python3 scripts/test_php_course.py 2 (after python3 generate.py)."""
import make_php_section1 as s1
from make_php_section1 import (L, PC, RUNS, fill, from_php, has, img, long_lines, predict, quiz, set_letters,  # noqa: F401
                               shows, task, true_false, ul, uses)

# Key word cards, as approved by Mark (25 Dec 2026)
T = {
    "Variable": {"word": "Variable", "say": "A name that holds a value.", "eg": "$game", "mark": "$game"},
    "Dollar sign": {"word": "Dollar sign", "say": "Every variable name starts with it.", "eg": "$price", "mark": "$"},
    "Value": {"word": "Value", "say": "What a variable holds, such as text or a number.", "eg": "\"Lava Maze\"", "mark": "\"Lava Maze\""},
    "Assign": {"word": "Assign", "say": "Put a value into a variable, with =.", "eg": "$price = 24.99;", "mark": "="},
    "Variable name": {"word": "Variable name", "say": "Use letters, numbers and _ after the $.", "eg": "$game_2", "mark": "game_2"},
    "Case-sensitive": {"word": "Case-sensitive", "say": "Capital and small letters count as different.", "eg": "$price, $Price"},
    "snake_case": {"word": "snake_case", "say": "Small letters, with _ between words.", "eg": "$game_title", "mark": "_"},
    "camelCase": {"word": "camelCase", "say": "Each new word starts with a capital letter.", "eg": "$gameTitle", "mark": "T"},
    "Dot": {"word": "Dot", "say": "Joins two pieces of text.", "eg": "\"Lava\" . \" Maze\"", "mark": "."},
    "Concatenate": {"word": "Concatenate", "say": "The computing word for joining text.", "eg": "$game . \" costs \"", "mark": "."},
    "Space": {"word": "Space", "say": "A space inside the quote marks is part of the text.", "eg": "\" costs \"", "mark": "\" costs \""},
    "Double quotes": {"word": "Double quotes", "say": "PHP swaps a variable for its value.", "eg": "\"Play $game\"", "mark": "$game"},
    "Single quotes": {"word": "Single quotes", "say": "PHP sends the variable's name, not its value.", "eg": "'Play $game'", "mark": "'Play $game'"},
    "Curly braces": {"word": "Curly braces", "say": "Show where the variable's name ends.", "eg": "\"{$item}s\"", "mark": ["{", "}"]},
    "Escape": {"word": "Escape", "say": "A \\ before a quote mark keeps it as part of the text.", "eg": "\"Say \\\"Hi\\\"\"", "mark": "\\\"Hi\\\""},
    "Short echo": {"word": "Short echo", "say": "Sends one value to the page.", "eg": "<?= $game ?>", "mark": "<?="},
    "Template": {"word": "Template", "say": "An HTML page with gaps that PHP fills in.", "eg": "<h2><?= $game ?></h2>", "mark": "<?= $game ?>"},
    "Function": {"word": "Function", "say": "A ready-made command. You write its name, then brackets.", "eg": "strlen(\"Maze\")", "mark": "strlen"},
    "Argument": {"word": "Argument", "say": "A value you put in the brackets.", "eg": "\"Maze\"", "mark": "\"Maze\""},
    "strlen": {"word": "strlen", "say": "Counts the characters in a text, spaces too.", "eg": "strlen(\"Lava Maze\")", "mark": "strlen"},
    "strtoupper": {"word": "strtoupper", "say": "Changes text to capital letters.", "eg": "strtoupper(\"sale\")", "mark": "strtoupper"},
    "str_replace": {"word": "str_replace", "say": "Finds text and swaps it for other text.", "eg": "str_replace(\"Old\", \"New\", $t)", "mark": "str_replace"},
    "trim": {"word": "trim", "say": "Removes spaces from the start and the end.", "eg": "trim(\"  Maze  \")", "mark": "trim"},
}

NB = '<code class="pc-nb">'
REM = {
    1: ["<code>=</code> puts the value on the right into the variable on the left.",
        "Text needs quote marks. Numbers do not.",
        "A new value replaces the old one.",
        "Give a variable a value before you use it."],
    2: ["After the <code>$</code>, start with a letter or <code>_</code>, never a number.",
        "Do not use spaces or hyphens in a name.",
        "<code>$price</code> and <code>$Price</code> are two different variables.",
        "Choose a name that says what it holds."],
    3: ["Use a dot to join text. Use <code>+</code> only for numbers.",
        "The dot does not add a space. Put the space inside the quote marks.",
        "You can join HTML tags too: <code>\"&lt;p&gt;\" . $game . \"&lt;/p&gt;\"</code>"],
    4: ["Double quotes show the value. Single quotes show the name.",
        "Start and end text with the same kind of quote mark.",
        "For HTML inside double quotes, use single quotes: <code>\"&lt;p class='new'&gt;\"</code>"],
    5: ["<code>&lt;?= $game ?&gt;</code> does the same job as <code>&lt;?php echo $game; ?&gt;</code>.",
        "Do not write <code>echo</code> inside a short echo.",
        "Set your variables at the top of the file, before the HTML that uses them.",
        "Outside the PHP tags, <code>$game</code> is only text."],
    6: ["These functions give back a new value. The variable does not change.",
        "To keep the new value, assign it: <code>$t = trim($t);</code>",
        "<code>str_replace</code> needs three things in order: find, swap for, text to search.",
        "<code>str_replace</code> is case-sensitive."],
    7: ["Variables hold the values. The HTML shows them.",
        "Join with a dot, or put the variable inside double quotes."],
}

ALT = {
    "box": "A variable drawn as a box. The label on the box is $game. Inside the box is the value, Lava Maze. The code under it is $game = \"Lava Maze\"; with three notes: the name, the equals sign that puts the value in, and the value.",
    "change": "A box with the label $stock at two moments. After line 2, $stock = 5, the box holds 5. After line 3, $stock = 4, the box holds 4, and the 5 is gone. So echo $stock sends 4.",
    "names": "Variable names that work and names that do not. These work: $game, $game_2 and $total_price. These do not: $2game starts with a number, $game-name has a hyphen, $game name has a space, and game has no dollar sign.",
    "styles": "Two ways to write a name with two words. In snake_case, $game_title has small letters and a line between the words. In camelCase, $gameTitle has a capital letter where the new word starts. Pick one and use it everywhere.",
    "dot": "Three pieces of text joined with dots: the variable $game, which holds Lava Maze, then the text costs with a space on both sides, then the variable $price, which holds 24.99. The result is Lava Maze costs 24.99.",
    "space": "Two lines of code. $game . \"costs\" gives Lava Mazecosts, with no space. $game . \" costs\", with a space inside the quote marks, gives Lava Maze costs.",
    "quotes": "The variable $game holds Lava Maze. In double quotes, \"Play $game\" sends Play Lava Maze. In single quotes, 'Play $game' sends Play $game.",
    "braces": "The variable $item holds game. In \"Two $items\", PHP looks for a variable called $items, which does not exist, and gives a warning. In \"Two {$item}s\", the curly braces show that the name is $item, and the result is Two games.",
    "short": "Two lines that do the same job. The long one is PHP tag, echo $game, semicolon, closing tag. The short one is the short echo tag, $game, closing tag. Both send Lava Maze.",
    "template": "A page in two parts. At the top, PHP puts Lava Maze into $game and 24.99 into $price. Under it, the HTML has a heading and a paragraph with gaps, and a short echo fills each gap. The browser shows Lava Maze as a heading and 24.99 under it.",
    "function": "The parts of a function call, strlen(\"Maze\"). strlen is the name of the function. \"Maze\", in the brackets, is the argument. The function gives back 4, the number of characters.",
    "four": "Four text functions, with what goes in and what comes out. strlen of Lava Maze gives 9. strtoupper of sale gives SALE. trim takes the spaces away from the start and the end of Maze. str_replace changes Old Maze to New Maze.",
}

lessons = []


def learn(title, html, terms=(), **more):
    return s1.learn(title, html, (), **more) | {"terms": [T[t] for t in terms]}


def code_has(pattern, label, fail, **more):
    return {"type": "code_has", "pattern": pattern, "flags": "", "label": label, "fail": fail, **more}


def holds(name, value, label=None, fail=None):
    shown = f'"{value}"' if isinstance(value, str) else value
    return {"type": "var", "name": name, "is": value, "label": label or f"{name} holds {value}", "fail": fail or f"At the end of the page, <code>{name}</code> must hold <code>{shown}</code>."}


def other(name, value, text, label, fail):
    """Runs the page again with another start value, so the learner cannot type the answer."""
    return {"type": "with", "set": {name: value}, "checks": [{"type": "shows", "text": text, "label": label, "fail": fail}], "label": label, "fail": fail}


# ---------- Lesson 1 ----------
lessons.append({"id": "variables", "title": "Variables",
 "summary": "Give a value a name, use it on the page, and change it in one place.",
 "steps": [
  learn("A name for a value",
        "<p>A shop page shows the name of a game many times. What if the name changes? You do not want to edit every line.</p>"
        "<p>Put the name in a <strong>variable</strong>. Think of a box with a label. The label is the variable's name.</p><!--term-->"
        "<p>In PHP, the name always starts with a <strong>dollar sign</strong>. It has nothing to do with money.</p><!--term-->"
        "<p>The thing in the box is the <strong>value</strong>.</p><!--term-->",
        ["Variable", "Dollar sign", "Value"], image=img("php-variable-box", ALT["box"]),
        code=L("<?php", '$game = "Lava Maze";', "echo $game;"), sent="Lava Maze",
        after=ul("Try it and press Run. The page shows <code>Lava Maze</code>, not <code>$game</code>.", "There are no quote marks round <code>$game</code> in the <code>echo</code> line.", "Change <code>Lava Maze</code> to another game and run it again."),
        cheat=[{"code": '$game = "Lava Maze";', "say": "Puts the text Lava Maze into $game."}, {"code": "echo $game;", "say": "Sends the value of $game to the page."}]),
  quiz("Which of these is a PHP variable?",
       ["$game", "game", '"game"', "game$"],
       "The name of a PHP variable starts with a dollar sign. In quote marks, \"game\" is only text."),
  learn("Put a value in",
        "<p>The sign <code>=</code> puts a value into a variable. This is called to <strong>assign</strong> a value. Read it from right to left: 24.99 goes into <code>$price</code>.</p><!--term-->"
        "<p>Text needs quote marks. A number does not.</p>"
        "<p>You can assign a new value later. The new value replaces the old one.</p>",
        ["Assign"], image=img("php-variable-change", ALT["change"]),
        code=L("<?php", "$stock = 5;", "$stock = 4;", "echo $stock;"), sent="4",
        after=ul("Try it and press Run. The page shows <code>4</code>. The 5 is gone.", "Delete line 3 and run it again. Now the page shows <code>5</code>."),
        cheat=[{"code": "$price = 24.99;", "say": "Puts a number into $price. A number has no quote marks."}],
        remember=REM[1]),
  predict("what the page shows", L("<?php", '$game = "Tiny Quest";', '$game = "Frost Dash";', "echo $game;"),
          ["Frost Dash", "Tiny Quest", "Tiny QuestFrost Dash", "$game"],
          "The second value replaces the first one. When echo runs, $game holds Frost Dash.", sent="Frost Dash"),
  fill("Complete the code. The page must show 24.99.",
       L("<?php", "[[$price]] [[=]] 24.99;", "echo [[$price]];"), ["price", "\"price\"", "=="],
       "The name starts with a dollar sign, in the first line and in the echo line. One = puts the value in."),
  true_false("After $stock = 8; and $stock = 7; the variable $stock holds 7.", True,
             "A variable holds one value at a time. The last one replaced the first."),
  task("Spot the bug: no value yet",
       "<p>This page should show <code>Rocket Maze</code>. Press <strong>Run</strong> and read the yellow box. The two names are not the same. Fix the <code>echo</code> line.</p>",
       L("<?php", '$game = "Rocket Maze";', "echo $gane;"), L("<?php", '$game = "Rocket Maze";', "echo $game;"),
       "Look at the letters in $gane. Then look at line 2.",
       RUNS, other("$game", "Drum Planet", "Drum Planet", "The page shows the value of $game", "Line 3 must send <code>$game</code>, spelled as on line 2.")),
  task("Your turn: two variables",
       "<p>Make two variables, then send both:</p>"
       + ul("<code>$game</code> holds the text <code>Space Racer</code>.", "<code>$stock</code> holds the number <code>12</code>.", "Send <code>$game</code> with one <code>echo</code> line and <code>$stock</code> with the next one."),
       L("<?php"), L("<?php", '$game = "Space Racer";', "$stock = 12;", "echo $game;", "echo $stock;"),
       'Write $game = "Space Racer"; and $stock = 12; first. Then write echo $game; and echo $stock;',
       holds("$game", "Space Racer"),
       holds("$stock", 12, "$stock holds the number 12", "Write <code>$stock = 12;</code> with no quote marks round the number."),
       other("$game", "Garden Club", "Garden Club", "The page sends $game", "Use <code>echo $game;</code> to send the variable. Do not type the name of the game again."),
       other("$stock", 77, "77", "The page sends $stock", "Use <code>echo $stock;</code> to send the variable."), RUNS),
 ]})

# ---------- Lesson 2 ----------
lessons.append({"id": "naming-variables", "title": "Naming Variables",
 "summary": "Learn which names PHP accepts, and choose names that are easy to understand.",
 "steps": [
  learn("Names that work",
        "<p>You choose the <strong>name of a variable</strong>. PHP has a few rules:</p><!--term-->"
        + ul("After the <code>$</code>, use letters, numbers and the underscore <code>_</code>.", "Do not start with a number.", "Do not use spaces or hyphens.") +
        "<p>PHP is <strong>case-sensitive</strong> with these names. <code>$price</code> and <code>$Price</code> are two different variables.</p><!--term-->",
        ["Variable name", "Case-sensitive"], image=img("php-variable-names", ALT["names"]),
        code=L("<?php", "$price = 5;", "$Price = 9;", "echo $price;"), sent="5",
        after=ul("Try it and press Run. The page shows <code>5</code>. The 9 is in the other variable.", "Change line 4 to <code>echo $PRICE;</code> and run it again. PHP gives a warning, because <code>$PRICE</code> has no value."),
        cheat=[{"code": "$game_2 = \"Tiny Quest\";", "say": "A name can have letters, numbers and _ after the $."}]),
  quiz("Which name does PHP accept?",
       ["$player_2", "$2player", "$player-2", "$player 2"],
       "A name cannot start with a number, and it cannot have a hyphen or a space in it. The underscore is fine."),
  quiz("The code has $Stock = 3; and then echo $stock; What happens?",
       ["A warning, because $stock has no value", "The page shows 3", "The page shows the word Stock", "A parse error, because of the capital letter"],
       "$Stock and $stock are two different variables. Only $Stock has a value."),
  learn("Names that help",
        "<p>PHP accepts <code>$x</code>. But will you know what it means next week? <code>$price</code> says what it holds.</p>"
        "<p>Some names need two words. There are two common ways to write them:</p>"
        "<p>In <strong>snake_case</strong>, all letters are small, with <code>_</code> between the words.</p><!--term-->"
        "<p>In <strong>camelCase</strong>, each new word starts with a capital letter.</p><!--term-->"
        "<p>Both are fine. Pick one and use it on the whole page. This course uses snake_case.</p>",
        ["snake_case", "camelCase"], image=img("php-name-styles", ALT["styles"]),
        code=L("<?php", '$game_title = "Bubble Tower";', "$game_price = 7.99;", "echo $game_title;"), sent="Bubble Tower",
        after=ul("Try it and press Run.", "Read line 2 and line 3. You know what each variable holds, with no comment."),
        cheat=[{"code": "$game_title", "say": "snake_case: small letters, with _ between words."}, {"code": "$gameTitle", "say": "camelCase: each new word starts with a capital letter."}],
        remember=REM[2]),
  quiz("Which name is best for the number of games in a box?",
       ["$games_in_box", "$x", "$the_thing", "$games in box"],
       "$games_in_box says what it holds. PHP accepts $x and $the_thing, but they tell you nothing. The last one has spaces, so PHP does not accept it."),
  fill("Write each name in snake_case.",
       L("<?php", "// the title of the game", '[[$game_title]] = "Lava Maze";', "// the price of the box", "[[$box_price]] = 24.99;"), ["$gameTitle", "$box-price", "$Box_Price"],
       "In snake_case, all letters are small and an underscore goes between the words."),
  task("Spot the bug: a name with a hyphen",
       "<p>PHP reads a hyphen as a minus sign. Press <strong>Run</strong> and read the yellow box. Then change the name to <code>$game_name</code> on <strong>both</strong> lines.</p>",
       L("<?php", '$game-name = "Garden Club";', "echo $game-name;"), L("<?php", '$game_name = "Garden Club";', "echo $game_name;"),
       "Use an underscore, not a hyphen: $game_name. Change line 2 and line 3.",
       RUNS, holds("$game_name", "Garden Club"), shows("Garden Club")),
  task("Your turn: better names",
       "<p>This code works, but the names say nothing. Give the variables better names. The page must stay the same.</p>"
       + ul("Change <code>$a</code> to <code>$game_title</code>, on every line.", "Change <code>$b</code> to <code>$game_price</code>, on every line."),
       L("<?php", '$a = "Frost Jump ";', "$b = 19.99;", "echo $a;", "echo $b;"), L("<?php", '$game_title = "Frost Jump ";', "$game_price = 19.99;", "echo $game_title;", "echo $game_price;"),
       "Each name is on two lines: where it gets its value, and where echo sends it.",
       uses("$game_title", 2, "Uses $game_title on two lines", "Change <code>$a</code> to <code>$game_title</code> on line 2 and in the <code>echo</code> line."),
       uses("$game_price", 2, "Uses $game_price on two lines", "Change <code>$b</code> to <code>$game_price</code> on line 3 and in the <code>echo</code> line."),
       shows("Frost Jump 19.99"), RUNS),
 ]})

# ---------- Lesson 3 ----------
lessons.append({"id": "joining-text", "title": "Joining Text with the Dot",
 "summary": "Join words, variables and HTML tags into one piece of text.",
 "steps": [
  learn("One dot, one piece",
        "<p>You want the page to say <code>Lava Maze costs 24.99</code>. Two parts of it are in variables.</p>"
        "<p>The <strong>dot</strong> <code>.</code> joins two pieces of text. Use as many dots as you need.</p><!--term-->"
        "<p>The computing word for this is <strong>concatenate</strong>. It means to join end to end.</p><!--term-->"
        "<p>A number can be joined too. PHP turns it into text for you.</p>",
        ["Dot", "Concatenate"], image=img("php-join-dot", ALT["dot"]),
        code=L("<?php", '$game = "Lava Maze";', "$price = 24.99;", 'echo $game . " costs ";', 'echo $price . " today";'), sent="Lava Maze costs 24.99 today",
        after=ul("Try it and press Run.", "Each dot has a piece on its left and a piece on its right.", "The words are in quote marks. The variables are not."),
        cheat=[{"code": 'echo $game . " is new";', "say": "Joins the value of $game and the text."}]),
  quiz("Which line sends Play Tiny Quest, when $game holds Tiny Quest?",
       ['echo "Play " . $game;', 'echo "Play " + $game;', 'echo "Play " $game;', 'echo "Play . $game";'],
       "The dot joins text, and it stands outside the quote marks. The + sign is for numbers."),
  learn("Mind the space",
        "<p>The dot joins the pieces with nothing between them. If you need a <strong>space</strong>, put it inside the quote marks.</p><!--term-->"
        "<p>HTML tags are text too, so you can join them. That is how you put a variable in a paragraph.</p>",
        ["Space"], image=img("php-join-space", ALT["space"]),
        code=L("<?php", '$game = "Lava Maze";', 'echo "<p>" . $game . "</p>";', 'echo $game . "costs";'), sent="<p>Lava Maze</p>Lava Mazecosts",
        after=ul("Try it, press Run and open <strong>HTML sent</strong>. Line 3 sent a whole paragraph.", "Line 4 sent <code>Lava Mazecosts</code>. Add a space before <code>costs</code>, inside the quote marks."),
        cheat=[{"code": 'echo "<p>" . $game . "</p>";', "say": "Sends a paragraph with the value of $game in it."}],
        remember=REM[3]),
  predict("what the page shows", L("<?php", '$a = "Frost";', '$b = "Jump";', 'echo $a . $b . "!";'),
          ["FrostJump!", "Frost Jump!", "Frost Jump !", "$a$b!"],
          "The dot adds no spaces. There is no space in any of the three pieces.", sent="FrostJump!"),
  fill("Complete the code. It must send Stock: 12 with one space after the colon.",
       L("<?php", "$stock = 12;", 'echo [["Stock: "]] [[.]] $stock;'), ["\"Stock:\"", "+", ","],
       "The space goes inside the quote marks, after the colon. The dot joins the text and the variable."),
  true_false("You can join three pieces of text in one line, if you use two dots.", True,
             "Put one dot between each two pieces. Three pieces need two dots."),
  task("Spot the bug: the wrong sign",
       "<p>This page should show <code>New: Drum Planet</code>. Press <strong>Run</strong> and read the yellow box. Change one sign.</p>",
       L("<?php", '$game = "Drum Planet";', 'echo "New: " + $game;'), L("<?php", '$game = "Drum Planet";', 'echo "New: " . $game;'),
       "The + sign is for numbers. Which sign joins text?",
       RUNS, uses(".", 1, "Joins the text with a dot", "Put a dot <code>.</code> between the text and <code>$game</code>."),
       shows("New: Drum Planet")),
  task("Your turn: a price line",
       "<p>The variables are ready. Use dots to send this from the two variables:</p><p><code>Robot Tactics costs 9.99</code></p>"
       "<p>You can use one <code>echo</code> line or two. Look at the spaces!</p>",
       L("<?php", '$game = "Robot Tactics";', "$price = 9.99;"), L("<?php", '$game = "Robot Tactics";', "$price = 9.99;", 'echo $game . " costs ";', "echo $price;"),
       'Start with echo $game . " costs "; There is a space before and after costs. Then send $price.',
       shows("Robot Tactics costs 9.99", fail="The page must show <code>Robot Tactics costs 9.99</code>. Is there a space before and after <code>costs</code>?"),
       uses(".", 1, "Joins text with a dot", "Use a dot <code>.</code> to join <code>$game</code> and the text."),
       other("$game", "Shadow Dash", "Shadow Dash costs 9.99", "The name comes from $game", "Send <code>$game</code>. Do not type the name of the game again."),
       other("$price", 39.99, "Robot Tactics costs 39.99", "The price comes from $price", "Send <code>$price</code>. Do not type the price again."), RUNS),
 ]})

# ---------- Lesson 4 ----------
lessons.append({"id": "double-and-single-quotes", "title": "Double and Single Quotes",
 "summary": "See why one kind of quote mark shows the value of a variable and the other shows its name.",
 "steps": [
  learn("Two kinds of quotes",
        "<p>PHP has two kinds of quote marks, and they are not the same.</p>"
        "<p>In <strong>double quotes</strong>, PHP looks for variables. It puts in the value of each one, so you need no dots.</p><!--term-->"
        "<p>In <strong>single quotes</strong>, PHP does not look. It sends the name of the variable, letter by letter.</p><!--term-->",
        ["Double quotes", "Single quotes"], image=img("php-quotes", ALT["quotes"]),
        code=L("<?php", '$game = "Lava Maze";', 'echo "<p>Play $game</p>";', "echo '<p>Play $game</p>';"), sent="<p>Play Lava Maze</p><p>Play $game</p>",
        after=ul("Try it and press Run. The first paragraph has the value. The second one has the name.", "The yellow box tells you when a variable is in single quotes."),
        cheat=[{"code": 'echo "Play $game";', "say": "Double quotes: sends the value of $game."}, {"code": "echo 'Play $game';", "say": "Single quotes: sends the word $game."}]),
  predict("what the page shows", L("<?php", "$stock = 3;", "echo 'Only $stock left';"),
          ["Only $stock left", "Only 3 left", "Only left", "A warning"],
          "The text is in single quotes, so PHP does not look for variables in it.", sent="Only $stock left"),
  learn("Letters and quote marks in the way",
        "<p>You want to write <code>games</code>, and <code>$item</code> holds <code>game</code>. In <code>\"$items\"</code>, PHP looks for a variable called <code>$items</code>.</p>"
        "<p>Put <strong>curly braces</strong> round the variable. They show where its name ends.</p><!--term-->"
        "<p>Sometimes you need a double quote mark inside double quotes. Put a backslash <code>\\</code> before it. This is called to <strong>escape</strong> it.</p><!--term-->"
        "<p>HTML also uses quote marks, as in <code>class='new'</code>. Use single ones there, and the text does not end too early.</p>",
        ["Curly braces", "Escape"], image=img("php-curly-braces", ALT["braces"]),
        code=L("<?php", '$item = "game";', 'echo "Two {$item}s. ";', 'echo "Say \\"Hi\\"!";'), sent='Two games. Say "Hi"!',
        after=ul("Try it and press Run.", "Delete the two curly braces and run it again. PHP looks for <code>$items</code> and gives a warning."),
        cheat=[{"code": '"{$item}s"', "say": "Curly braces show where the name of the variable ends."}, {"code": '"Say \\"Hi\\""', "say": "A backslash keeps the quote mark in the text."}],
        remember=REM[4]),
  quiz("$item holds box. Which one sends boxes?",
       ['"{$item}es"', '"$itemes"', "'{$item}es'", '"$item es"'],
       "The curly braces show where the name ends. Without them, PHP looks for $itemes. Single quotes send the name, and the last one has a space in it."),
  quiz("Which line works?",
       ["echo \"<p class='new'>Sale</p>\";", 'echo "<p class="new">Sale</p>";', "echo '<p class='new'>Sale</p>';", "echo \"<p class='new'>Sale</p>';"],
       "The text must start and end with the same kind of quote mark, and the quote marks inside it must be the other kind."),
  fill("Complete the code. It must send Only 3 left with the value of $stock.",
       L("<?php", "$stock = 3;", 'echo [["]]Only $stock left[["]];'), ["'", "`"],
       "Double quotes at both ends. In single quotes, PHP would send the name $stock."),
  task("Spot the bug: the name shows",
       "<p>Visitors see <code>$game</code> on the page, not the name of the game. Press <strong>Run</strong> to look. Then change the quote marks on line 3.</p>",
       L("<?php", '$game = "Frost Dash";', "echo '<p>Buy $game now</p>';"), L("<?php", '$game = "Frost Dash";', 'echo "<p>Buy $game now</p>";'),
       "Use double quotes at the start and at the end of the text on line 3.",
       has("p", "Buy Frost Dash now", "The paragraph says: Buy Frost Dash now", "PHP puts in the value only when the text is in double quotes."),
       other("$game", "Tiny Quest", "Buy Tiny Quest now", "The name comes from $game", "Keep <code>$game</code> in the text."), RUNS),
  task("Your turn: how many boxes?",
       "<p>Send one paragraph with <strong>double quotes</strong> and no dots. It must say:</p><p><code>4 boxes of Drum Planet</code></p>"
       + ul("The number comes from <code>$number</code>.", "The word <code>boxes</code> is made from <code>$item</code> and the letters <code>es</code>. Use curly braces.", "The name comes from <code>$game</code>.")
       + "<p>The line can be long. You can use two <code>echo</code> lines.</p>",
       L("<?php", "$number = 4;", '$item = "box";', '$game = "Drum Planet";'),
       L("<?php", "$number = 4;", '$item = "box";', '$game = "Drum Planet";', 'echo "<p>$number {$item}es ";', 'echo "of $game</p>";'),
       'Start with echo "<p>$number {$item}es "; Then send "of $game</p>".',
       from_php("p", "4 boxes of Drum Planet", "PHP sends the paragraph: 4 boxes of Drum Planet", "The paragraph must say <code>4 boxes of Drum Planet</code>. Check the spaces and the <code><p></code> tags."),
       code_has("\\{\\$item\\s*\\}", "Uses curly braces round $item", "Write <code>{$item}es</code> inside double quotes."),
       {"type": "with", "set": {"$number": 6, "$game": "Space Racer"}, "checks": [shows("6 boxes of Space Racer")], "label": "The number and the name come from the variables",
        "fail": "Use <code>$number</code> and <code>$game</code> in the text. Do not type their values."}, RUNS),
 ]})

# ---------- Lesson 5 ----------
lessons.append({"id": "the-short-echo", "title": "The Short Echo",
 "summary": "Put a value into your HTML with a few signs, and keep your page easy to read.",
 "steps": [
  learn("A faster way to echo",
        "<p>Often you need only one value in the middle of your HTML. Then <code>&lt;?php echo $game; ?&gt;</code> is a lot to type.</p>"
        "<p>The <strong>short echo</strong> does the same job: <code>&lt;?= $game ?&gt;</code>. It starts PHP, sends the value and stops PHP.</p><!--term-->"
        "<p>It needs no semicolon, because the closing tag ends it.</p>",
        ["Short echo"], image=img("php-short-echo", ALT["short"]),
        code=L("<?php", '$game = "Lava Maze";', "?>", "<h2><?= $game ?></h2>"), sent="<h2>Lava Maze</h2>",
        after=ul("Try it and press Run.", "Open <strong>HTML sent</strong>. The value is inside the <code>h2</code> tags."),
        cheat=[{"code": "<h2><?= $game ?></h2>", "say": "The short echo: sends the value of $game inside the heading."}]),
  quiz("Which one does the same job as <?php echo $price; ?>",
       ["<?= $price ?>", "<?= echo $price ?>", "<? $price ?>", "<= $price =>"],
       "The short echo is <?= then the value, then ?>. It already means echo, so you do not write that word."),
  learn("PHP at the top, HTML below",
        "<p>Many pages are built in two parts. At the top, PHP gets the values ready. Below it is the HTML, with a gap for each value.</p>"
        "<p>HTML with gaps for values is called a <strong>template</strong>. The same template can show a hundred games.</p><!--term-->"
        "<p>PHP reads the file from top to bottom. So a variable must get its value above the line that uses it.</p>",
        ["Template"], image=img("php-template", ALT["template"]),
        code=L("<?php", '$game = "Lava Maze";', "$price = 24.99;", "?>", "<h2><?= $game ?></h2>", "<p>Price: <?= $price ?></p>"), sent="<h2>Lava Maze</h2>\n<p>Price: 24.99</p>",
        after=ul("Try it and press Run.", "Change only lines 2 and 3 to sell another game. The HTML stays the same.", "Now change line 5 to <code>&lt;h2&gt;$game&lt;/h2&gt;</code>. The page shows <code>$game</code>, because HTML does not know variables."),
        cheat=[{"code": "<p>Price: <?= $price ?></p>", "say": "HTML with a gap that PHP fills in."}],
        remember=REM[5]),
  predict("which HTML is sent", L("<?php", '$game = "Tiny Quest";', "?>", "<p>$game</p>"),
          ["<p>$game</p>", "<p>Tiny Quest</p>", "<p></p>", "<p>game</p>"],
          "The paragraph is outside the PHP tags, so it is sent as it is. It needs <?= $game ?>.", sent="<p>$game</p>"),
  fill("Fill the gaps in the template.",
       L("<?php", "$stock = 28;", "[[?>]]", "<p>Left: [[<?=]] $stock [[?>]]</p>"), ["<?", "<?php", "=>"],
       "First stop PHP. Then <?= starts the short echo and ?> ends it."),
  true_false("A short echo needs a semicolon before ?>.", False,
             "The closing tag ends the statement. A semicolon is allowed there, but you do not need it."),
  task("Spot the bug: one word too many",
       "<p>Press <strong>Run</strong> and read the yellow box. Then delete one word.</p>",
       L("<?php", '$game = "Bubble Tactics";', "?>", "<h2><?= echo $game ?></h2>"), L("<?php", '$game = "Bubble Tactics";', "?>", "<h2><?= $game ?></h2>"),
       "The short echo already means echo. Delete the word echo on line 4.",
       RUNS, code_has("<\\?=\\s*\\$game", "Uses the short echo for $game", "Keep the short echo: <code><?= $game ?></code>."),
       from_php("h2", "Bubble Tactics", "The heading shows Bubble Tactics", "Put <code><?= $game ?></code> between the <code>h2</code> tags.")),
  task("Your turn: fill the template",
       "<p>The variables are ready and so is the HTML. Fill the gaps with a <strong>short echo</strong>:</p>"
       + ul("the name of the game in the <code>h2</code>", "the platform after <code>Play it on: </code>"),
       L("<?php", '$game = "Garden Rescue";', '$platform = "Phone";', "?>", "<h2></h2>", "<p>Play it on: </p>"),
       L("<?php", '$game = "Garden Rescue";', '$platform = "Phone";', "?>", "<h2><?= $game ?></h2>", "<p>Play it on:", "<?= $platform ?></p>"),
       "Write <?= $game ?> between the h2 tags, and <?= $platform ?> before </p>.",
       code_has("<\\?=", "Uses the short echo two times", "Use <code><?=</code> for both gaps.", min=2),
       from_php("h2", "Garden Rescue", "The heading shows the name of the game", "Put <code><?= $game ?></code> between <code><h2></code> and <code></h2></code>."),
       from_php("p", "Play it on: Phone", "The paragraph says: Play it on: Phone", "Put <code><?= $platform ?></code> after <code>Play it on: </code>"),
       {"type": "with", "set": {"$game": "Robot Tactics", "$platform": "Console"}, "checks": [shows("Robot Tactics Play it on: Console")], "label": "Both values come from the variables",
        "fail": "Send <code>$game</code> and <code>$platform</code>. Do not type their values in the HTML."}, RUNS),
 ]})

# ---------- Lesson 6 ----------
lessons.append({"id": "text-functions", "title": "Text Functions",
 "summary": "Count, tidy and change text with four ready-made commands.",
 "steps": [
  learn("Ready-made commands",
        "<p>PHP comes with many ready-made commands. Each one is a <strong>function</strong>. You write its name, then brackets.</p><!--term-->"
        "<p>The value you put in the brackets is an <strong>argument</strong>. The function works with it and gives you an answer back.</p><!--term-->"
        "<p><code>strlen</code> is short for string length. It counts the characters. A space counts too.</p><!--term-->"
        "<p><code>strtoupper</code> changes all the letters to capitals.</p><!--term-->",
        ["Function", "Argument", "strlen", "strtoupper"], image=img("php-function-parts", ALT["function"]),
        code=L("<?php", '$game = "Lava Maze";', "echo strlen($game);", "echo strtoupper($game);", "echo $game;"), sent="9LAVA MAZELava Maze",
        after=ul("Try it and press Run. <code>Lava Maze</code> has 9 characters: 8 letters and a space.", "The last line still sends <code>Lava Maze</code>. The function gave back a new value. It did not change <code>$game</code>.",
                 "An accented letter, such as &eacute;, counts as 2. We use plain English letters in the tasks."),
        cheat=[{"code": "strlen($game)", "say": "Counts the characters in $game, spaces too."}, {"code": "strtoupper($game)", "say": "Gives back the text in capital letters."}]),
  quiz("What does strlen(\"Hi you\") give back?",
       ["6", "5", "2", "Hi you"],
       "There are 5 letters and 1 space. strlen counts every character, so the answer is 6."),
  learn("Tidy and swap",
        "<p>People often type a space too many. <code>trim</code> removes the spaces from the start and the end. Spaces in the middle stay.</p><!--term-->"
        "<p><code>str_replace</code> finds text and swaps it. It needs three arguments, with commas between them: what to find, what to put there, and the text to search.</p><!--term-->"
        "<p>Do you want to keep the new value? Assign it: <code>$t = trim($t);</code></p>",
        ["trim", "str_replace"], image=img("php-text-functions", ALT["four"]),
        code=L("<?php", '$t = "  Old Maze  ";', "$t = trim($t);", 'echo strlen($t) . " ";', "echo str_replace(", '  "Old", "New", $t', ");"), sent="8 New Maze",
        after=ul("Try it and press Run. The text had 12 characters. After <code>trim</code> it has 8.", "Change <code>\"Old\"</code> on line 6 to <code>\"old\"</code> and run it again. Nothing is swapped, because <code>str_replace</code> is case-sensitive."),
        cheat=[{"code": "$t = trim($t);", "say": "Removes spaces from the start and the end, and keeps the new text."}, {"code": 'str_replace("Old", "New", $t)', "say": "Swaps Old for New in $t. The order is: find, swap for, text."}],
        remember=REM[6]),
  predict("what the page shows", L("<?php", '$game = "Tiny Quest";', "strtoupper($game);", "echo $game;"),
          ["Tiny Quest", "TINY QUEST", "TINY QUESTTiny Quest", "Nothing"],
          "Line 3 makes a new value, but nobody keeps it. $game does not change. You need $game = strtoupper($game);", sent="Tiny Quest"),
  quiz("Which one changes Red Car to Blue Car?",
       ['str_replace("Red", "Blue", "Red Car")', 'str_replace("Blue", "Red", "Red Car")', 'str_replace("Red Car", "Red", "Blue")', 'str_replace("red", "blue", "Red Car")'],
       "The order is: find Red, swap it for Blue, search in Red Car. The last one looks for red with a small letter, so it finds nothing."),
  fill("Complete the code. It must keep the tidy name, then send it in capitals.",
       L("<?php", '$name = "  Ana ";', "$name = [[trim]]($name);", "echo [[strtoupper]]($name);"), ["strlen", "str_replace"],
       "trim removes the spaces at both ends. strtoupper gives back capital letters."),
  task("Spot the bug: the new value is lost",
       "<p>The page should show <code>10</code>, the length of <code>Frost Jump</code> without the extra spaces. It shows <code>14</code>. Line 3 trims the text, but it does not keep the result. Fix line 3.</p>",
       L("<?php", '$game = "  Frost Jump  ";', "trim($game);", "echo strlen($game);"), L("<?php", '$game = "  Frost Jump  ";', "$game = trim($game);", "echo strlen($game);"),
       "Put $game = in front of trim($game).",
       holds("$game", "Frost Jump", "$game holds the text without extra spaces", "Keep the result: <code>$game = trim($game);</code>"),
       shows("10"), uses("trim", 1, "Uses trim", "Use <code>trim</code> to remove the spaces. Do not delete them by hand."), RUNS),
  task("Your turn: tidy a title",
       "<p>Someone typed this title with extra spaces, and the game has a new name. Use functions to repair it:</p><ol>"
       "<li>Trim <code>$title</code> and keep the result in <code>$title</code>.</li>"
       "<li>Swap <code>Maze</code> for <code>Quest</code>, and keep the result in <code>$title</code>.</li>"
       "<li>Send the title in capital letters.</li></ol>"
       "<p>The page must show <code>ROCKET QUEST</code>.</p>",
       L("<?php", '$title = "  Rocket Maze ";'),
       L("<?php", '$title = "  Rocket Maze ";', "$title = trim($title);", "$title = str_replace(", '  "Maze", "Quest", $title', ");", "echo strtoupper($title);"),
       'Each step starts with $title = except the last one. For step 2, use str_replace("Maze", "Quest", $title). You can write it on more than one line.',
       uses("trim", 1, "Uses trim", "Write <code>$title = trim($title);</code>"),
       uses("str_replace", 1, "Uses str_replace", "Use <code>str_replace</code> with three arguments: <code>\"Maze\"</code>, <code>\"Quest\"</code> and <code>$title</code>."),
       uses("strtoupper", 1, "Uses strtoupper", "Send <code>strtoupper($title)</code>."),
       shows("ROCKET QUEST"),
       {"type": "with", "set": {"$title": "   Lava Maze   "}, "checks": [{**holds("$title", "Lava Quest")}, shows("LAVA QUEST")], "label": "It works for another title too",
        "fail": "Keep each result in <code>$title</code>, and do not type the finished title yourself. Send it with <code>strtoupper($title)</code>."}, RUNS),
 ]})

# ---------- Lesson 7 ----------
lessons.append({"id": "section-2-quiz-and-project", "title": "Section 2 Quiz and Project",
 "summary": "Check what you know about variables, joining, quotes and text functions. Then build a game card for the shop.",
 "steps": [
  learn("Section 2 review",
        "<p>Time to check what you have learned in Section 2.</p><ol><li>Answer eight quiz questions.</li><li>Fill in the gaps in two pieces of code.</li><li>Build the section project: Game card.</li></ol>"
        "<p>Look at the picture. Which part is PHP, and which part is HTML?</p>",
        image=img("php-template", ALT["template"]), remember=REM[7]),
  quiz("Which line puts the number 5 into a variable?",
       ["$stock = 5;", "stock = 5;", "5 = $stock;", "echo $stock 5;"],
       "The variable is on the left, with its dollar sign. The value on the right goes into it."),
  predict("what the page shows", L("<?php", "$a = 2;", "$b = $a;", "$a = 7;", "echo $b;"),
          ["2", "7", "9", "$a"],
          "$b got the value that $a had at that moment. When $a changes later, $b keeps its own value.", sent="2"),
  quiz("Which name does PHP not accept?",
       ["$1st_game", "$first_game", "$firstGame", "$game1"],
       "A name cannot start with a number after the dollar sign. A number later in the name is fine."),
  quiz("$game holds Lava Maze. Which one sends New: Lava Maze?",
       ['echo "New: $game";', "echo 'New: $game';", 'echo "New: " + $game;', 'echo New: . $game;'],
       "In double quotes, PHP puts in the value. Single quotes send the name, + does not join text, and text needs quote marks."),
  predict("which HTML is sent", L("<?php", '$item = "card";', 'echo "<p>{$item}s</p>";'),
          ["<p>cards</p>", "<p>{card}s</p>", "<p>$items</p>", "<p>card s</p>"],
          "The curly braces show where the name ends. PHP does not send them.", sent="<p>cards</p>"),
  true_false("trim($name); changes the value of $name.", False,
             "trim gives back a new value. To keep it, write $name = trim($name);"),
  quiz("What does strlen(trim(\"  Cat  \")) give back?",
       ["3", "7", "5", "Cat"],
       "PHP starts with the inside brackets. trim gives back Cat, and strlen counts its 3 letters."),
  quiz("Which one fills a gap in the HTML with the price?",
       ["<p><?= $price ?></p>", "<p>$price</p>", "<p><?php $price ?></p>", '<p>"$price"</p>'],
       "The short echo sends the value. In HTML, $price is only text. <?php $price ?> has no echo, so it sends nothing."),
  fill("Join the pieces. The page must show Tiny Quest: 7.99 with one space after the colon.",
       L("<?php", '$game = "Tiny Quest";', "$price = 7.99;", 'echo $game [[.]] [[": "]];', "echo [[$price]];"), ["+", "\":\"", "\"$game\""],
       "The dot joins the name and the text. The space is inside the quote marks. The next line sends the price."),
  fill("Complete the page: tidy the name, stop PHP, then fill the gap.",
       L("<?php", '$name = " Star Tiles ";', "$name = [[trim]]($name);", "[[?>]]", "<h2>[[<?=]] $name ?></h2>"), ["strlen", "<?php", "echo"],
       "trim removes the spaces, ?> stops PHP, and <?= sends the value into the heading."),
  task("Project: Game card",
       "<p>Build a card for one game in the shop. The title was typed with extra spaces. Leave line 2 as it is, and do these jobs:</p><ol>"
       "<li>Make <code>$genre</code> with the text <code>Puzzle</code>, and <code>$price</code> with the number <code>24.99</code>.</li>"
       "<li>Trim the title and keep the result in <code>$title</code>.</li>"
       "<li>Show the title in capital letters in the <code>h2</code>, with a short echo.</li>"
       "<li>Send a paragraph such as <code>Type: Puzzle</code>. Put <code>$genre</code> inside double quotes.</li>"
       "<li>Send a paragraph with the price. Join the tags and <code>$price</code> with dots.</li>"
       "<li>The picture has the name <code>Lava-Maze.png</code>. Make it with <code>str_replace</code>: swap each space in <code>$title</code> for a hyphen. Show the name in a paragraph.</li></ol>"
       "<p>Press Run after each job. <strong>Extra challenge:</strong> when all the checks pass, change the title, the genre and the price to make a card for another game.</p>",
       L("<?php", '$title = "  Lava Maze  ";', "", "?>", "<h2></h2>", "<?php", "", "?>"),
       L("<?php", '$title = "  Lava Maze  ";', '$genre = "Puzzle";', "$price = 24.99;", "$title = trim($title);", "$big = strtoupper($title);", "$pic = str_replace(", '  " ", "-", $title', ");", "?>",
         "<h2><?= $big ?></h2>", "<?php", 'echo "<p>Type: $genre</p>";', 'echo "<p>" . $price . "</p>";', 'echo "<p>$pic.png</p>";', "?>"),
       'Do jobs 1 and 2 in the first PHP part. You can also make $big = strtoupper($title); there. For job 6, use $pic = str_replace(" ", "-", $title); after the title is trimmed.',
       holds("$genre", "Puzzle"), holds("$price", 24.99, "$price holds the number 24.99", "Write <code>$price = 24.99;</code> with no quote marks."),
       holds("$title", "Lava Maze", "$title is trimmed", "Keep the trimmed title: <code>$title = trim($title);</code>"),
       from_php("h2", "Lava Maze", "PHP sends the title in the h2", "Put a short echo between the <code>h2</code> tags."),
       code_has("<h2[^>]*>\\s*<\\?=", "The h2 uses a short echo", "Start the gap in the <code>h2</code> with <code><?=</code>."),
       uses("strtoupper", 1, "The title is in capital letters, made with strtoupper", "Use <code>strtoupper($title)</code>."),
       from_php("p", "Puzzle", "PHP sends a paragraph with the genre", "Send a paragraph such as <code>\"<p>Type: $genre</p>\"</code>."),
       code_has("\"[^\"]*\\$\\{?genre[^\"]*\"", "$genre is inside double quotes", "Put <code>$genre</code> inside double quotes, with the words and the tags."),
       from_php("p", "24.99", "PHP sends a paragraph with the price", "Send <code>\"<p>\" . $price . \"</p>\"</code>."),
       code_has("\\.\\s*\\$price|\\$price\\s*\\.", "The price is joined with a dot", "Use dots to join the tags and <code>$price</code>."),
       uses("str_replace", 1, "Uses str_replace", "Use <code>str_replace</code> to swap the space for a hyphen."),
       from_php("p", "Lava-Maze.png", "PHP sends the picture name Lava-Maze.png", "Swap the space in <code>$title</code> for a hyphen, and add <code>.png</code> at the end."),
       {"type": "with", "set": {"$title": " Frost Dash ", "$genre": "Racing", "$price": 12.99}, "checks": [shows("Frost Dash"), shows("Racing"), shows("12.99"), shows("Frost-Dash.png")],
        "label": "The card works for another game too", "fail": "Use the variables everywhere on the card. Do not type the title, the genre, the price or the picture name again."},
       RUNS, project=True),
 ]})
LETTERS = "BDACBDCADBCADBACDBCABDCADBCABDAC"
set_letters(lessons, LETTERS[:sum(1 for l in lessons for s in l["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    s1.save("section-2.json", lessons)
