"""Builds content/js-course/section-2.json (JavaScript Basic, Section 2 Variables). Run: python3 scripts/make_js_section2.py
Same helpers and rules as make_js_section1.py (console mode, code lines 30 characters max). Diagrams: make_js_diagrams.py
(section_2). Notes: scripts/make_js_notes2.py reuses T, ALT and REM. Key word cards and Remember points approved by Mark 22 Dec 2026."""
import json

from make_js_section1 import JC, MAX, L, RUNS, img, shows, lines_min, uses, code_has, code_lacks

ALT = {
    "box": "A variable is a labelled box. The line let score = 10 makes a box with the name score on it and the value 10 inside. Use the name to get the value.",
    "change": "Changing a value. let lives = 3 makes the box, then lives = 2 puts 2 in it instead. let is written only once, and the new value replaces the old one.",
    "const": "let or const? A let variable can be changed: age goes from 12 to 13. A const cannot: giving DAYS a new value causes a TypeError. Use const unless the value must change.",
    "names": "Naming rules and camelCase. topScore joins top and Score, with a capital for the second word. age, topScore and player2 are allowed. 2player, top score and const are not. score and Score are different names.",
    "join": "Joining text with +. The string Hi and a space, plus the variable name holding Sam, shows Hi Sam in the console.",
    "template": "Template strings. A string in backticks holds the placeholder ${name}. name holds Sam, so the console shows Hi Sam! In normal quotes, the placeholder stays as plain text.",
    "remainder": "Remainder and ++. 17 sweets make 3 groups of 5 with 2 left over, so 17 % 5 is 2. 8 % 2 is 0, so 8 is even; 7 % 2 is 1, so 7 is odd. count++ adds 1 to count.",
    "typeof": "typeof and Number(). typeof \"5\" is string, typeof 5 is number and typeof true is boolean. Number(\"5\") gives the number 5, but Number(\"ten\") gives NaN.",
}


def T_(word, say, eg, mark=None):
    return {"word": word, "say": say, "eg": eg, "mark": mark or eg}


T = {c["word"]: c for c in [
    T_("Variable", "A named box that stores a value.", "let score = 10;", "score"),
    T_("Declare", "To make a new variable.", "let score;"),
    T_("Assign", "To put a value into a variable with <code>=</code>.", "score = 10;", "="),
    T_("let", "The word that makes a variable you can change.", "let lives = 3;", "let"),
    T_("Reassign", "To give a variable a new value.", "lives = 2;"),
    T_("const", "Makes a variable that cannot be given a new value.", "const DAYS = 7;", "const"),
    T_("TypeError", "An error from doing something not allowed with a value.", "DAYS = 8;"),
    T_("Variable name", "The word you choose to label a variable.", "let age = 13;", "age"),
    T_("camelCase", "Joined words, with a capital for each word after the first.", "let topScore = 50;", "topScore"),
    T_("Case-sensitive", "Capital and small letters count as different.", "score and Score", "Score"),
    T_("Keyword", "A word JavaScript keeps for itself, such as <code>let</code>.", "const"),
    T_("Concatenation", "Joining strings end to end with <code>+</code>.", "\"Hi \" + name", "+"),
    T_("Template string", "A string in backticks that can hold variables.", "`Hi ${name}`"),
    T_("Backtick", "The <code>`</code> mark used around a template string.", "`Hello`", "`"),
    T_("Placeholder", "A <code>${ }</code> gap that is filled with a value.", "${name}"),
    T_("Remainder", "What is left over after dividing, found with <code>%</code>.", "17 % 5", "%"),
    T_("Increment", "To add 1 to a variable, using <code>++</code>.", "score++;", "++"),
    T_("typeof", "Tells you what type a value is.", "typeof \"5\"", "typeof"),
    T_("Number()", "Changes a value, such as text, into a number.", "Number(\"5\")", "Number"),
    T_("NaN", "\"Not a Number\": the result when a number cannot be made.", "Number(\"ten\")"),
]}


