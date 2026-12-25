"""Builds content/flowchart-course/notes-4.json (Flowcharts Basic, Section 4 notes: the same theory in full, for revision and printing).
Key word cards, alt text, Remember points and flowcharts come from make_flowchart_section4.py. Run: python3 scripts/make_flowchart_notes4.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_flowchart_notes1 import im, save_notes   # noqa: E402
from make_flowchart_notes2 import ptask   # noqa: E402
from make_flowchart_notes3 import bad, points   # noqa: E402
from make_flowchart_section4 import (BOX, CANS, DICE, DOOR, EVERY, PY_ROCKET, REM4, ROCKET, T4, TILL, WHILE_ROCKET, chart, grow, laid_out, out, pair, py, rows, run, same, signs, trace, until)   # noqa: E402


def terms4(*names):
    return [{"term": T4[n]["word"], "say": T4[n]["say"], "eg": T4[n]["eg"]} for n in names]


def ltask(level, title, text, answer, cases, *explain, symbols=EVERY, **more):
    """A program with a loop, to draw on the notes page."""
    return ptask(level, title, signs(text), answer, cases, *[signs(e) for e in explain], symbols=symbols, checks=["decision", "loop"], **more)


def ntrace(*args, **more):      # a trace table to fill in on the notes page
    t = trace(*args, **more)
    return {k: v for k, v in t.items() if k != "type"}


CLAPS = ["Claps ← 1", *until("Claps > 3?", "OUTPUT Claps", "Claps ← Claps + 1"), *out("Well done")]
TENS = ["Count ← 10", *until("Count > 50?", "OUTPUT Count", "Count ← Count + 10")]
LAPS = ["INPUT Laps", *until("Laps = 0?", "OUTPUT Laps", "Laps ← Laps - 1"), *out("Finish")]
STEPS = ["Total ← 0", *until("Steps = 0?", "INPUT Steps", "Total ← Total + Steps"), "OUTPUT Total"]
COINS = ["Total ← 0", *until("Coin = 0?", "INPUT Coin", "Total ← Total + Coin"), "OUTPUT Total"]
JUMPS = ["Total ← 0", "Count ← 0", *until("Count = 3?", "INPUT Jump", "Total ← Total + Jump", "Count ← Count + 1"), "OUTPUT Total"]
AGE = [*until("Age >= 0?", "INPUT Age"), 'OUTPUT "Age: ", Age']
MONTH = [*until("Month >= 1 AND Month <= 12?", "INPUT Month"), *out("Thank you")]
GUESS = ["Tries ← 0", *until("Guess = 7?", "INPUT Guess", "Tries ← Tries + 1"), "OUTPUT Tries"]
EVENS = ["Number ← 2", *until("Number > 8?", "OUTPUT Number", "Number ← Number + 2")]
TREE = ["Height ← 1", "Year ← 0", *until("Height > 10?", "Height ← Height * 2", "Year ← Year + 1"), "OUTPUT Year"]
POWER = ["INPUT Number", "Answer ← 1", *until("Number = 0?", "Answer ← Answer * 2", "Number ← Number - 1"), "OUTPUT Answer"]
BUS = ["Stop ← 1", "WHILE Stop <= 3? DO", "OUTPUT Stop", "Stop ← Stop + 1", "ENDWHILE", *out("School")]
EGGS = ["INPUT Eggs", "WHILE Eggs >= 6? DO", *out("Box"), "Eggs ← Eggs - 6", "ENDWHILE", "OUTPUT Eggs"]
BATH = ["Water ← 0", *until("Water >= 100?", "INPUT Bucket", "Water ← Water + Bucket"), *out("Full")]
WALK = ["Total ← 0", "Days ← 0", *until("Total >= 20?", "INPUT Km", "Total ← Total + Km", "Days ← Days + 1"), "OUTPUT Days"]
SPEND = ["INPUT Money", "Items ← 0", *until("Money <= 0?", "INPUT Price", "Money ← Money - Price", "Items ← Items + 1"), "OUTPUT Items"]

PY_BUS = ["stop = 1", "while stop <= 3:", "    print(stop)", "    stop = stop + 1", 'print("School")']
PY_EGGS = ["eggs = int(input())", "while eggs >= 6:", '    print("Box")', "    eggs = eggs - 6", "print(eggs)"]
PY_LAPS = ["laps = int(input())", "while laps > 0:", "    print(laps)", "    laps = laps - 1", 'print("Finish")']
LAPS_W = ["INPUT Laps", "WHILE Laps > 0? DO", "OUTPUT Laps", "Laps ← Laps - 1", "ENDWHILE", *out("Finish")]




CONCEPTS = [
 {"id": "counting-loops", "lesson": "count-with-a-loop", "title": "Counting loops",
  "intro": signs("<p>A loop does the same steps again and again. This is called <strong>iteration</strong>. A <strong>counter</strong> is a variable that keeps count, so the program knows when to stop.</p>"
           "<p><strong>Count ← Count - 1</strong> means: take the old count, take away 1, and store the answer back in Count.</p>"
           + rows(("Starting value", "Count ← 5", "Count ← 1"), ("Change", "Count ← Count - 1", "Count ← Count + 1"), ("Question", "Count = 0?", "Count > 5?"), heads=("Part", "Count down from 5", "Count up to 5"))),
  "terms": terms4("Iteration", "Counter"),
  "steps": points("Start: give the counter its first value, before the loop.", "Do: do the step, such as an output.", "Change: add to the counter or take away from it.", "Ask: is it finished? No goes back to the step. Yes goes on.", "Test it: is the first number right? Is the last number right?"),
  "images": [im("counting-loop", 580), im("counter-parts")],
  "example": {"title": "rocket countdown", "intro": "<p>Watch the counter go from 5 to 0.</p>", "watch": run(chart("Rocket countdown", *ROCKET), scene="rocket"),
              "explain": points("Count begins at 5.", "The program shows 5. Then Count is 4.", "4 is not 0, so the program goes back to the output.", "This happens five times. The last number on the screen is 1.", "Now Count is 0. The program leaves the loop and shows the message.")},
  "mistakes": [bad("Count ← 5 is inside the loop", "The counter goes back to 5 each time, so the loop never ends.", "Put Count ← 5 before the loop"),
               bad("No box changes the counter", "The answer to the question is always No.", "Count ← Count - 1 in the loop"),
               bad("To show 1 to 5, ask Count = 5?", "Count is already 5 before the program shows 5. So 5 is missing.", "Count > 5?")],
  "remember": REM4[1],
  "practice": [
    ltask("Easy", "Clap three times", "This program should show 1, 2, 3 and then Well done. But it stops too early. Tap the diamond and choose the right question.", CLAPS, [([], [1, 2, 3, "Well done"])], "After 3, Claps is 4. So 4 is the first Yes.", start="\n".join(CLAPS).replace("> 3", "= 3"), symbols=("decision",), extra=["Claps = 3?", "Claps < 3?"]),
    ltask("Medium", "Count in tens", "Draw the whole program. It shows 10, 20, 30, 40 and 50. Then it stops.", TENS, [([], [10, 20, 30, 40, 50])], "The counter begins at 10 and adds 10 each time.", "After 50, Count is 60. So ask if it is more than 50.", extra=["Count ← Count + 1", "Count = 50?"]),
    ltask("Challenge", "Laps to go", "Draw the whole program. You type the number of laps in a race. It counts down to 1. Then it shows: Finish.", LAPS, [([3], [3, 2, 1, "Finish"]), ([1], [1, "Finish"]), ([4], [4, 3, 2, 1, "Finish"])], "The input gives the counter its starting value.", "Show the number before you change it.", extra=["Laps ← Laps + 1", "Laps = 1?"])]},

 {"id": "totals", "lesson": "keep-a-total", "title": "Totals",
  "intro": signs("<p>A <strong>total</strong> adds up values, one at a time. The most important box is <strong>Total ← Total + Price</strong>. Say it like this: take the old total, add the price, store it back in Total.</p>"
           + rows(("0", "4", "0 + 4 = 4"), ("4", "3", "4 + 3 = 7"), ("7", "2", "7 + 2 = 9"), heads=("Old total", "Price", "New total"))
           + "<p>The first sum needs an old total too. So give Total the <strong>starting value</strong> 0 before the loop.</p>"
           "<p>If nobody knows how many values there are, use 0 to stop. Type 0 when there is nothing more.</p>"),
  "terms": terms4("Total", "Starting value"),
  "steps": points("Before the loop: Total ← 0.", "In the loop: input a value.", "In the loop: add the value to the total.", "Ask if it is the last value. For No, go back to the input.", "After the loop: show the total."),
  "images": [im("total-parts")],
  "example": {"title": "the shop till", "intro": "<p>You buy three things. Type 0 to finish.</p>", "watch": run(chart("The shop till", *TILL), {"4, 3, 2, 0": [4, 3, 2, 0], "10, 5, 0": [10, 5, 0]}, "till", pick="Prices"),
              "explain": points("Total begins at 0.", "4 goes in. 0 + 4 is 4.", "3 goes in. 4 + 3 is 7. Then 2 goes in, and the total is 9.", "0 means no more. Adding 0 changes nothing.", "The program leaves the loop and shows 9.")},
  "mistakes": [bad("Total ← 0 inside the loop", "The program forgets all the old prices, each time round.", "Total ← 0 before the loop"),
               bad("Total ← Price", "This keeps only the last price. It does not add.", "Total ← Total + Price"),
               bad("OUTPUT Total inside the loop", "The screen shows every total on the way, not only the answer.", "OUTPUT Total after the loop")],
  "remember": REM4[2],
  "practice": [
    ltask("Easy", "Step counter", "You type how many steps you walk each hour, and 0 to finish. The box that adds the steps is wrong. Tap it and put it right.", STEPS, [([500, 200, 0], [700]), ([1000, 0], [1000]), ([10, 20, 30, 0], [60])], "Add the new steps to the old total.", start="\n".join(STEPS).replace("Total + Steps", "Total + 1"), symbols=("process",), extra=["Total ← Total + 1", "Total ← Steps"]),
    ltask("Medium", "Count your coins", "Draw the whole program. Type the value of each coin, and 0 to finish. It shows how much money you have.", COINS, [([5, 2, 1, 0], [8]), ([10, 0], [10]), ([2, 2, 2, 2, 0], [8]), ([0], [0])], "It works like the shop till.", "The total begins at 0, before the loop.", extra=["Total ← Coin", "Total = 0?"]),
    ltask("Challenge", "Three jumps", "Draw the whole program. In a contest, each person jumps 3 times. Type how far each jump is. The program shows the total. You need a total <strong>and</strong> a counter.", JUMPS, [([4, 5, 3], [12]), ([2, 2, 2], [6]), ([10, 0, 1], [11])], "Total adds the jumps. Count adds 1 each time.", "Stop when Count is 3. Both variables begin at 0.", extra=["Count ← Count + Jump", "Jump = 3?"])]},

 {"id": "check-and-ask-again", "lesson": "ask-again", "title": "Check and ask again",
  "intro": signs("<p>People make mistakes when they type. A good program checks the answer. If it is wrong, the program asks again.</p>"
           "<p>The question in the diamond describes a <strong>good</strong> answer. Yes is the way out. No goes back to the <strong>input</strong>.</p>"
           "<p>If nothing in the loop can change the answer, the loop never stops. This is an <strong>infinite loop</strong>.</p>"
           + rows(("The password is tiger7", 'Password = "tiger7"?'), ("From 1 to 6", "Number >= 1 AND Number <= 6?"), ("10 or more", "Number >= 10?"), heads=("A good answer", "Question"))),
  "terms": terms4("Infinite loop"),
  "steps": points("Ask for the value. This is an input.", "Write a condition that is true for a good answer.", "Join the No arrow back to the input.", "Put the next step on the Yes arrow.", "Test it with a good answer. Then test it with two bad answers and a good one."),
  "images": [im("back-to-the-input", 626)],
  "example": {"title": "the password", "intro": "<p>The password is tiger7. Get it wrong once and see what happens.</p>", "watch": run(chart("The password", *DOOR), {"tiger7": ["tiger7"], "cat, tiger7": ["cat", "tiger7"]}, "password", pick="Type"),
              "explain": points("cat goes into Password.", "cat is not tiger7, so the answer is No. Go back to the input.", "tiger7 goes into Password. It takes the place of cat.", "Now the answer is Yes. The program shows Welcome.")},
  "watch": run(chart("Roll the dice", *DICE), {"3": [3], "7, 0, 6": [7, 0, 6]}, pick="Type"),
  "mistakes": [bad("No goes back to the diamond or a message", "The user cannot type a new answer, so the loop never stops.", "No goes back to the input"),
               bad("Number >= 1 OR Number <= 6?", "Every number gets a Yes, even 100.", "Number >= 1 AND Number <= 6?"),
               bad("Password = tiger7?", "The password is text, so it needs speech marks.", 'Password = "tiger7"?')],
  "remember": REM4[3],
  "practice": [
    ltask("Easy", "A real age", "Nobody is younger than 0! The program must ask again if the age is under 0. The No arrow is missing. Tap the diamond and join it to the right symbol.", AGE, [([12], ["Age: 12"]), ([-5, 12], ["Age: 12"]), ([-1, -2, 0], ["Age: 0"])], "Go back to the input, so the user can type again.", start=laid_out("\n".join(AGE), drop=("Age >= 0?", "INPUT Age")), symbols=("process",)),
    ltask("Medium", "Your birthday month", "Draw the whole program. You type the number of a month, from 1 to 12. The program asks again until the number is good. Then it shows: Thank you.", MONTH, [([1], ["Thank you"]), ([13, 12], ["Thank you"]), ([0, 6], ["Thank you"])], "The month must be 1 or more, and it must also be 12 or less.", extra=["Month >= 1 OR Month <= 12?", "Month > 1 AND Month < 12?"]),
    ltask("Challenge", "How many guesses?", "Draw the whole program. The secret number is 7. You guess until you find it. The program shows <strong>only</strong> how many guesses you made.", GUESS, [([7], [1]), ([3, 7], [2]), ([1, 9, 5, 7], [4])], "Tries is a counter. It begins at 0 and adds 1 for each guess.", "Add 1 before you ask the question. Then the right guess counts too.", extra=["Tries ← 1", "Tries = 7?"])]},

 {"id": "tracing", "lesson": "trace-tables", "title": "Trace tables",
  "intro": signs("<p>A <strong>trace table</strong> shows how the variables change while a program runs. You fill it in by hand, one symbol at a time. It helps you to see what a program does and where it goes wrong.</p>"
           "<p>This is the trace table for a countdown from 3:</p>"
           + rows(("3", "3"), ("2", "2"), ("1", "1"), ("0", "Lift off!"), heads=("Count", "OUTPUT"))),
  "terms": terms4("Trace table"),
  "steps": points("Make a column for each variable, and one for OUTPUT.", "Begin at START. Do one symbol at a time.", "When a variable changes, write its new value.", "When there is an output, write it in the last column.", "Go from left to right. When you go back to the left, begin a new row.", "At a diamond, use the newest values to choose the arrow. Write nothing."),
  "images": [im("trace-table-parts", 490)],
  "example": {"title": "a pyramid of cans", "intro": "<p>The top row has 1 can, and the next rows have 2, 3 and 4. Press Next and watch the table.</p>", "watch": run(chart("A pyramid of cans", *CANS), trace=["Cans", "Row", "OUTPUT"]),
              "explain": points("The starting values go in the first row: 0 and 1.", "0 + 1 is 1, so Cans is 1. Then Row is 2.", "1 + 2 is 3, so Cans is 3. Then Row is 3.", "3 + 3 is 6. Then 6 + 4 is 10.", "Row is now 5. 5 > 4 is true, so the program shows 10.")},
  "trace": [
    ntrace("Finish the trace table. This program counts in twos.", "Count in twos", EVENS, ["Number", "OUTPUT"], [], "The last value of Number is 10. 10 > 8 is true, so the program does not show it."),
    ntrace("You type 6, 4 and 0. Finish the trace table.", "Count your coins", COINS, ["Coin", "Total", "OUTPUT"], [6, 4, 0], "Total is 6, then 10. Adding 0 changes nothing. Then the program shows 10."),
    ntrace("You type 30, then 25. Finish the trace table.", "The money box", BOX, ["Amount", "Total", "Weeks", "OUTPUT"], [30, 25], "30 + 25 is 55. 55 >= 50 is true, so the loop ends after 2 weeks.")],
  "mistakes": [bad("Write 0 + 1 in the table", "The variable keeps the answer, not the sum.", "Write 1"),
               bad("Use the first value in the column", "The old value is gone.", "Use the newest value, at the bottom"),
               bad("Write what you think it will do", "Then you miss the bug.", "Do exactly what each symbol says")],
  "remember": REM4[4],
  "practice": [
    ltask("Easy", "One number too many", "Trace this program. It should show 2, 4, 6 and 8, but it shows 10 too. Find the bug and put it right.", EVENS, [([], [2, 4, 6, 8])], "When Number is 10, the answer must be Yes.", start="\n".join(EVENS).replace("> 8", "> 10"), symbols=("decision",), extra=["Number > 10?", "Number < 8?"]),
    ltask("Medium", "A magic tree", "Draw the whole program. A magic tree is 1 metre high. Each year, its height doubles. The program shows how many years it takes to be more than 10 metres high. Trace it first.", TREE, [([], [4])], "The heights are 1, 2, 4, 8 and 16.", "Height doubles, so multiply it by 2. Year is a counter.", extra=["Height ← Height + 2", "Year > 10?"]),
    ltask("Challenge", "Fold the paper", "Draw the whole program. A sheet of paper has 1 layer. Each fold doubles the layers. You type how many folds you make. The program shows how many layers there are. Use the variable Answer for the layers. Trace it with 3: the answer is 8.", POWER, [([3], [8]), ([1], [2]), ([5], [32])], "Number counts down. Answer doubles each time.", "Answer begins at 1, not at 0. Two times 0 is always 0.", extra=["Answer ← 0", "Answer ← Answer + 2"])]},

 {"id": "from-flowchart-to-code", "lesson": "flowchart-to-python", "title": "From flowchart to Python",
  "intro": signs("<p>A flowchart is a plan for people. <strong>Code</strong> is the same plan in a language that a computer can run, such as Python.</p>"
           + rows(("INPUT Name", "name = input()"), ("INPUT Score", "score = int(input())"), ("Total ← 0", "total = 0"), ("OUTPUT Total", "print(total)"), ("Score >= 50?", "if score >= 50:"), ("Count > 0? with a loop", "while count > 0:"), ("Count = 0?", "count == 0"), ("Count <> 0?", "count != 0"), heads=("Flowchart", "Python"))
           + "<p>An <strong>indent</strong> is 4 spaces at the start of a line. The lines with an indent are in the loop.</p>"),
  "terms": terms4("Code", "Indent"),
  "steps": points("Write one line for each symbol, from top to bottom.", "START and STOP have no line.", "For a loop, write while and the question. End the line with a colon.", "Indent every line that is in the loop.", "After the loop, go back to the left.", "Run it. Does it show the same as the flowchart?"),
  "images": [im("loop-in-python", 410)],
  "example": {"title": "the rocket in Python", "intro": pair(PY_ROCKET), "chart": chart("Rocket countdown", *WHILE_ROCKET),
              "explain": points("Count ← 5 is the line count = 5.", "The diamond is the line while count > 0:", "The two boxes on the Yes path have an indent. They are in the loop.", "Python goes back to the question by itself.", "The No path goes on to the message. This line has no indent.")},
  "mistakes": [bad("while count = 0:", "One = sign means: put into. To compare, Python needs two.", "while count == 0:"),
               bad('print("total")', "This shows the word total, not the value.", "print(total)"),
               bad("while count > 0", "The colon at the end is missing.", "while count > 0:")],
  "remember": REM4[5],
  "practice": [
    ltask("Easy", "Bus stops", "This code shows 1, 2, 3 and then School.</p>" + py(PY_BUS) + "<p>The flowchart should do the same, but its question is wrong. Put it right.", BUS, [([], [1, 2, 3, "School"])], "The sign <= in the code is the same in the flowchart.", start="\n".join(BUS).replace("<= 3", "< 3"), symbols=("decision",), extra=["Stop < 3?", "Stop > 3?"]),
    ltask("Medium", "Laps in Python", "Read this code. Then draw its flowchart. The question comes first.</p>" + py(PY_LAPS) + "<p>Join the last box in the loop back to the diamond.", LAPS_W, [([3], [3, 2, 1, "Finish"]), ([1], [1, "Finish"]), ([0], ["Finish"])], "The two lines with an indent are on the Yes path.", "With 0, the first answer is No. So the screen shows only Finish.", extra=["Laps = 0?"]),
    ltask("Challenge", "Boxes of eggs", "A farmer puts 6 eggs in each box. The code shows Box for each full box. Then it shows how many eggs are left. Draw its flowchart.</p>" + py(PY_EGGS) + "<p>With 14 eggs it shows Box, Box and 2.", EGGS, [([14], ["Box", "Box", 2]), ([6], ["Box", 0]), ([5], [5])], "The question is about 6 eggs, because a full box needs 6.", "Take away 6 eggs each time round the loop.", extra=["Eggs > 6?", "Eggs ← Eggs - 1"])]},

 {"id": "plan-a-loop", "lesson": "money-box", "title": "Plan a program that repeats",
  "intro": signs("<p>A bigger program can have a total and a counter in the same loop. Make a table by hand first. It shows you the variables, their starting values and the question.</p>"
           "<p><strong>Problem:</strong> You save some money each week. How many weeks does it take to save 50?</p>"
           + rows(("Start", "-", "0", "0", "-"), ("Week 1", "20", "20", "1", "No"), ("Week 2", "20", "40", "2", "No"), ("Week 3", "15", "55", "3", "Yes"), heads=("Time", "Amount", "Total", "Weeks", "Total >= 50?"))),
  "steps": points("Read the problem. What goes in? What must come out?", "Which variables grow? Give each one a starting value before the loop.", "What happens each time? Put these steps in the loop.", "When is it finished? Write the question.", "Join No to the first step of the loop.", "Show the answer after the loop.", "Test a loop that runs once, a loop that runs many times, and the edge value."),
  "example": {"title": "money box", "intro": "<p>Press Next symbol to draw it.</p>",
              "grow": grow(chart("Money box", *BOX), "Every flowchart begins with START.", "The box is empty, so Total begins at 0.", "No weeks have passed, so Weeks begins at 0 too.", "Each week has a new amount. This is the first step in the loop.", "Add the amount to the old total.", "One more week has passed. Add 1.",
                           "50 is enough, so use more than or equal to. No goes back to the next amount.", "Yes: the loop is over. The answer is the number of weeks.", "Test it with 20, 20, 15 and with only 50."),
              "explain": points("Total is a total: it adds a different amount each week.", "Weeks is a counter: it always adds 1.", "20, 20 and 15 gives 3.", "50 gives 1. This tests the edge value, and a loop that runs once.")},
  "mistakes": [bad("Total > 50?", "With exactly 50, the program asks for more money.", "Total >= 50?"),
               bad("Total = 50?", "20, 20 and 15 is 55. The program never sees 50, so it does not stop.", "Total >= 50?"),
               bad("Weeks ← 1 before the loop", "The first week is counted two times.", "Weeks ← 0 before the loop")],
  "remember": REM4[6],
  "practice": [
    ltask("Easy", "Fill the bath", "A bath holds 100 litres. Type how much water is in each bucket. When the bath has 100 litres or more, the program shows: Full. The question is wrong. Put it right.", BATH, [([50, 50], ["Full"]), ([40, 40, 40], ["Full"]), ([100], ["Full"])], "100 is enough, so the sign needs the equal part.", start="\n".join(BATH).replace(">= 100", "> 100"), symbols=("decision",), extra=["Water > 100?", "Bucket >= 100?"]),
    ltask("Medium", "A long walk", "Draw the whole program. You want to walk 20 km. Type how many km you walk each day. The program shows only how many days it takes.", WALK, [([10, 5, 6], [3]), ([20], [1]), ([19, 1], [2])], "Total adds the km. Days is a counter.", "Test it with 20, and with 19 and 1.", extra=["Total > 20?", "Days ← Days + Km"]),
    ltask("Challenge", "Spend it all", "Draw the whole program. Type how much money you have. Then type the price of each thing you buy. When you have 0 or less, stop. Show only how many things you bought.", SPEND, [([10, 4, 6], [2]), ([5, 5], [1]), ([20, 5, 5, 5, 5], [4])], "The first input is before the loop, because you type your money only once.", "This time, the money goes down: Money ← Money - Price.", extra=["Money ← Money + Price", "Price = 0?"])]},
]

if __name__ == "__main__":
    same(PY_BUS, BUS)
    same(PY_LAPS, LAPS_W, [3], [1], [0])
    same(PY_EGGS, EGGS, [14], [6], [5])
    save_notes(4, "Section 4 Notes: Programs That Repeat", "Counters, totals, input checks, trace tables and Python code, with worked examples and programs to draw.", CONCEPTS)
