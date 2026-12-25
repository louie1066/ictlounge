"""Builds content/flowchart-course/section-3.json (Flowcharts Basic, Section 3 Programs That Decide). Run: python3 scripts/make_flowchart_section3.py
Key words, Remember boxes and the project were approved by Mark (claude/flowchart-course-section3-proposal.md). The helpers are in make_flowchart_section1.py and 2.

New here:
  signs(html)               text with > and < in it, ready for HTML. A sign must have a space (or a tag) on both sides
  program(..., asks=True)   a draw task that must have a decision. A case may show nothing: ([10], [])
Section 4: from make_flowchart_section3 import signs, lesson, choose, both_ways."""
import re

from make_flowchart_section1 import ALT, chart, choose, fill, grow, img, laid_out, quiz, rows, save, true_false
from make_flowchart_section1 import learn as learn1
from make_flowchart_section2 import program as program2, run


def signs(html):
    html = re.sub(r"(<td>(?:<strong>)?)(\w+) (<=|>=|<>|<|>|=) (\w+)(?=</|[ ,])", "\\1\\2\u00a0\\3\u00a0\\4", html)      # a condition in a table stays on one line
    return re.sub(r"(?<=[\s>])(<=|>=|<>|<|>)(?=[\s,.]|</)", lambda m: m[0].replace("<", "&lt;").replace(">", "&gt;"), html)


def learn(title, html, **more):
    return learn1(title, signs(html), **more)


def program(title, html, answer, hint, cases, asks=True, symbols=("terminator", "input", "output", "decision"), **more):
    return program2(title, signs(html), answer, hint, cases, symbols=symbols, checks=["decision"] if asks else (), **more)


T3 = {
    "Condition": {"word": "Condition", "say": "A question that is true or false.", "eg": "People > 10"},
    "Comparison operator": {"word": "Comparison operator", "say": "A sign that compares two values.", "eg": "= <> < > <= >="},
    "Selection": {"word": "Selection", "say": "Choosing which steps to do.", "eg": "Pass or Try again"},
    "Edge value": {"word": "Edge value", "say": "A value where the answer changes, or the value next to it.", "eg": "139 and 140"},
    "Range": {"word": "Range", "say": "All the values from one number to another.", "eg": "5 to 15"},
    "AND": {"word": "AND", "say": "Joins two conditions. Both must be true.", "eg": "Age >= 8 AND Age <= 12"},
    "OR": {"word": "OR", "say": "Joins two conditions. One true condition is enough.", "eg": "Age < 5 OR Age >= 65"},
}
REM3 = {k: [signs(x) for x in v] for k, v in {
    1: ["A condition goes in a diamond.", "True follows the Yes arrow. False follows the No arrow."],
    2: ["The program follows only one path each time.", "Test both paths."],
    3: ["<strong>></strong> means more than. <strong>>=</strong> means more than or equal to.", "Test the edge value and the number just below it."],
    4: ["The program asks the second question only if the first path leads to it.", "The order of the questions matters."],
    5: ["AND needs both. OR needs one or both.", "Write the variable name in both conditions."],
    6: ["Test every path and every edge value."],
}.items()}
ALT.update({
    "condition-parts": "The parts of the condition People > 10. People is the variable. The sign means more than. 10 is the number to compare with. Below: 11 > 10 is true, so follow Yes. 10 > 10 is false, so follow No.",
    "one-path": "A diamond asks Score >= 50? The Yes arrow goes down to OUTPUT Pass. The No arrow goes right to OUTPUT Try again. Only one of the two outputs is done.",
    "edge-values": "A number line for Height >= 140. 138 and 139 are red and say No. 140, 141 and 142 are green and say Yes. The answer changes between 139 and 140, so these are the edge values.",
    "ticket-ranges": "A bar in three parts for age and ticket price. Ages 0 to 4 pay 0. Ages 5 to 15 pay 6. Ages 16 and over pay 10. The edge values are 4, 5, 15 and 16.",
    "and-range": "A table of ticks and crosses for ages 7, 8, 12 and 13. Age >= 8 is true for 8, 12 and 13. Age <= 12 is true for 7, 8 and 12. With AND, only 8 and 12 are true.",
    "or-range": "A table of ticks and crosses for ages 4, 5, 64 and 65. Age < 5 is true only for 4. Age >= 65 is true only for 65. With OR, both 4 and 65 are true.",
})


def remember3(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM3[n])


def out(words):
    return [f'OUTPUT "{words}"']


