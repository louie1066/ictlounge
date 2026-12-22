"""Builds content/js-course/section-4.json (JavaScript Basic, Section 4 Loops). Run: python3 scripts/make_js_section4.py
Same helpers and rules as make_js_section3.py (console mode, code lines 32 characters max, so that a for line can count in
steps; 32 still fits a 390px phone). Diagrams: make_js_diagrams.py (section_4). Notes: scripts/make_js_notes4.py reuses T, ALT and REM.
Key word cards and Remember points approved by Mark 22 Dec 2026."""
import json

import make_js_section2 as s2
from make_js_section1 import JC, L, RUNS, shows, has, lacks, uses, code_has
from make_js_section2 import NOVAR, T_, fill, lesson, quiz, task
from make_js_section3 import c, cond

MAX = 32   # longest code line, in characters

ALT = {
    "why": "Five lines or one loop? Without a loop, console.log(\"Hello\"); is written five times. With a loop, it is written once inside for (let i = 1; i <= 5; i++). Both show Hello five times. For 100 times, change one number in the loop.",
    "parts": "The three parts of a for loop, for (let i = 1; i <= 3; i++). Start: let i = 1 runs once. Test: i <= 3 is checked before every repeat. Step: i++ runs after every repeat. The code to repeat goes in the curly brackets.",
    "flow": "How a for loop runs. Start: let i = 1. Test: is i <= 3? If true, run the block, then do the step i++ and go back to the test. If false, the loop ends and JavaScript carries on with the next line.",
    "counting": "Three ways to count. Up: i starts at 1, with i <= 5 and i++, and gives 1, 2, 3, 4, 5. Down: i starts at 5, with i >= 1 and i--, and gives 5, 4, 3, 2, 1. In steps: i starts at 0, with i < 9 and i += 2, and gives 0, 2, 4, 6, 8.",
    "trace": "A trace table for adding 1 to 4. At the start, total is 0. When i is 1, total is 1. When i is 2, total is 3. When i is 3, total is 6. When i is 4, total is 10. After the loop, the console shows 10.",
    "while": "How a while loop runs. Ask: is coins < 10? If true, run the block, which has the update coins += 4, then ask again. If false, the loop ends. coins goes 0, 4, 8, 12. 12 is not less than 10, so the loop stops.",
    "filter": "A loop with an if inside. The loop counts 1 to 6, and the if asks: is i % 2 === 0? For 2, 4 and 6 the answer is true, so they are shown. For 1, 3 and 5 it is false, so they are skipped.",
    "break": "Endless loop or break? On the left, n starts at 1, the test is n > 0 and n goes up, so the test is always true and the loop never ends. On the right, break runs when i is 4, so the loop shows 1, 2 and 3 and then ends.",
}

T = {t["word"]: t for t in [
    T_("Loop", "Code that runs again and again.", "for (…) { }", "for"),
    T_("Iteration", "One run through the code in a loop.", "3 runs = 3 iterations", "3 iterations"),
    T_("for loop", "Repeats a block, using a start, a test and a step.", "for (let i = 1; i <= 3; i++) { }", "for"),
    T_("Counter", "The variable that counts the repeats, often called <code>i</code>.", "let i = 1", "i"),
    T_("Step", "The part that changes the counter after each repeat.", "i++"),
    T_("Count down", "Start high and take 1 away each time.", "for (let i = 5; i >= 1; i--) { }", "i--"),
    T_("+=", "Adds a number to a variable and stores the answer.", "i += 5", "+="),
    T_("Running total", "A total that grows each time the loop repeats.", "total += i;"),
    T_("Trace table", "A table that shows the value of each variable, step by step.", "i: 1, total: 1"),
    T_("while loop", "Repeats a block as long as its condition is true.", "while (coins < 10) { }", "while"),
    T_("Update", "A line in the loop that changes the value being tested.", "coins += 2;"),
    T_("Nested", "One block placed inside another block.", "for (…) { if (…) { } }", "if (…) { }"),
    T_("Multiple", "A number in a times table. It divides with no remainder.", "i % 3 === 0"),
    T_("Endless loop", "A loop that never stops, because its test never becomes false.", "while (true) { }", "true"),
    T_("break", "Ends the loop straight away.", "break;"),
]}

