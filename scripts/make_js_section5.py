"""Builds content/js-course/section-5.json (JavaScript Basic, Section 5 Functions). Run: python3 scripts/make_js_section5.py
Same helpers and rules as make_js_section4.py (console mode, code lines 32 characters max). Diagrams: make_js_diagrams.py
(section_5). Notes: scripts/make_js_notes5.py reuses T, ALT and REM. Key word cards and Remember points approved by Mark 22 Dec 2026."""
import json

import make_js_section2 as s2
from make_js_section1 import JC, L, RUNS, shows, uses
from make_js_section2 import NOVAR, T_, fill, lesson, quiz, task
from make_js_section3 import c, cond
from make_js_section4 import MAX, logs_max, only

ALT = {
    "recipe": "A function is a named recipe. On the left, a recipe card called Pancakes has the steps mix, pour and flip. On the right, a function called greet has two console.log lines, Hello! and Welcome. Write it once, then use its name whenever you need it.",
    "call": "What happens when you call a function. 1: JavaScript reads the function cheer but does not run it. 2: The line cheer(); calls it, so JavaScript jumps to the function. 3: The code in the curly brackets runs and shows Go team! 4: JavaScript goes back and carries on with the next line, which shows Done.",
    "params": "Parameters and arguments. The call greet(\"Ada\"); sends the argument \"Ada\". The function greet(name) receives it in the parameter name. The console shows Hi, Ada! Send \"Sam\" and it shows Hi, Sam!",
    "return": "Input, process, output. The inputs 2 and 3 go into the function add(a, b). The process is a + b. The output, 5, comes back with return. The line let sum = add(2, 3); stores 5 in sum.",
    "reuse": "One function, many calls. The function area(w, h) returns w * h. area(2, 3) gives 6, area(4, 5) gives 20 and area(10, 2) gives 20. Fix the function once and every call is fixed.",
    "local": "A local variable stays inside its function. The function bill(price) makes let tax = 2; and returns price + tax. Inside the function, tax works. Outside the function, console.log(tax); causes a ReferenceError: tax is not defined.",
    "builtin": "Built-in tools. Math.round(3.7) gives 4, the nearest whole number. Math.floor(3.7) gives 3, always down. Math.max(4, 9) gives 9, the largest. \"cat\".toUpperCase() gives CAT. \"cat\".length gives 3 and has no round brackets.",
    "arrow": "Two ways to write the same function. The normal way is function double(n), with return n * 2; in curly brackets. The arrow way is const double = (n) => n * 2; on one line. Both give 8 for double(4). In the arrow version, n goes in and n * 2 comes out.",
}

T = {t["word"]: t for t in [
    T_("Function", "A named block of code that does one job.", "function greet() { }", "function"),
    T_("Call", "To run a function by writing its name and round brackets.", "greet();"),
    T_("Define", "To write the code of a function, so that it is ready to use.", "function cheer() { }"),
    T_("Function name", "The word you use to call it. Start with an action word.", "showScore()", "showScore"),
    T_("Parameter", "A variable in the round brackets that receives a value.", "function greet(name) { }", "name"),
    T_("Argument", "The value you send to a function when you call it.", 'greet("Ada");', '"Ada"'),
    T_("return", "Sends an answer back and ends the function.", "return a + b;", "return"),
    T_("Return value", "The answer that a function sends back.", "let sum = add(2, 3);", "add(2, 3)"),
    T_("Reuse", "To use the same code again without rewriting it.", "area(2, 3); area(4, 5);"),
    T_("Local variable", "A variable made inside a function. It only works there.", "let tax = 2;"),
    T_("Built-in function", "A function that JavaScript already has, ready to use.", "Math.max(4, 9)"),
    T_("Math.round()", "Rounds to the nearest whole number.", "Math.round(3.7)"),
    T_(".toUpperCase()", "Gives a copy of a string in capital letters.", '"cat".toUpperCase()', ".toUpperCase()"),
    T_(".length", "Tells you how many characters are in a string.", '"cat".length', ".length"),
    T_("Arrow function", "A short way to write a function, using <code>=&gt;</code>.", "(n) => n * 2", "=>"),
]}