def c(s):
    """`word` -> <code>word</code>."""
    bits = s.split("`")
    return "".join(f"<code>{b}</code>" if i % 2 else b for i, b in enumerate(bits))


REM = {n: [c(x) for x in pts] for n, pts in {
    1: ["A variable has a name and a value.", "`=` puts the value on the right into the name on the left.", "Use the name without quotes to get the value."],
    2: ["Write `let` once, when you make the variable.", "To change the value, use the name and `=`.", "The new value replaces the old one."],
    3: ["A `const` needs a value when you make it.", "Giving a `const` a new value causes a TypeError.", "Use `const` unless the value needs to change, then use `let`."],
    4: ["Names cannot have spaces or start with a number.", "You cannot use a keyword as a name.", "`score` and `Score` are two different names.", "Choose names that say what is stored."],
    5: ["`+` adds numbers but joins strings.", "A string `+` a number makes a string.", "Put spaces inside the quotes where you want them."],
    6: ["Put a variable or a sum inside `${ }`.", "In normal quotes, `${ }` is shown as plain text."],
    7: ["`17 % 5` is `2`.", "`n % 2` is `0` when `n` is an even whole number.", "`count++` adds 1 to `count`."],
    8: ["`typeof` gives answers such as `\"string\"` or `\"number\"`.", "Change text to a number before you do maths with it.", "`Number(\"ten\")` gives `NaN`."],
    9: ["Use `const` for fixed values and `let` for values that change.", "Clear variable names make code easier to read and fix."],
}.items()}
REM[6].insert(0, "Use backticks, not quote marks.")


# ---------- step helpers ----------
def learn(title, html, terms=(), code=None, after=None, pic=None, cheat=None, rem=None, py=None):
    if py:
        html += f'<p class="pc-python"><strong>If you know Python:</strong> {c(py)}</p>'
    s = {"type": "learn", "title": title, "html": html}
    if terms:
        s["terms"] = [T[t] for t in terms]
    if pic:
        s["image"] = img(pic[0], ALT[pic[1]])
    if code:
        s["code"] = code
    if after:
        s["after"] = "<ul>" + "".join(f"<li>{c(a)}</li>" for a in after) + "</ul>"
    if cheat:
        s["cheat"] = [{"code": a, "say": b} for a, b in cheat]
    if rem:
        s["remember"] = REM[rem]
    return s


def P(*paras):
    """Paragraphs; a paragraph ending in * has a key word card after it."""
    return "".join(f"<p>{c(p.rstrip('*'))}</p>" + ("<!--term-->" if p.endswith("*") else "") for p in paras)


def quiz(ask, options, explain, answer=0, code=None):
    s = {"type": "quiz", "ask": ask, "options": options, "answer": answer, "explain": explain}
    if code:
        s.update(predict=True, ask="Predict what the console shows. Choose your answer, then run the code to check.", code=code)
    return s


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": explain}


def task(title, html, starter, hint, checks, solution, **more):
    return {"type": "code", "title": title, "html": html, "starter": starter, "hint": hint, "checks": checks, "solution": solution, **more}


def lesson(id, title, summary, *steps):
    return {"id": id, "title": title, "summary": summary, "steps": list(steps)}


NOVAR = {"type": "no_var", "label": "Uses let or const, not var", "fail": "Use <code>let</code> or <code>const</code> instead of <code>var</code>."}

