"""Builds content/basic-course/notes-6.json (Section 6 notes; cards, alt text and Remember points come from make_basic_section6.py).
Run: python3 scripts/make_basic_notes6.py"""
import make_basic_notes1 as n1
from make_basic_notes1 import terms, im, task, save_notes, L
from make_basic_section4 import ALIEN, METEOR, data, without
from make_basic_section6 import T6, REM6, ROW6, ONE, SIX, MIX

n1.T.update(T6)   # terms() looks here

STARS = L("10 DIM c(6)", "20 DIM y(6)", "30 DIM f(6)", "40 FOR i=1 TO 6", "50 LET c(i)=INT (RND*32)", "60 LET f(i)=0.1+RND*0.3", "70 NEXT i", "80 FOR i=1 TO 6", '90 PRINT AT INT y(i),c(i);" "', "100 LET y(i)=y(i)+f(i)", "110 IF y(i)>21 THEN LET y(i)=0",
          '120 PRINT AT INT y(i),c(i);"*"', "130 NEXT i", "140 PAUSE 3", "150 GO TO 80")


def change(rows, *pairs):
    """The program with some lines changed. pairs: (old line, new line)."""
    for old, new in pairs:
        assert old in rows, old
        rows = [new if r == old else r for r in rows]
    return rows


