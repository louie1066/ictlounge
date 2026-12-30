"""Builds content/flowchart-course/section-4.json (Flowcharts Basic, Section 4 Programs That Repeat). Run: python3 scripts/make_flowchart_section4.py
Key words, Remember boxes, the project and the certificate were approved by Mark (claude/flowchart-course-section4-proposal.md). The helpers are in make_flowchart_section1.py, 2 and 3.

New here:
  loop(...)                         a draw task that must have a decision and a loop
  trace(ask, spec, columns, ins, explain)   a trace table to fill in. The right answers come from the flowchart itself (traceRows in js/flowchart-course.js)
  py(lines), pair(lines)            Python code in a lesson, alone or beside the flowchart
  same(python, chart lines, ins)    stops the build when the Python and the flowchart do not show the same"""
import json
import re
import subprocess
import sys
from html import escape

from make_flowchart_section1 import ALT, FC, chart, choose, fill, grow, img, laid_out, quiz, rows, save, until
from make_flowchart_section2 import run
from make_flowchart_section3 import begin, learn, out, program, signs, true_false

ROOT = FC.parent.parent
EVERY = ("terminator", "input", "output", "process", "decision")

T4 = {
    "Iteration": {"word": "Iteration", "say": "Doing steps again and again in a loop.", "eg": "Count from 5 to 1"},
    "Counter": {"word": "Counter", "say": "A variable that counts. It changes by the same amount each time.", "eg": "Count ← Count + 1"},
    "Total": {"word": "Total", "say": "A variable that adds up values, one at a time.", "eg": "Total ← Total + Price"},
    "Starting value": {"word": "Starting value", "say": "The value a variable has before the loop begins.", "eg": "Total ← 0"},
    "Infinite loop": {"word": "Infinite loop", "say": "A loop that never stops.", "eg": "The answer is always No"},
    "Trace table": {"word": "Trace table", "say": "A table that shows how the variables change, step by step.", "eg": "One column for each variable"},
    "Code": {"word": "Code", "say": "A program written in a language that a computer can run.", "eg": 'print("Hello")'},
    "Indent": {"word": "Indent", "say": "Spaces at the start of a line. In Python they show which lines are in the loop.", "eg": "4 spaces, then print(count)"},
}
REM4 = {
    1: ["Give the counter a starting value before the loop.", "Change the counter inside the loop, or the loop never stops."],
    2: ["Set the total to 0 before the loop, not inside it.", "<strong>Total ← Total + Price</strong> means: take the old total, add the price, store it back in Total."],
    3: ["Go back to the input, so the user can type a new answer.", "Every loop needs a way out."],
    4: ["Be the computer: do one symbol at a time, in order.", "Write a new value only when a variable changes."],
    5: ["The flowchart is the plan. The code is the same plan in words.", "In Python, indent the lines that are in the loop."],
    6: ["Test a loop that runs once and a loop that runs many times."],
}
ALT.update({
    "counter-parts": "The parts of Count ← Count - 1. Start on the right: Count is 5, the old value. Take 1 away: 5 - 1 = 4. Then store 4 back in Count. The box Count changes from 5 to 4.",
    "counting-loop": "A counting loop with four labels. 1, Count ← 5: the starting value. 2, OUTPUT Count: do the step. 3, Count ← Count - 1: change the counter. 4, Count = 0? Ask if it is finished. The No arrow goes back up to step 2. The Yes arrow goes on.",
    "total-parts": "The parts of Total ← Total + Price. The old total is 4. The price is 3. 4 + 3 = 7. The new total, 7, goes back into the box Total.",
    "back-to-the-input": "Two flowcharts side by side. Each one asks: Right? Wrong: the No arrow goes back to an output, so the program checks the same answer for ever. Right: the No arrow goes back to the input, so the user can type a new answer.",
    "trace-table-parts": "A trace table with columns for Cans, Row and OUTPUT. The first row holds the starting values, 0 and 1. Each time round the loop has its own row. The output 10 is in the last column. Empty boxes mean that nothing changed.",
    "loop-in-python": "Python code with labels. while count > 0: is the question. The next two lines have spaces in front, so they are in the loop. print Lift off has no spaces, so it is after the loop.",
})


def loop(title, html, answer, hint, cases, symbols=EVERY, **more):
    d = program(title, html, answer, hint, cases, symbols=symbols, **more)
    d["checks"].insert(-1, {"type": "loop", "label": "Has a loop: an arrow that goes back", "fail": "Look at this part again."})
    return d


def traced(code, columns, ins):
    """The rows of the trace table, worked out by the flowchart engine."""
    js = ("const F=require('./js/flowchart-core.js'),C=require('./js/flowchart-course.js'),[code,columns,ins]=JSON.parse(process.argv[1]);"
          "const l=C.frames(F.fromPseudocode(code),{in:ins});if(!/finished/.test(l[l.length-1].text))throw l[l.length-1].text;console.log(JSON.stringify(C.traceRows(l,columns).rows))")
    done = subprocess.run(["node", "-e", js, json.dumps(["\n".join(code), columns, ins])], cwd=ROOT, capture_output=True, text=True, check=True)
    return json.loads(done.stdout)


def trace(ask, name, code, columns, ins, explain, given=1, **more):
    table = traced(code, columns, ins)
    return {"type": "trace", "ask": ask, "chart": chart(name, *code), "columns": columns, "given": given, "explain": explain,
            "rows": [[c if c is not None else (None if k < given else "") for c in r] for k, r in enumerate(table)],
            "note": "Go from left to right. Leave a box empty if nothing changes there. The first row is done for you." if given == 1 else f"Go from left to right. Leave a box empty if nothing changes there. The first {given} rows are done for you.", **more}


def py(lines, label="Python"):
    return f'<div class="pc-pair-col"><p class="pc-pair-label">{label}</p><pre class="pc-code"><code>{escape(chr(10).join(lines), quote=False)}</code></pre></div>'


def pair(lines):
    return f'<div class="pc-pair"><div class="pc-pair-col"><p class="pc-pair-label">Flowchart</p><!--flow--></div>{py(lines)}</div>'


