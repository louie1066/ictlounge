"""Builds content/js-course/notes-3.json (JavaScript Basic Section 3 notes; key word cards, alt text and Remember points come from
make_js_section3.py). Run: python3 scripts/make_js_notes3.py"""
import json

import make_js_notes2 as n2
from make_js_section3 import T, ALT, REM, JC, MAX, L, c

n2.T, n2.ALT, n2.REM, n2.c = T, ALT, REM, c   # concept() and task() from Section 2, with this section's cards and safe c()
task = n2.task


def concept(*args):
    """As Section 2; the "why" of each mistake and the example points may hold < > & and `code`."""
    k = n2.concept(*args)
    for m in k["mistakes"]:
        m["why"] = c(m["why"])
    return k


concepts = [
 concept(1, "true-or-false", "True or false",
  "A comparison looks at two values and gives a boolean: `true` or `false`. Use `===` for equal and `!==` for not equal. `>`, `<`, `>=` and `<=` compare sizes.",
  ["Boolean", "Comparison", "Strictly equal", "Not equal"], ["Write the first value.", "Choose the comparison sign.", "Write the second value.", "Read the answer: `true` or `false`."],
  ("js-compare", "compare"), ("checking a score", "Press Run. Then change the score.",
   L("let score = 50;", "console.log(score > 50);", "console.log(score >= 50);", "console.log(score === 50);"), ["50 is not more than 50, so the first is false.", "The other two are true."]),
  [("console.log(score = 50);", "One = stores a value. It does not compare.", "console.log(score === 50);"),
   ("console.log(5 => 3);", "The = goes after the >.", "console.log(5 >= 3);")],
  [task("Easy", "Less than", "Show whether 4 is less than 9.", L("// 4 and 9"), L("console.log(4 < 9);"), "The answer is `true`."),
   task("Medium", "Not zero", "Show whether `lives` is not 0.", L("let lives = 0;"), L("let lives = 0;", "console.log(lives !== 0);"), "lives is 0, so the answer is `false`."),
   task("Challenge", "Text and number", "Change `text` to a number, then show whether it is equal to 8.", L('let text = "8";'), L('let text = "8";', "let n = Number(text);", "console.log(n === 8);"), "Without `Number()` the answer would be `false`.")]),

 concept(2, "if-statement", "if",
  "An `if` statement runs a block of code only when its condition is true. If the condition is false, the block is skipped.",
  ["if statement", "Condition", "Code block", "Indentation"], ["Write `if`.", "Put the condition in round brackets.", "Open the block with `{`.", "Indent each line inside by two spaces.", "Close the block with `}`."],
  ("js-if-flow", "if"), ("a cold day", "Press Run. Then change the temperature to 25.",
   L("let temp = 5;", "if (temp < 10) {", '  console.log("Wear a coat");', "}", 'console.log("Go out");'), ["5 is less than 10, so the block runs.", "The last line always runs."]),
  [('if (temp < 10); {\n  console.log("Cold");\n}', "The semicolon ends the if, so the block always runs.", 'if (temp < 10) {\n  console.log("Cold");\n}'),
   ('if temp < 10 {\n  console.log("Cold");\n}', "The condition needs round brackets.", 'if (temp < 10) {\n  console.log("Cold");\n}')],
  [task("Easy", "Full marks", "If `mark` is equal to 10, show `Full marks`.", L("let mark = 10;"), L("let mark = 10;", "if (mark === 10) {", '  console.log("Full marks");', "}"), "Use `===` to test if two values are equal."),
   task("Medium", "Bonus", "If `score` is more than 100, add 50 to it. Then show the score.", L("let score = 120;"), L("let score = 120;", "if (score > 100) {", "  score = score + 50;", "}", "console.log(score);"), "The last line is outside the block. The answer is 170."),
   task("Challenge", "Two checks", "Show `Even` if `n` is even. Then show `Big` if it is more than 50.", L("let n = 64;"), L("let n = 64;", "if (n % 2 === 0) {", '  console.log("Even");', "}", "if (n > 50) {", '  console.log("Big");', "}"), "Two separate `if` statements can both run.")]),

 concept(3, "if-else", "if ... else",
  "`else` gives a second path. If the condition is true, the first block runs. If it is false, the else block runs. `--` takes 1 away from a variable.",
  ["else", "Decrement"], ["Write the `if` and its block.", "After the `}`, write `else {`.", "Write the code for when the condition is false.", "Close it with `}`."],
  ("js-if-else", "else"), ("a password check", "Press Run. Then change the guess to `cat`.",
   L('let guess = "dog";', 'if (guess === "cat") {', '  console.log("Welcome");', "} else {", '  console.log("Wrong word");', "}"), ["The guess is not cat, so else runs.", "Only one message is shown."]),
  [('} else (n < 5) {', "else has no condition of its own.", "} else {"),
   ("const lives = 3;\nlives--;", "-- changes the value, so use let.", "let lives = 3;\nlives--;")],
  [task("Easy", "Day or night", "Show `Morning` if `hour` is less than 12, or `Afternoon` if not.", L("let hour = 15;"), L("let hour = 15;", "if (hour < 12) {", '  console.log("Morning");', "} else {", '  console.log("Afternoon");', "}"), "15 is not less than 12, so else runs."),
   task("Medium", "Buy a drink", "A drink costs 3. If you have enough coins, take 3 away and show what is left. If not, show `Not enough`.", L("let coins = 5;"), L("let coins = 5;", "if (coins >= 3) {", "  coins = coins - 3;", "  console.log(coins);", "} else {", '  console.log("Not enough");', "}"), "Use `>=`, because exactly 3 is enough."),
   task("Challenge", "Lose a life", "If `answer` is 12, add 1 to `score`. If not, take 1 from `lives`. Show both at the end.", L("let answer = 10;", "let score = 0;", "let lives = 3;"), L("let answer = 10;", "let score = 0;", "let lives = 3;", "if (answer === 12) {", "  score++;", "} else {", "  lives--;", "}", "console.log(score);", "console.log(lives);"), "The console shows 0, then 2.")]),

 concept(4, "else-if-chains", "else if chains",
  "An else if chain chooses between three or more paths. JavaScript checks each condition from top to bottom and stops at the first one that is true.",
  ["else if", "Chain"], ["Start with `if` and the first condition.", "Add `else if ( )` for each extra condition.", "With `>=`, put the highest number first.", "End with `else` for everything that is left."],
  ("js-else-if", "chain"), ("traffic lights", "Press Run. Then try `green` and `amber`.",
   L('let light = "red";', 'if (light === "green") {', '  console.log("Go");', '} else if (light === "red") {', '  console.log("Stop");', "} else {", '  console.log("Wait");', "}"), ["The first test is false.", "The second is true, so Stop is shown."]),
  [('if (m >= 50) {\n  console.log("Pass");\n} else if (m >= 80) {\n  console.log("Top");\n}', "80 is also more than 50, so Top is never shown.", 'if (m >= 80) {\n  console.log("Top");\n} else if (m >= 50) {\n  console.log("Pass");\n}'),
   ("} elseif (m >= 50) {", "else if is two words.", "} else if (m >= 50) {")],
  [task("Easy", "Three sizes", "Show `Small` under 10, `Medium` under 20, or `Large`.", L("let size = 14;"), L("let size = 14;", "if (size < 10) {", '  console.log("Small");', "} else if (size < 20) {", '  console.log("Medium");', "} else {", '  console.log("Large");', "}"), "With `<`, test the lowest number first."),
   task("Medium", "Who won?", "Show `Home win`, `Away win` or `Draw`.", L("let home = 2;", "let away = 2;"), L("let home = 2;", "let away = 2;", "if (home > away) {", '  console.log("Home win");', "} else if (away > home) {", '  console.log("Away win");', "} else {", '  console.log("Draw");', "}"), "If neither is greater, they are equal."),
   task("Challenge", "Medals", "50 or more is `Gold`, 30 is `Silver`, 10 is `Bronze`, and anything else is `No medal`.", L("let points = 30;"), L("let points = 30;", "if (points >= 50) {", '  console.log("Gold");', "} else if (points >= 30) {", '  console.log("Silver");', "} else if (points >= 10) {", '  console.log("Bronze");', "} else {", '  console.log("No medal");', "}"), "Exactly 30 is Silver, because of `>=`.")]),

 concept(5, "and-or-not", "And, or, not",
  "`&&` (and) is true when both sides are true. `||` (or) is true when at least one side is true. `!` (not) turns true into false, and false into true.",
  ["&& (AND)", "|| (OR)", "! (NOT)"], ["Write the first full comparison.", "Add `&&` if both must be true, or `||` if one is enough.", "Write the second full comparison.", "Put `!` in front of a boolean to turn it around."],
  ("js-and-or-not", "logic"), ("a theme park ride", "Press Run. Then change the height to 130.",
   L("let height = 145;", "let closed = false;", "if (height > 140 && !closed) {", '  console.log("Ride!");', "} else {", '  console.log("Sorry");', "}"), ["145 is more than 140.", "!closed is true, so both sides are true."]),
  [('if (day === 6 || 7) {', "7 on its own always counts as true. Write the whole comparison.", "if (day === 6 || day === 7) {"),
   ("if (13 <= age <= 19) {", "JavaScript cannot test both ends at once.", "if (age >= 13 && age <= 19) {")],
  [task("Easy", "Both true", "Show `Go` if `ready` is true and `fuel` is more than 0.", L("let ready = true;", "let fuel = 5;"), L("let ready = true;", "let fuel = 5;", "if (ready && fuel > 0) {", '  console.log("Go");', "}"), "`ready` is already a boolean, so it needs no comparison."),
   task("Medium", "Out of range", "A mark must be from 0 to 100. Show `Error` if it is below 0 or above 100.", L("let mark = 105;"), L("let mark = 105;", "if (mark < 0 || mark > 100) {", '  console.log("Error");', "}"), "A mark cannot be both, so use `||`."),
   task("Challenge", "School day", "Days 1 to 5 are school days, unless it is a holiday. Show `School` or `Home`.", L("let day = 3;", "let holiday = true;"), L("let day = 3;", "let holiday = true;", "if (day <= 5 && !holiday) {", '  console.log("School");', "} else {", '  console.log("Home");', "}"), "It is a holiday, so `!holiday` is `false` and Home is shown.")]),

 concept(6, "random-numbers", "Random numbers",
  "`Math.random()` gives a decimal from 0 up to, but not including, 1. Multiply it, round it down with `Math.floor()` and add 1 to get a whole number you can use in a game.",
  ["Random number", "Math.random()", "Math.floor()"], ["Start with `Math.random()`.", "Multiply by how many numbers you want.", "Round down with `Math.floor()`.", "Add 1 so that it starts at 1."],
  ("js-dice", "dice"), ("a number from 1 to 10", "Press Run several times.",
   L("let r = Math.random() * 10;", "let n = Math.floor(r) + 1;", "console.log(n);"), ["r is from 0 to just under 10.", "n is a whole number from 1 to 10."]),
  [("let n = Math.floor(r);", "This starts at 0, not 1.", "let n = Math.floor(r) + 1;"),
   ("let r = math.random();", "Math needs a capital M.", "let r = Math.random();")],
  [task("Easy", "Bingo", "Show a random whole number from 1 to 90.", L("// 1 to 90"), L("let r = Math.random() * 90;", "let n = Math.floor(r) + 1;", "console.log(n);"), "Multiply by 90, because there are 90 numbers."),
   task("Medium", "Yes or no", "Show `Yes` or `No` at random.", L("let r = Math.random();"), L("let r = Math.random();", "if (r < 0.5) {", '  console.log("Yes");', "} else {", '  console.log("No");', "}"), "`r < 0.5` is true about half the time."),
   task("Challenge", "Rock, paper, scissors", "Pick 1, 2 or 3 at random. Show `Rock`, `Paper` or `Scissors`.", L("let r = Math.random() * 3;"), L("let r = Math.random() * 3;", "let n = Math.floor(r) + 1;", "if (n === 1) {", '  console.log("Rock");', "} else if (n === 2) {", '  console.log("Paper");', "} else {", '  console.log("Scissors");', "}"), "If it is not 1 or 2, it must be 3.")]),
]

notes = {"title": "Section 3 notes: Making Decisions",
         "summary": "Step-by-step notes for Section 3: comparisons, if, if ... else, else if chains, and, or and not, and random numbers with Math.random() and Math.floor().",
         "concepts": concepts}

if __name__ == "__main__":
    for k in concepts:
        for b in [k["example"]["code"]] + [t[x] for t in k["practice"] for x in ("starter", "solution")] + [m[x].split("\n") for m in k["mistakes"] for x in ("wrong", "right")]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", k["id"], repr(line))
    json.dump(notes, open(JC / "notes-3.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "notes-3.json", "a").write("\n")
    print("concepts", len(concepts))
