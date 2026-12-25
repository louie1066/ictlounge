"""Flowcharts Advanced, Section 3 Standard Methods, lessons 5 to 8: linear search, bubble sort (one pass, then until there are no swaps), quiz and project "Race results".
Key words, Remember boxes, examples, quiz and project were approved by Mark (claude/flowchart-advanced-section3b-proposal.md). Run make_flowchart2_section3.py: it checks these lessons and writes all 8.
Syllabus: Cambridge 0478 for 2026 to 2028, 7.4 (page 26) and PROCEDURE, CALL with no parameters (page 46: procedures are defined at the start of the code).
New: chest_box() puts several lines in one box. swap_sub() is the subroutine Swap. on_board() is a start board with a subroutine."""
import json
import subprocess

from make_flowchart2_section1 import EXAM, pc_pseudo, python, sub   # noqa: F401
from make_flowchart2_section3 import ALT, REM23, T23, beside, chart, choose, count, fill, gap, grow, img, laid_out, learn, loop, out, quiz, remember, rows, run, same, signs, sort, terms_of, trace   # noqa: F401
from make_flowchart_section1 import FC, until
from make_flowchart_section3 import program

T23.update({w: {"word": w, "say": s, "eg": e} for w, s, e in (
    ("Linear search", "Check each element in order, from the first one, until you find the value or reach the end.", "Chest 1, chest 2, chest 3: found!"),
    ("Flag", "A variable that is only TRUE or FALSE. It remembers if something has happened.", "Found ← TRUE"),
    ("Swap", "Two values change places.", "5, 2 becomes 2, 5"),
    ("Pass", "One trip through the array, from the first pair to the last pair.", "4 elements: 3 pairs in one pass"),
    ("Bubble sort", "Compare each pair of neighbours and swap them if the order is wrong. Do passes until there are no swaps.", "5, 2, 8, 4 becomes 2, 4, 5, 8"),
    ("Ascending order", "From the smallest to the largest.", "2, 4, 5, 8"),
    ("Descending order", "From the largest to the smallest.", "8, 5, 4, 2"))})
REM23.update({k: [signs(x) for x in v] for k, v in {
    5: ["Begin at the first element. Stop when you find the value, or when there are no more elements.", "Say \u201cnot here\u201d only after the loop, never inside it."],
    6: ["A swap needs a third variable, Temp. Without it, you lose a value.", "An array with 4 elements has 3 pairs. So the loop goes from 1 to 3."],
    7: ["Set Swapped to FALSE at the start of every pass.", "A pass with no swaps means that the array is in order. Then stop."],
    8: ["Choose the method first: total, count, average, maximum, minimum, search or sort. Then draw.", "Test the first value, the last value, and a value that is not there."],
}.items()})
ALT.update({
    "linear-search-steps": "Five treasure chests with the numbers 1 to 5. You look for the ruby. Chest 1 has a sock: no. Chest 2 has a map: no. Chest 3 has the ruby: yes, so stop. Chests 4 and 5 stay closed.",
    "not-here-after-the-loop": "Two ways to look for the ruby. Wrong: the message is inside the loop, so the screen shows Not here, Not here, 3, Not here, Not here. Right: the message is after the loop, so the screen shows only 3.",
    "swap-with-temp": "Three glasses in a row: Red, Temp and Blue. At the start, Red has milk, Temp is empty and Blue has water. Step 1: the milk goes into Temp. Step 2: the water goes into Red. Step 3: the milk goes into Blue. Now Red has water and Blue has milk.",
    "one-pass-three-pairs": "One pass of a bubble sort on 5, 2, 8, 4. Pair 1: 5 and 2 swap, so the array is 2, 5, 8, 4. Pair 2: 5 and 8 stay. Pair 3: 8 and 4 swap, so the array is 2, 5, 4, 8. The largest value, 8, is now last.",
    "passes-until-no-swaps": "Three passes of a bubble sort. Start: 5, 2, 8, 4. After pass 1: 2, 5, 4, 8, with 2 swaps. After pass 2: 2, 4, 5, 8, with 1 swap. After pass 3: 2, 4, 5, 8, with 0 swaps, so stop.",
    "which-method": "A table of questions and methods. How much altogether? Totalling. How many times? Counting. What is the fair share? Average. Which is the largest or smallest? Maximum or minimum. Where is it? Linear search. Put them in order: bubble sort.",
})


def chest_box(name, code, lines):
    """A chart whose first box after START holds several lines, so a watched search begins quickly. The symbols under it move down to make room."""
    c = laid_out("\n".join([lines[0], *code]))
    done = subprocess.run(["node", "-e", "const F=require('./js/flowchart-core.js'),[c,t]=JSON.parse(process.argv[1]);const b=c.shapes.find(s=>s.text===t[0]),h=F.size(b).h;b.text=t.join('\\n');const d=10*Math.ceil((F.size(b).h-h)/10);"
                           "c.shapes.forEach(s=>{if(s!==b&&s.y>b.y)s.y+=d});console.log(JSON.stringify(c))", json.dumps([c, list(lines)])], cwd=FC.parent.parent, capture_output=True, text=True, check=True)
    return {"name": name, "chart": json.loads(done.stdout)}


def pair(a):      # Temp ← A[Index] and the two moves
    return [f"Temp ← {a}[Index]", f"{a}[Index] ← {a}[Index + 1]", f"{a}[Index + 1] ← Temp"]


def swap_sub(a):
    return {"name": "Swap", "code": "\n".join([*pair(a), "Swapped ← TRUE"])}


def whole(code, own=None):
    """The chart with its subroutine beside it, as js/flowchart-course.js draws it."""
    js = "const C=require('./js/flowchart-course.js');console.log(JSON.stringify(C.chartOf(JSON.parse(process.argv[1]))))"
    return json.loads(subprocess.run(["node", "-e", js, json.dumps({"code": "\n".join(code), "sub": own})], cwd=FC.parent.parent, capture_output=True, text=True, check=True).stdout)


def result(code, ins, own=None):
    """What a program shows: the outputs, or the error, or "for ever"."""
    js = "const F=require('./js/flowchart-core.js'),C=require('./js/flowchart-course.js'),[c,i]=JSON.parse(process.argv[1]);const r=F.finish(C.chartOf(c),i);console.log(JSON.stringify(r.state==='done'&&!r.unused?r.output:r.error?'error':'for ever'))"
    spec = code if isinstance(code, dict) else {"code": "\n".join(code), "sub": own}
    return json.loads(subprocess.run(["node", "-e", js, json.dumps([spec, list(ins)])], cwd=FC.parent.parent, capture_output=True, text=True, check=True).stdout)


