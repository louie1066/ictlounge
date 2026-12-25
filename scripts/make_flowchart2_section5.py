"""Builds content/flowchart-course-2/section-5.json (Flowcharts Advanced, Section 5 Exam Skills). Run: python3 scripts/make_flowchart2_section5.py
Key words, Remember boxes, examples, both exam-style sets, the final quiz and the certificate were approved by Mark (claude/flowchart-advanced-section5-proposal.md). All questions are our own.
Pictures: node scripts/make_flowchart2_diagrams.js. Tests: node scripts/test_flowchart_course.js. Syllabus: Cambridge 0478 for 2026 to 2028, 7.8 and 7.9 (page 26), command words (page 49).
Marks: every exam-style question shows its marks, and a mark scheme comes after the set. Learners add up their own marks.
Wording: for a 13-year-old, one idea in each sentence, and nothing that only Flowcharts Basic explains."""
import re

from make_flowchart2_section1 import ALT, ASK, FC2, beside, chart, choose, fill, grow, img, laid_out, learn, loop, out, pc_pseudo, quiz, rows, run, same, save, signs, sort, until
from make_flowchart2_section3 import count, gap
from make_flowchart2_section3b import result
from make_flowchart2_section4 import ask_until
from make_flowchart_section4 import trace

T25 = {w: {"word": w, "say": s, "eg": e} for w, s, e in (
    ("Problem statement", "The text that says what a program must do.", "\u201cShow the total number of pancakes.\u201d"),
    ("Amend", "Change an algorithm so that it does something new.", "Add a highest price of 12"),
    ("Mark scheme", "The list of what earns each mark in a question.", "1 mark for Total ← 0"),
    ("Precise", "Exact, with only one meaning.", "Age >= 12, not \u201cAge is 12 or more\u201d"),
    ("Command word", "The word that tells you what to do in a question.", "State, Describe, Identify"))}
REM25 = {k: [signs(x) for x in v] for k, v in {
    1: ["Find the inputs, the outputs and the method before you draw.", "Test your answer with the numbers in the question."],
    2: ["Read the whole algorithm before you change it.", "Change only what the question asks for."],
    3: ["Write exact conditions, and label both arrows: Yes and No.", "Give every total and every counter a starting value."],
    4: ["The command word and the marks tell you how much to write.", "In a trace table, write each new value in a new row."],
    5: ["Each job in the problem statement can earn marks, so do them all.", "Put the output after the loop when you need only the final result."],
    6: ["Read, plan, draw, test."],
}.items()}
ALT.update({
    "plan-an-answer": "Four steps, one under the other. 1 Read: mark the inputs and the outputs. 2 Plan: choose the method, such as a total. 3 Draw: one symbol at a time. 4 Test: use the numbers in the question. An orange arrow goes back from Test to Draw, with the words: wrong? correct it.",
    "read-the-problem": "The problem statement of the pancake caf\u00e9 with coloured labels. Type the pancakes for each table is an input. 0 to stop is a loop. Show the total is totalling. How many tables ordered more than 5 is counting.",
    "three-ways-to-amend": "Three ways to change an algorithm. Change a value: Count <= 3? becomes Count <= People? Add an input: INPUT People. Add a decision: Total > 12? Everything else stays the same.",
    "marks-in-an-answer": "The guitar question as six parts with one mark each. Total \u2190 0, a loop for 3 days, input in the loop, add to Total, Total / 3 after the loop, and an exact condition with both messages. Together they are 6 marks.",
    "wrong-and-right": "Pairs of mistakes and corrections. Average is over 30 becomes Average > 30. A decision with no labels becomes a decision with Yes and No. No starting value becomes Total \u2190 0. INPUT Age in a rectangle becomes INPUT Age in a parallelogram.",
    "command-words": "Five command words and what to write. State: one clear answer. Describe: the main points. Explain: how or why. Identify: find it and name it. Suggest: a good idea that fits.",
    "jobs-and-marks": "The night bus question with six jobs and one mark each: start at 0, repeat for 3 stops, two inputs in the loop, add and take away, output after the loop, and an exact decision with two messages.",
})


def remember(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM25[n])


def terms_of(*names):
    return [T25[n] for n in names]


def while_(cond, *steps):
    return [f"WHILE {cond}? DO", *steps, "ENDWHILE"]


# ---------- The flowcharts ----------
PAN = ["Total ← 0", "Big ← 0", "INPUT Pancakes", *while_("Pancakes <> 0", "Total ← Total + Pancakes", *choose("Pancakes > 5?", ["Big ← Big + 1"]), "INPUT Pancakes"), "OUTPUT Total", "OUTPUT Big"]


def laser(low=">=", big=">="):
    return ask_until("Players", f"Players {low} 2 AND Players <= 6", "Price ← Players * 9", *choose(f"Players {big} 5?", ["Price ← Price - 10"]), "OUTPUT Price")


def rink(n=3, cap=False):
    return ["Total ← 0", *(["INPUT People"] if n == "People" else []), *count(n, "INPUT Age", *choose("Age < 12?", ["Total ← Total + 3"], ["Total ← Total + 5"])), *(choose("Total > 12?", ["Total ← 12"]) if cap else []), "OUTPUT Total"]


def guitar(sign=">=", zero=True):
    return [*(["Total ← 0"] if zero else []), *count(3, "INPUT Minutes", "Total ← Total + Minutes", name="Day"), "Average ← Total / 3", "OUTPUT Average", *choose(f"Average {sign} 30?", out("Great"), out("Keep going"))]


def late(first=0, sign=">"):
    return [f"Late ← {first}", *count(5, "INPUT Days", *choose(f"Days {sign} 14?", ["Late ← Late + 1"]), name="Book"), "OUTPUT Late"]


def bird(first=False):
    a, b = (["INPUT Birds", "Total ← Birds", "Highest ← Birds"], 2) if first else (["Total ← 0", "Highest ← 0"], 1)
    return [*a, *count(4, "INPUT Birds", "Total ← Total + Birds", *choose("Birds > Highest?", ["Highest ← Birds"]), name="Day", first=b), "OUTPUT Total", "OUTPUT Highest"]


def zip_(small="<", both="AND"):
    return ask_until("Weight", f"Weight >= 30 {both} Weight <= 100", *choose(f"Weight {small} 50?", out("Small harness"), out("Large harness")))


