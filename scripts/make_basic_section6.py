"""Builds content/basic-course/section-6.json (Code Like It's 1982, Section 6 Things That Fall). Run: python3 scripts/make_basic_section6.py
Diagrams: section_6() in scripts/make_basic_diagrams.py. Notes: scripts/make_basic_notes6.py reuses T6, ALT6, REM6 and the programs.
Key word cards and Remember sentences were approved by Mark on 24 Dec 2026 (claude/basic-course-section6-proposal.md).
The names t, y, c, f, u$, d$ and gap, and the pictures, match star-rescue.bas. Every loop that moves something has PAUSE 3."""
import make_basic_section1 as s1
from make_basic_section1 import L, has, line, order, VALID, quiz, true_false, save, img
from make_basic_section3 import endless
from make_basic_section4 import GAME, METEOR, SHIP, data, drawn, picture, without, swap

ALT6 = {
    "six-boxes-one-name": "An array called y drawn as six boxes in a row, with the numbers 1 to 6 under them. y(1) holds 5, y(2) holds 12 and the other four hold 0. DIM y(6) makes the six boxes.",
    "parts-of-an-array": "The parts of LET y(3)=8. y is the name of the array. 3, in brackets, is the index: it says which box. 8 is the value that goes into the box.",
    "index-in-a-loop": "The line PRINT y(i) in a loop with three turns. When i is 1, y(i) means y(1), which is 4. When i is 2, it means y(2), which is 9. When i is 3, it means y(3), which is 15.",
    "two-columns-wide": "The columns of the screen from 0 to 31. A meteor is two columns wide. The first place for it is column 0, where it fills columns 0 and 1. The last place is column 30, where it fills columns 30 and 31.",
    "quarter-steps": "A table of five turns. y goes 5, 5.25, 5.5, 5.75, 6. INT y stays 5 for the first four and then becomes 6, so the meteor moves down one row after four turns.",
    "rub-out-both-rows": "Three small screens. 1, the old meteor is at rows r and r+1. 2, two spaces are printed on each of the two rows, so it disappears. 3, the meteor is drawn one row lower, at row n.",
    "one-meteor-plan": "The steps of the loop. Remember the old row. Add 0.25. Work out the new row. If the row is the same, go straight to drawing. If not, rub out the old meteor first. If the new row is below the screen, go back and start a new meteor at the top.",
    "three-arrays-one-thing": "A table with six columns, for things 1 to 6, and three rows, for the arrays c, y and f. The column for thing 2 is marked: c(2) is 12, y(2) is 5 and f(2) is 0.3. Together they say where thing 2 is and how fast it falls.",
    "one-loop-moves-six": "FOR i=1 TO 6 at the top, NEXT i at the bottom, and an arrow back. In the first turn, meteor 1 moves. In the second turn, meteor 2 moves, and so on up to meteor 6. Then the program pauses and starts the loop again.",
    "text-array-rows": "The array n$ made with DIM n$(3,9), drawn as three rows of nine squares. Row 1 holds METEOR and three spaces. Row 2 holds ALIEN and four spaces. Row 3 holds ASTRONAUT, which fills all nine squares.",
    "four-kinds-in-two-arrays": "Four pictures, each cut into a top half and a bottom half. 1 is the meteor, 2 the alien, 3 the astronaut and 4 the ship. The top halves are u$(1) to u$(4), and the bottom halves are d$(1) to d$(4).",
    "what-t-says": "What the number in t(i) means. 0 is an empty place. 1 is a red meteor, INK 2. 2 is a green alien, INK 4. 3 is a yellow astronaut, INK 6. The colour is always 2 times the kind.",
    "wait-between-things": "A line of turns. A new thing starts at turn 1, turn 15 and turn 29. Between them, gap counts down from 14 to 1, and nothing new starts.",
    "falling-sky-plan": "The plan for Falling sky. The loop has four parts: 1, read the keys and move the ship. 2, move the laser. 3, move the falling things. 4, draw the ship, wait and go back to part 1. The screen shows a red meteor, a green alien and a yellow astronaut above a white ship with a laser.",
}
s1.ALT.update(ALT6)   # img() looks here

T6 = {
    "Array": {"word": "Array", "say": "A set of variables that share one name. Each one has its own number.", "eg": "y(1), y(2), y(3)"},
    "DIM": {"word": "DIM", "say": "Makes an array and sets its size.", "eg": "DIM y(6)", "mark": "DIM"},
    "Index": {"word": "Index", "say": "The number in brackets. It says which value in the array you mean.", "eg": "y(3)", "mark": "3"},
    "Text array": {"word": "Text array", "say": "An array that holds text. The last number in <code>DIM</code> is how many characters each text has.", "eg": "DIM u$(4,2)", "mark": "2"},
}

REM6 = {
    1: ["<code>DIM y(6)</code> makes <code>y(1)</code> to <code>y(6)</code>. There is no <code>y(0)</code>.", "Every number in a new array starts at 0.", "An array name is one letter."],
    2: ["The index can be a variable. When <code>i</code> is 2, <code>y(i)</code> means <code>y(2)</code>.", "One loop can fill or show the whole array.", "<code>INT (RND*31)</code> gives a random column from 0 to 30."],
    3: ["Add 0.25 to the row each turn, and the meteor moves down one row every four turns.", "<code>INT</code> gives the whole row number for <code>PRINT AT</code>."],
    4: ["One <code>FOR...NEXT</code> loop moves all six things, one after another.", "<code>c(2)</code>, <code>y(2)</code> and <code>f(2)</code> all belong to thing number 2."],
    5: ["<code>t(i)</code> says what the thing is: 1 meteor, 2 alien, 3 astronaut. 0 means empty.", "Wait a few turns before each new thing, so they do not all fall together."],
}

# ---------- The programs. Each lesson starts from a working copy ----------
LOAD1 = L("10 BORDER 0", "20 PAPER 0", "30 CLS", "40 FOR n=0 TO 31", "50 READ b", '60 POKE USR "a"+n,b', "70 NEXT n", "80 LET u$=CHR$ 144+CHR$ 145", "90 LET d$=CHR$ 146+CHR$ 147", "100 INK 2")   # the meteor, in red
ROW6 = L(*LOAD1, "110 DIM c(6)", "120 FOR i=1 TO 6", "130 LET c(i)=INT (RND*31)", "140 NEXT i", "150 FOR i=1 TO 6", "160 PRINT AT i*3,c(i);u$", "170 PRINT AT i*3+1,c(i);d$", "180 NEXT i", *data(METEOR, 300))
ONE = L(*LOAD1, "110 LET c=INT (RND*31)", "120 LET y=0", "130 LET r=INT y", "140 LET y=y+0.25", "150 LET n=INT y", "160 IF n=r THEN GO TO 200", '170 PRINT AT r,c;"  "', '180 PRINT AT r+1,c;"  "', "190 IF n>20 THEN GO TO 110",
        "200 PRINT AT n,c;u$", "210 PRINT AT n+1,c;d$", "220 PAUSE 3", "230 GO TO 130", *data(METEOR, 300))
