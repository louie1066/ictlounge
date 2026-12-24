"""Builds content/basic-course/section-8.json (Code Like It's 1982, Section 8 Score, Sound and Power-ups). Run: python3 scripts/make_basic_section8.py
Diagrams: section_8() in scripts/make_basic_diagrams.py. Notes: scripts/make_basic_notes8.py reuses T8, ALT8, REM8 and the programs.
Key word cards and Remember sentences were approved by Mark on 25 Dec 2026 (claude/basic-course-section8-proposal.md).
The game grows from OVER (Section 7). Subroutines: 1200 empties the place, 1240 shows the counters, 1400 explodes, 1500 draws the laser, 1600 gives a power-up.
A sound makes a turn longer, so every BEEP in the game is 0.05 seconds or less. DATA uses lines 800 to 975."""
import make_basic_section1 as s1
from make_basic_section1 import L, has, order, VALID, quiz, true_false, save, img
from make_basic_section3 import at, endless
from make_basic_section4 import GAME, data, picture, without, swap
from make_basic_section6 import LOOP, is_line
from make_basic_section7 import OVER, let, merge, played, when

ALT8 = {
    "go-sub-and-back": "A program with two GO SUB 100 lines. The first arrow goes from line 20 to the subroutine at line 100 and comes back to line 30. The second arrow goes from line 40 to line 100 and comes back to line 50.",
    "three-places-two-jobs": "Three boxes on the left: a hit, a catch and a crash. Arrows go from all three to two subroutines on the right: 1200, empty the place, and 1240, show the counters.",
    "stop-before-a-subroutine": "Two programs side by side. Without STOP, the program runs on into the subroutine, and RETURN gives an error. With STOP before line 100, the program ends in the right place.",
    "points-for-each-kind": "A table of points. A meteor is kind 1, and 10 times 1 is 10 points. An alien is kind 2, and 10 times 2 is 20 points. A saved astronaut gives 50 points. A shot astronaut takes 50 points away.",
    "two-paths-after-a-hit": "Line 1030 asks if k is 3. If no, line 1040 adds 10 times k to the score. If yes, lines 1080 to 1090 reset saved and take 50 points, but the score never goes below 0. Both paths then go to line 1050.",
    "score-on-row-0": "Row 0 of the screen with 32 columns. SCORE starts at column 0 and its number at column 6. SAVED starts at column 12 and its number at column 18. LIVES starts at column 22 and its number at column 28.",
    "two-squares-make-an-explosion": "Two character squares, 160 and 161, make one big explosion. The top half is 160 and then 161. The bottom half is 161 and then 160.",
    "explosion-countdown": "Six small screens in a row. z(i) counts down 5, 4, 3, 2, 1, 0. The explosion shows from 5 to 1. At 0, the place is empty.",
    "sounds-high-and-low": "Three sound effects drawn as steps. An explosion goes down from note 0 to note -12. A catch is one high note, 12. A power-up goes up from note 12 to note 16.",
    "three-in-a-row": "Three yellow astronauts with SAVED 1, SAVED 2 and SAVED 3. After the third one, saved goes back to 0, and the ship gets the double laser.",
    "two-lasers-side-by-side": "Two ships with columns under them. With one laser, w is 1 and the laser fills columns 15 and 16. With two lasers, w is 2 and they fill columns 14 to 17.",
    "how-far-a-hit-can-be": "A table of distances from 0 to 3. With one laser, distances 0 and 1 are a hit. With two lasers, distances 0, 1 and 2 are a hit. The rule is h<=w.",
    "flag-on-or-off": "Two boxes with the name shield. In the first one, the value is 1, the flag is up and the ship is light blue. In the second one, the value is 0, the flag is down and the ship is white.",
    "crash-with-a-shield": "Line 1140 asks if shield is 1. If yes, line 1710 sets shield to 0 and the player keeps all lives. If no, lines 1142 and 1145 take one life and the double laser.",
    "which-power-up": "Line 1620 asks if lasers is 2. If no, the player gets the double laser. If yes, the player gets the shield.",
    "power-up-plan": "The plan for Power up! 1, set the score, lasers and shield. 2, points for a hit. 3, explosions with a sound. 4, the double laser. 5, the shield. The screen shows SCORE 320, DOUBLE LASER and SHIELD above a light blue ship with two lasers.",
}
s1.ALT.update(ALT8)   # img() looks here

T8 = {
    "Subroutine": {"word": "Subroutine", "say": "A part of a program that does one job. You can use it from many places.", "eg": "Lines 1200 to 1235"},
    "GO SUB": {"word": "GO SUB", "say": "Jumps to a subroutine and remembers where to come back to.", "eg": "GO SUB 1200", "mark": "GO SUB"},
    "RETURN": {"word": "RETURN", "say": "Ends a subroutine. The program goes back and carries on after the <code>GO SUB</code>.", "eg": "1235 RETURN", "mark": "RETURN"},
    "Sound effect": {"word": "Sound effect", "say": "A short sound that tells the player what happened.", "eg": "BEEP 0.02,-12"},
    "Power-up": {"word": "Power-up", "say": "Something you win in a game that helps you for a time.", "eg": "Double laser"},
    "Flag": {"word": "Flag", "say": "A variable that remembers yes or no. 1 means yes, and 0 means no.", "eg": "LET shield=1", "mark": "1"},
}

REM8 = {
    1: ["<code>GO SUB</code> jumps to a subroutine, and <code>RETURN</code> comes back.", "Write a job once, and use it from many places.", "Put <code>STOP</code> or <code>GO TO</code> before a subroutine, so the program does not run into it by mistake."],
    2: ["A meteor gives 10 points, an alien 20 and a saved astronaut 50.", "If you shoot an astronaut, you lose 50 points.", "The score never goes below 0."],
    3: ["An explosion is kind 5. It stays for a few turns, and then the place is empty.", "The game waits while <code>BEEP</code> plays, so keep sounds short."],
    4: ["Save 3 astronauts in a row to get the double laser.", "A crash takes the double laser away."],
    5: ["<code>shield</code> is 1 when the shield is on, and 0 when it is off.", "The shield takes one crash for you. Then it is gone."],
}

# ---------- The programs. Each lesson starts from the one before ----------
SUBS = merge(OVER, L("1050 GO SUB 1200", "1060 GO SUB 1240", "1070 GO TO 620", "1130 GO SUB 1200", "1132 GO SUB 1240", "1134 GO TO 620", "1180 GO SUB 1200", "1185 GO SUB 1240", "1190 IF lives>0 THEN GO TO 620", "1195 GO TO 1290", "1235 RETURN", "1280 RETURN"))   # lesson 1
POINTS = merge(SUBS, L("230 LET score=0", '270 PRINT AT 0,0;"SCORE 0"', '280 PRINT AT 0,12;"SAVED 0"', "1030 IF k=3 THEN GO TO 1080", "1040 LET score=score+10*k", "1080 LET saved=0", "1085 LET score=score-50", "1090 IF score<0 THEN LET score=0", "1095 GO TO 1050",
                       "1125 LET score=score+50", '1250 PRINT AT 0,6;score;" "', '1260 PRINT AT 0,18;saved;" "'))   # lesson 2
