"""Builds content/flowchart-course-2/notes-5.json (Flowcharts Advanced, Section 5 notes: the same skills in full, for revision and printing).
Key word cards, alt text, Remember points and flowcharts come from make_flowchart2_section5.py. Run: python3 scripts/make_flowchart2_notes5.py"""
from make_flowchart2_notes1 import dtask, stask
from make_flowchart2_notes2 import im, ntrace
from make_flowchart2_section1 import ASK, FC2, pc_pseudo, python
from make_flowchart2_section3 import chart, choose, count, out, rows, run, signs
from make_flowchart2_section4 import ask_until
from make_flowchart2_section5 import BUS, DARTS, P_BUS, P_PAN, P_RINK, PAN, PY_BUS, PY_PAN, PY_RINK, REM25, REST, T25, guitar, rink, while_
from make_flowchart_notes1 import save_notes
from make_flowchart_notes3 import bad, points
from make_flowchart_section1 import until


def terms(*names):
    return [{"term": T25[n]["word"], "say": T25[n]["say"], "eg": T25[n]["eg"]} for n in names]


FLOWERS = ["INPUT Flowers", "Cost ← Flowers * 3 + 2", "OUTPUT Cost"]
CAT = ["Total ← 0", *count(3, "INPUT Food", "Total ← Total + Food", name="Meal"), *choose("Total >= 120?", out("Enough"), out("More food"))]
BOWL = ["Total ← 0", "Strikes ← 0", "INPUT Pins", *while_("Pins <> -1", "Total ← Total + Pins", *choose("Pins = 10?", ["Strikes ← Strikes + 1"]), "INPUT Pins"), "OUTPUT Total", "OUTPUT Strikes"]
SCOOPS = ["INPUT Scoops", "Cost ← Scoops * 3", "OUTPUT Cost"]
EGGS = ["Total ← 0", *count(5, "INPUT Eggs", "Total ← Total + Eggs", name="Day"), "OUTPUT Total"]
POOL = ask_until("Age", "Age >= 1 AND Age <= 120", *choose("Age < 12?", ["OUTPUT 3"], ["OUTPUT 5"]))
SHOP = ["INPUT Spent", *choose("Spent >= 40?", out("Free delivery"), out("Pay 4"))]
BILL = ["Total ← 0", *count(3, "INPUT Price", "Total ← Total + Price"), "OUTPUT Total"]
DOWN = ["INPUT Count", *until("Count = 0?", "OUTPUT Count", "Count ← Count - 1")]
LARGER = ["INPUT A", "INPUT B", *choose("A > B?", ["OUTPUT A"], ["OUTPUT B"])]
JUMPS = ["Total ← 0", *count(4, "INPUT Jump", "Total ← Total + Jump"), "Average ← Total / 4", "OUTPUT Average"]
POCKET = ["INPUT Jobs", "Money ← Jobs * 5", *choose("Money > 30?", ["Money ← 30"]), "OUTPUT Money"]
FINE = ["Fine ← 0", *count(3, "INPUT Days", "Fine ← Fine + Days * 2", name="Book"), "OUTPUT Fine"]
TENT = ask_until("People", "People >= 1 AND People <= 4", "Price ← People * 12", *choose("People >= 3?", ["Price ← Price - 5"]), "OUTPUT Price")
LOOP = {"symbols": ASK, "checks": ["decision", "loop"]}
ONE = {"symbols": ASK, "checks": ["decision"]}
RULES = ("Gets the mark", "Loses the mark")


def was(code, *pairs):
    t = "\n".join(code)
    for a, b in pairs:
        assert a in t, a
        t = t.replace(a, b)
    return t


