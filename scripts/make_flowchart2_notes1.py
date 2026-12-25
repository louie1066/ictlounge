"""Builds content/flowchart-course-2/notes-1.json (Flowcharts Advanced, Section 1 notes: the same theory in full, for revision and printing).
Key word cards, alt text, Remember points and flowcharts come from make_flowchart2_section1.py. Run: python3 scripts/make_flowchart2_notes1.py"""
from make_flowchart2_section1 import (ALT, ASK, CAKES, FC2, FROG, HEAT, IO, OVEN, P_FROG, P_PARCEL, P_STALL, PARCEL, PARTS, PY_FROG, PY_PARCEL, REM21, STAGES, STALL, STALL_RUN, T21, TRIP, P_TRIP,   # noqa: F401
                                      beside, chart, choose, diagram, grow, laid_out, out, pc_pseudo, python, rows, run, signs, sub, until)
from make_flowchart_notes1 import save_notes
from make_flowchart_notes2 import ptask
from make_flowchart_notes3 import bad, points


def terms(*names):
    return [{"term": T21[n]["word"], "say": T21[n]["say"], "eg": T21[n]["eg"]} for n in names]


def im(name, height=480):
    return {"src": f"flowchart-course-2/{name}.svg", "alt": ALT[name], "height": height}


def dtask(level, title, text, answer, cases, *explain, own=None, **more):
    """A program to draw. own: (name, code), a subroutine that is already on the board."""
    d = ptask(level, title, signs(text), answer, cases, *[signs(e) for e in explain], **more)
    if own:
        d["starter"]["flow"]["sub"] = d["solution"]["sub"] = {"name": own[0], "code": "\n".join(own[1])}
    return d


def ttask(level, title, text, spec, explain):      # a structure diagram to finish
    full = {"name": spec["name"], "root": {"t": spec["root"]["t"], "kids": [{"t": k["t"], "kids": [{"t": x["t"]} for x in k["kids"]]} for k in spec["root"]["kids"]]}}
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": {"tree": spec}, "solution": {"tree": full}, "explain": f'<ul class="pc-points"><li>{explain}</li></ul>'}


def stask(level, title, text, groups, items, explain):      # parts to sort
    answer = "<ul>" + "".join(f"<li>{t}: <strong>{g}</strong></li>" for t, g in items) + "</ul>"
    return {"level": level, "title": title, "task": f"<p>{text}</p>", "starter": {"sort": {"groups": list(groups), "items": [list(i) for i in items]}}, "solution": {"list": answer}, "explain": f'<ul class="pc-points"><li>{explain}</li></ul>'}


RINK = ["INPUT Hours", "Cost ← Hours * 6", "OUTPUT Cost"]
JUICE = ["INPUT Cakes", "INPUT Juices", "Total ← Cakes * 3 + Juices * 2", "OUTPUT Total"]
PHOTOS = ["INPUT Photos", "Space ← Photos * 4", "OUTPUT Space"]
PAINT = ["INPUT Width", "INPUT Height", "Area ← Width * Height", "Litres ← Area / 10", "OUTPUT Litres"]
CHECK = ["INPUT Answer", *choose("Answer = 42?", out("Right"), out("Wrong"))]
ROAD = ["INPUT Speed", *choose("Speed > 60?", out("Slow down"), out("Safe speed"))]
BELL = ["CALL Bell", *out("The lesson starts"), "CALL Bell"]
TANK = ["INPUT Water", *choose("Water < 5?", ["CALL Fill tank"]), "OUTPUT Water"]
NIGHT = ["INPUT Hour", *choose("Hour >= 21?", out("Dark screen"), out("Light screen"))]
CANDLE = ["INPUT Length", "Hours ← 0", *until("Length <= 0?", "Length ← Length - 2", "Hours ← Hours + 1"), "OUTPUT Hours"]
RAFFLE = ["Sold ← 0", *until("Sold >= 100?", "INPUT Tickets", "Sold ← Sold + Tickets"), "OUTPUT Sold"]
TABLES = ["INPUT Guests", "Tables ← 0", *until("Tables * 6 >= Guests?", "Tables ← Tables + 1"), "OUTPUT Tables"]
BOATS = ["INPUT People", "Boats ← 0", *until("Boats * 8 >= People?", "Boats ← Boats + 1"), "Cost ← Boats * 30", "OUTPUT Boats", "OUTPUT Cost"]
P_NIGHT = ["INPUT Hour", "IF Hour >= 21", "  THEN", '    OUTPUT "Dark screen"', "  ELSE", '    OUTPUT "Light screen"', "ENDIF"]
P_CANDLE = ["INPUT Length", "Hours ← 0", "REPEAT", "    Length ← Length - 2", "    Hours ← Hours + 1", "UNTIL Length <= 0", "OUTPUT Hours"]
P_RAFFLE = ["Sold ← 0", "REPEAT", "    INPUT Tickets", "    Sold ← Sold + Tickets", "UNTIL Sold >= 100", "OUTPUT Sold"]
LOOP = {"symbols": ASK, "checks": ["decision", "loop"]}


