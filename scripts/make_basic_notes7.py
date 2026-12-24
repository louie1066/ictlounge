"""Builds content/basic-course/notes-7.json (Section 7 notes; cards, alt text and Remember points come from make_basic_section7.py).
Run: python3 scripts/make_basic_notes7.py"""
import make_basic_notes1 as n1
from make_basic_notes1 import terms, im, task, save_notes, L
from make_basic_notes6 import change
from make_basic_section7 import T7, REM7, METER, HIT, COUNT, CRASH, OVER, merge

n1.T.update(T7)   # terms() looks here

MISSILE = L("10 LET n=6", "20 LET l=20", '30 PRINT AT n,15;"##"', '40 PRINT AT l,15;"||"', "50 PAUSE 5", '60 PRINT AT l,15;"  "', "70 LET l=l-2", "80 LET v=ABS (l-n)", "90 IF v>1 THEN GO TO 40", '100 PRINT AT n,15;"  "', '110 PRINT AT n,13;"BANG!"')
KINDS = L("10 LET hits=0", "20 LET saved=0", "30 FOR i=1 TO 8", "40 READ k", "50 IF k=3 THEN LET saved=0", "60 IF k<3 THEN LET hits=hits+1", "70 NEXT i", '80 PRINT "Hits ";hits', "90 DATA 1,2,2,3,1,1,2,1")
CATCH = L("10 LET saved=0", "20 LET lives=3", "30 FOR i=1 TO 5", "40 READ k", "50 IF k<3 THEN GO TO 80", "60 LET saved=saved+1", "70 GO TO 90", "80 LET lives=lives-1", "90 NEXT i", '100 PRINT "Saved ";saved', '110 PRINT "Lives ";lives', "120 DATA 3,1,3,2,3")
FUEL = L("10 LET fuel=5", '20 PRINT "Fuel ";fuel', "30 PAUSE 25", "40 LET fuel=fuel-1")

