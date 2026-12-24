"""Builds content/basic-course/notes-8.json (Section 8 notes; cards, alt text and Remember points come from make_basic_section8.py).
Run: python3 scripts/make_basic_notes8.py"""
import make_basic_notes1 as n1
from make_basic_notes1 import terms, im, task, save_notes, L
from make_basic_notes6 import change
from make_basic_section7 import merge
from make_basic_section8 import T8, REM8, CARDS, FLY, SUBS, POINTS, BOOM, DOUBLE, SHIELD

n1.T.update(T8)   # terms() looks here

FLY2 = merge(FLY, L('92 PRINT "Lasers ";w'))
BOX = L('10 PRINT "Ann"', "20 GO SUB 100", '30 PRINT "Ben"', "40 GO SUB 100", "50 STOP", "100 REM A row of stars", '110 PRINT "*****"', "120 RETURN")
SHOTS = L("10 LET score=0", "20 FOR i=1 TO 5", "30 READ k", "40 LET score=score+10*k", "50 NEXT i", '60 PRINT "Score ";score', "70 DATA 1,2,2,1,2")
MIXED = L("10 LET score=0", "20 FOR i=1 TO 6", "30 READ k", "40 IF k<3 THEN GO TO 70", "60 GO TO 80", "70 LET score=score+10*k", '80 PRINT "Score ";score', "90 NEXT i", "100 DATA 1,3,2,2,2,3")
COUNTDOWN = L("10 LET z=5", '20 PRINT "Boom ";z', "30 LET z=z-1", "40 IF z>0 THEN GO TO 20", '50 PRINT "Empty"')
ROW3 = L("10 LET saved=0", "20 LET prizes=0", "30 FOR i=1 TO 9", "40 READ k", "50 IF k=3 THEN GO SUB 100", "60 NEXT i", '70 PRINT "Prizes ";prizes', "80 STOP", "90 DATA 3,3,1,3,2,3,3,3,1", "100 LET saved=saved+1", "110 IF saved<3 THEN RETURN", "120 LET saved=0", "130 LET prizes=prizes+1", "140 RETURN")
CRASHES = L("10 LET lives=3", "20 LET shield=1", "30 FOR i=1 TO 3", "40 IF shield=1 THEN GO TO 70", "50 LET lives=lives-1", "60 GO TO 80", "70 LET shield=0", '80 PRINT "Lives ";lives', "90 NEXT i")
DOOR = L("10 LET door=0", "20 GO SUB 100", "30 LET door=1", "40 GO SUB 100", "50 STOP", "100 REM Show the door")

