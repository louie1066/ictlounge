"""Builds content/basic-course/section-1.json (Code Like It's 1982, Section 1 Meet BASIC). Run: python3 scripts/make_basic_section1.py
Diagrams: scripts/make_basic_diagrams.py. Notes: scripts/make_basic_notes1.py reuses T, ALT and REM.
Key word cards, Remember sentences and facts were approved by Mark on 24 Dec 2026 (claude/basic-course-section1-proposal.md).

Later sections: from make_basic_section1 import img, L, has, line, code, VALID, quiz, true_false, save.
Quiz options list the right answer first; "pos" (0 = A) is the letter it is shown at. ask, options, explain, hint, label and fail are
plain text; html, after, remember and "say" are HTML."""
import json
from pathlib import Path

BC = Path(__file__).resolve().parent.parent / "content" / "basic-course"
VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "BASIC found a mistake. Read the yellow Fix this box."}


def img(name, key=None):
    return {"src": f"basic-course/{name}.svg", "alt": ALT[key or name], "width": 640, "height": 480}


def L(*lines):
    return list(lines)


def has(text, label, fail):
    return {"type": "output_has", "text": text, "label": label, "fail": fail}


def line(n, pattern, label, fail):
    return {"type": "line", "n": n, "pattern": pattern, "label": label, "fail": fail}


def code(pattern, label, fail, least=1):
    return {"type": "code_has", "pattern": pattern, "min": least, "label": label, "fail": fail}


def order(items, label, fail):
    return {"type": "order", "text": items, "label": label, "fail": fail}


def quiz(ask, options, pos, explain, **more):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "pos": pos, "explain": explain, **more}


def true_false(ask, right, explain):
    return {"type": "quiz", "ask": ask, "options": ["True", "False"], "answer": 0 if right else 1, "explain": explain}


ALT = {
    "basic-timeline": "Timeline. 1964: the first BASIC program runs at Dartmouth College in the USA. 1980: the ZX80 home computer. 1981: the ZX81. 1982: the ZX Spectrum, with colour and sound.",
    "home-computer-1982": "A home computer set from the 1980s in three parts. The computer is inside the keyboard. One cable goes to a TV, which is the screen. Another cable goes to a cassette recorder, which saves programs on tape.",
    "type-in-game": "Three steps. 1, a magazine prints a program with numbered lines. 2, you type it into your computer. 3, you play the game on your TV.",
    "print-parts": "The three parts of the line 10 PRINT \"Hello\". 10 is the line number. PRINT is the command. \"Hello\" is the text, inside quote marks. The screen shows Hello, without the quote marks.",
    "run-the-program": "A program with two lines, 10 PRINT \"Ready\" and 20 PRINT \"Go!\". After Run is pressed, the screen shows Ready, then Go! on the next row.",
    "quotes-or-sum": "Two lines side by side. PRINT \"2+2\" has quote marks, so the screen shows 2+2. PRINT 2+2 has no quote marks, so the screen shows the answer, 4.",
    "line-order": "On the left, lines typed in the order 30, 10, 20. On the right, BASIC puts them in number order, 10, 20, 30, so the screen shows Three, Two, One.",
    "count-in-tens": "Lines 10 and 20 have a gap between them. A new line, 15, fits in the gap, so the program runs 10, 15, 20.",
    "change-or-delete": "Two ways to edit the program 10 PRINT \"Hi\", 20 PRINT \"Oops\". Typing 20 PRINT \"Bye\" changes line 20. Typing 20 on its own deletes line 20.",
    "rem-note": "The program 10 REM My first game, 20 PRINT \"Ready?\". BASIC skips line 10, so the screen shows only Ready?",
    "cls-screen": "Three screens in a row. First the screen is full of old text. Then CLS clears it, so it is empty. Then PRINT shows new text at the top. The program is still in the computer.",
    "title-card-plan": "The plan for My title card. Line 10 is a REM note, line 20 is CLS, line 30 prints a row of stars, lines 40 to 60 print the name of the game, who made it and the year, and line 70 prints another row of stars.",
}