def same(python, code, *inputs):
    for ins in inputs or ([],):
        js = "const F=require('./js/flowchart-core.js'),[c,i]=JSON.parse(process.argv[1]);const r=F.finish(F.fromPseudocode(c),i);console.log(r.state+'\\n'+r.output.join('\\n'))"
        flow = subprocess.run(["node", "-e", js, json.dumps(["\n".join(code), ins])], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n", 1)
        code_out = subprocess.run([sys.executable, "-c", "\n".join(python)], input="\n".join(map(str, ins)) + "\n", capture_output=True, text=True, check=True).stdout
        assert flow[0] == "done" and flow[1].split() == code_out.split(), (python, ins, flow, code_out)


def remember4(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM4[n])


DOWN, UP = "Count ← Count - 1", "Count ← Count + 1"
ROCKET = ["Count ← 5", *until("Count = 0?", "OUTPUT Count", DOWN), *out("Lift off!")]
ROCKET_EARLY = ["Count ← 5", *until("Count = 0?", DOWN, "OUTPUT Count"), *out("Lift off!")]
ROCKET_STUCK = ["Count ← 5", *until("Count = 0?", "OUTPUT Count"), *out("Lift off!")]
STAIRS = ["Count ← 1", *until("Count > 4?", "OUTPUT Count", UP), *out("At the top")]
TWOS = ["Count ← 2", *until("Count > 8?", "OUTPUT Count", "Count ← Count + 2")]
TIMER = ["INPUT Count", *until("Count = 0?", "OUTPUT Count", DOWN), *out("Ding!")]
ADD = "Total ← Total + Price"
TILL = ["Total ← 0", *until("Price = 0?", "INPUT Price", ADD), "OUTPUT Total"]
TILL_RESET = [*until("Price = 0?", "Total ← 0", "INPUT Price", ADD), "OUTPUT Total"]
TILL_NONE = [*until("Price = 0?", "INPUT Price", ADD), "OUTPUT Total"]
BOOK = ["Total ← 0", *until("Pages = 0?", "INPUT Pages", "Total ← Total + Pages"), "OUTPUT Total"]
SHELLS = ["Total ← 0", *until("Shells = 0?", "INPUT Shells", "Total ← Total + Shells"), "OUTPUT Total"]
DOOR = [*until('Password = "tiger7"?', "INPUT Password"), *out("Welcome")]
DOOR_STUCK = ["INPUT Password", *until('Password = "tiger7"?', *out("Try again")), *out("Welcome")]
DICE = [*until("Number >= 1 AND Number <= 6?", "INPUT Number"), 'OUTPUT "Move ", Number']
DICE_OR = [*until("Number >= 1 OR Number <= 6?", "INPUT Number"), 'OUTPUT "Move ", Number']
PIN = [*until("Password = 4821?", "INPUT Password"), *out("Unlocked")]
SUM = [*until("Answer = 56?", "INPUT Answer"), *out("Correct")]
CANS = ["Cans ← 0", "Row ← 1", *until("Row > 4?", "Cans ← Cans + Row", "Row ← Row + 1"), "OUTPUT Cans"]
CANS5 = [x.replace("> 4", "> 5") for x in CANS]
DOUBLE = ["INPUT Number", *until("Number > 20?", "OUTPUT Number", "Number ← Number * 2")]
WHILE_ROCKET = ["Count ← 5", "WHILE Count > 0? DO", "OUTPUT Count", DOWN, "ENDWHILE", *out("Lift off!")]
PASS = ["INPUT Score", *choose("Score >= 50?", out("Pass"), out("Try again"))]
CHARGE = ["INPUT Power", "WHILE Power > 0? DO", "OUTPUT Power", "Power ← Power - 2", "ENDWHILE", *out("Charge me")]
FISH = ["Fish ← 1", "WHILE Fish < 5? DO", "OUTPUT Fish", "Fish ← Fish + 1", "ENDWHILE", *out("All fed")]
BOX = ["Total ← 0", "Weeks ← 0", *until("Total >= 50?", "INPUT Amount", "Total ← Total + Amount", "Weeks ← Weeks + 1"), "OUTPUT Weeks"]
BOX1 = ["Total ← 0", *until("Total >= 50?", "INPUT Amount", "Total ← Total + Amount"), *out("Full")]

PY_ROCKET = ["count = 5", "while count > 0:", "    print(count)", "    count = count - 1", 'print("Lift off!")']
PY_WRONG = [*PY_ROCKET[:4], '    print("Lift off!")']
PY_PASS = ["score = int(input())", "if score >= 50:", '    print("Pass")', "else:", '    print("Try again")']
PY_CHARGE = ["power = int(input())", "while power > 0:", "    print(power)", "    power = power - 2", 'print("Charge me")']
PY_FISH = ["fish = 1", "while fish < 5:", "    print(fish)", "    fish = fish + 1", 'print("All fed")']


def again_chart():
    """A sum with a message for a wrong answer. The message goes back to the input."""
    shapes = [("terminator", "START", 130, 26), ("io", "INPUT Answer", 130, 100), ("decision", "Answer = 56?", 130, 186), ("io", 'OUTPUT "Correct"', 130, 306), ("terminator", "STOP", 130, 392), ("io", 'OUTPUT "Try again"', 340, 201)]
    lines = [(1, "bottom", 2, "top", ""), (2, "bottom", 3, "top", ""), (3, "bottom", 4, "top", "yes"), (3, "right", 6, "left", "no"), (4, "bottom", 5, "top", ""), (6, "top", 2, "right", "")]
    return {"name": "A sum with a message", "chart": {"words": ["Yes", "No"], "shapes": [{"id": k, "type": a, "text": b, "x": x, "y": y} for k, (a, b, x, y) in enumerate(shapes, 1)],
            "lines": [{"id": 100 + k, "from": a, "fromSide": b, "to": c, "toSide": d, "label": e} for k, (a, b, c, d, e) in enumerate(lines)]}}


def box_start():
    """Part 1 of the project, without its message. STOP is low, so there is room for the new symbols above it."""
    c = laid_out("\n".join(["Total ← 0", *until("Total >= 50?", "INPUT Amount", "Total ← Total + Amount")]), drop=("Total >= 50?", "STOP"))
    next(s for s in c["shapes"] if s["text"] == "STOP")["y"] += 100
    return c


BOXES = [([20, 20, 15], [3]), ([50], [1]), ([49, 1], [2]), ([10, 10, 10, 10, 10], [5])]

LESSONS = [
 {"id": "count-with-a-loop", "title": "Count with a Loop", "summary": "Use a counter to repeat steps, count down for a rocket and count up some stairs, and stop at the right number.", "steps": [
    learn("Five, four, three, two, one!",
          "<p>A rocket needs a countdown. You could draw five outputs: 5, 4, 3, 2 and 1. That is a lot of symbols.</p>"
          "<p>What if the countdown begins at 100? You do not want to draw 100 symbols! A <strong>loop</strong> can use the same symbol again and again.</p>"
          "<p>Doing steps again and again is called <strong>iteration</strong>.</p><!--term-->",
          terms=[T4["Iteration"]], cheat=[{"code": "Iteration", "say": "Doing steps again and again in a loop"}]),
    learn("A variable that counts",
          "<p>The program must know which number is next. A variable called a <strong>counter</strong> keeps it.</p><!--term-->"
          "<p>Look at <strong>Count ← Count - 1</strong>. Read the right side first. Take the old count, take away 1, then store the answer back in Count.</p>",
          terms=[T4["Counter"]], image=img("counter-parts"), cheat=[{"code": "Count ← Count + 1", "say": "Count up by 1"}, {"code": "Count ← Count - 1", "say": "Count down by 1"}]),
    learn("The four parts of a counting loop",
          "<p>Every counting loop has these parts:</p><ol><li><strong>Start:</strong> give the counter its first value.</li><li><strong>Do:</strong> do the step.</li><li><strong>Change:</strong> change the counter.</li><li><strong>Ask:</strong> is it finished?</li></ol>"
          "<p>Part 1 is outside the loop, because it is done only once.</p>",
          image=img("counting-loop", 580), cheat=[{"code": "Start, do, change, ask", "say": "The four parts of a counting loop"}]),
    learn("How to read a counting loop",
          "<p>Follow the arrows. Write down the count each time.</p><!--flow-->"
          + rows(("1", "5", "4", "No: go back"), ("2", "4", "3", "No: go back"), ("3", "3", "2", "No: go back"), ("4", "2", "1", "No: go back"), ("5", "1", "0", "Yes: go on"), heads=("Time round", "It shows", "Count is now", "Count = 0?")) +
          "<p>The number 0 is never shown. When Count is 0, the program leaves the loop.</p>", chart=chart("Rocket countdown", *ROCKET)),
    learn("Watch it run",
          "<p>Watch the counter change, and watch the dot go round the loop.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the program uses one output symbol five times.</p>",
          watch=run(chart("Rocket countdown", *ROCKET), scene="rocket")),
    learn("Count down or count up",
          "<p>A counter can go up too. Three things change:</p>"
          + rows(("Starting value", "Count ← 5", "Count ← 1"), ("Change", "Count ← Count - 1", "Count ← Count + 1"), ("Question", "Count = 0?", "Count > 5?"), heads=("Part", "From 5 down to 1", "From 1 up to 5")) +
          "<p>Look at the question when you count up. It is <strong>Count > 5?</strong> and not <strong>Count = 5?</strong>. The program changes Count <strong>before</strong> it asks. It shows 5, then Count is 6. So 6 is the first Yes.</p>",
          cheat=[{"code": "Count > 5?", "say": "Stop after 5, when you count up"}]),
    learn("Worked example: climb the stairs",
          "<p><strong>Story:</strong> There are 4 stairs. The program counts each stair: 1, 2, 3, 4. Then it shows \u201cAt the top\u201d.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(chart("Climb the stairs", *STAIRS), "Every flowchart begins with START.", "Start: the first stair is number 1. This is outside the loop.", "Do: show the number of the stair.", "Change: add 1 for the next stair.",
                    "Ask: is it finished? The last stair is 4, so stop when Count is more than 4. For No, go back to the output.", "Yes is the way out. Now show the message.", "Test it in your head: 1, 2, 3, 4, At the top.")),
    quiz("Here the counter changes before the output. Which numbers does the screen show before \u201cLift off!\u201d?", ["4, 3, 2, 1, 0", "5, 4, 3, 2, 1", "5, 4, 3, 2, 1, 0", "4, 3, 2, 1"], 1,
         "Count is already 4 when the program shows it for the first time. The order of the steps matters. Press Play and watch.", title="Predict, then run", watch=run(chart("The counter changes first", *ROCKET_EARLY), wait=True)),
    quiz("The box that changes the counter is missing. What does this program do?", ["It shows 5 again and again, and never stops", "It shows 5 and then stops", "It shows 5, 4, 3, 2, 1", "It shows nothing"], 3,
         "Count is always 5, so the answer to \u201cCount = 0?\u201d is always No. Press Play and watch.", title="Predict, then run", watch=run(chart("The counter never changes", *ROCKET_STUCK), wait=True, forever=12)),
    quiz("What does this program show?", ["2, 4, 6, 8", "2, 3, 4, 5, 6, 7, 8", "2, 4, 6", "2, 4, 6, 8, 10"], 0, "It adds 2 each time. After it shows 8, Count is 10. 10 > 8 is true, so it stops.", title="Follow the loop", chart=chart("Count in twos", *TWOS)),
    fill("Tap the missing parts. This loop counts from 1 to 10.", ["Count ← [[1]]", "OUTPUT [[Count]]", "Count ← Count [[+]] 1", "Count > [[10]]?"], ["9", "-", "0"],
         "It starts at 1 and adds 1. After it shows 10, Count is 11, and 11 is more than 10."),
    loop("Your turn: mend the countdown",
         "<p>This rocket never leaves! The count goes up and up: 5, 6, 7, 8\u2026</p>"
         "<ol><li>Tap <strong>Run</strong>, then tap <strong>Step</strong> a few times to see the bug.</li><li>Tap the box that changes the counter.</li><li>Tap the right words.</li><li>Run it again. You should see: 5, 4, 3, 2, 1, Lift off!</li></ol>",
         ROCKET, "A countdown gets smaller, so take 1 away.", [([], [5, 4, 3, 2, 1, "Lift off!"])], start="\n".join(ROCKET).replace("Count - 1", "Count + 1"), symbols=("process",), extra=["Count ← Count + 1", "Count ← 5 - 1"], scene="rocket", done="Lift off! Your counter goes the right way."),
    loop("Your turn: a kitchen timer",
         "<p>Draw the whole program.</p><p><strong>Story:</strong> You type how many minutes the cake needs. The timer counts down to 1. Then it shows: Ding!</p>"
         "<ol><li>Add START and the input. The input gives the counter its starting value.</li><li>Add the output, the box that changes the counter, and the question.</li><li>Add the message for Yes, then STOP.</li><li>Tap the diamond. Join its No arrow to <strong>OUTPUT Count</strong>.</li></ol>"
         "<p>Test it with 3 and with 1.</p>",
         TIMER, "Show the number first. Then change it. Then ask if it is 0.", [([3], [3, 2, 1, "Ding!"]), ([1], [1, "Ding!"]), ([5], [5, 4, 3, 2, 1, "Ding!"])], extra=["Count > 0?", UP], done="Ding! Your timer works for any number of minutes."),
    remember4(1, "You can now count up and down with a loop.")]},

 {"id": "keep-a-total", "title": "Keep a Total", "summary": "Add up as many numbers as you like with one variable, and give it the right starting value.", "steps": [
    learn("At the shop",
          "<p>You buy three things. They cost 4, 3 and 2 dollars. The shop till adds each price as it goes past: 4, then 7, then 9.</p>"
          "<p>The till does not remember every price. It keeps only one number: the <strong>total</strong> so far.</p><!--term-->",
          terms=[T4["Total"]], cheat=[{"code": "Total", "say": "Adds up values, one at a time"}]),
    learn("Add to the old total",
          "<p>This is the most important box in the program: <strong>Total ← Total + Price</strong>.</p>"
          "<p>Say it in words: take the old total, add the price, and store it back in Total.</p>"
          + rows(("0", "4", "0 + 4", "4"), ("4", "3", "4 + 3", "7"), ("7", "2", "7 + 2", "9"), heads=("Old total", "Price", "Sum", "New total")) +
          "<p>Each new total is the old total in the next row.</p>",
          image=img("total-parts"), cheat=[{"code": "Total ← Total + Price", "say": "Old total plus the price, stored back in Total"}]),
    learn("Begin with 0",
          "<p>The first sum is Total + 4. But what is Total before the first price? It must have a value.</p>"
          "<p>Nothing is in the bag yet, so the <strong>starting value</strong> is 0. Put <strong>Total ← 0</strong> before the loop.</p><!--term-->"
          "<p>If this box is inside the loop, the total goes back to 0 each time. Then the old prices are lost.</p>",
          terms=[T4["Starting value"]], cheat=[{"code": "Total ← 0", "say": "Before the loop, not inside it"}]),
    learn("How does the loop stop?",
          "<p>Some people buy 2 things. Others buy 20. So the program cannot know how many times to go round.</p>"
          "<p>We use a trick: type <strong>0</strong> when there is nothing more. Nothing costs 0, so the program knows that you have finished.</p><!--flow-->"
          "<p>The program adds the 0 too. That is fine, because adding 0 changes nothing.</p>", chart=chart("The shop till", *TILL), cheat=[{"code": "Price = 0?", "say": "0 means: no more"}]),
    learn("Watch it run",
          "<p>Choose what to buy. Watch the prices go into the total, one at a time.</p><!--flow-->"
          "<p><strong>What to notice:</strong> Price changes to a new value each time. Total keeps growing.</p>",
          watch=run(chart("The shop till", *TILL), {"4, 3, 2, 0": [4, 3, 2, 0], "10, 5, 0": [10, 5, 0], "0": [0]}, "till", pick="Prices")),
    learn("Worked example: pages in a book",
          "<p><strong>Story:</strong> Each day, you type how many pages you read. You type 0 when the book is finished. The program shows how many pages you read in total.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(chart("Pages in a book", *BOOK), "Every flowchart begins with START.", "\u201cIn total\u201d tells you to add up. Give Total its starting value before the loop.", "Each day has a new number. So the input is inside the loop.",
                    "Add today\u2019s pages to the old total.", "0 means the book is finished. For No, go back to the input for the next day.", "Yes: the loop is over. Now show the total, once.", "Test it with 10, 20 and 0. The answer is 30.")),
    learn("Counter or total?",
          "<p>A counter and a total look nearly the same. Look at what they add.</p>"
          + rows(("Counter", "Count ← Count + 1", "Always the same number", "How many?"), ("Total", "Total ← Total + Price", "A different value each time", "How much in total?"), heads=("Name", "Box", "It adds", "It answers")) +
          "<p>You buy things for 4, 3 and 2 dollars. A counter gives 3. A total gives 9.</p>", cheat=[{"code": "Counter", "say": "How many?"}, {"code": "Total", "say": "How much in total?"}]),
    quiz("Total ← 0 is inside the loop. You type 4, 3, 2, 0. What does the screen show?", ["0", "9", "2", "4"], 2,
         "Each time round, the total goes back to 0. The last price is 0, so the answer is 0 + 0. Press Play and watch.", title="Predict, then run", watch=run(chart("Total ← 0 is in the loop", *TILL_RESET), {"4, 3, 2, 0": [4, 3, 2, 0]}, "till", oops=["4, 3, 2, 0"], wait=True)),
    quiz("This program has no starting value for Total. You type 4. What happens?", ["It stops, because Total has no value yet", "It shows 4", "It shows 0", "It asks for the next price"], 0,
         "The computer must work out Total + 4, but the box Total is empty. Press Play and watch.", title="Predict, then run", watch=run(chart("No starting value", *TILL_NONE), {"4": [4]}, stuck=True, wait=True)),
    quiz("Total is 12 and Price is 5. The program does Total ← Total + Price. What is in Total now?", ["17", "5", "12", "7"], 3, "Take the old total, 12. Add 5. Store 17 back in Total."),
    fill("Tap the words to finish each sentence.", ["Before the loop, set the total to [[0]].", "Inside the loop, [[add]] each new value.", "Show the total [[after]] the loop.", "A [[counter]] adds the same number each time."], ["before", "1"],
         "Start at 0, add in the loop, and show the answer at the end."),
    loop("Your turn: mend the till",
         "<p>This till has a bug. You type 4, 3, 2 and 0, but it does not show 9. It shows only the last thing you typed.</p>"
         "<ol><li>Tap <strong>Run</strong> and type the prices to see the bug.</li><li>Find the box that should add to the total. Tap it.</li><li>Tap the right words.</li><li>Test it with 4, 3, 2, 0 again.</li></ol>",
         TILL, "The new total needs the old total and the price.", [([4, 3, 2, 0], [9]), ([10, 5, 0], [15]), ([0], [0])], start="\n".join(TILL).replace(ADD, "Total ← Price"), symbols=("process",), extra=["Total ← Price", "Total ← Total + 1"], scene="till", done="Now the till adds up everything."),
    loop("Your turn: shells on the beach",
         "<p>Draw the whole program.</p><p><strong>Story:</strong> You visit some beaches. At each beach, you type how many shells you find. Type 0 when you go home. The program shows how many shells you have in total.</p>"
         "<ol><li>Add START and the starting value.</li><li>Add the input, the box that adds, and the question.</li><li>Add the output and STOP.</li><li>Tap the diamond. Join its No arrow to <strong>INPUT Shells</strong>.</li></ol>",
         SHELLS, "It works like the till. The No arrow goes back to the input, not to Total ← 0.", [([5, 8, 0], [13]), ([7, 0], [7]), ([1, 2, 3, 0], [6]), ([0], [0])], extra=["Total ← Shells", "Total = 0?"], done="What a lot of shells! Your total is right."),
    remember4(2, "You can now add up as many values as you like.")]},

 {"id": "ask-again", "title": "Ask Again Until It Is Right", "summary": "Check what the user types, go back to the input when it is wrong, and find loops that never stop.", "steps": [
    learn("Who goes there?",
          "<p>A computer asks for a password. You type the wrong one. The computer does not switch off. It asks <strong>again</strong>.</p>"
          "<p>It asks until the password is right. The word <strong>until</strong> tells you that there is a loop.</p>"
          + rows(("1", "cat", "No: ask again"), ("2", "dog", "No: ask again"), ("3", "tiger7", "Yes: Welcome"), heads=("Try", "You type", "Is it right?")) +
          "<p>Nobody knows how many tries there will be. The loop goes round as many times as it needs.</p>"),
    learn("Go back to the input",
          "<p>Where does the No arrow go? It must go back to the <strong>input</strong>. Then the user can type a new answer.</p>"
          "<p>If the arrow goes anywhere after the input, the program checks the same wrong answer again.</p>",
          image=img("back-to-the-input", 626), cheat=[{"code": "No", "say": "Goes back to the input"}]),
    learn("Loops that never stop",
          "<p>What if the answer to the question can never change? Then the program goes round for ever. This is an <strong>infinite loop</strong>.</p><!--term-->"
          "<p>Ask two questions about every loop:</p><ol><li>Is there a way out?</li><li>Does something <strong>in the loop</strong> change the answer?</li></ol>"
          "<p>In a password loop, the input changes the answer. In a countdown, the counter changes it.</p>",
          terms=[T4["Infinite loop"]], cheat=[{"code": "Infinite loop", "say": "Nothing in the loop changes the answer"}]),
    learn("What is a good answer?",
          "<p>The question in the diamond describes a <strong>good</strong> answer. Yes is the way out.</p>"
          + rows(("The password is tiger7", 'Password = "tiger7"?'), ("A dice number from 1 to 6", "Number >= 1 AND Number <= 6?"), ("An age that is not under 0", "Age >= 0?"), heads=("A good answer", "Question")) +
          "<p>The password is text, so it needs speech marks. Capital letters matter: Tiger7 is not the same as tiger7.</p>", cheat=[{"code": "Yes", "say": "A good answer: leave the loop"}]),
    learn("Watch it run",
          "<p>First, type the right password. Then get it wrong once.</p><!--flow-->"
          "<p><strong>What to notice:</strong> a new password takes the place of the old one in the variable.</p>",
          watch=run(chart("The password", *DOOR), {"tiger7": ["tiger7"], "cat, tiger7": ["cat", "tiger7"]}, "password", pick="Type")),
    learn("Worked example: roll the dice",
          "<p><strong>Story:</strong> In a board game, you type the number on your dice. It must be from 1 to 6. If it is not, the program asks again. Then it shows how far you move.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(chart("Roll the dice", *DICE), "Every flowchart begins with START.", "Ask for the number. This is the step that you may need again.",
                    "A good number is 1 or more. It is also 6 or less. Both must be true, so use AND. For No, go back to the input.", "Yes: the number is good. Use it in the message.", "Test it with 7, 0 and then 6. It asks three times, then shows Move 6.")),
    learn("Add a message",
          "<p>It is kind to tell the user what is wrong. Put the message on the No path. Then go back to the <strong>input</strong>.</p><!--flow-->"
          "<p>The question is: what is 7 * 8? Try the wrong answer 54 first.</p>",
          watch=run(again_chart(), {"54, 56": [54, 56], "56": [56]}, pick="Type")),
    quiz("Here the No arrow goes back to the message, not to the input. You type cat. What does this program do?", ["It shows \u201cTry again\u201d for ever", "It asks for a new password", "It shows \u201cTry again\u201d once, then stops", "It shows \u201cWelcome\u201d"], 1,
         "Password is always cat, because the input is not in the loop. This is an infinite loop. Press Play and watch.", title="Predict, then run", watch=run(chart("Back to the wrong place", *DOOR_STUCK), {"cat": ["cat"]}, wait=True, forever=12)),
    quiz("This dice question has OR in place of AND. You type 9. What does the screen show?", ["Move 9", "Move 6", "Nothing. It asks again", "Move"], 2,
         "9 >= 1 is true, and with OR one true is enough. So 9 gets out of the loop. Press Play and watch.", title="Predict, then run", watch=run(chart("The dice with OR", *DICE_OR), {"9": [9]}, wait=True)),
    quiz("The program asks for a number until it is 10 or more. You type 3, 10, 12. Which number ends the loop?", ["10", "3", "12", "13"], 0, "10 is 10 or more, so the program leaves the loop. It never asks for 12."),
    fill("Tap the words to finish each sentence.", ["A wrong answer goes back to the [[input]].", "A loop that never stops is an [[infinite]] loop.", "The Yes arrow is the way [[out]].", "Something in the loop must [[change]] the answer."], ["output", "START"],
         "Ask, check, and go back. A new input can change the answer."),
    loop("Your turn: join the loop",
         "<p>The password is the number 4821. The diamond has no arrow for <strong>No</strong>, so a wrong password gets stuck.</p>"
         "<ol><li>Tap the diamond.</li><li>Find <strong>Join an arrow to</strong> under the board.</li><li>Choose the step that lets the user type again.</li><li>Tap <strong>Run</strong>. Type 1234, then 4821.</li></ol>",
         PIN, "Which symbol asks for the password?", [([1234, 4821], ["Unlocked"]), ([4821], ["Unlocked"]), ([1, 2, 4821], ["Unlocked"])], start=laid_out("\n".join(PIN), drop=("Password = 4821?", "INPUT Password")), symbols=("process",), scene="password", done="Now the computer asks again and again, until the password is right."),
    loop("Your turn: a times table quiz",
         "<p>Draw the whole program.</p><p><strong>Story:</strong> The question is: what is 7 * 8? You type the answer. The program asks again until you type 56. Then it shows: Correct.</p>"
         "<p>Test it with 54 and then 56. After that, test it with only 56.</p>",
         SUM, "Input, question, message. The No arrow goes back up to the input.", [([54, 56], ["Correct"]), ([56], ["Correct"]), ([1, 65, 56], ["Correct"])], extra=["Answer <> 56?"], done="Correct! Your quiz never gives up."),
    remember4(3, "You can now make a program that asks until the answer is right.")]},

 {"id": "trace-tables", "title": "Trace Tables: Be the Computer", "summary": "Follow a program one symbol at a time and write down each new value, so you can see what it does and find bugs.", "steps": [
    learn("Slow it down",
          "<p>A computer goes round a loop in less than a blink. You see only the answer. If the answer is wrong, how do you find the bug?</p>"
          "<p>You do it slowly, on paper. You play the computer. Each time a variable changes, you write its new value in a table.</p>"
          "<p>This is called a <strong>trace table</strong>.</p><!--term-->",
          terms=[T4["Trace table"]], cheat=[{"code": "Trace table", "say": "Shows how the variables change, step by step"}]),
    learn("The parts of a trace table",
          "<p>Make one column for each variable. Add one more column for the output.</p>"
          "<p>Put the columns in the order that the loop uses them.</p>",
          image=img("trace-table-parts", 490), cheat=[{"code": "Columns", "say": "One for each variable, and one for OUTPUT"}]),
    learn("How to fill it in",
          "<ol><li>Put your finger on START.</li><li>Go to the next symbol. Do only that symbol.</li><li>Did a variable change? Write its new value.</li><li>Is there an output? Write it in the last column.</li><li>Go from left to right. When you must go back to the left, begin a <strong>new row</strong>.</li></ol>"
          "<p>So each time round the loop gets its own row.</p>"
          "<p>A decision changes nothing, so you write nothing. Look at the last value of the variable, and choose the arrow.</p>",
          cheat=[{"code": "New row", "say": "When you go back to the left"}, {"code": "Empty box", "say": "Nothing changed here"}]),
    learn("How many cans?",
          "<p>A shop builds a pyramid of cans. The top row has 1 can. The next rows have 2, 3 and 4. This program counts them.</p><!--flow-->"
          "<p><strong>What to notice:</strong> Row is a counter. Cans is a total. They work together.</p>",
          watch=run(chart("A pyramid of cans", *CANS), scene="cans")),
    learn("Worked example: the first two rows",
          "<p>Now be the computer. Here is each symbol, one at a time:</p>"
          + rows(("Cans ← 0", "Write 0 under Cans"), ("Row ← 1", "Write 1 under Row"), ("Cans ← Cans + Row", "0 + 1 = 1. New row: write 1 under Cans"), ("Row ← Row + 1", "1 + 1 = 2. Write 2 under Row"), ("Row > 4?", "2 > 4 is false. Go back"), ("Cans ← Cans + Row", "1 + 2 = 3. New row: write 3 under Cans"), heads=("Symbol", "What you do")) +
          "<p>Always use the <strong>newest</strong> value of each variable. It is the last one in its column.</p>", cheat=[{"code": "Newest value", "say": "The last one in the column"}]),
    learn("Watch the trace table",
          "<p>Here is the same program. This time, you see its trace table. Press <strong>Next</strong>, and say each new value before it shows.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the last row has Row = 5. That is why the loop stops.</p>",
          watch=run(chart("A pyramid of cans", *CANS), trace=["Cans", "Row", "OUTPUT"])),
    trace("Be the computer. Finish the trace table for a countdown from 3.", "Countdown from 3", ["Count ← 3", *ROCKET[1:]], ["Count", "OUTPUT"], [],
          "Count goes 3, 2, 1, 0. When Count is 0, the program leaves the loop and shows the message.", title="Your turn: trace a countdown"),
    trace("You type 5, then 2, then 0. Finish the trace table.", "The shop till", TILL, ["Price", "Total", "OUTPUT"], [5, 2, 0],
          "Total is 0, then 5, then 7. Adding 0 changes nothing, so the last box for Total stays empty. Then the program shows 7.", title="Your turn: trace the till"),
    quiz("In a trace table, the column for Total shows: 0, 4, 0, 3, 0, 2, 0. The total should grow. What is the bug?", ["Total ← 0 is inside the loop", "The program does not add the price", "The loop runs too many times", "There is no output"], 3,
         "The total goes back to 0 each time. The trace table shows you exactly where it goes wrong.", title="Find the bug"),
    quiz("You trace a program. The newest value of Count is 7. The next symbol is Count ← Count + 3. What do you write?", ["10 in the column Count", "3 in the column Count", "7 + 3 in the column Count", "Nothing"], 0, "Work out the sum first. Then write only the new value."),
    fill("Tap the words to finish each sentence.", ["Each variable has its own [[column]].", "Write a value only when it [[changes]].", "Use the [[newest]] value of each variable.", "Each time round the loop gets a new [[row]]."], ["first", "symbol"],
         "One column for each variable, and one row for each time round."),
    loop("Your turn: one more row",
         "<p>The pyramid of cans is now taller. It has <strong>5</strong> rows. Change the program to count them all.</p>"
         "<ol><li>First, trace it on paper. What will the new answer be?</li><li>Tap the diamond. Tap the right question.</li><li>Tap <strong>Run</strong>. Was your answer right?</li></ol>",
         CANS5, "The program must still count when Row is 5. So it stops when Row is more than 5.", [([], [15])], start="\n".join(CANS), symbols=("decision",), extra=["Row > 4?", "Row < 5?"], scene="cans", done="1 + 2 + 3 + 4 + 5 = 15 cans. Your trace was right!"),
    loop("Your turn: double it",
         "<p>Draw the whole program.</p><p><strong>Story:</strong> You type a number. The program shows it, then doubles it. It does this again and again, until the number is more than 20.</p>"
         "<p>With 5, it shows 5, 10 and 20. Trace it on paper before you run it. Then test it with 1 and with 20.</p>",
         DOUBLE, "Show the number, then multiply it by 2, then ask.", [([5], [5, 10, 20]), ([1], [1, 2, 4, 8, 16]), ([20], [20]), ([7], [7, 14])], extra=["Number ← Number + 2", "Number = 20?"], done="You traced it, drew it and ran it. That is how programmers work."),
    remember4(4, "You can now be the computer, and find a bug on paper.")]},

 {"id": "flowchart-to-python", "title": "From Flowchart to Python", "summary": "See the same program as a flowchart and as Python code, and match each symbol to its line.", "steps": [
    learn("From a plan to a program",
          "<p>A builder draws a plan of a house first. Then the builder makes the house. A programmer does the same.</p>"
          "<p>A flowchart is the plan. To make a real game or app, you need a language that a computer can run. A program in that language is called <strong>code</strong>. Python is one of these languages.</p><!--term-->",
          terms=[T4["Code"]], cheat=[{"code": "Code", "say": "A program in a language that a computer can run"}]),
    learn("Match the symbols to Python",
          "<p>You know all of these symbols. Here is how to write each one in Python.</p>"
          + rows(("INPUT Name", "name = input()"), ("INPUT Score", "score = int(input())"), ("Total ← 0", "total = 0"), ('OUTPUT "Hello"', 'print("Hello")'), ("OUTPUT Total", "print(total)"), heads=("Flowchart", "Python")) +
          "<p>Python uses <strong>=</strong> in place of the arrow ←. For a number, put <strong>int( )</strong> around the input. Many people write variable names in small letters in Python.</p>",
          cheat=[{"code": "print( )", "say": "OUTPUT"}, {"code": "input( )", "say": "INPUT text"}, {"code": "int(input( ))", "say": "INPUT a whole number"}, {"code": "total = 0", "say": "Total ← 0"}]),
    learn("Signs in Python",
          "<p>Most signs are the same in Python: > < >= <= + - * /. Two are different:</p>"
          + rows(("equal to", "Count = 0?", "count == 0"), ("not equal to", "Count <> 0?", "count != 0"), heads=("Meaning", "Flowchart", "Python")) +
          "<p>Python needs two signs for \u201cequal to\u201d, because one = means: put into.</p>", cheat=[{"code": "==", "say": "Equal to"}, {"code": "!=", "say": "Not equal to"}]),
    learn("Ask first, then loop",
          "<p>Here is the rocket again. This time, the question comes <strong>first</strong>: Is Count more than 0?</p><!--flow-->"
          "<p>Yes goes into the loop. No is the way out. We draw it like this because Python has a word that works the same way: <strong>while</strong>.</p>"
          "<p><strong>What to notice:</strong> the screen shows the same as before.</p>",
          watch=run(chart("The question comes first", *WHILE_ROCKET), scene="rocket")),
    learn("The same program, side by side",
          pair(PY_ROCKET) +
          "<p>Read them together, from top to bottom. The code has no arrows. So how does Python know which lines are in the loop?</p>", chart=chart("Rocket countdown", *WHILE_ROCKET), cheat=[{"code": "while count > 0:", "say": "Do this loop while the answer is Yes"}]),
    learn("Spaces show the loop",
          "<p>Look at the start of each line. Two lines have 4 spaces in front. They are <strong>indented</strong>. These lines are in the loop.</p><!--term-->"
          "<p>Python goes back to the question by itself. You do not write anything for the arrow that goes back.</p>",
          terms=[T4["Indent"]], image=img("loop-in-python", 410), cheat=[{"code": "4 spaces", "say": "This line is in the loop"}]),
    learn("Line by line",
          "<p>Each symbol has its own line of code:</p>"
          + rows(("Count ← 5", "count = 5"), ("Count > 0?", "while count > 0:"), ("OUTPUT Count", "print(count), with 4 spaces"), ("Count ← Count - 1", "count = count - 1, with 4 spaces"), ('OUTPUT "Lift off!"', 'print("Lift off!")'), heads=("Symbol", "Line")) +
          "<p>START and STOP have no line. A Python program starts at the top and stops at the end.</p>"),
    learn("Decisions in Python",
          "<p>A decision with no loop uses the words <strong>if</strong> and <strong>else</strong>. The lines for Yes go under <strong>if</strong>. The lines for No go under <strong>else</strong>.</p>"
          + pair(PY_PASS) +
          "<p>Lines with <strong>if</strong>, <strong>else</strong> and <strong>while</strong> end with a colon.</p>", chart=chart("Pass or try again", *PASS), cheat=[{"code": "if score >= 50:", "say": "The Yes path"}, {"code": "else:", "say": "The No path"}]),
    quiz("Which line of Python does the same as OUTPUT Total?", ["print(total)", 'print("total")', "total = print()", "input(total)"], 1, "Total is a variable, so it has no speech marks. With speech marks, the screen shows the word total."),
    quiz("The last line now has 4 spaces in front. How many times does the screen show \u201cLift off!\u201d?", ["5 times", "1 time", "0 times", "4 times"], 2, "The spaces put the line in the loop. The loop runs 5 times, so the message shows 5 times.", title="Read the code", code=PY_WRONG),
    fill("Tap the missing parts. This program feeds 4 fish.", ["fish = [[1]]", "[[while]] fish < 5:", "    [[print]](fish)", "    fish = fish [[+]] 1", 'print("All fed")'], ["if", "input", "-"],
         "It starts at 1, adds 1 each time, and stops when fish is 5.", title="Fill in the code"),
    quiz("Which question from a flowchart does this Python line ask?", ["Lives <> 0?", "Lives = 0?", "Lives > 0?", "Lives ← 0"], 3, "In Python, != means not equal to. In a flowchart, the sign is <>.", title="Read the code", code=["while lives != 0:"]),
    loop("Your turn: match the code",
         "<p>This Python code shows 1, 2, 3, 4 and then \u201cAll fed\u201d.</p>" + py(PY_FISH) +
         "<p>The flowchart should do the same, but it shows only 1, 2, 3. One symbol does not match the code. Find it and put it right.</p>",
         FISH, "Look at the line that begins with while.", [([], [1, 2, 3, 4, "All fed"])], start="\n".join(FISH).replace("< 5", "< 4"), symbols=("decision",), extra=["Fish < 4?", "Fish > 5?"], done="Now the plan and the code match."),
    loop("Your turn: draw the code",
         "<p>Read this code. Then draw its flowchart.</p>" + py(PY_CHARGE) +
         "<p>The question comes first. The Yes arrow goes into the loop. After the last box in the loop, join an arrow back to the <strong>diamond</strong>. Test it with 4, with 5 and with 0.</p>",
         CHARGE, "One symbol for each line. The two lines with spaces are on the Yes path.", [([4], [4, 2, "Charge me"]), ([5], [5, 3, 1, "Charge me"]), ([0], ["Charge me"])], extra=["Power = 0?"], done="You can read Python! The flowchart and the code do the same job."),
    learn("Try real Python",
          "<p>Do you want to run the rocket in Python? Open the <a href=\"../tools/python-editor.html\">Python Editor</a> and type this code. Do not forget the 4 spaces.</p>" + py(PY_ROCKET) +
          "<p>To learn Python from the beginning, take <a href=\"../python-course/index.html\">Python Basic</a>. You will draw pictures with a turtle.</p>"),
    remember4(5, "You can now read a small Python program.")]},

 {"id": "money-box", "title": "Final Quiz and Project: Money Box", "summary": "Answer 12 questions from all four sections, make a program that saves money, and get your certificate.",
  "certificate": True, "certificate_text": "and built a pizza calculator, a theme park gate and a money box.", "steps": [
    learn("One last challenge",
          "<p>You started with the steps to wrap a present. Now you can make programs that decide and repeat.</p>"
          "<p>First, there are 12 questions from all four sections. You can try each one again until it is right.</p>"
          "<p>Then you make your last project. Your certificate is waiting at the end. Good luck!</p>"),
    quiz("Which symbol starts and stops a flowchart?", ["A terminator, with round ends", "A rectangle, with square corners", "A diamond, with four sharp points", "A parallelogram, with slanted sides"], 2, "START and STOP go in a terminator.", title="Question 1 of 12"),
    quiz("What goes in a rectangle?", ["Something to do", "A question", "An input", "An output"], 0, "A rectangle is a process symbol. It has one step to do.", title="Question 2 of 12"),
    quiz("The program does Score ← 10 and then Score ← 15. What is in Score now?", ["15", "10", "25", "10 and 15"], 3, "A variable keeps one value at a time. The new value takes the place of the old one.", title="Question 3 of 12"),
    quiz("Name is a variable with the value Ana. What does OUTPUT \"Name\" show?", ["Name", "Ana", "\"Ana\"", "Nothing"], 1, "Text in speech marks shows as it is. Without speech marks, you see the value.", title="Question 4 of 12"),
    quiz("\u201cYou must be 12 or older.\u201d Which condition is right?", ["Age >= 12", "Age > 12", "Age <= 12", "Age = 12"], 0, "12 is a Yes, so the sign needs the equal part.", title="Question 5 of 12"),
    quiz("The condition is Age >= 12. Which two numbers test the edge?", ["11 and 12", "12 and 13", "0 and 100", "10 and 20"], 3, "11 is the last No and 12 is the first Yes.", title="Question 6 of 12"),
    quiz("The heat must be from 18 to 25. Which condition is right?", ["Heat >= 18 AND Heat <= 25", "Heat >= 18 OR Heat <= 25", "Heat >= 18 AND <= 25", "Heat > 18 AND Heat < 25"], 1, "Both must be true, so use AND. 18 and 25 are both good, so both signs need the equal part.", title="Question 7 of 12"),
    quiz("What does this program show?", ["2, 4, 6, 8", "2, 4, 6", "4, 6, 8", "2, 4, 6, 8, 10"], 2, "It shows 8, and then Count is 10. 10 > 8 is true, so the loop stops.", title="Question 8 of 12", chart=chart("Count in twos", *TWOS)),
    quiz("Which box belongs inside the loop?", ["Total ← Total + Price", "Total ← 0", "OUTPUT Total", "START"], 1, "The program adds each price in the loop. The starting value comes before it, and the output comes after it.", title="Question 9 of 12"),
    quiz("Why does an infinite loop never stop?", ["Nothing in the loop changes the answer", "The loop has no STOP symbol inside it", "The loop has too many steps to finish", "The answer changes every time round"], 0, "The question always gets the same answer, so the program never finds the way out.", title="Question 10 of 12"),
    fill("Tap the missing parts. This program adds numbers until you type 0.", ["Total ← [[0]]", "[[INPUT]] Number", "Total ← [[Total]] + Number", "Number [[=]] 0? No: go back", "[[OUTPUT]] Total"], ["1", ">"],
         "Start at 0, add each number to the old total, and stop at 0.", title="Question 11 of 12: fill in the blanks"),
    fill("Tap the words to finish each sentence.", ["Doing steps again and again is [[iteration]].", "Choosing which steps to do is [[selection]].", "A [[trace table]] shows how the variables change."], ["algorithm", "bug"],
         "You know the words that programmers use.", title="Question 12 of 12: fill in the blanks"),
    learn("Project: plan the money box",
          "<p>You want to save 50 dollars. Each week, you put some money in a box. How many weeks will it take?</p>"
          "<p>Work out one example by hand first:</p>"
          + rows(("20", "20", "1", "No"), ("20", "40", "2", "No"), ("15", "55", "3", "Yes"), heads=("Amount", "Total", "Weeks", "Total >= 50?")) +
          "<p>You need two variables that grow. <strong>Total</strong> adds the money. <strong>Weeks</strong> is a counter: it adds 1 each week. Both begin at 0.</p>"
          "<p>50 dollars is enough, so the question is <strong>Total >= 50?</strong></p>", project=True),
    loop("Project 1 of 2: fill the box",
         "<p>First, make a box that knows when it is full.</p>"
         "<ul><li>Total begins at 0.</li><li>Input an amount and add it to the total.</li><li>Ask if the total is 50 or more.</li><li>No: go back for the next amount.</li><li>Yes: show Full.</li></ul>"
         "<p>Test it with 20, 20 and 15. Then test it with only 50.</p>",
         BOX1, "It works like the shop till, but the question is about Total.", [([20, 20, 15], ["Full"]), ([50], ["Full"]), ([49, 1], ["Full"]), ([60], ["Full"])], extra=["Total > 50?", "Total ← Amount"], scene="moneybox", done="The box knows when it is full. Now count the weeks.", project=True),
    loop("Project 2 of 2: count the weeks",
         "<p>The box is on the board, but it says nothing yet. Add a counter for the weeks.</p>"
         "<ol><li>Tap <strong>Total ← 0</strong>. Add a process that gives Weeks its starting value.</li><li>Tap <strong>Total ← Total + Amount</strong>. Add a process that counts one more week.</li><li>Tap the diamond. Add an output for Yes. Show <strong>only the number</strong> of weeks.</li><li>Join the output to STOP.</li></ol>"
         "<p>Test it with 20, 20 and 15, with 50, and with 49 and 1.</p>",
         BOX, "Weeks needs two boxes: one before the loop, and one inside it.", BOXES, start=box_start(), extra=["Weeks ← 1", "Weeks ← Weeks + Amount", "OUTPUT Total"], scene="moneybox", done="You did it! Your program works for any amounts.", project=True),
    learn("Remember",
          "<p>You finished Flowcharts Basic! Tap <strong>Finish lesson</strong> to get your certificate.</p>"
          "<p><strong>What next?</strong></p><ul><li>Learn how programmers plan a whole program in <a href=\"../flowchart-course-2/index.html\">Flowcharts Advanced</a>.</li><li>Turn your plans into code with <a href=\"../python-course/index.html\">Python Basic</a>.</li><li>Draw anything you like in the <a href=\"../tools/flowchart-creator.html\">Flowchart Creator</a>.</li></ul>"
          "<p><strong>Bonus, if you like:</strong> use the Flowchart Creator. Ask the user how much they want to save. Put it in a variable called Goal, and use it in the question.</p>", remember=REM4[6])]},
]

if __name__ == "__main__":
    same(PY_ROCKET, WHILE_ROCKET)
    same(PY_ROCKET, ROCKET)
    same(PY_PASS, PASS, [49], [50])
    same(PY_CHARGE, CHARGE, [4], [5], [0])
    same(PY_FISH, FISH)
    for les in LESSONS:      # the text of a draw task and of a lesson is HTML: no bare sign may be left
        for st in les["steps"]:
            assert not re.search(r"[ \u00a0][<>]=?[ \u00a0]|<>|<=|(?<![a-z-])>=", re.sub(r"<!--.*?-->", "", st.get("html", ""))), st["html"]
    save(4, LESSONS)
