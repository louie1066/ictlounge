"""Builds content/basic-course/notes-9.json (Section 9 notes; cards, alt text and Remember points come from make_basic_section9.py).
Run: python3 scripts/make_basic_notes9.py"""
import make_basic_notes1 as n1
from make_basic_notes1 import terms, im, task, save_notes, L
from make_basic_notes6 import change
from make_basic_section7 import merge
from make_basic_section9 import T9, REM9, TABLE, MARKER, HP, KINDS, LIVES5, WAVES, FLIES, BEATEN, AGAIN9, TITLE

n1.T.update(T9)   # terms() looks here

SUM = L("10 LET total=0", "20 FOR v=1 TO 3", "30 LET left=8+2*v", "40 LET total=total+left", "50 NEXT v", '60 PRINT "Things: ";total')
TWICE = L("10 FOR n=1 TO 2", "30 READ a$,b$", '40 PRINT a$;" ";b$', "50 NEXT n", '60 DATA "Ready","Go"')
THIRD = L("10 FOR w=1 TO 12", "20 LET v=w/3", "30 IF v=INT v THEN PRINT w", "40 NEXT w")
BACK = L("10 LET x=0", "20 LET d=1", "30 FOR i=1 TO 60", '40 PRINT AT 10,x;" "', "50 LET x=x+d", "80 PRINT AT 10,x;\"*\"", "90 PAUSE 2", "95 NEXT i")
TWO_HP = L("10 LET hp=6", "20 LET hp=hp-1", '30 PRINT "HP ";hp', "40 IF hp>0 THEN GO TO 20", '50 PRINT "Beaten!"')
TOP = L("10 LET best=0", "20 FOR i=1 TO 5", "30 READ s", "40 IF s>best THEN LET best=s", "50 NEXT i", '60 PRINT "Best ";best', "70 DATA 90,40,160,150,20")
VISITS = L("10 DIM b(1)", '20 LOAD "visits" DATA b()', "30 LET b(1)=b(1)+1", '40 PRINT "Hello! Visit ";b(1)')
SUMS = L("10 FOR k=1 TO 3", "20 LET score=10*k", '30 PRINT "Kind ";k;": ";score', "40 NEXT k")
CHECK = L("10 LET lives=3", "20 LET lives=lives-1", "30 LET want=2")
AVERAGE = L("10 LET total=0", "20 FOR i=1 TO 4", "30 READ s", "40 LET total=s", "50 NEXT i", '60 PRINT "Average ";total/4', "70 DATA 10,20,30,40")