def road_start():      # the condition is in words
    c = laid_out("\n".join(ROAD))
    next(s for s in c["shapes"] if s["type"] == "decision")["text"] = "Speed is too high?"
    return c


CONCEPTS = [
 {"id": "the-life-cycle", "lesson": "program-life-cycle", "title": "The program development life cycle",
  "intro": "<p>Programmers make a program in four stages. Together they are called the <strong>program development life cycle</strong>.</p>"
           + rows(("Analysis", "Find the problem. Use abstraction and decomposition. List the requirements"), ("Design", "Plan it with a structure diagram, a flowchart or pseudocode"), ("Coding", "Write the code. Test each part while you write it"), ("Testing", "Run the finished program with test data"), heads=("Stage", "What you do")) +
           "<p>If a test finds a mistake, go back to an earlier stage and fix it.</p>",
  "terms": terms("Program development life cycle", "Analysis", "Abstraction", "Design", "Coding", "Iterative testing", "Testing"),
  "steps": points("Ask what the problem is. Write the requirements.", "Leave out the details that do not change the answer.", "Draw or write a design.", "Write the code in small parts. Test each part.", "Test the finished program. Work out the right answers by hand first."),
  "images": [im("life-cycle", 624), im("abstraction"), im("iterative-testing")],
  "example": {"title": "Mia\u2019s cake stall", "intro": "<p>Each cake costs 3 dollars. The program works out the change. Press Play to test the design.</p>", "watch": run(chart("Mia\u2019s cake stall", *STALL), STALL_RUN, "cakestall", pick="Test"),
              "explain": points("Analysis: Mia gives the wrong change. She knows the number of cakes and the money paid.", "Design: two inputs, two processes and one output.", "Test data: 2 cakes and 10 dollars. By hand, 10 - 6 is 4.", "The design shows 4, so this test passes.")},
  "mistakes": [bad("Begin with the code", "You do not know yet what the program must do.", "Begin with analysis"),
               bad("Abstraction is breaking a problem into parts", "That is decomposition.", "Abstraction is leaving out details"),
               bad("Test only at the end", "A big program with many mistakes is hard to fix.", "Test each part while you write it")],
  "remember": REM21[1],
  "practice": [
    stask("Easy", "A library app", "A school wants an app for its library. Which stage is each job in?", STAGES, [("Ask the librarian what the app must do", "Analysis"), ("Write the pseudocode", "Design"), ("Write the code for the search page", "Coding"), ("Try the finished app with 20 books", "Testing")], "Pseudocode is a plan, so it belongs to design. It is not code."),
    dtask("Medium", "Fix the ice rink", "One hour at the ice rink costs 6 dollars. For 2 hours the program must show 12, but it shows 8. Find the wrong box and put it right.", RINK, [([2], [12]), ([1], [6]), ([5], [30])], "Each hour costs 6, so multiply the hours by 6.", "2 + 6 is 8. That is how you know that the sign was wrong.", start="\n".join(RINK).replace("*", "+"), symbols=("process",), extra=["Cost ← Hours + 6", "Cost ← Hours / 6"]),
    dtask("Challenge", "Cakes and juice", "Mia now sells juice too. A cake costs 3 dollars and a juice costs 2 dollars. Draw the whole program. Type the number of cakes, then the number of juices. It shows the total price.", JUICE, [([2, 1], [8]), ([0, 4], [8]), ([3, 0], [9])], "There are two inputs and one process.", "The computer multiplies before it adds, so you do not need brackets.", symbols=IO, extra=["Total ← Cakes + Juices", "Total ← Cakes * 5"])]},

 {"id": "decomposing-a-problem", "lesson": "decomposition", "title": "Decomposition",
  "intro": "<p>Every computer system is made of <strong>sub-systems</strong>, and each sub-system can have smaller sub-systems. Breaking a problem into smaller parts is called <strong>decomposition</strong>.</p>"
           "<p>Look for four kinds of parts:</p>"
           + rows(("Input", "Data that goes in", "types, enters, scans"), ("Process", "Work done on the data", "works out, adds, checks"), ("Output", "Information that comes out", "shows, prints, plays"), ("Storage", "Data kept to use later", "saves, keeps, records"), heads=("Part", "What it is", "Words in the story")),
  "terms": terms("Sub-system", "Decomposition", "Input", "Process", "Output", "Storage"),
  "steps": points("Read the story.", "Find what goes in. Nobody types a value that the program works out.", "Find what comes out.", "What work turns the inputs into the outputs?", "Is any data needed again later? Then add storage.", "Is a part still big? Break it down again."),
  "images": [im("sub-systems"), im("four-parts")],
  "example": {"title": "from the parts to a flowchart", "intro": "<p>Press Next symbol. Say what kind of part each symbol is.</p>",
              "grow": grow(chart("Mia\u2019s cake stall", *STALL), "Every flowchart begins with START.", "An input: the number of cakes.", "An input: the money paid.", "A process: work out the cost.", "A process: work out the change.", "An output: show the change.", "The job is finished."),
              "explain": points("Inputs come first, because the processes need the data.", "The cost comes before the change, because the change needs the cost.", "To keep the sales, the program would also need storage.")},
  "mistakes": [bad("The change is an input", "The program works it out. Nobody types it.", "The change is an output"),
               bad("A variable is storage", "Variables are gone when the program stops.", "Storage is a file that stays"),
               bad("Stop at \u201cDo everything\u201d", "The part is still too big.", "Stop when each part does one small job")],
  "remember": REM21[2],
  "practice": [
    stask("Easy", "A step counter", "A watch counts your steps. Put each part in its group.", PARTS, [("You type your goal for today", "Input"), ("The watch adds up the steps", "Process"), ("The watch shows: Well done", "Output"), ("The watch keeps the steps of last week", "Storage")], "The steps of last week are used again later, so they are stored."),
    dtask("Medium", "Room for photos", "Each photo on a phone needs 4 megabytes. Draw the whole program. Type the number of photos. It shows how much space they need.", PHOTOS, [([10], [40]), ([1], [4]), ([25], [100])], "Input: the photos. Process: multiply by 4. Output: the space.", symbols=IO, extra=["Space ← Photos + 4", "OUTPUT Photos"]),
    dtask("Challenge", "Paint a wall", "One litre of paint covers 10 square metres. Draw the whole program. Type the width of a wall, then its height. It shows how many litres you need. Work out the area first.", PAINT, [([5, 4], [2]), ([10, 3], [3]), ([5, 2], [1])], "Two inputs, two processes and one output.", "The litres need the area, so the area comes first.", symbols=IO, extra=["Area ← Width + Height", "Litres ← Area * 10"])]},

 {"id": "drawing-structure-diagrams", "lesson": "structure-diagrams", "title": "Structure diagrams",
  "intro": "<p>A <strong>structure diagram</strong> shows the parts of a system, level by level. The whole job is at the top. Smaller jobs are below it. A line means \u201cis part of\u201d.</p>"
           + rows(("Structure diagram", "Which jobs there are", "Boxes and lines"), ("Flowchart", "The order of the steps", "Six symbols and arrows"), heads=("Design", "It shows", "It has")),
  "terms": terms("Structure diagram"),
  "steps": points("Write the whole job in one box at the top.", "Ask: what are the big jobs? Draw a box for each one, all on the same level.", "Join each box to the top box with a line.", "Break down each box in the same way.", "Stop when every box does one small job.", "Check each box. Is it really part of the box above it?"),
  "images": [im("tree-parts", 552)],
  "example": {"title": "the cake stall, level by level", "intro": "<p>Press Next level.</p>", "tree": diagram("Cake stall", *CAKES, why=["The name of the whole job.", "Three big jobs: take the order, work out the change and finish the sale.", "Two small jobs under each big job. Each one does one thing, so stop here."]),
              "explain": points("\u201cInput the cakes\u201d is part of \u201cTake the order\u201d.", "\u201cSave the sale\u201d is storage.", "Each box at the bottom can become a flowchart or a subroutine.")},
  "mistakes": [bad("Arrows between the boxes", "Arrows show an order. A structure diagram has no order.", "Plain lines"),
               bad("A diamond in the diagram", "Decisions belong in a flowchart.", "Only boxes"),
               bad("A small job beside a big job", "Then the reader cannot see what it is part of.", "Put it under its big job")],
  "remember": REM21[3],
  "practice": [
    ttask("Easy", "A weather app", "Finish the structure diagram of a weather app.", diagram("Weather app", ["Get the data", ["*Find the place", "Read the forecast"]], ["Show the weather", ["Show the temperature", "*Show the rain"]], ["Change the settings", ["Choose the units", "Save the place"]], extra=["Make it rain"]), "An app can show the rain, but it cannot make it rain."),
    ttask("Medium", "A quiz game", "Finish the structure diagram of a quiz game.", diagram("Quiz game", ["*Ask a question", ["Pick a question", "*Show the question"]], ["Check the answer", ["*Input the answer", "Compare the answers"]], ["*Keep the score", ["Add a point", "Show the score"]], extra=["Input the score"]), "The program works out the score, so nobody inputs it."),
    dtask("Challenge", "One box of the quiz game", "Draw the flowchart for \u201cCheck the answer\u201d. You type an answer. The right answer is 42. The program shows: Right or Wrong.", CHECK, [([42], ["Right"]), ([41], ["Wrong"]), ([0], ["Wrong"])], "One box of a structure diagram becomes one small flowchart.", symbols=("terminator", "input", "output", "decision"), checks=["decision"], extra=["Answer <> 42?"])]},

 {"id": "symbols-conditions-and-subroutines", "lesson": "symbols-and-subroutines", "title": "Symbols, conditions and subroutines",
  "intro": signs("<p>Use only the six flowchart symbols of the exam: terminator, input / output, process, decision, subroutine and flow line.</p>"
           "<p>A <strong>condition</strong> must be exact. Use a sign: x > y is right, but \u201cx is greater than y\u201d is not.</p>"
           + rows(("50 or more", "Score >= 50"), ("over 30", "Speed > 30"), ("under 20", "Battery < 20"), ("not 7", "Code <> 7"), heads=("In words", "Exact")) +
           "<p>A <strong>subroutine</strong> is a job with its own flowchart. In the main flowchart, draw a box with double sides and write the name of the job. At STOP, the program goes back to the main flowchart.</p>"),
  "terms": terms("Condition", "Subroutine"),
  "steps": points("Choose the symbol for each step.", "Write each condition with a variable, a sign and a value.", "Put Yes and No on the two lines of every decision.", "Is one step a big job? Use a subroutine symbol with its name.", "Draw the flowchart of the subroutine beside the main one. Begin it with its name, and end it with STOP."),
  "images": [im("six-symbols", 700), im("subroutine-symbol", 580)],
  "example": {"title": "is the oven hot?", "intro": "<p>Watch the jump to the subroutine, and the way back.</p>", "watch": sub(run(chart("Is the oven hot?", *OVEN), {"180": [180], "200": [200]}, "oven", pick="Temp"), "Heat oven", *HEAT),
              "explain": points("180 < 200 is true, so the program goes to the subroutine.", "The subroutine adds 10 until the temperature is 200 or more.", "At STOP, the program goes back to the main flowchart.", "With 200, the condition is false. The subroutine does not run.")},
  "mistakes": [bad("Score is more than 50", "Words are not exact.", "Score > 50"),
               bad("A rectangle with one line for a subroutine", "That is a process.", "A rectangle with double sides"),
               bad("A decision with no labels", "Nobody knows which way is Yes.", "Yes on one line, No on the other")],
  "remember": REM21[4],
  "practice": [
    dtask("Easy", "Make it exact", "On this road, over 60 is too fast. The condition is in words. Change it to an exact condition.", ROAD, [([61], ["Slow down"]), ([60], ["Safe speed"]), ([30], ["Safe speed"])], "\u201cOver 60\u201d does not include 60, so use > and not >=.", start=road_start(), symbols=("decision",), checks=["decision"], extra=["Speed is too high?", "Speed >= 60?"]),
    dtask("Medium", "The school bell", "The bell rings, the screen shows \u201cThe lesson starts\u201d, and the bell rings again. The subroutine <strong>Bell</strong> is on the right. Use it two times.", BELL, [([], ["Ring ring", "The lesson starts", "Ring ring"])], "Put one subroutine symbol above the output, and one below it.", own=("Bell", out("Ring ring")), start="\n".join(out("The lesson starts")), symbols=("subroutine",)),
    dtask("Challenge", "The water tank", "The subroutine <strong>Fill tank</strong> fills a tank to 20 litres. You type how much water is in the tank. This program fills the tank every time, and that wastes water. Add a decision after the input. Use the subroutine only when there are less than 5 litres. Join the No arrow to the output.", TANK, [([3], [20]), ([5], [5]), ([12], [12])], "The condition is Water < 5. With 5, the tank does not need water.", "Yes goes to the subroutine. No goes straight to the output.", own=("Fill tank", ["Water ← 20"]), start="INPUT Water\nCALL Fill tank\nOUTPUT Water", symbols=("decision",), checks=["decision"], extra=["Water <= 5?"])]},

 {"id": "from-flowchart-to-pseudocode", "lesson": "flowchart-and-pseudocode", "title": "Flowchart and pseudocode",
  "intro": signs("<p><strong>Pseudocode</strong> shows the steps in lines of text. Each symbol becomes one line.</p>"
           + rows(("INPUT Paid", "INPUT Paid"), ("Cost ← 6", "Cost ← 6"), ("Decision", "IF, THEN, ELSE, ENDIF"), ("A question at the end of a loop", "REPEAT, UNTIL"), ("START and STOP", "No line"), heads=("Flowchart", "Pseudocode")) +
           "<p>Put 2 spaces before THEN and ELSE. Put 4 spaces before the steps inside IF and REPEAT.</p>") + pc_pseudo(P_PARCEL, "Pseudocode") + python(PY_PARCEL),
  "terms": terms("Pseudocode", "Assignment", "Selection", "Iteration"),
  "steps": points("Write one line for each symbol, from the top down.", "At a decision, write IF and the condition. Leave out the question mark.", "Write the Yes path under THEN, and the No path under ELSE.", "Write ENDIF where the paths join.", "Does an arrow go back? Write REPEAT where it comes in, and UNTIL with the condition.", "To go the other way, draw one symbol for each line. REPEAT and ENDIF have no symbol."),
  "images": [im("if-in-pseudocode", 610), im("repeat-in-pseudocode", 570)],
  "example": {"title": "a frog in a well", "intro": pc_pseudo(P_FROG, "Pseudocode") + "<p>Each jump takes the frog up 3. Press Play.</p>", "watch": run(chart("A frog in a well", *FROG), {"9": [9], "10": [10]}, "frog", pick="Depth"),
              "explain": points("The two steps under REPEAT are done again and again.", "UNTIL Height >= Depth is the diamond.", "For a depth of 9, the loop stops when Height is 9.", "For a depth of 10, it stops when Height is 12.")},
  "mistakes": [bad("IF Weight > 20?", "Pseudocode has no question mark.", "IF Weight > 20"),
               bad("IF without ENDIF", "The reader cannot see where the paths join.", "Write ENDIF at the end"),
               bad("UNTIL Height < Depth", "The loop stops when UNTIL is true. So this one stops too early.", "UNTIL Height >= Depth")],
  "remember": REM21[5],
  "practice": [
    dtask("Easy", "Dark screen", "Read the pseudocode. Then draw its flowchart.</p>" + pc_pseudo(P_NIGHT, "Pseudocode") + "<p>Test it with 21 and with 20.", NIGHT, [([21], ["Dark screen"]), ([20], ["Light screen"]), ([8], ["Light screen"])], "The line under THEN is the Yes path. The line under ELSE is the No path.", symbols=("terminator", "input", "output", "decision"), checks=["decision"], extra=["Hour > 21?"]),
    dtask("Medium", "A candle", "A candle gets 2 centimetres shorter each hour. Draw the flowchart of this pseudocode.</p>" + pc_pseudo(P_CANDLE, "Pseudocode") + "<p>Test it with 10 and with 7.", CANDLE, [([10], [5]), ([7], [4]), ([2], [1])], "The No arrow goes back to the first step under REPEAT.", "7 centimetres needs 4 hours: 5, 3, 1, -1.", extra=["Length < 0?", "Length ← Length / 2"], **LOOP),
    dtask("Challenge", "Raffle tickets", "A school sells raffle tickets until it has sold 100 or more. Draw the flowchart of this pseudocode.</p>" + pc_pseudo(P_RAFFLE, "Pseudocode") + "<p>The input is inside the loop.", RAFFLE, [([60, 50], [110]), ([100], [100]), ([99, 1], [100])], "The No arrow goes back to INPUT Tickets.", "Sold ← 0 has only one place: before the loop.", extra=["Sold > 100?", "Sold ← Tickets"], **LOOP)]},

 {"id": "plan-a-whole-program", "lesson": "school-trip", "title": "Plan a whole program",
  "intro": "<p>Use the whole life cycle for one problem. Go from the story to the parts, then to a structure diagram, a flowchart and pseudocode.</p>"
           "<p><strong>Problem:</strong> A coach has 50 seats and costs 400 dollars. How many coaches does a school need, and what is the cost?</p>" + pc_pseudo(P_TRIP, "Pseudocode"),
  "steps": points("Analysis: find the inputs, processes and outputs.", "Work out some answers by hand. Use the numbers at the edge, such as 50 and 51.", "Design: draw a structure diagram.", "Draw a flowchart, or write pseudocode.", "Test the design with your numbers."),
  "example": {"title": "school trip", "intro": "<p>Try 50, 51 and 120 students.</p>", "watch": run(chart("School trip", *TRIP), {"50": [50], "51": [51], "120": [120]}, "coaches", pick="Students"),
              "explain": points("The program begins with 0 coaches and adds 1 each time.", "Coaches * 50 is the number of seats.", "50 >= 50 is true, so 50 students need 1 coach.", "50 >= 51 is false, so 51 students need 2 coaches.")},
  "mistakes": [bad("Coaches * 50 > Students", "50 students would get 2 coaches.", "Coaches * 50 >= Students"),
               bad("Students / 50", "51 / 50 is 1.02. You cannot hire a part of a coach.", "Add coaches until there are enough seats"),
               bad("Cost ← Students * 400", "The school pays for coaches, not for students.", "Cost ← Coaches * 400")],
  "remember": REM21[6],
  "practice": [
    ttask("Easy", "Plan the boats", "Some people hire boats on a lake. Finish the structure diagram.", diagram("Boat hire", ["Get the data", ["*Input the people"]], ["Do the sums", ["*Count the boats", "Work out the cost"]], ["Show the results", ["Output the boats", "*Output the cost"]], extra=["Input the cost"]), "The program works out the cost, so it is not an input."),
    dtask("Medium", "Tables for a party", "6 people can sit at one table. Draw the whole program. Type the number of guests. It shows how many tables you need. There is always at least 1 guest.", TABLES, [([12], [2]), ([13], [3]), ([6], [1]), ([1], [1])], "Add tables until there are enough seats.", "12 guests need 2 tables, and 13 guests need 3.", extra=["Tables * 6 > Guests?", "Tables ← Guests / 6"], **LOOP),
    dtask("Challenge", "Boats on the lake", "A boat holds 8 people and costs 30 dollars. Draw the whole program. Type the number of people. Show the number of boats, then the cost. There is always at least 1 person.", BOATS, [([8], [1, 30]), ([9], [2, 60]), ([20], [3, 90]), ([1], [1, 30])], "It works like the school trip, with other numbers.", "Test the edge: 8 and 9 people.", extra=["Boats * 8 > People?", "Cost ← People * 30"], **LOOP)]},
]

if __name__ == "__main__":
    save_notes(1, "Section 1 Notes: Plan the Solution", "The life cycle, decomposition, structure diagrams, all six symbols, subroutines and pseudocode, with worked examples and tasks.", CONCEPTS, FC2)