def with_sub(task, a):      # a draw task with the subroutine Swap on the board
    task["flow"]["sub"] = swap_sub(a)
    return task


# ---------- The flowcharts ----------
def look(a, n, none, stop=None):
    return ["INPUT Find", "Found ← FALSE", "Index ← 1", *until(stop or f"Found = TRUE OR Index > {n}?", *choose(f"{a}[Index] = Find?", ["OUTPUT Index", "Found ← TRUE"]), "Index ← Index + 1"), *choose("Found = FALSE?", out(none))]


def read(a, n):
    return count(n, f"INPUT {a}[Index]", name="Index")


def show(a, n):
    return count(n, f"OUTPUT {a}[Index]", name="Index")


def one_pass(a, n):
    return count(n, *choose(f"{a}[Index] > {a}[Index + 1]?", pair(a)), name="Index")


def bubble(a, n, sign=">", flag="in"):      # flag: where Swapped ← FALSE is: "in" the loop, or "before" it (a mistake)
    f = ["Swapped ← FALSE"]
    return [*(f if flag == "before" else []), *until("Swapped = FALSE?", *(f if flag == "in" else []), *count(n, *choose(f"{a}[Index] {sign} {a}[Index + 1]?", ["CALL Swap"]), name="Index"))]


THINGS = ["sock", "map", "ruby", "spoon", "coin"]
CHEST = [f'Chest[{k}] ← "{t}"' for k, t in enumerate(THINGS, 1)]
SEARCH = look("Chest", 5, "Not here")
CHESTS = chest_box("Look in the chests", SEARCH, CHEST)
INSIDE = chest_box("The message is in the loop", ["INPUT Find", *count(5, *choose("Chest[Index] = Find?", ["OUTPUT Index"], out("Not here")), name="Index")], CHEST)
NO_END = chest_box("The search with no end", look("Chest", 5, "Not here", "Found = TRUE?"), CHEST)
AND_BUG = look("Chest", 5, "Not here", "Found = TRUE AND Index > 5?")
PETS = ['Pet[1] ← "cat"', 'Pet[2] ← "dog"', 'Pet[3] ← "fish"', *look("Pet", 3, "No")]
HOOKS = [*read("Hook", 4), *look("Hook", 4, "Not here")]
HOOKS_BUG = [x.replace("Index > 4?", "Index > 3?") for x in HOOKS]
SEATS = [*read("Seat", 4), *look("Seat", 4, "No seat")]
SEATS_START = gap(SEATS, [], ["Seat[Index] = Find?", "OUTPUT Index", "Found ← TRUE", "Found = TRUE OR Index > 4?", "Found = FALSE?", 'OUTPUT "No seat"', "STOP"])
_last = [s for s in SEATS_START["shapes"] if s["text"] == "Index ← Index + 1"][-1]["id"]      # the second one belongs to the search, so the learner adds it
SEATS_START["shapes"] = [s for s in SEATS_START["shapes"] if s["id"] != _last]
SEATS_START["lines"] = [x for x in SEATS_START["lines"] if _last not in (x["from"], x["to"])]
SWAP = ["INPUT Red", "INPUT Blue", "Temp ← Red", "Red ← Blue", "Blue ← Temp", "OUTPUT Red", "OUTPUT Blue"]
SWAP_BUG = ["INPUT Red", "INPUT Blue", "Red ← Blue", "Blue ← Red", "OUTPUT Red", "OUTPUT Blue"]
PASS = [*read("Height", 4), *one_pass("Height", 3)]
PASS_BUG = [*read("Height", 4), *one_pass("Height", 4)]
PASS_3 = ["N[1] ← 6", "N[2] ← 9", "N[3] ← 4", *one_pass("N", 2)]
BOXES = [*read("Box", 4), *one_pass("Box", 3), *show("Box", 4)]
BOXES_START = gap(BOXES, [], ["Box[Index] > Box[Index + 1]?", *pair("Box")])
SORT = [*read("Height", 4), *bubble("Height", 3)]
SORT_OUT, SORT_BUG = [*SORT, *show("Height", 4)], [*read("Height", 4), *bubble("Height", 3, flag="before"), *show("Height", 4)]
SORT_3 = ["N[1] ← 4", "N[2] ← 9", "N[3] ← 7", *until("Swapped = FALSE?", "Swapped ← FALSE", *count(2, *choose("N[Index] > N[Index + 1]?", [*pair("N"), "Swapped ← TRUE"]), name="Index"))]
SCORES, SCORES_UP = ([*read("Score", 4), *bubble("Score", 3, sign), *show("Score", 4)] for sign in "<>")
SCORES_START = gap(whole(SCORES_UP, swap_sub("Score")), [], [])
_flag = next(s["id"] for s in SCORES_START["shapes"] if s["text"] == "Swapped ← TRUE")
_into, _after = (next(x for x in SCORES_START["lines"] if x[k] == _flag) for k in ("to", "from"))      # Swap has no Swapped ← TRUE yet: the arrow goes on to its STOP
_into["to"], _into["toSide"] = _after["to"], _after["toSide"]
SCORES_START["lines"].remove(_after)
SCORES_START["shapes"] = [s for s in SCORES_START["shapes"] if s["id"] != _flag]
FACTS = ["INPUT Time[1]", "Total ← Time[1]", "Fastest ← Time[1]", "Slowest ← Time[1]", *count(5, "INPUT Time[Index]", "Total ← Total + Time[Index]", *choose("Time[Index] > Slowest?", ["Slowest ← Time[Index]"]), *choose("Time[Index] < Fastest?", ["Fastest ← Time[Index]"]), name="Index", first=2),
         "Average ← Total / 5", "OUTPUT Fastest", "OUTPUT Slowest", "OUTPUT Average"]
FACTS_START = gap(FACTS, ["Slowest ← Time[1]", "OUTPUT Slowest", "OUTPUT Average"], ["Time[Index] > Slowest?", "Slowest ← Time[Index]", "Average ← Total / 5"])      # a box after a question with two arrows cannot be added, so the No arrow is free
MEDALS = [*read("Time", 5), *bubble("Time", 4), *show("Time", 3)]
MEDALS_BUG = [*read("Time", 5), *bubble("Time", 5, "<"), *show("Time", 3)]
PLACE = [*read("Time", 5), *look("Time", 5, "No runner")]
PLACE_START = gap(PLACE, ["Found ← FALSE", "Found ← TRUE"], ["Found = FALSE?", 'OUTPUT "No runner"'])
QUICK = ["Total ← 0", *count(5, "INPUT Time[Index]", "Total ← Total + Time[Index]", name="Index"), "Average ← Total / 5", "Quick ← 0", *count(5, *choose("Time[Index] < Average?", ["Quick ← Quick + 1"]), name="Index"), "OUTPUT Quick"]
COLD = ["Cold ← 0", *count(4, "INPUT Temp", *choose("Temp < 0?", ["Cold ← Cold + 1"]), name="Day"), "OUTPUT Cold"]
HOT_BUG = ["Highest ← 0", *count(3, "INPUT Temp", *choose("Temp > Highest?", ["Highest ← Temp"]), name="Day"), "OUTPUT Highest"]

