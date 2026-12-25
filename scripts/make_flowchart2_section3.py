"""Builds content/flowchart-course-2/section-3.json (Flowcharts Advanced, Section 3 Standard Methods). Run: python3 scripts/make_flowchart2_section3.py
Lessons 1 to 4 are here. Lessons 5 to 8 are in make_flowchart2_section3b.py, and this script puts them all in one file. Key words, Remember boxes and examples were approved by Mark (claude/flowchart-advanced-section3a-proposal.md).
Pictures: node scripts/make_flowchart2_diagrams.js. Tests: node scripts/test_flowchart_course.js. Syllabus: Cambridge 0478 for 2026 to 2028, 7.4 (page 26), 8.1.4(d) (page 27), 8.2 (page 29), arrays in pseudocode (page 38).
Arrays begin at index 1, as in the syllabus. Python begins at 0, and lesson 4 says so.
Wording: for a 13-year-old, one idea in each sentence, and nothing that only Flowcharts Basic explains."""
import re

from make_flowchart2_section1 import ALT, FC2, beside, chart, choose, fill, grow, img, laid_out, learn, loop, out, quiz, rows, run, same, save, signs, sort, true_false
from make_flowchart_section4 import trace

T23 = {w: {"word": w, "say": s, "eg": e} for w, s, e in (
    ("Totalling", "Adding each new value to a running total.", "Total ← Total + Bottles"),
    ("Counting", "Adding 1 each time something happens.", "GoodDays ← GoodDays + 1"),
    ("Average", "The total divided by how many values there are.", "24 / 4 = 6"),
    ("Stop value", "A special value that ends the input. It is not part of the data.", "Type -1 to stop"),
    ("Maximum", "The largest value.", "-5, -2, -8: the maximum is -2"),
    ("Minimum", "The smallest value.", "-5, -2, -8: the minimum is -8"),
    ("Array", "A list of values with one name. All the values have the same data type.", "Score holds 4, 8, 6, 10"),
    ("Element", "One value in an array.", "Score[2] is 8"),
    ("Index", "The number that shows the position of an element.", "The 2 in Score[2]"))}
REM23 = {k: [signs(x) for x in v] for k, v in {
    1: ["Totalling adds the value. Counting adds 1.", "Set the total and the counter to 0 before the loop."],
    2: ["Average = total / how many values. Divide after the loop.", "Never divide by 0. Check that the count is more than 0."],
    3: ["Start the maximum and the minimum with the first value, not with 0.", "Test with negative numbers."],
    4: ["The index is the position. The element is the value.", "Use a loop variable as the index to go through the whole array."],
}.items()}
ALT.update({
    "totalling-or-counting": "Two cards. Totalling, Total \u2190 Total + Bottles: add the value. 0 + 12 = 12, 12 + 20 = 32, 32 + 25 = 57. Counting, GoodDays \u2190 GoodDays + 1: add 1. 12 is not a good day. 20 is a good day, so 0 + 1 = 1. 25 is a good day, so 1 + 1 = 2.",
    "average-is-fair-sharing": "Four piles of marbles: 3, 7, 5 and 9. 3 + 7 + 5 + 9 = 24, and 24 / 4 = 6. After fair sharing there are four piles of 6 marbles.",
    "stop-value": "Four boxes: 4, 5, 3 and -1. The first three boxes are the data. The total is 12 and the count is 3. The last box, -1, is the stop value: do not add it or count it. 12 / 3 = 4.",
    "highest-so-far": "A table with the columns Temp, Is it higher? and Highest. -3 is the first value, so Highest is -3. 2 > -3 is true, so Highest is 2. -7 > 2 is false, so Highest stays 2. 1 > 2 is false, so Highest stays 2.",
    "start-with-the-first-value": "Two trace tables for the temperatures -5, -2, -8 and -4. Start with 0: Highest stays 0 in every row and the program shows 0, but nobody typed 0. Start with the first value: Highest is -5, then -2, and the program shows -2. That is right.",
    "array-parts": "The array Score as a row of four boxes: 4, 8, 6 and 10. Above the boxes are the indexes 1, 2, 3 and 4, with the label: Index, the position. The second box has the label: Element, one value. Score[2] is 8.",
})


def remember(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM23[n])


def terms_of(*names):
    return [T23[n] for n in names]


def gap(code, gone, cut=()):
    """The finished chart without some boxes, so there is room for them on the board. The arrow into a box of gone goes on to the next symbol. A box of cut leaves an open end: no arrow goes on.
    (On the board, a box that is added after a decision with two arrows goes on the No path. So the learner adds the decision to an open end, and both its arrows are free.)"""
    c = code if isinstance(code, dict) else laid_out("\n".join(code))
    ids = {t: next(s["id"] for s in c["shapes"] if s["text"] == t) for t in (*gone, *cut)}
    for t in gone:
        after = next(x for x in c["lines"] if x["from"] == ids[t])
        for x in c["lines"]:
            if x["to"] == ids[t]:
                x["to"], x["toSide"] = after["to"], after["toSide"]
        c["lines"].remove(after)
    out_ = set(ids.values())
    c["shapes"] = [x for x in c["shapes"] if x["id"] not in out_]
    c["lines"] = [x for x in c["lines"] if x["from"] not in out_ and x["to"] not in out_]
    return c


def count(last, *steps, name="Count", first=1):
    return [f"FOR {name} ← {first} TO {last}", *steps, f"NEXT {name}"]


# ---------- The flowcharts ----------
def bottles(days, *show):
    return ["Total ← 0", "GoodDays ← 0", *count(days, "INPUT Bottles", "Total ← Total + Bottles", *choose("Bottles >= 20?", ["GoodDays ← GoodDays + 1"]), name="Day"), *show]