concepts = [
 {"id": "arrays-notes", "lesson": "one-name-many-values", "title": "Arrays and DIM",
  "intro": "<p>An array keeps many values under one name. Think of a row of boxes with numbers on them. In the game, one array holds the rows of all six falling things.</p>",
  "terms": terms("Array", "DIM", "Index"),
  "steps": ["Choose a name with one letter, such as <code>y</code>.", "Make the array before you use it: <code>DIM y(6)</code>.", "Put a value in a box: <code>LET y(3)=8</code>.", "Use the box like any other variable: <code>PRINT y(3)</code>.",
            "Use <code>DIM</code> only once for each array. If it runs again, it fills the array with zeros."],
  "images": [im("six-boxes-one-name"), im("parts-of-an-array")],
  "example": {"title": "three lives", "intro": "<p>Three players each have some lives. Player 2 loses one.</p>", "code": L("10 DIM v(3)", "20 LET v(1)=3", "30 LET v(2)=3", "40 LET v(3)=5", "50 LET v(2)=v(2)-1", "60 PRINT v(1)", "70 PRINT v(2)", "80 PRINT v(3)"),
              "explain": ["Line 10 makes three boxes.", "Line 50 changes only box 2.", "The screen shows 3, 2 and 5."]},
  "mistakes": [{"wrong": "10 LET y(1)=5\n20 DIM y(6)", "why": "The array must be made before you use it.", "right": "10 DIM y(6)\n20 LET y(1)=5"},
               {"wrong": "10 DIM y(6)\n20 LET y(0)=5", "why": "The first box is number 1. There is no box 0.", "right": "10 DIM y(6)\n20 LET y(1)=5"},
               {"wrong": "10 DIM rows(6)", "why": "An array name is one letter only.", "right": "10 DIM r(6)"}],
  "practice": [task("Easy", "Five scores", "Make an array called <code>s</code> with <strong>5</strong> numbers. Put <strong>100</strong> in box 1 and <strong>250</strong> in box 5. Then show both boxes.", L("10 DIM s(5)"), L("10 DIM s(5)", "20 LET s(1)=100", "30 LET s(5)=250", "40 PRINT s(1)", "50 PRINT s(5)"), "The index goes in brackets, and the value goes after the equals sign."),
               task("Medium", "Add them up", "Show the <strong>total</strong> of the three boxes with one <code>PRINT</code> line.", L("10 DIM a(3)", "20 LET a(1)=12", "30 LET a(2)=30", "40 LET a(3)=8"), L("10 DIM a(3)", "20 LET a(1)=12", "30 LET a(2)=30", "40 LET a(3)=8", "50 PRINT a(1)+a(2)+a(3)"), "The screen shows 50."),
               task("Challenge", "Swap two boxes", "Swap the values of box 1 and box 2, so that the screen shows <strong>9</strong> and then <strong>4</strong>. Do not change lines 10 to 30.", L("10 DIM a(2)", "20 LET a(1)=4", "30 LET a(2)=9", "70 PRINT a(1)", "80 PRINT a(2)"), L("10 DIM a(2)", "20 LET a(1)=4", "30 LET a(2)=9", "40 LET k=a(1)", "50 LET a(1)=a(2)", "60 LET a(2)=k", "70 PRINT a(1)", "80 PRINT a(2)"), "Keep one value safe in another variable first.", "Without line 40, the 4 is lost when line 50 runs.")],
  "remember": REM6[1]},
 {"id": "loops-and-arrays-notes", "lesson": "fill-an-array-with-a-loop", "title": "Loops and arrays",
  "intro": "<p>The index can be a variable. So a <code>FOR...NEXT</code> loop can visit every box, and you write the line only once.</p>",
  "terms": [],
  "steps": ["Make the array: <code>DIM c(6)</code>.", "Start a loop that goes from box 1 to the last box: <code>FOR i=1 TO 6</code>.", "Use <code>c(i)</code> inside the loop.", "End the loop with <code>NEXT i</code>.",
            "For a random column, use <code>INT (RND*31)</code>. A picture with two columns must not start in column 31."],
  "images": [im("index-in-a-loop"), im("two-columns-wide")],
  "example": {"title": "six meteors in random columns", "intro": "<p>One loop fills the array, and the next loop draws the meteors.</p>", "code": ROW6, "explain": ["Lines 120 to 140 put a random column in each box.", "Lines 150 to 180 draw the meteors. The rows are 3, 6, 9, 12, 15 and 18, because of <code>i*3</code>."]},
  "mistakes": [{"wrong": "10 DIM c(6)\n20 FOR i=1 TO 10\n30 LET c(i)=5\n40 NEXT i", "why": "The loop goes past the last box, so the program stops at box 7.", "right": "10 DIM c(6)\n20 FOR i=1 TO 6\n30 LET c(i)=5\n40 NEXT i"},
               {"wrong": "10 FOR i=1 TO 6\n20 DIM c(6)\n30 LET c(i)=i\n40 NEXT i\n50 PRINT c(1)", "why": "This runs, but it shows 0. <code>DIM</code> is inside the loop, so it empties the array in every turn.", "right": "10 DIM c(6)\n20 FOR i=1 TO 6\n30 LET c(i)=i\n40 NEXT i\n50 PRINT c(1)"}],
  "practice": [task("Easy", "Times seven", "Fill the array with <strong>7, 14, 21</strong> and so on. Change only line 30.", L("10 DIM a(5)", "20 FOR i=1 TO 5", "30 LET a(i)=i", "40 NEXT i", "50 FOR i=1 TO 5", "60 PRINT a(i)", "70 NEXT i"), L("10 DIM a(5)", "20 FOR i=1 TO 5", "30 LET a(i)=i*7", "40 NEXT i", "50 FOR i=1 TO 5", "60 PRINT a(i)", "70 NEXT i"), "The last number is 5 x 7, which is 35."),
               task("Medium", "Six dice", "Throw six dice. Put a random number from <strong>1 to 6</strong> in each box of <code>d</code>. Lines 50 to 70 show them.", L("10 DIM d(6)", "50 FOR i=1 TO 6", "60 PRINT d(i)", "70 NEXT i"), L("10 DIM d(6)", "20 FOR i=1 TO 6", "30 LET d(i)=INT (RND*6)+1", "40 NEXT i", "50 FOR i=1 TO 6", "60 PRINT d(i)", "70 NEXT i"), "INT (RND*6) gives 0 to 5, so add 1."),
               task("Challenge", "The lowest meteor", "The array holds the rows of five meteors. Find the <strong>biggest</strong> row number, because that meteor is the lowest on the screen. The screen should show <strong>17</strong>.", L("10 DIM y(5)", "20 FOR i=1 TO 5", "30 READ b", "40 LET y(i)=b", "50 NEXT i", "110 DATA 4,17,9,2,13"), L("10 DIM y(5)", "20 FOR i=1 TO 5", "30 READ b", "40 LET y(i)=b", "50 NEXT i", "60 LET m=0", "70 FOR i=1 TO 5", "80 IF y(i)>m THEN LET m=y(i)", "90 NEXT i", "100 PRINT m", "110 DATA 4,17,9,2,13"), "m is the biggest row found so far. It starts at 0.", "Line 80 changes m only when it finds a bigger row.")],
  "remember": REM6[2]},
 {"id": "falling-notes", "lesson": "one-meteor-falls", "title": "One falling meteor",
  "intro": "<p>A falling thing has a column that stays the same and a row that grows. Add a small part of a row in each turn, so that the game loop can go round quickly while the meteor falls slowly.</p>",
  "terms": [],
  "steps": ["Choose a random column <code>c</code>, and start at row 0: <code>LET y=0</code>.", "Keep the old row: <code>LET r=INT y</code>.", "Move down a little: <code>LET y=y+0.25</code>.", "Find the new row: <code>LET n=INT y</code>.",
            "If <code>n</code> is not the same as <code>r</code>, rub out the old picture on both of its rows.", "If <code>n</code> is more than 20, start again with a new column.", "Draw the picture at row <code>n</code>, wait with <code>PAUSE 3</code>, and go back."],
  "images": [im("quarter-steps"), im("rub-out-both-rows"), im("one-meteor-plan")],
  "example": {"title": "one meteor, again and again", "intro": "<p>This program never ends. Press <strong>Stop</strong> when you have seen enough.</p>", "code": ONE, "explain": ["Lines 110 and 120 start a new meteor at the top.", "Lines 130 to 150 move it and find the old row and the new row.", "Lines 160 to 180 rub it out, but only when the row has changed.", "Lines 200 to 230 draw it, wait and go back."]},
  "mistakes": [{"wrong": '10 LET y=2\n20 LET y=y+0.25\n30 PRINT AT 0,0;y', "why": "This runs, but it shows 2.25. A row for <code>PRINT AT</code> should be a whole number, so use <code>INT</code>.", "right": '10 LET y=2\n20 LET y=y+0.25\n30 PRINT AT 0,0;INT y'},
               {"wrong": '10 PRINT AT 5,8;"AB"\n20 PRINT AT 6,8;"CD"\n30 PRINT AT 5,8;"  "', "why": "This rubs out only the top half. The bottom half stays on the screen.", "right": '10 PRINT AT 5,8;"AB"\n20 PRINT AT 6,8;"CD"\n30 PRINT AT 5,8;"  "\n40 PRINT AT 6,8;"  "'}],
  "practice": [task("Easy", "Twice as fast", "Make the meteor fall <strong>twice</strong> as fast. Change one number.", ONE, change(ONE, ("140 LET y=y+0.25", "140 LET y=y+0.5")), "Two times 0.25 is 0.5.", "Now the row changes every two turns."),
               task("Medium", "A falling alien", "The <code>DATA</code> lines now hold the numbers of the alien. Make it <strong>green</strong> (4), and make it fall only in the <strong>left half</strong> of the screen, in columns 0 to 15.", without(ONE, *range(300, 400, 10)) + data(ALIEN, 300), change(without(ONE, *range(300, 400, 10)) + data(ALIEN, 300), ("100 INK 2", "100 INK 4"), ("110 LET c=INT (RND*31)", "110 LET c=INT (RND*16)")), "INT (RND*16) gives 0 to 15."),
               task("Challenge", "It lands", "Make the meteor <strong>stop</strong> at row 20 and stay on the screen. Then show the word <strong>BANG!</strong> at row 10, column 13, and end the program.", ONE, change(without(ONE, *range(300, 400, 10)), ("230 GO TO 130", "230 IF n<20 THEN GO TO 130")) + L('240 PRINT AT 10,13;"BANG!"') + data(METEOR, 300), "Go back only while n is less than 20.", "After line 230, the program goes on to line 240. Line 190 is not needed any more.")],
  "remember": REM6[3]},
 {"id": "six-things-notes", "lesson": "six-at-once", "title": "Moving six things",
  "intro": "<p>Each falling thing needs a column, a row and a speed. Use one array for each fact. Then one loop can move them all.</p>",
  "terms": [],
  "steps": ["Make three arrays: <code>DIM c(6)</code>, <code>DIM y(6)</code> and <code>DIM f(6)</code>.", "Fill the columns and the speeds with a loop.", "In the game loop, use <code>FOR i=1 TO 6</code>. Rub out, move and draw thing <code>i</code>.", "When a thing is past the bottom, give it a new column and set its row to 0.", "Put <code>PAUSE 3</code> after <code>NEXT i</code>, so that the game waits once in each turn."],
  "images": [im("three-arrays-one-thing"), im("one-loop-moves-six")],
  "example": {"title": "a meteor shower", "intro": "<p>Compare this with the program for one meteor. The lines are almost the same, but with <code>(i)</code>.</p>", "code": SIX, "explain": ["Lines 140 to 170 give each meteor a column and a speed.", "Lines 180 to 310 move each meteor once.", "Lines 260 to 280 start a meteor again at the top.", "Line 320 waits, and line 330 goes back for the next turn."]},
  "mistakes": [{"wrong": "10 DIM y(6)\n20 FOR i=1 TO 6\n30 LET y(1)=y(1)+1\n40 NEXT i\n50 PRINT y(6)", "why": "This runs, but it moves thing 1 six times and the others not at all. Use the index <code>i</code>.", "right": "10 DIM y(6)\n20 FOR i=1 TO 6\n30 LET y(i)=y(i)+1\n40 NEXT i\n50 PRINT y(6)"},
               {"wrong": '10 FOR i=1 TO 6\n20 PRINT AT 5,i;"*"\n30 PAUSE 3\n40 NEXT i', "why": "This runs, but it waits after every thing. With six things, the game is six times slower.", "right": '10 FOR i=1 TO 6\n20 PRINT AT 5,i;"*"\n30 NEXT i\n40 PAUSE 3'}],
  "practice": [task("Easy", "Only three", "Show only <strong>three</strong> meteors. Change the two <code>FOR</code> lines.", SIX, change(SIX, ("140 FOR i=1 TO 6", "140 FOR i=1 TO 3"), ("180 FOR i=1 TO 6", "180 FOR i=1 TO 3")), "The arrays still have six boxes, but the loops use only the first three."),
               task("Medium", "Slow to fast", "Make meteor 1 the <strong>slowest</strong> and meteor 6 the <strong>fastest</strong>. Use <code>i</code> to work out each speed.", SIX, change(SIX, ("160 LET f(i)=0.1+RND*0.3", "160 LET f(i)=i*0.05")), "The speeds go from 0.05 to 0.3.", "Other small numbers work too, such as i*0.06."),
               task("Challenge", "Snow", "Six stars fall. Turn them into <strong>20</strong> snowflakes. Change only numbers.", STARS, [r.replace("(6)", "(20)").replace("TO 6", "TO 20") for r in STARS], "Change the size in three DIM lines and the end of two loops.", "The lines that move the stars stay the same.")],
  "remember": REM6[4]},
 {"id": "kinds-notes", "lesson": "meteors-aliens-and-astronauts", "title": "Text arrays, kinds and waiting",
  "intro": "<p>The pictures go in two text arrays. Another array, <code>t</code>, says what each thing is. A countdown called <code>gap</code> keeps the things apart.</p>",
  "terms": terms("Text array"),
  "steps": ["Make the text arrays: <code>DIM u$(4,2)</code> and <code>DIM d$(4,2)</code>. That is 4 texts with 2 characters each.", "Fill them with a loop. Kind 1 is the meteor, 2 the alien, 3 the astronaut and 4 the ship.", "In each turn, take 1 from <code>gap</code>.",
            "If place <code>i</code> is empty and <code>gap</code> is not more than 0, start a new thing with a random kind, column and speed. Then set <code>gap</code> to 14.", "Draw with <code>INK 2*k</code>, <code>u$(k)</code> and <code>d$(k)</code>.", "When a thing is past the bottom, set <code>t(i)</code> to 0. Its place is empty again."],
  "images": [im("text-array-rows"), im("four-kinds-in-two-arrays"), im("what-t-says"), im("wait-between-things")],
  "example": {"title": "three kinds of falling things", "intro": "<p>This is the falling part of Star Rescue. In the full game, the aliens also move from side to side.</p>", "code": MIX, "explain": ["Lines 80 to 150 put the pictures in the two text arrays.", "Lines 440 to 495 start a new thing in an empty place.", "Lines 500 to 580 move a thing and rub it out. Line 570 empties its place.", "Lines 590 to 610 draw it in its own colour."]},
  "mistakes": [{"wrong": '10 DIM n$(3)\n20 LET n$(1)="ALIEN"\n30 PRINT n$(1)', "why": "This runs, but it shows only A. With one number, <code>DIM n$(3)</code> makes one text with 3 characters. You need two numbers: how many texts, and how long each one is.", "right": '10 DIM n$(3,5)\n20 LET n$(1)="ALIEN"\n30 PRINT n$(1)'},
               {"wrong": "10 LET k=INT (RND*3)\n20 PRINT k", "why": "This runs, but it gives 0, 1 or 2. Kind 0 means empty, so add 1.", "right": "10 LET k=INT (RND*3)+1\n20 PRINT k"}],
  "practice": [task("Easy", "A busy sky", "Make new things come <strong>twice</strong> as often. Change one number.", MIX, change(MIX, ("490 LET gap=14", "490 LET gap=7")), "Half of 14 is 7.", "There are still only six places, so sometimes a new thing must wait for an empty one."),
               task("Medium", "No astronauts", "Let only <strong>meteors</strong> and <strong>aliens</strong> fall. Change one line.", MIX, change(MIX, ("450 LET t(i)=INT (RND*3)+1", "450 LET t(i)=INT (RND*2)+1")), "INT (RND*2)+1 gives 1 or 2."),
               task("Challenge", "Mostly meteors", "Make about <strong>half</strong> of the things meteors, a <strong>quarter</strong> aliens and a <strong>quarter</strong> astronauts. Hint: put <code>RND</code> in a variable, then use <code>IF</code>.", MIX, sorted(without(MIX, 450) + L("450 LET a=RND", "452 LET t(i)=1", "454 IF a>0.5 THEN LET t(i)=2", "456 IF a>0.75 THEN LET t(i)=3"), key=lambda r: int(r.split()[0])), "Start with a meteor. Change it to an alien if a is more than 0.5, and to an astronaut if a is more than 0.75.", "Star Rescue uses the same trick.")],
  "remember": REM6[5]},
]

if __name__ == "__main__":
    save_notes(6, "Section 6 Notes: Things That Fall",
               "Detailed notes for Section 6 of Code Like It's 1982: arrays, DIM, loops, falling meteors, six things at once, and text arrays, with diagrams, examples, common mistakes and practice tasks.", concepts)