P_SEARCH = ["INPUT Find", "Found ← FALSE", "Index ← 1", "REPEAT", "    IF Chest[Index] = Find", "      THEN", "        OUTPUT Index", "        Found ← TRUE", "    ENDIF", "    Index ← Index + 1", "UNTIL Found = TRUE OR Index > 5", "IF Found = FALSE", "  THEN", '    OUTPUT "Not here"', "ENDIF"]
PY_SEARCH = ['chest = ["sock", "map", "ruby",', '         "spoon", "coin"]', "find = input()", "found = False", "i = 0", "while not found and i < 5:", "    if chest[i] == find:", "        print(i + 1)", "        found = True", "    i = i + 1", "if not found:", '    print("Not here")']
P_PASS = ["FOR Index ← 1 TO 3", "    IF Height[Index] > Height[Index + 1]", "      THEN", *["        " + x for x in pair("Height")], "    ENDIF", "NEXT Index"]
P_SWAP = ["PROCEDURE Swap", *["    " + x for x in pair("Height")], "    Swapped ← TRUE", "ENDPROCEDURE"]
P_SORT = ["REPEAT", "    Swapped ← FALSE", "    FOR Index ← 1 TO 3", "        IF Height[Index] > Height[Index + 1]", "          THEN", "            CALL Swap", "        ENDIF", "    NEXT Index", "UNTIL Swapped = FALSE"]
PY_SORT = ["h = [5, 2, 8, 4]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(3):", "        if h[i] > h[i + 1]:", "            temp = h[i]", "            h[i] = h[i + 1]", "            h[i + 1] = temp", "            swapped = True", "print(h)"]

FIND = {t: [t] for t in ("ruby", "sock", "crown")}
LINES = {"5, 2, 8, 4": [5, 2, 8, 4], "8, 5, 4, 2": [8, 5, 4, 2]}
COATS, NAMES = ["red", "blue", "green", "pink"], ["Ana", "Ben", "Sam", "Dee"]
TIMES = [[12, 15, 11, 14, 13], [9, 8, 7, 6, 5], [20, 20, 20, 20, 20], [10, 11, 12, 13, 15]]



