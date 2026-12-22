"""Builds content/powerpoint-course/section-6.json (PowerPoint Basic, Section 6 Shapes and Text Boxes). Run: python3 scripts/make_powerpoint_section6.py
Diagrams: scripts/make_powerpoint_diagrams.py. Notes: scripts/make_powerpoint_notes6.py. Practice files: scripts/make_powerpoint_practice.py 6.

Checked on 23 Dec 2026 against Microsoft support: Add text to a slide (Insert > Text Box, click and drag; the words of a shape move with it), Add shapes (Insert > Shapes; Shift for a perfect circle
or square), Change the colors in a text box or shape (Shape Format > Shape Fill, Shape Outline), Add a border around text (No Fill, Weight), Change the order in which stacked objects appear (the newest
object is on top; right-click > Bring to Front, Send to Back), Use the Selection pane (Home > Select > Selection Pane, Alt + F10), Align or arrange objects (Align needs two objects, Distribute three),
Group or ungroup (Ctrl + G, Ctrl + Shift + G; not with a placeholder in the selection), keyboard shortcuts for shapes (Shift + click to select more than one).
Not from a Microsoft page: the keys for a group on a Mac, and only placeholders show in Outline View (both Indezine). Both are in the checks for Mark.
How a letter travels: Smithsonian National Postal Museum, Mail Processing."""
import json

from make_powerpoint_section1 import PC, SHOW, chk, deck, first, img, slide
from make_powerpoint_section2 import lines, only, two, txt
from make_powerpoint_section5 import pic

# Key word cards and Remember boxes, as Mark approved them (23 Dec 2026)
T = {
    "Text box": "A box for words that you add to a slide yourself. You can put it anywhere.",
    "Label": "A few words next to part of a picture or diagram that say what it is.",
    "Shape": "A ready-made drawing, such as a rectangle, a circle or an arrow.",
    "Shape Format tab": "A tab of tools for shapes and text boxes. It shows only when one of them is selected.",
    "Fill": "The colour inside a shape.",
    "Outline": "The line around the edge of a shape.",
    "Weight": "How thick an outline is.",
    "Overlap": "When one object covers part of another object.",
    "Bring to Front": "Puts an object in front of all the others.",
    "Send to Back": "Puts an object behind all the others.",
    "Selection Pane": "A list of all the objects on a slide. Click a name to select that object.",
    "Align": "To line up objects by their edges or their middles.",
    "Distribute": "To make the gaps between objects equal.",
    "Group": "To join objects so that they move and change size as one.",
    "Ungroup": "To split a group into separate objects again.",
}
REM = {
    1: ["Use placeholders for the title and the main text.", "Use a text box for small extras, such as a label on a picture."],
    2: ["To add a shape, choose Insert, then Shapes. To add words, click the shape and type.", "Hold Shift while you drag a corner to keep a circle round and a square square."],
    3: ["Shape Fill changes the inside of a shape. Shape Outline changes the edge.", "Check that the words in the shape are still easy to read."],
    4: ["The newest object goes in front of the others.", "Use Bring to Front or Send to Back to change the order."],
    5: ["To select more than one object, hold Shift and click each one.", "Align puts objects in a line. Distribute makes the gaps between them equal."],
    6: ["Select the objects, then press Ctrl + G to group them. Press Ctrl + Shift + G to ungroup them.", "You cannot put a placeholder in a group."],
}

# "In PowerPoint" boxes
TEXTBOX = {"path": "Insert > Text Box", "note": "After you click <strong>Text Box</strong>, drag on the slide to draw the box. Then type. On our practice slides, one click puts the box in the middle, and you drag it to its place."}
OUTLINE_VIEW = {"path": "View > Outline View", "note": "This view shows the titles and the text of your slides as a list. Words in a text box are not in it. That is one more reason to use placeholders for the main text. Click <strong>Normal</strong> to go back."}
SHAPES = {"path": "Insert > Shapes", "note": "Click a shape in the list, then <strong>drag on the slide</strong> to draw it. On our practice slides, one click puts the shape in the middle."}
TYPING = {"mouse": "click the shape once, then type", "win": "Esc (when you are ready)", "mac": "Esc", "note": "To change words that are already there, click in them. You can also right-click the shape and choose <strong>Edit Text</strong>."}
SHIFT = {"mouse": "hold down <kbd>Shift</kbd> and drag a corner handle", "note": "It also works while you draw a new shape: choose the <strong>Oval</strong>, hold down Shift and drag to draw a perfect circle."}
FILL = {"path": "Shape Format > Shape Fill", "note": "The list has the colours of your theme at the top, and more colours below. <strong>No Fill</strong> makes the inside see-through."}
OUTLINE = {"path": "Shape Format > Shape Outline > Weight", "note": "The colours and <strong>No Outline</strong> are in the same list."}
WORDS = {"path": "Home > Font Color", "note": "Click the edge of the shape first. Then the new colour goes to all of its words. On our practice slides, this is the <strong>Text</strong> button."}
FRONT = {"mouse": "right-click the object, then choose <strong>Bring to Front</strong> or <strong>Send to Back</strong>", "path": "Shape Format > Bring Forward > Bring to Front", "note": "<strong>Bring Forward</strong> and <strong>Send Backward</strong> move an object only one step."}
PANE = {"path": "Home > Select > Selection Pane", "win": "Alt + F10", "note": "The pane opens beside the slide. PowerPoint lists the placeholders too. Our practice slides list only the objects that you add."}
ALIGN = {"path": "Shape Format > Align", "mouse": "hold down Shift and click each object first", "note": "For pictures, the same button is on the <strong>Picture Format</strong> tab. With only one object selected, PowerPoint lines it up with the slide."}
SPACE = {"path": "Shape Format > Align > Distribute Horizontally", "note": "For objects one above the other, choose <strong>Distribute Vertically</strong>."}
GROUP = {"path": "Shape Format > Group > Group", "win": "Ctrl + G", "mac": "Command + Option + G", "note": "In some web browsers, Ctrl + G opens a search box. Click a shape on the slide first, or use the <strong>Group</strong> button."}
UNGROUP = {"path": "Shape Format > Group > Ungroup", "win": "Ctrl + Shift + G", "mac": "Command + Option + Shift + G", "note": "You can also click one object in a group two times (not too fast) and change only that one, without Ungroup."}


def term(word):
    return {"word": word, "say": T[word]}


def sh(kind, x, y, w=None, h=None, text="", **kw):
    """A shape or text box (kind: a key of PPT_SHAPES in generate.py). A text box has no height, because it is as high as its words."""
    return {"shape": kind, "x": x, "y": y, "w": w, **({"h": h} if kind != "text" else {}), **({"text": text} if text else {}), **kw}


