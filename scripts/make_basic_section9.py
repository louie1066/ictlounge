"""Builds content/basic-course/section-9.json (Code Like It's 1982, Section 9 Waves and the Boss). Run: python3 scripts/make_basic_section9.py
Diagrams: section_9() in scripts/make_basic_diagrams.py. Notes: scripts/make_basic_notes9.py reuses T9, ALT9, REM9 and the programs.
Key word cards, Remember sentences and choices were approved by Mark on 25 Dec 2026 (claude/basic-course-section9-proposal.md).
The game grows from SHIELD (Section 8). Subroutines: 2000 starts a wave, 2200 sets up a boss wave, 2300 moves the boss and looks for a hit, 2700 keeps
a new best score, 4000 shows the title. Line 2500 is a jump, not a subroutine: the boss drops a meteor. The boss pictures use DATA lines 3000 to 3075.
Row 1: DOUBLE LASER at 0, WAVE or BOSS at 14 (number at 19), SHIELD at 26. A phone fits 34 characters in a line."""
import re

import make_basic_section1 as s1
from make_basic_section1 import BC, L, order, VALID, quiz, true_false, save, img
from make_basic_section3 import at, endless
from make_basic_section4 import GAME, data, picture, without, swap
from make_basic_section6 import LOOP, is_line
from make_basic_section7 import let, merge, played, when
from make_basic_section8 import SHIELD, FLOOR, sub

ALT9 = {
    "wave-numbers": "A table for waves 1 to 4. The things in a wave go up: 10, 12, 14 and 16. The speed goes up too: 0.15, 0.2, 0.25 and 0.3.",
    "when-a-wave-ends": "Four boxes. If left is 3 and sky is 1, go on. If left is 3 and sky is 0, go on. If left is 0 and sky is 1, go on. Only if left is 0 and sky is 0, the next wave starts.",
    "speed-limit": "Bars for the speed in waves 1 to 18. The bars get longer until wave 14, where the speed is 0.8. After that, all bars have the same length.",
    "restore-moves-the-marker": "Two DATA lines, 100 with meteor and alien, and 110 with boss and ship. A marker shows what READ takes next. RESTORE 110 moves the marker to boss.",
    "same-letters-two-pictures": "The character squares 148 to 155 with two sets of pictures. With RESTORE 840, they hold the alien and the astronaut. With RESTORE 3000, they hold the big boss ship, four squares on top and four below.",
    "every-third-wave": "Nine boxes for waves 1 to 9. Waves 3, 6 and 9 have a boss, because 3, 6 and 9 divided by 3 give the whole numbers 1, 2 and 3.",
    "boss-turns-round": "The boss at the left edge, column 0, and at the right edge, column 28. At column 0, bd becomes 1 and the boss moves right. At column 28, bd becomes -1 and it moves left.",
    "boss-hit-points": "Five boxes show hp going down: 4, 3, 2, 1, 0. Each arrow is one laser hit. At 0, the boss is beaten.",
    "laser-and-boss": "The boss fills columns 14 to 17. A laser at column 13 fills 13 and 14, so it hits. A laser at column 17 fills 17 and 18, so it hits too. A laser at column 12 fills 12 and 13, so it misses.",
    "what-falls-next": "Line 441 asks if boss is 1. If yes, the boss drops a meteor, from line 2500. If no, line 442 asks if anything is left. If something is left, a new thing starts at the top.",
    "after-game-over": "The path after GAME OVER. Show the score, look for a new best score, show the best score, wait for fire, and go back to line 160 for a new game.",
    "save-and-load": "Two runs of a program. In the first run, SAVE puts the array b in the browser with the name best. In the next run, LOAD brings it back.",
    "is-it-a-new-best": "Three games. A score of 120 is higher than the best score of 0, so save it. 80 is lower than 120, so do nothing. 300 is higher than 120, so save it.",
    "test-plan": "A test plan with three columns: test, what should happen, and OK. Shoot a meteor: 10 points, yes. Shoot an alien: 20 points, no. Hold right: the ship stops at the edge, not tested yet. Lose 3 lives: GAME OVER, not tested yet.",
    "test-the-edges": "The columns for the ship from -1 to 31. Column -1 is not allowed, 0 is allowed, 15 is allowed, 30 is allowed and 31 is not allowed. The best places to test are the edges.",
    "find-fix-test": "Four steps in a circle: test the game, see what is wrong, find the line, fix one thing. Then test again.",
    "numbers-to-change": "Six numbers to change in the game. Line 250: lives. Line 630: the colour of the ship. Line 2020: things in a wave. Line 2030: speed. Line 2262: hit points of the boss. Line 1125: points for a catch.",
    "game-map": "A map of the finished program. Lines 10 to 159 load the pictures. Lines 160 to 295 start a new game. Lines 300 to 710 are the game loop. Lines 800 to 975 are the pictures. Lines 1000 to 1940 are hits, catches and power-ups. Lines 2000 to 2780 are waves, the boss and the best score. Lines 3000 to 3075 are the boss picture. Line 4000 is the title.",
}
s1.ALT.update(ALT9)   # img() looks here

T9 = {
    "Wave": {"word": "Wave", "say": "A group of enemies. When it is over, the next group comes.", "eg": "WAVE 2"},
    "RESTORE": {"word": "RESTORE", "say": "Tells <code>READ</code> which <code>DATA</code> line to use next. With no number, <code>READ</code> starts again from the first <code>DATA</code> line.", "eg": "RESTORE 840", "mark": "RESTORE"},
    "Boss": {"word": "Boss", "say": "A big enemy that is hard to beat.", "eg": "The boss ship in wave 3"},
    "Hit points": {"word": "Hit points", "say": "How many more hits something can take. HP for short.", "eg": "LET hp=4", "mark": "4"},
    "SAVE": {"word": "SAVE", "say": "Keeps an array, so that you can use it next time.", "eg": 'SAVE "best" DATA b()', "mark": "SAVE"},
    "LOAD": {"word": "LOAD", "say": "Brings back an array that you saved.", "eg": 'LOAD "best" DATA b()', "mark": "LOAD"},
    "Bug": {"word": "Bug", "say": "A mistake in a program.", "eg": "The laser leaves a trail"},
    "Test plan": {"word": "Test plan", "say": "A list of things to check, and what should happen each time.", "eg": "Shoot an alien: 20 points"},
    "Game balance": {"word": "Game balance", "say": "Making a game not too easy and not too hard.", "eg": "Change 3 lives to 5"},
}

REM9 = {
    1: ["Each new wave has more things, and they fall faster.", "A wave ends when nothing is left to fall and the sky is empty.", "Set a top speed, so the game never gets too fast to play."],
    2: ["<code>RESTORE 840</code> makes the next <code>READ</code> start at line 840.", "The boss uses the same picture letters as the alien and the astronaut, so load the usual pictures again after it.", "The boss comes in waves 3, 6, 9 and so on."],
    3: ["Each laser hit takes 1 from <code>hp</code>.", "When <code>hp</code> is 0, you have beaten the boss.", "You win 500 points and an extra life, up to 5 lives."],
    4: ["Use <code>DIM</code> before <code>LOAD</code>.", "<code>SAVE</code> the score only when it is higher than the best score.", "The best score stays in this browser, on this device."],
    5: ["Test one thing at a time.", "Write down what should happen before you test.", "After you fix a bug, test again."],
    6: ["Change one number, play, and then decide if it is better.", "Keep a copy of the program that works before you change it."],
}

# ---------- The programs. Each lesson starts from the one before ----------
BOSS_ROWS = [int(v) for row in re.findall(r"^98\d\d DATA ([\d,]+)", (BC / "star-rescue.bas").read_text(encoding="utf-8"), re.M) for v in row.split(",")]   # 8 squares: 4 on top and 4 below
assert len(BOSS_ROWS) == 64
WAVES = merge(SHIELD, L("235 LET wave=0", "295 GO SUB 2000", "405 LET sky=0", "422 IF k>0 THEN LET sky=1", "442 IF left=0 THEN GO TO 620", "445 LET left=left-1", "447 LET sky=1", "480 LET f(i)=fall+RND*0.1", "490 LET gap=wait", "705 IF left+sky=0 THEN GO SUB 2000",
                        "2000 REM The next wave", "2010 LET wave=wave+1", "2020 LET left=8+2*wave", "2030 LET fall=0.1+0.05*wave", "2040 LET wait=15-wave", "2050 IF fall>0.8 THEN LET fall=0.8", "2060 IF wait<5 THEN LET wait=5", "2070 LET gap=0", "2080 INK 6", '2090 PRINT AT 1,14;"WAVE"', '2100 PRINT AT 1,19;wave;" "',
                        '2150 PRINT AT 10,12;"WAVE ";wave', "2160 BEEP 0.1,4", "2170 BEEP 0.1,8", "2180 PAUSE 40", '2190 PRINT AT 10,12;"        "', "2195 RETURN"))   # lesson 1