BOOM = merge(POINTS, L("40 FOR n=0 TO 143", "80 DIM u$(5,2)", "90 DIM d$(5,2)", "152 LET u$(5)=CHR$ 160+CHR$ 161", "154 LET d$(5)=CHR$ 161+CHR$ 160", "195 DIM z(6)", "425 IF k=5 THEN GO TO 1900", "1050 GO SUB 1400", "1128 BEEP 0.04,12", "1180 GO SUB 1400",
                       "1400 REM Explode", "1410 LET t(i)=5", "1420 LET z(i)=5", "1430 INK 6", "1440 PRINT AT n,c(i);u$(5)", "1450 PRINT AT n+1,c(i);d$(5)", "1460 BEEP 0.02,0", "1470 BEEP 0.02,-12", "1480 RETURN",
                       "1900 REM An explosion waits", "1910 LET z(i)=z(i)-1", "1920 LET n=INT y(i)", "1930 IF z(i)=0 THEN GO SUB 1200", "1940 GO TO 620"), data(GAME[128:144], 960, 5))   # lesson 3
DOUBLE = merge(BOOM, L("255 LET lasers=1", "347 LET w=lasers", '370 LET b$="  "', "372 GO SUB 1500", '395 LET b$="||"', "397 GO SUB 1500", "612 IF ABS (l-n)>1 THEN GO TO 615", "614 IF h<=w THEN GO TO 1000", '1010 LET b$="  "', "1015 GO SUB 1500", "1131 IF saved=3 THEN GO SUB 1600", "1145 LET lasers=1", '1147 PRINT AT 1,0;"            "',
                       "1500 REM Draw the laser", "1510 PRINT AT l,lx;b$", "1520 IF w=1 THEN RETURN", "1530 IF lx=0 THEN GO TO 1550", "1540 PRINT AT l,lx-1;b$", "1550 IF lx=30 THEN RETURN", "1560 PRINT AT l,lx+1;b$", "1570 RETURN",
                       "1600 REM A power-up", "1610 LET saved=0", "1650 LET lasers=2", "1660 INK 5", '1670 PRINT AT 1,0;"DOUBLE LASER"', "1680 BEEP 0.05,12", "1690 BEEP 0.05,16", "1695 RETURN"))   # lesson 4
SHIELD = merge(DOUBLE, L("257 LET shield=0", "630 INK 7-2*shield", "1140 IF shield=1 THEN GO TO 1700", "1142 LET lives=lives-1", "1620 IF lasers=2 THEN GO TO 1800", "1700 REM The shield is hit", "1710 LET shield=0", '1720 PRINT AT 1,26;"      "', "1730 GO SUB 1400", "1740 GO SUB 1240", "1750 GO TO 620",
                         "1800 REM Shield on", "1810 LET shield=1", "1820 INK 5", '1830 PRINT AT 1,26;"SHIELD"', "1840 BEEP 0.05,12", "1850 BEEP 0.05,19", "1860 RETURN"))   # lesson 5, and the project
WRITE = (230, 255, 257, 614, 630, 1040, 1085, 1090, 1125, 1131, 1140, 1142, 1145, 1410, 1420, 1610, 1620, 1650, 1710, 1810, 1910, 1930)   # the lines of the project that the learner writes

PICS5 = picture("a", GAME[:144], "All five pictures are loaded", "Keep lines 40 to 70 and the DATA lines as they were.")
AGAIN = endless(True, LOOP, "Keep line 710 as GO TO 300.")


def sub(n, to, what):
    return is_line(n, rf"GO\s*SUB\s+{to}", what, f"GO SUB {to}")


def back(n, what):
    return is_line(n, "RETURN", what, "RETURN")


ADD_HIT = let(1040, "score", r"(score\s*\+\s*(10\s*\*\s*k|k\s*\*\s*10)|10\s*\*\s*k\s*\+\s*score)", "adds the points for a hit", "score+10*k")
LOSE = let(1085, "score", r"score\s*-\s*50", "takes 50 points", "score-50")
FLOOR = when(1090, r"score\s*<\s*0", r"LET\s+score\s*=\s*0", "stops the score at 0", "IF score<0 THEN LET score=0")
ADD_CATCH = let(1125, "score", r"score\s*\+\s*50", "adds the points for a catch", "score+50")
KIND5, TURNS = let(1410, "t[(]i[)]", "5", "makes the thing an explosion"), let(1420, "z[(]i[)]", "5", "starts the countdown")
DOWN = let(1910, "z[(]i[)]", r"z\s*[(]\s*i\s*[)]\s*-\s*1", "counts down", "z(i)-1")
GONE = when(1930, r"z\s*[(]\s*i\s*[)]\s*=\s*0", r"GO\s*SUB\s+1200", "empties the place at the end", "IF z(i)=0 THEN GO SUB 1200")
WIDE = when(614, r"h\s*(<=\s*w|<\s*(1\s*\+\s*w|w\s*\+\s*1))", r"GO\s*TO\s+1000", "uses the width of the laser", "IF h<=w THEN GO TO 1000")
THREE = when(1131, r"saved\s*(=|>=)\s*3", r"GO\s*SUB\s+1600", "gives a power-up for 3 astronauts", "IF saved=3 THEN GO SUB 1600")
ONE_L, LOSE_L = let(255, "lasers", "1", "starts with one laser"), let(1145, "lasers", "1", "takes the double laser away")
COUNT_0, TWO_L = let(1610, "saved", "0", "starts the count again"), let(1650, "lasers", "2", "gives the double laser")
S_START, S_OFF, S_ON = let(257, "shield", "0", "starts with no shield"), let(1710, "shield", "0", "takes the shield away"), let(1810, "shield", "1", "turns the shield on")
S_INK = is_line(630, r"INK\s+(7\s*-\s*(2\s*\*\s*shield|shield\s*\*\s*2))", "colours the ship", "INK 7-2*shield")
S_ASK = when(1140, r"shield\s*(=\s*1|>\s*0)", r"GO\s*TO\s+1700", "looks at the shield first", "IF shield=1 THEN GO TO 1700")
LIFE = let(1142, "lives", r"lives\s*-\s*1", "takes one life", "lives-1")
S_NEXT = when(1620, r"lasers\s*=\s*2", r"GO\s*TO\s+1800", "gives the shield as the next power-up", "IF lasers=2 THEN GO TO 1800")
PLAY = "<p>Then press Run and play. Hold <strong>o</strong> or <strong>p</strong> to move, and press <strong>space</strong> to fire. On a phone or tablet, use the buttons under the screen.</p>"

CARDS = L('10 PRINT "Meteor"', "20 GO SUB 100", '30 PRINT "Alien"', "40 GO SUB 100", "50 STOP", "100 REM Draw a line", '110 PRINT "----------"', "120 RETURN")
FLY = L("10 LET lx=15", "20 LET w=2", "30 FOR l=20 TO 2 STEP -2", '40 LET b$="||"', "50 GO SUB 100", "60 PAUSE 5", '70 LET b$="  "', "80 GO SUB 100", "90 NEXT l", "95 STOP", "100 REM Draw the laser", "110 PRINT AT l,lx;b$", "120 IF w=1 THEN RETURN", "130 PRINT AT l,lx-1;b$", "140 PRINT AT l,lx+1;b$", "150 RETURN")
WAIT = L("10 LET z=5", '20 PRINT "Boom ";z', "30 LET z=z-1", "40 IF z>0 THEN GO TO 20", '50 PRINT "Empty"')
SAFE = L("10 LET lives=3", "20 LET shield=1", "30 FOR i=1 TO 3", "40 IF shield=1 THEN GO TO 70", "50 LET lives=lives-1", "60 GO TO 80", "70 LET shield=0", '80 PRINT "Lives ";lives', "90 NEXT i")
FLOOR0 = L("10 LET score=20", "20 LET score=score-50", "30 IF score<0 THEN LET score=0", '40 PRINT "Score is ";score')