def S(n, of, label, fail, **kw):   # one of the objects "of" on slide n is as in kw (PPT_SHAPE_KEYS in generate.py)
    return chk("shape", label, f"The {fail}", slide=n, of=of, **kw)


K = lambda kind, **kw: {"kind": kind, **kw}
SAYS = lambda words: {"words": words}


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    BIKE = only("Parts of a bicycle", pics=[pic("bicycle", x=9.5, y=6.2, w=15, alt="An orange bicycle with two wheels")])
    STAYS = slide("Our picnic", "Saturday at noon", "By the big tree", "Bring a cup and a plate", pics=[sh("text", 23, 15.5, 8, text="Free entry", ts=24, b=True)])
    LIGHT = only("A lighthouse", pics=[pic("lighthouse", x=12.6, y=5.4, w=9, alt="A red and white lighthouse by the sea"), sh("text", 24, 6, 7, text="The lamp is at the top", ts=20)])
    BUSES = [first("Getting to School", "By Omar"), slide("", "The 14 comes at seven", "The 22 comes at half past seven", pics=[sh("text", 2.8, 1.8, 14, text="Our bus times", ts=36)])]
    BOAT = only("Our boat", pics=[pic("sailboat", x=8.5, y=5.4, w=17, alt="A small boat with a white sail and an orange sail on the lake")])
    out.append({
        "id": "text-box-or-placeholder", "title": "Text Box or Placeholder?",
        "summary": "Add words anywhere on a slide with a text box, and find out when a placeholder is the better choice.",
        "steps": [
            {"type": "learn", "title": "Words in any place",
             "html": "<p>The boxes of a layout have a fixed place. But what if you want one small word next to a picture?</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Text Box</strong> and type <strong>Wheel</strong>.</li><li>Press <kbd>Esc</kbd>. Now the box is selected.</li><li>Drag it next to a wheel of the bicycle.</li></ol>",
             "terms": [term("Text box")], "deck": deck(BIKE, tools=["textbox", "place", "size"]),
             "after": "<p>A text box has no colour and no line around it. People see only the words.</p>",
             "powerpoint": TEXTBOX, "cheat": [{"code": "Insert > Text Box", "say": "Adds a box for words anywhere on the slide"}]},
            {"type": "quiz", "ask": "Who chooses the place of a text box?",
             "options": ["You do", "The layout", "The theme", "The audience"],
             "answer": 0, "explain": "You add the text box and you drag it to its place. A placeholder gets its place from the layout."},
            {"type": "learn", "title": "What is the difference?",
             "html": "<p>Both boxes hold words, but they do not do the same job.</p><p>A <strong>placeholder</strong> belongs to the layout. PowerPoint knows that it is the title or the main text. A <strong>text box</strong> is only a box that you put there.</p>"
                     "<p>Try it: click <strong>Layout</strong> and choose <strong>Section Header</strong>. The placeholders jump to new places. Where is <strong>Free entry</strong>?</p>",
             "image": img("text-box-or-placeholder"), "deck": deck(STAYS, tools=["layout", "textbox", "place"]),
             "after": "<p>The text box did not move. If you use text boxes for everything, a new layout cannot help you.</p>",
             "powerpoint": OUTLINE_VIEW, "cheat": [{"code": "Placeholder", "say": "For the title and the main text"}, {"code": "Text box", "say": "For small extras"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "You give this slide the layout Two Content. What happens to the words Free entry?",
             "deck": deck(STAYS),
             "options": ["They stay in the same place", "They go into the title", "They move to the right box", "They are deleted"],
             "answer": 0, "explain": "Free entry is in a text box. A layout changes only its own placeholders."},
            {"type": "learn", "title": "Label a picture",
             "html": "<p>A text box is just right for a label.</p><!--term--><p>Use one or two words. Make them big enough: <strong>18 pt</strong> or more. Put the label close to the part that it names.</p>"
                     "<p>Try it: this label is far too long. Click the text box, click it again, and change the words to <strong>Lamp</strong>. Then move it closer to the top of the lighthouse.</p>",
             "terms": [term("Label")], "image": img("label-a-picture"), "deck": deck(LIGHT, tools=["textbox", "place", "look"]),
             "after": "<p>Now people know the word, and they still look at the picture.</p>", "cheat": [{"code": "A label", "say": "One or two words, close to the part"}], "remember": REM[1]},
            {"type": "fill", "ask": "Complete the sentences about boxes.",
             "code": ["The title goes in", "a [[placeholder]].", "A label goes in", "a [[text box]]."],
             "extra": ["thumbnail", "theme"],
             "explain": "Placeholders are for the main words. Text boxes are for small extras."},
            {"type": "code", "title": "Find the mistake: the title is not a title",
             "html": "<p>On slide 2, somebody typed the title in a <strong>text box</strong>. The real title is empty, so PowerPoint and screen readers do not know what this slide is called.</p>"
                     "<ul><li>Delete the text box <strong>Our bus times</strong>.</li><li>Type <strong>Our bus times</strong> in the title placeholder.</li></ul>",
             "deck": deck(*BUSES, at=2, tools=["textbox", "place"]),
             "hint": "Click the words Our bus times once and press Delete. If the cursor is in the words, press Esc first. Then click \u201cClick to add title\u201d and type.",
             "checks": [S(2, K("text"), "The text box is gone", "text box {got}. Click it once and press Delete.", gone=True), txt(2, "title", "Our bus times")],
             "solution": lines([BUSES[0], slide("Our bus times", *BUSES[1]["body"])], "[Delete Text Box 1 from slide 2]")},
            {"type": "code", "title": "Your turn: two labels",
             "html": "<p>Label this boat for people who have never sailed.</p><ul><li>Add a text box with the word <strong>Sail</strong>.</li><li>Add a text box with the word <strong>Water</strong>.</li><li>Put both labels on the picture or close to it. They must not cover the title.</li></ul>",
             "deck": deck(BOAT, tools=["textbox", "place", "look"]),
             "hint": "Click Text Box, type Sail and press Esc. Drag the label to the sail. Then do the same for Water.",
             "checks": [S(1, SAYS("Sail"), "There is a label that says Sail, close to the picture", "label Sail {got}.", near={"pic": "sailboat"}, inside=True, clear=True), S(1, SAYS("Water"), "There is a label that says Water, close to the picture", "label Water {got}.", near={"pic": "sailboat"}, inside=True, clear=True),
                        chk("shapes", "There are two text boxes, and their words are 18 pt or bigger", "{got}. There should be two text boxes with words of 18 pt or more.", slide=1, of=K("text"), is_=2, min_size=18)],
             "solution": lines([BOAT], "[Insert Text Box on slide 1: Sail]", "[Move Text Box 1, slide 1: 5.5 cm left]", "[Insert Text Box on slide 1: Water]", "[Move Text Box 2, slide 1: 5 cm down]")},
        ]})

    # ---------- Lesson 2 ----------
    GO = only("Fun run", pics=[sh("rect", 4, 7.5, 8, 4)])
    ROUND = only("A round pizza", pics=[sh("oval", 13, 6.5, 6, 6, fill="orange")])
    ONTOP = only("Which way?", pics=[sh("right", 6, 7, 13, 6), sh("text", 7.5, 9.4, 9, text="To the pool", tc="white", ts=24)])
    DOOR = only("Welcome to our open day")
    out.append({
        "id": "insert-a-shape", "title": "Insert a Shape and Type in It",
        "summary": "Add rectangles, circles, arrows and stars, type words inside them, and keep circles round.",
        "steps": [
            {"type": "learn", "title": "Add a shape",
             "html": "<p>You do not need to be good at drawing. PowerPoint has shapes for you.</p><!--term-->"
                     "<p>Try it: click <strong>Shapes</strong>, then <strong>Star</strong>. Drag the star to a good place. Then add two more shapes that you like.</p>",
             "terms": [term("Shape")], "image": img("eight-shapes"), "deck": deck(only("My first shapes"), tools=["shape", "size", "place"]),
             "after": "<p>Every shape has handles, like a picture. You can move it, change its size, and delete it with the <kbd>Delete</kbd> key.</p>",
             "powerpoint": SHAPES, "cheat": [{"code": "Insert > Shapes", "say": "Adds a rectangle, circle, arrow or star"}]},
            {"type": "quiz", "ask": "You want to show that step 1 comes before step 2. Which shape do you put between them?",
             "options": ["An arrow", "A star", "A triangle", "A speech bubble"],
             "answer": 0, "explain": "An arrow points from one thing to the next, so people know the order."},
            {"type": "learn", "title": "Type in a shape",
             "html": "<p>A shape can hold words. You do not need a text box for that.</p><p>Try it: click the rectangle once and type <strong>Start here</strong>. Press <kbd>Esc</kbd>. Now drag the rectangle to the right side.</p><!--term-->",
             "terms": [term("Shape Format tab")], "image": img("words-inside-a-shape"), "deck": deck(GO, tools=["shape", "size", "place"]),
             "after": "<p>The words moved with the shape, because they are inside it.</p>",
             "powerpoint": TYPING, "cheat": [{"code": "Click a shape, then type", "say": "Puts words inside the shape"}]},
            {"type": "learn", "title": "Keep a circle round",
             "html": "<p>A picture keeps its proportions when you drag a corner. A <strong>shape does not</strong>. A circle can turn into an egg.</p>"
                     "<p>Try it: drag a corner of the pizza. Then click <strong>Undo</strong>. Now hold down <kbd>Shift</kbd> and drag the corner again.</p>",
             "image": img("shift-keeps-the-shape"), "deck": deck(ROUND, tools=["shape", "size", "place"]),
             "after": "<p>On a phone, use the buttons <strong>Bigger</strong> and <strong>Smaller</strong>. They keep the circle round too.</p>",
             "powerpoint": SHIFT, "cheat": [{"code": "Shift + drag a corner", "say": "Keeps a circle round and a square square"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "The words are inside the star. You move the star to the left. What happens to the words?",
             "deck": deck(only("Party time", pics=[sh("star", 12, 5.5, 11, 11, text="Friday", fill="purple", ts=24)])),
             "options": ["They move with the star", "They stay where they are", "They go to the title", "They get smaller"],
             "answer": 0, "explain": "Words that you type in a shape are part of it. They go where the shape goes."},
            {"type": "fill", "ask": "Complete the steps for a sign.",
             "code": ["1. Click [[Insert]], then Shapes.", "2. Choose an [[arrow]].", "3. Click it and [[type]]."],
             "extra": ["Design", "crop"],
             "explain": "First the shape, then the words. You do not need a text box."},
            {"type": "code", "title": "Find the mistake: words on top of a shape",
             "html": "<p>This sign has an arrow and a <strong>text box</strong> on top of it. If you move the arrow, the words stay behind.</p><ul><li>Delete the text box.</li><li>Type <strong>To the pool</strong> in the arrow itself.</li></ul>",
             "deck": deck(ONTOP, tools=["shape", "textbox", "size", "place"]),
             "hint": "Click the words once and press Delete. Then click the arrow and type To the pool.",
             "checks": [S(1, K("text"), "The text box is gone", "text box {got}.", gone=True), S(1, K("right"), "The arrow says To the pool", "arrow {got}. It should say To the pool.", words="To the pool")],
             "solution": lines([ONTOP], "[Delete Text Box 2 from slide 1]", "[Words in Right Arrow 1, slide 1: To the pool]")},
            {"type": "code", "title": "Your turn: a sign for visitors",
             "html": "<p>Visitors cannot find the library. Make a sign for them.</p><ul><li>Insert a <strong>Right Arrow</strong>.</li><li>Type <strong>Library</strong> in it.</li><li>Make it at least <strong>10 cm</strong> wide, so that people see it from far away.</li><li>It must stay on the slide and not cover the title.</li></ul>",
             "deck": deck(DOOR, tools=["shape", "size", "place"]),
             "hint": "Click Shapes, then Right Arrow, and type Library. Press Esc. Type 12 in the Width box and 6 in the Height box.",
             "checks": [S(1, K("right"), "There is a right arrow that says Library", "arrow {got}. It should say Library.", words="Library"), S(1, K("right"), "The arrow is at least 10 cm wide, and its words fit", "arrow {got}. Make it at least 10 cm wide.", min_w=10, fits=True),
                        S(1, K("right"), "It is on the slide, below the title", "arrow {got}.", inside=True, clear=True)],
             "solution": lines([DOOR], "[Insert Right Arrow on slide 1: Library]", "[Shape Right Arrow 1, slide 1: 12 cm wide, 6 cm high]")},
        ]})

    # ---------- Lesson 3 ----------
    PLAIN = only("Juice bar", pics=[sh("round", 5, 7, 10, 5, text="Orange juice", ts=24), sh("round", 18.5, 7, 10, 5, text="Apple juice", ts=24)])
    PALE = only("Open today", pics=[sh("round", 8, 6.5, 18, 7, text="Come in and look around", fill="yellow", ts=28)])
    SPEED = only("Slow down near the school", pics=[sh("oval", 12.5, 6.5, 9, 9, text="30", ts=60, b=True)])
    out.append({
        "id": "fill-and-outline", "title": "Fill and Outline",
        "summary": "Change the colour inside a shape and the line around it, and keep the words easy to read.",
        "steps": [
            {"type": "learn", "title": "The colour inside",
             "html": "<p>Every new shape has the same blue-green colour. You can change it.</p><!--term-->"
                     "<p>Try it: click the shape <strong>Orange juice</strong>. Click <strong>Shape Fill</strong> and choose <strong>Dark Red</strong>. Then give <strong>Apple juice</strong> the fill <strong>Dark Green</strong>.</p>",
             "terms": [term("Fill")], "deck": deck(PLAIN, tools=["fill"]),
             "after": "<p>Colours can help people: here, each drink has its own colour. Two or three colours on a slide are enough.</p>",
             "powerpoint": FILL, "cheat": [{"code": "Shape Fill", "say": "Changes the colour inside a shape"}]},
            {"type": "quiz", "ask": "You choose No Fill for a shape. What do you see inside it?",
             "options": ["What is behind the shape", "The colour black", "A pattern of dots", "Your last picture"],
             "answer": 0, "explain": "No Fill means that the inside is empty, so you look through it."},
            {"type": "learn", "title": "The line around it",
             "html": "<p>The edge of a shape has its own colour and its own thickness.</p><!--term--><p>Try it: click the box. Click <strong>Shape Outline</strong> and choose <strong>Red</strong>. Click <strong>Shape Outline</strong> again and choose <strong>6 pt</strong>.</p>",
             "terms": [term("Outline"), term("Weight")], "image": img("fill-outline-weight"), "deck": deck(only("Do not touch", pics=[sh("rect", 9, 7, 16, 6, text="Wet paint", fill="white", tc="black", ts=40)]), tools=["fill", "outline"]),
             "after": "<p>A thick red line says: look here! For most shapes, a thin line or <strong>No Outline</strong> looks better.</p>",
             "powerpoint": OUTLINE, "cheat": [{"code": "Shape Outline", "say": "Changes the line around a shape"}, {"code": "Weight", "say": "Makes the outline thicker or thinner"}]},
            {"type": "learn", "title": "Look at the words again",
             "html": "<p>A new shape has <strong>white</strong> words. They stay white when you choose another fill. On a light colour, nobody can read them.</p>"
                     "<p>Try it: give this shape the fill <strong>Pale Yellow</strong>. Where are the words? Click <strong>Text</strong> and choose the Font Color <strong>Black</strong>.</p>",
             "image": img("readable-words-in-shapes"), "deck": deck(only("Lost and found", pics=[sh("round", 8, 6.5, 18, 7, text="We found a blue hat", ts=32)]), tools=["fill", "outline", "look"]),
             "after": "<p>Light fill: dark words. Dark fill: light words.</p>",
             "powerpoint": WORDS, "cheat": [{"code": "Light fill, dark words", "say": "Easy to read"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You give this shape No Fill. You do not change the words. Can people still read them?",
             "deck": deck(only("Our shop", pics=[sh("rect", 10, 7, 14, 6, text="Closed", ts=40)])),
             "options": ["No, white words on a white slide", "Yes, the words turn black", "Yes, the words get an outline", "No, the words are deleted"],
             "answer": 0, "explain": "The words stay white. Without the fill, the white slide is behind them."},
            {"type": "fill", "ask": "Complete the sentences about shapes.",
             "code": ["[[Fill]] is the inside.", "[[Outline]] is the edge.", "[[Weight]] is how thick it is."],
             "extra": ["Layout", "Theme"],
             "explain": "All three are on the Shape Format tab. Weight is in the Shape Outline list."},
            {"type": "code", "title": "Find the mistake: words that nobody can read",
             "html": "<p>These words are white on yellow. Make them easy to read. You can change the <strong>fill</strong> or the <strong>colour of the words</strong>. Keep the words.</p>",
             "deck": deck(PALE, tools=["fill", "outline", "look"]),
             "hint": "Click the shape. Click Text, and choose Black under Font Color. Or click Shape Fill and choose a dark colour.",
             "checks": [S(1, K("round"), "The words are easy to read", "shape {got}. Use dark words on a light fill, or light words on a dark fill.", contrast=4.5), S(1, K("round"), "The words are still there", "shape {got}.", words="Come in and look around")],
             "solution": lines([PALE], "[Shape Rounded Rectangle 1, slide 1: Text Black]")},
            {"type": "code", "title": "Your turn: a road sign",
             "html": "<p>Many countries have a round speed sign with a red edge. Turn this circle into one.</p><ul><li>Fill: <strong>White</strong></li><li>Outline: <strong>Red</strong>, weight <strong>6 pt</strong></li><li>Words: a dark colour that people can read</li></ul>",
             "deck": deck(SPEED, tools=["fill", "outline", "look"]),
             "hint": "Click the circle. Use Shape Fill once, Shape Outline two times (the colour and the weight), and Text for the colour of the 30.",
             "checks": [S(1, K("oval"), "The fill is white", "circle {got}. It should have the fill White.", fill="white"), S(1, K("oval"), "The outline is red", "circle {got}. It should be Red.", line="red"), S(1, K("oval"), "The weight of the outline is 6 pt", "circle {got}. It should be 6 pt.", wt={"is": 6}),
                        S(1, K("oval"), "The 30 is easy to read", "circle {got}.", contrast=4.5, words="30")],
             "solution": lines([SPEED], "[Shape Oval 1, slide 1: Fill White, Outline Red, Weight 6 pt, Text Black]")},
        ]})

    # ---------- Lesson 4 ----------
    HILL = only("Sunset at the hill", pics=[sh("tri", 6, 7.5, 18, 9.5, fill="darkgreen"), sh("oval", 13, 5.2, 7, 7, fill="orange")])
    HIDDEN = only("Find the star", pics=[sh("star", 13.5, 8, 6, 6, fill="yellow"), sh("rect", 9, 6, 15, 10, fill="darkblue")])
    CARD = only("Rosa\u2019s flowers", pics=[sh("text", 11.3, 14.3, 12, text="Open every day", ts=28), pic("flower", x=13, y=5.5, w=7, alt="A pink flower"), sh("rect", 9.5, 5.2, 15, 11.6, fill="paleyellow", line="")])
    LIGHTS = only("A traffic light", pics=[sh("oval", 14.9, 5.5, 3.4, 3.4, fill="red", line=""), sh("oval", 14.9, 9.3, 3.4, 3.4, fill="orange", line=""), sh("oval", 14.9, 13.1, 3.4, 3.4, fill="green", line=""), sh("round", 13.9, 5, 5.4, 12, fill="black", line="")])
    out.append({
        "id": "front-and-back", "title": "Front and Back",
        "summary": "Choose which object is in front, and find objects that are hidden behind others.",
        "steps": [
            {"type": "learn", "title": "Like paper on a table",
             "html": "<p>Put one sheet of paper on another. The top one covers the one below it. Objects on a slide work in the same way.</p><!--term-->"
                     "<p>Try it: the sun should go down <strong>behind</strong> the hill. Click the sun, then click <strong>Send to Back</strong>.</p>",
             "terms": [term("Overlap"), term("Send to Back")], "image": img("front-and-back"), "deck": deck(HILL, tools=["order"]),
             "after": "<p>Now it is a sunset. The sun did not change its place or its size, only its order.</p>",
             "powerpoint": FRONT, "cheat": [{"code": "Send to Back", "say": "Puts an object behind all the others"}]},
            {"type": "quiz", "ask": "You add a circle, then a square, then a star, all in the same place. Which one is in front?",
             "options": ["The star", "The circle", "The square", "The biggest one"],
             "answer": 0, "explain": "The newest object goes in front. The star came last."},
            {"type": "learn", "title": "To the front",
             "html": "<p>Sometimes a new shape covers something important. You can bring the important thing to the front, or send the new shape to the back. The result is often the same.</p><!--term-->"
                     "<p>Try it: the box covers half of the cat. Click the part of the cat that you see, then click <strong>Bring to Front</strong>.</p>",
             "terms": [term("Bring to Front")], "deck": deck(only("This is Tilly", pics=[pic("cat", x=8, y=6, w=10, alt="A grey cat"), sh("rect", 14, 6.5, 13, 9, fill="paleblue", line="")]), tools=["order", "place"]),
             "after": "<p>Now the box is a background for the cat.</p>", "cheat": [{"code": "Bring to Front", "say": "Puts an object in front of all the others"}]},
            {"type": "learn", "title": "Where is it?",
             "html": "<p>A small object can disappear completely behind a big one. You cannot click what you cannot see. The <strong>Selection Pane</strong> helps.</p><!--term-->"
                     "<p>Try it: there is a star behind this box. Click <strong>Selection Pane</strong>. Click <strong>Star 1</strong> in the list, then <strong>Bring to Front</strong>.</p>",
             "terms": [term("Selection Pane")], "image": img("selection-pane"), "deck": deck(HIDDEN, tools=["order", "pane"]),
             "after": "<p>The first name in the list is the object in front. The last name is at the back.</p>",
             "powerpoint": PANE, "cheat": [{"code": "Selection Pane (Alt + F10)", "say": "Lists every object, also a hidden one"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You click the blue circle and choose Send to Back. What do you see?",
             "deck": deck(only("Two shapes", pics=[sh("rect", 9, 6.5, 12, 8, fill="orange"), sh("oval", 16, 7.5, 8, 8, fill="blue")])),
             "options": ["The orange box covers a part of the circle", "The circle covers a part of the orange box", "The circle is gone from the slide", "The circle is on the slide before this one"],
             "answer": 0, "explain": "The circle is now behind the box. They still overlap, but the box is in front."},
            {"type": "fill", "ask": "Complete the sentences about order.",
             "code": ["The newest object is", "in [[front]].", "The [[Selection Pane]]", "shows all the objects."],
             "extra": ["Slide Sorter", "back"],
             "explain": "Use Bring to Front and Send to Back to change the order."},
            {"type": "code", "title": "Find the mistake: the hidden flower",
             "html": "<p>Rosa wanted a pale background for her flower. But the box covers the flower <strong>and</strong> the words. Put the box behind both of them.</p>",
             "deck": deck(CARD, tools=["order", "pane"]),
             "hint": "Click the pale box, then click Send to Back.",
             "checks": [S(1, K("rect"), "The box is behind the flower", "box {got} of the flower.", behind={"pic": "flower"}), S(1, K("rect"), "The box is behind the words", "box {got} of the words.", behind=K("text"))],
             "solution": lines([CARD], "[Send Rectangle 2 to the back, slide 1]")},
            {"type": "code", "title": "Your turn: a traffic light",
             "html": "<p>This traffic light has three lights: red, orange and green. But you see only a black box.</p><ul><li>Put the black box at the back.</li><li>Then add a <strong>Star</strong> next to the traffic light. It must not touch the black box.</li></ul>",
             "deck": deck(LIGHTS, tools=["order", "pane", "shape", "place", "size"]),
             "hint": "Click the black box and choose Send to Back. Then click Shapes and Star, and drag the star to the side.",
             "checks": [S(1, K("round"), "All three lights are in front of the black box", "black box {got} of a light.", behind=K("oval")), S(1, K("star"), "There is a star that does not touch the traffic light", "star {got}.", apart=True, inside=True, clear=True)],
             "solution": lines([LIGHTS], "[Send Rounded Rectangle 4 to the back, slide 1]", "[Insert Star on slide 1]", "[Shape Star 5, slide 1: 5 cm wide, 5 cm high, 24 cm from the left, 8 cm from the top]")},
        ]})

    # ---------- Lesson 5 ----------
    MESSY = only("Three steps to a sandwich", pics=[sh("round", 2.5, 6, 8, 5, text="Cut the bread", ts=20), sh("round", 13, 8.5, 8, 5, text="Add the cheese", ts=20), sh("round", 23.5, 7, 8, 5, text="Eat it", ts=20)])
    GAPS = only("Our week", pics=[sh("rect", 2.5, 8, 6, 5, text="Monday", fill="darkblue", ts=20), sh("rect", 9.2, 8, 6, 5, text="Tuesday", fill="darkgreen", ts=20), sh("rect", 25.4, 8, 6, 5, text="Wednesday", fill="purple", ts=20)])
    TILT = only("Our team", pics=[sh("oval", 2.5, 7, 7, 7, text="Ana", fill="darkred", ts=24), sh("oval", 13.4, 7.6, 7, 7, text="Ben", fill="darkblue", ts=24), sh("oval", 24.3, 6.6, 7, 7, text="Chen", fill="darkgreen", ts=24)])
    SPORT = only("Four sports to try", pics=[sh("rect", 2.5, 6, 6, 5, text="Swimming", ts=20), sh("rect", 9, 9.5, 6, 5, text="Tennis", ts=20), sh("rect", 18.4, 7, 6, 5, text="Football", ts=20), sh("rect", 25.4, 10.5, 6, 5, text="Dancing", ts=20)])
    out.append({
        "id": "align-and-space-out", "title": "Align and Space Out Shapes",
        "summary": "Select more than one object, put objects in a straight line, and make the gaps between them equal.",
        "steps": [
            {"type": "learn", "title": "One straight line",
             "html": "<p>With two objects, smart guides are enough. With three or more, there is a faster way.</p><!--term-->"
                     "<p>First select <strong>all</strong> the objects:</p><ol><li>Click the first box.</li><li>Hold down <kbd>Shift</kbd> and click the other two.</li><li>Click <strong>Align</strong>, then <strong>Align Middle</strong>.</li></ol>",
             "terms": [term("Align")], "image": img("align-objects"), "deck": deck(MESSY, tools=["lineup", "pane"]),
             "after": "<p>On a phone, open the <strong>Selection Pane</strong> and tap <strong>+</strong> beside each name.</p>",
             "powerpoint": ALIGN, "cheat": [{"code": "Shift + click", "say": "Selects one more object"}, {"code": "Align", "say": "Puts the selected objects in a line"}]},
            {"type": "quiz", "ask": "Three boxes stand side by side, at different heights. Which button puts them in one row?",
             "options": ["Align Middle", "Align Left", "Align Right", "Align Center"],
             "answer": 0, "explain": "Align Middle moves the boxes up or down. Left, Center and Right would put them on top of each other."},
            {"type": "learn", "title": "Equal gaps",
             "html": "<p>These three days are in a line, but the gaps are different. It looks like a day is missing.</p><!--term-->"
                     "<p>Try it: select all three boxes. Click <strong>Align</strong>, then <strong>Distribute Horizontally</strong>.</p>",
             "terms": [term("Distribute")], "image": img("distribute-objects"), "deck": deck(GAPS, tools=["lineup", "pane"]),
             "after": "<p>Only Tuesday moved. The first and the last box stay in their place, so put those two in a good place first.</p>",
             "powerpoint": SPACE, "cheat": [{"code": "Distribute Horizontally", "say": "Makes the gaps from left to right equal"}], "remember": REM[5]},
            {"type": "learn", "title": "Only one object?",
             "html": "<p>If you select only <strong>one</strong> object, it lines up with the slide.</p><p>Try it: click the star. Choose <strong>Align Center</strong>. Then choose <strong>Align Middle</strong>. Now it is in the exact middle of the slide.</p>",
             "deck": deck(only("", pics=[sh("star", 3, 6, 7, 7, fill="orange")]), tools=["lineup"]),
             "after": "<p>Center is for left and right. Middle is for up and down.</p>", "cheat": [{"code": "Align with one object", "say": "Lines it up with the slide"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select all three boxes and click Distribute Horizontally. Which box moves?",
             "deck": deck(only("A, B and C", pics=[sh("rect", 2.5, 7.5, 6, 5, text="A", ts=32), sh("rect", 20, 7.5, 6, 5, text="B", ts=32, fill="darkgreen"), sh("rect", 26.8, 7.5, 6, 5, text="C", ts=32, fill="purple")])),
             "options": ["Only B", "Only A", "Only C", "A and C"],
             "answer": 0, "explain": "A is the first and C is the last, so they stay. B moves until the gaps are equal."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Hold [[Shift]] and click", "to select more objects.", "[[Align]] makes a line.", "[[Distribute]] makes gaps equal."],
             "extra": ["Esc", "Crop"],
             "explain": "First select, then align, then distribute."},
            {"type": "code", "title": "Find the mistake: almost in a line",
             "html": "<p>These three circles are <strong>almost</strong> in a row. That looks like a mistake. Put them in one straight row.</p>",
             "deck": deck(TILT, tools=["lineup", "pane", "place"]),
             "hint": "Select all three circles: click one, then hold down Shift and click the others. Click Align, then Align Middle.",
             "checks": [chk("row", "The three circles are in one straight row", "The circles {got}. Select all three, then use Align.", slide=1, of=[K("oval")], min=3, how=["top", "middle", "bottom"]),
                        chk("row", "They are still side by side: Ana, Ben, Chen", "The circles {got}.", slide=1, of=[K("oval")], min=3, gaps="across", order=["Ana", "Ben", "Chen"])],
             "solution": lines([TILT], "[Align Middle, slide 1: Oval 1 + Oval 2 + Oval 3]")},
            {"type": "code", "title": "Your turn: four sports",
             "html": "<p>Make this slide tidy.</p><ul><li>Put the four boxes in one straight row.</li><li>Make the gaps between them equal.</li><li>Keep the order: Swimming, Tennis, Football, Dancing.</li></ul>",
             "deck": deck(SPORT, tools=["lineup", "pane", "place"]),
             "hint": "Select all four boxes. Click Align and Align Middle. Click Align again and choose Distribute Horizontally.",
             "checks": [chk("row", "The four boxes are in one straight row", "The boxes {got}.", slide=1, of=[K("rect")], min=4, how=["top", "middle", "bottom"]),
                        chk("row", "The gaps are equal, and the order is right", "The boxes {got}. Use Distribute Horizontally.", slide=1, of=[K("rect")], min=4, gaps="across", order=["Swimming", "Tennis", "Football", "Dancing"])],
             "solution": lines([SPORT], "[Align Middle, slide 1: Rectangle 1 + Rectangle 2 + Rectangle 3 + Rectangle 4]", "[Distribute Horizontally, slide 1: Rectangle 1 + Rectangle 2 + Rectangle 3 + Rectangle 4]")},
        ]})

    # ---------- Lesson 6 ----------
    house = lambda x, y, g=0: [sh("rect", x + 1.5, y + 4, 9, 6, fill="paleyellow", **({"grp": g} if g else {})), sh("tri", x, y, 12, 4, fill="darkred", **({"grp": g} if g else {})), sh("rect", x + 5, y + 6.5, 2, 3.5, fill="teal", **({"grp": g} if g else {}))]
    HOUSE = only("Our new house", pics=house(3, 6))
    ROOF = only("A house for the birds", pics=[sh("rect", 7, 10, 9, 6, fill="orange"), sh("tri", 18.5, 5.5, 12, 4, fill="darkgreen")])
    LOGO = only("The bicycle club", pics=[sh("oval", 2.6, 5.5, 11, 11, fill="paleblue"), pic("bicycle", x=4.1, y=8, w=8, alt="An orange bicycle"), sh("text", 5.8, 13.6, 4.8, text="Ride on!", ts=20, b=True)])
    out.append({
        "id": "group-shapes", "title": "Group Shapes",
        "summary": "Join a few objects into one, so that you can move, copy and resize them together.",
        "steps": [
            {"type": "learn", "title": "Many objects, one group",
             "html": "<p>This house has three shapes: a wall, a roof and a door. Move one of them, and the house falls apart.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the roof. Hold down <kbd>Shift</kbd> and click the wall and the door. (On a phone, open the <strong>Selection Pane</strong> and tap <strong>+</strong> beside each name.)</li><li>Click <strong>Group</strong>, or press <kbd>Ctrl</kbd> + <kbd>G</kbd>.</li><li>Drag the house to the right side.</li></ol>",
             "terms": [term("Group")], "image": img("group-and-ungroup"), "deck": deck(HOUSE, tools=["group", "pane", "place", "size"]),
             "after": "<p>The whole house moved. Before, there were three frames. Now there is one.</p>",
             "powerpoint": GROUP, "cheat": [{"code": "Ctrl + G", "say": "Groups the selected objects"}]},
            {"type": "quiz", "ask": "Why do people group shapes?",
             "options": ["To move them together and keep them in place", "To make the file smaller", "To hide them in the slide show", "To check the spelling"],
             "answer": 0, "explain": "In a group, every object keeps its place next to the others."},
            {"type": "learn", "title": "Apart again",
             "html": "<p>Do you want to change only one part? Then split the group.</p><!--term-->"
                     "<p>Try it: click the house and click <strong>Ungroup</strong>. Click beside the house. Then click the door, press <kbd>Delete</kbd>, and look: the house is still there.</p>",
             "terms": [term("Ungroup")], "deck": deck(only("No door today", pics=house(11, 6, 1)), tools=["group", "pane", "place", "fill"]),
             "after": "<p>When you are ready, select the parts and group them again.</p>",
             "powerpoint": UNGROUP, "cheat": [{"code": "Ctrl + Shift + G", "say": "Splits a group"}]},
            {"type": "learn", "title": "What can be in a group?",
             "html": "<p>Shapes, text boxes and pictures can be in the same group. That is useful for a picture with its labels.</p><p>A <strong>placeholder</strong> cannot be in a group. If one of the selected boxes is a title or a text placeholder, the Group button does not work.</p>"
                     "<p>Try it: group the tree and its label. Then make the group bigger with a corner handle or the button <strong>Bigger</strong>.</p>",
             "deck": deck(only("In our garden", pics=[pic("tree", x=5, y=6, w=7, alt="A tree with red fruit"), sh("text", 12.6, 9, 5, text="Apple tree", ts=20)]), tools=["group", "pane", "size", "place"]),
             "after": "<p>The label stays beside the tree. Its letters keep their size.</p>", "cheat": [{"code": "Picture + label", "say": "Group them, and the label stays in its place"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "These three shapes are one group. You click the roof and press Delete. What happens?",
             "deck": deck(only("A small house", pics=house(11, 6, 1))),
             "options": ["The whole house is deleted", "Only the roof is deleted", "Only the door is left", "Nothing happens"],
             "answer": 0, "explain": "One click selects the whole group, so Delete takes away everything. Undo brings it back."},
            {"type": "fill", "ask": "Complete the sentences about groups.",
             "code": ["Ctrl + G makes a [[group]].", "A group moves as [[one]].", "A [[placeholder]] cannot", "be in a group."],
             "extra": ["picture", "theme"],
             "explain": "Shapes, text boxes and pictures can be grouped. Placeholders cannot."},
            {"type": "code", "title": "Find the mistake: the roof flew away",
             "html": "<p>Somebody moved the bird house, but forgot the roof. Repair it.</p><ul><li>Put the roof <strong>on top of the wall</strong>, in the middle.</li><li><strong>Group</strong> the roof and the wall, so that it cannot happen again.</li></ul>",
             "deck": deck(ROOF, tools=["group", "lineup", "pane", "place"]),
             "hint": "Drag the roof until it sits on the wall. A red line shows when the middles are in line. Then select both shapes and click Group.",
             "checks": [chk("row", "The roof is above the middle of the wall", "The roof and the wall {got}. Put the roof above the middle of the wall.", slide=1, of=[K("tri"), K("rect")], how="center"),
                        S(1, K("tri"), "The roof sits on the wall", "roof {got} from the wall.", near=K("rect")), chk("group", "The roof and the wall are one group", "The roof and the wall {got}.", slide=1, of=[K("tri"), K("rect")])],
             "solution": lines([ROOF], "[Shape Triangle 2, slide 1: 5.5 cm from the left, 6 cm from the top]", "[Group, slide 1: Rectangle 1 + Triangle 2]")},
            {"type": "code", "title": "Your turn: a sign for the club",
             "html": "<p>The sign of the bicycle club has three parts: a circle, a picture and the words <strong>Ride on!</strong></p><ul><li>Group the three parts.</li><li>Move the sign to the <strong>right side</strong> of the slide. Nothing may fall off the edge.</li></ul>",
             "deck": deck(LOGO, tools=["group", "pane", "place", "lineup"]),
             "hint": "Select all three with Shift + click, or press Ctrl + A when one is selected. Click Group. Then drag the sign to the right.",
             "checks": [chk("group", "The circle, the picture and the words are one group", "The three parts {got}.", slide=1, of=[K("oval"), {"pic": "bicycle"}, K("text")]), S(1, K("oval"), "The sign is on the right side of the slide", "sign {got}.", side="right", inside=True, clear=True),
                        S(1, K("text"), "The words are still on the circle", "text box {got}.", on=K("oval"))],
             "solution": lines([LOGO], "[Group, slide 1: Oval 1 + Bicycle + Text Box 2]", "[Move Oval 1, slide 1: 17 cm right]")},
        ]})

    # ---------- Lesson 7 ----------
    WHY = slide("Why the address matters", "The town or postcode shows the area", "The street and number show the door")
    POST = [first("How a Letter Gets to You", "By Class 7"),
            only("The way of a letter", pics=[sh("round", 1.8, 6.5, 5.8, 3.8, text="Post box", fill="darkblue"), sh("right", 8, 8.6, 1.8, 1.5, fill="orange", line=""), sh("round", 10.2, 8.4, 5.8, 3.8, text="Sorting centre", fill="darkblue"),
                                              sh("right", 16.6, 7, 1.8, 1.5, fill="orange", line=""), sh("round", 18.6, 6.8, 5.8, 3.8, text="Local delivery office", fill="darkblue"), sh("right", 24.8, 9.4, 1.8, 1.5, fill="orange", line="")]), WHY]
    ROW = "Rounded Rectangle 1 + Right Arrow 2 + Rounded Rectangle 3 + Right Arrow 4 + Rounded Rectangle 5 + Right Arrow 6 + Rounded Rectangle 7"
    out.append({
        "id": "section-6-quiz-and-project", "title": "Section 6 Quiz and Project",
        "summary": "Check what you know, then draw a clear diagram with shapes, here and in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>add a text box, and choose between it and a placeholder</li><li>insert a shape and type in it</li><li>change its fill and outline</li><li>put objects in front or at the back</li>"
                     "<li>align objects and make the gaps equal</li><li>group and ungroup</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "Where do you type the title of a slide?",
             "options": ["In the title placeholder", "In a text box at the top", "In a rectangle with no fill", "In a speech bubble"],
             "answer": 0, "explain": "PowerPoint and screen readers find the title in its placeholder. A text box only looks like a title."},
            {"type": "quiz", "ask": "How do you keep a circle round while you drag a corner?",
             "options": ["Hold down Shift", "Hold down Esc", "Press Delete", "Press F5"],
             "answer": 0, "explain": "With Shift, the width and the height change together."},
            {"type": "quiz", "ask": "The newest object on a slide is at the back.", "options": ["True", "False"], "answer": 1,
             "explain": "False. The newest object is in front. Use Send to Back to change that."},
            {"type": "quiz", "ask": "A shape has a pale yellow fill. Which colour is best for its words?",
             "options": ["Black", "White", "Yellow", "Pale blue"],
             "answer": 0, "explain": "Light fill, dark words. The other colours are too close to pale yellow."},
            {"type": "quiz", "ask": "Three boxes are in a row, but one gap is bigger than the other. What do you use?",
             "options": ["Distribute Horizontally", "Align Left", "Bring to Front", "Shape Outline"],
             "answer": 0, "explain": "Distribute makes the gaps equal. Align would only put the boxes in a line."},
            {"type": "quiz", "ask": "How many objects do you need for Distribute?",
             "options": ["Three or more", "Only one", "Two", "Ten or more"],
             "answer": 0, "explain": "With two objects there is only one gap, so there is nothing to make equal."},
            {"type": "quiz", "ask": "A text box and a picture can be in the same group.", "options": ["True", "False"], "answer": 0,
             "explain": "True. Shapes, text boxes and pictures can all be grouped. Only placeholders cannot."},
            {"type": "fill", "ask": "Complete the sentences about diagrams.",
             "code": ["Type words [[in]] a shape.", "[[Align]] the shapes.", "[[Group]] them at the end."],
             "extra": ["Crop", "behind"],
             "explain": "A diagram is clear when the words are inside, the row is straight and nothing can move by accident."},
            {"type": "code", "project": True, "title": "Project: How a letter gets to you",
             "html": "<p>Class 7 wants to show the way of a letter. The diagram on <strong>slide 2</strong> is not ready.</p>"
                     "<ol><li>Add a <strong>Rounded Rectangle</strong> after the last arrow and type <strong>Your home</strong> in it. Make it <strong>5 to 6.5 cm</strong> wide and about <strong>4 cm</strong> high.</li>"
                     "<li>Give <strong>Your home</strong> a different fill from the other boxes. The words must be easy to read.</li>"
                     "<li>Put all four boxes and all three arrows in one straight row (<strong>Align Middle</strong>).</li><li>Make all the gaps equal (<strong>Distribute Horizontally</strong>).</li><li><strong>Group</strong> the whole diagram.</li>"
                     "<li>Run the slide show from slide 1 to the last slide.</li></ol>",
             "deck": deck(*POST, at=2, tools=["draw", "show"]),
             "hint": "Click Shapes, then Rounded Rectangle, and type Your home. Set the Width to 5.8 and the Height to 3.8, and drag it to the right end. Then click one shape, press Ctrl + A to select everything, and use Align two times and Group. Do the slide show last.",
             "checks": [S(2, SAYS("Your home"), "There is a new box that says Your home", "box Your home {got}.", min_w=5, max_w=6.5, fits=True), S(2, SAYS("Your home"), "It has a different fill from the other boxes, and its words are easy to read", "box Your home {got}. Choose another fill, and check the words.", fill=["teal", "deep", "white", "paleyellow", "paleblue", "palegreen", "grey", "yellow", "red", "darkred", "darkgreen", "purple", "black", "orange", "blue", "green"], contrast=4.5),
                        chk("row", "The boxes and arrows are in one straight row", "The boxes and arrows {got}. Select them all, then use Align Middle.", slide=2, of=[K("round"), K("right")], min=7, how="middle"),
                        chk("row", "The gaps are equal, and the order is right", "The boxes and arrows {got}.", slide=2, of=[K("round"), K("right")], min=7, gaps="across", order=["Post box", "Sorting centre", "Local delivery office", "Your home"]),
                        chk("shapes", "The whole diagram is on the slide, below the title", "{got}.", slide=2, of=[K("round"), K("right")], min=7, inside=True, clear=True),
                        chk("group", "The whole diagram is one group", "The boxes and arrows {got}.", slide=2, of=[K("round"), K("right")]), SHOW],
             "solution": lines(POST, "[Insert Rounded Rectangle on slide 2: Your home]", "[Shape Rounded Rectangle 7, slide 2: 5.8 cm wide, 3.8 cm high, 26.6 cm from the left, 7 cm from the top, Fill Dark Green]",
                               f"[Align Middle, slide 2: {ROW}]", f"[Distribute Horizontally, slide 2: {ROW}]", f"[Group, slide 2: {ROW}]", "[Run the slide show from slide 1]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same kind of job in the real program. The practice file is a talk about a class library.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li><strong>Slide 2:</strong> the title is in a text box. Delete the text box and type <strong>Our class library</strong> in the title placeholder.</li>"
                     "<li><strong>Slide 3:</strong> nobody can read the words in the sign. Change the fill or the colour of the words.</li>"
                     "<li><strong>Slide 4:</strong> a big box covers the picture and its label. Send it to the back.</li>"
                     "<li><strong>Slide 5:</strong> add a fourth box that says <strong>Bring it back</strong>, and an arrow before it. Then align everything, make the gaps equal, and group the diagram.</li>"
                     "<li>Press <kbd>F5</kbd> and look at every slide. Then save the file with a clear name.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Your colours and sizes can be different. What matters is that people can read every word, and that the diagram is straight and has equal gaps.</p>"},
        ]})
    return out


POS = [2, 0, 1, 3, 0, 2, 3, 1, 2, 0, 1, 3, 2, 0, 3, 1, 2, 1, 0, 3]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-6.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-6.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
