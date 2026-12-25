"""Builds content/flowchart-course-2/section-4.json (Flowcharts Advanced, Section 4 Check the Data). Run: python3 scripts/make_flowchart2_section4.py
Key words, Remember boxes, examples, quiz and project were approved by Mark (claude/flowchart-advanced-section4-proposal.md). The helpers are in make_flowchart2_section1.py, 3 and 3b.
Pictures: node scripts/make_flowchart2_diagrams.js. Tests: node scripts/test_flowchart_course.js. Syllabus: Cambridge 0478 for 2026 to 2028, 7.5 and 7.6 (page 26), MOD (page 40), LENGTH and SUBSTRING (page 41: the first character is number 1).
Good to know: the engine reads 007 as 7, so digits are typed one at a time. An empty answer is allowed on the board when the flowchart compares with "".
Wording: for a 13-year-old, one idea in each sentence, and nothing that only Flowcharts Basic explains."""
import re

from make_flowchart2_section1 import ALT, ASK, FC2, beside, chart, choose, fill, grow, img, laid_out, learn, loop, out, program, quiz, rows, run, same, save, signs, sort, true_false, until
from make_flowchart2_section3 import count, gap
from make_flowchart2_section3b import result
from make_flowchart_section4 import trace

T24 = {w: {"word": w, "say": s, "eg": e} for w, s, e in (
    ("Validation", "An automatic check that data is sensible before the program uses it.", "Age 200 is rejected"),
    ("Range check", "The value is between a lowest and a highest value.", "22 to 28 degrees"),
    ("Length check", "The data has the right number of characters.", "A nickname of 3 to 8 characters"),
    ("Presence check", "Something has been typed.", "The name box is not empty"),
    ("Type check", "The data is the right kind.", "A weight is digits, not words"),
    ("Format check", "The characters follow a set pattern.", "PK, then 3 digits: PK481"),
    ("Check digit", "An extra digit, worked out from the other digits, that shows many typing mistakes.", "527 becomes 5276"),
    ("Verification", "A check that data was entered or copied without changes.", "Type it twice"),
    ("Visual check", "A person looks at the data and compares it with the original.", "\u201cToast. Is this right?\u201d"),
    ("Double entry check", "The data is typed twice, and the computer compares the two.", "Pickle, Pickle"),
    ("Normal data", "Sensible data that should be accepted.", "12, for marks from 0 to 20"),
    ("Abnormal data", "Data that should be rejected.", "35, or \u201cten\u201d"),
    ("Extreme data", "The largest and the smallest values that are accepted.", "0 and 20"),
    ("Boundary data", "The values on each side of a limit: the last accepted and the first rejected.", "20 and 21"))}
REM24 = {k: [signs(x) for x in v] for k, v in {
    1: ["A range check needs AND: both limits must be true.", "Ask again until the data passes."],
    2: ["Do the presence check first: an empty box can pass a type check.", "A format check looks at each part of the pattern."],
    3: ["Use the same rule to make the check digit and to test it.", "A check digit finds many mistakes, not all of them."],
    4: ["Validation: is it sensible? Verification: was it entered correctly?", "Neither one proves that the data is true."],
    5: ["Say the value and what should happen: accept or reject.", "Boundary data comes in pairs."],
    6: ["Choose the right check for each input, then test it at its limits."],
}.items()}
ALT.update({
    "check-at-the-door": "Data goes to a check before it goes into the program. 25 is sensible, so it goes in. 80 is not sensible, so it goes back and the program asks again.",
    "range-check-line": "A number line from 20 to 30. The part from 22 to 28 is green: accept. The numbers 20 and 21 on the left and 29 and 30 on the right are red: reject. Lowest is 22 and highest is 28.",
    "format-check-parts": "The code PK481 in five boxes with the numbers 1 to 5. Boxes 1 and 2 hold the letters PK. Boxes 3 to 5 hold three digits. Below: PL481 has the wrong letters, PK48 is too short, and PK4A1 has a letter in place of a digit.",
    "check-digit-steps": "How to make a check digit for 5, 2, 7. 5 times 3 is 15. 2 times 2 is 4. 7 times 1 is 7. The total is 26. 26 divided by 10 leaves 6, so the check digit is 6 and the card number is 5276.",
    "check-digit-found-and-missed": "Three typed cards. 5276: the rule gives 6 and the last digit is 6, so it is valid. 2576, two digits swapped: the rule gives 3, not 6, so the mistake is found. 5776, one digit wrong: the rule gives 6, so the mistake is missed.",
    "validation-or-verification": "Two cards. Validation: is it sensible? The computer uses a rule, such as 1 to 5 people. Verification: was it entered correctly? Compare it with the original, or type it twice. The name Pikle passes validation, but it is not what the owner wrote: Pickle.",
    "test-data-line": "A number line for marks from 0 to 20. Green, accept: 0 and 20 are extreme, and 12 is normal. Red, reject: -1 and 21 are just outside, and 35 is abnormal. The pairs -1 and 0, and 20 and 21, are boundary data.",
    "which-check": "A table of questions and checks. Is anything there? Presence check. Is it the right kind? Type check. Is it too big or too small? Range check. How many characters? Length check. Does it fit the pattern? Format check. Is a digit wrong? Check digit.",
})


def remember(n, line):
    return learn("Remember", f"<p>{line}</p>", remember=REM24[n])


def terms_of(*names):
    return [T24[n] for n in names]


# ---------- The flowcharts ----------
def ask_until(name, cond, *then):
    return [*until(f"{cond}?", f"INPUT {name}"), *then]


def digits(name, first, last):      # each character from first to last must be "0" to "9"
    return [f"FOR Index ← {first} TO {last}", f"Digit ← SUBSTRING({name}, Index, 1)", *choose('Digit < "0" OR Digit > "9"?', ["Good ← FALSE"]), "NEXT Index"]


def tank(cond):
    return ask_until("Temp", cond, 'OUTPUT "Set to ", Temp')


def accept(name, yes):
    return [f"INPUT {name}", *choose(f"{yes}?", out("Accept"), out("Reject"))]


TANK, TANK_OR, TANK_GT = tank("Temp >= 22 AND Temp <= 28"), tank("Temp >= 22 OR Temp <= 28"), tank("Temp > 22 AND Temp <= 28")
NICK = ask_until("Nick", "LENGTH(Nick) >= 3 AND LENGTH(Nick) <= 8", 'OUTPUT "Hi ", Nick')
BOAT = ask_until("People", "People >= 1 AND People <= 5", "OUTPUT People")
NAME, NAME_BUG = ask_until("Name", 'Name <> ""', *out("Thank you")), ask_until("Name", 'Name = ""', *out("Thank you"))
WEIGHT = ["INPUT Weight", "Good ← TRUE", *digits("Weight", 1, "LENGTH(Weight)"), "OUTPUT Good"]
CODE = ["INPUT Code", "Good ← TRUE", *choose("LENGTH(Code) <> 5?", ["Good ← FALSE"]), *choose('SUBSTRING(Code, 1, 2) <> "PK"?', ["Good ← FALSE"]), *digits("Code", 3, 5), "OUTPUT Good"]
SEAT = ["INPUT Seat", "First ← SUBSTRING(Seat, 1, 1)", *choose('LENGTH(Seat) = 3 AND First = "A"?', out("Valid"), out("Not valid"))]


def total(n, weight):
    return ["Total ← 0", *count(n, "INPUT Digit", f"Total ← Total + Digit * {weight}", name="Place")]


