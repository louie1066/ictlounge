"""Builds content/basic-course/section-5.json (Code Like It's 1982, Section 5 Move and Fire). Run: python3 scripts/make_basic_section5.py
Key word cards and Remember sentences approved by Mark on 24 Dec 2026 (claude/basic-course-section5-proposal.md).
Diagrams: section_5() in scripts/make_basic_diagrams.py. Notes: scripts/make_basic_notes5.py. Keys o, p and space match star-rescue.bas."""
import make_basic_section1 as s1
from make_basic_section1 import L, has, line, VALID, quiz, true_false, save, img
from make_basic_section3 import endless
from make_basic_section4 import SMALL, data, drawn, picture

LOAD_U = L("5 FOR n=0 TO 7", "6 READ b", '7 POKE USR "u"+n,b', "8 NEXT n", *data(SMALL, 90))   # the small ship is picture u (CHR$ 164)
SHIP_AT = drawn(SMALL, "The ship is on the screen at the start", "The ship should show at row 20, column 15. Check lines 10 and 30.", (20, 15))
SHIP_PIC = picture("u", SMALL, "Picture u is the small ship", "The ship picture is not right.")
MOVE_LEFT = r'^IF\s+INKEY\$\s*=\s*"o"\s+THEN\s+LET\s+x\s*=\s*x\s*-\s*1\s*$'
MOVE_RIGHT = r'^IF\s+INKEY\$\s*=\s*"p"\s+THEN\s+LET\s+x\s*=\s*x\s*\+\s*1\s*$'
KEEP = (r'^IF\s+x\s*<\s*0\s+OR\s+x\s*>\s*30\s+THEN\s+LET\s+x\s*=\s*old\s*$')
RUB = r'^PRINT\s+AT\s+20\s*,\s*old\s*;\s*" "\s*$'
FIRE = r'^IF\s+s\$\s*=\s*" "\s+AND\s+l\s*=\s*0\s+THEN\s+LET\s+l\s*=\s*18\s*$'
MOVE_L = r'^IF\s+l\s*>\s*0\s+THEN\s+LET\s+l\s*=\s*l\s*-\s*2\s*$'
DRAW_L = r'^IF\s+l\s*>\s*0\s+THEN\s+PRINT\s+AT\s+l\s*,\s*lx\s*;\s*"\|"\s*$'

ALT5 = {
    "inkey-or-input": "INPUT and INKEY$ side by side. INPUT waits until the player presses Enter, so the game stands still. INKEY$ looks once and goes on at once, so the game keeps moving. If p is held, INKEY$ gives p. If no key is pressed, it gives empty text.",
    "keys-o-and-p": "The small ship at column 15. The key o takes 1 from x, so the ship moves left to column 14. The key p adds 1 to x, so the ship moves right to column 16.",
    "rub-out-one-star": "Three steps with a star. 1, the star is at column 15, and old is 15. 2, a space is printed at old, so the star disappears. 3, the star is drawn at x, which is now 16.",
    "both-or-either": "A table with two tests. When x is 5, x>0 is true and x<30 is true, so AND is true. When x is -1, x>0 is false and x<30 is true, so AND is false. When x is 5, x<0 is false and x>30 is false, so OR is false. When x is -1, x<0 is true and x>30 is false, so OR is true.",
    "back-to-old": "The ship at the right edge in three steps. 1, the ship is at column 30, and old is 30. 2, the key p makes x 31, which is too far. 3, x>30 is true, so x goes back to old, which is 30.",
    "laser-goes-up": "A laser on a black screen. It starts at row 18 and moves up two rows in each turn: 16, 14, 12 and so on, up to row 2. In each turn, the program draws the laser, waits, rubs it out and takes 2 from l.",
    "one-laser-loop": "The life of one laser. When l is 0, there is no laser. Space sets l to 18, and the laser starts. In each turn, l goes down by 2 and the laser goes up. When l gets to 0, the laser is gone and space can fire again.",
    "move-and-fire-plan": "The plan for Move and fire. 1, lines 20 to 45 read the keys and move the ship. 2, line 50 rubs out the old ship. 3, lines 55 to 57 fire the laser. 4, lines 58 and 59 move the laser. 5, lines 60 and 61 draw the ship and the laser. Line 65 waits, and line 70 goes back to line 20.",
}
s1.ALT.update(ALT5)   # img() looks here