FLIES = merge(WAVES, L("156 LET q$=CHR$ 148+CHR$ 149", "157 LET q$=q$+CHR$ 150+CHR$ 151", "158 LET r$=CHR$ 152+CHR$ 153", "159 LET r$=r$+CHR$ 154+CHR$ 155", "237 LET boss=0", "690 IF boss=1 THEN GO SUB 2300", "704 IF boss=1 THEN GO TO 710",
                       "2110 LET v=wave/3", "2115 IF v<>INT v THEN RESTORE 840", "2120 IF v=INT v THEN GO SUB 2200", "2125 FOR n=32 TO 95", "2130 READ b", '2135 POKE USR "a"+n,b', "2140 NEXT n",
                       "2200 REM A boss wave", "2210 LET left=0", "2220 LET boss=1", "2230 LET bx=14", "2240 LET bd=1", "2250 LET slow=0", "2260 RESTORE 3000", "2290 RETURN",
                       "2300 REM The boss moves", "2310 LET slow=1-slow", "2320 IF slow=1 THEN GO TO 2370", '2330 PRINT AT 3,bx;"    "', '2340 PRINT AT 4,bx;"    "', "2350 LET bx=bx+bd", "2360 IF bx=0 THEN LET bd=1", "2365 IF bx=28 THEN LET bd=-1", "2370 INK 3", "2380 PRINT AT 3,bx;q$", "2390 PRINT AT 4,bx;r$", "2395 RETURN"), data(BOSS_ROWS, 3000, 5))   # lesson 2
BEATEN = merge(FLIES, L("441 IF boss=1 THEN GO TO 2500", "2262 LET hp=3+v", '2264 PRINT AT 1,14;"BOSS"', '2266 PRINT AT 1,19;hp;" "', "2395 IF l<>4 THEN RETURN", "2400 LET h=ABS (lx-bx-1)", "2405 IF h>w+1 THEN RETURN", '2410 LET b$="  "', "2415 GO SUB 1500", "2420 LET l=0", "2425 LET hp=hp-1", "2430 LET score=score+20", "2435 BEEP 0.03,20", "2440 GO SUB 1240", '2445 PRINT AT 1,19;hp;" "', "2450 IF hp>0 THEN GO TO 2370",
                         "2455 REM The boss is beaten", "2460 LET boss=0", '2462 PRINT AT 3,bx;"    "', '2464 PRINT AT 4,bx;"    "', "2470 LET score=score+500", "2475 IF lives>4 THEN GO TO 2485", "2480 LET lives=lives+1", "2485 GO SUB 1240", "2487 BORDER 6", "2490 BEEP 0.1,0", "2492 BEEP 0.1,7", "2494 BEEP 0.1,12", "2496 BORDER 0", "2498 RETURN",
                         "2500 REM The boss drops a meteor", "2510 LET t(i)=1", "2520 LET c(i)=bx+1", "2530 LET y(i)=5", "2540 LET f(i)=fall", "2550 LET gap=2*wait", "2560 LET sky=1", "2570 GO TO 620"))   # lesson 3
AGAIN9 = merge(BEATEN, L("34 DIM b(1)", '36 LOAD "best" DATA b()', "265 CLS", "1290 REM Game over", "1300 CLS", "1310 INK 2", '1320 PRINT AT 6,11;"GAME OVER"', "1330 INK 7", '1340 PRINT AT 9,11;"SCORE ";score', "1350 LET d=score-b(1)", "1355 IF d>0 THEN GO SUB 2700", "1360 INK 5", '1370 PRINT AT 15,11;"BEST ";b(1)', "1375 PAUSE 40", '1380 PRINT AT 18,10;"FIRE TO PLAY"', "1390 PAUSE 1", '1395 IF INKEY$=" " THEN GO TO 160', "1398 GO TO 1390",
                         "2700 REM A new best score", "2710 LET b(1)=score", '2720 SAVE "best" DATA b()', "2730 INK 4", '2740 PRINT AT 12,11;"NEW BEST!"', "2750 BEEP 0.1,12", "2760 BEEP 0.1,16", "2770 BEEP 0.2,19", "2780 RETURN"))   # lesson 4, and the game that lesson 5 tests
TITLE = merge(AGAIN9, L("155 GO SUB 4000", "4000 REM The title screen", "4010 INK 6", '4020 PRINT AT 6,10;"STAR RESCUE"', "4030 FOR k=1 TO 3", "4040 INK 2*k", "4050 PRINT AT 10,7*k;u$(k)", "4060 PRINT AT 11,7*k;d$(k)", "4070 NEXT k", "4080 INK 7", '4090 PRINT AT 16,9;"FIRE TO START"', "4100 PAUSE 1", '4110 IF INKEY$=" " THEN RETURN', "4120 GO TO 4100"))   # lesson 6, task 1
MINE = merge(TITLE, L("250 LET lives=5", '290 PRINT AT 0,22;"LIVES 5"', "630 INK 6-2*shield", "2030 LET fall=0.1+0.03*wave"))   # lesson 6, one possible answer

# With these random numbers, a ship that stands still gets to wave 2 (W2), or loses its lives with a score above 0 (OV), in the 30 seconds of Submit
W2, OV = 1, 39

PICS5 = picture("a", GAME[:144], "All five pictures are loaded", "Keep lines 40 to 70 and the DATA lines from 800 as they were.")
AGAIN = endless(True, LOOP, "Keep line 710 as GO TO 300.")
PLAY = "<p>Then press Run and play. Hold <strong>o</strong> or <strong>p</strong> to move, and press <strong>space</strong> to fire. On a phone or tablet, use the buttons under the screen.</p>"
TO_BOSS = "<p>To meet the boss at once, change line 235 to <code>LET wave=2</code> for a moment.</p>"

# Small programs for the examples and Spot the bug
TABLE = L("10 FOR v=1 TO 4", "20 LET left=8+2*v", "30 LET fall=0.1+0.05*v", '40 PRINT "Wave ";v', '50 PRINT "  Things ";left', '60 PRINT "  Speed ";fall', "70 NEXT v")
WAITS = L("10 FOR v=8 TO 13", "20 LET wait=15-v", "30 IF wait<5 THEN LET wait=5", '40 PRINT "Wave ";v;" wait ";wait', "50 NEXT v")
MARKER = L("10 RESTORE 110", "20 GO SUB 60", "30 RESTORE 100", "40 GO SUB 60", "50 STOP", "60 READ a$,b$", '70 PRINT a$;" and ";b$', "80 RETURN", '100 DATA "meteor","alien"', '110 DATA "boss","ship"')
SWAY = L("10 LET bx=20", "20 LET bd=1", "30 FOR i=1 TO 60", '40 PRINT AT 8,bx;"    "', "50 LET bx=bx+bd", "60 IF bx=0 THEN LET bd=1", "70 IF bx=28 THEN LET bd=-1", '80 PRINT AT 8,bx;"<==>"', "90 PAUSE 3", "95 NEXT i")
PICK = L("10 FOR v=2 TO 4", "20 RESTORE 100", "30 IF v=3 THEN RESTORE 110", "40 READ a$", '50 PRINT "Wave ";v;": ";a$', "60 NEXT v", "70 STOP", '100 DATA "aliens"', '110 DATA "boss"')
HP = L("10 LET hp=4", "20 LET hp=hp-1", '30 PRINT "Hit! HP ";hp', "40 IF hp>0 THEN GO TO 20", '50 PRINT "The boss is beaten"')
ASIDE = L("10 LET bx=14", "20 LET w=1", "30 FOR x=11 TO 19", "40 LET h=ABS (x-bx-1)", '50 PRINT "Laser at ";x;', '60 IF h<=w+1 THEN PRINT ": hit";', "70 PRINT", "80 NEXT x")
BEST = L("10 LET best=0", "20 FOR i=1 TO 4", "30 READ s", "40 IF s>best THEN LET best=s", '50 PRINT "Score ";s;" Best ";best', "60 NEXT i", "70 DATA 120,80,300,250")
RUNS = L("10 DIM b(1)", '20 LOAD "runs" DATA b()', "30 LET b(1)=b(1)+1", '40 PRINT "Runs so far: ";b(1)', '50 SAVE "runs" DATA b()')
FIRST = L("10 DIM b(1)", '20 LOAD "top" DATA b()', '30 PRINT "Best so far: ";b(1)')
KINDS = L("10 FOR k=1 TO 3", "20 LET score=0", "30 GO SUB 100", '40 PRINT "Kind ";k;": ";score', "50 NEXT k", "60 STOP", "100 REM Points", "110 IF k<3 THEN LET score=10*k", "120 IF k=3 THEN LET score=50", "130 RETURN")
EDGE = L("10 FOR i=1 TO 4", "20 READ x", '30 PRINT x;" becomes ";', "40 IF x<0 OR x>30 THEN LET x=15", "50 PRINT x", "60 NEXT i", "70 DATA -1,0,30,31")
LIVES5 = L("10 LET lives=5", '20 PRINT "LIVES ";lives', "30 LET lives=lives-1", '40 PRINT "LIVES ";lives')