GYM, GYM_BUG = ([*total(3, w), "OUTPUT MOD(Total, 10)"] for w in ("(4 - Place)", "Place"))
TEST = ["INPUT Check", *choose("MOD(Total, 10) = Check?", out("Valid"), out("Not valid"))]
CARD = [*total(3, "(4 - Place)"), *TEST]
TAG, TAG_BUG = ([*until(f"First = {b}?", "INPUT First", "INPUT Second"), 'OUTPUT "Saved ", First'] for b in ("Second", "First"))
SNACK = [*until('Correct = "Y"?', "INPUT Snack", "OUTPUT Snack", "INPUT Correct"), 'OUTPUT "Ordered ", Snack']
MARK, MARK_GT, MARK_21, MARK_BUG = (accept("Score", c) for c in ("Score >= 0 AND Score <= 20", "Score > 0 AND Score <= 20", "Score >= 0 AND Score <= 21", "Score > 0 AND Score <= 21"))
SWIM = accept("Age", "Age >= 7 AND Age <= 17")
MAKE = [*total(4, "(5 - Place)"), "OUTPUT MOD(Total, 10)"]
TICKET = [*total(4, "(5 - Place)"), *TEST]
MANY = ask_until("Tickets", "Tickets >= 1 AND Tickets <= 6", "OUTPUT Tickets")
END = ["INPUT Check", "MOD(Total, 10) = Check?", 'OUTPUT "Valid"', 'OUTPUT "Not valid"', "STOP"]
CARD_START, TICKET_START = gap(CARD, [], END), gap(TICKET, [], END)
MAKE_START = gap(MAKE, ["Total ← 0", "Total ← Total + Digit * (5 - Place)"], ["OUTPUT MOD(Total, 10)", "STOP"])

P_TANK = ["REPEAT", "    INPUT Temp", "UNTIL Temp >= 22 AND Temp <= 28", 'OUTPUT "Set to ", Temp']
PY_TANK = ["temp = int(input())", "while temp < 22 or temp > 28:", "    temp = int(input())", 'print("Set to", temp)']
P_CODE = ["INPUT Code", "Good ← TRUE", "IF LENGTH(Code) <> 5", "  THEN", "    Good ← FALSE", "ENDIF", 'IF SUBSTRING(Code, 1, 2) <> "PK"', "  THEN", "    Good ← FALSE", "ENDIF", "FOR Index ← 3 TO 5", "    Digit ← SUBSTRING(Code, Index, 1)", '    IF Digit < "0" OR Digit > "9"', "      THEN", "        Good ← FALSE", "    ENDIF", "NEXT Index", "OUTPUT Good"]
PY_CODE = ["code = input()", "good = True", "if len(code) != 5:", "    good = False", 'if code[0:2] != "PK":', "    good = False", "for i in range(2, 5):", "    digit = code[i:i + 1]", '    if digit < "0" or digit > "9":', "        good = False", "print(str(good).upper())"]
P_CARD = ["Total ← 0", "FOR Place ← 1 TO 3", "    INPUT Digit", "    Total ← Total + Digit * (4 - Place)", "NEXT Place", "INPUT Check", "IF MOD(Total, 10) = Check", "  THEN", '    OUTPUT "Valid"', "  ELSE", '    OUTPUT "Not valid"', "ENDIF"]
PY_CARD = ["total = 0", "for place in range(1, 4):", "    digit = int(input())", "    total = total + digit * (4 - place)", "check = int(input())", "if total % 10 == check:", '    print("Valid")', "else:", '    print("Not valid")']
P_TAG = ["REPEAT", "    INPUT First", "    INPUT Second", "UNTIL First = Second", 'OUTPUT "Saved ", First']
PY_TAG = ["first = input()", "second = input()", "while first != second:", "    first = input()", "    second = input()", 'print("Saved", first)']

CHECKS = ("Presence check", "Type check", "Length check", "Format check")
V = ("Validation", "Verification")
SWIM_CASES = [([a], ["Accept" if 7 <= a <= 17 else "Reject"]) for a in (6, 7, 12, 17, 18, 40)]

