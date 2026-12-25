"""Builds content/powerpoint-igcse/section-3.json (PowerPoint for IGCSE ICT, Section 3 Objects on a Slide). Run: python3 scripts/make_powerpoint_igcse_section3.py

Tasks are as in Section 1. Lines, arrows, callouts, the Format pane, the Symbol box and shading: see part 3 at the top of js/powerpoint-igcse.js.
All data and tasks are original. Approved cards, Remember sentences, exam task and plan: claude/powerpoint-igcse-section3-proposal.md.
Checked on 25 Dec 2026 against Microsoft support: Insert > Shapes > Lines, hold Shift for a straight line; Shape Format > Shape Outline > Weight and Arrows; Insert > Shapes > Callouts and the yellow handle; Insert > Symbol with Font, Subset
and Character code; Table > Layout > Merge Cells, and no merged cells for screen readers; right-click > View Alt Text; position from the top left corner; Lock aspect ratio. A callout's tip moves with its box (Microsoft community answer).
Not found on a Microsoft page, so in claude/powerpoint-igcse-checks-for-mark.md: alt text for a table by right-click, and the code 00B0 with "Unicode (hex)"."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_diagrams import ALT  # noqa: E402
from make_powerpoint_igcse_section1 import PC, lines  # noqa: E402
from make_powerpoint_igcse_section2 import same, saved, SAVE_IN  # noqa: E402
from make_powerpoint_section1 import chk, deck, first, slide  # noqa: E402

BASIC = "../powerpoint-course/"

# Key word cards and Remember boxes, as Mark approved them (25 Dec 2026)
T = {
    "Format pane": "The tools at the side of the window where you type an exact size and position.",
    "Lock aspect ratio": "A setting that keeps the proportions of an object. Type a new height, and the width changes too.",
    "Distorted": "Stretched or squashed, so that it looks wrong.",
    "Arrowhead": "The pointed end of an arrow. It shows which way to look.",
    "Horizontal line": "A straight line that goes from left to right.",
    "Vertical line": "A straight line that goes up and down.",
    "Callout": "A box of words with a tip that points at something. The exam calls it a call-out box.",
    "Yellow handle": "A small yellow dot on some shapes. On a callout, drag it to move the tip.",
    "Symbol": "A sign that is not a normal letter or number, such as \u00a9 or \u00b0.",
    "Subset": "A group of symbols in the Symbol box, such as Currency Symbols.",
    "Character code": "The code of a symbol. For example, \u00b0 is 00B0.",
    "Cell shading": "The colour behind the words in a cell.",
    "Vertical alignment": "Where the words sit in a cell: top, middle or bottom.",
    "Merge cells": "To join two or more cells to make one bigger cell.",
    "Off the slide": "Past the edge of the slide. This part does not show in the slide show or on paper.",
    "Alt Text pane": "The box where you type alt text. Right-click an object and choose View Alt Text.",
}
REM = {
    1: ["Type the exact size and position.", "Keep Lock aspect ratio on for pictures, so that they are not distorted."],
    2: ["Hold Shift while you draw to keep a line straight.", "The arrowhead goes next to the thing you are pointing at."],
    3: ["Put the callout box in its place first.", "Then drag the yellow handle, so that the tip points at the right thing."],
    4: ["Choose Insert, then Symbol.", "Do not use a letter that only looks like the symbol."],
    5: ["Count the rows and columns before you insert a table.", "Then check every cell against the data you were given."],
    6: ["Look at every slide.", "Nothing covers words, nothing is off the slide, and every object that gives information has alt text."],
}

# "In PowerPoint" and "Exam tip" boxes
PLACE = {"path": "Picture Format (or Shape Format) > Size: the small arrow in the corner", "note": "This opens the Format pane. <strong>Size</strong> has Height, Width and <strong>Lock aspect ratio</strong>. <strong>Position</strong> is under it. If a list there says <strong>From</strong>, keep <strong>Top Left Corner</strong>. "
         "On the slides here, the button <strong>Size &amp; Position</strong> opens the pane."}
LINES = {"path": "Insert > Shapes > Lines", "note": "Choose <strong>Line</strong> or <strong>Arrow</strong>, then drag on the slide. Hold <kbd>Shift</kbd> to keep it straight. On the slides here, a new line comes in the middle, and you drag its ends or type its size."}
OUTLINE = {"path": "Shape Format > Shape Outline", "note": "Choose a colour, then <strong>Weight</strong> for the thickness. <strong>Arrows</strong> puts an arrowhead at the start, at the end or at both ends. On the slides here, <strong>Arrows</strong> has its own button."}
CALL = {"path": "Insert > Shapes > Callouts", "note": "Rest the mouse on a shape to see its name. PowerPoint calls the rectangular one <strong>Speech Bubble: Rectangle</strong>. Then drag on the slide and type the words."}
SYMBOL = {"path": "Insert > Symbol", "note": "Click in the words first. Set <strong>Font</strong> to <strong>(normal text)</strong>, choose a <strong>Subset</strong>, click the symbol, then <strong>Insert</strong> and <strong>Close</strong>."}
CODE = {"path": "Insert > Symbol > Character code", "note": "Choose <strong>Unicode (hex)</strong> in the list beside the code, then type the code."}
TABLE = {"path": "Insert > Table", "note": "Drag over the squares until you have the right size. Then type the words, and press <kbd>Tab</kbd> to go to the next cell."}
CELLS = {"path": "Table Design > Shading, and Table Layout > Alignment", "note": "Select the cells first: <strong>Table Layout</strong> &gt; <strong>Select</strong>. If the words are hard to read on the new colour, change the font colour on the <strong>Home</strong> tab. "
         "The slides here do that for you."}
MERGE = {"path": "Table Layout > Merge Cells", "note": "Select the cells first, then click <strong>Merge Cells</strong>. Do it only when a task asks for it. Microsoft advises no merged cells, because a screen reader can lose its place in the table. The slides here cannot merge cells. You can try it in the practice task in the notes."}
ALTP = {"path": "Right-click the object > View Alt Text", "note": "Type one or two sentences. For a line that is only there to look nice, tick <strong>Mark as decorative</strong>."}
TIP_TYPE = {"exam": True, "title": "Exam tip: check both numbers", "note": "If the task gives a height <strong>and</strong> a width, type both and look at them again. With Lock aspect ratio on, the second number can change the first one."}
TIP_MASTER = {"exam": True, "title": "Exam tip: slide or master slide?", "note": "Exam papers often ask for the line on the <strong>master slide</strong>. Then it must be on every slide. Read the task carefully before you draw."}
TIP_CALL = {"exam": True, "title": "Exam tip: call-out box", "note": "The exam can say <strong>call-out box</strong>. A plain rectangle with a line is not the same thing."}
TIP_EXACT = {"exam": True, "title": "Exam tip: copy every sign", "note": "Look at the question paper again after you type. A letter o in place of \u00b0 is a typing mistake."}
TIP_DATA = {"exam": True, "title": "Exam tip: 100% accurate", "note": "Put your finger on the paper and check one cell at a time. One wrong price or one wrong letter can lose the mark."}
TIP_LOOK = {"exam": True, "title": "Exam tip: overlap", "note": "Mark schemes often say that a line, a picture or a chart must not cover anything. Look at every slide before you save."}
TIP_END = {"exam": True, "title": "Exam tip", "note": "Type the numbers, do not guess with the mouse. Then look at the whole slide once more. One object on top of a word can lose the mark."}   # approved words


def term(word):
    return {"word": word, "say": T[word]}


def img(name):
    return {"src": f"powerpoint-igcse/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def only(title, *pics):   # a Title Only slide with objects
    return {"layout": "only", "title": title, "pics": list(pics)}


def pic(name, x, y, w, h, alt="", **kw):
    return {"pic": name, "x": x, "y": y, "w": w, "h": h, "alt": alt, **kw}


def shape(kind, n, x, y, w, h, text="", fill="", line="deep", **kw):
    return {"shape": kind, "id": n, "x": x, "y": y, "w": w, "h": h, "text": text, "fill": fill, "line": line, **kw}


def words(n, x, y, w, text, **kw):   # a text box
    return {"shape": "text", "id": n, "x": x, "y": y, "w": w, "text": text, **kw}


def table(n, rows, x, y, w, **kw):
    return {"table": rows, "id": n, "x": x, "y": y, "w": w, **kw}


def exact(label, n, of, **kw):
    return chk("exact", label, "It {got}.", slide=n, of=of, **kw)


def points(label, n, of, **kw):
    return chk("points", label, "It {got}.", slide=n, of=of, **kw)


def symbols_right(*slides):
    return {**same(*slides), "label": "The words and the symbols are exact", "fail": "{got}."}


TIDY = chk("tidy", "Nothing covers words, and nothing is off the slide", "{got}.")
LINE_ANY = {"kind": ["line", "arrow"]}
SIZE = ["exact"]
DRAW = ["exact", "shape", "outline", "arrows"]

# Decks (all made up)
AQUA = first("City Aquarium", "A visit under the sea")
PENGUIN_ALT, OCTO_ALT = "A penguin with a red scarf on the ice", "An orange octopus with eight arms"
CAMP = first("Pine Hill Campsite", "Your first day")
ZOO = first("Meadow Zoo", "A guide for children")
CAFE = [first("Platform 2 Cafe", "At the station"), slide("Good to know", "The soup is served at 65 C", "Hot drinks cost 2", "Photos Platform 2 Cafe")]
CAFE_DONE = [CAFE[0], slide("Good to know", "The soup is served at 65 \u00b0C", "Hot drinks cost \u20ac2", "Photos \u00a9 Platform 2 Cafe")]
PLANTS = first("Greenhouse Plant Sale", "On Saturday at 10")
PRICES = [["Plant", "Pot size", "Price"], ["Basil", "Small", "\u20ac2"], ["Tomato", "Large", "\u20ac4"], ["Mint", "Small", "\u20ac3"]]
FIRSTAID = first("First Aid Club", "Learn to help")
SHELL = [first("Shell Bay Rock Pool Day", "Come and see what lives by the sea"), slide("When to come"), only("Meet the octopus", pic("octopus", 12, 5.5, 17, 6)),
         slide("Good to know", "The water is about 15 C", "A ticket for a child is 3", "Photos Shell Bay Club"), {**slide("What to bring", "Old shoes that can get wet", "A sun hat", "Drinking water"), "pics": [pic("sun", 31, 11, 5, 5)]}]   # the exam task, as Mark approved it
TIDE = [["Day", "Low tide", "Start"], ["Friday", "10:15", "09:30"], ["Saturday", "11:05", "10:20"], ["Sunday", "11:55", "11:10"]]
SHELL_DONE = [SHELL[0], SHELL[1], SHELL[2], slide("Good to know", "The water is about 15 \u00b0C", "A ticket for a child is \u20ac3", "Photos \u00a9 Shell Bay Club"), SHELL[4]]
HEAD, ARM = [0.3, 0.08, 0.7, 0.58], [0.6, 0.55, 1, 1]   # the parts of the octopus picture with its head and with its arms on the right


def rows(t):
    return " / ".join(" | ".join(r) for r in t)


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    peng = lambda **kw: only("Meet the penguins", {**pic("penguin", 20, 6, 6, 8, PENGUIN_ALT), **kw})   # noqa: E731
    out.append({
        "id": "exact-size-and-position", "title": "Exact Size and Position",
        "summary": "Type the height, width and position of a picture or a shape, and keep its proportions.",
        "steps": [
            {"type": "learn", "title": "Type it, do not guess",
             "html": "<p>A task can say: make the picture 8 cm high and put it 3 cm from the left. You cannot do that with the mouse, because your hand is not exact.</p><p>So you type the numbers.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the penguin. Then click <strong>Size &amp; Position</strong>.</li><li>In <strong>Horizontal position</strong>, type <strong>3</strong> and press <kbd>Enter</kbd>.</li><li>In <strong>Vertical position</strong>, type <strong>6.5</strong> and press <kbd>Enter</kbd>.</li></ol>",
             "terms": [term("Format pane")], "image": img("format-pane"), "deck": deck(peng(), tools=SIZE, at=1),
             "after": f"<p>The two positions are measured from the <strong>top left corner of the slide</strong> to the top left corner of the object. You can read more about moving pictures in <a href=\"{BASIC}resize-from-a-corner.html\">PowerPoint Basic</a>.</p>",
             "powerpoint": PLACE, "cheat": [{"code": "Size (small arrow)", "say": "Open the Format pane for size and position"}, {"code": "Horizontal position", "say": "How far from the left"}, {"code": "Vertical position", "say": "How far from the top"}]},
            {"type": "quiz", "ask": "A picture is 5 cm from the left and 12 cm from the top. You must move it up by 2 cm. What do you type?",
             "options": ["Vertical position: 10", "Vertical position: 14", "Horizontal position: 3", "Horizontal position: 7"],
             "answer": 0, "explain": "Up means closer to the top, so the vertical position gets smaller: 12 - 2 = 10."},
            {"type": "learn", "title": "Keep the proportions",
             "html": "<p>What happens to the width when you type a new height? That depends on one small box.</p><!--term--><p>With the lock off, only one side changes. Then a picture can look wrong.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the penguin and open <strong>Size &amp; Position</strong>.</li><li>Type the height <strong>10</strong>. The width changes too.</li><li>Take the tick away from <strong>Lock aspect ratio</strong>. Type the width <strong>14</strong>. Poor penguin!</li><li>Click <strong>Reset Picture &amp; Size</strong>.</li></ol>",
             "terms": [term("Lock aspect ratio"), term("Distorted")], "image": img("lock-aspect-ratio"), "deck": deck(peng(x=4, y=6), tools=SIZE, at=1),
             "after": "<p>The lock is on for a new picture and off for a new shape. A rectangle can have any proportions, so there the lock is not a problem.</p>",
             "cheat": [{"code": "Lock aspect ratio", "say": "Height and width change together"}, {"code": "Reset Picture & Size", "say": "Bring back the first size and shape"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "This penguin is 8 cm high and 6 cm wide. Lock aspect ratio is on. Ravi types the height 4. How wide is the penguin now?",
             "deck": deck(peng()), "options": ["3 cm", "6 cm", "4 cm", "2 cm"],
             "answer": 0, "explain": "The height is now half of what it was, so the width is half too: 6 / 2 = 3."},
            {"type": "fill", "ask": "Complete the sentences about size and position.",
             "code": ["Keep Lock aspect ratio [[on]]", "for pictures.", "The horizontal position is", "from the [[left]].", "The vertical position is", "from the [[top]]."],
             "extra": ["off", "right"], "explain": "Both positions start at the top left corner of the slide."},
            {"type": "code", "title": "Find the mistake: a very wide penguin",
             "html": "<p>The task was: penguin <strong>9 cm high</strong>, <strong>not distorted</strong>, <strong>3 cm</strong> from the left and <strong>6 cm</strong> from the top. Someone typed a width with the lock off.</p><p>Put it right.</p>",
             "deck": deck(AQUA, peng(x=3, y=6, w=15, h=9, lk=False), tools=SIZE, at=2), "powerpoint": TIP_TYPE,
             "hint": "Click the penguin, then Reset Picture & Size. Open Size & Position and tick Lock aspect ratio. Type the height 9. Then type both positions.",
             "checks": [exact("The penguin is 9 cm high and not distorted", 2, {"pic": "penguin"}, h=9, whole=True), exact("It is 3 cm from the left and 6 cm from the top", 2, {"pic": "penguin"}, x=3, y=6), TIDY],
             "solution": lines([AQUA, only("Meet the penguins")], "[Picture Penguin, slide 2: Reset, 6.75 cm wide, 3 cm from the left, 6 cm from the top]")},
            {"type": "code", "title": "Your turn: a picture and a shape",
             "html": "<ol><li>Octopus: <strong>9.6 cm high</strong>, not distorted, <strong>19 cm</strong> from the left, <strong>6 cm</strong> from the top.</li><li>Rectangle: <strong>4 cm high</strong> and <strong>13 cm wide</strong>, <strong>3 cm</strong> from the left, <strong>8.8 cm</strong> from the top.</li>"
                     "<li>Save the file as <strong>aquarium</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(AQUA, only("Feeding time", pic("octopus", 8, 9, 5, 4, OCTO_ALT), shape("rect", 1, 15, 6, 7, 7, "Come to the big tank at 2 pm", "paleblue", ts=20, tc="black")), tools=SIZE, save=SAVE_IN, at=2),
             "hint": "Click the octopus and open Size & Position. With the lock on, the width follows the height. Then click the rectangle: its lock is off, so type the height and the width.",
             "checks": [exact("The octopus is 9.6 cm high and not distorted", 2, {"pic": "octopus"}, h=9.6, whole=True), exact("The octopus is in its place", 2, {"pic": "octopus"}, x=19, y=6), exact("The rectangle is 4 cm high and 13 cm wide", 2, {"kind": "rect"}, h=4, w=13), exact("The rectangle is in its place", 2, {"kind": "rect"}, x=3, y=8.8), TIDY, saved("aquarium")],
             "solution": lines([AQUA, only("Feeding time")], "[Picture Octopus, slide 2: 12 cm wide, 19 cm from the left, 6 cm from the top]", "[Shape Rectangle 1, slide 2: 4 cm high, 13 cm wide, 3 cm from the left, 8.8 cm from the top]", "[Save as aquarium in Paper 2]")},
        ]})

    # ---------- Lesson 2 ----------
    tent = shape("tri", 1, 21, 7, 9, 7.5, "Tent", "orange", ts=18, tc="black")
    label = words(2, 3, 10.2, 5, "Your tent", ts=24)
    out.append({
        "id": "lines-and-arrows", "title": "Lines and Arrows: Weight and Colour",
        "summary": "Draw straight lines and arrows, set their colour and weight, and put the arrowhead at the right end.",
        "steps": [
            {"type": "learn", "title": "Lines that help people look",
             "html": "<p>A line can divide a slide into parts, or it can go under a heading.</p><!--term--><!--term--><p>An arrow takes the eyes from a word to the thing that it is about.</p><!--term-->",
             "terms": [term("Horizontal line"), term("Vertical line"), term("Arrowhead")], "image": img("lines-and-arrows"),
             "after": "<p>A <strong>straight</strong> horizontal line has a height of 0 cm in the Format pane. A straight vertical line has a width of 0 cm. That is an easy way to check it.</p>",
             "powerpoint": LINES, "cheat": [{"code": "Insert > Shapes > Lines", "say": "Draw a line or an arrow"}, {"code": "Shift while you draw", "say": "Keep the line straight"}]},
            {"type": "quiz", "ask": "A line is 12 cm wide and 1 cm high in the Format pane. What does that tell you?",
             "options": ["The line is not straight", "The line is 1 cm thick", "The line is vertical", "The line has two arrowheads"],
             "answer": 0, "explain": "A straight horizontal line is 0 cm high. This one goes up or down by 1 cm. Its thickness is called weight, and that is in points."},
            {"type": "learn", "title": "Colour, weight and arrowhead",
             "html": "<p>Try it:</p><ol><li>Click <strong>Shapes</strong>, then <strong>Arrow</strong>. Drag it between the words and the tent.</li><li>Drag one end to make it longer. Hold <kbd>Shift</kbd> to keep it straight.</li><li>Click <strong>Shape Outline</strong>. Choose <strong>Dark Red</strong>. Open it again and choose <strong>4.5 pt</strong>.</li>"
                     "<li>Click <strong>Arrows</strong> and move the arrowhead to the other end. Then click <strong>Undo</strong>.</li></ol>",
             "deck": deck(only("Where you sleep", tent, label), tools=DRAW, shapes=["line", "arrow"], at=1),
             "after": "<p>Does an arrow point the wrong way? Use <strong>Arrows</strong>, or <strong>Flip</strong> it. In PowerPoint, Flip is in <strong>Shape Format</strong> &gt; <strong>Rotate</strong>. On a phone you have no <kbd>Shift</kbd> key, but here a line that is nearly straight becomes straight by itself.</p>",
             "powerpoint": OUTLINE, "cheat": [{"code": "Shape Outline > Weight", "say": "How thick the line is, in points (pt)"}, {"code": "Shape Outline > Arrows", "say": "Choose the end with the arrowhead"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "Eva clicks this arrow and chooses Flip Horizontal. Where is the arrowhead now?",
             "deck": deck(only("Where you sleep", tent, label, shape("arrow", 3, 9, 10.8, 13, 0, line="darkred", wt=4.5))),
             "options": ["Next to the words", "Next to the tent", "At both ends", "In the middle"],
             "answer": 0, "explain": "Flip Horizontal swaps left and right. The arrowhead was on the right, so now it is on the left, next to the words."},
            {"type": "fill", "ask": "Complete the sentences about lines and arrows.",
             "code": ["Hold [[Shift]] to draw", "a straight line.", "The thickness of a line", "is its [[weight]].", "Put the [[arrowhead]]", "next to the real thing."],
             "extra": ["Enter", "height"], "explain": "The start of the arrow is next to the words. The arrowhead shows where to look."},
            {"type": "code", "title": "Find the mistake: look at the label?",
             "html": "<p>This arrow should show new guests which shape on the map is their tent. But it points at the <strong>words</strong>, not at the tent.</p><p>Turn the arrow round. Do not change its size, colour or place.</p>",
             "deck": deck(CAMP, only("Where you sleep", tent, label, shape("arrow", 3, 9, 10.8, 13, 0, line="darkred", wt=4.5, fx=True)), tools=DRAW, shapes=["line", "arrow"], at=2),
             "hint": "Click the arrow. Then click Flip and choose Flip Horizontal, or click Arrows and choose the other end.",
             "checks": [points("The arrowhead is at the tent", 2, {"kind": "arrow"}, to={"kind": "tri"}), exact("The arrow is still 13 cm wide, dark red and in its place", 2, {"kind": "arrow"}, w=13, h=0, x=9, y=10.8, line="darkred", wt=4.5)],
             "solution": lines([CAMP, only("Where you sleep")], "[Shape Arrow 3, slide 2: Flip Horizontal]")},
            {"type": "code", "title": "Your turn: a line and an arrow",
             "html": "<p>Work on slide 2.</p><ol><li>Draw a <strong>horizontal line</strong> under the heading: <strong>blue</strong>, <strong>3 pt</strong>, <strong>29.21 cm</strong> wide, <strong>2.33 cm</strong> from the left, <strong>4.85 cm</strong> from the top.</li>"
                     "<li>Draw a <strong>dark red</strong> arrow, <strong>4.5 pt</strong>, from the words <strong>Drinking water</strong> to the tap. Keep it straight.</li><li>Save the file as <strong>campsite</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(CAMP, only("Find the water", pic("tap", 21, 7, 8, 8, "A silver tap with a drop of water"), words(1, 3, 10.4, 7.5, "Drinking water", ts=24)), tools=DRAW, shapes=["line", "arrow"], save=SAVE_IN, at=2), "powerpoint": TIP_MASTER,
             "hint": "For the line, click Shapes, then Line. Open Size & Position and type the numbers: the height is 0. For the arrow, drag its ends. The arrowhead must be on the tap.",
             "checks": [exact("The line is 29.21 cm wide, under the heading", 2, LINE_ANY, w=29.21, h=0, x=2.33, y=4.85), exact("The line is blue and 3 pt", 2, LINE_ANY, line="blue", wt=3), points("The arrow goes from the words to the tap", 2, LINE_ANY, to={"pic": "tap"}, from_={"kind": "text"}),
                        exact("The arrow is straight, dark red and 4.5 pt", 2, LINE_ANY, line="darkred", wt=4.5, straight=True), TIDY, saved("campsite")],
             "solution": lines([CAMP, only("Find the water")], "[Insert Line on slide 2]", "[Shape Line 2, slide 2: Outline Blue, Weight 3 pt, 29.21 cm wide, 2.33 cm from the left, 4.85 cm from the top]", "[Insert Arrow on slide 2]",
                               "[Shape Arrow 3, slide 2: Outline Dark Red, Weight 4.5 pt, 11 cm wide, 11 cm from the left, 11.1 cm from the top]", "[Save as campsite in Paper 2]")},
        ]})

    # ---------- Lesson 3 ----------
    gir, tree = pic("giraffe", 14, 7, 6.4, 9.6, "A tall giraffe on the grass"), pic("tree", 24, 8, 6.86, 8, "A green tree")
    CTOOLS = ["exact", "shape", "fill", "outline", "look"]
    CSHAPES = ["crect", "cround", "coval", "rect"]
    out.append({
        "id": "callout-boxes", "title": "Callout Boxes",
        "summary": "Add a box of words that points at something, and move its tip to the right place.",
        "steps": [
            {"type": "learn", "title": "Words that point",
             "html": "<p>A label beside a picture does not always show which part it is about. A callout does both jobs: it has the words, and it points.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Shapes</strong>, then <strong>Rectangular Callout</strong>.</li><li>Type <strong>Hello!</strong> and press <kbd>Esc</kbd>.</li><li>Drag the box to a free place beside the giraffe.</li></ol>",
             "terms": [term("Callout")], "deck": deck(only("Meet the giraffe", gir), tools=CTOOLS, shapes=CSHAPES[:3], at=1),
             "after": "<p>Look at the tip. It went with the box, so it does not point at the giraffe yet. You put that right in a moment.</p>",
             "powerpoint": CALL, "cheat": [{"code": "Insert > Shapes > Callouts", "say": "A box of words with a tip"}]},
            {"type": "learn", "title": "Move only the tip",
             "html": "<p>Click a callout and look for a yellow dot at its tip.</p><!--term-->"
                     "<p>Try it: click the callout. Then drag the yellow handle to the head of the giraffe. On a keyboard, press <kbd>Tab</kbd> until the yellow handle is selected, and use the arrow keys.</p>",
             "terms": [term("Yellow handle")], "image": img("callout-box-then-tip"),
             "deck": deck(only("Meet the giraffe", gir, shape("crect", 1, 2.5, 6, 9, 3, "I eat leaves", "paleyellow", ts=20, tc="black")), tools=CTOOLS, shapes=CSHAPES[:3], at=1),
             "after": "<p>White words on pale yellow are hard to read, so the words here are black. When you choose a pale fill, change the colour of the words too: <strong>Text</strong> &gt; <strong>Black</strong>. In PowerPoint, use <strong>Home</strong> &gt; <strong>Font Color</strong>.</p>",
             "cheat": [{"code": "Yellow handle", "say": "Drag it to move the tip of a callout"}], "remember": REM[3]},
            {"type": "quiz", "ask": "Why do you put the box in its place before you move the tip?",
             "options": ["The tip moves when the box moves", "The box loses its words", "The yellow handle goes away", "The box gets another colour"],
             "answer": 0, "explain": "If you move the tip first and then the box, the tip points at the wrong place again."},
            {"type": "quiz", "title": "Predict the result", "ask": "The tip of this callout is on the head of the giraffe. Ben drags the box 10 cm to the right. Where does the tip point then?",
             "deck": deck(only("Meet the giraffe", gir, tree, shape("crect", 1, 2.5, 6, 9, 3, "I eat leaves", "paleyellow", ts=20, tc="black", tx=1.45, ty=0.85))),
             "options": ["At the tree", "At the head of the giraffe", "At the title", "At the feet of the giraffe"],
             "answer": 0, "explain": "The tip moves 10 cm to the right too. It leaves the giraffe and lands on the tree."},
            {"type": "fill", "ask": "Complete the sentences about callouts.",
             "code": ["First move the [[box]].", "Then drag the [[yellow]]", "handle.", "The [[tip]] must be on", "the right thing."],
             "extra": ["title", "white"], "explain": "The exam calls it a call-out box."},
            {"type": "code", "title": "Find the mistake: a talking tree",
             "html": "<p>The words are about the <strong>giraffe</strong>, but the tip points at the <strong>tree</strong>.</p><p>Make the tip point at the giraffe. Leave the box where it is.</p>",
             "deck": deck(ZOO, only("Who is it?", gir, tree, shape("crect", 1, 2.5, 6, 10, 3.2, "I am the tallest animal here", "paleyellow", ts=20, tc="black", tx=2.5, ty=1.6)), tools=CTOOLS, shapes=CSHAPES[:3], at=2), "powerpoint": TIP_CALL,
             "hint": "Click the callout. Drag only the yellow handle, from the tree to the giraffe.",
             "checks": [points("The tip points at the giraffe", 2, {"kind": "crect"}, to={"pic": "giraffe"}), exact("The box is still in its place", 2, {"kind": "crect"}, says="I am the tallest animal here", x=2.5, y=6, w=10, h=3.2), TIDY],
             "solution": lines([ZOO, only("Who is it?")], "[Shape Rectangular Callout 1, slide 2: Tip 15.5 cm from the left and 9 cm from the top]")},
            {"type": "code", "title": "Your turn: the owl says hello",
             "html": "<p>Work on slide 2.</p><ol><li>Add a <strong>rounded callout</strong> with the words <strong>I can see you at night</strong>.</li><li>Fill: <strong>pale blue</strong>. The words must be easy to read.</li><li>Size: <strong>3.5 cm</strong> high and <strong>11 cm</strong> wide. Place: <strong>2.5 cm</strong> from the left, <strong>6 cm</strong> from the top.</li>"
                     "<li>The tip points at the <strong>owl</strong>.</li><li>Save the file as <strong>zoo-guide</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(ZOO, only("After dark", pic("owl", 16, 7, 15, 10, "An owl on a branch at night")), tools=CTOOLS, shapes=CSHAPES, save=SAVE_IN, at=2),
             "hint": "Click Shapes, then Rounded Callout. Type the words. Choose Shape Fill, then Text > Black. Type the size and the place in Size & Position. Move the tip last.",
             "checks": [exact("A rounded callout says: I can see you at night", 2, {"kind": "cround"}, says="I can see you at night"), exact("The box has the right size and place", 2, {"kind": "cround"}, h=3.5, w=11, x=2.5, y=6), exact("The fill is pale blue", 2, {"kind": "cround"}, fill="paleblue"),
                        chk("shape", "The words are easy to read", "The callout {got}. Choose Black in the Text list.", slide=2, of={"kind": "cround"}, contrast=4.5, fits=True), points("The tip points at the owl", 2, {"kind": "cround"}, to={"pic": "owl"}, part=[0.25, 0.1, 0.75, 0.9]), TIDY, saved("zoo-guide")],
             "solution": lines([ZOO, only("After dark")], "[Insert Rounded Callout on slide 2: I can see you at night]", "[Shape Rounded Callout 1, slide 2: Fill Pale Blue, Text Black, 3.5 cm high, 11 cm wide, 2.5 cm from the left, 6 cm from the top, Tip 22 cm from the left and 10 cm from the top]", "[Save as zoo-guide in Paper 2]")},
        ]})

    # ---------- Lesson 4 ----------
    STOOLS = ["symbol"]
    out.append({
        "id": "symbols", "title": "Symbols",
        "summary": "Put signs such as \u00b0, \u20ac and \u00a9 in your text, even when they are not on your keyboard.",
        "steps": [
            {"type": "learn", "title": "Signs that are not on the keyboard",
             "html": "<p>How do you type 65 degrees? There is no key for the small circle on most keyboards.</p><!--term--><p>PowerPoint has a box with all of them.</p>"
                     "<p>Try it:</p><ol><li>Click in the line about the soup, just before the <strong>C</strong>.</li><li>Click <strong>Symbol</strong>. Choose <strong>\u00b0</strong>, then click <strong>Insert</strong>.</li><li>Click <strong>Close</strong>.</li></ol>",
             "terms": [term("Symbol")], "image": img("symbol-box"), "deck": deck(*CAFE, tools=STOOLS, at=2),
             "after": "<p>The symbol goes in at the <strong>cursor</strong>. So click in the right place before you open the box.</p>", "powerpoint": SYMBOL,
             "cheat": [{"code": "Insert > Symbol", "say": "Put in a sign such as \u00a9 or \u00b0"}]},
            {"type": "learn", "title": "Find a symbol fast",
             "html": "<p>There are thousands of symbols, so they are in groups.</p><!--term--><p>Do you know its code? Then you can type that.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click just before the <strong>2</strong> in the line about hot drinks, and open <strong>Symbol</strong>.</li><li>Choose the subset <strong>Currency Symbols</strong> and insert <strong>\u20ac</strong>.</li><li>Now click after <strong>Photos</strong>. Open <strong>Symbol</strong>, type the code <strong>00A9</strong> and click <strong>Insert</strong>.</li></ol>",
             "terms": [term("Subset"), term("Character code")], "deck": deck(*CAFE, tools=STOOLS, at=2),
             "after": "<p>Check the spaces. It is <strong>\u20ac2</strong> with no space, <strong>65 \u00b0C</strong> with a space before the sign, and <strong>\u00a9 Platform 2 Cafe</strong> with a space after it.</p>", "powerpoint": CODE,
             "cheat": [{"code": "00B0", "say": "\u00b0 degree sign"}, {"code": "20AC", "say": "\u20ac euro sign"}, {"code": "00A9", "say": "\u00a9 copyright sign"}], "remember": REM[4]},
            {"type": "quiz", "ask": "Which of these has the real degree sign?",
             "options": ["20 \u00b0C", "20 oC", "20 0C", "20 OC"],
             "answer": 0, "explain": "The other three use a small letter o, a zero and a capital letter O. They only look like the sign."},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is at the end of the line Hot drinks cost 2. Aisha inserts \u20ac. What does the line say now?",
             "deck": deck(CAFE[1]), "options": ["Hot drinks cost 2\u20ac", "Hot drinks cost \u20ac2", "\u20acHot drinks cost 2", "Hot drinks cost \u20ac"],
             "answer": 0, "explain": "The symbol goes in where the cursor is. For \u20ac2, the cursor must be before the 2."},
            {"type": "fill", "ask": "Complete the sentences about symbols.",
             "code": ["Choose [[Insert]], then", "Symbol.", "The sign goes in at", "the [[cursor]].", "00B0 is the character", "[[code]] of the degree sign."],
             "extra": ["Design", "title"], "explain": "Click in the right place first, then open the Symbol box."},
            {"type": "code", "title": "Find the mistake: 20 oC",
             "html": "<p>Someone could not find the degree sign, so they typed a small letter <strong>o</strong>. Find it and put the real symbol there.</p><p>All the other words are right.</p>",
             "deck": deck(CAFE[0], slide("A cool place", "The room is kept at 20 oC", "The ice cream is at -15 \u00b0C", "Come in and cool down"), tools=STOOLS, at=2), "powerpoint": TIP_EXACT,
             "hint": "Look at line 1. Delete the small o. Keep the cursor there, open Symbol and insert \u00b0.",
             "checks": [symbols_right(CAFE[0], slide("A cool place", "The room is kept at 20 \u00b0C", "The ice cream is at -15 \u00b0C", "Come in and cool down"))],
             "solution": lines([CAFE[0], slide("A cool place", "The room is kept at 20 \u00b0C", "The ice cream is at -15 \u00b0C", "Come in and cool down")], "[Symbol \u00b0 (00B0), slide 2]")},
            {"type": "code", "title": "Your turn: three symbols",
             "html": "<p>Change slide 2, so that the three lines say exactly this:</p><ul><li><strong>The soup is served at 65 \u00b0C</strong></li><li><strong>Hot drinks cost \u20ac2</strong></li><li><strong>Photos \u00a9 Platform 2 Cafe</strong></li></ul>"
                     "<p>Then save the file as <strong>cafe</strong> in the <strong>Paper 2</strong> folder.</p>",
             "deck": deck(*CAFE, tools=STOOLS, save=SAVE_IN, at=2),
             "hint": "Click just before the C, before the 2 and before Platform. Insert the symbol each time. After \u00a9 you need one space.",
             "checks": [symbols_right(*CAFE_DONE), saved("cafe")],
             "solution": lines(CAFE_DONE, "[Symbol \u00b0 (00B0), slide 2]", "[Symbol \u20ac (20AC), slide 2]", "[Symbol \u00a9 (00A9), slide 2]", "[Save as cafe in Paper 2]")},
        ]})

    # ---------- Lesson 5 ----------
    TT = ["table", "rows", "cells", "talign", "tstyle", "exact", "symbol", "tshade", "tvalign"]
    data = "<table class=\"lesson-table\"><thead><tr>" + "".join(f"<th scope=\"col\">{x}</th>" for x in PRICES[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in PRICES[1:]) + "</tbody></table>"
    FULL = lambda n=1, **kw: table(n, PRICES, 5, 6, 24, rh=2, ts=20, **kw)   # noqa: E731
    WRONG = [["Plant", "Pot size", "Price"], ["Basil", "Small", "\u20ac4"], ["Tomato", "Large", "\u20ac2"], ["Mynt", "Small", "\u20ac3"]]
    out.append({
        "id": "tables-from-given-data", "title": "Tables from Given Data",
        "summary": "Turn the data on a question paper into a table, with the right size, shading and alignment.",
        "steps": [
            {"type": "learn", "title": "Count, insert, fill in, check",
             "html": "<p>A task gives you data on paper. You make a table with exactly the same words.</p><p>Count first. The headings are a row too.</p><p>Try it with this data:</p>" + data
                     + "<ol><li>Click <strong>Table</strong> and choose 3 columns and 4 rows.</li><li>Type the first two rows. Press <kbd>Tab</kbd> to go to the next cell. For \u20ac, use <strong>Symbol</strong>.</li></ol>",
             "image": img("from-data-to-table"), "deck": deck(slide("What we sell"), tools=TT[:5] + ["symbol"], at=1),
             "after": f"<p>New to tables? See <a href=\"{BASIC}insert-a-table.html\">PowerPoint Basic</a>.</p>", "powerpoint": TABLE,
             "cheat": [{"code": "Insert > Table", "say": "Choose the number of columns and rows"}, {"code": "Tab", "say": "Go to the next cell"}], "remember": REM[5]},
            {"type": "quiz", "ask": "The data on paper has three headings and five animals under them. How big is your table?",
             "options": ["3 columns and 6 rows", "3 columns and 5 rows", "5 columns and 3 rows", "6 columns and 5 rows"],
             "answer": 0, "explain": "Five animals are five rows, and the headings need one more row: 5 + 1 = 6."},
            {"type": "learn", "title": "Colour and alignment",
             "html": "<p>A task can ask for a colour in some cells.</p><!--term--><p>It can also say where the words go in tall rows.</p><!--term--><p>Try it:</p>"
                     "<ol><li>Click in the row <strong>Mint</strong>. Choose <strong>Select</strong> &gt; <strong>Select Row</strong>, then <strong>Shading</strong> &gt; <strong>Pale Yellow</strong>.</li><li>Choose <strong>Select</strong> &gt; <strong>Select Table</strong>, then <strong>Align Middle</strong>.</li><li>Click in the column <strong>Price</strong>, then click <strong>Center</strong>.</li></ol>",
             "terms": [term("Cell shading"), term("Vertical alignment")], "deck": deck(only("What we sell", FULL()), tools=TT, at=1),
             "after": "<p>Left, center and right are the <strong>horizontal</strong> alignment. Top, middle and bottom are the <strong>vertical</strong> alignment.</p>", "powerpoint": CELLS,
             "cheat": [{"code": "Table Layout > Select", "say": "Select a row, a column or the whole table"}, {"code": "Table Design > Shading", "say": "The colour behind the words"}, {"code": "Align Top, Middle, Bottom", "say": "Where the words sit in a cell"}]},
            {"type": "learn", "title": "Merged cells",
             "html": "<p>Some tables have one wide heading over two columns. In PowerPoint you make it from two cells.</p><!--term--><p>Merged cells look good, but they can be hard for people who listen to a table with a screen reader. So merge only when the task tells you to.</p>",
             "terms": [term("Merge cells")], "powerpoint": MERGE, "cheat": [{"code": "Table Layout > Merge Cells", "say": "Join the selected cells"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "Tom clicks in the cell Large. He chooses Select Column, then the shading Pale Yellow. What turns yellow?",
             "deck": deck(only("What we sell", FULL())), "options": ["The four cells of Pot size", "The three cells of Tomato", "Only the cell Large", "The whole table"],
             "answer": 0, "explain": "A column goes from top to bottom. The cell Large is in the column Pot size, and its heading turns yellow too."},
            {"type": "fill", "ask": "Complete the sentences about tables.",
             "code": ["[[Count]] the rows and", "columns first.", "Press [[Tab]] to go to", "the next cell.", "Then [[check]] every cell."],
             "extra": ["Shift", "merge"], "explain": "The headings are a row too, so count them."},
            {"type": "code", "title": "Find the mistakes: check the cells",
             "html": "<p>This is the data from the greenhouse:</p>" + data + "<p>The table on slide 2 has <strong>two prices in the wrong rows</strong> and <strong>one word that is not spelled as in the data</strong>. Find them and put them right.</p>",
             "deck": deck(PLANTS, only("What we sell", table(1, WRONG, 5, 6, 24, rh=1.6, ts=20)), tools=["cells", "symbol"], at=2), "powerpoint": TIP_DATA,
             "hint": "Compare the price of Basil and the price of Tomato with the data. Then read the name of the last plant.",
             "checks": [chk("cells", "Every cell is the same as in the data", "The table {got}.", slide=2, is_=PRICES)],
             "solution": lines([PLANTS, only("What we sell")], f"[Fill in Table 1, slide 2: {rows(PRICES)}]")},
            {"type": "code", "title": "Your turn: opening times",
             "html": "<ol><li>On slide 2, make a table with 3 columns and 3 rows from this data. Keep the header row.</li></ol><table class=\"lesson-table\"><thead><tr><th scope=\"col\">Day</th><th scope=\"col\">Opens</th><th scope=\"col\">Closes</th></tr></thead><tbody><tr><td>Saturday</td><td>10:00</td><td>16:30</td></tr><tr><td>Sunday</td><td>11:00</td><td>15:00</td></tr></tbody></table>"
                     "<ol start=\"2\"><li>Shade the row <strong>Sunday</strong> in <strong>pale green</strong>.</li><li>Center the words in the columns <strong>Opens</strong> and <strong>Closes</strong>.</li><li>Put all the words in the <strong>middle</strong> of their cells (vertical alignment).</li>"
                     "<li>Make the table <strong>18 cm</strong> wide, <strong>8 cm</strong> from the left and <strong>6.5 cm</strong> from the top.</li><li>Save the file as <strong>plant-sale</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(PLANTS, slide("Opening times"), tools=TT, save=SAVE_IN, at=2),
             "hint": "Click in the row Sunday, then Select > Select Row, then Shading. Click in a column and click Center. For step 4, use Select > Select Table, then Align Middle.",
             "checks": [chk("cells", "The table has 3 columns, 3 rows and the right words", "The table {got}.", slide=2, is_=[["Day", "Opens", "Closes"], ["Saturday", "10:00", "16:30"], ["Sunday", "11:00", "15:00"]]), chk("table", "Header Row is on", "The table {got}.", slide=2, header=True),
                        chk("cells", "Only the row Sunday is pale green", "The table {got}.", slide=2, shade={"row 3": "palegreen", "row 2": ""}), chk("table", "Opens and Closes are in the center", "The table {got}.", slide=2, align={"2": "center", "3": "center"}), chk("cells", "The words are in the middle of the cells", "The table {got}.", slide=2, valign={"table": "m"}),
                        exact("The table has the right width and place", 2, {"kind": "table"}, w=18, x=8, y=6.5), TIDY, saved("plant-sale")],
             "solution": lines([PLANTS, slide("Opening times")], "[Insert Table on slide 2: 3 columns, 3 rows]", "[Fill in Table 1, slide 2: Day | Opens | Closes / Saturday | 10:00 | 16:30 / Sunday | 11:00 | 15:00]",
                               "[Change Table 1, slide 2: Shading row 3 Pale Green, Align column 2 Center, Align column 3 Center, Align Middle table, 18 cm wide, 8 cm from the left, 6.5 cm from the top]", "[Save as plant-sale in Paper 2]")},
        ]})

    # ---------- Lesson 6 ----------
    KIT = [["Item", "How many"], ["Plasters", "20"], ["Bandages", "4"]]
    KTOOLS = ["exact", "cells", "alt", "place"]
    out.append({
        "id": "check-every-object", "title": "Check Every Object",
        "summary": "Look for objects that cover words, objects that hang over the edge, and objects with no alt text.",
        "steps": [
            {"type": "learn", "title": "Three checks before you save",
             "html": "<p>Your slides are nearly ready. Now look at every slide and ask three questions: does something <strong>overlap</strong>, is something over the <strong>edge</strong>, and does each object have <strong>alt text</strong>?</p><!--term-->"
                     "<p>Try it: drag the apple until it is completely on the slide. It must not cover any words.</p>",
             "terms": [term("Off the slide")], "image": img("three-checks"), "deck": deck({**slide("Eat well", "Have fruit every day", "Drink water"), "pics": [pic("apple", 30.5, 14.5, 6, 6, "A red apple")]}, tools=["exact", "place"], at=1),
             "after": "<p>An object can be behind the words and still make them hard to read. So look at the whole slide, not only at the top layer.</p>", "cheat": [{"code": "Overlap", "say": "Does an object cover words?"}, {"code": "Edges", "say": "Is any part off the slide?"}, {"code": "Alt text", "say": "Can a screen reader say what it shows?"}]},
            {"type": "learn", "title": "Which objects need alt text?",
             "html": "<p>Pictures, arrows, callouts and tables need alt text when they <strong>give information</strong>. A line that is only there to look nice does not. Mark it as <strong>decorative</strong>, and a screen reader skips it.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the arrow and open <strong>Alt Text</strong>. Type <strong>The kit is on the wall</strong>.</li><li>Click the blue line, open <strong>Alt Text</strong> and tick <strong>Mark as decorative</strong>.</li></ol>",
             "terms": [term("Alt Text pane")], "deck": deck(only("Where is the kit?", shape("line", 1, 2.33, 4.85, 29.21, 0, line="blue", wt=3), words(2, 4, 9.9, 6, "First aid kit", ts=24), shape("arrow", 3, 10.5, 10.6, 9, 0, line="darkred", wt=4.5), shape("rect", 4, 20.5, 7, 9, 7, "On the wall by the door", "darkgreen", ts=24)), tools=["exact", "alt"], at=1),
             "after": f"<p>Say what the object <strong>tells</strong> people, not what it looks like. There is more about this in <a href=\"{BASIC}alt-text.html\">PowerPoint Basic</a>.</p>", "powerpoint": ALTP,
             "cheat": [{"code": "View Alt Text", "say": "Right-click an object to describe it"}, {"code": "Mark as decorative", "say": "For a line that is only there to look nice"}], "remember": REM[6]},
            {"type": "quiz", "ask": "A thin grey line goes under every heading. It is only there to look nice. What do you do?",
             "options": ["Mark it as decorative", "Type the alt text: a thin grey line", "Type the heading again as alt text", "Make the line thicker"],
             "answer": 0, "explain": "The line gives no information, so a screen reader can skip it."},
            {"type": "quiz", "title": "Predict the result", "ask": "Kim starts the slide show from this slide. What do people see of the apple?",
             "deck": deck(only("Eat well", pic("apple", 30.87, 8, 6, 6, "A red apple"))), "options": ["Only the left half", "The whole apple", "Only the right half", "Nothing"],
             "answer": 0, "explain": "The right half is off the slide. That part does not show in the slide show or on paper."},
            {"type": "fill", "ask": "Complete the three questions.",
             "code": ["Does an object cover", "any [[words]]?", "Is any part [[off]]", "the slide?", "Does it have [[alt]] text?"],
             "extra": ["slides", "bold"], "explain": "Ask these questions for every slide, from the first to the last."},
            {"type": "code", "title": "Find the mistakes: two slides",
             "html": "<p>Someone was in a hurry. On slide 2, the <strong>table</strong> covers the last bullet. On slide 3, the <strong>picture</strong> hangs off the slide.</p><p>Move them, so that nothing covers any words and nothing is off the slide. Do not change the size of the picture.</p>",
             "deck": deck(FIRSTAID, {**slide("What is in the kit?", "Look at it every month", "Buy new things in time", "Keep it in a dry place"), "pics": [table(1, KIT, 3, 8.2, 14, ts=20, alt="What is in the kit and how many")]}, only("Stay calm", pic("dog", 24, 7, 14, 8, "A brown dog on the grass")), tools=KTOOLS, at=2), "powerpoint": TIP_LOOK,
             "hint": "Drag the table down, or to the right side of the slide. Then click slide 3 and drag the dog to the left.",
             "checks": [chk("tidy", "Slide 2: the table covers no words", "{got}.", slide=2), chk("tidy", "Slide 3: the picture is completely on the slide", "{got}.", slide=3), exact("The picture still has its size", 3, {"pic": "dog"}, w=14, h=8), chk("cells", "The table still has its words", "The table {got}.", slide=2, is_=KIT)],
             "solution": lines([FIRSTAID, slide("What is in the kit?", "Look at it every month", "Buy new things in time", "Keep it in a dry place"), only("Stay calm")], "[Change Table 1, slide 2: 16 cm from the left, 10 cm from the top]", "[Picture Dog, slide 3: 10 cm from the left]")},
            {"type": "code", "title": "Your turn: all three checks",
             "html": "<p>Slides 2 and 3 have one problem of each kind.</p><ol><li>Slide 2: the callout covers a bullet. Move it to a free place. Its tip must still be on the slide.</li><li>Slide 2: the green line goes off the slide. Make it <strong>29.21 cm</strong> wide, and <strong>2.33 cm</strong> from the left. Then mark it as <strong>decorative</strong>.</li>"
                     "<li>Slide 3: the picture has no alt text. Type: <strong>A bicycle leans on a wall</strong>.</li><li>Save the file as <strong>first-aid</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(FIRSTAID, {**slide("If someone falls", "Ask if they are hurt", "Call an adult", "Stay with them"), "pics": [shape("line", 1, 2.33, 4.85, 36, 0, line="darkgreen", wt=3), shape("cround", 2, 5, 6.2, 9, 3, "Do not move them", "paleyellow", ts=20, tc="black", alt="A reminder: do not move them")]}, only("Stay safe on your bike", pic("bicycle", 9, 6, 15, 10)), tools=[*KTOOLS, "outline"], save=SAVE_IN, at=2),
             "hint": "Drag the callout to the right side of slide 2. Click the line and open Size & Position, then Alt Text. Then click slide 3 and the bicycle.",
             "checks": [exact("The line is 29.21 cm wide, 2.33 cm from the left", 2, {"kind": "line"}, w=29.21, h=0, x=2.33), chk("alttext", "The line is marked as decorative", "The line {got}.", slide=2, of={"kind": "line"}, deco=True), exact("The callout still has its words", 2, {"kind": "cround"}, says="Do not move them"),
                        chk("alttext", "The bicycle has its alt text", "The picture {got}.", slide=3, of={"pic": "bicycle"}, is_="A bicycle leans on a wall"), TIDY, saved("first-aid")],
             "solution": lines([FIRSTAID, slide("If someone falls", "Ask if they are hurt", "Call an adult", "Stay with them"), only("Stay safe on your bike")], "[Shape Line 1, slide 2: 29.21 cm wide, 2.33 cm from the left]", "[Alt text Line 1, slide 2: decorative]", "[Shape Rounded Callout 2, slide 2: 20 cm from the left, 10 cm from the top]",
                               "[Alt text Bicycle, slide 3: A bicycle leans on a wall]", "[Save as first-aid in Paper 2]")},
        ]})

    # ---------- Lesson 7 ----------
    tide = "<table class=\"lesson-table\"><thead><tr>" + "".join(f"<th scope=\"col\">{x}</th>" for x in TIDE[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in TIDE[1:]) + "</tbody></table>"
    octo, sun = {"pic": "octopus"}, {"pic": "sun"}
    out.append({
        "id": "section-3-quiz-and-exam-task", "title": "Section 3 Quiz and Exam Task",
        "summary": "Check what you know, then do an exam-style task: five slides for a rock pool day by the sea.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>type the exact size and position of an object</li><li>draw straight lines and arrows, with the right colour, weight and arrowhead</li><li>add a callout and point its tip at the right thing</li><li>insert symbols such as \u00b0, \u20ac and \u00a9</li>"
                     "<li>make a table from given data</li><li>check every slide for overlap, edges and alt text</li></ul><p>This lesson has a short quiz and an exam-style task. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "A task says: resize the picture to a height of 6 cm and keep the aspect ratio. What do you do?",
             "options": ["Keep Lock aspect ratio on and type the height", "Take the lock away and type the height", "Drag the top side with the mouse", "Crop the picture until it is 6 cm high"],
             "answer": 0, "explain": "With the lock on, the width changes with the height, so the picture is not distorted."},
            {"type": "quiz", "ask": "The vertical position tells you how far an object is from the left side of the slide.", "options": ["True", "False"], "answer": 1,
             "explain": "False. That is the horizontal position. The vertical position is from the top."},
            {"type": "quiz", "ask": "Which end of an arrow has the arrowhead?",
             "options": ["The end next to the thing that it points at", "The end next to the words", "The end on the left", "The end that you draw first"],
             "answer": 0, "explain": "The arrowhead shows where to look."},
            {"type": "quiz", "ask": "You moved a callout box, and now its tip is in the wrong place. What do you drag?",
             "options": ["The yellow handle", "A white corner handle", "The words in the box", "The edge of the box"],
             "answer": 0, "explain": "The yellow handle moves only the tip."},
            {"type": "quiz", "ask": "Which code gives the degree sign in the Symbol box?",
             "options": ["00B0", "20AC", "00A9", "0C20"],
             "answer": 0, "explain": "20AC is the euro sign, and 00A9 is the copyright sign."},
            {"type": "quiz", "ask": "The data has 4 headings and 6 people. How many rows does the table need?",
             "options": ["7", "6", "4", "10"],
             "answer": 0, "explain": "6 rows for the people and 1 row for the headings."},
            {"type": "quiz", "title": "Which mark is lost?", "ask": "Look at this finished slide. The task said: a callout that points at the giraffe, a horizontal line under the heading, and no overlaps. Which mark is lost?",
             "deck": deck(only("Meet the giraffe", gir, shape("line", 1, 2.33, 4.85, 29.21, 0, line="blue", wt=3), shape("crect", 2, 13, 11, 10, 3.2, "I eat leaves", "paleyellow", ts=20, tc="black", tx=0.4, ty=-0.8))),
             "options": ["No overlaps", "The callout points at the giraffe", "The line is horizontal", "The line is under the heading"],
             "answer": 0, "explain": "The tip is on the giraffe and the line is right. But the box itself covers a part of the giraffe. Move the box to a free place, then move the tip back."},
            {"type": "quiz", "ask": "A table that gives information needs alt text.", "options": ["True", "False"], "answer": 0,
             "explain": "True. Pictures, arrows, callouts and tables need alt text when they give information."},
            {"type": "fill", "ask": "Complete the sentences about objects.",
             "code": ["[[Type]] the exact numbers.", "Move the callout box first,", "then its [[tip]].", "Nothing covers words, and", "nothing is [[off]] the slide."],
             "extra": ["Guess", "on"], "explain": "These three rules help in every presentation task."},
            {"type": "code", "project": True, "title": "Exam task: Shell Bay Rock Pool Day",
             "html": "<p>You are helping a club to get its slides ready for a day by the sea. The five slides are already imported.</p>"
                     "<ol><li>Slide 2: make a table with 3 columns and 4 rows from this data. Turn on the header row.</li></ol>" + tide +
                     "<ol start=\"2\"><li>Center the words in the columns Low tide and Start. Make the table 20 cm wide, 7 cm from the left and 6 cm from the top.</li>"
                     "<li>Slide 3: make the octopus 9 cm high and 11.25 cm wide, 3 cm from the left and 6 cm from the top.</li>"
                     "<li>Add a rectangular callout: \u201cI have eight arms and no bones\u201d. 12 cm wide, 3.5 cm high, 18 cm from the left, 5.5 cm from the top, pale yellow. Its tip points at the head of the octopus.</li>"
                     "<li>Add a text box with the word \u201cArm\u201d. Draw a horizontal dark red arrow, 3 pt, 6 cm wide, 13.5 cm from the left, 12.75 cm from the top. It points from the word to the arm.</li>"
                     "<li>Slide 4: insert the symbols, so that the lines say: \u201cThe water is about 15 \u00b0C\u201d, \u201cA ticket for a child is \u20ac3\u201d and \u201cPhotos \u00a9 Shell Bay Club\u201d.</li>"
                     "<li>Put a blue horizontal line under the heading: 3 pt, 29.21 cm wide, 2.33 cm from the left, 4.85 cm from the top.</li><li>Slide 5: put the whole sun on the slide. It must not cover any words.</li>"
                     "<li>Alt text for the octopus: \u201cAn orange octopus with eight arms\u201d. For the sun: \u201cA yellow sun\u201d.</li><li>Save as <strong>rock-pool</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "powerpoint": TIP_END,
             "deck": deck(*SHELL, tools=["exact", "textbox", "shape", "fill", "outline", "look", "arrows", "symbol", "table", "cells", "talign", "tstyle", "alt"], shapes=["line", "arrow", "crect", "cround", "coval", "rect"], save=SAVE_IN, at=2),
             "hint": "Type all sizes and places in Size & Position. For the octopus, click Reset Picture & Size first, then type the height 9. In the callout, choose Text > Black, so that the words are easy to read. Move the tip of the callout last. Save at the end: if you change something after saving, save it again.",
             "checks": [chk("cells", "Slide 2: every word of the table is exact", "The table {got}.", slide=2, is_=TIDE), chk("table", "Slide 2: Header Row is on, and Low tide and Start are in the center", "The table {got}.", slide=2, header=True, align={"2": "center", "3": "center"}), exact("Slide 2: the table has the right width and place", 2, {"kind": "table"}, w=20, x=7, y=6),
                        exact("Slide 3: the octopus is 9 cm by 11.25 cm, in its place", 3, octo, h=9, w=11.25, x=3, y=6), exact("Slide 3: a rectangular callout has the exact words", 3, {"kind": "crect"}, says="I have eight arms and no bones"), exact("Slide 3: the callout has the right size, place and colour", 3, {"kind": "crect"}, w=12, h=3.5, x=18, y=5.5, fill="paleyellow"),
                        chk("shape", "Slide 3: the words in the callout are easy to read", "The callout {got}. Choose Black in the Text list.", slide=3, of={"kind": "crect"}, contrast=4.5), points("Slide 3: the tip points at the head of the octopus", 3, {"kind": "crect"}, to=octo, part=HEAD),
                        exact("Slide 3: the arrow has the right size, place, colour and weight", 3, LINE_ANY, w=6, h=0, x=13.5, y=12.75, line="darkred", wt=3), points("Slide 3: the arrow points from the word Arm to the arm", 3, LINE_ANY, to=octo, part=ARM, from_={"kind": "text", "words": "Arm"}), exact("Slide 3: a text box says Arm", 3, {"kind": "text"}, says="Arm"),
                        {**same(*SHELL_DONE), "label": "Slide 4 has the right symbols, and no other word has changed", "fail": "{got}."}, exact("Slide 4: the blue line is under the heading", 4, LINE_ANY, w=29.21, h=0, x=2.33, y=4.85, line="blue", wt=3), exact("Slide 5: the sun is not distorted", 5, sun, whole=True),
                        chk("alttext", "The octopus has its alt text", "The octopus {got}.", slide=3, of=octo, is_="An orange octopus with eight arms"), chk("alttext", "The sun has its alt text", "The sun {got}.", slide=5, of=sun, is_="A yellow sun"), TIDY, saved("rock-pool")],
             "solution": lines(SHELL_DONE, "[Insert Table on slide 2: 3 columns, 4 rows]", f"[Fill in Table 1, slide 2: {rows(TIDE)}]", "[Change Table 1, slide 2: Header Row on, Align column 2 Center, Align column 3 Center, 20 cm wide, 7 cm from the left, 6 cm from the top]",
                               "[Picture Octopus, slide 3: Reset, 11.25 cm wide, 3 cm from the left, 6 cm from the top]", "[Alt text Octopus, slide 3: An orange octopus with eight arms]",
                               "[Insert Rectangular Callout on slide 3: I have eight arms and no bones]", "[Shape Rectangular Callout 1, slide 3: Fill Pale Yellow, Text Black, 12 cm wide, 3.5 cm high, 18 cm from the left, 5.5 cm from the top, Tip 10 cm from the left and 8 cm from the top]",
                               "[Insert Text Box on slide 3: Arm]", "[Shape Text Box 2, slide 3: 3 cm wide, 19.6 cm from the left, 12.24 cm from the top]", "[Insert Arrow on slide 3]", "[Shape Arrow 3, slide 3: Outline Dark Red, Weight 3 pt, 6 cm wide, 13.5 cm from the left, 12.75 cm from the top, Flip Horizontal]",
                               "[Symbol \u00b0 (00B0), slide 4]", "[Symbol \u20ac (20AC), slide 4]", "[Symbol \u00a9 (00A9), slide 4]", "[Insert Line on slide 4]", "[Shape Line 1, slide 4: Outline Blue, Weight 3 pt, 29.21 cm wide, 2.33 cm from the left, 4.85 cm from the top]",
                               "[Picture Sun, slide 5: 25 cm from the left, 11 cm from the top]", "[Alt text Sun, slide 5: A yellow sun]", "[Save as rock-pool in Paper 2]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same task in the real program. The octopus and the sun are already in the practice file.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Do steps 1 and 2 with <strong>Insert</strong> &gt; <strong>Table</strong>, <strong>Table Design</strong> and <strong>Table Layout</strong>.</li>"
                     "<li>For every size and position, click the object and open the <strong>Format pane</strong>: the small arrow in the corner of the <strong>Size</strong> group.</li><li>The callout is in <strong>Insert</strong> &gt; <strong>Shapes</strong> &gt; <strong>Callouts</strong>. Drag its yellow handle last.</li>"
                     "<li>Insert the three symbols with <strong>Insert</strong> &gt; <strong>Symbol</strong>.</li><li>Right-click the octopus and the sun, and choose <strong>View Alt Text</strong>.</li><li>Look at every slide. Then save the file as <strong>rock-pool-finished</strong>.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Click each object there and look at its numbers in the Format pane.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 2, 0, 3, 1]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-3.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-3.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
