"""Builds content/flowchart-course-2/notes-4.json (Flowcharts Advanced, Section 4 notes: the same theory in full, for revision and printing).
Key word cards, alt text, Remember points and flowcharts come from make_flowchart2_section4.py. Run: python3 scripts/make_flowchart2_notes4.py"""
from make_flowchart2_notes1 import dtask, stask
from make_flowchart2_notes2 import im, ntrace
from make_flowchart2_section1 import ASK, FC2, pc_pseudo, python
from make_flowchart2_section3 import chart, choose, count, out, rows, run, signs
from make_flowchart2_section4 import (CARD, CHECKS, CODE, GYM, MARK, NAME, P_CARD, P_CODE, P_TAG, P_TANK, PY_CARD, PY_CODE, PY_TAG, PY_TANK, REM24, SNACK, T24, TAG, TANK, TEST, WEIGHT, accept, ask_until, digits, total)
from make_flowchart_notes1 import save_notes
from make_flowchart_notes3 import bad, points
from make_flowchart_section1 import until


def terms(*names):
    return [{"term": T24[n]["word"], "say": T24[n]["say"], "eg": T24[n]["eg"]} for n in names]


OVEN = ask_until("Heat", "Heat >= 100 AND Heat <= 250", "OUTPUT Heat")
SLIDE = ["INPUT Age", *choose("Age >= 3 AND Age <= 8?", out("Come in"), out("Sorry"))]
TEAM = ["Tries ← 0", *until("LENGTH(Team) >= 4 AND LENGTH(Team) <= 10?", "INPUT Team", "Tries ← Tries + 1"), "OUTPUT Tries"]
EGGS = ["INPUT Eggs", "Good ← TRUE", *digits("Eggs", 1, "LENGTH(Eggs)"), "OUTPUT Good"]
EMAIL = ask_until("Email", 'Email <> ""', "OUTPUT Email")
ITEM = ["INPUT Item", "Last ← SUBSTRING(Item, 4, 1)", *choose('LENGTH(Item) = 4 AND Last = "X"?', out("Valid"), out("Not valid"))]
BUS = [*total(2, "(3 - Place)"), "OUTPUT MOD(Total, 10)"]
LOCKER = [*total(3, "Place"), "OUTPUT MOD(Total, 10)"]
BOOK = [*total(2, "(3 - Place)"), *TEST]
STREET = [*until('Correct = "Y"?', "INPUT Street", "OUTPUT Street", "INPUT Correct"), *out("Saved")]
PHONE = [*until("First = Second?", "INPUT First", "INPUT Second"), "OUTPUT First"]
CITY = ["Tries ← 0", *until("First = Second?", "INPUT First", "INPUT Second", "Tries ← Tries + 1"), "OUTPUT Tries"]
FRIDGE, TIMER = accept("Temp", "Temp >= 2 AND Temp <= 8"), accept("Minutes", "Minutes >= 30 AND Minutes <= 180")
AGES = ["Good ← 0", *count(4, "INPUT Age", *choose("Age >= 0 AND Age <= 120?", ["Good ← Good + 1"])), "OUTPUT Good"]
SHOE = [*until("First = Second AND First >= 20 AND First <= 50?", "INPUT First", "INPUT Second"), "OUTPUT First"]
LOOP = {"symbols": ASK, "checks": ["decision", "loop"]}
ONE = {"symbols": ASK, "checks": ["decision"]}
DIGITS = {"symbols": ASK, "checks": ["loop"]}
KINDS = ("Normal", "Abnormal", "Extreme")