concepts = [
 {"id": "distance-notes", "lesson": "how-far-apart", "title": "ABS and distance",
  "intro": "<p>To find out if two things touch, look at how far apart they are. Take one position away from the other, and use <code>ABS</code> to remove the minus sign.</p>",
  "terms": terms("ABS"),
  "steps": ["Take one column away from the other: <code>x-c</code>.", "Put the whole sum in brackets, after <code>ABS</code>.", "Keep the answer in a variable: <code>LET h=ABS (x-c)</code>.", "Two pictures that are two columns wide touch when <code>h</code> is less than 2."],
  "images": [im("same-distance-both-ways"), im("touch-or-miss")],
  "example": {"title": "a distance meter", "intro": "<p>Move the ship <code>##</code> with <strong>o</strong> and <strong>p</strong>. The meter shows how far away the astronaut <code>@@</code> is. Press <strong>Stop</strong> to end the program.</p>", "code": METER,
              "explain": ["Lines 60 to 100 move the ship, as in Section 5.", "Line 110 finds the distance.", "Line 120 shows it. The space at the end rubs out an old digit when 10 becomes 9.", "Line 140 changes the word when the distance is less than 2."]},
  "mistakes": [{"wrong": "10 LET x=5\n20 LET c=8\n30 PRINT ABS x-c", "why": "This runs, but it shows -3. Without brackets, <code>ABS</code> uses only the first number.", "right": "10 LET x=5\n20 LET c=8\n30 PRINT ABS (x-c)"},
               {"wrong": '10 LET h=3-9\n20 IF h<2 THEN PRINT "Touch"', "why": "This runs, but it shows Touch for things that are 6 columns apart. -6 is less than 2, so you need <code>ABS</code>.", "right": '10 LET h=ABS (3-9)\n20 IF h<2 THEN PRINT "Touch"\n30 PRINT "Distance ";h'}],
  "practice": [task("Easy", "How many years?", "Show the number of years between <strong>a</strong> and <strong>b</strong>. The answer must not have a minus sign.", L("10 LET a=1964", "20 LET b=1982"), L("10 LET a=1964", "20 LET b=1982", "30 PRINT ABS (a-b)"), "Use ABS with brackets.", "The first BASIC program and the ZX Spectrum are 18 years apart."),
               task("Medium", "Close to the number", "A player guessed <strong>g</strong>, and the secret number is <strong>n</strong>. Show <strong>Warm</strong> if they are <strong>less than 5</strong> apart.", L("10 LET n=40", "20 LET g=43"), L("10 LET n=40", "20 LET g=43", "30 LET d=ABS (g-n)", '40 IF d<5 THEN PRINT "Warm"'), "Put the distance in a variable first.", "Change g to 50 to test it. Then nothing shows."),
               task("Challenge", "The nearest meteor", "The ship is at column 12. The <code>DATA</code> line holds the columns of five meteors. Show the <strong>smallest</strong> distance. It should be <strong>3</strong>.", L("10 LET x=12", "20 LET m=99", "30 FOR i=1 TO 5", "40 READ c", "70 NEXT i", "80 PRINT m", "90 DATA 2,20,9,28,18"), L("10 LET x=12", "20 LET m=99", "30 FOR i=1 TO 5", "40 READ c", "50 LET h=ABS (x-c)", "60 IF h<m THEN LET m=h", "70 NEXT i", "80 PRINT m", "90 DATA 2,20,9,28,18"), "m is the smallest distance so far. Change it when you find a smaller one.", "m starts at 99, because every distance on the screen is smaller than that.")],
  "remember": REM7[1]},
 {"id": "hit-notes", "lesson": "hit-the-meteor", "title": "When the laser hits",
  "intro": "<p>A hit is a <strong>collision</strong>: the laser and a meteor touch. Check the rows and the columns. Then rub out both things and empty the place in the array.</p>",
  "terms": terms("Collision"),
  "steps": ["If <code>l</code> is 0, there is no laser, so skip the check.", "Find the distance between the rows: <code>LET v=ABS (l-n)</code>.", "Find the distance between the columns: <code>LET h=ABS (lx-c(i))</code>.", "If both are less than 2, jump to line 1000.",
            "Rub out the laser, and set <code>l</code> to 0.", "Set <code>t(i)</code> to 0, and rub out both rows of the meteor.", "Go back to line 620, <code>NEXT i</code>, for the next thing."],
  "images": [im("two-distances"), im("laser-jumps-over-a-row"), im("after-a-hit"), im("path-of-a-hit")],
  "example": {"title": "shoot the meteors", "intro": "<p>Only meteors fall in this program. Move with <strong>o</strong> and <strong>p</strong>, and fire with <strong>space</strong>.</p>", "code": HIT,
              "explain": ["Lines 611 to 614 look for a hit. They run once for each of the six things.", "Lines 1010 and 1020 stop the laser.", "Lines 1210 to 1230 empty the place and rub out the meteor.", "Line 1280 goes back to the loop."]},
  "mistakes": [{"wrong": '10 LET v=1\n20 LET h=9\n30 IF v<2 OR h<2 THEN PRINT "Hit"', "why": "This runs, but it shows Hit when the columns are 9 apart. Both distances must be small, so use <code>AND</code>.", "right": '10 LET v=1\n20 LET h=9\n30 IF v<2 AND h<2 THEN PRINT "Hit"\n40 PRINT "End"'},
               {"wrong": '10 LET n=9\n20 FOR l=20 TO 2 STEP -2\n30 IF l=n THEN PRINT "Hit"\n40 NEXT l', "why": "This runs, but it shows nothing. The laser moves two rows in each turn and jumps over row 9.", "right": '10 LET n=9\n20 FOR l=20 TO 2 STEP -2\n30 LET v=ABS (l-n)\n40 IF v<2 THEN PRINT "Hit"\n50 NEXT l'}],
  "practice": [task("Easy", "A higher target", "Move the target <code>##</code> up to row <strong>3</strong>. Change one number, and check that the laser still hits it.", MISSILE, change(MISSILE, ("10 LET n=6", "10 LET n=3")), "The row of the target is in n.", "The laser is never at row 3, but it is close at row 4."),
               task("Medium", "Hit or miss?", "The laser is at row <code>l</code>, column <code>lx</code>. The alien is at row <code>n</code>, column <code>c</code>. Show <strong>Hit</strong> if they touch.", L("10 LET l=8", "20 LET lx=21", "30 LET n=7", "40 LET c=20"), L("10 LET l=8", "20 LET lx=21", "30 LET n=7", "40 LET c=20", "50 LET v=ABS (l-n)", "60 LET h=ABS (lx-c)", '70 IF v<2 AND h<2 THEN PRINT "Hit"'), "Find v and h first. Then use AND."),
               task("Challenge", "A super laser", "Make a laser that does <strong>not</strong> stop after a hit, so that one shot can destroy more than one meteor. Take out <strong>two</strong> lines.", HIT, [r for r in HIT if r not in ('1010 PRINT AT l,lx;"  "', "1020 LET l=0")], "Which lines rub out the laser and set l to 0?", "The laser now flies on to the top of the screen.")],
  "remember": REM7[2]},
 {"id": "count-notes", "lesson": "shoot-or-catch", "title": "Hits, catches and counters",
  "intro": "<p>The kind of a thing decides what happens. Meteors and aliens are good to shoot. Astronauts are good to catch. Two counters keep the numbers: <code>hits</code> and <code>saved</code>.</p>",
  "terms": terms("Reset"),
  "steps": ["Start both counters at 0.", "Print the words HITS and SAVED once, on row 0.", "After a hit, look at <code>k</code>. For a meteor or an alien, add 1 to <code>hits</code>. For an astronaut, reset <code>saved</code>.", "When an astronaut touches the ship, add 1 to <code>saved</code>.", "Print the new numbers. Put a space after <code>saved</code>, because it can get shorter.",
            "Start the falling things at row 2, so they do not rub out the counters."],
  "images": [im("shoot-or-catch"), im("counter-needs-a-space")],
  "example": {"title": "shoot or catch", "intro": "<p>All three kinds fall. A meteor or an alien that touches the ship does nothing yet.</p>", "code": COUNT,
              "explain": ["Lines 230 to 280 set up the counters.", "Lines 1030 and 1040 run after a hit.", "Lines 1110 and 1120 run when the ship touches a thing.", "Lines 1240 to 1260 show the new numbers in white."]},
  "mistakes": [{"wrong": '10 PRINT AT 0,0;"SAVED 10"\n20 LET saved=0\n30 PRINT AT 0,6;saved', "why": "This runs, but it shows SAVED 00. The old second digit is still there.", "right": '10 PRINT AT 0,0;"SAVED 10"\n20 LET saved=0\n30 PRINT AT 0,6;saved;" "'},
               {"wrong": "10 FOR i=1 TO 3\n20 LET hits=0\n30 LET hits=hits+1\n40 NEXT i\n50 PRINT hits", "why": "This runs, but it shows 1. The counter goes back to 0 in every turn. Set it to 0 once, before the loop.", "right": "10 LET hits=0\n20 FOR i=1 TO 3\n30 LET hits=hits+1\n40 NEXT i\n50 PRINT hits"}],
  "practice": [task("Easy", "Show both counters", "The <code>DATA</code> line holds the kinds of eight things that the laser hit. Add a line that also shows <strong>saved</strong>.", KINDS, merge(KINDS, L('85 PRINT "Saved ";saved')), "Use a line number between 80 and 90.", "There are 7 hits. saved is 0, because a hit never adds to it."),
               task("Medium", "Aliens are worth more", "An <strong>alien</strong> (kind 2) should add <strong>3</strong> to hits, not 1. A meteor (kind 1) still adds 1.", KINDS, change(KINDS, ("60 IF k<3 THEN LET hits=hits+1", "60 IF k=1 THEN LET hits=hits+1")) [:6] + L("65 IF k=2 THEN LET hits=hits+3") + KINDS[6:], "You need two lines: one for k=1 and one for k=2.", "4 meteors and 3 aliens give 4+9 = 13."),
               task("Challenge", "Three in a row", "In this game, show <strong>WELL DONE!</strong> at row <strong>1</strong>, column <strong>11</strong>, when <code>saved</code> gets to <strong>3</strong>. Two new lines are enough.", COUNT, merge(COUNT, L("1265 IF saved<3 THEN GO TO 1280", '1270 PRINT AT 1,11;"WELL DONE!"')), "Use IF to skip the PRINT line while saved is less than 3.", "The words stay on the screen. In Section 8, three astronauts in a row give a power-up.")],
  "remember": REM7[3]},
 {"id": "crash-notes", "lesson": "watch-out", "title": "When the ship is hit",
  "intro": "<p>The ship is always on rows 20 and 21. So the program checks it only for things that are near the bottom. A meteor or an alien takes a life. An astronaut is saved.</p>",
  "terms": [],
  "steps": ["If <code>n</code> is less than 19, the thing is too high. Go to <code>NEXT i</code>.", "Find the distance between the columns: <code>LET h=ABS (x-c(i))</code>.", "If <code>h</code> is less than 2, go to line 1100.", "If <code>k</code> is less than 3, it is a crash. Jump to the crash lines.",
            "If not, add 1 to <code>saved</code>, and jump <strong>over</strong> the crash lines.", "For a crash, take 1 from <code>lives</code>. Then make the border red, wait, and make it black again."],
  "images": [im("only-near-the-bottom"), im("crash-or-catch"), im("lose-a-life")],
  "example": {"title": "crashes and catches", "intro": "<p>The border flashes red after each crash. This version counts the lives, but it does not show them or end the game.</p>", "code": CRASH,
              "explain": ["Lines 615 to 617 look for a touch.", "Line 1110 chooses between a crash and a catch.", "Line 1130 jumps over the crash lines after a catch.", "Lines 1140 to 1170 take a life and flash the border."]},
  "mistakes": [{"wrong": "10 LET k=3\n20 LET lives=3\n30 LET saved=0\n40 IF k<3 THEN GO TO 60\n50 LET saved=saved+1\n60 LET lives=lives-1\n70 PRINT lives", "why": "This runs, but the astronaut costs a life. After line 50, the program goes on to line 60. Jump over it.", "right": "10 LET k=3\n20 LET lives=3\n30 LET saved=0\n40 IF k<3 THEN GO TO 60\n50 LET saved=saved+1\n55 GO TO 70\n60 LET lives=lives-1\n70 PRINT lives"},
               {"wrong": '10 BORDER 2\n20 BORDER 0\n30 PRINT "Crash"', "why": "This runs, but nobody can see the red border. Wait between the two lines.", "right": '10 BORDER 2\n20 PAUSE 10\n30 BORDER 0\n40 PRINT "Crash"'}],
  "practice": [task("Easy", "A longer flash", "Make the red flash last <strong>half a second</strong>. Change one number.", CRASH, change(CRASH, ("1160 PAUSE 10", "1160 PAUSE 25")), "PAUSE 50 is one second.", "The game waits longer after each crash."),
               task("Medium", "A big alien crash", "The <code>DATA</code> line holds five things that touched the ship. Make an <strong>alien</strong> (kind 2) take <strong>2</strong> lives. The other kinds do not change.", CATCH, merge(CATCH, L("85 IF k=2 THEN LET lives=lives-1")), "Line 80 takes 1 life for both kinds. Add a line that takes one more for kind 2.", "The meteor takes 1 life and the alien takes 2, so 0 lives are left."),
               task("Challenge", "A green flash", "When the ship catches an astronaut, flash the border <strong>green</strong> (4) for a short time. Add <strong>three</strong> lines.", CRASH, merge(CRASH, L("1122 BORDER 4", "1124 PAUSE 5", "1126 BORDER 0")), "The new lines go between line 1120 and line 1130.", "PAUSE 5 is a very short flash, so a catch feels different from a crash.")],
  "remember": REM7[4]},
 {"id": "lives-notes", "lesson": "three-lives", "title": "Lives and GAME OVER",
  "intro": "<p>A game needs an end. Start with 3 lives, show them on row 0, and stop the game when none are left.</p>",
  "terms": [],
  "steps": ["Start with <code>LET lives=3</code>, and show LIVES 3 on row 0.", "After each crash, take 1 away.", "Show the new number first, so the player sees the 0.", "If <code>lives</code> is more than 0, go back to the game.", "If not, print GAME OVER in the middle, and use <code>STOP</code>.",
            "To put a text in the middle, take its length away from 32 and use half of the answer."],
  "images": [im("lives-or-game-over"), im("game-over-in-the-middle"), im("hit-or-catch-plan")],
  "example": {"title": "the whole game so far", "intro": "<p>This is the project of Section 7. Section 8 adds a score, sounds and power-ups.</p>", "code": OVER,
              "explain": ["Lines 230 to 290 set the counters and show them.", "Lines 611 to 617 look for a hit and for a touch.", "Lines 1000 to 1170 decide what happens.", "Lines 1200 to 1270 empty the place and show the new numbers.", "Lines 1280 to 1300 go on with the game or end it."]},
  "mistakes": [{"wrong": '10 LET lives=0\n20 IF lives>=0 THEN PRINT "Play on"', "why": "This runs, but it plays on with 0 lives. Use <code>&gt;</code>, not <code>&gt;=</code>.", "right": '10 LET lives=0\n20 IF lives>0 THEN PRINT "Play on"\n30 IF lives=0 THEN PRINT "GAME OVER"'},
               {"wrong": '10 PRINT AT 10,16;"GAME OVER"', "why": "This runs, but the text <strong>starts</strong> in the middle, so it is too far to the right.", "right": '10 PRINT AT 10,11;"GAME OVER"'}],
  "practice": [task("Easy", "Five lives", "Give the player <strong>5</strong> lives. Change <strong>two</strong> lines: the variable and the text on the screen.", OVER, change(OVER, ("250 LET lives=3", "250 LET lives=5"), ('290 PRINT AT 0,22;"LIVES 3"', '290 PRINT AT 0,22;"LIVES 5"')), "Look at lines 250 and 290."),
               task("Medium", "Out of fuel", "The rocket uses 1 fuel in each turn. Make the program go back to line 20 while there is fuel, and then show <strong>Out of fuel</strong>.", FUEL, FUEL + L("50 IF fuel>0 THEN GO TO 20", '60 PRINT "Out of fuel"'), "It works like the lives: go back while fuel is more than 0."),
               task("Challenge", "Play again", "After GAME OVER, show <strong>Press n</strong> at row <strong>12</strong>, column <strong>12</strong>. Then wait for the key <strong>n</strong> and start the program again with <code>RUN</code>.", OVER, change(OVER, ("1300 STOP", '1300 PRINT AT 12,12;"Press n"')) + L("1310 PAUSE 3", '1320 IF INKEY$="n" THEN RUN', "1330 GO TO 1310"), "Make a small loop that reads INKEY$. A program can use RUN too.", "On a phone, there is no n button. Use INKEY$=\" \" and the FIRE button.")],
  "remember": REM7[5]},
]

if __name__ == "__main__":
    save_notes(7, "Section 7 Notes: Hit or Catch",
               "Detailed notes for Section 7 of Code Like It's 1982: ABS and distance, laser hits, catching astronauts, crashes, lives and GAME OVER, with diagrams, examples, common mistakes and practice tasks.", concepts)