BOTTLES = bottles(5, "OUTPUT Total", "OUTPUT GoodDays")
BOTTLES_3 = bottles(3, "OUTPUT Total", "OUTPUT GoodDays")
BOTTLES_BUG = bottles(5, "OUTPUT Total", "OUTPUT Day")
PUPILS = ["Late ← 0", *count(4, "INPUT Minutes", *choose("Minutes > 0?", ["Late ← Late + 1"])), "OUTPUT Late"]
RAIN = ["Total ← 0", "DryDays ← 0", *count(4, "INPUT Rain", "Total ← Total + Rain", *choose("Rain = 0?", ["DryDays ← DryDays + 1"]), name="Day"), "OUTPUT Total", "OUTPUT DryDays"]
RAIN_START = gap(RAIN, ["DryDays ← 0", "OUTPUT DryDays"], ["Rain = 0?", "DryDays ← DryDays + 1"])


def marbles(by):
    return ["Total ← 0", *count(4, "INPUT Marbles", "Total ← Total + Marbles"), f"Average ← Total / {by}", "OUTPUT Average"]


MARBLES, MARBLES_BUG = marbles("4"), marbles("Count")
JUMPS = ["Total ← 0", *count(3, "INPUT Jump", "Total ← Total + Jump"), "Average ← Total / 3", "OUTPUT Average"]
JUMPS_BUG = ["Total ← 0", *count(3, "INPUT Jump", "Total ← Total + Jump"), "Average ← Total / Count", "OUTPUT Average"]


def average(v, stop):
    return ["Total ← 0", "Count ← 0", "Average ← 0", f"INPUT {v}", f"WHILE {v} <> {stop}? DO", f"Total ← Total + {v}", "Count ← Count + 1", f"INPUT {v}", "ENDWHILE", *choose("Count > 0?", ["Average ← Total / Count"]), "OUTPUT Average"]


FILM, WALK = average("Stars", "-1"), average("Km", "0")
FILM_BUG = ["Total ← 0", "Count ← 0", "INPUT Stars", "WHILE Stars <> -1? DO", "Total ← Total + Stars", "Count ← Count + 1", "INPUT Stars", "ENDWHILE", "Average ← Total / Count", "OUTPUT Average"]
WALK_START = gap(WALK, ["Count ← 0", "Average ← 0", "Count ← Count + 1"], ["Count > 0?", "Average ← Total / Count", "OUTPUT Average", "STOP"])
HIGH = ["INPUT Highest", *count(4, "INPUT Temp", *choose("Temp > Highest?", ["Highest ← Temp"]), first=2), "OUTPUT Highest"]
HIGH_BUG = ["Highest ← 0", *count(4, "INPUT Temp", *choose("Temp > Highest?", ["Highest ← Temp"])), "OUTPUT Highest"]
BOTH = ["INPUT Temp", "Highest ← Temp", "Lowest ← Temp", *count(4, "INPUT Temp", *choose("Temp > Highest?", ["Highest ← Temp"]), *choose("Temp < Lowest?", ["Lowest ← Temp"]), first=2), "OUTPUT Highest", "OUTPUT Lowest"]
LOW = ["INPUT Lowest", *count(4, "INPUT Score", *choose("Score < Lowest?", ["Lowest ← Score"]), first=2), "OUTPUT Lowest"]
LOW_BUG = ["Lowest ← 0", *count(4, "INPUT Score", *choose("Score < Lowest?", ["Lowest ← Score"]), first=2), "OUTPUT Lowest"]
TALL = ["INPUT Tallest", "Plant ← 1", *count(3, "INPUT Height", *choose("Height > Tallest?", ["Tallest ← Height", "Plant ← Count"]), first=2), "OUTPUT Tallest", "OUTPUT Plant"]
HELMET = ["INPUT Cheapest", "Shop ← 1", *count(4, "INPUT Price", *choose("Price < Cheapest?", ["Cheapest ← Price", "Shop ← Count"]), first=2), "OUTPUT Cheapest", "OUTPUT Shop"]
HELMET_START = gap(HELMET, ["Shop ← 1", "OUTPUT Shop"], ["Price < Cheapest?", "Cheapest ← Price", "Shop ← Count"])
THREE = ["Score[1] ← 4", "Score[2] ← 8", "Score[3] ← 6", "OUTPUT Score[2]"]
LOCKERS = [*count(4, "INPUT Bag[Index]", name="Index"), "INPUT Number", "OUTPUT Bag[Number]"]
ABOVE = ["Total ← 0", *count(4, "INPUT Score[Index]", "Total ← Total + Score[Index]", name="Index"), "Average ← Total / 4", "Above ← 0", *count(4, *choose("Score[Index] > Average?", ["Above ← Above + 1"]), name="Index"), "OUTPUT Above"]
SUM_3 = ["Score[1] ← 5", "Score[2] ← 9", "Score[3] ← 2", "Total ← 0", *count(3, "Total ← Total + Score[Index]", name="Index"), "OUTPUT Total"]
MIRROR = [*count(4, "INPUT Word[Index]", name="Index"), "FOR Index ← 4 TO 1 STEP -1", "OUTPUT Word[Index]", "NEXT Index"]
MIRROR_START = gap(MIRROR, [], ["Index ← 4", "Index >= 1?", "OUTPUT Word[Index]", "Index ← Index - 1", "STOP"])