REM5 = {   # the approved Remember sentences
    1: ["<code>INKEY$</code> reads the keyboard without waiting for a key.", "A key you hold is read again on every turn of the loop."],
    2: ["Print spaces over the old picture before you draw it in a new place."],
    3: ["<code>AND</code> needs both conditions to be true. <code>OR</code> needs only one."],
    4: ["The laser is one variable, and 0 means there is no laser.", "Space fires only when no laser is on the screen."],
}

# lesson 1 solution, lesson 2 solution (with trail removed), lesson 3 and 4 full programs
L1 = L("10 LET x=15", "20 CLS", "30 PRINT AT 20,x;CHR$ 164", '40 IF INKEY$="o" THEN LET x=x-1', '50 IF INKEY$="p" THEN LET x=x+1', "55 PAUSE 3", "60 GO TO 20")
L2 = L("10 LET x=15", "20 LET old=x", '30 IF INKEY$="o" THEN LET x=x-1', '40 IF INKEY$="p" THEN LET x=x+1', '50 PRINT AT 20,old;" "', "60 PRINT AT 20,x;CHR$ 164", "65 PAUSE 3", "70 GO TO 20")
L3 = L("10 LET x=15", "20 LET old=x", '30 IF INKEY$="o" THEN LET x=x-1', '40 IF INKEY$="p" THEN LET x=x+1', "45 IF x<0 OR x>30 THEN LET x=old", '50 PRINT AT 20,old;" "', "60 PRINT AT 20,x;CHR$ 164", "65 PAUSE 3", "70 GO TO 20")
FIRE_LINES = L("9 LET l=0", "55 IF l=0 THEN LET lx=x", "56 LET s$=INKEY$", '57 IF s$=" " AND l=0 THEN LET l=18', '58 PRINT AT l,lx;" "', "59 IF l>0 THEN LET l=l-2", '61 IF l>0 THEN PRINT AT l,lx;"|"')
L4 = L3[:-1] + FIRE_LINES + L3[-1:]   # the GO TO stays last
L4 = sorted(L4, key=lambda s: int(s.split()[0]))
PROJECT = L4                                                                              # solution of the project


# Spot the bug: the program with the mistake, and the same program put right
BUG1 = L("10 LET x=5", '20 PRINT AT 10,x;"*"', '30 IF INKEY$="p" THEN LET x=x+1', "40 PAUSE 3", "50 GO TO 10")
FIX1 = BUG1[:-1] + L("50 GO TO 20")
BUG2 = L("10 LET x=5", '20 IF INKEY$="p" THEN LET x=x+1', "30 LET old=x", '40 PRINT AT 10,old;" "', '50 PRINT AT 10,x;"*"', "60 PAUSE 3", "70 GO TO 20")
FIX2 = BUG2[:1] + L("20 LET old=x", '30 IF INKEY$="p" THEN LET x=x+1') + BUG2[3:]
BUG3 = L("10 LET x=25", "20 IF x>10 OR x<20 THEN PRINT 1", "30 IF x<10 OR x>20 THEN PRINT 2")
FIX3 = [BUG3[0], BUG3[1].replace("OR", "AND"), BUG3[2]]
BUG4 = L("10 LET l=0", "20 LET s$=INKEY$", '30 IF s$=" " THEN LET l=18', '40 PRINT AT l,15;" "', "50 IF l>0 THEN LET l=l-2", '60 IF l>0 THEN PRINT AT l,15;"|"', "70 PAUSE 3", "80 GO TO 20")
FIX4 = BUG4[:2] + L('30 IF s$=" " AND l=0 THEN LET l=18') + BUG4[3:]


def l4_without(*numbers):
    return [s for s in L4 if int(s.split()[0]) not in numbers]


