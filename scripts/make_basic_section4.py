"""Builds content/basic-course/section-4.json (Code Like It's 1982, Section 4 Draw Your Ship). Run: python3 scripts/make_basic_section4.py
Diagrams: section_4() in scripts/make_basic_diagrams.py. Notes: scripts/make_basic_notes4.py reuses T4, ALT4 and REM4.
Key word cards and Remember sentences were approved by Mark on 24 Dec 2026 (claude/basic-course-section4-proposal.md).
The numbers of the big pictures are read from star-rescue.bas, so the lessons always match the game."""
import re
import make_basic_section1 as s1
from make_basic_section1 import BC, L, has, line, order, VALID, quiz, true_false, save, img
from make_basic_section3 import colour, at, only

GAME = [int(n) for row in re.findall(r"^9[67]\d\d DATA ([\d,]+)", (BC / "star-rescue.bas").read_text(encoding="utf-8"), re.M) for n in row.split(",")]
METEOR, ALIEN, ASTRONAUT, SHIP = (GAME[k:k + 32] for k in (0, 32, 64, 96))   # pictures a-d, e-h, i-l, m-p: 4 squares of 8 rows
SMALL = GAME[160:168]                                                       # picture u: the small ship
HEART = [0, 102, 255, 255, 126, 60, 24, 0]
DIAMOND = [16, 56, 124, 254, 124, 56, 16, 0]


def bits(n):
    return f"{n:08b}"


def dots(n):
    return bits(n).replace("0", ".").replace("1", "#")


def data(numbers, start, step=10):
    """DATA lines with four numbers each, so that they fit a phone."""
    return [f"{start + k // 4 * step} DATA {','.join(map(str, numbers[k:k + 4]))}" for k in range(0, len(numbers), 4)]


def pokes(letter, rows, start=20):
    return [f'{start + k * 10} POKE USR "{letter}"{f"+{k}" if k else ""},BIN {bits(n)}' for k, n in enumerate(rows)]


ALT4 = {
    "letter-on-the-grid": "The capital letter A, small on a TV screen and then very big on a grid of 8 rows and 8 columns. The dark squares are pixels that are on. The white squares are pixels that are off.",
    "heart-grid": "A heart on a grid of 8 x 8 pixels. Beside each row is the same row as text, with # for on and a dot for off, such as .##..##. for row 1.",
    "screen-in-pixels": "The screen is 32 character squares wide and 24 tall. Each square is 8 pixels wide and 8 tall, so the screen has 256 x 192 pixels.",
    "small-ship-grid": "The small ship on a grid of 8 x 8 pixels. From the top, the rows are ...#...., ...#...., ..###..., ..#.#..., .#####.., #######., ##.#.##. and ........",
    "row-to-binary": "One row of the heart with 8 pixels: off, on, on, off, off, on, on, off. Under them are the digits 0 1 1 0 0 1 1 0. In BASIC, write BIN 01100110.",
    "column-values": "The value of each place in a binary number: 128, 64, 32, 16, 8, 4, 2, 1. In 00111000, the places 32, 16 and 8 have a 1, and 32+16+8 is 56.",
    "picture-letters": "The first four pictures and the last one. Picture a is CHR$ 144, b is CHR$ 145, c is CHR$ 146, d is CHR$ 147, and so on up to u, which is CHR$ 164.",
    "poke-usr-parts": "The parts of POKE USR \"a\"+1,BIN 01100110. The letter a chooses the picture, +1 chooses the row, and the number after the comma says which pixels are on.",
    "heart-eight-rows": "The eight rows of picture a, from \"a\" at the top to \"a\"+7 at the bottom, with the binary number of each row. Together they make a heart.",
    "read-and-data": "The line DATA 5,7,9 and three turns of READ b. The first READ takes 5, the second takes 7 and the third takes 9. A fourth READ has nothing to take, so the program stops with an error.",
    "poke-loop": "Two programs that draw the same small ship. One has eight POKE lines, 10 lines in all. The other has a loop with READ and POKE and two DATA lines, 7 lines in all.",
    "big-ship-squares": "The big ship on a grid of 16 x 16 pixels, cut into four character squares. The top squares are m, CHR$ 156, and n, CHR$ 157. The bottom squares are o, CHR$ 158, and p, CHR$ 159.",
    "join-top-and-bottom": "u$ holds the two top squares of the ship and d$ holds the two bottom squares. PRINT AT 20,15 shows u$, and PRINT AT 21,15 shows d$ one row lower, so the four squares make one ship.",
    "one-loop-four-pictures": "One loop fills four pictures. When n is 0 to 7, USR \"m\"+n is picture m. 8 to 15 is picture n, 16 to 23 is picture o, and 24 to 31 is picture p.",
    "meteor-squares": "The meteor on a grid of 16 x 16 pixels, cut into four character squares: a and b on top, c and d below, CHR$ 144 to CHR$ 147.",
    "alien-squares": "The alien on a grid of 16 x 16 pixels, cut into four character squares: e and f on top, g and h below, CHR$ 148 to CHR$ 151.",
    "astronaut-squares": "The astronaut on a grid of 16 x 16 pixels, cut into four character squares: i and j on top, k and l below, CHR$ 152 to CHR$ 155.",
    "two-colours-per-square": "Two astronauts. One is all yellow. The other has a cyan helmet and a yellow suit, because the two top squares use INK 5 and the two bottom squares use INK 6. A square cannot have two INK colours.",
    "meet-the-crew-plan": "The plan for Meet the crew. 1, set the colours. 2, load 128 numbers into pictures a to p. 3, in a loop, show each picture in its own colour with its name. The screen shows a red meteor, a green alien, a yellow astronaut and a white ship.",
}
s1.ALT.update(ALT4)   # img() looks here

T4 = {
    "Pixel": {"word": "Pixel", "say": "One tiny dot on the screen. Pictures and letters are made of pixels."},
    "Character square": {"word": "Character square", "say": "The space for one letter on the screen. It is 8 pixels wide and 8 pixels tall."},
    "Binary": {"word": "Binary", "say": "A way to write numbers with only two digits, 0 and 1.", "eg": "00111000"},
    "BIN": {"word": "BIN", "say": "Tells BASIC that the next number is in binary.", "eg": "PRINT BIN 00111000", "mark": "BIN"},
    "User-defined graphic": {"word": "User-defined graphic", "say": "A picture that you draw yourself and print like a letter. UDG for short.", "eg": "CHR$ 144"},
    "POKE USR": {"word": "POKE USR", "say": "Sets one row of your picture. The letter says which picture.", "eg": 'POKE USR "a",BIN 00111000', "mark": "POKE USR"},
    "CHR$": {"word": "CHR$", "say": "Gives the letter or picture that has this number.", "eg": "PRINT CHR$ 144", "mark": "CHR$"},
    "DATA": {"word": "DATA", "say": "Holds a list of values for the program to use.", "eg": "DATA 16,16,56,40", "mark": "DATA"},
    "READ": {"word": "READ", "say": "Takes the next value from DATA and puts it in a variable.", "eg": "READ b", "mark": "READ"},
    "Join text": {"word": "Join text", "say": "Use + to put two pieces of text together.", "eg": "LET u$=CHR$ 156+CHR$ 157", "mark": "+"},
}

