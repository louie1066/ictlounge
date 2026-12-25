"""Builds content/flowchart-course-2/notes-2.json (Flowcharts Advanced, Section 2 notes: the same theory in full, for revision and printing).
Key word cards, alt text, Remember points and flowcharts come from make_flowchart2_section2.py. Run: python3 scripts/make_flowchart2_notes2.py"""
from make_flowchart2_notes1 import dtask, stask
from make_flowchart2_section2 import (ALT, APART, ASK, BALL, BIKE, CLAW, CLAW_BUG, EAT_R, EAT_W, FC2, LIVES, P_EAT_R, P_EAT_W, P_THREES, PARCEL, PLANT, PY_THREES, REM22, ROBOT, T22, TAXI_BUG, THREES,   # noqa: F401
                                      LOOPS, chart, choose, moved, out, rows, run, signs, trace, trace2, until)
from make_flowchart2_section1 import pc_pseudo, python
from make_flowchart_notes1 import save_notes
from make_flowchart_notes3 import bad, points


def terms(*names):
    return [{"term": T22[n]["word"], "say": T22[n]["say"], "eg": T22[n]["eg"]} for n in names]


def im(name, height=480):
    return {"src": f"flowchart-course-2/{name}.svg", "alt": ALT[name], "height": height}


def ntrace(*args, **more):      # a trace table to fill in on the notes page
    return {k: v for k, v in trace(*args, **more).items() if k != "type"}


GIFT = ["INPUT Price", "INPUT Friends", "Share ← Price / Friends", "OUTPUT Share"]
SPEED = ["INPUT Limit", "INPUT Speed", *choose("Speed > Limit?", ["OUTPUT Speed - Limit"], out("Safe"))]
POOL = ["INPUT Age", *choose("Age < 5?", ["Price ← 0"], ["Price ← 6"]), "OUTPUT Price"]
PHONE = ["INPUT Minutes", "Cost ← 10", *choose("Minutes > 100?", ["Cost ← Cost + 5"]), "OUTPUT Cost"]
QUIZ = [*out("Points?"), "INPUT Points", "Stars ← 1", *choose("Points >= 50?", ["Stars ← Stars + 1"]), *choose("Points >= 80?", ["Stars ← Stars + 1"]), "OUTPUT Stars"]
GYM = ["INPUT Visits", "Cost ← Visits * 5", *choose("Visits >= 10?", ["Cost ← Cost - 8"]), "OUTPUT Cost"]
WATER = ["INPUT Plants", "Litres ← Plants * 2", *choose("Litres < 10?", ["Litres ← 10"]), "OUTPUT Litres"]
TEA = ["INPUT Heat", "Minutes ← 0", *until("Heat <= 60?", "Heat ← Heat - 10", "Minutes ← Minutes + 1"), "OUTPUT Minutes"]
RABBITS = ["Rabbits ← 2", "Months ← 0", *until("Rabbits > 20?", "Rabbits ← Rabbits * 2", "Months ← Months + 1"), "OUTPUT Months"]
SNAIL = ["INPUT Wall", "Height ← 0", "Days ← 0", *until("Height >= Wall?", "Height ← Height + 4", "Days ← Days + 1"), "OUTPUT Days"]
PAPER = ["Folds ← 0", "Layers ← 1", *until("Folds = 4?", "Layers ← Layers * 2", "Folds ← Folds + 1"), "OUTPUT Layers"]
FIVES = ["FOR Count ← 1 TO 3", "OUTPUT Count * 5", "NEXT Count"]
BUS = ["INPUT Money", "Rides ← 0", "WHILE Money >= 2? DO", "Money ← Money - 2", "Rides ← Rides + 1", "ENDWHILE", "OUTPUT Rides"]
SWEETS = ["INPUT Sweets", "Bags ← 0", "WHILE Sweets >= 5? DO", "Sweets ← Sweets - 5", "Bags ← Bags + 1", "ENDWHILE", "OUTPUT Bags", "OUTPUT Sweets"]
FILM = ["INPUT Age", *choose("Age >= 15?", out("Come in"), out("Too young"))]
BIN = ["Total ← 0", "Count ← 1", *until("Count > 4?", "INPUT Bags", "Total ← Total + Bags", "Count ← Count + 1"), "OUTPUT Total"]
BIN_BUG = [x.replace("Total ← 0", "Total ← 1").replace("Count > 4", "Count = 4") for x in BIN]
SAVE = ["INPUT Target", "Saved ← 0", "Weeks ← 0", "WHILE Saved < Target? DO", "Saved ← Saved + 6", "Weeks ← Weeks + 1", "ENDWHILE", "OUTPUT Weeks"]
SAVE_BUG = moved([x.replace(" < ", " <= ") for x in SAVE], "Weeks ← Weeks + 1", "Weeks ← 0")
LIFT = ["INPUT Weight", *choose("Weight > 300?", out("Too heavy"), out("Going up"))]
LOOP = {"symbols": ASK, "checks": ["decision", "loop"]}
IF = {"symbols": ASK, "checks": ["decision"]}