LESSONS = [
 {"id": "range-and-length-checks", "title": "Range and Length Checks", "summary": "Stop wrong data at the door. Check that a number is not too big or too small, and that a word is not too long or too short.", "steps": [
    learn("A very hot fish tank",
          "<p>A tank with tropical fish has a small heater. You type the temperature, and the heater does what you say.</p>"
          "<p>One day your finger slips. You type <strong>80</strong> in place of 25. The heater does not know that this is silly. Poor fish!</p>"
          "<p>So the program must check the data <strong>before</strong> it uses it. This is called <strong>validation</strong>.</p><!--term-->",
          terms=terms_of("Validation"), image=img("check-at-the-door", 420), cheat=[{"code": "Validation", "say": "Is the data sensible?"}]),
    learn("Sensible is not the same as right",
          "<p>Validation asks only one thing: <strong>is this data sensible?</strong> It does not know what you wanted to type.</p>"
          + rows(("25", "25", "Yes", "Accept it"), ("25", "80", "No", "Reject it"), ("25", "24", "Yes", "Accept it, but it is wrong"), heads=("You want", "You type", "Is it sensible?", "The program must")) +
          "<p>Look at the last row. 24 is a good temperature for fish, so it passes. The program cannot see this mistake.</p>"),
    learn("The range check",
          "<p>These fish need 22 to 28 degrees. So there is a lowest value and a highest value. A <strong>range check</strong> tests both.</p><!--term-->"
          "<p>The two limits go into one condition:</p><p><strong>Temp >= 22 AND Temp <= 28</strong></p>"
          "<ul><li>Use <strong>AND</strong>, because both parts must be true.</li><li>Use <strong>>=</strong> and <strong><=</strong>, because 22 and 28 are good too.</li></ul>",
          terms=terms_of("Range check"), image=img("range-check-line", 380), cheat=[{"code": "Temp >= 22 AND Temp <= 28", "say": "Range check: 22 to 28"}]),
    learn("Watch it run",
          "<p>What happens after a wrong value? The program asks again. The No arrow goes back to the input.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the program cannot go on until the temperature passes. So only a safe value comes to the heater.</p>",
          watch=run(chart("Fish tank heater", *TANK), {"20, 30, 25": [20, 30, 25], "28": [28]}, "tank", pick="You type")),
    learn("The same check in pseudocode",
          "<p>A loop that asks until the data is good is a <strong>REPEAT</strong> loop. You must ask at least one time.</p>" + beside(P_TANK, PY_TANK) +
          "<p>Say it in words: \u201cAsk for the temperature. Do it again until it is at least 22 and at most 28.\u201d</p>"
          "<p>A good program also says what is wrong, for example: Type 22 to 28. Our flowchart is short, so it only asks again.</p>",
          chart=chart("Fish tank heater", *TANK), cheat=[{"code": "REPEAT ... UNTIL", "say": "Ask again until the data passes"}]),
    quiz("Somebody writes OR in place of AND. You type 50. What does the program do?", ["It sets the tank to 50", "It asks again", "It sets the tank to 28", "It stops with an error"], 2,
         "50 is more than 22, so the first part is true. With OR, one true part is enough. Every number passes this check!", title="Predict, then run", watch=run(chart("OR in a range check", *TANK_OR), {"50": [50]}, "tank", oops=["50"], wait=True)),
    quiz("This program has > in place of >=. You type 22, and then 25. What does it show?", ["Set to 25", "Set to 22", "Set to 22, then Set to 25", "Nothing"], 1,
         "22 > 22 is false, so the program rejects 22. But 22 is a good temperature! Take care with the two limits.", title="Predict, then run", watch=run(chart("The lowest value is lost", *TANK_GT), {"22, 25": [22, 25]}, "tank", wait=True)),
    trace("You type 15, 29 and 22. Finish the trace table.", "Fish tank heater", TANK, ["Temp", "OUTPUT"], [15, 29, 22],
          "15 is too low and 29 is too high. 22 is the lowest good value, so the loop stops and the output comes.", title="Your turn: trace the check"),
    learn("The length check",
          "<p>A game asks for a nickname. It must fit on the screen, so it has 3 to 8 characters. A <strong>length check</strong> counts the characters.</p><!--term-->"
          "<p>A character is a letter, a digit, a space or a sign. <strong>LENGTH</strong> counts them for you:</p>"
          + rows(('LENGTH("Jo")', "2", "Too short"), ('LENGTH("Mango")', "5", "Good"), ('LENGTH("Sunflower")', "9", "Too long"), heads=("You write", "You get", "3 to 8?")) +
          "<p>After that, it is the same idea as a range check. But you check the <strong>number of characters</strong>, not the value.</p>",
          terms=terms_of("Length check"), cheat=[{"code": "LENGTH(Nick)", "say": "How many characters"}]),
    learn("Watch the length check",
          "<p>Count the letters before you press Play.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the condition uses LENGTH(Nick) two times: one time for each limit.</p>",
          watch=run(chart("Choose a nickname", *NICK), {"Jo, Mango": ["Jo", "Mango"], "Sunflower, Sunny": ["Sunflower", "Sunny"]}, "nickname", pick="You type")),
    quiz("A bus card code must have exactly 6 characters. Which condition is right?", ["LENGTH(Code) = 6", "Code = 6", "LENGTH(Code) >= 6", "Code <= 6"], 3,
         "LENGTH counts the characters, and \u201cexactly\u201d needs the = sign. Code = 6 asks if the code itself is 6."),
    fill("Tap the missing parts. A month number must be from 1 to 12.", ["REPEAT", "    [[INPUT]] Month", "UNTIL Month [[>=]] 1 [[AND]] Month [[<=]] 12"], ["OR", "<", "OUTPUT"],
         "Both limits are good values, so use >= and <=. Both parts must be true, so use AND."),
    loop("Your turn: save the fish",
         "<p><strong>Story:</strong> The new helper wrote this check for the fish tank. It accepts every number, even 50. Nobody is safe!</p>"
         "<ol><li>Run it with 50. It says \u201cSet to 50\u201d.</li><li>Look at the condition. How many parts must be true?</li><li>Correct it. Then test it with 50, and then 25.</li></ol>",
         TANK, "A good temperature is at least 22, and it is also at most 28. Both parts must be true.", [([50, 25], ["Set to 25"]), ([20, 30, 22], ["Set to 22"]), ([28], ["Set to 28"])], start="\n".join(TANK_OR), symbols=("process",), extra=["Temp >= 22 OR Temp <= 28?", "Temp > 22 AND Temp < 28?"], scene="tank",
         done="Now both limits work. The fish thank you!"),
    loop("Your turn: the rowing boat",
         "<p><strong>Story:</strong> A small rowing boat on a lake takes <strong>1 to 5</strong> people. You type the number of people. The program asks again until the number is good. Then it shows the number.</p>"
         "<ol><li>Draw the input.</li><li>Ask one question with both limits.</li><li><strong>No</strong> goes back to the input.</li><li><strong>Yes</strong> goes on. Show the number, and end with STOP.</li></ol>"
         "<p>Test it with 0, 6 and 4. It must show only 4.</p>",
         BOAT, "Look at the fish tank again. The lowest is 1 and the highest is 5.", [([0, 6, 4], [4]), ([1], [1]), ([5], [5]), ([-2, 3], [3])], extra=["People >= 1 OR People <= 5?", "People > 1 AND People < 5?"], scene="boat",
         done="Nobody gets wet. Your range check works at both limits."),
    remember(1, "You can now check a number and the length of a word.")]},

 {"id": "presence-type-and-format-checks", "title": "Presence, Type and Format Checks", "summary": "Check that a box is not empty, that a number has only digits, and that a code follows its pattern.", "steps": [
    learn("The parcel with no name",
          "<p>You work in a post office. For each parcel you type a name, a weight and a code.</p>"
          "<p>Today a parcel comes with no name on it. Who gets it? Nobody knows!</p>"
          "<p>A <strong>presence check</strong> makes sure that something has been typed.</p><!--term-->"
          "<p>How do you write \u201cnothing\u201d? Use two speech marks with nothing between them: <strong>\"\"</strong>.</p>"
          + rows(('Name = ""', "The box is empty"), ('Name <> ""', "Something is in the box"), heads=("Condition", "It means")),
          terms=terms_of("Presence check"), cheat=[{"code": 'Name <> ""', "say": "Presence check: not empty"}]),
    learn("Watch it run",
          "<p>In the first try, somebody presses Enter and types nothing.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the program asks again until there is a name. It does not check <strong>which</strong> name it is.</p>",
          watch=run(chart("A name for the parcel", *NAME), {"nothing, Lee": ["", "Lee"], "Lee": ["Lee"]}, "parcel", pick="You type")),
    quiz("Somebody writes = in place of <>. You type Lee, and then nothing. What happens?", ["It rejects Lee and accepts the empty box", "It accepts Lee", "It rejects both", "It stops with an error"], 0,
         "The check is upside down. It says: ask again until the box is empty.", title="Predict, then run", watch=run(chart("The check is upside down", *NAME_BUG), {"Lee, nothing": ["Lee", ""]}, "parcel", oops=["Lee, nothing"], wait=True)),
    learn("The type check",
          "<p>Next, you type the weight. It must be a whole number. But somebody types <strong>two</strong>. You cannot add up words!</p>"
          "<p>A <strong>type check</strong> makes sure that the data is the right kind.</p><!--term-->"
          + rows(("12", "Good: only digits"), ("two", "Bad: letters"), ("4kg", "Bad: a digit, and then letters"), heads=("Weight", "Is it a whole number?")) +
          "<p>Our program reads the weight as text first. Then it looks at each character.</p>",
          terms=terms_of("Type check"), cheat=[{"code": "Type check", "say": "Is it the right kind of data?"}]),
    learn("One character at a time",
          "<p><strong>SUBSTRING</strong> cuts a piece from a text. SUBSTRING(Weight, 2, 1) means: begin at character 2, and take 1 character.</p>"
          "<p>Weight is 4kg:</p>"
          + rows(("1", "4", "Yes"), ("2", "k", "No"), ("3", "g", "No"), heads=("Index", "SUBSTRING(Weight, Index, 1)", "From \"0\" to \"9\"?")) +
          "<p>The program needs a <strong>flag</strong>, a variable that is only TRUE or FALSE. We call it <strong>Good</strong>.</p>"
          "<ol><li>Good begins as TRUE.</li><li>One bad character makes it FALSE.</li><li>At the end, look at Good.</li></ol>",
          cheat=[{"code": "SUBSTRING(Weight, 2, 1)", "say": "1 character, from place 2"}]),
    learn("Watch the type check",
          "<p>The loop goes from 1 to the last character.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the condition uses <strong>OR</strong> here. It looks for a <strong>bad</strong> character: before \"0\" or after \"9\".</p>",
          watch=run(chart("Is it a whole number?", *WEIGHT), {"12": ["12"], "4kg": ["4kg"], "two": ["two"]}, "parcel", pick="Weight")),
    quiz("You type nothing for the weight. What does this type check show?", ["TRUE", "FALSE", "Nothing", "An error"], 2,
         "There are no characters, so the loop does not run at all. Good stays TRUE. That is why you do the presence check first!", title="Predict, then run", watch=run(chart("An empty weight", *WEIGHT), {"nothing": [""]}, "parcel", oops=["nothing"], wait=True)),
    learn("The format check",
          "<p>Each parcel has a code, such as <strong>PK481</strong>. All the codes follow the same pattern: the letters PK, and then 3 digits.</p>"
          "<p>A <strong>format check</strong> tests the pattern.</p><!--term-->"
          "<p>Break the pattern into parts, and check each part:</p>"
          "<ol><li>Are there 5 characters?</li><li>Are the first two PK?</li><li>Are characters 3, 4 and 5 all digits?</li></ol>",
          terms=terms_of("Format check"), image=img("format-check-parts", 440), cheat=[{"code": "Format check", "say": "Does it follow the pattern?"}]),
    learn("Watch the format check",
          "<p>There is one question for each part of the pattern.</p><!--flow-->"
          "<p><strong>What to notice:</strong> one bad part is enough. Good becomes FALSE, and it never becomes TRUE again.</p>",
          watch=run(chart("Parcel code", *CODE), {"PK481": ["PK481"], "PL481": ["PL481"], "PK48": ["PK48"], "PK4A1": ["PK4A1"]}, "parcel", pick="Code")),
    learn("The format check in pseudocode",
          "<p>Find the three parts of the pattern in the code.</p>" + beside(P_CODE, PY_CODE) +
          "<p>Be careful: \"pk\" and \"PK\" are different for a computer. So this check rejects pk481.</p>",
          chart=chart("Parcel code", *CODE)),
    trace("You type 4k for the weight. Finish the trace table.", "Is it a whole number?", WEIGHT, ["Weight", "Good", "Index", "Digit", "OUTPUT"], ["4k"],
          "4 is a digit, so Good does not change. k comes after \"9\", so Good becomes FALSE. Index is 3 at the end, and the loop stops.", title="Your turn: trace the type check"),
    sort("Which check finds each problem? Choose one check for each problem.", CHECKS,
         [("The email box is empty", "Presence check"), ("Somebody types \u201cmany\u201d for the number of eggs", "Type check"), ("A 4-digit PIN has only 3 digits", "Length check"), ("A date must look like 25/12/2026, but it looks like 25-Dec", "Format check"), ("Somebody forgets to type a surname", "Presence check")],
         "Ask what is wrong: nothing there, the wrong kind, the wrong number of characters, or the wrong pattern.", title="Which check?"),
    fill("Tap the missing parts. The first character of a room code must be R, and the code has 4 characters.", ["INPUT Room", "First ← [[SUBSTRING]](Room, [[1]], 1)", "IF [[LENGTH]](Room) = 4 [[AND]] First = \"R\"", "  THEN", "    OUTPUT \"Valid\"", "ENDIF"], ["OR", "4", "MOD"],
         "SUBSTRING takes a piece of the text. LENGTH counts the characters. Both parts must be true."),
    loop("Your turn: the upside-down check",
         "<p><strong>Story:</strong> The post office has a problem. The program accepts parcels with no name, and it rejects Lee!</p>"
         "<ol><li>Run it and type Lee. What happens?</li><li>Run it again. Leave the box empty, and tap <strong>Enter</strong>.</li><li>Correct the condition.</li></ol>",
         NAME, "The loop must stop when the name is not empty. Which sign means \u201cnot equal\u201d?", [(["", "Lee"], ["Thank you"]), (["Lee"], ["Thank you"]), (["", "", "Ana"], ["Thank you"])], start="\n".join(NAME_BUG), symbols=("process",), extra=['Name = ""?', 'Name <> "Lee"?'], scene="parcel",
         done="Now every parcel has a name on it."),
    program("Your turn: seats in row A",
         "<p><strong>Story:</strong> You check the seats at a school show. A seat code in row A has <strong>3 characters</strong>. The first one is <strong>A</strong>, such as A12.</p>"
         "<p>Type a seat code. The program shows: Valid, or: Not valid.</p>"
         "<ol><li>Input Seat.</li><li>Put the first character in <strong>First</strong>.</li><li>Ask one question with two parts: the length and the first character.</li><li>Show one message on each path.</li></ol>"
         "<p>Test it with A12, B12 and A1.</p>",
         SEAT, "The first character is SUBSTRING(Seat, 1, 1). Both parts of the question must be true, so use AND.", [(["A12"], ["Valid"]), (["B12"], ["Not valid"]), (["A1"], ["Not valid"]), (["A123"], ["Not valid"])], symbols=ASK, extra=["First ← SUBSTRING(Seat, 3, 1)", 'LENGTH(Seat) = 3 OR First = "A"?'], scene="seatcode",
         done="Your check looks at two parts of the pattern: the length and the first letter."),
    remember(2, "You can now do a presence check, a type check and a format check.")]},

 {"id": "check-digits", "title": "Check Digits", "summary": "Work out an extra digit from the other digits. Then use it to find typing mistakes in a card number.", "steps": [
    learn("The gym card",
          "<p>Your gym card has a number: <strong>5276</strong>. The machine is broken, so the helper types it. But she types 2576! Two digits changed places.</p>"
          "<p>A range check does not help. 2576 is also a sensible number.</p>"
          "<p>So the last digit has a special job. It is a <strong>check digit</strong>.</p><!--term-->"
          "<p>The gym gives you the number 527. The computer works out the 6 and puts it at the end.</p>",
          terms=terms_of("Check digit"), cheat=[{"code": "Check digit", "say": "An extra digit, worked out from the others"}]),
    learn("How to work it out",
          "<p>Each place has its own number to multiply by, called a <strong>weight</strong>. This gym uses 3, 2 and 1.</p>"
          "<ol><li>Multiply each digit by its weight.</li><li>Add up the answers. This is the total.</li><li>Divide the total by 10. The <strong>remainder</strong> is the check digit.</li></ol>"
          "<p>The remainder is what is left. 26 divided by 10 is 2, and 6 is left. In pseudocode you write <strong>MOD(26, 10)</strong>.</p>",
          image=img("check-digit-steps", 500), cheat=[{"code": "MOD(Total, 10)", "say": "What is left after dividing by 10"}]),
    learn("The weights in the loop",
          "<p>You type one digit at a time. <strong>Place</strong> counts 1, 2, 3. But the weights go down: 3, 2, 1.</p>"
          "<p>So the program works out the weight: <strong>4 - Place</strong>.</p>"
          + rows(("1", "4 - 1 = 3", "5", "5 * 3 = 15", "15"), ("2", "4 - 2 = 2", "2", "2 * 2 = 4", "19"), ("3", "4 - 3 = 1", "7", "7 * 1 = 7", "26"), heads=("Place", "Weight", "Digit", "Multiply", "Total")) +
          "<p>Why do we use different weights? Then the <strong>order</strong> matters. 5, 2, 7 and 2, 5, 7 have the same digits, but they get different totals.</p>",
          cheat=[{"code": "Digit * (4 - Place)", "say": "Digit times its weight"}]),
    learn("Watch it run",
          "<p>Choose a card. The digits go in one by one.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the total can be a large number. But MOD(Total, 10) is always one digit, from 0 to 9.</p>",
          watch=run(chart("Make a check digit", *GYM), {"5, 2, 7": [5, 2, 7], "9, 1, 4": [9, 1, 4]}, "gymcard", pick="Card")),
    quiz("Work it out by hand with the weights 3, 2 and 1. What is the check digit for 3, 4, 2?", ["9", "19", "1", "2"], 1,
         "3 * 3 = 9, 4 * 2 = 8 and 2 * 1 = 2. The total is 19. 19 divided by 10 leaves 9."),
    learn("Test a typed card",
          "<p>Now somebody types the whole card: 5, 2, 7 and then 6. The program does the <strong>same sum again</strong> with the first three digits. Then it compares:</p>"
          "<ul><li>The answer is the same as the last digit: <strong>Valid</strong>.</li><li>The answer is different: <strong>Not valid</strong>. There is a typing mistake.</li></ul><!--flow-->"
          "<p><strong>What to notice:</strong> 2576 has the same digits as 5276. But the total is 23, so the rule gives 3, not 6.</p>",
          watch=run(chart("Test a card", *CARD), {"5276": [5, 2, 7, 6], "2576": [2, 5, 7, 6]}, "gymcard", pick="Card")),
    learn("The test in pseudocode",
          "<p>The first part makes the total. The second part compares.</p>" + beside(P_CARD, PY_CARD) +
          "<p>In Python, <strong>%</strong> does the same job as MOD.</p>", chart=chart("Test a card", *CARD)),
    learn("It does not find every mistake",
          "<p>A check digit is good, but it is not perfect. Look at the last card. Somebody typed 7 in place of 2:</p>"
          "<p>5 * 3 + 7 * 2 + 7 * 1 = 36. The remainder is <strong>6 again</strong>! So the wrong card passes.</p>"
          "<p>Real systems, such as the numbers on books, use longer rules. They find more mistakes. But no check digit finds them all.</p>",
          image=img("check-digit-found-and-missed", 430)),
    quiz("A card passes the check digit test. What do you know?", ["The number was probably typed correctly", "The number is certainly correct", "The person has paid for the gym", "The card has 10 digits"], 3,
         "Most typing mistakes change the check digit. But a few mistakes give the same digit, so you cannot be certain."),
    trace("The digits are 9, 1 and 4. Finish the trace table.", "Make a check digit", GYM, ["Total", "Place", "Digit", "OUTPUT"], [9, 1, 4],
          "9 * 3 is 27. Then 27 + 1 * 2 is 29, and 29 + 4 * 1 is 33. 33 divided by 10 leaves 3.", title="Your turn: trace the total"),
    fill("Tap the missing parts. A library card has 4 digits with the weights 4, 3, 2 and 1.", ["Total ← [[0]]", "FOR Place ← 1 TO [[4]]", "    INPUT Digit", "    Total ← Total + Digit * ([[5]] - Place)", "NEXT Place", "OUTPUT [[MOD]](Total, 10)"], ["3", "DIV", "10"],
         "At place 1 the weight must be 4, and 5 - 1 is 4. MOD gives the remainder."),
    loop("Your turn: the wrong weights",
         "<p><strong>Story:</strong> The gym has a new computer. It gives 5, 2, 7 the check digit 0. But all the cards say 5276!</p>"
         "<ol><li>The weights must be 3, 2 and 1. Which weights does this program use?</li><li>Correct the box that adds to the total.</li><li>Test it with 5, 2, 7. The answer must be 6.</li></ol>",
         GYM, "Place goes 1, 2, 3. The weight must go 3, 2, 1. So take Place away from 4.", [([5, 2, 7], [6]), ([3, 1, 2], [3]), ([1, 0, 0], [3])], start="\n".join(GYM_BUG), asks=False, symbols=("process",), extra=["Total ← Total + Digit * Place", "Total ← Total + Digit * (3 - Place)"], scene="gymcard",
         done="Now the new computer uses the same rule as the old one."),
    loop("Your turn: open the gate",
         "<p><strong>Story:</strong> The gate of the gym opens only for a valid card. You type the three digits, and then the check digit.</p>"
         "<p>The board works out the total. Add the test:</p>"
         "<ol><li>Tap <strong>Place <= 3?</strong> and add an input. It is on the No path, after the loop. Its words are INPUT Check.</li><li>Ask if the remainder is the same as Check.</li><li>Show: Valid, or: Not valid. Both paths go to STOP.</li></ol>"
         "<p>Test it with 5, 2, 7, 6 and then with 2, 5, 7, 6.</p>",
         CARD, "Compare MOD(Total, 10) with Check. Do not compare the total itself.", [([5, 2, 7, 6], ["Valid"]), ([2, 5, 7, 6], ["Not valid"]), ([9, 1, 4, 3], ["Valid"]), ([5, 2, 7, 0], ["Not valid"])], start=CARD_START, extra=["Total = Check?", "MOD(Total, 10) = Digit?"], scene="gymcard",
         done="Your gate finds swapped digits. Well done!"),
    remember(3, "You can now make a check digit, and use it to find typing mistakes.")]},

 {"id": "verification-checks", "title": "Verification: Double Entry and Visual Checks", "summary": "Check that data was entered without changes: type it twice, or read it back and compare.", "steps": [
    learn("A tag for Pickle",
          "<p>A shop makes metal tags for pets. The dog is called <strong>Pickle</strong>. The helper types <strong>Pikle</strong>, and the machine cuts it into the metal. Too late!</p>"
          "<p>Can validation help? The box is not empty. The length is fine. There are only letters. So Pikle passes every check.</p>"
          "<p>We need a different question: is this <strong>the same</strong> as the original? This is <strong>verification</strong>.</p><!--term-->",
          terms=terms_of("Verification"), cheat=[{"code": "Verification", "say": "Was it entered without changes?"}]),
    learn("Two words that look the same",
          "<p>Many people mix up these two words. Remember the two questions:</p>"
          "<ul><li><strong>Validation:</strong> is it sensible? The computer has a rule.</li><li><strong>Verification:</strong> was it entered correctly? Compare it with something.</li></ul>"
          "<p>You often need both. First check that the data is sensible. Then check that it was entered correctly.</p>",
          image=img("validation-or-verification", 470)),
    learn("Double entry",
          "<p>In a <strong>double entry check</strong>, you type the data two times. The computer compares the two.</p><!--term-->"
          "<p>If they are different, there is a mistake in one of them. The computer does not know which one. So you type <strong>both</strong> again.</p>"
          "<p>You know this from websites. When you choose a new password, you type it twice.</p>",
          terms=terms_of("Double entry check"), cheat=[{"code": "First = Second", "say": "Double entry: are they the same?"}]),
    learn("Watch the double entry check",
          "<p>In the first try, the helper makes a mistake the first time.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the No arrow goes back to <strong>INPUT First</strong>, not to INPUT Second.</p>",
          watch=run(chart("Type the name twice", *TAG), {"With a mistake": ["Pickle", "Pikle", "Pickle", "Pickle"], "No mistake": ["Max", "Max"]}, "pettag", pick="Try")),
    learn("Double entry in pseudocode",
          "<p>There are two inputs in the loop, and one comparison.</p>" + beside(P_TAG, PY_TAG) +
          "<p>What if you make the <strong>same</strong> mistake two times? Then both are Pikle, and the check does not find it. This does not happen often.</p>",
          chart=chart("Type the name twice", *TAG)),
    quiz("Somebody writes First = First. You type Pickle, and then Pikle. What happens?", ["It saves Pickle and does not see the mistake", "It asks for both names again", "It saves Pikle", "It never stops"], 1,
         "First is always the same as First. So the answer is always Yes, and Second is never used.", title="Predict, then run", watch=run(chart("It compares with itself", *TAG_BUG), {"Pickle, Pikle": ["Pickle", "Pikle"]}, "pettag", oops=["Pickle, Pikle"], wait=True)),
    learn("The visual check",
          "<p>In a <strong>visual check</strong>, a person does the work. The screen shows the data. You look at it, and compare it with the original.</p><!--term-->"
          "<p>You do this when you order food. The screen says: \u201cToast. Is this right?\u201d You wanted soup, so you say no.</p>"
          "<ul><li><strong>Good:</strong> you type everything only once.</li><li><strong>Bad:</strong> people are tired or in a hurry. They say yes, and do not look.</li></ul>",
          terms=terms_of("Visual check"), cheat=[{"code": "Visual check", "say": "A person compares it with the original"}]),
    learn("Watch the visual check",
          "<p>You want soup, but you tap Toast. <strong>Correct</strong> is Y for yes, or N for no.</p><!--flow-->"
          "<p><strong>What to notice:</strong> the program only shows the data and asks. The <strong>person</strong> decides if it is right.</p>",
          watch=run(chart("A snack order", *SNACK), {"Toast, N, Soup, Y": ["Toast", "N", "Soup", "Y"], "Soup, Y": ["Soup", "Y"]}, "snack", pick="You type")),
    true_false("In a visual check, the computer decides if the data is correct.", False, "The computer only shows the data. A person looks at it and compares it with the original."),
    sort("Is each check validation or verification?", V,
         [("Type a new password twice", "Verification"), ("The age must be from 5 to 18", "Validation"), ("Read the phone number back to the customer", "Verification"), ("The name box must not be empty", "Validation"), ("The code must be 2 letters and 3 digits", "Validation"), ("Compare the list on the screen with the paper list", "Verification")],
         "Validation uses a rule: is it sensible? Verification compares the data with the original, or with a second copy.", title="Validation or verification?"),
    trace("The helper types Rex, Rxe, Rex and Rex. Finish the trace table.", "Type the name twice", TAG, ["First", "Second", "OUTPUT"], ["Rex", "Rxe", "Rex", "Rex"],
          "Rex and Rxe are different, so both names are typed again. Then they are the same, and the name is saved.", title="Your turn: trace the double entry"),
    fill("Tap the missing parts. This is a visual check for a phone number.", ["REPEAT", "    INPUT Phone", "    [[OUTPUT]] Phone", "    OUTPUT \"Is this right?\"", "    INPUT [[Correct]]", "[[UNTIL]] Correct = [[\"Y\"]]"], ["\"N\"", "IF", "Second"],
         "Show the number, and ask the person. Do it again until the answer is Y."),
    loop("Your turn: the check that never says no",
         "<p><strong>Story:</strong> The shop types each name twice. But the tags are still wrong! Yesterday it made a tag for Pikle.</p>"
         "<ol><li>Run it. Type Pickle, and then Pikle.</li><li>It is happy! What does the question compare?</li><li>Correct the question, and test it again.</li></ol>",
         TAG, "The question must use both names: the first one and the second one.", [(["Pickle", "Pikle", "Pickle", "Pickle"], ["Saved Pickle"]), (["Max", "Max"], ["Saved Max"]), (["Rex", "Rxe", "Bella", "Bella"], ["Saved Bella"])], start="\n".join(TAG_BUG), symbols=("process",), extra=["First = First?", "First <> Second?"], scene="pettag",
         done="Now the shop finds the mistake before it cuts the metal."),
    loop("Your turn: order a snack",
         "<p><strong>Story:</strong> A caf\u00e9 has a screen for orders. You type a snack. The screen shows it. Then you type <strong>Y</strong> if it is right, or <strong>N</strong> if it is wrong.</p>"
         "<ol><li>Input Snack, and show it.</li><li>Input <strong>Correct</strong>.</li><li>Ask if Correct is \"Y\". <strong>No</strong> goes back to INPUT Snack.</li><li>At the end, show: Ordered, and the snack.</li></ol>"
         "<p>Test it with Toast, N, Soup, Y.</p>",
         SNACK, "Three steps are in the loop: input the snack, show the snack, input the answer.", [(["Toast", "N", "Soup", "Y"], ["Toast", "Soup", "Ordered Soup"]), (["Salad", "Y"], ["Salad", "Ordered Salad"]), (["Tea", "N", "Tea", "N", "Milk", "Y"], ["Tea", "Tea", "Milk", "Ordered Milk"])], extra=['Correct = "N"?', "OUTPUT Correct"], scene="snack",
         done="You get the snack that you wanted. That is a visual check."),
    remember(4, "You now know the difference between validation and verification.")]},

 {"id": "test-data", "title": "Test Data", "summary": "Choose normal, abnormal, extreme and boundary data, and use it to find mistakes at the limits.", "steps": [
    learn("How do you test a check?",
          "<p>A quiz program accepts marks from <strong>0 to 20</strong>. You wrote a range check. Does it work?</p>"
          "<p>You cannot test every number in the world. So choose a few values that are good at finding mistakes. This is <strong>test data</strong>.</p>"
          "<p>For each value, first say what <strong>should</strong> happen: accept or reject. Then run the program and compare.</p>"
          "<p>There are four kinds of test data. You will meet them one by one.</p>",
          cheat=[{"code": "Test data", "say": "Values that you choose to test a program"}]),
    learn("Normal and abnormal data",
          "<p><strong>Normal data</strong> is sensible. Most people type values like this. The program must accept it.</p><!--term-->"
          "<p><strong>Abnormal data</strong> is wrong. The program must reject it.</p><!--term-->"
          + rows(("Normal", "7, 12, 15", "Accept"), ("Abnormal", "35, -8, \u201cten\u201d", "Reject"), heads=("Kind", "Marks from 0 to 20", "What should happen")) +
          "<p>Abnormal data can also be the wrong <strong>type</strong>, such as the word ten. A type check must stop it.</p>",
          terms=terms_of("Normal data", "Abnormal data"), cheat=[{"code": "Normal", "say": "Accept"}, {"code": "Abnormal", "say": "Reject"}]),
    learn("Extreme data",
          "<p>Most mistakes hide at the limits. So test the limits!</p>"
          "<p><strong>Extreme data</strong> is the largest and the smallest value that the program <strong>accepts</strong>.</p><!--term-->"
          "<p>For marks from 0 to 20, the extreme data is <strong>0</strong> and <strong>20</strong>. There are only two values.</p>",
          terms=terms_of("Extreme data"), cheat=[{"code": "Extreme", "say": "The largest and smallest accepted"}]),
    learn("Boundary data",
          "<p>A limit is like a wall between good and bad values. <strong>Boundary data</strong> is a <strong>pair</strong>: one value on each side of the wall.</p><!--term-->"
          + rows(("Bottom", "-1", "0"), ("Top", "21", "20"), heads=("Limit", "Reject", "Accept")) +
          "<p>So 20 has two jobs. It is extreme data, and it is also one half of a boundary pair.</p>",
          terms=terms_of("Boundary data"), image=img("test-data-line", 430), cheat=[{"code": "Boundary", "say": "A pair: last accepted, first rejected"}]),
    learn("Watch the tests",
          "<p>Before you press Play, say it: accept or reject?</p><!--flow-->"
          "<p><strong>What to notice:</strong> -1 and 0 are neighbours, but they follow different paths. That is the boundary.</p>",
          watch=run(chart("Marks from 0 to 20", *MARK), {"12": [12], "35": [35], "-1": [-1], "0": [0], "20": [20], "21": [21]}, "marks", pick="Mark")),
    quiz("A lift takes 1 to 8 people. What is the extreme data?", ["1 and 8", "0 and 9", "8 and 9", "4 and 5"], 3,
         "Extreme data is always accepted. 0 and 9 are rejected, so they are not extreme data."),
    quiz("This program has > in place of >=. Which test finds the mistake?", ["0", "12", "20", "35"], 0,
         "0 should be accepted, but 0 > 0 is false. The other three tests give the right result, so they do not see the mistake.", title="Predict, then run", watch=run(chart("The smallest mark is lost", *MARK_GT), {"0": [0], "12": [12]}, "marks", oops=["0"], wait=True)),
    quiz("This program has 21 in place of 20. Which test finds the mistake?", ["21", "20", "0", "35"], 2,
         "21 should be rejected, but the program accepts it. This is why you need both halves of the boundary pair.", title="Predict, then run", watch=run(chart("One mark too many", *MARK_21), {"21": [21], "20": [20]}, "marks", oops=["21"], wait=True)),
    learn("A test plan",
          "<p>Write your tests in a table before you run the program. In an exam, give the <strong>value</strong>, the <strong>kind</strong> and the <strong>reason</strong>.</p>"
          + rows(("12", "Normal", "A usual mark", "Accept"), ("35", "Abnormal", "Too large", "Reject"), ("0", "Extreme", "The smallest accepted", "Accept"), ("20", "Extreme", "The largest accepted", "Accept"), ("20 and 21", "Boundary", "Each side of the top limit", "Accept 20, reject 21"), heads=("Value", "Kind", "Reason", "Expected result")) +
          "<p>Be exact. \u201cA large number\u201d is not test data. Write 35.</p>", cheat=[{"code": "Expected result", "say": "Accept or reject. Decide it first"}]),
    sort("A swimming club takes children from 7 to 17 years old. What kind of test data is each value?", ("Normal", "Abnormal", "Extreme"),
         [("12", "Normal"), ("7", "Extreme"), ("40", "Abnormal"), ("17", "Extreme"), ("10", "Normal"), ("\u201csix\u201d", "Abnormal")],
         "7 and 17 are the limits, and the club accepts them. 40 is too old, and \u201csix\u201d is a word.", title="Which kind?"),
    quiz("The same club takes ages 7 to 17. Which pair is boundary data for the lowest age?", ["6 and 7", "7 and 8", "7 and 17", "5 and 6"], 1,
         "6 is the first rejected value, and 7 is the last accepted value on this side."),
    fill("Tap the words to finish each sentence.", ["[[Normal]] data should be accepted.", "[[Abnormal]] data should be rejected.", "The largest accepted value is [[extreme]] data.", "One value on each side of a limit is [[boundary]] data."], ["Visual", "random"],
         "These four names are in the syllabus. Learn them well."),
    program("Your turn: find two mistakes",
         "<p><strong>Story:</strong> A teacher types the marks of a quiz, from <strong>0 to 20</strong>. This program has <strong>two</strong> mistakes in one condition. With 12, everything looks fine!</p>"
         "<ol><li>Test the bottom limit: -1 and 0.</li><li>Test the top limit: 20 and 21.</li><li>Which two tests give the wrong result? Correct the condition.</li></ol>",
         MARK, "0 must be accepted, so use >=. 21 must be rejected, so the top limit is 20.", [([0], ["Accept"]), ([21], ["Reject"]), ([-1], ["Reject"]), ([20], ["Accept"]), ([12], ["Accept"])], start="\n".join(MARK_BUG), symbols=("process",), extra=["Score > 0 AND Score <= 21?", "Score > 0 AND Score <= 20?", "Score >= 0 AND Score <= 21?"], scene="marks",
         done="Your boundary data found both mistakes. Normal data alone found nothing!"),
    program("Your turn: the swimming club",
         "<p><strong>Story:</strong> The swimming club takes children from <strong>7 to 17</strong>. Type an age. The program shows: Accept, or: Reject.</p>"
         "<p>First write a test plan on paper: one normal value, one abnormal value, the two extreme values and the two boundary pairs. Then draw the program, and run your tests.</p>",
         SWIM, "Ask one question with two parts. Both 7 and 17 are accepted.", SWIM_CASES, extra=["Age > 7 AND Age < 17?", "Age >= 7 OR Age <= 17?"], scene="swim",
         done="Your program passes all the tests: 6, 7, 12, 17, 18 and 40."),
    remember(5, "You can now choose test data that finds mistakes.")]},

 {"id": "ticket-checker", "title": "Quiz and Project: Ticket Checker", "summary": "Answer 8 questions. Then make a program for the school show: it makes a check digit, tests a ticket and counts the seats.", "steps": [
    learn("Section 4 review",
          "<p>You know six validation checks and two verification checks now. Each validation check asks a different question:</p>"
          "<ul><li>First, answer 8 questions.</li><li>Then do the project: a ticket checker for the school show.</li></ul>"
          "<p>If you get stuck, go back to the lesson and come again.</p>", image=img("which-check", 520)),
    quiz("Which check makes sure that a month number is from 1 to 12?", ["Range check", "Length check", "Presence check", "Check digit"], 2, "There is a lowest value, 1, and a highest value, 12.", title="Question 1 of 8"),
    quiz("A form rejects an empty name box. Which check is this?", ["Presence check", "Format check", "Type check", "Range check"], 1, "A presence check makes sure that something has been typed.", title="Question 2 of 8"),
    quiz("A PIN must have 4 characters. Which check rejects 12345?", ["Length check", "Visual check", "Double entry check", "Presence check"], 3, "12345 has 5 characters. A length check counts them.", title="Question 3 of 8"),
    quiz("Which one is verification?", ["Typing an email address twice", "Checking that an age is from 11 to 16", "Checking that a box is not empty", "Testing a check digit"], 0, "Double entry compares the data with a second copy. The others use a rule, so they are validation.", title="Question 4 of 8"),
    quiz("A check digit is (3 x first + 2 x second + third) MOD 10. What is the check digit for 413?", ["7", "8", "17", "1"], 2, "12 + 2 + 3 is 17. 17 divided by 10 leaves 7.", title="Question 5 of 8"),
    quiz("A program accepts marks from 1 to 50. What is the boundary data for the top limit?", ["50 and 51", "1 and 50", "49 and 50", "51 and 52"], 1, "50 is the last accepted value, and 51 is the first rejected value.", title="Question 6 of 8"),
    fill("This program accepts ages from 5 to 11. Tap the missing parts.", ["REPEAT", "    INPUT Age", "UNTIL Age [[>=]] 5 [[AND]] Age <= 11"], ["OR", "<="], "5 is accepted, so use >=. Both parts must be true, so use AND.", title="Question 7 of 8: fill in the blanks"),
    fill("This is a double entry check. Tap the missing parts.", ["REPEAT", "    INPUT First", "    INPUT [[Second]]", "UNTIL First [[=]] Second"], ["First", "<>"], "Type the data twice. Stop when the two are the same.", title="Question 8 of 8: fill in the blanks"),
    learn("Project: ticket checker",
          "<p>Your school has a show tonight. Each ticket has 4 digits and a check digit. People at the door type the number. You make the programs.</p>"
          + rows(("1. Make the digit", "Work out the check digit for a new ticket", "Check digit"), ("2. Check a ticket", "Say if a typed ticket is valid", "Check digit"), ("3. How many tickets?", "Sell 1 to 6 tickets to each person", "Range check"), heads=("Part", "What it does", "Check")) +
          "<p>The weights are 4, 3, 2 and 1. Try it by hand with ticket 4173:</p>"
          "<p>4 * 4 + 1 * 3 + 7 * 2 + 3 * 1 = 36. The remainder is 6, so the ticket says <strong>41736</strong>.</p>", project=True),
    loop("Part 1: make the check digit",
         "<p>The board has a loop that asks for 4 digits. But it does not work out anything yet. Add three boxes:</p>"
         "<ol><li>Set the total to 0 <strong>before</strong> the loop. Tap START and add a process.</li><li>Tap <strong>INPUT Digit</strong> and add a process. Multiply the digit by its weight, and add it to the total.</li><li>Tap <strong>Place <= 4?</strong> and add an output. It is on the No path. Show the remainder, and then add STOP.</li></ol>"
         "<p>For 4, 1, 7, 3 it must show 6.</p>",
         MAKE, "Place goes 1, 2, 3, 4 and the weights go 4, 3, 2, 1. So the weight is 5 - Place.", [([4, 1, 7, 3], [6]), ([4, 7, 1, 3], [2]), ([2, 5, 8, 0], [9]), ([9, 9, 9, 9], [0])], start=MAKE_START, asks=False, symbols=("terminator", "process", "output"), extra=["Total ← Total + Digit * Place", "OUTPUT Total", "Total ← 1"], scene="ticket",
         done="You can print the tickets now!", project=True),
    loop("Part 2: check a ticket",
         "<p>It is 7 o\u2019clock. People come to the door. You type the 4 digits of a ticket, and then the check digit.</p>"
         "<p>The board works out the total. Add the rest:</p>"
         "<ol><li>Tap <strong>Place <= 4?</strong> and add an input for the check digit.</li><li>Ask if the remainder is the same.</li><li>Show: Valid, or: Not valid. Both paths go to STOP.</li></ol>"
         "<p>41736 must be valid. If two digits change places, 47136, it must not be valid.</p>",
         TICKET, "Do the same as with the gym card: compare MOD(Total, 10) with Check.", [([4, 1, 7, 3, 6], ["Valid"]), ([4, 7, 1, 3, 6], ["Not valid"]), ([9, 9, 9, 9, 0], ["Valid"]), ([2, 5, 8, 0, 8], ["Not valid"])], start=TICKET_START, extra=["Total = Check?", "MOD(Total, 10) <> Check?"], scene="ticket",
         done="Now try 9, 1, 7, 3, 6. It is a wrong ticket, but it passes! A check digit finds many mistakes, not all of them.", project=True),
    loop("Part 3: how many tickets?",
         "<p>One person can buy <strong>1 to 6</strong> tickets. Draw the whole program. It asks for the number of tickets, and asks again until the number is good. Then it shows the number.</p>"
         "<p>Before you begin, choose your test data. What is the boundary data at each limit?</p>"
         "<p>For 0, 7 and 3 it must show only 3.</p>",
         MANY, "Input the number first, and then ask one question with both limits. No goes back to the input.", [([0, 7, 3], [3]), ([1], [1]), ([6], [6])], extra=["Tickets > 1 AND Tickets < 6?", "Tickets >= 1 OR Tickets <= 6?"], scene="ticket",
         done="The show can begin! The boundary data is 0 and 1, and 6 and 7. Your program passes all four.", project=True),
    remember(6, "You can now stop wrong data, and choose good test data for your checks.")]},
]