REM4 = {
    1: ["One character square has 8 rows of 8 pixels.", "Each pixel is on or off."],
    2: ["1 means the pixel is on. 0 means it is off.", "Write all 8 digits, so the row is easy to check.", "Each row is also a number from 0 to 255."],
    3: ['You can draw 21 pictures, from <code>"a"</code> to <code>"u"</code>.', '<code>"a"</code> is the top row, and <code>"a"+7</code> is the bottom row.', "<code>CHR$ 144</code> shows picture a, and <code>CHR$ 164</code> shows picture u."],
    4: ["Each <code>READ</code> takes the next value from <code>DATA</code>.", "There must be enough values, or the program stops with an error.", "<code>FOR n=0 TO 7</code> fills the 8 rows of one picture."],
    5: ["The big ship uses four squares: two on top and two below.", "Print the top half first. Print the bottom half one row lower.", "Four squares need 32 numbers."],
    6: ["Pictures a to d make the meteor, and e to h make the alien.", "Set <code>INK</code> before you print, to choose the picture's colour."],
    7: ["Each character square has one <code>INK</code> colour and one <code>PAPER</code> colour.", "The pictures and the numbers are the same as in Star Rescue."],
}


def picture(letter, rows, label, fail):
    return {"type": "picture", "letter": letter, "rows": rows, "label": label, "fail": fail}


def drawn(rows, label, fail, place=None, ink=None):
    return {"type": "drawn", "rows": rows, "label": label, "fail": fail, **({"row": place[0], "col": place[1]} if place else {}), **({"ink": ink} if ink is not None else {})}


def halves(first):
    """The two lines that join the four squares: numbers without their line numbers."""
    return f"LET u$=CHR$ {first}+CHR$ {first + 1}", f"LET d$=CHR$ {first + 2}+CHR$ {first + 3}"


def joins(n, name, first):
    """Check: line n joins two squares."""
    return line(n, rf"^LET\s+{name}\$\s*=\s*CHR\$\s*\(?{first}\)?\s*\+\s*CHR\$\s*\(?{first + 1}\)?\s*$", f"Line {n} joins the two {'top' if name == 'u' else 'bottom'} squares", f"Line {n} should be LET {name}$=CHR$ {first}+CHR$ {first + 1}.")


def big(letter, rows, first, row, col, extra=()):
    """A whole program that draws one big picture. extra: colour lines, numbered 11 to 19."""
    u, d = halves(first)
    return L("10 CLS", *extra, "20 FOR n=0 TO 31", "30 READ b", f'40 POKE USR "{letter}"+n,b', "50 NEXT n", f"60 {u}", f"70 {d}", f"80 PRINT AT {row},{col};u$", f"90 PRINT AT {row + 1},{col};d$", *data(rows, 100))


HEART_PROG = L("10 CLS", *pokes("a", HEART), "100 PRINT CHR$ 144")
SMALL_PROG = L("10 CLS", *pokes("u", SMALL), "100 PRINT CHR$ 164")
SMALL_SHORT = L("10 FOR n=0 TO 7", "20 READ b", '30 POKE USR "a"+n,b', "40 NEXT n", "50 PRINT CHR$ 144", *data(SMALL, 60))
SHIP_PROG = big("m", SHIP, 156, 20, 15)
SPACE = ("5 PAPER 0",)
PAIR = L("5 PAPER 0", "10 CLS", "20 FOR n=0 TO 63", "30 READ b", '40 POKE USR "a"+n,b', "50 NEXT n", "60 INK 2", "70 " + halves(144)[0], "80 " + halves(144)[1], "90 PRINT AT 5,8;u$", "100 PRINT AT 6,8;d$",
         "110 INK 4", "120 " + halves(148)[0], "130 " + halves(148)[1], "140 PRINT AT 5,20;u$", "150 PRINT AT 6,20;d$", *data(METEOR + ALIEN, 200))
HELMET = L("5 PAPER 0", *big("i", ASTRONAUT, 152, 10, 15)[:7], "75 INK 5", "80 PRINT AT 10,15;u$", "85 INK 6", "90 PRINT AT 11,15;d$", *data(ASTRONAUT, 100))
RESCUE = L("5 PAPER 0", *big("i", ASTRONAUT, 152, 10, 15)[:7], "80 INK 6", "90 FOR c=5 TO 25 STEP 10", "100 PRINT AT 10,c;u$", "110 PRINT AT 11,c;d$", "120 NEXT c", *data(ASTRONAUT, 200))
CREW = L("10 REM Meet the crew", "20 BORDER 0", "30 PAPER 0", "40 CLS", "50 FOR n=0 TO 127", "60 READ b", '70 POKE USR "a"+n,b', "80 NEXT n", "90 FOR p=1 TO 4", "100 READ i", "110 READ n$", "120 INK i", "130 LET r=p*4", "140 LET k=140+p*4",
         "150 LET u$=CHR$ k+CHR$ (k+1)", "160 LET k=k+2", "170 LET d$=CHR$ k+CHR$ (k+1)", "180 PRINT AT r,8;u$", "190 PRINT AT r+1,8;d$", "200 PRINT AT r,12;n$", "210 NEXT p", *data(GAME[:128], 300, 5),
         '500 DATA 2,"METEOR"', '510 DATA 4,"ALIEN"', '520 DATA 6,"ASTRONAUT"', '530 DATA 7,"YOUR SHIP"')


def without(rows, *numbers):
    return [r for r in rows if int(r.split()[0]) not in numbers]


def swap(rows, old, new):
    assert any(old in r for r in rows), old
    return [r.replace(old, new) for r in rows]