LIFT = ["INPUT People", *choose("People > 10?", out("Too full"))]
LIVES = ["INPUT Lives", *choose("Lives = 0?", out("Game over"))]
BATTERY = ["INPUT Battery", *choose("Battery < 20?", out("Charge me"))]
CASE = ["INPUT Weight", *choose("Weight > 20?", out("Too heavy"))]
PASS = ["INPUT Score", *choose("Score >= 50?", out("Pass"), out("Try again"))]
SHOP = ["INPUT Spent", *choose("Spent >= 30?", out("Free delivery"), out("Pay for delivery"))]
QUIZ = ["INPUT Answer", *choose("Answer <> 12?", out("Wrong"), out("Right"))]
GAME = ["INPUT Money", *choose("Money >= 8?", out("Buy the game"), out("Save more"))]
RIDE = ["INPUT Height", *choose("Height >= 140?", out("Ride"), out("Too short"))]
RIDE_WRONG = ["INPUT Height", *choose("Height > 140?", out("Ride"), out("Too short"))]
JUMP = ["INPUT Age", *choose("Age >= 13?", out("Come in"), out("Too young"))]
SPEED = ["INPUT Speed", *choose("Speed > 30?", out("Slow down"), out("Good speed"))]
TRAIN = ["INPUT Age", *choose("Age < 5?", ["Price ← 0"], choose("Age < 16?", ["Price ← 6"], ["Price ← 10"])), "OUTPUT Price"]
TRAIN_SWAP = ["INPUT Age", *choose("Age < 16?", ["Price ← 6"], choose("Age < 5?", ["Price ← 0"], ["Price ← 10"])), "OUTPUT Price"]
MEDAL = ["INPUT Points", *choose("Points >= 90?", out("Gold"), choose("Points >= 70?", out("Silver"), out("Well done")))]
CLOTHES = ["INPUT Heat", *choose("Heat < 10?", out("Coat"), choose("Heat < 20?", out("Jumper"), out("T-shirt")))]
CLUB = ["INPUT Age", *choose("Age >= 8 AND Age <= 12?", out("Join"), out("Sorry"))]
CLUB_HALF = ["INPUT Age", *choose("Age >= 8?", out("Join"), out("Sorry"))]
CLUB_OR = ["INPUT Age", *choose("Age >= 8 OR Age <= 12?", out("Join"), out("Sorry"))]
MUSEUM = ["INPUT Age", *choose("Age < 5 OR Age >= 65?", out("Free"), out("Pay"))]
PLANTS = ["INPUT Heat", *choose("Heat >= 18 AND Heat <= 25?", out("Happy plants"), out("Change the heat"))]
KITE = ["INPUT Wind", *choose("Wind < 10 OR Wind > 40?", out("Stay at home"), out("Fly the kite"))]
KART = ["INPUT Laps", "INPUT Seconds", *choose("Laps < 3?", out("Keep going"), choose("Seconds <= 60?", out("Fast"), out("Finished")))]
GATE1 = ["INPUT Height", *choose("Height < 120?", out("Too short"), out("Ride alone"))]
GATE = ["INPUT Height", "INPUT Age", *choose("Height < 120?", out("Too short"), choose("Age < 12?", out("Ride with an adult"), out("Ride alone")))]
S, A, R = ["Too short"], ["Ride with an adult"], ["Ride alone"]
GATES = [([120, 12], R), ([120, 11], A), ([119, 15], S), ([119, 8], S), ([150, 11], A), ([150, 12], R)]


def gate_start():
    """Part 1 of the project with no No path yet. STOP is low, so there is room for the new symbols above it."""
    c = laid_out("\n".join(["INPUT Height", *choose("Height < 120?", out("Too short"))]), drop=("Height < 120?", "STOP"))
    next(s for s in c["shapes"] if s["text"] == "STOP")["y"] += 230
    return c


def begin(code, *drop):
    """A start for the board: the finished flowchart, without some symbols."""
    return {"start": laid_out("\n".join(code)), "without": list(drop)}


