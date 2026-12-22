"""Builds content/js-course/notes-2.json (JavaScript Basic Section 2 notes; key word cards, alt text and Remember points come from
make_js_section2.py). Run: python3 scripts/make_js_notes2.py"""
import json

from make_js_section2 import T, ALT, REM, JC, MAX, L, c


def P(s):
    return f"<p>{c(s)}</p>"


def task(level, title, text, starter, solution, *explain):
    return {"level": level, "title": title, "task": P(text), "starter": starter, "solution": solution,
            "explain": '<ul class="pc-points">' + "".join(f"<li>{c(e)}</li>" for e in explain) + "</ul>"}


def concept(n, id, title, intro, terms, steps, image, ex, mistakes, practice):
    name, key = image
    ex_title, ex_intro, code, explain = ex
    return {"id": id, "lesson": id, "title": title, "intro": P(intro),
            "terms": [{"term": T[t]["word"], "say": T[t]["say"]} for t in terms],
            "steps": [c(s) for s in steps], "images": [{"src": f"js-course/{name}.svg", "alt": ALT[key]}],
            "example": {"title": ex_title, "intro": P(ex_intro), "code": code, "explain": explain},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "remember": REM[n], "practice": practice}


concepts = [
 concept(1, "what-is-a-variable", "What a variable is",
  "A variable is a named box that stores a value. `let` declares it (makes it), and `=` assigns it (puts a value in). Use the name, without quotes, to get the value back.",
  ["Variable", "Declare", "Assign"], ["Write `let`.", "Write the name of the variable.", "Write `=` and the value.", "End with a semicolon.", "Use the name to get the value."],
  ("js-var-box", "box"), ("a name and a score", "Press Try it and Run. Then change the values.",
   L('let name = "Robo";', "let score = 10;", "console.log(name);", "console.log(score);"), ["name holds a string.", "score holds a number."]),
  [('console.log("score");', "Quotes make it text, so the word score is shown.", "console.log(score);"),
   ("10 = score;", "The name goes on the left of =.", "score = 10;")],
  [task("Easy", "One box", "Make a variable called `colour` holding `blue` and show it.", L("// Make colour"), L('let colour = "blue";', "console.log(colour);"), "The value is a string, so it needs quotes."),
   task("Medium", "Two boxes", "Make `animal` and `legs`, then show both.", L("// animal and legs"), L('let animal = "cat";', "let legs = 4;", "console.log(animal);", "console.log(legs);"), "A number needs no quotes."),
   task("Challenge", "Declare, then assign", "Declare `city` first. Assign it on the next line, then show it.", L("// Declare, assign, show"), L("let city;", 'city = "Macau";', "console.log(city);"), "`let city;` makes an empty box.")]),

 concept(2, "let-and-changing", "let and changing a value",
  "`let` makes a variable that you can change. Giving it a new value is called reassigning: write the name, `=` and the new value, without `let`.",
  ["let", "Reassign"], ["Make the variable once with `let`.", "To change it, write the name, `=` and the new value.", "Do not write `let` again.", "Show it to check."],
  ("js-let-change", "change"), ("losing a life", "Press Run and follow the value down the program.",
   L("let lives = 3;", "console.log(lives);", "lives = 2;", "console.log(lives);"), ["The first line shows 3.", "After reassigning, it shows 2."]),
  [("let lives = 3;\nlet lives = 2;", "A name can only be declared once.", "let lives = 3;\nlives = 2;"),
   ("console.log(lives);\nlet lives = 3;", "The variable is used before it is made.", "let lives = 3;\nconsole.log(lives);")],
  [task("Easy", "New score", "Change `score` to 5, then show it.", L("let score = 0;"), L("let score = 0;", "score = 5;", "console.log(score);"), "No `let` on the second line."),
   task("Medium", "Weather", "Show the weather, change it, then show it again.", L('let sky = "sunny";'), L('let sky = "sunny";', "console.log(sky);", 'sky = "rainy";', "console.log(sky);"), "Each console.log shows the value at that moment."),
   task("Challenge", "Add ten", "Change `coins` to its old value plus 10, then show it.", L("let coins = 15;"), L("let coins = 15;", "coins = coins + 10;", "console.log(coins);"), "The right side is worked out first: 15 + 10.")]),

 concept(3, "const-values", "const",
  "`const` makes a variable that cannot be given a new value. If the code tries, it stops with a TypeError. A `const` needs its value straight away.",
  ["const", "TypeError"], ["Ask: will this value ever change?", "If not, use `const`.", "Give it a value on the same line.", "If it must change, use `let`."],
  ("js-let-const", "const"), ("a fixed number", "Press Run. Then add `DAYS = 8;` at the end and read the error.",
   L("const DAYS = 7;", "let week = 1;", "week = 2;", "console.log(week * DAYS);"), ["DAYS never changes.", "week changes, so it uses let."]),
  [("const DAYS = 7;\nDAYS = 8;", "A const cannot be given a new value.", "let days = 7;\ndays = 8;"),
   ("const DAYS;", "A const needs a value when it is made.", "const DAYS = 7;")],
  [task("Easy", "Hours", "Store 24 in a const called `HOURS` and show it.", L("// HOURS"), L("const HOURS = 24;", "console.log(HOURS);"), "A day always has 24 hours."),
   task("Medium", "Fix it", "Fix the code so it shows 2.", L("const level = 1;", "level = 2;", "console.log(level);"), L("let level = 1;", "level = 2;", "console.log(level);"), "level changes, so it needs `let`."),
   task("Challenge", "Both kinds", "Make a const `PRICE` of 3 and a let `count` of 1. Change count to 4 and show the cost.", L("// PRICE and count"), L("const PRICE = 3;", "let count = 1;", "count = 4;", "console.log(PRICE * count);"), "3 * 4 is 12.")]),

 concept(4, "naming-variables", "Naming rules and camelCase",
  "A variable name can use letters, digits, `_` and `$`. It cannot have spaces, start with a digit or be a keyword. For two words, use camelCase. JavaScript is case-sensitive.",
  ["Variable name", "Keyword", "camelCase", "Case-sensitive"], ["Pick words that say what is stored.", "Start with a small letter.", "Join extra words, each with a capital.", "Spell it the same way every time."],
  ("js-names", "names"), ("clear names", "Press Run. Which names are camelCase?",
   L('let firstName = "Ana";', "let player2Score = 40;", "console.log(firstName);", "console.log(player2Score);"), ["Both names use camelCase.", "A digit is fine inside a name."]),
  [("let my score = 5;", "Names cannot have spaces.", "let myScore = 5;"),
   ("let 2nd = \"Bo\";", "A name cannot start with a digit.", "let second = \"Bo\";"),
   ("let topScore = 9;\nconsole.log(topscore);", "Capital letters matter.", "console.log(topScore);")],
  [task("Easy", "camelCase", "Store 13 in a variable for 'my age' and show it.", L("// my age"), L("let myAge = 13;", "console.log(myAge);"), "The A is a capital."),
   task("Medium", "Better name", "Rename `x` to a name that says what it stores.", L("let x = 90;", "console.log(x);"), L("let testScore = 90;", "console.log(testScore);"), "Change the name on both lines."),
   task("Challenge", "Three bugs", "Fix the names so both values are shown.", L("let top score = 8;", 'let 1st = "Al";', "console.log(topScore);", "console.log(First);"), L("let topScore = 8;", 'let first = "Al";', "console.log(topScore);", "console.log(first);"), "No spaces, no digit first, and the same capitals.")]),

 concept(5, "joining-text", "Joining text with +",
  "With strings, `+` joins them end to end. This is called concatenation. It adds no spaces, so put them inside the quotes.",
  ["Concatenation"], ["Write the first piece of text in quotes.", "Add `+`.", "Add the variable or next string.", "Put spaces inside the quotes."],
  ("js-join", "join"), ("a greeting", "Press Run, then change the name.",
   L('let name = "Sam";', 'console.log("Hi " + name);'), ["Two pieces are joined.", "The space is inside \"Hi \"."]),
  [('console.log("Hi" + name);', "There is no space, so the words stick together.", 'console.log("Hi " + name);'),
   ('console.log("name");', "In quotes it is just the word name.", "console.log(name);")],
  [task("Easy", "Join two", "Join `Snow` and `ball`.", L("// Snowball"), L('console.log("Snow" + "ball");'), "No space is wanted here."),
   task("Medium", "A sentence", "Show `I love music` using the variable.", L('let fun = "music";'), L('let fun = "music";', 'console.log("I love " + fun);'), "Keep the space after love."),
   task("Challenge", "Number and text", "Show `Room 12`.", L("let room = 12;"), L("let room = 12;", 'console.log("Room " + room);'), "A string + a number makes a string.")]),

 concept(6, "template-strings", "Template strings",
  "A template string goes inside backticks. A `${ }` gap inside it is filled with the value of a variable or a sum.",
  ["Template string", "Backtick", "Placeholder"], ["Type a backtick at the start and the end.", "Write the sentence.", "Where a value goes, write `${ }`.", "Put the variable or sum inside."],
  ("js-template", "template"), ("a score line", "Press Run, then change the values.",
   L('let who = "Mia";', "let score = 8;", "console.log(`${who} ${score}`);"), ["Both gaps are filled.", "The space between is kept."]),
  [('console.log("Hi ${name}");', "Normal quotes do not fill the gap.", "console.log(`Hi ${name}`);"),
   ("console.log(`Hi {name}`);", "The $ is missing.", "console.log(`Hi ${name}`);")],
  [task("Easy", "Hello", "Show `Hello Zoe` with a template string.", L('let who = "Zoe";'), L('let who = "Zoe";', "console.log(`Hello ${who}`);"), "Use backticks."),
   task("Medium", "A sum inside", "Show `Sum: 15` with the sum inside the gap.", L("let a = 7;", "let b = 8;"), L("let a = 7;", "let b = 8;", "console.log(`Sum: ${a + b}`);"), "A gap can hold a sum."),
   task("Challenge", "Rewrite", "Change the joined line into a template string.", L("let n = 3;", 'console.log(n + " cats");'), L("let n = 3;", "console.log(`${n} cats`);"), "No + is needed.")]),

 concept(7, "maths-with-variables", "Maths with variables, % and ++",
  "Variables can be used in sums. `%` gives the remainder, which is what is left after dividing. `++` adds 1 to a variable.",
  ["Remainder", "Increment"], ["Store the numbers in variables.", "Do the sum using the names.", "Use `%` to find what is left over.", "Use `++` to count up by 1."],
  ("js-remainder", "remainder"), ("sharing", "Press Run. Change the number of friends.",
   L("let sweets = 17;", "let friends = 5;", "console.log(sweets % friends);"), ["Each friend gets 3.", "2 sweets are left over."]),
  [("let half = 10 % 2;", "% is not divide. It gives the remainder, 0.", "let half = 10 / 2;"),
   ("const count = 0;\ncount++;", "++ changes the value, so use let.", "let count = 0;\ncount++;")],
  [task("Easy", "Remainder", "Show what is left when 25 is divided by 4.", L("// 25 and 4"), L("console.log(25 % 4);"), "4 goes in 6 times, with 1 left."),
   task("Medium", "Count up", "Add 1 to `visits` twice and show it.", L("let visits = 0;"), L("let visits = 0;", "visits++;", "visits++;", "console.log(visits);"), "The answer is 2."),
   task("Challenge", "Weeks", "Show the whole weeks and spare days in 30 days.", L("let days = 30;"), L("let days = 30;", "let spare = days % 7;", "console.log(spare);", "let full = days - spare;", "console.log(full / 7);"), "2 days are spare, and 28 / 7 is 4 weeks.")]),

 concept(8, "typeof-and-number", "typeof and Number()",
  "`typeof` tells you the type of a value: `string`, `number` or `boolean` (true or false). `Number()` changes text into a number. If it cannot, you get `NaN`, which means Not a Number.",
  ["typeof", "Number()", "NaN"], ["Check the type with `typeof`.", "If a number is stored as text, use `Number()`.", "Then do the maths.", "If you see `NaN`, check the text."],
  ("js-typeof", "typeof"), ("join or add?", "Press Run and compare the two answers.",
   L('let age = "12";', "console.log(typeof age);", "console.log(age + 1);", "console.log(Number(age) + 1);"), ["age is a string.", "Joining gives 121.", "Adding gives 13."]),
  [('console.log("4" + 4);', "\"4\" is text, so it joins: 44.", 'console.log(Number("4") + 4);'),
   ('Number("four")', "Number() cannot read words, so it gives NaN.", 'Number("4")')],
  [task("Easy", "Which type?", "Show the type of `\"cat\"` and of `9`.", L("// Two types"), L('console.log(typeof "cat");', "console.log(typeof 9);"), "string, then number."),
   task("Medium", "Double it", "Double the number stored as text.", L('let text = "8";'), L('let text = "8";', "console.log(Number(text) * 2);"), "The answer is 16."),
   task("Challenge", "Check it", "Change `price` to a number, then show its type and the price plus 1.", L('let price = "5";'), L('let price = "5";', "let n = Number(price);", "console.log(typeof n);", "console.log(n + 1);"), "number, then 6.")]),
]

notes = {"title": "Section 2 notes: Variables",
         "summary": "Step-by-step notes for Section 2: variables, let and const, naming and camelCase, joining text, template strings, maths with % and ++, typeof and Number().",
         "concepts": concepts}

if __name__ == "__main__":
    for k in concepts:
        for b in [k["example"]["code"]] + [t[x] for t in k["practice"] for x in ("starter", "solution")]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", k["id"], repr(line))
    json.dump(notes, open(JC / "notes-2.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "notes-2.json", "a").write("\n")
    print("concepts", len(concepts))