REM = {n: [c(x) for x in pts] for n, pts in {
    1: ["A function is like a recipe: write it once, then use it whenever you need it.", "The code inside a function runs only when you call the function."],
    2: ["To make a function, write `function`, a name, `( )` and then `{ }`.", "To call it, write its name with round brackets: `cheer();`",
        "Without the round brackets, the function does not run."],
    3: ["A parameter is the name in the function. An argument is the value you send.", "Separate two or more parameters with commas.",
        "Arguments must be in the same order as the parameters."],
    4: ["`return` gives the answer back to your code. `console.log` only shows it.", "Store the answer in a variable, or use it straight away.",
        "Lines after `return` in the same block do not run."],
    5: ["Write the code once and call it many times with different arguments.", "If you fix a mistake in the function, every call is fixed.",
        "A variable made inside a function cannot be used outside it."],
    6: ["`Math.round` goes to the nearest whole number. `Math.floor` always goes down.", "`.toUpperCase()` needs round brackets, but `.length` does not.",
        "Spaces count in `.length`."],
    7: ["`(n) => n * 2` takes in `n` and gives back `n * 2`.", "With no curly brackets, an arrow function returns its answer without the word `return`.",
        "Use a normal function if you find it easier to read."],
    8: ["Parameters are the input, the code is the process, and `return` gives the output.", "Test a function with values where you already know the answer."],
}.items()}

# learn() and P() from Section 2, pointed at this section's cards, alt text, Remember points and safe c()
s2.T, s2.ALT, s2.REM, s2.c = T, ALT, REM, c
learn, P = s2.learn, s2.P


def makes(name, params=""):
    """The code defines a function with this name (and these parameters: any names, but the right number)."""
    n = len(params.split(",")) if params else 0
    inside = "\\s*,\\s*".join(["\\w+"] * n)
    return cond(f"\\bfunction\\s+{name}\\s*\\(\\s*{inside}\\s*\\)", f"Makes a function called {name}" + (f" with {n} parameter{'s' if n > 1 else ''}" if n else ""),
                f"Start with <code>function {name}({params}) {{</code>. Check the capital letters.")


def calls(name, n, label=None):
    """The code calls the function at least n times (the line that defines it does not count)."""
    one = f"\\b{name}\\s*\\("   # n + 1 times: the line that defines it is one of them (no lookbehind: older Safari cannot read it)
    return cond("[\\s\\S]*".join([one] * (n + 1)), label or f"Calls {name}" + (f" {n} times" if n > 1 else ""),
                f"Call the function by writing <code>{name}( )</code>" + (f" {n} times." if n > 1 else " outside its curly brackets."))


ONE_LOG = {**logs_max(1), "label": "Uses only one console.log", "fail": "Use one <code>console.log</code> line, inside the function. Call the function again to repeat it."}
RETURN = uses("return", 1, "Uses return", "Send the answer back with <code>return</code>.")