CONCEPTS = [
 {"id": "stating-the-purpose", "lesson": "purpose-of-an-algorithm", "title": "Purpose and processes",
  "intro": signs("<p>The <strong>purpose</strong> says what an algorithm is for, in one sentence. The <strong>processes</strong> are the steps: what the algorithm does, one after the other.</p>"
           + rows(("State the purpose", "It works out the cost of hiring a bike"), ("Describe the processes", "It inputs the hours. It multiplies them by 4. If the cost is more than 20, it changes it to 20. It outputs the cost"), heads=("The question says", "A good answer")) +
           "<p>If the variable names do not help, try real numbers. This algorithm has two inputs, A and B. It finds the difference between two numbers:</p>"
           + rows(("9", "4", "5"), ("4", "9", "5"), ("6", "6", "0"), heads=("A", "B", "Output"))),
  "terms": terms("Purpose", "Describe the processes"),
  "steps": points("What goes in? Look at the inputs.", "What happens to it? Look at the processes and the decisions.", "What comes out? Look at the outputs.", "Try real numbers. Use one for each path.", "Write one sentence. Begin with \u201cIt works out\u2026\u201d, \u201cIt shows\u2026\u201d or \u201cIt finds\u2026\u201d."),
  "images": [im("purpose-and-processes", 560)],
  "example": {"title": "the bike shop", "intro": "<p>Press Play. Try 3, 5 and 6 hours.</p>", "watch": run(chart("What is it for?", *BIKE), {"3": [3], "5": [5], "6": [6]}, "bike", pick="Hours"),
              "explain": points("The input is a number of hours.", "The process Hours * 4 makes a cost.", "The decision stops the cost at 20.", "Purpose: it works out the cost of hiring a bike, and the most you pay is 20.")},
  "mistakes": [bad("It inputs Hours, times 4, output", "This only reads the symbols.", "It works out the cost of hiring a bike"),
               bad("It does a sum", "This is true for many algorithms. Say which sum, and what it is for.", "It works out the pay for a job"),
               bad("Only one test number", "You see only one path.", "Try one number for each path")],
  "remember": REM22[1],
  "practice": [
    stask("Easy", "Purpose or process?", "Put each sentence in its group.", ("Purpose", "Process"), [("It works out how much paint a wall needs", "Purpose"), ("It multiplies Width by Height", "Process"), ("It checks if Litres is more than 5", "Process"), ("It finds the oldest person in a team", "Purpose")], "A purpose is the whole job. A process is one step."),
    dtask("Medium", "Share a gift", "<strong>Purpose:</strong> It works out how much each friend pays for a gift. Draw the whole program. Type the price, then the number of friends.", GIFT, [([30, 5], [6]), ([20, 4], [5]), ([8, 1], [8])], "Two inputs, one process and one output.", "Share the price between the friends, so divide.", symbols=("terminator", "input", "output", "process"), extra=["Share ← Friends / Price", "Share ← Price * Friends"]),
    dtask("Challenge", "Too fast", "<strong>Purpose:</strong> It shows how much too fast a car goes. Draw the whole program. Type the speed limit, then the speed of the car. If the car is not too fast, it shows: Safe.", SPEED, [([50, 62], [12]), ([50, 50], ["Safe"]), ([90, 70], ["Safe"]), ([30, 31], [1])], "At exactly the limit, a car is not too fast. So use > and not >=.", symbols=("terminator", "input", "output", "decision"), checks=["decision"], extra=["Speed >= Limit?", "OUTPUT Limit - Speed"])]},

 {"id": "tracing-decisions", "lesson": "trace-tables-with-decisions", "title": "Dry runs, prompts and decisions",
  "intro": signs("<p>In a <strong>dry run</strong>, you follow an algorithm by hand. You write each new value in a <strong>trace table</strong>. It has one column for each variable and one column for OUTPUT.</p>"
           "<p>A <strong>user prompt</strong> is a message such as \u201cWeight?\u201d. The screen shows it, so it goes in the OUTPUT column. Copy it exactly, without speech marks.</p>"
           "<p>At a decision, you write nothing. You only choose the path.</p>"
           + rows(("INPUT Coins", "Write the value that the user types"), ("Lives ← Lives + 1", "Work it out. Write only the answer"), ("Coins >= 10?", "Write nothing. Choose Yes or No"), ("OUTPUT Lives", "Write it in the OUTPUT column"), heads=("Symbol", "What you do"))),
  "terms": terms("Dry run", "Trace table", "User prompt"),
  "steps": points("Make a column for each variable, and one for OUTPUT.", "Put your finger on START. Do one symbol at a time.", "Write a value only when it changes. Leave the other boxes empty.", "Go from left to right. When the box is full or further left, begin a new row.", "At a decision, use the newest value in the column."),
  "images": [im("trace-table-columns", 500)],
  "example": {"title": "buy a life", "intro": "<p>With 10 coins or more, you buy one more life. Press Next and watch the table. Then try 7.</p>", "watch": run(chart("Buy a life", *LIVES), {"12": [12], "7": [7]}, pick="Coins", trace=["Coins", "Lives", "OUTPUT"]),
              "explain": points("12 >= 10 is true, so the program goes to Yes.", "Lives changes from 3 to 4, and Coins from 12 to 2.", "7 >= 10 is false. The program jumps over both boxes.")},
  "trace": [
    ntrace("You type 11, then yes. Finish the trace table.", "Delivery price", PARCEL, ["Weight", "Far", "Price", "OUTPUT"], [11, "yes"], "11 > 10 is true, so 5 + 3 is 8. It is far away, so 8 * 2 is 16."),
    ntrace("You type 65. Finish the trace table.", "Stars for points", QUIZ, ["Points", "Stars", "OUTPUT"], [65], "65 >= 50 is true, so Stars is 2. 65 >= 80 is false, so Stars stays 2.")],
  "mistakes": [bad("Write the condition in the table", "A decision changes no variable.", "Write nothing at a decision"),
               bad("Leave out the user prompt", "The screen shows it, so it is an output.", "Write it in the OUTPUT column"),
               bad("Copy the old value in every row", "Then nobody can see what changed.", "Leave the box empty")],
  "remember": REM22[2],
  "practice": [
    dtask("Easy", "The swimming pool", "Children <strong>under 5</strong> swim for free. All other people pay 6 dollars. Draw the program. It shows the price. Then trace it on paper with 4 and with 5.", POOL, [([4], [0]), ([5], [6]), ([30], [6])], "5 is not under 5. So a child who is 5 pays 6 dollars.", extra=["Age <= 5?"], **IF),
    dtask("Medium", "Phone bill", "A phone costs 10 dollars a month. If you talk for <strong>more than 100</strong> minutes, you pay 5 dollars more. Draw the program. It shows the cost.", PHONE, [([100], [10]), ([101], [15]), ([30], [10])], "Begin with Cost ← 10. Add 5 only on the Yes path.", "100 is not more than 100.", extra=["Minutes >= 100?", "Cost ← 5"], **IF),
    dtask("Challenge", "At least 10 litres", "A plant needs 2 litres of water. The can always gives <strong>at least 10</strong> litres. Draw the program. Type the number of plants. It shows how many litres the can gives.", WATER, [([3], [10]), ([5], [10]), ([8], [16])], "First work out Plants * 2. If it is under 10, change it to 10.", "3 plants: the table shows 6, and then 10.", extra=["Plants < 10?", "Litres ← Litres + 10"], **IF)]},

 {"id": "tracing-loops", "lesson": "trace-tables-with-loops", "title": "Tracing loops",
  "intro": signs("<p>In a loop, each time round gets its own row. The first row holds the values before the loop. The output after the loop is in the last row.</p>"
           "<p>Check the condition every time round. Use the newest values. This is the table for a ball that begins at 80. The loop stops when Height < 10:</p>"
           + rows(("80", "0", ""), ("40", "1", ""), ("20", "2", ""), ("10", "3", ""), ("5", "4", "4"), heads=("Height", "Bounces", "OUTPUT")) +
           "<p>A prompt inside the loop is shown again each time round. So write it again each time.</p>"),
  "steps": points("Write the starting values in the first row.", "Go once round the loop. Write each new value.", "Check the condition with the newest values. Go back or go on.", "Begin a new row for the next time round.", "To find a program from its table, ask how each column changes and why it stops."),
  "images": [im("one-row-each-time", 520)],
  "example": {"title": "a decision inside a loop", "intro": "<p>A robot cleans 4 rooms. Each room uses 20 power. Under 20, it charges to 100.</p>", "watch": run(chart("The cleaning robot", *ROBOT), {"60": [60]}, pick="Power", trace=["Power", "Rooms", "OUTPUT"]),
              "explain": points("The first decision is inside the loop. It can change Power.", "The second decision ends the loop after 4 rooms.", "20 < 20 is false, so the robot does not charge after room 2.", "After room 3 the power is 0, so it charges.")},
  "trace": [
    ntrace("The tea is 95 degrees hot. Finish the trace table.", "Cool the tea", TEA, ["Heat", "Minutes", "OUTPUT"], [95], "95, 85, 75, 65, 55. 65 <= 60 is false, so the loop goes round once more."),
    ntrace("You fold a sheet of paper 4 times. Finish the trace table.", "Fold the paper", PAPER, ["Folds", "Layers", "OUTPUT"], [], "The layers double each time: 1, 2, 4, 8, 16.", given=2)],
  "mistakes": [bad("Stop one round too soon", "80, 40, 20, 10 looks finished. But 10 < 10 is false.", "Check the condition every time"),
               bad("Use an old value", "The newest value is the last one in the column.", "Look at the bottom of the column"),
               bad("Write the output in every row", "The output is after the loop, so it is shown once.", "Write it in the last row")],
  "remember": REM22[3],
  "practice": [
    dtask("Easy", "The snail", "A snail climbs 4 metres each day. This program must show how many days it needs for a wall. One box is wrong. Find it with a trace table, and put it right.", SNAIL, [([8], [2]), ([9], [3]), ([4], [1])], "In the table, Days must go 0, 1, 2. So the box must add 1.", start="\n".join(SNAIL).replace("Days + 1", "Days + 4"), symbols=("process",), extra=["Days ← Days + 4", "Days ← Height + 1"]),
    dtask("Medium", "Rabbits", "This is a finished trace table. Draw its program. The loop stops when there are <strong>more than 20</strong> rabbits.</p>" + rows(("2", "0", ""), ("4", "1", ""), ("8", "2", ""), ("16", "3", ""), ("32", "4", "4"), heads=("Rabbits", "Months", "OUTPUT")) + "<p>There is no input.", RABBITS, [([], [4])], "Rabbits doubles each time, so multiply by 2.", extra=["Rabbits ← Rabbits + 2", "Rabbits < 20?"], **LOOP),
    dtask("Challenge", "Hot tea", "Tea gets 10 degrees cooler each minute. You can drink it at <strong>60 degrees or less</strong>. Draw the whole program. Type the heat of the tea. It shows the minutes that you wait. The tea is always hotter than 60 at the start.", TEA, [([90], [3]), ([95], [4]), ([61], [1])], "95, 85, 75, 65, 55: that is 4 minutes.", extra=["Heat < 60?", "Heat ← Heat - 60"], **LOOP)]},

 {"id": "loops-of-three-kinds", "lesson": "three-kinds-of-loop", "title": "Three kinds of loop",
  "intro": signs(rows(("Pre-condition", "WHILE ... DO ... ENDWHILE", "Before the steps", "0 or more"), ("Post-condition", "REPEAT ... UNTIL", "After the steps", "1 or more"), ("Count-controlled", "FOR ... TO ... NEXT", "A counter does it", "A set number"), heads=("Loop", "Pseudocode", "The question comes", "Times round")) +
           "<p><strong>WHILE</strong> goes on when the condition is true. <strong>UNTIL</strong> stops when the condition is true. So the two conditions are opposite.</p>") + pc_pseudo(P_EAT_W, "Pre-condition") + pc_pseudo(P_EAT_R, "Post-condition") + pc_pseudo(P_THREES, "Count-controlled") + python(PY_THREES),
  "terms": terms("Pre-condition loop", "Post-condition loop", "Count-controlled loop"),
  "steps": points("Do you know how many times? Use FOR.", "Can it be zero times? Use WHILE.", "Must the steps run at least once? Use REPEAT.", "To draw WHILE, put the question first. Yes goes into the loop. The last step goes back to the question.", "To draw REPEAT, put the steps first. No goes back to the first step.", "To draw FOR, set the counter, ask the question, do the steps, add 1 and go back."),
  "images": [im("three-kinds-of-loop", 700)],
  "example": {"title": "an empty biscuit tin", "intro": "<p>This loop checks first. Try 3 biscuits, and then 0.</p>", "watch": run(chart("Look first", *EAT_W), {"3": [3], "0": [0]}, "biscuits", pick="Biscuits"),
              "explain": points("With 0 biscuits, the first answer is No.", "The steps do not run at all, so Eaten stays 0.", "A REPEAT loop would eat a biscuit before it looks. Then Biscuits is -1.")},
  "trace": [
    ntrace("Finish the trace table. The counter goes up by 1 each time.", "The 5 times table", FIVES, ["Count", "OUTPUT"], [], "The loop runs for 1, 2 and 3. When Count is 4, it stops."),
    ntrace("You have 5 dollars. Finish the trace table.", "Bus rides", BUS, ["Money", "Rides", "OUTPUT"], [5], "After 2 rides you have 1 dollar. 1 >= 2 is false, so the loop stops.")],
  "mistakes": [bad("The same condition for WHILE and UNTIL", "WHILE says go on. UNTIL says stop.", "Turn the sign round: > becomes <="),
               bad("REPEAT for a tin that may be empty", "The steps run once before the question.", "Use WHILE"),
               bad("The last step goes back to a step, not to the question", "Then a WHILE loop never checks again.", "Go back to the question")],
  "remember": REM22[4],
  "practice": [
    stask("Easy", "Choose the loop", "Which loop fits each job best?", LOOPS, [("Show the numbers 1 to 100", "Count-controlled"), ("Roll a dice until you get a 6", "Post-condition"), ("Read the messages on a phone that may have none", "Pre-condition"), ("Sing Happy Birthday 2 times", "Count-controlled")], "You must roll the dice at least once. There may be no messages, so check first."),
    dtask("Medium", "Bus rides", "One bus ride costs 2 dollars. How many rides can you pay for? You may have no money at all. Draw the whole program. Type the money. It shows the number of rides.", BUS, [([6], [3]), ([5], [2]), ([1], [0]), ([0], [0])], "With 0 or 1 dollar the answer is 0. So check first.", "The last step in the loop goes back to the question.", extra=["Money > 2?", "Money ← Money / 2"], **LOOP),
    dtask("Challenge", "Bags of sweets", "You put 5 sweets in each bag. Draw the whole program. Type the number of sweets. It shows how many full bags you get, and then how many sweets are left.", SWEETS, [([12], [2, 2]), ([10], [2, 0]), ([4], [0, 4]), ([5], [1, 0])], "Go on while there are 5 sweets or more.", "Show the bags first. Then show the sweets that are left.", extra=["Sweets > 5?", "Bags ← Bags + 5"], **LOOP)]},

 {"id": "correcting-errors", "lesson": "find-and-correct-errors", "title": "Errors and corrections",
  "intro": signs("<p>An <strong>error</strong> is a mistake in an algorithm. To find it, compare the <strong>expected result</strong> with the <strong>actual result</strong>.</p>"
           + rows(("Starting value", "Total ← 1", "Total ← 0"), ("Sign in a condition", "Price > 100", "Price >= 100"), ("Sum", "Total ← Score", "Total ← Total + Score"), ("Loop stops too soon", "Count = 3?", "Count > 3?"), ("Inside or outside the loop", "Fare ← 4 inside", "Fare ← 4 before the loop"), ("An arrow", "Back to the starting value", "Back to the question"), heads=("Place", "Error", "Correct")) +
           "<p>In an exam, say where the error is <strong>and</strong> write the correct line.</p>"),
  "terms": terms("Error", "Expected result", "Actual result"),
  "steps": points("Work out the expected result by hand.", "Run the program and write the actual result.", "Are they different? Do a dry run. Find the first wrong value.", "Correct the symbol that made this value.", "Test again. Test the numbers at the edge too."),
  "images": [im("find-an-error", 560), im("taxi-trace-tables", 500)],
  "example": {"title": "the taxi that is too cheap", "intro": "<p>A taxi costs 4 dollars, and then 2 dollars for each km. This program has an error.</p>", "watch": run(chart("The taxi, with an error", *TAXI_BUG), {"3": [3], "1": [1]}, "taxi", pick="Km", oops=["3"]),
              "explain": points("Expected result for 3 km: 4 + 2 + 2 + 2 = 10.", "Actual result: 6.", "The box Fare goes back to 4 each time round.", "Correction: move Fare ← 4. It must be before the loop.", "For 1 km the answer is right. So one test is not enough.")},
  "mistakes": [bad("The answer is wrong", "This does not say where the error is.", "Total ← 1 must be Total ← 0"),
               bad("Test only easy numbers", "Many errors hide at the edge.", "Test the number in the condition, too"),
               bad("Stop after the first error", "There can be more than one.", "Test again after each correction")],
  "remember": REM22[5],
  "practice": [
    dtask("Easy", "The film", "You must be <strong>15 or older</strong> to see a film. The program has one error. Test 14, 15 and 16. Then correct it.", FILM, [([14], ["Too young"]), ([15], ["Come in"]), ([16], ["Come in"])], "Only 15 shows the error. 15 > 15 is false.", start="\n".join(FILM).replace(">=", ">"), symbols=("process",), checks=["decision"], extra=["Age > 15?", "Age <= 15?"]),
    dtask("Medium", "Bags of rubbish", "4 classes clean the beach. The program must ask for the bags of each class and show the total. It has <strong>two</strong> errors. For 2, 3, 1 and 4 bags, it must show 10.", BIN, [([2, 3, 1, 4], [10]), ([0, 0, 0, 5], [5]), ([1, 1, 1, 1], [4])], "Total must begin at 0.", "The loop must also run when Count is 4.", start="\n".join(BIN_BUG), symbols=("process",), checks=["decision", "loop"], extra=["Total ← 1", "Count = 4?"]),
    dtask("Challenge", "Save for a game", "You save 6 dollars each week. The program must show how many weeks you need. It has <strong>two</strong> errors: one wrong sign and one wrong arrow. For a game of 12 dollars, it must show 2.", SAVE, [([12], [2]), ([13], [3]), ([6], [1])], "With 12 dollars saved you have enough, so the loop must stop. Use < and not <=.", "The last step must go back to the question. Weeks ← 0 must run only once.", start=SAVE_BUG, symbols=("process",), checks=["decision", "loop"], extra=["Saved <= Target?"])]},

 {"id": "read-trace-and-fix", "lesson": "bug-hunt", "title": "Read, trace and fix",
  "intro": signs("<p>Use all your skills for one algorithm: say what it is for, trace it, find the errors and correct them.</p>"
           "<p><strong>Problem:</strong> In a claw machine, one go costs 3 coins. The machine shows how many goes you get, and then the coins that are left. For 7 coins it must show 2 and 1.</p>"
           + rows(("Coins > 3", "Coins >= 3", "3 coins are enough for one go"), ("Arrow to Goes ← 0", "Arrow to the question", "Goes ← 0 must run only once"), heads=("Error", "Correct", "Why"))),
  "steps": points("Read the story. What is the purpose?", "Work out the expected result.", "Trace the algorithm.", "Find the first wrong value. Which symbol made it?", "Correct it. Test the numbers at the edge: 2, 3 and 6 coins."),
  "example": {"title": "the claw machine, corrected", "intro": "<p>Try 7, 3 and 2 coins.</p>", "watch": run(chart("The claw machine", *CLAW), {"7": [7], "3": [3], "2": [2]}, "claw", pick="Coins"),
              "explain": points("7 coins: 2 goes, and 1 coin is left.", "3 coins: 1 go, and 0 coins are left.", "2 coins: the first answer is No, so there are 0 goes.")},
  "trace": [{k: v for k, v in trace2("This is the broken machine. You type 6. It must show 2, then 0. Trace it to see what it really does.", "Claw machine (broken)", CLAW_BUG, ["Coins", "Goes", "OUTPUT"], [6], "3 > 3 is false, so the loop stops too soon. And Goes goes back to 0.").items() if k != "type"}],
  "mistakes": [bad("Change boxes until it works", "You may hide the error, and make a new one.", "Trace first. Then change one thing"),
               bad("2 coins work, so the machine is fine", "The broken machine is right for 2 coins too.", "Test many numbers"),
               bad("Forget to test again", "A correction can be wrong, too.", "Run all your tests again")],
  "remember": REM22[6],
  "practice": [
    dtask("Easy", "The lift", "<strong>Purpose:</strong> It says if a lift is too heavy to move. <strong>More than 300</strong> kg is too heavy. The program has one error. Correct it.", LIFT, [([300], ["Going up"]), ([301], ["Too heavy"]), ([80], ["Going up"])], "The sign was the wrong way round.", start="\n".join(LIFT).replace(">", "<"), symbols=("process",), checks=["decision"], extra=["Weight < 300?", "Weight >= 300?"]),
    dtask("Medium", "At the gym", "One visit to a gym costs 5 dollars. For <strong>10 visits or more</strong>, you pay 8 dollars less in total. The program has <strong>two</strong> errors. For 10 visits it must show 42.", GYM, [([10], [42]), ([9], [45]), ([12], [52])], "The first error is the sign: 10 visits already get the lower price.", "The second error is the sum: take 8 away.", start="\n".join(GYM).replace(">=", ">").replace("- 8", "+ 8"), symbols=("process",), checks=["decision"], extra=["Visits > 10?", "Cost ← Cost + 8"]),
    dtask("Challenge", "Grow a plant", "A plant is 2 cm high. It grows 3 cm each week. Draw a program that shows how many weeks it takes to be <strong>10 cm or more</strong>. There is no input. Trace it first: the heights are 2, 5, 8 and 11.", PLANT, [([], [3])], "8 >= 10 is false, so the loop goes round once more.", extra=["Height > 11?", "Height ← Height * 3"], **LOOP)]},
]

if __name__ == "__main__":
    save_notes(2, "Section 2 Notes: Read, Trace and Fix", "The purpose of an algorithm, trace tables, user prompts, three kinds of loop, and how to find and correct errors, with worked examples and tasks.", CONCEPTS, FC2)
