"""Builds content/flowchart-course/notes-3.json (Flowcharts Basic, Section 3 notes: the same theory in full, for revision and printing).
Key word cards, alt text, Remember points and flowcharts come from make_flowchart_section3.py. Run: python3 scripts/make_flowchart_notes3.py
Section 4: from make_flowchart_notes3 import dtask, points."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_flowchart_notes1 import im, save_notes, wrong   # noqa: E402
from make_flowchart_notes2 import ptask   # noqa: E402
from make_flowchart_section3 import (T3, REM3, A, R, S, GATES, CLUB, GATE, LIFT, MUSEUM, PASS, RIDE, TRAIN, begin, chart, choose, grow, out, rows, run, signs)   # noqa: E402

DRAW = ("terminator", "input", "output", "decision")


def terms3(*names):
    return [{"term": T3[n]["word"], "say": T3[n]["say"], "eg": T3[n]["eg"]} for n in names]


def dtask(level, title, text, answer, cases, *explain, symbols=DRAW, **more):
    """A program with a decision, to draw on the notes page."""
    return ptask(level, title, signs(text), answer, cases, *[signs(e) for e in explain], symbols=symbols, checks=["decision"], **more)


def points(*text):
    return [signs(t) for t in text]


def bad(what, why, right):
    return wrong(what, signs(why), right)


FREEZE = ["INPUT Heat", *choose("Heat < 0?", out("Ice"))]
SEATS = ["INPUT Seats", *choose("Seats = 0?", out("Bus is full"))]
BONUS = ["INPUT Points", *choose("Points >= 100?", out("Bonus"))]
SPELL = ["INPUT Marks", *choose("Marks >= 8?", out("Star"), out("Practise"))]
STEPS = ["INPUT Steps", *choose("Steps >= 5000?", out("Goal reached"), out("Walk more"))]
PAGES = ["INPUT Pages", *choose("Pages < 6?", out("Read some more"), out("Well done"))]
FILM = ["INPUT Age", *choose("Age >= 12?", out("Watch"), out("Not yet"))]
BAG = ["INPUT Books", *choose("Books <= 5?", out("Fine"), out("Too many"))]
PARK = ["INPUT Hours", *choose("Hours > 2?", out("Pay"), out("Free"))]
SIZE = ["INPUT Size", *choose("Size < 36?", out("Small"), choose("Size < 42?", out("Medium"), out("Large")))]
POST = ["INPUT Weight", *choose("Weight < 1?", ["Cost ← 2"], choose("Weight < 5?", ["Cost ← 4"], ["Cost ← 9"])), "OUTPUT Cost"]
GUESS = ["INPUT Guess", *choose("Guess = 7?", out("Correct"), choose("Guess < 7?", out("Too low"), out("Too high")))]
TEAM = ["INPUT Age", *choose("Age >= 11 AND Age <= 14?", out("Play"), out("Watch"))]
BATH = ["INPUT Heat", *choose("Heat >= 24 AND Heat <= 27?", out("Good for fish"), out("Change the heat"))]
DICE = ["INPUT Dice", *choose("Dice = 1 OR Dice = 6?", out("Roll again"), out("Next player"))]
POOL = ["INPUT Length", "INPUT Age", *choose("Length < 25?", out("Small pool"), choose("Age < 10?", out("Big pool with an adult"), out("Big pool")))]
BIKE = ["INPUT Days", *choose("Days >= 7?", out("Weekly price"), out("Daily price"))]
SHOPS = ["INPUT Price", "INPUT Money", "Left ← Money - Price", *choose("Left < 0?", out("Not enough"), out("You can buy it"))]

CONCEPTS = [
 {"id": "conditions-and-signs", "lesson": "questions-for-a-computer", "title": "Conditions and signs",
  "intro": signs("<p>A computer cannot look and guess. It needs an exact question about a value, such as <strong>People > 10</strong>. The answer is true or false. This is a <strong>condition</strong>, and it goes in a diamond.</p>"
           "<p>The sign in the middle is a <strong>comparison operator</strong>. There are six:</p>"
           + rows(("=", "equal to", "7 = 7"), ("<>", "not equal to", "7 <> 8"), (">", "more than", "8 > 7"), ("<", "less than", "6 < 7"), (">=", "more than or equal to", "7 >= 7"), ("<=", "less than or equal to", "7 <= 7"), heads=("Sign", "It means", "True example"))
           + "<p>True follows the Yes arrow. False follows the No arrow.</p>"),
  "terms": terms3("Condition", "Comparison operator"),
  "steps": points("Find the variable in the diamond.", "Change it into its value. If People is 11, then People > 10 is 11 > 10.", "Ask: is this true?", "If it is true, follow Yes. If it is false, follow No."),
  "images": [im("condition-parts")],
  "example": {"title": "the lift", "intro": "<p>The lift can hold 10 people. Try 10, then 11.</p>", "watch": run(chart("The lift", *LIFT), {"11": [11], "10": [10]}, "lift", pick="People", own="People"),
              "explain": points("INPUT People: 11 goes into the variable.", "People > 10 becomes 11 > 10. This is true.", "The program follows Yes and shows \u201cToo full\u201d.", "For 10, the condition is 10 > 10. This is false, so nothing shows.")},
  "mistakes": [bad("Is the lift full?", "The computer cannot see the lift. It needs a variable, a sign and a value.", "People > 10?"),
               bad("People is more than 10", "This is a sentence for people. A program needs the sign.", "People > 10?"),
               bad("People > 10 in a rectangle", "It is a question, not something to do.", "People > 10? in a diamond")],
  "remember": REM3[1],
  "practice": [
    dtask("Easy", "Is it ice?", "Water is ice when it is colder than 0 degrees. This program shows \u201cIce\u201d on warm days! Tap the diamond, then tap the right condition.", FREEZE, [([-5], ["Ice"]), ([0], []), ([12], [])], "Colder than 0 means less than 0.", start="\n".join(FREEZE).replace("< 0", "> 0"), symbols=("decision",), extra=["Heat > 0?"]),
    dtask("Medium", "No seats left", "Draw the whole program. You type how many seats are free on a bus. If there are 0, it shows: Bus is full. If not, it shows nothing.", SEATS, [([0], ["Bus is full"]), ([1], []), ([30], [])], "No seats means equal to 0.", "The No arrow goes straight to STOP.", extra=["Seats > 0?"]),
    dtask("Challenge", "Bonus points", "Draw the whole program. A player with 100 points or more sees: Bonus. Other players see nothing.", BONUS, [([100], ["Bonus"]), ([99], []), ([250], ["Bonus"])], "100 is enough, so use >= and not >.", extra=["Points > 100?", "Points = 100?"])]},

 {"id": "two-paths", "lesson": "two-messages", "title": "Two paths",
  "intro": signs("<p>Choosing which steps to do is called <strong>selection</strong>. Put one message on the Yes arrow and another message on the No arrow. Then the user always sees an answer.</p>"
           "<p>The program follows only one path each time. After that, both paths go on to STOP.</p><p>A story has words, not signs. Learn to change them:</p>"
           + rows(("over 50", "Score > 50"), ("under 50", "Score < 50"), ("at least 50", "Score >= 50"), ("up to 50", "Score <= 50"), heads=("Words", "Condition"))),
  "terms": terms3("Selection"),
  "steps": points("Find the question in the story. Look for the word \u201cif\u201d.", "Write the condition in a diamond.", "Draw the Yes arrow and its message.", "Go back to the diamond. Draw the No arrow and its message.", "Join both messages to STOP. Then test one number for each path."),
  "images": [im("one-path")],
  "example": {"title": "pass or try again", "intro": "<p>You need 50 points to pass.</p>", "watch": run(chart("Pass or try again", *PASS), {"80": [80], "20": [20]}, "testscore", pick="Score", own="Score"),
              "explain": points("80 >= 50 is true. The program follows Yes and shows \u201cPass\u201d.", "20 >= 50 is false. The program follows No and shows \u201cTry again\u201d.", "The output on the other path is not used.", "Both paths lead to STOP.")},
  "mistakes": [bad("Two arrows with no labels", "Nobody knows which path is for Yes.", "Label one arrow Yes and one arrow No"),
               bad("The No message has no arrow out", "The run gets stuck there. Every path must lead to STOP.", "Join the message to STOP"),
               bad("At least 50: Score > 50", "At least 50 means that 50 is enough.", "At least 50: Score >= 50")],
  "remember": REM3[2],
  "practice": [
    dtask("Easy", "Spelling test", "A star is for 8 marks or more. For fewer marks, the program should show: Practise. This message is missing. Add it on the No arrow and join it to STOP.", SPELL, [([9], ["Star"]), ([8], ["Star"]), ([7], ["Practise"]), ([0], ["Practise"])], "Tap the diamond before you add the message. Then it gets the No arrow.", symbols=("output",), extra=out("Marks"), **begin(SPELL, *out("Practise"))),
    dtask("Medium", "Step counter", "Draw the whole program. Your goal is 5000 steps or more. The program shows: Goal reached. If you have fewer steps, it shows: Walk more.", STEPS, [([6000], ["Goal reached"]), ([5000], ["Goal reached"]), ([4999], ["Walk more"])], "5000 is enough, so 5000 follows Yes.", extra=["Steps < 5000?"]),
    dtask("Challenge", "Pages in a book", "Draw the whole program. If you read under 6 pages today, it shows: Read some more. If not, it shows: Well done.", PAGES, [([2], ["Read some more"]), ([5], ["Read some more"]), ([6], ["Well done"]), ([8], ["Well done"])], "Under 6 means less than 6. So 6 follows No.", extra=["Pages <= 6?"])]},

 {"id": "edges", "lesson": "edge-values", "title": "Edge values",
  "intro": signs("<p>For the condition <strong>Height >= 140</strong>, the answer changes between 139 and 140. These are the <strong>edge values</strong>. Most mistakes with signs are found here.</p>"
           "<p>Look at the number in the story. Is the number itself a Yes?</p>"
           + rows(("140 or taller", "Yes", "Height >= 140"), ("over 140", "No", "Height > 140"), ("140 or shorter", "Yes", "Height <= 140"), ("under 140", "No", "Height < 140"), heads=("Words", "Is 140 a Yes?", "Condition"))),
  "terms": terms3("Edge value"),
  "steps": points("Find the number in the story.", "Ask: is this number a Yes? If it is, the sign needs the = part.", "Find the first number that changes the answer.", "Test it. Then test the number just below it.", "Test one more number that is far away."),
  "images": [im("edge-values", 400)],
  "example": {"title": "the big wheel", "intro": "<p>The rule is 140 cm or taller. Test both sides of the edge.</p>", "watch": run(chart("The big wheel", *RIDE), {"139": [139], "140": [140]}, "bigwheel", pick="Height", own="Height"),
              "explain": points("139 >= 140 is false, so 139 is too short.", "140 >= 140 is true, because the two numbers are equal.", "With >, a rider of 140 cm is too short. That is a bug.", "A test with 100 and 200 does not find this bug. Only the edge does.")},
  "mistakes": [bad("Test only with 100 and 200", "Both signs give the same answers for these numbers.", "Test with 139 and 140"),
               bad("16 or older: Age > 16", "Now a person who is 16 gets No.", "16 or older: Age >= 16"),
               bad("Age => 16", "The two parts of the sign are the wrong way round.", "Age >= 16")],
  "remember": REM3[3],
  "practice": [
    dtask("Easy", "A film for 12 and over", "The film is for people aged 12 or older. A child who is 12 sees \u201cNot yet\u201d. Find the bug in the diamond and put it right.", FILM, [([12], ["Watch"]), ([11], ["Not yet"]), ([13], ["Watch"])], "12 must be a Yes, so the sign needs the equal part.", start="\n".join(FILM).replace(">= 12", "> 12"), symbols=("decision",), extra=["Age > 12?", "Age < 12?"]),
    dtask("Medium", "Books in a bag", "Draw the whole program. A bag can hold 5 books or fewer. It shows: Fine. For more books, it shows: Too many.", BAG, [([5], ["Fine"]), ([6], ["Too many"]), ([1], ["Fine"])], "5 books are fine. The answer changes at 6.", extra=["Books < 5?", "Books >= 5?"]),
    dtask("Challenge", "Two free hours", "Draw the whole program. Parking is free for 2 hours or less. For more than 2 hours, you pay. The program shows: Pay, or: Free.", PARK, [([2], ["Free"]), ([3], ["Pay"]), ([1], ["Free"])], "2 hours are free, so 2 follows No.", extra=["Hours >= 2?", "Hours < 2?"])]},

 {"id": "more-than-one-question", "lesson": "one-question-after-another", "title": "One question after another",
  "intro": signs("<p>One diamond gives two answers. For three answers, put a second diamond on the No arrow of the first one.</p>"
           "<p>A <strong>range</strong> is all the values from one number to another. At the second diamond, the program already knows part of the range. After No to <strong>Age < 5</strong>, the age is 5 or more. So <strong>Age < 16</strong> finds the range from 5 to 15.</p>"
           + rows(("0 to 4", "Yes", "Not asked", "0"), ("5 to 15", "No", "Yes", "6"), ("16 and over", "No", "No", "10"), heads=("Age", "Age < 5?", "Age < 16?", "Price"))),
  "terms": terms3("Range"),
  "steps": points("Write the ranges in order, from low to high.", "Ask about the first range. Put its answer on the Yes arrow.", "Put the next question on the No arrow.", "The last range needs no question. It is the last No.", "Test both edge values of every range."),
  "images": [im("ticket-ranges", 360)],
  "example": {"title": "train tickets", "intro": "<p>Under 5: free. From 5 to 15: 6 dollars. 16 and over: 10 dollars.</p>", "watch": run(chart("Train tickets", *TRAIN), {"4": [4], "5": [5], "15": [15], "16": [16]}, "train", pick="Age", own="Age"),
              "explain": points("Age 4: the first answer is Yes. The second question is never asked.", "Age 5 and age 15: No, then Yes. The price is 6.", "Age 16: No, then No. The price is 10.", "All the paths join again at OUTPUT Price.")},
  "mistakes": [bad("Ask Age < 16 first, then Age < 5", "A child of 4 is also under 16, so the program stops at the wrong price.", "Ask Age < 5 first, then Age < 16"),
               bad("Three arrows out of one diamond", "A question has only two answers: Yes and No.", "Use two diamonds"),
               bad("Only test age 10", "This tests one path. There are three.", "Test 4, 5, 15 and 16")],
  "remember": REM3[4],
  "practice": [
    dtask("Easy", "Shoe boxes", "Shoes under size 36 are Small. From 36 to 41 they are Medium. From 42 they are Large. The last message is missing. Add it to the second diamond and join it to STOP.", SIZE, [([35], ["Small"]), ([36], ["Medium"]), ([41], ["Medium"]), ([42], ["Large"])], "The last range has no question. It is the No of the last diamond.", symbols=("output",), **begin(SIZE, *out("Large"))),
    dtask("Medium", "Send a parcel", "This program knows only the price for a parcel under 1 kg. From 1 kg to under 5 kg, the cost is 4. For 5 kg or more, it is 9. Finish it.", POST, [([0.5], [2]), ([1], [4]), ([4], [4]), ([5], [9])], "The second diamond goes on the No arrow.", "Both new prices join OUTPUT Cost.", symbols=("decision", "process"), extra=["Weight > 5?"], **begin(POST, "Weight < 5?", "Cost ← 4", "Cost ← 9")),
    dtask("Challenge", "Guess my number", "Draw the whole program. The secret number is 7. You type a guess. It shows: Correct, Too low or Too high.", GUESS, [([7], ["Correct"]), ([6], ["Too low"]), ([8], ["Too high"]), ([1], ["Too low"])], "First ask if the guess is equal to 7.", "If it is not, ask if it is less than 7.", extra=["Guess <> 7?"])]},

 {"id": "and-and-or", "lesson": "and-or", "title": "AND and OR",
  "intro": signs("<p>You can join two conditions in one diamond.</p><ul><li><strong>AND:</strong> both must be true. Use it for a range, such as 8 to 12.</li><li><strong>OR:</strong> one true condition is enough. Use it when there are two ways to get a Yes.</li></ul>"
           + rows(("True", "True", "True", "True"), ("True", "False", "False", "True"), ("False", "True", "False", "True"), ("False", "False", "False", "False"), heads=("First", "Second", "AND", "OR"))
           + '<p>Logic gates use the same rules. See <a href="../logic-course/index.html">Logic Gates Basic</a>.</p>'),
  "terms": terms3("AND", "OR"),
  "steps": points("Write the two conditions on paper.", "Ask: must both be true, or is one enough?", "Join them with AND or with OR.", "Write the variable name in both conditions.", "Work out each condition on its own. Then join the two answers.", "Test the edge values at both ends."),
  "images": [im("and-range", 420), im("or-range", 420)],
  "example": {"title": "the chess club", "intro": "<p>The club is for ages 8 to 12.</p>", "watch": run(chart("The chess club", *CLUB), {"7": [7], "8": [8], "12": [12], "13": [13]}, "club", pick="Age", own="Age"),
              "explain": points("Age 7: 7 >= 8 is false. One false is enough, so the answer is No.", "Age 8: 8 >= 8 is true and 8 <= 12 is true. The answer is Yes.", "Age 12: both are true again.", "Age 13: 13 <= 12 is false, so the answer is No.")},
  "watch": run(chart("The museum", *MUSEUM), {"4": [4], "5": [5], "64": [64], "65": [65]}, "museum", pick="Age", own="Age"),
  "mistakes": [bad("Age >= 8 AND <= 12", "The second condition has no variable, so the computer cannot read it.", "Age >= 8 AND Age <= 12"),
               bad("8 <= Age <= 12", "The computer can compare only two values at a time.", "Age >= 8 AND Age <= 12"),
               bad("Age >= 8 OR Age <= 12", "Every number is 8 or more, or 12 or less. So everyone gets Yes.", "Age >= 8 AND Age <= 12")],
  "remember": REM3[5],
  "practice": [
    dtask("Easy", "Football team", "The team is for ages 11 to 14. But this program lets everyone play! Find the bug in the diamond.", TEAM, [([11], ["Play"]), ([10], ["Watch"]), ([14], ["Play"]), ([15], ["Watch"])], "Both conditions must be true, so use AND.", start="\n".join(TEAM).replace(" AND ", " OR "), symbols=("decision",), extra=["Age >= 11 OR Age <= 14?"]),
    dtask("Medium", "Fish tank", "Draw the whole program. These fish like water from 24 to 27 degrees. It shows: Good for fish, or: Change the heat.", BATH, [([24], ["Good for fish"]), ([23], ["Change the heat"]), ([27], ["Good for fish"]), ([28], ["Change the heat"])], "From 24 to 27 is a range, so use AND.", "Both 24 and 27 are fine, so both signs need the equal part.", extra=["Heat > 24 AND Heat < 27?"]),
    dtask("Challenge", "Roll again", "Draw the whole program. In a game, you roll again if the dice shows 1 or 6. If not, it is the next player. It shows: Roll again, or: Next player.", DICE, [([1], ["Roll again"]), ([6], ["Roll again"]), ([2], ["Next player"]), ([5], ["Next player"])], "One dice cannot be 1 and 6 at the same time. So use OR.", extra=["Dice = 1 AND Dice = 6?"])]},

 {"id": "plan-decisions", "lesson": "theme-park-gate", "title": "Plan a program that decides",
  "intro": signs("<p>Some programs have more than one input and more than one question. Write the rules in a table first. Then choose the order of the questions.</p>"
           "<p><strong>Problem:</strong> The gate of a big wheel must check the height and the age of each rider.</p>"
           + rows(("Under 120 cm", "Any age", "Too short"), ("120 cm or more", "Under 12", "Ride with an adult"), ("120 cm or more", "12 or older", "Ride alone"), heads=("Height", "Age", "Message"))
           + "<p>Height comes first, because a rider who is too short cannot ride at any age.</p>"),
  "steps": points("Read all the rules. Count the messages.", "Draw an input for each value.", "Ask first about the rule that stops everything else.", "Put the next question on the No arrow.", "Make a list of tests: every path and every edge value.", "Run them all. If one is wrong, look at the sign first."),
  "example": {"title": "theme park gate", "intro": "<p>Press Next symbol to draw it.</p>",
              "grow": grow(chart("Theme park gate", *GATE), "Every flowchart begins with START.", "The first value: the height.", "The second value: the age. Now the program knows everything it needs.", "Under 120 means less than 120. A rider of 120 cm is tall enough.",
                           "Yes: the ride is not safe for this rider. No more questions.", "No: the rider is tall enough. Now ask about the age.", "Yes: a child under 12 needs an adult.", "No: this rider is 12 or older.", "All three paths go to STOP. Now test them."),
              "explain": points("There are three messages, so there are two diamonds.", "119 and 15 gives Too short. The age does not help.", "120 and 11 gives Ride with an adult.", "120 and 12 gives Ride alone.")},
  "mistakes": [bad("Ask about the age first", "A rider of 119 cm who is 8 sees \u201cRide with an adult\u201d. That is not safe.", "Ask about the height first"),
               bad("Height <= 120?", "A rider of 120 cm is tall enough, but this says Too short.", "Height < 120?"),
               bad("Test only one rider", "You test one path. The other two can still have bugs.", "Test 119, 120, 11 and 12")],
  "remember": REM3[6],
  "practice": [
    dtask("Easy", "Rent a bike", "Draw the whole program. If you rent a bike for 7 days or more, it shows: Weekly price. If not, it shows: Daily price.", BIKE, [([7], ["Weekly price"]), ([6], ["Daily price"]), ([14], ["Weekly price"])], "The edge values are 6 and 7.", extra=["Days > 7?"]),
    dtask("Medium", "Do I have enough?", "Draw the whole program. Type the price, then your money. First work out what is left. If it is less than 0, show: Not enough. If not, show: You can buy it.", SHOPS, [([10, 12], ["You can buy it"]), ([10, 10], ["You can buy it"]), ([10, 9], ["Not enough"])], "The sum comes before the question, because the condition uses Left.", "If nothing is left, you still have enough.", symbols=(*DRAW, "process"), extra=["Left <= 0?"]),
    dtask("Challenge", "Swimming pool", "Draw the whole program. Type how many metres a child can swim, then the age. Under 25 metres: Small pool. If a child can swim 25 metres or more and is under 10: Big pool with an adult. If not: Big pool.", POOL, [([25, 10], ["Big pool"]), ([24, 12], ["Small pool"]), ([25, 9], ["Big pool with an adult"]), ([24, 8], ["Small pool"])], "It works like the gate: the first question is about safety.", "Then the second question is about the age.", extra=["Length <= 25?", "Age <= 10?"])]},
]

if __name__ == "__main__":
    save_notes(3, "Section 3 Notes: Programs That Decide", "Conditions, comparison signs, edge values, ranges, AND and OR, with worked examples and programs to draw.", CONCEPTS)