SIX = L(*LOAD1, "110 DIM c(6)", "120 DIM y(6)", "130 DIM f(6)", "140 FOR i=1 TO 6", "150 LET c(i)=INT (RND*31)", "160 LET f(i)=0.1+RND*0.3", "170 NEXT i",
        "180 FOR i=1 TO 6", "190 LET r=INT y(i)", "200 LET y(i)=y(i)+f(i)", "210 LET n=INT y(i)", "220 IF n=r THEN GO TO 290", '230 PRINT AT r,c(i);"  "', '240 PRINT AT r+1,c(i);"  "',
        "250 IF n<21 THEN GO TO 290", "260 LET c(i)=INT (RND*31)", "270 LET y(i)=0", "280 LET n=0", "290 PRINT AT n,c(i);u$", "300 PRINT AT n+1,c(i);d$", "310 NEXT i", "320 PAUSE 3", "330 GO TO 180", *data(METEOR, 400))
SETUP = L("10 BORDER 0", "20 PAPER 0", "30 CLS", "40 FOR n=0 TO 127", "50 READ b", '60 POKE USR "a"+n,b', "70 NEXT n", "80 DIM u$(4,2)", "90 DIM d$(4,2)", "100 FOR k=1 TO 4", "110 LET a=140+k*4", "120 LET u$(k)=CHR$ a+CHR$ (a+1)", "130 LET a=a+2",
          "140 LET d$(k)=CHR$ a+CHR$ (a+1)", "150 NEXT k", "160 DIM t(6)", "170 DIM c(6)", "180 DIM y(6)", "190 DIM f(6)", "200 LET gap=0")
FALL = L("400 LET gap=gap-1", "410 FOR i=1 TO 6", "420 LET k=t(i)", "430 IF k>0 THEN GO TO 500", "440 IF gap>0 THEN GO TO 620", "450 LET t(i)=INT (RND*3)+1", "460 LET c(i)=INT (RND*31)", "470 LET y(i)=0", "480 LET f(i)=0.1+RND*0.2", "490 LET gap=14", "495 GO TO 620",
         "500 LET r=INT y(i)", "510 LET y(i)=y(i)+f(i)", "520 LET n=INT y(i)", "530 IF n=r THEN GO TO 590", '540 PRINT AT r,c(i);"  "', '550 PRINT AT r+1,c(i);"  "', "560 IF n<21 THEN GO TO 590", "570 LET t(i)=0", "580 GO TO 620",
         "590 INK 2*k", "600 PRINT AT n,c(i);u$(k)", "610 PRINT AT n+1,c(i);d$(k)", "620 NEXT i")
CREW_DATA = data(GAME[:128], 800, 5)
MIX = L(*SETUP, *FALL, "700 PAUSE 3", "710 GO TO 400", *CREW_DATA)
SHIP_KEYS = L("210 LET x=15", "220 LET l=0", "300 LET old=x", '310 IF INKEY$="o" THEN LET x=x-1', '320 IF INKEY$="p" THEN LET x=x+1', "330 IF x<0 OR x>30 THEN LET x=old")
LASER = L("340 IF l>0 THEN GO TO 370", "345 LET lx=x", '350 IF INKEY$=" " THEN LET l=20', "360 GO TO 400", '370 PRINT AT l,lx;"  "', "380 LET l=l-2", "385 IF l=0 THEN GO TO 400", "390 INK 5", '395 PRINT AT l,lx;"||"')
SHIP_DRAW = L("630 INK 7", "640 IF x=old THEN GO TO 670", '650 PRINT AT 20,old;"  "', '660 PRINT AT 21,old;"  "', "670 PRINT AT 20,x;u$(4)", "680 PRINT AT 21,x;d$(4)")
SKY = L(*SETUP, *SHIP_KEYS, *LASER, *FALL, *SHIP_DRAW, "700 PAUSE 3", "710 GO TO 300", *CREW_DATA)
WRITE = (210, 220, 300, 310, 320, 330, 350, 380, 670, 680)   # the lines of the project that the learner writes. Line 710 is changed

LOOP = "The program keeps running"


def is_line(n, pattern, what, right):
    """Check: line n matches pattern. right: the line as the learner should write it."""
    return line(n, rf"^{pattern}\s*$", f"Line {n} {what}", f"Line {n} should be {right}.")


def rnd_col(n, name="c(i)"):
    return is_line(n, rf"LET\s+{name.replace('(', '[(]').replace(')', '[)]')}\s*=\s*INT\s*\(\s*RND\s*\*\s*31\s*\)", "picks a random column", f"LET {name}=INT (RND*31)")


def spaces(n, row, col, what):
    return is_line(n, rf'PRINT\s+AT\s+{row}\s*,\s*{col}\s*;\s*"  "', what, f'PRINT AT {row.replace(chr(92) + "s*", "").replace("[+]", "+")},{col.replace("[", "").replace("]", "")};"  " with two spaces')


