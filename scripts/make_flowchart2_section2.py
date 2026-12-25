"""Builds content/flowchart-course-2/section-2.json (Flowcharts Advanced, Section 2 Read, Trace and Fix). Run: python3 scripts/make_flowchart2_section2.py
Key words, Remember boxes, the project and the quiz were approved by Mark (claude/flowchart-advanced-section2-proposal.md). The helpers are in make_flowchart2_section1.py.
Pictures: node scripts/make_flowchart2_diagrams.js. Tests: node scripts/test_flowchart_course.js. Syllabus: Cambridge 0478 for 2026 to 2028, 7.3, 7.7, 7.8 and 8.1.4(c) (pages 25 to 27, loops in pseudocode 44 and 45).

New here:
  moved(code, box, to)              the chart of some pseudocode with one arrow that goes to the wrong symbol
  trace2(...)                       trace() from Flowcharts Basic, also for a chart from moved()
Wording: for a 13-year-old, one idea in each sentence, and nothing that only Flowcharts Basic explains."""
import json
import re
import subprocess

from make_flowchart2_section1 import (ALT, ASK, FC2, IO, ROOT, beside, chart, choose, fill, grow, img, laid_out, learn, loop, out, pc_pseudo, program, quiz, rows, run,   # noqa: F401
                                      same, save, signs, sort, true_false, until)
from make_flowchart_section4 import trace

T22 = {w: {"word": w, "say": s, "eg": e} for w, s, e in (
    ("Purpose", "What an algorithm is for, in one sentence.", "It works out the cost of hiring a bike"),
    ("Describe the processes", "Say what the algorithm does, step by step.", "It multiplies the hours by 4"),
    ("Dry run", "Follow an algorithm by hand, one step at a time. No computer.", "Use a pencil and a trace table"),
    ("Trace table", "A table that shows each new value during a dry run.", "Coins, Lives, OUTPUT"),
    ("User prompt", "A message that tells the user what to type.", 'OUTPUT "Weight?"'),
    ("Pre-condition loop", "The condition is checked before the steps. The steps may not run at all.", "WHILE ... DO ... ENDWHILE"),
    ("Post-condition loop", "The condition is checked after the steps. The steps run at least once.", "REPEAT ... UNTIL"),
    ("Count-controlled loop", "The steps run a set number of times.", "FOR Count ← 1 TO 4 ... NEXT Count"),
    ("Error", "A mistake in an algorithm. The result is wrong, or it never stops.", "Price > 100, but it must be >="),
    ("Expected result", "The right answer. Work it out by hand first.", "100 must give 90"),
    ("Actual result", "What the algorithm really shows.", "100 gives 100"))}
REM22 = {k: [signs(x) for x in v] for k, v in {
    1: ["The purpose is the whole job in one sentence. The processes are the steps.", "Use the story, not only the signs: \u201cthe cost of hiring a bike\u201d, not \u201cHours times 4\u201d."],
    2: ["Do one symbol at a time. Write a value only when it changes.", "User prompts and outputs go in the OUTPUT column, exactly as they are shown."],
    3: ["Each time round the loop, check the condition with the newest values.", "Stop when the condition says stop, not when you think it is finished."],
    4: ["A pre-condition loop may not run at all. A post-condition loop always runs at least once.", "Do you know how many times? Use a count-controlled loop."],
    5: ["Compare the expected result with the actual result. If they are different, there is an error.", "Say where the error is, and write the correct line. Then test again."],
    6: ["One right answer does not prove that there are no errors."],
}.items()}
ALT.update({
    "purpose-and-processes": "Two cards about the same algorithm. Purpose, the whole job in one sentence: it works out the cost of hiring a bike. Processes, the steps: 1, multiply the hours by 4. 2, if the cost is more than 20, make it 20. 3, show the cost.",
    "trace-table-columns": "A trace table with the columns Coins, Lives and OUTPUT. The first row is 12 and 3. The next row has 4 under Lives. The last row has 2 under Coins and 4 under OUTPUT. Labels: one column for each variable, one column for the output, an empty box means no change.",
    "one-row-each-time": "A trace table for a bouncing ball. The first row, 80 and 0, holds the starting values. Then there is one row for each time round the loop: 40 and 1, 20 and 2, 10 and 3, 5 and 4. The output 4 is in the last row.",
    "three-kinds-of-loop": "Three small flowcharts. Pre-condition, WHILE: the question comes first, then the steps, then an arrow back to the question. Post-condition, REPEAT: the steps come first, then the question. Count-controlled, FOR: set the counter, ask the question, do the steps, add 1 to the counter and go back.",
    "find-an-error": "Four steps in a loop. 1, expected result: work it out by hand, 10. 2, actual result: run it, 6. 3, dry run: find the first wrong value. 4, correct it: write the right line. Then an arrow goes back: test again.",
    "taxi-trace-tables": "Two trace tables for Fare. Wrong: 4, 6, 4, 6, 4, 6. The fare goes back to 4 each time. Right: 4, 6, 8, 10. The fare grows by 2 each time.",
})


def remember(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM22[n])


def terms_of(*names):
    return [T22[n] for n in names]


def moved(code, box, to):
    c = laid_out("\n".join(code))
    ids = {s["text"]: s["id"] for s in c["shapes"]}
    next(x for x in c["lines"] if x["from"] == ids[box])["to"] = ids[to]
    return c