lessons = [
 lesson("what-is-a-variable", "What a Variable Is", "Store a value in a named box, then use the name to get it back.",
  learn("A labelled box",
        P("A program often needs to keep a value for later, such as a score or a name.",
          "A variable is a named box that stores a value.*",
          "Making a new variable is called declaring it. The word `let` does this.*",
          "Putting a value in the box is called assigning. The sign is `=`.*"),
        ["Variable", "Declare", "Assign"], L("let score = 10;", "console.log(score);"),
        ["Try it and press Run. The console shows `10`, not the word score.", "Change `10` to `25` and run it again."],
        ("js-var-box", "box"), [("let score = 10;", "Makes a variable called score that holds 10.")], rem=1),
  quiz("What does the = sign do in let age = 12;?", ["Puts 12 into the variable age", "Checks that age is 12", "Shows 12 in the console", "Puts the word age into 12"],
       "= assigns: the value on the right goes into the name on the left."),
  quiz("", ["Robo", "name", "\"Robo\"", "An error"], "name without quotes means: get the value in the box. The value is Robo.",
       code=L('let name = "Robo";', "console.log(name);")),
  fill("Store 5 in a variable called cats, then show it.", L("[[let]] cats [[=]] 5;", "console.log([[cats]]);"),
       ["\"cats\"", "==", "Let"], "let declares, = assigns, and the name without quotes gets the value."),
  task("Spot the bug: quotes round a name", P("This should show the value `Mars`, but it shows the word `planet`. Fix the bug."),
       L('let planet = "Mars";', 'console.log("planet");'), "Quote marks make text. Remove them from inside console.log.",
       [RUNS, shows("Mars"), code_lacks("console\\.log\\(\\s*[\"']planet[\"']", "Shows the variable, not the word", "Use the name with no quotes: <code>console.log(planet);</code>.")],
       L('let planet = "Mars";', "console.log(planet);")),
  task("Your turn: my pet", "<p>Make a variable called <code>pet</code> that holds the name of an animal. Then show it with <code>console.log(pet);</code>.</p>",
       L("// Make pet, then show it"), "Write let pet = \"cat\"; then console.log(pet); on the next line.",
       [code_has("\\blet\\s+pet\\s*=", "Makes a variable called pet with let", "Write a line like <code>let pet = \"cat\";</code>.", flags=""),
        code_has("console\\.log\\(\\s*pet\\s*\\)", "Shows pet", "Show the variable with <code>console.log(pet);</code>.", flags=""), RUNS],
       L('let pet = "cat";', "console.log(pet);"))),

 lesson("let-and-changing", "let and Changing a Value", "Give a variable a new value without writing let again.",
  learn("A value can change",
        P("`let` makes a variable that you can change.*", "Giving it a new value is called reassigning. Write the name, `=` and the new value. Do not write `let` again.*",
          "JavaScript runs from top to bottom, so the variable holds the newest value."),
        ["let", "Reassign"], L("let lives = 3;", "console.log(lives);", "lives = 2;", "console.log(lives);"),
        ["Try it and press Run. The console shows `3`, then `2`.", "Add `lives = 1;` and another console.log at the end."],
        ("js-let-change", "change"), [("lives = 2;", "Gives lives a new value.")], rem=2,
        py="you make a variable by just writing `lives = 3`. In JavaScript, write `let` the first time."),
  quiz("Which line changes the value of a variable called coins?", ["coins = 8;", "let coins = 8;", "\"coins\" = 8;", "8 = coins;"],
       "Write the name, = and the new value. let is only for making the variable."),
  quiz("", ["20", "10", "10 then 20", "points"], "points was 10, then it was given 20. Only the newest value is kept.",
       code=L("let points = 10;", "points = 20;", "console.log(points);")),
  fill("Make level hold 1, then change it to 2.", L("[[let]] level = 1;", "[[level]] = [[2]];"), ["var", "\"level\"", "=="],
       "let is used once. After that, the name alone is enough."),
  task("Spot the bug: let twice", P("This stops with an error. Press Run, read the yellow box and fix it. The console should show `8`."),
       L("let coins = 5;", "let coins = 8;", "console.log(coins);"), "Take let off the second line.",
       [RUNS, shows("8")], L("let coins = 5;", "coins = 8;", "console.log(coins);")),
  task("Your turn: level up", "<p>The player starts on level 1. Change <code>level</code> to 2 <strong>without</strong> writing let again, then show it.</p>",
       L("let level = 1;", "// Change it and show it"), "Write level = 2; then console.log(level);",
       [code_has("^\\s*level\\s*=\\s*2\\b", "Gives level the new value 2", "Add <code>level = 2;</code> on its own line.", flags="m"),
        uses("console.log", 1, "Shows the variable", "Show it with <code>console.log(level);</code>."), shows("2"), RUNS],
       L("let level = 1;", "level = 2;", "console.log(level);"))),

 lesson("const-values", "const: Values That Stay the Same", "Use const for values that must not change.",
  learn("const",
        P("`const` is short for constant. It makes a variable that cannot be given a new value.*",
          "If your code tries, JavaScript stops with a TypeError.*",
          "Use `const` for things that stay the same, such as the number of days in a week. Some coders write these names in CAPITALS."),
        ["const", "TypeError"], L("const DAYS = 7;", "console.log(DAYS);", "DAYS = 8;"),
        ["Try it and press Run. `7` is shown, then line 3 causes a TypeError.", "Delete line 3 and run it again."],
        ("js-let-const", "const"), [("const DAYS = 7;", "A value that cannot be changed.")], rem=3,
        py="Python has no `const`. A name in capitals only asks people not to change it. JavaScript's `const` stops them."),
  quiz("Which value is best stored with const?", ["The number of months in a year", "A player's score", "The lives left in a game", "A timer counting down"],
       "A year always has 12 months. The others change while a program runs."),
  quiz("", ["3, then a TypeError", "4", "3, then 4", "Nothing at all"], "Line 2 shows 3. Line 3 tries to change a const, so the program stops with a TypeError.",
       code=L("const SIDES = 3;", "console.log(SIDES);", "SIDES = 4;")),
  fill("The name stays the same but the score changes.", L('[[const]] player = "Ana";', "[[let]] score = 0;", "score = 10;"), ["var", "Const"],
       "const for the value that stays, let for the value that changes."),
  task("Spot the bug: the wrong word", P("This should show `5` then `6`. Run it, read the yellow box and fix line 1."),
       L("const apples = 5;", "console.log(apples);", "apples = 6;", "console.log(apples);"), "apples needs to change, so it should not be a const.",
       [RUNS, shows("5", "6"), NOVAR], L("let apples = 5;", "console.log(apples);", "apples = 6;", "console.log(apples);")),
  task("Your turn: my birth month", "<p>Make a <code>const</code> called <code>MONTH</code> that holds the month you were born, as a string. Show it.</p>",
       L("// Make MONTH, then show it"), "Write const MONTH = \"May\"; then console.log(MONTH);",
       [code_has("\\bconst\\s+MONTH\\s*=\\s*[\"'`]", "Makes a const called MONTH with a string", "Write a line like <code>const MONTH = \"May\";</code>.", flags=""),
        code_has("console\\.log\\(\\s*MONTH\\s*\\)", "Shows MONTH", "Add <code>console.log(MONTH);</code>.", flags=""), RUNS],
       L('const MONTH = "May";', "console.log(MONTH);"))),

 lesson("naming-variables", "Naming Rules and camelCase", "Choose names that JavaScript accepts and people understand.",
  learn("The rules",
        P("The word you choose for a variable is its name. Good names say what is stored.*",
          "A name can use letters, digits, `_` and `$`. It cannot start with a digit or have a space.",
          "JavaScript keeps some words for itself, such as `let` and `const`. These are keywords.*"),
        ["Variable name", "Keyword"], L("let age = 13;", "let player2 = \"Ana\";", "console.log(age);", "console.log(player2);"),
        ["Try it and press Run.", "Change `player2` to `2player` on both lines and run it to see the error."],
        ("js-names", "names"), [("player2", "A digit is fine, but not first.")]),
  learn("camelCase",
        P("For two words, coders use camelCase: no space, and a capital for each word after the first, like `topScore`.*",
          "JavaScript is case-sensitive, so `score` and `Score` are two different names.*"),
        ["camelCase", "Case-sensitive"], L("let topScore = 50;", "console.log(topScore);"),
        ["Try it and press Run.", "Change the second line to `topscore` and run it again. Read the error."],
        None, [("topScore", "camelCase: two words joined.")], rem=4,
        py="you may write `top_score`. JavaScript coders usually write `topScore`."),
  quiz("Which name is allowed?", ["myAge", "my age", "2cool", "const"], "myAge has no space, does not start with a digit and is not a keyword."),
  quiz("Which name is written in camelCase?", ["highScore", "Highscore", "high_score", "HIGHSCORE"], "camelCase starts small, and each new word starts with a capital."),
  quiz("", ["A ReferenceError", "7", "Goals", "goals"], "goals and Goals are different names, and Goals was never made.",
       code=L("let goals = 7;", "console.log(Goals);")),
  fill("Complete the camelCase name for 'first name'.", L("let [[firstName]] = \"Lee\";", "console.log([[firstName]]);"), ["firstname", "first name", "FirstName"],
       "The first word is all small letters, and the next starts with a capital."),
  task("Spot the bug: a space in a name", P("This stops with an error. Fix the name using camelCase, so the console shows `90`."),
       L("let best time = 90;", "console.log(best time);"), "Join the words as bestTime on both lines.",
       [RUNS, shows("90"), code_has("\\bbestTime\\b", "Uses the name bestTime", "Call the variable <code>bestTime</code>.", flags="")],
       L("let bestTime = 90;", "console.log(bestTime);")),
  task("Your turn: favourite food", "<p>Store your favourite food in a variable with the camelCase name <code>favouriteFood</code>, then show it.</p>",
       L("// favourite food"), "Write let favouriteFood = \"pasta\"; then console.log(favouriteFood);",
       [code_has("\\b(let|const)\\s+favou?riteFood\\s*=", "Makes favouriteFood", "Write a line like <code>let favouriteFood = \"pasta\";</code>.", flags=""),
        code_has("console\\.log\\(\\s*favou?riteFood\\s*\\)", "Shows favouriteFood", "Add <code>console.log(favouriteFood);</code>.", flags=""), RUNS],
       L('let favouriteFood = "pasta";', "console.log(favouriteFood);"))),

 lesson("joining-text", "Joining Text with +", "Build sentences from strings and variables.",
  learn("Concatenation",
        P("With numbers, `+` adds. With strings, `+` joins them end to end. This is called concatenation.*",
          "`+` adds no spaces for you. Put a space inside the quotes."),
        ["Concatenation"], L('let name = "Sam";', 'console.log("Hi " + name);'),
        ["Try it and press Run. The console shows `Hi Sam`.", "Remove the space after Hi and run it again."],
        ("js-join", "join"), [("\"Hi \" + name", "Joins text and a variable.")], rem=5),
  quiz("What does \"Sun\" + \"day\" make?", ["Sunday", "Sun day", "Sun+day", "An error"], "+ joins the strings with no space between them."),
  quiz("", ["53", "8", "5 3", "An error"], "\"5\" is a string, so + joins 3 on to it: 53.", code=L('console.log("5" + 3);')),
  fill("Show Hello Kim, with a space.", L('let who = "Kim";', 'console.log([["Hello "]] [[+]] [[who]]);'), ["\"Hello\"", "\"who\"", "&"],
       "The space goes inside the quotes, and who has no quotes."),
  task("Spot the bug: words stuck together", P("This shows `I likeTea`. Fix it so it shows `I like Tea`."),
       L('let tea = "Tea";', 'console.log("I like" + tea);'), "Add a space inside the quotes, after like.",
       [RUNS, shows("I like Tea"), uses("console.log", 1, "Uses console.log", "Show the sentence with <code>console.log</code>.")],
       L('let tea = "Tea";', 'console.log("I like " + tea);')),
  task("Your turn: full name", "<p>Join <code>first</code> and <code>last</code> with a space between them. The console should show <code>Ada Lovelace</code>.</p>",
       L('let first = "Ada";', 'let last = "Lovelace";', "// Show the full name"), "Write let full = first + \" \" + last; then console.log(full);",
       [code_has("first\\s*\\+|\\+\\s*first", "Joins the variables with +", "Use <code>+</code> with <code>first</code> and <code>last</code>.", flags=""),
        shows("Ada Lovelace"), RUNS],
       L('let first = "Ada";', 'let last = "Lovelace";', 'let full = first + " " + last;', "console.log(full);"))),

 lesson("template-strings", "Template Strings", "Put variables and sums inside a string with backticks and ${ }.",
  learn("Backticks and ${ }",
        P("A template string is an easier way to build a sentence.*",
          "It goes inside backticks, not quote marks. Look for the backtick key at the top left of many keyboards. On a phone, hold the quote key or look in the symbols.*",
          "Inside it, `${ }` is a gap. JavaScript fills it with the value of a variable or a sum.*"),
        ["Template string", "Backtick", "Placeholder"], L('let name = "Sam";', "console.log(`Hi ${name}!`);", "console.log(`Sum: ${2 + 3}`);"),
        ["Try it and press Run. The console shows `Hi Sam!` and `Sum: 5`.", "Change the name and run it again."],
        ("js-template", "template"), [("`Hi ${name}`", "A template string with a variable.")], rem=6,
        py="this is like an f-string: `f\"Hi {name}\"`. JavaScript uses backticks and `${ }`."),
  quiz("Which marks go round a template string?", ["Backticks `", "Double quotes \"", "Round brackets ( )", "Curly brackets { }"],
       "Only backticks make a template string."),
  quiz("", ["Age: ${age}", "Age: 12", "12", "An error"], "Normal quote marks do not fill the gap, so it is shown as plain text.",
       code=L("let age = 12;", 'console.log("Age: ${age}");')),
  fill("Show Level 4 using a template string.", L("let level = 4;", "console.log([[`]]Level [[${level}]][[`]]);"), ["\"", "{level}", "'"],
       "Backticks go at both ends, and the gap is ${ }."),
  task("Spot the bug: wrong quote marks", P("This should show `2 dogs`. Fix the bug."),
       L("let dogs = 2;", 'console.log("${dogs} dogs");'), "Change both double quotes to backticks.",
       [RUNS, shows("2 dogs"), uses("template", 1, "Uses a template string", "Put the sentence inside backticks.")],
       L("let dogs = 2;", "console.log(`${dogs} dogs`);")),
  task("Your turn: ticket", "<p>Use a <strong>template string</strong> and the two variables to show <code>Seat 7C</code>.</p>",
       L("let seat = 7;", 'let row = "C";', "// Show the ticket"), "Write let t = `Seat ${seat}${row}`; then console.log(t);",
       [uses("template", 1, "Uses a template string", "Put the sentence inside backticks."),
        code_has("\\$\\{\\s*seat\\s*\\}[^`]*\\$\\{\\s*row\\s*\\}", "Uses both variables in gaps", "Use <code>${seat}</code> and <code>${row}</code>.", flags=""),
        shows("Seat 7C"), RUNS],
       L("let seat = 7;", 'let row = "C";', "let t = `Seat ${seat}${row}`;", "console.log(t);"))),

 lesson("maths-with-variables", "Maths with Variables, % and ++", "Do sums with variables, find remainders and add 1.",
  learn("Sums with variables",
        P("A variable can be used in a sum, and the answer can go into another variable."),
        (), L("let price = 4;", "let count = 3;", "let total = price * count;", "console.log(total);"),
        ["Try it and press Run. The console shows `12`.", "Change `count` to 5 and run it again."],
        None, [("total = price * count;", "Stores the answer of a sum.")]),
  learn("% and ++",
        P("`%` gives the remainder: what is left over after dividing.*", "`++` adds 1 to a variable. This is called incrementing.*"),
        ["Remainder", "Increment"], L("console.log(17 % 5);", "let score = 4;", "score++;", "console.log(score);"),
        ["Try it and press Run. The console shows `2`, then `5`.", "Try `10 % 2` and `11 % 2`."],
        ("js-remainder", "remainder"), [("17 % 5", "Remainder: 2."), ("score++;", "Adds 1 to score.")], rem=7),
  quiz("What is 14 % 4?", ["2", "3", "3.5", "4"], "4 goes into 14 three times, making 12. There are 2 left over."),
  quiz("", ["8", "7", "6", "71"], "n starts at 6 and ++ is used twice, so it becomes 8.", code=L("let n = 6;", "n++;", "n++;", "console.log(n);")),
  fill("Share 20 sweets between 6 people and find how many are left.", L("let sweets = 20;", "let left = sweets [[%]] 6;", "console.log([[left]]);"), ["/", "-", "\"left\""],
       "% gives what is left over: 2."),
  task("Spot the bug: minus, not remainder", P("23 eggs go in boxes of 6. This should show how many eggs are left over."),
       L("let eggs = 23;", "console.log(eggs - 6);"), "Use % to find the remainder.",
       [shows("5"), code_has("eggs\\s*%\\s*6", "Finds the remainder with %", "Write <code>eggs % 6</code>.", flags=""), RUNS],
       L("let eggs = 23;", "console.log(eggs % 6);")),
  task("Your turn: cinema", "<p>Tickets cost 6 and 4 friends go. Store the answer of <code>ticket * friends</code> in <code>total</code> and show it.</p>",
       L("let ticket = 6;", "let friends = 4;", "// Work out the total"), "Write let total = ticket * friends; then console.log(total);",
       [code_has("total\\s*=\\s*(ticket\\s*\\*\\s*friends|friends\\s*\\*\\s*ticket)", "Stores the sum in total", "Write <code>let total = ticket * friends;</code>.", flags=""),
        shows("24"), RUNS],
       L("let ticket = 6;", "let friends = 4;", "let total = ticket * friends;", "console.log(total);"))),

 lesson("typeof-and-number", "typeof and Number()", "Check the type of a value and change text into a number.",
  learn("typeof",
        P("`typeof` tells you what type a value is, such as `string` or `number`.*",
          "`true` and `false` have the type `boolean`. You will use them in Section 3."),
        ["typeof"], L('console.log(typeof "5");', "console.log(typeof 5);", "console.log(typeof true);"),
        ["Try it and press Run. The console shows `string`, `number` and `boolean`."],
        None, [("typeof \"5\"", "Gives string.")]),
  learn("Number()",
        P("Text such as `\"5\"` joins instead of adding. `Number()` changes it into a number.*",
          "If it cannot, you get `NaN`, which means Not a Number.*"),
        ["Number()", "NaN"], L('let text = "5";', "console.log(text + 2);", "console.log(Number(text) + 2);", 'console.log(Number("ten"));'),
        ["Try it and press Run. The console shows `52`, `7` and `NaN`."],
        ("js-typeof", "typeof"), [("Number(\"5\")", "Text to number.")], rem=8,
        py="`typeof` is like `type()`, and `Number()` is like `int()` or `float()`."),
  quiz("What does typeof \"42\" give?", ["string", "number", "boolean", "42"], "The quote marks make it text, even though it has digits."),
  quiz("", ["10", "55", "NaN", "An error"], "Number() changes \"5\" into 5 first, so 5 + 5 is 10.", code=L('let a = "5";', "console.log(Number(a) + 5);")),
  fill("Add 1 to the age stored as text.", L('let age = "12";', "let n = [[Number]](age);", "console.log(n [[+]] 1);"), ["typeof", "number", "-"],
       "Number() makes 12 from \"12\", so + adds."),
  task("Spot the bug: joined, not added", P("This should show `30`, but it shows `1020`. Fix it with `Number()`."),
       L('let a = "10";', 'let b = "20";', "console.log(a + b);"), "Make let x = Number(a); and let y = Number(b); then show x + y.",
       [shows("30"), uses("Number", 2, "Uses Number() on both", "Use <code>Number(a)</code> and <code>Number(b)</code>."), RUNS],
       L('let a = "10";', 'let b = "20";', "let x = Number(a);", "let y = Number(b);", "console.log(x + y);")),
  task("Your turn: next year", "<p><code>year</code> is stored as text. Change it with <code>Number()</code>, add 1 and show the answer.</p>",
       L('let year = "2030";', "// Show the next year"), "Write console.log(Number(year) + 1);",
       [uses("Number", 1, "Uses Number()", "Use <code>Number(year)</code>."), shows("2031"), RUNS],
       L('let year = "2030";', "console.log(Number(year) + 1);"))),

 lesson("section-2-quiz-and-project", "Section 2 Quiz and Project", "Check what you know about variables, then build a Pocket money planner.",
  learn("Section 2 review", "<p>Time to check what you have learned in Section 2.</p><ol><li>Answer six quiz questions.</li><li>Fill in the gaps in one piece of code.</li><li>Build the section project: Pocket money planner.</li></ol>",
        pic=("js-let-const", "const"), rem=9),
  quiz("True or false? You write let again each time you change a variable.", ["True", "False"], "let makes the variable once. After that, use the name and =.", answer=1),
  quiz("Which line makes a value that cannot be changed?", ["const WEEKS = 52;", "let weeks = 52;", "weeks = 52;", "typeof 52;"], "const stops the value being changed."),
  quiz("Which name is allowed?", ["totalCost", "total cost", "1total", "let"], "No spaces, no digit first and no keywords."),
  quiz("", ["I am 9", "I am ${age}", "I am age", "9"], "Backticks fill the gap with the value.", code=L("let age = 9;", "console.log(`I am ${age}`);")),
  quiz("What is 9 % 3?", ["0", "3", "1", "6"], "3 goes into 9 exactly, so nothing is left."),
  quiz("", ["22", "4", "NaN", "An error"], "Both are strings, so + joins them.", code=L('console.log("2" + "2");')),
  fill("Save 3 each week and count the weeks.", L("[[const]] SAVE = 3;", "[[let]] weeks = 4;", "weeks[[++]];", "console.log(SAVE [[*]] weeks);"), ["var", "--", "%"],
       "const stays, let changes, ++ adds 1 and * multiplies."),
  task("Project: Pocket money planner", "<p>Plan how much money you can save.</p><ul><li>Keep your weekly pocket money in a <code>const</code>.</li><li>Keep your weekly spending in a <code>let</code>.</li>"
       "<li>Work out what you save each week.</li><li>Work out what you save in 4 weeks.</li><li>Show at least two lines, using a <strong>template string</strong>.</li></ul>"
       "<p><strong>Extra challenge:</strong> use <code>%</code> to find the money left after buying things that cost 7 each.</p>",
       L("// Pocket money planner", "const money = 10;"), "Add let spend = 4; then let save = money - spend; then console.log(`Week: ${save}`); then do the same with let all = save * 4;",
       [uses("const", 1, "Uses const", "Keep your pocket money in a <code>const</code>."), uses("let", 1, "Uses let", "Keep your spending in a <code>let</code>."),
        code_has("[A-Za-z_$][\\w$]*\\s*-\\s*[A-Za-z_$]", "Works out the savings with -", "Take your spending away from your money, using the variable names."),
        code_has("\\*\\s*4\\b|\\b4\\s*\\*", "Works out 4 weeks", "Multiply your weekly saving by 4."),
        uses("template", 1, "Uses a template string", "Show a sentence inside backticks with <code>${ }</code>."),
        lines_min(2, "The console shows at least two lines", "Show the weekly saving and the 4 week total."), NOVAR, RUNS],
       L("// Pocket money planner", "const money = 10;", "let spend = 4;", "let save = money - spend;", "console.log(`Week: ${save}`);", "let all = save * 4;", "console.log(`In 4: ${all}`);"),
       project=True)),
]

if __name__ == "__main__":
    for l in lessons:
        for s in l["steps"]:
            for key in ("code", "starter", "solution"):
                for line in s.get(key) or []:
                    if len(line) > MAX:
                        print("LONG", l["id"], key, repr(line))
    json.dump({"lessons": lessons}, open(JC / "section-2.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "section-2.json", "a").write("\n")
    print("lessons", len(lessons))
