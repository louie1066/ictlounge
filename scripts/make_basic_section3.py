"""Builds content/basic-course/section-3.json (Code Like It's 1982, Section 3 Repeat, Colour and Sound). Run: python3 scripts/make_basic_section3.py
Diagrams: section_3() in scripts/make_basic_diagrams.py. Notes: scripts/make_basic_notes3.py reuses T3, ALT3 and REM3.
Key word cards and Remember sentences were approved by Mark on 24 Dec 2026 (claude/basic-course-section3-proposal.md).
Many programs here never end (GO TO). Submit runs 30 seconds of the program's own time at once, then checks the screen."""
import make_basic_section1 as s1
from make_basic_section1 import L, has, line, code, order, VALID, quiz, true_false, save, img
from make_basic_section2 import again, shows, hides

ALT3 = {
    "go-to-loop": "The program 10 PRINT \"Hi\", 20 GO TO 10. An arrow goes from line 20 back to line 10. The screen fills with Hi, row after row.",
    "jump-to-the-right-line": "Two programs that differ only in line 40. With 40 GO TO 20, line 10 runs once, so the screen shows 1, 2, 3 and so on. With 40 GO TO 10, line 10 sets n back to 1 each time, so the screen shows 1, 1, 1.",
    "go-to-and-while": "The same loop twice. In BASIC: 10 PRINT \"Hi\", 20 GO TO 10. In Python: while True, then print Hi, moved in under it. Both show Hi again and again.",
    "counter-steps": "What happens in each turn of the loop. t is 1: shows Try 1, t becomes 2, jump back. t is 2: shows Try 2, t becomes 3, jump back. t is 3: shows Try 3, t becomes 4. 4 is not less than 4, so BASIC goes on and shows End.",
    "guess-shorter": "Two versions of Guess my number. The old one has 18 lines: guess 1, guess 2 and guess 3 each have their own lines. The new one has 13 lines: one set of guess lines, a counter and a jump back.",
    "for-next-flow": "FOR n=1 TO 5 sets n to 1. The lines in the middle run. NEXT n adds 1 and goes back while n is 5 or less. After 5, BASIC goes on to the line after NEXT.",
    "counter-or-for": "Two programs that show 1, 2, 3. With GO TO you need four lines: set the counter, show it, add 1, jump back. With FOR and NEXT you need three lines, because FOR and NEXT do the counting.",
    "step-hops": "Two number lines from 0 to 10. With no STEP, the counter visits every number from 0 to 10. With STEP 2, it hops to 0, 2, 4, 6, 8 and 10.",
    "count-down": "The program FOR n=3 TO 0 STEP -1, PRINT n, NEXT n, PRINT \"Lift off!\". A rocket stands beside a screen that shows 3, 2, 1, 0 and Lift off!",
    "step-stops": "A number line for FOR n=0 TO 10 STEP 3. The counter visits 0, 3, 6 and 9. The next number is 12. It is past 10, so the loop ends.",
    "colour-numbers": "The eight colours and their numbers: 0 black, 1 blue, 2 red, 3 magenta, 4 green, 5 cyan, 6 yellow, 7 white.",
    "screen-colours": "A TV screen with three labels. BORDER is the edge round the screen, here red. PAPER is the colour behind the text, here blue. INK is the colour of the text, here yellow.",
    "paper-and-cls": "Two screens after PAPER 1. Without CLS, only the squares behind the new text are blue. With CLS after PAPER, the whole screen is blue.",
    "rows-and-columns": "The screen as a grid. Columns go across from 0 to 31. Rows go down from 0 to 21. The text Hi starts at row 10, column 5, for PRINT AT 10,5;\"Hi\".",
    "centre-the-text": "How to put GAME OVER in the middle of a row. 1, count the letters and spaces: 9. 2, take 9 from 32: 23 squares are left. 3, halve it: 11 and a half, so start at column 11.",
    "random-place": "INT (RND*22) gives a row from 0 to 21, and INT (RND*32) gives a column from 0 to 31. No +1 is needed, because rows and columns start at 0. Beside it, a black screen with stars in random places.",
    "beep-parts": "The parts of BEEP 0.5,12. The first number, 0.5, is how long the note lasts, in seconds. The second number, 12, is how high the note is.",
    "note-numbers": "Piano keys with the BEEP number of each note. The white keys: C is 0, D is 2, E is 4, F is 5, G is 7, A is 9, B is 11 and the next C is 12. The black keys are 1, 3, 6, 8 and 10.",
    "pause-times": "Three bars for PAUSE. PAUSE 25 waits half a second, PAUSE 50 waits one second and PAUSE 100 waits two seconds.",
    "move-the-text": "Three pictures of a moving ship drawn with the text space, equals, greater than. Each time it is printed one column further right. The space at the start covers the old = sign. Without the space, a trail of = signs stays behind.",
    "title-screen-plan": "The plan for the title screen. 1, set the colours. 2, draw 40 stars in random places. 3, slide in the name with rising notes. 4, change the colour of GET READY again and again.",
}
s1.ALT.update(ALT3)   # img() looks here

T3 = {
    "GO TO": {"word": "GO TO", "say": "Jumps to the line with that number.", "eg": "20 GO TO 10", "mark": "GO TO"},
    "Loop": {"word": "Loop", "say": "Lines that the computer runs again and again.", "eg": '10 PRINT "Hi"\n20 GO TO 10'},
    "Counter": {"word": "Counter", "say": "A variable that counts how many times something happens.", "eg": "LET t=t+1", "mark": "t"},
    "FOR...NEXT": {"word": "FOR...NEXT", "say": "Repeats the lines between FOR and NEXT, and counts each time.", "eg": "FOR n=1 TO 5\nNEXT n", "mark": ["FOR", "NEXT"]},
    "STEP": {"word": "STEP", "say": "Sets how much the counter changes each time.", "eg": "FOR n=10 TO 0 STEP -1", "mark": "STEP -1"},
    "INK": {"word": "INK", "say": "Sets the colour of the text.", "eg": "INK 2", "mark": "INK"},
    "PAPER": {"word": "PAPER", "say": "Sets the colour behind the text.", "eg": "PAPER 6", "mark": "PAPER"},
    "BORDER": {"word": "BORDER", "say": "Sets the colour of the edge round the screen.", "eg": "BORDER 1", "mark": "BORDER"},
    "PRINT AT": {"word": "PRINT AT", "say": "Shows text at the row and column you choose.", "eg": 'PRINT AT 10,5;"Hi"', "mark": "PRINT AT"},
    "BEEP": {"word": "BEEP", "say": "Plays a note. The first number is how long, in seconds. The second is how high.", "eg": "BEEP 0.5,12", "mark": "BEEP"},
    "PAUSE": {"word": "PAUSE", "say": "Makes the program wait. PAUSE 50 waits one second.", "eg": "PAUSE 50", "mark": "PAUSE"},
}