lessons = [
 lesson("what-is-a-function", "What Is a Function?", "Give a block of code a name, then run it whenever you need it.",
  learn("A named recipe",
        P("A recipe has a name and a list of steps. You write it once and use it many times.",
          "A function is the same idea in code. It is a block of code with a name, and it does one job.*",
          "Making the function does not run it. The last line of this program does that."),
        ["Function"], L("function greet() {", '  console.log("Hello!");', '  console.log("Welcome.");', "}", "greet();"),
        ["Try it and press Run. The console shows `Hello!` and `Welcome.`", "Delete the last line and run it again. Nothing is shown, because nothing runs the function."],
        ("js-function-recipe", "recipe"), [("function greet() { }", "Makes a function called greet.")]),
  learn("Calling a function",
        P("To run a function, write its name and round brackets. This is called calling the function.*",
          "You can call it as many times as you like. Each time, all the code inside it runs.",
          "You have done this before: `console.log( )` is a function that comes with the browser."),
        ["Call"], L("function chorus() {", '  console.log("La la la");', "}", 'console.log("Verse 1");', "chorus();", 'console.log("Verse 2");', "chorus();"),
        ["Try it and press Run. `La la la` is shown after each verse.", "The words are written once, but shown twice."],
        None, [("chorus();", "Runs the function called chorus.")], rem=1,
        py="Python starts a function with `def greet():`. JavaScript uses `function greet() { }`."),
  quiz("When does the code inside a function run?", ["When the function is called", "When the page is closed", "As soon as it is written", "Only once a day"],
       "Making a function only stores the code. Calling it runs the code."),
  quiz("", ["Start, Beep, End", "Beep, Start, End", "Start, End", "Start, End, Beep"], "The function comes first in the code, but it runs only when beep(); is reached.",
       code=L("function beep() {", '  console.log("Beep");', "}", 'console.log("Start");', "beep();", 'console.log("End");')),
  fill("Make a function that says Woof, then call it.", L("[[function]] bark() [[{]]", '  console.log("Woof");', "}", "[[bark();]]"), ["bark;", "(", "Function"],
       "function starts it, { opens the block, and bark(); calls it."),
  task("Spot the bug: nothing happens", P("This code has a function, but the console stays empty. It should show `Ready!` once. Add one line."),
       L("function start() {", '  console.log("Ready!");', "}"), "The function is never called. Write start(); on a new line at the end.",
       [calls("start", 1), only("Ready!"), RUNS], L("function start() {", '  console.log("Ready!");', "}", "start();")),
  task("Your turn: three knocks", P("Call the function `knock` so that the console shows `Knock` 3 times. Do not add more `console.log` lines."),
       L("function knock() {", '  console.log("Knock");', "}", "knock();"), "Write knock(); two more times.",
       [only("Knock", "Knock", "Knock"), ONE_LOG, RUNS], L("function knock() {", '  console.log("Knock");', "}", "knock();", "knock();", "knock();"))),

 lesson("making-and-calling", "Making and Calling a Function", "Write your own functions, choose good names and follow the order of the code.",
  learn("Write your own",
        P("Writing the code of a function is called defining it. You need four things: the word `function`, a name, round brackets and curly brackets.*",
          "JavaScript reads the function and remembers it. When it reaches the call, it jumps to the function, runs the block, and then comes back."),
        ["Define"], L("function cheer() {", '  console.log("Go team!");', "}", "cheer();", 'console.log("Done");'),
        ["Try it and press Run. The console shows `Go team!` and then `Done`.", "Follow the steps in the picture as you read the code."],
        ("js-function-call", "call"), [("function cheer() { }", "Defines a function."), ("cheer();", "Calls it.")]),
  learn("Choose a good name",
        P("A function does something, so start its name with an action word, such as `show`, `add` or `get`. Use camelCase, as you do for variables.*",
          "One function can call another. This helps you to build a big job from small ones."),
        ["Function name"], L("function drawLine() {", '  console.log("------");', "}", "function showTitle() {", "  drawLine();", '  console.log(" MENU");', "  drawLine();", "}", "showTitle();"),
        ["Try it and press Run. `MENU` is shown between two lines.", "`showTitle` calls `drawLine` twice."],
        None, [("function showTitle() { }", "A name that says what it does.")], rem=2,
        py="Python names often look like `show_title`. In JavaScript, use `showTitle`."),
  quiz("Which line calls the function jump?", ["jump();", "function jump() { }", "jump;", "call jump"], "A call is the name and round brackets. The word function defines it instead."),
  quiz("", ["B, A, B", "A, B, B", "B, A", "A, B"], "Follow the calls at the bottom, not the order of the functions: b(), then a(), then b().",
       code=L("function a() {", '  console.log("A");', "}", "function b() {", '  console.log("B");', "}", "b();", "a();", "b();")),
  fill("Define a function called showLives, then call it.", L("function [[showLives]]() {", '  console.log("Lives: 3");', "[[}]]", "showLives[[()]];"), ["show lives", ")", "{ }"],
       "The name has no spaces, } closes the block, and ( ) calls the function."),
  task("Spot the bug: the quiet call", P("This should show `Splash!`, but nothing happens. There is no error message. Fix the last line."),
       L("function dive() {", '  console.log("Splash!");', "}", "dive;"), "A call needs round brackets: dive();",
       [calls("dive", 1), only("Splash!"), RUNS], L("function dive() {", '  console.log("Splash!");', "}", "dive();")),
  task("Your turn: your first function", P("Define a function called `sayBye`. It must show `Goodbye` and then `See you soon`. Call it once."),
       L("// Define sayBye", "", "// Call it"), "Write function sayBye() { then two console.log lines, then }. Below it, write sayBye();",
       [makes("sayBye"), calls("sayBye", 1), only("Goodbye", "See you soon"), NOVAR, RUNS],
       L("function sayBye() {", '  console.log("Goodbye");', '  console.log("See you soon");', "}", "sayBye();"))),

 lesson("parameters", "Parameters", "Give a function the information it needs.",
  learn("Send a value to a function",
        P("A function that always says the same thing is not very useful. You can send it a value to work with.",
          "Put a variable name in the round brackets of the function. This is a parameter.*",
          "When you call the function, put the value in the round brackets. This is an argument.*"),
        ["Parameter", "Argument"], L("function greet(name) {", "  console.log(`Hi, ${name}!`);", "}", 'greet("Ada");', 'greet("Sam");'),
        ["Try it and press Run. The console shows `Hi, Ada!` and `Hi, Sam!`", "Add another call with your own name."],
        ("js-parameters", "params"), [("function greet(name) { }", "name is a parameter."), ('greet("Ada");', '"Ada" is an argument.')]),
  learn("Two or more parameters",
        P("A function can have more than one parameter. Put a comma between them.",
          "The first argument goes to the first parameter, the second goes to the second, and so on. The order matters.",
          "If you forget an argument, its parameter is `undefined`. This means that it has no value."),
        (), L("function show(pet, age) {", "  console.log(`${pet}: ${age}`);", "}", 'show("Rex", 4);', 'show("Tom", 9);'),
        ["Try it and press Run. The console shows `Rex: 4` and `Tom: 9`.", "Change line 4 to `show(4, \"Rex\");` and run it again. The answer no longer makes sense."],
        None, [('show("Rex", 4);', "Sends two arguments, in order.")], rem=3,
        py="Parameters work the same way in Python. But Python gives an error if you forget an argument, and JavaScript does not."),
  quiz("In the call greet(\"Mia\"), what is \"Mia\"?", ["An argument", "A parameter", "A function name", "A condition"], "The value you send in a call is the argument. The parameter is the name inside the function."),
  quiz("", ["10, 6", "5, 3", "10", "n * 2, n * 2"], "n is 5 in the first call and 3 in the second call.",
       code=L("function double(n) {", "  console.log(n * 2);", "}", "double(5);", "double(3);")),
  fill("Show how many points a team has.", L("function team(name[[,]] [[points]]) {", "  console.log(name);", "  console.log(points);", "}", 'team([["Reds"]], 12);'), [";", '"points"', "Reds"],
       "A comma goes between parameters. A parameter has no quotes, but a string argument needs them."),
  task("Spot the bug: mixed up", P("This should show `Leo has 7 coins`, but the values are the wrong way round. Fix the call, not the function."),
       L("function bank(who, n) {", "  let s = `${who} has ${n}`;", "  console.log(`${s} coins`);", "}", 'bank(7, "Leo");'), "The parameter who comes first, so send \"Leo\" first and 7 second.",
       [cond("function\\s+bank\\s*\\(\\s*who\\s*,\\s*n\\s*\\)", "Keeps the function the same", "Leave the first line as <code>function bank(who, n) {</code>."), only("Leo has 7 coins"), RUNS],
       L("function bank(who, n) {", "  let s = `${who} has ${n}`;", "  console.log(`${s} coins`);", "}", 'bank("Leo", 7);')),
  task("Your turn: ice cream", P("Define a function called `order` with one parameter, `taste`. It must show the taste and then the words `ice cream`. Call it with `Mint` and then with `Mango`. The console should show `Mint ice cream` and `Mango ice cream`."),
       L("// Define order(taste)", "", "// Call it twice"), "Inside the function, use console.log(`${taste} ice cream`); Then call order(\"Mint\"); and order(\"Mango\");",
       [makes("order", "taste"), calls("order", 2), only("Mint ice cream", "Mango ice cream"), ONE_LOG, NOVAR, RUNS],
       L("function order(taste) {", "  let s = `${taste} ice cream`;", "  console.log(s);", "}", 'order("Mint");', 'order("Mango");'))),

 lesson("return-values", "return: Getting an Answer Back", "Make a function work something out and send back the answer.",
  learn("Send back an answer",
        P("So far, your functions show something. Often you want an answer that you can use later, such as a total.",
          "The word `return` sends a value back to the line that called the function.*",
          "The value that comes back is the return value. You can store it in a variable.*"),
        ["return", "Return value"], L("function add(a, b) {", "  return a + b;", "}", "let sum = add(2, 3);", "console.log(sum);"),
        ["Try it and press Run. The console shows `5`.", "Change the last line to `console.log(sum * 10);` and run it again. You can do more maths with the answer."],
        ("js-return", "return"), [("return a + b;", "Sends the answer back."), ("let sum = add(2, 3);", "Stores the answer.")]),
  learn("return ends the function",
        P("When JavaScript reaches `return`, it leaves the function straight away.",
          "This is useful with `if`. If the first `return` runs, the rest of the function is skipped.",
          "You can also use the answer without storing it, as the last two lines do here."),
        (), L("function ticket(age) {", "  if (age < 12) {", "    return 5;", "  }", "  return 10;", "}", "console.log(ticket(8));", "console.log(ticket(15));"),
        ["Try it and press Run. The console shows `5` and `10`.", "8 is less than 12, so `return 5` runs and the function ends there."],
        None, [("console.log(ticket(8));", "Shows the answer straight away.")], rem=4,
        py="`return` does the same job in Python. A function with no `return` gives `None` in Python and `undefined` in JavaScript."),
  quiz("What does return do?", ["Sends a value back and ends the function", "Shows a value in the console", "Starts the function again", "Deletes the function"],
       "return gives the value to your code. Use console.log if you want to see it."),
  quiz("", ["12", "7", "undefined", "3, 4"], "times(3, 4) gives back 12, and console.log shows it.",
       code=L("function times(a, b) {", "  return a * b;", "}", "let n = times(3, 4);", "console.log(n);")),
  fill("Work out what is left after spending some coins.", L("function left(coins, cost) {", "  [[return]] coins [[-]] cost;", "}", "let n = [[left]](20, 8);", "console.log(n);"), ["console.log", "+", "coins"],
       "return sends back 20 - 8, and left(20, 8) calls the function. The console shows 12."),
  task("Spot the bug: undefined", P("This should show `36`, but it shows `undefined`. The function works out the answer but does not send it back. Fix line 2."),
       L("function square(n) {", "  n * n;", "}", "console.log(square(6));"), "Write the word return in front of n * n;",
       [RETURN, only("36"), RUNS], L("function square(n) {", "  return n * n;", "}", "console.log(square(6));")),
  task("Your turn: half price", P("Define a function called `half` with one parameter, `price`. It must return the price divided by 2. Show `half(30)`, then show `half(9)`. The console should show `15` and `4.5`."),
       L("// Define half(price)", "", "// Show half(30) and half(9)"), "Inside the function, write return price / 2; Then use console.log(half(30));",
       [makes("half", "price"), RETURN, calls("half", 2), only("15", "4.5"), NOVAR, RUNS],
       L("function half(price) {", "  return price / 2;", "}", "console.log(half(30));", "console.log(half(9));"))),

 lesson("using-functions-many-times", "Using a Function Many Times", "Save time with one function and many calls, and learn where its variables work.",
  learn("One function, many calls",
        P("Good coders do not write the same code twice. They put it in a function and call it again. This is called reuse.*",
          "It also helps when something is wrong. You fix the function once, and every call is fixed.",
          "You can even call a function inside a loop."),
        ["Reuse"], L("function area(w, h) {", "  return w * h;", "}", "console.log(area(2, 3));", "console.log(area(4, 5));", "for (let i = 1; i <= 3; i++) {", "  console.log(area(i, 10));", "}"),
        ["Try it and press Run. The console shows `6` and `20`, then `10`, `20` and `30` from the loop.", "In the loop, `i` is a different argument each time."],
        ("js-function-reuse", "reuse"), [("area(2, 3); area(4, 5);", "Same function, different arguments.")]),
  learn("Variables that stay inside",
        P("A variable made inside a function is a local variable. It works only between the curly brackets of that function.*",
          "This is helpful. Two functions can both have a variable called `total`, and they do not get mixed up.",
          "To get a value out of a function, use `return`."),
        ["Local variable"], L("function bill(price) {", "  let tax = 2;", "  return price + tax;", "}", "console.log(bill(10));", "console.log(tax);"),
        ["This code has a mistake on purpose. Press Try it, then Run. It shows `12`, then an error.", "`tax` works only inside `bill`. Delete the last line to fix the program."],
        ("js-local-variable", "local"), [("let tax = 2;", "Inside a function, this is local.")], rem=5,
        py="Python has local variables too. A variable made inside a function is not available outside it."),
  quiz("Why is reuse a good idea?", ["You write and fix the code in one place", "The code runs faster each time you use it", "You can never get an error in your code", "The browser writes the function for you"], "One function means one place to write the code and one place to fix it."),
  quiz("", ["3, 5", "1, 1", "3, 3", "2, 4"], "The function adds 1 each time: 2 + 1 is 3, and 4 + 1 is 5.",
       code=L("function next(n) {", "  let answer = n + 1;", "  return answer;", "}", "console.log(next(2));", "console.log(next(4));")),
  fill("Show the price of 1, 2 and 3 tickets.", L("function cost(n) {", "  return n * 4;", "}", "[[for]] (let i = 1; i <= 3; i++) {", "  console.log([[cost]]([[i]]));", "}"), ["if", "return", "n"],
       "The for loop calls cost with 1, 2 and 3. n works only inside the function, so send i. The console shows 4, 8 and 12."),
  task("Spot the bug: out of reach", P("This should show `25`, but it stops with an error. `total` is made inside the function, so the last line cannot use it. Fix the last two lines."),
       L("function score(a, b) {", "  let total = a + b;", "  return total;", "}", "score(10, 15);", "console.log(total);"), "Store the answer first: let points = score(10, 15); Then show points.",
       [RUNS, RETURN, calls("score", 1), only("25")], L("function score(a, b) {", "  let total = a + b;", "  return total;", "}", "let points = score(10, 15);", "console.log(points);")),
  task("Your turn: dog years", P("Some people say that one human year is like 7 dog years. Define a function called `dogYears` with one parameter, `age`, that returns `age * 7`. Then use a `for` loop to show the answers for ages 1 to 4. The console should show `7`, `14`, `21` and `28`."),
       L("// Define dogYears(age)", "", "// Loop from 1 to 4"), "Write the function with return age * 7; Then write for (let i = 1; i <= 4; i++) { and show dogYears(i) inside it.",
       [makes("dogYears", "age"), RETURN, uses("for", 1, "Uses a for loop", "Call the function inside a <code>for</code> loop."), calls("dogYears", 1), only("7", "14", "21", "28"), logs_max(1), NOVAR, RUNS],
       L("function dogYears(age) {", "  return age * 7;", "}", "for (let i = 1; i <= 4; i++) {", "  console.log(dogYears(i));", "}"))),

 lesson("built-in-functions", "Built-in Functions", "Use functions that JavaScript has already made for you.",
  learn("Maths helpers",
        P("You do not have to write every function yourself. JavaScript has many built-in functions. You have used some already, such as `Math.random()` and `Math.floor()`.*",
          "`Math.round()` rounds to the nearest whole number.*",
          "`Math.max()` gives the largest of its arguments, and `Math.min()` gives the smallest."),
        ["Built-in function", "Math.round()"], L("console.log(Math.round(3.7));", "console.log(Math.round(3.2));", "console.log(Math.floor(3.7));", "console.log(Math.max(4, 9, 2));", "console.log(Math.min(4, 9, 2));"),
        ["Try it and press Run. The console shows `4`, `3`, `3`, `9` and `2`.", "Compare lines 1 and 3. `Math.round` and `Math.floor` give different answers for 3.7."],
        ("js-built-in", "builtin"), [("Math.round(3.7)", "Gives 4."), ("Math.max(4, 9)", "Gives the largest, 9."), ("Math.min(4, 9)", "Gives the smallest, 4.")]),
  learn("Text helpers",
        P("Strings have helpers too. Write a dot after the string and then the name of the helper.",
          "`.toUpperCase()` gives you a copy of the string in capital letters.*",
          "`.length` tells you how many characters the string has. It is not a function. It is a property, which means a fact about the string, so it has no round brackets.*"),
        [".toUpperCase()", ".length"], L('let pet = "guinea pig";', "console.log(pet.toUpperCase());", "console.log(pet.length);", "console.log(pet);"),
        ["Try it and press Run. The console shows `GUINEA PIG`, `10` and `guinea pig`.", "The space counts, so the length is 10. The last line shows that `pet` itself has not changed."],
        None, [("pet.toUpperCase()", "A copy in capital letters."), ("pet.length", "The number of characters.")], rem=6,
        py="Python uses `round(3.7)`, `max(4, 9)`, `pet.upper()` and `len(pet)`."),
  quiz("What does Math.round(6.8) give?", ["7", "6", "6.8", "8"], "6.8 is closer to 7 than to 6."),
  quiz("", ["5", "4", "2", "\"Hi Jo\""], "H, i, the space, J and o make 5 characters.",
       code=L('let text = "Hi Jo";', "console.log(text.length);")),
  fill("Show the best score, then shout the word win.", L("let best = Math.[[max]](7, 12);", "console.log(best);", 'let word = "win";', "let big = word.[[toUpperCase]][[()]];", "console.log(big);"), ["min", "toCapitals", "length"],
       "Math.max gives 12. toUpperCase is a function, so it needs ( ). The console shows 12 and WIN."),
  task("Spot the bug: extra brackets", P("This should show `6`, the number of letters in `planet`. But it stops with an error. Fix line 2."),
       L('let word = "planet";', "console.log(word.length());"), ".length is not a function. Take away the round brackets after it.",
       [RUNS, cond("\\.length\\b(?!\\s*\\()", "Uses .length with no brackets", "Write <code>word.length</code>."), only("6")], L('let word = "planet";', "console.log(word.length);")),
  task("Your turn: name badge", P("Show the name in capital letters. Then show how many characters it has. Then round `height` to the nearest whole number and show it. Use built-in helpers for all three. The console should show `ZARA`, `4` and `152`."),
       L('let name = "Zara";', "let height = 151.6;"), "Use name.toUpperCase(), then name.length, then Math.round(height).",
       [cond("\\.toUpperCase\\s*\\(", "Uses .toUpperCase()", "Use <code>name.toUpperCase()</code> for the capital letters."), cond("\\.length\\b", "Uses .length", "Use <code>name.length</code> to count the characters."),
        cond("Math\\.round\\s*\\(", "Uses Math.round()", "Use <code>Math.round(height)</code> to round the number."), only("ZARA", "4", "152"), RUNS],
       L('let name = "Zara";', "let height = 151.6;", "console.log(name.toUpperCase());", "console.log(name.length);", "console.log(Math.round(height));"))),

 lesson("arrow-functions", "A Peek at Arrow Functions", "Read a shorter way to write small functions.",
  learn("The same function, but shorter",
        P("You will often see small functions written with an arrow, `=>`. These are called arrow functions.*",
          "The parameter goes before the arrow and the answer goes after it. There is no word `function` and no word `return`.",
          "The function is stored in a `const`, so you call it in the normal way."),
        ["Arrow function"], L("const double = (n) => n * 2;", "console.log(double(4));", "console.log(double(10));"),
        ["Try it and press Run. The console shows `8` and `20`.", "Read line 1 like this: take in `n`, give back `n * 2`."],
        ("js-arrow-function", "arrow"), [("const double = (n) => n * 2;", "A short function that doubles n.")]),
  learn("Read some more",
        P("With two parameters, put a comma between them. With no parameters, write empty brackets, `()`.",
          "If the function needs more than one line, use curly brackets. Then you must write `return` yourself.",
          "In this course, you only need to read arrow functions. You can keep writing normal ones."),
        (), L("const add = (a, b) => a + b;", 'const hi = () => "Hello";', "const pay = (hours) => {", "  let money = hours * 12;", "  return money;", "};", "console.log(add(2, 5));", "console.log(hi());", "console.log(pay(3));"),
        ["Try it and press Run. The console shows `7`, `Hello` and `36`.", "Lines 1 and 2 have no curly brackets, so they need no `return`."],
        None, [("(a, b) => a + b", "Two parameters."), ('() => "Hello"', "No parameters.")], rem=7,
        py="An arrow function is like a Python `lambda`: `lambda n: n * 2`."),
  quiz("Which arrow function adds 1 to a number?", ["(n) => n + 1", "(n) = n + 1", "n + 1 => (n)", "(n) => { n + 1 }"], "The parameter comes first, then =>, then the answer. With curly brackets, it would need the word return."),
  quiz("", ["9", "3", "6", "n * n"], "square takes in 3 and gives back 3 * 3.",
       code=L("const square = (n) => n * n;", "console.log(square(3));")),
  quiz("", ["15", "10", "5", "undefined"], "minus takes in 20 and 5, in that order, and gives back 20 - 5.",
       code=L("const minus = (a, b) => a - b;", "console.log(minus(20, 5));")),
  fill("Write a short function that takes 10 off a price.", L("[[const]] sale = (p) [[=>]] p - 10;", "console.log([[sale]](50));"), ["function", ">=", "p"],
       "const stores the function, => makes it an arrow function, and sale(50) calls it. The console shows 40."),
  task("Spot the bug: the lost answer", P("This should show `30`, but it shows `undefined`. It has curly brackets, so something is missing. Fix line 2."),
       L("const triple = (n) => {", "  n * 3;", "};", "console.log(triple(10));"), "With curly brackets, you must write return n * 3;",
       [only("30"), uses("=>", 1, "Still an arrow function", "Keep the arrow, <code>=&gt;</code>, on line 1."), RUNS], L("const triple = (n) => {", "  return n * 3;", "};", "console.log(triple(10));")),
  task("Your turn: change the arrow", P("This arrow function adds 5. Change it so that it multiplies by 5. The console should show `20` and `35`."),
       L("const five = (n) => n + 5;", "console.log(five(4));", "console.log(five(7));"), "Change + to * on line 1.",
       [uses("=>", 1, "Uses an arrow function", "Keep the arrow, <code>=&gt;</code>, on line 1."), only("20", "35"), RUNS], L("const five = (n) => n * 5;", "console.log(five(4));", "console.log(five(7));"))),

 lesson("section-5-quiz-and-project", "Section 5 Quiz and Project", "Check what you know about functions, then build a Unit converter.",
  learn("Section 5 review", "<p>Time to check what you have learned in Section 5.</p><ol><li>Answer six quiz questions.</li><li>Fill in the gaps in one piece of code.</li><li>Build the project: Unit converter.</li></ol>",
        pic=("js-return", "return"), rem=8),
  quiz("True or false? A function runs as soon as you define it.", ["True", "False"], "Defining a function only stores it. It runs when you call it.", answer=1),
  quiz("In function area(w, h) { }, what are w and h?", ["Parameters", "Arguments", "Return values", "Built-in functions"], "They are the names inside the function that receive the values."),
  quiz("", ["8", "undefined", "16", "4"], "double(2) gives 4. Then double(4) gives 8.",
       code=L("function double(n) {", "  return n * 2;", "}", "let a = double(2);", "console.log(double(a));")),
  quiz("", ["small", "big", "big, small", "undefined"], "3 is not more than 5, so the first return is skipped and the second one runs.",
       code=L("function size(n) {", "  if (n > 5) {", '    return "big";', "  }", '  return "small";', "}", "console.log(size(3));")),
  quiz("Which one has no round brackets after it?", ["length", "toUpperCase", "Math.round", "Math.max"], "length is a property of a string, not a function."),
  quiz("A variable is made with let inside a function. Where can you use it?", ["Only inside that function", "Anywhere in the program", "Only in the last line", "Only in a loop"], "It is a local variable. Use return to get its value out."),
  fill("Work out the total cost, rounded to a whole number.", L("function cost(price, n) {", "  let total = price [[*]] n;", "  [[return]] Math.[[round]](total);", "}", "console.log(cost(2.4, 3));"), ["+", "let", "max"],
       "2.4 times 3 is about 7.2, and Math.round makes it 7."),
  task("Project: Unit converter", "<p>Build two functions that change one unit into another.</p><ul><li>Define <code>toCm(inches)</code>. It returns <code>inches * 2.54</code>, because one inch is 2.54 cm.</li>"
       "<li>Define <code>toF(c)</code>. It changes Celsius into Fahrenheit and returns <code>c * 9 / 5 + 32</code>.</li>"
       "<li>Call your functions to show these three lines: <code>10 inches = 25.4 cm</code>, then <code>20 C = 68 F</code>, then <code>7 inches is about 18 cm</code>.</li>"
       "<li>For the last line, use <code>Math.round</code> to round the answer.</li></ul>"
       "<p>Test your functions with values you know: 0 C is 32 F, and 100 C is 212 F.</p><p><strong>Extra challenge:</strong> use a loop to print a table for 1 to 10 inches.</p>",
       L("// Define toCm(inches)", "", "// Define toF(c)", "", "// Show the three lines"),
       "Start with function toCm(inches) { return inches * 2.54; }. Then store an answer, such as let a = toCm(10); and show `10 inches = ${a} cm`.",
       [makes("toCm", "inches"), makes("toF", "c"), uses("return", 2, "Both functions use return", "Each function must <code>return</code> its answer."),
        calls("toCm", 2), calls("toF", 1), cond("Math\\.round\\s*\\(", "Uses Math.round()", "Round the last answer with <code>Math.round( )</code>."),
        shows("10 inches = 25.4 cm", "20 C = 68 F", "7 inches is about 18 cm"), NOVAR, RUNS],
       L("function toCm(inches) {", "  return inches * 2.54;", "}", "function toF(c) {", "  return c * 9 / 5 + 32;", "}", "let a = toCm(10);", "let p = `10 inches = ${a} cm`;", "console.log(p);",
         "let b = toF(20);", "console.log(`20 C = ${b} F`);", "let d = Math.round(toCm(7));", "let s = `7 inches is about`;", "console.log(`${s} ${d} cm`);"),
       project=True)),
]


if __name__ == "__main__":
    for l in lessons:
        for s in l["steps"]:
            assert s.get("html", "").count("<!--term-->") == len(s.get("terms", [])), (l["id"], s.get("title"))
            for key in ("code", "starter", "solution"):
                for line in s.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", l["id"], key, repr(line))
    json.dump({"lessons": lessons}, open(JC / "section-5.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "section-5.json", "a").write("\n")
    print("lessons", len(lessons))