concepts = [
 {"id": "waves-notes", "lesson": "faster-waves", "title": "Waves",
  "intro": "<p>A game in waves gets harder a little at a time. Each new wave has more things, and they fall faster. The number of the wave decides all the other numbers.</p>",
  "terms": terms("Wave"),
  "steps": ["Start with <code>LET wave=0</code>.", "At the start of a wave, add 1 to <code>wave</code>.", "Work out <code>left</code>, <code>fall</code> and <code>wait</code> from <code>wave</code>.", "Stop the speed at 0.8 and the wait at 5 turns.", "In each turn, set <code>sky</code> to 0. If there is a thing in the sky, set it to 1.", "When <code>left+sky</code> is 0, start the next wave."],
  "images": [im("wave-numbers"), im("when-a-wave-ends"), im("speed-limit")],
  "example": {"title": "the game in waves", "intro": "<p>Move with <strong>o</strong> and <strong>p</strong>, and fire with <strong>space</strong>. How many waves can you play?</p>", "code": WAVES,
              "explain": ["Line 295 starts the first wave.", "Line 442 stops new things when nothing is left.", "Line 480 uses <code>fall</code> for the speed. <code>RND*0.1</code> makes some things a little faster.", "Line 705 starts the next wave.", "Lines 2000 to 2195 are the subroutine for a new wave."]},
  "mistakes": [{"wrong": "10 LET left=1\n20 LET sky=0\n30 LET left=left-1\n40 IF left+sky=0 THEN PRINT \"Next\"", "why": "This runs, but the wave ends while its last thing is still in the sky. When a new thing starts, set <code>sky</code> to 1 too.", "right": "10 LET left=1\n20 LET sky=0\n30 LET left=left-1\n35 LET sky=1\n40 IF left+sky=0 THEN PRINT \"Next\""},
               {"wrong": "10 LET fall=0.8\n20 IF fall>0.8 THEN LET fall=0.8\n30 LET fall=fall+0.05\n40 PRINT fall", "why": "This runs, but it shows 0.85. The limit comes too early. Change the speed first, and then look at the limit.", "right": "10 LET fall=0.8\n20 LET fall=fall+0.05\n30 IF fall>0.8 THEN LET fall=0.8\n40 PRINT fall"}],
  "practice": [task("Easy", "Six waves", "Show the numbers for waves <strong>1 to 6</strong>. Change one number.", TABLE, change(TABLE, ("10 FOR v=1 TO 4", "10 FOR v=1 TO 6")), "The loop in line 10 decides how many waves you see."),
               task("Medium", "How many things?", "This program adds the things in waves 1 to 3. Change it to waves <strong>1 to 5</strong>, and let each wave have <strong>3</strong> more things than the last one, not 2. The answer should be <strong>85</strong>.", SUM, change(SUM, ("20 FOR v=1 TO 3", "20 FOR v=1 TO 5"), ("30 LET left=8+2*v", "30 LET left=8+3*v")), "The waves have 11, 14, 17, 20 and 23 things."),
               task("Challenge", "Three waves only", "In the game, stop after wave <strong>3</strong>. When the next wave would be 4, clear the screen, show <strong>YOU WIN</strong> at row <strong>10</strong>, column <strong>12</strong>, and stop. The new lines go after line 2010.", WAVES, merge(WAVES, L("2012 IF wave<4 THEN GO TO 2020", "2014 CLS", '2016 PRINT AT 10,12;"YOU WIN"', "2018 STOP")), "Use one line to skip the new lines when wave is less than 4.", "To test it quickly, change line 235 to LET wave=2.")],
  "remember": REM9[1]},
 {"id": "boss-notes", "lesson": "the-boss-arrives", "title": "RESTORE and the boss",
  "intro": "<p>The boss needs 8 pictures, but the game has only a few free. So the boss borrows the squares of the alien and the astronaut. <code>RESTORE</code> decides which <code>DATA</code> the program reads.</p>",
  "terms": terms("RESTORE", "Boss"),
  "steps": ["Divide the wave by 3: <code>LET v=wave/3</code>.", "If <code>v</code> is a whole number, use <code>RESTORE 3000</code> and set the flag <code>boss</code> to 1.", "If not, use <code>RESTORE 840</code>.", "Load 64 numbers into the squares from <code>\"a\"+32</code> to <code>\"a\"+95</code>.", "In every second turn, rub out the boss, move it one column and draw it again.", "Turn round at columns 0 and 28."],
  "images": [im("restore-moves-the-marker"), im("same-letters-two-pictures"), im("every-third-wave"), im("boss-turns-round")],
  "example": {"title": "two groups of words", "intro": "<p>One subroutine reads the words. <code>RESTORE</code> decides which words it gets.</p>", "code": MARKER,
              "explain": ["Line 10 moves the marker to line 110.", "Line 60 reads two values.", "Line 30 moves the marker back to line 100, so the same subroutine shows other words."]},
  "mistakes": [{"wrong": "10 FOR n=1 TO 2\n20 READ a\n30 PRINT a\n40 NEXT n\n50 DATA 7", "why": "This gives an error, because there is only one value. Use <code>RESTORE</code> to read it again.", "right": "10 FOR n=1 TO 2\n15 RESTORE\n20 READ a\n30 PRINT a\n40 NEXT n\n50 DATA 7"},
               {"wrong": '10 LET wave=6\n20 IF wave=3 THEN PRINT "Boss"\n30 PRINT "Wave ";wave', "why": "This runs, but the boss comes only in wave 3 and never again. Divide by 3 and look for a whole number.", "right": '10 LET wave=6\n15 LET v=wave/3\n20 IF v=INT v THEN PRINT "Boss"\n30 PRINT "Wave ";wave'}],
  "practice": [task("Easy", "Every fourth wave", "This program shows the boss waves up to 12. Make the boss come in every <strong>fourth</strong> wave: 4, 8 and 12. Change one number.", THIRD, change(THIRD, ("20 LET v=w/3", "20 LET v=w/4")), "Divide by 4."),
               task("Medium", "Read it twice", "The program should show <strong>Ready Go</strong> two times, but it stops with an error. Add <strong>one</strong> line.", TWICE, merge(TWICE, L("20 RESTORE")), "The marker must go back before each READ."),
               task("Challenge", "A star that turns round", "The star moves to the right and leaves the screen. Add lines <strong>60</strong> and <strong>70</strong>, so that it turns round at column <strong>31</strong> and at column <strong>0</strong>.", BACK, merge(BACK, L("60 IF x=31 THEN LET d=-1", "70 IF x=0 THEN LET d=1")), "d is the direction: 1 is right, and -1 is left.", "The star is 1 column wide, so its last column is 31.")],
  "remember": REM9[2]},
 {"id": "hit-points-notes", "lesson": "beat-the-boss", "title": "Hit points",
  "intro": "<p>Hit points say how many more hits the boss can take. Each hit takes 1 away. At 0, you win 500 points and an extra life.</p>",
  "terms": terms("Hit points"),
  "steps": ["At the start of a boss wave, set <code>hp</code> to <code>3+v</code>. That is 4 in wave 3 and 5 in wave 6.", "Look for a hit only when the laser is in row 4.", "Work out the distance from the laser to the middle of the boss.", "If the laser is not too far away, take 1 from <code>hp</code> and add 20 points.", "If <code>hp</code> is more than 0, draw the boss again and go on.", "If <code>hp</code> is 0, rub out the boss, set <code>boss</code> to 0 and give the prize."],
  "images": [im("boss-hit-points"), im("laser-and-boss"), im("what-falls-next")],
  "example": {"title": "the game with the boss", "intro": "<p>Change line 235 to <code>LET wave=2</code> to meet the boss at once.</p>", "code": BEATEN,
              "explain": ["Line 441 lets the boss drop a meteor.", "Lines 2262 to 2266 set and show the hit points.", "Lines 2395 to 2405 look for a hit.", "Lines 2425 to 2450 are for a hit.", "Lines 2455 to 2498 are for the end of the boss."]},
  "mistakes": [{"wrong": '10 LET hp=2\n20 LET hp=hp-1\n30 PRINT "Beaten"', "why": "This runs, but the boss is beaten after one hit. Look at <code>hp</code> before you say so.", "right": '10 LET hp=2\n20 LET hp=hp-1\n25 IF hp>0 THEN GO TO 20\n30 PRINT "Beaten"'},
               {"wrong": "10 LET lives=5\n20 LET lives=lives+1\n30 IF lives>4 THEN GO TO 40\n40 PRINT lives", "why": "This runs, but it shows 6. Look at the limit <strong>before</strong> you add a life.", "right": "10 LET lives=5\n20 IF lives>4 THEN GO TO 40\n30 LET lives=lives+1\n40 PRINT lives"}],
  "practice": [task("Easy", "A stronger boss", "Give this boss <strong>7</strong> hit points. Change one number.", HP, change(HP, ("10 LET hp=4", "10 LET hp=7")), "You now see seven hits."),
               task("Medium", "The double laser", "Let each hit take <strong>2</strong> hit points away, so that the boss is beaten after <strong>3</strong> hits. Change one number.", TWO_HP, change(TWO_HP, ("20 LET hp=hp-1", "20 LET hp=hp-2")), "It shows 4, 2 and 0."),
               task("Challenge", "An angry boss", "In the game, make the boss change its colour to <strong>red</strong> (2) when it has only <strong>1</strong> hit point left. One new line is enough. It goes after line 2370.", BEATEN, merge(BEATEN, L("2375 IF hp=1 THEN INK 2")), "Line 2370 sets the usual colour. The new line changes it before the boss is drawn.")],
  "remember": REM9[3]},
 {"id": "best-score-notes", "lesson": "game-over", "title": "Game over and the best score",
  "intro": "<p>A good end screen shows the score and the best score, and starts a new game with one press. <code>SAVE</code> and <code>LOAD</code> keep the best score for next time.</p>",
  "terms": terms("SAVE", "LOAD"),
  "steps": ["Make the array with <code>DIM b(1)</code>.", "Load the best score: <code>LOAD \"best\" DATA b()</code>.", "After a game, compare <code>score</code> with <code>b(1)</code>.", "If the score is higher, put it in <code>b(1)</code> and save it.", "Show the best score and wait for fire.", "Go back to line 160 for a new game. Do not go back to line 34, because the pictures and the best score are ready."],
  "images": [im("after-game-over"), im("is-it-a-new-best"), im("save-and-load")],
  "example": {"title": "the whole game", "intro": "<p>Play it two times. Your best score stays, also when you close the page.</p>", "code": AGAIN9,
              "explain": ["Lines 34 and 36 bring back the best score.", "Lines 1290 to 1398 are the end screen.", "Line 1350 works out how much better the score is.", "Lines 2700 to 2780 keep a new best score."]},
  "mistakes": [{"wrong": '10 LOAD "test" DATA b()\n20 DIM b(1)\n30 PRINT b(1)', "why": "This gives an error, because there is no array yet. <code>DIM</code> comes first.", "right": '10 DIM b(1)\n20 LOAD "test" DATA b()\n30 PRINT b(1)'},
               {"wrong": "10 LET best=90\n20 LET s=40\n30 LET best=s\n40 PRINT best", "why": "This runs, but a bad game takes the place of the best score. Compare the two first.", "right": "10 LET best=90\n20 LET s=40\n30 IF s>best THEN LET best=s\n40 PRINT best"}],
  "practice": [task("Easy", "One more game", "Add a sixth score, <strong>210</strong>, to the <code>DATA</code> line, and let the program read all <strong>6</strong>. The best score should be 210.", TOP, change(TOP, ("20 FOR i=1 TO 5", "20 FOR i=1 TO 6"), ("70 DATA 90,40,160,150,20", "70 DATA 90,40,160,150,20,210")), "Change the loop and the DATA line."),
               task("Medium", "Count the visits", "The program should count how often you run it. But it always shows <strong>1</strong>, because it does not keep the number. Add <strong>one</strong> line.", VISITS, merge(VISITS, L('50 SAVE "visits" DATA b()')), "Use the same name as in line 20.", "Run it a few times. The number goes up."),
               task("Challenge", "Save the wave too", "In the game, show the wave on the end screen: <strong>WAVE</strong> and the number at row <strong>3</strong>, column <strong>11</strong>, in <strong>green</strong> (4). Two new lines after line 1300 are enough.", AGAIN9, merge(AGAIN9, L("1302 INK 4", '1304 PRINT AT 3,11;"WAVE ";wave')), "Set the ink first, and then print.", "Lines 1310 and 1330 set the ink again for the other texts.")],
  "remember": REM9[4]},
 {"id": "testing-notes", "lesson": "test-your-game", "title": "Testing",
  "intro": "<p>Every long program has bugs. A test plan helps you to find them, because you write down what should happen before you look.</p>",
  "terms": terms("Bug", "Test plan"),
  "steps": ["Write a list of things to test.", "Beside each one, write what should happen.", "Test one thing at a time. Test the edges too.", "If a test fails, find the lines that do this job.", "Change one thing, and test again.", "To get to a place quickly, change a start value for a moment, such as <code>LET wave=2</code>."],
  "images": [im("test-plan"), im("test-the-edges"), im("find-fix-test")],
  "example": {"title": "a program that tests the points", "intro": "<p>It should show 10, 20 and 50.</p>", "code": KINDS,
              "explain": ["Line 10 goes through all three kinds.", "Lines 100 to 130 are the part that you test.", "Line 40 shows the result, so you can compare it with your plan."]},
  "mistakes": [{"wrong": "10 LET x=15\n20 IF x>29 THEN LET x=29\n30 PRINT x", "why": "This shows 15, so the bug stays hidden. Column 30 should be allowed. Test with 30, not only with a number in the middle.", "right": "10 LET x=30\n20 IF x>30 THEN LET x=30\n30 PRINT x"},
               {"wrong": '10 LET lives=1\n20 LET lives=lives-1\n30 IF lives<0 THEN PRINT "GAME OVER"\n40 PRINT lives', "why": "This runs, but there is no GAME OVER at 0 lives. Test the last life, because that is an edge.", "right": '10 LET lives=1\n20 LET lives=lives-1\n30 IF lives=0 THEN PRINT "GAME OVER"\n40 PRINT lives'}],
  "practice": [task("Easy", "The wrong points", "Kind 3 is an astronaut and should give <strong>50</strong> points, but the test shows 30. Add line <strong>25</strong>.", SUMS, merge(SUMS, L("25 IF k=3 THEN LET score=50")), "The test should now show 10, 20 and 50."),
               task("Medium", "A test that checks itself", "<code>want</code> holds the right answer. Add line <strong>40</strong>, which shows <strong>OK</strong> if <code>lives</code> is equal to <code>want</code>, and line <strong>50</strong>, which shows <strong>Bug!</strong> if it is not.", CHECK, CHECK + L('40 IF lives=want THEN PRINT "OK"', '50 IF lives<>want THEN PRINT "Bug!"'), "Use = in one line and &lt;&gt; in the other.", "It shows OK. Change want to 3, and it shows Bug!"),
               task("Challenge", "The wrong average", "The average of 10, 20, 30 and 40 is <strong>25</strong>, but the program shows 10. Find the bug and change <strong>one</strong> line.", AVERAGE, change(AVERAGE, ("40 LET total=s", "40 LET total=total+s")), "Add a PRINT line to see total in each turn.", "Line 40 forgets the old total.")],
  "remember": REM9[5]},
 {"id": "own-game-notes", "lesson": "make-it-your-own", "title": "Your own game",
  "intro": "<p>Small changes to the numbers make a different game. Add a title screen, choose your colours and draw your own pictures.</p>",
  "terms": terms("Game balance"),
  "steps": ["Save a copy that works.", "Choose one number, and look for other lines that use it.", "Change it, and play.", "Decide if the game is better. If not, change it back.", "Ask a friend to play, and watch where the game is too hard or too easy."],
  "images": [im("numbers-to-change"), im("game-map")],
  "example": {"title": "the finished game with a title", "intro": "<p>This is the whole program of the course. Copy it, and make it your own.</p>", "code": TITLE,
              "explain": ["Line 155 shows the title. A new game goes back to line 160, so the title shows only once.", "Lines 4030 to 4070 draw a meteor, an alien and an astronaut in their colours.", "Lines 4100 to 4120 wait for fire."]},
  "mistakes": [{"wrong": '10 LET lives=5\n20 PRINT "LIVES 3"', "why": "This runs, but the text is wrong. Show the variable, and it is always right.", "right": '10 LET lives=5\n20 PRINT "LIVES ";lives'},
               {"wrong": "10 PRINT BIN 00200100", "why": "This gives an error. Binary has only the digits 0 and 1.", "right": "10 PRINT BIN 00100100"}],
  "practice": [task("Easy", "Two lives", "Start with <strong>2</strong> lives. Change one number, and both lines on the screen are right.", LIVES5, change(LIVES5, ("10 LET lives=5", "10 LET lives=2")), "It shows LIVES 2 and LIVES 1."),
               task("Medium", "A tune for the title", "In the game, play three notes when the title shows: <strong>0</strong>, <strong>7</strong> and <strong>12</strong>, for <strong>0.1</strong> seconds each. Put them after line 4090.", TITLE, merge(TITLE, L("4092 BEEP 0.1,0", "4094 BEEP 0.1,7", "4096 BEEP 0.1,12")), "The notes must come before the program waits for fire."),
               task("Challenge", "Aliens that move sideways", "In the game, let an alien move <strong>1</strong> column to the left or right each time it goes down a row. It must stay on the screen. Put the new lines between line 550 and line 560.", TITLE, merge(TITLE, L("552 IF k<>2 THEN GO TO 560", "554 LET a=c(i)+1-2*INT (RND*2)", "556 IF a<0 OR a>30 THEN GO TO 560", "558 LET c(i)=a")), "1-2*INT (RND*2) gives 1 or -1.", "Line 552 skips the other kinds. The old picture is rubbed out already, in lines 540 and 550.")],
  "remember": REM9[6]},
]

if __name__ == "__main__":
    save_notes(9, "Section 9 Notes: Waves and the Boss",
               "Detailed notes for Section 9 of Code Like It's 1982: faster waves, RESTORE, a boss with hit points, game over, SAVE and LOAD for the best score, testing and game balance, with diagrams, examples, common mistakes and practice tasks.", concepts)