# Lesson 5: the game with three bugs
FIXED = ("330 IF x<0 OR x>30 THEN LET x=old", "1040 LET score=score+10*k", "2115 IF v<>INT v THEN RESTORE 840")
BUGGY = merge(AGAIN9, L("330 IF x<0 OR x>31 THEN LET x=old", "1040 LET score=score+10", "2115 IF v<>INT v THEN RESTORE 3000"))
assert all(r in AGAIN9 for r in FIXED)

NEXT = let(2010, "wave", r"(wave\s*\+\s*1|1\s*\+\s*wave)", "goes on to the next wave", "wave+1")
SKY0, SKY1 = let(405, "sky", "0", "says that the sky is empty"), when(422, r"k\s*>\s*0", r"LET\s+sky\s*=\s*1", "finds something in the sky", "IF k>0 THEN LET sky=1")
THIRD = when(2120, r"v\s*=\s*INT\s*[(]?\s*v\s*[)]?", r"GO\s*SUB\s+2200", "starts a boss wave", "IF v=INT v THEN GO SUB 2200")
USUAL = when(2115, r"v\s*<>\s*INT\s*[(]?\s*v\s*[)]?", r"RESTORE\s+840", "loads the usual pictures", "IF v<>INT v THEN RESTORE 840")

lessons = [
 # ---------------------------------------------------------------- 1
 {"id": "faster-waves", "title": "Faster Waves",
  "summary": "Split the game into waves, and make each wave bigger and faster than the last one.",
  "steps": [
   {"type": "learn", "title": "Wave after wave",
    "html": "<p>Your game works, but it is the same from start to end. Good games get harder, a little at a time.</p><!--term--><p>Three numbers change with each wave:</p><ul><li><code>left</code>: how many things are still to come</li><li><code>fall</code>: how fast they fall</li><li><code>wait</code>: the turns between two things</li></ul>",
    "terms": [T9["Wave"]], "image": img("wave-numbers"), "code": TABLE,
    "after": "<ul><li>Line 20 gives 2 more things in each wave.</li><li>Line 30 makes them fall a bit faster.</li><li>Change <code>0.05</code> to <code>0.2</code>. The speed now grows much too quickly!</li></ul>",
    "cheat": [{"code": "LET left=8+2*wave", "say": "2 more things in each wave."}, {"code": "LET fall=0.1+0.05*wave", "say": "A little faster in each wave."}]},
   {"type": "learn", "title": "When is a wave over?",
    "html": "<p>Two things must be true:</p><ul><li>Nothing is left to fall: <code>left</code> is 0.</li><li>The sky is empty: <code>sky</code> is 0.</li></ul><p><code>sky</code> is a flag. In each turn, it starts at 0. If the program finds a thing in the sky, it sets the flag to 1.</p>",
    "image": img("when-a-wave-ends"), "code": L("10 FOR a=1 TO 0 STEP -1", "20 FOR b=1 TO 0 STEP -1", '30 PRINT "left ";a;", sky ";b', '40 IF a+b=0 THEN PRINT "Next wave!"', "50 NEXT b", "60 NEXT a"),
    "after": "<ul><li>Add the two numbers. The sum is 0 only when both are 0.</li><li>So the game can ask one short question: <code>IF left+sky=0</code>.</li></ul>",
    "cheat": [{"code": "IF left+sky=0 THEN GO SUB 2000", "say": "Nothing left and an empty sky: start the next wave."}]},
   {"type": "learn", "title": "A top speed",
    "html": "<p>In wave 30, the speed would be 1.6. Things would move one or two rows in every turn, and nobody could play. So the game has a limit. The speed is never more than <strong>0.8</strong>.</p>",
    "image": img("speed-limit"), "code": L("10 FOR v=12 TO 17", "20 LET fall=0.1+0.05*v", "30 IF fall>0.8 THEN LET fall=0.8", '40 PRINT "Wave ";v;": ";fall', "50 NEXT v"),
    "after": "<ul><li>Wave 14 gets to 0.8. After that, the speed stays the same.</li><li>Delete line 30, and the speed goes on growing.</li></ul>",
    "cheat": [{"code": "IF fall>0.8 THEN LET fall=0.8", "say": "Never faster than 0.8."}], "remember": REM9[1]},
   {"type": "learn", "title": "The new subroutine",
    "html": "<p>Lines 2000 to 2195 start a wave. They set the three numbers, show <strong>WAVE</strong> with its number, play two notes and wait for a moment.</p><p>The game uses the subroutine in two places:</p><ul><li>Line 295, before the first turn. <code>wave</code> goes from 0 to 1.</li><li>Line 705, at the end of a turn, if the wave is over.</li></ul>"},
   quiz("What does the variable left hold?", ["How many things are still to come", "The number of lives", "The column of the ship", "How fast things fall"], 1, "left goes down by 1 each time a new thing starts to fall."),
   quiz("How many things are in wave 5?", ["18", "10", "13", "20"], 2, "8+2*5 is 18.", predict=True, code=L("10 LET wave=5", "20 LET left=8+2*wave", "30 PRINT left")),
   quiz("left is 0 and sky is 1. What happens?", ["The wave goes on", "The next wave starts", "The game is over", "A new thing starts to fall"], 0, "Something is still in the sky. The next wave must wait until it is gone."),
   true_false("The game gets faster and faster and never stops.", False, "False. The speed stops at 0.8, and the wait stops at 5 turns."),
   {"type": "fill", "ask": "Complete the lines. They start the next wave.", "code": L("10 LET wave=wave+[[1]]", "20 LET left=8+2*[[wave]]", "30 LET fall=0.1+0.05*wave", "40 IF fall>[[0.8]] THEN LET fall=0.8", "50 [[RETURN]]"), "extra": ["0", "NEXT"],
    "explain": "The wave number goes up first, because the next lines use it. Line 40 is the top speed."},
   {"type": "code", "title": "Spot the bug: no time to breathe",
    "html": "<p><code>wait</code> should get smaller, but it should <strong>never</strong> be less than 5. The last four waves should all show <strong>5</strong>. Run it, and fix line 30.</p>",
    "starter": swap(WAITS, "wait<5", "wait>5"), "hint": "When should line 30 change wait? When it is too small, or when it is too big?",
    "checks": [when(30, r"wait\s*<\s*5", r"LET\s+wait\s*=\s*5", "stops wait at 5", "IF wait<5 THEN LET wait=5"), order(["Wave 8 wait 7", "Wave 9 wait 6", "Wave 10 wait 5", "Wave 11 wait 5", "Wave 13 wait 5"], "Goes down to 5 and stays there", "Keep the other lines as they were."), VALID], "solution": WAITS},
   {"type": "code", "title": "Your turn: add the waves",
    "html": "<p>The messages, the sounds and the speed are ready. Add these lines:</p><ol><li>Line 235 sets <code>wave</code> to <strong>0</strong>.</li><li>Line 295 uses the subroutine at <strong>2000</strong>.</li><li>Line 405 sets <code>sky</code> to <strong>0</strong>.</li><li>Line 422: if <code>k</code> is more than <strong>0</strong>, set <code>sky</code> to <strong>1</strong>.</li>"
            "<li>Line 445 takes 1 from <code>left</code>, because a new thing starts to fall.</li><li>Line 447 sets <code>sky</code> to <strong>1</strong>, because the new thing is in the sky now.</li><li>Line 705: if <code>left+sky</code> is <strong>0</strong>, use the subroutine at <strong>2000</strong>.</li><li>Line 2010 adds 1 to <code>wave</code>.</li><li>Line 2020 sets <code>left</code> to <strong>8+2*wave</strong>.</li></ol>" + PLAY,
    "starter": without(WAVES, 235, 295, 405, 422, 445, 447, 705, 2010, 2020), "hint": "Line 422 is IF k>0 THEN LET sky=1. Line 705 is IF left+sky=0 THEN GO SUB 2000.",
    "checks": [let(235, "wave", "0", "starts before the first wave"), sub(295, 2000, "starts the first wave"), SKY0, SKY1, let(445, "left", r"left\s*-\s*1", "counts the things down", "left-1"), let(447, "sky", "1", "puts the new thing in the sky"),
               when(705, r"(left\s*\+\s*sky|sky\s*\+\s*left)\s*=\s*0", r"GO\s*SUB\s+2000", "starts the next wave", "IF left+sky=0 THEN GO SUB 2000"), NEXT, let(2020, "left", r"(8\s*\+\s*2\s*\*\s*wave|2\s*\*\s*wave\s*\+\s*8|8\s*\+\s*wave\s*\*\s*2)", "sets the size of the wave", "8+2*wave"),
               played(W2, "WAVE 2", "The game gets to wave 2", "After wave 1, wave 2 should start by itself. Look at lines 405, 422, 445 and 705."), VALID],
    "solution": WAVES},
  ]},
 # ---------------------------------------------------------------- 2
 {"id": "the-boss-arrives", "title": "The Boss Arrives",
  "summary": "Swap the pictures with RESTORE, and send in a big boss ship in every third wave.",
  "steps": [
   {"type": "learn", "title": "READ from another line",
    "html": "<p><code>READ</code> takes the values from <code>DATA</code> in order. BASIC keeps a marker at the next value. You can move the marker.</p><!--term-->",
    "terms": [T9["RESTORE"]], "image": img("restore-moves-the-marker"), "code": MARKER,
    "after": "<ul><li>Line 10 moves the marker to line 110, so <code>READ</code> takes boss and ship.</li><li>Line 30 moves it back to line 100.</li><li><code>READ a$,b$</code> takes two values at once.</li></ul>",
    "cheat": [{"code": "RESTORE 840", "say": "The next READ starts at line 840."}, {"code": "RESTORE", "say": "The next READ starts at the first DATA line."}]},
   {"type": "learn", "title": "Meet the boss",
    "html": "<!--term--><p>The boss is 4 squares wide and 2 squares tall. It needs 8 pictures. The game has room for only 21, and it uses 18 of them already.</p><p>So the boss <strong>borrows</strong> the squares of the alien and the astronaut, 148 to 155. That works because a boss wave has only meteors.</p>",
    "terms": [T9["Boss"]], "image": img("same-letters-two-pictures"),
    "code": L("10 PAPER 0", "20 CLS", "30 FOR n=0 TO 63", "40 READ b", '50 POKE USR "a"+n,b', "60 NEXT n", "70 INK 3", "80 FOR c=0 TO 3", "90 PRINT AT 8,14+c;CHR$ (144+c)", "100 PRINT AT 9,14+c;CHR$ (148+c)", "110 NEXT c", *data(BOSS_ROWS, 200, 10)),
    "after": "<ul><li>8 pictures have 64 rows, so the loop goes from 0 to 63.</li><li>In the game, <code>q$</code> holds the top half and <code>r$</code> the bottom half.</li><li>Before a usual wave, the game loads the alien and the astronaut again.</li></ul>", "remember": REM9[2]},
   {"type": "learn", "title": "Every third wave",
    "html": "<p>How does the program know that it is wave 3, 6 or 9? Divide by 3. If the answer is a whole number, it is a boss wave.</p><p><code>INT v</code> cuts off the part after the point. So <code>v</code> and <code>INT v</code> are the same only for whole numbers.</p>",
    "image": img("every-third-wave"), "code": L("10 FOR w=1 TO 9", "20 LET v=w/3", '30 PRINT "Wave ";w;', '40 IF v=INT v THEN PRINT ": boss!";', "50 PRINT", "60 NEXT w"),
    "after": "<ul><li>Wave 3 gives 1, wave 6 gives 2 and wave 9 gives 3.</li><li>Wave 4 gives 1.3333333. <code>INT</code> makes 1 of it, so the two are different.</li></ul>",
    "cheat": [{"code": "LET v=wave/3\nIF v=INT v THEN ...", "say": "Do this in every third wave."}]},
   {"type": "learn", "title": "Left and right",
    "html": "<p><code>bx</code> is the column of the boss, and <code>bd</code> is its direction: 1 means right, and -1 means left. At an edge, it turns round.</p><p>The boss is 4 columns wide, so its last column on the right is <strong>28</strong>.</p>",
    "image": img("boss-turns-round"), "code": SWAY,
    "after": "<ul><li>Line 40 rubs out the old boss before it moves.</li><li>Lines 60 and 70 turn it round.</li><li>In the game, the flag <code>slow</code> lets the boss move only in every second turn. If not, it would be too fast to hit.</li></ul>",
    "cheat": [{"code": "LET bx=bx+bd", "say": "Move one column. bd is 1 or -1."}]},
   quiz("What does RESTORE 3000 do?", ["The next READ starts at line 3000", "It jumps to line 3000", "It deletes line 3000", "It reads 3000 values"], 2, "RESTORE only moves the marker. READ takes the value."),
   quiz("What will this program show?", ["5, 5, 5", "5, 6, 7", "7, 7, 7", "5, 6, 5"], 0, "RESTORE with no number goes back to the first value each time.", predict=True, code=L("10 FOR n=1 TO 3", "20 RESTORE", "30 READ a", "40 PRINT a", "50 NEXT n", "60 DATA 5,6,7")),
   quiz("Which wave has a boss?", ["Wave 12", "Wave 10", "Wave 4", "Wave 20"], 3, "12/3 is 4, a whole number. The others give a number with a point."),
   true_false("The boss can use the squares of the alien, because aliens do not fall in a boss wave.", True, "True. A boss wave has only meteors. After it, the game loads the alien again."),
   {"type": "fill", "ask": "Complete the program. It shows the second name and then the first one.", "code": L("10 [[RESTORE]] 60", "20 [[READ]] a$", "30 PRINT a$", "35 RESTORE [[50]]", "40 READ a$", "45 PRINT a$", '50 DATA "Ann"', '60 [[DATA]] "Ben"'), "extra": ["GO TO", "45"],
    "explain": "RESTORE 60 moves the marker to Ben. RESTORE 50 moves it back to Ann."},
   {"type": "code", "title": "Spot the bug: after the boss",
    "html": "<p>Wave 2 should show <strong>aliens</strong>, wave 3 <strong>boss</strong> and wave 4 <strong>aliens</strong> again. But the program stops with an error in wave 4. Run it, read the yellow box and add line <strong>20</strong>.</p>",
    "starter": without(PICK, 20), "hint": "After the boss, the marker is at the end of the DATA. Where must it go for a usual wave?",
    "checks": [is_line(20, r"RESTORE(\s+100)?", "goes back to the usual line", "RESTORE 100"), order(["Wave 2: aliens", "Wave 3: boss", "Wave 4: aliens"], "Shows aliens, boss, aliens", "Keep the other lines as they were."), VALID], "solution": PICK},
   {"type": "code", "title": "Your turn: call the boss",
    "html": "<p>The boss picture is in lines 3000 to 3075, and lines 156 to 159 put it together. Add these lines:</p><ol><li>Line 237 sets <code>boss</code> to <strong>0</strong>. It is a flag.</li><li>Line 690: if <code>boss</code> is <strong>1</strong>, use the subroutine at <strong>2300</strong>.</li><li>Line 2110 sets <code>v</code> to <strong>wave/3</strong>.</li>"
            "<li>Line 2115: if <code>v</code> is <strong>not</strong> <code>INT v</code>, move the marker to line <strong>840</strong>.</li><li>Line 2120: if <code>v</code> <strong>is</strong> <code>INT v</code>, use the subroutine at <strong>2200</strong>.</li><li>Line 2220 sets <code>boss</code> to <strong>1</strong>.</li><li>Line 2260 moves the marker to line <strong>3000</strong>.</li><li>Line 2350 adds <code>bd</code> to <code>bx</code>.</li></ol>"
            + PLAY + TO_BOSS + "<p>You cannot hurt the boss yet, so press <strong>Stop</strong> when you have seen it.</p>",
    "starter": without(FLIES, 237, 690, 2110, 2115, 2120, 2220, 2260, 2350), "hint": "Not equal is <>. Line 2115 is IF v<>INT v THEN RESTORE 840. Line 2260 is RESTORE 3000.",
    "checks": [let(237, "boss", "0", "starts with no boss"), when(690, r"boss\s*(=\s*1|>\s*0)", r"GO\s*SUB\s+2300", "moves the boss", "IF boss=1 THEN GO SUB 2300"), let(2110, "v", r"wave\s*/\s*3", "divides by 3", "wave/3"), USUAL, THIRD, let(2220, "boss", "1", "says that the boss is here"),
               is_line(2260, r"RESTORE\s+3000", "finds the boss picture", "RESTORE 3000"), let(2350, "bx", r"(bx\s*\+\s*bd|bd\s*\+\s*bx)", "moves the boss", "bx+bd"), PICS5, AGAIN, VALID],
    "solution": FLIES},
  ]},
 # ---------------------------------------------------------------- 3
 {"id": "beat-the-boss", "title": "Beat the Boss",
  "summary": "Give the boss hit points, let it drop meteors, and win 500 points and an extra life.",
  "steps": [
   {"type": "learn", "title": "More than one hit",
    "html": "<p>A meteor needs one hit. A boss needs more.</p><!--term--><p>In wave 3, the boss has 4 hit points. In wave 6 it has 5, and in wave 9 it has 6.</p>",
    "terms": [T9["Hit points"]], "image": img("boss-hit-points"), "code": HP,
    "after": "<ul><li>Line 20 takes 1 away for each hit.</li><li>Line 40 goes on while the boss has hit points.</li><li>Change line 10 to 6, and the boss is stronger.</li></ul>",
    "cheat": [{"code": "LET hp=hp-1", "say": "The boss is hit."}]},
   {"type": "learn", "title": "A wide target",
    "html": "<p>The boss stays in rows 3 and 4. The laser stops in row 4 for one turn. So line 2395 looks for a hit only when <code>l</code> is 4.</p><p>Then <code>h</code> is the distance from the laser to the middle of the boss, <code>bx+1</code>. The boss is wide, so the distance can be 1 more than for a meteor: <code>w+1</code>.</p>",
    "image": img("laser-and-boss"), "code": ASIDE,
    "after": "<ul><li>The boss is in columns 14 to 17.</li><li>A laser is two columns wide, so a laser at 13 touches the boss too.</li><li>Change <code>w</code> to 2 for the double laser. Now two more places are hits.</li></ul>",
    "cheat": [{"code": "LET h=ABS (lx-bx-1)\nIF h>w+1 THEN RETURN", "say": "Too far from the boss: no hit."}]},
   {"type": "learn", "title": "The boss fights back",
    "html": "<p>In a boss wave, <code>left</code> is 0, so nothing starts at the top. But when a place is empty and the wait is over, line 441 jumps to line 2500. There, the boss drops a <strong>meteor</strong> from row 5, under its middle.</p><p>The wait is twice as long as in a usual wave. That gives you time to aim.</p>",
    "image": img("what-falls-next")},
   {"type": "learn", "title": "You win!",
    "html": "<p>When <code>hp</code> is 0, lines 2455 to 2498 rub out the boss. They set <code>boss</code> to 0, so the wave can end. You get 500 points and an extra life.</p><p>But 5 lives are enough. A game with 20 lives is not exciting.</p>",
    "code": L("10 LET lives=4", "20 FOR i=1 TO 3", "30 IF lives>4 THEN GO TO 50", "40 LET lives=lives+1", '50 PRINT "Lives ";lives', "60 NEXT i"),
    "after": "<ul><li>The first boss gives a life. The next two do not, because you have 5 already.</li></ul>",
    "cheat": [{"code": "IF lives>4 THEN GO TO 2485", "say": "Skip the extra life: 5 are enough."}], "remember": REM9[3]},
   quiz("The boss has 5 hit points. You hit it 3 times. How many hits are left?", ["2", "3", "5", "0"], 0, "5-3 is 2."),
   quiz("What will this program show?", ["2, 1, 0", "3, 2, 1", "3, 2, 1, 0", "2, 1"], 3, "Line 20 takes 1 away before line 30 shows hp. The program ends when hp is 0.", predict=True, code=L("10 LET hp=3", "20 LET hp=hp-1", "30 PRINT hp", "40 IF hp>0 THEN GO TO 20")),
   quiz("Why does line 2460 set boss to 0?", ["So the wave can end", "So the boss moves faster", "So the score starts again", "So the laser stops"], 1, "Line 704 skips the check for the next wave while boss is 1."),
   true_false("You can get more than 5 lives if you beat many bosses.", False, "False. Line 2475 skips the extra life when you have 5."),
   {"type": "fill", "ask": "Complete the lines. They run when the laser hits the boss.", "code": L("10 LET hp=[[hp-1]]", "20 LET score=score+20", "30 IF hp>[[0]] THEN RETURN", "40 LET boss=[[0]]", "50 LET score=score+[[500]]", "60 RETURN"), "extra": ["hp+1", "1"],
    "explain": "Each hit gives 20 points. When hp is 0, the flag boss goes down and you win 500 points more."},
   {"type": "code", "title": "Spot the bug: beaten too soon",
    "html": "<p>The boss should be beaten when HP is <strong>0</strong>. But the program says so when HP is still 1. Fix line 40.</p>",
    "starter": swap(HP, "hp>0", "hp>1"), "hint": "The program must go back while hp is more than which number?",
    "checks": [when(40, r"hp\s*(>\s*0|>=\s*1|<>\s*0)", r"GO\s*TO\s+20", "goes on until HP is 0", "IF hp>0 THEN GO TO 20"), order(["HP 3", "HP 2", "HP 1", "HP 0", "beaten"], "Counts down to 0", "Keep the other lines as they were."), VALID], "solution": HP},
   {"type": "code", "title": "Your turn: win the fight",
    "html": "<p>Finish the fight with the boss:</p><ol><li>Line 441: if <code>boss</code> is <strong>1</strong>, go to line <strong>2500</strong>.</li><li>Line 2262 sets <code>hp</code> to <strong>3+v</strong>.</li><li>Line 2400 sets <code>h</code> to <strong>ABS (lx-bx-1)</strong>.</li><li>Line 2405: if <code>h</code> is more than <strong>w+1</strong>, use <code>RETURN</code>.</li>"
            "<li>Line 2425 takes 1 from <code>hp</code>.</li><li>Line 2430 adds <strong>20</strong> to <code>score</code>.</li><li>Line 2450: if <code>hp</code> is more than <strong>0</strong>, go to line <strong>2370</strong>. That draws the boss again.</li><li>Line 2460 sets <code>boss</code> to <strong>0</strong>.</li><li>Line 2470 adds <strong>500</strong> to <code>score</code>.</li><li>Line 2480 adds 1 to <code>lives</code>.</li></ol>" + PLAY + TO_BOSS,
    "starter": without(BEATEN, 441, 2262, 2400, 2405, 2425, 2430, 2450, 2460, 2470, 2480), "hint": "Line 441 is IF boss=1 THEN GO TO 2500. Line 2405 is IF h>w+1 THEN RETURN.",
    "checks": [when(441, r"boss\s*(=\s*1|>\s*0)", r"GO\s*TO\s+2500", "lets the boss drop a meteor", "IF boss=1 THEN GO TO 2500"), let(2262, "hp", r"(3\s*\+\s*v|v\s*\+\s*3)", "sets the hit points", "3+v"), let(2400, "h", r"ABS\s*\(\s*lx\s*-\s*(bx\s*-\s*1|1\s*-\s*bx|\(\s*bx\s*\+\s*1\s*\))\s*\)", "finds the distance to the boss", "ABS (lx-bx-1)"),
               when(2405, r"h\s*>\s*(w\s*\+\s*1|1\s*\+\s*w)", "RETURN", "goes back if the laser misses", "IF h>w+1 THEN RETURN"), let(2425, "hp", r"hp\s*-\s*1", "takes a hit point", "hp-1"), let(2430, "score", r"score\s*\+\s*20", "adds points for a hit", "score+20"),
               when(2450, r"hp\s*>\s*0", r"GO\s*TO\s+2370", "goes on if the boss is not beaten", "IF hp>0 THEN GO TO 2370"), let(2460, "boss", "0", "says that the boss is gone"), let(2470, "score", r"score\s*\+\s*500", "adds the prize", "score+500"), let(2480, "lives", r"lives\s*\+\s*1", "adds a life", "lives+1"), PICS5, AGAIN, VALID],
    "solution": BEATEN},
  ]},
 # ---------------------------------------------------------------- 4
 {"id": "game-over", "title": "Game Over",
  "summary": "Make a proper end screen, let the player play again, and keep the best score.",
  "steps": [
   {"type": "learn", "title": "What comes after the end?",
    "html": "<p>At the moment, your game stops with <strong>GAME OVER</strong>. A real game shows your score and your best score, and then it lets you play again with one press.</p><p>To start again, the program goes back to line <strong>160</strong>. Lines 160 to 295 empty the arrays and set all the counters. The pictures are loaded already.</p>",
    "image": img("after-game-over"), "code": L('10 PRINT "FIRE TO PLAY"', "20 PAUSE 1", '30 IF INKEY$=" " THEN GO TO 50', "40 GO TO 20", '50 PRINT "Here we go!"'),
    "after": "<ul><li>Lines 20 to 40 wait. Press <strong>space</strong>, or the fire button on a phone.</li><li><code>PAUSE 1</code> waits for a very short time in each turn.</li></ul>",
    "cheat": [{"code": 'IF INKEY$=" " THEN GO TO 160', "say": "Fire starts a new game."}]},
   {"type": "learn", "title": "Is it a new best score?",
    "html": "<p>Compare the score with the best score. Change the best score only if the new one is <strong>higher</strong>.</p>",
    "image": img("is-it-a-new-best"), "code": BEST,
    "after": "<ul><li>120 is higher than 0, so it is the first best score.</li><li>80 is lower than 120, so nothing changes.</li><li>300 is the new best score, and 250 does not beat it.</li></ul>",
    "cheat": [{"code": "IF s>best THEN LET best=s", "say": "Keep the higher number."}]},
   {"type": "learn", "title": "Keep it for next time",
    "html": "<p>When you press Run, BASIC forgets all variables. To keep a number, save it in an array.</p><!--term--><!--term--><p>In 1982, programs and scores were saved on a cassette tape. Here, your browser keeps them.</p>",
    "terms": [T9["SAVE"], T9["LOAD"]], "image": img("save-and-load"), "code": RUNS,
    "after": "<ul><li>Run it three times. The number goes up each time!</li><li>Line 10 makes the array. It must come before <code>LOAD</code>.</li><li>If nothing is saved yet, <code>LOAD</code> leaves the 0 in the array. (A 1982 computer waited for the tape.)</li></ul>",
    "cheat": [{"code": 'DIM b(1)\nLOAD "best" DATA b()', "say": "Bring back the best score."}, {"code": 'SAVE "best" DATA b()', "say": "Keep the best score."}], "remember": REM9[4]},
   {"type": "learn", "title": "In your game",
    "html": "<p>Lines 1290 to 1398 are the new end screen:</p><ul><li>Line 1350 works out how much better the score is: <code>d</code> is <code>score-b(1)</code>.</li><li>If <code>d</code> is more than 0, line 1355 uses the subroutine at 2700. It keeps the new best score and plays three notes.</li><li>Lines 1390 to 1398 wait for fire.</li></ul><p>Lines 34 and 36 bring back the best score when the program starts.</p>"},
   quiz("When should the game save the score?", ["When it is higher than the best score", "After every game", "When the score is 0", "When the player loses a life"], 2, "If you save every score, a bad game takes the place of your best one."),
   quiz("What will this program show?", ["90", "40", "70", "0"], 1, "90 beats 40. After that, 70 does not beat 90.", predict=True, code=L("10 LET best=0", "20 FOR i=1 TO 3", "30 READ s", "40 IF s>best THEN LET best=s", "50 NEXT i", "60 PRINT best", "70 DATA 40,90,70")),
   quiz("Which line must come before LOAD \"best\" DATA b()?", ["DIM b(1)", "PRINT b(1)", "CLS", "RESTORE"], 0, "LOAD puts the values in an array, so the array must be there first."),
   true_false("If you play on another computer, you see the same best score.", False, "False. The best score is kept in one browser on one device."),
   {"type": "fill", "ask": "Complete the program. It keeps the best score.", "code": L("10 [[DIM]] b(1)", '20 [[LOAD]] "best" DATA b()', '30 INPUT "Score? ";s', "40 IF s<=b(1) THEN STOP", "50 LET b(1)=[[s]]", '60 [[SAVE]] "best" DATA b()'), "extra": ["RUN", "0"],
    "explain": "DIM first, then LOAD. Line 40 stops if the score is not better. If it is better, lines 50 and 60 keep it."},
   {"type": "code", "title": "Spot the bug: the array is missing",
    "html": "<p>The program should show <strong>Best so far</strong> and a number. But it stops with an error at line 10. Run it, read the yellow box, and put the first two jobs in the right order.</p>",
    "starter": L('10 LOAD "top" DATA b()', "20 DIM b(1)", '30 PRINT "Best so far: ";b(1)'), "hint": "Change both lines: line 10 makes the array, and line 20 loads it.",
    "checks": [is_line(10, r"DIM\s+b\s*\(\s*1\s*\)", "makes the array first", "DIM b(1)"), is_line(20, r'LOAD\s+"top"\s+DATA\s+b\s*\(\s*\)', "loads the best score", 'LOAD "top" DATA b()'), order(["Best so far: 0"], "Shows the best score", "Keep line 30 as it was."), VALID], "solution": FIRST},
   {"type": "code", "title": "Your turn: play again",
    "html": "<p>The texts and colours of the end screen are ready. Add these lines:</p><ol><li>Line 34 makes an array <code>b</code> with <strong>1</strong> place.</li><li>Line 36 loads <strong>\"best\"</strong> into <code>b</code>.</li><li>Line 265 clears the screen for a new game.</li><li>Line 1350 sets <code>d</code> to <strong>score-b(1)</strong>.</li><li>Line 1355: if <code>d</code> is more than <strong>0</strong>, use the subroutine at <strong>2700</strong>.</li>"
            "<li>Line 1395: if the player presses <strong>space</strong>, go to line <strong>160</strong>.</li><li>Line 2710 puts <code>score</code> in <code>b(1)</code>.</li><li>Line 2720 saves <code>b</code> with the name <strong>\"best\"</strong>.</li></ol>" + PLAY + "<p>Play two games. Does your best score stay?</p>",
    "starter": without(AGAIN9, 34, 36, 265, 1350, 1355, 1395, 2710, 2720), "hint": 'Line 36 is LOAD "best" DATA b(). Line 1395 is IF INKEY$=" " THEN GO TO 160.',
    "checks": [is_line(34, r"DIM\s+b\s*\(\s*1\s*\)", "makes the array", "DIM b(1)"), is_line(36, r'LOAD\s+"best"\s+DATA\s+b\s*\(\s*\)', "loads the best score", 'LOAD "best" DATA b()'), is_line(265, "CLS", "clears the screen", "CLS"), let(1350, "d", r"score\s*-\s*b\s*\(\s*1\s*\)", "compares the scores", "score-b(1)"),
               when(1355, r"d\s*>\s*0", r"GO\s*SUB\s+2700", "finds a new best score", "IF d>0 THEN GO SUB 2700"), when(1395, r'INKEY\$\s*=\s*" "', r"GO\s*TO\s+160", "starts a new game", 'IF INKEY$=" " THEN GO TO 160'), let(2710, "b[(]1[)]", "score", "keeps the score"), is_line(2720, r'SAVE\s+"best"\s+DATA\s+b\s*\(\s*\)', "saves the best score", 'SAVE "best" DATA b()'),
               played(OV, "NEW BEST", "A game with points shows NEW BEST!", "A score above the best score should show NEW BEST! Look at lines 1350, 1355 and 2710."), VALID],
    "solution": AGAIN9},
  ]},
 # ---------------------------------------------------------------- 5
 {"id": "test-your-game", "title": "Test Your Game",
  "summary": "Write a test plan, find three bugs in the game, and fix them.",
  "steps": [
   {"type": "learn", "title": "Every program has bugs",
    "html": "<!--term--><p>Your game now has more than 300 lines. Nobody writes 300 lines with no mistakes. So people who make games <strong>test</strong> them.</p><p>Playing for fun is not enough. You may never look at the one thing that is wrong.</p><!--term-->",
    "terms": [T9["Bug"], T9["Test plan"]], "image": img("test-plan"), "code": KINDS,
    "after": "<ul><li>This small program tests the points for all three kinds.</li><li>It should show 10, 20 and 50.</li><li>If one number is wrong, you know which line to look at.</li></ul>"},
   {"type": "learn", "title": "Test the edges",
    "html": "<p>Many bugs hide at the edges: the first column, the last column, the last life. So do not test only the middle.</p><p>For the ship, test columns 0 and 30, and the ones just outside: -1 and 31.</p>",
    "image": img("test-the-edges"), "code": EDGE,
    "after": "<ul><li>-1 and 31 are not allowed, so line 40 changes them to 15.</li><li>0 and 30 are allowed, so they stay the same.</li></ul>",
    "cheat": [{"code": "IF x<0 OR x>30 THEN LET x=old", "say": "Test this with -1, 0, 30 and 31."}]},
   {"type": "learn", "title": "Get there faster",
    "html": "<p>You want to test the boss, but it comes in wave 3. Do not play two waves each time! Change the start for a moment:</p><ul><li><code>235 LET wave=2</code> starts with the boss.</li><li><code>257 LET shield=1</code> starts with the shield.</li><li><code>250 LET lives=1</code> gets you to GAME OVER quickly.</li></ul><p>Change the lines back when you have finished.</p>",
    "cheat": [{"code": "235 LET wave=2", "say": "For a test: start with the boss wave."}]},
   {"type": "learn", "title": "Find it, fix it, test it",
    "html": "<p>When a test fails, ask: <strong>which lines do this job?</strong> The <code>REM</code> lines help you to find them. Then change <strong>one</strong> thing and test again.</p><p>You can also print a variable to see what is in it.</p>",
    "image": img("find-fix-test"), "code": L("10 LET speed=1", "20 FOR n=1 TO 4", "30 LET speed=speed*2", '40 PRINT "n=";n;" speed=";speed', "50 NEXT n"),
    "after": "<ul><li>Line 40 shows both variables in each turn, so you see where a number goes wrong.</li><li>When the bug is gone, delete the extra line.</li></ul>",
    "cheat": [{"code": 'PRINT "speed=";speed', "say": "See what is in a variable."}], "remember": REM9[5]},
   quiz("What is in a test plan?", ["What to check and what should happen", "The names of the players", "The lines of the program", "The best scores"], 3, "You write down what should happen first. Then you can see if the test passes."),
   quiz("The ship may use columns 0 to 30. Which columns are the best test?", ["-1, 0, 30 and 31", "10, 15 and 20", "Only 15", "5 and 25"], 1, "Bugs hide at the edges. Test the last allowed columns and the first ones outside."),
   quiz("What will this program show?", ["3 bad", "1 bad, 2 bad", "2 bad", "Nothing"], 2, "1*1 is 1 and 2*2 is 4. The list says 1, 4 and 6, but 3*3 is 9.", predict=True, code=L("10 FOR n=1 TO 3", "20 READ a", '30 IF n*n<>a THEN PRINT n;" bad"', "40 NEXT n", "50 DATA 1,4,6")),
   true_false("When you have fixed a bug, you do not need to test again.", False, "False. Test again. The change may not work, or it may break something else."),
   {"type": "fill", "ask": "Complete the test. It shows OK if the points are right.", "code": L("10 LET k=[[2]]", "20 LET s=10*k", '30 IF s=20 THEN PRINT [["OK"]]', '40 IF s[[<>]]20 THEN PRINT "Bug!"'), "extra": ["=", "3"],
    "explain": "s is the score. Kind 2 is an alien, and an alien gives 20 points. <> means not equal."},
   {"type": "code", "title": "Spot the bug: the last column",
    "html": "<p>This program tests four columns. <strong>0</strong> and <strong>30</strong> should stay the same, and <strong>-1</strong> and <strong>31</strong> should become 15. One test fails. Run it, and fix line 40.</p>",
    "starter": swap(EDGE, "x>30", "x>29"), "hint": "Look at the answer for 30. Is 30 more than 29?",
    "checks": [is_line(40, r"IF\s+(x\s*<\s*0\s+OR\s+x\s*>\s*30|x\s*>\s*30\s+OR\s+x\s*<\s*0)\s+THEN\s+LET\s+x\s*=\s*15", "allows columns 0 to 30", "IF x<0 OR x>30 THEN LET x=15"), order(["-1 becomes 15", "0 becomes 0", "30 becomes 30", "31 becomes 15"], "All four tests are right", "Keep the other lines as they were."), VALID], "solution": EDGE},
   {"type": "code", "title": "Your turn: three bugs",
    "html": "<p>Someone tested this game and wrote down what happened. Find the three lines and fix them.</p><div class=\"table-wrap\"><table class=\"lesson-table\"><thead><tr><th scope=\"col\">Test</th><th scope=\"col\">Should happen</th><th scope=\"col\">What happened</th></tr></thead><tbody>"
            "<tr><td>1. Hold right</td><td>The ship stops at the right edge.</td><td>The ship goes too far. Half of it shows on the left side.</td></tr><tr><td>2. Shoot an alien</td><td>20 points</td><td>10 points</td></tr><tr><td>3. Look at wave 1</td><td>Green aliens fall.</td><td>Parts of a boss ship fall.</td></tr></tbody></table></div>"
            "<p>Clues:</p><ul><li>Bug 1 is in the lines that move the ship, after line 300.</li><li>Bug 2 is after the <code>REM</code> line \"The laser hits\".</li><li>Bug 3 is in the subroutine \"The next wave\". Which <code>DATA</code> line has the usual pictures?</li></ul><p>Fix one bug, press Run, test it, and then go on to the next one.</p>",
    "starter": BUGGY, "hint": "Look at lines 330, 1040 and 2115. The last column is 30, the points are 10*k, and the usual pictures start at line 840.",
    "checks": [when(330, r"(x\s*<\s*0\s+OR\s+x\s*>\s*30|x\s*>\s*30\s+OR\s+x\s*<\s*0)", r"LET\s+x\s*=\s*old", "keeps the ship on the screen", "IF x<0 OR x>30 THEN LET x=old"), let(1040, "score", r"(score\s*\+\s*(10\s*\*\s*k|k\s*\*\s*10)|10\s*\*\s*k\s*\+\s*score)", "gives the right points", "score+10*k"), USUAL, PICS5,
               played(OV, "GAME OVER", "The game still ends", "Change only the three lines with bugs. Reset code brings the starter back."), VALID],
    "solution": AGAIN9},
  ]},
 # ---------------------------------------------------------------- 6
 {"id": "make-it-your-own", "title": "Make It Your Own",
  "summary": "Add a title screen, change the numbers that make the game easy or hard, and draw your own pictures.",
  "steps": [
   {"type": "learn", "title": "Not too easy, not too hard",
    "html": "<p>If a game is too easy, it is boring. If it is too hard, people stop playing.</p><!--term--><p>You have the numbers in your hands. Each one changes how the game feels.</p>",
    "terms": [T9["Game balance"]], "image": img("numbers-to-change"), "code": L('10 INPUT "Speed step? ";s', "20 FOR v=1 TO 9 STEP 2", "30 LET fall=0.1+s*v", '40 PRINT "Wave ";v;": ";', "50 FOR n=1 TO fall*20", '60 PRINT "*";', "70 NEXT n", "80 PRINT", "90 NEXT v"),
    "after": "<ul><li>Type <strong>0.05</strong> to see the speed in your game.</li><li>Then try <strong>0.02</strong> and <strong>0.08</strong>. More stars mean a faster wave.</li></ul>", "remember": REM9[6]},
   {"type": "learn", "title": "One number, two places",
    "html": "<p>Before you change a number, look for other lines that use it. In your game, line 250 sets the lives. But line 290 prints the text <strong>LIVES 3</strong> at the start. Change <strong>both</strong>.</p>",
    "code": L("10 LET lives=5", '20 PRINT "LIVES 3"', '30 PRINT "LIVES ";lives'),
    "after": "<ul><li>Line 20 shows a text. It does not know about line 10.</li><li>Line 30 shows the variable, so it is always right.</li></ul>"},
   {"type": "learn", "title": "Draw your own ship",
    "html": "<p>Lines 920 to 955 hold the ship: four squares, with 8 numbers each. Draw a new one on squared paper. Then let BASIC work out the number for each row.</p>",
    "code": L("10 REM One row: 1 is on, 0 is off", "20 PRINT BIN 00011000", "30 PRINT BIN 00111100", "40 PRINT BIN 11111111"),
    "after": "<ul><li>The answers are 24, 60 and 255. Put your numbers in the <code>DATA</code> lines.</li><li>The order is: top left, top right, bottom left, bottom right.</li><li>Section 4 explains how to draw with binary numbers.</li></ul>",
    "cheat": [{"code": "PRINT BIN 00111100", "say": "The number for one row of a picture."}]},
   {"type": "learn", "title": "More ideas",
    "html": "<p>Here are some ideas. The number tells you how hard each one is.</p><ul><li><strong>1:</strong> Change the colours, the sounds or the points.</li><li><strong>1:</strong> Give the boss more hit points in line 2262.</li><li><strong>2:</strong> Draw a new ship or a new meteor.</li><li><strong>2:</strong> Show the wave number on the GAME OVER screen.</li><li><strong>3:</strong> Let the aliens move from side to side.</li><li><strong>3:</strong> Add stars in the sky.</li></ul>"
            "<p>The finished game on the course start page has the last two. Use <strong>Save</strong> under the code box before you start, so you always have a copy that works.</p>"},
   quiz("Players say that your game is too hard. What could you change?", ["Make things fall more slowly", "Take one life away", "Give the boss more hit points", "Make the laser slower"], 2, "Slower things give the player more time. The other changes make the game harder."),
   quiz("Why should you change only one number before you play again?", ["So you know what made the difference", "Because BASIC allows only one change", "Because the game gets longer", "So the best score is deleted"], 0, "If you change five numbers, you do not know which one helped."),
   quiz("What will this program show?", ["60", "24", "111100", "00111100"], 1, "BIN reads the digits as a binary number: 32+16+8+4 is 60.", predict=True, code=L("10 PRINT BIN 00111100")),
   true_false("Keep a copy of the program that works before you change it.", True, "True. If a change goes wrong, you can go back to your copy."),
   {"type": "fill", "ask": "Complete the title screen. It waits for fire.", "code": L('10 PRINT AT 6,10;[["STAR RESCUE"]]', '20 PRINT AT 16,9;"FIRE TO START"', "30 PAUSE 1", '40 IF [[INKEY$]]=" " THEN GO TO 60', "50 GO TO [[30]]", '60 PRINT "Go!"'), "extra": ["INPUT", "60"],
    "explain": "Lines 30 to 50 go round and round until the player presses space."},
   {"type": "code", "title": "Spot the bug: the wrong number of lives",
    "html": "<p>The player starts with 5 lives, so the screen should show <strong>LIVES 5</strong> and then <strong>LIVES 4</strong>. Change line 20 so that it is always right, for any number in line 10.</p>",
    "starter": swap(LIVES5, '20 PRINT "LIVES ";lives', '20 PRINT "LIVES 3"'), "hint": "Line 40 does it the right way.",
    "checks": [is_line(20, r'PRINT\s+"LIVES\s*"\s*;\s*lives', "shows the variable", 'PRINT "LIVES ";lives'), order(["LIVES 5", "LIVES 4"], "Shows LIVES 5, then LIVES 4", "Keep the other lines as they were."), VALID], "solution": LIVES5},
   {"type": "code", "title": "Your turn: a title screen",
    "html": "<p>Give your game a title. The subroutine at 4000 draws a meteor, an alien and an astronaut already. Add these lines:</p><ol><li>Line 155 uses the subroutine at <strong>4000</strong>.</li><li>Line 4020 prints the name of your game at row <strong>6</strong>. Choose your own name! For a name with 11 letters, column 10 is the middle.</li><li>Line 4090 prints <strong>FIRE TO START</strong> at row <strong>16</strong>, column <strong>9</strong>.</li><li>Line 4110: if the player presses <strong>space</strong>, use <code>RETURN</code>.</li></ol><p>Then press Run, and start your game with fire.</p>",
    "starter": without(TITLE, 155, 4020, 4090, 4110), "hint": 'Line 4020 is PRINT AT 6,10;"STAR RESCUE", with your own name. Line 4110 is IF INKEY$=" " THEN RETURN.',
    "checks": [sub(155, 4000, "shows the title"), is_line(4020, r'PRINT\s+AT\s+6\s*,\s*\d+\s*;\s*"[^"]*\w[^"]*"', "prints the name", 'PRINT AT 6,10;"STAR RESCUE", or your own name'), is_line(4090, r'PRINT\s+AT\s+16\s*,\s*9\s*;\s*"FIRE TO START"', "tells the player what to do", 'PRINT AT 16,9;"FIRE TO START"'),
               when(4110, r'INKEY\$\s*=\s*" "', "RETURN", "starts the game", 'IF INKEY$=" " THEN RETURN'), at(16, 9, "FIRE TO START", "The title screen shows", "The title should show when the program starts. Look at line 155."), VALID],
    "solution": TITLE},
   {"type": "code", "project": True, "title": "Project: Your own Star Rescue",
    "html": "<p>This is the whole game, from the first pixel to the boss. Now make it <strong>yours</strong>. Do these four jobs, and choose your own numbers:</p><ol><li><strong>Lives:</strong> change line 250 to <strong>1</strong>, <strong>2</strong>, <strong>4</strong> or <strong>5</strong>.</li><li><strong>The text:</strong> change line 290, so that it shows the same number of lives.</li><li><strong>Colour:</strong> in line 630, change the <strong>7</strong> to <strong>3</strong>, <strong>4</strong> or <strong>6</strong>.</li><li><strong>Speed:</strong> in line 2030, change <strong>0.05</strong> to a number from <strong>0.02</strong> to <strong>0.09</strong>.</li></ol>"
            "<p>Then change anything else you like: the title, the points, the sounds or the pictures. Play it after each change. Ask a friend to play it too, and watch where it is too hard.</p><p>Press <strong>Save</strong> to keep your game as a file.</p>",
    "image": img("game-map"), "starter": TITLE, "hint": 'For five lives: 250 LET lives=5 and 290 PRINT AT 0,22;"LIVES 5". For a yellow ship: 630 INK 6-2*shield. For slower waves: 2030 LET fall=0.1+0.03*wave.',
    "checks": [let(250, "lives", "[1245]", "has your number of lives", "5, or 1, 2 or 4"), {"type": "code_has", "pattern": r"^\s*250\s+LET\s+lives\s*=\s*(\d)\s*$[\s\S]*^\s*290\s+PRINT\s+AT\s+0\s*,\s*22\s*;\s*\"LIVES \1\"", "min": 1, "label": "Line 290 shows the same number of lives", "fail": "Lines 250 and 290 should have the same number."},
               is_line(630, r"INK\s+[346]\s*-\s*2\s*\*\s*shield", "gives the ship a new colour", "INK 6-2*shield, or with 3 or 4"), let(2030, "fall", r"0?\.1\s*\+\s*0?\.0[2346789]\d?\s*\*\s*wave", "has your speed", "0.1+0.03*wave, or another number from 0.02 to 0.09"), VALID],
    "solution": MINE},
  ]},
 # ---------------------------------------------------------------- 7
 {"id": "final-quiz-and-certificate", "title": "Final Quiz and Certificate", "certificate": True, "certificate_text": "and built Star Rescue, a space shooter with waves, power-ups and a boss.",
  "summary": "Answer 12 questions from all nine sections, then print your certificate.",
  "steps": [
   {"type": "learn", "title": "Look how far you have come",
    "html": "<p>You started with <code>10 PRINT \"Hello\"</code>. Now you have built a game with more than 350 lines.</p><p>Here are 12 questions, from all nine sections, and two programs to complete. You can try each one again.</p>", "image": img("game-map")},
   quiz("You type line 30, then line 10, then line 20. Which line runs first?", ["Line 10", "Line 30", "Line 20", "The line you typed last"], 1, "BASIC follows the line numbers from the smallest to the biggest."),
   quiz("What does REM do?", ["It leaves a note for people", "It removes a line", "It repeats a line", "It clears the screen"], 3, "BASIC skips the rest of a REM line."),
   quiz("What will this program show?", ["B", "A", "A, B", "Nothing"], 0, "9 is not less than 5, so line 20 shows nothing. Line 30 shows B.", predict=True, code=L("10 LET n=9", '20 IF n<5 THEN PRINT "A"', '30 IF n>5 THEN PRINT "B"')),
   quiz("Which line rolls a dice?", ["LET d=INT (RND*6)+1", "LET d=RND*6", "LET d=INT (RND*7)", "LET d=INT RND+6"], 2, "RND*6 is below 6, INT rounds it down to 0 to 5, and +1 makes it 1 to 6."),
   quiz("What will this program show?", ["9, 6, 3", "9, 6, 3, 0", "3, 6, 9", "9, 8, 7"], 1, "The step is -3. The loop ends after 3, because 0 is past the end.", predict=True, code=L("10 FOR n=9 TO 1 STEP -3", "20 PRINT n", "30 NEXT n")),
   quiz('Where does PRINT AT 5,20;"Hi" show the text?', ["Row 5, column 20", "Row 20, column 5", "5 rows from the bottom", "In 20 columns"], 0, "The row comes first, and then the column."),
   quiz("How many pixels are in one character square?", ["64", "8", "16", "32"], 3, "It is 8 pixels wide and 8 pixels tall, and 8 x 8 is 64."),
   quiz("Why does the game use INKEY$ and not INPUT?", ["INKEY$ does not wait for the player", "INKEY$ is easier to type", "INPUT works only with numbers", "INPUT cannot be used in a loop"], 2, "INPUT stops everything until you press Enter. INKEY$ only looks at the keys, so the game goes on."),
   quiz("What does DIM y(6) make?", ["An array with 6 places", "A variable with the value 6", "6 lines of text", "A loop with 6 turns"], 1, "The places are y(1) to y(6)."),
   quiz("What will this program show?", ["4", "-4", "16", "10"], 3, "6-10 is -4, and ABS takes the minus sign away.", predict=True, code=L("10 PRINT ABS (6-10)")),
   quiz("What is different about GO SUB and GO TO?", ["GO SUB remembers where to come back to", "GO SUB jumps to a line much faster than GO TO", "GO TO remembers which line to come back to later", "GO SUB can only jump forwards in the program"], 0, "RETURN goes back to the place after the GO SUB."),
   quiz("What will this program show?", ["20, 10", "10, 20", "20, 20", "10, 10"], 2, "RESTORE 60 moves the marker to 20. Then RESTORE goes back to the first DATA line.", predict=True, code=L("10 RESTORE 60", "20 READ a", "25 PRINT a", "30 RESTORE", "35 READ a", "40 PRINT a", "50 DATA 10", "60 DATA 20")),
   {"type": "fill", "ask": "Complete the program. It moves a star to the right without a trail.", "code": L("10 [[FOR]] x=0 TO 30", '20 PRINT [[AT]] 10,x;"*"', "30 [[PAUSE]] 5", '40 PRINT AT 10,x;[[" "]]', "50 [[NEXT]] x"), "extra": ["GO TO", '"*"'],
    "explain": "Draw the star, wait, rub it out with a space, and go on to the next column."},
   {"type": "fill", "ask": "Complete the lines for a game with lives.", "code": L("10 LET lives=3", "20 GO SUB [[70]]", "30 IF lives[[>]]0 THEN GO TO 20", '40 PRINT "GAME OVER"', "50 [[STOP]]", "70 LET lives=[[lives-1]]", "80 [[RETURN]]"), "extra": ["=", "40"],
    "explain": "Each turn takes one life. When there are no lives left, the program shows GAME OVER and stops before the subroutine."},
   {"type": "learn", "title": "What next?",
    "html": "<p>Well done! You finished Code Like It's 1982. You can plan a program, write it one part at a time, test it and fix it. That works in every language.</p>"
            "<ul><li>Go on to <a href=\"../python-course/index.html\">Python Basic</a>. You will find many ideas that you know: <code>PRINT</code> is <code>print()</code>, <code>FOR</code> is <code>for</code>, and a subroutine is a function.</li>"
            "<li>Read about the computers of that time in <a href=\"../blog/computing-history/the-bbc-micro-and-the-zx-spectrum.html\">The BBC Micro and the ZX Spectrum</a>.</li>"
            "<li>Study the finished game. <a href=\"star-rescue.bas\" download>Download the program of Star Rescue</a> (424 lines), and open it with <strong>Upload</strong> in the project of Lesson 6. Can you find the stars and the zigzag aliens?</li></ul>"
            "<p>Press <strong>Finish lesson</strong> to print your certificate.</p>"},
  ]},
]

if __name__ == "__main__":
    save(9, lessons)