LESSONS = [
 {"id": "questions-for-a-computer", "title": "Questions a Computer Can Answer", "summary": "Turn an everyday question into a condition with a sign such as > or =, and work out if it is true or false.", "steps": [
    learn("Is the lift too full?",
          "<p>A lift can hold 10 people. You look inside and see 11 people. You know at once that the lift is too full.</p>"
          "<p>A computer cannot look and guess. It needs a value and an exact question: <strong>People > 10</strong>. This says: is the number of people more than 10?</p>"
          "<p>The answer is only ever <strong>true</strong> or <strong>false</strong>. A question like this is called a <strong>condition</strong>.</p><!--term-->",
          terms=[T3["Condition"]], cheat=[{"code": "Condition", "say": "A question that is true or false"}]),
    learn("The parts of a condition",
          "<p>A condition goes in a <strong>diamond</strong>, like every decision. It has three parts: a variable, a sign, and something to compare with.</p>"
          "<p>If the condition is <strong>true</strong>, follow the <strong>Yes</strong> arrow. If it is <strong>false</strong>, follow the <strong>No</strong> arrow.</p>",
          image=img("condition-parts"), cheat=[{"code": "True", "say": "Follow the Yes arrow"}, {"code": "False", "say": "Follow the No arrow"}]),
    learn("Six signs",
          "<p>The sign tells the computer how to compare. It is called a <strong>comparison operator</strong>. There are six.</p><!--term-->"
          + rows(("=", "equal to", "7 = 7", "7 = 8"), ("<>", "not equal to", "7 <> 8", "7 <> 7"), (">", "more than", "8 > 7", "7 > 7"), ("<", "less than", "6 < 7", "7 < 7"),
                 (">=", "more than or equal to", "7 >= 7", "6 >= 7"), ("<=", "less than or equal to", "7 <= 7", "8 <= 7"), heads=("Sign", "It means", "True", "False")) +
          "<p><strong>Tip:</strong> the small, pointed end of < and > points to the smaller number.</p>",
          terms=[T3["Comparison operator"]], cheat=[{"code": "= <>", "say": "Equal to, not equal to"}, {"code": "> <", "say": "More than, less than"}, {"code": ">= <=", "say": "More than or equal to, less than or equal to"}]),
    learn("How to work out a condition",
          "<p>Change the variable into its value. Then ask: is this true?</p>"
          + rows(("Look at the condition", "People > 10", "People > 10"), ("Put in the value", "11 > 10", "10 > 10"), ("Is it true?", "True", "False"), ("Which arrow?", "Yes", "No"), heads=("Step", "People is 11", "People is 10")) +
          "<p>Look at 10 > 10. The two numbers are the same, so 10 is not <strong>more than</strong> 10. That is good: 10 people can use the lift.</p>",
          cheat=[{"code": "11 > 10", "say": "Put the value in, then ask: is it true?"}]),
    learn("How to read a program that decides",
          "<p>Say the diamond as a question: \u201cIs People more than 10?\u201d</p><!--flow-->"
          + rows(("11", "11 > 10 is true", "Yes", "Too full"), ("10", "10 > 10 is false", "No", "Nothing"), heads=("Input", "Condition", "Arrow", "The screen shows")) +
          "<p>The No arrow goes past the output. So the screen stays empty.</p>", chart=chart("The lift", *LIFT)),
    learn("Worked example: from a story to a program",
          "<p><strong>Story:</strong> You type how many lives a player has. If there are no lives left, the program shows \u201cGame over\u201d.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(chart("No lives left", *LIVES), "Every flowchart begins with START.", "The program must know the number of lives. A value goes in, so draw a parallelogram.",
                    "The word \u201cif\u201d tells you there is a condition. No lives means 0, so use the sign for equal to. Draw a diamond.", "What happens when it is true? Draw the Yes arrow and show the message.",
                    "When it is false, there is nothing to show. The No arrow goes straight to STOP.")),
    learn("Watch it run",
          "<p>Choose a number, or type your own number and press <strong>Go</strong>. Watch the value go into the condition.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 10 and 11 are next to each other, but they take different arrows.</p>",
          watch=run(chart("The lift", *LIFT), {"11": [11], "10": [10]}, "lift", pick="People", own="People")),
    quiz("A phone shows a message when its battery is low. The input is 20. What does the screen show?", ["Nothing", "Charge me", "20", "Battery"], 1,
         "20 < 20 is false, because 20 is not less than 20. The No arrow goes past the message. Now press Play and watch.", title="Predict, then run", watch=run(chart("A phone battery", *BATTERY), {"20": [20], "19": [19]}, pick="Battery", wait=True)),
    quiz("Which sign means \u201cnot equal to\u201d?", ["<>", "=", ">=", "<"], 2, "The sign <> is made of less than and more than. If a number is less or more, it is not equal."),
    quiz("Which condition is true?", ["7 <= 7", "7 > 7", "7 < 7", "7 <> 7"], 0, "The sign <= means less than or equal to. 7 is equal to 7, so it is true."),
    fill("Tap the words to finish each sentence.", ["A condition is true or [[false]].", "It goes in a [[diamond]].", "If it is true, follow the [[Yes]] arrow.", "8 [[>]] 5 is true."], ["rectangle", "<"],
         "A condition has two answers, and each answer has its own arrow."),
    program("Your turn: mend the lift",
            "<p>The lift can hold 10 people. But this flowchart has the wrong condition. Tap <strong>Run</strong> and type 11. It shows nothing!</p>"
            "<ol><li>Tap the diamond.</li><li>Tap the right condition.</li><li>Run it again with 11. You should see: Too full.</li><li>Tap <strong>Submit</strong>.</li></ol>",
            LIFT, "Too full means more than 10 people.", [([11], ["Too full"]), ([10], []), ([3], [])], start="\n".join(LIFT).replace("> 10", "< 10"), symbols=("decision",), extra=["People < 10?", "People = 10?"], scene="lift", done="Now 10 people can go up, and 11 people cannot."),
    program("Your turn: the heavy suitcase",
            "<p>Draw the whole program. The board is empty.</p><p><strong>Story:</strong> At the airport, a suitcase can weigh 20 kg. You type the weight. If it is more than 20, the screen shows: Too heavy.</p>"
            "<ol><li>Add START and the input.</li><li>Tap <strong>Decision</strong> and choose its words.</li><li>Tap <strong>Output</strong>. It gets the Yes arrow.</li><li>Add STOP.</li><li>Tap the diamond. Find <strong>Join an arrow to</strong> under the board. Choose STOP. This is the No arrow.</li></ol>",
            CASE, "The diamond needs two arrows. Yes goes to the message, and No goes to STOP.", [([25], ["Too heavy"]), ([20], []), ([8], [])], extra=["Weight < 20?"], done="Your program can decide!"),
    remember3(1, "You can now ask a question that a computer can answer.")]},

 {"id": "two-messages", "title": "Two Messages: Yes and No", "summary": "Give a program two paths, so that it shows one message for Yes and a different message for No.", "steps": [
    learn("Did I pass?",
          "<p>You take a test. You need 50 points to pass. A program shows <strong>Pass</strong> if you have enough points.</p>"
          "<p>But what if you have 20 points? If the screen stays empty, you may think that the program is broken. It is better to show a second message: <strong>Try again</strong>.</p>"
          "<p>The program chooses between two paths. This is called <strong>selection</strong>.</p><!--term-->",
          terms=[T3["Selection"]], cheat=[{"code": "Selection", "say": "Choosing which steps to do"}]),
    learn("One path each time",
          "<p>Put one message on the Yes arrow and the other on the No arrow. Then both paths go on to STOP.</p>"
          "<p>Each time it runs, the program follows <strong>only one</strong> path. So it can never show both messages.</p>",
          image=img("one-path"), cheat=[{"code": "Two paths", "say": "A message for Yes and a message for No"}]),
    learn("From words to a condition",
          "<p>Stories do not use signs. They use words. Learn the sign for each one.</p>"
          + rows(("more than 50, over 50", "Score > 50"), ("less than 50, under 50", "Score < 50"), ("50 or more, at least 50", "Score >= 50"), ("50 or less, up to 50", "Score <= 50"), ("exactly 50", "Score = 50"), ("not 50", "Score <> 50"), heads=("Words in the story", "Condition")) +
          "<p>You need 50 points to pass. So 50 is enough, and more than 50 is enough too. The condition is <strong>Score >= 50</strong>.</p>",
          cheat=[{"code": "Score >= 50", "say": "50 or more"}, {"code": "Score < 50", "say": "Under 50"}]),
    learn("How to read two paths",
          "<p>Read the flowchart two times. Use one number for Yes and one number for No.</p><!--flow-->"
          + rows(("80", "80 >= 50 is true", "Yes", "Pass"), ("20", "20 >= 50 is false", "No", "Try again"), heads=("Input", "Condition", "Arrow", "The screen shows")), chart=chart("Pass or try again", *PASS)),
    learn("Worked example: draw two paths",
          "<p><strong>Story:</strong> A shop brings your shopping to your home. If you spend 30 dollars or more, it is free. If not, you pay for it.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(chart("Delivery", *SHOP), "Every flowchart begins with START.", "The program needs to know how much you spent. Draw an input.", "\u201c30 or more\u201d means 30 is enough. So the sign is more than or equal to.",
                    "Draw the Yes arrow. This message is for 30 dollars or more.", "Go back to the diamond. Draw the No arrow. This message is for less than 30 dollars.", "Both paths go to STOP. Test it with 40, then with 10.")),
    learn("Watch it run",
          "<p>Choose a score, or type your own score. The green path shows the way that the program goes.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the output on the other path is never used.</p>",
          watch=run(chart("Pass or try again", *PASS), {"80": [80], "20": [20]}, "testscore", pick="Score", own="Score")),
    quiz("The labels Yes and No have changed places in this flowchart. The score is 80. What does the screen show?", ["Try again", "Pass", "Pass and Try again", "Nothing"], 0,
         "80 >= 50 is true, so the program follows Yes. But the Yes arrow now goes to Try again. Press Play and watch.", title="Predict, then run",
         watch=run({"name": "Yes and No have changed places", "chart": laid_out("\n".join(PASS), swap="Score >= 50?")}, {"80": [80]}, "testscore", oops=["80"], wait=True)),
    quiz("The question is: what is 6 * 2? You type 12. What does this program show?", ["Right", "Wrong", "12", "Nothing"], 1,
         "The sign <> means not equal to. 12 <> 12 is false, so the program follows No. Press Play and watch.", title="Predict, then run", watch=run(chart("A sum to answer", *QUIZ), {"12": [12], "8": [8]}, pick="Answer", wait=True)),
    quiz("\u201cChildren under 10 get a balloon.\u201d Which condition is right?", ["Age < 10", "Age > 10", "Age <= 10", "Age = 10"], 2, "Under 10 means less than 10. A child who is 10 does not get a balloon."),
    fill("Tap the words to finish each sentence.", ["Choosing which steps to do is called [[selection]].", "The program follows only [[one]] path.", "At least 50 means 50 or [[more]].", "Both paths go on to [[STOP]]."], ["two", "less"],
         "One question, two paths and one message each time."),
    program("Your turn: the missing message",
            "<p>This program says nothing when you do not pass. Tap <strong>Run</strong> and type 20 to see.</p>"
            "<ol><li>Tap the diamond.</li><li>Tap <strong>Output</strong>. The new symbol gets the No arrow.</li><li>Tap the right words.</li><li>Find <strong>Join an arrow to</strong> under the board. Choose STOP.</li></ol>",
            PASS, "Tap the diamond first. After you add the message, it still needs an arrow to STOP.", [([80], ["Pass"]), ([50], ["Pass"]), ([49], ["Try again"]), ([20], ["Try again"])], symbols=("output",), extra=out("Score"), scene="testscore", done="Now everyone gets a message.", **begin(PASS, *out("Try again"))),
    program("Your turn: can I buy it?",
            "<p>Draw the whole program.</p><p><strong>Story:</strong> A game costs 8 dollars. You type how much money you have. If you have 8 or more, it shows: Buy the game. If not, it shows: Save more.</p>"
            "<ol><li>Draw START, the input and the decision.</li><li>Tap <strong>Output</strong> for the Yes message. Then add STOP.</li><li>Tap the diamond. Add the No message.</li><li>Join the No message to STOP.</li></ol>",
            GAME, "With 8 dollars you can buy the game. So 8 must follow Yes.", [([10], ["Buy the game"]), ([8], ["Buy the game"]), ([7], ["Save more"])], extra=["Money > 8?"], done="Your program always has an answer."),
    remember3(2, "You can now make a program with two paths.")]},

 {"id": "edge-values", "title": "Edge Values", "summary": "Find the number where the answer changes, choose the right sign, and test on both sides of it.", "steps": [
    learn("Exactly 140 cm",
          "<p>You want to ride the big wheel. The sign says: \u201cYou must be 140 cm or taller.\u201d You are <strong>exactly</strong> 140 cm. Can you ride?</p>"
          "<p>Yes! The words \u201cor taller\u201d mean that 140 is enough. But a friend who is 139 cm cannot ride.</p>"
          "<p>The answer changes between 139 and 140. These two numbers are <strong>edge values</strong>.</p><!--term-->",
          terms=[T3["Edge value"]], image=img("edge-values", 400), cheat=[{"code": "Edge value", "say": "A value where the answer changes, or the value next to it"}]),
    learn("More than, or more than or equal to?",
          "<p>The signs > and >= look almost the same. Only one number shows the difference.</p>"
          + rows(("139", "139 > 140 is false", "139 >= 140 is false"), ("<strong>140</strong>", "<strong>140 > 140 is false</strong>", "<strong>140 >= 140 is true</strong>"), ("141", "141 > 140 is true", "141 >= 140 is true"), heads=("Height", "With >", "With >=")) +
          "<p>For 139 and 141, both signs give the same answer. For 140, they do not. So always test with the edge value.</p>",
          cheat=[{"code": "140 >= 140", "say": "True: 140 is equal to 140"}, {"code": "140 > 140", "say": "False: 140 is not more than 140"}]),
    learn("Ask: is the number itself in?",
          "<p>To choose the sign, take the number in the story. Ask: is this number a Yes or a No?</p>"
          + rows(("140 cm or taller", "Yes", ">="), ("over 140 cm", "No", ">"), ("5 books or fewer", "Yes", "<="), ("under 5 books", "No", "<"), heads=("Words", "Is the number itself a Yes?", "Sign")) +
          "<p>If the number is a Yes, the sign needs the <strong>=</strong> part.</p>",
          cheat=[{"code": "or more, or less", "say": "The number is in, so the sign has ="}]),
    learn("Which numbers do I test?",
          "<p>Find the first number that changes the answer. Test it. Then test the number just below it.</p>"
          + rows(("Height >= 140", "140", "139"), ("Age >= 13", "13", "12"), ("Speed > 30", "31", "30"), ("Age < 5", "5", "4"), heads=("Condition", "The answer changes at", "Just below")) +
          "<p>Look at Speed > 30. The number 30 is still a No. The first Yes is 31.</p>"
          "<p>Test one more number that is far from the edge, such as 100.</p>",
          cheat=[{"code": "139 and 140", "say": "Test both sides of the edge"}]),
    learn("Worked example: the trampoline park",
          "<p><strong>Story:</strong> The park is for people aged 13 or older. The program shows \u201cCome in\u201d or \u201cToo young\u201d.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(chart("Trampoline park", *JUMP), "Every flowchart begins with START.", "The program needs the age. Draw an input.", "Is 13 a Yes? \u201c13 or older\u201d means that it is. So the sign has the equal part.",
                    "Draw the Yes arrow for everyone who is 13 or older.", "Draw the No arrow for everyone who is 12 or younger.", "Test the edge: 12 gives Too young, and 13 gives Come in.")),
    learn("Watch it run",
          "<p>Begin with 139, then choose 140. You can type other heights too.</p><!--flow-->"
          "<p><strong>What to notice:</strong> one centimetre more, and the rider takes the other path.</p>",
          watch=run(chart("The big wheel", *RIDE), {"139": [139], "140": [140]}, "bigwheel", pick="Height", own="Height")),
    quiz("Look at the sign in this diamond. The rule is \u201c140 cm or taller\u201d. The rider is 140 cm. What does the screen show?", ["Too short", "Ride", "140", "Nothing"], 0,
         "140 > 140 is false, so the program says Too short. The rule says 140 can ride, so this is a bug. Press Play. Then try 141.", title="Predict, then run", watch=run(chart("The big wheel with a bug", *RIDE_WRONG), {"140": [140], "141": [141]}, "bigwheel", pick="Height", oops=["140"], wait=True)),
    quiz("The condition is Score >= 50. Which two numbers test the edge?", ["49 and 50", "0 and 100", "50 and 51", "10 and 90"], 2, "50 is the first Yes, and 49 is the last No. The answer changes between them."),
    quiz("A bag can hold 5 books or fewer. Which condition is true when the bag is fine?", ["Books <= 5", "Books < 5", "Books >= 5", "Books = 5"], 1, "5 books are fine, so the sign needs the equal part. Fewer than 5 is fine too."),
    true_false("12 > 12 is true.", False, "12 is equal to 12. It is not more than 12. But 12 >= 12 is true."),
    fill("Tap the missing signs and numbers.", ["16 or older: Age [[>=]] 16", "Over 16: Age [[>]] 16", "Under 16: Age [[<]] 16", "Test Age >= 16 with [[15]] and [[16]]."], ["<=", "17"],
         "\u201cOr older\u201d lets 16 in. \u201cOver\u201d and \u201cunder\u201d do not."),
    program("Your turn: mend the big wheel",
            "<p>The rule is: 140 cm or taller. A rider who is 140 cm sees \u201cToo short\u201d. That is not fair!</p>"
            "<ol><li>Tap <strong>Run</strong> and type 140 to see the bug.</li><li>Tap the diamond. Tap the right condition.</li><li>Test it with 139, 140 and 141.</li></ol>",
            RIDE, "140 must be a Yes, so the sign needs the equal part.", [([140], ["Ride"]), ([139], ["Too short"]), ([141], ["Ride"])], start="\n".join(RIDE_WRONG), symbols=("decision",), extra=["Height > 140?", "Height <= 140?"], scene="bigwheel", done="You found the bug at the edge."),
    program("Your turn: the speed sign",
            "<p>Draw the whole program.</p><p><strong>Story:</strong> Near a school, cars can go at 30 or less. You type the speed. If it is more than 30, the sign shows: Slow down. If not, it shows: Good speed.</p>"
            "<p>Ask first: is 30 a Yes or a No? Then test your program with 30 and 31.</p>",
            SPEED, "A car at 30 has a good speed. So 30 must follow No.", [([31], ["Slow down"]), ([30], ["Good speed"]), ([20], ["Good speed"]), ([60], ["Slow down"])], extra=["Speed >= 30?"], done="Your sign is right on both sides of the edge."),
    remember3(3, "You can now choose the right sign and test the edge.")]},

 {"id": "one-question-after-another", "title": "One Question After Another", "summary": "Use two decisions to choose between three answers, and put the questions in the right order.", "steps": [
    learn("Three ticket prices",
          "<p>A train ticket has three prices. Children under 5 pay nothing. Children from 5 to 15 pay 6 dollars. Everyone else pays 10 dollars.</p>"
          "<p>All the ages from 5 to 15 are a <strong>range</strong>. The first and last numbers are in the range too.</p><!--term-->",
          terms=[T3["Range"]], image=img("ticket-ranges", 360), cheat=[{"code": "Range", "say": "All the values from one number to another"}]),
    learn("One diamond is not enough",
          "<p>A diamond has only two arrows out. So one question can choose between two prices, not three.</p>"
          "<p>The answer is to ask <strong>again</strong>. Put a second diamond on the No arrow of the first one.</p>"
          + rows(("2", "1"), ("3", "2"), ("4", "3"), heads=("Different answers", "Diamonds that you need")),
          cheat=[{"code": "Second diamond", "say": "Goes on the No arrow of the first one"}]),
    learn("What does the program already know?",
          "<p>The first question is <strong>Age < 5?</strong> Imagine that the answer is No. Now the program knows something: the age is 5 or more.</p>"
          "<p>So the second question can be short: <strong>Age < 16?</strong></p>"
          + rows(("Age < 5?", "Yes", "0 to 4"), ("Age < 5? then Age < 16?", "No, Yes", "5 to 15"), ("Age < 5? then Age < 16?", "No, No", "16 and over"), heads=("Questions", "Answers", "So the age is")),
          cheat=[{"code": "No, then Yes", "say": "The range in the middle"}]),
    learn("How to read two questions",
          "<p>Begin at the first diamond. Ask the second question <strong>only</strong> if an arrow takes you there.</p><!--flow-->"
          + rows(("4", "Yes", "Not asked", "0"), ("5", "No", "Yes", "6"), ("15", "No", "Yes", "6"), ("16", "No", "No", "10"), heads=("Age", "Age < 5?", "Age < 16?", "Price")) +
          "<p>All three paths join again at OUTPUT Price.</p>", chart=chart("Train tickets", *TRAIN)),
    learn("Worked example: medals",
          "<p><strong>Story:</strong> In a game, 90 points or more wins gold. From 70 to 89 points wins silver. Under 70, the program shows \u201cWell done\u201d.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(chart("Medals", *MEDAL), "Every flowchart begins with START.", "The program needs the points. Draw an input.", "Ask about gold first. 90 is enough, so use more than or equal to.", "Yes: this player wins gold. No more questions.",
                    "No: the points are under 90. Now ask the second question. Is it 70 or more?", "Yes: the points are from 70 to 89, so it is silver.", "No: the points are under 70. Every player gets a message.",
                    "Test the edges: 90, 89, 70 and 69.")),
    learn("Watch it run",
          "<p>Try all four ages. They are the edge values of the three ranges.</p><!--flow-->"
          "<p><strong>What to notice:</strong> for age 4, the program never gets to the second diamond.</p>",
          watch=run(chart("Train tickets", *TRAIN), {"4": [4], "5": [5], "15": [15], "16": [16]}, "train", pick="Age")),
    quiz("Somebody asks the two questions in a different order. A child is 4. What price does the screen show?", ["6", "0", "10", "0 and 6"], 2,
         "The first question is now Age < 16. 4 < 16 is true, so the price is 6. The program never asks about 5. Press Play and watch.", title="Predict, then run", watch=run(chart("The questions in another order", *TRAIN_SWAP), {"4": [4]}, "train", oops=["4"], wait=True)),
    quiz("The points are 70. What does this program show?", ["Silver", "Gold", "Well done", "Gold and Silver"], 3, "70 >= 90 is false. Then 70 >= 70 is true, so the program shows Silver.", title="Follow the path", chart=chart("Medals", *MEDAL)),
    quiz("A program must choose between 4 different messages. How many diamonds does it need?", ["3", "4", "2", "1"], 0, "Each diamond adds one more answer. One gives 2 answers, two give 3, and three give 4."),
    quiz("When does the program ask the second question?", ["Only if the first path leads to it", "Every time", "Never", "Before the first question"], 1, "The arrows choose. If the first answer leads somewhere else, the second question is not asked."),
    fill("Tap the missing parts. A cafe sells juice: small under 250 ml, medium under 400 ml, or large.", ["Is Size [[<]] 250? Yes: Small", "No: is Size < [[400]]? Yes: [[Medium]]", "No: [[Large]]"], [">", "Small"],
         "The first question finds the small cups. The second one finds the medium cups. The rest are large."),
    program("Your turn: the other tickets",
            "<p>This program knows only one price. It works for age 4. Finish it for all the other ages.</p>"
            "<ul><li>Under 5: 0</li><li>From 5 to 15: 6</li><li>16 and over: 10</li></ul>"
            "<ol><li>Tap the diamond. Add a second decision on the No arrow.</li><li>Tap the new diamond. Add a process for Yes.</li><li>Tap the new diamond again. Add a process for No.</li><li>Join both new prices to <strong>OUTPUT Price</strong>.</li></ol>",
            TRAIN, "After No, the age is 5 or more. So the second question is only: is it less than 16?", [([4], [0]), ([5], [6]), ([15], [6]), ([16], [10])], symbols=("decision", "process"), extra=["Age > 16?"], scene="train",
            done="Every age gets the right ticket.", **begin(TRAIN, "Age < 16?", "Price ← 6", "Price ← 10")),
    program("Your turn: what do I wear?",
            "<p>Draw the whole program.</p><p><strong>Story:</strong> You type how warm it is. Under 10 degrees, it shows: Coat. From 10 to 19, it shows: Jumper. For 20 or more, it shows: T-shirt.</p>"
            "<p>Test it with 9, 10, 19 and 20.</p>",
            CLOTHES, "Ask about the coldest days first. Then put the second question on the No arrow.", [([9], ["Coat"]), ([10], ["Jumper"]), ([19], ["Jumper"]), ([20], ["T-shirt"])], extra=["Heat <= 10?"], done="Two questions, three answers. You are ready for any day!"),
    remember3(4, "You can now choose between three answers or more.")]},

 {"id": "and-or", "title": "AND, OR", "summary": "Join two conditions in one diamond. Use AND when both must be true, and OR when one is enough.", "steps": [
    learn("A club for ages 8 to 12",
          "<p>A chess club is for children from 8 to 12. To join, you must be 8 or older. You must <strong>also</strong> be 12 or younger.</p>"
          "<p>There are two conditions, and <strong>both</strong> must be true. Join them with the word <strong>AND</strong>.</p><!--term-->",
          terms=[T3["AND"]], image=img("and-range", 420), cheat=[{"code": "AND", "say": "Both conditions must be true"}]),
    learn("How to work out AND",
          "<p>Work out each condition on its own. Then look at the two answers.</p>"
          + rows(("7", "False", "True", "False"), ("8", "True", "True", "<strong>True</strong>"), ("12", "True", "True", "<strong>True</strong>"), ("13", "True", "False", "False"), heads=("Age", "Age >= 8", "Age <= 12", "Both? (AND)")) +
          "<p>Age 7 is 12 or younger, but it is not 8 or older. One false is enough to make the answer false.</p>",
          cheat=[{"code": "Age >= 8 AND Age <= 12", "say": "From 8 to 12"}]),
    learn("Free at the museum",
          "<p>A museum is free for children under 5. It is also free for people who are 65 or older. Everyone else pays.</p>"
          "<p>Nobody can be under 5 and over 65! So <strong>one</strong> true condition is enough. Join the two with the word <strong>OR</strong>.</p><!--term-->",
          terms=[T3["OR"]], image=img("or-range", 420), cheat=[{"code": "OR", "say": "One true condition is enough"}]),
    learn("How to work out OR",
          "<p>Work out each condition on its own again. This time, look for one true.</p>"
          + rows(("4", "True", "False", "<strong>True</strong>"), ("5", "False", "False", "False"), ("64", "False", "False", "False"), ("65", "False", "True", "<strong>True</strong>"), heads=("Age", "Age < 5", "Age >= 65", "One or both? (OR)")) +
          "<p>The answer is false only when both conditions are false.</p>"
          '<p>Do you want to know more about AND and OR? They are gates too. See <a href="../logic-course/index.html">Logic Gates Basic</a>.</p>',
          cheat=[{"code": "Age < 5 OR Age >= 65", "say": "Under 5, or 65 and over"}]),
    learn("Write both conditions in full",
          "<p>You can say \u201cage is 8 or more and 12 or less\u201d. A computer needs the variable name <strong>two times</strong>.</p>"
          + rows(("Age >= 8 AND <= 12", "No. The second part has no variable."), ("8 <= Age <= 12", "No. The computer can compare only two values at a time."), ("Age >= 8 AND Age <= 12", "Yes. Two full conditions."), heads=("You write", "Does it work?")),
          cheat=[{"code": "Age \u2026 AND Age \u2026", "say": "Write the variable name in both conditions"}]),
    learn("Worked example: warm plants",
          "<p><strong>Story:</strong> Tomato plants like it from 18 to 25 degrees. The program shows \u201cHappy plants\u201d or \u201cChange the heat\u201d.</p>"
          "<p>Press <strong>Next symbol</strong> to draw it.</p>",
          grow=grow(chart("Warm plants", *PLANTS), "Every flowchart begins with START.", "The program needs to know how warm it is. Draw an input.",
                    "From 18 to 25 is a range. It must be 18 or more. It must also be 25 or less. Both must be true, so use AND.", "Yes: it is not too cold and not too hot.", "No: it is too cold or too hot.",
                    "Test all the edges: 17, 18, 25 and 26.")),
    learn("Watch AND run",
          "<p>Try the four ages. Watch the diamond work out both conditions.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 7 and 13 both follow No, but for different reasons.</p>",
          watch=run(chart("The chess club", *CLUB), {"7": [7], "8": [8], "12": [12], "13": [13]}, "club", pick="Age")),
    learn("Watch OR run",
          "<p>Now try the museum.</p><!--flow-->"
          "<p><strong>What to notice:</strong> 4 and 65 are very different ages, but both follow Yes.</p>",
          watch=run(chart("The museum", *MUSEUM), {"4": [4], "5": [5], "64": [64], "65": [65]}, "museum", pick="Age")),
    quiz("This club flowchart has OR in place of AND. A 13-year-old comes to the door. What does the screen show?", ["Join", "Sorry", "Join and Sorry", "Nothing"], 1,
         "13 >= 8 is true, and with OR one true is enough. Every age gets in, even 90! Press Play and watch.", title="Predict, then run", watch=run(chart("The club with OR", *CLUB_OR), {"13": [13]}, "club", oops=["13"], wait=True)),
    quiz("A dice shows a number from 1 to 6. Which condition checks this?", ["Dice >= 1 AND Dice <= 6", "Dice >= 1 OR Dice <= 6", "Dice > 1 AND Dice < 6", "Dice >= 1 AND <= 6"], 3,
         "The number must be 1 or more, and it must also be 6 or less. The variable name goes in both conditions."),
    true_false("With OR, both conditions must be true.", False, "With OR, one true condition is enough. AND needs both."),
    fill("Tap the missing words.", ["From 10 to 20: Number >= 10 [[AND]] Number <= 20", "Under 10 or over 20: Number < 10 [[OR]] Number > 20", "AND needs [[both]] conditions to be true.", "OR needs one or [[both]]."], ["THEN", "zero"],
         "A range uses AND. Two ends with a gap between them use OR."),
    program("Your turn: mend the club door",
            "<p>The club is for ages 8 to 12. But this program lets a 13-year-old join!</p>"
            "<ol><li>Tap <strong>Run</strong> and type 13 to see the bug.</li><li>Tap the diamond. Tap the right condition.</li><li>Test it with 7, 8, 12 and 13.</li></ol>",
            CLUB, "The age must be 8 or more, and it must also be 12 or less.", [([8], ["Join"]), ([7], ["Sorry"]), ([12], ["Join"]), ([13], ["Sorry"])], start="\n".join(CLUB_HALF), symbols=("decision",), extra=["Age >= 8?", "Age >= 8 OR Age <= 12?"], scene="club", done="The door is right at both ends of the range."),
    program("Your turn: fly a kite",
            "<p>Draw the whole program.</p><p><strong>Story:</strong> You type how fast the wind is. Under 10, a kite falls down. Over 40, it is not safe. In both cases, the program shows: Stay at home. If not, it shows: Fly the kite.</p>"
            "<p>Test it with 9, 10, 40 and 41.</p>",
            KITE, "Too slow or too fast: one of them is enough to stay at home.", [([10], ["Fly the kite"]), ([9], ["Stay at home"]), ([40], ["Fly the kite"]), ([41], ["Stay at home"])], extra=["Wind < 10 AND Wind > 40?"], done="One diamond checks two things. Have fun with your kite!"),
    remember3(5, "You can now join two conditions in one diamond.")]},

 {"id": "theme-park-gate", "title": "Quiz and Project: Theme Park Gate", "summary": "Check what you know about conditions, edge values, AND and OR. Then make a program that opens the gate of a big wheel.", "steps": [
    learn("Two inputs and two questions",
          "<p>A program can ask for two values, then use one in each question.</p><!--flow-->"
          + rows(("2 and 50", "Yes", "Not asked", "Keep going"), ("3 and 60", "No", "Yes", "Fast"), ("3 and 61", "No", "No", "Finished"), heads=("Inputs", "Laps < 3?", "Seconds <= 60?", "Screen")) +
          "<p>This is a kart race with 3 laps. In the first row, the time does not matter yet.</p>", chart=chart("A kart race", *KART)),
    quiz("Which symbol does a condition go in?", ["A diamond", "A rectangle", "A parallelogram", "A symbol with round ends"], 2, "A condition is a question, so it goes in a decision symbol.", title="Question 1 of 8"),
    quiz("Which condition means \u201cat least 18\u201d?", ["Age >= 18", "Age > 18", "Age <= 18", "Age = 18"], 0, "At least 18 means 18 or more. So 18 itself is a Yes.", title="Question 2 of 8"),
    quiz("The value of Number is 9. Which condition is true?", ["Number <> 10", "Number > 9", "Number = 10", "Number >= 10"], 3, "9 is not equal to 10, so Number <> 10 is true.", title="Question 3 of 8"),
    quiz("The speed is 30. What does this program show?", ["Good speed", "Slow down", "30", "Nothing"], 1, "30 > 30 is false, so the program follows No.", title="Question 4 of 8", chart=chart("The speed sign", *SPEED)),
    quiz("The condition is Age >= 16. Which two numbers test the edge?", ["15 and 16", "16 and 17", "1 and 100", "10 and 20"], 2, "15 is the last No and 16 is the first Yes.", title="Question 5 of 8"),
    true_false("A program with two diamonds always asks both questions.", False, "It asks the second question only if the first path leads to it.", title="Question 6 of 8"),
    fill("Tap the missing parts. A swimming lesson is for ages 6 to 9.", ["INPUT [[Age]]", "Age [[>=]] 6 [[AND]] Age <= 9?", "Yes: [[OUTPUT]] \"Come and swim\""], ["OR", ">"],
         "Age 6 can come, so use more than or equal to. Both conditions must be true, so use AND.", title="Question 7 of 8: fill in the blanks"),
    fill("Tap the words to finish each sentence.", ["A question that is true or false is a [[condition]].", "Choosing which steps to do is [[selection]].", "All the values from 5 to 15 are a [[range]]."], ["bug", "loop"],
         "Condition, selection and range: three words for programs that decide.", title="Question 8 of 8: fill in the blanks"),
    learn("Project: plan the gate",
          "<p>You work at a theme park. The big wheel needs a gate that decides who can ride. These are the rules:</p>"
          "<ul><li>Under 120 cm: <strong>Too short</strong>.</li><li>120 cm or more, and under 12 years old: <strong>Ride with an adult</strong>.</li><li>120 cm or more, and 12 or older: <strong>Ride alone</strong>.</li></ul>"
          "<p>Work out some riders by hand first:</p>"
          + rows(("119 cm", "15", "Too short"), ("120 cm", "11", "Ride with an adult"), ("120 cm", "12", "Ride alone"), heads=("Height", "Age", "Message")) +
          "<p>There are three messages, so you need two diamonds. Ask about the height first. A rider who is too short cannot ride at any age.</p>", project=True),
    program("Project 1 of 2: check the height",
            "<p>First, make a gate that checks only the height.</p>"
            "<ul><li>Input the height.</li><li>Ask if it is under 120.</li><li>Yes: show Too short.</li><li>No: show Ride alone. You will add the age later.</li></ul>"
            "<p>Test it with 119 and 120.</p>",
            GATE1, "Under 120 means less than 120. A rider of 120 cm is tall enough.", [([120], R), ([119], S), ([150], R)], extra=["Height <= 120?"], scene="gate", done="The gate keeps small riders safe. Now add the age.", project=True),
    program("Project 2 of 2: check the age",
            "<p>The height check is on the board. Now finish the gate. Ask for the height <strong>and</strong> the age first. Then ask the questions.</p>"
            "<ol><li>Tap <strong>INPUT Height</strong>. Add another input for the age.</li><li>Tap the diamond. Add a second decision on the No arrow.</li><li>Tap the new diamond. Add its two messages.</li><li>Join both new messages to STOP.</li></ol>"
            "<p>Test it with 119 and 15, then 120 and 11, then 120 and 12.</p>",
            GATE, "Under 12 means less than 12. A rider who is 12 can ride alone.", GATES, start=gate_start(),
            extra=["Height <= 120?", "Age <= 12?"], scene="gate", done="The gate is right for every rider. Open the park!", project=True),
    learn("Remember",
          "<p>You finished Section 3. Your programs can compare, choose and join conditions. Next, you will make programs that repeat.</p>"
          "<p><strong>Bonus, if you like:</strong> plan a new wheel for riders of 100 cm or more. Which box must change? Draw your plan in the "
          '<a href="../tools/flowchart-creator.html">Flowchart Creator</a>. There you can type your own words. Test it with 99 and 100.</p>', remember=REM3[6])]},
]

if __name__ == "__main__":
    for les in LESSONS:      # the text of a draw task and of a lesson is HTML: no bare sign may be left
        for st in les["steps"]:
            assert not re.search(r"[ \u00a0][<>]=?[ \u00a0]|<>|<=|(?<![a-z-])>=", st.get("html", "")), st["html"]
    save(3, LESSONS)