def prove():
    """Every result that the lessons state, run in the flowchart engine. The Python versions show the same."""
    def shows(code, *pairs):
        for ins, want in pairs:
            got = result(code, ins)
            assert got == want, (code, ins, got, want)
    shows(TANK, ([20, 30, 25], ["Set to 25"]), ([28], ["Set to 28"]), ([15, 29, 22], ["Set to 22"]))
    shows(TANK_OR, ([50], ["Set to 50"]))
    shows(TANK_GT, ([22, 25], ["Set to 25"]))
    shows(NICK, (["Jo", "Mango"], ["Hi Mango"]), (["Sunflower", "Sunny"], ["Hi Sunny"]))
    shows(NAME, (["", "Lee"], ["Thank you"]))
    shows(NAME_BUG, (["Lee", ""], ["Thank you"]))
    shows(WEIGHT, (["12"], ["TRUE"]), (["two"], ["FALSE"]), (["4kg"], ["FALSE"]), (["2.5"], ["FALSE"]), ([""], ["TRUE"]))
    shows(CODE, (["PK481"], ["TRUE"]), *(([c], ["FALSE"]) for c in ("PL481", "PK48", "PK4A1", "pk481", "PK4812")))
    shows(GYM, ([5, 2, 7], ["6"]), ([2, 5, 7], ["3"]), ([5, 7, 7], ["6"]), ([9, 1, 4], ["3"]), ([3, 4, 2], ["9"]), ([4, 1, 3], ["7"]))
    shows(GYM_BUG, ([5, 2, 7], ["0"]))
    shows(CARD, ([5, 7, 7, 6], ["Valid"]))
    shows(TAG_BUG, (["Pickle", "Pikle"], ["Saved Pickle"]))
    shows(TICKET, ([9, 1, 7, 3, 6], ["Valid"]))
    for v, a, b, c in ((-1, "Reject", "Reject", "Reject"), (0, "Accept", "Reject", "Accept"), (12, "Accept", "Accept", "Accept"), (20, "Accept", "Accept", "Accept"), (21, "Reject", "Reject", "Accept"), (35, "Reject", "Reject", "Reject")):
        shows(MARK, ([v], [a])), shows(MARK_GT, ([v], [b])), shows(MARK_21, ([v], [c]))
    same(PY_TANK, TANK, [20, 30, 25], [28])
    same(PY_CODE, CODE, *([c] for c in ("PK481", "PL481", "PK48", "PK4A1", "pk481")))
    same(PY_CARD, CARD, [5, 2, 7, 6], [2, 5, 7, 6], [9, 1, 4, 3])
    same(PY_TAG, TAG, ["Pickle", "Pikle", "Pickle", "Pickle"], ["Max", "Max"])
    for a, b in ((P_TANK, TANK), (P_CODE, CODE), (P_CARD, CARD), (P_TAG, TAG)):      # the pseudocode and the flowchart are the same program
        x, y = (laid_out("\n".join(c)) for c in (a, b))
        assert [s["text"].rstrip("?") for s in x["shapes"]] == [s["text"].rstrip("?") for s in y["shapes"]] and len(x["lines"]) == len(y["lines"]), a


if __name__ == "__main__":
    prove()
    for les in LESSONS:      # the text of a lesson and of a draw task is HTML: no bare sign may be left
        for st in les["steps"]:
            text = re.sub(r"<!--.*?-->", "", st.get("html", ""))
            assert not re.search(r"[ \u00a0][<>]=?[ \u00a0]|<>|<=|(?<![a-z-])>=", text), text
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), st["title"]
    save(4, LESSONS, FC2)
