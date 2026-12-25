"""Builds content/basic-course/notes-4.json (Section 4 notes; cards, alt text and Remember points come from make_basic_section4.py).
Run: python3 scripts/make_basic_notes4.py"""
import make_basic_notes1 as n1
from make_basic_notes1 import terms, im, task, save_notes, L
from make_basic_section4 import T4, REM4, ALIEN, ASTRONAUT, METEOR, SHIP, SMALL, HEART, DIAMOND, HEART_PROG, SHIP_PROG, PAIR, RESCUE, CREW, SMALL_SHORT, big, data, dots, pokes, halves, without

n1.T.update(T4)   # terms() looks here

KEY = [28, 34, 34, 28, 8, 24, 8, 24]          # small pictures for the practice tasks
CUP = [0, 252, 134, 133, 133, 134, 252, 0]
FLAG = [128, 252, 254, 252, 128, 128, 128, 128]


def plan(rows):
    return L(*[f'{10 + k * 10} PRINT "{dots(n)}"' for k, n in enumerate(rows)])


def loop(letter, rows, *show):
    return L("10 FOR n=0 TO 7", "20 READ b", f'30 POKE USR "{letter}"+n,b', "40 NEXT n", *show, *data(rows, 100))


concepts = [
 {"id": "grid-notes", "lesson": "the-8-by-8-grid", "title": "Pixels and the 8 x 8 grid",
  "intro": "<p>Everything on the screen is made of tiny dots, called <strong>pixels</strong>. A letter fills one <strong>character square</strong>, and so does a small picture.</p>",
  "terms": terms("Pixel", "Character square"),
  "steps": ["Draw a grid with 8 rows and 8 columns on squared paper.", "Colour the pixels that are on. Keep the shape simple.", "Number the rows from <strong>0</strong> at the top to <strong>7</strong> at the bottom.", "To check the shape on the screen, print each row as text. Use <code>#</code> for on and <code>.</code> for off.",
            "Count the characters. Each row has exactly 8."],
  "images": [im("letter-on-the-grid"), im("heart-grid"), im("screen-in-pixels"), im("small-ship-grid")],
  "example": {"title": "a plan of a diamond", "intro": "<p>Row 3 is the widest row. The rows above and below it have the same shape.</p>", "code": plan(DIAMOND), "explain": ["Each line shows one row of the picture.", "Row 7 and column 7 are empty, so there is a small gap beside the next picture."]},
  "mistakes": [{"wrong": '10 PRINT ".##..##"\n20 PRINT "########"', "why": "This runs, but row 0 has only 7 characters. The last dot is missing.", "right": '10 PRINT ".##..##."\n20 PRINT "########"'}],
  "practice": [task("Easy", "Plus sign", "Rows 0 to 4 are ready. Add rows 5, 6 and 7, so that the plus sign has the same shape above and below its thick bar.", plan([24, 24, 24, 255, 255]), plan([24, 24, 24, 255, 255, 24, 24, 24]), "The bar is in rows 3 and 4.", "Rows 5 to 7 are the same as rows 0 to 2."),
               task("Medium", "Big letter", "Plan the letter <strong>T</strong>. Rows 0 and 1 are the bar on top.", L('10 PRINT "########"'), plan([255, 255, 24, 24, 24, 24, 24, 24]), "The leg uses the two pixels in the middle: ...##..."),
               task("Challenge", "Count them", "Work out how many pixels the whole screen has. Let BASIC do the sum.", L('10 PRINT "Pixels: ";'), L('10 PRINT "Pixels: ";256*192'), "The screen has 256 pixels across and 192 down.", "The answer is 49152.")],
  "remember": REM4[1]},
 {"id": "binary-notes", "lesson": "rows-in-binary", "title": "Binary and BIN",
  "intro": "<p>The computer stores each row of a picture as one number. <strong>Binary</strong> makes it easy to see the pixels in that number.</p>",
  "terms": terms("Binary", "BIN"),
  "steps": ["Look at one row of your grid, from left to right.", "Write <strong>1</strong> for each pixel that is on and <strong>0</strong> for each pixel that is off.", "Put <code>BIN</code> in front: <code>BIN 01100110</code>.", "To find the ordinary number, add the values of the places that have a 1: 128, 64, 32, 16, 8, 4, 2, 1. Or let <code>PRINT BIN</code> do it."],
  "images": [im("row-to-binary"), im("column-values")],
  "example": {"title": "the values of the places", "intro": "<p>Each line has only one pixel on. It moves one place to the left each time.</p>", "code": L("10 PRINT BIN 00000001", "20 PRINT BIN 00000010", "30 PRINT BIN 00000100", "40 PRINT BIN 00001000"),
              "explain": ["The screen shows 1, 2, 4 and 8.", "Each place is worth double the place on its right."]},
  "mistakes": [{"wrong": "10 PRINT 00111000", "why": "This runs, but without <code>BIN</code> it is the ordinary number 111000.", "right": "10 PRINT BIN 00111000"},
               {"wrong": "10 PRINT BIN 00311000", "why": "Binary has only the digits 0 and 1.", "right": "10 PRINT BIN 00111000"}],
  "practice": [task("Easy", "Two rows", "Show the numbers of the rows <strong>...##...</strong> and <strong>#......#</strong>.", L("10 PRINT BIN 00011000"), L("10 PRINT BIN 00011000", "20 PRINT BIN 10000001"), "The answers are 24 and 129."),
               task("Medium", "Work it out first", "Work out <strong>BIN 00010101</strong> on paper. Then check it with BASIC.", L("10 PRINT 16"), L("10 PRINT 16+4+1", "20 PRINT BIN 00010101"), "The 1s are under 16, 4 and 1.", "Both lines show 21."),
               task("Challenge", "Double and double again", "Use a loop to show the values <strong>1, 2, 4</strong> and so on, up to <strong>128</strong>.", L("10 LET v=1", "20 FOR n=1 TO 8", "30 PRINT v"), L("10 LET v=1", "20 FOR n=1 TO 8", "30 PRINT v", "40 LET v=v*2", "50 NEXT n"), "There are 8 places, so the loop has 8 turns.", "Line 40 doubles the value.")],
  "remember": REM4[2]},
 {"id": "poke-usr-notes", "lesson": "draw-your-first-picture", "title": "POKE USR and CHR$",
  "intro": "<p>You can draw 21 pictures of your own. Set their rows with <code>POKE USR</code>, then show them with <code>CHR$</code>.</p>",
  "terms": terms("User-defined graphic", "POKE USR", "CHR$"),
  "steps": ["Choose a letter from <code>\"a\"</code> to <code>\"u\"</code> for your picture.", "Set the top row: <code>POKE USR \"a\",BIN 00011000</code>.", "Set the other rows with <code>\"a\"+1</code> to <code>\"a\"+7</code>.", "Show the picture: <code>PRINT CHR$ 144</code> for a, 145 for b, and so on up to 164 for u.", "Use <code>INK</code> and <code>PRINT AT</code> with it, just as with a letter."],
  "images": [im("picture-letters"), im("poke-usr-parts"), im("heart-eight-rows")],
  "example": {"title": "draw a heart", "intro": "<p>One line sets one row.</p>", "code": HEART_PROG, "explain": ["Lines 20 to 90 set the rows from top to bottom.", "Line 100 shows picture a. It comes after all the <code>POKE</code> lines."]},
  "mistakes": [{"wrong": '10 POKE USR a,255\n20 PRINT CHR$ 144', "why": "The letter needs quote marks. Without them, BASIC looks for a variable called <code>a</code>.", "right": '10 POKE USR "a",255\n20 PRINT CHR$ 144'},
               {"wrong": '10 PRINT CHR$ 144\n20 POKE USR "a",255', "why": "This runs, but the picture on the screen does not change. Set the rows first, then print.", "right": '10 POKE USR "a",255\n20 PRINT CHR$ 144'},
               {"wrong": '10 POKE USR "b",255\n20 PRINT CHR$ 144', "why": "This sets picture b but shows picture a. Picture b is 145.", "right": '10 POKE USR "b",255\n20 PRINT CHR$ 145'}],
  "practice": [task("Easy", "A letter with a hat", "Change only the <strong>top</strong> row of picture h, so that every pixel is on. Then show picture h.", L("20 PRINT CHR$ 151"), L('10 POKE USR "h",BIN 11111111', "20 PRINT CHR$ 151"), "Picture h is number 144+7, which is 151.", "The other rows still show the letter H."),
               task("Medium", "A flag", "Rows 0 to 3 of a flag are ready. Add rows 4 to 7, the pole: only the <strong>first</strong> pixel is on.", L(*pokes("a", FLAG[:4], 10), "90 PRINT CHR$ 144"), L(*pokes("a", FLAG, 10), "90 PRINT CHR$ 144"), "Each new row is BIN 10000000.", "The rows are \"a\"+4 to \"a\"+7."),
               task("Challenge", "A row of lives", "Line 90 shows one small heart. Change the program so that it shows <strong>three</strong> red hearts at the top right of the screen, in row 0.", L(*pokes("a", HEART, 10), "90 PRINT CHR$ 144"), L("5 CLS", *pokes("a", HEART, 10), "90 INK 2", "100 FOR c=29 TO 31", "110 PRINT AT 0,c;CHR$ 144", "120 NEXT c"), "The last column is 31, so use columns 29 to 31.", "You draw the picture once and print it in a loop.")],
  "remember": REM4[3]},
 {"id": "read-data-notes", "lesson": "read-and-data", "title": "READ and DATA",
  "intro": "<p><code>DATA</code> holds a list of values. <code>READ</code> takes them one by one. With a loop, a few lines can load a whole picture.</p>",
  "terms": terms("DATA", "READ"),
  "steps": ["Put the 8 numbers of the picture in <code>DATA</code> lines, from the top row to the bottom row.", "Start a loop: <code>FOR n=0 TO 7</code>.", "Take the next number: <code>READ b</code>.", "Put it in row n: <code>POKE USR \"a\"+n,b</code>.", "End the loop with <code>NEXT n</code>, then print the picture."],
  "images": [im("read-and-data"), im("poke-loop")],
  "example": {"title": "the small ship in 7 lines", "intro": "<p>This does the same job as eight <code>POKE</code> lines.</p>", "code": SMALL_SHORT, "explain": ["Each turn reads one number and sets one row.", "Lines 60 and 70 hold the 8 numbers. Two short lines are easier to read than one long line."]},
  "mistakes": [{"wrong": "10 READ a\n20 READ b\n30 PRINT a+b\n40 DATA 5", "why": "There are two <code>READ</code> commands but only one value.", "right": "10 READ a\n20 READ b\n30 PRINT a+b\n40 DATA 5,6"},
               {"wrong": '10 READ n\n20 PRINT n\n30 DATA "Zog"', "why": "Text needs a text variable, such as <code>n$</code>.", "right": '10 READ n$\n20 PRINT n$\n30 DATA "Zog"'},
               {"wrong": '10 FOR n=1 TO 8\n20 READ b\n30 POKE USR "a"+n,b\n40 NEXT n\n50 PRINT CHR$ 144\n60 DATA 255,129,129,129\n70 DATA 129,129,129,255', "why": "This runs, but the picture is one row too low. The rows go from 0 to 7, not from 1 to 8.",
                "right": '10 FOR n=0 TO 7\n20 READ b\n30 POKE USR "a"+n,b\n40 NEXT n\n50 PRINT CHR$ 144\n60 DATA 255,129,129,129\n70 DATA 129,129,129,255'}],
  "practice": [task("Easy", "Three planets", "The <code>DATA</code> line has three empty texts. Fill in the names <strong>Mars</strong>, <strong>Venus</strong> and <strong>Saturn</strong>.", L("10 FOR n=1 TO 3", "20 READ p$", "30 PRINT p$", "40 NEXT n", '50 DATA "","",""'), L("10 FOR n=1 TO 3", "20 READ p$", "30 PRINT p$", "40 NEXT n", '50 DATA "Mars","Venus","Saturn"'), "Text in DATA goes in quote marks, with a comma between the values."),
               task("Medium", "A cup", "The numbers of a cup are ready. Write the loop that puts them in picture <strong>c</strong>, then show it.", L(*data(CUP, 100), "50 PRINT CHR$ 146"), loop("c", CUP, "50 PRINT CHR$ 146"), "Use USR \"c\"+n in the loop.", "Picture c is CHR$ 146."),
               task("Challenge", "Two pictures, one loop", "Load a heart into picture <strong>a</strong> and a diamond into picture <strong>b</strong> with <strong>one</strong> loop. Show them side by side.", L(*data(HEART + DIAMOND, 100)), L("10 FOR n=0 TO 15", *loop("a", HEART + DIAMOND, "50 PRINT CHR$ 144;CHR$ 145")[1:]), "Two pictures have 16 rows, so the loop goes from 0 to 15.", "The first 8 numbers fill a, and the next 8 fill b.")],
  "remember": REM4[4]},
 {"id": "big-ship-notes", "lesson": "build-the-big-ship", "title": "Big pictures from four squares",
  "intro": "<p>The big pictures in Star Rescue have 16 x 16 pixels. Each one uses four character squares: two on top and two below.</p>",
  "terms": terms("Join text"),
  "steps": ["Draw a grid with 16 rows and 16 columns, and cut it into four squares.", "Give the squares four letters in a row, such as m, n, o and p.", "Write 8 numbers for each square, in the order top left, top right, bottom left, bottom right.", "Load all 32 numbers with one loop: <code>FOR n=0 TO 31</code>.",
            "Join the top squares in <code>u$</code> and the bottom squares in <code>d$</code>.", "Print <code>u$</code>, then print <code>d$</code> one row lower in the same column."],
  "images": [im("big-ship-squares"), im("one-loop-four-pictures"), im("join-top-and-bottom")],
  "example": {"title": "the ship from Star Rescue", "intro": "<p>The ship starts at the bottom of the screen, as in the game.</p>", "code": SHIP_PROG, "explain": ["Lines 20 to 50 load 32 numbers into pictures m to p.", "Lines 60 and 70 join the squares, and lines 80 and 90 show them.", "Two <code>DATA</code> lines hold the numbers of one square."]},
  "mistakes": [{"wrong": "10 LET u$=CHR$ 156,CHR$ 157\n20 PRINT u$", "why": "Use <code>+</code> to join text, not a comma.", "right": "10 LET u$=CHR$ 156+CHR$ 157\n20 PRINT u$"},
               {"wrong": '10 LET u$="AB"\n20 LET d$="CD"\n30 PRINT AT 5,9;u$\n40 PRINT AT 5,11;d$', "why": "This runs, but the halves are side by side. The bottom half goes one row lower, in the same column.", "right": '10 LET u$="AB"\n20 LET d$="CD"\n30 PRINT AT 5,9;u$\n40 PRINT AT 6,9;d$'}],
  "practice": [task("Easy", "Move the ship", "Show the ship at the <strong>left</strong> of the screen, at rows 20 and 21, column 0.", SHIP_PROG, big("m", SHIP, 156, 20, 0), "Only the column changes, in lines 80 and 90."),
               task("Medium", "A cyan ship", "In the game, the ship turns <strong>cyan</strong> when its shield is on. Make the ship cyan on a <strong>black</strong> screen.", SHIP_PROG, L("5 PAPER 0", "10 CLS", "15 INK 5", *SHIP_PROG[1:]), "Black is 0 and cyan is 5.", "PAPER 0 must come before CLS."),
               task("Challenge", "Launch!", "Make the ship fly up from row 20 to row 0, in column 15. Rub out the row under it in each turn.", without(SHIP_PROG, 80, 90), L(*without(SHIP_PROG, 80, 90)[:7], "75 FOR r=19 TO 0 STEP -1", "80 PRINT AT r,15;u$", "85 PRINT AT r+1,15;d$", '90 PRINT AT r+2,15;"  "', "95 PAUSE 4", "98 NEXT r", *data(SHIP, 100)), "Start the loop at 19, because row r+2 must be on the screen: 19+2 is 21, the last row.", "Two spaces rub out the old bottom half.")],
  "remember": REM4[5]},
 {"id": "meteor-alien-notes", "lesson": "meteor-and-alien", "title": "Two pictures, two colours",
  "intro": "<p>The meteor and the alien use eight pictures, <strong>a to h</strong>. One loop can load both, and each one gets its own <code>INK</code>.</p>",
  "terms": [],
  "steps": ["Put the 32 numbers of the meteor first in <code>DATA</code>, then the 32 numbers of the alien.", "Load them with <code>FOR n=0 TO 63</code> and <code>USR \"a\"+n</code>.", "Set <code>INK 2</code>, join pictures 144 to 147 and print the meteor.", "Set <code>INK 4</code>, join pictures 148 to 151 and print the alien."],
  "images": [im("meteor-squares"), im("alien-squares")],
  "example": {"title": "a meteor and an alien", "intro": "<p>In the game, you shoot both.</p>", "code": PAIR, "explain": ["Lines 20 to 50 load all eight pictures.", "Lines 60 to 100 show the red meteor, and lines 110 to 150 show the green alien.", "<code>u$</code> and <code>d$</code> get new values in lines 120 and 130. The meteor stays on the screen."]},
  "mistakes": [{"wrong": "10 PRINT CHR$ 144\n20 INK 2", "why": "This runs, but the picture is black. <code>INK</code> must come before <code>PRINT</code>.", "right": "10 INK 2\n20 PRINT CHR$ 144"},
               {"wrong": "10 LET d$=CHR$ 145+CHR$ 146\n20 PRINT d$", "why": "This runs, but it joins the wrong squares. The bottom half of the meteor is c and d, 146 and 147.", "right": "10 LET d$=CHR$ 146+CHR$ 147\n20 PRINT d$"}],
  "practice": [task("Easy", "A magenta alien", "Show the alien in <strong>magenta</strong>, not green.", PAIR, [r.replace("110 INK 4", "110 INK 3") for r in PAIR], "Magenta is 3."),
               task("Medium", "Swap places", "Show the <strong>alien</strong> on the left, in column 8, and the <strong>meteor</strong> on the right, in column 20.", PAIR, [r if int(r.split()[0]) not in (90, 100, 140, 150) else r.replace(",8;", ",20;") if int(r.split()[0]) < 110 else r.replace(",20;", ",8;") for r in PAIR], "Change only the columns, in lines 90, 100, 140 and 150."),
               task("Challenge", "Meteor storm", "Show <strong>eight</strong> red meteors in random places. Use rows 0 to 20 and columns 0 to 30.", big("a", METEOR, 144, 10, 15)[:7] + big("a", METEOR, 144, 10, 15)[9:], L("5 PAPER 0", *big("a", METEOR, 144, 10, 15)[:7], "75 INK 2", "80 FOR m=1 TO 8", "82 LET r=INT (RND*21)", "84 LET c=INT (RND*31)", "86 PRINT AT r,c;u$", "88 PRINT AT r+1,c;d$", "90 NEXT m", *data(METEOR, 100)), "The meteor is two squares tall and wide, so its top left square cannot be in the last row or column.", "INT (RND*21) gives 0 to 20.")],
  "remember": REM4[6]},
 {"id": "astronaut-notes", "lesson": "draw-the-astronaut", "title": "The astronaut and square colours",
  "intro": "<p>The astronaut uses pictures <strong>i to l</strong>. A character square has one <code>INK</code> and one <code>PAPER</code>, so you can colour a big picture square by square.</p>",
  "terms": [],
  "steps": ["Load 32 numbers into pictures i to l.", "Join 152 and 153 in <code>u$</code>, and 154 and 155 in <code>d$</code>.", "For one colour, set <code>INK</code> once, before you print.", "For two colours, set <code>INK</code> before <code>u$</code> and again before <code>d$</code>.", "Do not try to put two ink colours in one square. It is not possible."],
  "images": [im("astronaut-squares"), im("two-colours-per-square"), im("meet-the-crew-plan")],
  "example": {"title": "meet the crew", "intro": "<p>This is the project from the end of the section. It loads all 16 pictures with one loop.</p>", "code": CREW,
              "explain": ["Lines 50 to 80 load 128 numbers into pictures a to p.", "Lines 90 to 210 run four times, once for each big picture.", "Lines 100 and 110 read the colour and the name.", "Line 140 works out the first square: 144, 148, 152 or 156."]},
  "mistakes": [{"wrong": '10 INK 5\n20 INK 6\n30 PRINT "A"\n40 PRINT "B"', "why": "This runs, but both letters are yellow. Each <code>INK</code> must come just before its own <code>PRINT</code>.", "right": '10 INK 5\n20 PRINT "A"\n30 INK 6\n40 PRINT "B"'}],
  "practice": [task("Easy", "Two in a row", "This program shows three astronauts. Change it to show only <strong>two</strong>, at columns 5 and 15.", RESCUE, [r.replace("TO 25", "TO 15") for r in RESCUE], "Only the last number of the loop in line 90 changes."),
               task("Medium", "Four corners", "Give the <strong>four</strong> squares of the alien four different colours. Show each square with its own <code>PRINT AT</code>.", L("5 PAPER 0", *big("e", ALIEN, 148, 10, 15)[:5], *data(ALIEN, 200)), L("5 PAPER 0", *big("e", ALIEN, 148, 10, 15)[:5], "60 INK 2", "70 PRINT AT 10,15;CHR$ 148", "80 INK 4", "90 PRINT AT 10,16;CHR$ 149", "100 INK 5", "110 PRINT AT 11,15;CHR$ 150", "120 INK 6", "130 PRINT AT 11,16;CHR$ 151", *data(ALIEN, 200)), "The right squares are one column further on.", "Each INK comes before its own PRINT AT."),
               task("Challenge", "Your own crew member", "Draw your own picture with 8 x 8 pixels on paper. Load it into picture <strong>q</strong> and show it in a colour you like.", L("10 FOR n=0 TO 7", "20 READ b"), loop("q", KEY, "50 INK 3", "60 PRINT CHR$ 160"), "Picture q is number 160.", "This answer shows a key. Yours will be different.")],
  "remember": REM4[7]},
]

if __name__ == "__main__":
    save_notes(4, "Section 4 Notes: Draw Your Ship",
               "Detailed notes for Section 4 of Code Like It's 1982: pixels, binary, BIN, POKE USR, CHR$, READ and DATA, and how to draw the ship, meteor, alien and astronaut of Star Rescue, with diagrams, examples, common mistakes and practice tasks.", concepts)