P_BOTTLES = ["Total ← 0", "GoodDays ← 0", "FOR Day ← 1 TO 5", "    INPUT Bottles", "    Total ← Total + Bottles", "    IF Bottles >= 20", "      THEN", "        GoodDays ← GoodDays + 1", "    ENDIF", "NEXT Day", "OUTPUT Total", "OUTPUT GoodDays"]
PY_BOTTLES = ["total = 0", "good_days = 0", "for day in range(1, 6):", "    bottles = int(input())", "    total = total + bottles", "    if bottles >= 20:", "        good_days = good_days + 1", "print(total)", "print(good_days)"]
P_FILM = ["Total ← 0", "Count ← 0", "Average ← 0", "INPUT Stars", "WHILE Stars <> -1 DO", "    Total ← Total + Stars", "    Count ← Count + 1", "    INPUT Stars", "ENDWHILE", "IF Count > 0", "  THEN", "    Average ← Total / Count", "ENDIF", "OUTPUT Average"]
PY_FILM = ["total = 0", "count = 0", "average = 0", "stars = int(input())", "while stars != -1:", "    total = total + stars", "    count = count + 1", "    stars = int(input())", "if count > 0:", "    average = total / count", "print(average)"]
P_HIGH = ["INPUT Highest", "FOR Count ← 2 TO 4", "    INPUT Temp", "    IF Temp > Highest", "      THEN", "        Highest ← Temp", "    ENDIF", "NEXT Count", "OUTPUT Highest"]
PY_HIGH = ["highest = int(input())", "for count in range(2, 5):", "    temp = int(input())", "    if temp > highest:", "        highest = temp", "print(highest)"]
P_LOCKERS = ["DECLARE Bag : ARRAY[1:4] OF STRING", "FOR Index ← 1 TO 4", "    INPUT Bag[Index]", "NEXT Index", "INPUT Number", "OUTPUT Bag[Number]"]
PY_LOCKERS = ["bag = [\"\", \"\", \"\", \"\"]", "for index in range(4):", "    bag[index] = input()", "number = int(input())", "print(bag[number - 1])"]

WEEKS = {"Week 1": [12, 20, 25, 8, 30], "Week 2": [19, 20, 21, 0, 5]}
FILMS = {"4, 5, 3, -1": [4, 5, 3, -1], "5, 0, -1": [5, 0, -1], "-1": [-1]}
DAYS = {"-3, 2, -7, 1": [-3, 2, -7, 1], "-5, -2, -8, -4": [-5, -2, -8, -4]}
BAGS = ["red", "blue", "green", "pink"]