MORE = [
 {"id": "linear-search", "title": "Linear Search", "summary": "Look for a value in an array, one element at a time. Stop when you find it, and know what to do when it is not there.", "steps": [
    learn("Which chest has the ruby?",
          "<p>You find 5 treasure chests on a beach. They are all closed. One of them has a ruby.</p>"
          "<p>How do you find it? Open chest 1. No ruby? Open chest 2. Go on like this until you see the ruby.</p>"
          "<p>This is a <strong>linear search</strong>.</p><!--term-->"
          "<p>A computer does the same with an array. It looks at one element at a time.</p>",
          terms=terms_of("Linear search"), image=img("linear-search-steps", 440), cheat=[{"code": "Linear search", "say": "Check each element in order"}]),
    learn("Two reasons to stop",
          "<p>When do you stop opening chests? There are <strong>two</strong> reasons:</p>"
          "<ul><li><strong>You find it.</strong> There is no need to open the others.</li><li><strong>There are no more chests.</strong> Then you know that it is not here.</li></ul>"
          "<p>How does the program remember that it found the ruby? It uses a <strong>flag</strong>.</p><!--term-->"
          "<p>Think of a small flag on a letter box. It is down at the start. It goes up when a letter comes. In this program, Found begins as FALSE. It becomes TRUE when we find the ruby.</p>",
          terms=terms_of("Flag"), cheat=[{"code": "Found ← FALSE", "say": "The flag is down: not found yet"}, {"code": "Found ← TRUE", "say": "The flag is up: found"}]),
    learn("The question at the end of the loop",
          "<p>Both reasons go into one condition. Join them with <strong>OR</strong>, because one reason is enough:</p>"
          "<p><strong>Found = TRUE OR Index > 5?</strong></p>"
          + rows(("Found after chest 3", "TRUE", "4", "TRUE OR FALSE", "Stop"), ("Not found, chest 4 is next", "FALSE", "4", "FALSE OR FALSE", "Go on"), ("Not found, no more chests", "FALSE", "6", "FALSE OR TRUE", "Stop"), heads=("When", "Found", "Index", "The condition", "What next?")) +
          "<p>The last chest is number 5. So when Index is 6, every chest is open.</p>",
          cheat=[{"code": "Found = TRUE OR Index > 5", "say": "Stop: found, or no more elements"}]),
    learn("Watch it run",
          "<p>The first box fills the five chests. Then choose what to find.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the sock needs only one look. The crown is not there, so the program must open all five chests.</p>",
          watch=run(CHESTS, FIND, "chests", pick="Find")),
    learn("The same search in pseudocode",
          "<p>The first box of the flowchart fills the chests. The pseudocode begins after it.</p>" + beside(P_SEARCH, PY_SEARCH) +
          "<ul><li>The question <strong>Chest[Index] = Find</strong> compares one element with the value.</li><li>The output is <strong>Index</strong>, because we want to know <strong>where</strong> it is.</li><li>After the loop, the flag tells us if we need the message.</li></ul>"
          "<p>The array does not have to be in order. A linear search works on any array.</p>",
          chart=CHESTS, cheat=[{"code": "IF Chest[Index] = Find", "say": "Is it this one?"}]),
    learn("The trap: do not say it too soon",
          "<p>This program has a message on the No path, <strong>inside</strong> the loop. Run it.</p><!--flow-->"
          "<p>It says \u201cNot here\u201d four times, but the ruby <strong>is</strong> here! One wrong chest does not mean that there is no ruby. You know it only after the last chest.</p>",
          image=img("not-here-after-the-loop", 440), watch=run(INSIDE, {"ruby": ["ruby"]}, "chests", oops=["ruby"])),
    quiz("The end condition is only Found = TRUE. You look for a crown, and there is no crown. What happens?", ["It stops with an error at Chest[6]", "It shows \u201cNot here\u201d", "It shows 5", "It shows nothing and stops"], 2,
         "The program never finds the crown, so it never stops looking. It goes on to chest 6, but there is no chest 6.", title="Predict, then run", watch=run(NO_END, {"crown": ["crown"]}, stuck=True, wait=True)),
    quiz("Somebody writes Found = TRUE AND Index > 5. You look for the ruby in chest 3. What is different?", ["It opens all 5 chests", "It never finds the ruby", "It stops after chest 1", "It shows the wrong number"], 0,
         "AND needs both reasons. So the search goes on after the ruby, until there are no more chests. And with a crown, it never stops in time."),
    trace("The array holds cat, dog and fish. You type dog. Finish the trace table.", "Find a pet", PETS, ["Find", "Found", "Index", "OUTPUT"], ["dog"],
          "Pet[1] is cat, so go on. Pet[2] is dog, so show 2, and Found is TRUE. Index becomes 3, and then the loop stops.", title="Your turn: trace the search"),
    quiz("A linear search looks for fish in this array: fish, cat, fish, dog. It stops when it finds the value. What does it show?", ["1", "3", "1 and 3", "4"], 3,
         "It begins at the first element, and that is a fish. So it stops at once. It does not look at the other fish."),
    learn("Worked example: draw the search",
          "<p>Draw the search one symbol at a time.</p><p>Press <strong>Next symbol</strong>.</p>",
          grow=grow(CHESTS, "Every flowchart begins with START.", "Fill the array: one thing in each chest.", "What are we looking for?", "We have not found it yet, so the flag is FALSE.", "Begin at the first chest.", "Is it in this chest?", "Yes: show the number of the chest.", "Yes: put the flag up. Now the program remembers it.",
                    "Both paths join here. Get ready for the next chest.", "Is there a reason to stop? No goes back to look in the next chest.", "The loop is finished. Is the flag still down?", "Yes: we looked everywhere, and it is not here.", "The job is finished.")),
    fill("Tap the missing parts. This search looks for a name in an array with 6 names.", ["Found ← [[FALSE]]", "Index ← [[1]]", "REPEAT", "    IF Name[Index] [[=]] Find", "      THEN", "        OUTPUT Index", "        Found ← TRUE", "    ENDIF", "    Index ← Index + 1", "UNTIL Found = TRUE [[OR]] Index > 6"], ["AND", "0", ">"],
         "The flag begins as FALSE and the index begins at 1. One reason is enough to stop, so use OR."),
    loop("Your turn: mend the coat hooks",
         "<p><strong>Story:</strong> 4 coats hang on hooks in a school. You type the colours, and then the colour that you want. The program shows the number of the hook.</p>"
         "<p>Type red, blue, green, pink, and then look for <strong>pink</strong>. The expected result is 4, but the program shows \u201cNot here\u201d.</p>"
         "<ol><li>Run it. What is Index when the loop stops?</li><li>Which hook does the program never check?</li><li>Correct the condition, and test it again.</li></ol>",
         HOOKS, "There are 4 hooks. So the search must also look at hook 4 before it stops.", [([*COATS, "pink"], [4]), ([*COATS, "red"], [1]), ([*COATS, "blue"], [2]), ([*COATS, "gold"], ["Not here"])], start="\n".join(HOOKS_BUG), symbols=("process",), extra=["Found = TRUE OR Index > 3?", "Found = TRUE OR Index > 5?"], scene="hooks",
         done="Now the program checks the last hook too. Always test the last value!"),
    loop("Your turn: find your seat",
         "<p><strong>Story:</strong> 4 people have a ticket for a concert. You type their names. Then somebody comes to the door, and you type this name. The program shows the seat number, or: No seat.</p>"
         "<p>The board asks for the names and sets up the search. Add the rest under the last <strong>Index ← 1</strong>:</p>"
         "<ol><li>Ask if this seat has the right name.</li><li>On the Yes path, show Index. Then put the flag up.</li><li>Add 1 to Index, to go on to the next seat. Both paths meet here, at number 2 from the top.</li><li>Ask if there is a reason to stop. <strong>No</strong> goes back to your first question.</li><li>After the loop, ask if the flag is still down. If it is, show the message.</li><li>End with STOP.</li></ol>"
         "<p>Test it with Ana, Ben, Sam, Dee. Look for Sam, and then for Zoe.</p>",
         SEATS, "It is the same search as the treasure chests, but with 4 places. The message comes after the loop.", [([*NAMES, "Sam"], [3]), ([*NAMES, "Dee"], [4]), ([*NAMES, "Zoe"], ["No seat"]), (["Ben", "Ana", "Ana", "Leo", "Ana"], [2])], start=SEATS_START,
         extra=["Found = TRUE AND Index > 4?", "OUTPUT Seat[Index]", "Found ← FALSE"], scene="seats", done="Your search stops at the right time, and it knows when somebody has no seat."),
    remember(5, "You can now search an array, and say when a value is not there.")]},

 {"id": "bubble-sort-one-pass", "title": "Bubble Sort: Compare and Swap", "summary": "Swap two values without losing one. Then compare every pair of neighbours in an array, from the first pair to the last.", "steps": [
    learn("Two drinks in the wrong glasses",
          "<p>There is milk in the red glass and water in the blue glass. You want them to change places.</p>"
          "<p>You cannot pour the water into the milk! You need a third, <strong>empty</strong> glass.</p><!--term-->"
          "<p>It is the same with variables. The empty glass is a variable for a short time. We call it <strong>Temp</strong>, from the word \u201ctemporary\u201d.</p>",
          terms=terms_of("Swap"), image=img("swap-with-temp", 560), cheat=[{"code": "Temp", "say": "Keeps one value safe during a swap"}]),
    learn("Watch the swap",
          "<p>A variable holds only one value. A new value pushes the old one out. So keep the first value safe in Temp.</p><!--flow-->"
          "<p><strong>What to notice:</strong> after the second step, Red and Blue both hold water. But the milk is not lost. It is in Temp.</p>",
          watch=run(chart("Swap two drinks", *SWAP), {"milk, water": ["milk", "water"], "tea, cola": ["tea", "cola"]}, "glasses", pick="Drinks"),
          cheat=[{"code": "Temp ← Red", "say": "1. Keep the first value"}, {"code": "Red ← Blue", "say": "2. Move the second value"}, {"code": "Blue ← Temp", "say": "3. Put the first value back"}]),
    quiz("This program has no Temp. You type milk, and then water. What are the two outputs?", ["water, water", "water, milk", "milk, water", "milk, milk"], 1,
         "Red \u2190 Blue pushes the milk out. Nobody kept it, so it is gone. Then Blue gets the water back from Red.", title="Predict, then run", watch=run(chart("A swap with no Temp", *SWAP_BUG), {"Run": ["milk", "water"]}, "glasses", oops=["Run"], wait=True)),
    learn("Penguins in a line",
          "<p>Four penguins want a photo. The shortest must stand first, and the tallest last. Their heights are 5, 2, 8 and 4.</p>"
          "<p>A computer cannot look at the whole line. It compares only <strong>two neighbours</strong> at a time:</p>"
          "<ul><li>Is the first one taller? They are in the wrong order, so swap them.</li><li>If not, leave them.</li></ul>"
          "<p>Then it goes on to the next pair. From the first pair to the last pair is one <strong>pass</strong>.</p><!--term-->",
          terms=terms_of("Pass"), image=img("one-pass-three-pairs", 560), cheat=[{"code": "Pass", "say": "Compare every pair once"}]),
    learn("Index and Index + 1",
          "<p>How do you write \u201cthis one and its neighbour\u201d? You know the way from the lesson on arrays:</p>"
          + rows(("1", "Height[1]", "Height[2]"), ("2", "Height[2]", "Height[3]"), ("3", "Height[3]", "Height[4]"), heads=("Index", "Height[Index]", "Height[Index + 1]")) +
          "<p>4 penguins make only <strong>3 pairs</strong>. So the loop goes from 1 to 3, not from 1 to 4.</p>",
          cheat=[{"code": "Height[Index] > Height[Index + 1]", "say": "Is this one larger than its neighbour?"}]),
    learn("Watch one pass",
          "<p>First, the heights go into the array. Then the pass begins. The red lines show the pair.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the tallest penguin moves to the end. It is like a bubble that goes up in water. But the line is not in order yet.</p>",
          watch=run(chart("One pass", *PASS), LINES, "penguins", pick="Line")),
    learn("The same pass in pseudocode",
          "<p>The three lines of the swap are on the Yes path.</p>" + beside(["FOR Index ← 1 TO 4", "    INPUT Height[Index]", "NEXT Index", *P_PASS]) +
          "<p>Say the swap in words: \u201cKeep this one in Temp. Move the neighbour here. Put Temp in the place of the neighbour.\u201d</p>",
          chart=chart("One pass", *PASS)),
    quiz("Somebody writes FOR Index \u2190 1 TO 4 for the pass. There are 4 penguins. What happens?", ["It stops with an error at Height[5]", "It works in the same way", "It sorts the whole line", "It compares only 2 pairs"], 3,
         "When Index is 4, the neighbour is Height[4 + 1]. There is no penguin 5.", title="Predict, then run", watch=run(chart("One pass, with an error", *PASS_BUG), {"5, 2, 8, 4": [5, 2, 8, 4]}, stuck=True, wait=True)),
    quiz("An array holds 9, 3, 7. What does it hold after one pass?", ["3, 7, 9", "3, 9, 7", "7, 3, 9", "9, 7, 3"], 2,
         "9 > 3, so swap: 3, 9, 7. Then 9 > 7, so swap: 3, 7, 9."),
    trace("N holds 6, 9 and 4. Do one pass, and finish the trace table.", "One pass, 3 numbers", PASS_3, ["N[1]", "N[2]", "N[3]", "Index", "Temp"], [],
          "6 > 9 is false, so there is no swap. 9 > 4 is true. Temp keeps 9, then N[2] is 4 and N[3] is 9.", title="Your turn: trace one pass"),
    fill("Tap the missing parts. This is a pass for an array with 10 marks.", ["FOR Index ← 1 TO [[9]]", "    IF Mark[Index] > Mark[Index + 1]", "      THEN", "        [[Temp]] ← Mark[Index]", "        Mark[Index] ← Mark[Index + 1]", "        Mark[Index + 1] [[←]] Temp", "    ENDIF", "NEXT [[Index]]"], ["10", "11", "="],
         "10 marks make 9 pairs. Temp keeps the first value safe, and then it goes into the second place."),
    program("Your turn: mend the swap",
         "<p><strong>Story:</strong> The red glass and the blue glass must change drinks. For milk and water, the program must show water, and then milk. But the milk is gone!</p>"
         "<ol><li>Add the variable <strong>Temp</strong> at the right place.</li><li>Correct the box that puts the first drink into Blue.</li><li>Test it again.</li></ol>",
         SWAP, "Keep the first drink safe before you change Red. Then take it from Temp, not from Red.", [(["milk", "water"], ["water", "milk"]), (["tea", "cola"], ["cola", "tea"]), ([5, 2], [2, 5])], start="\n".join(SWAP_BUG), asks=False, symbols=("process",), extra=["Blue ← Red", "Temp ← Blue"], scene="glasses",
         done="Temp keeps the first value safe, so nothing is lost."),
    loop("Your turn: one pass with boxes",
         "<p><strong>Story:</strong> A robot puts 4 boxes in a row. It does one pass, so the heaviest box goes to the end. Then it shows the row.</p>"
         "<p>The board has the loops, but the pass is empty. Finish it:</p>"
         "<ol><li>Tap the question <strong>Index <= 3?</strong> and add the next question. Is this box heavier than its neighbour?</li><li>On the Yes path, do the three steps of the swap.</li><li>Join both paths to <strong>Index ← Index + 1</strong>. There are three of them, so choose number 2 from the top.</li></ol>"
         "<p>Test it with 6, 3, 7, 1. The row must be 3, 6, 1, 7.</p>",
         BOXES, "First Temp ← Box[Index]. Then move the neighbour. Then use Temp.", [([6, 3, 7, 1], [3, 6, 1, 7]), ([9, 8, 7, 6], [8, 7, 6, 9]), ([1, 2, 3, 4], [1, 2, 3, 4])], start=BOXES_START, symbols=("process", "decision"), extra=["Box[Index] < Box[Index + 1]?", "Box[Index] ← Temp"],
         done="After one pass, the heaviest box is always last."),
    remember(6, "You can now swap two values, and do one full pass.")]},

 {"id": "bubble-sort-passes", "title": "Bubble Sort: Until There Are No Swaps", "summary": "Do pass after pass until the array is in order, and use a flag to know when to stop.", "steps": [
    learn("One pass is not enough",
          "<p>After one pass, the penguins stand like this: 2, 5, 4, 8. The tallest is in the right place, but 5 and 4 are not.</p>"
          "<p>So do another pass. And another one, if you need it. This method is the <strong>bubble sort</strong>.</p><!--term-->",
          terms=terms_of("Bubble sort"), image=img("passes-until-no-swaps", 520), cheat=[{"code": "Bubble sort", "say": "Passes until there are no swaps"}]),
    learn("How do you know that it is finished?",
          "<p>You can see that 2, 4, 5, 8 is in order. The computer cannot see it. But it can remember if it did a swap.</p>"
          "<ul><li><strong>There was a swap:</strong> maybe the array is not in order yet. Do another pass.</li><li><strong>There were no swaps:</strong> every pair is fine, so the whole array is in order. Stop!</li></ul>"
          "<p>This is a job for a <strong>flag</strong>, and we call it Swapped:</p>"
          "<ol><li>Before each pass, set Swapped to FALSE.</li><li>In each swap, set Swapped to TRUE.</li><li>After the pass, look at the flag.</li></ol>",
          cheat=[{"code": "Swapped ← FALSE", "say": "At the start of every pass"}, {"code": "Swapped ← TRUE", "say": "In every swap"}]),
    learn("Swap is a subroutine",
          "<p>The whole sort is long. So the swap gets its own flowchart, a <strong>subroutine</strong>. You use its name in the main flowchart, in the box with double lines.</p>"
          "<p>When the program comes to <strong>Swap</strong>, it jumps to the other flowchart. It does the four steps there. At STOP it comes back, and goes on.</p><!--flow-->"
          "<p>Find the two loops. The small loop does one pass. The big loop does it again and again.</p>",
          chart=sub(chart("Bubble sort", *SORT), "Swap", *swap_sub("Height")["code"].split("\n"))),
    learn("Watch the whole sort",
          "<p>Try both lines. The second line is already in order.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 5, 2, 8, 4 is in order after pass 2. But pass 2 had a swap. So the program needs pass 3 to be sure.</p>",
          watch=sub(run(chart("Bubble sort", *SORT), {"5, 2, 8, 4": [5, 2, 8, 4], "2, 4, 5, 8": [2, 4, 5, 8]}, "penguins", pick="Line"), "Swap", *swap_sub("Height")["code"].split("\n"))),
    learn("The bubble sort in pseudocode",
          "<p>In pseudocode, a subroutine like this is a <strong>procedure</strong>. Write it at the start of the code. Use it with <strong>CALL</strong>.</p>"
          + pc_pseudo(P_SWAP, "The subroutine") + pc_pseudo(P_SORT, "The bubble sort") + python(PY_SORT) +
          "<p>The array is full before this part begins. Look at the two loops:</p>"
          "<ul><li><strong>FOR</strong> does one pass. We know that there are 3 pairs.</li><li><strong>REPEAT</strong> does the passes. We do not know how many we need.</li></ul>",
          cheat=[{"code": "PROCEDURE Swap ... ENDPROCEDURE", "say": "The steps of the subroutine"}, {"code": "CALL Swap", "say": "Use the subroutine"}]),
    quiz("The line is 2, 4, 5, 8. How many passes does the bubble sort do?", ["1", "0", "3", "4"], 2,
         "It must do one pass to look at the pairs. There are no swaps, so it stops."),
    quiz("The line is 8, 5, 4, 2, the worst order. The tallest needs one pass to go to the end. How many passes are there in total?", ["4", "3", "2", "1"], 0,
         "Pass 1 gives 5, 4, 2, 8. Pass 2 gives 4, 2, 5, 8. Pass 3 gives 2, 4, 5, 8. Pass 4 has no swaps, so it stops."),
    learn("Up or down?",
          "<p>So far, the smallest value comes first. This is <strong>ascending order</strong>, like stairs that go up.</p><!--term-->"
          "<p>For a table of high scores, you want the largest value first. This is <strong>descending order</strong>.</p><!--term-->"
          "<p>You change only <strong>one sign</strong>:</p>"
          + rows(("Ascending", "Height[Index] > Height[Index + 1]", "2, 4, 5, 8"), ("Descending", "Height[Index] < Height[Index + 1]", "8, 5, 4, 2"), heads=("Order", "Swap when", "Result")),
          terms=terms_of("Ascending order", "Descending order"), cheat=[{"code": ">", "say": "Ascending: swap if the first is larger"}, {"code": "<", "say": "Descending: swap if the first is smaller"}]),
    quiz("Somebody writes >= in place of >. The numbers are 4, 4, 2 and 1. What happens?", ["The sort never stops", "The sort works, but in descending order", "It stops with an error", "It is faster"], 3,
         "4 >= 4 is true, so the program swaps two equal values. It does this in every pass, for ever. Use > here."),
    trace("N holds 4, 9 and 7. The swap is inside the loop here. Finish the trace table.", "Sort 3 numbers", SORT_3, ["N[1]", "N[2]", "N[3]", "Swapped", "Index", "Temp"], [],
          "Pass 1 swaps 9 and 7, so Swapped is TRUE. Pass 2 has no swaps, so Swapped stays FALSE and the sort stops.", title="Your turn: trace the sort", given=2),
    fill("Tap the missing parts. This sorts 8 prices in ascending order.", ["REPEAT", "    Swapped ← [[FALSE]]", "    FOR Index ← 1 TO [[7]]", "        IF Price[Index] [[>]] Price[Index + 1]", "          THEN", "            [[CALL]] Swap", "        ENDIF", "    NEXT Index", "UNTIL Swapped = FALSE"], ["8", "<", "TRUE"],
         "8 prices make 7 pairs. Set the flag to FALSE before each pass."),
    with_sub(loop("Your turn: the sort that never stops",
         "<p>These penguins are tired. The sort goes on and on! With 5, 2, 8, 4 it never comes to STOP.</p>"
         "<p>Look at <strong>Swapped ← FALSE</strong>. It is before the big loop. So after the first swap, the flag is TRUE for ever.</p>"
         "<ol><li>Find the last question, <strong>Swapped = FALSE?</strong> Its No arrow goes back.</li><li>Tap the question and delete its No arrow.</li><li>Tap the question again. Use \u201cJoin an arrow to\u201d and choose <strong>Swapped ← FALSE</strong>.</li><li>Test it.</li></ol>",
         SORT_OUT, "The No arrow must go back to Swapped ← FALSE. Then every pass begins with the flag down.", [([5, 2, 8, 4], [2, 4, 5, 8]), ([8, 5, 4, 2], [2, 4, 5, 8]), ([2, 4, 5, 8], [2, 4, 5, 8]), ([4, 4, 2, 1], [1, 2, 4, 4])], start="\n".join(SORT_BUG), symbols=("process",), extra=["Swapped ← TRUE"], scene="penguins",
         done="Now each pass begins with the flag down. The penguins can have their photo!"), "Height"),
    with_sub(loop("Your turn: the high score table",
         "<p><strong>Story:</strong> 4 friends play a game. The table must show the <strong>highest score first</strong>.</p>"
         "<p>The board has a bubble sort, but it is not ready. Two things are missing:</p>"
         "<ol><li>The sort goes up, not down. Which sign must change?</li><li>The subroutine <strong>Swap</strong> does not put the flag up. Tap its last box and add a process.</li></ol>"
         "<p>Test it with 30, 70, 50, 90. The table must be 90, 70, 50, 30.</p>",
         SCORES, "For descending order, swap when the first score is smaller. And each swap must set Swapped to TRUE.", [([30, 70, 50, 90], [90, 70, 50, 30]), ([10, 10, 40, 20], [40, 20, 10, 10]), ([4, 3, 2, 1], [4, 3, 2, 1])], start=SCORES_START, symbols=("process",), extra=["Score[Index] > Score[Index + 1]?", "Swapped ← TRUE"], scene="scores",
         done="The best player is at the top of the table."), "Score"),
    remember(7, "You can now sort a whole array, up or down.")]},

 {"id": "race-results", "title": "Quiz and Project: Race Results", "summary": "Answer 8 questions. Then make the results screen for a race: the facts, the medals and a search for your place.", "steps": [
    learn("Section 3 review",
          "<p>You know all the standard methods now. Each method answers a different question:</p>"
          "<ul><li>First, answer 8 questions.</li><li>Then do the project: a results screen for sports day.</li></ul>"
          "<p>If you get stuck, go back to the lesson and come again.</p>", image=img("which-method", 520)),
    quiz("You type -2, 5, 0 and -1. What does this flowchart show?", ["2", "3", "-3", "4"], 1, "It counts the temperatures under 0. Only -2 and -1 are under 0. 0 is not.", title="Question 1 of 8", chart=chart("Count something", *COLD)),
    quiz("A program finds an average. -1 is the stop value. You type 6, 10, 8 and -1. What is the average?", ["8", "5.75", "24", "6"], 3, "The total is 24 and the count is 3. The stop value is not part of the data. 24 / 3 is 8.", title="Question 2 of 8"),
    quiz("You type -6, -3 and -9. What does this flowchart show?", ["0", "-3", "-9", "-6"], 0, "Highest begins at 0, and no number is higher than 0. So it stays 0. This is an error: the right answer is -3.", title="Question 3 of 8", chart=chart("The highest?", *HOT_BUG)),
    quiz("The array Num holds 4, 7, 2, 7, 9. A linear search looks for 7. It stops when it finds the value, and shows the index. What is shown?", ["2", "4", "7", "3"], 2, "Num[1] is 4 and Num[2] is 7. The search stops there, so it never sees the second 7.", title="Question 4 of 8"),
    quiz("When does a linear search know that a value is not in the array?", ["After it checks the last element", "After it checks the first element", "When it finds a larger value", "When two elements are the same"], 1, "The value can be in any place. So the search must check them all.", title="Question 5 of 8"),
    quiz("An array holds 7, 3, 5, 1. What does it hold after one pass of a bubble sort (ascending)?", ["3, 5, 1, 7", "1, 3, 5, 7", "3, 7, 5, 1", "7, 5, 3, 1"], 3, "7 swaps with 3, then with 5, then with 1. The largest value goes to the end, but the array is not in order yet.", title="Question 6 of 8"),
    fill("This search looks at 6 rooms. Tap the missing parts.", ["Found ← [[FALSE]]", "Index ← 1", "REPEAT", "    IF Room[Index] [[=]] Find", "      THEN", "        Found ← [[TRUE]]", "    ENDIF", "    Index ← Index + [[1]]", "UNTIL Found = TRUE OR Index > 6"], ["0", ">"], "The flag begins as FALSE. It becomes TRUE when the room is the right one.", title="Question 7 of 8: fill in the blanks"),
    fill("This bubble sort puts 6 ages in ascending order. Tap the missing parts.", ["REPEAT", "    Swapped ← [[FALSE]]", "    FOR Index ← 1 TO [[5]]", "        IF Age[Index] [[>]] Age[Index + 1]", "          THEN", "            CALL Swap", "        ENDIF", "    NEXT Index", "UNTIL Swapped = FALSE"], ["TRUE", "6", "<"], "6 ages make 5 pairs. Swap when the first one is larger.", title="Question 8 of 8: fill in the blanks"),
    learn("Project: race results",
          "<p>It is sports day. Five runners finish a race. You make the program for the results screen. The <strong>lowest</strong> time wins.</p>"
          + rows(("1. Facts", "Show the fastest time, the slowest time and the average", "Total, average, maximum, minimum"), ("2. Medals", "Put the times in order. Show the three medal times", "Bubble sort"), ("3. Your place", "Type your time. Show your place", "Linear search"), heads=("Part", "What it does", "Methods")) +
          "<p>The times are 12, 15, 11, 14 and 13 seconds. Before you begin, work out the expected results by hand.</p>", project=True),
    loop("Part 1: the facts",
         "<p>The program must show the fastest time, the slowest time and the average, in this order.</p>"
         "<p>The board finds only the fastest. Runner 1 is before the loop. Runners 2 to 5 are in the loop. Add the rest:</p>"
         "<ol><li>Give <strong>Slowest</strong> its first value, after Fastest.</li><li>Tap <strong>Total ← Total + Time[Index]</strong>. Ask if this time is slower than the slowest so far.</li><li>If it is, store it. Join both paths to the question about Fastest.</li><li>Tap <strong>Index <= 5?</strong> and add the average on the No path. Join it to <strong>OUTPUT Fastest</strong>.</li><li>Show the slowest time, and then the average.</li></ol>"
         "<p>For 12, 15, 11, 14, 13 the answers must be 11, 15, 13.</p>",
         FACTS, "Slowest begins with Time[1], like Fastest. A slower time is a larger number. Divide the total by 5.", [(TIMES[0], [11, 15, 13]), (TIMES[1], [5, 9, 7]), (TIMES[2], [20, 20, 20]), (TIMES[3], [10, 15, "12.2"])], start=FACTS_START, symbols=("process", "decision", "output"), extra=["Slowest ← 0", "Average ← Total / Index", "Time[Index] < Slowest?"], scene="race",
         done="Three facts from one loop. The first part of the screen is ready!", project=True),
    with_sub(loop("Part 2: the medals",
         "<p>Now sort the times in ascending order. Then the first three times win gold, silver and bronze.</p>"
         "<p>This bubble sort has <strong>two</strong> errors. For 12, 15, 11, 14, 13 it must show 11, 12, 13.</p>"
         "<ol><li>Run it. Which element does it look for, and is it there?</li><li>5 runners make how many pairs? Correct the loop.</li><li>Test it again. Who gets the gold medal now? Correct the sign.</li></ol>",
         MEDALS, "5 runners make 4 pairs. And for ascending order, swap when the first time is larger.", [(TIMES[0], [11, 12, 13]), (TIMES[1], [5, 6, 7]), (TIMES[2], [20, 20, 20]), (TIMES[3], [10, 11, 12])], start="\n".join(MEDALS_BUG), symbols=("process",), extra=["Index <= 5?", "Time[Index] < Time[Index + 1]?"], scene="race",
         done="Look at the sorted array: the fastest time is first, and the slowest is last. After a sort, you get the minimum and the maximum for free!", project=True), "Time"),
    loop("Part 3: your place",
         "<p>The runners want to find their place. The times are now in order, so the index is the place!</p>"
         "<p>Type the five sorted times, and then the time of one runner. The program shows the place, or: No runner.</p>"
         "<p>The search has no flag and no message yet. Add them:</p>"
         "<ol><li>Set the flag to FALSE before the search.</li><li>Put the flag up after OUTPUT Index.</li><li>Tap the question <strong>Found = TRUE OR Index > 5?</strong> Add the next question. Is the flag still down?</li><li>If it is, show the message. Join both paths to STOP.</li></ol>"
         "<p>For 11, 12, 13, 14, 15, look for 14. The place must be 4.</p>",
         PLACE, "The flag is Found. After the loop, Found = FALSE means that nobody has this time.", [([11, 12, 13, 14, 15, 14], [4]), ([11, 12, 13, 14, 15, 11], [1]), ([11, 12, 13, 14, 15, 15], [5]), ([11, 12, 13, 14, 15, 10], ["No runner"]), ([11, 12, 12, 14, 15, 12], [2])], start=PLACE_START, symbols=("process", "decision", "output"),
         extra=["Found = TRUE?", "OUTPUT Time[Index]"], scene="race", done="The results screen is finished. You used every standard method in one project!", project=True),
    loop("Bonus, if you like: quick runners",
         "<p>You can skip this one. How many runners are <strong>faster than the average</strong>?</p>"
         "<p>The board fills the array and works out the average. Add a counter and a second loop. Then show the count.</p>"
         "<p>For 12, 15, 11, 14, 13 the answer must be 2.</p>",
         QUICK, "Quick begins at 0. The second loop goes from 1 to 5. A faster time is a smaller number.", [(TIMES[0], [2]), (TIMES[2], [0]), (TIMES[3], [3])], start="@QUICK", extra=["Time[Index] > Average?", "Quick ← 1"], done="You needed the array here, because you know the average only at the end.", project=True, optional=True),
    remember(8, "You can now total, count, find an average, find the maximum and minimum, search and sort.")]},
]
_quick = laid_out("\n".join(QUICK))      # the bonus board: everything up to the average
_top = next(s["y"] for s in _quick["shapes"] if s["text"].startswith("Average ←"))
_keep = {s["id"] for s in _quick["shapes"] if s["y"] <= _top}
next(s for s in MORE[3]["steps"] if s.get("flow", {}).get("start") == "@QUICK")["flow"]["start"] = {**_quick, "shapes": [s for s in _quick["shapes"] if s["id"] in _keep], "lines": [x for x in _quick["lines"] if x["from"] in _keep and x["to"] in _keep]}