COMIC = ["INPUT Price", "Total ← Price", "Lowest ← Price", *count(3, "INPUT Price", "Total ← Total + Price", *choose("Price < Lowest?", ["Lowest ← Price"]), first=2), "OUTPUT Total - Lowest"]
COMIC_START = gap(COMIC, ["Lowest ← Price", "Total ← Total + Price"], ["OUTPUT Total - Lowest", "STOP"])
COINS = ["INPUT Change", "Fives ← DIV(Change, 5)", "Ones ← MOD(Change, 5)", "OUTPUT Fives", "OUTPUT Ones"]
REST = ["INPUT A", "INPUT B", *while_("A >= B", "A ← A - B"), "OUTPUT A"]
DARTS = ["Points ← 0", *count(4, "INPUT Score", *choose("Score > 5?", ["Points ← Points + Score"], ["Points ← Points - 1"]), name="Throw"), "OUTPUT Points"]
BAGS_W = ["Trips ← 0", "INPUT Bags", *while_("Bags > 0", "Bags ← Bags - 4", "Trips ← Trips + 1"), "OUTPUT Trips"]
BAGS_R = ["Trips ← 0", "INPUT Bags", *until("Bags <= 0?", "Bags ← Bags - 4", "Trips ← Trips + 1"), "OUTPUT Trips"]
BUS = ["People ← 0", *count(3, "INPUT Board", "INPUT Leave", "People ← People + Board - Leave", name="Stop"), "OUTPUT People", *choose("People >= 20?", out("Full"), out("Seats free"))]
WALK = ["Money ← 0", "INPUT Laps", *while_("Laps <> 0", "Money ← Money + Laps * 2", "INPUT Laps"), "OUTPUT Money"]
BOX = [*until("Guess = 7?", "INPUT Guess"), *out("Open")]
BOX_NEW = ["Tries ← 0", *until("Guess = 7?", "INPUT Guess", "Tries ← Tries + 1"), *out("Open"), "OUTPUT Tries"]
SMALLER = ["INPUT A", "INPUT B", *choose("A < B?", ["OUTPUT A"], ["OUTPUT B"])]
FUEL = ["Laps ← 0", "INPUT Fuel", *while_("Fuel > 0", "Fuel ← Fuel - 10", "Laps ← Laps + 1"), "OUTPUT Laps"]
QUICK = ["Quick ← 0", *count(4, "INPUT Time", *choose("Time < 60?", ["Quick ← Quick + 1"])), "OUTPUT Quick"]
FOURS = ["X ← 1", *until("X > 50?", "X ← X * 4"), "OUTPUT X"]

P_PAN = ["Total ← 0", "Big ← 0", "INPUT Pancakes", "WHILE Pancakes <> 0 DO", "    Total ← Total + Pancakes", "    IF Pancakes > 5", "      THEN", "        Big ← Big + 1", "    ENDIF", "    INPUT Pancakes", "ENDWHILE", "OUTPUT Total", "OUTPUT Big"]
PY_PAN = ["total = 0", "big = 0", "pancakes = int(input())", "while pancakes != 0:", "    total = total + pancakes", "    if pancakes > 5:", "        big = big + 1", "    pancakes = int(input())", "print(total)", "print(big)"]
P_RINK = ["Total ← 0", "FOR Count ← 1 TO 3", "    INPUT Age", "    IF Age < 12", "      THEN", "        Total ← Total + 3", "      ELSE", "        Total ← Total + 5", "    ENDIF", "NEXT Count", "IF Total > 12", "  THEN", "    Total ← 12", "ENDIF", "OUTPUT Total"]
PY_RINK = ["total = 0", "for count in range(3):", "    age = int(input())", "    if age < 12:", "        total = total + 3", "    else:", "        total = total + 5", "if total > 12:", "    total = 12", "print(total)"]
P_BUS = ["People ← 0", "FOR Stop ← 1 TO 3", "    INPUT Board", "    INPUT Leave", "    People ← People + Board - Leave", "NEXT Stop", "OUTPUT People", "IF People >= 20", "  THEN", '    OUTPUT "Full"', "  ELSE", '    OUTPUT "Seats free"', "ENDIF"]
PY_BUS = ["people = 0", "for stop in range(3):", "    board = int(input())", "    leave = int(input())", "    people = people + board - leave", "print(people)", "if people >= 20:", '    print("Full")', "else:", '    print("Seats free")']
P_LATE = ["01 Late ← 1", "02 FOR Book ← 1 TO 5", "03     INPUT Days", "04     IF Days < 14", "05       THEN", "06         Late ← Late + 1", "07     ENDIF", "08 NEXT Book", "09 OUTPUT Late"]

GLITCH = '<div class="lb-glitch" data-lb-glitch><img src="../images/logic-course/glitch-loose.svg" width="84" height="84" alt="Glitch, a small purple gremlin with three eyes and a plug for a tail. He holds a spanner and grins."><p><strong>Glitch was here!</strong> \u201c%s\u201d</p></div>'
SET_A = [   # question, what earns the marks, marks
    ("1 (a)", "1 mark for the purpose: it shows the remainder", 1),
    ("1 (b)", "1 mark for taking B away from A again and again. 1 mark for when it stops: A is less than B", 2),
    ("2", "The Throw column (1)<br>The Score column (1)<br>The Points column (2)<br>The OUTPUT column (1)", 5),
    ("3", "1 mark for each line with an error, and 1 mark for each correction", 4),
    ("4", "1 mark for each check", 3),
    ("5", "1 mark for each value", 3),
    ("6", "1 mark for \u201cbefore the steps\u201d. 1 mark for \u201c0 trips\u201d", 2)]
SET_B = [
    ("1", "1 mark for each missing part", 4),
    ("2", "Tries ← 0 before the loop (1)<br>Add 1 to Tries (1)<br>Do this inside the loop (1)<br>Show Tries after Open (1)", 4),
    ("3", "Starting values (1)<br>A loop for 4 days (1)<br>An input for each day (1)<br>The total (1)<br>Compare, and store the highest (1)<br>Both outputs after the loop (1)", 6),
    ("4", "Input the weight (1)<br>Both limits, exact, with AND (2)<br>Ask again (1)<br>An exact decision for 50 (1)<br>Both messages (1)", 6)]
assert sum(m for _, _, m in SET_A) == 20 and sum(m for _, _, m in SET_B) == 20


def scheme(items):
    return rows(*[(f"<strong>{a}</strong>", b, str(c)) for a, b, c in items], ("<strong>Total</strong>", "", "20"), heads=("Question", "What gets the marks", "Marks"))


def link(page, words):
    return f'<a href="{page}.html">{words}</a>'


BIRDS = [([3, 9, 4, 6], [22, 9]), ([0, 0, 0, 0], [0, 0]), ([8, 2, 5, 1], [16, 8]), ([1, 2, 3, 7], [13, 7])]
RIDERS = [([20, 45], ["Small harness"]), ([50], ["Large harness"]), ([100], ["Large harness"]), ([101, 30], ["Small harness"]), ([29, 49], ["Small harness"])]