REM = {n: [c(x) for x in pts] for n, pts in {
    1: ["A loop saves you from writing the same line many times.", "To change the number of repeats, you change one number, not many lines."],
    2: ["The round brackets hold three parts: start, test and step.", "Put semicolons between the three parts, but not after the closing round bracket.",
        "JavaScript checks the test before every repeat. When it is false, the loop ends."],
    3: ["`i <= 5` includes 5, but `i < 5` stops at 4.", "To count down, use `>=` in the test and `i--` as the step.", "`i += 5` means the same as `i = i + 5`."],
    4: ["Set the total to 0 before the loop, not inside it.", "Show the total after the loop to see only the final answer.", "Use a trace table to find mistakes."],
    5: ["Use `for` when you know how many repeats you need. Use `while` when you do not.", "Something inside the loop must change the value being tested.",
        "If the condition is false at the start, the block never runs."],
    6: ["The `if` is checked again on every repeat.", "`i % 2 === 0` is true for even numbers.", "Each block needs its own closing curly bracket."],
    7: ["Check that the step moves the counter towards the end.", "`break` ends the whole loop, not just the `if`.", "If your code will not stop, press the Stop button."],
    8: ["A `for` loop has a start, a test and a step.", "Check the first and last lines of your output. Loops often run one time too many or too few."],
}.items()}

# learn() and P() from Section 2, pointed at this section's cards, alt text, Remember points and safe c()
s2.T, s2.ALT, s2.REM, s2.c = T, ALT, REM, c
learn, P = s2.learn, s2.P

FOR = uses("for", 1, "Uses a for loop", "Start with <code>for ( )</code> and its three parts.")
WHILE = uses("while", 1, "Uses a while loop", "Start with <code>while ( )</code> and a condition.")


def only(*lines):
    """output check: exactly these lines, in this order."""
    code = ", then ".join(f"<code>{l}</code>" for l in lines)
    return {**shows(*lines), "exact": True, "label": f"The console shows {', then '.join(lines)} and nothing else",
            "fail": f"The console must show only {code}, each on its own line."}


def logs_max(n):
    """No more than n console.log commands in the code: the loop does the repeating."""
    return {"type": "code_lacks", "pattern": "console\\.log(?:[\\s\\S]*console\\.log){%d}" % n, "label": "The loop does the repeating",
            "fail": f"Use no more than {n} <code>console.log</code> line{'s' if n > 1 else ''}. Let the loop repeat it."}


