"""Builds content/flowchart-course-2/notes-3.json (Flowcharts Advanced, Section 3 notes: the same theory in full, for revision and printing).
Key word cards, alt text, Remember points and flowcharts come from make_flowchart2_section3.py and make_flowchart2_section3b.py. Run: python3 scripts/make_flowchart2_notes3.py"""
from make_flowchart2_notes1 import dtask, stask
from make_flowchart2_notes2 import im, ntrace
from make_flowchart2_section1 import ASK, FC2, pc_pseudo, python, sub
from make_flowchart2_section3 import (BAGS, BOTH, BOTTLES, DAYS, FILM, FILMS, LOCKERS, P_BOTTLES, P_FILM, P_HIGH, P_LOCKERS, REM23, T23, WEEKS, average, chart, choose, count, gap, laid_out, out, rows, run, signs)
from make_flowchart2_section3b import CHESTS, P_PASS, P_SEARCH, P_SORT, P_SWAP, PASS, PY_SEARCH, PY_SORT, SORT, bubble, look, one_pass, pair, read, result, show, swap_sub, whole
from make_flowchart_notes1 import save_notes
from make_flowchart_notes3 import bad, points
from make_flowchart_section1 import until


def terms(*names):
    return [{"term": T23[n]["word"], "say": T23[n]["say"], "eg": T23[n]["eg"]} for n in names]


def upto(code, last):
    """The board has the chart as far as this box. The rest is for the learner to draw."""
    c = laid_out("\n".join(code))
    top = next(s["y"] for s in c["shapes"] if s["text"] == last)
    keep = {s["id"] for s in c["shapes"] if s["y"] <= top}
    return {**c, "shapes": [s for s in c["shapes"] if s["id"] in keep], "lines": [x for x in c["lines"] if x["from"] in keep and x["to"] in keep]}


BIRDS = ["Total ← 0", *count(3, "INPUT Birds", "Total ← Total + Birds"), "OUTPUT Total"]
HEAVY = ["Heavy ← 0", *count(4, "INPUT Weight", *choose("Weight > 20?", ["Heavy ← Heavy + 1"])), "OUTPUT Heavy"]
STEPS = ["Total ← 0", "Goals ← 0", *count(3, "INPUT Steps", "Total ← Total + Steps", *choose("Steps >= 100?", ["Goals ← Goals + 1"]), name="Day"), "OUTPUT Total", "OUTPUT Goals"]
PLANTS = ["Total ← 0", *count(4, "INPUT Height", "Total ← Total + Height"), "Average ← Total / 4", "OUTPUT Average"]
SLEEP = ["Total ← 0", *count(3, "INPUT Hours", "Total ← Total + Hours", name="Night"), "Average ← Total / 3", "OUTPUT Average"]
PARCELS = average("Weight", "0")
DIVE = ["INPUT Deepest", *count(3, "INPUT Depth", *choose("Depth < Deepest?", ["Deepest ← Depth"]), first=2), "OUTPUT Deepest"]
DIVE_BUG = ["Deepest ← 0", *count(3, "INPUT Depth", *choose("Depth > Deepest?", ["Deepest ← Depth"]), first=2), "OUTPUT Deepest"]
PUMPKIN = ["INPUT Biggest", *count(4, "INPUT Weight", *choose("Weight > Biggest?", ["Biggest ← Weight"]), first=2), "OUTPUT Biggest"]
RANGE = ["INPUT Price", "Highest ← Price", "Lowest ← Price", *count(3, "INPUT Price", *choose("Price > Highest?", ["Highest ← Price"]), *choose("Price < Lowest?", ["Lowest ← Price"]), first=2), "OUTPUT Highest - Lowest"]
CARDS = [*read("Card", 3), "OUTPUT Card[1]"]
DOUBLE = [*read("Num", 3), *count(3, "OUTPUT Num[Index] * 2", name="Index")]
AGES = [*read("Age", 4), "Adults ← 0", *count(4, *choose("Age[Index] >= 18?", ["Adults ← Adults + 1"]), name="Index"), "OUTPUT Adults"]
KEYS = [*read("Key", 3), *look("Key", 3, "No key")]
TOYS = [*read("Toy", 3), *look("Toy", 3, "Lost")]
RED = [*read("Ball", 4), "INPUT Find", "Count ← 0", *count(4, *choose("Ball[Index] = Find?", ["Count ← Count + 1"]), name="Index"), "OUTPUT Count"]
SHOES = [*read("Size", 3), *one_pass("Size", 2), *show("Size", 3)]
PLACES = ["INPUT Left", "INPUT Right", "Temp ← Left", "Left ← Right", "Right ← Temp", "OUTPUT Left", "OUTPUT Right"]
DOWN = [*read("Coin", 3), *count(2, *choose("Coin[Index] < Coin[Index + 1]?", pair("Coin")), name="Index"), *show("Coin", 3)]
BOOKS = [*read("Book", 4), *bubble("Book", 3), *show("Book", 4)]
SWAPS = [*read("N", 3), "Swaps ← 0", *until("Swapped = FALSE?", "Swapped ← FALSE", *count(2, *choose("N[Index] > N[Index + 1]?", [*pair("N"), "Swapped ← TRUE", "Swaps ← Swaps + 1"]), name="Index")), "OUTPUT Swaps"]
QUIZ = ["INPUT Best", "Total ← Best", *count(4, "INPUT Score", "Total ← Total + Score", *choose("Score > Best?", ["Best ← Score"]), first=2), "OUTPUT Best", "OUTPUT Total / 4"]
SECOND = [*read("Jump", 4), *bubble("Jump", 3, "<"), "OUTPUT Jump[2]"]
LOOP = {"symbols": ASK, "checks": ["decision", "loop"]}
METHODS = ("Total or count", "Average", "Linear search", "Bubble sort")