T = {
    "Program": {"word": "Program", "say": "A list of instructions that a computer follows."},
    "BASIC": {"word": "BASIC", "say": "A programming language made for beginners. The letters stand for Beginner's All-purpose Symbolic Instruction Code."},
    "Home computer": {"word": "Home computer", "say": "A computer made for people to use at home. Many 1980s ones plugged into a TV.", "eg": "ZX Spectrum"},
    "PRINT": {"word": "PRINT", "say": "Shows text or numbers on the screen.", "eg": "PRINT \"Hello\"", "mark": "PRINT"},
    "RUN": {"word": "RUN", "say": "Starts your program from the first line.", "eg": "RUN", "mark": "RUN"},
    "Line number": {"word": "Line number", "say": "The number at the start of a line. BASIC follows the lines from the smallest number to the biggest.", "eg": "10 PRINT \"Hi\"", "mark": "10"},
    "LIST": {"word": "LIST", "say": "Shows the lines of your program on the screen.", "eg": "LIST", "mark": "LIST"},
    "REM": {"word": "REM", "say": "A note for people. BASIC skips it. REM is short for remark.", "eg": "10 REM My first game", "mark": "REM"},
    "CLS": {"word": "CLS", "say": "Clears the screen. Your program is not deleted.", "eg": "10 CLS", "mark": "CLS"},
}

REM = {
    1: ["BASIC was made in 1964 to help beginners write programs.", "In the 1980s, many people learned to code by typing BASIC at home."],
    2: ["<code>PRINT</code> shows a message. Text goes inside quote marks.", "Without quote marks, BASIC works out the answer: <code>PRINT 2+2</code> shows 4.", "<code>RUN</code> starts the program."],
    3: ["BASIC follows line numbers from smallest to biggest, not the order you typed them.", "Count in tens, so you can add lines in between.",
        "Type a line number again to change that line. Type the number alone to delete it."],
    4: ["<code>REM</code> is a note. BASIC skips everything after it on that line.", "<code>CLS</code> clears the screen but keeps your program."],
}