concepts = [
 {"id": "subroutine-notes", "lesson": "write-it-once", "title": "GO SUB and RETURN",
  "intro": "<p>A subroutine is a part of a program that does one job. You write it once, and then you use it from many places.</p>",
  "terms": terms("Subroutine", "GO SUB", "RETURN"),
  "steps": ["Give the subroutine high line numbers, away from the main program.", "Start it with a <code>REM</code> line that says what it does.", "End it with <code>RETURN</code>.", "Use it with <code>GO SUB</code> and its first line number.", "Put <code>STOP</code> or <code>GO TO</code> before it, so the program does not run into it."],
  "images": [im("go-sub-and-back"), im("stop-before-a-subroutine"), im("three-places-two-jobs")],
  "example": {"title": "two names, one subroutine", "intro": "<p>The subroutine at line 100 draws a line under each name.</p>", "code": CARDS,
              "explain": ["Line 20 jumps to line 100. <code>RETURN</code> goes back to line 30.", "Line 40 jumps to line 100 too. This time, <code>RETURN</code> goes back to line 50.", "Line 50 ends the program before it runs into the subroutine."]},
  "mistakes": [{"wrong": '10 GO SUB 100\n20 PRINT "End"\n100 PRINT "Job"\n110 RETURN', "why": "This shows Job, End, Job and then an error. There is no <code>STOP</code>, so the program runs into the subroutine.", "right": '10 GO SUB 100\n20 PRINT "End"\n30 STOP\n100 PRINT "Job"\n110 RETURN'},
               {"wrong": '10 GO TO 100\n20 PRINT "End"\n30 STOP\n100 PRINT "Job"\n110 RETURN', "why": "This gives an error. <code>GO TO</code> does not remember its place, so <code>RETURN</code> has nowhere to go.", "right": '10 GO SUB 100\n20 PRINT "End"\n30 STOP\n100 PRINT "Job"\n110 RETURN'}],
  "practice": [task("Easy", "One more name", "Show the name <strong>Cat</strong> after Ben, and use the subroutine to put stars under it. You need <strong>two</strong> new lines.", BOX, merge(BOX, L('42 PRINT "Cat"', "44 GO SUB 100")), "The new lines go between line 40 and line 50."),
               task("Medium", "Two beeps", "Write a subroutine at line <strong>100</strong> that plays note <strong>0</strong> and then note <strong>7</strong>, for <strong>0.1</strong> seconds each. The main program uses it already.", L('10 PRINT "Ready"', "20 GO SUB 100", '30 PRINT "Go"', "40 GO SUB 100", "50 STOP"), L('10 PRINT "Ready"', "20 GO SUB 100", '30 PRINT "Go"', "40 GO SUB 100", "50 STOP", "100 BEEP 0.1,0", "110 BEEP 0.1,7", "120 RETURN"), "Do not forget RETURN at the end.", "Turn on the sound to hear it."),
               task("Challenge", "A line of any length", "Write a subroutine at line <strong>100</strong> that prints <strong>n</strong> stars on one row. The program should show 4 stars and then 9 stars.", L("10 LET n=4", "20 GO SUB 100", "30 LET n=9", "40 GO SUB 100", "50 STOP"), L("10 LET n=4", "20 GO SUB 100", "30 LET n=9", "40 GO SUB 100", "50 STOP", "100 FOR i=1 TO n", '110 PRINT "*";', "120 NEXT i", "130 PRINT", "140 RETURN"), "Use a loop from 1 to n. The ; keeps the stars on one row.", "PRINT on its own goes to the next row.")],
  "remember": REM8[1]},
 {"id": "score-notes", "lesson": "keep-score", "title": "Points and the score",
  "intro": "<p>A counter adds 1. A score can add different points for different things. In the game, <code>10*k</code> gives the points for a hit.</p>",
  "terms": [],
  "steps": ["Start with <code>LET score=0</code>.", "For a meteor or an alien, add <code>10*k</code>.", "For a saved astronaut, add 50.", "For a shot astronaut, take 50 away and reset <code>saved</code>.", "<strong>After</strong> that, check if the score is below 0. If it is, set it to 0.", "Print the score with a space after it, because it can get shorter."],
  "images": [im("points-for-each-kind"), im("two-paths-after-a-hit"), im("score-on-row-0")],
  "example": {"title": "the game with a score", "intro": "<p>Move with <strong>o</strong> and <strong>p</strong>, and fire with <strong>space</strong>.</p>", "code": POINTS,
              "explain": ["Line 1030 looks for a bad shot.", "Line 1040 adds the points for a meteor or an alien.", "Lines 1080 to 1095 are for a shot astronaut.", "Line 1125 adds 50 for a catch.", "Line 1250 shows the score."]},
  "mistakes": [{"wrong": "10 LET score=20\n20 IF score<0 THEN LET score=0\n30 LET score=score-50\n40 PRINT score", "why": "This runs, but it shows -30. The check comes too early. Take the points away first.", "right": "10 LET score=20\n20 LET score=score-50\n30 IF score<0 THEN LET score=0\n40 PRINT score"},
               {"wrong": "10 LET score=0\n20 FOR k=1 TO 2\n30 LET score=10*k\n40 NEXT k\n50 PRINT score", "why": "This runs, but it shows 20, not 30. Line 30 forgets the old score. Add the new points to it.", "right": "10 LET score=0\n20 FOR k=1 TO 2\n30 LET score=score+10*k\n40 NEXT k\n50 PRINT score"}],
  "practice": [task("Easy", "Double points", "The <code>DATA</code> line holds five hits. The score is <strong>80</strong>. Make each hit worth <strong>twice</strong> as much, so the score is <strong>160</strong>. Change one number.", SHOTS, change(SHOTS, ("40 LET score=score+10*k", "40 LET score=score+20*k")), "Look at line 40.", "A meteor now gives 20 points, and an alien gives 40."),
               task("Medium", "Bad shots", "Kind 3 is an astronaut. Add lines <strong>50</strong> and <strong>55</strong>: take 50 points away, and never let the score go below 0. The last score should be <strong>10</strong>.", MIXED, merge(MIXED, L("50 LET score=score-50", "55 IF score<0 THEN LET score=0")), "Line 40 jumps over these lines for a meteor or an alien.", "The scores are 10, 0, 20, 40, 60 and 10."),
               task("Challenge", "A better prize", "In the game, the <strong>third</strong> astronaut in a row should give <strong>100</strong> points more. Two new lines are enough.", POINTS, merge(POINTS, L("1122 IF saved<>3 THEN GO TO 1125", "1123 LET score=score+100")), "Use one line to skip the prize when saved is not 3, and one line to add the points.", "saved is already 1 more at line 1120, so check for 3.")],
  "remember": REM8[2]},
 {"id": "explosion-notes", "lesson": "boom", "title": "Explosions and sounds",
  "intro": "<p>An explosion is a fifth kind of thing. It has its own picture, and a countdown that says how long it stays. Short sounds make it feel real.</p>",
  "terms": terms("Sound effect"),
  "steps": ["Load two more squares, 160 and 161, for the picture.", "After a hit or a crash, set <code>t(i)</code> to 5 and <code>z(i)</code> to 5.", "Draw the explosion, and play two short notes.", "In each turn, take 1 from <code>z(i)</code>.", "When <code>z(i)</code> is 0, empty the place."],
  "images": [im("two-squares-make-an-explosion"), im("explosion-countdown"), im("sounds-high-and-low")],
  "example": {"title": "the game with explosions", "intro": "<p>Shoot a meteor, and watch the explosion while the other things move on.</p>", "code": BOOM,
              "explain": ["Lines 152 and 154 put the explosion in <code>u$(5)</code> and <code>d$(5)</code>.", "Line 195 makes the array for the countdown.", "Line 425 finds an explosion and jumps to line 1900.", "Lines 1400 to 1480 start an explosion.", "Lines 1900 to 1940 count down, and then empty the place."]},
  "mistakes": [{"wrong": '10 PRINT "Boom"\n20 BEEP 2,-12\n30 PRINT "Go on"', "why": "This runs, but everything waits for two seconds. In a game, use a very short note.", "right": '10 PRINT "Boom"\n20 BEEP 0.02,-12\n30 PRINT "Go on"'},
               {"wrong": '10 LET z=3\n20 LET z=z-1\n30 IF z<3 THEN PRINT "Empty"', "why": "This runs, but the explosion ends after one turn. Wait until the countdown is 0.", "right": '10 LET z=3\n20 LET z=z-1\n30 IF z>0 THEN GO TO 20\n40 PRINT "Empty"'}],
  "practice": [task("Easy", "A longer explosion", "Make the explosion count down from <strong>8</strong>. Change one number.", COUNTDOWN, change(COUNTDOWN, ("10 LET z=5", "10 LET z=8")), "The countdown starts in line 10."),
               task("Medium", "A prize sound", "Play the notes <strong>12</strong>, <strong>16</strong> and <strong>19</strong>, for <strong>0.05</strong> seconds each. Then show <strong>Well done</strong>.", L("10 REM A prize sound"), L("10 REM A prize sound", "20 BEEP 0.05,12", "30 BEEP 0.05,16", "40 BEEP 0.05,19", '50 PRINT "Well done"'), "Notes that go up sound like a prize."),
               task("Challenge", "Changing colours", "In the game, make the explosion change from yellow to <strong>red</strong> when its countdown is at <strong>2</strong>. After line 1930, draw it again with <code>INK 2</code>.", BOOM, merge(BOOM, L("1931 IF z(i)<>2 THEN GO TO 620", "1932 INK 2", "1934 PRINT AT n,c(i);u$(5)", "1936 PRINT AT n+1,c(i);d$(5)")), "Skip the new lines when z(i) is not 2. Then draw the two halves, as in lines 1440 and 1450.", "The explosion is red for its last two turns.")],
  "remember": REM8[3]},
 {"id": "double-laser-notes", "lesson": "double-laser", "title": "The double laser",
  "intro": "<p>Three saved astronauts in a row give a power-up: two lasers, side by side. They fill four columns, so they hit more things.</p>",
  "terms": terms("Power-up"),
  "steps": ["Start with <code>LET lasers=1</code>.", "When <code>saved</code> is 3, use the subroutine at line 1600. It sets <code>saved</code> to 0 and <code>lasers</code> to 2.", "When you fire, copy <code>lasers</code> into <code>w</code>.", "The subroutine at line 1500 draws one laser or two. The text <code>b$</code> decides if it draws or rubs out.",
            "Skip the check if the rows are not close. Then use <code>h&lt;=w</code> to look for a hit.", "A crash sets <code>lasers</code> back to 1."],
  "images": [im("three-in-a-row"), im("two-lasers-side-by-side"), im("how-far-a-hit-can-be")],
  "example": {"title": "a double laser flies up", "intro": "<p>This short program uses one subroutine to draw the laser and to rub it out.</p>", "code": FLY,
              "explain": ["Lines 40 and 50 draw the laser.", "Lines 70 and 80 rub it out, because <code>b$</code> holds two spaces.", "Line 120 goes back early if there is only one laser.", "Lines 130 and 140 print one column to the left and one to the right."]},
  "mistakes": [{"wrong": '10 LET lx=0\n20 PRINT AT 10,lx-1;"||"', "why": "This gives an error, because there is no column -1. Check the edge first.", "right": '10 LET lx=0\n20 IF lx=0 THEN GO TO 40\n30 PRINT AT 10,lx-1;"||"\n40 PRINT AT 10,lx+1;"||"'},
               {"wrong": "10 LET saved=0\n20 FOR i=1 TO 6\n30 LET saved=saved+1\n40 IF saved=3 THEN PRINT i\n50 NEXT i", "why": "This runs, but it shows only 3. The count never starts again, so there is no second prize after 6.", "right": "10 LET saved=0\n20 FOR i=1 TO 6\n30 LET saved=saved+1\n40 IF saved<3 THEN GO TO 70\n50 PRINT i\n60 LET saved=0\n70 NEXT i"}],
  "practice": [task("Easy", "One laser", "Make this program show <strong>one</strong> laser, not two. Change one number.", FLY2, change(FLY2, ("20 LET w=2", "20 LET w=1")), "w says how many lasers there are."),
               task("Medium", "In a row", "The <code>DATA</code> line holds nine shots and catches. Kind 3 is a saved astronaut. The program gives <strong>2</strong> prizes, but it should give <strong>1</strong>, because the other kinds must start the count again. Add <strong>one</strong> line.", ROW3, merge(ROW3, L("45 IF k<3 THEN LET saved=0")), "The new line goes after line 40. If k is less than 3, reset saved.", "Only the last three astronauts are in a row."),
               task("Challenge", "Start with a prize", "In the game, let the player <strong>start</strong> with the double laser, and show DOUBLE LASER at row <strong>1</strong>, column <strong>0</strong> from the beginning. Change one line and add one.", DOUBLE, merge(DOUBLE, L("255 LET lasers=2", '295 PRINT AT 1,0;"DOUBLE LASER"')), "Look at lines 255 and 1670.", "A crash still takes it away.")],
  "remember": REM8[4]},
 {"id": "shield-notes", "lesson": "shield", "title": "The shield is a flag",
  "intro": "<p>The shield is on or off. A flag remembers that: 1 means on, and 0 means off. The shield takes one crash, and then it is gone.</p>",
  "terms": terms("Flag"),
  "steps": ["Start with <code>LET shield=0</code>.", "At a power-up, look at <code>lasers</code>. If it is already 2, turn the shield on.", "In a crash, look at the shield first.", "If it is on, set it to 0. Take no life.", "If it is off, take one life, and set <code>lasers</code> to 1.", "Use <code>INK 7-2*shield</code> for the colour of the ship."],
  "images": [im("flag-on-or-off"), im("crash-with-a-shield"), im("which-power-up"), im("power-up-plan")],
  "example": {"title": "the whole game so far", "intro": "<p>This is the project of Section 8. Section 9 adds waves and a boss.</p>", "code": SHIELD,
              "explain": ["Lines 230 to 290 set up the score, the power-ups and the screen.", "Line 630 colours the ship.", "Lines 1140 to 1195 are for a crash with no shield.", "Lines 1600 to 1695 give the double laser.", "Lines 1700 to 1750 use up the shield, and lines 1800 to 1860 turn it on."]},
  "mistakes": [{"wrong": "10 LET shield=1\n20 LET lives=3\n30 LET lives=lives-1\n40 IF shield=1 THEN LET shield=0\n50 PRINT lives", "why": "This runs, but it takes a life and the shield. Look at the shield <strong>before</strong> you take a life.", "right": "10 LET shield=1\n20 LET lives=3\n30 IF shield=1 THEN GO TO 60\n40 LET lives=lives-1\n50 GO TO 70\n60 LET shield=0\n70 PRINT lives"},
               {"wrong": "10 PAPER 0\n20 CLS\n30 LET shield=1\n40 INK 7-(7*shield)\n50 PRINT \"My ship\"", "why": "This runs, but you see nothing. 7-7 is 0, and black text does not show on a black screen.", "right": "10 PAPER 0\n20 CLS\n30 LET shield=1\n40 INK 7-2*shield\n50 PRINT \"My ship\""}],
  "practice": [task("Easy", "No shield", "Start this program with <strong>no</strong> shield. Change one number. The player should have <strong>0</strong> lives at the end.", CRASHES, change(CRASHES, ("20 LET shield=1", "20 LET shield=0")), "0 means off."),
               task("Medium", "Open or closed", "<code>door</code> is a flag. Finish the subroutine: show <strong>Closed</strong> if it is 0, and <strong>Open</strong> if it is 1.", DOOR, DOOR + L('110 IF door=0 THEN PRINT "Closed"', '120 IF door=1 THEN PRINT "Open"', "130 RETURN"), "You need two IF lines and RETURN."),
               task("Challenge", "A stronger shield", "In the game, make the shield take <strong>two</strong> crashes. Turn it on with <strong>2</strong>, take <strong>1</strong> away in each crash, and hide the word SHIELD only when it is 0. Lines 630 and 1140 must change too.", SHIELD, merge(SHIELD, L("630 INK 7-shield", "1140 IF shield>0 THEN GO TO 1700", "1710 LET shield=shield-1", "1715 IF shield>0 THEN GO TO 1730", "1810 LET shield=2")), "shield is not a flag now. It is a counter. Use shield>0 in line 1140, and INK 7-shield in line 630.", "The ship is light blue at 2, yellow at 1 and white at 0.")],
  "remember": REM8[5]},
]

if __name__ == "__main__":
    save_notes(8, "Section 8 Notes: Score, Sound and Power-ups",
               "Detailed notes for Section 8 of Code Like It's 1982: GO SUB and RETURN, points and score, explosions, sound effects, the double laser and the shield, with diagrams, examples, common mistakes and practice tasks.", concepts)