CONCEPTS = [
 {"id": "write-from-a-problem", "lesson": "write-an-algorithm", "title": "Write an algorithm from a problem statement",
  "intro": signs("<p>A <strong>problem statement</strong> is the text that says what a program must do. Read it slowly, and mark the important words:</p>"
           + rows(("Type, enter, input", "An input"), ("Show, display, output", "An output"), ("How many", "Counting"), ("Total, altogether", "Totalling"), ("Until, again, for each", "A loop"), ("If, more than, at least", "A decision"), heads=("Words in the text", "What you need")) +
           "<p>Then plan, draw and test. The numbers in the question are good test data.</p>") + pc_pseudo(P_PAN, "Pancake caf\u00e9") + python(PY_PAN),
  "terms": terms("Problem statement"),
  "steps": points("Read the text. Find the inputs and the outputs.", "Choose the method: total, count, average, maximum, search or a check.", "Write the starting values.", "Draw one symbol at a time.", "Test it with the numbers in the question, and with the limits."),
  "images": [im("plan-an-answer", 560), im("read-the-problem", 470)],
  "example": {"title": "the pancake caf\u00e9", "intro": "<p>Type the pancakes for each table, and 0 to stop. Show the total, and how many tables ordered more than 5.</p>", "watch": run(chart("Pancake caf\u00e9", *PAN), {"3, 8, 5, 0": [3, 8, 5, 0], "6, 0": [6, 0], "0": [0]}, "pancakes", pick="You type"),
              "explain": points("Total adds the numbers. Big adds 1 for each big order.", "5 is not more than 5, so it is not a big order.", "With only 0, both results are 0.")},
  "trace": [ntrace("You type 9, 5, 6 and 0. Finish the trace table.", "Pancake caf\u00e9", PAN, ["Total", "Big", "Pancakes", "OUTPUT"], [9, 5, 6, 0], "9 and 6 are big orders, but 5 is not. The total is 9 + 5 + 6 = 20.", given=2)],
  "mistakes": [bad("You draw at once", "Then it is easy to forget a job.", "Make a short plan first"),
               bad("Big ← Big + Pancakes", "This adds the pancakes. Counting adds 1.", "Big ← Big + 1"),
               bad("The stop value is in the total", "The value -1 changes the result.", "Check for the stop value first")],
  "remember": REM25[1],
  "practice": [
    dtask("Easy", "The flower shop", "One flower costs <strong>3</strong>. The paper costs <strong>2</strong> for each bunch. Type the number of flowers in a bunch. Draw the whole program. It shows the price.", FLOWERS, [([4], [14]), ([1], [5]), ([10], [32])], "Multiply the flowers by 3. Then add 2 one time.", extra=["Cost ← Flowers * 5", "Cost ← Flowers * 2 + 3"], symbols=("terminator", "input", "output", "process"), checks=()),
    dtask("Medium", "The hungry cat", "A cat gets <strong>3</strong> meals a day. Type the grams of food in each meal. If the total is <strong>120 or more</strong>, show: Enough. If not, show: More food. Use the variables Food, Total and Meal.", CAT, [([40, 40, 40], ["Enough"]), ([50, 30, 39], ["More food"]), ([90, 60, 30], ["Enough"])], "The question comes after the loop, when the total is ready.", "\u201c120 or more\u201d is >= 120.", extra=["Total > 120?", "Total ← Food"], **LOOP),
    dtask("Challenge", "Bowling", "Type how many pins fall in each throw. Type <strong>-1</strong> to stop. Show the <strong>total</strong>. Then show how many throws were strikes. A strike is <strong>10</strong> pins. Use the variables Pins, Total and Strikes.", BOWL, [([10, 4, 10, -1], [24, 2]), ([-1], [0, 0]), ([3, -1], [3, 0])], "Ask for the first throw before the loop. Then -1 never goes into the total.", "Counting adds 1 for each strike.", extra=["Pins <> 0?", "Strikes ← Strikes + Pins"], **LOOP)]},

 {"id": "complete-and-amend", "lesson": "complete-and-change", "title": "Complete and amend an algorithm",
  "intro": signs("<p>To <strong>amend</strong> an algorithm means to change it, so that it does something new. Most changes are small:</p>"
           + rows(("Under 14 pays less, not under 12", "Change a condition", "Age < 14?"), ("The user types how many people", "Add an input", "INPUT People"), ("Never more than 12", "Add a decision", "Total > 12?"), heads=("The change", "What you do", "Example")) +
           "<p>When parts are missing, look at the shape of the symbol. Then look at its neighbours. Which variable has no value yet?</p>") + pc_pseudo(P_RINK, "The ice rink, with a highest price") + python(PY_RINK),
  "terms": terms("Amend"),
  "steps": points("Read the whole algorithm. Say what it does.", "Find what is new in the question.", "Find the one place where it belongs.", "Change it, and leave everything else.", "Test the new rule. Then test an old example again."),
  "images": [im("three-ways-to-amend", 450)],
  "example": {"title": "a highest price at the ice rink", "intro": "<p>Three people skate. Under 12 pays 3, and others pay 5. The new rule: never more than 12.</p>", "watch": run(chart("Ice rink with a highest price", *rink(cap=True)), {"10, 12, 40": [10, 12, 40], "5, 6, 7": [5, 6, 7]}, "rink", pick="Ages"),
              "explain": points("3 + 5 + 5 is 13, so the price becomes 12.", "3 + 3 + 3 is 9. The new rule changes nothing here.", "The new question is after the loop and before the output.")},
  "trace": [ntrace("There are 2 people. Their ages are 8 and 30. Finish the trace table.", "Ice rink, any number", rink("People"), ["Total", "People", "Count", "Age", "OUTPUT"], [2, 8, 30], "8 is under 12 and pays 3. 30 pays 5. The loop stops when Count is 3, because 3 is more than 2.")],
  "mistakes": [bad("The new decision comes after the output", "Then the old price is shown.", "Put it before the output"),
               bad("You change parts that are right", "Old rules can stop working.", "Change only what is new"),
               bad("Total ← 0 inside the loop", "The total begins again each time.", "Keep it before the loop")],
  "remember": REM25[2],
  "practice": [
    dtask("Easy", "A new price for ice cream", "One scoop was 2. Now it is <strong>3</strong>. Amend the program.", SCOOPS, [([4], [12]), ([1], [3]), ([2], [6])], "Only the price changes.", start=was(SCOOPS, ("* 3", "* 2")), symbols=("process",), checks=(), extra=["Cost ← Scoops * 2", "Cost ← Scoops + 3"]),
    dtask("Medium", "Eggs for five days", "A farmer types the eggs for 3 days, and sees the total. Amend the program for <strong>5</strong> days.", EGGS, [([1, 2, 3, 4, 5], [15]), ([10, 0, 10, 0, 10], [30]), ([0, 0, 0, 0, 7], [7])], "The question in the loop says how many days there are.", start=was(EGGS, ("TO 5", "TO 3")), symbols=("process",), checks=["loop"], extra=["Day <= 3?", "Day ← Day + 5"]),
    dtask("Challenge", "The swimming pool", "This program is finished: INPUT Age. Under 12, show 3. If not, show 5. Now it must also check the age. It must be from <strong>1 to 120</strong>, and it asks again until it is good. Draw the whole new program.", POOL, [([0, 121, 8], [3]), ([12], [5]), ([1], [3]), ([120], [5])], "Put a range check around the input. The old question comes after it.", extra=["Age >= 1 OR Age <= 120?", "Age > 1 AND Age < 120?"], **LOOP)]},

 {"id": "mistakes-and-marks", "lesson": "common-mistakes", "title": "Common mistakes that lose marks",
  "intro": signs("<p>A <strong>mark scheme</strong> is a list of what earns each mark. So one mistake costs only a small part of the marks. Never leave a question empty.</p>"
           "<p>Your conditions must be <strong>precise</strong>. Learn these words:</p>"
           + rows(("30 or more, at least 30", ">= 30"), ("More than 30, over 30", "> 30"), ("30 or less, at most 30", "<= 30"), ("Less than 30, under 30", "< 30"), ("From 1 to 30", ">= 1 AND <= 30"), heads=("In the question", "In your answer")) +
           "<p>In a real condition, write the variable too: Average >= 30.</p>"),
  "terms": terms("Mark scheme", "Precise"),
  "steps": points("Give each total and each counter a starting value.", "Use the right symbol for each step.", "Write exact conditions with signs.", "Label both arrows: Yes and No.", "Check that every loop can stop.", "Tick each job in the question."),
  "images": [im("marks-in-an-answer", 540), im("wrong-and-right", 500)],
  "example": {"title": "a full answer for 6 marks", "intro": "<p>Type the minutes of guitar practice for 3 days. Show the average. For 30 or more, show Great. If not, show Keep going.</p>", "watch": run(chart("Guitar practice", *guitar()), {"20, 40, 30": [20, 40, 30], "10, 20, 30": [10, 20, 30]}, "guitar", pick="Minutes"),
              "explain": points("The average of 20, 40 and 30 is 30. That is enough for Great.", "With > in place of >=, 30 shows Keep going. That loses a mark.", "With no Total ← 0, the program stops with an error.")},
  "trace": [ntrace("You type 10, 20 and 30. Finish the trace table.", "Guitar practice", guitar(), ["Total", "Day", "Minutes", "Average", "OUTPUT"], [10, 20, 30], "The total is 60, and 60 / 3 is 20. 20 is under 30, so Keep going is shown.")],
  "mistakes": [bad("\u201cAverage is over 30\u201d", "Words are not precise.", "Average > 30"),
               bad("> for \u201c30 or more\u201d", "Then 30 gives the wrong path.", ">="),
               bad("Total in one box and Sum in another", "These are two different variables.", "Use one name")],
  "remember": REM25[3],
  "practice": [
    dtask("Easy", "Free delivery", "Delivery is free if you spend <strong>40 or more</strong>. But this shop makes you pay when you spend 40! Correct it.", SHOP, [([40], ["Free delivery"]), ([39], ["Pay 4"]), ([80], ["Free delivery"])], "\u201c40 or more\u201d needs the equal part.", start=was(SHOP, (">= 40", "> 40")), symbols=("process",), checks=["decision"], extra=["Spent > 40?", "Spent <= 40?"]),
    dtask("Medium", "The wrong bill", "Type 3 prices, and see the total. This program has <strong>two</strong> mistakes. For 5, 5, 5 it shows 5! Find them and correct them.", BILL, [([5, 5, 5], [15]), ([1, 2, 3], [6]), ([0, 0, 9], [9])], "The total must begin at 0, and the output must show the total.", start=was(BILL, ("Total ← 0", "Total ← 1"), ("OUTPUT Total", "OUTPUT Price")), symbols=("process",), checks=["loop"], extra=["Total ← 1", "OUTPUT Price"]),
    dtask("Challenge", "Count down", "Type a number. The program counts down to 1. For 3 it must show 3, 2, 1. This one has <strong>two</strong> mistakes. Correct them.", DOWN, [([3], [3, 2, 1]), ([1], [1]), ([5], [5, 4, 3, 2, 1])], "Going down means - 1.", "The program must also show 1. So the loop stops when Count is 0.", start=was(DOWN, ("Count - 1", "Count + 1"), ("Count = 0", "Count = 1")), symbols=("process",), checks=["loop"], extra=["Count ← Count + 1", "Count = 1?"])]},

 {"id": "read-and-trace", "lesson": "exam-set-a", "title": "Questions that read, trace and correct",
  "intro": signs("<p>The <strong>command word</strong> tells you what kind of answer to write:</p>"
           + rows(("State", "One clear answer", "State the purpose"), ("Describe", "The main points", "Describe the processes"), ("Explain", "How or why", "Explain why WHILE is better here"), ("Identify", "Find it and name it", "Identify the line with an error"), ("Suggest", "A good idea that fits", "Suggest test data"), heads=("Command word", "What to write", "Example")) +
           "<p>Look at the marks too. For 2 marks, write two points.</p>"),
  "terms": terms("Command word"),
  "steps": points("Underline the command word, and look at the marks.", "To find a purpose, run the algorithm with easy numbers.", "In a trace table, do one symbol at a time.", "To correct an error, give the line and write the whole correct line.", "For test data, write an exact value."),
  "images": [im("command-words", 480)],
  "example": {"title": "a game of darts", "intro": "<p>More than 5 is added to the points. Any other score takes 1 point away.</p>", "watch": run(chart("A game of darts", *DARTS), {"7, 3, 9, 5": [7, 3, 9, 5]}, "darts", pick="Scores"),
              "explain": points("Purpose: it works out the points for 4 darts.", "Processes: it adds each score over 5. For other scores, it takes 1 away.", "5 is not more than 5, so it costs 1 point.")},
  "trace": [ntrace("A is 9 and B is 4. Finish the trace table.", "What is left?", REST, ["A", "B", "OUTPUT"], [9, 4], "9 - 4 is 5, and 5 - 4 is 1. Then 1 is less than 4, so it stops. 1 is the remainder.")],
  "mistakes": [bad("\u201cIt takes B away from A\u201d for the purpose", "This describes a step.", "It shows the remainder"),
               bad("\u201cLine 4 is wrong\u201d", "You need the correction too.", "Write the correct line"),
               bad("Two values in one box of the trace table", "Nobody can see the order.", "Use a new row")],
  "remember": REM25[4],
  "practice": [
    stask("Easy", "Good answer or not?", "Here are parts of answers. Which ones get the mark?", RULES, [("Test data: 35", "Gets the mark"), ("Test data: a big number", "Loses the mark"), ("Purpose: it finds the highest score", "Gets the mark"), ("Correction: change the sign", "Loses the mark"), ("Correction: Days > 14", "Gets the mark")], "Exact values and whole corrections get the marks."),
    dtask("Medium", "Draw it from its purpose", "The purpose of an algorithm is: \u201cIt shows the larger of two numbers, A and B.\u201d Draw the whole program.", LARGER, [([4, 9], [9]), ([9, 4], [9]), ([5, 5], [5])], "Compare the two numbers, and show one of them on each path.", extra=["A < B?", "OUTPUT A + B"], **ONE),
    dtask("Challenge", "The long jump", "Type <strong>4</strong> jumps, and see the average. This program has <strong>two</strong> errors. Correct them.", JUMPS, [([4, 4, 4, 4], [4]), ([2, 4, 6, 8], [5]), ([1, 0, 0, 1], [0.5])], "The loop must run 4 times.", "There are 4 jumps, so divide the total by 4.", start=was(JUMPS, ("TO 4", "TO 3"), ("Total / 4", "Total / 5")), symbols=("process",), checks=["loop"], extra=["Count <= 3?", "Average ← Total / 5"])]},

 {"id": "write-and-change", "lesson": "exam-set-b", "title": "Questions that write and change",
  "intro": signs("<p>These questions have the most marks. They look long, but they are many small jobs. Each job can earn a mark.</p>"
           + rows(("At each of 3 stops", "A loop from 1 to 3"), ("How many get on and off", "Two inputs in the loop"), ("At the end, show how many", "An output after the loop"), ("20 or more", "People >= 20"), heads=("In the question", "In your answer")) +
           "<p>Did you do every job? Read the question one more time before you stop.</p>") + pc_pseudo(P_BUS, "The night bus") + python(PY_BUS),
  "steps": points("Count the jobs in the question.", "Write the starting values before the loop.", "Put the steps that happen again inside the loop.", "Put the final output after the loop.", "Test the limits. Then tick each job."),
  "images": [im("jobs-and-marks", 540)],
  "example": {"title": "the night bus", "intro": "<p>The bus stops 3 times. Type how many get on and off. Show how many are on the bus, and then Full for 20 or more.</p>", "watch": run(chart("Night bus", *BUS), {"Busy night": [10, 0, 8, 2, 6, 1], "Exactly 20": [10, 0, 10, 0, 0, 0], "Quiet night": [5, 0, 4, 3, 2, 2]}, "nightbus"),
              "explain": points("The variable People changes at each stop.", "The number is shown only one time, after the loop.", "Exactly 20 people is Full, because of the equal part.")},
  "trace": [ntrace("The numbers are 12, 0, then 9, 1, and then 0, 0. Finish the trace table.", "Night bus", BUS, ["People", "Stop", "Board", "Leave", "OUTPUT"], [12, 0, 9, 1, 0, 0], "12 get on. Then 12 + 9 - 1 is 20. Nobody gets on or off at stop 3, so 20 is shown, and then Full.", given=2)],
  "mistakes": [bad("The output is inside the loop", "The result is shown again and again.", "Put it after the loop"),
               bad("Only one of the two inputs", "One job is missing, so you lose a mark.", "Read the question again"),
               bad("The user types a wrong value, and the program goes on", "\u201cAsk again\u201d needs a loop.", "No goes back to the input")],
  "remember": REM25[5],
  "practice": [
    dtask("Easy", "Pocket money", "You get <strong>5</strong> for each job at home. But you never get more than <strong>30</strong>. Type the number of jobs. Draw the whole program. It shows your money. Use the variables Jobs and Money.", POCKET, [([4], [20]), ([6], [30]), ([10], [30]), ([0], [0])], "Work out the money first. Then check if it is more than 30.", extra=["Money < 30?", "Jobs > 30?"], **ONE),
    dtask("Medium", "Late books", "You bring back <strong>3</strong> books. Type how many days late each book is. You pay <strong>2</strong> for each day. Draw the whole program. It shows how much you pay. Use the variables Days, Fine and Book.", FINE, [([1, 0, 4], [10]), ([0, 0, 0], [0]), ([5, 5, 5], [30])], "Add Days * 2 to the fine in the loop.", extra=["Fine ← Days * 2", "Fine ← Fine + 2"], **LOOP),
    dtask("Challenge", "A tent for the night", "A tent takes <strong>1 to 4</strong> people. Ask again until the number is allowed. Each person pays <strong>12</strong>. For <strong>3 or more</strong> people, take <strong>5</strong> off the price. Draw the whole program. It shows the price. Use the variables People and Price.", TENT, [([0, 5, 2], [24]), ([3], [31]), ([4], [43]), ([1], [12])], "First the range check, then the price, and then the 5 off.", extra=["People > 3?", "People >= 1 OR People <= 4?"], **LOOP)]},
]

if __name__ == "__main__":
    save_notes(5, "Section 5 Notes: Exam Skills", "How to write, complete, change and correct algorithms, with command words, common mistakes, worked examples, trace tables and tasks.", CONCEPTS, FC2)
