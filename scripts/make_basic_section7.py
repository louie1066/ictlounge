"""Builds content/basic-course/section-7.json (Code Like It's 1982, Section 7 Hit or Catch). Run: python3 scripts/make_basic_section7.py
Diagrams: section_7() in scripts/make_basic_diagrams.py. Notes: scripts/make_basic_notes7.py reuses T7, ALT7, REM7 and the programs.
Key word cards and Remember sentences were approved by Mark on 24 Dec 2026 (claude/basic-course-section7-proposal.md).
The game grows from SKY (Section 6): lines 611 to 617 look for a touch, 1000 is a hit, 1100 is a catch or a crash, 1200 empties the place.
Every program with moving things has PAUSE 3. Only a crash waits longer (PAUSE 10). GO SUB is Section 8, so there is only GO TO here."""
import make_basic_section1 as s1
from make_basic_section1 import L, has, order, VALID, quiz, true_false, save, img
from make_basic_section3 import at, colour, endless
from make_basic_section4 import GAME, picture, without, swap
from make_basic_section6 import CREW_DATA, LOOP, SKY, is_line, spaces

ALT7 = {
    "same-distance-both-ways": "A row of numbers from 3 to 10, with 5 and 8 marked. The distance between them is 3 steps. 8-5 is 3 and 5-8 is -3, but ABS gives 3 for both.",
    "touch-or-miss": "A thing at column 10 and a ship at three places. At column 10, the distance is 0 and they touch. At column 11, the distance is 1 and they still touch. At column 12, the distance is 2 and they do not touch.",
    "two-distances": "A laser below and to the left of a meteor. v is the distance up and down, between the rows l and n. h is the distance from side to side, between the columns lx and c(i). For a hit, both must be less than 2.",
    "laser-jumps-over-a-row": "A meteor at row 9. In one turn, the laser jumps from row 10 to row 8, so it is never at row 9. The distance is 1 at row 10 and 1 at row 8, so v less than 2 finds the meteor.",
    "after-a-hit": "Three small screens. 1, the laser touches a red meteor. 2, spaces rub out the laser and the meteor. 3, t(i) is 0, so the place is empty and a new thing can start there.",
    "path-of-a-hit": "The path of a hit. Line 614 finds the hit and goes to line 1000. Lines 1000 to 1050 stop the laser. Lines 1200 to 1230 empty the place. Then the program goes back to line 620, NEXT i, and looks at the next thing.",
    "shoot-or-catch": "A table. If the laser hits a meteor or an alien, add 1 to hits. If the laser hits an astronaut, saved goes back to 0. If an astronaut touches the ship, add 1 to saved.",
    "counter-needs-a-space": "The counter SAVED changes from 10 to 0. Without a space, the old second digit stays, so the screen shows 00. With a space after the number, the screen shows 0.",
    "only-near-the-bottom": "The last rows of the screen, with a ship on rows 20 and 21. A meteor at row 18 fills rows 18 and 19, so it is still above the ship. A meteor at row 19 fills rows 19 and 20, so it can touch the ship.",
    "crash-or-catch": "Line 1110 asks if k is less than 3. If no, it is an astronaut: line 1120 adds 1 to saved, and line 1130 jumps to line 1200. If yes, it is a crash: lines 1140 to 1170 take a life and make the border red. Then line 1200 empties the place.",
    "lose-a-life": "Three TV screens. 1, the border is black and there are 3 lives. 2, a crash: the border is red for a short time. 3, the border is black again and there are 2 lives.",
    "lives-or-game-over": "After each touch, the program shows the counters. Then line 1280 asks if lives is more than 0. If yes, the game goes on at line 620. If no, the program shows GAME OVER and stops.",
    "game-over-in-the-middle": "A screen row with 32 columns. GAME OVER has 9 characters. 32-9 is 23, and half of 23 is 11 and a half, so the text starts at column 11. There are 11 empty columns before it and 12 after it.",
    "hit-or-catch-plan": "The plan for Hit or catch. 1, lines 230 to 290 set the counters. 2, lines 611 to 617 look for a touch. 3, line 1000 is a hit. 4, line 1100 is a catch or a crash. 5, line 1200 empties the place and shows the counters. The screen shows HITS 7, SAVED 2 and LIVES 3 above a meteor, an alien, an astronaut and a ship.",
}
s1.ALT.update(ALT7)   # img() looks here

T7 = {
    "ABS": {"word": "ABS", "say": "Gives the size of a number without its minus sign.", "eg": "ABS (5-8)", "mark": "ABS"},
    "Collision": {"word": "Collision", "say": "When two things in a game touch each other.", "eg": "The laser hits a meteor"},
    "Reset": {"word": "Reset", "say": "Put a variable back to its start value.", "eg": "LET saved=0", "mark": "0"},
}

REM7 = {
    1: ["<code>ABS (a-b)</code> is the distance between <code>a</code> and <code>b</code>.", "The order does not matter: <code>ABS (5-8)</code> and <code>ABS (8-5)</code> are both 3."],
    2: ["A hit needs two things: the rows are close, and the columns are close.", "After a hit, rub out the laser and the meteor.", "Set <code>t(i)</code> to 0, so the place is empty again."],
    3: ["Shoot meteors and aliens. Catch astronauts.", "If you shoot an astronaut, <code>saved</code> goes back to 0."],
    4: ["Check the ship only when a thing is near the bottom.", "A meteor or an alien takes one life. An astronaut does not."],
    5: ["Start with 3 lives, and take 1 away for each crash.", "When <code>lives</code> is 0, the game is over."],
}


# ---------- The programs. Each lesson starts from the one before ----------
def num(row):
    return int(row.split()[0])


def merge(*parts):
    """One program from several parts. A later line takes the place of an earlier line with the same number."""
    rows = {num(r): r for part in parts for r in part}
    return [rows[n] for n in sorted(rows)]


EMPTY = L("1200 REM Empty the place", "1210 LET t(i)=0", '1220 PRINT AT n,c(i);"  "', '1230 PRINT AT n+1,c(i);"  "', "1280 GO TO 620")
HIT = merge(SKY, L("450 LET t(i)=1", "611 IF l=0 THEN GO TO 620", "612 LET v=ABS (l-n)", "613 LET h=ABS (lx-c(i))", "614 IF v<2 AND h<2 THEN GO TO 1000",
                   "1000 REM The laser hits", '1010 PRINT AT l,lx;"  "', "1020 LET l=0", "1050 GO TO 1200"), EMPTY)   # lesson 2: only meteors fall