lessons = [
 # ---------------------------------------------------------------- 1
 {"id": "one-name-many-values", "title": "One Name, Many Values",
  "summary": "Keep many numbers under one name with an array, so that your game can have many falling things.",
  "steps": [
   {"type": "learn", "title": "Too many names",
    "html": "<p>Soon, six things will fall at the same time. Your program must remember the row of each one.</p><p>You could use six variables, such as <code>y1</code>, <code>y2</code> and <code>y3</code>. But then you need the same lines six times. An array is a better way.</p><!--term--><!--term-->",
    "terms": [T6["Array"], T6["DIM"]], "image": img("six-boxes-one-name"), "code": L("10 DIM y(6)", "20 LET y(1)=5", "30 LET y(2)=12", "40 PRINT y(1)", "50 PRINT y(2)", "60 PRINT y(3)"),
    "after": "<ul><li>Line 10 makes six boxes, <code>y(1)</code> to <code>y(6)</code>.</li><li>Lines 20 and 30 put numbers in the first two boxes.</li><li>Line 60 shows <strong>0</strong>. Nothing was put in <code>y(3)</code>, and a new array is full of zeros.</li></ul>"},
   {"type": "learn", "title": "Which box?",
    "html": "<p>The number in brackets chooses the box.</p><!--term--><p>You can use <code>y(3)</code> like any other variable. You can print it, change it and do sums with it.</p>",
    "terms": [T6["Index"]], "image": img("parts-of-an-array"), "code": L("10 DIM y(6)", "20 LET y(3)=8", "30 LET y(3)=y(3)+1", "40 PRINT y(3)", "50 PRINT y(2)"),
    "after": "<ul><li>Line 30 adds 1 to box 3, so line 40 shows 9.</li><li>Nothing was put in box 2, so line 50 shows 0.</li><li>The index is <strong>not</strong> the value. In line 20, the index is 3 and the value is 8.</li></ul>",
    "cheat": [{"code": "LET y(3)=8", "say": "Puts 8 in box 3 of the array y."}, {"code": "PRINT y(3)", "say": "Shows the value in box 3."}]},
   {"type": "learn", "title": "Outside the array",
    "html": "<p><code>DIM y(6)</code> makes boxes 1 to 6. What happens if you ask for box 7?</p>",
    "code": L("10 DIM y(6)", "20 LET y(6)=4", "30 PRINT y(6)"),
    "after": "<ul><li>Run it. Box 6 is the last box, so this works.</li><li>Change <code>y(6)</code> to <code>y(7)</code> in line 20 and run it again. The program stops, and the yellow box tells you which boxes there are.</li></ul>", "remember": REM6[1]},
   quiz("What does DIM t(4) do?", ["Makes an array with 4 numbers", "Puts 4 in the variable t", "Shows the number in box 4", "Makes 4 arrays"], 2, "DIM makes an array. The number in brackets is its size, so you get t(1), t(2), t(3) and t(4)."),
   quiz("What will this program show?", ["13", "10", "3", "0"], 0, "a(1) is 10 and a(2) is 3. 10+3 is 13.", predict=True, code=L("10 DIM a(3)", "20 LET a(1)=10", "30 LET a(2)=3", "40 PRINT a(1)+a(2)")),
   true_false("DIM y(6) makes a box called y(0).", False, "False. The first box is y(1), and the last box is y(6)."),
   {"type": "fill", "ask": "Complete the program. It makes an array with 5 numbers and puts 20 in box 4.", "code": L("10 [[DIM]] r([[5]])", "20 LET r([[4]])=[[20]]"), "extra": ["LET", "0"],
    "explain": "DIM makes the array, and 5 is its size. The index 4 goes in the brackets, and the value 20 goes after the equals sign."},
   {"type": "code", "title": "Spot the bug: no array yet",
    "html": "<p>This program should show <strong>7</strong>. Run it and read the yellow box. Then fix the order of the lines.</p>",
    "starter": L("10 LET y(1)=7", "20 DIM y(3)", "30 PRINT y(1)"), "hint": "Make the array before you use it. Change the line numbers, or type the two lines again in the right order. DIM must run only once, because it fills the array with zeros.",
    "checks": [has("7", "Shows 7", "DIM y(3) must run first. Then put 7 in y(1), and then print it."), VALID], "solution": L("10 DIM y(3)", "20 LET y(1)=7", "30 PRINT y(1)")},
   {"type": "code", "title": "Your turn: four rows",
    "html": "<p>Four meteors are at different rows. Keep the rows in an array:</p><ol><li>Line 10 makes an array called <code>y</code> with <strong>4</strong> numbers.</li><li>Line 20 puts <strong>3</strong> in box <strong>1</strong>.</li><li>Line 30 puts <strong>8</strong> in box <strong>2</strong>.</li><li>Line 40 puts <strong>20</strong> in box <strong>4</strong>.</li></ol>"
            "<p>Do not put anything in box 3. Lines 50 to 80 show all four boxes.</p>",
    "starter": L("10 ", "50 PRINT y(1)", "60 PRINT y(2)", "70 PRINT y(3)", "80 PRINT y(4)"), "hint": "Line 10 is DIM y(4). Line 20 is LET y(1)=3.",
    "checks": [is_line(10, r"DIM\s+y\s*\(\s*4\s*\)", "makes the array", "DIM y(4)"), is_line(20, r"LET\s+y\s*\(\s*1\s*\)\s*=\s*3", "fills box 1", "LET y(1)=3"), is_line(30, r"LET\s+y\s*\(\s*2\s*\)\s*=\s*8", "fills box 2", "LET y(2)=8"),
               is_line(40, r"LET\s+y\s*\(\s*4\s*\)\s*=\s*20", "fills box 4", "LET y(4)=20"), order(["3", "8", "0", "20"], "Shows 3, 8, 0 and 20", "The screen should show 3, 8, 0 and 20. Keep lines 50 to 80 as they were."), VALID],
    "solution": L("10 DIM y(4)", "20 LET y(1)=3", "30 LET y(2)=8", "40 LET y(4)=20", "50 PRINT y(1)", "60 PRINT y(2)", "70 PRINT y(3)", "80 PRINT y(4)")},
  ]},
 # ---------------------------------------------------------------- 2
 {"id": "fill-an-array-with-a-loop", "title": "Fill an Array with a Loop",
  "summary": "Use FOR...NEXT to fill a whole array, and give six meteors a random column each.",
  "steps": [
   {"type": "learn", "title": "The index can be a variable",
    "html": "<p>You can put a variable in the brackets. BASIC looks at its value first, and then chooses the box.</p><p>So a loop can visit every box in turn. Many programmers call the counter <code>i</code>, for index.</p>",
    "image": img("index-in-a-loop"), "code": L("10 DIM y(3)", "20 LET y(1)=4", "30 LET y(2)=9", "40 LET y(3)=15", "50 FOR i=1 TO 3", '60 PRINT "Box ";i;": ";y(i)', "70 NEXT i"),
    "after": "<ul><li>Line 60 is written once, but it shows three boxes.</li><li><code>i</code> is the number of the box. <code>y(i)</code> is the value inside it.</li></ul>",
    "cheat": [{"code": "PRINT y(i)", "say": "Shows the box whose number is in i."}]},
   {"type": "learn", "title": "Fill it with a loop",
    "html": "<p>A loop can fill the array too. One loop fills the boxes, and another loop shows them.</p>",
    "code": L("10 DIM y(6)", "20 FOR i=1 TO 6", "30 LET y(i)=i*3", "40 NEXT i", "50 FOR i=1 TO 6", "60 PRINT y(i)", "70 NEXT i"),
    "after": "<ul><li>In the first turn, <code>i</code> is 1, so line 30 puts 3 in <code>y(1)</code>. In the second turn, it puts 6 in <code>y(2)</code>.</li><li>To have 20 boxes, you change only the three 6s. You need no new lines.</li></ul>",
    "cheat": [{"code": "FOR i=1 TO 6\nLET y(i)=i*3\nNEXT i", "say": "Fills six boxes, one in each turn."}]},
   {"type": "learn", "title": "A random column for each",
    "html": "<p>In the game, things start in a random column. A meteor is <strong>two</strong> columns wide. So the last column where it can start is <strong>30</strong>, not 31.</p><p><code>INT (RND*31)</code> gives a whole number from 0 to 30.</p>",
    "image": img("two-columns-wide"), "code": L("10 DIM c(6)", "20 FOR i=1 TO 6", "30 LET c(i)=INT (RND*31)", "40 NEXT i", "50 FOR i=1 TO 6", '60 PRINT AT i*3,c(i);"##"', "70 NEXT i"),
    "after": "<ul><li>Each <code>##</code> is a place for one meteor.</li><li>Line 60 uses <code>i</code> twice: <code>i*3</code> gives the row, and <code>c(i)</code> gives the column.</li><li>Run it again. The columns change.</li></ul>",
    "cheat": [{"code": "LET c(i)=INT (RND*31)", "say": "Puts a random column, 0 to 30, in box i."}], "remember": REM6[2]},
   quiz("i is 5. Which box does c(i) mean?", ["c(5)", "c(1)", "c(i+1)", "Every box in c"], 1, "BASIC looks at the value of i first. It is 5, so c(i) means c(5)."),
   quiz("What will this program show?", ["20", "2", "10", "30"], 3, "In the turn where i is 2, line 30 puts 2*10 in box 2. So a(2) is 20.", predict=True, code=L("10 DIM a(3)", "20 FOR i=1 TO 3", "30 LET a(i)=i*10", "40 NEXT i", "50 PRINT a(2)")),
   true_false("INT (RND*31) can give the number 31.", False, "False. It gives a whole number from 0 to 30. That is right for a picture with two columns."),
   {"type": "fill", "ask": "Complete the loop. It fills all six boxes of c with random columns.", "code": L("10 DIM c([[6]])", "20 FOR i=1 TO 6", "30 LET c([[i]])=INT (RND*[[31]])", "40 [[NEXT]] i"), "extra": ["32", "c"],
    "explain": "The array has 6 boxes. The index i chooses the box, RND*31 gives the columns 0 to 30, and NEXT goes on to the next box."},
   {"type": "code", "title": "Spot the bug: one turn too many",
    "html": "<p>This program should show the numbers <strong>5, 10, 15</strong> and <strong>20</strong>. It shows nothing. Run it, read the yellow box and fix line 20.</p>",
    "starter": L("10 DIM a(4)", "20 FOR i=1 TO 5", "30 LET a(i)=i*5", "40 NEXT i", "50 FOR i=1 TO 4", "60 PRINT a(i)", "70 NEXT i"), "hint": "How many boxes does the array have? The loop must stop at the last box.",
    "checks": [is_line(10, r"DIM\s+a\s*\(\s*4\s*\)", "still makes 4 boxes", "DIM a(4)"), is_line(20, r"FOR\s+i\s*=\s*1\s+TO\s+4", "stops at box 4", "FOR i=1 TO 4"), order(["5", "10", "15", "20"], "Shows 5, 10, 15 and 20", "The screen should show 5, 10, 15 and 20."), VALID],
    "solution": L("10 DIM a(4)", "20 FOR i=1 TO 4", "30 LET a(i)=i*5", "40 NEXT i", "50 FOR i=1 TO 4", "60 PRINT a(i)", "70 NEXT i")},
   {"type": "code", "title": "Your turn: six meteors in the sky",
    "html": "<p>The meteor picture is ready in <code>u$</code> and <code>d$</code>. Show six meteors, each in a random column:</p><ol><li>Line 110 makes an array called <code>c</code> with <strong>6</strong> numbers.</li><li>Line 120 starts a loop. The counter <code>i</code> goes from <strong>1 to 6</strong>.</li>"
            "<li>Line 130 puts a random column, <strong>0 to 30</strong>, in box <code>i</code>.</li><li>Line 140 ends the loop.</li></ol><p>Lines 150 to 180 draw the six meteors. They do not move yet.</p>",
    "starter": without(ROW6, 110, 120, 130, 140), "hint": "Line 110 is DIM c(6). Lines 120 to 140 are the same as in the loop with the ## signs.",
    "checks": [is_line(110, r"DIM\s+c\s*\(\s*6\s*\)", "makes the array", "DIM c(6)"), is_line(120, r"FOR\s+i\s*=\s*1\s+TO\s+6", "starts the loop", "FOR i=1 TO 6"), rnd_col(130), is_line(140, r"NEXT\s+i", "ends the loop", "NEXT i"),
               drawn(METEOR[:16], "Red meteors are on the screen", "Keep lines 150 to 180 as they were. They draw the meteors.", ink=2), VALID],
    "solution": ROW6},
  ]},
 # ---------------------------------------------------------------- 3
 {"id": "one-meteor-falls", "title": "One Meteor Falls",
  "summary": "Make one meteor fall slowly from a random column, and start again at the top.",
  "steps": [
   {"type": "learn", "title": "Fall one row at a time",
    "html": "<p>Falling is like the laser in Section 5, but it goes the other way. Draw it, wait, rub it out, and draw it one row lower.</p><p>Rows count from the top, so the row number gets <strong>bigger</strong> as a thing falls.</p>",
    "code": L("10 FOR y=0 TO 21", '20 PRINT AT y,15;"O"', "30 PAUSE 5", '40 PRINT AT y,15;" "', "50 NEXT y"), "after": "<ul><li>The ball falls from row 0 to row 21.</li><li>But the program can do nothing else while it falls. In a game, the ship must move at the same time.</li></ul>"},
   {"type": "learn", "title": "A quarter of a row",
    "html": "<p>The game loop must go round quickly, or the ship feels slow. But a meteor that falls one row in every turn is too fast.</p><p>The answer: add only <strong>0.25</strong> to <code>y</code> in each turn. Then use <code>INT</code> to get the whole row.</p>",
    "image": img("quarter-steps"), "code": L("10 LET y=5", "20 FOR t=1 TO 8", "30 LET y=y+0.25", '40 PRINT y;" is in row ";INT y', "50 NEXT t"),
    "after": "<ul><li>Look at the last number in each row. It changes only once in four turns.</li><li>Change 0.25 to 0.5. Now the row changes every two turns, so the meteor would fall twice as fast.</li></ul>",
    "cheat": [{"code": "LET y=y+0.25\nLET n=INT y", "say": "Moves down a quarter of a row, then finds the whole row."}]},
   {"type": "learn", "title": "Rub out only when it moves",
    "html": "<p>In each turn, keep the old row in <code>r</code> and work out the new row in <code>n</code>. Then compare them.</p><ul><li>If <code>n</code> is the same as <code>r</code>, the meteor has not moved, so there is nothing to rub out.</li><li>If <code>n</code> is different, rub out the old meteor first.</li></ul>"
            "<p>The meteor has two rows and two columns. So print <strong>two spaces</strong> on row <code>r</code>, and two more on row <code>r+1</code>.</p>",
    "image": img("rub-out-both-rows"), "code": L("10 LET y=0", "20 LET r=INT y", "30 LET y=y+0.25", "40 LET n=INT y", "50 IF n=r THEN GO TO 80", '60 PRINT AT r,15;"  "', '70 PRINT AT r+1,15;"  "', '80 PRINT AT n,15;"AB"', '90 PRINT AT n+1,15;"CD"', "100 PAUSE 3", "110 IF n<20 THEN GO TO 20"),
    "after": "<ul><li>AB is the top half, and CD is the bottom half.</li><li>Line 50 jumps over the two rub-out lines when the row is the same.</li><li>Line 110 goes back while the row is less than 20.</li></ul>"},
   {"type": "learn", "title": "Start again at the top",
    "html": "<p>The last row for <code>PRINT</code> is 21. The meteor is two rows tall, so its top half can go down to row <strong>20</strong>.</p><p>When <code>n</code> is more than 20, the meteor has gone. Go back to the line that chooses a new random column and sets <code>y</code> to 0.</p>",
    "image": img("one-meteor-plan"), "remember": REM6[3], "cheat": [{"code": "IF n>20 THEN GO TO 110", "say": "Past the bottom: start a new meteor."}]},
   quiz("y is 7.75. At which row is the meteor drawn?", ["Row 7", "Row 8", "Row 7.75", "Row 0"], 3, "INT rounds down, so INT 7.75 is 7."),
   quiz("What will this program show?", ["3", "3.5", "4", "2"], 1, "Six turns add 6 x 0.25, which is 1.5. So y is 3.5, and INT gives 3.", predict=True, code=L("10 LET y=2", "20 FOR t=1 TO 6", "30 LET y=y+0.25", "40 NEXT t", "50 PRINT INT y")),
   true_false("If you add 0.1 to the row, not 0.25, the meteor falls more slowly.", True, "True. With 0.1, it needs ten turns to move down one row. With 0.25, it needs four."),
   {"type": "fill", "ask": "Complete the lines. They move the meteor down half a row and find its new row.", "code": L("30 LET r=[[INT]] y", "40 LET y=y+[[0.5]]", "50 LET n=INT [[y]]"), "extra": ["RND", "2"],
    "explain": "r is the old row, and n is the new row. INT gives the whole row number, and 0.5 is half a row."},
   {"type": "code", "title": "Spot the bug: always the same column",
    "html": "<p>The first meteor falls in a random column. But every meteor after it falls in the <strong>same</strong> column. Run it and watch. Then fix <strong>one</strong> line, so that each meteor gets a new column.</p>",
    "starter": swap(ONE, "190 IF n>20 THEN GO TO 110", "190 IF n>20 THEN GO TO 120"), "hint": "Which line chooses the random column? The program must go back to that line.",
    "checks": [is_line(190, r"IF\s+n\s*>\s*20\s+THEN\s+GO\s*TO\s+110", "goes back to the random column", "IF n>20 THEN GO TO 110"), rnd_col(110, "c"), endless(True, LOOP, "Keep line 230 as GO TO 130."), VALID],
    "solution": ONE},
   {"type": "code", "title": "Your turn: a falling meteor",
    "html": "<p>The picture is ready. Write the lines that make the meteor fall:</p><ol><li>Line 110 puts a random column, <strong>0 to 30</strong>, in <code>c</code>.</li><li>Line 140 adds <strong>0.25</strong> to <code>y</code>.</li><li>Line 150 puts the new whole row in <code>n</code>.</li>"
            "<li>Line 170 prints two spaces at row <code>r</code>, column <code>c</code>.</li><li>Line 180 prints two spaces one row lower.</li><li>Line 190 goes back to line <strong>110</strong> if <code>n</code> is more than <strong>20</strong>.</li></ol>",
    "starter": without(ONE, 110, 140, 150, 170, 180, 190), "hint": "Line 150 is LET n=INT y. Line 180 is the same as line 170, but with r+1.",
    "checks": [rnd_col(110, "c"), is_line(140, r"LET\s+y\s*=\s*y\s*\+\s*0?\.25", "adds a quarter of a row", "LET y=y+0.25"), is_line(150, r"LET\s+n\s*=\s*INT\s*\(?\s*y\s*\)?", "finds the new row", "LET n=INT y"), spaces(170, "r", "c", "rubs out the top half"),
               spaces(180, r"r\s*[+]\s*1", "c", "rubs out the bottom half"), is_line(190, r"IF\s+n\s*>\s*20\s+THEN\s+GO\s*TO\s+110", "starts a new meteor", "IF n>20 THEN GO TO 110"),
               drawn(METEOR[:16], "A red meteor is on the screen", "Keep lines 200 and 210 as they were.", ink=2), endless(True, LOOP, "Keep line 230 as GO TO 130."), VALID],
    "solution": ONE},
  ]},
 # ---------------------------------------------------------------- 4
 {"id": "six-at-once", "title": "Six at Once",
  "summary": "Use three arrays and one loop to move six meteors, each at its own speed.",
  "steps": [
   {"type": "learn", "title": "Three arrays, one thing",
    "html": "<p>To move one meteor, you need three facts: its <strong>column</strong>, its <strong>row</strong> and its <strong>speed</strong>. For six meteors, use three arrays:</p><ul><li><code>c</code> holds the columns.</li><li><code>y</code> holds the rows.</li><li><code>f</code> holds the speeds (f for fall).</li></ul>"
            "<p>The same index always means the same meteor.</p>",
    "image": img("three-arrays-one-thing"), "code": L("10 DIM c(6)", "20 DIM y(6)", "30 DIM f(6)", "40 LET c(2)=12", "50 LET y(2)=5", "60 LET f(2)=0.3", "70 LET y(2)=y(2)+f(2)", '80 PRINT "Column ";c(2)', '90 PRINT "Row ";y(2)'),
    "after": "<ul><li>Lines 40 to 60 describe meteor number 2.</li><li>Line 70 moves it down by its own speed, so its row is now 5.3.</li></ul>"},
   {"type": "learn", "title": "One loop moves them all",
    "html": "<p>Put the lines that move one meteor inside <code>FOR i=1 TO 6</code>. Write <code>c(i)</code>, <code>y(i)</code> and <code>f(i)</code>, and the loop does the same job for each one.</p><p>The program moves them one after another. It is so fast that they seem to fall together.</p>",
    "image": img("one-loop-moves-six"), "code": L("10 DIM c(6)", "20 DIM y(6)", "30 DIM f(6)", "40 FOR i=1 TO 6", "50 LET c(i)=i*5-3", "60 LET f(i)=i/10", "70 NEXT i", "80 FOR i=1 TO 6", '90 PRINT AT INT y(i),c(i);" "', "100 LET y(i)=y(i)+f(i)", "110 IF y(i)>21 THEN LET y(i)=0", '120 PRINT AT INT y(i),c(i);"*"', "130 NEXT i", "140 PAUSE 3", "150 GO TO 80"),
    "after": "<ul><li>Lines 40 to 70 get the six stars ready. Star 1 has speed 0.1, and star 6 has speed 0.6.</li><li>Lines 80 to 130 move each star once. Then line 140 waits.</li><li><code>PAUSE</code> is <strong>after</strong> the loop. Inside the loop, it would make the game six times slower.</li></ul>",
    "cheat": [{"code": "LET y(i)=y(i)+f(i)", "say": "Moves thing i down by its own speed."}]},
   {"type": "learn", "title": "A random speed",
    "html": "<p>If all six meteors have the same speed, they fall in one straight line. A random speed looks better.</p><p><code>RND*0.3</code> gives a number from 0 up to 0.3. Add 0.1, so that no meteor stands still.</p>",
    "code": L("10 FOR i=1 TO 6", "20 PRINT 0.1+RND*0.3", "30 NEXT i"), "after": "<ul><li>Every number is between 0.1 and 0.4.</li><li>There is no <code>INT</code> here, because a speed can be a part of a row.</li></ul>",
    "cheat": [{"code": "LET f(i)=0.1+RND*0.3", "say": "A random speed from 0.1 to 0.4 rows a turn."}], "remember": REM6[4]},
   quiz("Which three belong to the same meteor?", ["c(4), y(4), f(4)", "c(1), c(2), c(3)", "c(1), y(2), f(3)", "y(4), y(5), y(6)"], 2, "The index says which meteor. All three have the index 4, so they are the column, the row and the speed of meteor 4."),
   quiz("What will this program show?", ["7", "6", "4", "1"], 0, "The first loop puts 6 in y(3). The second loop adds 1 to every box, so y(3) is 7.", predict=True, code=L("10 DIM y(3)", "20 FOR i=1 TO 3", "30 LET y(i)=i*2", "40 NEXT i", "50 FOR i=1 TO 3", "60 LET y(i)=y(i)+1", "70 NEXT i", "80 PRINT y(3)")),
   true_false("To move six meteors, you need six FOR loops.", False, "False. One loop with six turns moves them all, because the index i changes in each turn."),
   {"type": "fill", "ask": "Complete the loop. It moves all six meteors down by their own speed.", "code": L("10 FOR i=1 TO [[6]]", "20 LET y(i)=[[y(i)]]+[[f(i)]]", "30 [[NEXT]] i"), "extra": ["c(i)", "y(1)"],
    "explain": "In each turn, the row of meteor i grows by the speed of meteor i. c(i) is the column, so it does not change while the meteor falls."},
   {"type": "code", "title": "Spot the bug: all the same speed",
    "html": "<p>Each meteor has its own speed in <code>f</code>. But when you run this, all six fall in one straight line. Fix <strong>one</strong> line.</p>",
    "starter": swap(SIX, "200 LET y(i)=y(i)+f(i)", "200 LET y(i)=y(i)+f(1)"), "hint": "Look at line 200. Whose speed does it use?",
    "checks": [is_line(200, r"LET\s+y\(i\)\s*=\s*y\(i\)\s*\+\s*f\(i\)", "uses the speed of meteor i", "LET y(i)=y(i)+f(i)"), is_line(160, r"LET\s+f\(i\)\s*=\s*0\.1\s*\+\s*RND\s*\*\s*0\.3", "still gives random speeds", "LET f(i)=0.1+RND*0.3"),
               endless(True, LOOP, "Keep line 330 as GO TO 180."), VALID],
    "solution": SIX},
   {"type": "code", "title": "Your turn: a meteor shower",
    "html": "<p>This program is like the one with one meteor. Lines 250 to 280 are ready: they give a meteor a new column at the top when it has gone past the bottom. Add the arrays and the moves:</p><ol><li>Lines 110, 120 and 130 make the arrays <code>c</code>, <code>y</code> and <code>f</code>, with <strong>6</strong> numbers each.</li>"
            "<li>Line 150 puts a random column, <strong>0 to 30</strong>, in <code>c(i)</code>.</li><li>Line 160 puts <strong>0.1+RND*0.3</strong> in <code>f(i)</code>.</li><li>Line 200 adds the speed to the row of meteor <code>i</code>.</li><li>Line 230 prints two spaces at row <code>r</code>, column <code>c(i)</code>.</li>"
            "<li>Line 240 prints two spaces one row lower.</li></ol>",
    "starter": without(SIX, 110, 120, 130, 150, 160, 200, 230, 240), "hint": "Line 110 is DIM c(6). Line 200 is LET y(i)=y(i)+f(i). Lines 230 and 240 are the rub-out lines of the last lesson, with c(i) as the column.",
    "checks": [is_line(n, rf"DIM\s+{a}\s*\(\s*6\s*\)", f"makes the array {a}", f"DIM {a}(6)") for n, a in ((110, "c"), (120, "y"), (130, "f"))]
              + [rnd_col(150), is_line(160, r"LET\s+f\(i\)\s*=\s*0?\.1\s*\+\s*RND\s*\*\s*0?\.3", "sets a random speed", "LET f(i)=0.1+RND*0.3"), is_line(200, r"LET\s+y\(i\)\s*=\s*y\(i\)\s*\+\s*f\(i\)", "moves meteor i", "LET y(i)=y(i)+f(i)"),
                 spaces(230, "r", "c[(]i[)]", "rubs out the top half"), spaces(240, r"r\s*[+]\s*1", "c[(]i[)]", "rubs out the bottom half"), drawn(METEOR[:16], "Red meteors are on the screen", "Keep lines 290 and 300 as they were.", ink=2),
                 endless(True, LOOP, "Keep line 330 as GO TO 180."), VALID],
    "solution": SIX},
  ]},
 # ---------------------------------------------------------------- 5
 {"id": "meteors-aliens-and-astronauts", "title": "Meteors, Aliens and Astronauts",
  "summary": "Keep the pictures in text arrays, and let one more array say what each falling thing is.",
  "steps": [
   {"type": "learn", "title": "Arrays can hold text",
    "html": "<p>The sky needs three kinds of things. Their names and their pictures are text, so you need an array for text.</p><!--term--><p><code>DIM n$(3,9)</code> makes <strong>3</strong> texts with <strong>9</strong> characters each. The name still ends with <code>$</code>.</p>",
    "terms": [T6["Text array"]], "image": img("text-array-rows"), "code": L("10 DIM n$(3,9)", '20 LET n$(1)="METEOR"', '30 LET n$(2)="ALIEN"', '40 LET n$(3)="ASTRONAUT"', "50 FOR k=1 TO 3", '60 PRINT k;" ";n$(k);"!"', "70 NEXT k"),
    "after": "<ul><li>Look at the <code>!</code> signs. They are in one straight line, because BASIC adds spaces to a short text to make 9 characters.</li><li>If a text is too long, BASIC cuts off the end.</li></ul>",
    "cheat": [{"code": "DIM n$(3,9)", "say": "Makes 3 texts with 9 characters each."}]},
   {"type": "learn", "title": "Four pictures in two arrays",
    "html": "<p>Each picture has a top half and a bottom half, and each half is <strong>2</strong> characters. You have <strong>4</strong> pictures. So use <code>DIM u$(4,2)</code> for the top halves and <code>DIM d$(4,2)</code> for the bottom halves.</p>"
            "<p>The kind <code>k</code> chooses the picture: 1 meteor, 2 alien, 3 astronaut, 4 ship.</p>",
    "image": img("four-kinds-in-two-arrays"), "code": L("10 DIM u$(4,2)", "20 DIM d$(4,2)", "30 FOR k=1 TO 4", "40 LET a=140+k*4", "50 LET u$(k)=CHR$ a+CHR$ (a+1)", "60 LET a=a+2", "70 LET d$(k)=CHR$ a+CHR$ (a+1)", "80 PRINT AT k*4,8;u$(k)", "90 PRINT AT k*4+1,8;d$(k)", "100 NEXT k"),
    "after": "<ul><li>You see letters, because this short program does not load the pictures. AB and CD are the four squares of the meteor.</li><li>For kind 1, <code>a</code> is 144. For kind 2, it is 148. Each kind has four squares.</li></ul>",
    "cheat": [{"code": "PRINT AT n,c(i);u$(k)\nPRINT AT n+1,c(i);d$(k)", "say": "Draws a thing of kind k: the top half, then the bottom half."}]},
   {"type": "learn", "title": "What is it?",
    "html": "<p>One more array, <code>t</code>, says what each thing is (t for type). <strong>0</strong> means that the place is empty.</p><p>The colour comes from the kind: <code>INK 2*k</code> gives red (2), green (4) or yellow (6).</p>",
    "image": img("what-t-says"), "code": L("10 DIM t(6)", "20 PAPER 0", "30 CLS", "40 FOR i=1 TO 6", "50 LET t(i)=INT (RND*3)+1", "60 LET k=t(i)", "70 INK 2*k", '80 PRINT i;" is kind ";k', "90 NEXT i"),
    "after": "<ul><li>Line 50 chooses 1, 2 or 3, like a dice with three sides.</li><li>Line 60 copies the kind into <code>k</code>, so the lines after it are shorter.</li></ul>",
    "cheat": [{"code": "LET t(i)=INT (RND*3)+1", "say": "Chooses a random kind: 1, 2 or 3."}, {"code": "INK 2*k", "say": "Kind 1 is red, 2 is green and 3 is yellow."}]},
   {"type": "learn", "title": "Wait before the next one",
    "html": "<p>All six things must not start together. Use a variable called <code>gap</code> as a countdown.</p><ul><li>Take 1 from <code>gap</code> in each turn.</li><li>While <code>gap</code> is more than 0, start nothing new.</li><li>When you start a new thing, set <code>gap</code> to 14 again.</li></ul>",
    "image": img("wait-between-things"), "code": L("10 LET gap=0", "20 LET gap=gap-1", "30 IF gap>0 THEN GO TO 60", '40 PRINT "A new thing falls"', "50 LET gap=14", "60 PAUSE 3", "70 GO TO 20"),
    "after": "<ul><li>A new line of text comes a little less than once a second.</li><li>Change 14 to 5. Things come much faster, so the game would be harder.</li></ul>",
    "cheat": [{"code": "LET gap=14", "say": "Wait 14 turns before the next new thing."}], "remember": REM6[5]},
   quiz("t(3) is 0. What does that mean?", ["Place 3 is empty", "Thing 3 is a meteor", "Thing 3 is at the top", "Thing 3 is black"], 1, "0 means that nothing is there. A new thing can start in that place."),
   quiz("What will this program show?", ["AL", "AN", "ALIEN", "ROBOT"], 3, "The last number in DIM is 2, so each text keeps only 2 characters. ALIEN becomes AL.", predict=True, code=L("10 DIM a$(2,2)", '20 LET a$(1)="ROBOT"', '30 LET a$(2)="ALIEN"', "40 PRINT a$(2)")),
   true_false("With INK 2*k, a thing of kind 3 is yellow.", True, "True. 2 x 3 is 6, and INK 6 is yellow. That is the astronaut."),
   {"type": "fill", "ask": "Complete the program. It makes 4 texts with 6 characters each and fills the first one.", "code": L("10 DIM w$([[4]],[[6]])", '20 LET [[w$(1)]]="PLANET"'), "extra": ["w(1)", "24"],
    "explain": "The first number is how many texts there are. The last number is how many characters each one has. The name of a text array needs the $ sign."},
   {"type": "code", "title": "Spot the bug: a short astronaut",
    "html": "<p>The third name should be ASTRONAUT, but the screen shows <strong>ASTRON</strong>. Fix line 10.</p>",
    "starter": L("10 DIM n$(3,6)", '20 LET n$(1)="METEOR"', '30 LET n$(2)="ALIEN"', '40 LET n$(3)="ASTRONAUT"', "50 FOR k=1 TO 3", "60 PRINT n$(k)", "70 NEXT k"), "hint": "How many letters does ASTRONAUT have? The last number in DIM must be at least that big.",
    "checks": [has("ASTRONAUT", "Shows the whole word ASTRONAUT", "ASTRONAUT has 9 letters, so line 10 should be DIM n$(3,9)."), has("METEOR", "Still shows METEOR", "Keep line 20 as it was."), VALID],
    "solution": L("10 DIM n$(3,9)", '20 LET n$(1)="METEOR"', '30 LET n$(2)="ALIEN"', '40 LET n$(3)="ASTRONAUT"', "50 FOR k=1 TO 3", "60 PRINT n$(k)", "70 NEXT k")},
   {"type": "code", "title": "Your turn: three kinds of things",
    "html": "<p>The pictures and the arrays are ready, and so are the lines that move the things. Add the kinds and the wait:</p><ol><li>Line 400 takes <strong>1</strong> from <code>gap</code>.</li><li>Line 440 jumps to line <strong>620</strong> while <code>gap</code> is more than <strong>0</strong>.</li>"
            "<li>Line 450 puts a random kind, <strong>1 to 3</strong>, in <code>t(i)</code>.</li><li>Line 490 sets <code>gap</code> to <strong>14</strong>.</li><li>Line 590 sets the ink to <strong>2*k</strong>.</li><li>Line 600 draws <code>u$(k)</code> at row <code>n</code>, column <code>c(i)</code>.</li><li>Line 610 draws <code>d$(k)</code> one row lower.</li></ol>"
            "<p>Line 430 goes to line 500 when the place is not empty. Lines 440 to 495 start a new thing in an empty place.</p>",
    "starter": without(MIX, 400, 440, 450, 490, 590, 600, 610), "hint": "Line 450 is LET t(i)=INT (RND*3)+1. Line 610 is like line 600, with n+1 and d$(k).",
    "checks": [is_line(400, r"LET\s+gap\s*=\s*gap\s*-\s*1", "counts down the wait", "LET gap=gap-1"), is_line(440, r"IF\s+gap\s*>\s*0\s+THEN\s+GO\s*TO\s+620", "starts nothing while gap is more than 0", "IF gap>0 THEN GO TO 620"),
               is_line(450, r"LET\s+t\(i\)\s*=\s*INT\s*\(\s*RND\s*\*\s*3\s*\)\s*\+\s*1", "chooses the kind", "LET t(i)=INT (RND*3)+1"), is_line(490, r"LET\s+gap\s*=\s*14", "sets the wait", "LET gap=14"),
               is_line(590, r"INK\s+(2\s*\*\s*k|k\s*\*\s*2)", "sets the colour", "INK 2*k"), is_line(600, r"PRINT\s+AT\s+n\s*,\s*c\(i\)\s*;\s*u\$\(k\)", "draws the top half", "PRINT AT n,c(i);u$(k)"),
               is_line(610, r"PRINT\s+AT\s+n\s*\+\s*1\s*,\s*c\(i\)\s*;\s*d\$\(k\)", "draws the bottom half", "PRINT AT n+1,c(i);d$(k)"),
               picture("a", GAME[:128], "The pictures are loaded", "Keep lines 40 to 70 and the DATA lines as they were."), endless(True, LOOP, "Keep line 710 as GO TO 400."), VALID],
    "solution": MIX},
  ]},
 # ---------------------------------------------------------------- 6
 {"id": "section-6-quiz-and-project", "title": "Section 6 Quiz and Project",
  "summary": "Check what you know about arrays, then put your ship and your laser under the falling things.",
  "steps": [
   quiz("What is an array?", ["A set of variables with one name", "A list of line numbers", "A loop that never ends", "A picture with four squares"], 1, "All the values share one name, and each one has its own number, such as y(1) and y(2)."),
   quiz("What will this program show?", ["9", "4", "5", "0"], 3, "a(1) is 4, and a(2) is a(1)+5, which is 9.", predict=True, code=L("10 DIM a(2)", "20 LET a(1)=4", "30 LET a(2)=a(1)+5", "40 PRINT a(2)")),
   quiz("After DIM y(6), which one gives an error?", ["PRINT y(0)", "PRINT y(1)", "PRINT y(3)", "PRINT y(6)"], 0, "The boxes go from 1 to 6. There is no box 0."),
   true_false("Every number in a new array starts at 1.", False, "False. Every number starts at 0."),
   quiz("What will this program show?", ["6", "3", "2", "1"], 2, "The first loop fills the boxes with 1, 2 and 3. The second loop adds them: 1+2+3 is 6.", predict=True,
        code=L("10 DIM b(3)", "20 LET s=0", "30 FOR i=1 TO 3", "40 LET b(i)=i", "50 NEXT i", "60 FOR i=1 TO 3", "70 LET s=s+b(i)", "80 NEXT i", "90 PRINT s")),
   quiz("You add 0.5 to y in each turn. How many turns does it take to fall one row?", ["2", "1", "4", "5"], 1, "0.5 is half a row, so two turns make one whole row."),
   quiz("Why is PAUSE after NEXT i, not inside the loop?", ["So the game waits once, not six times", "So the things fall in one line", "So BASIC can read the keys", "So the array is not cleared"], 0, "Inside the loop, the program would wait after each thing. That makes the game six times slower."),
   true_false("DIM n$(3,5) makes 3 texts with 5 characters each.", True, "True. The last number is how many characters each text has."),
   {"type": "fill", "ask": "Complete the loop. It gives each of six things a random kind: 1, 2 or 3.", "code": L("10 [[DIM]] t(6)", "20 FOR i=1 TO 6", "30 LET [[t(i)]]=INT (RND*[[3]])+[[1]]", "40 NEXT i"), "extra": ["t(6)", "6"],
    "explain": "INT (RND*3) gives 0, 1 or 2. Add 1 to get 1, 2 or 3. The index i chooses the box."},
   {"type": "fill", "ask": "Complete the lines. They rub out thing i at its old row, r.", "code": L('10 PRINT AT [[r]],[[c(i)]];"  "', '20 PRINT AT [[r+1]],c(i);"  "'), "extra": ["n", "f(i)"],
    "explain": "r is the old row, and c(i) is the column. Each picture has two rows, so the second line uses r+1."},
   {"type": "code", "project": True, "title": "Project: Falling sky",
    "html": "<p>Put everything together: your ship, your laser and the falling things. Nothing is hit yet. That comes in Section 7.</p><p>The falling things work already, and some lines of the laser and the ship are ready. You write ten lines and change one.</p>"
            "<p><strong>Get ready</strong></p><ul><li>Line 210 puts the ship at column <strong>15</strong>. Its column is <code>x</code>.</li><li>Line 220 sets <code>l</code> to <strong>0</strong>, so there is no laser yet.</li></ul>"
            "<p><strong>Move the ship</strong></p><ul><li>Line 300 saves <code>x</code> in <code>old</code>.</li><li>Line 310: the key <strong>o</strong> takes 1 from <code>x</code>.</li><li>Line 320: the key <strong>p</strong> adds 1 to <code>x</code>.</li><li>Line 330: if <code>x</code> is less than <strong>0</strong> or more than <strong>30</strong>, put it back at <code>old</code>.</li></ul>"
            "<p><strong>Fire</strong></p><ul><li>Line 350: if <strong>space</strong> is pressed, set <code>l</code> to <strong>20</strong>.</li><li>Line 380 takes <strong>2</strong> from <code>l</code>, so the laser goes up.</li></ul>"
            "<p><strong>Draw the ship</strong> (picture 4)</p><ul><li>Line 670 draws <code>u$(4)</code> at row <strong>20</strong>, column <code>x</code>.</li><li>Line 680 draws <code>d$(4)</code> at row <strong>21</strong>, column <code>x</code>.</li></ul>"
            "<p><strong>Join it all</strong></p><ul><li>Change line 710 to <code>GO TO 300</code>, so that the keys are read in every turn.</li></ul><p>Then press Run and play: hold <strong>o</strong> or <strong>p</strong> to move, and press <strong>space</strong> to fire. On a phone or tablet, use the buttons under the screen.</p>",
    "image": img("falling-sky-plan"), "starter": without(MIX, 700, 710, *[int(r.split()[0]) for r in CREW_DATA]) + [r for r in LASER + SHIP_DRAW if int(r.split()[0]) not in WRITE] + L("700 PAUSE 3", "710 GO TO 400") + CREW_DATA,
    "hint": "Lines 300 to 330 are the same as in Section 5, with new line numbers. Line 350 is IF INKEY$=\" \" THEN LET l=20. Line 670 is PRINT AT 20,x;u$(4).",
    "checks": [is_line(210, r"LET\s+x\s*=\s*15", "sets the ship's column", "LET x=15"), is_line(220, r"LET\s+l\s*=\s*0", "sets no laser", "LET l=0"), is_line(300, r"LET\s+old\s*=\s*x", "saves the old column", "LET old=x"),
               is_line(310, r'IF\s+INKEY\$\s*=\s*"o"\s+THEN\s+LET\s+x\s*=\s*x\s*-\s*1', "moves left", 'IF INKEY$="o" THEN LET x=x-1'), is_line(320, r'IF\s+INKEY\$\s*=\s*"p"\s+THEN\s+LET\s+x\s*=\s*x\s*\+\s*1', "moves right", 'IF INKEY$="p" THEN LET x=x+1'),
               is_line(330, r"IF\s+(x\s*<\s*0\s+OR\s+x\s*>\s*30|x\s*>\s*30\s+OR\s+x\s*<\s*0)\s+THEN\s+LET\s+x\s*=\s*old", "keeps the ship on the screen", "IF x<0 OR x>30 THEN LET x=old"),
               is_line(350, r'IF\s+INKEY\$\s*=\s*" "\s+THEN\s+LET\s+l\s*=\s*20', "fires the laser", 'IF INKEY$=" " THEN LET l=20'), is_line(380, r"LET\s+l\s*=\s*l\s*-\s*2", "moves the laser up", "LET l=l-2"),
               drawn(SHIP[:16], "The top of a white ship is at row 20", "Line 670 should be PRINT AT 20,x;u$(4).", (20, 15), 7), drawn(SHIP[16:], "The bottom of a white ship is at row 21", "Line 680 should be PRINT AT 21,x;d$(4).", (21, 15), 7),
               is_line(710, r"GO\s*TO\s+300", "goes back to the keys", "GO TO 300"), endless(True, LOOP, "Line 710 should be GO TO 300."), VALID],
    "solution": SKY},
  ]},
]
# the lines of a starter must be in number order, so that a learner can read the gaps
for les in lessons:
    for st in les["steps"]:
        for key in ("starter", "solution"):
            if st.get(key):
                st[key] = sorted(st[key], key=lambda r: int(r.split()[0]))

if __name__ == "__main__":
    save(6, lessons)