LESSONS = [
 {"id": "totalling-and-counting", "title": "Totalling and Counting", "summary": "Add up values, count the ones that matter, and do both in one loop.", "steps": [
    learn("Two questions about bottles",
          "<p>A school collects old bottles for 5 days. These are the numbers: 12, 20, 25, 8 and 30.</p>"
          "<p>The teacher asks two questions:</p>"
          "<ul><li>How many bottles are there altogether? Add up the numbers. This is <strong>totalling</strong>.</li><li>How many good days are there? A good day has 20 bottles or more. This is <strong>counting</strong>.</li></ul><!--term--><!--term-->"
          "<p>The answers are 95 bottles and 3 good days.</p>",
          terms=terms_of("Totalling", "Counting"), cheat=[{"code": "Totalling", "say": "Add the value"}, {"code": "Counting", "say": "Add 1"}]),
    learn("Add the value, or add 1",
          "<p>The two lines look almost the same. The end of the line is different.</p>"
          "<ul><li>Total ← Total + <strong>Bottles</strong>. Say: \u201cTake the old total, add the bottles, and store it back.\u201d</li><li>GoodDays ← GoodDays + <strong>1</strong>. Say: \u201cTake the old count, add 1, and store it back.\u201d</li></ul>",
          image=img("totalling-or-counting", 470), cheat=[{"code": "Total ← Total + Bottles", "say": "Totalling"}, {"code": "GoodDays ← GoodDays + 1", "say": "Counting"}]),
    learn("Where does each line go?",
          "<p>Follow the first three days by hand:</p>"
          + rows(("Before", "", "0", "0"), ("Day 1", "12", "0 + 12 = 12", "0"), ("Day 2", "20", "12 + 20 = 32", "0 + 1 = 1"), ("Day 3", "25", "32 + 25 = 57", "1 + 1 = 2"), heads=("When", "Bottles", "Total", "GoodDays")) +
          "<ul><li><strong>Before the loop:</strong> set both variables to 0.</li><li><strong>In the loop:</strong> do the totalling every time.</li><li><strong>On the Yes path:</strong> do the counting. It happens only on a good day.</li><li><strong>After the loop:</strong> show the answers.</li></ul>",
          cheat=[{"code": "Total ← 0", "say": "Before the loop"}]),
    learn("Watch it run",
          "<p>Choose a week. Watch Total and GoodDays.</p><!--flow-->"
          "<p><strong>What to notice:</strong> Total changes when there are bottles. GoodDays changes only when the answer is Yes. In week 2, 19 is not enough, but 20 is.</p>",
          watch=run(chart("Bottles in 5 days", *BOTTLES), WEEKS, "bottles", pick="Choose")),
    learn("The same program in pseudocode",
          "<p>The program always asks 5 times. So it uses a count-controlled loop: FOR and NEXT.</p>" + beside(P_BOTTLES, PY_BOTTLES) +
          "<p>There are <strong>two</strong> counters here. Do not mix them up:</p>"
          "<ul><li><strong>Day</strong> counts every day. It controls the loop.</li><li><strong>GoodDays</strong> counts only the good days. It is an answer.</li></ul>",
          chart=chart("Bottles in 5 days", *BOTTLES), cheat=[{"code": "Day", "say": "Counts every round of the loop"}]),
    quiz("Somebody changed the last output to OUTPUT Day. The numbers are 12, 20, 25, 8 and 30. What are the two outputs?", ["95 and 6", "95 and 3", "95 and 5", "3 and 95"], 1,
         "Day is the loop counter. It is 6 when the loop stops, because 6 <= 5 is false. The program must show GoodDays.", title="Predict, then run",
         watch=run(chart("Bottles, with an error", *BOTTLES_BUG), {"Run": WEEKS["Week 1"]}, "bottles", oops=["Run"], wait=True)),
    sort("Is it totalling or counting?", ("Totalling", "Counting"),
         [("Add up the prices in a basket", "Totalling"), ("Find how many people wear glasses", "Counting"), ("Find how many times a dice shows 6", "Counting"), ("Add up the minutes of all the songs", "Totalling")],
         "\u201cHow many times?\u201d and \u201chow many people?\u201d mean add 1. \u201cAdd up\u201d means add the value.", title="Which one do you need?"),
    trace("Here are only 3 days: 25, 10 and 20. Finish the trace table.", "Bottles in 3 days", BOTTLES_3, ["Bottles", "Total", "GoodDays", "OUTPUT"], [25, 10, 20],
          "The total goes 25, 35, 55. Only 25 and 20 are good days, so the count is 2.", title="Your turn: trace the bottles"),
    quiz("Total ← 0 is moved inside the loop. What happens?", ["Total holds only the last value", "Total is always 0", "Nothing changes", "The loop never stops"], 3,
         "Total goes back to 0 every time round. So all the older values are lost."),
    learn("Worked example: who is late?",
          "<p><strong>Story:</strong> 4 pupils come to class. You type how many minutes late each one is. The program shows how many pupils are late. 0 means that a pupil is on time.</p>"
          "<p>We only want to know how many. So we count, but we do not total. Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("Late pupils", *PUPILS), "Every flowchart begins with START.", "The count begins at 0, before the loop.", "The loop counter begins at 1.", "There are 4 pupils, so the loop runs 4 times.", "Ask for the minutes of one pupil.",
                    "Is this pupil late? More than 0 minutes means yes.", "Yes: add 1. We do not add the minutes, because we are counting pupils.", "Both paths join here. Go on to the next pupil, back at the question.", "The loop is finished. Show the count.", "The job is finished.")),
    fill("Tap the missing parts. This program adds up 6 prices, and counts the prices over 50.", ["Total ← [[0]]", "Dear ← 0", "FOR Count ← 1 TO 6", "    INPUT Price", "    Total ← Total + [[Price]]", "    IF Price > 50", "      THEN", "        Dear ← Dear + [[1]]", "    ENDIF", "NEXT Count"], ["Count", "50"],
         "The total adds the price. The count adds 1."),
    loop("Your turn: rain and dry days",
         "<p><strong>Story:</strong> You measure the rain on 4 days. The program shows the total rain. Then it shows how many days are <strong>dry</strong>. A dry day has 0 rain.</p>"
         "<p>The board already has the totalling. There is a gap in the loop. Add the counting:</p>"
         "<ol><li>Which variable must begin at 0? Put it after Total ← 0.</li><li>Tap <strong>Total ← Total + Rain</strong>. Add the question under it.</li><li>On the Yes path, count the day.</li><li>Join both paths to <strong>Day ← Day + 1</strong>.</li><li>Show the dry days after the total.</li></ol>"
         "<p>Test it with 2, 0, 3, 0. The answers must be 5 and 2.</p>",
         RAIN, "The question is Rain = 0? On the Yes path, add 1 to DryDays. Both paths go on to Day ← Day + 1.", [([2, 0, 3, 0], [5, 2]), ([0, 0, 0, 0], [0, 4]), ([1, 4, 2, 3], [10, 0])], start=RAIN_START, symbols=("process", "decision", "output"), extra=["DryDays ← DryDays + Rain", "Rain > 0?"], scene="rainfall",
         done="Your program does two jobs in one loop."),
    remember(1, "You can now add up values and count them in the same loop.")]},

 {"id": "find-the-average", "title": "Find the Average", "summary": "Work out an average from a total and a count, even when you do not know how many values there will be.", "steps": [
    learn("Share the marbles",
          "<p>Four friends have 3, 7, 5 and 9 marbles. They put them all together. Then they share them, so that everyone has the same number.</p>"
          "<p>How many does each friend get? This number is the <strong>average</strong>.</p><!--term-->",
          terms=terms_of("Average"), image=img("average-is-fair-sharing", 520), cheat=[{"code": "Average", "say": "Total / how many values"}]),
    learn("Two numbers that you need",
          "<p>To find an average, you need two things. You know how to get both of them:</p>"
          + rows(("The total", "Totalling, in the loop", "24"), ("How many values", "You know it, or you count", "4"), ("The average", "Total / 4, after the loop", "6"), heads=("What", "How", "Marbles")) +
          "<p>Divide only once, <strong>after</strong> the loop. The total is not finished before that.</p>",
          cheat=[{"code": "Average ← Total / 4", "say": "After the loop"}]),
    learn("Watch it run",
          "<p>Watch the total grow. Then look at the division.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 1, 2, 2 and 1 marbles give 1.5. An average can have a decimal point, even when the values do not.</p>",
          watch=run(chart("Share the marbles", *MARBLES), {"3, 7, 5, 9": [3, 7, 5, 9], "1, 2, 2, 1": [1, 2, 2, 1]}, "marbles", pick="Marbles")),
    quiz("Somebody wrote Average ← Total / Count. The marbles are 3, 7, 5 and 9. What does the program show?", ["4.8", "6", "8", "24"], 2,
         "Count is 5 when the loop stops, because 5 <= 4 is false. So it works out 24 / 5. Here, divide by 4.", title="Predict, then run",
         watch=run(chart("Marbles, with an error", *MARBLES_BUG), {"Run": [3, 7, 5, 9]}, "marbles", oops=["Run"], wait=True)),
    learn("What if you do not know how many?",
          "<p>People vote for a film. They give it 0 to 5 stars. Nobody knows how many people will vote.</p>"
          "<p>So you need a way to say \u201cno more votes\u201d. Type a number that can never be a vote, such as -1. This is a <strong>stop value</strong>.</p><!--term-->"
          "<p>You also need your own count. Add 1 for each real vote.</p>",
          terms=terms_of("Stop value"), image=img("stop-value", 446), cheat=[{"code": "Stop value", "say": "Ends the input. Do not add it or count it"}]),
    learn("Ask before the loop, and ask again",
          "<p>The program must look at a vote <strong>before</strong> it adds it. So use a pre-condition loop with two inputs.</p>" + beside(P_FILM, PY_FILM) +
          "<ul><li>The first input is before the loop. It gets the first vote.</li><li>The second input is the last step in the loop. It gets the next vote.</li><li>After each input, the question checks for -1.</li></ul>"
          "<p>So -1 never gets into the total or the count.</p>",
          chart=chart("Stars for a film", *FILM), cheat=[{"code": "INPUT, WHILE, ..., INPUT", "say": "Ask before the loop, and again at the end of it"}]),
    learn("Watch it run",
          "<p>Try all three. What happens when nobody votes?</p><!--flow-->"
          "<p><strong>What to notice:</strong> 0 stars is a real vote. It adds 0 to the total, but it adds 1 to the count. So 5 and 0 give 2.5.</p>",
          watch=run(chart("Stars for a film", *FILM), FILMS, "film", pick="Votes")),
    learn("Never divide by 0",
          "<p>This program has no question after the loop. The first number is -1, so nobody votes. Count is 0.</p><!--flow-->"
          "<p>A computer cannot divide by 0, so the program stops with an error. The question <strong>Count > 0?</strong> keeps you safe. If the answer is No, the division does not happen.</p>",
          watch=run(chart("Stars, with no check", *FILM_BUG), {"-1": [-1]}, stuck=True), cheat=[{"code": "Count > 0?", "say": "Check before you divide"}]),
    quiz("You add up the ages of people. Which number is a good stop value?", ["-1", "0", "18", "100"], 0,
         "Nobody is -1 years old. A baby can be 0, and a person can be 18 or 100."),
    trace("You type 5, 2 and then -1. Finish the trace table.", "Stars for a film", FILM, ["Stars", "Total", "Count", "Average", "OUTPUT"], [5, 2, -1],
          "The total is 7 and the count is 2. -1 changes nothing. 7 / 2 is 3.5.", title="Your turn: trace the film"),
    learn("Worked example: draw the film program",
          "<p>Draw it one symbol at a time. Look for the two inputs.</p><p>Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("Stars for a film", *FILM), "Every flowchart begins with START.", "The total begins at 0.", "The count begins at 0.", "The average begins at 0 too. We need this value if nobody votes.", "Ask for the first vote, before the loop.", "Is it a real vote? <> means \u201cnot equal to\u201d.",
                    "Yes: add the stars to the total.", "Count this vote.", "Ask for the next vote. Then go back to the question, and check it.", "No more votes. Is there anything to divide?", "Yes: work out the average.", "Both paths join. Show the average.", "The job is finished.")),
    fill("Tap the words to finish each sentence.", ["Average = total / [[count]]", "Divide [[after]] the loop.", "A stop value is not part of the [[data]].", "Never divide by [[0]]."], ["before", "1"],
         "Get the total and the count first. Check the count. Then divide."),
    loop("Your turn: mend the average",
         "<p><strong>Story:</strong> A frog makes 3 long jumps. The program shows the average jump.</p>"
         "<p>The jumps are 10, 20 and 30. The expected result is 20, but the program shows 15.</p>"
         "<ol><li>Tap <strong>Run</strong> and look at Count. What is it after the loop?</li><li>Correct the division.</li><li>Test it again.</li></ol>",
         JUMPS, "There are 3 jumps, but Count is 4 after the loop.", [([10, 20, 30], [20]), ([5, 5, 5], [5]), ([1, 2, 6], [3])], start=JUMPS_BUG, symbols=("process",), extra=["Average ← Total / 4", "Average ← Total * 3"], done="Count goes one step past the last jump. So divide by 3, the real number of jumps."),
    loop("Your turn: walk the dog",
         "<p><strong>Story:</strong> You type how many km you walk with your dog each time. <strong>0 means stop.</strong> The program shows the average walk. If there are no walks, it shows 0.</p>"
         "<p>The board finds the total, but it has no end. Finish the program:</p>"
         "<ol><li>Add <strong>Count</strong> and <strong>Average</strong> at the top. Both begin at 0.</li><li>Count each walk in the loop.</li><li>Tap <strong>Km <> 0?</strong> and add the next question. Is Count more than 0?</li><li>Only then divide. Both paths go to the output.</li></ol>"
         "<p>Test it with 4, 8, 0. The answer must be 6. Then test it with only 0.</p>",
         WALK, "Put Count ← Count + 1 after Total ← Total + Km. The No path of the loop goes to the question Count > 0?", [([4, 8, 0], [6]), ([3, 4, 0], ["3.5"]), ([6, 0], [6]), ([0], [0])], start=WALK_START, extra=["Average ← Total / Km", "Count < 0?", "OUTPUT Total"], scene="walk",
         done="Your program works for many walks, for one walk, and for no walks."),
    remember(2, "You can now find an average, and you know when not to divide.")]},

 {"id": "maximum-and-minimum", "title": "Maximum and Minimum", "summary": "Find the largest and the smallest value, avoid the trap of starting with 0, and remember where the value was.", "steps": [
    learn("On top of the mountain",
          "<p>You measure the temperature on a mountain four times: -3, 2, -7 and 1.</p>"
          "<p>What is the highest temperature? What is the lowest? You can see it at once: 2 and -7.</p>"
          "<p>The highest value is the <strong>maximum</strong>. The lowest value is the <strong>minimum</strong>.</p><!--term--><!--term-->"
          "<p>But a computer gets one number at a time. It cannot look at them all together. So how does it know?</p>",
          terms=terms_of("Maximum", "Minimum"), cheat=[{"code": "Maximum", "say": "The largest value"}, {"code": "Minimum", "say": "The smallest value"}]),
    learn("Remember the best so far",
          "<p>Use a variable that holds the highest value <strong>so far</strong>. Then ask about each new number: \u201cIs it higher?\u201d</p>"
          "<ul><li><strong>Yes:</strong> store the new number. It is now the highest so far.</li><li><strong>No:</strong> do nothing. Keep the old one.</li></ul>",
          image=img("highest-so-far", 456), cheat=[{"code": "Temp > Highest?", "say": "Is the new value higher?"}, {"code": "Highest ← Temp", "say": "Yes: keep the new value"}]),
    learn("Watch it run",
          "<p>The first number goes straight into Highest. Then the loop asks for the other three.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the loop counts from 2 to 4, because number 1 is already done.</p>",
          watch=run(chart("The highest temperature", *HIGH), DAYS, "mountain", pick="Try")),
    learn("The trap: do not start with 0",
          "<p>This program starts with Highest ← 0. It looks fine. Try both buttons.</p><!--flow-->"
          "<p><strong>What to notice:</strong> with -5, -2, -8 and -4, it shows 0. But nobody typed 0! No number was higher than 0, so Highest never changed.</p>",
          watch=run(chart("The highest, with an error", *HIGH_BUG), DAYS, "mountain", pick="Try", oops=["-5, -2, -8, -4"])),
    learn("Start with the first value",
          "<p>The first value is always a real value. So it is always a safe start.</p>"
          "<p>The minimum has the same trap. Start with Lowest ← 0, and type 12, 9, 15 and 10. It shows 0, but the lowest is 9.</p>",
          image=img("start-with-the-first-value", 446), cheat=[{"code": "INPUT Highest", "say": "Start with the first value, not with 0"}]),
    learn("The same program in pseudocode",
          "<p>Look at the first two lines. The first value is input before the loop. So the loop begins at 2.</p>" + beside(P_HIGH, PY_HIGH),
          chart=chart("The highest temperature", *HIGH)),
    learn("Both in one loop",
          "<p>You can find the maximum and the minimum together. The first number is the highest <strong>and</strong> the lowest so far.</p><!--flow-->"
          "<p><strong>What to notice:</strong> there are two questions in the loop. For the minimum, the sign turns round: Temp < Lowest?</p>",
          watch=run(chart("Highest and lowest", *BOTH), {"-3, 2, -7, 1": DAYS["-3, 2, -7, 1"], "6, 6, 6, 6": [6, 6, 6, 6]}, "mountain", pick="Try"), cheat=[{"code": "Temp < Lowest?", "say": "Is the new value lower?"}]),
    quiz("Highest is 6. The new temperature is also 6. What does the program do at Temp > Highest?", ["It takes the No path", "It takes the Yes path", "It takes both paths", "It stops with an error"], 1,
         "6 > 6 is false. So Highest keeps its value, and that is fine: it is still 6."),
    trace("You type 4, 9, -1 and 6. Finish the trace table.", "Highest and lowest", BOTH, ["Temp", "Highest", "Lowest", "OUTPUT"], [4, 9, -1, 6],
          "9 > 4, so Highest is 9. -1 < 4, so Lowest is -1. 6 changes nothing. The outputs are 9 and -1.", title="Your turn: trace both"),
    quiz("You want the lowest price. Which condition is right?", ["Price < Lowest", "Price > Lowest", "Lowest < Price", "Price = Lowest"], 3,
         "A new price is kept only when it is lower than the lowest so far."),
    learn("Worked example: which one was it?",
          "<p><strong>Story:</strong> You measure 3 sunflowers. The program shows the height of the tallest one, and also its <strong>number</strong>.</p>"
          "<p>So you must remember two things. When a new plant wins, store both. Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("The tallest sunflower", *TALL), "Every flowchart begins with START.", "The first plant is the tallest so far.", "It is plant number 1. So remember 1.", "The loop begins with plant 2.", "There are 3 plants.", "Measure the next plant.", "Is it taller than the tallest so far?",
                    "Yes: store the new height.", "Store its number too. Count is the number of this plant.", "Both paths join here. Go on to the next plant.", "Show the height.", "Show the number of the plant.", "The job is finished."),
          cheat=[{"code": "Plant ← Count", "say": "Remember which one it was"}]),
    fill("Tap the missing parts. This program finds the lowest of 5 numbers.", ["INPUT [[Lowest]]", "FOR Count ← [[2]] TO 5", "    INPUT Number", "    IF Number [[<]] Lowest", "      THEN", "        Lowest ← [[Number]]", "    ENDIF", "NEXT Count", "OUTPUT Lowest"], [">", "Count"],
         "The first number is the lowest so far. The loop does numbers 2 to 5."),
    loop("Your turn: mend the minimum",
         "<p><strong>Story:</strong> 4 players finish a game of mini golf. The <strong>lowest</strong> score wins. The program must show it.</p>"
         "<p>With 12, 9, 15 and 10 the expected result is 9. But the program shows 0, and it asks for only 3 scores.</p>"
         "<ol><li>Which symbol gives Lowest a bad start?</li><li>Delete it. Then add the right symbol after START.</li></ol>",
         LOW, "The first score must go straight into Lowest. Use an input symbol.", [([12, 9, 15, 10], [9]), ([-2, 3, 1, 4], [-2]), ([8, 8, 9, 7], [7])], start=LOW_BUG, symbols=("input", "process"), extra=["Lowest ← 1"], done="Now the first score is the lowest so far, and that is always a safe start."),
    loop("Your turn: the cheapest helmet",
         "<p><strong>Story:</strong> 4 shops sell the same bike helmet. The program shows the <strong>cheapest</strong> price. Then it shows the <strong>number of the shop</strong>.</p>"
         "<p>The board asks for all the prices. There is a gap in the loop, because it does not compare them yet.</p>"
         "<ol><li>The first price comes from shop 1. Remember this number in Shop.</li><li>Tap <strong>INPUT Price</strong>. Ask if the new price is lower.</li><li>If it is, store the price <strong>and</strong> the number of the shop.</li><li>Join both paths to <strong>Count ← Count + 1</strong>.</li><li>Show the price, then the shop.</li></ol>"
         "<p>Test it with 19, 17, 22, 18. The answers must be 17 and 2.</p>",
         HELMET, "Count is the number of the shop. On the Yes path, do Cheapest ← Price and Shop ← Count.", [([19, 17, 22, 18], [17, 2]), ([15, 18, 16, 19], [15, 1]), ([19, 18, 17, 13], [13, 4]), ([16, 16, 18, 17], [16, 1])], start=HELMET_START, symbols=("process", "decision", "output"), extra=["Price > Cheapest?", "Shop ← Price"], scene="helmets",
         done="You found the lowest price, and you know where it is."),
    remember(3, "You can now find the largest and the smallest value, and say which one it was.")]},

 {"id": "arrays-in-a-flowchart", "title": "Lists (Arrays) in a Flowchart", "summary": "Store many values under one name, use an index to find each one, and go through the whole list with a loop.", "steps": [
    learn("One name for many values",
          "<p>So far, each new number pushed the old one out of its variable. The old numbers were gone.</p>"
          "<p>What if you need them all again later? You could make Score1, Score2, Score3 and Score4. But what about 100 scores?</p>"
          "<p>Use a list with <strong>one</strong> name. In the exam, a list like this is called an <strong>array</strong>.</p><!--term-->"
          "<p>All the values in an array have the same data type. For example, they are all whole numbers, or they are all text.</p>",
          terms=terms_of("Array"), cheat=[{"code": "Array", "say": "Many values, one name"}]),
    learn("Element and index",
          "<p>Think of lockers in a row. Each locker has a number on its door, and something inside.</p>"
          "<ul><li>The thing inside is an <strong>element</strong>. It is one value.</li><li>The number on the door is the <strong>index</strong>. It shows the position.</li></ul><!--term--><!--term-->"
          "<p>Write the index in square brackets: Score[2].</p>",
          terms=terms_of("Element", "Index"), image=img("array-parts", 470), cheat=[{"code": "Score[2]", "say": "Element number 2 of the array Score"}]),
    learn("Put values in, take a value out",
          "<p>Each element works like a normal variable. You can store a value in it, and you can use it.</p><!--flow-->"
          "<p><strong>What to notice:</strong> each value goes into its own box. The other boxes do not change. The output is 8, not 2. The 2 is only the position.</p>",
          watch=run(chart("Three scores", *THREE))),
    learn("The index can be a variable",
          "<p>This is the clever part. In the brackets, you can write a variable, or even a sum. The computer works out the index first. Then it goes to that box.</p>"
          "<p>Score holds 4, 8, 6 and 10. <strong>Index is 2.</strong></p>"
          + rows(("Score[Index]", "Score[2]", "8"), ("Score[Index + 1]", "Score[3]", "6"), ("Score[Index - 1]", "Score[1]", "4"), ("Score[Index] + 1", "8 + 1", "9"), heads=("You write", "It means", "Value")) +
          "<p>Look at the last row. The + 1 is <strong>outside</strong> the brackets. So it adds 1 to the element, not to the index.</p>",
          cheat=[{"code": "Score[Index]", "say": "The box at the position in Index"}]),
    learn("Watch a loop fill the lockers",
          "<p>Index goes 1, 2, 3, 4. So one input symbol can fill four lockers. Then you choose a locker to open.</p><!--flow-->"
          "<p><strong>What to notice:</strong> INPUT Bag[Index] is always the same symbol. But each time, the bag goes into the next box.</p>",
          watch=run(chart("Four lockers", *LOCKERS), {"Locker 3": [*BAGS, 3], "Locker 1": [*BAGS, 1]}, "lockers", pick="Open"), cheat=[{"code": "INPUT Bag[Index]", "say": "In a loop, this fills the whole array"}]),
    learn("The same program in pseudocode",
          "<p>In pseudocode, first tell the computer about the array. This is called <strong>declaring</strong> it.</p>" + beside(P_LOCKERS, PY_LOCKERS) +
          "<ul><li><strong>[1:4]</strong> means that the first index is 1 and the last index is 4.</li><li><strong>OF STRING</strong> means that each element is text. For whole numbers, write OF INTEGER.</li></ul>"
          "<p><strong>Be careful:</strong> in Python, the first index is 0, not 1. In this course, the first index is always 1.</p>",
          chart=chart("Four lockers", *LOCKERS), cheat=[{"code": "DECLARE Bag : ARRAY[1:4] OF STRING", "say": "Make an array with 4 places for text"}]),
    learn("There is no locker 5",
          "<p>There are 4 lockers. What happens if you ask for number 5?</p><!--flow-->"
          "<p>Bag[5] is not there, so the program stops with an error. Always keep the index between the first and the last position.</p>",
          watch=run(chart("Four lockers", *LOCKERS), {"Locker 5": [*BAGS, 5]}, stuck=True)),
    quiz("The array Pet holds \u201ccat\u201d, \u201cdog\u201d and \u201cfish\u201d. The first index is 1. What is Pet[3]?", ["\u201cfish\u201d", "\u201cdog\u201d", "3", "An error"], 2,
         "3 is the index, so look at the third position. The element there is \u201cfish\u201d."),
    quiz("Score holds 4, 8, 6 and 10. Index is 3. What is Score[Index + 1]?", ["10", "7", "6", "4"], 1,
         "First work out the index: 3 + 1 = 4. Then look at Score[4]. It is 10. 7 is Score[Index] + 1."),
    learn("Why you need an array",
          "<p><strong>Question:</strong> how many scores are above the average?</p>"
          "<p>You know the average only <strong>after</strong> the last score. Then you must look at every score again. Without an array, they are gone!</p>"
          "<ol><li><strong>First loop:</strong> fill the array and add up the total.</li><li>Work out the average.</li><li><strong>Second loop:</strong> read each element and compare it with the average.</li></ol><!--flow-->"
          "<p><strong>What to notice:</strong> Index goes back to 1 before the second loop. In the second loop, nothing is typed.</p>",
          watch=run(chart("Scores above the average", *ABOVE), {"4, 8, 6, 10": [4, 8, 6, 10], "5, 5, 5, 5": [5, 5, 5, 5]}, pick="Scores"), cheat=[{"code": "Two loops", "say": "Fill the array. Then read it again"}]),
    trace("The array is already full. The program adds up its elements. Finish the trace table.", "Total of an array", SUM_3, ["Index", "Total", "OUTPUT"], [],
          "Score[1] is 5, Score[2] is 9 and Score[3] is 2. The total goes 5, 14, 16. When Index is 4, the loop stops.", title="Your turn: trace the array", given=2),
    sort("Score holds 4, 8, 6 and 10. Is the number an index or an element?", ("Index", "Element"),
         [("The 1 in Score[1]", "Index"), ("The 4 in the first box", "Element"), ("The answer to OUTPUT Score[4]", "Element"), ("The number on a locker door", "Index")],
         "The index is the position. The element is the value at that position.", title="Index or element?"),
    learn("Worked example: draw the lockers",
          "<p>Draw the lockers program, one symbol at a time. Press <strong>Next symbol</strong>.</p>",
          grow=grow(chart("Four lockers", *LOCKERS), "Every flowchart begins with START.", "The first locker is number 1, so Index begins at 1.", "The last locker is number 4. Is there another one?", "Yes: put a bag in the locker with this number. The brackets are important.", "Go on to the next locker, and back to the question.",
                    "No: all 4 are full. Which locker do you want to open?", "Use the number as the index. Show what is inside.", "The job is finished.")),
    fill("Tap the missing parts. This program fills an array with the names of 5 pets, and then shows them all.", ["DECLARE Pet : [[ARRAY]][1:5] OF STRING", "FOR Index ← 1 TO [[5]]", "    INPUT [[Pet]][Index]", "NEXT Index", "FOR Index ← 1 TO 5", "    [[OUTPUT]] Pet[Index]", "NEXT Index"], ["Index", "4"],
         "The first loop puts the names in. The second loop takes them out. Index is the position in both."),
    loop("Your turn: the magic mirror",
         "<p><strong>Story:</strong> You say 4 words to a magic mirror. The mirror says them back, but the <strong>last word comes first</strong>.</p>"
         "<p>The board has the first loop. It fills the array, but the program has no end. Add the second loop:</p>"
         "<ol><li>Tap <strong>Index <= 4?</strong> and add a process. Which index comes first this time?</li><li>Ask if Index is still 1 or more.</li><li>Show the word at this index. Then take 1 away from Index, and go back to the question.</li><li>The No path goes to STOP.</li></ol>"
         "<p>Test it with \u201cyou\u201d, \u201csee\u201d, \u201cI\u201d, \u201ccan\u201d. The mirror must say \u201ccan I see you\u201d.</p>",
         MIRROR, "The second loop goes 4, 3, 2, 1. It begins with Index ← 4, and the question is Index >= 1?", [(["you", "see", "I", "can"], ["can", "I", "see", "you"]), ([3, 1, 4, 2], [2, 4, 1, 3]), ([7, 7, 8, 9], [9, 8, 7, 7])], start=MIRROR_START, extra=["Index >= 4?", "OUTPUT Index"], scene="mirror",
         done="You filled an array with one loop, and read it backwards with another."),
    remember(4, "You can now store a whole list, and use every value in it again.")]},
]