LESSONS = [
 {"id": "write-an-algorithm", "title": "Write an Algorithm from a Problem Statement", "summary": "Read a problem, find the inputs, the outputs and the method, and then draw and test your own flowchart.", "steps": [
    learn("An empty page",
          "<p>So far, many flowcharts were half finished. In an exam you often get only a text and an empty page. Where do you begin?</p>"
          "<p>The text is called a <strong>problem statement</strong>.</p><!--term-->"
          "<p>Do not draw at once. First read and plan. Then drawing is easy.</p>",
          terms=terms_of("Problem statement"), image=img("plan-an-answer", 560), cheat=[{"code": "Read, plan, draw, test", "say": "Four steps for every answer"}]),
    learn("Read the problem",
          "<p><strong>Story:</strong> You work in a pancake caf\u00e9. Here is the problem statement:</p>"
          "<p>\u201cType the number of pancakes for each table. Type 0 to stop. Show the total number of pancakes. Also show how many tables ordered more than 5.\u201d</p>"
          "<p>Each part tells you something. Mark the parts before you draw.</p>",
          image=img("read-the-problem", 470)),
    learn("Make a plan",
          "<p>Now write short answers to these questions:</p>"
          + rows(("What are the inputs?", "Pancakes, again and again"), ("When does it stop?", "When Pancakes is 0"), ("What are the outputs?", "Total and Big"), ("Which methods do I need?", "Totalling and counting"), ("Which starting values?", "Total ← 0 and Big ← 0"), heads=("Question", "Pancake caf\u00e9")) +
          "<p>Give each variable a clear name. <strong>Big</strong> counts the big orders.</p>",
          cheat=[{"code": "Plan", "say": "Inputs, outputs, method, starting values"}]),
    learn("Worked example: from the plan to the flowchart",
          "<p>Press <strong>Next symbol</strong>. Each symbol comes from one part of the plan.</p>",
          grow=grow(chart("Pancake caf\u00e9", *PAN), "Every flowchart begins with START.", "The total needs a starting value.", "The counter needs one too.", "Ask for the first table before the loop. Maybe it is 0 at once!",
                    "0 means stop. So go on only when Pancakes is not 0.", "Totalling: add the number of pancakes.", "Is this a big order? \u201cMore than 5\u201d is the sign >.", "Counting: add 1, not the number of pancakes.",
                    "Ask for the next table. Then go back to the question.", "After the loop, show the total.", "Then show the number of big orders.", "The job is finished.")),
    learn("Watch it run",
          "<p>Test the program with an easy list, and then with only 0.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 5 is not a big order, because 5 > 5 is false. And with only 0, the loop does not run at all.</p>",
          watch=run(chart("Pancake caf\u00e9", *PAN), {"3, 8, 5, 0": [3, 8, 5, 0], "6, 0": [6, 0], "0": [0]}, "pancakes", pick="You type")),
    learn("The same answer in pseudocode",
          "<p>You can also write this answer in pseudocode. It gets the same marks if the question lets you choose.</p>" + beside(P_PAN, PY_PAN) +
          "<p>Say it in words: \u201cWhile the number is not 0, add it to the total. If it is more than 5, count it.\u201d</p>",
          chart=chart("Pancake caf\u00e9", *PAN)),
    quiz("You must read this: \u201cType the age of each visitor. Type -1 to stop. Show how many are under 18.\u201d Which method do you need?", ["Counting", "Totalling", "Finding the maximum", "Linear search"], 2,
         "\u201cHow many\u201d means counting. Add 1 for each visitor who is under 18."),
    quiz("Which starting value belongs in this program: \u201cShow the total price of 4 books\u201d?", ["Total ← 0", "Total ← 4", "Price ← 0", "Books ← Total"], 0,
         "The program adds each price to Total. So Total must be 0 before the loop. The number 4 belongs in the loop."),
    sort("What does each part of a problem statement tell you?", ("Input", "Process", "Output"),
         [("Type the length of the garden", "Input"), ("Work out the average", "Process"), ("Show the longest time", "Output"), ("Add 10 for each extra hour", "Process"), ("The user enters a name", "Input"), ("Display a message", "Output")],
         "Type and enter are inputs. Show and display are outputs. Work out and add are processes.", title="Sort the parts"),
    fill("Tap the missing parts. \u201cType 5 prices. Show how many are more than 100.\u201d", ["Dear ← [[0]]", "FOR Count ← 1 TO [[5]]", "    INPUT Price", "    IF Price [[>]] 100", "      THEN", "        Dear ← Dear + [[1]]", "    ENDIF", "NEXT Count", "OUTPUT Dear"], ["Price", ">=", "100"],
         "There are 5 prices, so the loop goes to 5. \u201cMore than\u201d is the sign >. Counting adds 1."),
    trace("You type 2, 7 and 0. Finish the trace table.", "Pancake caf\u00e9", PAN, ["Total", "Big", "Pancakes", "OUTPUT"], [2, 7, 0],
          "2 is not a big order, but 7 is. The total is 2 + 7 = 9. Then 0 stops the loop, and the two results are shown.", title="Your turn: trace your answer", given=2),
    loop("Your turn: laser tag",
         "<p><strong>Problem statement:</strong> \u201cA laser tag team has <strong>2 to 6</strong> players. Type the number of players. Ask again until it is allowed. Each player pays <strong>9</strong>. A team of <strong>5 or more</strong> gets <strong>10</strong> off the price. Show the price.\u201d</p>"
         "<ol><li>Plan it first on paper: inputs, outputs, method.</li><li>Draw the check for 2 to 6.</li><li>Work out the price.</li><li>Take 10 off for a big team. Then show the price.</li></ol>"
         "<p>Test it with 1, 7, 4. It must show 36. Then test 5. It must show 35.</p>",
         laser(), "First comes the range check with AND. Then comes the price. Then ask if there are 5 or more players.", [([1, 7, 4], [36]), ([5], [35]), ([2], [18]), ([6], [44])], extra=["Players > 2 AND Players < 6?", "Players > 5?"], scene="laser",
         done="You went from a text to a program. Your limits work too: 2, 5 and 6."),
    remember(1, "You can now begin with a text and end with a tested flowchart.")]},

 {"id": "complete-and-change", "title": "Complete and Change a Flowchart", "summary": "Fill in the missing parts of a flowchart, and change an algorithm so that it does something new.", "steps": [
    learn("The ice rink has a new rule",
          "<p>An ice rink has a program for groups of 3 people. Under 12, you pay 3. All others pay 5.</p>"
          "<p>Today the rink has a new rule. Do you throw the program away and begin again? No! You <strong>amend</strong> it.</p><!--term-->"
          "<p>Exam questions do this too. They give you an algorithm, and then they ask for a change.</p>",
          terms=terms_of("Amend"), cheat=[{"code": "Amend", "say": "Change it to do something new"}]),
    learn("First, understand it",
          "<p>Read the whole flowchart and run it before you change anything.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 12 is not under 12. So a 12-year-old pays 5.</p>",
          watch=run(chart("Ice rink, 3 people", *rink()), {"10, 12, 40": [10, 12, 40], "5, 6, 7": [5, 6, 7]}, "rink", pick="Ages")),
    learn("Three ways to amend",
          "<p>Most changes are small. Find the one place that must change:</p>"
          "<ul><li><strong>Change a value or a condition.</strong> A new price or a new limit.</li><li><strong>Add an input.</strong> The user decides something new.</li><li><strong>Add a decision.</strong> There is a new rule.</li></ul>"
          "<p>All the other symbols stay the same.</p>", image=img("three-ways-to-amend", 470)),
    learn("Worked example: the new rule",
          "<p><strong>The change:</strong> \u201cA group never pays more than 12.\u201d</p>"
          "<ol><li><strong>What is new?</strong> A highest price. So we need a decision.</li><li><strong>Where does it go?</strong> After the loop, when the total is ready. But before the output!</li><li><strong>What does it say?</strong> Total > 12? If the answer is Yes, Total becomes 12.</li></ol><!--flow-->"
          "<p><strong>What to notice:</strong> 13 becomes 12, but 9 does not change.</p>",
          watch=run(chart("Ice rink with a highest price", *rink(cap=True)), {"10, 12, 40": [10, 12, 40], "5, 6, 7": [5, 6, 7]}, "rink", pick="Ages")),
    learn("The change in pseudocode",
          "<p>Only the last IF is new. Everything above it is the same as before.</p>" + beside(P_RINK, PY_RINK), chart=chart("Ice rink with a highest price", *rink(cap=True))),
    quiz("Somebody puts the new question Total > 12? inside the loop. Total ← 0 moves there too. What goes wrong?", ["The total begins again for each person", "The program is only slower", "The highest price becomes 5", "Nothing goes wrong"], 1,
         "Total ← 0 must stay before the loop. Inside the loop, it throws away the old total each time."),
    quiz("The rink changes one rule: children under 14 pay 3. What do you change?", ["Only the condition: Age < 14?", "The loop: Count <= 14?", "Both prices", "The output"], 3,
         "Only the limit is new, so only the condition changes. Do not touch the other symbols."),
    learn("How to complete a flowchart",
          "<p>In other questions, some parts are missing. Then work like a detective:</p>"
          "<ol><li>Read the problem statement.</li><li>Look at the symbol. A parallelogram needs INPUT or OUTPUT. A diamond needs a condition.</li><li>Look at the parts before and after it. Which variable has no value yet?</li><li>Run the finished flowchart in your head.</li></ol>",
          cheat=[{"code": "Missing part", "say": "Look at the symbol and its neighbours"}]),
    fill("Tap the missing parts. This program finds the highest of 6 scores. A score is never less than 0.", ["Highest ← [[0]]", "FOR Count ← 1 TO [[6]]", "    [[INPUT]] Score", "    IF Score [[>]] Highest", "      THEN", "        Highest ← [[Score]]", "    ENDIF", "NEXT Count", "OUTPUT Highest"], ["<", "Count", "OUTPUT"],
         "A larger score takes the place of the old one. Scores are never less than 0, so 0 is safe here."),
    trace("Three people come. Their ages are 11, 12 and 13. Finish the trace table.", "Ice rink with a highest price", rink(cap=True), ["Total", "Count", "Age", "OUTPUT"], [11, 12, 13],
          "11 pays 3, and the other two pay 5 each. The total is 13. That is more than 12, so it becomes 12.", title="Your turn: trace the new rule"),
    loop("Your turn: any number of people",
         "<p><strong>The change:</strong> \u201cA group can have any number of people. The user types the number of people first.\u201d</p>"
         "<ol><li>Run the program. It always asks for 3 ages.</li><li>Tap <strong>Total ← 0</strong> and add an input: INPUT People.</li><li>Which symbol says 3 people? Change it.</li></ol>"
         "<p>Test it with 2, 10, 12. There are 2 people, and they pay 8.</p>",
         rink("People"), "The loop must go on until Count is more than People. So change the 3 in the question.", [([2, 10, 12], [8]), ([1, 40], [5]), ([4, 5, 5, 5, 5], [12])], start="\n".join(rink()), symbols=("input", "process", "decision"), extra=["Count <= 3?", "Age <= People?"], scene="rink",
         done="One new input and one new condition. Everything else stayed the same."),
    loop("Your turn: the comic shop",
         "<p><strong>Problem statement:</strong> \u201cBuy 3 comics, and the <strong>cheapest</strong> one is free. Type the 3 prices. Show how much you pay.\u201d</p>"
         "<p>The board has most of the answer. Complete it:</p>"
         "<ol><li>The first price is the lowest so far. Tap <strong>Total ← Price</strong> and add this process.</li><li>In the loop, each price must go into the total. Tap the <strong>second</strong> INPUT Price and add a process.</li><li>Tap <strong>Count <= 3?</strong> and add the output. Then add STOP.</li></ol>"
         "<p>For 5, 3, 4 it must show 9.</p>",
         COMIC, "You pay for all the comics, but not for the cheapest one. So the output is Total - Lowest.", [([5, 3, 4], [9]), ([2, 6, 6], [12]), ([7, 7, 7], [14]), ([8, 5, 2], [13])], start=COMIC_START, symbols=("terminator", "process", "output"), extra=["Lowest ← 0", "OUTPUT Total"], scene="comics",
         done="You found three missing parts. The program needs a total and a minimum."),
    remember(2, "You can now complete an algorithm, and change it without breaking it.")]},

 {"id": "common-mistakes", "title": "Common Mistakes That Lose Marks", "summary": "See how an answer gets its marks, learn the mistakes that lose them, and mark an exam answer yourself.", "steps": [
    learn("Where do the marks come from?",
          "<p>A teacher does not say \u201cthis looks good\u201d. A list says what earns each mark.</p><!--term-->"
          "<p>So an answer with one mistake still gets most of its marks. Never leave the page empty!</p>"
          "<p>Here is a question for 6 marks: \u201cType the minutes of guitar practice for 3 days. Show the average. If it is 30 or more, show Great. If not, show Keep going.\u201d</p>",
          terms=terms_of("Mark scheme"), image=img("marks-in-an-answer", 540), cheat=[{"code": "Mark scheme", "say": "What earns each mark"}]),
    learn("Be precise",
          "<p>A computer cannot guess. So your conditions must be <strong>precise</strong>.</p><!--term-->"
          + rows(("Average is more than 30", "Average > 30"), ("Age between 5 and 12", "Age >= 5 AND Age <= 12"), ("Answer is yes", 'Answer = "yes"'), ("Is it big enough?", "Size >= 40"), heads=("Not precise", "Precise")) +
          "<p>Words such as \u201cis more than\u201d are not accepted in an algorithm. Use the signs.</p>",
          terms=terms_of("Precise"), cheat=[{"code": "x > y", "say": "Precise. Not: x is greater than y"}]),
    learn("Mistakes in the drawing",
          "<ul><li><strong>No Yes or No.</strong> Label both arrows of a decision.</li><li><strong>The wrong symbol.</strong> INPUT and OUTPUT go in a parallelogram.</li><li><strong>No way out.</strong> A loop must be able to stop.</li><li><strong>No starting value.</strong> A total begins at 0.</li></ul>",
          image=img("wrong-and-right", 500)),
    learn("Mistakes in the thinking",
          "<ul><li><strong>The edge is wrong.</strong> \u201c30 or more\u201d is >= 30, not > 30.</li><li><strong>A new name for the same thing.</strong> Total and Sum are two different variables. Use one name.</li><li><strong>Output inside the loop.</strong> Then the result is shown again and again.</li><li><strong>One job is missing.</strong> Read the question again at the end.</li></ul>"
          "<p>Tick each job in the question when it is in your answer.</p>",
          cheat=[{"code": "30 or more", "say": ">= 30"}, {"code": "More than 30", "say": "> 30"}, {"code": "Under 30", "say": "< 30"}]),
    learn("Watch the right answer",
          "<p>This answer gets 6 marks. Find each part from the picture.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 30 is enough for Great. This is the edge, so test it.</p>",
          watch=run(chart("Guitar practice", *guitar()), {"20, 40, 30": [20, 40, 30], "10, 20, 30": [10, 20, 30]}, "guitar", pick="Minutes")),
    quiz("Which condition is precise?", ["Speed <= 50", "Speed is 50 or less", "Speed is not too high", "Speed 50"], 2,
         "Speed <= 50 has a variable, a sign and a value. There is only one way to read it."),
    quiz("The question says: \u201cPlayers must be under 16.\u201d Which condition is right?", ["Age < 16", "Age <= 16", "Age > 16", "Age = 16"], 0,
         "A 16-year-old is not under 16. So 16 must give No, and the sign is <."),
    sort("Here are parts of answers. Which ones get the mark, and which ones lose it?", ("Gets the mark", "Loses the mark"),
         [("Total ← 0 before the loop", "Gets the mark"), ("Age is bigger than 5", "Loses the mark"), ("A diamond with only a Yes arrow", "Loses the mark"), ("Count ← Count + 1 in the loop", "Gets the mark"), ("OUTPUT Total in a rectangle", "Loses the mark"), ("Marks >= 50 in a diamond", "Gets the mark")],
         "Look for exact signs, two labelled arrows and the right symbol.", title="You are the teacher"),
    learn("Glitch\u2019s answer",
          GLITCH % "I am so fast! I finished before I read the question." +
          "<p>Here is his answer to the guitar question. He forgot something at the beginning. And look at the last question!</p><!--flow-->"
          "<p>Look for these six parts. Each one is worth 1 mark:</p><ol><li>Total begins at 0.</li><li>A loop for 3 days.</li><li>The input is inside the loop.</li><li>The minutes are added to Total.</li><li>The average comes after the loop.</li><li>An exact condition with both messages.</li></ol>",
          chart=chart("Glitch\u2019s answer", *guitar(">", False))),
    quiz("How many of the 6 marks does Glitch get?", ["4", "6", "0", "2"], 3,
         "He loses 1 mark for no Total ← 0. He loses 1 mark because > 30 is not \u201c30 or more\u201d. The other four parts are right."),
    fill("Tap the correct parts. Each line had a mistake.", ["\u201c10 or more\u201d: Points [[>=]] 10", "\u201cmore than 10\u201d: Points [[>]] 10", "\u201cunder 10\u201d: Points [[<]] 10", "\u201cfrom 1 to 10\u201d: Points >= 1 [[AND]] Points <= 10"], ["=", "OR"],
         "\u201cOr more\u201d needs the equal part. \u201cMore than\u201d and \u201cunder\u201d do not.", title="Fix the conditions"),
    trace("You type 29, 30 and 31. Finish the trace table for the right answer.", "Guitar practice", guitar(), ["Total", "Day", "Minutes", "Average", "OUTPUT"], [29, 30, 31],
          "The total is 90, and 90 / 3 is 30. The average is shown first. Then 30 >= 30 is true, so Great is shown.", title="Your turn: trace the edge"),
    loop("Your turn: give Glitch his marks back",
         "<p>Correct Glitch\u2019s answer. There are <strong>two</strong> mistakes.</p>"
         "<ol><li>Run it. It stops with an error. Which variable has no value?</li><li>Tap <strong>START</strong> and add the missing process.</li><li>Run it with 20, 40, 30. The average is 30, but the message is wrong. Correct the condition.</li></ol>",
         guitar(), "The total needs a starting value. And \u201c30 or more\u201d needs the equal part.", [([20, 40, 30], [30, "Great"]), ([10, 20, 30], [20, "Keep going"]), ([29, 29, 29], [29, "Keep going"]), ([60, 50, 40], [50, "Great"])], start="\n".join(guitar(">", False)), symbols=("process", "decision"), extra=["Average > 30?", "Average ← 0"], scene="guitar",
         done="6 out of 6! Glitch says he knew it all the time."),
    remember(3, "You can now see an answer with the eyes of the teacher who marks it.")]},

 {"id": "exam-set-a", "title": "Exam-Style Set A: Read, Trace and Correct", "summary": "Warm up with a coin machine. Then answer six exam-style questions for 20 marks, with a mark scheme.", "steps": [
    learn("How set A works",
          "<p>First, warm up. Then answer <strong>six questions</strong>. They have <strong>20 marks</strong> in all.</p>"
          "<ul><li>Use paper. Write down the marks you get for your <strong>first</strong> try.</li><li>A mark scheme comes after question 6.</li><li>In an exam you get about 1 and a half minutes for each mark. So this set takes about 30 minutes. Here you have no timer.</li></ul>"),
    learn("Look for the command word",
          "<p>One word in the question tells you what to do. It is the <strong>command word</strong>.</p><!--term-->"
          "<p>The marks help too. For 1 mark, write one clear point. For 2 marks, write two points.</p>",
          terms=terms_of("Command word"), image=img("command-words", 480), cheat=[{"code": "State", "say": "One clear answer"}, {"code": "Describe", "say": "The main points"}, {"code": "Explain", "say": "How or why"}, {"code": "Identify", "say": "Find it and name it"}]),
    learn("Warm up: the coin machine",
          "<p>A machine has coins of 5 and coins of 1. Watch what it does with 17.</p><!--flow-->"
          "<p>DIV gives the number of whole fives. MOD gives what is left.</p>",
          watch=run(chart("Coin machine", *COINS), {"17": [17], "20": [20], "4": [4]}, pick="Change")),
    learn("Warm up: two kinds of answer",
          "<p>Here are two questions about the coin machine, with good answers.</p>"
          "<p><strong>State the purpose of the algorithm. (1 mark)</strong><br>\u201cIt shows the fewest coins of 5 and 1 for the change.\u201d</p>"
          "<p><strong>Describe the processes in the algorithm. (2 marks)</strong><br>\u201cIt divides the change by 5 to find the number of 5 coins. It uses the remainder for the number of 1 coins.\u201d</p>"
          "<p>The first answer says what it is <strong>for</strong>. The second one says what it <strong>does</strong>.</p>"),
    quiz("Look at the flowchart. A and B are whole numbers above 0. State the purpose of this algorithm.", ["It shows the remainder when A is divided by B", "It shows how many times B fits into A", "It shows the difference between A and B", "It shows the smaller of the two numbers"], 1,
         "Try 17 and 5: 17, 12, 7, 2. Then 2 is less than 5, so it stops. 2 is the remainder.", title="Question 1 (a) of 6 (1 mark)", chart=chart("What is it for?", *REST)),
    fill("Look at the same flowchart. Describe the processes in it.", ["It takes [[B]] away from [[A]] again and again.", "It stops when A is [[less]] than B."], ["more"],
         "Your answer needs two points: what the loop does, and when it stops.", title="Question 1 (b) of 6 (2 marks)", chart=chart("What is it for?", *REST)),
    trace("The scores are 7, 3, 9 and 5. Complete the trace table.", "A game of darts", DARTS, ["Throw", "Score", "Points", "OUTPUT"], [7, 3, 9, 5],
          "7 and 9 are more than 5, so they are added. 3 and 5 are not, so each one takes 1 point away. 5 > 5 is false!", title="Question 2 of 6 (5 marks)"),
    learn("Watch the darts",
          "<p>Did you find 14? Here is the game from question 2.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 5 is at the edge. It is not <strong>more than</strong> 5.</p>",
          watch=run(chart("A game of darts", *DARTS), {"7, 3, 9, 5": [7, 3, 9, 5]}, "darts", pick="Scores")),
    learn("Question 3 of 6: read the algorithm",
          "<p>You type how many days each of 5 library books was kept. The program counts the books that were kept for <strong>more than 14 days</strong>. This algorithm has <strong>two errors</strong>.</p>" + pc_pseudo(P_LATE, "Pseudocode with line numbers") +
          "<p>Find them before you go on. Write down the two line numbers and the correct lines.</p>"),
    quiz("Identify the two lines with errors.", ["Lines 01 and 04", "Lines 02 and 06", "Lines 03 and 04", "Lines 01 and 09"], 2,
         "Line 01: the counter must begin at 0. Line 04: \u201cmore than 14\u201d is Days > 14.", title="Question 3 (a) of 6 (2 marks)"),
    loop("Question 3 (b) of 6 (2 marks)",
         "<p>Correct the two errors. This is the same algorithm as a flowchart.</p>"
         "<p>It must count the books that were kept for <strong>more than 14 days</strong>.</p>",
         late(), "Only two symbols change: the first process and the question.", [([14, 15, 3, 20, 30], [3]), ([14, 14, 14, 14, 14], [0]), ([15, 15, 15, 15, 15], [5])], start="\n".join(late(1, "<")), symbols=("process",), extra=["Late ← 1", "Days < 14?", "Days >= 14?"],
         done="14 days is not late, but 15 days is. Both errors are gone."),
    fill("Give the name of the check for each problem.", ["A username has 6 to 12 characters: a [[length]] check", "A month is a number from 1 to 12: a [[range]] check", "A new password is typed two times: a [[double entry]] check"], ["presence", "visual"],
         "A length check counts characters. A range check tests a value. Double entry compares two copies.", title="Question 4 of 6 (3 marks)"),
    fill("A minibus takes 1 to 8 people. Suggest test data.", ["The largest extreme value: [[8]]", "Boundary data at the top limit: 8 and [[9]]", "Abnormal data of the wrong type: [[\"six\"]]"], ["4", "7"],
         "8 is the largest accepted value, and 9 is the first rejected value. \u201csix\u201d is a word, not a number.", title="Question 5 of 6 (3 marks)"),
    fill("You carry shopping bags to the car, 4 on each trip. A program counts the trips. Explain why WHILE is better than REPEAT when there are 0 bags.", ["WHILE checks the condition [[before]] the steps.", "So with 0 bags, the answer is [[0]] trips."], ["after", "1"],
         "REPEAT always does the steps one time. With 0 bags it counts 1 trip, and that is wrong.", title="Question 6 of 6 (2 marks)"),
    learn("Mark scheme for set A", "<p>Give yourself marks for your <strong>first</strong> try. Then add them up.</p>" + scheme(SET_A) + "<p>In question 1, your own words get the marks too. The meaning must be the same.</p>"),
    learn("Which lesson can help me?",
          "<p>Did you lose marks in a question? Go back to the lesson that teaches it. Then try the question again.</p>"
          + rows(("<strong>1</strong>", link("purpose-of-an-algorithm", "Explain the Purpose")), ("<strong>2</strong>", link("trace-tables-with-loops", "Trace Tables with Loops")), ("<strong>3</strong>", link("find-and-correct-errors", "Find and Correct Errors")),
                 ("<strong>4</strong>", link("range-and-length-checks", "Range and Length Checks") + " and " + link("verification-checks", "Verification")), ("<strong>5</strong>", link("test-data", "Test Data")), ("<strong>6</strong>", link("three-kinds-of-loop", "Three Kinds of Loop")), heads=("Question", "Lesson"))),
    remember(4, "Set A is done. You can read, trace and correct algorithms for marks.")]},

 {"id": "exam-set-b", "title": "Exam-Style Set B: Write and Change", "summary": "Warm up on the night bus. Then complete, change and write algorithms in four exam-style questions for 20 marks.", "steps": [
    learn("How set B works",
          "<p>First, warm up with one long question. Then answer <strong>four questions</strong>. They have <strong>20 marks</strong> in all.</p>"
          "<ul><li>Plan each answer on paper first.</li><li>Write down the marks you get for your <strong>first</strong> try.</li><li>A mark scheme comes after question 4.</li><li>In an exam, this set takes about 30 minutes. Here you have no timer.</li></ul>"),
    learn("Warm up: find the jobs",
          "<p><strong>Problem statement (6 marks):</strong> \u201cA night bus stops 3 times. At each stop, type how many people get on and how many get off. At the end, show how many people are on the bus. If there are 20 or more, show Full. If not, show Seats free.\u201d</p>"
          "<p>Long questions are only many small jobs. Each job can get a mark.</p>", image=img("jobs-and-marks", 540)),
    learn("Warm up: one job at a time",
          "<p>Press <strong>Next symbol</strong>. Look for the six marks.</p>",
          grow=grow(chart("Night bus", *BUS), "Begin with START.", "The bus is empty at first. (1 mark)", "Count the stops. The first stop is 1.", "Repeat for 3 stops. (1 mark)", "In the loop, ask how many get on.", "Also ask how many get off. (1 mark for both inputs)",
                    "Add the people who get on. Take away the people who get off. (1 mark)", "Go to the next stop.", "After the loop, show the number of people. (1 mark)", "\u201c20 or more\u201d is >= 20.", "Show Full on the Yes path.", "Show Seats free on the No path. (1 mark for an exact decision with both messages)", "The job is finished.")),
    learn("Warm up: watch the bus",
          "<p>Now test the answer. The second list ends with exactly 20 people.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the number is shown only one time. The output is after the loop.</p>",
          watch=run(chart("Night bus", *BUS), {"Busy night": [10, 0, 8, 2, 6, 1], "Exactly 20": [10, 0, 10, 0, 0, 0], "Quiet night": [5, 0, 4, 3, 2, 2]}, "nightbus")),
    learn("Warm up: the same in pseudocode", "<p>Many exam answers are in pseudocode. The six marks are the same.</p>" + beside(P_BUS, PY_BUS), chart=chart("Night bus", *BUS)),
    quiz("What happens if OUTPUT People is inside the loop?", ["The number is shown 3 times", "The number is always 0", "The program never stops", "The number is shown one time"], 1,
         "The loop runs 3 times, so the output comes 3 times. The question wants only the number at the end."),
    fill("On a sponsored walk, you get 2 for each lap. Type the laps of each walker, and type 0 to stop. The program shows all the money. Complete the pseudocode.", ["Money ← [[0]]", "INPUT Laps", "WHILE Laps [[<>]] 0 DO", "    Money ← [[Money]] + Laps * 2", "    [[INPUT]] Laps", "ENDWHILE", "OUTPUT Money"], ["=", "OUTPUT", "1"],
         "Go on while Laps is not 0. Add to the old money. Ask for the next walker at the end of the loop.", title="Question 1 of 4 (4 marks)"),
    loop("Question 2 of 4 (4 marks)",
         "<p>A box opens when you guess the secret number, <strong>7</strong>. Here is the algorithm.</p>"
         "<p><strong>Amend it.</strong> It must also count the guesses. After Open, it shows how many guesses you needed. Use the variable <strong>Tries</strong>.</p>"
         "<p>For 3, 9, 7 it must show Open, and then 3.</p>",
         BOX_NEW, "A counter needs three things: a starting value, + 1 in the loop, and an output at the end.", [([7], ["Open", 1]), ([3, 9, 7], ["Open", 3]), ([1, 2, 3, 4, 7], ["Open", 5])], start="\n".join(BOX), symbols=("process", "output"), extra=["Tries ← 1", "Tries ← Tries + Guess", "OUTPUT Guess"], scene="secretbox",
         done="The box opens, and it knows how many guesses you made."),
    loop("Question 3 of 4 (6 marks)",
         "<p>You watch birds for <strong>4 days</strong>. Draw a flowchart for this problem:</p>"
         "<ul><li>Type the number of birds for each day.</li><li>Show the <strong>total</strong> number of birds.</li><li>Then show the <strong>highest</strong> number in one day.</li></ul>"
         "<p>Use the variables Birds, Total, Highest and Day. For 3, 9, 4, 6 it must show 22 and then 9.</p>",
         bird(), "Use a loop from 1 to 4. In the loop: input, add to the total, and compare with the highest.", BIRDS, extra=["Birds < Highest?", "Total ← Total + 1", "Highest ← Highest + 1"], scene="birds",
         done="You used totalling and a maximum in one loop. Highest can begin at 0, because birds are never less than 0."),
    loop("Question 4 of 4 (6 marks)",
         "<p>A zip line is safe for riders from <strong>30 to 100 kg</strong>. Draw a flowchart for this problem:</p>"
         "<ul><li>Type the weight. Ask again until it is allowed.</li><li>Under <strong>50</strong>, show: Small harness.</li><li>For 50 or more, show: Large harness.</li></ul>"
         "<p>Use the variable Weight. For 20, 45 it must show only Small harness.</p>",
         zip_(), "First comes a range check with AND. No goes back to the input. Then comes the second question.", RIDERS, extra=["Weight >= 30 OR Weight <= 100?", "Weight > 30 AND Weight < 100?", "Weight <= 50?"], scene="zipline",
         done="30, 50 and 100 all work. Your riders are safe at every limit."),
    learn("Mark scheme for set B", "<p>Give yourself marks for your <strong>first</strong> try. Then add them up.</p>" + scheme(SET_B) + "<p>In questions 2, 3 and 4, another correct algorithm gets the marks too. For example, Highest can begin with the first number of birds.</p>"),
    learn("Which lesson can help me?",
          "<p>Did you lose marks in a question? Go back to the lesson that teaches it. Then try the question again.</p>"
          + rows(("<strong>1</strong>", link("find-the-average", "Find the Average") + ", with a stop value"), ("<strong>2</strong>", link("totalling-and-counting", "Totalling and Counting") + " and " + link("complete-and-change", "Complete and Change")), ("<strong>3</strong>", link("maximum-and-minimum", "Maximum and Minimum")),
                 ("<strong>4</strong>", link("range-and-length-checks", "Range and Length Checks")), heads=("Question", "Lesson"))),
    remember(5, "Set B is done. You can write and change algorithms for marks.")]},

 {"id": "final-quiz", "title": "Final Quiz and Certificate", "summary": "Answer 12 questions from all five sections and get your certificate.",
  "certificate": True, "certificate_text": "and answered two sets of exam-style questions on flowcharts, trace tables and pseudocode.", "steps": [
    learn("One last challenge",
          "<p>You began this course with a cake stall. Now you can plan, draw, trace, correct and test algorithms.</p>"
          "<p>There are 12 questions, from all five sections. You can try each one again until it is right.</p>"
          "<p>Your certificate is waiting at the end. Good luck!</p>"),
    quiz("You draw a flowchart for a new program. Which stage of the life cycle is this?", ["Design", "Analysis", "Coding", "Testing"], 1, "In the design stage you plan the program. Flowcharts, structure diagrams and pseudocode belong here.", title="Question 1 of 12"),
    quiz("A symbol has double lines at the sides and the words Clean tank. What happens there?", ["The flowchart called Clean tank runs", "The user types Clean tank", "The words Clean tank are shown", "The program stops"], 3, "It is a subroutine. The program does its steps, and then it comes back.", title="Question 2 of 12"),
    quiz("The program does X ← 1. Then it does REPEAT X ← X * 4 UNTIL X > 50. What is in X at the end?", ["64", "16", "50", "256"], 0, "X is 4, 16 and then 64. 64 > 50 is true, so the loop stops.", title="Question 3 of 12"),
    quiz("What is the purpose of this algorithm?", ["It shows the smaller of two numbers", "It shows the larger of two numbers", "It puts two numbers in order", "It adds two numbers"], 2, "If A is less than B, it shows A. If not, it shows B. So you always see the smaller number.", title="Question 4 of 12", chart=chart("Two numbers", *SMALLER)),
    quiz("You type 25 for Fuel. What does this program show?", ["3", "2", "2.5", "-5"], 1, "Fuel is 25, 15, 5 and then -5. The steps ran 3 times, so Laps is 3.", title="Question 5 of 12", chart=chart("Race car", *FUEL)),
    quiz("You type 45, 60, 72 and 59. What does this program show?", ["2", "3", "104", "4"], 3, "Only 45 and 59 are less than 60. The program counts them. It does not add them.", title="Question 6 of 12", chart=chart("Quick times", *QUICK)),
    quiz("An array has 20 names. A linear search looks for a name that is not there. How many names does it check?", ["20", "1", "10", "19"], 0, "It checks each name, from the first to the last. Only then does it know that the name is not there.", title="Question 7 of 12"),
    quiz("An array holds 4, 9, 1, 6. What does it hold after one pass of a bubble sort, in ascending order?", ["4, 1, 6, 9", "1, 4, 6, 9", "4, 9, 6, 1", "9, 6, 4, 1"], 2, "4 and 9 stay. 9 and 1 swap. 9 and 6 swap. So 9 is now at the end.", title="Question 8 of 12"),
    quiz("A code must be 2 letters, and then 4 digits. Which check tests this pattern?", ["Format check", "Range check", "Presence check", "Visual check"], 3, "A format check tests if the characters follow a set pattern.", title="Question 9 of 12"),
    quiz("A number must be from 10 to 99. What is the boundary data for the lowest limit?", ["9 and 10", "10 and 11", "10 and 99", "99 and 100"], 1, "9 is the last rejected value, and 10 is the first accepted value.", title="Question 10 of 12"),
    fill("Tap the missing signs and words.", ["\u201cFrom 5 to 12\u201d: Age [[>=]] 5 [[AND]] Age <= 12", "\u201cUnder 18\u201d: Age [[<]] 18"], ["OR", ">"], "5 is accepted, so use >=. Both parts must be true, so use AND. 18 is not under 18, so use <.", title="Question 11 of 12: fill in the blanks"),
    fill("How do you answer a problem statement? Fill in the order.", ["1. Find the [[inputs and outputs]].", "2. Choose the [[method]].", "3. [[Draw]] the flowchart.", "4. [[Test]] it with numbers."], ["Guess", "colour"], "Read, plan, draw, test. It works for every algorithm question.", title="Question 12 of 12: fill in the blanks"),
    learn("Remember",
          "<p>You finished Flowcharts Advanced! Tap <strong>Finish lesson</strong> to get your certificate.</p>"
          "<p><strong>What next?</strong></p><ul><li><a href=\"../python-course-2/index.html\">Python Intermediate</a>: turn your algorithms into real code.</li><li><a href=\"../igcse-cs/algorithm-design-and-problem-solving.html\">Unit 7 Algorithm Design and Problem-solving</a>: see the whole IGCSE unit.</li><li><a href=\"../tools/flowchart-creator.html\">Flowchart Creator</a>: draw anything you like.</li></ul>", remember=REM25[6])]},
]