lessons = [
 lesson("why-loops", "Why Loops?", "Do a job many times without writing it many times.",
  learn("The same line again and again",
        P("Imagine you want to show Hello five times. You could write the same line five times. But what about 100 times?",
          "Computers are good at repeating things. A loop is code that runs again and again.*",
          "Write the line once, and the loop repeats it for you."),
        ["Loop"], L("for (let i = 1; i <= 5; i++) {", '  console.log("Hello");', "}"),
        ["Try it and press Run. The console shows `Hello` five times.", "Change `5` to `8` and run it again. You will learn what each part means in the next lesson."],
        ("js-why-loops", "why"), [("for (let i = 1; i <= 5; i++) { }", "Repeats the block 5 times.")]),
  learn("Counting the repeats",
        P("Each run through the code in a loop is called an iteration.*",
          "A loop can repeat more than one line. It repeats everything between `{` and `}`.",
          "Lines after the `}` are outside the loop, so they run once."),
        ["Iteration"], L("for (let i = 1; i <= 2; i++) {", '  console.log("Clap");', '  console.log("Stamp");', "}", 'console.log("Bow");'),
        ["Try it and press Run. There are 2 iterations, so Clap and Stamp are each shown twice.", "`Bow` is shown once, at the end."],
        None, [("}", "Ends the block that repeats.")], rem=1,
        py="Python writes `for i in range(5):`. JavaScript writes the start, the test and the step itself."),
  quiz("Why do coders use loops?", ["To repeat code without writing it again", "To store a value with a name", "To choose between two paths", "To make text bold"],
       "A loop repeats a block, so you write the code only once."),
  quiz("", ["Tick, Tick, Tick, Boom", "Tick, Boom, Tick, Boom, Tick, Boom", "Tick, Boom", "Boom, Boom, Boom"],
       "Tick is inside the loop, so it runs 3 times. Boom is after the }, so it runs once.",
       code=L("for (let i = 1; i <= 3; i++) {", '  console.log("Tick");', "}", 'console.log("Boom");')),
  fill("Show Go! four times.", L("for (let i = 1; i <= [[4]]; i++) {", '  [[console]].log("Go!");', "[[}]]"), ["1", "Console", ")"],
       "4 is the number of repeats, console.log shows the text, and } ends the block."),
  task("Spot the bug: Cheer in the wrong place", P("This should show `Cheer` three times and then `Goal` once. But `Goal` is shown three times. Fix it by moving one line."),
       L("for (let i = 1; i <= 3; i++) {", '  console.log("Cheer");', '  console.log("Goal");', "}"),
       "Goal should run once, so move its line below the }.",
       [FOR, only("Cheer", "Cheer", "Cheer", "Goal"), logs_max(2), RUNS],
       L("for (let i = 1; i <= 3; i++) {", '  console.log("Cheer");', "}", 'console.log("Goal");')),
  task("Your turn: six stars", P("Change the code so that it shows `Star` 6 times. Use the loop, not more `console.log` lines."),
       L("for (let i = 1; i <= 2; i++) {", '  console.log("Hello");', "}"), "Change the text to Star and change the 2 to 6.",
       [FOR, only(*["Star"] * 6), logs_max(1), RUNS],
       L("for (let i = 1; i <= 6; i++) {", '  console.log("Star");', "}"))),

 lesson("for-loops", "The for Loop", "Use a start, a test and a step to control a loop.",
  learn("Three parts",
        P("A `for` loop repeats a block. It has three parts in its round brackets: a start, a test and a step.*",
          "The start makes the counter. Coders often call it `i`.*",
          "The test asks if the loop should go round again. The step changes the counter after each repeat.*"),
        ["for loop", "Counter", "Step"], L("for (let i = 1; i <= 3; i++) {", "  console.log(i);", "}"),
        ["Try it and press Run. The console shows `1`, `2` and `3`.", "The start is `let i = 1`, the test is `i <= 3` and the step is `i++`."],
        ("js-for-parts", "parts"), [("let i = 1", "Start: makes the counter."), ("i <= 3", "Test: go round again?"), ("i++", "Step: adds 1 to the counter.")]),
  learn("What happens, in order",
        P("JavaScript does the start once. Then it checks the test. If the test is true, it runs the block, does the step and checks the test again.",
          "When the test is false, the loop ends.",
          "You can use the counter inside the block, just like any other variable."),
        (), L("for (let i = 1; i <= 3; i++) {", "  console.log(`Lap ${i}`);", "}", 'console.log("Finish");'),
        ["Try it and press Run. The console shows `Lap 1`, `Lap 2`, `Lap 3`, then `Finish`.", "After lap 3, `i` becomes 4. `4 <= 3` is false, so the loop ends."],
        ("js-for-flow", "flow"), [("`Lap ${i}`", "Uses the counter in some text.")], rem=2,
        py="`for i in range(1, 4):` gives 1, 2 and 3. In JavaScript you write that as `let i = 1; i <= 3; i++`."),
  quiz("Which part of a for loop runs only once?", ["The start", "The test", "The step", "The block"], "The start makes the counter once. The test is checked before every repeat."),
  quiz("", ["2, 3, 4", "2, 3", "1, 2, 3, 4", "2, 3, 4, 5"], "i starts at 2. The test i <= 4 is true for 2, 3 and 4.",
       code=L("for (let i = 2; i <= 4; i++) {", "  console.log(i);", "}")),
  fill("Count from 1 to 5. A long line can be split in two, like this one.", L("for ([[let]] i = 1;", "     i [[<=]] 5; [[i++]]) {", "  console.log(i);", "}"), ["const", ">=", "i--"],
       "let makes a counter that can change, <= 5 keeps going up to 5, and i++ adds 1."),
  task("Spot the bug: the wrong separators", P("This stops with an error. The three parts of the loop need the right mark between them. Fix it so that the console shows `1`, `2` and `3`."),
       L("for (let i = 1, i <= 3, i++) {", "  console.log(i);", "}"), "Change the two commas in the round brackets to semicolons.",
       [RUNS, FOR, only("1", "2", "3")], L("for (let i = 1; i <= 3; i++) {", "  console.log(i);", "}")),
  task("Your turn: rocket stages", P("Use a `for` loop to show `Stage 1`, `Stage 2`, `Stage 3` and `Stage 4`. Use the counter in your text."),
       L("// Write your for loop"), "Write for (let i = 1; i <= 4; i++) { and then console.log(`Stage ${i}`); inside it.",
       [FOR, only("Stage 1", "Stage 2", "Stage 3", "Stage 4"), logs_max(1), NOVAR, RUNS],
       L("for (let i = 1; i <= 4; i++) {", "  console.log(`Stage ${i}`);", "}"))),

 lesson("counting-up-down-steps", "Counting Up, Down and in Steps", "Change the three parts to count any way you like.",
  learn("Counting down",
        P("A loop does not have to go up. To count down, start high, test with `>=` and take 1 away each time.*",
          "Check the last number too. `i >= 1` includes 1, but `i > 1` stops at 2."),
        ["Count down"], L("for (let i = 5; i >= 1; i--) {", "  console.log(i);", "}", 'console.log("Lift off!");'),
        ["Try it and press Run. The console counts from `5` to `1`, then shows `Lift off!`", "Change `>=` to `>` and run it again. The `1` is missing."],
        ("js-counting", "counting"), [("for (let i = 5; i >= 1; i--) { }", "Counts down from 5 to 1.")]),
  learn("Counting in steps",
        P("To jump in twos, fives or tens, change the step. `+=` adds a number and stores the answer.*",
          "`-=` works the same way, but it takes a number away."),
        ["+="], L("for (let i = 0; i < 9; i += 2) {", "  console.log(i);", "}"),
        ["Try it and press Run. The console shows `0`, `2`, `4`, `6` and `8`.", "Change the step to `i += 3` and run it again. Now it shows `0`, `3` and `6`."],
        None, [("i += 2", "Adds 2 to i."), ("i -= 2", "Takes 2 away from i.")], rem=3,
        py="Python uses `range(0, 9, 2)` to count in twos. The end number, 9, is left out in both languages here, because the test is `i < 9`."),
  quiz("Which step counts up in tens?", ["i += 10", "i++", "i + 10", "i -= 10"], "i += 10 adds 10 and stores the answer. i + 10 works it out but does not store it."),
  quiz("", ["3, 2, 1, 0", "3, 2, 1", "0, 1, 2, 3", "2, 1, 0"], "i starts at 3 and goes down. i >= 0 is still true for 0, so 0 is shown.",
       code=L("for (let i = 3; i >= 0; i--) {", "  console.log(i);", "}")),
  fill("Count down from 8 in twos: 8, 6, 4, 2.", L("for (let i = [[8]];", "     i [[>]] 0; i [[-=]] 2) {", "  console.log(i);", "}"), ["2", "<", "+="],
       "Start at 8, keep going while i is more than 0, and take 2 away each time."),
  task("Spot the bug: one short", P("This should show 1 to 5, but it stops at 4. Fix the test."),
       L("for (let i = 1; i < 5; i++) {", "  console.log(i);", "}"), "i < 5 leaves out 5. Use <= instead.",
       [FOR, only("1", "2", "3", "4", "5"), logs_max(1), RUNS], L("for (let i = 1; i <= 5; i++) {", "  console.log(i);", "}")),
  task("Your turn: odd numbers", P("Use a `for` loop that counts in twos to show the odd numbers `1`, `3`, `5` and `7`."),
       L("// Count in twos from 1"), "Start with let i = 1, test i < 8 and use i += 2 as the step.",
       [FOR, only("1", "3", "5", "7"), logs_max(1), NOVAR, RUNS],
       L("for (let i = 1; i < 8; i += 2) {", "  console.log(i);", "}"))),

 lesson("adding-up", "Adding Up in a Loop", "Keep a running total, and follow it in a trace table.",
  learn("A running total",
        P("A loop can add up lots of numbers. Make a variable called `total` and set it to 0. Then add to it on every repeat.*",
          "Show `total` after the loop, when all the adding is done."),
        ["Running total"], L("let total = 0;", "for (let i = 1; i <= 4; i++) {", "  total += i;", "}", "console.log(total);"),
        ["Try it and press Run. The console shows `10`, because 1 + 2 + 3 + 4 = 10.", "Change `4` to `9` and run it again. Now it shows `45`."],
        None, [("let total = 0;", "Set the total before the loop."), ("total += i;", "Adds i to the total.")]),
  learn("Follow it with a trace table",
        P("How do you know what a loop does? Follow it one step at a time and write down each value. This is called a trace table.*",
          "You can also make the computer show the values. Put a `console.log` inside the loop."),
        ["Trace table"], L("let total = 0;", "for (let i = 1; i <= 4; i++) {", "  total += i;", "  console.log(`${i}: ${total}`);", "}"),
        ["Try it and press Run. The console shows `1: 1`, `2: 3`, `3: 6` and `4: 10`.", "Compare each line with the trace table in the picture."],
        ("js-trace-total", "trace"), [("console.log(`${i}: ${total}`);", "Shows both values on each repeat.")], rem=4,
        py="`total += i` is the same in Python. Python also has `sum()`, but JavaScript does not."),
  quiz("Where should let total = 0; go?", ["Before the loop", "Inside the loop", "After the loop", "In the round brackets"],
       "Inside the loop, total would go back to 0 on every repeat."),
  quiz("", ["6", "3", "1, 3, 6", "0"], "total goes 1, 3, 6. It is shown only once, after the loop.",
       code=L("let total = 0;", "for (let i = 1; i <= 3; i++) {", "  total += i;", "}", "console.log(total);")),
  fill("Save 5 coins a week for 4 weeks.", L("let coins = [[0]];", "for (let w = 1; w <= 4; w++) {", "  coins [[+=]] [[5]];", "}", "console.log(coins);"), ["1", "=", "w"],
       "Start at 0 and add 5 on each of the 4 repeats. The console shows 20."),
  task("Spot the bug: the total starts again", P("This should add 1 to 5 and show `15`, but it stops with an error. The total is in the wrong place. Move one line."),
       L("for (let i = 1; i <= 5; i++) {", "  let total = 0;", "  total += i;", "}", "console.log(total);"),
       "Move let total = 0; above the loop.",
       [RUNS, FOR, cond("let\\s+total\\s*=\\s*0[\\s\\S]*\\bfor\\b", "Sets total to 0 before the loop", "Put <code>let total = 0;</code> above the <code>for</code> line."), only("15")],
       L("let total = 0;", "for (let i = 1; i <= 5; i++) {", "  total += i;", "}", "console.log(total);")),
  task("Your turn: add 1 to 10", P("Use a loop to add up all the numbers from 1 to 10. Show only the final total, which is `55`."),
       L("let total = 0;", "// Your loop"), "Write for (let i = 1; i <= 10; i++) { with total += i; inside. Show total after the }.",
       [FOR, cond("total\\s*\\+=\\s*\\w|total\\s*=\\s*total\\s*\\+|total\\s*=\\s*\\w+\\s*\\+\\s*total", "Adds to total", "Write <code>total += i;</code> inside the loop."), only("55"), NOVAR, RUNS],
       L("let total = 0;", "for (let i = 1; i <= 10; i++) {", "  total += i;", "}", "console.log(total);"))),

 lesson("while-loops", "while Loops", "Repeat as long as a condition is true.",
  learn("Repeat while it is true",
        P("Sometimes you do not know how many repeats you need. You only know when to stop. Use a `while` loop.*",
          "It looks like an `if`, but it goes back and checks the condition again and again.",
          "A line inside the loop must change the value you are testing. This is the update.*"),
        ["while loop", "Update"], L("let coins = 0;", "while (coins < 10) {", "  coins += 4;", "  console.log(coins);", "}"),
        ["Try it and press Run. The console shows `4`, `8` and `12`.", "When `coins` is 12, the condition is false, so the loop ends."],
        ("js-while-flow", "while"), [("while (coins < 10) { }", "Repeats while the condition is true.")]),
  learn("for or while?",
        P("Use `for` when you can count the repeats, such as 5 laps. Use `while` when you wait for something to happen, such as rolling a 6.",
          "The next program rolls a dice until it gets a 6. Nobody knows how many rolls it will take."),
        (), L("let roll = 0;", "while (roll !== 6) {", "  let r = Math.random() * 6;", "  roll = Math.floor(r) + 1;", "  console.log(roll);", "}"),
        ["Try it and press Run several times. The last number is always `6`.", "`roll` starts at 0, so the condition is true at first and the loop can begin."],
        None, [("while (roll !== 6) { }", "Repeats until roll is 6.")], rem=5,
        py="Python has the same loop: `while coins < 10:`. JavaScript adds `( )` and `{ }`."),
  quiz("What happens if a while condition is false at the start?", ["The block never runs", "The block runs once", "The loop never ends", "You get an error"],
       "The condition is checked before the first repeat, so the block is skipped."),
  quiz("", ["16", "8", "10", "2, 4, 8, 16"], "n goes 1, 2, 4, 8, 16. 16 is not less than 10, so the loop ends. n is shown once, after the loop.",
       code=L("let n = 1;", "while (n < 10) {", "  n = n * 2;", "}", "console.log(n);")),
  fill("Eat the biscuits until there are none left.", L("let left = 3;", "[[while]] (left [[>]] 0) {", '  console.log("Yum");', "  [[left--]];", "}"), ["if", "<", "left++"],
       "while repeats as long as left is more than 0, and left-- takes 1 away each time. The console shows Yum three times."),
  task("Spot the bug: going the wrong way", P("The battery starts at 3 and should go down to 0. The console should show `3`, `2` and `1`. But this loop never ends. Fix the update.")
       + "<p>The course stops the loop for you after about 2 seconds.</p>",
       L("let power = 3;", "while (power > 0) {", "  console.log(power);", "  power++;", "}"), "power++ makes it bigger. Take 1 away with power-- instead.",
       [WHILE, RUNS, only("3", "2", "1")], L("let power = 3;", "while (power > 0) {", "  console.log(power);", "  power--;", "}")),
  task("Your turn: fill the bath", P("The bath holds 50 litres. Use a `while` loop to add 15 litres at a time as long as `water` is less than 50. Show `water` on each repeat. The console should show `15`, `30`, `45` and `60`."),
       L("let water = 0;", "// Your while loop"), "Write while (water < 50) { then water += 15; then console.log(water); and close it with }.",
       [WHILE, cond("water\\s*<\\s*50|50\\s*>\\s*water", "Tests if water is less than 50", "Use the condition <code>water &lt; 50</code>."),
        only("15", "30", "45", "60"), logs_max(1), NOVAR, RUNS],
       L("let water = 0;", "while (water < 50) {", "  water += 15;", "  console.log(water);", "}"))),

 lesson("loops-with-if", "Loops with if Inside", "Make a choice on every repeat.",
  learn("An if in a loop",
        P("You can put an `if` inside a loop. One block inside another is called nested.*",
          "The loop goes through the numbers. On each repeat, the `if` decides what to do with that number.",
          "Indent the inner block by two more spaces, so that you can see which `}` closes which block."),
        ["Nested"], L("for (let i = 1; i <= 6; i++) {", "  if (i % 2 === 0) {", "    console.log(i);", "  }", "}"),
        ["Try it and press Run. The console shows the even numbers `2`, `4` and `6`.", "Change `0` to `1` and run it again. Now it shows the odd numbers."],
        ("js-loop-if", "filter"), [("if (i % 2 === 0) { }", "True for even numbers.")]),
  learn("Fizz",
        P("In the game Fizz, players count up but say Fizz for every number in the 3 times table. These numbers are multiples of 3.*",
          "Add `else` to show the other numbers as normal."),
        ["Multiple"], L("for (let i = 1; i <= 6; i++) {", "  if (i % 3 === 0) {", '    console.log("Fizz");', "  } else {", "    console.log(i);", "  }", "}"),
        ["Try it and press Run. The console shows `1`, `2`, `Fizz`, `4`, `5` and `Fizz`.", "Change `3` to `2` and run it again."],
        None, [("i % 3 === 0", "True for multiples of 3.")], rem=6,
        py="Python shows nesting with indentation only. In JavaScript, count the `{` and `}`: there must be the same number of each."),
  quiz("Which condition is true for multiples of 5?", ["i % 5 === 0", "i % 5 === 1", "i / 5 === 0", "i === 5"], "A multiple of 5 divides by 5 with no remainder."),
  quiz("", ["2", "4", "3", "1"], "3 and 4 are more than 2, so count goes up twice.",
       code=L("let count = 0;", "for (let i = 1; i <= 4; i++) {", "  if (i > 2) {", "    count++;", "  }", "}", "console.log(count);")),
  fill("Say Buzz for multiples of 5.", L("for (let i = 1; i <= 10; i++) {", "  [[if]] (i [[%]] 5 === [[0]]) {", '    console.log("Buzz");', "  }", "}"), ["for", "/", "5"],
       "i % 5 gives the remainder. It is 0 for 5 and 10, so Buzz is shown twice."),
  task("Spot the bug: a missing bracket", P("This should show `1`, `3` and `5`, but it stops with an error. Count the curly brackets and fix it."),
       L("for (let i = 1; i <= 5; i++) {", "  if (i % 2 === 1) {", "    console.log(i);", "}"), "There are two { but only one }. Add another } to close the if.",
       [RUNS, FOR, only("1", "3", "5")], L("for (let i = 1; i <= 5; i++) {", "  if (i % 2 === 1) {", "    console.log(i);", "  }", "}")),
  task("Your turn: jump over the 4s", P("Count from 1 to 8. Show `Jump` for every multiple of 4, and show the number for all the others."),
       L("// Your loop with an if"), "Use for (let i = 1; i <= 8; i++) {. Inside it, write if (i % 4 === 0) { show Jump } else { show i }.",
       [FOR, cond("%\\s*4\\b", "Finds the remainder with % 4", "Use <code>i % 4 === 0</code> as your condition."),
        only("1", "2", "3", "Jump", "5", "6", "7", "Jump"), logs_max(2), NOVAR, RUNS],
       L("for (let i = 1; i <= 8; i++) {", "  if (i % 4 === 0) {", '    console.log("Jump");', "  } else {", "    console.log(i);", "  }", "}"))),

 lesson("endless-loops-and-break", "Endless Loops and break", "Fix a loop that never stops, and end a loop early on purpose.",
  learn("The loop that never ends",
        P("If the test never becomes false, the loop never stops. This is called an endless loop. It can freeze a web page.*",
          "This happens when the step goes the wrong way, or when you forget the update.",
          "Do not worry. In this course, a loop that runs for more than 2 seconds is stopped for you. You can also press the Stop button."),
        ["Endless loop"], L("let n = 1;", "while (n > 0) {", "  n++;", "}", 'console.log("Done");'),
        ["This code has a mistake on purpose. Press Try it, then Run, and read the message.", "`n` starts above 0 and only gets bigger, so `n > 0` is always true. Change line 2 to `n < 5` to fix it."],
        ("js-endless-break", "break"), [("while (n < 5) { }", "A test that can become false.")]),
  learn("Leaving early with break",
        P("Sometimes you want to leave a loop before it finishes. For example, stop looking when you have found your keys. The word `break` ends the loop straight away.*",
          "It is normally put inside an `if`."),
        ["break"], L("for (let i = 1; i <= 9; i++) {", "  if (i === 4) {", "    break;", "  }", "  console.log(i);", "}", 'console.log("End");'),
        ["Try it and press Run. The console shows `1`, `2`, `3`, then `End`.", "When `i` is 4, `break` ends the loop, so 4 is never shown."],
        None, [("break;", "Ends the loop now.")], rem=7,
        py="Python has `break` too, and it works in the same way."),
  quiz("Which loop never ends?", ["for (let i = 1; i > 0; i++) { }", "for (let i = 1; i < 9; i++) { }", "for (let i = 9; i > 0; i--) { }", "for (let i = 1; i < 0; i++) { }"],
       "i starts at 1 and goes up, so i > 0 is always true. When the test is i < 0, the block never runs at all."),
  quiz("", ["5, 4, End", "5, 4, 3, End", "5, 4, 3, 2, 1, End", "5, 4"], "When i is 3, break ends the loop before the number is shown. End is outside the loop, so it still runs.",
       code=L("for (let i = 5; i >= 1; i--) {", "  if (i === 3) {", "    break;", "  }", "  console.log(i);", "}", 'console.log("End");')),
  fill("Stop saving when there are 20 coins or more.", L("let coins = 0;", "while (true) {", "  coins [[+=]] 5;", "  [[if]] (coins >= 20) {", "    [[break]];", "  }", "}", "console.log(coins);"), ["-=", "stop", "else"],
       "while (true) would never end by itself, so break is needed. The console shows 20."),
  task("Spot the bug: no way out", P("This should count `1`, `2`, `3`, but the loop never ends. Something is missing. Add one line."),
       L("let i = 1;", "while (i <= 3) {", "  console.log(i);", "}"), "Nothing changes i. Add i++; inside the loop, after console.log(i);",
       [RUNS, WHILE, only("1", "2", "3")], L("let i = 1;", "while (i <= 3) {", "  console.log(i);", "  i++;", "}")),
  task("Your turn: find the treasure", P("Search boxes 1 to 9. Show each box number, but if the box is number 5, show `Treasure!` and stop with `break`. The console should show `1`, `2`, `3`, `4`, then `Treasure!`"),
       L("for (let i = 1; i <= 9; i++) {", "  // Test for box 5 here", "  console.log(i);", "}"), "Before console.log(i), write if (i === 5) { with console.log(\"Treasure!\"); and break; inside it.",
       [FOR, uses("break", 1, "Uses break", "Put <code>break;</code> inside your <code>if</code> block."), cond("i\\s*===\\s*5|5\\s*===\\s*i", "Tests if i is 5", "Use the condition <code>i === 5</code>."),
        only("1", "2", "3", "4", "Treasure!"), logs_max(2), RUNS],
       L("for (let i = 1; i <= 9; i++) {", "  if (i === 5) {", '    console.log("Treasure!");', "    break;", "  }", "  console.log(i);", "}"))),

 lesson("section-4-quiz-and-project", "Section 4 Quiz and Project", "Check what you know about loops, then build a Times table printer.",
  learn("Section 4 review", "<p>Time to check what you have learned in Section 4.</p><ol><li>Answer six quiz questions.</li><li>Fill in the gaps in one piece of code.</li><li>Build the project: Times table printer.</li></ol>",
        pic=("js-for-parts", "parts"), rem=8),
  quiz("True or false? The step of a for loop runs before the block.", ["True", "False"], "The test is checked first, then the block runs, and then the step.", answer=1),
  quiz("How many times does this repeat? for (let i = 0; i < 4; i++) { }", ["4", "3", "5", "0"], "i is 0, 1, 2 and 3. That is 4 repeats."),
  quiz("", ["6, 4, 2", "6, 5, 4, 3, 2, 1", "6, 4, 2, 0", "4, 2, 0"], "i goes down in twos. When i is 0, the test i > 0 is false, so 0 is not shown.",
       code=L("for (let i = 6; i > 0; i -= 2) {", "  console.log(i);", "}")),
  quiz("", ["12", "3", "4", "4, 8, 12"], "4 is added on each of the 3 repeats. sum is shown once, at the end.",
       code=L("let sum = 0;", "for (let i = 1; i <= 3; i++) {", "  sum += 4;", "}", "console.log(sum);")),
  quiz("You want to keep asking until the password is right. Which loop fits best?", ["while", "for", "if", "else"], "You do not know how many tries it will take, so use while."),
  quiz("What does break do?", ["Ends the loop", "Skips one line", "Pauses for a second", "Starts the loop again"], "break ends the loop straight away. JavaScript carries on after the closing bracket."),
  fill("Add up the even numbers from 1 to 6.", L("let sum = 0;", "for (let i = 1; i <= 6; [[i++]]) {", "  if (i % 2 [[===]] 0) {", "    sum [[+=]] i;", "  }", "}", "console.log(sum);"), ["i--", "=", "++"],
       "2, 4 and 6 have no remainder when divided by 2. They add up to 12."),
  task("Project: Times table printer", "<p>Print a times table for any number.</p><ul><li>Keep the number in <code>n</code>. Submit checks your code with 7.</li><li>Use a <code>for</code> loop to count from 1 to 10.</li>"
       "<li>Show each line like this: <code>1 x 7 = 7</code>, then <code>2 x 7 = 14</code>, up to <code>10 x 7 = 70</code>.</li><li>After the loop, show <code>Finished!</code></li></ul>"
       "<p>Then change <code>n</code> and print a different table with <strong>Run</strong>.</p><p><strong>Extra challenge:</strong> add up all the answers and show the total at the end.</p>",
       L("const n = 7;", "// Your loop"), "Inside the loop, write let a = i * n; then build the line with `${i} x ${n} = ${a}` and show it. Put Finished! after the }.",
       [FOR, cond("\\bi\\s*\\*\\s*n\\b|\\bn\\s*\\*\\s*\\w+|\\b\\w+\\s*\\*\\s*n\\b|\\+=\\s*n\\b", "Works out each answer from n", "Use <code>i * n</code>, so that the table changes when <code>n</code> changes."),
        shows("1 x 7 = 7", "2 x 7 = 14", "3 x 7 = 21", label="Starts with 1 x 7 = 7, then 2 x 7 = 14, then 3 x 7 = 21"),
        has("10 x 7 = 70", "Ends the table with 10 x 7 = 70", "The last line of the table must be <code>10 x 7 = 70</code>. Check the test in your loop."),
        lacks("11 x 7", "Stops after 10", "The table goes one line too far. Check the test in your loop."),
        shows("10 x 7 = 70", "Finished!", label="Shows Finished! after the table", fail="Put <code>Finished!</code> after the closing bracket of the loop."),
        logs_max(3), NOVAR, RUNS],
       L("const n = 7;", "for (let i = 1; i <= 10; i++) {", "  let a = i * n;", "  let s = `${i} x ${n} = ${a}`;", "  console.log(s);", "}", 'console.log("Finished!");'),
       project=True)),
]


if __name__ == "__main__":
    for l in lessons:
        for s in l["steps"]:
            for key in ("code", "starter", "solution"):
                for line in s.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", l["id"], key, repr(line))
    json.dump({"lessons": lessons}, open(JC / "section-4.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "section-4.json", "a").write("\n")
    print("lessons", len(lessons))