COUNT = merge(HIT, L("230 LET hits=0", "240 LET saved=0", "260 INK 7", '270 PRINT AT 0,0;"HITS 0"', '280 PRINT AT 0,11;"SAVED 0"', "450 LET t(i)=INT (RND*3)+1", "470 LET y(i)=2", "611 IF l=0 THEN GO TO 615",
                     "615 IF n<19 THEN GO TO 620", "616 LET h=ABS (x-c(i))", "617 IF h<2 THEN GO TO 1100", "1030 IF k=3 THEN LET saved=0", "1040 IF k<3 THEN LET hits=hits+1",
                     "1100 REM The ship is touched", "1110 IF k<3 THEN GO TO 620", "1120 LET saved=saved+1", "1130 GO TO 1200", "1240 INK 7", "1250 PRINT AT 0,5;hits", '1260 PRINT AT 0,17;saved;" "'))   # lesson 3
CRASH = merge(COUNT, L("250 LET lives=3", "1110 IF k<3 THEN GO TO 1140", "1140 LET lives=lives-1", "1150 BORDER 2", "1160 PAUSE 10", "1170 BORDER 0"))   # lesson 4
OVER = merge(CRASH, L('290 PRINT AT 0,22;"LIVES 3"', "1270 PRINT AT 0,28;lives", "1280 IF lives>0 THEN GO TO 620", '1290 PRINT AT 10,11;"GAME OVER"', "1300 STOP"))   # lesson 5, and the project
WRITE = (230, 240, 250, 612, 613, 614, 616, 617, 1020, 1030, 1040, 1110, 1120, 1140, 1210, 1280)   # the lines of the project that the learner writes

PICS = picture("a", GAME[:128], "The pictures are loaded", "Keep lines 40 to 70 and the DATA lines as they were.")
AGAIN = endless(True, LOOP, "Keep line 710 as GO TO 300.")


def dist(n, name, a, b, what):
    """Check: line n is LET name=ABS (a-b). The two sides can change places. a, b: as the learner should write them."""
    def p(s):
        return s.replace("(", r"\s*[(]\s*").replace(")", r"\s*[)]")
    return is_line(n, rf"LET\s+{name}\s*=\s*ABS\s*\(\s*({p(a)}\s*-\s*{p(b)}|{p(b)}\s*-\s*{p(a)})\s*\)", what, f"LET {name}=ABS ({a}-{b})")


def let(n, name, value, what, shown=None):
    return is_line(n, rf"LET\s+{name}\s*=\s*{value}", what, f"LET {name.replace('[(]', '(').replace('[)]', ')')}={shown or value}")


def when(n, cond, act, what, right):
    """Check: line n is IF cond THEN act. Both are patterns."""
    return is_line(n, rf"IF\s+{cond}\s+THEN\s+{act}", what, right)


def played(seed, text, label, fail):
    """Check: another run with these random numbers shows text. The ship stands still in the middle."""
    return {"type": "again", "inputs": [], "seed": seed, "checks": [has(text, label, fail)], "label": label, "fail": fail}


BOTH = when(614, r"(v\s*<\s*2\s+AND\s+h\s*<\s*2|h\s*<\s*2\s+AND\s+v\s*<\s*2)", r"GO\s*TO\s+1000", "goes to line 1000 when both are close", "IF v<2 AND h<2 THEN GO TO 1000")
ROWS, COLS, SHIP_COLS = dist(612, "v", "l", "n", "finds the distance between the rows"), dist(613, "h", "lx", "c(i)", "finds the distance between the columns"), dist(616, "h", "x", "c(i)", "finds the distance to the ship")
TO1100 = when(617, r"h\s*<\s*2", r"GO\s*TO\s+1100", "goes to line 1100 when the ship is touched", "IF h<2 THEN GO TO 1100")
NO_LASER, NO_THING = let(1020, "l", "0", "stops the laser"), let(1210, "t[(]i[)]", "0", "empties the place")
RESET = when(1030, r"k\s*=\s*3", r"LET\s+saved\s*=\s*0", "resets saved", "IF k=3 THEN LET saved=0")
ADD_HIT = when(1040, r"k\s*<\s*3", r"LET\s+hits\s*=\s*hits\s*\+\s*1", "counts a hit", "IF k<3 THEN LET hits=hits+1")
ADD_SAVED = let(1120, "saved", r"saved\s*\+\s*1", "counts an astronaut", "saved+1")
LESS = let(1140, "lives", r"lives\s*-\s*1", "takes one life", "lives-1")
TO1140 = when(1110, r"k\s*<\s*3", r"GO\s*TO\s+1140", "sends meteors and aliens to line 1140", "IF k<3 THEN GO TO 1140")
GO_ON = when(1280, r"lives\s*>\s*0", r"GO\s*TO\s+620", "goes on while you have lives", "IF lives>0 THEN GO TO 620")
PLAY = "<p>Then press Run and play. Hold <strong>o</strong> or <strong>p</strong> to move, and press <strong>space</strong> to fire. On a phone or tablet, use the buttons under the screen.</p>"

METER = L("10 LET c=20", "20 LET x=5", '30 PRINT AT 10,c;"@@"', '40 PRINT AT 12,x;"##"', "50 LET old=x", '60 IF INKEY$="o" THEN LET x=x-1', '70 IF INKEY$="p" THEN LET x=x+1', "80 IF x<0 OR x>30 THEN LET x=old", "90 IF x=old THEN GO TO 110", '100 PRINT AT 12,old;"  "',
          "110 LET h=ABS (x-c)", '120 PRINT AT 0,0;"Distance ";h;" "', '130 LET m$="Far  "', '140 IF h<2 THEN LET m$="Touch"', "150 PRINT AT 2,0;m$", "160 PAUSE 3", "170 GO TO 40")
FLASH = L("10 LET lives=3", "20 BORDER 0", "30 PAUSE 50", "40 LET lives=lives-1", "50 BORDER 2", "60 PAUSE 10", "70 BORDER 0", '80 PRINT "Lives ";lives')
LAST = L("10 LET lives=3", '20 PRINT "Crash!"', "30 LET lives=lives-1", "40 IF lives>0 THEN GO TO 20", '50 PRINT "GAME OVER"')

