"""Writes content/python-course-2/notes-3.json: the Section 3 notes page of Python Course 2 (Validation, Verification and Test Data).
Edit this script and run it again (python3 scripts/make_python2_notes3.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 32 characters or fewer (practice boxes are narrower than lesson boxes), so they fit a 390px phone screen.
Cambridge pseudocode has no try, isdigit or isalpha, so those parts are Python only (the explain points say so)."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "notes-3.json"


def img(src, alt, caption=None, height=480):
    out = {"src": f"python-course-2/{src}", "alt": alt, "width": 640, "height": height}
    if caption:
        out["caption"] = caption
    return out


def term(word, say, eg=None, mark=None):
    out = {"term": word, "say": say}
    if eg:
        out["eg"] = eg
    if mark:
        out["mark"] = mark
    return out


def task(level, title, text, starter, solution, pseudo=None, solution_pseudo=None, explain=None):
    out = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution}
    if pseudo:
        out["pseudo"] = pseudo
    if solution_pseudo:
        out["solution_pseudo"] = solution_pseudo
    if explain:
        out["explain"] = explain
    return out


TURN = "# Write the Python here"

concepts = []

# 1. Validation and verification ------------------------------------------------------------
concepts.append({
    "id": "validation-and-verification",
    "lesson": "validation-and-verification",
    "title": "Validation and verification",
    "intro": "<p>A program believes whatever it is told. If someone types an age of 200, it will use 200. Two kinds of check stop bad data: "
             "<strong>validation</strong> checks the data is possible, and <strong>verification</strong> checks it is what the user meant.</p>",
    "terms": [
        term("Validation", "An automatic check that the data a user enters is possible and sensible. It does not prove that the data is correct."),
        term("Verification", "A check that the data entered is what the user meant to enter, for example by typing it twice."),
        term("Valid data", "Data that passes the validation checks."),
        term("Invalid data", "Data that fails a check, so it is rejected."),
        term("Validation loop", "Keeps asking until the input passes the check. Pseudocode uses <code>REPEAT … UNTIL</code>."),
    ],
    "steps": [
        "Decide the rule. For hours of sleep, a sensible value is 0 to 24.",
        "Test the input with an <code>if</code>. If it breaks the rule, show a message that says what to type.",
        "Put the check inside a loop, so the program keeps asking until the data is valid.",
        "In Python, use <code>while True:</code> and leave with <code>break</code> when the data passes.",
        "In pseudocode, use <code>REPEAT … UNTIL</code>. The UNTIL line is the rule for valid data.",
        "Remember: valid is not the same as correct. 7 hours passes the check even if you really slept 9.",
    ],
    "images": [
        img("validation-gate.svg", "A flowchart. The user types some data. A decision asks if the data is possible and sensible. If yes, the program uses the data. "
            "If no, a message is shown and the user is asked again, so bad data never reaches the program", "Bad data never gets past the check.", height=445),
        img("valid-not-correct.svg", "Two panels. The user meant 15 but typed 12. Validation asks if 12 is possible in the range 11 to 15, so the data is accepted even "
            "though it is wrong. Verification asks the user to type it again as 15, the two entries differ, and the mistake is caught",
            "Validation lets 12 through. Verification catches it.", height=420),
    ],
    "example": {
        "title": "hours of sleep",
        "intro": "<p>Click <strong>Try it</strong>. Type <code>30</code> first, then <code>8</code>.</p>",
        "code": ["while True:", '    hrs = int(input("Hours: "))', "    if 0 <= hrs <= 24:", "        break", '    print("0 to 24 only")',
                 'print("Saved:", hrs)'],
        "pseudo": ["REPEAT", "  INPUT Hrs", "  IF Hrs < 0 OR Hrs > 24", "    THEN", '      OUTPUT "0 to 24 only"', "  ENDIF",
                   "UNTIL Hrs >= 0 AND Hrs <= 24", 'OUTPUT "Saved: ", Hrs'],
        "explain": [
            "30 breaks the rule, so the message shows and the loop asks again.",
            "8 passes, so <code>break</code> leaves the loop and the value is saved.",
            "<code>0 &lt;= hrs &lt;= 24</code> is Python's short way of writing <code>Hrs &gt;= 0 AND Hrs &lt;= 24</code>.",
        ],
    },
    "mistakes": [
        {"wrong": "if hrs < 0 and hrs > 24:",
         "why": "No number is below 0 <strong>and</strong> above 24 at the same time, so this never finds bad data.",
         "right": "if hrs < 0 or hrs > 24:"},
        {"wrong": "while 0 <= hrs <= 24:",
         "why": "This keeps asking while the data is <strong>good</strong>. The loop is the wrong way round.",
         "right": "while hrs < 0 or hrs > 24:"},
    ],
    "practice": [
        task("Easy", "Day of the month",
             "<p>Turn this pseudocode into Python. Test it with 15, 0 and 32.</p>",
             [TURN, ""],
             ['day = int(input("Day: "))', "if day >= 1 and day <= 31:", '    print("Valid")', "else:", '    print("Invalid")'],
             pseudo=["INPUT Day", "IF Day >= 1 AND Day <= 31", "  THEN", '    OUTPUT "Valid"', "  ELSE", '    OUTPUT "Invalid"', "ENDIF"]),
        task("Medium", "Number of players",
             "<p>A game needs 2 to 6 players. Keep asking until a valid number is typed, then output it. Test it with 1, 7 and then 4.</p>",
             ["# Ask until it is valid", ""],
             ["while True:", '    n = int(input("Players: "))', "    if 2 <= n <= 6:", "        break", '    print("2 to 6 only")', 'print("Players:", n)'],
             solution_pseudo=["REPEAT", "  INPUT N", "  IF N < 2 OR N > 6", "    THEN", '      OUTPUT "2 to 6 only"', "  ENDIF",
                              "UNTIL N >= 2 AND N <= 6", 'OUTPUT "Players: ", N']),
        task("Challenge", "Count the tries",
             "<p>Keep asking for a score from 1 to 10. Count how many tries it takes, then output the score and the number of tries. "
             "Test it: 0, 11, then 7 gives <code>Score: 7</code> and <code>Tries: 3</code>.</p>",
             ["# Count every try", ""],
             ["tries = 0", "while True:", '    num = int(input("Score: "))', "    tries = tries + 1", "    if 1 <= num <= 10:", "        break",
              '    print("1 to 10 only")', 'print("Score:", num)', 'print("Tries:", tries)'],
             solution_pseudo=["Tries ← 0", "REPEAT", "  INPUT Num", "  Tries ← Tries + 1", "UNTIL Num >= 1 AND Num <= 10", 'OUTPUT "Score: ", Num',
                              'OUTPUT "Tries: ", Tries'],
             explain="<p>The counter goes up <strong>before</strong> the check, so the valid try is counted too.</p>"),
    ],
    "remember": [
        "<strong>Validation</strong> asks: is this possible and sensible? It does not prove the data is correct.",
        "<strong>Verification</strong> asks: is this what you meant to enter?",
    ],
})

# 2. Range, length and type checks ----------------------------------------------------------
concepts.append({
    "id": "range-length-type",
    "lesson": "range-length-and-type-checks",
    "title": "Range, length and type checks",
    "intro": "<p>Three checks come up again and again. A <strong>range check</strong> tests how big a number is. A <strong>length check</strong> counts characters. "
             "A <strong>type check</strong> tests that the data is the right kind, such as a whole number.</p>",
    "terms": [
        term("Range check", "Tests that a number is between the lowest and the highest value allowed.", eg="mark >= 0 and mark <= 100"),
        term("Limit", "The lowest or highest value a range check allows."),
        term("Length check", "Tests that data has the right number of characters.", eg="len(code) == 6", mark="len"),
        term("Type check", "Tests that data is the right type, such as a whole number and not text.", eg="text.isdigit()", mark="isdigit"),
        term("isdigit()", "<code>True</code> if every character is a digit from 0 to 9.", eg='"14".isdigit()', mark="isdigit()"),
    ],
    "steps": [
        "<strong>Range check:</strong> write the two limits. Use <code>&gt;=</code> and <code>&lt;=</code> if the limits themselves are allowed.",
        "<strong>Length check:</strong> <code>len()</code> counts the characters. Pseudocode uses <code>LENGTH()</code>.",
        "<strong>Type check:</strong> <code>text.isdigit()</code> is <code>True</code> only if every character is a digit.",
        "Do the type check <strong>before</strong> <code>int()</code>. <code>int(\"abc\")</code> would crash the program.",
        "<code>isdigit()</code> is False for <code>\"1.5\"</code>, <code>\"-3\"</code> and an empty string.",
        "Cambridge pseudocode has no <code>isdigit()</code>. It loops over the characters and checks each one is between \"0\" and \"9\".",
    ],
    "images": [
        img("range-check-line.svg", "A number line from 9 to 17. The ages 11 to 15 are shaded green as accepted. 10 is rejected as too low and 16 is rejected as too high. "
            "The Python test is 11 <= age <= 15", "The limits 11 and 15 are allowed.", height=440),
        img("length-check.svg", "The password robot has 5 characters so it is rejected when 8 are needed. The password rocket42 has 8 characters so it is accepted. "
            "The Python test is len(password) >= 8", "len() counts the characters.", height=420),
        img("type-check.svg", "Four typed values tested for being a whole number. 14 has digits only so it is accepted. fourteen has letters, 1.5 has a dot and -3 has "
            "a minus sign, so they are rejected. The rule is that every character must be between 0 and 9", "Every character must be a digit.", height=460),
    ],
    "example": {
        "title": "shoe size",
        "intro": "<p>Shoe sizes are whole numbers from 1 to 15. Click <strong>Try it</strong> and type <code>ten</code>, then try again with <code>20</code> and <code>9</code>.</p>",
        "code": ['text = input("Shoe size: ")', "if not text.isdigit():", '    print("Whole numbers only")', "else:", "    size = int(text)",
                 "    if size < 1 or size > 15:", '        print("1 to 15 only")', "    else:", '        print("Size", size)'],
        "pseudo": ["INPUT Size", "IF Size < 1 OR Size > 15", "  THEN", '    OUTPUT "1 to 15 only"', "  ELSE", '    OUTPUT "Size ", Size', "ENDIF"],
        "explain": [
            "The type check comes first, so <code>int()</code> only runs on digits.",
            "The range check then tests the limits 1 and 15.",
            "Exam pseudocode usually treats the input as a number already, so it shows only the range check.",
        ],
    },
    "mistakes": [
        {"wrong": "if len(pw) > 8:",
         "why": "A password with exactly 8 characters is rejected, but 8 should be allowed.",
         "right": "if len(pw) >= 8:"},
        {"wrong": "size = int(text)\nif text.isdigit():",
         "why": "<code>int()</code> runs before the type check, so typing <code>ten</code> crashes the program.",
         "right": "if text.isdigit():\n    size = int(text)"},
    ],
    "practice": [
        task("Easy", "Heating dial",
             "<p>A heating dial goes from 16 to 30. Turn this pseudocode into Python. Test it with 15, 16, 30 and 31.</p>",
             [TURN, ""],
             ['temp = int(input("Temp: "))', "if temp >= 16 and temp <= 30:", '    print("Valid")', "else:", '    print("Invalid")'],
             pseudo=["INPUT Temp", "IF Temp >= 16 AND Temp <= 30", "  THEN", '    OUTPUT "Valid"', "  ELSE", '    OUTPUT "Invalid"', "ENDIF"]),
        task("Medium", "PIN check",
             "<p>A PIN must be exactly 4 characters and all digits. Output <code>OK</code> or <code>Must be 4 digits</code>. "
             "Test it with <code>1234</code>, <code>123</code> and <code>12a4</code>.</p>",
             ["# Length check and type check", ""],
             ['pin = input("PIN: ")', "size = len(pin)", "if size == 4 and pin.isdigit():", '    print("OK")', "else:", '    print("Must be 4 digits")'],
             explain="<p><code>and</code> means both checks must pass. Pseudocode has no <code>isdigit()</code>, so this task has no pseudocode.</p>"),
        task("Challenge", "Team name",
             "<p>A team name must be 3 to 12 characters, and it can't be only digits. Output <code>3 to 12 characters</code>, <code>Use some letters</code> "
             "or <code>Saved</code>. Test it with <code>ab</code>, <code>12345</code> and <code>Rockets</code>.</p>",
             ["# Length check, then type check", ""],
             ['name = input("Team: ")', "size = len(name)", "if size < 3 or size > 12:", '    print("3 to 12 characters")', "elif name.isdigit():",
              '    print("Use some letters")', "else:", '    print("Saved")'],
             explain="<p>Storing <code>len(name)</code> in <code>size</code> keeps the <code>if</code> line short.</p>"),
    ],
    "remember": [
        "A <strong>range check</strong> tests the value is between a lowest and a highest value.",
        "A <strong>length check</strong> tests the number of characters. <code>len()</code> counts them.",
        "A <strong>type check</strong> tests the data is the right type. <code>isdigit()</code> checks for a whole number.",
    ],
})

# 3. Presence, format and check digits ------------------------------------------------------
concepts.append({
    "id": "presence-format-check-digit",
    "lesson": "presence-format-and-check-digits",
    "title": "Presence, format and check digits",
    "intro": "<p>A <strong>presence check</strong> makes sure a box was not left empty. A <strong>format check</strong> tests a pattern, such as a letter then two digits. "
             "A <strong>check digit</strong> is an extra digit that lets a program spot most typing mistakes in a long number.</p>",
    "terms": [
        term("Presence check", "Tests that something was entered and the field was not left empty.", eg='name != ""'),
        term("Format check", "Tests that data follows a set pattern, such as two letters, a dash, then three digits.", eg="AB-123"),
        term("isalpha()", "<code>True</code> if every character is a letter.", eg='"Zoe".isalpha()', mark="isalpha()"),
        term("Check digit", "An extra digit added to the end of a number. It is worked out from the other digits, so a program can spot most typing mistakes."),
        term("Weight", "The number each digit is multiplied by in a check digit sum, such as 1, 3, 1, 3."),
        term("Transposition error", "Two digits swapped while typing, such as 47 typed as 74."),
    ],
    "steps": [
        "<strong>Presence check:</strong> if the user just presses Enter, <code>input()</code> gives <code>\"\"</code>. Test <code>name != \"\"</code>. Pseudocode writes <code>&lt;&gt;</code>.",
        "<strong>Format check:</strong> test one part of the pattern at a time: the length first, then each group of characters with slices.",
        "Use <code>isalpha()</code> for letters and <code>isdigit()</code> for digits.",
        "<strong>Check digit:</strong> multiply each digit by its weight (1, 3, 1, 3 …) and add up the answers.",
        "Work out <code>(10 - total MOD 10) MOD 10</code>. That is the check digit.",
        "To check a typed code, work the check digit out again and compare it with the last digit that was typed.",
        "Because of the weights, a transposition error usually changes the check digit, so it is caught.",
    ],
    "images": [
        img("presence-check.svg", "Two Name fields. The empty field is rejected by the presence check. The field containing Zoe is accepted. The Python test is "
            "name != empty string, because an empty string has a length of 0", "An empty string has a length of 0.", height=410),
        img("format-check.svg", "The pattern is two letters, a dash, then three digits. The code RB-204 matches the pattern. The code R4-20B does not, because the second "
            "character is a digit and the last character is a letter", "Check each part of the pattern.", height=465),
        img("check-digit-calc.svg", "The digits 4 7 2 9 1 6 are multiplied by the weights 1 3 1 3 1 3, giving 4 21 2 27 1 and 18. They add up to 73. 73 MOD 10 is 3, and "
            "10 minus 3 is 7. The check digit is 7, so the full code is 4729167", "Working out a check digit.", height=495),
        img("check-digit-check.svg", "The user types 4729163. The program works out the check digit from the first six digits, which is 7. The typed last digit is 3. "
            "They are different, so the code is rejected", "The typed digit doesn't match, so the code is rejected.", height=460),
    ],
    "example": {
        "title": "a room code",
        "intro": "<p>Room codes are one letter then two digits, such as <code>B12</code>. Click <strong>Try it</strong> and press Enter with nothing typed. "
                 "Then try <code>12B</code> and <code>B12</code>.</p>",
        "code": ['room = input("Room: ")', "ok = len(room) == 3", "ok = ok and room[0].isalpha()", "ok = ok and room[1:].isdigit()", 'if room == "":',
                 '    print("Type a room")', "elif ok:", '    print("Booked:", room)', "else:", '    print("Wrong format")'],
        "pseudo": ["INPUT Room", "Ok ← LENGTH(Room) = 3", "// position 1: a letter", "// positions 2 and 3: digits", 'IF Room = ""', "  THEN",
                   '    OUTPUT "Type a room"', "  ELSE", "    IF Ok = TRUE", "      THEN", '        OUTPUT "Booked: ", Room', "      ELSE",
                   '        OUTPUT "Wrong format"', "    ENDIF", "ENDIF"],
        "explain": [
            "<code>ok</code> starts as the length check. Each <code>ok = ok and …</code> line adds one more part of the pattern.",
            "If the length is wrong, <code>and</code> stops early, so <code>room[0]</code> is never asked for in an empty string.",
            "The pseudocode comments stand for the letter and digit tests, as in the lesson.",
        ],
    },
    "mistakes": [
        {"wrong": 'if name == "":\n    print("Thanks")',
         "why": "The check is upside down. It thanks the user only when they typed nothing.",
         "right": 'if name != "":\n    print("Thanks")'},
        {"wrong": "check = 10 - total % 10",
         "why": "When the total ends in 0 this gives 10, which is two digits. The extra <code>% 10</code> turns 10 into 0.",
         "right": "check = (10 - total % 10) % 10"},
    ],
    "practice": [
        task("Easy", "Presence check",
             "<p>Turn this pseudocode into Python. Test it by pressing Enter with nothing typed, then with <code>Leeds</code>.</p>",
             [TURN, ""],
             ['town = input("Town: ")', 'if town == "":', '    print("Please type a town")', "else:", '    print("Thank you")'],
             pseudo=["INPUT Town", 'IF Town = ""', "  THEN", '    OUTPUT "Please type a town"', "  ELSE", '    OUTPUT "Thank you"', "ENDIF"]),
        task("Medium", "Class code",
             "<p>A class code is one digit then one letter, such as <code>7B</code>. Output <code>Valid</code> or <code>Invalid</code>. "
             "Test it with <code>7B</code>, <code>B7</code> and <code>7BB</code>.</p>",
             ["# A format check", ""],
             ['code = input("Class: ")', "ok = len(code) == 2", "ok = ok and code[0].isdigit()", "ok = ok and code[1].isalpha()", "if ok:",
              '    print("Valid")', "else:", '    print("Invalid")'],
             explain="<p>The length check comes first, so <code>code[1]</code> is only asked for when there are 2 characters.</p>"),
        task("Challenge", "Check digit maker",
             "<p>Input a 4-digit code. Work out its check digit with the weights 1, 3, 1, 3 and output the full 5-digit code. "
             "Test it: <code>1234</code> gives <code>12348</code>. Then try <code>2134</code>, with the first two digits swapped.</p>",
             ["# Weights 1, 3, 1, 3", ""],
             ['code = input("4 digits: ")', "total = 0", "for i in range(4):", "    d = int(code[i])", "    if i % 2 == 1:", "        d = d * 3",
              "    total = total + d", "check = (10 - total % 10) % 10", "print(code + str(check))"],
             solution_pseudo=["INPUT Code", "Total ← 0", "FOR I ← 1 TO 4", "  // D is the Ith digit", "  IF I MOD 2 = 0", "    THEN", "      D ← D * 3", "  ENDIF",
                              "  Total ← Total + D", "NEXT I", "Check ← 10 - Total MOD 10", "Check ← Check MOD 10", "OUTPUT Code, Check"],
             explain="<p><code>2134</code> gives <code>21340</code>. The check digit changed from 8 to 0, so the swap would be caught.</p>"),
    ],
    "remember": [
        "A <strong>presence check</strong> tests that something was typed.",
        "A <strong>format check</strong> tests that data follows a set pattern.",
        "A <strong>check digit</strong> is worked out from the other digits, so a program can spot most typing mistakes.",
    ],
})

# 4. Double entry and visual checks ---------------------------------------------------------
concepts.append({
    "id": "double-entry-and-visual",
    "lesson": "double-entry-and-visual-checks",
    "title": "Double entry and visual checks",
    "intro": "<p>Validation can't tell whether you meant to type 12 or 15. <strong>Verification</strong> can. There are two ways: type it twice "
             "(<strong>double entry</strong>), or read it back on the screen (<strong>visual check</strong>).</p>",
    "terms": [
        term("Double entry", "Typing the data twice and comparing the two entries. If they are different, the data is rejected."),
        term("Visual check", "The user reads the data on the screen and confirms it is what they meant to type."),
    ],
    "steps": [
        "<strong>Double entry:</strong> input the data, then input it again into a second variable.",
        "Compare the two with <code>==</code>. If they match, accept the data. If not, reject it.",
        "Put it in a loop so the user tries again until the two entries match.",
        "<strong>Visual check:</strong> show the data on the screen and ask the user if it is right.",
        "Use <code>lower()</code> on the answer, so <code>y</code> and <code>Y</code> both count.",
        "Both checks are verification. The person does the checking, because the program can't know what they meant.",
    ],
    "images": [
        img("double-entry.svg", "A flowchart. The user types the password, then types it again. A decision asks if the two are the same. If yes, accept. If no, reject "
            "and start again", "Two entries, one comparison.", height=420),
        img("visual-check.svg", "A screen shows what the user typed: Name Zoe and Age 12, and asks if this is right. If the user answers y the data is accepted. If they "
            "answer n they type it again. The person does the checking, because the program cannot know what they meant", "The user checks their own data.", height=430),
    ],
    "example": {
        "title": "a visual check",
        "intro": "<p>Click <strong>Try it</strong>, type a name and an age, then answer <code>Y</code>.</p>",
        "code": ['name = input("Name: ")', 'age = input("Age: ")', 'print("Name:", name)', 'print("Age:", age)', 'ok = input("Is this right? ")',
                 'if ok.lower() == "y":', '    print("Saved")', "else:", '    print("Type it again")'],
        "pseudo": ["INPUT Name", "INPUT Age", 'OUTPUT "Name: ", Name', 'OUTPUT "Age: ", Age', 'OUTPUT "Is this right?"', "INPUT Ok", 'IF LCASE(Ok) = "y"', "  THEN",
                   '    OUTPUT "Saved"', "  ELSE", '    OUTPUT "Type it again"', "ENDIF"],
        "explain": [
            "The program shows exactly what was typed, so the user can spot a mistake.",
            "<code>ok.lower()</code> makes <code>Y</code> and <code>y</code> both mean yes.",
            "The program can't check the age is right. Only the user knows that.",
        ],
    },
    "mistakes": [
        {"wrong": 'if pin1 != pin2:\n    print("Saved")',
         "why": "The test is the wrong way round. It saves the PIN only when the two entries are different.",
         "right": 'if pin1 == pin2:\n    print("Saved")'},
        {"wrong": "pin2 = pin1",
         "why": "This copies the first entry instead of asking again, so the two always match.",
         "right": 'pin2 = input("PIN again: ")'},
    ],
    "practice": [
        task("Easy", "Password twice",
             "<p>Turn this pseudocode into Python. Test it with <code>cat99</code> twice, then with <code>cat99</code> and <code>cat98</code>.</p>",
             [TURN, ""],
             ['pass1 = input("Password: ")', 'pass2 = input("Again: ")', "if pass1 == pass2:", '    print("Saved")', "else:", '    print("Do not match")'],
             pseudo=["INPUT Pass1", "INPUT Pass2", "IF Pass1 = Pass2", "  THEN", '    OUTPUT "Saved"', "  ELSE", '    OUTPUT "Do not match"', "ENDIF"]),
        task("Medium", "PIN loop",
             "<p>Keep asking for a new PIN twice until the two entries match. Then output <code>PIN saved</code>. Test it with 1234 and 1243, then 1234 twice.</p>",
             ["# Double entry in a loop", ""],
             ["while True:", '    pin1 = input("New PIN: ")', '    pin2 = input("PIN again: ")', "    if pin1 == pin2:", "        break",
              '    print("PINs differ")', 'print("PIN saved")'],
             solution_pseudo=["REPEAT", "  INPUT Pin1", "  INPUT Pin2", "  IF Pin1 <> Pin2", "    THEN", '      OUTPUT "PINs differ"', "  ENDIF",
                              "UNTIL Pin1 = Pin2", 'OUTPUT "PIN saved"']),
        task("Challenge", "Check, then confirm",
             "<p>Use double entry for a phone number. When the two match, show the number and ask <code>Is that right?</code>. "
             "Output <code>Saved</code> for y or Y, otherwise <code>Start again</code>.</p>",
             ["# Double entry + visual check", ""],
             ["while True:", '    p1 = input("Phone: ")', '    p2 = input("Again: ")', "    if p1 == p2:", "        break", '    print("Try again")',
              'print("You typed", p1)', 'ans = input("Is that right? ")', 'if ans.lower() == "y":', '    print("Saved")', "else:", '    print("Start again")'],
             solution_pseudo=["REPEAT", "  INPUT P1", "  INPUT P2", "UNTIL P1 = P2", 'OUTPUT "You typed ", P1', "INPUT Ans", 'IF LCASE(Ans) = "y"', "  THEN",
                              '    OUTPUT "Saved"', "  ELSE", '    OUTPUT "Start again"', "ENDIF"],
             explain="<p>Double entry catches a typing slip. The visual check catches a number that was typed the same wrong way twice.</p>"),
    ],
    "remember": [
        "<strong>Double entry</strong>: type the data twice. If the two entries are different, reject them.",
        "A <strong>visual check</strong>: the user reads the data on the screen and confirms it.",
        "Both are <strong>verification</strong>. They check what the user meant, not whether the data is possible.",
    ],
})

# 5. Test data ------------------------------------------------------------------------------
MARK_TABLE = ('<div class="pc-trace-wrap"><table class="pc-trace"><caption>Test plan</caption><thead><tr><th>Test data</th><th>Type</th><th>Expected</th></tr></thead>'
              '<tbody><tr><td>72</td><td>Normal</td><td>Pass</td></tr><tr><td>0</td><td>Extreme</td><td>Fail</td></tr>'
              '<tr><td>100</td><td>Extreme</td><td>Pass</td></tr><tr><td>101</td><td>Boundary</td><td>Rejected</td></tr>'
              '<tr><td>49</td><td>Boundary</td><td>Fail</td></tr><tr><td>50</td><td>Boundary</td><td>Pass</td></tr>'
              '<tr><td>abc</td><td>Abnormal</td><td>Rejected</td></tr></tbody></table></div>')
concepts.append({
    "id": "test-data",
    "lesson": "test-data",
    "title": "Test data",
    "intro": "<p>A program is only finished when it has been tested. Good testers choose their data carefully: some values that should work, some that shouldn't, "
             "and the values right on the edge, where most mistakes hide.</p>",
    "terms": [
        term("Test data", "The set of values chosen to try a program, with the result each one should give."),
        term("Normal data", "Valid data that the program should accept."),
        term("Abnormal data", "Data that the program should reject, such as the wrong data type or a value far outside the range."),
        term("Extreme data", "The largest and the smallest value that the program should accept."),
        term("Boundary data", "A value on the edge between accepted and rejected data: the largest and smallest accepted values, and the values just outside them."),
        term("Expected result", "What the program should do with a test value, worked out before you run it."),
        term("Actual result", "What the program really did. It must match the expected result."),
    ],
    "steps": [
        "Find the rule. For a test mark, 0 to 100 is accepted.",
        "Pick <strong>normal</strong> data from the middle, such as 72.",
        "Pick <strong>extreme</strong> data: the smallest and largest accepted values, 0 and 100.",
        "Pick <strong>boundary</strong> data: the extreme values and the ones just outside, -1 and 101.",
        "Pick <strong>abnormal</strong> data: the wrong type, such as <code>abc</code>, or a silly value, such as 500.",
        "Write the <strong>expected result</strong> for each value in a test plan, <strong>before</strong> you run the program.",
        "Run each test and write the <strong>actual result</strong>. If they differ, there is a bug to fix.",
    ],
    "images": [
        img("test-plan-table.svg", "A test plan table with four rows. Normal 13 should be accepted. Extreme 15 should be accepted. Boundary 16 should be rejected. Abnormal abc "
            "should be rejected. The Actual column is left empty until the program is run. The expected result is written before running",
            "Write the expected result before you run the program.", height=440),
        img("test-data-kinds.svg", "A number line from 9 to 17 with 11 to 15 shaded green as accepted and the rest red as rejected. Normal data is 13, inside the range. "
            "Extreme data is 11 and 15. Boundary data is 10, 11, 15 and 16, the values on the edges. Abnormal data is 3, 40 or abc, which should be rejected",
            "The four kinds of test data on one number line.", height=490),
    ],
    "example": {
        "title": "a pass mark checker",
        "intro": "<p>Marks are 0 to 100, and 50 or more is a pass. Fill in what you expect first, then click <strong>Try it</strong> once for each row.</p>" + MARK_TABLE,
        "code": ['text = input("Mark: ")', "if not text.isdigit():", '    print("Numbers only")', "else:", "    mark = int(text)", "    if mark > 100:",
                 '        print("0 to 100 only")', "    elif mark >= 50:", '        print("Pass")', "    else:", '        print("Fail")'],
        "pseudo": ["INPUT Mark", "IF Mark < 0 OR Mark > 100", "  THEN", '    OUTPUT "0 to 100 only"', "  ELSE", "    IF Mark >= 50", "      THEN",
                   '        OUTPUT "Pass"', "      ELSE", '        OUTPUT "Fail"', "    ENDIF", "ENDIF"],
        "explain": [
            "There are two edges here: 0 to 100 for a valid mark, and 49/50 for a pass. Test both.",
            "<code>isdigit()</code> rejects <code>-1</code> because of the minus sign, so Python doesn't need a low limit test.",
            "Exam pseudocode treats Mark as a number, so it tests <code>Mark &lt; 0</code> instead.",
        ],
    },
    "mistakes": [
        {"wrong": "elif mark > 50:",
         "why": "A mark of exactly 50 fails. Only boundary data (49 and 50) would find this bug.",
         "right": "elif mark >= 50:"},
        {"wrong": "if mark >= 0 or mark <= 100:",
         "why": "Every number is either at least 0 or at most 100, so this is always True and lets 500 through.",
         "right": "if mark >= 0 and mark <= 100:"},
    ],
    "practice": [
        task("Easy", "Youth club",
             "<p>Turn this pseudocode into Python. Test it with boundary data: 10, 11, 16 and 17.</p>",
             [TURN, ""],
             ['age = int(input("Age: "))', "if age >= 11 and age <= 16:", '    print("Welcome")', "else:", '    print("Sorry")'],
             pseudo=["INPUT Age", "IF Age >= 11 AND Age <= 16", "  THEN", '    OUTPUT "Welcome"', "  ELSE", '    OUTPUT "Sorry"', "ENDIF"],
             explain="<p>10 and 17 should give Sorry. 11 and 16 should give Welcome.</p>"),
        task("Medium", "Test plan first",
             "<p>A shop sells 1 to 20 tickets at a time. Write your test data as comments first, then the program. "
             "It outputs <code>OK</code> or <code>1 to 20 only</code>, and <code>Numbers only</code> for text.</p>",
             ["# Normal:", "# Extreme:", "# Boundary:", "# Abnormal:", ""],
             ["# Normal: 8", "# Extreme: 1 and 20", "# Boundary: 0, 1, 20, 21", "# Abnormal: two, 3.5", 'text = input("Tickets: ")', "if not text.isdigit():",
              '    print("Numbers only")', "elif 1 <= int(text) <= 20:", '    print("OK")', "else:", '    print("1 to 20 only")'],
             explain="<p>Run every value in your comments and check each one gives what you expected.</p>"),
        task("Challenge", "Bus fare bugs",
             "<p>The rule: under 5 travel free, 5 to 15 pay $2, and 16 or over pay $4. The starter code has 2 bugs. "
             "Test it with the boundary data 4, 5, 15 and 16, then fix both bugs.</p>",
             ['age = int(input("Age: "))', "if age <= 5:", '    print("Free")', "elif age < 15:", '    print("$2")', "else:", '    print("$4")'],
             ['age = int(input("Age: "))', "if age < 5:", '    print("Free")', "elif age <= 15:", '    print("$2")', "else:", '    print("$4")'],
             solution_pseudo=["INPUT Age", "IF Age < 5", "  THEN", '    OUTPUT "Free"', "  ELSE", "    IF Age <= 15", "      THEN", '        OUTPUT "$2"', "      ELSE",
                              '        OUTPUT "$4"', "    ENDIF", "ENDIF"],
             explain="<p>Age 5 was free and age 15 paid $4. Normal data such as 10 would never have shown either bug.</p>"),
    ],
    "remember": [
        "<strong>Normal</strong> data is accepted. <strong>Abnormal</strong> data is rejected.",
        "<strong>Extreme</strong> data is the largest and smallest accepted values.",
        "<strong>Boundary</strong> data is on the edge: the extreme values and the values just outside them.",
    ],
})

# 6. try and except -------------------------------------------------------------------------
concepts.append({
    "id": "try-and-except",
    "lesson": "stopping-crashes-with-try-and-except",
    "title": "Stopping crashes with try and except",
    "intro": "<p>If a user types <code>abc</code> when <code>int()</code> wants a number, the program crashes. <code>try</code> and <code>except</code> catch the error, "
             "show a friendly message and keep the program running.</p>",
    "terms": [
        term("Exception", "An error that happens while a program is running."),
        term("ValueError", "The error when <code>int()</code> gets text that is not a whole number."),
        term("try ... except", "Catches an exception, so the program carries on instead of crashing.", eg="except ValueError:", mark="except"),
        term("break", "Leaves a loop straight away."),
    ],
    "steps": [
        "Put the risky line, such as <code>int(text)</code>, inside <code>try:</code>.",
        "Under <code>except ValueError:</code>, write what to do if it fails, such as a message.",
        "If the <code>try</code> part works, the <code>except</code> part is skipped.",
        "To keep asking, put the <code>try</code> inside <code>while True:</code>.",
        "Use <code>break</code> after the input works, to leave the loop.",
        "You can add a range check inside the <code>try</code>, after <code>int()</code>.",
        "Cambridge pseudocode has no <code>try</code>. Exam questions treat the input as the right type already.",
    ],
    "images": [
        img("try-except.svg", "Two panels. Without try, int of abc raises a ValueError and the program stops. With try, the error is caught, the except part runs and "
            "shows a message, and the program carries on", "try catches the error, so the program carries on.", height=420),
        img("retry-loop.svg", "A flowchart. A while True loop tries to turn the typed text into a whole number. If it works, break leaves the loop and the program carries on. "
            "If a ValueError happens, the except part shows a message and the loop goes round again", "Keep asking until the input works.", height=420),
    ],
    "example": {
        "title": "booking tickets",
        "intro": "<p>You can book 1 to 10 tickets. Click <strong>Try it</strong> and type <code>abc</code>, then <code>12</code>, then <code>3</code>.</p>",
        "code": ["while True:", '    text = input("Tickets: ")', "    try:", "        n = int(text)", "        if 1 <= n <= 10:", "            break",
                 '        print("1 to 10 only")', "    except ValueError:", '        print("Numbers only")', 'print("Booked:", n)'],
        "pseudo": ["REPEAT", "  INPUT N", "  IF N < 1 OR N > 10", "    THEN", '      OUTPUT "1 to 10 only"', "  ENDIF", "UNTIL N >= 1 AND N <= 10",
                   'OUTPUT "Booked: ", N'],
        "explain": [
            "<code>abc</code> makes <code>int()</code> fail, so the <code>except</code> part shows <code>Numbers only</code>.",
            "<code>12</code> is a number but fails the range check, so the loop goes round again.",
            "<code>3</code> passes both, so <code>break</code> leaves the loop.",
            "The pseudocode has no <code>try</code>, so it only shows the range check.",
        ],
    },
    "mistakes": [
        {"wrong": "    except ValueError:\n        break",
         "why": "This leaves the loop when the input is <strong>bad</strong>, so the program goes on without a number.",
         "right": '    except ValueError:\n        print("Numbers only")'},
        {"wrong": "except ValueError",
         "why": "The colon is missing, so Python gives a SyntaxError.",
         "right": "except ValueError:"},
    ],
    "practice": [
        task("Easy", "Count the pets",
             "<p>Input the number of pets. Use <code>try</code> and <code>except</code> so that typing <code>two</code> shows <code>Numbers only</code> "
             "instead of crashing. Test it with <code>two</code> and <code>3</code>.</p>",
             ['text = input("Pets: ")', TURN, ""],
             ['text = input("Pets: ")', "try:", "    pets = int(text)", '    print("Pets:", pets)', "except ValueError:", '    print("Numbers only")']),
        task("Medium", "Keep asking",
             "<p>Keep asking for a height in cm until a whole number is typed. Then output it, such as <code>Height: 150 cm</code>. Test it with <code>tall</code> then 150.</p>",
             ["# try inside while True", ""],
             ["while True:", '    text = input("Height: ")', "    try:", "        cm = int(text)", "        break", "    except ValueError:",
              '        print("Numbers only")', 'print("Height:", cm, "cm")']),
        task("Challenge", "Price check",
             "<p><code>float()</code> gives a ValueError too. Keep asking for a price until a number above 0 is typed, then show it to 2 decimal places. "
             "Test it with <code>abc</code>, <code>-2</code> and <code>3.5</code>, which gives <code>Price: $3.50</code>.</p>",
             ["# float(), try and a range check", ""],
             ["while True:", '    text = input("Price: ")', "    try:", "        price = float(text)", "        if price > 0:", "            break",
              '        print("Above 0 only")', "    except ValueError:", '        print("Numbers only")', 'print(f"Price: ${price:.2f}")'],
             explain="<p><code>-2</code> is a number, so <code>try</code> works, but the range check sends the loop round again.</p>"),
    ],
    "remember": [
        "An <strong>exception</strong> is an error that happens while the program runs.",
        "<code>try</code> runs risky code. If it fails, <code>except</code> runs plan B and the program does not crash.",
        "Put <code>try</code> inside <code>while True</code> and use <code>break</code> to keep asking until the input works.",
    ],
})

# 7. Putting it together --------------------------------------------------------------------
concepts.append({
    "id": "checked-form",
    "lesson": "validation-quiz-and-project",
    "title": "Putting it together: a checked form",
    "intro": "<p>Real forms use several checks, one after another. Each box gets the checks it needs, and each check has its own loop and message. "
             "The <strong>Robo Club sign-up project</strong> at the end of Section 3 is built this way. Here is a smaller one: booking a school locker.</p>",
    "steps": [
        "List the boxes on the form, and the checks each one needs.",
        "Write one loop per box. Leave it with <code>break</code> only when every check for that box passes.",
        "Give every failed check its own message that says what to type.",
        "Use <code>try</code> for any box that needs a number.",
        "At the end, show everything and ask the user to confirm (a visual check).",
        "Test each box with normal, boundary and abnormal data.",
    ],
    "images": [
        img("signup-plan.svg", "A plan for the sign-up form with five steps, each with its check. Step 1 username has a presence check and a length check. Step 2 age has a "
            "type check and a range check. Step 3 password has a length check. Step 4 password again has double entry. Step 5 show the details has a visual check. "
            "A wrong answer repeats the step", "One step per box, each with its own checks.", height=500),
    ],
    "example": {
        "title": "a locker booking",
        "intro": "<p>Lockers are numbered 1 to 50. Click <strong>Try it</strong>. Try an empty name, a locker of <code>x</code> and then <code>60</code>, before you give good answers.</p>",
        "code": ["while True:", '    name = input("Name: ")', '    if name != "":', "        break", '    print("Please type a name")', "while True:",
                 '    text = input("Locker: ")', "    try:", "        num = int(text)", "        if 1 <= num <= 50:", "            break",
                 '        print("1 to 50 only")', "    except ValueError:", '        print("Numbers only")', 'print(f"{name}: locker {num}")',
                 'ok = input("Right? ")', 'if ok.lower() == "y":', '    print("Booked")', "else:", '    print("Not booked")'],
        "pseudo": ["REPEAT", "  INPUT Name", 'UNTIL Name <> ""', "REPEAT", "  INPUT Num", "UNTIL Num >= 1 AND Num <= 50", 'OUTPUT Name, ": locker ", Num',
                   "INPUT Ok", 'IF LCASE(Ok) = "y"', "  THEN", '    OUTPUT "Booked"', "  ELSE", '    OUTPUT "Not booked"', "ENDIF"],
        "explain": [
            "The name has a presence check. The locker has a type check (<code>try</code>) and a range check.",
            "The last part is a visual check: the user confirms the details.",
            "The f-string joins the name and the number without needing <code>str()</code>.",
        ],
    },
    "mistakes": [
        {"wrong": 'if name == "":\n    print("Please type a name")',
         "why": "This tells the user once, then carries on with an empty name. A check needs a loop.",
         "right": 'while name == "":\n    name = input("Name: ")'},
        {"wrong": 'print(name + ": locker " + num)',
         "why": "<code>num</code> is a number, so <code>+</code> gives a TypeError.",
         "right": 'print(f"{name}: locker {num}")'},
    ],
    "practice": [
        task("Easy", "Town again",
             "<p>Turn this pseudocode into Python with <code>while True</code> and <code>break</code>. Test it by pressing Enter, then typing a town.</p>",
             [TURN, ""],
             ["while True:", '    town = input("Town: ")', '    if town != "":', "        break", 'print("Town:", town)'],
             pseudo=["REPEAT", "  INPUT Town", 'UNTIL Town <> ""', 'OUTPUT "Town: ", Town']),
        task("Medium", "Username",
             "<p>A username must be 4 to 10 characters. Keep asking until it is, then output <code>Welcome, </code> and the name. "
             "Test it with <code>Al</code>, <code>Alexander123</code> and <code>Alex</code>.</p>",
             ["# A length check in a loop", ""],
             ["while True:", '    user = input("Username: ")', "    if 4 <= len(user) <= 10:", "        break", '    print("4 to 10 characters")',
              'print("Welcome,", user)'],
             solution_pseudo=["REPEAT", "  INPUT User", "  Size ← LENGTH(User)", "UNTIL Size >= 4 AND Size <= 10", 'OUTPUT "Welcome, ", User']),
        task("Challenge", "Order form",
             "<p>An item code is 3 letters, such as <code>PEN</code>. The quantity is 1 to 9. Check both in loops (use <code>try</code> for the quantity), "
             "then show <code>3 x PEN</code> and ask <code>Right? </code>. Output <code>Ordered</code> for y or Y, otherwise <code>Cancelled</code>.</p>",
             ["# Code: 3 letters", "# Quantity: 1 to 9", ""],
             ["while True:", '    item = input("Item: ")', "    ok = len(item) == 3", "    if ok and item.isalpha():", "        break", '    print("3 letters only")',
              "while True:", '    text = input("How many: ")', "    try:", "        qty = int(text)", "        if 1 <= qty <= 9:", "            break",
              '        print("1 to 9 only")', "    except ValueError:", '        print("Numbers only")', 'print(f"{qty} x {item}")', 'ok = input("Right? ")',
              'if ok.lower() == "y":', '    print("Ordered")', "else:", '    print("Cancelled")'],
             explain="<p>Each box has its own loop, so a mistake in the quantity doesn't make the user type the item again.</p>"),
    ],
    "remember": [
        "Check the data first, then use it.",
        "Every check needs an error message that tells the user what to type.",
    ],
})

notes = {
    "title": "Section 3 Notes: Validation, Verification and Test Data",
    "summary": "Detailed notes for Section 3 of Python for Real Projects: validation and verification, range, length, type, presence and format checks, check digits, "
               "double entry and visual checks, test data and try and except, with Python beside Cambridge pseudocode and practice tasks.",
    "concepts": concepts,
}


# Line length check: every code and pseudocode line fits a 390px phone (32 characters in a practice box)
def lines_of(c):
    ex = c.get("example", {})
    yield from ex.get("code", []) + ex.get("pseudo", [])
    for t in c.get("practice", []):
        yield from t["starter"] + t["solution"] + t.get("pseudo", []) + t.get("solution_pseudo", [])
    for m in c.get("mistakes", []):
        yield from m["wrong"].split("\n") + m["right"].split("\n")


long = [(c["id"], l) for c in concepts for l in lines_of(c) if len(l) > 32]
for cid, l in long:
    print(f"Too long ({len(l)}) in {cid}: {l}")

OUT.write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(concepts)} concepts)")