CONCEPTS = [
 {"id": "totals-and-counts", "lesson": "totalling-and-counting", "title": "Totalling and counting",
  "intro": signs("<p><strong>Totalling</strong> adds up values. <strong>Counting</strong> finds how many times something happens. The two lines look the same, but the end is different:</p>"
           + rows(("Totalling", "Total ← Total + Bottles", "Add the value", "Every time"), ("Counting", "GoodDays ← GoodDays + 1", "Add 1", "Only on the Yes path"), heads=("Method", "Line", "What it does", "When")) +
           "<p>Say the first line in words: \u201cTake the old total, add the bottles, and store it back.\u201d</p>") + pc_pseudo(P_BOTTLES, "Bottles in 5 days"),
  "terms": terms("Totalling", "Counting"),
  "steps": points("Set the total and the counter to 0 before the loop.", "Input a value in the loop.", "Add the value to the total.", "Ask if the value matters. If it does, add 1 to the counter.", "Show both answers after the loop."),
  "images": [im("totalling-or-counting", 470)],
  "example": {"title": "bottles in 5 days", "intro": "<p>A good day has 20 bottles or more. Press Play and watch Total and GoodDays.</p>", "watch": run(chart("Bottles in 5 days", *BOTTLES), WEEKS, "bottles", pick="Choose"),
              "explain": points("Total changes when there are bottles.", "GoodDays changes only when the answer is Yes.", "Day counts the rounds of the loop. It is not an answer.")},
  "trace": [ntrace("The steps on 3 days are 90, 100 and 120. Finish the trace table.", "Steps and goals", STEPS, ["Steps", "Total", "Goals", "OUTPUT"], [90, 100, 120], "The total goes 90, 190, 310. 100 >= 100 is true, so there are 2 goals.")],
  "mistakes": [bad("Total ← 0 inside the loop", "The total goes back to 0 each time round.", "Total ← 0 before the loop"),
               bad("GoodDays ← GoodDays + Bottles", "This adds the bottles. It does not count.", "GoodDays ← GoodDays + 1"),
               bad("OUTPUT Day", "Day is the loop counter. It is 6 at the end.", "OUTPUT GoodDays")],
  "remember": REM23[1],
  "practice": [
    dtask("Easy", "Birds in the garden", "You count the birds in a garden on 3 days. The program must show the total. One box is wrong. For 4, 6 and 5 it must show 15. Find the box and correct it.", BIRDS, [([4, 6, 5], [15]), ([0, 0, 7], [7]), ([1, 1, 1], [3])], "Add the birds, not 1.", start="\n".join(BIRDS).replace("Total + Birds", "Total + 1"), symbols=("process",), checks=["loop"], extra=["Total ← Total + 1", "Total ← Birds"]),
    dtask("Medium", "Heavy bags", "A plane has 4 bags. A bag is heavy if it is <strong>more than 20</strong> kg. Draw the whole program. Type the 4 weights. It shows how many bags are heavy.", HEAVY, [([25, 20, 21, 5], [2]), ([10, 20, 20, 3], [0]), ([30, 30, 30, 30], [4])], "You only count, so you need no total.", "20 is not more than 20.", extra=["Weight >= 20?", "Heavy ← Heavy + Weight"], **LOOP),
    dtask("Challenge", "Steps and goals", "You walk for 3 days. Your goal is <strong>100 steps or more</strong> each day. Draw the whole program. Type the steps of each day. It shows the total steps, and then how many days you reach the goal.", STEPS, [([90, 100, 120], [310, 2]), ([10, 20, 30], [60, 0]), ([100, 100, 100], [300, 3])], "Total every day. Count only on the Yes path.", "Show the total first, and then the goals.", extra=["Steps > 100?", "Goals ← Goals + Steps"], **LOOP)]},

 {"id": "averages", "lesson": "find-the-average", "title": "The average",
  "intro": signs("<p>The <strong>average</strong> is the total divided by how many values there are. For 3, 7, 5 and 9 it is 24 / 4 = 6.</p>"
           + rows(("You know how many values", "Divide by this number", "Average ← Total / 4"), ("You do not know how many", "Count the values, and divide by the count", "Average ← Total / Count"), heads=("When", "What to do", "Line")) +
           "<p>If you do not know how many values there are, use a <strong>stop value</strong>, such as -1. It ends the input. Do not add it, and do not count it.</p>"
           "<p>Maybe there are no values at all. Then Count is 0, and a computer cannot divide by 0. So ask first: Count > 0?</p>") + pc_pseudo(P_FILM, "An average with a stop value"),
  "terms": terms("Average", "Stop value"),
  "steps": points("Set the total, the count and the average to 0.", "Input the first value before the loop.", "While it is not the stop value, add it and count it.", "Input the next value at the end of the loop.", "After the loop, check that the count is more than 0. Then divide."),
  "images": [im("average-is-fair-sharing", 520), im("stop-value", 446)],
  "example": {"title": "stars for a film", "intro": "<p>People give 0 to 5 stars. -1 means stop. Try all three buttons.</p>", "watch": run(chart("Stars for a film", *FILM), FILMS, "film", pick="Votes"),
              "explain": points("4, 5 and 3 make 12. 12 / 3 is 4.", "0 stars is a real vote. It changes the count.", "Only -1: nobody voted, so the program does not divide.")},
  "trace": [ntrace("Parcels weigh 2 and 6 kg. 0 means stop. Finish the trace table.", "Average weight", PARCELS, ["Weight", "Total", "Count", "Average", "OUTPUT"], [2, 6, 0], "The total is 8 and the count is 2. 0 changes nothing. 8 / 2 is 4.")],
  "mistakes": [bad("Average ← Total / Count after FOR Count ← 1 TO 4", "Count is 5 after the loop.", "Average ← Total / 4"),
               bad("Divide inside the loop", "The total is not finished yet.", "Divide once, after the loop"),
               bad("Add the stop value", "It is not part of the data.", "Check the value before you add it")],
  "remember": REM23[2],
  "practice": [
    dtask("Easy", "Four plants", "You measure 4 plants. The program must show the average height. For 10, 12, 8 and 14 it must show 11, but it shows 8.8. Correct it.", PLANTS, [([10, 12, 8, 14], [11]), ([5, 5, 5, 5], [5]), ([1, 2, 3, 4], ["2.5"])], "Count is 5 after the loop. There are only 4 plants.", start="\n".join(PLANTS).replace("Total / 4", "Total / Count"), symbols=("process",), checks=["loop"], extra=["Average ← Total / Count", "Average ← Total / 5"]),
    dtask("Medium", "Hours of sleep", "Draw the whole program. Type how many hours you sleep on 3 nights. It shows the average.", SLEEP, [([8, 9, 7], [8]), ([6, 6, 9], [7]), ([8, 8, 8], [8])], "First the total, in a loop. Then one division, after the loop.", extra=["Average ← Total / Night", "Total ← Hours"], **LOOP),
    dtask("Challenge", "Parcels", "A shop weighs its parcels. <strong>0 means stop.</strong> Draw the program. It shows the average weight. If there are no parcels, it shows 0. The first three boxes are on the board.", PARCELS, [([2, 6, 0], [4]), ([5, 0], [5]), ([1, 2, 0], ["1.5"]), ([0], [0])], "Input the first weight before the loop, and the next one at the end of the loop.", "Check that Count is more than 0 before you divide.", start=upto(PARCELS, "Average ← 0"), extra=["Weight = 0?", "Average ← Total / 3"], **LOOP)]},

 {"id": "largest-and-smallest", "lesson": "maximum-and-minimum", "title": "Maximum and minimum",
  "intro": signs("<p>The <strong>maximum</strong> is the largest value. The <strong>minimum</strong> is the smallest. A computer gets one value at a time, so it must remember the best value <strong>so far</strong>.</p>"
           + rows(("Maximum", "Temp > Highest", "Highest ← Temp"), ("Minimum", "Temp < Lowest", "Lowest ← Temp"), heads=("Find the", "Question", "On the Yes path")) +
           "<p>Start with the <strong>first value</strong>, not with 0. If all the numbers are negative, 0 is higher than all of them. Then the program shows 0, and nobody typed 0.</p>"
           "<p>Do you need to know <strong>which one</strong> it was? Store its number too, on the same Yes path.</p>") + pc_pseudo(P_HIGH, "The highest of 4 temperatures"),
  "terms": terms("Maximum", "Minimum"),
  "steps": points("Input the first value. It is the highest and the lowest so far.", "Begin the loop at number 2.", "Input the next value.", "Is it higher than the highest so far? If it is, store it.", "Is it lower than the lowest so far? If it is, store it.", "Show the answers after the loop."),
  "images": [im("highest-so-far", 456), im("start-with-the-first-value", 446)],
  "example": {"title": "on top of a mountain", "intro": "<p>Watch Highest and Lowest. In the second line, all the numbers are negative.</p>", "watch": run(chart("Highest and lowest", *BOTH), DAYS, "mountain", pick="Try"),
              "explain": points("The first value goes into both variables.", "A new value is stored only when it wins.", "With -5, -2, -8 and -4, the highest is -2.")},
  "trace": [ntrace("The prices are 8, 11 and 5. The program shows how far apart the highest and the lowest are. Finish the trace table.", "Price range", RANGE, ["Price", "Highest", "Lowest", "OUTPUT"], [8, 11, 5], "11 > 8, so Highest is 11. 5 < 8, so Lowest is 5. 11 - 5 is 6.")],
  "mistakes": [bad("Highest ← 0", "It is wrong when all the values are negative.", "INPUT Highest"),
               bad("Lowest ← 0", "No price is lower than 0, so it stays 0.", "INPUT Lowest"),
               bad("The loop begins at 1 after the first input", "Then it asks for one value too many.", "Begin the loop at 2")],
  "remember": REM23[3],
  "practice": [
    dtask("Easy", "The biggest pumpkin", "The program must show the weight of the biggest of 4 pumpkins. One sign is wrong. For 12, 30, 25 and 8 it must show 30. Correct it.", PUMPKIN, [([12, 30, 25, 8], [30]), ([9, 9, 9, 9], [9]), ([5, 6, 7, 8], [8])], "A new pumpkin wins when it is heavier than the biggest so far.", start="\n".join(PUMPKIN).replace("Weight > Biggest", "Weight < Biggest"), symbols=("process",), checks=["loop"], extra=["Weight < Biggest?", "Biggest ← Count"]),
    dtask("Medium", "The deepest dive", "A diver writes depths as negative numbers. -20 is deeper than -5. The program must show the <strong>lowest</strong> of 3 numbers. It has <strong>two</strong> errors: a bad start and a wrong sign. For -5, -20 and -12 it must show -20.", DIVE, [([-5, -20, -12], [-20]), ([-1, -2, -3], [-3]), ([-9, -4, -6], [-9])], "Delete Deepest ← 0. Start with the first value: INPUT Deepest.", "A lower number is a deeper dive, so use <.", start="\n".join(DIVE_BUG), checks=["decision", "loop"], symbols=("input", "process"), extra=["Depth > Deepest?", "Deepest ← 1"]),
    dtask("Challenge", "How far apart?", "Type the prices of the same toy in 3 shops. Draw the whole program. It shows the difference between the highest price and the lowest price.", RANGE, [([8, 11, 5], [6]), ([7, 7, 7], [0]), ([3, 9, 12], [9])], "The first price is the highest and the lowest so far.", "Show Highest - Lowest after the loop.", extra=["Highest ← 0", "OUTPUT Lowest - Highest"], **LOOP)]},

 {"id": "arrays", "lesson": "arrays-in-a-flowchart", "title": "Lists (arrays)",
  "intro": signs("<p>An <strong>array</strong> is a list of values with one name. All the values have the same data type. Each value is an <strong>element</strong>, and its position is the <strong>index</strong>.</p>"
           "<p>Score holds 4, 8, 6 and 10, and Index is 2:</p>"
           + rows(("Score[Index]", "Score[2]", "8"), ("Score[Index + 1]", "Score[3]", "6"), ("Score[Index] + 1", "8 + 1", "9"), heads=("You write", "It means", "Value")) +
           "<p>In this course the first index is 1. In Python it is 0.</p>") + pc_pseudo(P_LOCKERS, "Fill 4 lockers, and open one"),
  "terms": terms("Array", "Element", "Index"),
  "steps": points("In pseudocode, declare the array first.", "Use a loop variable as the index, from the first to the last position.", "In the loop, INPUT Bag[Index] fills one element each time.", "Use a second loop to read all the elements again.", "Keep the index inside the array. Bag[5] is not there if the last index is 4."),
  "images": [im("array-parts", 470)],
  "example": {"title": "four lockers", "intro": "<p>The loop fills the lockers. Then you open one.</p>", "watch": run(chart("Four lockers", *LOCKERS), {"Locker 3": [*BAGS, 3], "Locker 1": [*BAGS, 1]}, "lockers", pick="Open"),
              "explain": points("One input symbol fills four elements, because Index changes.", "Number is the index of the locker that you open.", "The output is the element, not the index.")},
  "trace": [ntrace("The array is full: Score[1] is 5, Score[2] is 9 and Score[3] is 2. Finish the trace table.", "Double each score", ["Score[1] ← 5", "Score[2] ← 9", "Score[3] ← 2", *count(3, "OUTPUT Score[Index] * 2", name="Index")], ["Index", "OUTPUT"], [], "Double the element, not the index: 10, 18, 4.")],
  "mistakes": [bad("Score[4] when there are 3 scores", "There is no element 4.", "Stop the loop at 3"),
               bad("OUTPUT Index", "This shows the position.", "OUTPUT Score[Index]"),
               bad("Score[Index] + 1 for the next element", "This adds 1 to the value.", "Score[Index + 1]")],
  "remember": REM23[4],
  "practice": [
    dtask("Easy", "The first card", "Three cards go into an array. The program must show the <strong>first</strong> card. For king, ace and ten, it must show king. Correct it.", CARDS, [(["king", "ace", "ten"], ["king"]), ([3, 2, 1], [3]), ([8, 8, 9], [8])], "The first card has the index 1.", start="\n".join(CARDS).replace("Card[1]", "Card[3]"), symbols=("process",), checks=["loop"], extra=["OUTPUT Card[3]", "OUTPUT Index"]),
    dtask("Medium", "Double it", "The board fills an array with 3 numbers. Add a second loop. It shows each number times 2, in the same order.", DOUBLE, [([4, 1, 5], [8, 2, 10]), ([0, 3, 3], [0, 6, 6]), ([10, 20, 30], [20, 40, 60])], "Set Index back to 1 before the second loop.", start=upto(DOUBLE, "Index ← Index + 1"), extra=["OUTPUT Index * 2", "Index ← 3"], **LOOP),
    dtask("Challenge", "Adults on a bus", "The board fills an array with the ages of 4 people. A person of <strong>18 or older</strong> is an adult. Add a counter and a second loop. Show how many adults there are.", AGES, [([20, 18, 17, 5], [2]), ([10, 11, 12, 13], [0]), ([30, 40, 50, 60], [4])], "The counter begins at 0. The second loop goes from 1 to 4.", start=upto(AGES, "Index ← Index + 1"), extra=["Age[Index] > 18?", "Index >= 18?"], **LOOP)]},

 {"id": "linear-searches", "lesson": "linear-search", "title": "Linear search",
  "intro": signs("<p>A <strong>linear search</strong> checks each element in order, from the first one. It stops for one of two reasons:</p>"
           "<ul><li>It finds the value.</li><li>There are no more elements.</li></ul>"
           "<p>A <strong>flag</strong> remembers if it found the value. The end condition uses OR, because one reason is enough:</p>"
           + rows(("Found = TRUE", "Stop, because we have it"), ("Index > 5", "Stop, because we checked all 5"), heads=("Condition", "Why")) +
           "<p>The array does not have to be in order.</p>") + pc_pseudo(P_SEARCH, "Search 5 chests") + python(PY_SEARCH),
  "terms": terms("Linear search", "Flag"),
  "steps": points("Input the value that you want to find.", "Set the flag to FALSE and the index to 1.", "Compare one element with the value.", "If they are the same, show the index and set the flag to TRUE.", "Add 1 to the index.", "Go back, until the flag is TRUE or there are no more elements.", "After the loop, show a message if the flag is still FALSE."),
  "images": [im("linear-search-steps", 440), im("not-here-after-the-loop", 440)],
  "example": {"title": "five treasure chests", "intro": "<p>Look for three different things.</p>", "watch": run(CHESTS, {"ruby": ["ruby"], "coin": ["coin"], "crown": ["crown"]}, "chests", pick="Find"),
              "explain": points("The ruby is in chest 3, so chests 4 and 5 stay closed.", "The coin is in the last chest. The search checks all 5.", "The crown is not there. The flag is still FALSE, so the message comes.")},
  "trace": [ntrace("The array holds cat, dog and fish. You type hen. Finish the trace table.", "Find a pet", ['Pet[1] ← "cat"', 'Pet[2] ← "dog"', 'Pet[3] ← "fish"', *look("Pet", 3, "No")], ["Find", "Found", "Index", "OUTPUT"], ["hen"], "Index goes 1, 2, 3, 4. 4 > 3 is true, so the loop stops. Found never changes.")],
  "mistakes": [bad("\u201cNot here\u201d inside the loop", "One wrong element does not mean that the value is not there.", "Show the message after the loop"),
               bad("UNTIL Found = TRUE", "If the value is not there, the search never stops in time.", "UNTIL Found = TRUE OR Index > 5"),
               bad("AND in place of OR", "Then both reasons must be true.", "Use OR")],
  "remember": REM23[5],
  "practice": [
    dtask("Easy", "The key", "Three keys are on a board. The program shows the place of a key. It never finds the <strong>first</strong> key. For car, bike, door, look for car: it must show 1. Correct it.", KEYS, [(["car", "bike", "door", "car"], [1]), (["car", "bike", "door", "door"], [3]), (["car", "bike", "door", "shed"], ["No key"])], "The search must begin at the first element, so Index begins at 1.", start="\n".join(KEYS).replace("\nIndex ← 1\n", "\nIndex ← 2\n"), symbols=("process",), checks=["loop"], extra=["Index ← 2", "Index ← 0"]),
    dtask("Medium", "Lost toys", "Three toys are in boxes. The program shows the box of a toy, or the word: Lost. It has <strong>two</strong> errors in one condition. For car, doll, kite, look for doll: it must show only 2.", TOYS, [(["car", "doll", "kite", "doll"], [2]), (["car", "doll", "kite", "kite"], [3]), (["car", "doll", "kite", "ball"], ["Lost"])], "One reason is enough to stop, so use OR.", "There are 3 boxes, so stop when Index is more than 3.", start="\n".join(TOYS).replace("Found = TRUE OR Index > 3", "Found = TRUE AND Index > 2"), symbols=("process",), checks=["decision", "loop"], extra=["Found = TRUE AND Index > 2?", "Found = TRUE OR Index > 2?", "Found = TRUE AND Index > 3?"]),
    dtask("Challenge", "How many red balls?", "This search does not stop, because it <strong>counts</strong>. The board fills an array with the colours of 4 balls. Then type one colour. Show how many balls have this colour.", RED, [(["red", "blue", "red", "red", "red"], [3]), (["red", "blue", "red", "red", "blue"], [1]), (["red", "blue", "red", "red", "pink"], [0])], "Check all 4 elements. Add 1 on the Yes path.", "You need no flag here. If the colour is not there, the count is 0.", start=upto(RED, "INPUT Find"), extra=["Ball[Index] = Count?", "Count ← 1"], **LOOP)]},

 {"id": "swaps-and-passes", "lesson": "bubble-sort-one-pass", "title": "Swaps and one pass",
  "intro": signs("<p>To <strong>swap</strong> two values, you need a third variable. We call it Temp. It keeps the first value safe:</p>"
           + rows(("Start", "5", "2", ""), ("Temp ← A", "5", "2", "5"), ("A ← B", "2", "2", "5"), ("B ← Temp", "2", "5", "5"), heads=("Step", "A", "B", "Temp")) +
           "<p>In one <strong>pass</strong>, you compare each element with its neighbour. If the first one is larger, swap them. After one pass, the largest value is last.</p>") + pc_pseudo(P_PASS, "One pass for 4 heights"),
  "terms": terms("Swap", "Pass"),
  "steps": points("Begin with the first pair: Index is 1.", "Compare Height[Index] with Height[Index + 1].", "If the first is larger, swap them. Use Temp.", "Add 1 to the index. Go on to the next pair.", "Stop after the last pair. 4 elements have 3 pairs."),
  "images": [im("swap-with-temp", 560), im("one-pass-three-pairs", 560)],
  "example": {"title": "four penguins", "intro": "<p>The red lines show the pair that the program compares.</p>", "watch": run(chart("One pass", *PASS), {"5, 2, 8, 4": [5, 2, 8, 4], "2, 4, 5, 8": [2, 4, 5, 8]}, "penguins", pick="Line"),
              "explain": points("5 > 2 is true, so they swap.", "5 > 8 is false, so nothing changes.", "8 > 4 is true, so they swap. Now 8 is last.", "2, 4, 5, 8 is in order, so there are no swaps.")},
  "trace": [ntrace("N holds 7, 1 and 5. Do one pass, and finish the trace table.", "One pass, 3 numbers", ["N[1] ← 7", "N[2] ← 1", "N[3] ← 5", *one_pass("N", 2)], ["N[1]", "N[2]", "N[3]", "Index", "Temp"], [], "7 moves two places: first it swaps with 1, and then with 5. The array is now 1, 5, 7.")],
  "mistakes": [bad("A ← B, then B ← A", "The old value of A is lost.", "Temp ← A, A ← B, B ← Temp"),
               bad("FOR Index ← 1 TO 4 with 4 elements", "Height[5] is not there.", "FOR Index ← 1 TO 3"),
               bad("The array is in order after one pass", "Only the largest value is in its place.", "Do more passes")],
  "remember": REM23[6],
  "practice": [
    dtask("Easy", "Shoe sizes", "The program does one pass on 3 shoe sizes. The pass stops too soon. For 40, 38, 36 it must show 38, 36, 40. Correct the condition of the second loop.", SHOES, [([40, 38, 36], [38, 36, 40]), ([35, 36, 37], [35, 36, 37]), ([36, 41, 39], [36, 39, 41])], "3 elements have 2 pairs. So the loop must run for 1 and 2.", start="\n".join(SHOES).replace("FOR Index ← 1 TO 2", "FOR Index ← 1 TO 1"), symbols=("process",), checks=["decision", "loop"], extra=["Index <= 1?"]),
    dtask("Medium", "Change places", "Two friends want to change seats. Draw the whole program. Type the name on the left, and then the name on the right. Swap them. Then show the left name and the right name.", PLACES, [(["Mia", "Tom"], ["Tom", "Mia"]), (["Leo", "Eva"], ["Eva", "Leo"]), ([1, 2], [2, 1])], "Keep the first name in Temp.", symbols=("terminator", "input", "output", "process"), extra=["Right ← Left", "Temp ← Right"]),
    dtask("Challenge", "The smallest coin last", "The board has the loops for 3 coins. Add the pass. This time, the <strong>smallest</strong> value must go to the end. For 5, 1, 10 the row must be 5, 10, 1.", DOWN, [([5, 1, 10], [5, 10, 1]), ([1, 2, 5], [2, 5, 1]), ([10, 5, 1], [10, 5, 1])], "Swap when the first coin is smaller than its neighbour.", start=gap(DOWN, [], ["Coin[Index] < Coin[Index + 1]?", *pair("Coin")]), symbols=("process", "decision"), checks=["decision", "loop"], extra=["Coin[Index] > Coin[Index + 1]?"])]},

 {"id": "bubble-sorts", "lesson": "bubble-sort-passes", "title": "Bubble sort",
  "intro": signs("<p>A <strong>bubble sort</strong> does pass after pass, until a pass has no swaps. Then every pair is fine, so the array is in order.</p>"
           + rows(("Start", "5, 2, 8, 4", ""), ("After pass 1", "2, 5, 4, 8", "2"), ("After pass 2", "2, 4, 5, 8", "1"), ("After pass 3", "2, 4, 5, 8", "0: stop"), heads=("When", "Array", "Swaps")) +
           "<p>The flag Swapped remembers if there was a swap. In pseudocode, the swap can be a procedure. Write it at the start of the code.</p>") + pc_pseudo(P_SWAP, "The subroutine") + pc_pseudo(P_SORT, "The bubble sort") + python(PY_SORT),
  "terms": terms("Bubble sort", "Ascending order", "Descending order"),
  "steps": points("Set Swapped to FALSE at the start of the pass.", "Compare each pair. If the order is wrong, swap them.", "In each swap, set Swapped to TRUE.", "After the pass, look at the flag.", "TRUE: do another pass. FALSE: stop.", "For ascending order, swap when the first is larger (>). For descending order, use <."),
  "images": [im("passes-until-no-swaps", 520)],
  "example": {"title": "the whole line of penguins", "intro": "<p>Swap has its own flowchart. The program jumps there and comes back.</p>", "watch": sub(run(chart("Bubble sort", *SORT), {"5, 2, 8, 4": [5, 2, 8, 4], "2, 4, 5, 8": [2, 4, 5, 8]}, "penguins", pick="Line"), "Swap", *swap_sub("Height")["code"].split("\n")),
              "explain": points("5, 2, 8, 4 needs 3 passes. The last one only checks.", "2, 4, 5, 8 needs 1 pass, because it is in order.")},
  "trace": [ntrace("N holds 3, 8 and 6. Finish the trace table for the whole sort.", "Sort 3 numbers", ["N[1] ← 3", "N[2] ← 8", "N[3] ← 6", *until("Swapped = FALSE?", "Swapped ← FALSE", *count(2, *choose("N[Index] > N[Index + 1]?", [*pair("N"), "Swapped ← TRUE"]), name="Index"))], ["N[1]", "N[2]", "N[3]", "Swapped", "Index", "Temp"], [], "Pass 1 swaps 8 and 6. Pass 2 has no swaps, so the sort stops.", given=2)],
  "mistakes": [bad("Swapped ← FALSE before the big loop", "After one swap it stays TRUE, so the sort never stops.", "Set it at the start of every pass"),
               bad(">= in the comparison", "Two equal values swap for ever.", "Use >"),
               bad("UNTIL Swapped = TRUE", "Then it stops when there is still work to do.", "UNTIL Swapped = FALSE")],
  "remember": REM23[7],
  "practice": [
    stask("Easy", "Stop, or go on?", "One pass is finished. What does the bubble sort do next?", ("Stop", "Another pass"), [("There were 3 swaps", "Another pass"), ("Swapped is FALSE", "Stop"), ("Only the last pair changed places", "Another pass"), ("There were no swaps", "Stop")], "One swap is enough for another pass."),
    dtask("Medium", "Books on a shelf", "4 books must stand from the lowest to the highest number. The sort goes the wrong way, and it stops one pair too soon. For 7, 3, 9, 1 it must show 1, 3, 7, 9. Find the <strong>two</strong> errors.", BOOKS, [([7, 3, 9, 1], [1, 3, 7, 9]), ([4, 3, 2, 1], [1, 2, 3, 4]), ([1, 2, 3, 4], [1, 2, 3, 4])], "4 books have 3 pairs, so use Index <= 3.", "For ascending order, swap when the first is larger.", own=("Swap", swap_sub("Book")["code"].split("\n")), start="\n".join([*read("Book", 4), *bubble("Book", 2, "<"), *show("Book", 4)]), symbols=("process",), checks=["decision", "loop"], extra=["Index <= 2?", "Book[Index] < Book[Index + 1]?"]),
    dtask("Challenge", "Count the swaps", "This program sorts 3 numbers. It must also count the swaps, and show the count at the end. Set the counter after the first loop. Add 1 in each swap. Then show the count. For 3, 2, 1 it must show 3.", SWAPS, [([3, 2, 1], [3]), ([1, 2, 3], [0]), ([2, 1, 3], [1]), ([2, 3, 1], [2])], "Swaps ← 0 goes before the big loop, because it must happen only once.", "Add 1 where the swap is.", start=gap(SWAPS, ["Swaps ← Swaps + 1"], ["Swaps ← 0", "OUTPUT Swaps"]), symbols=("process", "output"), checks=["loop"], extra=["Swaps ← 1", "OUTPUT Swapped"])]},

 {"id": "which-method", "lesson": "race-results", "title": "Which method do I need?",
  "intro": signs("<p>Read the question. Find the words that tell you the method:</p>"
           + rows(("\u201cAltogether\u201d, \u201cin total\u201d", "Totalling", "Total ← Total + Value"), ("\u201cHow many\u201d, \u201chow often\u201d", "Counting", "Count ← Count + 1"), ("\u201cAverage\u201d, \u201cfair share\u201d", "Average", "Total / Count"), ("\u201cLargest\u201d, \u201clatest\u201d, \u201ccheapest\u201d", "Maximum or minimum", "Value > Highest"), ("\u201cWhere\u201d, \u201cis it there?\u201d", "Linear search", "List[Index] = Find"), ("\u201cIn order\u201d, \u201cfirst to last\u201d", "Bubble sort", "List[Index] > List[Index + 1]"), heads=("Words in the question", "Method", "The important line")) +
           "<p>Many problems need two or more methods. A results screen for a race needs them all.</p>"),
  "steps": points("Underline the words that tell you the method.", "Do you need all the values again later? Then use an array.", "Draw one method at a time. Test it before you add the next one.", "Test the first value, the last value, and a value that is not there."),
  "images": [im("which-method", 520)],
  "example": {"title": "the medals", "intro": "<p>A sort puts the fastest time first. So the first three elements win the medals.</p>",
              "watch": sub(run(chart("The medals", *read("Time", 5), *bubble("Time", 4), *show("Time", 3)), {"Race 1": [12, 15, 11, 14, 13], "Race 2": [10, 11, 12, 13, 15]}, "race", pick="Times"), "Swap", *swap_sub("Time")["code"].split("\n")),
              "explain": points("Race 1 is 12, 15, 11, 14, 13. The medals go to 11, 12 and 13.", "In a sorted array, the minimum is the first element and the maximum is the last.")},
  "mistakes": [bad("Sort the array to find one value", "A linear search works without a sort.", "Search it"),
               bad("An array for a simple total", "You need each value only once.", "One variable is enough"),
               bad("Test only the middle value", "Many errors are at the first or the last element.", "Test both ends")],
  "remember": REM23[8],
  "practice": [
    stask("Easy", "Choose the method", "Which method does each job need?", METHODS, [("Show the names from A to Z", "Bubble sort"), ("Find which locker belongs to Sam", "Linear search"), ("Work out how much money is in all the boxes", "Total or count"), ("Work out the usual time of a bus trip", "Average")], "\u201cFrom A to Z\u201d means in order. \u201cWhich locker\u201d asks where something is."),
    dtask("Medium", "Quiz night", "Type the scores of 4 quizzes. Draw the whole program. It shows the <strong>best</strong> score, and then the <strong>average</strong>.", QUIZ, [([6, 9, 7, 10], [10, 8]), ([5, 5, 5, 5], [5, 5]), ([8, 1, 2, 1], [8, 3])], "The first score is the best so far, and it is also the start of the total.", "The word \u201cbest\u201d means maximum here.", extra=["Best ← 0", "Total ← 0", "OUTPUT Total / Count"], **LOOP),
    dtask("Challenge", "Second place", "4 people do a long jump. The <strong>longest</strong> jump wins. The program must show the jump in <strong>second</strong> place. For 3, 6, 4, 5 it must show 5. The sort goes the wrong way, and there is no output yet.", SECOND, [([3, 6, 4, 5], [5]), ([1, 2, 3, 4], [3]), ([7, 7, 2, 1], [7])], "Sort in descending order. Then second place is element 2.", own=("Swap", swap_sub("Jump")["code"].split("\n")), start=gap(whole([*read("Jump", 4), *bubble("Jump", 3, ">"), "OUTPUT Jump[2]"], swap_sub("Jump")), [], ["OUTPUT Jump[2]"]), symbols=("process", "output"), checks=["decision", "loop"], extra=["Jump[Index] > Jump[Index + 1]?", "OUTPUT Jump[1]", "OUTPUT Jump[3]"])]},
]

if __name__ == "__main__":
    b, j = swap_sub("Book"), swap_sub("Jump")      # one repair alone does not pass
    assert result([*read("Book", 4), *bubble("Book", 2), *show("Book", 4)], [4, 3, 2, 1], b) != ["1", "2", "3", "4"] and result([*read("Book", 4), *bubble("Book", 3, "<"), *show("Book", 4)], [7, 3, 9, 1], b) == ["9", "7", "3", "1"]
    assert result([*read("Jump", 4), *bubble("Jump", 3), "OUTPUT Jump[2]"], [3, 6, 4, 5], j) == ["4"]
    save_notes(3, "Section 3 Notes: Standard Methods", "Totalling, counting, averages, maximum and minimum, arrays, linear search and bubble sort, with worked examples, trace tables and tasks.", CONCEPTS, FC2)