lessons = [
 # ---------------------------------------------------------------- 1
 {"id": "where-basic-came-from", "title": "Where BASIC Came From",
  "summary": "Meet BASIC, see why people typed it at home in the 1980s, and run a program from 1964.",
  "steps": [
   {"type": "learn", "title": "A language for beginners",
    "html": "<p>A computer needs instructions. You write them as a <strong>program</strong>.</p><!--term-->"
            "<p>In the early 1960s, computers were as big as a room, and few people knew how to program them. Two teachers at Dartmouth College in the USA, John Kemeny and Thomas Kurtz, "
            "wanted all their students to try, not only those who studied science or maths. So they made <strong>BASIC</strong>.</p><!--term-->"
            "<p>The first BASIC program ran on 1 May 1964, at about 4 o'clock in the morning.</p>",
    "terms": [T["Program"], T["BASIC"]], "image": img("basic-timeline")},
   {"type": "learn", "title": "Computers come home",
    "html": "<p>By 1980, computers were small and cheap enough for a bedroom.</p><!--term-->"
            "<p>Sinclair, a company in the UK, sold the ZX80 in 1980 and the ZX81 in 1981. Its <strong>ZX Spectrum</strong> arrived in April 1982, with colour and sound. "
            "Prices started at £125, and more than five million were sold.</p>"
            "<p>When you switched it on, it was ready for BASIC. A company called Nine Tiles wrote this BASIC for Sinclair. "
            "John Grant wrote the ZX80 version, and Steve Vickers wrote the Spectrum version.</p>",
    "terms": [T["Home computer"]], "image": img("home-computer-1982"),
    "after": "<p>Want the whole story? Read <a href=\"../blog/computing-history/the-bbc-micro-and-the-zx-spectrum.html\">The BBC Micro and the ZX Spectrum</a> on our blog.</p>"},
   {"type": "learn", "title": "Games you typed yourself",
    "html": "<p>Not every game came in a box. Magazines and books printed whole programs on their pages. You typed in every line, then played the game.</p>"
            "<p>One typing mistake could stop it working. Finding that mistake taught many people how code works.</p>"
            "<p>In this course you do the same, but with help. The yellow <strong>Fix this</strong> box tells you what is wrong, and on which line.</p>",
    "image": img("type-in-game")},
   quiz("Why was BASIC made?", ["To help beginners write programs", "To make computers smaller", "To play music on a TV", "To send messages between computers"], 2,
        "The B in BASIC stands for Beginner's. It was made so that all students could learn to program."),
   true_false("BASIC was made for the ZX Spectrum in 1982.", False, "False. The first BASIC program ran in 1964, 18 years before the ZX Spectrum. The Spectrum used its own version."),
   {"type": "learn", "title": "Run a program from 1964",
    "html": "<p>The first BASIC program was a tiny sum. Line 10 was <code>10 PRINT 2+2</code>, and line 20 was <code>20 END</code>.</p>"
            "<p>You can run line 10 right now. Our BASIC does not need <code>END</code>, because a program stops after its last line.</p>",
    "code": L("10 PRINT 2+2"),
    "after": "<ul><li>Click <strong>Try it</strong>, then press <strong>▶ Run</strong>. The answer is on the screen.</li><li>Change one of the numbers and run it again.</li></ul>",
    "remember": REM[1], "cheat": [{"code": "10 PRINT 2+2", "say": "Shows the answer to a sum."}]},
   {"type": "fill", "ask": "Complete the first BASIC program, so that it shows the answer to 2+2.", "code": L("10 [[PRINT]] 2+2"), "extra": ["SHOW", "BASIC"],
    "explain": "PRINT shows something on the screen. SHOW is not a BASIC command."},
   {"type": "code", "title": "Your turn: a new sum",
    "html": "<p>Change the program so that it works out <strong>25+17</strong>. Press <strong>▶ Run</strong> to see the answer, then <strong>Submit</strong>.</p>",
    "starter": L("10 PRINT 2+2"), "hint": "Change only the two numbers. Keep 10 PRINT and the plus sign.",
    "checks": [code(r"PRINT\s*25\s*\+\s*17", "Asks for 25+17", "Line 10 should end with 25+17."), has("42", "Shows the answer", "The answer is not on the screen yet. Do not use quote marks."), VALID],
    "solution": L("10 PRINT 25+17")},
  ]},
 # ---------------------------------------------------------------- 2
 {"id": "your-first-program", "title": "Your First Program",
  "summary": "Show text and numbers with PRINT, start a program with RUN, and learn what quote marks do.",
  "steps": [
   {"type": "learn", "title": "Show a message",
    "html": "<p>Most programs need to tell you something. In BASIC, <code>PRINT</code> does that job.</p><!--term--><p>Text goes inside quote marks. The quote marks do not show on the screen.</p>",
    "terms": [T["PRINT"]], "image": img("print-parts"), "code": L('10 PRINT "Hello"'),
    "after": "<ul><li>Try it, then change Hello to your own word.</li><li>Keep both quote marks.</li></ul>",
    "cheat": [{"code": '10 PRINT "Hello"', "say": "Shows the text inside the quote marks."}]},
   {"type": "learn", "title": "Start the program",
    "html": "<p>Your program does nothing until you start it.</p><!--term--><p>In 1982 you typed <code>RUN</code> and pressed Enter. Here, the <strong>▶ Run</strong> button does the same thing.</p>"
            "<p>BASIC follows the first line, then the next one. Each <code>PRINT</code> starts on a new row.</p>",
    "terms": [T["RUN"]], "image": img("run-the-program"), "code": L('10 PRINT "Ready"', '20 PRINT "Go!"'),
    "cheat": [{"code": "RUN", "say": "Starts the program. The Run button does this for you."}]},
   {"type": "learn", "title": "Text or a sum?",
    "html": "<p>Quote marks make a big difference.</p><ul><li><strong>With quote marks</strong>, BASIC shows exactly what you typed.</li><li><strong>Without quote marks</strong>, BASIC works out the answer first.</li></ul>",
    "image": img("quotes-or-sum"), "code": L('10 PRINT "2+2"', "20 PRINT 2+2"), "remember": REM[2],
    "cheat": [{"code": 'PRINT "2+2"', "say": "Shows 2+2, just as you typed it."}, {"code": "PRINT 2+2", "say": "Shows the answer, 4."}]},
   quiz("What will this program show?", ["3+4, then 7", "7, then 7", "3+4, then 3+4", "7, then 3+4"], 1,
        "Line 10 has quote marks, so it shows 3+4. Line 20 has none, so it shows the answer, 7.", predict=True, code=L('10 PRINT "3+4"', "20 PRINT 3+4")),
   quiz("Which line shows the word Meteor?", ['10 PRINT "Meteor"', "10 PRINT Meteor", '10 "Meteor"', '10 PRNT "Meteor"'], 3,
        "The line needs PRINT, spelled correctly, and quote marks round the text."),
   {"type": "fill", "ask": "Finish the program so that it shows Start, then Stop.", "code": L('10 [[PRINT]] "Start"', '20 PRINT [["Stop"]]'), "extra": ["Stop", "RUN"],
    "explain": "PRINT shows the text, and the text needs quote marks. RUN starts a program, so it does not go here."},
   {"type": "code", "title": "Spot the bug: a word goes wrong",
    "html": "<p>This program should show <strong>Ready</strong>, then <strong>Launch</strong>. Run it, read the yellow box, then fix line 20.</p>",
    "starter": L('10 PRINT "Ready"', "20 PRINT Launch"), "hint": "Look at line 10. What does its text have that line 20 does not?",
    "checks": [order(["Ready", "Launch"], "Shows Ready, then Launch", "The screen should show Ready, then Launch. Put quote marks round Launch."), VALID],
    "solution": L('10 PRINT "Ready"', '20 PRINT "Launch"')},
   {"type": "code", "title": "Your turn: welcome the pilot",
    "html": "<p>Write a program with two lines:</p><ol><li>Line 10 shows the text <strong>Welcome, pilot!</strong></li><li>Line 20 works out <strong>50+70</strong> and shows the answer.</li></ol>",
    "starter": L("10 "), "hint": "Both lines need PRINT. The text needs quote marks. The sum does not.",
    "checks": [line(10, r"^PRINT\s*\"", "Line 10 prints text", "Line 10 needs PRINT, then text in quote marks."), has("Welcome, pilot!", "Shows the welcome", "The screen should show Welcome, pilot!"),
               line(20, r"PRINT\s*50\s*\+\s*70", "Line 20 works out 50+70", "Line 20 should be PRINT 50+70, with no quote marks."), has("120", "Shows the answer to the sum", "The answer is not on the screen yet."), VALID],
    "solution": L('10 PRINT "Welcome, pilot!"', "20 PRINT 50+70")},
  ]},
 # ---------------------------------------------------------------- 3
 {"id": "line-numbers", "title": "Line Numbers",
  "summary": "Put lines in order with line numbers, then add, change, delete and list lines the way people did in 1982.",
  "steps": [
   {"type": "learn", "title": "BASIC follows the numbers",
    "html": "<p>Every line in a program starts with a number.</p><!--term--><p>You can type the lines in any order. BASIC sorts them for you before the program starts.</p>",
    "terms": [T["Line number"]], "image": img("line-order"), "code": L('30 PRINT "One"', '10 PRINT "Three"', '20 PRINT "Two"'),
    "after": "<ul><li>Line 30 is typed first, but it runs last.</li><li>The screen shows Three, Two, One.</li></ul>"},
   {"type": "learn", "title": "Count in tens",
    "html": "<p>Why use 10, 20, 30 and not 1, 2, 3? Because you often forget a line.</p><p>There is no number between 1 and 2. But between 10 and 20 there are nine free numbers, so a new line fits in easily.</p>",
    "image": img("count-in-tens"), "code": L('10 PRINT "Get ready"', '20 PRINT "Go!"', '15 PRINT "Get set"'),
    "after": "<ul><li>Line 15 runs between lines 10 and 20.</li><li>Line numbers can go from 1 to 9999.</li></ul>",
    "cheat": [{"code": '15 PRINT "Get set"', "say": "Runs between line 10 and line 20."}]},
   {"type": "learn", "title": "Change, delete and list",
    "html": "<p>1980s home computers had no code box like ours. You typed one line at a time, and the computer kept it.</p>"
            "<ul><li><strong>Change</strong> a line: type its number again with new code.</li><li><strong>Delete</strong> a line: type only its number.</li><li><strong>See</strong> your program: type <code>LIST</code>.</li></ul><!--term-->"
            "<p>In the next task you will work this way too.</p>",
    "terms": [T["LIST"]], "image": img("change-or-delete"), "remember": REM[3],
    "cheat": [{"code": "LIST", "say": "Shows the lines of your program."}, {"code": '20 PRINT "Bye"', "say": "Typed again, line 20 changes."}, {"code": "20", "say": "The number alone deletes line 20."}]},
   {"type": "code", "typein": True, "title": "Type it like it's 1982",
    "html": "<p>This rocket countdown has problems. Fix it by typing in the box <strong>under the screen</strong>. Press Enter after each line.</p>"
            "<ol><li>Line 25 is missing. Type <code>25 PRINT \"1\"</code></li><li>Line 30 says Lift of! Type line 30 again so that it says <strong>Lift off!</strong></li>"
            "<li>Line 40 should not be there. Delete it.</li><li>Type <code>LIST</code> to see your program on the screen.</li></ol>",
    "starter": L('10 PRINT "3"', '20 PRINT "2"', '30 PRINT "Lift of!"', '40 PRINT "Oops"'),
    "hint": "To change line 30, type the whole line again, with its number. To delete line 40, type 40 and nothing else.",
    "checks": [line(25, r"PRINT\s*\"?\s*1\s*\"?\s*$", "Line 25 shows 1", "Type 25 PRINT \"1\" and press Enter."), line(30, r"Lift off", "Line 30 says Lift off!", "Type the whole of line 30 again, with Lift off! in quote marks."),
               {"type": "no_line", "n": 40, "label": "Line 40 is deleted", "fail": "Type 40 on its own and press Enter."},
               order(["3", "2", "1", "Lift off"], "Counts 3, 2, 1, Lift off!", "The screen should show 3, 2, 1, then Lift off!"),
               {"type": "typed", "pattern": r"^LIST\b", "label": "You typed LIST", "fail": "Type LIST in the box under the screen and press Enter."}],
    "solution": L('10 PRINT "3"', '20 PRINT "2"', '25 PRINT "1"', '30 PRINT "Lift off!"')},
   quiz("What will this program show?", ["Cat, then Dog, then Fish", "Fish, then Cat, then Dog", "Dog, then Fish, then Cat", "Only Fish"], 0,
        "BASIC follows the numbers: 10 is Cat, 20 is Dog and 30 is Fish.", predict=True, code=L('30 PRINT "Fish"', '10 PRINT "Cat"', '20 PRINT "Dog"')),
   quiz("Your program has lines 10 and 20. Which number puts a new line between them?", ["15", "5", "25", "30"], 2, "15 is bigger than 10 and smaller than 20, so that line runs between them."),
   true_false("Typing 20 on its own deletes line 20.", True, "True. A number with nothing after it deletes that line."),
   {"type": "fill", "ask": "Put the traffic lights in the order Red, Amber, Green.", "code": L('[[20]] PRINT "Amber"', '10 PRINT "Red"', '[[30]] PRINT "Green"'), "extra": ["5"],
    "explain": "Red is line 10. Amber needs the next number, 20, and Green needs the biggest, 30."},
   {"type": "code", "title": "Your turn: fix the morning",
    "html": "<p>This program tells you to eat before you wake up! Change <strong>only the line numbers</strong>, so that it shows:</p><ol><li>Wake up</li><li>Eat</li><li>Go to school</li></ol>",
    "starter": L('10 PRINT "Eat"', '20 PRINT "Wake up"', '30 PRINT "Go to school"'), "hint": "Wake up needs the smallest number. Which numbers are smaller than 10?",
    "checks": [order(["Wake up", "Eat", "Go to school"], "Shows the morning in the right order", "The order is not right yet. The line with the smallest number runs first."),
               {"type": "output_lines", "min": 3, "label": "Still shows all three messages", "fail": "One of the messages is missing. Keep all three lines."}, VALID],
    "solution": L('10 PRINT "Eat"', '5 PRINT "Wake up"', '30 PRINT "Go to school"')},
  ]},
 # ---------------------------------------------------------------- 4
 {"id": "notes-and-a-clean-screen", "title": "Notes and a Clean Screen",
  "summary": "Write notes in your program with REM, and start with an empty screen with CLS.",
  "steps": [
   {"type": "learn", "title": "Notes for people",
    "html": "<p>A long program can be hard to read. A note helps you remember what each part does.</p><!--term--><p>The note does not show when the program runs. It is only for people who read the code.</p>",
    "terms": [T["REM"]], "image": img("rem-note"), "code": L("10 REM My first game", '20 PRINT "Ready?"'),
    "cheat": [{"code": "10 REM My first game", "say": "A note. BASIC skips this line."}]},
   {"type": "learn", "title": "Clear the screen",
    "html": "<p>Sometimes old text is in the way.</p><!--term--><p>After <code>CLS</code>, the next <code>PRINT</code> starts at the top left of the screen.</p>",
    "terms": [T["CLS"]], "image": img("cls-screen"), "code": L('10 PRINT "Old text"', "20 CLS", '30 PRINT "New text"'),
    "after": "<ul><li>Try it. You see only New text, because line 20 cleared the rest.</li><li>It happens too fast to see the old text.</li></ul>",
    "cheat": [{"code": "20 CLS", "say": "Clears the screen."}]},
   {"type": "learn", "title": "How Star Rescue starts",
    "html": "<p>These are the first three lines of Star Rescue, the game you will build in this course. They are all notes.</p>",
    "code": L("1 REM *** STAR RESCUE ***", "2 REM Shoot meteors and aliens.", "3 REM Catch the astronauts!"),
    "after": "<ul><li>Run it. The screen stays empty, because BASIC skips every <code>REM</code>.</li><li>A good program starts with its name in a <code>REM</code>, then clears the screen.</li></ul>",
    "remember": REM[4]},
   quiz("What is on the screen at the end?", ["Only B", "A, then B", "Only A", "Nothing"], 1, "Line 20 clears A from the screen. Then line 30 shows B.", predict=True,
        code=L('10 PRINT "A"', "20 CLS", '30 PRINT "B"')),
   quiz("What does the line 10 REM Hello show on the screen?", ["Nothing", "Hello", "REM Hello", "An error message"], 3, "REM is a note for people. BASIC skips it, so nothing shows."),
   true_false("CLS deletes your program.", False, "False. CLS clears only the screen. Your program is still there, and you can run it again."),
   {"type": "fill", "ask": "Complete the program: a note, then a clean screen, then a message.", "code": L("10 [[REM]] Quiz game", "20 [[CLS]]", '30 [[PRINT]] "Question 1"'), "extra": ["LIST"],
    "explain": "REM starts the note, CLS clears the screen and PRINT shows the message."},
   {"type": "code", "title": "Spot the bug: the missing score",
    "html": "<p>This program should start with a clean screen and then show <strong>Score: 100</strong>. But the screen is empty! Run it, then fix it.</p>",
    "starter": L('10 PRINT "Score: 100"', "20 CLS"), "hint": "Which line runs last? The screen should be cleared before the score is shown, not after.",
    "checks": [has("Score: 100", "Shows Score: 100", "The score is not on the screen. CLS must run before PRINT."), code(r"\bCLS\b", "Still clears the screen", "Keep CLS in the program, but make it run first."), VALID],
    "solution": L("10 CLS", '20 PRINT "Score: 100"')},
   {"type": "code", "title": "Your turn: a tidy start",
    "html": "<p>Write the start of a game about space:</p><ol><li>Line 10 is a note with the name of the game.</li><li>Line 20 clears the screen.</li><li>Lines 30 and 40 show two messages.</li></ol>",
    "starter": L("10 "), "hint": "Line 10 starts with REM. Line 20 is only CLS. Lines 30 and 40 each need PRINT and quote marks.",
    "checks": [line(10, r"^REM\s+\S", "Line 10 is a note", "Start line 10 with REM, then the name of your game."), line(20, r"^CLS\s*$", "Line 20 clears the screen", "Line 20 should be CLS."),
               line(30, r"^PRINT\s*\"", "Line 30 shows a message", "Line 30 needs PRINT and text in quote marks."), line(40, r"^PRINT\s*\"", "Line 40 shows a message", "Line 40 needs PRINT and text in quote marks."),
               {"type": "output_lines", "min": 2, "label": "Shows two messages on the screen", "fail": "The screen should have two messages."}, VALID],
    "solution": L("10 REM Moon Race", "20 CLS", '30 PRINT "Moon Race"', '40 PRINT "Are you ready?"')},
  ]},
 # ---------------------------------------------------------------- 5
 {"id": "section-1-quiz-and-project", "title": "Section 1 Quiz and Project",
  "summary": "Check what you know about BASIC, then make a title card with your own name on the screen.",
  "steps": [
   quiz("What does the command PRINT do?", ["Shows something on the screen", "Prints on paper", "Starts the program", "Clears the screen"], 1, "PRINT shows text or numbers on the screen."),
   quiz("In which year did the first BASIC program run?", ["1964", "1982", "1980", "2001"], 3, "The first BASIC program ran at Dartmouth College on 1 May 1964."),
   quiz("What will this program show?", ["10+5, then 15", "15, then 15", "15, then 10+5", "10+5, then 10+5"], 0, "Text in quote marks is shown as you typed it. Without quote marks, BASIC works out the answer.",
        predict=True, code=L('10 PRINT "10+5"', "20 PRINT 10+5")),
   quiz("Which line runs first?", ['5 PRINT "Red"', '10 PRINT "Blue"', '15 PRINT "Green"', '50 PRINT "Pink"'], 2, "5 is the smallest line number, so that line runs first."),
   true_false("You must type the lines of a program in number order.", False, "False. You can type them in any order. BASIC sorts them by number."),
   quiz("You type 30 and press Enter. What happens to line 30?", ["It is deleted", "It runs", "It is copied", "It moves to the end"], 1, "A line number on its own deletes that line."),
   quiz("Which command shows the lines of your program?", ["LIST", "RUN", "CLS", "REM"], 3, "LIST shows your program. RUN starts it."),
   quiz("Why do people put REM lines in a program?", ["To leave notes for people", "To make it run faster", "To show text in colour", "To delete old lines"], 2, "REM lines are notes. BASIC skips them."),
   {"type": "fill", "ask": "Put the three lines in order, so that the screen is cleared before the message.", "code": L("[[10]] REM Greeting", "[[20]] CLS", '[[30]] PRINT "Hi there"'),
    "explain": "The lines run from the smallest number to the biggest: 10, 20, 30."},
   {"type": "fill", "ask": "Complete the program. It shows the word Score, then the answer to 40+60.", "code": L('10 PRINT [["Score"]]', "20 PRINT [[40+60]]"), "extra": ["Score", '"40+60"'],
    "explain": "The word needs quote marks. The sum has none, so BASIC shows 100."},
   {"type": "code", "project": True, "title": "Project: My title card",
    "html": "<p>1980s games opened with a title on the screen. Make one for a game of your own.</p><ol>"
            "<li>Line 10 is a <strong>note</strong> with the name of your game.</li><li>Line 20 <strong>clears the screen</strong>.</li>"
            "<li>Show <strong>two rows of stars</strong>, one at the top and one at the bottom, such as <code>PRINT \"********\"</code></li>"
            "<li>Between them, show the <strong>name of your game</strong>.</li><li>Then show who made it, starting with <strong>by</strong>, such as <code>PRINT \"by Mia\"</code>. Use a first name or a made-up name.</li>"
            "<li>Let BASIC work out the year: <code>PRINT 1980+2</code></li></ol>",
    "image": img("title-card-plan"), "starter": L("10 REM My title card"),
    "hint": "You need seven lines: REM, CLS, stars, the name of the game, by and your name, 1980+2, then stars again. Number them 10 to 70.",
    "checks": [line(10, r"^REM\s+\S", "Job 1: Line 10 is a note", "Start line 10 with REM, then the name of your game."), line(20, r"^CLS\s*$", "Job 2: Line 20 clears the screen", "Line 20 should be CLS."),
               code(r"PRINT\s*\"[^\"]*\*{5}", "Job 3: Has two rows of stars", "Use PRINT with at least five stars in quote marks, on two different lines.", 2),
               {"type": "output_lines", "min": 5, "label": "Job 4: Shows at least five rows, with the name of the game", "fail": "The screen should have stars, a name, by, the year and stars again."},
               code(r"PRINT\s*\"\s*by\s+\w", "Job 5: Says who made it", "Add a line such as PRINT \"by Mia\"."),
               code(r"PRINT\s*1980\s*\+\s*2", "Job 6: Works out the year", "Add PRINT 1980+2, with no quote marks."),
               has("1982", "Job 6: Shows 1982", "The year is not on the screen yet."), VALID],
    "solution": L("10 REM Moon Race", "20 CLS", '30 PRINT "****************"', '40 PRINT "   MOON RACE"', '50 PRINT "   by Mia"', "60 PRINT 1980+2", '70 PRINT "****************"')},
  ]},
]


def save(number, data):
    """Writes section-N.json, after checking line lengths (30 characters fit a phone) and the letters of the right answers."""
    for les in data:
        for n, st in enumerate(les["steps"], 1):
            for key in ("code", "starter", "solution"):
                for row in st.get(key) or []:
                    if len(row.replace("[[", "").replace("]]", "")) > 31:
                        print("LONG", les["id"], n, key, repr(row))
        letters = ["ABCD"[s["pos"]] for s in les["steps"] if "pos" in s]
        if any(a == b == c for a, b, c in zip(letters, letters[1:], letters[2:])):
            print("THREE IN A ROW", les["id"], letters)
    (BC / f"section-{number}.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"section {number}: {len(data)} lessons, {sum(s['type'] == 'code' for l in data for s in l['steps'])} tasks, "
          f"{sum(len(s.get('terms', [])) for l in data for s in l['steps'])} key words, answers",
          "".join("ABCD"[s["pos"]] for l in data for s in l["steps"] if "pos" in s))


if __name__ == "__main__":
    save(1, lessons)