REM3 = {
    1: ["<code>GO TO</code> jumps to a line number.", "A <code>GO TO</code> that jumps back makes a loop.", "Press <strong>Stop</strong> to end a loop that never ends."],
    2: ["Set the counter to 1 before the loop.", "Add 1 to the counter each time.", "<code>IF t&lt;4 THEN GO TO 60</code> jumps back only while <code>t</code> is less than 4."],
    3: ["<code>FOR</code> sets the first and last number. <code>NEXT</code> goes back for the next one.", "Use the same letter after <code>FOR</code> and <code>NEXT</code>.", "Use <code>FOR...NEXT</code> when you know how many times to repeat."],
    4: ["Without <code>STEP</code>, the counter goes up by 1.", "To count down, use a minus number, such as <code>STEP -1</code>."],
    5: ["Colours have numbers from 0 (black) to 7 (white).", "Use <code>CLS</code> after <code>PAPER</code> to colour the whole screen.", "<code>INK</code> and <code>PAPER</code> must be different, or you cannot see the text."],
    6: ["The row comes first, then the column.", "Rows go from 0 to 21. Columns go from 0 to 31.", "Put <code>;</code> before the text."],
    7: ["<code>BEEP 1,0</code> plays middle C for one second.", "A bigger second number gives a higher note.", "<code>PAUSE 50</code> waits one second, and <code>PAUSE 25</code> waits half a second."],
}


def endless(yes, label, fail):
    return {"type": "endless", "yes": yes, "label": label, "fail": fail}


def colour(part, n, label, fail, text=None):
    return {"type": "colour", "part": part, "n": n, "label": label, "fail": fail, **({"text": text} if text else {})}


def at(row, col, text, label, fail):
    return {"type": "at", "row": row, "col": col, "text": text, "label": label, "fail": fail}


def notes(items, label, fail):
    return {"type": "notes", "list": items, "min": len(items), "label": label, "fail": fail}


GUESS_NEW = L("10 REM Guess my number", "20 CLS", "30 LET n=INT (RND*10)+1", "40 LET t=1", '50 PRINT "I chose 1 to 10."', '60 INPUT "Guess? ";g', '70 IF g=n THEN PRINT "Yes!"', "80 IF g=n THEN STOP",
              '90 IF g<n THEN PRINT "Too low"', '100 IF g>n THEN PRINT "Too high"', "110 LET t=t+1", "120 IF t<4 THEN GO TO 60", '130 PRINT "It was ";n')
TITLE = L("10 REM Title screen", "20 BORDER 1", "30 PAPER 0", "40 INK 7", "50 CLS", "60 FOR n=1 TO 40", "70 LET r=INT (RND*22)", "80 LET c=INT (RND*32)", '90 PRINT AT r,c;"."', "100 NEXT n", "110 INK 6", "120 FOR c=0 TO 10",
          '130 PRINT AT 8,c;" STAR RESCUE"', "140 BEEP 0.1,c", "150 NEXT c", "160 FOR i=2 TO 7", "170 INK i", '180 PRINT AT 14,11;"GET READY"', "190 PAUSE 25", "200 NEXT i", "210 GO TO 160")


def only(rows, *numbers):
    """The lines with these numbers: what a task gives the learner."""
    return [r for r in rows if int(r.split()[0]) in numbers]