lessons = [
 # ---------------------------------------------------------------- 1
 {"id": "write-it-once", "title": "Write It Once",
  "summary": "Use GO SUB and RETURN to write a job once and use it from many places.",
  "steps": [
   {"type": "learn", "title": "Go there and come back",
    "html": "<p>Sometimes a program needs the same job in many places. You could type the same lines again and again. A subroutine is a better way.</p><!--term--><!--term--><!--term-->",
    "terms": [T8["Subroutine"], T8["GO SUB"], T8["RETURN"]], "image": img("go-sub-and-back"), "code": CARDS,
    "after": "<ul><li>Lines 100 to 120 are the subroutine. It draws a line.</li><li>Line 20 jumps to line 100. <code>RETURN</code> then goes back to line 30.</li><li>Line 40 uses the same subroutine again. This time, <code>RETURN</code> goes back to line 50.</li></ul>",
    "cheat": [{"code": "GO SUB 100", "say": "Do the job at line 100, then come back."}, {"code": "RETURN", "say": "The end of a subroutine."}]},
   {"type": "learn", "title": "Why not GO TO?",
    "html": "<p><code>GO TO</code> jumps, but it does not remember where it came from. <code>GO SUB</code> does. So one subroutine can help many parts of a program.</p><p>Change the job once, and it changes everywhere. Most languages today have this idea too. Python calls it a <strong>function</strong>.</p>",
    "code": L("10 LET n=5", "20 GO SUB 100", "30 LET n=8", "40 GO SUB 100", "50 STOP", "100 REM Show n and its double", '110 PRINT n;" x 2 = ";n*2', "120 RETURN"),
    "after": "<ul><li>The subroutine uses the variable <code>n</code>. Set <code>n</code> first, and then use <code>GO SUB</code>.</li><li>Change <code>x 2</code> and <code>n*2</code> in line 110 to <code>x 3</code> and <code>n*3</code>. Both answers change.</li></ul>"},
   {"type": "learn", "title": "Do not fall in!",
    "html": "<p>BASIC follows the line numbers. If nothing stops the program, it runs on into the subroutine by mistake. Then <code>RETURN</code> has nowhere to go, and you get an error.</p><p>So put <code>STOP</code> or <code>GO TO</code> before a subroutine.</p>",
    "image": img("stop-before-a-subroutine"), "code": L('10 PRINT "Start"', "20 GO SUB 100", '30 PRINT "End"', "40 STOP", "100 REM The job", '110 PRINT "Job done"', "120 RETURN"),
    "after": "<ul><li>Run it. You see Start, Job done, End.</li><li>Delete line 40 and run it again. The job runs twice, and the yellow box shows the error.</li></ul>", "remember": REM8[1]},
   {"type": "learn", "title": "Two jobs in your game",
    "html": "<p>A hit, a catch and a crash all need the same two jobs:</p><ul><li>Lines 1200 to 1235 empty the place.</li><li>Lines 1240 to 1280 show the counters.</li></ul><p>Now each one is a subroutine. Soon you will need one without the other, so it is good that they are separate.</p>",
    "image": img("three-places-two-jobs")},
   quiz("What does RETURN do?", ["Goes back to just after the GO SUB", "Goes back to the first line", "Ends the whole program", "Runs the subroutine again"], 1, "GO SUB remembers its place, and RETURN goes back there. Then the program carries on."),
   quiz("What will this program show?", ["A, X, B, X", "A, B, X, X", "A, X, B", "A, B"], 3, "Each GO SUB shows X and then comes back.", predict=True, code=L('10 PRINT "A"', "20 GO SUB 100", '30 PRINT "B"', "40 GO SUB 100", "50 STOP", '100 PRINT "X"', "110 RETURN")),
   quiz("Why is there a STOP before a subroutine?", ["So the program does not run into it", "So the subroutine runs only once", "So the screen is clear", "So the variables go back to 0"], 0, "Without STOP or GO TO, the program goes on to the next line, and that is the subroutine."),
   true_false("Two GO SUB lines can use the same subroutine.", True, "True. That is what subroutines are for. Each time, RETURN goes back to the right place."),
   {"type": "fill", "ask": "Complete the program. It plays the same two notes twice.", "code": L("10 [[GO SUB]] 50", "20 PAUSE 25", "30 GO SUB [[50]]", "40 [[STOP]]", "50 BEEP 0.2,0", "60 BEEP 0.2,7", "70 [[RETURN]]"), "extra": ["NEXT", "70"],
    "explain": "The subroutine starts at line 50 and ends with RETURN. STOP keeps the program from running into it a third time."},
   {"type": "code", "title": "Spot the bug: one line too many",
    "html": "<p>The program should show <strong>Meteor</strong> and <strong>Alien</strong>, with a line under each one. It shows a third line and then an error. Run it and read the yellow box. Then add <strong>one</strong> line.</p>",
    "starter": without(CARDS, 50), "hint": "What does the program do after line 40? Your new line goes between line 40 and line 100.",
    "checks": [sub(20, 100, "still uses the subroutine"), sub(40, 100, "still uses the subroutine"), back(120, "still ends the subroutine"), order(["Meteor", "----------", "Alien", "----------"], "Shows both names with lines", "Keep the other lines as they were."), VALID],
    "solution": CARDS},
   {"type": "code", "title": "Your turn: tidy your game",
    "html": "<p>This is your game from Section 7. The crash lines, 1180 to 1195, use the subroutines already. Now finish the subroutines, and use them for a hit and a catch:</p>"
            "<ol><li>Line 1235 ends the first subroutine.</li><li>Line 1280 ends the second one. (It was the <code>IF</code> line for GAME OVER. That check is now in line 1190.)</li><li><strong>Change</strong> line 1050 to use the subroutine at <strong>1200</strong>.</li><li>Line 1060 uses the subroutine at <strong>1240</strong>.</li><li>Line 1070 goes to line <strong>620</strong>.</li>"
            "<li><strong>Change</strong> line 1130 to use the subroutine at <strong>1200</strong>.</li><li>Line 1132 uses the subroutine at <strong>1240</strong>.</li><li>Line 1134 goes to line <strong>620</strong>.</li></ol>" + PLAY + "<p>The game plays as before. But now it is ready for new parts.</p>",
    "starter": merge(without(SUBS, 1060, 1070, 1132, 1134, 1235), L("1050 GO TO 1200", "1130 GO TO 1200", "1280 IF lives>0 THEN GO TO 620")), "hint": "Lines 1235 and 1280 are both RETURN. Line 1050 is GO SUB 1200.",
    "checks": [back(1235, "ends the first subroutine"), back(1280, "ends the second subroutine"), sub(1050, 1200, "empties the place after a hit"), sub(1060, 1240, "shows the counters after a hit"), is_line(1070, r"GO\s*TO\s+620", "goes back to the loop", "GO TO 620"),
               sub(1130, 1200, "empties the place after a catch"), sub(1132, 1240, "shows the counters after a catch"), is_line(1134, r"GO\s*TO\s+620", "goes back to the loop", "GO TO 620"), played(3, "GAME OVER", "The game still ends after three crashes", "Keep lines 1180 to 1195 as they were."), VALID],
    "solution": SUBS},
  ]},
 # ---------------------------------------------------------------- 2
 {"id": "keep-score", "title": "Keep Score",
  "summary": "Give points for each hit and catch, take points for a bad shot, and show the score.",
  "steps": [
   {"type": "learn", "title": "Different points",
    "html": "<p>A counter adds 1 each time. A score can add more for hard jobs. So the score takes the place of HITS.</p><p>The kind <code>k</code> helps you. <code>10*k</code> gives 10 points for a meteor (kind 1) and 20 for an alien (kind 2).</p>",
    "image": img("points-for-each-kind"), "code": L("10 LET score=0", "20 FOR k=1 TO 2", "30 LET score=score+10*k", '40 PRINT "Kind ";k;": ";score', "50 NEXT k"),
    "after": "<ul><li>The meteor gives 10 points, so the score is 10.</li><li>The alien gives 20 more, so the score is 30.</li><li>One line does the work for both kinds.</li></ul>",
    "cheat": [{"code": "LET score=score+10*k", "say": "10 points for kind 1, and 20 for kind 2."}]},
   {"type": "learn", "title": "Never below 0",
    "html": "<p>If you shoot an astronaut, you lose 50 points. But a score of -20 looks strange. So check the score <strong>after</strong> you take the points away.</p>",
    "code": L("10 LET score=30", "20 LET score=score-50", "30 PRINT score", "40 IF score<0 THEN LET score=0", "50 PRINT score"),
    "after": "<ul><li>Line 30 shows -20.</li><li>Line 40 changes it to 0, and line 50 shows the new score.</li><li>Change line 10 to <code>LET score=80</code>. The answer is 30 both times, because 30 is not below 0.</li></ul>",
    "cheat": [{"code": "IF score<0 THEN LET score=0", "say": "The score cannot go below 0."}]},
   {"type": "learn", "title": "Two paths after a hit",
    "html": "<p>After a hit, line 1030 asks: is it an astronaut?</p><ul><li>If not, line 1040 adds the points.</li><li>If it is, the program jumps to line 1080. It resets <code>saved</code> and takes 50 points.</li></ul><p>Then both paths use the same lines, from 1050.</p>",
    "image": img("two-paths-after-a-hit"), "remember": REM8[2]},
   {"type": "learn", "title": "Make room for the score",
    "html": "<p>A score can have many digits, so it needs more room than HITS. SAVED moves to column 12.</p><p>The score can also get shorter, for example from 100 to 50. So print a space after it.</p>",
    "image": img("score-on-row-0"), "code": L('10 PRINT AT 0,0;"SCORE 100"', '20 PRINT AT 0,12;"SAVED 2"', "30 LET score=100-50", "40 PAUSE 50", '50 PRINT AT 0,6;score;" "'),
    "after": "<ul><li>After one second, the score changes to 50. The space rubs out the last 0.</li><li>Take <code>;\" \"</code> out of line 50 and run it again. Now you see 500!</li></ul>",
    "cheat": [{"code": 'PRINT AT 0,6;score;" "', "say": "Shows the score, and rubs out an old digit."}]},
   quiz("How many points does an alien (kind 2) give?", ["20", "10", "2", "50"], 2, "10*k is 10 x 2, which is 20."),
   quiz("What will this program show?", ["0", "-10", "10", "40"], 1, "40-50 is -10. That is below 0, so line 30 sets the score to 0.", predict=True, code=L("10 LET score=40", "20 LET score=score-50", "30 IF score<0 THEN LET score=0", "40 PRINT score")),
   quiz("You shoot a meteor and an alien, and you save an astronaut. What is your score?", ["80", "50", "30", "60"], 3, "10 for the meteor, 20 for the alien and 50 for the astronaut. That is 80."),
   true_false("If you have 200 points and shoot an astronaut, your score is 0.", False, "False. You lose 50 points, so you have 150. The score is 0 only if it would go below 0."),
   {"type": "fill", "ask": "Complete the lines for a bad shot. Here, s is the score.", "code": L("10 LET saved=[[0]]", "20 LET s=s-[[50]]", "30 IF s[[<]]0 THEN LET s=[[0]]"), "extra": [">", "10"],
    "explain": "A bad shot resets saved and takes 50 points. If the score is less than 0, set it to 0."},
   {"type": "code", "title": "Spot the bug: less than nothing",
    "html": "<p>The score should be <strong>0</strong>, but the program shows <strong>-30</strong>. The lines are right, but their order is wrong. Swap lines 20 and 30.</p>",
    "starter": L("10 LET score=20", "20 IF score<0 THEN LET score=0", "30 LET score=score-50", '40 PRINT "Score is ";score'), "hint": "Take the points away first. Then check if the score is below 0.",
    "checks": [{"type": "code_has", "pattern": r"LET\s+score\s*=\s*score\s*-\s*50", "min": 1, "label": "Still takes 50 points", "fail": "Keep the line LET score=score-50."}, {"type": "code_has", "pattern": r"IF\s+score\s*<\s*0\s+THEN\s+LET\s+score\s*=\s*0", "min": 1, "label": "Still checks the score", "fail": "Keep the line IF score<0 THEN LET score=0."},
               has("Score is 0", "Shows Score is 0", "The check must come after the line that takes 50 points."), VALID],
    "solution": FLOOR0},
   {"type": "code", "title": "Your turn: add the score",
    "html": "<p>Lines 270 and 280 show SCORE and SAVED, and line 1030 chooses the path. Add the points:</p><ol><li>Line 230 sets <code>score</code> to <strong>0</strong>.</li><li>Line 1040 adds <strong>10*k</strong> to <code>score</code>.</li><li>Line 1085 takes <strong>50</strong> from <code>score</code>.</li>"
            "<li>Line 1090: if <code>score</code> is less than <strong>0</strong>, set it to <strong>0</strong>.</li><li>Line 1125 adds <strong>50</strong> to <code>score</code>.</li><li>Line 1250 prints <code>score</code> at row <strong>0</strong>, column <strong>6</strong>, with a space after it.</li></ol>" + PLAY,
    "starter": without(POINTS, 230, 1040, 1085, 1090, 1125, 1250), "hint": 'Line 1040 is LET score=score+10*k. Line 1250 is PRINT AT 0,6;score;" ".',
    "checks": [let(230, "score", "0", "starts the score"), ADD_HIT, LOSE, FLOOR, ADD_CATCH, is_line(1250, r'PRINT\s+AT\s+0\s*,\s*6\s*;\s*score\s*;\s*" +"', "shows the score", 'PRINT AT 0,6;score;" "'),
               played(1, "SCORE 50", "Catching an astronaut shows SCORE 50", "An astronaut that lands on the ship should give 50 points. Look at lines 1125 and 1250."), AGAIN, VALID],
    "solution": POINTS},
  ]},
 # ---------------------------------------------------------------- 3
 {"id": "boom", "title": "Boom!",
  "summary": "Show an explosion for a few turns after each hit, and add short sounds.",
  "steps": [
   {"type": "learn", "title": "Two squares, one explosion",
    "html": "<p>The explosion is a fifth picture. It needs only <strong>two</strong> new squares. The top half is square 1 and then square 2. The bottom half is square 2 and then square 1.</p>",
    "image": img("two-squares-make-an-explosion"), "code": L("10 FOR n=0 TO 15", "20 READ b", '30 POKE USR "a"+n,b', "40 NEXT n", "50 INK 2", "60 PRINT AT 10,15;CHR$ 144", "70 PRINT AT 10,16;CHR$ 145", "80 PRINT AT 11,15;CHR$ 145", "90 PRINT AT 11,16;CHR$ 144", *data(GAME[128:144], 100)),
    "after": "<ul><li>Two squares have 16 rows, so the loop goes from 0 to 15.</li><li>In the game, the first four pictures use squares 144 to 159. So the explosion uses 160 and 161.</li></ul>"},
   {"type": "learn", "title": "Show it for a few turns",
    "html": "<p>The explosion must stay for a moment. But if you use <code>PAUSE</code>, the whole game stands still.</p><p>So the explosion becomes a new kind of thing: <strong>kind 5</strong>. An array called <code>z</code> counts down its turns, and the rest of the game goes on.</p>",
    "image": img("explosion-countdown"), "code": L("10 LET t=5", "20 LET z=5", "30 LET z=z-1", '40 PRINT "Turns left: ";z', "50 IF z=0 THEN LET t=0", "60 IF t=5 THEN GO TO 30", '70 PRINT "The place is empty"'),
    "after": "<ul><li>Line 30 takes 1 from <code>z</code> in each turn.</li><li>When <code>z</code> is 0, line 50 makes the place empty.</li><li>In the game, each of the six places has its own countdown: <code>z(1)</code> to <code>z(6)</code>.</li></ul>",
    "cheat": [{"code": "LET t(i)=5\nLET z(i)=5", "say": "Thing i is now an explosion for 5 turns."}]},
   {"type": "learn", "title": "Short sounds",
    "html": "<p>Sounds help the player to feel what happened.</p><!--term--><p>Notes that go <strong>down</strong> sound like an explosion. Notes that go <strong>up</strong> sound like a prize.</p>",
    "terms": [T8["Sound effect"]], "image": img("sounds-high-and-low"), "code": L('10 PRINT "Explosion"', "20 BEEP 0.02,0", "30 BEEP 0.02,-12", "40 PAUSE 50", '50 PRINT "Prize"', "60 BEEP 0.05,12", "70 BEEP 0.05,16"),
    "after": "<ul><li><code>BEEP 0.02</code> is only a fiftieth of a second. You still hear it.</li><li>Change 0.02 to 0.5 in both lines. In a game, everything would stand still for a second!</li></ul>",
    "cheat": [{"code": "BEEP 0.02,0\nBEEP 0.02,-12", "say": "A short explosion sound."}], "remember": REM8[3]},
   {"type": "learn", "title": "The new subroutine",
    "html": "<p>Lines 1400 to 1480 start an explosion. A hit and a crash both use them, with <code>GO SUB 1400</code>.</p><p>After that, line 425 sees kind 5 in each turn and jumps to line 1900:</p><ul><li>Line 1910 counts down.</li><li>Line 1930 uses the subroutine at 1200 when the countdown gets to 0. That one empties the place.</li></ul>"
            "<p>An explosion cannot be hit or caught, because the program skips those lines for kind 5.</p>"},
   quiz("Why does the game not use PAUSE to show the explosion?", ["Because the whole game would stand still", "Because PAUSE rubs out the screen", "Because PAUSE works only once", "Because PAUSE needs a sound"], 3, "The ship and the other things must move on. So the explosion counts its own turns."),
   quiz("What will this program show?", ["3, 2, 1, Gone", "2, 1, 0, Gone", "3, 2, 1, 0, Gone", "Gone"], 0, "Line 20 shows z before line 30 takes 1 away. When z is 0, the program goes on to line 50.", predict=True, code=L("10 LET z=3", "20 PRINT z", "30 LET z=z-1", "40 IF z>0 THEN GO TO 20", '50 PRINT "Gone"')),
   quiz("Which sound is best for an explosion in the game?", ["BEEP 0.02,-12", "BEEP 2,-12", "BEEP 1,30", "PAUSE 50"], 2, "It is short and low. A sound of 1 or 2 seconds stops the game for too long, and PAUSE makes no sound."),
   true_false("BASIC goes on with the next line while a BEEP plays.", False, "False. BASIC waits until the note ends. So keep sounds short in a game."),
   {"type": "fill", "ask": "Complete the lines. They count down an explosion and then empty the place.", "code": L("10 LET z(i)=z(i)-[[1]]", "20 IF z(i)=[[0]] THEN GO SUB 60", "60 LET t(i)=[[0]]", "70 RETURN"), "extra": ["5", "z(i)"],
    "explain": "Take 1 away in each turn. When the countdown is 0, t(i) becomes 0 too, and that means empty."},
   {"type": "code", "title": "Spot the bug: an explosion for ever",
    "html": "<p>The explosion should count <strong>5, 4, 3, 2, 1</strong> and then show <strong>Empty</strong>. But it never ends. Run it, press <strong>Stop</strong> and fix line 30.</p>",
    "starter": swap(WAIT, "z=z-1", "z=z+1"), "hint": "Does z get smaller or bigger?",
    "checks": [let(30, "z", r"z\s*-\s*1", "counts down", "z-1"), order(["Boom 5", "Boom 4", "Boom 3", "Boom 2", "Boom 1", "Empty"], "Counts down from 5 and then shows Empty", "Keep the other lines as they were."), VALID], "solution": WAIT},
   {"type": "code", "title": "Your turn: blow it up!",
    "html": "<p>The picture and the array <code>z</code> are ready. So are the lines that draw the explosion. Add these:</p><ol><li>Line 425: if <code>k</code> is <strong>5</strong>, go to line <strong>1900</strong>.</li><li><strong>Change</strong> lines 1050 and 1180 to use the subroutine at <strong>1400</strong>.</li><li>Line 1410 sets <code>t(i)</code> to <strong>5</strong>.</li>"
            "<li>Line 1420 sets <code>z(i)</code> to <strong>5</strong>.</li><li>Line 1460 plays note <strong>0</strong> for <strong>0.02</strong> seconds.</li><li>Line 1470 plays note <strong>-12</strong> for <strong>0.02</strong> seconds.</li><li>Line 1910 takes 1 from <code>z(i)</code>.</li><li>Line 1930: if <code>z(i)</code> is <strong>0</strong>, use the subroutine at <strong>1200</strong>.</li></ol>" + PLAY,
    "starter": merge(without(BOOM, 425, 1410, 1420, 1460, 1470, 1910, 1930), L("1050 GO SUB 1200", "1180 GO SUB 1200")), "hint": "Line 1460 is BEEP 0.02,0. Line 1930 is IF z(i)=0 THEN GO SUB 1200.",
    "checks": [when(425, r"k\s*=\s*5", r"GO\s*TO\s+1900", "finds an explosion", "IF k=5 THEN GO TO 1900"), sub(1050, 1400, "explodes after a hit"), sub(1180, 1400, "explodes after a crash"), KIND5, TURNS, is_line(1460, r"BEEP\s+0?\.02\s*,\s*0", "plays the first note", "BEEP 0.02,0"), is_line(1470, r"BEEP\s+0?\.02\s*,\s*-\s*12", "plays the low note", "BEEP 0.02,-12"),
               DOWN, GONE, PICS5, played(3, "GAME OVER", "The game still ends after three crashes", "Keep lines 1185 to 1195 as they were."), VALID],
    "solution": BOOM},
  ]},
 # ---------------------------------------------------------------- 4
 {"id": "double-laser", "title": "Double Laser",
  "summary": "Give the player two lasers side by side after three astronauts in a row.",
  "steps": [
   {"type": "learn", "title": "Three in a row",
    "html": "<p>Why should a player save astronauts? Because three in a row give a prize!</p><!--term--><p>In a row means that you do not shoot one. A bad shot resets <code>saved</code>, so the count starts again.</p>",
    "terms": [T8["Power-up"]], "image": img("three-in-a-row"), "code": L("10 LET saved=0", "20 LET lasers=1", "30 FOR i=1 TO 4", "40 LET saved=saved+1", "50 IF saved=3 THEN GO SUB 100", '60 PRINT "Saved ";saved', '65 PRINT "  Lasers ";lasers', "70 NEXT i", "80 STOP", "100 REM A power-up", "110 LET saved=0", "120 LET lasers=2", "130 RETURN"),
    "after": "<ul><li>The third astronaut starts the subroutine.</li><li>Line 110 sets <code>saved</code> back to 0, so you can win again.</li><li>Line 120 sets <code>lasers</code> to 2.</li></ul>",
    "cheat": [{"code": "IF saved=3 THEN GO SUB 1600", "say": "Three in a row: give a power-up."}], "remember": REM8[4]},
   {"type": "learn", "title": "Two lasers, side by side",
    "html": "<p>One laser fills two columns. For a double laser, print it one column to the left and one column to the right. Together they fill <strong>four</strong> columns.</p><p>One subroutine can draw the laser <strong>and</strong> rub it out. The text <code>b$</code> decides: <code>||</code> or two spaces.</p>",
    "image": img("two-lasers-side-by-side"), "code": FLY,
    "after": "<ul><li><code>w</code> says how many lasers there are. If it is 1, line 120 goes back early.</li><li>Change line 20 to <code>LET w=1</code>, and you see one laser.</li><li>A subroutine can have more than one <code>RETURN</code>.</li></ul>",
    "cheat": [{"code": 'LET b$="||"\nGO SUB 1500', "say": "Draws the laser."}, {"code": 'LET b$="  "\nGO SUB 1500', "say": "Rubs out the laser."}]},
   {"type": "learn", "title": "At the edges",
    "html": "<p>If the ship is at column 0, there is no column to the left. <code>PRINT AT l,-1</code> gives an error. So the game checks first:</p><ul><li>If <code>lx</code> is 0, skip the left laser.</li><li>If <code>lx</code> is 30, skip the right laser.</li></ul>",
    "code": L("10 LET l=10", "20 FOR x=0 TO 30 STEP 15", "30 LET lx=x", "40 GO SUB 100", "50 LET l=l+2", "60 NEXT x", "70 STOP", "100 REM Draw the laser", '110 PRINT AT l,lx;"||"', "120 IF lx=0 THEN GO TO 140", '130 PRINT AT l,lx-1;"||"', "140 IF lx=30 THEN RETURN", '150 PRINT AT l,lx+1;"||"', "160 RETURN"),
    "after": "<ul><li>In the middle, you see four lines. At each edge, you see three.</li><li>Line 120 jumps over the left laser at column 0.</li></ul>"},
   {"type": "learn", "title": "A wider laser hits more",
    "html": "<p>One laser hits a thing up to <strong>1</strong> column away. Two lasers hit a thing up to <strong>2</strong> columns away. So the distance must not be more than <code>w</code>: <code>h&lt;=w</code>.</p><p>Line 612 now looks at the rows. If the laser is too far up or down, it skips the check. So line 614 needs only <code>h</code>.</p>"
            "<p>When you fire, line 347 copies <code>lasers</code> into <code>w</code>. So a laser in the air keeps its width, even if you win or lose the power-up. Then the program can rub it out correctly.</p>",
    "image": img("how-far-a-hit-can-be"), "code": L("10 FOR w=1 TO 2", '20 PRINT "Lasers: ";w', "30 FOR h=0 TO 3", '40 IF h<=w THEN PRINT "Hit ";h', "50 NEXT h", "60 NEXT w"),
    "after": "<ul><li>With one laser, 0 and 1 are hits.</li><li>With two lasers, 0, 1 and 2 are hits.</li></ul>",
    "cheat": [{"code": "IF h<=w THEN GO TO 1000", "say": "A hit, for one laser or two."}]},
   quiz("You save 2 astronauts and then shoot one. How many more must you save for the power-up?", ["3", "1", "2", "0"], 1, "The bad shot resets saved to 0. So you need three in a row again."),
   quiz("What will this program show?", ["Hit", "Miss", "Hit, Miss", "2"], 2, "h is 2 and w is 2, so h<=w is true.", predict=True, code=L("10 LET w=2", "20 LET h=2", '30 IF h<=w THEN PRINT "Hit"', '40 IF h>w THEN PRINT "Miss"')),
   quiz("The ship is at column 10 and has the double laser. Which columns do the lasers fill?", ["9, 10, 11 and 12", "10 and 11", "8, 9, 10 and 11", "10, 11, 12 and 13"], 0, "One laser starts at column 9, and the other starts at column 11. Each one is two columns wide."),
   true_false("The double laser stays until the end of the game.", False, "False. A crash takes it away. Then you must win it again."),
   {"type": "fill", "ask": "Complete the power-up. It runs when three astronauts are saved.", "code": L("50 IF saved=[[3]] THEN GO SUB 90", "60 [[STOP]]", "90 LET saved=[[0]]", "95 LET lasers=[[2]]", "99 RETURN"), "extra": ["1", "NEXT"],
    "explain": "Three astronauts start the subroutine. It starts the count again and gives two lasers."},
   {"type": "code", "title": "Spot the bug: the laser leaves a trail",
    "html": "<p>The laser should fly up and disappear. But it leaves a long trail. Run it and look. Then add line <strong>70</strong>.</p>",
    "starter": without(FLY, 70), "hint": "Line 80 uses the subroutine to rub out the laser. What must be in b$ before that?",
    "checks": [is_line(70, r'LET\s+b\$\s*=\s*"  "', "gets ready to rub out", 'LET b$="  " with two spaces'), is_line(40, r'LET\s+b\$\s*=\s*"\|\|"', "still draws the laser", 'LET b$="||"'), sub(80, 100, "still uses the subroutine"), VALID], "solution": FLY},
   {"type": "code", "title": "Your turn: win the double laser",
    "html": "<p>The subroutine at 1500 draws one laser. Lines 370 to 397 and 1010 to 1015 use it already. Add the power-up:</p><ol><li>Line 255 sets <code>lasers</code> to <strong>1</strong>.</li><li>Line 347 copies <code>lasers</code> into <code>w</code>.</li><li><strong>Change</strong> line 614: <code>h</code> must be less than or equal to <code>w</code>.</li>"
            "<li>Line 1131: if <code>saved</code> is <strong>3</strong>, use the subroutine at <strong>1600</strong>.</li><li>Line 1145 sets <code>lasers</code> to <strong>1</strong>, because a crash takes the power-up away.</li><li>Line 1540 prints <code>b$</code> at row <code>l</code>, column <code>lx-1</code>.</li><li>Line 1560 prints <code>b$</code> at row <code>l</code>, column <code>lx+1</code>.</li>"
            "<li>Line 1610 sets <code>saved</code> to <strong>0</strong>.</li><li>Line 1650 sets <code>lasers</code> to <strong>2</strong>.</li></ol>" + PLAY + "<p>Do you want to test it quickly? Change line 255 to 2 for a moment.</p>",
    "starter": merge(without(DOUBLE, 255, 347, 1131, 1145, 1540, 1560, 1610, 1650), L("614 IF h<2 THEN GO TO 1000")), "hint": "Line 347 is LET w=lasers. Line 614 is IF h<=w THEN GO TO 1000. Line 1540 is PRINT AT l,lx-1;b$.",
    "checks": [ONE_L, let(347, "w", "lasers", "keeps the width of the laser"), WIDE, THREE, LOSE_L, is_line(1540, r"PRINT\s+AT\s+l\s*,\s*lx\s*-\s*1\s*;\s*b\$", "draws the left laser", "PRINT AT l,lx-1;b$"), is_line(1560, r"PRINT\s+AT\s+l\s*,\s*lx\s*\+\s*1\s*;\s*b\$", "draws the right laser", "PRINT AT l,lx+1;b$"),
               COUNT_0, TWO_L, PICS5, AGAIN, VALID],
    "solution": DOUBLE},
  ]},
 # ---------------------------------------------------------------- 5
 {"id": "shield", "title": "Shield",
  "summary": "Add a second power-up: a shield that takes one crash for you.",
  "steps": [
   {"type": "learn", "title": "Yes or no",
    "html": "<p>The shield is on or off. There is nothing between. A variable can remember that.</p><!--term-->",
    "terms": [T8["Flag"]], "image": img("flag-on-or-off"), "code": L("10 LET shield=1", "20 GO SUB 80", "30 LET shield=0", "40 GO SUB 80", "50 STOP", '80 IF shield=1 THEN PRINT "On"', '90 IF shield=0 THEN PRINT "Off"', "95 RETURN"),
    "after": "<ul><li>Line 10 turns the flag on, and line 30 turns it off.</li><li>The subroutine looks at the flag and shows the right word.</li></ul>",
    "cheat": [{"code": "LET shield=1", "say": "The shield is on."}, {"code": "IF shield=1 THEN ...", "say": "Do this only if the shield is on."}]},
   {"type": "learn", "title": "The shield takes the crash",
    "html": "<p>In a crash, look at the shield <strong>first</strong>:</p><ul><li>If it is on, turn it off. You lose no life, and you keep the double laser.</li><li>If it is off, you lose a life and the double laser.</li></ul>",
    "image": img("crash-with-a-shield"), "code": SAFE, "after": "<ul><li>There are three crashes, but the player loses only two lives.</li><li>In the first crash, line 40 jumps to line 70, and the shield is used up.</li></ul>",
    "cheat": [{"code": "IF shield=1 THEN GO TO 1700", "say": "The shield takes this crash."}], "remember": REM8[5]},
   {"type": "learn", "title": "Show it with a colour",
    "html": "<p>The player must see that the shield is on. So the ship changes from white (7) to light blue (5).</p><p>You do not need an <code>IF</code>. Put the flag in a sum: <code>INK 7-2*shield</code>.</p>",
    "code": L("10 PAPER 0", "20 CLS", "30 FOR s=0 TO 1", "40 INK 7-2*s", '50 PRINT "The flag is ";s', "60 NEXT s"),
    "after": "<ul><li>When the flag is 0, 7-2*0 is 7. That is white.</li><li>When the flag is 1, 7-2*1 is 5. That is light blue.</li></ul>",
    "cheat": [{"code": "INK 7-2*shield", "say": "White with no shield, and light blue with a shield."}]},
   {"type": "learn", "title": "Which power-up?",
    "html": "<p>The first power-up is the double laser. If you still have it after three more astronauts, you get the shield.</p><p>Line 1620 asks the question: is <code>lasers</code> already 2? If it is, the program goes to line 1800 and turns the shield on.</p>",
    "image": img("which-power-up")},
   quiz("You have the shield and the double laser. A meteor hits you. What do you lose?", ["Only the shield", "One life", "The double laser", "Everything"], 2, "The shield takes the crash, so you keep your lives and your double laser."),
   quiz("What will this program show?", ["2", "3", "1", "0"], 0, "In the first crash, the shield is on, so no life is lost. In the second crash, the player loses one.", predict=True, code=L("10 LET lives=3", "20 LET shield=1", "30 FOR i=1 TO 2", "40 IF shield=1 THEN GO TO 60", "50 LET lives=lives-1", "60 LET shield=0", "70 NEXT i", "80 PRINT lives")),
   quiz("What colour is the ship when shield is 1?", ["Light blue", "White", "Yellow", "Red"], 3, "7-2*1 is 5, and INK 5 is light blue."),
   true_false("A flag usually holds 1 or 0.", True, "True. 1 means yes, and 0 means no."),
   {"type": "fill", "ask": "Complete the lines for a crash. The shield is checked first.", "code": L("10 IF shield=[[1]] THEN GO TO 40", "20 LET lives=[[lives-1]]", "30 GO TO 50", "40 LET shield=[[0]]", "50 PRINT lives"), "extra": ["lives+1", "7"],
    "explain": "With a shield, the program jumps over the line that takes a life. Then it turns the shield off."},
   {"type": "code", "title": "Spot the bug: nothing can hurt you",
    "html": "<p>The player has one shield and three crashes. So <strong>Lives 3</strong>, <strong>Lives 2</strong> and <strong>Lives 1</strong> should show. But the shield never ends. Fix line 70.</p>",
    "starter": swap(SAFE, "70 LET shield=0", "70 LET shield=1"), "hint": "After a crash, the shield is gone. Which number means off?",
    "checks": [let(20, "shield", "1", "still starts with a shield"), let(70, "shield", "0", "turns the shield off"), order(["Lives 3", "Lives 2", "Lives 1"], "Shows 3, 2 and 1 lives", "Keep the other lines as they were."), VALID], "solution": SAFE},
   {"type": "code", "title": "Your turn: turn the shield on",
    "html": "<p>The new lines 1700 to 1750 run when the shield is hit. Lines 1800 to 1860 turn it on. Finish the shield:</p><ol><li>Line 257 sets <code>shield</code> to <strong>0</strong>.</li><li><strong>Change</strong> line 630 to <code>INK 7-2*shield</code>.</li><li><strong>Change</strong> line 1140: if <code>shield</code> is <strong>1</strong>, go to line <strong>1700</strong>.</li>"
            "<li>Line 1142 takes 1 from <code>lives</code>.</li><li>Line 1620: if <code>lasers</code> is <strong>2</strong>, go to line <strong>1800</strong>.</li><li>Line 1710 sets <code>shield</code> to <strong>0</strong>.</li><li>Line 1810 sets <code>shield</code> to <strong>1</strong>.</li></ol>" + PLAY + "<p>To test the shield quickly, change line 257 to 1 for a moment.</p>",
    "starter": merge(without(SHIELD, 257, 1142, 1620, 1710, 1810), L("630 INK 7", "1140 LET lives=lives-1")), "hint": "Line 1140 is IF shield=1 THEN GO TO 1700. Line 1142 is the old line 1140.",
    "checks": [S_START, S_INK, S_ASK, LIFE, S_NEXT, S_OFF, S_ON, PICS5, played(3, "GAME OVER", "The game still ends after three crashes", "Without a shield, three crashes should end the game. Look at lines 1140 and 1142."), VALID],
    "solution": SHIELD},
  ]},
 # ---------------------------------------------------------------- 6
 {"id": "section-8-quiz-and-project", "title": "Section 8 Quiz and Project",
  "summary": "Check what you know about subroutines, scores and power-ups, then build the game with all of them.",
  "steps": [
   quiz("What is a subroutine?", ["A part of a program that does one job", "A loop that never ends", "A list of numbers", "A program with no line numbers"], 2, "You write the job once and use it from many places with GO SUB."),
   quiz("What will this program show?", ["1, 2, 3", "2, 1, 3", "1, 3, 2", "1, 3"], 0, "Line 20 jumps to line 100 and shows 2. Then RETURN goes back to line 30.", predict=True, code=L("10 PRINT 1", "20 GO SUB 100", "30 PRINT 3", "40 STOP", "100 PRINT 2", "110 RETURN")),
   quiz("What happens if you forget STOP before a subroutine?", ["The program runs into it by mistake", "The subroutine is deleted", "GO SUB does not work", "The screen is cleared"], 3, "Then RETURN has nowhere to go back to, and you get an error."),
   true_false("An alien gives more points than a meteor.", True, "True. 10*k gives 20 points for an alien and 10 points for a meteor."),
   quiz("What will this program show?", ["100", "150", "50", "0"], 1, "The score is 150-50, which is 100. That is not below 0, so it does not change.", predict=True, code=L("10 LET score=150", "20 LET score=score-50", "30 IF score<0 THEN LET score=0", "40 PRINT score")),
   quiz("Why are the sounds in the game so short?", ["Because the game waits for each sound", "Because long notes are always low", "Because BEEP cannot play long notes", "Because the score needs the time"], 2, "BASIC waits until a note ends. A long sound would stop the game."),
   true_false("An explosion disappears in the same turn as the hit.", False, "False. It stays for a few turns. z(i) counts them down."),
   quiz("You have the double laser and save three more astronauts. What do you get?", ["The shield", "A third laser", "One more life", "Nothing"], 0, "lasers is already 2, so the program turns the shield on."),
   {"type": "fill", "ask": "Complete the program. It shows the score two times.", "code": L("10 LET score=10", "20 [[GO SUB]] 70", "30 LET score=score+[[50]]", "40 GO SUB [[70]]", "50 [[STOP]]", '70 PRINT "Score ";score', "80 [[RETURN]]"), "extra": ["GO TO", "10"],
    "explain": "It shows 10 and then 60, because a saved astronaut gives 50 points. GO TO cannot work here, because RETURN needs a GO SUB."},
   {"type": "fill", "ask": "Complete the lines for a crash.", "code": L("10 IF [[shield]]=1 THEN GO TO 50", "20 LET lives=lives-[[1]]", "30 LET lasers=[[1]]", "40 GO TO 60", "50 LET shield=[[0]]", "60 PRINT lives"), "extra": ["score", "2"],
    "explain": "The shield takes the crash if it is on. If not, you lose one life and the double laser."},
   {"type": "code", "project": True, "title": "Project: Power up!",
    "html": "<p>Build the game with a score, explosions and both power-ups. All the drawing and the sounds are ready. The jobs below tell you <strong>what</strong> each line does. You write the BASIC.</p>"
            "<p><strong>Get ready</strong></p><ul><li>Line 230 starts <code>score</code> at <strong>0</strong>.</li><li>Line 255 starts <code>lasers</code> at <strong>1</strong>, and line 257 starts <code>shield</code> at <strong>0</strong>.</li></ul>"
            "<p><strong>Points</strong></p><ul><li>Line 1040: a hit adds <strong>10*k</strong>.</li><li>Line 1085: a bad shot takes <strong>50</strong>.</li><li>Line 1090: the score never goes below <strong>0</strong>.</li><li>Line 1125: a catch adds <strong>50</strong>.</li></ul>"
            "<p><strong>Explosions</strong></p><ul><li>Lines 1410 and 1420: <code>t(i)</code> and <code>z(i)</code> are both <strong>5</strong>.</li><li>Line 1910: <code>z(i)</code> goes down by 1.</li><li>Line 1930: when <code>z(i)</code> is <strong>0</strong>, use the subroutine at <strong>1200</strong>.</li></ul>"
            "<p><strong>Double laser</strong></p><ul><li>Line 614: if <code>h</code> is not more than <code>w</code>, go to <strong>1000</strong>.</li><li>Line 1131: for <strong>3</strong> astronauts, use the subroutine at <strong>1600</strong>.</li><li>Line 1610: <code>saved</code> starts again at <strong>0</strong>.</li><li>Line 1650: <code>lasers</code> is now <strong>2</strong>.</li><li>Line 1145: a crash sets <code>lasers</code> back to <strong>1</strong>.</li></ul>"
            "<p><strong>Shield</strong></p><ul><li>Line 630: the ink is <strong>7-2*shield</strong>.</li><li>Line 1140: if the shield is on, go to <strong>1700</strong>.</li><li>Line 1142: if not, a crash takes one life.</li><li>Line 1620: if <code>lasers</code> is already <strong>2</strong>, go to <strong>1800</strong>.</li><li>Line 1710 turns the shield off, and line 1810 turns it on.</li></ul>" + PLAY + "<p>What is your best score?</p>",
    "image": img("power-up-plan"), "starter": without(SHIELD, *WRITE),
    "hint": "Every line is in Lessons 2 to 5, with the same number. Line 1040 is LET score=score+10*k. Line 1620 is IF lasers=2 THEN GO TO 1800.",
    "checks": [let(230, "score", "0", "starts the score"), ONE_L, S_START, ADD_HIT, LOSE, FLOOR, ADD_CATCH, KIND5, TURNS, DOWN, GONE, WIDE, THREE, COUNT_0, TWO_L, LOSE_L, S_INK, S_ASK, LIFE, S_NEXT, S_OFF, S_ON,
               played(3, "GAME OVER", "The game ends after three crashes", "Three crashes should end the game. Keep lines 1290 and 1300 as they were."), VALID],
    "solution": SHIELD},
  ]},
]

if __name__ == "__main__":
    save(8, lessons)
