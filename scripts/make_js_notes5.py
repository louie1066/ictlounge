"""Builds content/js-course/notes-5.json (JavaScript Basic Section 5 notes; key word cards, alt text and Remember points come from
make_js_section5.py). Run: python3 scripts/make_js_notes5.py"""
import json

import make_js_notes3 as n3
import make_js_notes2 as n2   # after Section 3, which swaps in its own cards
from make_js_section5 import T, ALT, REM, JC, MAX, L, c

n2.T, n2.ALT, n2.REM, n2.c = T, ALT, REM, c   # concept() and task() from Sections 2 and 3, with this section's cards
task, concept = n2.task, n3.concept

concepts = [
 concept(1, "what-is-a-function", "What a function is",
  "A function is a block of code with a name. It does one job. You write it once, then call it by its name whenever you need it.",
  ["Function", "Call"], ["Find the lines that do one job.", "Put them in a function with a name.", "Call the function where you need it.", "Call it again to repeat the job."],
  ("js-function-recipe", "recipe"), ("a doorbell", "Press Run. Then add another call at the end.",
   L("function ring() {", '  console.log("Ding");', '  console.log("Dong");', "}", "ring();", "ring();"), ["ring is called twice, so four lines are shown.", "The code inside ring is written only once."]),
  [('function ring() {\n  console.log("Ding");\n}', "The function is never called, so nothing is shown.", 'function ring() {\n  console.log("Ding");\n}\nring();'),
   ('Function ring() {', "`function` has a small f.", "function ring() {")],
  [task("Easy", "Wake it up", "Call the function so that `Good morning` is shown.", L("function wake() {", '  console.log("Good morning");', "}"), L("function wake() {", '  console.log("Good morning");', "}", "wake();"), "One line is enough."),
   task("Medium", "Song", "Use the function to show `Hey` before and after `Jump`.", L("function hey() {", '  console.log("Hey");', "}", 'console.log("Jump");'), L("function hey() {", '  console.log("Hey");', "}", "hey();", 'console.log("Jump");', "hey();"), "A call can go anywhere below the function."),
   task("Challenge", "Five claps", "Use a loop to call the function 5 times.", L("function clap() {", '  console.log("Clap");', "}"), L("function clap() {", '  console.log("Clap");', "}", "for (let i = 1; i <= 5; i++) {", "  clap();", "}"), "The call goes inside the loop.")]),

 concept(2, "making-and-calling", "Making and calling a function",
  "Defining a function means writing its code. Calling it means running that code. JavaScript jumps to the function, runs the block, and then goes back to the next line.",
  ["Define", "Function name"], ["Write `function`.", "Choose a name that starts with an action word.", "Add `( )` and then `{`.", "Write the code and close it with `}`.", "Call it with its name and `( )`."],
  ("js-function-call", "call"), ("a weather report", "Press Run. Then change the message.",
   L("function showWeather() {", '  console.log("Sunny");', "}", 'console.log("Today:");', "showWeather();"), ["The function comes first in the code.", "Today: is shown first, because the call comes after it."]),
  [("showWeather;", "There are no round brackets, so the function does not run.", "showWeather();"),
   ("function show weather() {", "A name cannot have a space. Use camelCase.", "function showWeather() {")],
  [task("Easy", "Fix the call", "Fix the last line so that `Beep` is shown.", L("function beep() {", '  console.log("Beep");', "}", "beep;"), L("function beep() {", '  console.log("Beep");', "}", "beep();"), "A call needs round brackets."),
   task("Medium", "Show the menu", "Define `showMenu` to show `1 Play` and `2 Quit`. Call it.", L("// showMenu"), L("function showMenu() {", '  console.log("1 Play");', '  console.log("2 Quit");', "}", "showMenu();"), "Both lines go inside the function."),
   task("Challenge", "A function in a function", "Define `star` to show `***`. Define `box` to call star, show `Hi`, then call star again. Call `box`.", L("// star and box"), L("function star() {", '  console.log("***");', "}", "function box() {", "  star();", '  console.log("Hi");', "  star();", "}", "box();"), "One function can call another.")]),

 concept(3, "parameters", "Parameters",
  "A parameter is a variable in the round brackets of a function. It receives the value that you send, which is called an argument. This lets one function work with many values.",
  ["Parameter", "Argument"], ["Ask: what does the function need to know?", "Put a name for it in the round brackets.", "Use that name inside the function.", "Send the value when you call it.", "Use commas for two or more, in the same order."],
  ("js-parameters", "params"), ("a birthday card", "Press Run. Then change the name and the age.",
   L("function card(name, age) {", "  console.log(`Dear ${name}`);", "  console.log(`Age: ${age}`);", "}", 'card("Lily", 13);'), ['"Lily" goes to name.', "13 goes to age."]),
  [('greet(Ada);', "Without quotes, JavaScript looks for a variable called Ada.", 'greet("Ada");'),
   ('function greet("name") {', "A parameter is a variable name, so it has no quotes.", "function greet(name) {")],
  [task("Easy", "Say it", "Call `say` with the text `Hello`.", L("function say(text) {", "  console.log(text);", "}"), L("function say(text) {", "  console.log(text);", "}", 'say("Hello");'), "A string argument needs quotes."),
   task("Medium", "Add ten", "Define `addTen(n)` to show `n + 10`. Call it with 5 and with 90.", L("// addTen"), L("function addTen(n) {", "  console.log(n + 10);", "}", "addTen(5);", "addTen(90);"), "The console shows 15 and 100."),
   task("Challenge", "Repeat a word", "Define `repeat(word, times)` to show a word many times. Call it with `Echo` and 3.", L("// repeat"), L("function repeat(word, times) {", "  let i = 1;", "  while (i <= times) {", "    console.log(word);", "    i++;", "  }", "}", 'repeat("Echo", 3);'), "A parameter can be used in the test of a loop. A `for` loop works too.")]),

 concept(4, "return-values", "return",
  "`return` sends an answer back to the line that called the function, and ends the function. The answer is the return value. Store it in a variable or use it straight away.",
  ["return", "Return value"], ["Inputs: choose the parameters.", "Process: work out the answer.", "Output: send it back with `return`.", "Store the answer when you call the function."],
  ("js-return", "return"), ("sharing sweets", "Press Run. Then change the 20 to 35.",
   L("function share(sweets, people) {", "  return sweets / people;", "}", "let each = share(20, 5);", "console.log(each);"), ["20 / 5 is 4.", "each holds the return value."]),
  [("function add(a, b) {\n  a + b;\n}", "There is no return, so the function gives undefined.", "function add(a, b) {\n  return a + b;\n}"),
   ("return n;\nn = n * 2;", "The line after return never runs.", "n = n * 2;\nreturn n;")],
  [task("Easy", "Add the return", "Fix the function so that `12` is shown.", L("function times(a, b) {", "  a * b;", "}", "console.log(times(3, 4));"), L("function times(a, b) {", "  return a * b;", "}", "console.log(times(3, 4));"), "`return` sends the answer back."),
   task("Medium", "Perimeter", "Define `perimeter(w, h)` to return the distance around a rectangle. Show it for 5 and 3.", L("// perimeter"), L("function perimeter(w, h) {", "  return 2 * (w + h);", "}", "console.log(perimeter(5, 3));"), "Two widths and two heights make 16."),
   task("Challenge", "Pass or fail", "Define `result(mark)` to return `Pass` for 50 or more, or `Fail` if not. Show it for 50 and 49.", L("// result"), L("function result(mark) {", "  if (mark >= 50) {", '    return "Pass";', "  }", '  return "Fail";', "}", "console.log(result(50));", "console.log(result(49));"), "The first `return` ends the function, so no `else` is needed.")]),

 concept(5, "using-functions-many-times", "Using a function many times",
  "Reuse means calling the same function again with different arguments. A local variable is made inside a function and works only there.",
  ["Reuse", "Local variable"], ["Look for code that is written more than once.", "Move it into a function.", "Turn the parts that change into parameters.", "Send answers out with `return`, not with a local variable."],
  ("js-function-reuse", "reuse"), ("minutes in some hours", "Press Run. Then make the loop go to 5.",
   L("function toMinutes(hours) {", "  return hours * 60;", "}", "for (let h = 1; h <= 3; h++) {", "  console.log(toMinutes(h));", "}"), ["The function is called 3 times.", "The console shows 60, 120 and 180."]),
  [("function f() {\n  let x = 5;\n}\nf();\nconsole.log(x);", "x is local, so it does not work outside f.", "function f() {\n  let x = 5;\n  return x;\n}\nconsole.log(f());"),
   ("console.log(3 * 7);\nconsole.log(5 * 7);", "The same sum is written twice. Use a function.", "function days(weeks) {\n  return weeks * 7;\n}\nconsole.log(days(3));\nconsole.log(days(5));")],
  [task("Easy", "Three sizes", "Use `area` to show the area of 2 by 2, 3 by 3 and 6 by 4.", L("function area(w, h) {", "  return w * h;", "}"), L("function area(w, h) {", "  return w * h;", "}", "console.log(area(2, 2));", "console.log(area(3, 3));", "console.log(area(6, 4));"), "The console shows 4, 9 and 24."),
   task("Medium", "Get it out", "Fix the code so that it shows 30.", L("function save(weeks) {", "  let coins = weeks * 5;", "}", "save(6);", "console.log(coins);"), L("function save(weeks) {", "  let coins = weeks * 5;", "  return coins;", "}", "console.log(save(6));"), "`coins` is local. `return` sends its value out."),
   task("Challenge", "Add two answers", "Use `cost` twice to find the total price of 3 pens at 2 coins and 4 books at 5 coins. Show it.", L("function cost(n, price) {", "  return n * price;", "}"), L("function cost(n, price) {", "  return n * price;", "}", "let pens = cost(3, 2);", "let books = cost(4, 5);", "console.log(pens + books);"), "6 + 20 is 26.")]),

 concept(6, "built-in-functions", "Built-in functions",
  "JavaScript already has many functions that you can use. `Math` has helpers for numbers. Strings have helpers too, such as `.toUpperCase()`. `.length` is a property, not a function, so it has no round brackets.",
  ["Built-in function", "Math.round()", ".toUpperCase()", ".length"], ["Numbers: write `Math.`, the name, and the value in `( )`.", "Text: write the string, a dot and the name.", "Add `( )` after `toUpperCase`.", "Do not add `( )` after `length`.", "Store the answer or show it."],
  ("js-built-in", "builtin"), ("a race result", "Press Run. Then change the times.",
   L('let who = "Kim";', "let time = Math.min(12.8, 11.3);", "console.log(who.toUpperCase());", "console.log(time);", "console.log(Math.round(time));"), ["Math.min gives the smaller time, 11.3.", "11.3 is closer to 11 than to 12."]),
  [("let n = word.length();", "length is not a function.", "let n = word.length;"),
   ("word.toUpperCase();\nconsole.log(word);", "toUpperCase makes a copy. The variable does not change.", "word = word.toUpperCase();\nconsole.log(word);"),
   ("math.round(2.6)", "Math needs a capital M.", "Math.round(2.6)")],
  [task("Easy", "Shout", "Show the message in capital letters.", L('let msg = "stop";'), L('let msg = "stop";', "console.log(msg.toUpperCase());"), "The console shows STOP."),
   task("Medium", "Password check", "Show `Too short` if the password has fewer than 8 characters, or `OK` if not.", L('let pass = "sunny";'), L('let pass = "sunny";', "if (pass.length < 8) {", '  console.log("Too short");', "} else {", '  console.log("OK");', "}"), "sunny has 5 characters, so it is too short."),
   task("Challenge", "Average", "Define `average(a, b)` to return the average of two numbers, rounded. Show it for 7 and 12.", L("// average"), L("function average(a, b) {", "  let mid = (a + b) / 2;", "  return Math.round(mid);", "}", "console.log(average(7, 12));"), "19 / 2 is 9.5. `Math.round` takes a positive number that ends in .5 up, so the answer is 10.")]),

 concept(7, "arrow-functions", "Arrow functions",
  "An arrow function is a short way to write a small function. The parameters go before `=>` and the answer goes after it. You only need to read them in this course.",
  ["Arrow function"], ["Find the name after `const`.", "Find the parameters in the round brackets.", "Read `=>` as gives back.", "Look after the arrow for the answer.", "If there are curly brackets, look for `return`."],
  ("js-arrow-function", "arrow"), ("adding a tip", "Press Run. Then change the 2 to 5.",
   L("const tip = (bill) => bill + 2;", "console.log(tip(18));", "console.log(tip(40));"), ["bill goes in, and bill + 2 comes out.", "The console shows 20 and 42."]),
  [("const half = (n) => { n / 2 };", "With curly brackets, you must write return.", "const half = (n) => n / 2;"),
   ("const half = (n) >= n / 2;", ">= compares two values. The arrow is =>.", "const half = (n) => n / 2;")],
  [task("Easy", "Read and run", "What does this function do? Show its answer for 9.", L("const less = (n) => n - 1;"), L("const less = (n) => n - 1;", "console.log(less(9));"), "It takes 1 away, so the console shows 8."),
   task("Medium", "Back to normal", "Write this arrow function as a normal function. Show its answer for 6.", L("const ten = (n) => n * 10;"), L("function ten(n) {", "  return n * 10;", "}", "console.log(ten(6));"), "Both versions give 60."),
   task("Challenge", "Make it short", "Write this as an arrow function. Show its answer for 4 and 5.", L("function add(a, b) {", "  return a + b;", "}"), L("const add = (a, b) => a + b;", "console.log(add(4, 5));"), "The words `function` and `return` are not needed. The answer is 9.")]),
]

notes = {"title": "Section 5 notes: Functions",
         "summary": "Step-by-step notes for Section 5: what a function is, making and calling functions, parameters, return, using a function many times, built-in functions and arrow functions.",
         "concepts": concepts}

if __name__ == "__main__":
    for k in concepts:
        for b in [k["example"]["code"]] + [t[x] for t in k["practice"] for x in ("starter", "solution")] + [m[x].split("\n") for m in k["mistakes"] for x in ("wrong", "right")]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", k["id"], repr(line))
    json.dump(notes, open(JC / "notes-5.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "notes-5.json", "a").write("\n")
    print("concepts", len(concepts))
