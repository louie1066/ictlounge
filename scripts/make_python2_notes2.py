"""Writes content/python-course-2/notes-2.json: the Section 2 notes page of Python Course 2 (Working with Strings).
Edit this script and run it again (python3 scripts/make_python2_notes2.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 32 characters or fewer (practice boxes are narrower than lesson boxes), so they fit a 390px phone screen.
Cambridge pseudocode only has LENGTH, SUBSTRING, UCASE and LCASE for strings, so in, find, count and split are shown as loops."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "notes-2.json"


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

# 1. Strings, length and indexes ------------------------------------------------------------
concepts.append({
    "id": "strings-length-index",
    "lesson": "strings-and-length",
    "title": "Strings, length and indexes",
    "intro": "<p>Most programs work with text: names, passwords, codes and messages. Text in a program is called a <strong>string</strong>. "
             "Python can count the characters in a string and pick out any one of them by its number.</p>",
    "terms": [
        term("String", "A series of characters inside quote marks."),
        term("Character", "One letter, digit, space or symbol in a string."),
        term("Length", "The number of characters in a string, including spaces and symbols."),
        term("LENGTH", "Pseudocode function: <code>LENGTH(Word)</code> gives the number of characters."),
        term("Index", "The position number of a character in a string. In Python the first character has index 0."),
        term("Position", "Where a character is in pseudocode. The first character is position 1."),
        term("Negative index", "Counts from the end of a string. <code>word[-1]</code> is the last character."),
        term("IndexError", "The error you get when you ask for an index past the end of a string."),
    ],
    "steps": [
        "Put text inside quote marks to make a string. Every letter, digit, space and symbol is one character.",
        "<code>len(word)</code> counts the characters. In pseudocode this is <code>LENGTH(Word)</code>.",
        "To pick out one character, put its index in square brackets. <code>word[0]</code> is the first character.",
        "Python counts from <strong>0</strong>, but pseudocode counts from <strong>1</strong>. So the index is always the position minus 1.",
        "A negative index counts from the end. <code>word[-1]</code> is the last character and <code>word[-2]</code> is the one before it.",
        "The biggest index is <code>len(word) - 1</code>. A bigger index gives an <strong>IndexError</strong>.",
    ],
    "images": [
        img("string-letters.svg", "The string ROBO-7 drawn as a row of six boxes inside quote marks: four letters, one dash symbol and one digit. "
            "The brace below says 6 characters. Spaces count as characters too.", "Every character takes one box, even symbols and digits.", height=450),
        img("string-length.svg", "The string \"Hi Zoe!\" drawn as seven boxes numbered 1 to 7. The space in the middle and the exclamation mark at the end "
            "both count as characters, so len(\"Hi Zoe!\") is 7.", "Spaces and symbols count towards the length.", height=455),
        img("index-positions.svg", "The word PLANET with two rows of numbers. Pseudocode positions 1 to 6 are above the letters. Python indexes 0 to 5 are below them. "
            "The letter A is position 3 and index 2. The rule is index equals position minus 1.", "Index = position - 1.", height=490),
        img("negative-index.svg", "The word PLANET with Python indexes 0 to 5 counted from the start above the letters, and indexes minus 6 to minus 1 counted from "
            "the end below them. The last letter T is index 5 and also index minus 1.", "Every character has two Python indexes.", height=450),
        img("index-error.svg", "The word PLANET with indexes 0 to 5. Index 6 is drawn as a dashed red box with a question mark, because there is no letter there. "
            "Asking for word[6] gives an IndexError. The last index is the length minus 1, which is 5.", "There is no character at index 6.", height=480),
    ],
    "example": {
        "title": "first and last letter",
        "intro": "<p>Click <strong>Try it</strong> and type <code>PLANET</code>. The program should show 6, P and T.</p>",
        "code": ['word = input("Word: ")', "size = len(word)", 'print("Letters:", size)', "first = word[0]", "last = word[size - 1]",
                 'print("First:", first)', 'print("Last:", last)'],
        "pseudo": ["INPUT Word", "Size ← LENGTH(Word)", 'OUTPUT "Letters: ", Size', "First ← SUBSTRING(Word, 1, 1)", "Last ← SUBSTRING(Word, Size, 1)",
                   'OUTPUT "First: ", First', 'OUTPUT "Last: ", Last'],
        "explain": [
            "In Python the last character is at index <code>size - 1</code>. In pseudocode it is at position <code>Size</code>.",
            "<code>word[size - 1]</code> and <code>word[-1]</code> give the same character.",
            "Pseudocode has no square brackets. <code>SUBSTRING(Word, 1, 1)</code> takes 1 character from position 1.",
        ],
    },
    "mistakes": [
        {"wrong": "last = word[size]",
         "why": "Indexes stop at <code>size - 1</code>, so this gives an IndexError.",
         "right": "last = word[size - 1]"},
        {"wrong": "first = word[1]",
         "why": "Python counts from 0, so index 1 is the <strong>second</strong> character.",
         "right": "first = word[0]"},
    ],
    "practice": [
        task("Easy", "Second letter",
             "<p>Turn this pseudocode into Python. Test it: <code>PLANET</code> should give <code>L</code>.</p>",
             [TURN, ""],
             ['word = input("Word: ")', "second = word[1]", "print(second)"],
             pseudo=["INPUT Word", "Second ← SUBSTRING(Word, 2, 1)", "OUTPUT Second"]),
        task("Medium", "Long enough?",
             "<p>A password must have at least 8 characters. Input a password. Output <code>Too short</code> if it has fewer than 8, "
             "otherwise output <code>OK</code>. Test it with <code>abc</code> and <code>sunflower99</code>.</p>",
             ["# Password length check", ""],
             ['pw = input("Password: ")', "if len(pw) < 8:", '    print("Too short")', "else:", '    print("OK")'],
             solution_pseudo=["INPUT Pw", "IF LENGTH(Pw) < 8", "  THEN", '    OUTPUT "Too short"', "  ELSE", '    OUTPUT "OK"', "ENDIF"]),
        task("Challenge", "Same start and end",
             "<p>Input a word. Output <code>Match</code> if its first and last letters are the same, otherwise output <code>No match</code>. "
             "Test it with <code>level</code>, <code>noon</code> and <code>robot</code>.</p>",
             ["# First and last letter", ""],
             ['word = input("Word: ")', "if word[0] == word[-1]:", '    print("Match")', "else:", '    print("No match")'],
             solution_pseudo=["INPUT Word", "Size ← LENGTH(Word)", "First ← SUBSTRING(Word, 1, 1)", "Last ← SUBSTRING(Word, Size, 1)",
                              "IF First = Last", "  THEN", '    OUTPUT "Match"', "  ELSE", '    OUTPUT "No match"', "ENDIF"],
             explain="<p><code>word[-1]</code> is the quickest way to get the last letter in Python. Pseudocode needs the length first.</p>"),
    ],
    "remember": [
        "The first character is at index <strong>0</strong> in Python and at position <strong>1</strong> in pseudocode.",
        "<code>len(word)</code> and <code>LENGTH(Word)</code> count every character, spaces included.",
        "The last index is <code>len(word) - 1</code>.",
    ],
})

# 2. Slices and SUBSTRING -------------------------------------------------------------------
concepts.append({
    "id": "slices-and-substring",
    "lesson": "slices-and-substring",
    "title": "Slices and SUBSTRING",
    "intro": "<p>Often you need a piece of a string, not one letter: the first 3 letters of a name, or the year in a date. "
             "Python cuts out a piece with a <strong>slice</strong>. Exam pseudocode uses <strong>SUBSTRING</strong>.</p>",
    "terms": [
        term("Slice", "A part of a string. <code>word[start:stop]</code> takes the characters from <code>start</code> up to, but not including, <code>stop</code>."),
        term("SUBSTRING", "<code>SUBSTRING(Text, Start, Length)</code> takes <code>Length</code> characters from <code>Text</code>, beginning at position "
             "<code>Start</code>. The first character is at position 1."),
    ],
    "steps": [
        "<code>word[2:5]</code> starts at index 2 and stops <strong>before</strong> index 5, so it gives 3 characters.",
        "The number of characters in a slice is <code>stop - start</code>.",
        "Leave out the start to begin at the first character: <code>word[:4]</code>. Leave out the stop to go to the end: <code>word[4:]</code>.",
        "<code>word[-3:]</code> gives the last 3 characters, however long the word is.",
        "<code>SUBSTRING(Text, Start, Length)</code> counts from position 1 and takes <code>Length</code> characters.",
        "To turn SUBSTRING into a slice: the start index is <code>Start - 1</code>, and the stop is the start index plus <code>Length</code>.",
    ],
    "images": [
        img("slice-window.svg", "The word pineapple with indexes 0 to 8. The slice word[2:5] picks out the letters n, e and a. The start index 2 is included. "
            "The stop index 5 is left out. The piece has 3 characters, which is stop minus start.", "The stop index is left out.", height=490),
        img("slice-shortcuts.svg", "Three slices of the word pineapple. word[:4] gives pine, the first four letters. word[4:] gives apple, everything from index 4 "
            "to the end. word[-3:] gives ple, the last three letters.", "Leave a number out to go to the start or the end.", height=480),
        img("substring-to-slice.svg", "The word pineapple with pseudocode positions 1 to 9 above and Python indexes 0 to 8 below. SUBSTRING(Word, 3, 4) takes positions "
            "3 to 6, which are the letters n, e, a and p. In Python this is the slice word[2:6]. Start index equals Start minus 1. Stop equals the start index plus the length.",
            "SUBSTRING(Word, 3, 4) is word[2:6].", height=500),
        img("last-letters.svg", "The word pineapple with the last three letters ple highlighted and negative indexes minus 9 to minus 1 below. In Python the slice word[-3:] "
            "gives them. In pseudocode the start position is the length minus 3 plus 1, which is 7, then SUBSTRING takes 3 characters.",
            "Python can count from the end. Pseudocode works out the start position.", height=516),
    ],
    "example": {
        "title": "a library book code",
        "intro": "<p>Every book has a code such as <code>SCI0452K</code>: 3 letters for the subject, 4 digits for the book number and 1 letter for the shelf. "
                 "Click <strong>Try it</strong> to split it up.</p>",
        "code": ['code = "SCI0452K"', "subject = code[:3]", "number = code[3:7]", "shelf = code[-1]", 'print("Subject:", subject)',
                 'print("Number:", number)', 'print("Shelf:", shelf)'],
        "pseudo": ['Code ← "SCI0452K"', "Subject ← SUBSTRING(Code, 1, 3)", "Number ← SUBSTRING(Code, 4, 4)", "Shelf ← SUBSTRING(Code, 8, 1)",
                   'OUTPUT "Subject: ", Subject', 'OUTPUT "Number: ", Number', 'OUTPUT "Shelf: ", Shelf'],
        "explain": [
            "<code>code[3:7]</code> starts at index 3 and stops before index 7, so it takes 4 characters: <code>0452</code>.",
            "<code>SUBSTRING(Code, 4, 4)</code> starts at position 4, which is index 3, and takes 4 characters. Same piece.",
            "The digits stay a string. Use <code>int()</code> if you need to do maths with them.",
        ],
    },
    "mistakes": [
        {"wrong": "number = code[3:6]",
         "why": "The stop index is left out, so this gives only 3 digits: <code>045</code>.",
         "right": "number = code[3:7]"},
        {"wrong": "subject = code[1:3]",
         "why": "Python counts from 0, so this starts at the second letter and gives <code>CI</code>.",
         "right": "subject = code[0:3]"},
    ],
    "practice": [
        task("Easy", "Short name",
             "<p>Turn this pseudocode into Python. Test it: <code>Samantha</code> should give <code>Sam</code>.</p>",
             [TURN, ""],
             ['name = input("Name: ")', "short = name[:3]", "print(short)"],
             pseudo=["INPUT Name", "Short ← SUBSTRING(Name, 1, 3)", "OUTPUT Short"]),
        task("Medium", "Month and year",
             "<p>A date is typed as DD/MM/YYYY, such as <code>25/12/2026</code>. Output the month and the year on separate lines. "
             "Test it: <code>25/12/2026</code> should give <code>12</code> and <code>2026</code>.</p>",
             ["# Cut the date into pieces", ""],
             ['date = input("Date: ")', "month = date[3:5]", "year = date[6:]", "print(month)", "print(year)"],
             solution_pseudo=["INPUT Date", "Month ← SUBSTRING(Date, 4, 2)", "Year ← SUBSTRING(Date, 7, 4)", "OUTPUT Month", "OUTPUT Year"],
             explain="<p>The slashes are at indexes 2 and 5, so the month is indexes 3 and 4, and the year starts at index 6.</p>"),
        task("Challenge", "Middle letter",
             "<p>Input a word with an odd number of letters. Output the middle letter. Test it: <code>robot</code> gives <code>b</code> and "
             "<code>apple</code> gives <code>p</code>. Hint: use <code>//</code> from Section 1.</p>",
             ["# Find the middle letter", ""],
             ['word = input("Word: ")', "mid = len(word) // 2", "print(word[mid])"],
             solution_pseudo=["INPUT Word", "Mid ← LENGTH(Word) DIV 2 + 1", "OUTPUT SUBSTRING(Word, Mid, 1)"],
             explain="<p>5 // 2 is 2, and index 2 is the middle of 5 letters. Pseudocode adds 1, because positions start at 1.</p>"),
    ],
    "remember": [
        "<code>word[start:stop]</code> stops <strong>before</strong> <code>stop</code>.",
        "<code>SUBSTRING(Word, Start, Len)</code> is <code>word[Start-1 : Start-1+Len]</code>.",
        "<code>word[-3:]</code> gives the last 3 characters.",
    ],
})

# 3. Joining text -------------------------------------------------------------------------
concepts.append({
    "id": "joining-text",
    "lesson": "joining-and-changing-text",
    "title": "Joining text: +, & and str()",
    "intro": "<p>Programs often build new text out of pieces: a full name from a first name and a surname, or a message with a score in it. "
             "Joining strings is called <strong>concatenation</strong>.</p>",
    "terms": [
        term("Concatenation", "Joining strings end to end to make a longer string. Python uses <code>+</code>. Cambridge pseudocode uses <code>&amp;</code>."),
        term("str()", "Turns a number into a string, so that it can be joined to other text."),
        term("TypeError", "The error you get when you join text and a number with <code>+</code>."),
    ],
    "steps": [
        "<code>+</code> joins two strings end to end. It does not add a space, so join <code>\" \"</code> yourself.",
        "Cambridge pseudocode joins strings with <code>&amp;</code> instead of <code>+</code>.",
        "<code>+</code> with two numbers adds them. With two strings it joins them, so <code>\"5\" + \"3\"</code> is <code>\"53\"</code>.",
        "Joining a string and a number with <code>+</code> gives a <strong>TypeError</strong>. Wrap the number in <code>str()</code> first.",
        "<code>input()</code> always gives a string, so typed numbers are joined, not added, until you use <code>int()</code>.",
    ],
    "images": [
        img("joining-text.svg", "Three strings joined end to end: Good, a single space and luck make Good luck. Python joins strings with a plus sign. "
            "Cambridge pseudocode joins strings with an ampersand.", "The space is a string of its own.", height=460),
        img("str-vs-number.svg", "On the left, plus joins strings, so the strings 5 and 3 make 53. On the right, plus adds numbers, so 5 plus 3 makes 8. Below, "
            "joining the text Score and the number 7 is a TypeError, but joining it with str of 7 gives Score: 7.", "The same + sign does two different jobs.", height=470),
    ],
    "example": {
        "title": "a greeting",
        "intro": "<p>Click <strong>Try it</strong> and type <code>Zoe</code> and <code>Khan</code>.</p>",
        "code": ['first = input("First name: ")', 'last = input("Surname: ")', 'full = first + " " + last', 'print("Hello " + full)',
                 "count = len(full)", 'print("Letters: " + str(count))'],
        "pseudo": ["INPUT First", "INPUT Last", 'Full ← First & " " & Last', 'OUTPUT "Hello " & Full', "Count ← LENGTH(Full)",
                   'OUTPUT "Letters: ", Count'],
        "explain": [
            "<code>\" \"</code> puts a space between the names, so the output is <code>Hello Zoe Khan</code>.",
            "The space counts, so <code>Zoe Khan</code> has 8 characters.",
            "<code>count</code> is a number, so <code>str(count)</code> turns it into text before it is joined.",
            "In pseudocode, OUTPUT can list items with commas, so the number does not need changing.",
        ],
    },
    "mistakes": [
        {"wrong": 'print("Score: " + 7)',
         "why": "You can't join a string and a number with <code>+</code>. Python gives a TypeError.",
         "right": 'print("Score: " + str(7))'},
        {"wrong": "full = first + last",
         "why": "<code>+</code> adds no space, so this gives <code>ZoeKhan</code>.",
         "right": 'full = first + " " + last'},
    ],
    "practice": [
        task("Easy", "Email maker",
             "<p>Turn this pseudocode into Python. Test it: <code>zoe</code> should give <code>zoe@school.org</code>.</p>",
             [TURN, ""],
             ['name = input("Name: ")', 'email = name + "@school.org"', "print(email)"],
             pseudo=["INPUT Name", 'Email ← Name & "@school.org"', "OUTPUT Email"]),
        task("Medium", "Next year",
             "<p>Input a name and an age. Output a message such as <code>Zoe will be 14</code>, using <code>+</code> to join the pieces. "
             "Test it with Zoe and 13.</p>",
             ["# Join text and a number", ""],
             ['name = input("Name: ")', 'age = int(input("Age: "))', "older = str(age + 1)", 'text = name + " will be "', "print(text + older)"],
             solution_pseudo=["INPUT Name", "INPUT Age", "Next ← Age + 1", 'OUTPUT Name, " will be ", Next'],
             explain="<p><code>age + 1</code> is worked out as a number first, then <code>str()</code> turns it into text.</p>"),
        task("Challenge", "Student code",
             "<p>A student code is the first 3 letters of the surname, then the first letter of the first name, then the number of letters in the first name. "
             "Test it: Zoe Khan gives <code>KhaZ3</code>.</p>",
             ["# Build the student code", ""],
             ['first = input("First name: ")', 'last = input("Surname: ")', "code = last[:3] + first[0]", "size = str(len(first))",
              "code = code + size", "print(code)"],
             solution_pseudo=["INPUT First", "INPUT Last", "Code ← SUBSTRING(Last, 1, 3)", "Init ← SUBSTRING(First, 1, 1)", "Code ← Code & Init",
                              "Size ← LENGTH(First)", "OUTPUT Code, Size"],
             explain="<p><code>len(first)</code> is a number, so it needs <code>str()</code> before it can be joined on.</p>"),
    ],
    "remember": [
        "Python joins strings with <code>+</code>. Pseudocode joins them with <code>&amp;</code>.",
        "Use <code>str()</code> to turn a number into text before you join it.",
    ],
})

# 4. Capital letters and f-strings ---------------------------------------------------------
concepts.append({
    "id": "case-and-fstrings",
    "lesson": "joining-and-changing-text",
    "title": "Capital letters and f-strings",
    "intro": "<p>People type answers in all sorts of ways: <code>yes</code>, <code>Yes</code> or <code>YES</code>. A good program accepts them all. "
             "This part also shows <strong>f-strings</strong>, the neatest way to put values inside a message.</p>",
    "terms": [
        term("Case-sensitive", "Python treats <code>\"A\"</code> and <code>\"a\"</code> as different characters."),
        term("upper()", "Changes every letter to a capital. Cambridge pseudocode calls it <code>UCASE</code>."),
        term("lower()", "Changes every letter to a small letter. Cambridge pseudocode calls it <code>LCASE</code>."),
        term("f-string", "A string with an <code>f</code> in front of the first quote. Each pair of curly brackets <code>{ }</code> is a slot that is filled with the value of a variable."),
        term(":.2f", "Inside an f-string slot, shows a number with 2 decimal places.", eg='f"{price:.2f}"', mark=":.2f"),
    ],
    "steps": [
        "Python is case-sensitive, so <code>\"Yes\" == \"yes\"</code> is <code>False</code>.",
        "<code>word.upper()</code> gives the string in capitals. <code>word.lower()</code> gives it in small letters.",
        "In pseudocode these are <code>UCASE(Word)</code> and <code>LCASE(Word)</code>.",
        "They give a <strong>new</strong> string. To keep it, store it: <code>name = name.upper()</code>.",
        "To accept an answer in any case, change it to small letters before you compare: <code>if ans.lower() == \"yes\":</code>.",
        "An f-string has <code>f</code> before the first quote. Each <code>{ }</code> slot is filled with a value.",
        "Add <code>:.2f</code> inside a slot to show 2 decimal places, so 6.5 shows as <code>6.50</code>.",
        "Cambridge pseudocode has no f-strings. It lists the items after OUTPUT, separated by commas.",
    ],
    "images": [
        img("upper-lower.svg", "The string zoe Khan goes through lower to make zoe khan and through upper to make ZOE KHAN. The pseudocode names are LCASE and UCASE. "
            "The original string is not changed.", "upper() and lower() give a new string.", height=450),
        img("compare-case.svg", "The answers YES, Yes and yes all go through lower and come out as yes. Then answer.lower() == yes is True for all three, "
            "so capital letters no longer matter.", "lower() first, then compare.", height=470),
        img("fstring-slots.svg", "An f-string with two slots. The slot name is filled with Zoe. The slot price with the format .2f is filled with 3.5 shown to "
            "2 decimal places as 3.50. The program shows Zoe paid $3.50.", "Each slot is filled with a value.", height=490),
    ],
    "example": {
        "title": "a cinema ticket",
        "intro": "<p>Students pay 6.50 and everyone else pays 9. Click <strong>Try it</strong>, type a name, then type <code>YES</code> in capitals.</p>",
        "code": ['name = input("Name: ")', 'ans = input("Student? ")', 'if ans.lower() == "yes":', "    price = 6.5", "else:", "    price = 9",
                 "big = name.upper()", 'msg = f"{big} pays ${price:.2f}"', "print(msg)"],
        "pseudo": ["INPUT Name", "INPUT Ans", 'IF LCASE(Ans) = "yes"', "  THEN", "    Price ← 6.5", "  ELSE", "    Price ← 9", "ENDIF",
                   "Big ← UCASE(Name)", 'OUTPUT Big, " pays $", Price'],
        "explain": [
            "<code>YES</code>, <code>Yes</code> and <code>yes</code> all become <code>yes</code>, so they all count.",
            "<code>{big}</code> is filled with the name in capitals.",
            "<code>{price:.2f}</code> shows <code>6.50</code> and <code>9.00</code>, not 6.5 and 9.",
        ],
    },
    "mistakes": [
        {"wrong": "name.upper()",
         "why": "This makes a new string and throws it away. <code>name</code> does not change.",
         "right": "name = name.upper()"},
        {"wrong": 'print("{name} paid")',
         "why": "Without the <code>f</code>, Python shows the curly brackets and the word name.",
         "right": 'print(f"{name} paid")'},
    ],
    "practice": [
        task("Easy", "Shout it",
             "<p>Turn this pseudocode into Python. Test it: <code>hello</code> should give <code>HELLO</code>.</p>",
             [TURN, ""],
             ['msg = input("Message: ")', "loud = msg.upper()", "print(loud)"],
             pseudo=["INPUT Msg", "Loud ← UCASE(Msg)", "OUTPUT Loud"]),
        task("Medium", "Quit?",
             "<p>Ask <code>Quit? </code>. Output <code>Bye</code> if the answer is <code>q</code> or <code>Q</code>, otherwise output <code>Carry on</code>. "
             "Use <code>lower()</code> so that you only need one test.</p>",
             ["# Accept q or Q", ""],
             ['ans = input("Quit? ")', 'if ans.lower() == "q":', '    print("Bye")', "else:", '    print("Carry on")'],
             solution_pseudo=['INPUT Ans', 'IF LCASE(Ans) = "q"', "  THEN", '    OUTPUT "Bye"', "  ELSE", '    OUTPUT "Carry on"', "ENDIF"]),
        task("Challenge", "Receipt line",
             "<p>Input an item, its price and how many were bought. Use f-strings to show a line such as <code>3 x pen $4.50</code>, with the total to "
             "2 decimal places. Test it with pen, 1.5 and 3.</p>",
             ["# Make a receipt line", ""],
             ['item = input("Item: ")', 'price = float(input("Price: "))', 'qty = int(input("How many: "))', "total = price * qty",
              'line = f"{qty} x {item}"', 'cost = f"${total:.2f}"', "print(line, cost)"],
             explain="<p>Two short f-strings keep each line easy to read. <code>float()</code> lets the price have a decimal point. "
                     "Pseudocode has no f-strings, so this task has no pseudocode.</p>"),
    ],
    "remember": [
        "<code>upper()</code> and <code>lower()</code> are <code>UCASE</code> and <code>LCASE</code> in pseudocode.",
        "Use <code>answer.lower()</code> before you compare an answer.",
        "An f-string fills each <code>{ }</code> slot. <code>:.2f</code> gives 2 decimal places.",
    ],
})

# 5. Looping over letters ------------------------------------------------------------------
concepts.append({
    "id": "looping-over-letters",
    "lesson": "looping-over-letters",
    "title": "Looping over letters",
    "intro": "<p>Many string jobs need you to look at every letter: counting vowels, hiding letters, or turning a word round. "
             "A <strong>for</strong> loop visits the letters one at a time.</p>",
    "terms": [
        term("For loop over a string", "Visits every character in order, from the first to the last. The loop variable holds one character each time round."),
        term("Counter", "A variable that goes up by 1 each time something matches."),
        term("Empty string", "<code>\"\"</code>, a string with no characters. It is the start of a new string."),
        term("Building a string", "Start with an empty string <code>\"\"</code> and join one character on to it each time round a loop."),
    ],
    "steps": [
        "<code>for letter in word:</code> visits each character in order. <code>letter</code> holds one character each time round.",
        "If you need the position too, loop over <code>range(len(word))</code> and use <code>word[i]</code>.",
        "Pseudocode always loops by position: <code>FOR I ← 1 TO LENGTH(Word)</code>, then <code>SUBSTRING(Word, I, 1)</code>.",
        "To count matches, set a counter to 0 <strong>before</strong> the loop. Add 1 inside an <code>if</code>.",
        "To build a new string, set it to <code>\"\"</code> before the loop. Join one character on each time round.",
        "<code>new = letter + new</code> puts each letter in front, so the word comes out backwards.",
    ],
    "images": [
        img("loop-over-letters.svg", "A for loop over the word CAT. In round 1 the variable letter is C, in round 2 it is A, and in round 3 it is T. The loop then ends.",
            "One round for each letter.", height=490),
        img("loop-by-index.svg", "Looping by position over the word CAT. In Python the loop variable i counts 0, 1, 2 and word[i] gives C, A, T. In pseudocode the loop "
            "variable Index counts 1, 2, 3 and SUBSTRING gives the same letters.", "Python counts from 0, pseudocode from 1.", height=490),
        img("count-letters.svg", "The word pepper with the three letters p highlighted. The count after each letter is 1, 1, 2, 3, 3, 3, so the final count is 3.",
            "The counter only goes up when the letter matches.", height=450),
        img("build-string.svg", "Building a new string from the word robot, one letter at a time. It starts empty, then becomes r, r*, r*b, r*b* and finally r*b*t, "
            "because each letter o is replaced by a star.", "The new string grows by one character each round.", height=510),
        img("reverse-build.svg", "Building a reversed string. Start with an empty string. Join c in front to make c, then a in front to make ac, then t in front to "
            "make tac, so cat becomes tac.", "Joining in front reverses the word.", height=470),
    ],
    "example": {
        "title": "count and swap the s",
        "intro": "<p>This program counts the letter s and builds a new word with every s swapped for a $. Click <strong>Try it</strong> and type "
                 "<code>sunglasses</code>.</p>",
        "code": ['word = input("Word: ")', "count = 0", 'new = ""', "for letter in word:", '    if letter == "s":', "        count = count + 1",
                 '        new = new + "$"', "    else:", "        new = new + letter", 'print(count, "s found")', "print(new)"],
        "pseudo": ["INPUT Word", "Count ← 0", 'New ← ""', "FOR I ← 1 TO LENGTH(Word)", "  Letter ← SUBSTRING(Word, I, 1)", '  IF Letter = "s"', "    THEN",
                   "      Count ← Count + 1", '      New ← New & "$"', "    ELSE", "      New ← New & Letter", "  ENDIF", "NEXT I",
                   'OUTPUT Count, " s found"', "OUTPUT New"],
        "explain": [
            "<code>count</code> and <code>new</code> are set <strong>before</strong> the loop, so they keep their values between rounds.",
            "<code>sunglasses</code> has 4 letter s, and the new word is <code>$ungla$$e$</code>.",
            "The pseudocode loops by position and uses SUBSTRING to get each letter.",
        ],
    },
    "mistakes": [
        {"wrong": "for letter in word:\n    count = 0",
         "why": "The counter goes back to 0 every round, so it can never be more than 1.",
         "right": "count = 0\nfor letter in word:"},
        {"wrong": "new = letter",
         "why": "This replaces the whole string each round, so only the last letter is left.",
         "right": "new = new + letter"},
    ],
    "practice": [
        task("Easy", "Letter by letter",
             "<p>Turn this pseudocode into Python, using <code>for letter in word:</code>. Test it: <code>cat</code> should show c, a and t on separate lines.</p>",
             [TURN, ""],
             ['word = input("Word: ")', "for letter in word:", "    print(letter)"],
             pseudo=["INPUT Word", "FOR I ← 1 TO LENGTH(Word)", "  OUTPUT SUBSTRING(Word, I, 1)", "NEXT I"]),
        task("Medium", "Count the spaces",
             "<p>Input a sentence. Count the spaces in it with a loop and a counter. Test it: <code>I like cats a lot</code> has 4 spaces.</p>",
             ["# Count the spaces", ""],
             ['text = input("Sentence: ")', "spaces = 0", "for ch in text:", '    if ch == " ":', "        spaces = spaces + 1", "print(spaces)"],
             solution_pseudo=["INPUT Text", "Spaces ← 0", "FOR I ← 1 TO LENGTH(Text)", "  Ch ← SUBSTRING(Text, I, 1)", '  IF Ch = " "', "    THEN",
                              "      Spaces ← Spaces + 1", "  ENDIF", "NEXT I", "OUTPUT Spaces"]),
        task("Challenge", "Palindrome",
             "<p>A palindrome reads the same backwards, like <code>level</code>. Build the word backwards, then output <code>Palindrome</code> or "
             "<code>Not a palindrome</code>. Test it with <code>level</code> and <code>robot</code>.</p>",
             ["# Build the word backwards", ""],
             ['word = input("Word: ")', 'back = ""', "for letter in word:", "    back = letter + back", "if back == word:", '    print("Palindrome")',
              "else:", '    print("Not a palindrome")'],
             solution_pseudo=["INPUT Word", 'Back ← ""', "FOR I ← 1 TO LENGTH(Word)", "  Ch ← SUBSTRING(Word, I, 1)", "  Back ← Ch & Back", "NEXT I",
                              "IF Back = Word", "  THEN", '    OUTPUT "Palindrome"', "  ELSE", '    OUTPUT "Not a palindrome"', "ENDIF"],
             explain="<p><code>robot</code> backwards is <code>tobor</code>, which is different, so it is not a palindrome.</p>"),
    ],
    "remember": [
        "<code>for letter in word:</code> visits every character, one at a time.",
        "Start a new string with <code>\"\"</code> and join one character on each time round the loop.",
        "<code>new = letter + new</code> builds the string backwards.",
    ],
})

# 6. Searching, replacing and splitting -----------------------------------------------------
concepts.append({
    "id": "searching-and-splitting",
    "lesson": "searching-and-splitting",
    "title": "Searching, replacing and splitting",
    "intro": "<p>Python has ready-made tools for common text jobs: checking for a symbol, finding where something is, swapping letters and cutting a line into pieces. "
             "Cambridge pseudocode has none of these, so an exam answer does the same job with a loop and SUBSTRING.</p>",
    "terms": [
        term("in", "Checks whether one string is inside another. It gives <code>True</code> or <code>False</code>."),
        term("find()", "Gives the index where a piece of text starts, or <code>-1</code> if it is not there."),
        term("count()", "Gives how many times a piece of text appears in a string."),
        term("replace()", "<code>replace(old, new)</code> gives a new string with every <code>old</code> swapped for <code>new</code>. The original string does not change."),
        term("Immutable", "Can't be changed. String methods give a new string and leave the old one as it was."),
        term("split()", "Cuts a string into a list of smaller strings wherever a separator appears."),
        term("Separator", "The character that <code>split()</code> cuts at, such as a comma."),
        term("join()", "Does the opposite of <code>split()</code>. It joins a list back into one string."),
    ],
    "steps": [
        "<code>\"@\" in email</code> gives <code>True</code> or <code>False</code>, so it fits straight into an <code>if</code>.",
        "<code>text.find(\"app\")</code> gives the index where <code>app</code> starts, or <code>-1</code> if it is not there.",
        "<code>text.count(\"o\")</code> gives how many times <code>o</code> appears.",
        "<code>text.replace(\"o\", \"0\")</code> gives a new string. Strings are immutable, so store the result: <code>text = text.replace(\"o\", \"0\")</code>.",
        "<code>line.split(\",\")</code> cuts the line at every comma and gives a list. The pieces are strings, so use <code>int()</code> for numbers.",
        "<code>\" - \".join(parts)</code> joins a list back into one string, with <code> - </code> between the pieces.",
        "In pseudocode, loop over every position and test each character with SUBSTRING instead.",
    ],
    "images": [
        img("in-test.svg", "Two emails tested with the word in. The email zoe@school.org contains an at sign, so \"@\" in email is True. The text zoeschool.org has no "
            "at sign, so \"@\" in email is False.", "in gives True or False.", height=470),
        img("find-position.svg", "The word pineapple. Calling find with app gives 4, the index where app starts. Calling find with z gives minus 1, which means not found.",
            "-1 means not found.", height=450),
        img("count-replace.svg", "The string see you soon has three letter o characters, so count of o is 3. Replace swaps every o for a zero and gives the new string "
            "see y0u s00n. The old string is not changed.", "replace() gives a new string.", height=440),
        img("split-join.svg", "The string Ana,12,9,15 is cut by split on the comma into a list of four strings: Ana, 12, 9 and 15, with indexes 0 to 3. The join method "
            "puts the list back together with a dash between the items to make Ana - 12 - 9 - 15.", "split() and join() are opposites.", height=430),
    ],
    "example": {
        "title": "check an email",
        "intro": "<p>The Python uses <code>in</code> and <code>find()</code>. The pseudocode does the same job with one loop. Click <strong>Try it</strong> and type "
                 "<code>zoe@school.org</code>, then try again with no @ sign.</p>",
        "code": ['mail = input("Email: ")', 'if "@" in mail:', '    at = mail.find("@")', "    user = mail[:at]", '    print("User:", user)', "else:",
                 '    print("No @ sign")'],
        "pseudo": ["INPUT Mail", "At ← 0", "FOR I ← 1 TO LENGTH(Mail)", "  Ch ← SUBSTRING(Mail, I, 1)", '  IF Ch = "@" AND At = 0', "    THEN", "      At ← I",
                   "  ENDIF", "NEXT I", "IF At > 0", "  THEN", "    N ← At - 1", "    User ← SUBSTRING(Mail, 1, N)", '    OUTPUT "User: ", User', "  ELSE",
                   '    OUTPUT "No @ sign"', "ENDIF"],
        "explain": [
            "<code>zoe@school.org</code> gives <code>User: zoe</code>.",
            "<code>find()</code> gives index 3. The loop gives position 4, so the user name is the first <code>N = At - 1</code> characters.",
            "<code>At = 0</code> in the loop means not found yet, like <code>-1</code> from <code>find()</code>.",
        ],
    },
    "mistakes": [
        {"wrong": 'text.replace("o", "0")',
         "why": "Strings are immutable. This makes a new string and throws it away.",
         "right": 'text = text.replace("o", "0")'},
        {"wrong": "total = parts[1] + parts[2]",
         "why": "The pieces from <code>split()</code> are strings, so <code>\"12\" + \"9\"</code> gives <code>129</code>.",
         "right": "a = int(parts[1])\nb = int(parts[2])\ntotal = a + b"},
    ],
    "practice": [
        task("Easy", "One name or two?",
             "<p>The pseudocode loops to look for a space. Write the same program in Python using <code>in</code>. "
             "Test it: <code>Zoe Khan</code> gives <code>Two names</code> and <code>Zoe</code> gives <code>One name</code>.</p>",
             [TURN, ""],
             ['name = input("Name: ")', 'if " " in name:', '    print("Two names")', "else:", '    print("One name")'],
             pseudo=["INPUT Name", "Found ← FALSE", "FOR I ← 1 TO LENGTH(Name)", "  Ch ← SUBSTRING(Name, I, 1)", '  IF Ch = " "', "    THEN",
                     "      Found ← TRUE", "  ENDIF", "NEXT I", "IF Found = TRUE", "  THEN", '    OUTPUT "Two names"', "  ELSE", '    OUTPUT "One name"', "ENDIF"],
             explain="<p>One line of Python does the job of the whole pseudocode loop.</p>"),
        task("Medium", "Count and swap",
             "<p>Input a sentence. Output how many times the letter <code>a</code> appears, then the sentence with every <code>a</code> swapped for "
             "<code>4</code>. Test it: <code>banana bag</code> gives 4 and <code>b4n4n4 b4g</code>.</p>",
             ["# Use count() and replace()", ""],
             ['text = input("Sentence: ")', 'print(text.count("a"))', 'text = text.replace("a", "4")', "print(text)"]),
        task("Challenge", "Word counter",
             "<p>Input a sentence. Split it at the spaces. Output how many words it has, then the words joined with <code> | </code> between them. "
             "Test it: <code>I love Python</code> gives 3 and <code>I | love | Python</code>. Hint: <code>len()</code> works on a list too.</p>",
             ["# Split, count, join", ""],
             ['text = input("Sentence: ")', 'words = text.split(" ")', 'print(len(words), "words")', 'print(" | ".join(words))'],
             explain="<p><code>split(\" \")</code> gives the list <code>[\"I\", \"love\", \"Python\"]</code>, and <code>len()</code> counts its 3 items.</p>"),
    ],
    "remember": [
        "<code>in</code> gives True or False. <code>find()</code> gives an index, or <code>-1</code> if it is not there.",
        "<code>replace()</code> gives a new string, so store it: <code>s = s.replace(...)</code>.",
        "<code>split()</code> makes a list. <code>join()</code> makes a string.",
    ],
})

# 7. Putting it together -------------------------------------------------------------------
concepts.append({
    "id": "hiding-letters",
    "lesson": "strings-quiz-and-project",
    "title": "Putting it together: hiding letters",
    "intro": "<p>Banks hide most of a card or phone number, and word games hide the letters you have not guessed. Both build a new string, one character at a time, "
             "and decide for each character whether to show it or hide it. The <strong>word guess project</strong> at the end of Section 2 works this way.</p>",
    "terms": [
        term("Mask", "Hiding some characters by showing <code>*</code> or <code>_</code> instead."),
    ],
    "steps": [
        "Decide the rule: which characters are shown, and which are hidden?",
        "Set the string to show to <code>\"\"</code> before the loop.",
        "Loop over every character. Use an <code>if</code> to decide whether to show it.",
        "Join on the character itself, or the mask character such as <code>*</code>.",
        "After the loop, output the string you built.",
    ],
    "images": [
        img("mask-word.svg", "The secret word robot with the guessed letters o and b. Each letter is tested with in guessed. The letters r and t are not guessed, so they "
            "show as an underscore. The letters o, b and o are guessed, so they show as themselves. The word shown is _obo_.",
            "The word guess game tests each letter with in.", height=450),
        img("word-guess-plan.svg", "A flowchart for the word guess game. Start, then set secret to robot and guessed to an empty string. Build the shown word from each "
            "letter that was guessed, or an underscore. Output shown. If shown equals secret, output You got it and end. If not, input a guess, add it to guessed, "
            "and go back to build shown again.", "The plan for the word guess project.", height=760),
    ],
    "example": {
        "title": "hide a phone number",
        "intro": "<p>Only the last 4 digits are shown. Click <strong>Try it</strong> and type <code>07700900123</code>.</p>",
        "code": ['phone = input("Phone: ")', "keep = len(phone) - 4", 'shown = ""', "for i in range(len(phone)):", "    if i < keep:",
                 '        shown = shown + "*"', "    else:", "        shown = shown + phone[i]", "print(shown)"],
        "pseudo": ["INPUT Phone", "Keep ← LENGTH(Phone) - 4", 'Shown ← ""', "FOR I ← 1 TO LENGTH(Phone)", "  Ch ← SUBSTRING(Phone, I, 1)", "  IF I <= Keep", "    THEN",
                   '      Shown ← Shown & "*"', "    ELSE", "      Shown ← Shown & Ch", "  ENDIF", "NEXT I", "OUTPUT Shown"],
        "explain": [
            "<code>07700900123</code> has 11 digits, so the first 7 are hidden: <code>*******0123</code>.",
            "The loop goes by position because the rule depends on <strong>where</strong> the digit is.",
            "Python uses <code>i &lt; keep</code> and pseudocode uses <code>I &lt;= Keep</code>, because Python counts from 0.",
        ],
    },
    "mistakes": [
        {"wrong": 'if letter in "guessed":',
         "why": "The quote marks make it the word guessed, not the variable, so letters are tested against g, u, e, s and d.",
         "right": "if letter in guessed:"},
        {"wrong": "if shown = secret:",
         "why": "One <code>=</code> stores a value. Two <code>==</code> compare. This gives a SyntaxError.",
         "right": "if shown == secret:"},
    ],
    "practice": [
        task("Easy", "Hide the e",
             "<p>Turn this pseudocode into Python. Test it: <code>between</code> should give <code>b_tw__n</code>.</p>",
             [TURN, ""],
             ['word = input("Word: ")', 'shown = ""', "for ch in word:", '    if ch == "e":', '        shown = shown + "_"', "    else:",
              "        shown = shown + ch", "print(shown)"],
             pseudo=["INPUT Word", 'Shown ← ""', "FOR I ← 1 TO LENGTH(Word)", "  Ch ← SUBSTRING(Word, I, 1)", '  IF Ch = "e"', "    THEN",
                     '      Shown ← Shown & "_"', "    ELSE", "      Shown ← Shown & Ch", "  ENDIF", "NEXT I", "OUTPUT Shown"]),
        task("Medium", "First letter clue",
             "<p>Input a word. Show its first letter, then an underscore for every other letter. Test it: <code>robot</code> gives <code>r____</code>.</p>",
             ["# Show only the first letter", ""],
             ['word = input("Word: ")', "shown = word[0]", "for ch in word[1:]:", '    shown = shown + "_"', "print(shown)"],
             solution_pseudo=["INPUT Word", "Shown ← SUBSTRING(Word, 1, 1)", "FOR I ← 2 TO LENGTH(Word)", '  Shown ← Shown & "_"', "NEXT I", "OUTPUT Shown"],
             explain="<p><code>word[1:]</code> is every letter after the first, so the loop adds one underscore for each.</p>"),
        task("Challenge", "Every other letter",
             "<p>Input a message. Keep the letters at even indexes and swap the letters at odd indexes for <code>*</code>. "
             "Test it: <code>hello</code> gives <code>h*l*o</code>. Hint: use <code>%</code> from Section 1.</p>",
             ["# Hide every other letter", ""],
             ['msg = input("Message: ")', 'shown = ""', "for i in range(len(msg)):", "    if i % 2 == 0:", "        shown = shown + msg[i]", "    else:",
              '        shown = shown + "*"', "print(shown)"],
             solution_pseudo=["INPUT Msg", 'Shown ← ""', "FOR I ← 1 TO LENGTH(Msg)", "  IF I MOD 2 = 1", "    THEN", "      Ch ← SUBSTRING(Msg, I, 1)",
                              "      Shown ← Shown & Ch", "    ELSE", '      Shown ← Shown & "*"', "  ENDIF", "NEXT I", "OUTPUT Shown"],
             explain="<p>Python index 0 is pseudocode position 1, so even indexes in Python are odd positions in pseudocode.</p>"),
    ],
    "remember": [
        "Loop over the word and use an <code>if</code> (or <code>in</code>) to decide what to show.",
        "Build the shown word as a new string, starting from <code>\"\"</code>.",
    ],
})

notes = {
    "title": "Section 2 Notes: Working with Strings",
    "summary": "Detailed notes for Section 2 of Python for Real Projects: indexes, slices, joining text, upper and lower, f-strings, looping over letters, "
               "searching and splitting, with Python beside the Cambridge pseudocode LENGTH, SUBSTRING, UCASE and LCASE, and practice tasks.",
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