def prove():
    """Every result that the lessons state, run in the flowchart engine. The Python versions show the same."""
    for x, y in (("ruby", "3"), ("sock", "1"), ("coin", "5"), ("crown", "Not here")):
        assert result(CHESTS, [x]) == result([*CHEST, *SEARCH], [x]) == [y], x
    assert result(INSIDE, ["ruby"]) == ["Not here", "Not here", "3", "Not here", "Not here"] and result(NO_END, ["crown"]) == "error"
    assert result([*CHEST, *AND_BUG], ["ruby"]) == ["3"] and result([*CHEST, *AND_BUG], ["crown"]) == "error"
    assert result(HOOKS_BUG, [*COATS, "pink"]) == ["Not here"] and result(PETS, ["dog"]) == ["2"]
    same(PY_SEARCH, [*CHEST, *SEARCH], ["ruby"], ["sock"], ["coin"])
    assert result(SWAP_BUG, ["milk", "water"]) == ["water", "water"] and result(PASS_BUG, [5, 2, 8, 4]) == "error"
    one = [*read("Height", 4), *one_pass("Height", 3), *show("Height", 4)]
    assert result(one, [5, 2, 8, 4]) == ["2", "5", "4", "8"] and result(one, [8, 5, 4, 2]) == ["5", "4", "2", "8"]
    h = swap_sub("Height")
    for ins in ([5, 2, 8, 4], [8, 5, 4, 2], [2, 4, 5, 8], [4, 4, 2, 1]):
        assert result(SORT_OUT, ins, h) == [str(v) for v in sorted(ins)]
    assert result(SORT_BUG, [5, 2, 8, 4], h) == "for ever" and result([*read("Height", 4), *bubble("Height", 3, ">=")], [4, 4, 2, 1], h) == "for ever"
    shown = subprocess.run(["python3", "-c", "\n".join(PY_SORT)], capture_output=True, text=True, check=True).stdout.strip()
    assert shown == "[2, 4, 5, 8]"
    assert result(COLD, [-2, 5, 0, -1]) == ["2"] and result(HOT_BUG, [-6, -3, -9]) == ["0"]
    t = swap_sub("Time")
    fixed = [([*read("Time", 5), *bubble("Time", n, s), *show("Time", 3)]) for n, s in ((5, ">"), (4, "<"))]      # one repair alone is not enough
    assert result(MEDALS_BUG, TIMES[0], t) == "error" and result(fixed[0], TIMES[0], t) == "error" and result(fixed[1], TIMES[0], t) == ["15", "14", "13"]
    for a, b in ((P_SEARCH, SEARCH), (P_PASS, one_pass("Height", 3)), (P_SORT, bubble("Height", 3))):      # the pseudocode and the flowchart are the same program
        x, y = (laid_out("\n".join(c)) for c in (a, b))
        assert [s["text"].rstrip("?") for s in x["shapes"]] == [s["text"].rstrip("?") for s in y["shapes"]] and len(x["lines"]) == len(y["lines"]), a