CONCEPTS = [
 {"id": "range-and-length", "lesson": "range-and-length-checks", "title": "Validation: range and length checks",
  "intro": signs("<p><strong>Validation</strong> is an automatic check. It asks: is this data sensible? It does not know if the data is right.</p>"
           "<p>These two checks have a lowest and a highest limit:</p>"
           + rows(("Range check", "The value", "Temp >= 22 AND Temp <= 28"), ("Length check", "The number of characters", "LENGTH(Nick) >= 3 AND LENGTH(Nick) <= 8"), heads=("Check", "What it tests", "Condition")) +
           "<p>If the data is not good, the program asks again. A REPEAT loop does this well, because you must ask at least one time.</p>") + pc_pseudo(P_TANK, "A range check") + python(PY_TANK),
  "terms": terms("Validation", "Range check", "Length check"),
  "steps": points("Find the lowest value and the highest value.", "Decide if the limits are good values. If they are, use >= and <=.", "Join both parts with AND.", "Put the input inside the loop.", "Go back to the input until the condition is true."),
  "images": [im("check-at-the-door", 420), im("range-check-line", 380)],
  "example": {"title": "a fish tank heater", "intro": "<p>The fish need 22 to 28 degrees.</p>", "watch": run(chart("Fish tank heater", *TANK), {"20, 30, 25": [20, 30, 25], "28": [28]}, "tank", pick="You type"),
              "explain": points("20 is too low, so the program asks again.", "30 is too high, so it asks again.", "25 passes both parts. Only then does the heater get the value.", "28 is the highest good value, and it passes.")},
  "trace": [ntrace("The oven takes 100 to 250 degrees. You type 90, 300 and 180. Finish the trace table.", "Oven", OVEN, ["Heat", "OUTPUT"], [90, 300, 180], "90 is too low and 300 is too high. 180 passes, so it is shown.")],
  "mistakes": [bad("Temp >= 22 OR Temp <= 28", "Every number passes, even 50.", "Use AND"),
               bad("Temp > 22 AND Temp < 28", "22 and 28 are good, but they are rejected.", "Use >= and <="),
               bad("Nick >= 3 for a length check", "This compares the word, not its length.", "LENGTH(Nick) >= 3")],
  "remember": REM24[1],
  "practice": [
    dtask("Easy", "The oven", "An oven takes <strong>100 to 250</strong> degrees. It asks again until the number is good. But it rejects 100! Correct the condition.", OVEN, [([90, 100], [100]), ([300, 250], [250]), ([180], [180])], "100 is a good value, so use >=.", start="\n".join(OVEN).replace("Heat >= 100", "Heat > 100"), symbols=("process",), checks=["loop"], extra=["Heat > 100 AND Heat <= 250?", "Heat >= 100 OR Heat <= 250?"]),
    dtask("Medium", "The small slide", "A slide in the park is for children from <strong>3 to 8</strong> years old. Type an age. Draw the whole program. It shows: Come in, or: Sorry.", SLIDE, [([3], ["Come in"]), ([8], ["Come in"]), ([2], ["Sorry"]), ([9], ["Sorry"])], "One question has both limits.", "Test the limits: 2 and 3, 8 and 9.", extra=["Age > 3 AND Age < 8?", "Age >= 3 OR Age <= 8?"], **ONE),
    dtask("Challenge", "The team name", "A team name must have <strong>4 to 10</strong> characters. Ask for the name until it is good. Count how many times you ask. Draw the whole program. At the end it shows only this number.", TEAM, [(["Red", "Fast Foxes"], [2]), (["Lions"], [1]), (["A", "The Purple Pandas", "Bees"], [3])], "Set Tries to 0 before the loop. Add 1 after each input.", "A space is also a character. \u201cFast Foxes\u201d has 10.", extra=["Tries ← 1", "LENGTH(Team) > 4 AND LENGTH(Team) < 10?"], **LOOP)]},

 {"id": "presence-type-format", "lesson": "presence-type-and-format-checks", "title": "Presence, type and format checks",
  "intro": signs("<p>These checks look at the data in other ways:</p>"
           + rows(("Presence check", "Is anything there?", 'Name <> ""'), ("Type check", "Is it the right kind?", "Each character is a digit"), ("Format check", "Does it follow the pattern?", "PK, and then 3 digits"), heads=("Check", "Question", "Example")) +
           "<p>Two tools help you to look at a text. <strong>LENGTH(Code)</strong> counts the characters. <strong>SUBSTRING(Code, 3, 1)</strong> takes 1 character, from place 3. The first character is number 1.</p>"
           "<p>Do the presence check first. If the box is empty, a type check has no characters to look at, so it finds nothing wrong.</p>") + pc_pseudo(P_CODE, "A format check") + python(PY_CODE),
  "terms": terms("Presence check", "Type check", "Format check"),
  "steps": points("Set the flag Good to TRUE.", "Go through the characters with a loop.", "Take one character with SUBSTRING.", "If it is before \"0\" or after \"9\", it is not a digit. Set Good to FALSE.", "At the end, look at Good.", "For a format check, use one question for each part of the pattern."),
  "images": [im("format-check-parts", 440)],
  "example": {"title": "a weight for a parcel", "intro": "<p>The weight must be a whole number, so every character must be a digit.</p>", "watch": run(chart("Is it a whole number?", *WEIGHT), {"12": ["12"], "4kg": ["4kg"], "two": ["two"]}, "parcel", pick="Weight"),
              "explain": points("12 has two digits, so Good stays TRUE.", "In 4kg, the letters k and g make Good FALSE.", "In \u201ctwo\u201d, no character is a digit.")},
  "trace": [ntrace("You type 7x5 for the weight. Finish the trace table.", "Is it a whole number?", WEIGHT, ["Weight", "Good", "Index", "Digit", "OUTPUT"], ["7x5"], "Only x is not a digit. Good becomes FALSE there. The 5 after it does not make Good TRUE again.")],
  "mistakes": [bad('Name = "" as the end condition', "Then the loop stops when the box is empty.", 'Name <> ""'),
               bad("Good ← TRUE inside the loop", "Then one good character hides a bad one.", "Set it before the loop"),
               bad("SUBSTRING(Code, 0, 1) for the first character", "Here the first character is number 1.", "SUBSTRING(Code, 1, 1)")],
  "remember": REM24[2],
  "practice": [
    dtask("Easy", "How many eggs?", "This type check looks at each character of a number. But it accepts x2! Which character does it never check? Correct it.", EGGS, [(["x2"], ["FALSE"]), (["12"], ["TRUE"]), (["six"], ["FALSE"]), (["1o"], ["FALSE"])], "The loop must begin at the first character, so Index begins at 1.", start="\n".join(EGGS).replace("FOR Index ← 1", "FOR Index ← 2"), symbols=("process",), checks=["loop"], extra=["Index ← 2", "Index ← 0"]),
    dtask("Medium", "Your email address", "Draw the whole program. Ask for an email address until the box is not empty. Then show the address.", EMAIL, [(["", "mia@home.com"], ["mia@home.com"]), (["leo@home.com"], ["leo@home.com"]), (["", "", "eva@home.com"], ["eva@home.com"])], "Two speech marks with nothing between them mean \u201cempty\u201d.", "To test it, leave the box empty and tap Enter.", extra=['Email = ""?'], **LOOP),
    dtask("Challenge", "Codes that end with X", "The code of a toy has <strong>4 characters</strong>, and the <strong>last</strong> one is X, such as 12BX. Draw the whole program. It shows: Valid, or: Not valid.", ITEM, [(["12BX"], ["Valid"]), (["12BY"], ["Not valid"]), (["12X"], ["Not valid"]), (["X123"], ["Not valid"]), (["123BX"], ["Not valid"])], "The last of 4 characters is number 4: SUBSTRING(Item, 4, 1).", "Both parts must be true, so use AND.", extra=["Last ← SUBSTRING(Item, 1, 1)", 'LENGTH(Item) = 4 OR Last = "X"?'], **ONE)]},

 {"id": "check-digit", "lesson": "check-digits", "title": "Check digits",
  "intro": signs("<p>A <strong>check digit</strong> is an extra digit at the end of a number. The computer works it out from the other digits. So it can find typing mistakes, such as two digits that change places.</p>"
           "<p>The gym uses the weights 3, 2 and 1. For 527:</p>"
           + rows(("5", "3", "15"), ("2", "2", "4"), ("7", "1", "7"), ("", "Total", "26"), heads=("Digit", "Weight", "Digit * weight")) +
           "<p>MOD(26, 10) is 6, because 26 divided by 10 leaves 6. So the card number is 5276.</p>"
           "<p>It is not perfect. 577 also gives 6, so the wrong card 5776 passes.</p>") + pc_pseudo(P_CARD, "Test a card") + python(PY_CARD),
  "terms": terms("Check digit"),
  "steps": points("Set the total to 0.", "Input one digit at a time.", "Multiply it by its weight, and add it to the total.", "After the loop, find the remainder with MOD(Total, 10).", "To make a card, put this digit at the end.", "To test a card, compare it with the last digit."),
  "images": [im("check-digit-steps", 500), im("check-digit-found-and-missed", 430)],
  "example": {"title": "the gate of the gym", "intro": "<p>The second card has two digits in the wrong order.</p>", "watch": run(chart("Test a card", *CARD), {"5276": [5, 2, 7, 6], "2576": [2, 5, 7, 6]}, "gymcard", pick="Card"),
              "explain": points("5276: the total is 26, and the remainder is 6. It is the same as the last digit.", "2576: the total is 23, and the remainder is 3. It is not 6, so there is a mistake.")},
  "trace": [ntrace("The digits are 8, 0 and 5. Finish the trace table.", "Make a check digit", GYM, ["Total", "Place", "Digit", "OUTPUT"], [8, 0, 5], "8 * 3 is 24. 0 * 2 adds nothing. 24 + 5 is 29, and the remainder is 9.")],
  "mistakes": [bad("The same weight for each digit", "Then 527 and 257 get the same total.", "Use different weights"),
               bad("Compare Total with Check", "The total can be larger than 9.", "Compare MOD(Total, 10) with Check"),
               bad("DIV(Total, 10)", "DIV gives how many tens there are.", "MOD gives what is left")],
  "remember": REM24[3],
  "practice": [
    dtask("Easy", "The bus card", "A bus card has 2 digits with the weights 2 and 1. The check digit must be <strong>one</strong> digit. For 9 and 5 the program shows 23. It must show 3. Correct it.", BUS, [([9, 5], [3]), ([4, 1], [9]), ([5, 0], [0])], "Divide by 10 to get one digit.", start="\n".join(BUS).replace("OUTPUT MOD(Total, 10)", "OUTPUT MOD(Total, 100)"), symbols=("process",), checks=["loop"], extra=["OUTPUT MOD(Total, 100)", "OUTPUT DIV(Total, 10)"]),
    dtask("Medium", "The locker number", "A locker number has 3 digits. This time the weights go <strong>up</strong>: 1, 2 and 3. Draw the whole program. Type the digits one at a time. It shows the check digit.", LOCKER, [([1, 1, 1], [6]), ([2, 3, 4], [0]), ([9, 0, 1], [2])], "Place goes 1, 2, 3, so it is the weight.", extra=["Total ← Total + Digit * (4 - Place)", "OUTPUT Total"], **DIGITS),
    dtask("Challenge", "The library book", "A book has 2 digits with the weights 2 and 1, and then a check digit. Draw the whole program. Type the 2 digits in a loop, and then the check digit. It shows: Valid, or: Not valid.", BOOK, [([4, 3, 1], ["Valid"]), ([3, 4, 1], ["Not valid"]), ([9, 9, 7], ["Valid"]), ([9, 9, 0], ["Not valid"])], "The weight is 3 - Place.", "The input of the check digit comes after the loop.", extra=["Total = Check?", "Total ← Total + Digit"], **LOOP)]},

 {"id": "verification", "lesson": "verification-checks", "title": "Verification: double entry and visual checks",
  "intro": signs("<p><strong>Verification</strong> asks: was the data entered or copied without changes? It is different from validation:</p>"
           + rows(("Validation", "Is it sensible?", "The computer has a rule"), ("Verification", "Was it entered correctly?", "Compare it with the original, or with a second copy"), heads=("Word", "Question", "How")) +
           "<p>There are two ways to do it:</p>"
           "<ul><li><strong>Double entry check:</strong> type the data twice. The computer compares the two.</li><li><strong>Visual check:</strong> the screen shows the data. A person compares it with the original.</li></ul>"
           "<p>Neither one proves that the data is true. If the paper is wrong, you copy the mistake correctly!</p>") + pc_pseudo(P_TAG, "A double entry check") + python(PY_TAG),
  "terms": terms("Verification", "Visual check", "Double entry check"),
  "steps": points("Double entry: input the data two times, in two variables.", "Compare them. If they are different, go back to the first input.", "Visual check: input the data one time, and show it.", "Ask the person if it is right.", "If the answer is no, go back to the input."),
  "images": [im("validation-or-verification", 470)],
  "example": {"title": "a name tag for a dog", "intro": "<p>In the first try, one letter is missing.</p>", "watch": run(chart("Type the name twice", *TAG), {"With a mistake": ["Pickle", "Pikle", "Pickle", "Pickle"], "No mistake": ["Max", "Max"]}, "pettag", pick="Try"),
              "explain": points("Pickle and Pikle are different, so both are typed again.", "The computer does not know which one is wrong.", "The name is saved only when the two are the same.")},
  "trace": [ntrace("You type Tea and N, and then Milk and Y. Finish the trace table.", "A snack order", SNACK, ["Snack", "Correct", "OUTPUT"], ["Tea", "N", "Milk", "Y"], "The order is shown each time. After N the loop goes back. After Y it stops.", given=1)],
  "mistakes": [bad("First = First", "It compares a value with itself, so it is always true.", "First = Second"),
               bad("Go back to INPUT Second only", "Maybe the first one is wrong.", "Type both again"),
               bad("\u201cVerification proves that the data is true\u201d", "It only finds changes.", "It shows that the data was copied correctly")],
  "remember": REM24[4],
  "practice": [
    dtask("Easy", "The street name", "This visual check shows the street and asks if it is right. But it stops when you type N! Correct it.", STREET, [(["Hill Rd", "N", "Mill Rd", "Y"], ["Hill Rd", "Mill Rd", "Saved"]), (["Lake St", "Y"], ["Lake St", "Saved"])], "The loop must stop when the answer is yes.", start="\n".join(STREET).replace('Correct = "Y"', 'Correct = "N"'), symbols=("process",), checks=["loop"], extra=['Correct = "N"?', 'Street = "Y"?']),
    dtask("Medium", "A phone number", "Draw a double entry check for a phone number. Use the variables <strong>First</strong> and <strong>Second</strong>. When they are the same, show the number.", PHONE, [([5551, 5557, 5551, 5551], [5551]), ([1234, 1234], [1234]), ([1, 2, 3, 4, 5, 5], [5])], "Both inputs are in the loop.", extra=["First <> Second?"], **LOOP),
    dtask("Challenge", "How many tries?", "Type the name of a city twice. Do it again until the two are the same. Draw the whole program. It shows only how many <strong>tries</strong> you needed.", CITY, [(["Rome", "Rome"], [1]), (["Rome", "Rom", "Rome", "Rome"], [2]), (["Oslo", "Olso", "Osol", "Oslo", "Oslo", "Oslo"], [3])], "One try is two inputs. So add 1 one time in each round.", extra=["Tries ← Tries + 2", "Tries ← 1"], **LOOP)]},

 {"id": "choosing-test-data", "lesson": "test-data", "title": "Test data",
  "intro": signs("<p><strong>Test data</strong> is a set of values that you choose to test a program. For marks from 0 to 20:</p>"
           + rows(("Normal", "Sensible values", "7, 12", "Accept"), ("Abnormal", "Wrong values", "35, \u201cten\u201d", "Reject"), ("Extreme", "The largest and smallest accepted values", "0, 20", "Accept"), ("Boundary", "A pair at each limit", "-1 and 0, 20 and 21", "Reject one, accept one"), heads=("Kind", "What it is", "Examples", "Expected result")) +
           "<p>20 is extreme data. It is also one half of the boundary pair 20 and 21.</p>"
           "<p>Most mistakes are at the limits. So extreme and boundary data find more mistakes than normal data.</p>"),
  "terms": terms("Normal data", "Abnormal data", "Extreme data", "Boundary data"),
  "steps": points("Find the lowest and the highest value that the program accepts.", "Choose one value in the middle. It is normal data.", "Choose one value far outside, or the wrong type. It is abnormal data.", "The two limits are the extreme data.", "At each limit, take the last accepted and the first rejected value. This is boundary data.", "For each value, write what should happen. Then run the program."),
  "images": [im("test-data-line", 430)],
  "example": {"title": "marks from 0 to 20", "intro": "<p>Say \u201caccept\u201d or \u201creject\u201d before you press Play.</p>", "watch": run(chart("Marks from 0 to 20", *MARK), {"12": [12], "35": [35], "-1": [-1], "0": [0], "20": [20], "21": [21]}, "marks", pick="Mark"),
              "explain": points("12 is normal, and 35 is abnormal.", "0 and 20 are accepted. They are extreme data.", "-1 and 0 are a boundary pair. 20 and 21 are the other pair.")},
  "trace": [ntrace("You type the boundary value 21. Finish the trace table.", "Marks from 0 to 20", MARK, ["Score", "OUTPUT"], [21], "21 <= 20 is false, so the condition is false. The program shows Reject.", given=0, note="Go from left to right.")],
  "mistakes": [bad("\u201c21 is extreme data\u201d", "Extreme data is always accepted. 21 is rejected.", "20 is extreme data"),
               bad("Only one value for a boundary", "One half of the wall is not tested.", "Give the pair: 20 and 21"),
               bad("\u201cA big number\u201d", "This is not exact.", "Write the value: 35")],
  "remember": REM24[5],
  "practice": [
    stask("Easy", "The bus", "A bus takes 1 to 50 people. What kind of test data is each value?", KINDS, [("50", "Extreme"), ("23", "Normal"), ("90", "Abnormal"), ("1", "Extreme"), ("\u201cmany\u201d", "Abnormal"), ("8", "Normal")], "1 and 50 are the smallest and the largest accepted values."),
    dtask("Medium", "The fridge", "A fridge must be from <strong>2 to 8</strong> degrees. This program has <strong>two</strong> mistakes in one condition. Test 1, 2, 8 and 9. Then correct it.", FRIDGE, [([1], ["Reject"]), ([2], ["Accept"]), ([8], ["Accept"]), ([9], ["Reject"]), ([5], ["Accept"])], "1 must be rejected and 8 must be accepted.", start="\n".join(FRIDGE).replace("Temp >= 2 AND Temp <= 8", "Temp >= 1 AND Temp < 8"), symbols=("process",), checks=["decision"], extra=["Temp >= 1 AND Temp < 8?", "Temp >= 2 AND Temp < 8?", "Temp >= 1 AND Temp <= 8?"]),
    dtask("Challenge", "The exam timer", "An exam takes from <strong>30 to 180</strong> minutes. First choose your boundary data. Then draw the whole program. It shows: Accept, or: Reject.", TIMER, [([29], ["Reject"]), ([30], ["Accept"]), ([180], ["Accept"]), ([181], ["Reject"]), ([90], ["Accept"])], "The boundary data is 29 and 30, and 180 and 181.", "Both limits are accepted, so use >= and <=.", extra=["Minutes > 30 AND Minutes < 180?", "Minutes >= 30 OR Minutes <= 180?"], **ONE)]},

 {"id": "which-check-do-i-need", "lesson": "ticket-checker", "title": "Which check do I need?",
  "intro": signs("<p>Read the problem slowly. Some words tell you which check to use:</p>"
           + rows(("\u201cfrom 1 to 6\u201d, \u201cat most 50\u201d", "Range check", "Tickets >= 1 AND Tickets <= 6"), ("\u201cexactly 4 characters\u201d", "Length check", "LENGTH(PIN) = 4"), ("\u201cmust not be empty\u201d", "Presence check", 'Name <> ""'), ("\u201ca whole number\u201d", "Type check", "Each character is a digit"), ("\u201cPK and then 3 digits\u201d", "Format check", "Test each part"), ("\u201ca card number\u201d", "Check digit", "MOD(Total, 10) = Check"), ("\u201cwithout typing mistakes\u201d", "Verification", "First = Second"), heads=("Words in the question", "Check", "Example")) +
           "<p>One input often needs more than one check. A PIN needs a presence check, a type check and a length check.</p>"),
  "steps": points("Look at each input, one at a time.", "Ask what can go wrong with it.", "Choose a check for each problem.", "Draw the check, and send the user back to the input.", "Test it with normal, abnormal, extreme and boundary data."),
  "images": [im("which-check", 520)],
  "example": {"title": "a name for a parcel", "intro": "<p>A name can be almost anything, so a presence check is enough here.</p>", "watch": run(chart("A name for the parcel", *NAME), {"nothing, Lee": ["", "Lee"], "Lee": ["Lee"]}, "parcel", pick="You type"),
              "explain": points("The empty box is rejected, and the program asks again.", "Lee passes. The program does not know if Lee is the right person.")},
  "trace": [ntrace("You type 20, 21, 60, 60, 38 and 38. Finish the trace table.", "Shoe size, typed twice", SHOE, ["First", "Second", "OUTPUT"], [20, 21, 60, 60, 38, 38], "20 and 21 are different. 60 and 60 are the same, but 60 is too large. 38 and 38 pass both checks.")],
  "mistakes": [bad("A range check for a name", "A name is not a number.", "Use a presence check"),
               bad("\u201cValidation makes sure that the data is correct\u201d", "It only makes sure that the data is sensible.", "Say \u201csensible\u201d"),
               bad("Double entry as a validation check", "It compares two copies, so it is verification.", "Verification")],
  "remember": REM24[6],
  "practice": [
    stask("Easy", "Choose the check", "Which check finds each problem?", CHECKS, [("The city box is empty", "Presence check"), ("A 6-digit code has only 5 digits", "Length check"), ("Somebody types \u201cblue\u201d for the number of cups", "Type check"), ("A car number must be 2 letters and 2 digits, but it is 22AB", "Format check")], "22AB has the right length, but the letters and digits are in the wrong places."),
    dtask("Medium", "How many good ages?", "Type 4 ages. A good age is from <strong>0 to 120</strong>. Draw the whole program. It shows how many of the 4 ages are good.", AGES, [([5, 130, 0, 120], [3]), ([-1, 121, 200, -5], [0]), ([10, 20, 30, 40], [4])], "The counter begins at 0. Add 1 on the Yes path.", extra=["Age > 0 AND Age < 120?", "Good ← Good + Age"], **LOOP),
    dtask("Challenge", "Shoe size, typed twice", "Type a shoe size twice. The two must be the <strong>same</strong>, and the size must be from <strong>20 to 50</strong>. Ask again until both checks pass. Then show the size. Use the variables First and Second.", SHOE, [([20, 21, 60, 60, 38, 38], [38]), ([20, 20], [20]), ([19, 19, 50, 50], [50])], "One condition can have three parts. Join them with AND.", "The first part is verification. The other two are a range check.", extra=["First = Second OR First >= 20 AND First <= 50?"], **LOOP)]},
]

if __name__ == "__main__":
    save_notes(4, "Section 4 Notes: Check the Data", "Range, length, presence, type and format checks, check digits, verification and test data, with worked examples, trace tables and tasks.", CONCEPTS, FC2)