lessons = [
 # ---------------------------------------------------------------- 1
 {"id": "how-far-apart", "title": "How Far Apart?",
  "summary": "Use ABS to find the distance between two things, and find out when they touch.",
  "steps": [
   {"type": "learn", "title": "Distance is never less than 0",
    "html": "<p>Your laser flies through the meteors, because the program never looks if they touch. To find out, you need the <strong>distance</strong> between two things.</p>"
            "<p>To get a distance, take one number away from the other. But 5-8 gives -3, and a distance cannot be less than 0.</p><!--term-->",
    "terms": [T7["ABS"]], "image": img("same-distance-both-ways"), "code": L("10 PRINT 8-5", "20 PRINT 5-8", "30 PRINT ABS (8-5)", "40 PRINT ABS (5-8)"),
    "after": "<ul><li>Lines 10 and 20 give 3 and -3.</li><li>Lines 30 and 40 both give 3. With <code>ABS</code>, you do not need to know which number is bigger.</li></ul>",
    "cheat": [{"code": "ABS (a-b)", "say": "The distance between a and b."}]},
   {"type": "learn", "title": "Use the brackets",
    "html": "<p>Put the whole sum in brackets. Without them, BASIC uses <code>ABS</code> on the first number only, and then does the rest of the sum.</p>",
    "code": L("10 LET a=5", "20 LET b=8", "30 PRINT ABS (a-b)", "40 PRINT ABS a-b"),
    "after": "<ul><li>Line 30 does 5-8 first and then removes the minus sign. It shows 3.</li><li>Line 40 does <code>ABS a</code> first, which is 5. Then it takes 8 away and shows -3.</li></ul>", "remember": REM7[1]},
   {"type": "learn", "title": "When do two things touch?",
    "html": "<p>Your pictures are two columns wide. A thing at column 10 fills columns 10 and 11. So the ship touches it at column 9, 10 or 11.</p><p>In all three places, the distance is 0 or 1. So the rule is: <strong>less than 2 means touch</strong>.</p>",
    "image": img("touch-or-miss"), "code": L("10 LET c=10", "20 FOR x=7 TO 13", "30 LET h=ABS (x-c)", '40 PRINT x;" is ";h;" away"', '50 IF h<2 THEN PRINT "  Touch!"', "60 NEXT x"),
    "after": "<ul><li><code>h</code> is short for horizontal. That means from side to side.</li><li>Only columns 9, 10 and 11 give Touch!</li></ul>",
    "cheat": [{"code": "LET h=ABS (x-c)\nIF h<2 THEN ...", "say": "True when two pictures touch from side to side."}]},
   quiz("What does ABS (3-10) give?", ["7", "-7", "13", "3"], 1, "3-10 is -7. ABS removes the minus sign, so the answer is 7."),
   quiz("What will this program show?", ["5", "-5", "13", "4"], 3, "4-9 is -5, and ABS gives 5.", predict=True, code=L("10 LET x=4", "20 LET c=9", "30 PRINT ABS (x-c)")),
   quiz("A meteor is at column 20. Both pictures are two columns wide. Which ship touches it?", ["A ship at column 21", "A ship at column 22", "A ship at column 18", "A ship at column 17"], 2, "The distance from 21 to 20 is 1, and 1 is less than 2. The other ships are 2 or more columns away."),
   true_false("ABS (a-b) and ABS (b-a) always give the same number.", True, "True. The distance is the same in both directions."),
   {"type": "fill", "ask": "Complete the lines. They find the distance between x and c, and show Touch when it is small.", "code": L("10 LET h=[[ABS]] (x-[[c]])", '20 IF h<[[2]] THEN PRINT "Touch"'), "extra": ["INT", "20"],
    "explain": "ABS gives the distance from x to c. Two pictures with two columns touch when the distance is less than 2."},
   {"type": "code", "title": "Spot the bug: a touch from far away",
    "html": "<p>The ship is at column 4, and the meteor is at column 15. The program should show <strong>Far away</strong>, but it shows <strong>Touch!</strong> Fix line 30.</p>",
    "starter": L("10 LET x=4", "20 LET c=15", "30 LET h=x-c", '40 IF h<2 THEN PRINT "Touch!"', '50 IF h>1 THEN PRINT "Far away"'), "hint": "4-15 is -11. That is less than 2! What removes the minus sign?",
    "checks": [dist(30, "h", "x", "c", "finds the distance"), has("Far away", "Shows Far away", "The distance should be 11, so line 50 should show Far away."), VALID],
    "solution": L("10 LET x=4", "20 LET c=15", "30 LET h=ABS (x-c)", '40 IF h<2 THEN PRINT "Touch!"', '50 IF h>1 THEN PRINT "Far away"')},
   {"type": "code", "title": "Your turn: a distance meter",
    "html": "<p>The ship is <code>##</code>, and the astronaut is <code>@@</code>. The keys work already. Make a meter that shows how far apart they are:</p><ol><li>Line 110 puts the distance between <code>x</code> and <code>c</code> in <code>h</code>. Use <code>ABS</code>.</li>"
            "<li>Line 120 prints <strong>Distance </strong> and <code>h</code> at row <strong>0</strong>, column <strong>0</strong>. Put one space after the number.</li><li>Line 140 sets <code>m$</code> to <strong>Touch</strong> if <code>h</code> is less than <strong>2</strong>.</li></ol>"
            "<p>Then run it. Move the ship with <strong>o</strong> and <strong>p</strong>, and watch the meter.</p>",
    "starter": without(METER, 110, 120, 140), "hint": 'Line 120 is PRINT AT 0,0;"Distance ";h;" ". Line 140 starts with IF h<2 THEN LET.',
    "checks": [dist(110, "h", "x", "c", "finds the distance"), at(0, 0, "Distance 15", "Shows Distance 15 at the start", 'Line 120 should be PRINT AT 0,0;"Distance ";h;" ".'),
               when(140, r"h\s*<\s*2", r'LET\s+m\$\s*=\s*"\s*Touch\s*"', "shows Touch when they are close", 'IF h<2 THEN LET m$="Touch"'), endless(True, LOOP, "Keep line 170 as GO TO 40."), VALID],
    "solution": METER},
  ]},
 # ---------------------------------------------------------------- 2
 {"id": "hit-the-meteor", "title": "Hit the Meteor",
  "summary": "Find out when the laser touches a meteor, and make both of them disappear.",
  "steps": [
   {"type": "learn", "title": "Close in both directions",
    "html": "<p>A laser in the right column can still be far below the meteor. So you need <strong>two</strong> distances.</p><!--term--><ul><li><code>v</code> is the distance between the rows (v for vertical, up and down).</li><li><code>h</code> is the distance between the columns (h for horizontal, from side to side).</li></ul>"
            "<p>There is a hit only when <strong>both</strong> are less than 2.</p>",
    "terms": [T7["Collision"]], "image": img("two-distances"), "code": L("10 LET l=10", "20 LET lx=14", "30 LET n=9", "40 LET c=15", "50 LET v=ABS (l-n)", "60 LET h=ABS (lx-c)", '70 IF v<2 AND h<2 THEN PRINT "Hit!"', '80 PRINT "Rows: ";v', '90 PRINT "Columns: ";h'),
    "after": "<ul><li>The laser is at row 10, column 14. The meteor is at row 9, column 15. Both distances are 1, so it is a hit.</li><li>Change line 40 to <code>LET c=25</code>. The rows are still close, but there is no hit.</li></ul>",
    "cheat": [{"code": "IF v<2 AND h<2 THEN ...", "say": "True when two things touch: close in rows and in columns."}]},
   {"type": "learn", "title": "Why not the same row?",
    "html": "<p>You could look for <code>l=n</code>, the same row. But the laser moves <strong>two</strong> rows in each turn, so it can jump over the meteor's row.</p><p>With <code>v&lt;2</code>, the laser cannot get past.</p>",
    "image": img("laser-jumps-over-a-row"), "code": L("10 LET n=9", "20 FOR l=20 TO 2 STEP -2", "30 LET v=ABS (l-n)", '40 IF v=0 THEN PRINT "Same row"', '50 IF v<2 THEN PRINT "Close at ";l', "60 NEXT l"),
    "after": "<ul><li>The laser is at rows 20, 18, 16 and so on. It is never at row 9, so Same row does not show.</li><li>It is close at row 10 and at row 8.</li></ul>"},
   {"type": "learn", "title": "What happens after a hit",
    "html": "<p>After a hit, do three jobs:</p><ol><li>Rub out the laser, and set <code>l</code> to 0. Then you can fire again.</li><li>Rub out the meteor. It has two rows, so print two spaces on each row.</li><li>Set <code>t(i)</code> to 0. The place is empty, so a new thing can start there.</li></ol>",
    "image": img("after-a-hit"), "code": L("10 LET n=3", "20 LET l=20", '30 PRINT AT n,15;"AB"', '40 PRINT AT n+1,15;"CD"', '50 PRINT AT l,15;"||"', "60 PAUSE 5", '70 PRINT AT l,15;"  "', "80 LET l=l-2", "90 IF ABS (l-n)>1 THEN GO TO 50", '100 PRINT AT n,15;"  "', '110 PRINT AT n+1,15;"  "', '120 PRINT "Hit!"'),
    "after": "<ul><li>Line 90 goes back while the laser is more than one row away.</li><li>Lines 100 and 110 rub out both halves of the meteor.</li></ul>",
    "cheat": [{"code": "LET l=0\nLET t(i)=0", "say": "No laser now, and place i is empty."}]},
   {"type": "learn", "title": "Jump away and come back",
    "html": "<p>In the game, the check is inside the loop that moves the six things. The jobs after a hit need several lines, so they go at the end of the program.</p><ul><li>Line 614 jumps to line 1000 when there is a hit.</li><li>The lines from 1000 do the three jobs.</li><li>Then the program goes back to line 620. That is <code>NEXT i</code>, so it looks at the next thing.</li></ul>",
    "image": img("path-of-a-hit"), "remember": REM7[2]},
   quiz("The laser is at row 6, and a meteor is at row 7. Their columns are 3 and 12. Is it a hit?", ["No, the columns are too far apart", "No, the rows are too far apart", "Yes, the rows are close", "Yes, the columns are close"], 0, "The rows are 1 apart, but the columns are 9 apart. Both distances must be less than 2."),
   quiz("What will this program show?", ["B", "A, B", "A", "Nothing"], 2, "v is less than 2, but h is not. With AND, both must be true, so line 30 shows nothing.", predict=True, code=L("10 LET v=1", "20 LET h=5", '30 IF v<2 AND h<2 THEN PRINT "A"', '40 PRINT "B"')),
   quiz("Why does the program set l to 0 after a hit?", ["So that you can fire again", "So the laser starts at the top", "So the meteor starts at row 0", "So the ship cannot move"], 3, "l is the laser's row, and 0 means that there is no laser. You can fire only when l is 0."),
   true_false("After a hit, you must rub out two rows of the meteor.", True, "True. The picture has a top half and a bottom half, on rows n and n+1."),
   {"type": "fill", "ask": "Complete the check. The laser is at row l, column lx. Thing i is at row n, column c(i).", "code": L("10 LET v=ABS ([[l]]-n)", "20 LET h=ABS (lx-[[c(i)]])", "30 IF v<2 [[AND]] h<2 THEN GO TO 90"), "extra": ["OR", "t(i)"],
    "explain": "v compares the rows, l and n. h compares the columns, lx and c(i). A hit needs both, so use AND."},
   {"type": "code", "title": "Spot the bug: too easy!",
    "html": "<p>In this game, one laser destroys meteors on the other side of the screen. Run it and fire with <strong>space</strong>. Then fix <strong>one</strong> word in line 614.</p>",
    "starter": swap(HIT, "614 IF v<2 AND h<2", "614 IF v<2 OR h<2"), "hint": "With OR, one close distance is enough. A hit needs both.",
    "checks": [BOTH, ROWS, COLS, AGAIN, VALID], "solution": HIT},
   {"type": "code", "title": "Your turn: hit the meteors",
    "html": "<p>This is your Falling sky game, but only meteors fall. Line 611 is ready: it skips the check when there is no laser. Add the check and the jobs after a hit:</p>"
            "<ol><li>Line 612 puts the distance between <code>l</code> and <code>n</code> in <code>v</code>.</li><li>Line 613 puts the distance between <code>lx</code> and <code>c(i)</code> in <code>h</code>.</li><li>Line 614 goes to line <strong>1000</strong> if <code>v</code> and <code>h</code> are both less than <strong>2</strong>.</li>"
            "<li>Line 1010 prints two spaces at row <code>l</code>, column <code>lx</code>.</li><li>Line 1020 sets <code>l</code> to <strong>0</strong>.</li><li>Line 1210 sets <code>t(i)</code> to <strong>0</strong>.</li><li>Line 1220 prints two spaces at row <code>n</code>, column <code>c(i)</code>.</li><li>Line 1230 prints two spaces one row lower.</li></ol>" + PLAY,
    "starter": without(HIT, 612, 613, 614, 1010, 1020, 1210, 1220, 1230), "hint": "Line 612 is LET v=ABS (l-n). Line 1230 is like line 1220, but with n+1.",
    "checks": [ROWS, COLS, BOTH, spaces(1010, "l", "lx", "rubs out the laser"), NO_LASER, NO_THING, spaces(1220, "n", "c[(]i[)]", "rubs out the top half"), spaces(1230, r"n\s*[+]\s*1", "c[(]i[)]", "rubs out the bottom half"), PICS, AGAIN, VALID],
    "solution": HIT},
  ]},
 # ---------------------------------------------------------------- 3
 {"id": "shoot-or-catch", "title": "Shoot or Catch",
  "summary": "Let the kind of thing decide what happens, and count your hits and the astronauts you save.",
  "steps": [
   {"type": "learn", "title": "Good shot or bad shot?",
    "html": "<p>Now all three kinds fall again. You must choose: shoot it or catch it?</p><p>The array <code>t</code> knows the kind, and <code>k</code> holds it. So <code>IF</code> can decide:</p><ul><li><code>k&lt;3</code> is a meteor (1) or an alien (2). Add 1 to <code>hits</code>.</li><li><code>k=3</code> is an astronaut. That is a bad shot, so reset <code>saved</code>.</li></ul><!--term-->",
    "terms": [T7["Reset"]], "image": img("shoot-or-catch"), "code": L("10 LET hits=0", "20 LET saved=5", "30 FOR k=1 TO 3", "40 IF k=3 THEN LET saved=0", "50 IF k<3 THEN LET hits=hits+1", "60 NEXT k", '70 PRINT "Hits ";hits', '80 PRINT "Saved ";saved'),
    "after": "<ul><li>This program shoots one thing of each kind.</li><li>The meteor and the alien give 2 hits.</li><li>The astronaut resets <code>saved</code>, so 5 becomes 0.</li></ul>",
    "cheat": [{"code": "IF k=3 THEN LET saved=0", "say": "You shot an astronaut: reset the counter."}, {"code": "IF k<3 THEN LET hits=hits+1", "say": "You shot a meteor or an alien: add 1."}], "remember": REM7[3]},
   {"type": "learn", "title": "Catch an astronaut",
    "html": "<p>To catch an astronaut, touch it with the ship. Lines 615 to 617 look for that, and jump to line 1100. They are ready for you, and Lesson 4 explains them.</p><p>At line 1100, use <code>k</code> again. An astronaut adds 1 to <code>saved</code>. For now, the program skips meteors and aliens.</p>",
    "code": L("10 LET saved=0", "20 FOR i=1 TO 6", "30 LET k=INT (RND*3)+1", '40 PRINT "Touched kind ";k', "50 IF k<3 THEN GO TO 80", "60 LET saved=saved+1", '70 PRINT "  Saved ";saved', "80 NEXT i"),
    "after": "<ul><li>Line 50 skips lines 60 and 70 for a meteor or an alien.</li><li>Run it again. The kinds change, and so does the counter.</li></ul>",
    "cheat": [{"code": "LET saved=saved+1", "say": "One more astronaut is safe."}]},
   {"type": "learn", "title": "Counters on the screen",
    "html": "<p>Row 0 shows the counters. Print the words <strong>once</strong>, at the start. After a hit or a catch, print only the new number.</p><p>Be careful when a number gets shorter. If 10 becomes 0, the new 0 covers only the 1. Print a <strong>space</strong> after the number to rub out the old digit.</p><p>The falling things now start at row <strong>2</strong>, so they do not rub out the counters.</p>",
    "image": img("counter-needs-a-space"), "code": L('10 PRINT AT 0,11;"SAVED"', "20 FOR s=8 TO 10", "30 PRINT AT 0,17;s", "40 PAUSE 25", "50 NEXT s", "60 PRINT AT 0,17;0", "70 PAUSE 75", '80 PRINT AT 0,17;0;" "'),
    "after": "<ul><li>After 10, line 60 prints 0, but you see 00 on the screen.</li><li>Then line 80 prints 0 and a space, and the screen is right.</li></ul>",
    "cheat": [{"code": 'PRINT AT 0,17;saved;" "', "say": "Shows the number, and rubs out an old digit after it."}]},
   quiz("The laser hits an alien. What changes?", ["hits goes up by 1", "saved goes up by 1", "saved goes back to 0", "Nothing changes"], 1, "An alien is kind 2, and 2 is less than 3. So the program adds 1 to hits."),
   quiz("What will this program show?", ["1", "5", "0", "4"], 3, "k is 3, so line 30 resets saved to 0. Then line 40 adds 1.", predict=True, code=L("10 LET saved=4", "20 LET k=3", "30 IF k=3 THEN LET saved=0", "40 LET saved=saved+1", "50 PRINT saved")),
   quiz("Why do the falling things now start at row 2?", ["So they do not rub out the counters", "So they fall faster", "So the laser cannot miss them", "So the ship can reach them"], 0, "The counters are on row 0. A thing that starts at row 0 would cover them."),
   true_false("To reset a counter means to add 1 to it.", False, "False. Reset means that you put it back to its start value. For saved, that is 0."),
   {"type": "fill", "ask": "Complete the lines that run after a hit.", "code": L("10 IF k=[[3]] THEN LET saved=[[0]]", "20 IF k<3 THEN LET [[hits]]=hits+1"), "extra": ["lives", "1"],
    "explain": "Kind 3 is the astronaut, so saved goes back to 0. The other kinds add 1 to hits."},
   {"type": "code", "title": "Spot the bug: SAVED 00",
    "html": "<p>The counter goes from 10 to 0, so the screen should show <strong>SAVED 0</strong>. It shows <strong>SAVED 00</strong>. Fix line 40.</p>",
    "starter": L("10 LET saved=10", '20 PRINT AT 0,0;"SAVED ";saved', "30 LET saved=0", "40 PRINT AT 0,6;saved"), "hint": "Print one more character after the number, to cover the old digit.",
    "checks": [is_line(40, r'PRINT\s+AT\s+0\s*,\s*6\s*;\s*saved\s*;\s*" +"', "prints a space after the number", 'PRINT AT 0,6;saved;" "'), is_line(30, r"LET\s+saved\s*=\s*0", "still resets saved", "LET saved=0"), VALID],
    "solution": L("10 LET saved=10", '20 PRINT AT 0,0;"SAVED ";saved', "30 LET saved=0", '40 PRINT AT 0,6;saved;" "')},
   {"type": "code", "title": "Your turn: count hits and astronauts",
    "html": "<p>The words HITS and SAVED are ready, and so are the lines that find a touch. Line 611 now goes to line 615, because the ship check comes after the laser check. Add the counters:</p>"
            "<ol><li>Line 230 sets <code>hits</code> to <strong>0</strong>, and line 240 sets <code>saved</code> to <strong>0</strong>.</li><li>Line 1030: if <code>k</code> is <strong>3</strong>, set <code>saved</code> to <strong>0</strong>.</li><li>Line 1040: if <code>k</code> is less than <strong>3</strong>, add 1 to <code>hits</code>.</li>"
            "<li>Line 1110: if <code>k</code> is less than <strong>3</strong>, go to line <strong>620</strong>.</li><li>Line 1120 adds 1 to <code>saved</code>.</li><li>Line 1250 prints <code>hits</code> at row <strong>0</strong>, column <strong>5</strong>.</li><li>Line 1260 prints <code>saved</code> at row <strong>0</strong>, column <strong>17</strong>, with a space after it.</li></ol>" + PLAY,
    "starter": without(COUNT, 230, 240, 1030, 1040, 1110, 1120, 1250, 1260), "hint": 'Line 1030 is IF k=3 THEN LET saved=0. Line 1260 is PRINT AT 0,17;saved;" ".',
    "checks": [let(230, "hits", "0", "starts the hits"), let(240, "saved", "0", "starts the saved counter"), RESET, ADD_HIT, when(1110, r"k\s*<\s*3", r"GO\s*TO\s+620", "skips meteors and aliens", "IF k<3 THEN GO TO 620"), ADD_SAVED,
               is_line(1250, r"PRINT\s+AT\s+0\s*,\s*5\s*;\s*hits", "shows the hits", "PRINT AT 0,5;hits"), is_line(1260, r'PRINT\s+AT\s+0\s*,\s*17\s*;\s*saved\s*;\s*" +"', "shows the astronauts", 'PRINT AT 0,17;saved;" "'),
               played(1, "SAVED 1", "Catching an astronaut shows SAVED 1", "An astronaut that lands on the ship should change SAVED. Look at lines 1110 to 1130 and line 1260."), AGAIN, VALID],
    "solution": COUNT},
  ]},
 # ---------------------------------------------------------------- 4
 {"id": "watch-out", "title": "Watch Out!",
  "summary": "Find out when something touches the ship, take a life for a crash and flash the border red.",
  "steps": [
   {"type": "learn", "title": "Is it at the ship?",
    "html": "<p>The ship is on rows 20 and 21. A falling thing has two rows, <code>n</code> and <code>n+1</code>. So it can touch the ship only when <code>n</code> is <strong>19</strong> or more.</p><p>If <code>n</code> is less than 19, skip the check. If not, compare the columns. The rows are close already, so you need only <code>h</code>.</p>",
    "image": img("only-near-the-bottom"), "code": L("10 LET x=15", "20 LET c=16", "30 FOR n=17 TO 20", "40 IF n<19 THEN GO TO 70", "50 LET h=ABS (x-c)", '60 IF h<2 THEN PRINT "Touch at ";n', "70 NEXT n"),
    "after": "<ul><li>Rows 17 and 18 are too high, so line 40 skips them.</li><li>Change <code>c</code> to 20 in line 20. The thing now falls beside the ship, so nothing shows.</li></ul>",
    "cheat": [{"code": "615 IF n<19 THEN GO TO 620", "say": "Too high to touch the ship: skip the check."}]},
   {"type": "learn", "title": "Lose a life",
    "html": "<p>A crash must be easy to see. Make the border red, wait a moment, and make it black again. <code>PAUSE 10</code> is a fifth of a second.</p><p>The whole game stands still for this short time, so the player feels the crash.</p>",
    "image": img("lose-a-life"), "code": FLASH, "after": "<ul><li>Line 40 takes one life away.</li><li>Lines 50 to 70 flash the border.</li><li>Try <code>BORDER 6</code> for a yellow flash.</li></ul>",
    "cheat": [{"code": "BORDER 2\nPAUSE 10\nBORDER 0", "say": "A short red flash around the screen."}]},
   {"type": "learn", "title": "A crash or a catch?",
    "html": "<p>An astronaut that touches the ship is good. A meteor or an alien is bad. So line 1110 chooses the path:</p><ul><li><code>k&lt;3</code>: jump to line 1140 and lose a life.</li><li>If not, go on to line 1120 and save an astronaut.</li></ul><p>After line 1120, jump <strong>over</strong> the crash lines. If you forget this, a catch costs a life too!</p>",
    "image": img("crash-or-catch"), "code": L("10 LET saved=0", "20 LET lives=3", "30 FOR k=1 TO 3", "40 IF k<3 THEN GO TO 70", "50 LET saved=saved+1", "60 GO TO 80", "70 LET lives=lives-1", "80 NEXT k", '90 PRINT "Saved ";saved', '100 PRINT "Lives ";lives'),
    "after": "<ul><li>The meteor and the alien take two lives. The astronaut is saved.</li><li>Delete line 60 and run it again. Now lives is 0, because the astronaut took a life too.</li></ul>", "remember": REM7[4]},
   quiz("A meteor is at row 12, in the same column as the ship. What does line 615 do?", ["It skips the ship check", "It takes a life", "It adds 1 to saved", "It moves the ship"], 2, "12 is less than 19, so the meteor is too high to touch the ship."),
   quiz("What will this program show?", ["2", "3", "1", "0"], 0, "Only k=2 is less than 3, so only one life is lost.", predict=True, code=L("10 LET lives=3", "20 FOR k=2 TO 4", "30 IF k<3 THEN LET lives=lives-1", "40 NEXT k", "50 PRINT lives")),
   quiz("What is line 1130, GO TO 1200, for?", ["It jumps over the crash lines after a catch", "It jumps back to the start after a game ends", "It jumps to the crash lines so a life is lost", "It waits for 1200 frames before the next catch"], 1, "Without it, the program goes on to line 1140, and a catch costs a life."),
   true_false("An astronaut that touches the ship takes one life.", False, "False. An astronaut adds 1 to saved. Only meteors and aliens take a life."),
   {"type": "fill", "ask": "Complete the crash lines. The border is red for a moment.", "code": L("1140 LET lives=[[lives-1]]", "1150 BORDER [[2]]", "1160 [[PAUSE]] 10", "1170 BORDER [[0]]"), "extra": ["lives+1", "STOP"],
    "explain": "Take one life, make the border red (2), wait, and make it black (0) again."},
   {"type": "code", "title": "Spot the bug: red for ever",
    "html": "<p>After the crash, the border should be <strong>black</strong> again, but it stays red. Add <strong>one</strong> line in the right place.</p>",
    "starter": without(FLASH, 70), "hint": "Wait first, then change the border. Your new line goes after line 60. Black is colour 0.",
    "checks": [is_line(50, r"BORDER\s+2", "still makes the border red", "BORDER 2"), is_line(60, r"PAUSE\s+10", "still waits", "PAUSE 10"), colour("border", 0, "The border is black at the end", "Add BORDER 0 after line 60."), has("Lives 2", "Shows Lives 2", "Keep the other lines as they were."), VALID],
    "solution": FLASH},
   {"type": "code", "title": "Your turn: crash!",
    "html": "<p>Now a meteor or an alien takes a life. Write the ship check and the crash:</p><ol><li>Line 250 sets <code>lives</code> to <strong>3</strong>.</li><li>Line 615: if <code>n</code> is less than <strong>19</strong>, go to line <strong>620</strong>.</li><li>Line 616 puts the distance between <code>x</code> and <code>c(i)</code> in <code>h</code>.</li>"
            "<li>Line 617: if <code>h</code> is less than <strong>2</strong>, go to line <strong>1100</strong>.</li><li><strong>Change</strong> line 1110, so that it goes to line <strong>1140</strong>.</li><li>Line 1140 takes 1 from <code>lives</code>.</li><li>Lines 1150 to 1170 make the border red (<strong>2</strong>), wait <strong>10</strong>, and make it black (<strong>0</strong>).</li></ol>"
            + PLAY + "<p>The game does not show your lives yet, and it does not end. That comes in Lesson 5.</p>",
    "starter": without(COUNT, 615, 616, 617), "hint": "Line 616 is LET h=ABS (x-c(i)). Line 1110 is IF k<3 THEN GO TO 1140.",
    "checks": [let(250, "lives", "3", "gives you 3 lives"), when(615, r"n\s*<\s*19", r"GO\s*TO\s+620", "skips things that are too high", "IF n<19 THEN GO TO 620"), SHIP_COLS, TO1100, TO1140, LESS,
               is_line(1150, r"BORDER\s+2", "makes the border red", "BORDER 2"), is_line(1160, r"PAUSE\s+10", "waits a moment", "PAUSE 10"), is_line(1170, r"BORDER\s+0", "makes the border black", "BORDER 0"), PICS, AGAIN, VALID],
    "solution": CRASH},
  ]},
 # ---------------------------------------------------------------- 5
 {"id": "three-lives", "title": "Three Lives",
  "summary": "Show the lives on the screen, and end the game when the last life is gone.",
  "steps": [
   {"type": "learn", "title": "Go on or stop?",
    "html": "<p>After each crash, the program asks one question: are there any lives left?</p><ul><li>If <code>lives</code> is more than 0, the game goes on.</li><li>If not, the program goes to the next line. It shows GAME OVER and stops.</li></ul>",
    "image": img("lives-or-game-over"), "code": L("10 LET lives=3", '20 PRINT AT 0,22;"LIVES"', "30 PRINT AT 0,28;lives", "40 PAUSE 50", "50 LET lives=lives-1", "60 PRINT AT 0,28;lives", "70 IF lives>0 THEN GO TO 40", '80 PRINT AT 10,11;"GAME OVER"', "90 STOP"),
    "after": "<ul><li>One life goes away every second.</li><li>Line 60 shows the new number <strong>before</strong> line 70 asks the question. So the player sees the 0.</li></ul>",
    "cheat": [{"code": "IF lives>0 THEN GO TO 620", "say": "The game goes on while you have lives."}], "remember": REM7[5]},
   {"type": "learn", "title": "Put GAME OVER in the middle",
    "html": "<p>A row has 32 columns, and GAME OVER has 9 characters, because the space counts too. So 32-9 = 23 columns are free. Half of them go before the text.</p>",
    "image": img("game-over-in-the-middle"), "code": L("10 LET c=INT ((32-9)/2)", '20 PRINT "Column ";c', '30 PRINT AT 10,c;"GAME OVER"'),
    "after": "<ul><li>Half of 23 is 11.5. <code>INT</code> gives 11.</li><li>Use the same sum for any text. Change 9 to the number of characters.</li></ul>",
    "cheat": [{"code": 'PRINT AT 10,11;"GAME OVER"', "say": "GAME OVER in the middle of the screen."}]},
   quiz("When does the game end?", ["When lives is 0", "When lives is 3", "When saved is 0", "When hits is 3"], 2, "While lives is more than 0, the game goes on."),
   quiz("What will this program show?", ["1, 0, Over", "2, 1, 0, Over", "1, Over", "2, 1, Over"], 3, "Line 20 takes a life before line 30 shows it. So you see 1 and 0. Then the program goes on to line 50.", predict=True, code=L("10 LET lives=2", "20 LET lives=lives-1", "30 PRINT lives", "40 IF lives>0 THEN GO TO 20", '50 PRINT "Over"')),
   quiz("The text READY has 5 characters. Which column puts it in the middle?", ["13", "5", "16", "27"], 1, "32-5 is 27. Half of 27 is 13.5, and INT gives 13."),
   true_false("The program should show the new number of lives before it checks for game over.", True, "True. If it checks first, the screen still shows LIVES 1 when the game ends."),
   {"type": "fill", "ask": "Complete the end of the game.", "code": L("10 IF lives>[[0]] THEN [[GO TO]] 620", '20 PRINT AT 10,[[11]];"GAME OVER"', "30 [[STOP]]"), "extra": ["RUN", "3"],
    "explain": "While lives is more than 0, go back to the game. If not, show GAME OVER in the middle, and STOP."},
   {"type": "code", "title": "Spot the bug: one crash too many",
    "html": "<p>The player has 3 lives, so <strong>Crash!</strong> should show 3 times. It shows 4 times. Fix line 40.</p>",
    "starter": swap(LAST, "lives>0", "lives>=0"), "hint": "When lives is 0, the game should end. Does >= let the program go on when lives is 0?",
    "checks": [is_line(10, r"LET\s+lives\s*=\s*3", "still gives 3 lives", "LET lives=3"), when(40, r"(lives\s*>\s*0|lives\s*>=\s*1|lives\s*<>\s*0)", r"GO\s*TO\s+20", "goes on only while there are lives", "IF lives>0 THEN GO TO 20"), order(["Crash", "Crash", "Crash", "GAME OVER"], "Shows three crashes, then GAME OVER", "Keep the other lines as they were."), VALID],
    "solution": LAST},
   {"type": "code", "title": "Your turn: game over",
    "html": "<p>Show the lives, and give the game an end:</p><ol><li>Line 290 prints <strong>LIVES 3</strong> at row <strong>0</strong>, column <strong>22</strong>.</li><li>Line 1270 prints <code>lives</code> at row <strong>0</strong>, column <strong>28</strong>.</li><li><strong>Change</strong> line 1280, so that it goes to line 620 only if <code>lives</code> is more than <strong>0</strong>.</li>"
            "<li>Line 1290 prints <strong>GAME OVER</strong> at row <strong>10</strong>, column <strong>11</strong>.</li><li>Line 1300 stops the program.</li></ol>" + PLAY + "<p>After the last crash, part of the ship is gone, because it was hit. To play again, press Run.</p>",
    "starter": CRASH, "hint": 'Line 290 is PRINT AT 0,22;"LIVES 3". Line 1280 is IF lives>0 THEN GO TO 620.',
    "checks": [at(0, 22, "LIVES", "Shows LIVES at row 0, column 22", 'Line 290 should be PRINT AT 0,22;"LIVES 3".'), is_line(1270, r"PRINT\s+AT\s+0\s*,\s*28\s*;\s*lives", "shows the new number", "PRINT AT 0,28;lives"), GO_ON,
               is_line(1290, r'PRINT\s+AT\s+10\s*,\s*11\s*;\s*"\s*GAME OVER\s*"', "shows GAME OVER", 'PRINT AT 10,11;"GAME OVER"'), is_line(1300, "STOP", "ends the game", "STOP"),
               played(3, "GAME OVER", "The game ends after three crashes", "Three crashes should end the game. Look at lines 1140 and 1280."), VALID],
    "solution": OVER},
  ]},
 # ---------------------------------------------------------------- 6
 {"id": "section-7-quiz-and-project", "title": "Section 7 Quiz and Project",
  "summary": "Check what you know about touching and counting, then build a real game with hits, catches and lives.",
  "steps": [
   quiz("What does ABS do?", ["Removes the minus sign", "Rounds a number down", "Picks a random number", "Adds two numbers"], 1, "ABS gives the size of a number. So ABS (5-8) is 3."),
   quiz("What will this program show?", ["6", "-6", "14", "10"], 0, "4-10 is -6, and ABS makes it 6.", predict=True, code=L("10 LET a=4", "20 LET b=10", "30 PRINT ABS (a-b)")),
   quiz("What is a collision in a game?", ["Two things touch each other", "The game is over", "A thing leaves the screen", "Two keys are pressed together"], 3, "When the laser hits a meteor, or a meteor hits the ship, there is a collision."),
   true_false("The laser hits a meteor if the rows OR the columns are close.", False, "False. The rows AND the columns must be close."),
   quiz("You have saved 6 astronauts. Then you shoot one. What does SAVED show?", ["0", "5", "7", "6"], 2, "A bad shot resets the counter. It goes back to 0."),
   quiz("What will this program show?", ["2, 1", "3, 0", "1, 2", "2, 3"], 1, "Kinds 1 and 2 are hits. Kind 3 is an astronaut, so saved is 1.", predict=True,
        code=L("10 LET hits=0", "20 LET saved=0", "30 FOR k=1 TO 3", "40 IF k<3 THEN LET hits=hits+1", "50 IF k=3 THEN LET saved=saved+1", "60 NEXT k", "70 PRINT hits", "80 PRINT saved")),
   quiz("A thing is hit. Why does t(i) become 0?", ["So a new thing can start in that place", "So the thing moves to row 0", "So the thing turns black", "So the loop starts again"], 3, "0 means that the place is empty. Then the program can start a new thing there."),
   true_false("The program checks the ship only when a thing is near the bottom.", True, "True. The ship is on rows 20 and 21, so a thing above row 19 cannot touch it."),
   {"type": "fill", "ask": "Complete the ship check. The ship is at column x, and thing i is at column c(i).", "code": L("615 IF n<[[19]] THEN GO TO 620", "616 LET h=[[ABS]] ([[x]]-c(i))", "617 IF h<[[2]] THEN GO TO 1100"), "extra": ["lx", "31"],
    "explain": "Things above row 19 are too high. For the others, h is the distance between the columns, and less than 2 means touch."},
   {"type": "fill", "ask": "Complete the lines for a touch. An astronaut must not cost a life.", "code": L("1110 IF k<[[3]] THEN GO TO [[1140]]", "1120 LET [[saved]]=saved+1", "1130 GO TO [[1200]]", "1140 LET lives=lives-1"), "extra": ["hits", "1"],
    "explain": "Meteors and aliens jump to line 1140. An astronaut adds 1 to saved, and then line 1130 jumps over the crash line."},
   {"type": "code", "project": True, "title": "Project: Hit or catch",
    "html": "<p>Build the whole game. It has hits, catches, crashes and an end. The falling things, the ship and the laser are ready. The jobs below tell you <strong>what</strong> each line does. You write the BASIC.</p>"
            "<p><strong>Counters</strong></p><ul><li>Lines 230 and 240 start <code>hits</code> and <code>saved</code> at <strong>0</strong>.</li><li>Line 250 gives the player <strong>3</strong> <code>lives</code>.</li></ul>"
            "<p><strong>Does the laser hit thing i?</strong></p><ul><li>Line 612: <code>v</code> is the distance between the rows <code>l</code> and <code>n</code>.</li><li>Line 613: <code>h</code> is the distance between the columns <code>lx</code> and <code>c(i)</code>.</li><li>Line 614: if both are less than <strong>2</strong>, go to <strong>1000</strong>.</li></ul>"
            "<p><strong>Does thing i touch the ship?</strong></p><ul><li>Line 616: <code>h</code> is the distance between the columns <code>x</code> and <code>c(i)</code>.</li><li>Line 617: if it is less than <strong>2</strong>, go to <strong>1100</strong>.</li></ul>"
            "<p><strong>After a hit</strong></p><ul><li>Line 1020: no laser now, so <code>l</code> is <strong>0</strong>.</li><li>Line 1030: an astronaut (<code>k=3</code>) resets <code>saved</code>.</li><li>Line 1040: a meteor or an alien (<code>k&lt;3</code>) adds 1 to <code>hits</code>.</li></ul>"
            "<p><strong>After a touch</strong></p><ul><li>Line 1110: a meteor or an alien goes to line <strong>1140</strong>.</li><li>Line 1120: an astronaut adds 1 to <code>saved</code>.</li><li>Line 1140: a crash takes 1 from <code>lives</code>.</li></ul>"
            "<p><strong>Then</strong></p><ul><li>Line 1210: the place <code>t(i)</code> is empty again.</li><li>Line 1280: if there are lives left, go back to line <strong>620</strong>.</li></ul>" + PLAY + "<p>How many astronauts can you save?</p>",
    "image": img("hit-or-catch-plan"), "starter": without(OVER, *WRITE),
    "hint": "Every line is in Lessons 2 to 5, with the same number. Line 612 is LET v=ABS (l-n). Line 1280 is IF lives>0 THEN GO TO 620.",
    "checks": [let(230, "hits", "0", "starts the hits"), let(240, "saved", "0", "starts the saved counter"), let(250, "lives", "3", "gives 3 lives"), ROWS, COLS, BOTH, SHIP_COLS, TO1100, NO_LASER, RESET, ADD_HIT, TO1140, ADD_SAVED, LESS, NO_THING, GO_ON,
               played(3, "GAME OVER", "The game ends after three crashes", "Three crashes should end the game. Keep lines 1290 and 1300 as they were."), VALID],
    "solution": OVER},
  ]},
]

if __name__ == "__main__":
    save(7, lessons)