lessons = [
 # ---------------------------------------------------------------- 1
 {"id": "jump-back", "title": "Jump Back",
  "summary": "Make lines run again and again with GO TO, and stop a loop that never ends.",
  "steps": [
   {"type": "learn", "title": "Jump to another line",
    "html": "<p>BASIC follows your lines from top to bottom. <code>GO TO</code> changes that.</p><!--term--><p>If the jump goes <strong>back</strong>, the same lines run again.</p><!--term-->",
    "terms": [T3["GO TO"], T3["Loop"]], "image": img("go-to-loop"), "code": L('10 PRINT "Hi"', "20 GO TO 10"),
    "after": "<ul><li>Run it. Line 20 always jumps back, so the program never ends.</li><li>Press <strong>Stop</strong> under the screen to end it.</li><li>Change Hi to your name and run it again.</li></ul>",
    "cheat": [{"code": "20 GO TO 10", "say": "Jumps to line 10."}]},
   {"type": "learn", "title": "Jump to the right line",
    "html": "<p>This program counts up for ever. Line 30 adds 1 to <code>n</code>, then line 40 jumps back to show it.</p><p>Line 40 must jump to line <strong>20</strong>. Line 10 sets <code>n</code> to 1, so it should run only once.</p>",
    "image": img("jump-to-the-right-line"), "code": L("10 LET n=1", "20 PRINT n", "30 LET n=n+1", "40 GO TO 20"),
    "after": "<ul><li>Run it, then press <strong>Stop</strong>. How far did it count?</li><li>Change line 40 to <code>GO TO 10</code> and run it again. What goes wrong?</li></ul>"},
   {"type": "learn", "title": "Then and now",
    "html": "<p>In 1982, many BASIC programs used <code>GO TO</code>. Today, most programmers avoid it. Jumps can go anywhere, so a long program becomes hard to follow.</p>"
            "<p>Newer languages make loops in other ways. In Python, <code>while True:</code> repeats the lines that are moved in under it.</p>",
    "image": img("go-to-and-while"), "after": "<ul><li>The idea is the same: a loop repeats some lines.</li><li>In this course you use <code>GO TO</code>, just as people did in 1982.</li></ul>", "remember": REM3[1]},
   quiz("What does GO TO 50 do?", ["Jumps to line 50", "Shows the number 50", "Runs the program 50 times", "Waits 50 seconds"], 1, "The number after GO TO is a line number. BASIC goes on from line 50."),
   quiz("What will this program show?", ["A, then C", "A, then B, then C", "A again and again", "Only A"], 2, "Line 20 jumps forward to line 40, so line 30 never runs. A jump can go forward as well as back.", predict=True,
        code=L('10 PRINT "A"', "20 GO TO 40", '30 PRINT "B"', '40 PRINT "C"')),
   true_false("A program with a loop always ends by itself.", False, "False. When GO TO always jumps back, the program runs until you press Stop."),
   {"type": "fill", "ask": "Complete the program. It counts 10, 20, 30 and so on, for ever.", "code": L("10 LET n=[[10]]", "20 PRINT n", "30 LET n=[[n+10]]", "40 [[GO TO]] [[20]]"), "extra": ["n+1", "STOP"],
    "explain": "n starts at 10 and grows by 10 each time. GO TO 20 jumps back to the line that shows it."},
   {"type": "code", "title": "Spot the bug: stuck on 1",
    "html": "<p>This program should count the stars: 1, 2, 3 and so on. But it shows <strong>Star 1</strong> again and again. Run it, press <strong>Stop</strong>, then fix <strong>one</strong> line.</p>",
    "starter": L("10 LET s=1", '20 PRINT "Star ";s', "30 LET s=s+1", "40 GO TO 10"), "hint": "Which line sets s back to 1? The loop should not run that line again.",
    "checks": [line(40, r"^GO\s*TO\s*20\s*$", "Line 40 jumps to the right line", "Line 40 should jump to the line that shows the star."), {"type": "output_lacks", "text": "Star 1 Star 1", "label": "Does not stay on Star 1", "fail": "The screen still shows Star 1 again and again."},
               endless(True, "Goes on until you press Stop", "The program should not end. Keep the GO TO in line 40."), VALID],
    "solution": L("10 LET s=1", '20 PRINT "Star ";s', "30 LET s=s+1", "40 GO TO 20")},
   {"type": "code", "title": "Your turn: points for ever",
    "html": "<p>Write a program that gives the player more and more points:</p><ol><li>Line 10 puts <strong>100</strong> in the variable <code>p</code>.</li><li>Line 20 shows <strong>Points: </strong> and the value of <code>p</code>.</li>"
            "<li>Line 30 adds <strong>50</strong> to <code>p</code>.</li><li>Line 40 jumps back to line 20.</li></ol><p>Remember: press <strong>Stop</strong> to end it.</p>",
    "starter": L("10 LET p=100", "20 "), "hint": "Line 30 is like LET n=n+1, but it adds 50. Line 40 starts with GO TO.",
    "checks": [line(10, r"^LET\s+p\s*=\s*100\s*$", "Line 10 puts 100 in p", "Line 10 should be LET p=100."), line(20, r"^PRINT\s*\"\s*points.*\"\s*;\s*p\s*$", "Line 20 shows the points", "Line 20 needs PRINT, the text Points: in quote marks, a semicolon, then p."),
               line(30, r"^LET\s+p\s*=\s*(p\s*\+\s*50|50\s*\+\s*p)\s*$", "Line 30 adds 50", "Line 30 should be LET p=p+50."), line(40, r"^GO\s*TO\s*20\s*$", "Line 40 jumps back to line 20", "Line 40 should be GO TO 20."),
               endless(True, "Goes on until you press Stop", "The program should not end by itself."), VALID],
    "solution": L("10 LET p=100", '20 PRINT "Points: ";p', "30 LET p=p+50", "40 GO TO 20")},
  ]},
 # ---------------------------------------------------------------- 2
 {"id": "shorter-guessing-game", "title": "A Shorter Guess my number",
  "summary": "Count the turns of a loop, jump back only when you need to, and make your guessing game shorter.",
  "steps": [
   {"type": "learn", "title": "Count the turns",
    "html": "<p>Most loops should end. For that, the program must know how many times it has gone round.</p><!--term--><p>Here, <code>t</code> counts the tries. Line 40 jumps back only when its condition is true.</p>",
    "terms": [T3["Counter"]], "code": L("10 LET t=1", '20 PRINT "Try ";t', "30 LET t=t+1", "40 IF t<4 THEN GO TO 20", '50 PRINT "End"'),
    "after": "<ul><li>Run it. It shows three tries, then End.</li><li>Change the 4 to a bigger number and run it again.</li><li>Write <code>THEN GO TO 20</code> in full. BASIC needs a command after <code>THEN</code>.</li></ul>",
    "cheat": [{"code": "LET t=t+1", "say": "Adds 1 to the counter t."}, {"code": "IF t<4 THEN GO TO 20", "say": "Jumps to line 20 only when t is less than 4."}]},
   {"type": "learn", "title": "Follow the counter",
    "html": "<p>Read one row of the picture at a time. Each row is one turn of the loop.</p><p>Line 30 adds 1 <strong>before</strong> line 40 checks. So after try 3, <code>t</code> is already 4, and the loop ends.</p>",
    "image": img("counter-steps"), "after": "<ul><li>The loop has three turns, but the number in line 40 is 4.</li><li>For 5 turns, use <code>t&lt;6</code>.</li></ul>"},
   {"type": "learn", "title": "Write the guess lines once",
    "html": "<p>In Section 2, Guess my number had separate lines for guess 1, guess 2 and guess 3. They did the same job three times.</p>"
            "<p>With a loop, you write those lines <strong>once</strong>. A counter makes sure that the player has only three guesses.</p>",
    "image": img("guess-shorter"), "after": "<ul><li>The new game has 13 lines. The old one had 18.</li><li>Do you want 10 guesses? In the new game, you change one number.</li></ul>", "remember": REM3[2]},
   quiz("What will this program show?", ["1, then 2", "1, then 2, then 3", "Only 1", "1 again and again"], 3, "After showing 1, t becomes 2, and 2<3 is true, so BASIC jumps back. After showing 2, t becomes 3, and 3<3 is false.", predict=True,
        code=L("10 LET t=1", "20 PRINT t", "30 LET t=t+1", "40 IF t<3 THEN GO TO 20")),
   quiz("Where should you set the counter to 1?", ["Before the loop", "Inside the loop", "After the loop", "On the last line"], 0, "If the line is inside the loop, the counter goes back to 1 each time, and the loop never ends."),
   true_false("If you forget LET t=t+1, the loop never ends.", True, "True. t stays 1, so t<4 is always true, and BASIC always jumps back."),
   {"type": "fill", "ask": "Complete the program. It shows Go! five times.", "code": L("10 LET t=[[1]]", '20 PRINT "Go!"', "30 LET t=[[t+1]]", "40 IF t<[[6]] THEN [[GO TO]] 20"), "extra": ["STOP", "t"],
    "explain": "t starts at 1 and grows by 1. After five turns t is 6, and 6<6 is false, so the loop ends."},
   {"type": "code", "title": "Spot the bug: knock, knock, knock, knock...",
    "html": "<p>This program should show <strong>Knock!</strong> three times, then <strong>Come in</strong>. But it never stops! Run it, press <strong>Stop</strong>, then add the missing line.</p>",
    "starter": L("10 LET t=1", '20 PRINT "Knock!"', "40 IF t<4 THEN GO TO 20", '50 PRINT "Come in"'), "hint": "The counter t never changes. Which line adds 1 to t? Give it the number 30.",
    "checks": [code(r"^\s*\d+\s*LET\s+t\s*=\s*(t\s*\+\s*1|1\s*\+\s*t)\s*$", "Adds 1 to the counter", "Add line 30: LET t=t+1."), endless(False, "Ends by itself", "The loop still never ends."),
               order(["Knock", "Knock", "Knock", "Come in"], "Shows Knock! three times, then Come in", "The screen should show Knock! three times, then Come in."),
               {"type": "output_lacks", "text": "Knock Knock Knock Knock", "label": "Does not knock four times", "fail": "There are too many knocks. Keep t<4 in line 40."}, VALID],
    "solution": L("10 LET t=1", '20 PRINT "Knock!"', "30 LET t=t+1", "40 IF t<4 THEN GO TO 20", '50 PRINT "Come in"')},
   {"type": "code", "title": "Your turn: the shorter game",
    "html": "<p>Here is Guess my number with the guess lines written once. Now the player has only <strong>one</strong> guess. Add four lines:</p><ol><li>Line 40 puts <strong>1</strong> in the counter <code>t</code>.</li><li>Line 110 adds <strong>1</strong> to <code>t</code>.</li>"
            "<li>Line 120: if <code>t</code> is less than <strong>4</strong>, go to line <strong>60</strong>.</li><li>Line 130 shows <strong>It was </strong> and the number <code>n</code>.</li></ol><p>Then play it!</p>",
    "starter": only(GUESS_NEW, 10, 20, 30, 50, 60, 70, 80, 90, 100), "inputs": ["3", "9", "7"], "seed": 524, "hint": "Look at the first program in this lesson. It has the same three counter lines. You can type new lines at the bottom, because BASIC sorts them by number.",
    "checks": [line(40, r"^LET\s+t\s*=\s*1\s*$", "Line 40 starts the counter", "Line 40 should be LET t=1."), line(110, r"^LET\s+t\s*=\s*(t\s*\+\s*1|1\s*\+\s*t)\s*$", "Line 110 adds 1 to the counter", "Line 110 should be LET t=t+1."),
               line(120, r"^IF\b.*\bTHEN\s+GO\s*TO\s*60\s*$", "Line 120 jumps back to line 60", "Line 120 needs IF, the condition t<4, then THEN GO TO 60."),
               order(["Too low", "Too high", "Yes"], "When the number is 7: guesses 3, 9 and 7 show Too low, Too high, Yes!", "The player needs three guesses. Check lines 110 and 120."),
               again("When the number is 7: a first guess of 7 wins and stops", "A right first guess should show Yes! and then stop. Keep lines 70 and 80 as they were.", [shows("Yes"), hides("Too"), hides("It was")], ["7"], 524),
               again("Three wrong guesses show the number, with no fourth guess", "After guesses 1, 2 and 9, the screen should show It was 7. Check lines 120 and 130.", [shows("It was 7"), hides("Yes")], ["1", "2", "9", "7"], 524), VALID],
    "solution": GUESS_NEW},
  ]},
 # ---------------------------------------------------------------- 3
 {"id": "counting-loops", "title": "Counting Loops",
  "summary": "Repeat lines a set number of times with FOR and NEXT, and use the counter inside the loop.",
  "steps": [
   {"type": "learn", "title": "Let BASIC count",
    "html": "<p>Many loops count: 5 lives, 10 meteors, 40 stars. BASIC has two commands that do the counting for you.</p><!--term--><p>The letter after <code>FOR</code> is the counter. It is a variable with a name of one letter.</p>",
    "terms": [T3["FOR...NEXT"]], "image": img("for-next-flow"), "code": L("10 FOR n=1 TO 5", "20 PRINT n", "30 NEXT n", '40 PRINT "Done"'),
    "after": "<ul><li>The screen shows 1, 2, 3, 4, 5, then Done.</li><li>Line 40 is after <code>NEXT</code>, so it runs only once.</li><li>Change the 5 to 12 and run it again.</li></ul>",
    "cheat": [{"code": "FOR n=1 TO 5", "say": "Starts a loop. n counts from 1 to 5."}, {"code": "NEXT n", "say": "Goes back to FOR for the next number."}]},
   {"type": "learn", "title": "Shorter than GO TO",
    "html": "<p>Both programs in the picture show 1, 2, 3. With <code>FOR</code> and <code>NEXT</code>, you do not write the line that adds 1, and you do not write the jump.</p><p>So which one should you choose?</p>"
            "<ul><li><strong>FOR...NEXT:</strong> you know how many times to repeat.</li><li><strong>IF and GO TO:</strong> the loop ends when something happens, such as a right answer.</li></ul>",
    "image": img("counter-or-for")},
   {"type": "learn", "title": "Use the counter",
    "html": "<p>The counter is a variable, so you can use it in sums and in <code>PRINT</code>.</p><p>This program shows the 7 times table. Three lines make ten rows.</p>",
    "code": L("10 FOR n=1 TO 10", '20 PRINT n;" x 7 = ";n*7', "30 NEXT n"),
    "after": "<ul><li><code>n</code> is 1, then 2, then 3, up to 10.</li><li>Change <strong>both</strong> 7s to make a different table.</li></ul>", "remember": REM3[3]},
   quiz("What will this program show?", ["Go three times", "Go four times", "Go twice", "2, 3, 4"], 1, "n is 2, then 3, then 4. That is three turns, and each one shows Go.", predict=True, code=L("10 FOR n=2 TO 4", '20 PRINT "Go"', "30 NEXT n")),
   quiz("Which line starts a loop with 8 turns?", ["FOR n=1 TO 8", "FOR n=0 TO 8", "NEXT n=8", "FOR 1 TO 8"], 3, "1 to 8 is eight numbers. 0 to 8 is nine numbers, because 0 counts too."),
   true_false("A line after NEXT runs when the loop has ended.", True, "True. Only the lines between FOR and NEXT repeat."),
   {"type": "fill", "ask": "Complete the program. It shows Level 1 to Level 6.", "code": L("10 [[FOR]] v=1 [[TO]] 6", '20 PRINT "Level ";[[v]]', "30 [[NEXT]] v"), "extra": ["GO TO", "n"],
    "explain": "FOR and TO set the numbers, v is the counter, and NEXT v goes back for the next number."},
   {"type": "code", "title": "Spot the bug: the wrong letter",
    "html": "<p>This program should show the numbers 1 to 3. Run it, read the yellow box, then fix line 30.</p>",
    "starter": L("10 FOR n=1 TO 3", "20 PRINT n", "30 NEXT m"), "hint": "Look at the letter after FOR and the letter after NEXT.",
    "checks": [line(30, r"^NEXT\s+n\s*$", "Line 30 uses the right letter", "FOR uses n, so NEXT must use n too."), order(["1", "2", "3"], "Shows 1, 2 and 3", "The screen should show 1, then 2, then 3."), VALID],
    "solution": L("10 FOR n=1 TO 3", "20 PRINT n", "30 NEXT n")},
   {"type": "code", "title": "Your turn: any times table",
    "html": "<p>Write a program that shows any times table:</p><ol><li>Line 10 asks <strong>Table? </strong> and keeps the number in <code>t</code>.</li><li>Line 20 starts a loop. The counter <code>n</code> goes from <strong>1 to 12</strong>.</li>"
            "<li>Line 30 shows <code>n*t</code>.</li><li>Line 40 ends the loop.</li></ol>",
    "starter": L('10 INPUT "Table? ";t', "20 "), "inputs": ["5"], "hint": "Line 20 is like FOR n=1 TO 5, with a different last number. Line 40 needs NEXT and the same letter.",
    "checks": [line(20, r"^FOR\s+n\s*=\s*1\s+TO\s+12\s*$", "Line 20 starts the loop", "Line 20 should be FOR n=1 TO 12."), line(40, r"^NEXT\s+n\s*$", "Line 40 ends the loop", "Line 40 should be NEXT n."),
               has("5 10 15 20 25 30 35 40 45 50 55 60", "Shows the 5 times table", "For table 5, the screen should show 5, 10, 15 and so on, up to 60, each on a new row."),
               again("Works with another table: 9", "For table 9, the screen should show 9, 18, 27 and so on, up to 108.", [shows("9 18 27 36 45 54 63 72 81 90 99 108")], ["9"]), VALID],
    "solution": L('10 INPUT "Table? ";t', "20 FOR n=1 TO 12", "30 PRINT n*t", "40 NEXT n")},
  ]},
 # ---------------------------------------------------------------- 4
 {"id": "count-in-steps", "title": "Count in Steps",
  "summary": "Count in twos, fives or tens with STEP, and count down to a rocket launch.",
  "steps": [
   {"type": "learn", "title": "Bigger steps",
    "html": "<p>You can count 1, 2, 3. You can also count 5, 10, 15.</p><!--term--><p>Put <code>STEP</code> at the end of the <code>FOR</code> line.</p>",
    "terms": [T3["STEP"]], "image": img("step-hops"), "code": L("10 FOR n=0 TO 20 STEP 5", "20 PRINT n", "30 NEXT n"),
    "after": "<ul><li>The screen shows 0, 5, 10, 15 and 20.</li><li>Change <code>STEP 5</code> to <code>STEP 2</code>. What do you see?</li></ul>",
    "cheat": [{"code": "FOR n=0 TO 20 STEP 5", "say": "n counts 0, 5, 10, 15, 20."}]},
   {"type": "learn", "title": "Count down",
    "html": "<p>A rocket launch counts <strong>down</strong>. Start with the bigger number, and use a minus number after <code>STEP</code>.</p><p>With <code>STEP -1</code>, the counter gets 1 smaller each time.</p>",
    "image": img("count-down"), "code": L("10 FOR n=10 TO 0 STEP -1", "20 PRINT n", "30 NEXT n", '40 PRINT "Lift off!"'),
    "after": "<ul><li>Delete <code>STEP -1</code> and run it again. Only Lift off! shows.</li><li>That is because BASIC cannot count up from 10 to 0, so it skips the loop.</li></ul>",
    "cheat": [{"code": "FOR n=10 TO 0 STEP -1", "say": "n counts down from 10 to 0."}]},
   {"type": "learn", "title": "Where does it stop?",
    "html": "<p>Sometimes the steps do not land on the last number. Then the counter stops before it. It never goes past.</p><p>In the picture, the last number is 10. After 9, the next number is 12. That is too big, so the loop ends.</p>",
    "image": img("step-stops"), "code": L("10 FOR n=0 TO 10 STEP 3", "20 PRINT n", "30 NEXT n"), "after": "<ul><li>The screen shows 0, 3, 6 and 9, but not 10.</li></ul>", "remember": REM3[4]},
   quiz("What will this program show?", ["1, 4, 7", "1, 3, 5, 7", "1, 4, 7, 8", "3, 6"], 0, "n starts at 1 and grows by 3: 1, 4, 7. The next number is 10, which is more than 8.", predict=True, code=L("10 FOR n=1 TO 8 STEP 3", "20 PRINT n", "30 NEXT n")),
   quiz("Which line counts 20, 15, 10, 5, 0?", ["FOR n=20 TO 0 STEP -5", "FOR n=20 TO 0 STEP 5", "FOR n=0 TO 20 STEP -5", "FOR n=20 TO 0"], 2, "The counter starts at 20 and gets 5 smaller each time, so the step is -5."),
   true_false("FOR n=5 TO 1, with no STEP, counts down.", False, "False. Without STEP, BASIC counts up by 1. It cannot go up from 5 to 1, so it skips the loop."),
   {"type": "fill", "ask": "Complete the program. It shows 100, 90, 80 and so on, down to 0.", "code": L("10 FOR n=[[100]] TO [[0]] [[STEP]] [[-10]]", "20 PRINT n", "30 NEXT n"), "extra": ["10", "NEXT"],
    "explain": "Start with the bigger number. STEP -10 takes 10 away each time."},
   {"type": "code", "title": "Spot the bug: no countdown",
    "html": "<p>This program should show 5, 4, 3, 2, 1, then <strong>Go!</strong> But it shows only Go! Fix line 10.</p>", "starter": L("10 FOR n=5 TO 1", "20 PRINT n", "30 NEXT n", '40 PRINT "Go!"'),
    "hint": "Without STEP, BASIC counts up. What must you add to count down by 1?",
    "checks": [line(10, r"\bSTEP\s+-\s*1\s*$", "Line 10 counts down", "Add a STEP with a minus number to the end of line 10."), has("5 4 3 2 1 Go", "Shows 5, 4, 3, 2, 1, Go!", "The screen should show 5, 4, 3, 2, 1, then Go!"), VALID],
    "solution": L("10 FOR n=5 TO 1 STEP -1", "20 PRINT n", "30 NEXT n", '40 PRINT "Go!"')},
   {"type": "code", "title": "Your turn: the fuel gauge",
    "html": "<p>Show how a ship uses its fuel:</p><ol><li>Line 10 starts a loop. The counter <code>f</code> goes from <strong>100</strong> down to <strong>0</strong>, in steps of <strong>20</strong>.</li><li>Line 20 shows <strong>Fuel: </strong> and <code>f</code>.</li>"
            "<li>Line 30 ends the loop.</li><li>Line 40 shows <strong>Empty!</strong></li></ol>",
    "starter": L("10 FOR f="), "hint": "To go down in steps of 20, use STEP -20.",
    "checks": [line(10, r"^FOR\s+f\s*=\s*100\s+TO\s+0\s+STEP\s+-\s*20\s*$", "Line 10 counts down in twenties", "Line 10 should be FOR f=100 TO 0 STEP -20."), line(30, r"^NEXT\s+f\s*$", "Line 30 ends the loop", "Line 30 should be NEXT f."),
               order(["Fuel: 100", "Fuel: 80", "Fuel: 60", "Fuel: 40", "Fuel: 20", "Fuel: 0", "Empty"], "Shows the fuel, then Empty!", "The screen should show Fuel: 100, Fuel: 80 and so on, down to Fuel: 0. Then it should show Empty!"),
               {"type": "output_lacks", "text": "Empty Fuel", "label": "Shows Empty! only at the end", "fail": "Empty! should show once, after the loop. Put it after NEXT f."}, VALID],
    "solution": L("10 FOR f=100 TO 0 STEP -20", '20 PRINT "Fuel: ";f', "30 NEXT f", '40 PRINT "Empty!"')},
  ]},
 # ---------------------------------------------------------------- 5
 {"id": "colours", "title": "Colours",
  "summary": "Change the colour of the text, the screen and its edge with INK, PAPER and BORDER.",
  "steps": [
   {"type": "learn", "title": "Eight colours",
    "html": "<p>In BASIC, you choose a colour by its number. There are eight, from 0 to 7.</p><p>Here is an easy way to remember two commands: you write with <strong>ink</strong> on <strong>paper</strong>.</p><!--term--><!--term-->",
    "terms": [T3["INK"], T3["PAPER"]], "image": img("colour-numbers"), "code": L("10 PAPER 1", "20 INK 6", "30 CLS", '40 PRINT "Yellow on blue"'),
    "after": "<ul><li><code>PAPER 1</code> is blue, and <code>INK 6</code> is yellow.</li><li>Change the two numbers and run it again.</li></ul>",
    "cheat": [{"code": "INK 6", "say": "Makes new text yellow."}, {"code": "PAPER 1", "say": "Makes the colour behind new text blue."}]},
   {"type": "learn", "title": "Colour the whole screen",
    "html": "<p><code>PAPER</code> alone changes only the squares behind <strong>new</strong> text. The rest of the screen stays white.</p><p>Put <code>CLS</code> after <code>PAPER</code>. It clears the screen and fills it with the new colour.</p>",
    "image": img("paper-and-cls"), "code": L("10 PAPER 1", "20 INK 7", '30 PRINT "Hello"'),
    "after": "<ul><li>Run it. Only Hello has blue behind it.</li><li>Add <code>25 CLS</code> and run it again. Now the whole screen is blue.</li></ul>",
    "cheat": [{"code": "10 PAPER 1\n20 CLS", "say": "Makes the whole screen blue."}]},
   {"type": "learn", "title": "The edge of the screen",
    "html": "<p>The ZX Spectrum had a wide edge round the picture. You can colour that too.</p><!--term--><p>The border changes at once. It does not need <code>CLS</code>.</p>",
    "terms": [T3["BORDER"]], "image": img("screen-colours"), "code": L("10 BORDER 2", "20 PAPER 1", "30 INK 6", "40 CLS", '50 PRINT "Red, blue, yellow"'), "cheat": [{"code": "BORDER 2", "say": "Makes the edge of the screen red."}]},
   {"type": "learn", "title": "Colours in a loop",
    "html": "<p>A colour is a number, so a counter can choose it.</p><p>In this program, <code>c</code> goes from 1 to 7. Each turn uses a new ink on black paper.</p>",
    "code": L("10 PAPER 0", "20 CLS", "30 FOR c=1 TO 7", "40 INK c", '50 PRINT "Colour ";c', "60 NEXT c"),
    "after": "<ul><li>The loop starts at 1. Why not at 0? Black text on black paper would not show.</li><li>Dark blue is hard to read on black. Choose colours that are easy to see.</li></ul>", "remember": REM3[5]},
   quiz("What does PAPER 2 do?", ["Makes the colour behind the text red", "Makes the colour of the letters red", "Makes the border round the screen red", "Makes the colour behind the text blue"], 3, "PAPER is behind the text, INK is the text and BORDER is the edge. Number 2 is red."),
   quiz("What colour is the word Hi?", ["Green", "Black", "White", "Red"], 1, "INK sets the colour of the text. INK 4 is green. The paper behind it is black.", predict=True, code=L("10 PAPER 0", "20 INK 4", "30 CLS", '40 PRINT "Hi"')),
   true_false("With INK 1 and PAPER 1, you cannot see the text.", True, "True. Both are blue, so the text has the same colour as the screen behind it."),
   {"type": "fill", "ask": "Complete the program: white text on a whole black screen, with a blue edge.", "code": L("10 [[BORDER]] 1", "20 [[PAPER]] 0", "30 [[INK]] 7", "40 [[CLS]]", '50 PRINT "Night"'), "extra": ["PRINT", "RUN"],
    "explain": "BORDER is the edge, PAPER is behind the text and INK is the text. CLS fills the whole screen with the paper colour."},
   {"type": "code", "title": "Spot the bug: the invisible warning",
    "html": "<p>The screen should show <strong>white</strong> text on <strong>red</strong> paper. Run it. Where is the text? Fix <strong>one</strong> line.</p>", "starter": L("10 PAPER 2", "20 INK 2", "30 CLS", '40 PRINT "Danger!"'),
    "hint": "The text is there, but it has the same colour as the paper. White is number 7.",
    "checks": [colour("ink", 7, "The text is white", "INK should be white. White is number 7.", "Danger!"), colour("paper", 2, "The whole screen is red", "Keep PAPER 2 and CLS, so that the whole screen is red."), VALID],
    "solution": L("10 PAPER 2", "20 INK 7", "30 CLS", '40 PRINT "Danger!"')},
   {"type": "code", "title": "Your turn: deep space",
    "html": "<p>Set the colours for a space game:</p><ol><li>Line 10 makes the edge <strong>blue</strong>.</li><li>Line 20 makes the paper <strong>black</strong>.</li><li>Line 30 makes the text <strong>cyan</strong> (light blue).</li><li>Line 40 clears the screen.</li>"
            "<li>Line 50 shows <strong>Deep space</strong>.</li></ol>",
    "starter": L("10 BORDER "), "hint": "Blue is 1, black is 0 and cyan is 5. Open the Cheat sheet to see the commands.",
    "checks": [colour("border", 1, "The edge is blue", "Line 10 should be BORDER 1."), colour("paper", 0, "The whole screen is black", "Line 20 should be PAPER 0, and line 40 should be CLS."),
               has("Deep space", "Shows Deep space", "Line 50 should show Deep space."), colour("ink", 5, "The text is cyan", "Line 30 should be INK 5.", "Deep space"), VALID],
    "solution": L("10 BORDER 1", "20 PAPER 0", "30 INK 5", "40 CLS", '50 PRINT "Deep space"')},
  ]},
 # ---------------------------------------------------------------- 6
 {"id": "place-text", "title": "Place Text Anywhere",
  "summary": "Put text at any row and column with PRINT AT, and fill the sky with random stars.",
  "steps": [
   {"type": "learn", "title": "Rows and columns",
    "html": "<p>So far, each <code>PRINT</code> goes on the next row. A game needs the score in one corner and the ship at the bottom.</p><p>The screen is a grid of squares. A <strong>row</strong> goes across, and a <strong>column</strong> goes down. Each letter fills one square.</p><!--term-->",
    "terms": [T3["PRINT AT"]], "image": img("rows-and-columns"), "code": L("10 CLS", '20 PRINT AT 10,5;"Hi"', '30 PRINT AT 0,0;"Top left"'),
    "after": "<ul><li>The first number is the row, and the second is the column.</li><li>Both start at 0, so 0,0 is the top left square.</li><li>Change the numbers in line 20 and run it again.</li></ul>",
    "cheat": [{"code": 'PRINT AT 10,5;"Hi"', "say": "Shows Hi at row 10, column 5."}]},
   {"type": "learn", "title": "Put text in the middle",
    "html": "<p>A row has 32 squares. To put a title in the middle:</p><ol><li>Count the letters and spaces.</li><li>Take that number away from 32.</li><li>Halve the answer. That is your column. If it ends in a half, round it down.</li></ol>",
    "image": img("centre-the-text"), "code": L("10 CLS", '20 PRINT AT 10,11;"GAME OVER"')},
   {"type": "learn", "title": "Draw with a loop",
    "html": "<p>You can use variables for the row and the column.</p><p>Here, <code>n</code> is both. The stars go 0,0, then 1,1, then 2,2, so they make a sloping line.</p>",
    "code": L("10 CLS", "20 FOR n=0 TO 21", '30 PRINT AT n,n;"*"', "40 NEXT n"),
    "after": "<ul><li>The loop ends at 21, because that is the last row.</li><li>Change 21 to 22 and run it. BASIC tells you that row 22 is off the screen.</li></ul>"},
   {"type": "learn", "title": "Stars in random places",
    "html": "<p>Random numbers can choose the places. In the dice, you added 1 at the end. Here you do <strong>not</strong>, because rows and columns start at 0.</p>",
    "image": img("random-place"), "code": L("10 CLS", "20 FOR n=1 TO 40", "30 LET r=INT (RND*22)", "40 LET c=INT (RND*32)", '50 PRINT AT r,c;"."', "60 NEXT n"),
    "after": "<ul><li><code>r</code> is a row from 0 to 21, and <code>c</code> is a column from 0 to 31.</li><li>Run it again for a different sky.</li></ul>", "remember": REM3[6],
    "cheat": [{"code": "LET r=INT (RND*22)", "say": "Picks a random row, 0 to 21."}, {"code": "LET c=INT (RND*32)", "say": "Picks a random column, 0 to 31."}]},
   quiz('Where does PRINT AT 0,20;"Lives" start?', ["On the top row, at column 20", "On row 20, at the left", "On the bottom row, at column 20", "In the middle of the screen"], 2, "The row comes first: row 0 is at the top. Then comes the column, 20."),
   quiz("What will the top row show?", ["A at the left, and B at column 3", "A and B side by side", "Only B", "B at the left, and A at column 3"], 0, "Both have row 0. A is at column 0, and B is at column 3.", predict=True, code=L("10 CLS", '20 PRINT AT 0,3;"B"', '30 PRINT AT 0,0;"A"')),
   true_false("PRINT AT 25,5 is on the screen.", False, "False. Rows go from 0 to 21, so row 25 is off the screen. BASIC stops and tells you."),
   {"type": "fill", "ask": "Complete the program. It shows GO at row 12, column 15.", "code": L("10 CLS", '20 PRINT [[AT]] [[12]],15[[;]]"GO"'), "extra": ["TO", "15"],
    "explain": "AT comes after PRINT. The row is first, then a comma and the column. The semicolon goes before the text."},
   {"type": "code", "title": "Spot the bug: off the screen",
    "html": "<p>The score should be on row <strong>2</strong>, at column <strong>24</strong>. Run it, read the yellow box, then fix line 20.</p>", "starter": L("10 CLS", '20 PRINT AT 24,2;"Score"'), "hint": "Which number comes first, the row or the column?",
    "checks": [at(2, 24, "Score", "Score is at row 2, column 24", "Score should start at row 2, column 24. The row comes first."), VALID], "solution": L("10 CLS", '20 PRINT AT 2,24;"Score"')},
   {"type": "code", "title": "Your turn: a game screen",
    "html": "<p>Set out the screen of a game:</p><ol><li>Line 10 clears the screen.</li><li>Line 20 shows <strong>Score 0</strong> at row 0, column 0.</li><li>Line 30 shows <strong>Lives 3</strong> at row 0, column 25.</li>"
            "<li>Line 40 shows <strong>Ready?</strong> in the middle of row 10. Work out the column.</li></ol>",
    "starter": L("10 CLS", "20 "), "hint": "Ready? has 6 characters. Take 6 from 32, then halve the answer.",
    "checks": [at(0, 0, "Score 0", "Score 0 is at the top left", "Line 20 should be PRINT AT 0,0;\"Score 0\"."), at(0, 25, "Lives 3", "Lives 3 is at row 0, column 25", "Line 30 should be PRINT AT 0,25;\"Lives 3\"."),
               at(10, 13, "Ready?", "Ready? is in the middle of row 10", "Ready? has 6 characters. 32-6 is 26, and half of 26 is your column."), VALID],
    "solution": L("10 CLS", '20 PRINT AT 0,0;"Score 0"', '30 PRINT AT 0,25;"Lives 3"', '40 PRINT AT 10,13;"Ready?"')},
  ]},
 # ---------------------------------------------------------------- 7
 {"id": "notes-and-waiting", "title": "Notes and Waiting",
  "summary": "Play notes with BEEP, slow a program down with PAUSE, and make text move across the screen.",
  "steps": [
   {"type": "learn", "title": "Play a note",
    "html": "<p>A game needs sound. The ZX Spectrum of 1982 made simple sounds, and BEEP played one note at a time.</p><!--term--><p>Turn up the sound on your device. If you hear nothing, check that the button under the screen says <strong>Sound on</strong>.</p>",
    "terms": [T3["BEEP"]], "image": img("beep-parts"), "code": L("10 BEEP 0.5,0", "20 BEEP 0.5,12"),
    "after": "<ul><li>Line 10 plays middle C for half a second.</li><li>Line 20 plays a higher note.</li><li>BASIC waits until a note ends. Then it goes to the next line.</li></ul>",
    "cheat": [{"code": "BEEP 0.5,12", "say": "Plays note 12 for half a second."}]},
   {"type": "learn", "title": "Notes have numbers",
    "html": "<p>The picture shows the number of each note on a piano. Middle C is 0. Each number up is one key to the right, white or black.</p><p>Lower notes have minus numbers, such as -5.</p>",
    "image": img("note-numbers"), "code": L("10 FOR n=0 TO 12", "20 BEEP 0.1,n", "30 NEXT n"),
    "after": "<ul><li>The counter chooses the note, so the notes go up one by one.</li><li>To make the notes fall, change line 10 to <code>FOR n=12 TO 0 STEP -1</code>.</li></ul>"},
   {"type": "learn", "title": "Wait a moment",
    "html": "<p>Our BASIC is fast. Often you want the player to have time to read.</p><!--term--><p>The number is in fiftieths of a second, because the ZX Spectrum drew its picture 50 times a second.</p>",
    "terms": [T3["PAUSE"]], "image": img("pause-times"), "code": L("10 FOR n=3 TO 1 STEP -1", "20 PRINT n", "30 PAUSE 50", "40 NEXT n", '50 PRINT "Go!"'),
    "after": "<ul><li>Each number waits for one second.</li><li><code>PAUSE 0</code> is special. It waits until you press a key.</li></ul>", "cheat": [{"code": "PAUSE 50", "say": "Waits one second."}, {"code": "PAUSE 0", "say": "Waits until you press a key."}]},
   {"type": "learn", "title": "Make text move",
    "html": "<p>To move something, show it again one square further on. But the old one must go.</p><p>The trick is a <strong>space</strong> at the start of the text. The space lands on the old first letter and rubs it out.</p>",
    "image": img("move-the-text"), "code": L("10 CLS", "20 FOR c=0 TO 29", '30 PRINT AT 8,c;" =>"', "40 PAUSE 3", "50 NEXT c"),
    "after": "<ul><li>A bigger <code>PAUSE</code> makes the ship slower.</li><li>Delete the space before the = sign and run it again. The ship leaves a trail.</li></ul>", "remember": REM3[7]},
   quiz("What does BEEP 2,7 do?", ["Plays note 7 for 2 seconds", "Plays note 2 for 7 seconds", "Plays 2 notes, 7 times", "Waits 2 seconds, then stops"], 2, "The first number is how long, in seconds. The second is how high."),
   quiz("How long does this program wait?", ["2 seconds", "Half a second", "1 second", "100 seconds"], 1, "PAUSE 50 waits one second, and PAUSE 25 waits half a second. There are four turns, so 4 halves make 2 seconds.", predict=True, code=L("10 FOR n=1 TO 4", "20 PAUSE 25", "30 NEXT n")),
   true_false("BEEP 1,5 is a higher note than BEEP 1,2.", True, "True. The second number is how high the note is, and 5 is bigger than 2."),
   {"type": "fill", "ask": "Complete the program. It plays middle C for 1 second, waits 1 second, then shows Hello.", "code": L("10 [[BEEP]] [[1]],0", "20 [[PAUSE]] [[50]]", '30 PRINT "Hello"'), "extra": ["PRINT", "60"],
    "explain": "BEEP counts in seconds, so 1 is one second. PAUSE counts in fiftieths, so 50 is one second."},
   {"type": "code", "title": "Spot the bug: a very long note",
    "html": "<p>This program should play the high note <strong>12</strong> for <strong>half a second</strong>, then show Ping! Run it, read the yellow box, then fix line 10.</p>", "starter": L("10 BEEP 12,0.5", '20 PRINT "Ping!"'),
    "hint": "How long comes first. How high comes second.",
    "checks": [line(10, r"^BEEP\s+0?\.50?\s*,\s*12\s*$", "Line 10 lasts half a second", "Swap the two numbers: first how long, then how high."), notes([12], "Plays note 12", "The second number should be 12."), has("Ping!", "Shows Ping!", "Line 20 should show Ping!"), VALID],
    "solution": L("10 BEEP 0.5,12", '20 PRINT "Ping!"')},
   {"type": "code", "title": "Your turn: launch!",
    "html": "<p>Write a rocket launch with sound:</p><ol><li>Line 10 starts a loop. The counter <code>n</code> goes from <strong>3</strong> down to <strong>1</strong>.</li><li>Line 20 shows <code>n</code>.</li><li>Line 30 plays note <strong>0</strong> for <strong>0.2</strong> seconds.</li>"
            "<li>Line 40 waits with <strong>PAUSE 40</strong>.</li><li>Line 50 ends the loop.</li><li>Line 60 shows <strong>Lift off!</strong></li><li>Line 70 plays note <strong>12</strong> for <strong>1</strong> second.</li></ol>",
    "starter": L("10 FOR n="), "hint": "To count down, line 10 needs STEP -1. BEEP takes the time first, then the note.",
    "checks": [line(10, r"^FOR\s+n\s*=\s*3\s+TO\s+1\s+STEP\s+-\s*1\s*$", "Line 10 counts down from 3 to 1", "Line 10 should be FOR n=3 TO 1 STEP -1."), has("3 2 1 Lift off", "Shows 3, 2, 1, Lift off!", "The screen should show 3, 2, 1, then Lift off!"),
               notes([0, 0, 0, 12], "Plays three low notes, then a high one", "Line 30 should play note 0 in each turn. Line 70 should play note 12."), {"type": "lasts", "min": 190, "label": "Waits in each turn", "fail": "Check the times: BEEP 0.2,0 in line 30, PAUSE 40 in line 40 and BEEP 1,12 in line 70."}, VALID],
    "solution": L("10 FOR n=3 TO 1 STEP -1", "20 PRINT n", "30 BEEP 0.2,0", "40 PAUSE 40", "50 NEXT n", '60 PRINT "Lift off!"', "70 BEEP 1,12")},
  ]},
 # ---------------------------------------------------------------- 8
 {"id": "section-3-quiz-and-project", "title": "Section 3 Quiz and Project",
  "summary": "Check what you know about loops, colours, PRINT AT and sound, then build a moving title screen for Star Rescue.",
  "steps": [
   quiz("What is a loop?", ["Lines that run again and again", "A line that BASIC skips", "A variable that holds text", "The edge of the screen"], 1, "A loop repeats some lines. You can make one with GO TO, or with FOR and NEXT."),
   quiz("How many times does this program show Zap?", ["4", "5", "3", "It never ends"], 3, "t is 1, 2, 3 and 4 when Zap shows. Then t becomes 5, and 5<5 is false.", predict=True, code=L("10 LET t=1", '20 PRINT "Zap"', "30 LET t=t+1", "40 IF t<5 THEN GO TO 20")),
   quiz("Which line counts 6, 4, 2, 0?", ["FOR n=6 TO 0 STEP -2", "FOR n=6 TO 0", "FOR n=0 TO 6 STEP 2", "FOR n=6 TO 0 STEP 2"], 0, "The counter starts at 6 and gets 2 smaller each time, so the step is -2."),
   true_false("The letter after NEXT must be the same as the letter after FOR.", True, "True. NEXT n goes back to FOR n. A different letter gives a mistake."),
   quiz("Which lines make the whole screen green?", ["PAPER 4, then CLS", "INK 4, then CLS", "CLS, then BORDER 4", "PAPER 4, then INK 4"], 2, "PAPER sets the colour behind the text, and CLS fills the screen with it. Number 4 is green."),
   quiz("Where is the X?", ["Row 5, column 20", "Row 20, column 5", "Row 25, column 0", "Row 0, column 25"], 3, "In PRINT AT, the row comes first, then the column.", predict=True, code=L("10 CLS", '20 PRINT AT 5,20;"X"')),
   quiz("What does the 2 mean in BEEP 0.1,2?", ["How high the note is", "How long the note lasts", "How loud the note is", "How many notes to play"], 1, "The first number is the time in seconds. The second is how high the note is."),
   true_false("PAUSE 1 waits one second.", False, "False. PAUSE counts in fiftieths of a second. PAUSE 50 waits one second."),
   {"type": "fill", "ask": "Complete the program. It shows a row of ten stars on row 3.", "code": L("10 [[FOR]] c=0 TO [[9]]", '20 PRINT [[AT]] 3,[[c]];"*"', "30 NEXT c"), "extra": ["GO TO", "3"],
    "explain": "c counts from 0 to 9, which is ten numbers. The row stays 3, and c is the column."},
   {"type": "fill", "ask": "Complete the program. It shows yellow text on a blue screen, then plays a note for 1 second.", "code": L("10 PAPER [[1]]", "20 [[INK]] 6", "30 [[CLS]]", '40 PRINT "Ready"', "50 [[BEEP]] 1,0"), "extra": ["PAUSE", "BORDER"],
    "explain": "PAPER 1 is blue and INK 6 is yellow. CLS colours the whole screen, and BEEP plays the note."},
   {"type": "code", "project": True, "title": "Project: the title screen",
    "html": "<p>Build a moving title screen for Star Rescue, the game you will make in this course. The lines for the stars and for GET READY are given. You write ten lines.</p><p><strong>Set the colours</strong></p><ul>"
            "<li>Line 20 makes the edge <strong>blue</strong> (1).</li><li>Line 30 makes the paper <strong>black</strong> (0).</li><li>Line 40 makes the text <strong>white</strong> (7).</li><li>Line 50 <strong>clears the screen</strong>.</li></ul>"
            "<p><strong>Slide in the name</strong></p><ul><li>Line 110 makes the text <strong>yellow</strong> (6).</li><li>Line 120 starts a loop. The counter <code>c</code> goes from <strong>0 to 10</strong>.</li>"
            "<li>Line 130 shows <strong>STAR RESCUE</strong> at row 8, column <code>c</code>. Put a <strong>space</strong> before STAR, inside the quote marks.</li><li>Line 140 plays note <code>c</code> for <strong>0.1</strong> seconds.</li><li>Line 150 ends the loop.</li></ul>"
            "<p><strong>Keep it going</strong></p><ul><li>Line 210 <strong>goes to</strong> line 160.</li></ul><p>Press <strong>Stop</strong> to end it.</p>",
    "image": img("title-screen-plan"), "starter": only(TITLE, 10, 60, 70, 80, 90, 100, 160, 170, 180, 190, 200),
    "hint": "Type your lines anywhere. BASIC sorts them by number. Line 130 is like the moving ship in the last lesson: PRINT AT, the row, the variable c, a semicolon, then the text.",
    "checks": [colour("border", 1, "The edge is blue", "Line 20 should be BORDER 1."), colour("paper", 0, "The whole screen is black", "Line 30 should be PAPER 0, and line 50 should be CLS."), line(40, r"^INK\s+7\s*$", "Line 40 makes the stars white", "Line 40 should be INK 7."),
               line(120, r"^FOR\s+c\s*=\s*0\s+TO\s+10\s*$", "Line 120 starts the loop", "Line 120 should be FOR c=0 TO 10."), at(8, 11, "STAR RESCUE", "The name slides in and leaves no trail", "Line 130 needs PRINT AT 8,c; and then the text, with one space before STAR."),
               colour("ink", 6, "The name is yellow", "Line 110 should be INK 6.", "STAR RESCUE"), notes(list(range(11)), "The notes go up from 0 to 10", "Line 140 should be BEEP 0.1,c. Line 150 should be NEXT c."),
               at(14, 11, "GET READY", "GET READY shows below", "Keep lines 160 to 200 as they were."), line(210, r"^GO\s*TO\s*160\s*$", "Line 210 jumps back to line 160", "Line 210 should be GO TO 160."), endless(True, "Goes on until you press Stop", "The program should not end by itself. Check line 210."), VALID],
    "solution": TITLE},
  ]},
]

if __name__ == "__main__":
    save(3, lessons)