if __name__ == "__main__":
    from make_flowchart2_section3b import MORE, prove
    prove()
    LESSONS += MORE
    same(PY_BOTTLES, BOTTLES, *WEEKS.values())
    same(PY_FILM, FILM, [5, 0, -1], [-1])      # Python shows 3.0 for 3, so this average is not a whole number
    same(PY_HIGH, HIGH, *DAYS.values())
    same(PY_LOCKERS, LOCKERS, [*BAGS, 3], [*BAGS, 1])
    for a, b in ((P_BOTTLES, BOTTLES), (P_FILM, FILM), (P_HIGH, HIGH), (P_LOCKERS, LOCKERS)):      # the pseudocode and the flowchart are the same program
        x, y = (laid_out("\n".join(c)) for c in (a, b))
        assert [s["text"].rstrip("?") for s in x["shapes"]] == [s["text"].rstrip("?") for s in y["shapes"]] and len(x["lines"]) == len(y["lines"]), a
    for les in LESSONS:      # the text of a lesson and of a draw task is HTML: no bare sign may be left
        for st in les["steps"]:
            text = re.sub(r"<!--.*?-->", "", st.get("html", ""))
            assert not re.search(r"[ \u00a0][<>]=?[ \u00a0]|<>|<=|(?<![a-z-])>=", text), text
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), st["title"]
    save(3, LESSONS, FC2)
