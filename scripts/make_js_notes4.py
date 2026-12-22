"""Builds content/js-course/notes-4.json (JavaScript Basic Section 4 notes; key word cards, alt text and Remember points come from
make_js_section4.py). Run: python3 scripts/make_js_notes4.py"""
import json

import make_js_notes3 as n3
import make_js_notes2 as n2   # after Section 3, which swaps in its own cards
from make_js_section4 import T, ALT, REM, JC, MAX, L, c

n2.T, n2.ALT, n2.REM, n2.c = T, ALT, REM, c   # concept() and task() from Sections 2 and 3, with this section's cards
task, concept = n2.task, n3.concept

concepts = [
 concept(1, "why-loops", "Why loops?",
  "A loop is code that runs again and again. You write the code once, and the loop repeats it. Each run through the code is called an iteration.",
  ["Loop", "Iteration"], ["Find the lines you want to repeat.", "Put them between `{` and `}`.", "Choose the number of repeats.", "Put lines that should run once after the `}`."],
  ("js-why-loops", "why"), ("knocking on a door", "Press Run. Then change the 3 to 6.",
   L("for (let i = 1; i <= 3; i++) {", '  console.log("Knock");', "}", 'console.log("Come in!");'), ["Knock is inside the loop, so it is shown 3 times.", "Come in! is outside, so it is shown once."]),
  [('for (let i = 1; i <= 3; i++) {\n  console.log("Hip");\n  console.log("Hooray");\n}', "Hooray should be shown once, so it must go after the closing bracket.", 'for (let i = 1; i <= 3; i++) {\n  console.log("Hip");\n}\nconsole.log("Hooray");'),
   ('For (let i = 1; i <= 3; i++) {', "`for` has a small f.", "for (let i = 1; i <= 3; i++) {")],
  [task("Easy", "Drum roll", "Show `Boom` 7 times.", L("for (let i = 1; i <= 1; i++) {", '  console.log("Boom");', "}"), L("for (let i = 1; i <= 7; i++) {", '  console.log("Boom");', "}"), "Only one number needs to change."),
   task("Medium", "Left, right", "Show `Left` then `Right`, 3 times. Use only two console.log lines.", L("// Left, right"), L("for (let i = 1; i <= 3; i++) {", '  console.log("Left");', '  console.log("Right");', "}"), "Both lines go inside the block, so they repeat together."),
   task("Challenge", "A sandwich", "Show `Bread`, then `Cheese` twice, then `Bread`.", L("// Bread, cheese, cheese, bread"), L('console.log("Bread");', "for (let i = 1; i <= 2; i++) {", '  console.log("Cheese");', "}", 'console.log("Bread");'), "Code can go before and after a loop.")]),

 concept(2, "for-loops", "The for loop",
  "A `for` loop has three parts in its round brackets: the start makes a counter, the test decides whether to go round again, and the step changes the counter.",
  ["for loop", "Counter", "Step"], ["Write `for ( )`.", "Start: `let i = 1;`", "Test: `i <= 3;`", "Step: `i++`", "Put the code to repeat in `{ }`."],
  ("js-for-flow", "flow"), ("floors in a lift", "Press Run. Then change the start to 0.",
   L("for (let i = 1; i <= 4; i++) {", "  console.log(`Floor ${i}`);", "}"), ["i is 1, 2, 3 and then 4.", "When i is 5, the test is false and the loop ends."]),
  [("for (let i = 1; i <= 3; i++); {\n  console.log(i);\n}", "The semicolon after the round bracket ends the loop too early.", "for (let i = 1; i <= 3; i++) {\n  console.log(i);\n}"),
   ("for (let i = 1, i <= 3, i++) {", "Use semicolons between the three parts, not commas.", "for (let i = 1; i <= 3; i++) {")],
  [task("Easy", "Count to 6", "Show the numbers 1 to 6.", L("// 1 to 6"), L("for (let i = 1; i <= 6; i++) {", "  console.log(i);", "}"), "Show the counter, `i`."),
   task("Medium", "Page numbers", "Show `Page 3`, `Page 4` and `Page 5`.", L("// Pages 3 to 5"), L("for (let i = 3; i <= 5; i++) {", "  console.log(`Page ${i}`);", "}"), "The start does not have to be 1."),
   task("Challenge", "Square numbers", "Show 1, 4, 9 and 16, which are 1 x 1, 2 x 2, 3 x 3 and 4 x 4.", L("// Square numbers"), L("for (let i = 1; i <= 4; i++) {", "  console.log(i * i);", "}"), "You can do maths with the counter.")]),

 concept(3, "counting-up-down-steps", "Counting up, down and in steps",
  "Change the three parts to count in a different way. Use `>=` and `i--` to count down. Use `+=` to count in bigger steps.",
  ["Count down", "+="], ["Choose the first number for the start.", "Going up? Use `<` or `<=`.", "Going down? Use `>` or `>=`.", "Choose the step: `i++`, `i--`, `i += 2` or `i -= 2`.", "Check the first and last numbers."],
  ("js-counting", "counting"), ("counting in threes", "Press Run. Then change both 3s to 2.",
   L("for (let i = 3; i < 9; i += 3) {", "  console.log(i);", "}"), ["The console shows 3 and 6.", "9 is not less than 9, so it is not shown."]),
  [("for (let i = 5; i <= 1; i--) {", "5 <= 1 is false at the start, so nothing runs. Use >= to count down.", "for (let i = 5; i >= 1; i--) {"),
   ("for (let i = 0; i < 9; i + 2) {", "`i + 2` does not store the answer, so i never changes.", "for (let i = 0; i < 9; i += 2) {")],
  [task("Easy", "New Year", "Count down from 10 to 1, then show `Happy New Year`.", L("// Count down"), L("for (let i = 10; i > 0; i--) {", "  console.log(i);", "}", 'console.log("Happy New Year");'), "`i > 0` and `i >= 1` do the same job here."),
   task("Medium", "Down in threes", "Show 9, 6 and 3.", L("// 9, 6, 3"), L("for (let i = 9; i > 0; i -= 3) {", "  console.log(i);", "}"), "`i > 0` stops the loop before 0 is shown."),
   task("Challenge", "Doubles", "Show 1, 2, 4 and 8. Multiply the counter by 2 as the step.", L("// 1, 2, 4, 8"), L("for (let i = 1; i < 9; i *= 2) {", "  console.log(i);", "}"), "`i *= 2` means the same as `i = i * 2`.")]),

 concept(4, "adding-up", "Adding up in a loop",
  "A running total is a variable that grows each time the loop repeats. A trace table shows the value of each variable, step by step, so you can check your loop.",
  ["Running total", "Trace table"], ["Set `total` to 0 before the loop.", "Add to it inside the loop with `+=`.", "Show it after the loop.", "Draw a trace table if the answer is wrong."],
  ("js-trace-total", "trace"), ("a savings plan", "Press Run. Then change the weeks to 8.",
   L("let saved = 0;", "for (let w = 1; w <= 5; w++) {", "  saved += 3;", "}", "console.log(saved);"), ["3 is added on each of the 5 repeats.", "The counter can have any name. Here it is w for week."]),
  [("for (let i = 1; i <= 3; i++) {\n  let total = 0;\n  total += i;\n}", "The total goes back to 0 on every repeat.", "let total = 0;\nfor (let i = 1; i <= 3; i++) {\n  total += i;\n}"),
   ("total = i;", "This replaces the total. It does not add to it.", "total += i;")],
  [task("Easy", "Add 1 to 6", "Add the numbers 1 to 6 and show the total.", L("let total = 0;"), L("let total = 0;", "for (let i = 1; i <= 6; i++) {", "  total += i;", "}", "console.log(total);"), "The total is 21."),
   task("Medium", "Growing plant", "A plant is 10 cm tall and grows 2 cm a day. Show its height after 7 days.", L("let height = 10;"), L("let height = 10;", "for (let d = 1; d <= 7; d++) {", "  height += 2;", "}", "console.log(height);"), "A total does not have to start at 0. The answer is 24."),
   task("Challenge", "Multiply them", "Multiply the numbers 1 to 5 together and show the answer.", L("let answer = 1;"), L("let answer = 1;", "for (let i = 1; i <= 5; i++) {", "  answer = answer * i;", "}", "console.log(answer);"), "Start at 1, because anything times 0 is 0. The answer is 120.")]),

 concept(5, "while-loops", "while loops",
  "A `while` loop repeats as long as its condition is true. Use it when you do not know how many repeats you need. A line inside the loop must change the value being tested.",
  ["while loop", "Update"], ["Set the first value before the loop.", "Write `while` and the condition in round brackets.", "Write the code to repeat in `{ }`.", "Add the update inside the loop.", "Check that the condition can become false."],
  ("js-while-flow", "while"), ("climbing a hill", "Press Run. Then change the 30 to 45.",
   L("let height = 0;", "while (height < 100) {", "  height += 30;", "  console.log(height);", "}"), ["The console shows 30, 60, 90 and 120.", "120 is not less than 100, so the loop ends."]),
  [("let n = 1;\nwhile (n < 5) {\n  console.log(n);\n}", "There is no update, so n is always 1 and the loop never ends.", "let n = 1;\nwhile (n < 5) {\n  console.log(n);\n  n++;\n}"),
   ("while n < 5 {", "The condition needs round brackets.", "while (n < 5) {")],
  [task("Easy", "Sweets", "Take 1 from `sweets` until there are none. Show the number left each time.", L("let sweets = 4;"), L("let sweets = 4;", "while (sweets > 0) {", "  sweets--;", "  console.log(sweets);", "}"), "The console shows 3, 2, 1 and 0."),
   task("Medium", "How many weeks?", "You save 8 coins a week. Show how many weeks it takes to have 50 or more.", L("let coins = 0;", "let weeks = 0;"), L("let coins = 0;", "let weeks = 0;", "while (coins < 50) {", "  coins += 8;", "  weeks++;", "}", "console.log(weeks);"), "6 weeks gives 48, which is not enough. The answer is 7."),
   task("Challenge", "Heads", "Toss a coin until it lands on heads. Count the tosses and show the number.", L("let tosses = 0;", "let heads = false;"), L("let tosses = 0;", "let heads = false;", "while (!heads) {", "  tosses++;", "  heads = Math.random() < 0.5;", "}", "console.log(tosses);"), "`Math.random() < 0.5` gives `true` or `false`, about half the time each.")]),

 concept(6, "loops-with-if", "Loops with if inside",
  "Put an `if` inside a loop to make a choice on every repeat. One block inside another is called nested. Use `%` to find even numbers and other multiples.",
  ["Nested", "Multiple"], ["Write the loop first.", "Put the `if` inside the loop's block.", "Indent the inner block by two more spaces.", "Close the `if` with `}`, then close the loop with `}`."],
  ("js-loop-if", "filter"), ("the bus stops here", "Press Run. Then change the 3 to 2.",
   L("for (let i = 1; i <= 6; i++) {", "  if (i % 3 === 0) {", "    console.log(`Stop at ${i}`);", "  }", "}"), ["The remainder is 0 for 3 and 6.", "Nothing is shown for the other numbers."]),
  [("for (let i = 1; i <= 4; i++) {\n  if (i > 2) {\n    console.log(i);\n}", "One closing bracket is missing.", "for (let i = 1; i <= 4; i++) {\n  if (i > 2) {\n    console.log(i);\n  }\n}"),
   ("if (i % 2 = 0) {", "Use === to compare.", "if (i % 2 === 0) {")],
  [task("Easy", "Big numbers", "Count from 1 to 9, but show only the numbers above 6.", L("for (let i = 1; i <= 9; i++) {", "  console.log(i);", "}"), L("for (let i = 1; i <= 9; i++) {", "  if (i > 6) {", "    console.log(i);", "  }", "}"), "The console shows 7, 8 and 9."),
   task("Medium", "Odd or even", "For 1 to 4, show `odd` or `even`.", L("// Odd or even?"), L("for (let i = 1; i <= 4; i++) {", "  if (i % 2 === 0) {", '    console.log("even");', "  } else {", '    console.log("odd");', "  }", "}"), "One message is shown on every repeat."),
   task("Challenge", "Count the sixes", "Roll a dice 100 times. Count the sixes and show how many there were.", L("let sixes = 0;"), L("let sixes = 0;", "const n = 100;", "for (let i = 1; i <= n; i++) {", "  let r = Math.random() * 6;", "  let roll = Math.floor(r) + 1;", "  if (roll === 6) {", "    sixes++;", "  }", "}", "console.log(sixes);"), "The answer changes each time. It is often between 10 and 24.")]),

 concept(7, "endless-loops-and-break", "Endless loops and break",
  "An endless loop never stops, because its test never becomes false. `break` ends a loop straight away. Use it inside an `if` to leave a loop early.",
  ["Endless loop", "break"], ["Check that the step or update moves towards the end.", "If a loop will not stop, press Stop.", "To leave early, write an `if` inside the loop.", "Put `break;` in the block of the `if`."],
  ("js-endless-break", "break"), ("looking for a key", "Press Run. Then change the 3 to 7.",
   L("for (let i = 1; i <= 9; i++) {", "  console.log(`Drawer ${i}`);", "  if (i === 3) {", '    console.log("Found it");', "    break;", "  }", "}"), ["The loop could reach 9, but the key is in drawer 3.", "break ends the loop, so drawers 4 to 9 are not opened."]),
  [("for (let i = 5; i >= 1; i++) {", "i goes up, so `i >= 1` is always true. Count down with i--.", "for (let i = 5; i >= 1; i--) {"),
   ("while (true) {\n  n++;\n}", "`true` never becomes false. Add a break or use a real test.", "while (true) {\n  n++;\n  if (n === 5) {\n    break;\n  }\n}")],
  [task("Easy", "Fix it", "This loop never ends. Fix it so that it shows 3, 2 and 1.", L("for (let i = 3; i > 0; i++) {", "  console.log(i);", "}"), L("for (let i = 3; i > 0; i--) {", "  console.log(i);", "}"), "The step was going the wrong way."),
   task("Medium", "Stop at 5", "Use `while (true)` to count 1, 2, 3, 4, 5, then `break`.", L("let n = 1;"), L("let n = 1;", "while (true) {", "  console.log(n);", "  if (n === 5) {", "    break;", "  }", "  n++;", "}"), "The `if` is after the console.log, so 5 is still shown."),
   task("Challenge", "First multiple", "Find the first number above 50 that is a multiple of 7. Show it.", L("let n = 51;"), L("let n = 51;", "while (true) {", "  if (n % 7 === 0) {", "    break;", "  }", "  n++;", "}", "console.log(n);"), "56 is 7 times 8.")]),
]

notes = {"title": "Section 4 notes: Loops",
         "summary": "Step-by-step notes for Section 4: why we use loops, for loops, counting up, down and in steps, running totals, while loops, loops with if inside, endless loops and break.",
         "concepts": concepts}

if __name__ == "__main__":
    for k in concepts:
        for b in [k["example"]["code"]] + [t[x] for t in k["practice"] for x in ("starter", "solution")] + [m[x].split("\n") for m in k["mistakes"] for x in ("wrong", "right")]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", k["id"], repr(line))
    json.dump(notes, open(JC / "notes-4.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "notes-4.json", "a").write("\n")
    print("concepts", len(concepts))