def trace2(ask, name, start, columns, ins, explain, given=1, **more):
    js = ("const F=require('./js/flowchart-core.js'),C=require('./js/flowchart-course.js'),[chart,columns,ins]=JSON.parse(process.argv[1]);"
          "const l=C.frames(F.clean(chart),{in:ins});if(!/finished/.test(l[l.length-1].text))throw l[l.length-1].text;console.log(JSON.stringify(C.traceRows(l,columns).rows))")
    table = json.loads(subprocess.run(["node", "-e", js, json.dumps([start, columns, ins])], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    d = trace(ask, name, ["Go ← 1"], ["Go"], [], explain, given, **more)      # the same words around the table
    return {**d, "chart": {"name": name, "chart": start}, "columns": columns, "rows": [[c if c is not None else (None if k < given else "") for c in r] for k, r in enumerate(table)]}


# ---------- The flowcharts ----------
BIKE = ["INPUT Hours", "Cost ← Hours * 4", *choose("Cost > 20?", ["Cost ← 20"]), "OUTPUT Cost"]
APART = ["INPUT A", "INPUT B", *choose("A > B?", ["OUTPUT A - B"], ["OUTPUT B - A"])]
JOB = ["INPUT Hours", "Pay ← Hours * 8", *choose("Hours > 5?", ["Pay ← Pay + 10"]), "OUTPUT Pay"]
ZOO = ["INPUT People", *choose("People >= 10?", ["Cost ← People * 4"], ["Cost ← People * 5"]), "OUTPUT Cost"]
LIVES = ["INPUT Coins", "Lives ← 3", *choose("Coins >= 10?", ["Lives ← Lives + 1", "Coins ← Coins - 10"]), "OUTPUT Lives"]
PARCEL = [*out("Weight?"), "INPUT Weight", *out("Far?"), "INPUT Far", "Price ← 5", *choose("Weight > 10?", ["Price ← Price + 3"]), *choose('Far = "yes"?', ["Price ← Price * 2"]), "OUTPUT Price"]
JUICE = ["INPUT Juices", "Cost ← Juices * 3", *choose("Juices >= 4?", ["Cost ← Cost - 2"]), "OUTPUT Cost"]
BALL = ["INPUT Height", "Bounces ← 0", *until("Height < 10?", "Height ← Height / 2", "Bounces ← Bounces + 1"), "OUTPUT Bounces"]
ROBOT = ["INPUT Power", "Rooms ← 0", *until("Rooms = 4?", "Power ← Power - 20", "Rooms ← Rooms + 1", *choose("Power < 20?", ["Power ← 100"])), "OUTPUT Power"]
GUESS = ["Tries ← 0", *until("Guess = 4?", *out("Guess?"), "INPUT Guess", "Tries ← Tries + 1"), "OUTPUT Tries"]
PLANT = ["Height ← 2", "Weeks ← 0", *until("Height >= 10?", "Height ← Height + 3", "Weeks ← Weeks + 1"), "OUTPUT Weeks"]
ICE = ["INPUT Size", "Minutes ← 0", *until("Size <= 0?", "Size ← Size - 4", "Minutes ← Minutes + 1"), "OUTPUT Minutes"]
EAT_W = ["INPUT Biscuits", "Eaten ← 0", "WHILE Biscuits > 0? DO", "Biscuits ← Biscuits - 1", "Eaten ← Eaten + 1", "ENDWHILE", "OUTPUT Eaten"]
EAT_R = ["INPUT Biscuits", "Eaten ← 0", *until("Biscuits <= 0?", "Biscuits ← Biscuits - 1", "Eaten ← Eaten + 1"), "OUTPUT Eaten"]
THREES = ["FOR Count ← 1 TO 4", "OUTPUT Count * 3", "NEXT Count"]
CHARGE = ["INPUT Battery", "Hours ← 0", "WHILE Battery < 100? DO", "Battery ← Battery + 20", "Hours ← Hours + 1", "ENDWHILE", "OUTPUT Hours"]
TAXI = ["INPUT Km", "Fare ← 4", "Count ← 0", *until("Count = Km?", "Fare ← Fare + 2", "Count ← Count + 1"), "OUTPUT Fare"]
TAXI_BUG = ["INPUT Km", "Count ← 0", *until("Count = Km?", "Fare ← 4", "Fare ← Fare + 2", "Count ← Count + 1"), "OUTPUT Fare"]
ADD_BUG = ["Total ← 0", "Count ← 1", *until("Count = 3?", "Total ← Total + Count", "Count ← Count + 1"), "OUTPUT Total"]
DOWN_BUG = ["Count ← 1", *until("Count > 5?", "OUTPUT Count", "Count ← Count - 1")]


def shop(sign, plus):
    return ["INPUT Price", *choose(f"Price {sign} 100?", ["Price ← Price - 10"]), *choose("Price < 50?", [f"Price ← Price {plus} 5"]), "OUTPUT Price"]


SHOP, SHOP_BUG = shop(">=", "+"), shop(">", "-")


def prize(sign):
    return ["INPUT Tickets", 'Prize ← "None"', *choose("Tickets >= 20?", ['Prize ← "Sticker"']), *choose(f"Tickets {sign} 50?", ['Prize ← "Teddy"']), "OUTPUT Prize"]


def dance(add, ask):
    return ["Total ← 0", "Count ← 1", *until(ask, "INPUT Score", add, "Count ← Count + 1"), "OUTPUT Total"]


def claw(sign):
    return ["INPUT Coins", "Goes ← 0", f"WHILE Coins {sign} 3? DO", "Coins ← Coins - 3", "Goes ← Goes + 1", "ENDWHILE", "OUTPUT Goes", "OUTPUT Coins"]


PRIZE, PRIZE_BUG = prize(">="), prize(">")
DANCE, DANCE_BUG = dance("Total ← Total + Score", "Count > 3?"), dance("Total ← Score", "Count = 3?")
CLAW, CLAW_BUG = claw(">="), moved(claw(">"), "Goes ← Goes + 1", "Goes ← 0")
CLAW_R = ["INPUT Coins", "Goes ← 0", *until("Coins < 3?", "Coins ← Coins - 3", "Goes ← Goes + 1"), "OUTPUT Goes", "OUTPUT Coins"]
LATE = ["INPUT Minutes", *choose("Minutes > 60?", ["OUTPUT Minutes - 60"], out("On time"))]
BONUS = ["INPUT Points", "Bonus ← 2", *choose("Points > 10?", ["Bonus ← Bonus * 3"]), "OUTPUT Points + Bonus"]
XY = ["X ← 3", "Y ← 0", *until("X = 0?", "Y ← Y + X", "X ← X - 1"), "OUTPUT Y"]

P_EAT_W = ["INPUT Biscuits", "Eaten ← 0", "WHILE Biscuits > 0 DO", "    Biscuits ← Biscuits - 1", "    Eaten ← Eaten + 1", "ENDWHILE", "OUTPUT Eaten"]
P_EAT_R = ["INPUT Biscuits", "Eaten ← 0", "REPEAT", "    Biscuits ← Biscuits - 1", "    Eaten ← Eaten + 1", "UNTIL Biscuits <= 0", "OUTPUT Eaten"]
P_THREES = ["FOR Count ← 1 TO 4", "    OUTPUT Count * 3", "NEXT Count"]
PY_EAT_W = ["biscuits = int(input())", "eaten = 0", "while biscuits > 0:", "    biscuits = biscuits - 1", "    eaten = eaten + 1", "print(eaten)"]
PY_EAT_R = ["biscuits = int(input())", "eaten = 0", "while True:", "    biscuits = biscuits - 1", "    eaten = eaten + 1", "    if biscuits <= 0:", "        break", "print(eaten)"]
PY_THREES = ["for count in range(1, 5):", "    print(count * 3)"]

LOOPS = ("Pre-condition", "Post-condition", "Count-controlled")
PRIZES = [([50], ["Teddy"]), ([60], ["Teddy"]), ([49], ["Sticker"]), ([20], ["Sticker"]), ([19], ["None"])]
SONGS = [([5, 8, 4], [17]), ([10, 0, 6], [16]), ([1, 1, 1], [3])]
COINS = [([7], [2, 1]), ([6], [2, 0]), ([3], [1, 0]), ([2], [0, 2])]

LESSONS = [
 {"id": "purpose-of-an-algorithm", "title": "Explain the Purpose of an Algorithm", "summary": "Read a flowchart that has no title. Say what it is for, and describe what it does.", "steps": [
    learn("A program with no name",
          "<p>You find an old program at a bike shop. Nobody knows what it does. There is no title and no help.</p>"
          "<p>You can find out! Read it like a detective. Then say in one sentence what it is for. This sentence is the <strong>purpose</strong>.</p><!--term-->"
          "<p>Exam questions ask you to do this. They show an algorithm and ask: \u201cWhat is its purpose?\u201d</p>",
          terms=terms_of("Purpose"), cheat=[{"code": "Purpose", "say": "The whole job in one sentence"}]),
    learn("Purpose or processes?",
          "<p>There are two different questions about an algorithm. Do not mix them up.</p>"
          "<ul><li><strong>State the purpose:</strong> say what the whole algorithm is for.</li><li><strong>Describe the processes:</strong> say what it does, step by step.</li></ul><!--term-->"
          "<p>The picture shows both answers for the bike shop.</p>",
          terms=terms_of("Describe the processes"), image=img("purpose-and-processes", 560), cheat=[{"code": "Processes", "say": "What it does, step by step"}]),
    learn("Four steps for a detective",
          "<ol><li><strong>What goes in?</strong> Look at the inputs. Good names are clues.</li><li><strong>What happens to it?</strong> Look at the processes and the decisions.</li><li><strong>What comes out?</strong> Look at the outputs.</li><li><strong>Try real numbers.</strong> Use one number for each path.</li></ol>"
          "<p>Then write one sentence. Begin with \u201cIt works out\u2026\u201d, \u201cIt shows\u2026\u201d or \u201cIt finds\u2026\u201d.</p>",
          cheat=[{"code": "It works out ...", "say": "A good way to begin a purpose"}]),
    learn("Worked example: the bike shop",
          "<p>This is the program from the shop. Try 3, 5 and 6 hours.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 5 hours and 6 hours cost the same. The price stops growing at 20.</p>",
          watch=run(chart("What is it for?", *BIKE), {"3": [3], "5": [5], "6": [6]}, "bike", pick="Hours")),
    learn("Write the two answers",
          "<p>Now you know enough to answer both questions.</p>"
          + rows(("What is the purpose?", "It works out the cost of hiring a bike. You never pay more than 20 dollars."), ("Describe the processes.", "It inputs the hours. It multiplies them by 4. If the cost is more than 20, it changes the cost to 20. It outputs the cost."), heads=("Question", "Answer")) +
          "<p>Look at this weak answer: \u201cIt inputs Hours, times 4, output.\u201d It only reads the symbols. It does not say what the program is <strong>for</strong>.</p>",
          chart=chart("Bike hire", *BIKE)),
    learn("When the names do not help",
          "<p>Some algorithms use names like A and B. Then real numbers are your best clue. Here are three tests of the flowchart below:</p><!--flow-->"
          + rows(("9", "4", "Yes", "9 - 4", "5"), ("4", "9", "No", "9 - 4", "5"), ("6", "6", "No", "6 - 6", "0"), heads=("A", "B", "A > B?", "Sum", "Output")) +
          "<p>Look at the first two rows. The numbers change places, but the output is the same. It always takes the smaller number from the bigger one.</p>",
          chart=chart("Mystery", *APART)),
    quiz("What is the purpose of this flowchart?", ["It finds the difference between two numbers", "It finds the bigger one of two numbers", "It adds two numbers and shows the total", "It puts two numbers in order"], 2,
         "9 and 4 give 5, and 4 and 9 give 5 too. 5 is how far apart the numbers are.", title="Solve the mystery", chart=chart("Mystery", *APART)),
    quiz("Which sentence is a purpose, not a process?", ["It works out how much a bike costs to hire", "It multiplies Hours by 4", "It checks if Cost is more than 20", "It outputs the value of Cost"], 0,
         "The other three sentences each tell you about one step only."),
    sort("Is it a purpose or a process? Choose one for each sentence.", ("Purpose", "Process"),
         [("It works out the price of a train ticket", "Purpose"), ("It adds 1 to Count", "Process"), ("It checks if Age is under 5", "Process"), ("It finds out if a password is strong", "Purpose"), ("It takes 10 away from Price", "Process")],
         "A purpose is the whole job. A process is one step of the job.", title="Purpose or process?"),
    learn("Worked example: from a purpose to a flowchart",
          "<p>You can also go the other way.</p><p><strong>Purpose:</strong> It works out the pay for a job. You get 8 dollars for each hour. If you work more than 5 hours, you get 10 dollars extra.</p><p>Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("Pay for a job", *JOB), "Every flowchart begins with START.", "What goes in? The number of hours.", "The first process: 8 dollars for each hour.", "There is an \u201cif\u201d in the story, so we need a decision. \u201cMore than 5\u201d is Hours > 5.",
                    "On the Yes path, add the extra 10 dollars.", "The paths join. What comes out? The pay.", "The job is finished.")),
    fill("Tap the words to finish each sentence.", ["The purpose is the whole [[job]].", "The processes are the [[steps]].", "Good variable [[names]] are clues.", "If you are not sure, try real [[numbers]]."], ["colours", "arrows"],
         "Inputs, processes, outputs, real numbers. Then write one sentence."),
    program("Your turn: draw it from its purpose",
            "<p><strong>Purpose:</strong> It works out the cost of zoo tickets for a group. A ticket costs 5 dollars. In a group of <strong>10 or more</strong>, each ticket costs only 4 dollars.</p>"
            "<ol><li>What goes in? What comes out?</li><li>There is an \u201cif\u201d in the story. Which condition do you need?</li><li>Draw the whole program. Both paths go to the same output.</li></ol>"
            "<p>Test it with 9 people. The answer must be 45. Then test it with 10. The answer must be 40.</p>",
            ZOO, "10 people already get the lower price, so use >= and not >.", [([9], [45]), ([10], [40]), ([4], [20]), ([12], [48])], symbols=ASK, extra=["People > 10?", "Cost ← People + 5"], done="You turned a purpose into a working program."),
    remember(1, "You can now say what an algorithm is for, and how it works.")]},

 {"id": "trace-tables-with-decisions", "title": "Trace Tables with Decisions", "summary": "Do a dry run by hand. Write each new value, each output and each user prompt in a trace table.", "steps": [
    learn("You are the computer",
          "<p>A computer runs a program in a moment. You see the answer, but not how it got there.</p>"
          "<p>So do it slowly, by hand. Follow each symbol with your finger. This is a <strong>dry run</strong>.</p><!--term-->"
          "<p>You cannot keep all the values in your head. Write them in a <strong>trace table</strong>.</p><!--term-->",
          terms=terms_of("Dry run", "Trace table"), cheat=[{"code": "Dry run", "say": "Follow the steps by hand"}, {"code": "Trace table", "say": "Shows each new value"}]),
    learn("The parts of a trace table",
          "<p>Make one column for each variable. Add one column for the output.</p>"
          "<p>In the picture, the variables are Coins and Lives.</p>",
          image=img("trace-table-columns", 500), cheat=[{"code": "Columns", "say": "One for each variable, and one for OUTPUT"}]),
    learn("How to fill it in",
          "<ol><li>Put your finger on START. Go to the next symbol.</li><li>Does a variable get a value? Write the value in its column.</li><li>Is there an output? Write it in the OUTPUT column.</li><li>Go from left to right. Is the box full, or further left? Then begin a <strong>new row</strong>.</li><li>Leave a box empty if nothing changes there.</li></ol>"
          "<p>To find the value of a variable, look for the <strong>last</strong> number in its column. That is the newest value.</p>",
          cheat=[{"code": "Empty box", "say": "Nothing changed here"}, {"code": "Newest value", "say": "The last one in the column"}]),
    learn("Worked example: buy a life",
          "<p><strong>Story:</strong> In a game you have 3 lives. If you have 10 coins or more, you buy one more life for 10 coins. Coins is 12.</p><!--flow-->"
          + rows(("INPUT Coins", "Write 12 under Coins"), ("Lives ← 3", "Write 3 under Lives"), ("Coins >= 10?", "12 >= 10 is true: go Yes. Write nothing"), ("Lives ← Lives + 1", "3 + 1 = 4. New row: write 4 under Lives"), ("Coins ← Coins - 10", "12 - 10 = 2. New row: write 2 under Coins"), ("OUTPUT Lives", "Write 4 under OUTPUT"), heads=("Symbol", "What you do")) +
          "<p>A decision changes no variable. So you write nothing. It only tells you which way to go.</p>",
          chart=chart("Buy a life", *LIVES), cheat=[{"code": "At a decision", "say": "Write nothing. Choose the path"}]),
    learn("Watch the trace table",
          "<p>Press <strong>Next</strong>. Say each new value before it shows. Then try 7 coins.</p><!--flow-->"
          "<p><strong>What to notice:</strong> with 7 coins, the program jumps over two boxes. So the table has only one row.</p>",
          watch=run(chart("Buy a life", *LIVES), {"12": [12], "7": [7]}, pick="Coins", trace=["Coins", "Lives", "OUTPUT"])),
    trace("Now Coins is 15. Finish the trace table.", "Buy a life", LIVES, ["Coins", "Lives", "OUTPUT"], [15],
          "15 >= 10 is true. Lives becomes 4. Then 15 - 10 is 5, and the output is 4.", title="Your turn: trace the game"),
    learn("User prompts",
          "<p>Many programs tell you what to type. They show a message such as \u201cWeight?\u201d before the input. This message is a <strong>user prompt</strong>.</p><!--term-->"
          "<p>A prompt is shown on the screen. So it is an output, and it goes in the OUTPUT column.</p>"
          "<p>Copy it <strong>exactly</strong>. Leave out the speech marks, because the screen does not show them.</p>"
          + rows(("", "Weight?"), ("4", ""), heads=("Weight", "OUTPUT")),
          terms=terms_of("User prompt"), cheat=[{"code": 'OUTPUT "Weight?"', "say": "A user prompt: write it in the OUTPUT column"}]),
    learn("Watch two prompts and two decisions",
          "<p><strong>Story:</strong> A delivery costs 5 dollars. Over 10 kg costs 3 dollars more. Then the price is doubled if the place is far away.</p><!--flow-->"
          "<p><strong>What to notice:</strong> each prompt comes before its input. Price changes from 5 to 8, and then from 8 to 16.</p>",
          watch=run(chart("Delivery price", *PARCEL), {"12, yes": [12, "yes"], "4, no": [4, "no"]}, pick="Weight, far", trace=["Weight", "Far", "Price", "OUTPUT"])),
    trace("You type 12, then no. Finish the trace table. Write the outputs exactly as the screen shows them.", "Delivery price", PARCEL, ["Weight", "Far", "Price", "OUTPUT"], [12, "no"],
          "12 > 10 is true, so the price is 5 + 3. The place is not far away, so the price stays 8.", title="Your turn: trace the delivery"),
    quiz("The parcel weighs exactly 10 kg. Which path do you take at Weight > 10?", ["No, because 10 > 10 is false", "Yes, because 10 > 10 is true", "Both paths, one after the other", "None, because the program stops"], 1,
         "10 is not more than 10. So the price does not change there.", title="Which path?"),
    quiz("In a trace table, the column Price shows 5, then 8. The next symbol is Price ← Price * 2. What do you write?", ["16", "10", "8 * 2", "Nothing"], 3,
         "Use the newest value, 8. Work out the sum, and write only the answer."),
    fill("Tap the words to finish each sentence.", ["A dry run is done by [[hand]].", "Write a value only when it [[changes]].", "A user prompt goes in the [[OUTPUT]] column.", "At a decision, you write [[nothing]]."], ["Yes", "computer"],
         "One symbol at a time, from left to right."),
    program("Your turn: draw it, then trace it",
            "<p><strong>Story:</strong> One juice costs 3 dollars. If you buy <strong>4 or more</strong>, you pay 2 dollars less in total.</p>"
            "<ol><li>Draw the program: input the juices, work out the cost, ask the question, show the cost.</li><li>On paper, make a trace table for 4 juices. The columns are Juices, Cost and OUTPUT.</li><li>Tap <strong>Run</strong> and type 4. Is the screen the same as your table?</li></ol>",
            JUICE, "First work out the full cost. Then take 2 away on the Yes path.", [([4], [10]), ([3], [9]), ([5], [13]), ([1], [3])], symbols=ASK, extra=["Juices > 4?", "Cost ← Juices - 2"], done="4 * 3 is 12, and 12 - 2 is 10. Your trace table shows why."),
    remember(2, "You can now do a dry run with inputs, prompts and decisions.")]},

 {"id": "trace-tables-with-loops", "title": "Trace Tables with Loops", "summary": "Trace a loop one round at a time, trace a decision inside a loop, and read a finished table to find the program.", "steps": [
    learn("How many bounces?",
          "<p>You drop a ball. Each bounce is half as high as the one before. When it is lower than 10, the program stops. How many bounces is that?</p><!--flow-->"
          "<p>Try both heights. Then look inside with a trace table.</p>",
          watch=run(chart("A bouncing ball", *BALL), {"80": [80], "40": [40]}, "ball", pick="Height")),
    learn("One row for each time round",
          "<p>A loop does the same steps again and again. In the table, each time round gets its own row.</p>"
          "<ol><li>The first row holds the values <strong>before</strong> the loop.</li><li>Then there is one row for each time round.</li><li>The output comes after the loop, so it is in the last row.</li></ol>",
          image=img("one-row-each-time", 520), cheat=[{"code": "First row", "say": "The values before the loop"}, {"code": "New row", "say": "One for each time round"}]),
    learn("Worked example: two times round",
          "<p>Height is 80. Follow each symbol:</p>"
          + rows(("Before", "INPUT Height", "Write 80"), ("Before", "Bounces ← 0", "Write 0"), ("Round 1", "Height ← Height / 2", "80 / 2 = 40"), ("Round 1", "Bounces ← Bounces + 1", "0 + 1 = 1"), ("Round 1", "Height < 10?", "40 < 10 is false: go back"), ("Round 2", "Height ← Height / 2", "40 / 2 = 20"), ("Round 2", "Bounces ← Bounces + 1", "1 + 1 = 2"), ("Round 2", "Height < 10?", "20 < 10 is false: go back"), heads=("When", "Symbol", "What you do")) +
          "<p>Check the condition at the end of <strong>every</strong> round. Always use the newest value.</p>",
          cheat=[{"code": "Condition", "say": "Check it with the newest value, every round"}]),
    learn("Watch the trace table",
          "<p>Press <strong>Next</strong>. Before each decision, say \u201cgo back\u201d or \u201cgo on\u201d.</p><!--flow-->"
          "<p><strong>What to notice:</strong> when Height is 10, the loop goes round again. 10 < 10 is false.</p>",
          watch=run(chart("A bouncing ball", *BALL), {"80": [80], "40": [40]}, pick="Height", trace=["Height", "Bounces", "OUTPUT"])),
    trace("Height is 48. Finish the trace table.", "A bouncing ball", BALL, ["Height", "Bounces", "OUTPUT"], [48],
          "48, 24, 12, 6. The loop stops at 6, because 6 < 10 is true. That is 3 bounces.", title="Your turn: trace the ball"),
    learn("A decision inside a loop",
          "<p><strong>Story:</strong> A robot cleans 4 rooms. Each room uses 20 power. When the power is under 20, it charges to 100.</p><!--flow-->"
          "<p>This program has two decisions. The first one is <strong>inside</strong> the loop. The second one ends the loop.</p>"
          "<p><strong>What to notice:</strong> after room 2, the power is 20. 20 < 20 is false, so the robot does not charge yet.</p>",
          watch=run(chart("The cleaning robot", *ROBOT), {"60": [60]}, pick="Power", trace=["Power", "Rooms", "OUTPUT"])),
    trace("The robot starts with 50 power. Finish the trace table.", "The cleaning robot", ROBOT, ["Power", "Rooms", "OUTPUT"], [50],
          "After room 2 the power is 10. 10 < 20 is true, so it charges to 100. After room 4 it has 60.", title="Your turn: trace the robot"),
    learn("An input inside a loop",
          "<p>Sometimes the prompt and the input are in the loop. Then the program asks again and again.</p><!--flow-->"
          "<p>The secret number is 4. You type 9, and then 4. Here is the table:</p>"
          + rows(("", "0", "Guess?"), ("9", "1", "Guess?"), ("4", "2", "2"), heads=("Guess", "Tries", "OUTPUT")) +
          "<p>The prompt is there two times, because the loop goes round two times.</p>",
          chart=chart("Guess the number", *GUESS)),
    trace("You type 1, then 6, then 4. Finish the trace table.", "Guess the number", GUESS, ["Guess", "Tries", "OUTPUT"], [1, 6, 4],
          "The program asks three times. After the last guess, Tries is 3, and the program shows 3.", title="Your turn: trace the guesses"),
    quiz("A loop ends when Lives = 0. In the trace table, the newest value of Lives is 1. What do you do?", ["Go round the loop again", "Leave the loop", "Write 0 under Lives", "Go back to START"], 2,
         "1 = 0 is false. So the loop goes round again."),
    learn("Worked example: from a table to a flowchart",
          "<p>You can read a finished table and find the program.</p>"
          + rows(("2", "0", ""), ("5", "1", ""), ("8", "2", ""), ("11", "3", "3"), heads=("Height", "Weeks", "OUTPUT")) +
          "<p>A plant grows until it is 10 or more. Height starts at 2 and goes up by 3. Weeks starts at 0 and goes up by 1.</p><p>Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("A growing plant", *PLANT), "Every flowchart begins with START.", "The first row shows the starting values. Height begins at 2.", "Weeks begins at 0.", "Look down the Height column: 2, 5, 8, 11. It goes up by 3 each time.", "Look down the Weeks column: 0, 1, 2, 3. It goes up by 1.",
                    "Why does it stop at 11? The story says 10 or more. So the condition is Height >= 10.", "The output is 3. That is the last value of Weeks.", "The job is finished.")),
    loop("Your turn: the melting ice cube",
         "<p>An ice cube melts in the sun. It melts until its size is <strong>0 or less</strong>. The user typed 10. Here is the finished trace table:</p>"
         + rows(("10", "0", ""), ("6", "1", ""), ("2", "2", ""), ("-2", "3", "3"), heads=("Size", "Minutes", "OUTPUT")) +
         "<ol><li>How much does Size change each minute?</li><li>Draw the whole program. Size is an input.</li><li>Test it with 10. The answer must be 3.</li></ol>",
         ICE, "Size goes 10, 6, 2, -2. So each round takes 4 away.", [([10], [3]), ([8], [2]), ([1], [1]), ([12], [3])], extra=["Size = 0?", "Size ← Size / 2"], done="You read a trace table and found its program."),
    remember(3, "You can now trace a loop, round by round.")]},

 {"id": "three-kinds-of-loop", "title": "Three Kinds of Loop", "summary": "Compare WHILE, REPEAT and FOR. Find out when a loop does nothing at all, and choose the right loop for a job.", "steps": [
    learn("Is there a biscuit?",
          "<p>You eat all the biscuits in a tin. You can do it in two ways:</p>"
          "<ul><li><strong>Look first.</strong> Is there a biscuit? Yes: eat one. Then look again.</li><li><strong>Eat first.</strong> Take a biscuit and eat it. Then look: is the tin empty?</li></ul>"
          "<p>Both ways work for 3 biscuits. But what if the tin is empty at the start? Then the second way is a problem. You cannot eat a biscuit that is not there!</p>"
          "<p>Loops work in the same way. The place of the question matters.</p>"),
    learn("Check first: the pre-condition loop",
          "<p>\u201cPre\u201d means \u201cbefore\u201d. The question comes <strong>before</strong> the steps. In pseudocode, use WHILE, DO and ENDWHILE.</p><!--term-->" + beside(P_EAT_W, PY_EAT_W) +
          "<ul><li>In the flowchart, Yes goes into the loop.</li><li>The last step has an arrow back to the question.</li><li>No leaves the loop.</li></ul>",
          terms=terms_of("Pre-condition loop"), chart=chart("Look first", *EAT_W), cheat=[{"code": "WHILE ... DO", "say": "Check first. Go round while it is true"}, {"code": "ENDWHILE", "say": "Go back to the question"}]),
    learn("Watch WHILE run",
          "<p>Try 3 biscuits. Then try an empty tin.</p><!--flow-->"
          "<p><strong>What to notice:</strong> with 0 biscuits, the first answer is No. The steps in the loop do not run at all.</p>",
          watch=run(chart("Look first", *EAT_W), {"3": [3], "0": [0]}, "biscuits", pick="Biscuits")),
    learn("Check last: the post-condition loop",
          "<p>\u201cPost\u201d means \u201cafter\u201d. The question comes <strong>after</strong> the steps. In pseudocode, use REPEAT and UNTIL.</p><!--term-->" + beside(P_EAT_R, PY_EAT_R) +
          "<p>The steps come first. So they always run at least once, even when you do not want it.</p>",
          terms=terms_of("Post-condition loop"), chart=chart("Eat first", *EAT_R), cheat=[{"code": "REPEAT ... UNTIL", "say": "Check last. Stop when it is true"}]),
    learn("Watch REPEAT run",
          "<p>Try the same two tins.</p><!--flow-->"
          "<p><strong>What to notice:</strong> with 0 biscuits, the program still says that you ate 1. Biscuits is now -1. That is wrong!</p>",
          watch=run(chart("Eat first", *EAT_R), {"3": [3], "0": [0]}, "biscuits", pick="Biscuits", oops=["0"])),
    learn("The conditions are opposite",
          "<p>Look at the two conditions again:</p>"
          + rows(("WHILE", "Biscuits > 0", "Go round again", "Leave the loop"), ("UNTIL", "Biscuits <= 0", "Leave the loop", "Go round again"), heads=("", "Condition", "If it is true", "If it is false")) +
          "<p>WHILE says when to <strong>go on</strong>. UNTIL says when to <strong>stop</strong>. So when you change one loop into the other, turn the condition round.</p>"
          + rows((">", "<="), ("<", ">="), ("=", "<>"), heads=("This sign", "Turned round")),
          cheat=[{"code": "WHILE", "say": "True: go on"}, {"code": "UNTIL", "say": "True: stop"}]),
    learn("Count: the count-controlled loop",
          "<p>Sometimes you know how many times before you begin. For example, show the first 4 numbers of the 3 times table. In pseudocode, use FOR and NEXT.</p><!--term-->" + beside(P_THREES, PY_THREES) +
          "<p>FOR is one line, but it does three jobs. The flowchart has a symbol for each of them:</p>"
          "<ul><li>Give the counter its first value: Count ← 1.</li><li>Ask if there is more to do: Count <= 4?</li><li>Add 1 each time round. In pseudocode, NEXT does this.</li></ul>",
          terms=terms_of("Count-controlled loop"), chart=chart("The 3 times table", *THREES), cheat=[{"code": "FOR Count ← 1 TO 4", "say": "Go round 4 times"}, {"code": "NEXT Count", "say": "Add 1 and go back"}]),
    learn("Watch FOR run",
          "<p>Watch Count. It controls the loop.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the loop runs for 1, 2, 3 and 4. Then Count is 5, and 5 <= 4 is false.</p>",
          watch=run(chart("The 3 times table", *THREES), trace=["Count", "OUTPUT"])),
    learn("Which loop do I need?",
          "<p>Ask these questions in this order:</p>"
          "<ol><li>Do I know how many times? <strong>Yes:</strong> use FOR.</li><li>Can it be zero times? <strong>Yes:</strong> use WHILE.</li><li>Must the steps run at least once? <strong>Yes:</strong> use REPEAT.</li></ol>",
          image=img("three-kinds-of-loop", 700), cheat=[{"code": "FOR", "say": "I know how many times"}, {"code": "WHILE", "say": "Maybe zero times"}, {"code": "REPEAT", "say": "At least once"}]),
    true_false("The steps of a post-condition loop may run zero times.", False, "The condition is checked after the steps. So the steps have already run once."),
    quiz("Lamps is 6. A loop begins with WHILE Lamps < 6 DO. How many times do its steps run?", ["0 times", "1 time", "6 times", "For ever"], 3, "6 < 6 is false. The loop checks first, so the steps do not run."),
    sort("Which loop fits each job best?", LOOPS,
         [("Print exactly 30 name cards", "Count-controlled"), ("Ask for a password until it is right", "Post-condition"), ("Take plates from a pile that may be empty", "Pre-condition"), ("Ring a bell 5 times", "Count-controlled")],
         "The program must ask for a password at least once. The pile of plates may be empty, so look first.", title="Choose the loop"),
    fill("This REPEAT loop shows 1, 2 and 3. Write it again with WHILE. Tap the missing parts.", ["Count ← 1", "[[WHILE]] Count [[<=]] 3 [[DO]]", "    OUTPUT Count", "    Count ← Count + 1", "[[ENDWHILE]]"], ["UNTIL", ">"],
         "UNTIL Count > 3 says when to stop. WHILE Count <= 3 says when to go on.", pseudo=["Count ← 1", "REPEAT", "    OUTPUT Count", "    Count ← Count + 1", "UNTIL Count > 3"], title="Change the loop"),
    learn("Worked example: draw a pre-condition loop",
          "<p>Draw the biscuit tin, one symbol at a time. Watch where the last arrow goes.</p><p>Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("Look first", *EAT_W), "Every flowchart begins with START.", "How many biscuits are in the tin?", "Nobody has eaten a biscuit yet.", "The question comes first, before the steps.", "Yes goes into the loop. Take one biscuit out.",
                    "Count the biscuit. Then the arrow goes back to the question. It does not go back to a step.", "No leaves the loop. Show how many you ate.", "The job is finished.")),
    loop("Your turn: charge the phone",
         "<p><strong>Story:</strong> A phone charges 20 each hour. How many hours until the battery is <strong>100 or more</strong>? The battery may be full already. Then the answer is 0.</p>"
         "<ol><li>Which loop do you need? Look at the last sentence of the story.</li><li>Draw the program. Put the question <strong>before</strong> the steps.</li><li>Tap the last step in the loop. Join its arrow to the question.</li></ol>"
         "<p>Test it with 40. The answer must be 3. Then test it with 100. The answer must be 0.</p>",
         CHARGE, "The Yes path has two steps: add 20, then add 1 to Hours. Then go back to the question.", [([40], [3]), ([90], [1]), ([100], [0]), ([80], [1])], extra=["Battery <= 100?", "Battery ← Battery + 1"], done="A full battery needs 0 hours. Only a loop that checks first can do that."),
    remember(4, "You now know all three kinds of loop in the exam.")]},

 {"id": "find-and-correct-errors", "title": "Find and Correct Errors", "summary": "Compare the result you expect with the result you get. Use a trace table to find the wrong line, then correct it.", "steps": [
    learn("The taxi that is too cheap",
          "<p>A taxi costs 4 dollars at the start, and then 2 dollars for each km. You go 3 km. What do you pay?</p>"
          "<p>By hand: 4 + 2 + 2 + 2 = 10. This is the <strong>expected result</strong>.</p><!--term-->"
          "<p>But the program shows 6! This is the <strong>actual result</strong>.</p><!--term-->"
          "<p>The two results are different. So there is an <strong>error</strong> in the algorithm.</p><!--term-->",
          terms=terms_of("Expected result", "Actual result", "Error"), cheat=[{"code": "Expected result", "say": "The right answer, by hand"}, {"code": "Actual result", "say": "What the program shows"}, {"code": "Error", "say": "A mistake in the algorithm"}]),
    learn("Four steps to find an error",
          "<ol><li>Work out the <strong>expected</strong> result by hand.</li><li>Run the program. Write the <strong>actual</strong> result.</li><li>Are they different? Do a dry run. Look for the <strong>first</strong> wrong value.</li><li>Look at the symbol that made this value. <strong>Correct</strong> it. Then test again.</li></ol>",
          image=img("find-an-error", 560), cheat=[{"code": "First wrong value", "say": "The error is in the symbol that made it"}]),
    learn("Watch the error",
          "<p>This is the taxi program. Watch the box Fare.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 1 km and 3 km both cost 6 dollars. For 1 km, that is right! One right answer can hide an error.</p>",
          watch=run(chart("The taxi, with an error", *TAXI_BUG), {"3": [3], "1": [1]}, "taxi", pick="Km", oops=["3"])),
    learn("The trace table shows where",
          "<p>Look only at the column Fare. Compare it with the values that you want.</p>"
          "<p>The fare must grow: 4, 6, 8, 10. But in this program it goes back to 4 each time.</p>"
          "<p>Which symbol writes 4? It is <strong>Fare ← 4</strong>. This box is inside the loop, so it runs three times. It must run only once.</p>",
          image=img("taxi-trace-tables", 500)),
    learn("Worked example: correct the taxi",
          "<p>Draw the program again. This time, the first price goes <strong>before</strong> the loop.</p><p>Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("The taxi, corrected", *TAXI), "Every flowchart begins with START.", "How many km?", "Here is the correction. Fare gets its first value before the loop, so this happens only once.", "Count begins at 0.", "The loop begins here. Add 2 dollars for one km.", "Count this km.",
                    "Have we done all the km? No goes back to Fare ← Fare + 2.", "Yes: show the fare.", "The job is finished. Now 3 km gives 10.")),
    learn("How to write a correction",
          "<p>In an exam, do two things. Say <strong>where</strong> the error is. Then write the <strong>correct</strong> line.</p>"
          + rows(("Weak", "The fare is wrong"), ("Weak", "Fix the loop"), ("Good", "Fare ← 4 is inside the loop. Move it before the loop"), ("Good", "Change Price > 100 to Price >= 100"), heads=("", "Answer")) +
          "<p>A weak answer says only that something is wrong. A good answer tells the reader exactly what to change.</p>",
          cheat=[{"code": "A correction", "say": "Say where, and write the right line"}]),
    learn("Where do errors hide?",
          "<p>Check these six places first:</p>"
          + rows(("Starting value", "Total ← 1", "Total ← 0"), ("Sign in a condition", "Price > 100", "Price >= 100"), ("Sum", "Total ← Score", "Total ← Total + Score"), ("Loop stops too soon", "Count = 3?", "Count > 3?"), ("Inside or outside the loop", "Fare ← 4 inside", "Fare ← 4 before the loop"), ("An arrow", "Back to the starting value", "Back to the question"), heads=("Place", "Error", "Correct")) +
          "<p>The right line depends on the story. So always read the story again.</p>"),
    quiz("What is the error in this program? It must show 1, 2, 3, 4, 5.", ["Count gets smaller, so the loop never stops", "Count must begin at 5, not at 1", "The output must come after the loop", "The condition must be Count > 4"], 1,
         "Count goes 1, 0, -1, -2 and so on. It is never more than 5. The correct line is Count ← Count + 1.", title="Find the error", chart=chart("Count to 5", *DOWN_BUG)),
    trace("This program must add 1, 2 and 3. The expected result is 6. Trace it. What is the actual result?", "Add 1, 2 and 3", ADD_BUG, ["Total", "Count", "OUTPUT"], [],
          "The actual result is 3, not 6. When Count is 3, the loop stops. So 3 is never added.", title="Your turn: trace the error"),
    quiz("Which change corrects this program? It must add 1, 2 and 3.", ["Change the condition to Count > 3", "Change the condition to Count = 2", "Begin with Count \u2190 2", "Move OUTPUT Total into the loop"], 0,
         "With Count > 3, the loop also runs when Count is 3. Then the total is 1 + 2 + 3 = 6.", title="Correct the error", chart=chart("Add 1, 2 and 3", *ADD_BUG)),
    quiz("The rule is: 100 dollars or more gets 10 off. The program has Price > 100. Which test finds the error?", ["100", "150", "99", "0"], 2,
         "150, 99 and 0 all give the right answer. Only 100 shows the error, because 100 > 100 is false.", title="Choose a good test"),
    fill("Tap the words to finish each sentence.", ["Work out the [[expected]] result by hand.", "The program shows the [[actual]] result.", "Look for the [[first]] wrong value.", "After a correction, [[test]] again."], ["last", "purpose"],
         "Expected, actual, dry run, correct, test again."),
    program("Your turn: two errors in a shop",
            "<p><strong>Story:</strong> In an online shop, a price of <strong>100 or more</strong> gets 10 dollars off. If the price is then under 50, the customer pays 5 dollars <strong>more</strong> for delivery.</p>"
            "<p>This program has <strong>two</strong> errors. Here are the expected results:</p>"
            + rows(("100", "90"), ("50", "50"), ("40", "45"), heads=("You type", "It must show")) +
            "<ol><li>Run each test. Which answers are wrong?</li><li>Find the two wrong symbols.</li><li>Tap each one, and tap the right words. Then test again.</li></ol>",
            SHOP, "One error is in a condition. The other one is in a sum. Test 100 and 40.", [([100], [90]), ([40], [45]), ([50], [50]), ([120], [110]), ([49], [54])], start="\n".join(SHOP_BUG), symbols=("process",), extra=["Price > 100?", "Price ← Price - 5", "Price <= 50?"], done="Both errors are gone. You tested the numbers at the edge, and that is how you found them."),
    remember(5, "You can now find an error, say where it is, and correct it.")]},

 {"id": "bug-hunt", "title": "Quiz and Project: Bug Hunt", "summary": "Answer 8 questions. Then trace and repair three broken machines in an arcade.", "steps": [
    learn("Section 2 review",
          "<p>You can now read, trace and fix an algorithm. Time to show it!</p>"
          "<ul><li>First, answer 8 questions.</li><li>Then do the project: hunt the errors in three machines.</li></ul>"
          "<p>If you get stuck, go back to the lesson and come again.</p>"),
    quiz("What is the purpose of this flowchart?", ["It shows how many minutes over 60 you are", "It takes 60 away from every number", "It changes minutes into hours", "It asks if you want 60 minutes"], 1, "75 minutes gives 15. 60 minutes gives \u201cOn time\u201d.", title="Question 1 of 8", chart=chart("Mystery", *LATE)),
    quiz("What is a dry run?", ["Following an algorithm by hand", "Running a program on a computer", "Drawing a flowchart again", "Writing code with no errors"], 3, "You are the computer. You write each new value in a trace table.", title="Question 2 of 8"),
    quiz("You type 10. What is shown?", ["12", "16", "20", "10"], 0, "10 > 10 is false, so Bonus stays 2. Then 10 + 2 is 12.", title="Question 3 of 8", chart=chart("Points and bonus", *BONUS)),
    quiz("A trace table has two columns: Age and OUTPUT. The program shows \u201cHow old are you?\u201d Where do you write this?", ["In the OUTPUT column", "In the Age column", "Under the table", "Nowhere"], 2, "It is a user prompt. The screen shows it, so it is an output.", title="Question 4 of 8"),
    quiz("What does this flowchart show?", ["6", "3", "5", "0"], 1, "Y is 3, then 3 + 2 = 5, then 5 + 1 = 6. Then X is 0 and the loop stops.", title="Question 5 of 8", chart=chart("X and Y", *XY)),
    quiz("A program must play a song exactly 5 times. Which loop fits best?", ["Count-controlled loop", "Pre-condition loop", "Post-condition loop", "Infinite loop"], 3, "You know how many times before you begin.", title="Question 6 of 8"),
    fill("Look before you eat! Tap the missing words.", ["[[WHILE]] Biscuits > 0 [[DO]]", "    Biscuits ← Biscuits - 1", "[[ENDWHILE]]"], ["REPEAT", "UNTIL"], "The condition is checked first, so this is a pre-condition loop.", title="Question 7 of 8: fill in the blanks"),
    fill("The program must show 1, 2, 3, 4, 5. Tap the missing parts.", ["Count ← [[1]]", "REPEAT", "    OUTPUT Count", "    Count ← Count [[+]] 1", "UNTIL Count > [[5]]"], ["0", "-", "6"], "Begin at 1, go up by 1, and stop when Count is more than 5.", title="Question 8 of 8: fill in the blanks"),
    learn("Project: trouble in the arcade",
          "<p>Glitch the gremlin was in the arcade last night. This morning, three machines give wrong results. The children are not happy!</p>"
          + rows(("1. Prize", "20 tickets or more win a Sticker. 50 or more win a Teddy. Under 20, the prize is None.", "1"), ("2. Dance", "It adds the scores of 3 songs.", "2"), ("3. Claw", "One go costs 3 coins. It shows how many goes you get, then the coins that are left.", "2"), heads=("Machine", "What it must do", "Errors")) +
          "<p>Do the same three things for each machine:</p>"
          "<ol><li>Work out the expected result by hand.</li><li>Trace the broken machine.</li><li>Repair it, and test it again.</li></ol>", project=True),
    trace("You type 50 tickets. The expected result is Teddy. Trace the broken machine.", "Prize machine (broken)", PRIZE_BUG, ["Tickets", "Prize", "OUTPUT"], [50],
          "The actual result is Sticker. 50 > 50 is false, so the program jumps over the Teddy.", title="Machine 1: trace the prize machine", project=True),
    program("Machine 1: repair it",
            "<p>The prize machine has <strong>one</strong> error. 20 tickets or more win a Sticker, and <strong>50 or more</strong> win a Teddy. Under 20, the prize is None.</p>"
            "<p>Find the wrong symbol and correct it. Test it with 50, 49, 20 and 19.</p>",
            PRIZE, "What does the machine do with exactly 50 tickets?", PRIZES, start="\n".join(PRIZE_BUG), symbols=("process",), extra=["Tickets > 50?", "Tickets > 20?"], scene="prize", done="50 tickets win a Teddy again.", project=True),
    trace("The scores are 5, 8 and 4. The expected result is 17. Trace the broken machine. It stops too soon, so you type only 5 and 8.", "Dance machine (broken)", DANCE_BUG, ["Total", "Count", "Score", "OUTPUT"], [5, 8],
          "Total is 5 and then 8. It must be 5 and then 13. And the machine never asks for the third score.", title="Machine 2: trace the dance machine", project=True),
    loop("Machine 2: repair it",
         "<p>The dance machine has <strong>two</strong> errors. It must ask for 3 scores and show the total.</p>"
         "<ol><li>Look at Total in your trace table. Does it keep the old score?</li><li>Look at Count. How many times does the loop go round?</li><li>Correct both symbols. Test it with 5, 8 and 4.</li></ol>",
         DANCE, "The new total is the old total plus the score. And the loop must also run when Count is 3.", SONGS, start="\n".join(DANCE_BUG), symbols=("process",), extra=["Total ← Score", "Count = 3?", "Count > 2?"], scene="dance", done="Three songs, one total. Everybody dance!", project=True),
    trace2("You type 7 coins. The expected result is 2 goes, then 1 coin left. Trace the broken machine.", "Claw machine (broken)", CLAW_BUG, ["Coins", "Goes", "OUTPUT"], [7],
           "Goes becomes 1, and then it goes back to 0. The arrow goes to the wrong symbol!", title="Machine 3: trace the claw machine", project=True),
    loop("Machine 3: repair it",
         "<p>The claw machine has <strong>two</strong> errors: one wrong sign and one wrong arrow. One go costs 3 coins. It shows the goes, then the coins that are left.</p>"
         "<ol><li>What must happen with exactly 3 coins? Correct the condition.</li><li>Tap <strong>Goes ← Goes + 1</strong>. Its arrow goes back too far. Join it to the question.</li><li>Test it with 7, 6, 3 and 2.</li></ol>",
         CLAW, "Goes ← 0 must happen only once. So the arrow must go to the question, not to Goes ← 0.", COINS, start=CLAW_BUG, symbols=("process",), extra=["Coins > 3?", "Coins > 0?"], scene="claw", done="All three machines work again. Glitch has to find a new hobby!", project=True),
    loop("Bonus, if you like: check last",
         "<p>This is an experiment. You can skip it. Draw the claw machine again, but with a <strong>REPEAT</strong> loop: take the coins first, and ask the question last.</p>"
         "<p>Stop when there are fewer than 3 coins. Then test it with 7, and with 2. What is strange?</p>",
         CLAW_R, "The two steps come before the question. No goes back to the first step.", [([7], [2, 1]), ([6], [2, 0]), ([2], [1, -1])], extra=["Coins <= 3?"], done="With 2 coins you get 1 go and -1 coins! The loop takes the coins before it checks. So a claw machine needs a pre-condition loop.", project=True, optional=True),
    remember(6, "You read, traced and fixed three broken algorithms.")]},
]

if __name__ == "__main__":
    same(PY_EAT_W, EAT_W, [3], [0])
    same(PY_EAT_R, EAT_R, [3], [0])
    same(PY_THREES, THREES)
    for a, b in ((P_EAT_W, EAT_W), (P_EAT_R, EAT_R), (P_THREES, THREES)):      # the pseudocode and the flowchart are the same program
        x, y = (laid_out("\n".join(c)) for c in (a, b))
        assert [s["text"].rstrip("?") for s in x["shapes"]] == [s["text"].rstrip("?") for s in y["shapes"]] and len(x["lines"]) == len(y["lines"]), a
    for les in LESSONS:      # the text of a lesson and of a draw task is HTML: no bare sign may be left
        for st in les["steps"]:
            text = re.sub(r"<!--.*?-->", "", st.get("html", ""))
            assert not re.search(r"[ \u00a0][<>]=?[ \u00a0]|<>|<=|(?<![a-z-])>=", text), text
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), st["title"]
    save(2, LESSONS, FC2)