def shows(code, *pairs):
    for ins, want in pairs:
        got = result(code, ins)
        assert got == (want if isinstance(want, str) else [str(w) for w in want]), (code, ins, got, want)


def prove():
    """Every result that the lessons state, run in the flowchart engine. The Python versions show the same."""
    shows(PAN, ([3, 8, 5, 0], [16, 1]), ([6, 0], [6, 1]), ([0], [0, 0]), ([2, 7, 0], [9, 1]))
    shows(laser(low=">"), ([2, 4], [36])), shows(laser(big=">"), ([5], [45]))
    shows(rink(), ([10, 12, 40], [13]), ([5, 6, 7], [9])), shows(rink(cap=True), ([10, 12, 40], [12]), ([5, 6, 7], [9]), ([11, 12, 13], [12]))
    shows(guitar(">", False), ([20, 40, 30], "error")), shows(guitar(">"), ([20, 40, 30], [30, "Keep going"]))
    shows(COINS, ([17], [3, 2]), ([20], [4, 0]), ([4], [0, 4]))
    shows(REST, ([17, 5], [2]), ([20, 4], [0]), ([3, 7], [3]))
    shows(DARTS, ([7, 3, 9, 5], [14]))
    for a, s, w in ((1, "<", 2), (0, "<", 1), (1, ">", 4), (0, ">", 3)):
        shows(late(a, s), ([14, 15, 3, 20, 30], [w]))
    shows(BAGS_W, ([0], [0]), ([10], [3])), shows(BAGS_R, ([0], [1]), ([10], [3]))
    shows(BUS, ([10, 0, 8, 2, 6, 1], [21, "Full"]), ([10, 0, 10, 0, 0, 0], [20, "Full"]), ([5, 0, 4, 3, 2, 2], [6, "Seats free"]))
    shows(WALK, ([10, 20, 0], [60]), ([7, 0], [14]), ([0], [0]))
    shows(bird(True), *BIRDS)
    shows(zip_("<="), ([50], ["Small harness"])), shows(zip_(both="OR"), ([20], ["Small harness"]))
    shows(FOURS, ([], [64])), shows(SMALLER, ([4, 9], [4]), ([9, 4], [4]), ([5, 5], [5])), shows(FUEL, ([25], [3])), shows(QUICK, ([45, 60, 72, 59], [2]))
    a = [4, 9, 1, 6]
    for i in range(3):
        a[i:i + 2] = sorted(a[i:i + 2])
    assert a == [4, 1, 6, 9]
    same(PY_PAN, PAN, [3, 8, 5, 0], [6, 0], [0])
    same(PY_RINK, rink(cap=True), [10, 12, 40], [5, 6, 7])
    same(PY_BUS, BUS, [10, 0, 8, 2, 6, 1], [10, 0, 10, 0, 0, 0], [5, 0, 4, 3, 2, 2])
    for a, b in ((P_PAN, PAN), (P_RINK, rink(cap=True)), (P_BUS, BUS), ([x[3:] for x in P_LATE], late(1, "<"))):      # the pseudocode and the flowchart are the same program
        x, y = (laid_out("\n".join(c)) for c in (a, b))
        assert [s["text"].rstrip("?") for s in x["shapes"]] == [s["text"].rstrip("?") for s in y["shapes"]] and len(x["lines"]) == len(y["lines"]), a


if __name__ == "__main__":
    prove()
    for les in LESSONS:      # the text of a lesson and of a draw task is HTML: no bare sign may be left
        for st in les["steps"]:
            text = re.sub(r"<!--.*?-->", "", st.get("html", ""))
            assert not re.search(r"[ \u00a0][<>]=?[ \u00a0]|<>|<=|(?<![a-z-])>=", text), text
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), st["title"]
    save(5, LESSONS, FC2)