lessons = [
 # ---------------------------------------------------------------- 1
 {"id": "press-a-key", "title": "Press a Key",
  "summary": "Read the key being pressed with INKEY$, and move the ship left and right.",
  "steps": [
   {"type": "learn", "title": "Read the keyboard",
    "html": "<p>Until now, your programs did the same thing every time. The ship of a game must react to the player.</p><p><code>INKEY$</code> looks at the keyboard <strong>now</strong>. It does not wait for a key.</p><!--term-->",
    "terms": [{"word": "INKEY$", "say": "Reads the key being pressed at this moment, without waiting. If no key is pressed, it gives empty text.", "eg": 'IF INKEY$="o" THEN LET x=x-1', "mark": "INKEY$"}],
    "image": img("inkey-or-input"), "code": L("10 LET x=15", '20 PRINT AT 20,x;"*"', '30 IF INKEY$="p" THEN LET x=x+1', "40 PAUSE 3", "50 GO TO 20"),
    "after": "<ul><li>Run it and hold down <strong>p</strong>. The star moves right.</li><li>Look at the trail of stars. Lesson 2 fixes it.</li><li>Line 40 waits a moment on every turn. Without it, the star moves too fast to see.</li><li>At the right edge, BASIC stops with a message, because there is no column 32. Lesson 3 fixes this.</li><li>Press <strong>Stop</strong> to end the program. A loop with <code>GO TO</code> never ends by itself.</li></ul>"},
   quiz("What does INKEY$ give when no key is pressed?", ["Nothing (empty text)", "The letter o", "The number 0", "An error message"], 0, "INKEY$ gives empty text when no key is pressed. The program carries on at once.", hint="Think about what the program does when the player waits."),
   {"type": "learn", "title": "Left and right",
    "html": "<p>In Star Rescue, <strong>o</strong> moves left and <strong>p</strong> moves right. The test is the same for each key. Only the change is different.</p>",
    "image": img("keys-o-and-p"), "code": L("10 IF INKEY$=\"o\" THEN LET x=x-1", '20 IF INKEY$="p" THEN LET x=x+1'),
    "after": "<ul><li>Each <code>IF</code> checks one key. If the key is not pressed, the line does nothing.</li><li>The ship can be pushed off the screen. Lesson 3 stops this.</li></ul>", "remember": REM5[1]},
   {"type": "code", "title": "Spot the bug: stuck in one place",
    "html": "<p>Run this program and hold down <strong>p</strong>. The star should move right, but it stays in one place. Fix <strong>one</strong> line.</p><p>When it works, let go of the key before the right edge. Lesson 3 shows how to stop there.</p>",
    "starter": BUG1, "hint": "What does line 10 do to x? It must run only once, before the loop starts.",
    "checks": [line(10, r"^LET\s+x\s*=\s*5\s*$", "Line 10 still sets the start", "Line 10 should be LET x=5."), line(50, r"^GO\s*TO\s+20\s*$", "Line 50 does not go back to the start value", "Line 50 goes back too far. It sets x to 5 again on every turn."),
               line(30, MOVE_RIGHT, "Line 30 still moves right with p", 'Line 30 should be IF INKEY$="p" THEN LET x=x+1.'), endless(True, "The loop keeps running", "Line 50 should be GO TO and a line number."), VALID],
    "solution": FIX1},
   {"type": "code", "title": "Your turn: move the ship",
    "html": "<p>The ship is ready at row 20. Write the two movement lines:</p><ol><li>Line 40: press <strong>o</strong> to move left (take 1 from <code>x</code>).</li><li>Line 50: press <strong>p</strong> to move right (add 1 to <code>x</code>).</li></ol>",
    "starter": LOAD_U + L("10 LET x=15", "20 CLS", "30 PRINT AT 20,x;CHR$ 164", "55 PAUSE 3", "60 GO TO 20"),
    "hint": "Copy the lines of the example and change the key and the change.",
    "checks": [line(40, MOVE_LEFT, "Line 40 moves left with o", 'Line 40 should be IF INKEY$="o" THEN LET x=x-1.'), line(50, MOVE_RIGHT, "Line 50 moves right with p", 'Line 50 should be IF INKEY$="p" THEN LET x=x+1.'),
               SHIP_PIC, endless(True, "The game loop keeps running", "Line 60 should be GO TO 20, so the loop keeps running."), VALID],
    "solution": LOAD_U + L1},
  ]},
 # ---------------------------------------------------------------- 2
 {"id": "move-without-a-trail", "title": "Move Without a Trail",
  "summary": "Remember the old position, rub the old ship out and draw it in its new place.",
  "steps": [
   {"type": "learn", "title": "Why the trail?",
    "html": "<p>In Lesson 1, the star left a trail. Each turn, the program printed it in a new place, but never rubbed out the old one.</p><p>The fix has three steps: keep the <strong>old</strong> position, print a space over it, and draw the star again.</p><!--term-->",
    "terms": [{"word": "Rub out", "say": "Print spaces over an old picture, so that it disappears before you draw it in a new place.", "eg": 'PRINT AT 20,old;" "'}],
    "image": img("rub-out-one-star"), "code": L("10 LET x=15", "20 LET old=x", '30 IF INKEY$="p" THEN LET x=x+1', '40 PRINT AT 20,old;" "', '50 PRINT AT 20,x;"*"', "60 PAUSE 3", "70 GO TO 20"),
    "after": "<ul><li>Line 20 saves the old position before the key is read.</li><li>Line 40 prints a space over the old star. Line 50 draws the star at its new place.</li></ul>", "remember": REM5[2]},
   quiz("Why does line 40 print a space at old?", ["To rub out the old star", "To count the keys pressed", "To stop the loop", "To set the colour"], 0, "The space covers the old star. Line 50 then draws the star at its new place.", hint="Where was the star a moment ago?"),
   {"type": "code", "title": "Spot the bug: the trail is back",
    "html": "<p>This program rubs out the old star, but it still leaves a trail. Run it and hold down <strong>p</strong>. Two lines are in the wrong order. <strong>Swap</strong> them.</p>",
    "starter": BUG2, "hint": "Save the old position before x changes. So LET old=x must come first, in line 20, and the IF line goes in line 30.",
    "checks": [line(20, r"^LET\s+old\s*=\s*x\s*$", "Line 20 saves the old position first", "Save the old position before the key is read."), line(30, MOVE_RIGHT, "Line 30 then reads the key", 'Line 30 should be IF INKEY$="p" THEN LET x=x+1.'),
               line(40, r'^PRINT\s+AT\s+10\s*,\s*old\s*;\s*" "\s*$', "Line 40 still rubs out the old star", 'Line 40 should be PRINT AT 10,old;" ".'), endless(True, "The loop keeps running", "Line 70 should be GO TO 20."), VALID],
    "solution": FIX2},
   {"type": "code", "title": "Your turn: no more trail",
    "html": "<p>This ship moves, but it leaves a trail. Add two lines:</p><ol><li>Line 20: save the old position in <code>old</code>.</li><li>Line 50: print a space at <code>old</code>, to rub out the old ship.</li></ol>",
    "starter": LOAD_U + L("10 LET x=15", '30 IF INKEY$="o" THEN LET x=x-1', '40 IF INKEY$="p" THEN LET x=x+1', "60 PRINT AT 20,x;CHR$ 164", "65 PAUSE 3", "70 GO TO 20"),
    "hint": "Line 20 is LET old=x. Line 50 is PRINT AT 20,old, then a space in quote marks.",
    "checks": [line(20, r"^LET\s+old\s*=\s*x\s*$", "Line 20 saves the old position", "Line 20 should be LET old=x."), line(50, RUB, "Line 50 rubs out the old ship", 'Line 50 should be PRINT AT 20,old;" ".'),
               SHIP_PIC, endless(True, "The game loop keeps running", "Line 70 should be GO TO 20."), VALID],
    "solution": LOAD_U + L2},
  ]},
 # ---------------------------------------------------------------- 3
 {"id": "stay-on-the-screen", "title": "Stay on the Screen",
  "summary": "Use AND and OR in IF, so that the ship stays between the two edges.",
  "steps": [
   {"type": "learn", "title": "Both or either",
    "html": "<p>The screen has 32 columns, numbered 0 to 31. The ship must stay between <strong>0</strong> and <strong>30</strong>.</p><!--term--><!--term-->",
    "terms": [{"word": "AND", "say": "Joins two conditions. Both must be true.", "eg": 'IF x>0 AND x<30 THEN PRINT "On screen"', "mark": "AND"}, {"word": "OR", "say": "Joins two conditions. One true condition is enough.", "eg": "IF x<0 OR x>30 THEN LET x=old", "mark": "OR"}],
    "image": img("both-or-either"), "code": L('10 LET x=20', '20 IF x>0 AND x<30 THEN PRINT 1', '30 IF x<0 OR x>30 THEN PRINT 2'),
    "after": "<ul><li>Line 20 is true, so it prints 1.</li><li>Line 30 is false, so it prints nothing. Change the 20 in line 10 to 31 and run it again.</li></ul>", "remember": REM5[3]},
   quiz("What does this show when x is 20?", ["1", "2", "20", "nothing"], 0, "x>0 and x<30 are both true, so AND is true and the program prints 1.", predict=True,
        code=L("10 LET x=20", '20 IF x>0 AND x<30 THEN PRINT 1', '30 IF x<0 OR x>30 THEN PRINT 2')),
   quiz("What does this show when x is 31?", ["2", "1", "31", "nothing"], 1, "x>30 is true. OR needs only one true condition, so it prints 2.", predict=True,
        code=L("10 LET x=31", '20 IF x>0 AND x<30 THEN PRINT 1', '30 IF x<0 OR x>30 THEN PRINT 2')),
   {"type": "fill", "ask": "Complete the lines. The first needs both conditions, and the second needs either one.", "code": L("10 IF x>0 [[AND]] x<30 THEN PRINT 1", "20 IF x<0 [[OR]] x>30 THEN PRINT 2"), "extra": ["AND", "THEN"],
    "explain": "Both tests must be true for AND. Only one test needs to be true for OR."},
   {"type": "code", "title": "Spot the bug: two answers",
    "html": "<p>This program should show <strong>1</strong> when <code>x</code> is between 10 and 20, and <strong>2</strong> when it is outside. Here <code>x</code> is 25, but the screen shows both numbers. Fix <strong>one</strong> word.</p>",
    "starter": BUG3, "hint": "25 is more than 10, so one test in line 20 is true. To be between 10 and 20, both tests must be true.",
    "checks": [line(10, r"^LET\s+x\s*=\s*25\s*$", "x is still 25", "Line 10 should be LET x=25."), line(20, r"^IF\s+(x\s*>\s*10\s+AND\s+x\s*<\s*20|x\s*<\s*20\s+AND\s+x\s*>\s*10)\s+THEN\s+PRINT\s+1\s*$", "Line 20 needs both tests to be true", "Look at the word between the two tests in line 20."),
               line(30, r"^IF\s+x\s*<\s*10\s+OR\s+x\s*>\s*20\s+THEN\s+PRINT\s+2\s*$", "Line 30 is still the same", "Line 30 should be IF x<10 OR x>20 THEN PRINT 2."), has("2", "Shows 2", "The screen should show 2."), VALID],
    "solution": FIX3},
   {"type": "code", "title": "Your turn: keep it on the screen",
    "html": "<p>Without a check, the ship can move off the screen. Add line 45. If <code>x</code> is less than 0 or more than 30, put it back at <code>old</code>.</p>",
    "image": img("back-to-old"), "starter": LOAD_U + L2,   # line 45 is missing: the learner writes it
    "hint": "Line 45 goes between lines 40 and 50. Use OR, and LET x=old.",
    "checks": [line(45, KEEP, "Line 45 keeps the ship on the screen", "Line 45 should be IF x<0 OR x>30 THEN LET x=old."), SHIP_PIC, endless(True, "The game loop keeps running", "Keep line 70 as GO TO 20."), VALID],
    "solution": LOAD_U + L3},
  ]},
 # ---------------------------------------------------------------- 4
 {"id": "fire-one-laser", "title": "Fire One Laser",
  "summary": "Press space to fire one laser. It moves up the screen and disappears at the top.",
  "steps": [
   {"type": "learn", "title": "One laser moving up",
    "html": "<p>A laser is a shot that moves up the screen. In this example, it goes from row 18 to row 2, two rows each turn.</p>",
    "image": img("laser-goes-up"), "code": L("10 FOR l=18 TO 2 STEP -2", '20 PRINT AT l,15;"|"', "30 PAUSE 5", '40 PRINT AT l,15;" "', "50 NEXT l"),
    "after": "<ul><li>Line 40 rubs out the laser before it moves on.</li><li>In the game, the laser is one variable, <code>l</code>. The value 0 means there is no laser.</li></ul>", "remember": REM5[4]},
   {"type": "code", "title": "Spot the bug: the laser gets stuck",
    "html": "<p>Run this program and hold down <strong>space</strong>. The laser does not fly up. It starts again on every turn. Fix <strong>one</strong> line, so that space fires only when there is no laser.</p>",
    "starter": BUG4, "hint": "Which line starts the laser? Add a second test with AND. There is no laser when l is 0.",
    "checks": [line(30, r'^IF\s+(s\$\s*=\s*" "\s+AND\s+l\s*=\s*0|l\s*=\s*0\s+AND\s+s\$\s*=\s*" ")\s+THEN\s+LET\s+l\s*=\s*18\s*$', "Line 30 fires only when there is no laser", "Line 30 needs two tests: space is pressed, and l is 0."),
               line(50, MOVE_L, "Line 50 still moves the laser up", "Line 50 should be IF l>0 THEN LET l=l-2."), endless(True, "The loop keeps running", "Line 80 should be GO TO 20."), VALID],
    "solution": FIX4},
   {"type": "code", "title": "Your turn: fire with space",
    "html": "<p>The program moves the ship and rubs out the old ship. Add the laser:</p><ol><li>Line 9: there is no laser at the start, so <code>l</code> is 0.</li><li>Line 55: while there is no laser, remember the ship's column.</li><li>Line 56: read the key into <code>s$</code>.</li><li>Line 57: press <strong>space</strong> with no laser on the screen, and start it at row 18.</li>"
            "<li>Line 58: rub out the laser at its old row.</li><li>Line 59: move the laser up two rows.</li><li>Line 61: draw the laser at its new row, if it is still on the screen.</li></ol>",
    "image": img("one-laser-loop"), "starter": LOAD_U + L3,
    "hint": "Copy the examples of this lesson. Line 56 is LET s$=INKEY$. In line 57, put a space between the quote marks.",
    "checks": [line(9, r"^LET\s+l\s*=\s*0\s*$", "Line 9 sets no laser", "Line 9 should be LET l=0."), line(55, r"^IF\s+l\s*=\s*0\s+THEN\s+LET\s+lx\s*=\s*x\s*$", "Line 55 remembers the column", "Line 55 should be IF l=0 THEN LET lx=x."),
               line(57, FIRE, "Line 57 fires with space", 'Line 57 should be IF s$=" " AND l=0 THEN LET l=18.'), line(59, MOVE_L, "Line 59 moves the laser up", "Line 59 should be IF l>0 THEN LET l=l-2."),
               SHIP_PIC, endless(True, "The game loop keeps running", "Keep line 70 as GO TO 20."), VALID],
    "solution": LOAD_U + PROJECT},
  ]},
 # ---------------------------------------------------------------- 5
 {"id": "section-5-quiz-and-project", "title": "Section 5 Quiz and Project",
  "summary": "Check AND, OR and INKEY$, then change the laser and the speed of the ship.",
  "steps": [
   quiz("Which key does this line check?", ["p", "x", "o", "the space bar"], 1, 'The text in quote marks after INKEY$= is the key. Here it is "p", so the ship moves right.', code=L('10 IF INKEY$="p" THEN LET x=x+1')),
   quiz("What does this program show?", ["1", "2", "3", "nothing"], 3, "x is 5, so both x>0 and x<10 are true. AND is true, so 1 is shown.", predict=True,
        code=L("10 LET x=5", '20 IF x>0 AND x<10 THEN PRINT 1', '30 IF x<0 OR x>10 THEN PRINT 2')),
   true_false("A line with OR is true when only one of its two tests is true.", True, "True. OR needs only one true test. AND needs both."),
   quiz("What does PRINT AT 20,old;\" \" do?", ["It covers the old ship", "It counts the moves", "It starts the laser", "It stops the loop"], 2, "A space is printed where the old ship was, so the trail goes away."),
   {"type": "code", "project": True, "title": "Project: Move and fire",
    "html": "<p>Change your Star Rescue ship, and explain what you changed:</p><ol><li>Line 61: the laser is drawn with <strong>!</strong> instead of <strong>|</strong>.</li><li>Line 30: press <strong>o</strong> to move the ship <strong>2</strong> columns left, not 1.</li>"
            "<li>Line 40: press <strong>p</strong> to move the ship <strong>2</strong> columns right, not 1.</li></ol><p>Keep the other lines the same. The ship must still stay on the screen.</p>",
    "image": img("move-and-fire-plan"), "starter": LOAD_U + PROJECT,
    "hint": "Only the numbers and the character inside quote marks change. Check the lines in lesson 4 for the old version.",
    "checks": [line(61, r'^IF\s+l\s*>\s*0\s+THEN\s+PRINT\s+AT\s+l\s*,\s*lx\s*;\s*"!"\s*$', "The laser is a !", 'Line 61 should print "!" instead of "|".'),
               line(30, r'^IF\s+INKEY\$\s*=\s*"o"\s+THEN\s+LET\s+x\s*=\s*x\s*-\s*2\s*$', "The ship moves 2 columns left", "Line 30 should take 2 from x."),
               line(40, r'^IF\s+INKEY\$\s*=\s*"p"\s+THEN\s+LET\s+x\s*=\s*x\s*\+\s*2\s*$', "The ship moves 2 columns right", "Line 40 should add 2 to x."),
               line(45, KEEP, "The ship is still kept on the screen", "Line 45 should still be IF x<0 OR x>30 THEN LET x=old."), SHIP_PIC, endless(True, "The game loop keeps running", "Keep line 70 as GO TO 20."), VALID],
    "solution": LOAD_U + [s.replace('"|"', '"!"').replace("x-1", "x-2").replace("x+1", "x+2") for s in PROJECT]},
  ]},
]

if __name__ == "__main__":
    save(5, lessons)