lessons = [
 # ---------------------------------------------------------------- 1
 {"id": "the-8-by-8-grid", "title": "The 8 x 8 Grid",
  "summary": "See how the screen is made of pixels, and plan a picture on a grid of 8 x 8.",
  "steps": [
   {"type": "learn", "title": "Look very closely",
    "html": "<p>Now you start to build your game. First it needs pictures: a ship, a meteor, an alien and an astronaut.</p><p>Look closely at a letter on the screen. It is made of tiny dots.</p><!--term--><!--term-->",
    "terms": [T4["Pixel"], T4["Character square"]], "image": img("letter-on-the-grid"), "code": L("10 CLS", '20 PRINT "A"'),
    "after": "<ul><li>Run it. The letter fills one character square.</li><li>Can you see the pixels? Press <strong>Full screen</strong> to make them bigger.</li></ul>"},
   {"type": "learn", "title": "Plan a picture",
    "html": "<p>A picture for a game can fill one character square too. You choose which of the 64 pixels are on.</p><p>Plan it first. Write <code>#</code> for on and <code>.</code> for off. You can also use squared paper.</p>",
    "image": img("heart-grid"), "code": L("10 CLS", *[f'{20 + k * 10} PRINT "{dots(n)}"' for k, n in enumerate(HEART)]),
    "after": "<ul><li>This shows the plan, not the real picture yet. Each <code>#</code> becomes one tiny pixel later.</li><li>Each row must have exactly 8 characters.</li><li>Row 0 and row 7 are empty, so there is a small gap round the heart.</li></ul>"},
   {"type": "learn", "title": "Count the pixels",
    "html": "<p>The whole screen has 32 columns and 24 rows of character squares. <code>PRINT</code> uses the top 22 rows. The bottom two are for <code>INPUT</code>.</p><p>Each square is 8 pixels wide and 8 tall. So how many pixels fit across the screen, and how many fit down?</p>",
    "image": img("screen-in-pixels"), "code": L('10 PRINT "Across: ";32*8', '20 PRINT "Down: ";24*8'),
    "after": "<ul><li>The ZX Spectrum had a screen of 256 x 192 pixels.</li><li>The game pictures had to be small and simple.</li></ul>", "remember": REM4[1]},
   quiz("How many pixels are in one character square?", ["64", "8", "16", "256"], 1, "There are 8 rows with 8 pixels in each row. 8 x 8 is 64."),
   quiz("What shape does this plan show?", ["An empty box", "A plus sign", "A heart", "A full box"], 3, "The first and last rows are all on. The rows between them have only the first and last pixel on, so the box is empty inside.", predict=True,
        code=L("10 CLS", '20 PRINT "#####"', '30 PRINT "#...#"', '40 PRINT "#...#"', '50 PRINT "#####"')),
   true_false("A pixel can be half on.", False, "False. In these pictures, a pixel is on or off. There is nothing in between."),
   {"type": "fill", "ask": "Complete the sentences about the screen.", "code": L("A [[pixel]] is one tiny dot.", "A letter fills one", "character [[square]].", "It has [[8]] rows", "of 8 pixels."), "extra": ["16", "border"],
    "explain": "A pixel is one dot. A character square has 8 rows, and each row has 8 pixels."},
   {"type": "code", "title": "Spot the bug: a bent diamond",
    "html": "<p>This plan should show a diamond with the same shape on the left and right of its middle. But <strong>one</strong> row is wrong. Run it, find the row and fix it.</p>",
    "starter": swap(L("10 CLS", *[f'{20 + k * 10} PRINT "{dots(n)}"' for k, n in enumerate(DIAMOND)]), '40 PRINT ".#####.."', '40 PRINT "..#####."'), "hint": "Compare line 40 and line 60. They should be the same.",
    "checks": [at(2, 0, dots(DIAMOND[2]), "Row 2 is right", "Line 40 should be the same as line 60: one dot, five #, two dots."),
               at(3, 0, dots(DIAMOND[3]), "The widest row is unchanged", "Keep line 50 as it was: seven # and one dot."), at(4, 0, dots(DIAMOND[4]), "Row 4 is unchanged", "Keep line 60 as it was."), VALID],
    "solution": L("10 CLS", *[f'{20 + k * 10} PRINT "{dots(n)}"' for k, n in enumerate(DIAMOND)])},
   {"type": "code", "title": "Your turn: plan the small ship",
    "html": "<p>In Star Rescue, a small ship at the top shows each life you have. Copy its plan from the picture.</p><ol><li>Rows 0 to 2 are ready, in lines 20 to 40.</li><li>Write rows <strong>3 to 6</strong> in lines 50 to 80.</li><li>Line 90 is row 7. It has <strong>8 dots</strong>.</li></ol>",
    "image": img("small-ship-grid"), "starter": L("10 CLS", *[f'{20 + k * 10} PRINT "{dots(n)}"' for k, n in enumerate(SMALL[:3])], "50 "), "hint": "Count the squares in each row of the picture. A dark square is # and a white square is a dot. Each row has 8 characters.",
    "checks": [at(k, 0, dots(SMALL[k]), f"Row {k} matches the picture", f"Look at row {k} again. Use # and dots, with 8 characters in quote marks, in line {20 + k * 10}.") for k in range(3, 8)] + [VALID],
    "solution": L("10 CLS", *[f'{20 + k * 10} PRINT "{dots(n)}"' for k, n in enumerate(SMALL)])},
  ]},
 # ---------------------------------------------------------------- 2
 {"id": "rows-in-binary", "title": "Rows in Binary",
  "summary": "Turn each row of your picture into a number with only 0s and 1s.",
  "steps": [
   {"type": "learn", "title": "On is 1, off is 0",
    "html": "<p>A computer does not store <code>#</code> and dots. It stores numbers. So write <strong>1</strong> for a pixel that is on and <strong>0</strong> for a pixel that is off.</p><!--term--><p>One row of 8 pixels is a binary number with 8 digits.</p>",
    "terms": [T4["Binary"]], "image": img("row-to-binary")},
   {"type": "learn", "title": "Tell BASIC it is binary",
    "html": "<p>If you write 01100110, BASIC thinks it is a big ordinary number. You must tell it that the number is binary.</p><!--term-->",
    "terms": [T4["BIN"]], "code": L("10 PRINT BIN 01100110", "20 PRINT 01100110"),
    "after": "<ul><li>Line 10 shows 102. That is the same number in the way we usually write it.</li><li>Line 20 has no <code>BIN</code>, so BASIC reads it as more than one million.</li></ul>",
    "cheat": [{"code": "BIN 01100110", "say": "The binary number 01100110, which is 102."}]},
   {"type": "learn", "title": "Where does 56 come from?",
    "html": "<p>Each place in a binary number has a value. From the right, the values are 1, 2, 4, 8, 16, 32, 64 and 128. Each one is double the one before.</p><p>Add the values that have a <strong>1</strong> under them. <code>BIN</code> does this for you.</p>",
    "image": img("column-values"), "code": L("10 PRINT BIN 00111000", "20 PRINT 32+16+8", "30 PRINT BIN 00000000", "40 PRINT BIN 11111111"),
    "after": "<ul><li>Lines 10 and 20 both show 56.</li><li>A row with every pixel off is 0. A row with every pixel on is 255.</li></ul>", "remember": REM4[2]},
   quiz("Which number is the row ..####..?", ["00111100", "11000011", "00110011", "00001111"], 2, "Write 0 for each dot and 1 for each #. Two dots, four #, two dots gives 00111100."),
   quiz("What will this program show?", ["5", "101", "2", "3"], 0, "The places with a 1 are worth 4 and 1. 4+1 is 5.", predict=True, code=L("10 PRINT BIN 00000101")),
   true_false("The biggest number for one row is 255.", True, "True. That is 11111111, with every pixel on: 128+64+32+16+8+4+2+1."),
   {"type": "fill", "ask": "Complete the program. The rows are .######. and then ...##...", "code": L("10 PRINT [[BIN]] [[01111110]]", "20 PRINT BIN [[00011000]]"), "extra": ["10000001", "INT"],
    "explain": "BIN says that the number is binary. Each # is a 1, and each dot is a 0."},
   {"type": "code", "title": "Spot the bug: not binary",
    "html": "<p>Line 10 should give the number of the row <strong>..###...</strong>. Run it, read the yellow box, then fix line 10.</p>", "starter": L("10 PRINT BIN 00121000"),
    "hint": "Binary has only two digits. Which digit in line 10 does not belong?",
    "checks": [line(10, r"^PRINT\s+BIN\s*00111000\s*$", "Line 10 matches the row", "Use 0 for each dot and 1 for each #: 00111000."), has("56", "Shows 56", "The screen should show 56."), VALID], "solution": L("10 PRINT BIN 00111000")},
   {"type": "code", "title": "Your turn: three rows of the heart",
    "html": "<p>Show the numbers of three rows of the heart. Use <code>PRINT</code> and <code>BIN</code> in each line:</p><ol><li>Line 10: the row <strong>.##..##.</strong></li><li>Line 20: the row <strong>########</strong></li><li>Line 30: the row <strong>..####..</strong></li></ol>",
    "starter": L("10 PRINT BIN "), "hint": "Write 8 digits after BIN. A dot is 0 and a # is 1.",
    "checks": [line(n, rf"^PRINT\s+BIN\s*{bits(v)}\s*$", f"Line {n} is the right row", f"Look at the row for line {n} again. A dot is 0 and a # is 1.") for n, v in ((10, 102), (20, 255), (30, 60))] + [order(["102", "255", "60"], "Shows 102, 255 and 60", "The screen should show 102, then 255, then 60."), VALID],
    "solution": L("10 PRINT BIN 01100110", "20 PRINT BIN 11111111", "30 PRINT BIN 00111100")},
  ]},
 # ---------------------------------------------------------------- 3
 {"id": "draw-your-first-picture", "title": "Draw Your First Picture",
  "summary": "Turn eight binary rows into a real picture with POKE USR, and show it with CHR$.",
  "steps": [
   {"type": "learn", "title": "Pictures have numbers",
    "html": "<p>BASIC keeps space for 21 pictures of your own. Each one has a letter, from <strong>a</strong> to <strong>u</strong>.</p><!--term--><p>To show a picture, you use its number.</p><!--term-->",
    "terms": [T4["User-defined graphic"], T4["CHR$"]], "image": img("picture-letters"), "code": L("10 PRINT CHR$ 144", "20 PRINT CHR$ 164", "30 PRINT CHR$ 65"),
    "after": "<ul><li>Lines 10 and 20 show pictures a and u. You have not drawn them yet, so they look like the letters A and U.</li><li>Letters have numbers too. Number 65 is the ordinary letter A.</li></ul>",
    "cheat": [{"code": "PRINT CHR$ 144", "say": "Shows picture a."}, {"code": "PRINT CHR$ 164", "say": "Shows picture u."}]},
   {"type": "learn", "title": "Change one row",
    "html": "<p>A picture has 8 rows, and you set them one at a time.</p><!--term--><p>Add a number after the letter to choose the row. <code>\"a\"</code> is row 0, at the top. <code>\"a\"+1</code> is the next row, and <code>\"a\"+7</code> is the bottom row.</p>",
    "terms": [T4["POKE USR"]], "image": img("poke-usr-parts"), "code": L("10 CLS", '20 POKE USR "a",BIN 11111111', "30 PRINT CHR$ 144"),
    "after": "<ul><li>Look closely at the A. Its top is now a full line, because every pixel in row 0 is on.</li><li>Change line 20 to use <code>\"a\"+7</code>. Now the line is at the bottom.</li></ul>",
    "cheat": [{"code": 'POKE USR "a",BIN 11111111', "say": "Row 0 of picture a: every pixel on."}, {"code": 'POKE USR "a"+7,BIN 00000000', "say": "Row 7 of picture a: every pixel off."}]},
   {"type": "learn", "title": "Draw all eight rows",
    "html": "<p>Eight rows need eight <code>POKE</code> lines. In the program, you can almost see the heart in the 1s.</p>",
    "image": img("heart-eight-rows"), "code": HEART_PROG,
    "after": "<ul><li>Set the rows <strong>before</strong> you print. A picture that is already on the screen does not change.</li><li>Change some 0s and 1s to make your own picture.</li></ul>"},
   {"type": "learn", "title": "Print it like a letter",
    "html": "<p>Now your picture works like any letter. You can use it with <code>INK</code>, <code>PRINT AT</code> and loops.</p>",
    "code": L("5 INK 2", *HEART_PROG[:-1], "100 FOR c=0 TO 10 STEP 2", "110 PRINT AT 5,c;CHR$ 144", "120 NEXT c"), "after": "<ul><li>Red hearts in a row, like the lives in a game.</li><li>You draw the picture once and print it as often as you like.</li></ul>", "remember": REM4[3]},
   quiz("Picture a is CHR$ 144. Which one shows picture c?", ["CHR$ 146", "CHR$ 143", "CHR$ 148", "CHR$ c"], 3, "Count on from a: a is 144, b is 145 and c is 146."),
   quiz("What will this program show?", ["A letter A with a line under it", "A letter A with a line on top", "An empty square", "The number 255"], 1, "\"a\"+7 is the bottom row, and 11111111 turns on every pixel. The other rows still show the letter A.", predict=True,
        code=L("10 CLS", '20 POKE USR "a"+7,BIN 11111111', "30 PRINT CHR$ 144")),
   true_false("You can draw 21 pictures of your own at the same time.", True, "True. There is one for each letter from a to u."),
   {"type": "fill", "ask": "Complete the program. It sets the top row of picture b, then shows picture b.", "code": L('10 [[POKE]] USR "[[b]]",255', "20 PRINT [[CHR$]] [[145]]"), "extra": ["144", "READ"],
    "explain": "POKE USR sets a row, and the letter chooses the picture. 255 is the same as BIN 11111111. Picture b is CHR$ 145."},
   {"type": "code", "title": "Spot the bug: a row in the wrong place",
    "html": "<p>This should be a diamond, but part of the letter A is still there. One <code>POKE</code> line sets the wrong <strong>row</strong>. Run it, then fix that line.</p>",
    "starter": swap(L("10 CLS", *pokes("a", DIAMOND), "100 PRINT CHR$ 144"), '"a"+4,', '"a"+3,'), "hint": "The rows should go \"a\", \"a\"+1, \"a\"+2 and so on, up to \"a\"+7. Which number is there twice?",
    "checks": [picture("a", DIAMOND, "Picture a is a diamond", "The picture is not right yet."), drawn(DIAMOND, "The diamond is on the screen", "Line 100 should be PRINT CHR$ 144."), VALID],
    "solution": L("10 CLS", *pokes("a", DIAMOND), "100 PRINT CHR$ 144")},
   {"type": "code", "title": "Your turn: draw the small ship",
    "html": "<p>Turn your plan of the small ship into a real picture. In Star Rescue it is picture <strong>u</strong>, so use the same letter.</p><ol><li>Rows 0 to 2 are ready.</li><li>Lines 50 to 90 set rows <strong>3 to 7</strong>. Use <code>BIN</code> and the picture below.</li><li>Line 100 shows picture <strong>u</strong>.</li></ol>",
    "image": img("small-ship-grid"), "starter": L("10 CLS", *pokes("u", SMALL[:3]), "50 "), "hint": "Line 50 is like line 40, with \"u\"+3 and a new row. A dark square is 1 and a white square is 0. Row 7 is all 0s.",
    "checks": [picture("u", SMALL, "Picture u is the small ship", "The ship is not right yet."), drawn(SMALL, "The ship is on the screen", "Line 100 should be PRINT CHR$ 164, after all the POKE lines."), VALID],
    "solution": SMALL_PROG},
  ]},
 # ---------------------------------------------------------------- 4
 {"id": "read-and-data", "title": "A Shorter Way",
  "summary": "Keep the numbers of a picture in DATA, and let a loop READ them and draw the picture.",
  "steps": [
   {"type": "learn", "title": "A list of values",
    "html": "<p>Your game needs many pictures. One <code>POKE</code> line for each row would be hundreds of lines! There is a shorter way. Put the numbers in a list.</p><!--term--><!--term-->",
    "terms": [T4["DATA"], T4["READ"]], "image": img("read-and-data"), "code": L("10 READ a", "20 READ b", '30 PRINT a;" and ";b', "40 DATA 5,7"),
    "after": "<ul><li>The first <code>READ</code> takes 5, and the second takes 7.</li><li>Change the two numbers in line 40 and run it again.</li></ul>",
    "cheat": [{"code": "READ b", "say": "Takes the next value from DATA and puts it in b."}, {"code": "DATA 5,7", "say": "A list with two values."}]},
   {"type": "learn", "title": "Read in a loop",
    "html": "<p><code>READ</code> works well inside <code>FOR...NEXT</code>. Each turn takes the next value.</p><p><code>DATA</code> can hold text too. Put it in quote marks, and read it into a text variable.</p>",
    "code": L("10 FOR n=1 TO 3", "20 READ c$", "30 PRINT c$", "40 NEXT n", '50 DATA "Meteor","Alien"', '60 DATA "Astronaut"'),
    "after": "<ul><li>Two <code>DATA</code> lines make one long list.</li><li>BASIC skips a <code>DATA</code> line when it gets there, so you can put it anywhere. Most people put it at the end.</li><li>Change the 3 to 4. There is no fourth value, so the program stops with an error.</li></ul>"},
   {"type": "learn", "title": "Eight rows, one loop",
    "html": "<p>Now use this for a picture. The counter <code>n</code> goes from <strong>0 to 7</strong>, so <code>\"a\"+n</code> is each row in turn.</p><p>The <code>DATA</code> lines hold the 8 numbers of the small ship: 16 is the same as <code>BIN 00010000</code>.</p>",
    "image": img("poke-loop"), "code": SMALL_SHORT, "after": "<ul><li>The picture is the same as before, with 7 lines, not 10.</li><li>Change some numbers in line 60 and run it again. What changes?</li></ul>", "remember": REM4[4],
    "cheat": [{"code": 'POKE USR "a"+n,b', "say": "Sets row n of picture a to the number b."}]},
   quiz("What does READ do?", ["Takes the next value from DATA", "Shows a value on the screen", "Asks the player for a value", "Goes back to the first line"], 2, "READ takes the next value from the list and puts it in a variable. PRINT shows it."),
   quiz("What will this program show?", ["7", "3", "10", "13"], 1, "a is 3 and b is 10, so b-a is 7.", predict=True, code=L("10 READ a", "20 READ b", "30 PRINT b-a", "40 DATA 3,10")),
   true_false("DATA must come before READ in the program.", False, "False. BASIC finds the DATA lines wherever they are. Most people put them at the end."),
   {"type": "fill", "ask": "Complete the loop. It fills the 8 rows of picture d.", "code": L("10 FOR n=0 TO [[7]]", "20 [[READ]] b", '30 POKE USR "[[d]]"+n,b', "40 NEXT n", "50 [[DATA]] 255,129,129,129", "60 DATA 129,129,129,255"), "extra": ["8", "a"],
    "explain": "Rows go from 0 to 7. READ takes the next number, and the letter d chooses the picture. This one is an empty box."},
   {"type": "code", "title": "Spot the bug: a missing number",
    "html": "<p>This program should draw a diamond. Run it and read the yellow box. The bottom row of the diamond is <strong>empty</strong>. Fix line 70.</p>",
    "starter": swap(L("10 FOR n=0 TO 7", "20 READ b", '30 POKE USR "a"+n,b', "40 NEXT n", "50 PRINT CHR$ 144", *data(DIAMOND, 60)), "124,56,16,0", "124,56,16"), "hint": "The loop reads 8 numbers. Count the numbers in lines 60 and 70. Which number means that every pixel is off?",
    "checks": [picture("a", DIAMOND, "Picture a is a diamond", "The picture is not right yet."), drawn(DIAMOND, "The diamond is on the screen", "The screen should show the diamond. Add the last number to line 70."), VALID],
    "solution": L("10 FOR n=0 TO 7", "20 READ b", '30 POKE USR "a"+n,b', "40 NEXT n", "50 PRINT CHR$ 144", *data(DIAMOND, 60))},
   {"type": "code", "title": "Your turn: a red heart",
    "html": "<p>Draw the heart with a loop. The numbers are ready in lines 70 and 80.</p><ol><li>Line 10 starts a loop. The counter <code>n</code> goes from <strong>0 to 7</strong>.</li><li>Line 20 reads the next number into <code>b</code>.</li><li>Line 30 puts <code>b</code> in row <code>n</code> of picture <strong>a</strong>.</li>"
            "<li>Line 40 ends the loop.</li><li>Line 50 makes the ink <strong>red</strong> (2).</li><li>Line 60 shows picture <strong>a</strong>.</li></ol>",
    "starter": L("10 ", *data(HEART, 70)), "hint": "Lines 10 to 40 are the same as in the program with the small ship. Red is INK 2.",
    "checks": [line(10, r"^FOR\s+n\s*=\s*0\s+TO\s+7\s*$", "Line 10 starts the loop", "Line 10 should be FOR n=0 TO 7."), line(20, r"^READ\s+b\s*$", "Line 20 reads the next number", "Line 20 should be READ b."),
               picture("a", HEART, "Picture a is a heart", "Line 30 should be POKE USR \"a\"+n,b, and line 40 should be NEXT n."), drawn(HEART, "A red heart is on the screen", "Line 50 should be INK 2, and line 60 should be PRINT CHR$ 144.", ink=2), VALID],
    "solution": L("10 FOR n=0 TO 7", "20 READ b", '30 POKE USR "a"+n,b', "40 NEXT n", "50 INK 2", "60 PRINT CHR$ 144", *data(HEART, 70))},
  ]},
 # ---------------------------------------------------------------- 5
 {"id": "build-the-big-ship", "title": "Build the Big Ship",
  "summary": "Join four character squares to make the big ship from Star Rescue.",
  "steps": [
   {"type": "learn", "title": "Four squares, one ship",
    "html": "<p>One character square is very small. The player's ship is bigger, with <strong>16 x 16</strong> pixels. So it needs four squares: two on top and two below.</p><p>Each square is a picture with its own letter. The ship uses <strong>m, n, o</strong> and <strong>p</strong>.</p>",
    "image": img("big-ship-squares"), "after": "<ul><li>m and n are the top half. Their numbers are 156 and 157.</li><li>o and p are the bottom half. Their numbers are 158 and 159.</li></ul>"},
   {"type": "learn", "title": "Join two squares",
    "html": "<p>The two top squares always go side by side. Join them and keep them in one text variable.</p><!--term--><p>Use <code>u$</code> for the top half (u for up) and <code>d$</code> for the bottom half (d for down).</p>",
    "terms": [T4["Join text"]], "image": img("join-top-and-bottom"), "code": L("10 CLS", *[f"{20 + k * 10} {s}" for k, s in enumerate(halves(156))], "40 PRINT AT 20,15;u$", "50 PRINT AT 21,15;d$"),
    "after": "<ul><li>You see MN and OP, because these pictures are not drawn yet. But the four squares are in the right places.</li><li>Row 21 is one row lower than row 20. The column stays the same.</li></ul>",
    "cheat": [{"code": "LET u$=CHR$ 156+CHR$ 157", "say": "Joins the two top squares of the ship."}]},
   {"type": "learn", "title": "Load 32 numbers",
    "html": "<p>Four squares have 4 x 8 = 32 rows, so the loop goes from <strong>0 to 31</strong>.</p><p>You need only one loop. After the 8 rows of picture m, <code>\"m\"+8</code> is the top row of picture n. The pictures follow each other.</p>",
    "image": img("one-loop-four-pictures"), "code": SHIP_PROG,
    "after": "<ul><li>Here is your ship, at the bottom of the screen, as in the game.</li><li>Lines 100 and 110 are square m, 120 and 130 are n, 140 and 150 are o, and 160 and 170 are p.</li></ul>", "remember": REM4[5]},
   quiz("The top half is at row 8, column 4. Where does the bottom half go?", ["Row 9, column 4", "Row 8, column 5", "Row 8, column 6", "Row 7, column 4"], 3, "The bottom half goes one row lower, in the same column."),
   quiz("What will this program show?", ["AB on one row", "A and B on two rows", "A+B", "The number 131"], 0, "65 is the letter A and 66 is the letter B. The + joins them side by side.", predict=True, code=L("10 LET u$=CHR$ 65+CHR$ 66", "20 PRINT u$")),
   true_false('USR "m"+8 is the top row of picture n.', True, "True. Picture m uses rows 0 to 7. The next row belongs to the next picture."),
   {"type": "fill", "ask": "Complete the program. It shows the bottom half of the ship at row 21.", "code": L("10 LET d$=CHR$ [[158]][[+]]CHR$ [[159]]", "20 PRINT AT [[21]],15;d$"), "extra": [";", "156"],
    "explain": "The bottom squares are o and p, 158 and 159. The + joins them, and row 21 is the lowest row for PRINT."},
   {"type": "code", "title": "Spot the bug: half a ship",
    "html": "<p>Only the bottom half of the ship shows. It lands on top of the other half! Fix <strong>one</strong> line, so that the top half is at row 10 and the bottom half is just under it.</p>",
    "starter": swap(big("m", SHIP, 156, 10, 15), "AT 11,15", "AT 10,15"), "hint": "Look at the rows in lines 80 and 90. The bottom half goes one row lower.",
    "checks": [drawn(SHIP[:16], "The top half is at row 10", "The top half should show at row 10. Which line prints on top of it?", (10, 15)), drawn(SHIP[16:], "The bottom half is at row 11", "Line 90 should show d$ at row 11, column 15.", (11, 15)), VALID],
    "solution": big("m", SHIP, 156, 10, 15)},
   {"type": "code", "title": "Your turn: ready for launch",
    "html": "<p>The loop and the numbers are ready. They fill pictures m to p. Now show the ship as in the game:</p><ol><li>Line 60 joins pictures <strong>156</strong> and <strong>157</strong> in <code>u$</code>.</li><li>Line 70 joins pictures <strong>158</strong> and <strong>159</strong> in <code>d$</code>.</li>"
            "<li>Line 80 shows <code>u$</code> at row <strong>20</strong>, column <strong>15</strong>.</li><li>Line 90 shows <code>d$</code> one row lower, in the same column.</li></ol>",
    "starter": without(SHIP_PROG, 60, 70, 80, 90), "hint": "Line 60 is LET u$= and then the two squares with + between them. For line 90, add 1 to the row.",
    "checks": [joins(60, "u", 156), joins(70, "d", 158), drawn(SHIP[:16], "The top half is at row 20", "Line 80 should be PRINT AT 20,15;u$.", (20, 15)), drawn(SHIP[16:], "The bottom half is at row 21", "Line 90 should be PRINT AT 21,15;d$.", (21, 15)), VALID],
    "solution": SHIP_PROG},
  ]},
 # ---------------------------------------------------------------- 6
 {"id": "meteor-and-alien", "title": "Meteor and Alien",
  "summary": "Draw the two things that you must shoot, and give each one its own colour.",
  "steps": [
   {"type": "learn", "title": "The meteor",
    "html": "<p>The meteor is a big rock with holes in it. Like the ship, it has four squares. It uses pictures <strong>a, b, c</strong> and <strong>d</strong>.</p>",
    "image": img("meteor-squares"), "code": L("5 PAPER 0", "10 CLS", "15 INK 2", *big("a", METEOR, 144, 10, 15)[1:]),
    "after": "<ul><li>Only four things changed from the ship: the letter, the numbers after <code>CHR$</code>, the <code>DATA</code> and the place.</li><li><code>INK 2</code> makes the meteor red. The holes show the black paper.</li></ul>"},
   {"type": "learn", "title": "The alien",
    "html": "<p>The alien uses the next four pictures: <strong>e, f, g</strong> and <strong>h</strong>. Their numbers are 148 to 151.</p>",
    "image": img("alien-squares"), "code": L("5 PAPER 0", "10 CLS", "15 INK 4", *big("e", ALIEN, 148, 10, 15)[1:]), "after": "<ul><li>Look at the two eyes and the feet.</li><li>Change <code>INK 4</code> to try other colours.</li></ul>"},
   {"type": "learn", "title": "Both at once",
    "html": "<p>The meteor ends at picture d, and the alien starts at e. So one loop can fill all eight pictures: 8 x 8 = 64 rows, from <strong>0 to 63</strong>.</p><p>Set <code>INK</code> before each picture. You can use <code>u$</code> and <code>d$</code> again, because the meteor is already on the screen.</p>",
    "code": PAIR, "after": "<ul><li>Lines 60 to 100 show the red meteor.</li><li>Lines 110 to 150 show the green alien.</li><li>The numbers of the meteor come first in <code>DATA</code>, then those of the alien.</li></ul>", "remember": REM4[6]},
   quiz("Which pictures make the alien?", ["e, f, g and h", "a, b, c and d", "m, n, o and p", "Only e"], 2, "The meteor uses a to d. The alien uses the next four, e to h."),
   quiz("What colour is the alien here?", ["Green", "Red", "White", "Half red, half green"], 1, "Line 20 changes the ink to 4, which is green, before line 30 prints. Only the last INK before PRINT counts.", predict=True, code=L("10 INK 2", "20 INK 4", "30 PRINT CHR$ 148")),
   true_false("One loop can fill more than one big picture.", True, "True. The pictures follow each other, so FOR n=0 TO 63 fills eight of them."),
   {"type": "fill", "ask": "Complete the program. It shows the top half of a red meteor.", "code": L("10 [[INK]] [[2]]", "20 LET u$=CHR$ [[144]]+CHR$ [[145]]", "30 PRINT AT 5,8;u$"), "extra": ["148", "PAPER"],
    "explain": "INK 2 is red. The top half of the meteor is pictures a and b, 144 and 145."},
   {"type": "code", "title": "Spot the bug: letters, not a meteor",
    "html": "<p>The loop fills pictures a to d with the meteor. But the screen shows the letters <strong>EF</strong> and <strong>GH</strong>. Fix <strong>two</strong> lines.</p>",
    "starter": big("a", METEOR, 148, 10, 15), "hint": "148 is picture e, and nothing is drawn there. Which number is picture a? Look at lines 60 and 70.",
    "checks": [joins(60, "u", 144), joins(70, "d", 146), drawn(METEOR[:16], "The top of the meteor shows", "The top half should be pictures 144 and 145.", (10, 15)), drawn(METEOR[16:], "The bottom of the meteor shows", "The bottom half should be pictures 146 and 147.", (11, 15)), VALID],
    "solution": big("a", METEOR, 144, 10, 15)},
   {"type": "code", "title": "Your turn: a green alien",
    "html": "<p>The red meteor is ready, and the loop fills the pictures of the alien too. Add the alien:</p><ol><li>Line 110 makes the ink <strong>green</strong> (4).</li><li>Line 120 joins pictures <strong>148</strong> and <strong>149</strong> in <code>u$</code>.</li><li>Line 130 joins pictures <strong>150</strong> and <strong>151</strong> in <code>d$</code>.</li>"
            "<li>Line 140 shows <code>u$</code> at row <strong>5</strong>, column <strong>20</strong>.</li><li>Line 150 shows <code>d$</code> one row lower.</li></ol>",
    "starter": without(PAIR, 110, 120, 130, 140, 150), "hint": "Look at lines 60 to 100. Your lines do the same job, with a new colour, new pictures and a new column.",
    "checks": [drawn(METEOR[:16], "The red meteor is still there", "Keep lines 60 to 100 as they were.", (5, 8), 2), line(110, r"^INK\s+4\s*$", "Line 110 makes the ink green", "Line 110 should be INK 4."), joins(120, "u", 148), joins(130, "d", 150),
               drawn(ALIEN[:16], "The top of a green alien is at row 5", "Line 140 should be PRINT AT 5,20;u$.", (5, 20), 4), drawn(ALIEN[16:], "The bottom of a green alien is at row 6", "Line 150 should be PRINT AT 6,20;d$.", (6, 20), 4), VALID],
    "solution": PAIR},
  ]},
 # ---------------------------------------------------------------- 7
 {"id": "draw-the-astronaut", "title": "Astronaut",
  "summary": "Draw the astronaut you must catch, and find out why each square has only one ink colour.",
  "steps": [
   {"type": "learn", "title": "The astronaut",
    "html": "<p>The astronaut is the only one that you must <strong>not</strong> shoot. So the player must see at once that this is a person.</p><p>It uses pictures <strong>i, j, k</strong> and <strong>l</strong>, with the numbers 152 to 155.</p>",
    "image": img("astronaut-squares"), "code": L("5 PAPER 0", "10 CLS", "15 INK 6", *big("i", ASTRONAUT, 152, 10, 15)[1:]), "after": "<ul><li>Look for the round helmet, the arms and the two legs.</li></ul>"},
   {"type": "learn", "title": "One ink for each square",
    "html": "<p>The ZX Spectrum had little memory. To save space, it kept colours for each <strong>character square</strong>, not for each pixel.</p><p>So a square has one <code>INK</code> colour for the pixels that are on, and one <code>PAPER</code> colour for the pixels that are off. But the squares of a big picture can have different colours.</p>",
    "image": img("two-colours-per-square"), "code": HELMET,
    "after": "<ul><li>Line 75 makes the top half cyan. Line 85 makes the bottom half yellow.</li><li>In many old games, colours changed when two things met in the same square. People call this colour clash.</li></ul>",
    "cheat": [{"code": "INK 5\nPRINT AT 10,15;u$\nINK 6\nPRINT AT 11,15;d$", "say": "A cyan top half and a yellow bottom half."}]},
   {"type": "learn", "title": "Now they are yours",
    "html": "<p>You have now drawn the ship, the meteor, the alien and the astronaut. The game uses the same letters and the same numbers.</p><p>In the game, the astronaut is all yellow. The program below shows three in a row, with a loop.</p>",
    "code": RESCUE, "after": "<ul><li>You draw the picture once and show it three times.</li><li>Want your own astronaut? Change the numbers in <code>DATA</code>. Draw your plan on squared paper first.</li></ul>", "remember": REM4[7]},
   quiz("How many INK colours can one character square have?", ["One", "Two", "Eight", "One for each pixel"], 2, "One square has one INK colour and one PAPER colour."),
   quiz("What colours will you see?", ["A cyan and B yellow", "A yellow and B cyan", "Both yellow", "Both cyan"], 0, "INK changes only the text that comes after it. A is printed with ink 5, cyan. B is printed with ink 6, yellow.", predict=True,
        code=L("10 PAPER 0", "20 CLS", "30 INK 5", '40 PRINT "A"', "50 INK 6", '60 PRINT "B"')),
   true_false("The top half and the bottom half of the astronaut can have different colours.", True, "True. They are different squares, so each one can have its own INK."),
   {"type": "fill", "ask": "Complete the program: a cyan top half and a yellow bottom half.", "code": L("10 INK [[5]]", "20 PRINT AT 10,15;[[u$]]", "30 INK [[6]]", "40 PRINT AT 11,15;[[d$]]"), "extra": ["n$", "0"],
    "explain": "Cyan is 5 and yellow is 6. u$ is the top half, and d$ is the bottom half, one row lower."},
   {"type": "code", "title": "Spot the bug: the ink comes too late",
    "html": "<p>The astronaut should be all <strong>yellow</strong>, but the top half is white. Fix the program so that both halves are yellow.</p>",
    "starter": L("5 PAPER 0", "7 INK 7", *big("i", ASTRONAUT, 152, 10, 15)[:7], "80 PRINT AT 10,15;u$", "85 INK 6", "90 PRINT AT 11,15;d$", *data(ASTRONAUT, 100)), "hint": "INK changes only what you print after it. Set INK 6 before line 80. You can change line 7, or add line 75.",
    "checks": [drawn(ASTRONAUT[:16], "The top half is yellow", "INK 6 must come before line 80.", (10, 15), 6), drawn(ASTRONAUT[16:], "The bottom half is yellow", "The bottom half should stay yellow.", (11, 15), 6), VALID],
    "solution": L("5 PAPER 0", "7 INK 6", *big("i", ASTRONAUT, 152, 10, 15)[:7], "80 PRINT AT 10,15;u$", "85 INK 6", "90 PRINT AT 11,15;d$", *data(ASTRONAUT, 100))},
   {"type": "code", "title": "Your turn: three to rescue",
    "html": "<p>The pictures are ready in <code>u$</code> and <code>d$</code>. Show three yellow astronauts in a row:</p><ol><li>Line 80 makes the ink <strong>yellow</strong> (6).</li><li>Line 90 starts a loop. The counter <code>c</code> goes from <strong>5</strong> to <strong>25</strong>, in steps of <strong>10</strong>.</li>"
            "<li>Line 100 shows <code>u$</code> at row <strong>10</strong>, column <code>c</code>.</li><li>Line 110 shows <code>d$</code> at row <strong>11</strong>, column <code>c</code>.</li><li>Line 120 ends the loop.</li></ol>",
    "starter": without(RESCUE, 80, 90, 100, 110, 120), "hint": "Line 90 is FOR c=5 TO 25 STEP 10. In lines 100 and 110, the column is the counter c.",
    "checks": [line(90, r"^FOR\s+c\s*=\s*5\s+TO\s+25\s+STEP\s+10\s*$", "Line 90 starts the loop", "Line 90 should be FOR c=5 TO 25 STEP 10.")]
              + [c for col in (5, 15, 25) for c in (drawn(ASTRONAUT[:16], f"A yellow top half at column {col}", "Line 80 should be INK 6, and line 100 should be PRINT AT 10,c;u$.", (10, col), 6), drawn(ASTRONAUT[16:], f"A yellow bottom half at column {col}", "Line 110 should be PRINT AT 11,c;d$, and line 120 should be NEXT c.", (11, col), 6))] + [VALID],
    "solution": RESCUE},
  ]},
 # ---------------------------------------------------------------- 8
 {"id": "section-4-quiz-and-project", "title": "Section 4 Quiz and Project",
  "summary": "Check what you know about pixels, binary, POKE USR and DATA, then show all four pictures of Star Rescue on one screen.",
  "steps": [
   quiz("What is a pixel?", ["One tiny dot on the screen", "One letter on the screen", "A row of the screen", "A colour number"], 2, "Letters and pictures are made of pixels. Each one is on or off."),
   quiz("What will this program show?", ["3", "11", "2", "192"], 0, "The last two places are worth 2 and 1. 2+1 is 3.", predict=True, code=L("10 PRINT BIN 00000011")),
   quiz("Which row is BIN 11000011?", ["##....##", "..####..", "####....", "#.#..#.#"], 3, "Each 1 is a pixel that is on. So the row has two on, four off, two on."),
   true_false('POKE USR "a"+7 sets the top row of picture a.', False, 'False. "a" is the top row, and "a"+7 is the bottom row.'),
   quiz("What does CHR$ 144 give you?", ["Picture a", "Picture u", "The number 144", "144 letters"], 1, "The pictures start at 144, which is picture a. Picture u is 164."),
   quiz("What will this program show?", ["9", "4", "5", "20"], 1, "The loop reads 4, then 5. After the loop, s is 4+5, which is 9.", predict=True, code=L("10 LET s=0", "20 FOR n=1 TO 2", "30 READ a", "40 LET s=s+a", "50 NEXT n", "60 PRINT s", "70 DATA 4,5")),
   quiz("How many numbers does a big picture with four squares need?", ["32", "8", "16", "4"], 3, "Each square has 8 rows, and 4 x 8 is 32."),
   true_false("One character square can have a red ink and a green ink at the same time.", False, "False. Each square has only one INK colour and one PAPER colour."),
   {"type": "fill", "ask": "Complete the loop. It fills the 8 rows of picture a.", "code": L("10 FOR n=[[0]] TO [[7]]", "20 [[READ]] b", '30 [[POKE]] USR "a"+n,b', "40 NEXT n"), "extra": ["8", "PRINT"],
    "explain": "The rows go from 0 to 7. READ takes the next number from DATA, and POKE USR puts it in the row."},
   {"type": "fill", "ask": "Complete the program. It shows the two halves of the ship, one above the other.", "code": L("10 LET u$=CHR$ 156[[+]]CHR$ 157", "20 LET d$=[[CHR$]] 158+CHR$ 159", "30 PRINT AT 8,4;u$", "40 PRINT AT [[9]],[[4]];d$"), "extra": ["8", ";"],
    "explain": "The + joins two squares. The bottom half is one row lower, in the same column."},
   {"type": "code", "project": True, "title": "Project: Meet the crew",
    "html": "<p>Show all four pictures of Star Rescue on one screen, in their colours and with their names. The numbers are ready in <code>DATA</code>, and so is the start of the second loop. You write twelve lines.</p><p><strong>Set the colours</strong></p><ul><li>Line 20 makes the edge <strong>black</strong> (0).</li>"
            "<li>Line 30 makes the paper <strong>black</strong> (0).</li><li>Line 40 <strong>clears the screen</strong>.</li></ul><p><strong>Load the pictures</strong></p><ul><li>Line 50 starts a loop. The counter <code>n</code> goes from <strong>0 to 127</strong>. That is 16 pictures, a to p.</li><li>Line 60 reads the next number into <code>b</code>.</li>"
            "<li>Line 70 puts <code>b</code> in USR <code>\"a\"+n</code>.</li><li>Line 80 ends the loop.</li></ul><p><strong>Show each picture</strong></p><p>Line 90 starts a loop with four turns. In each turn, <code>i</code> is the colour, <code>n$</code> the name, <code>r</code> the row and <code>k</code> the number of the first square.</p><ul>"
            "<li>Line 150 joins <code>CHR$ k</code> and <code>CHR$ (k+1)</code> in <code>u$</code>.</li><li>Line 170 joins <code>CHR$ k</code> and <code>CHR$ (k+1)</code> in <code>d$</code>. Line 160 has added 2 to <code>k</code>.</li><li>Line 180 shows <code>u$</code> at row <code>r</code>, column <strong>8</strong>.</li>"
            "<li>Line 190 shows <code>d$</code> at row <code>r+1</code>, column <strong>8</strong>.</li><li>Line 200 shows <code>n$</code> at row <code>r</code>, column <strong>12</strong>.</li></ul>",
    "image": img("meet-the-crew-plan"), "starter": without(CREW, 20, 30, 40, 50, 60, 70, 80, 150, 170, 180, 190, 200),
    "hint": "Type your lines anywhere. BASIC sorts them by number. Keep the brackets in CHR$ (k+1). The first loop is like the one for the big ship, but it goes to 127.",
    "checks": [colour("border", 0, "The edge is black", "Line 20 should be BORDER 0."), colour("paper", 0, "The whole screen is black", "Line 30 should be PAPER 0, and line 40 should be CLS."), line(50, r"^FOR\s+n\s*=\s*0\s+TO\s+127\s*$", "Line 50 starts the loop", "Line 50 should be FOR n=0 TO 127."),
               picture("a", GAME[:128], "All 16 pictures are loaded", "Lines 50 to 80 should read each number and POKE it.")]
              + [c for k, (name, ink) in enumerate((("meteor", 2), ("alien", 4), ("astronaut", 6), ("ship", 7))) for c in (
                  drawn(GAME[k * 32:k * 32 + 16], f"The top of the {name} is right", "Check line 150 and line 180.", (4 + k * 4, 8), ink), drawn(GAME[k * 32 + 16:k * 32 + 32], f"The bottom of the {name} is right", "Check line 170 and line 190.", (5 + k * 4, 8), ink))]
              + [at(4 + k * 4, 12, name, f"Shows {name}", "Line 200 should be PRINT AT r,12;n$.") for k, name in enumerate(("METEOR", "ALIEN", "ASTRONAUT", "YOUR SHIP"))] + [VALID],
    "solution": CREW},
  ]},
]

if __name__ == "__main__":
    save(4, lessons)
