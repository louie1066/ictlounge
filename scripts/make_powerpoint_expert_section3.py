"""Builds section-3.json and notes-3.json of PowerPoint Expert (Section 3 Draw Your Own Graphics). Run: python3 scripts/make_powerpoint_expert_section3.py   The companies and all data are made up."""
from powerpoint_expert_lib import SAVE_IN, Section, box, chk, deck, ex, fill, first, learn, note, only, practice, q, save_line, saved, shape, sol, task, tip

T = {
    "Merge Shapes": "The command that makes one new shape from two or more shapes.", "Union": "Merge Shapes: one shape from both.", "Combine": "Merge Shapes: one shape, with a hole where the shapes overlap.", "Subtract": "Merge Shapes: the second shape is cut out of the first.",
    "Intersect": "Merge Shapes: only the part where the shapes overlap stays.", "Fragment": "Merge Shapes: the shapes break into pieces.",
    "Edit Points": "The command that shows the corners of a shape, so that you can move them.", "Freeform": "A shape that you draw or change yourself.", "Smooth point": "A point where the line makes a curve.",
    "Icon set": "Icons with the same style, line weight, colour and size.", "Line weight": "How thick a line is, in points.", "SVG": "A picture made of lines and shapes. It stays sharp at every size.",
    "Remove Background": "The command that takes away the part of a photo behind the main thing.", "Cut-out": "The main thing of a photo without its background.",
    "Road map": "A plan on one page: who does what, and when.", "Milestone": "One important day in a plan. It is often shown as a diamond.",
}
REM = {
    1: ["Select the main shape first. It gives its colour, and Subtract cuts the others out of it.", "Merge Shapes is not in PowerPoint for the web."],
    2: ["Intersect and Subtract need shapes that overlap.", "After Fragment, delete the pieces that you do not need."],
    3: ["Select the picture first, then the text.", "After that, the letters are a picture. Give it alt text."],
    4: ["Add points only where you need them.", "Fewer points make a cleaner shape."],
    5: ["Use one icon set for the whole presentation.", "An icon needs a word beside it."],
    6: ["The first guess is never perfect. Look at the edges.", "A cut-out needs a quiet background."],
    7: ["A road map shows weeks or months, not every day.", "One row for each team, not more than five rows."],
}
MERGE = box("Shape Format > Merge Shapes", "Click the first shape. Hold <kbd>Shift</kbd> and click the second one. Then choose a command. Move the mouse over a command to see the result first.")
MERGE2 = box("Shape Format > Merge Shapes > Intersect", "It also works with pictures and with text boxes. If the menu is grey, you have only one object selected.")
LET = box("Insert > Text Box, then Merge Shapes", "Use a thick font, such as <strong>Arial Black</strong>, with 150 pt or more. Make the picture larger than the word. Click the picture first, then the text box.")
EDP = box("Shape Format > Edit Shape > Edit Points", "Drag a black point. Right-click a point for <strong>Add Point</strong>, <strong>Delete Point</strong> and <strong>Smooth Point</strong>. Press <kbd>Esc</kbd> to stop.")
ICO = box("Insert > Icons", "Choose the icons from one collection. Select them all, and set <strong>Graphics Fill</strong>, <strong>Graphics Outline</strong> and the size on <strong>Graphics Format</strong>. The icon library is part of Microsoft 365.")
RBG = box("Picture Format > Remove Background", "Use <strong>Mark Areas to Keep</strong> and <strong>Mark Areas to Remove</strong>. Draw a short line over the area. Then click <strong>Keep Changes</strong>. In some new versions, a window with other buttons opens.")
RMP = box("Insert > Shapes, and Shape Format > Size", "Draw one bar for each job. Type its place and width in the <strong>Format</strong> pane, so that it starts and ends at the right month.")
S = Section(3, "Draw Your Own Graphics", "Detailed notes for PowerPoint Expert Section 3: Merge Shapes, Edit Points, icon sets, cut-outs and road maps, with diagrams, slides to try and practice tasks.", T, REM)


def r(k, n, x, y, w, h, fl="teal", t="", **kw):
    return shape(k, n, x, y, w, h, t, fl, "", **kw)


def own(k, x, y, w, h, alt="", **ad):
    return {"pic": k, "x": x, "y": y, "w": w, "h": h, "alt": alt, **({"ad": ad} if ad else {})}


def lab(n, x, y, t, w=8):
    return shape("text", n, x, y, w, 1.2, t, "", "", ts=20)


TWO = [r("rect", 1, 6, 6, 9, 8), r("oval", 2, 12, 8.5, 8, 8, "orange")]
TAG = {**only("Our price tag", r("round", 1, 6, 6.5, 16, 8, "red"), r("oval", 2, 7.5, 9, 3, 3, "white")), "skin": "bg:paleyellow"}
PIN = [r("oval", 1, 12, 5, 8, 8, "red"), r("diamond", 2, 12.4, 8, 7.2, 9, "red"), r("oval", 3, 14.5, 7.5, 3, 3, "white")]
S.lesson("join-and-cut-shapes", "Join and Cut Shapes", "Make a new shape with Union, Combine and Subtract.", [
    learn("Shapes that nobody else has", "<p>The shape list has no price tag and no map pin. Make them yourself: put simple shapes on top of each other and merge them.</p>", terms=["Merge Shapes", "Union", "Combine", "Subtract"], img="union-combine-subtract", box=MERGE,
          cheat=[("Union", "One shape from both"), ("Combine", "A hole where they overlap"), ("Subtract", "First shape minus second shape")]),
    q("You need a square with a round hole. The square is the first shape and the circle is the second. What do you choose?", ["Subtract", "Union", "Group", "Fit Shape to Text"], "Subtract cuts the second shape out of the first."),
    learn("Try the three commands", "<p>Try it: open <strong>Merge Shapes</strong>. Click <strong>Union</strong> and look. Click <strong>Undo</strong>. Now try <strong>Combine</strong>, and then <strong>Subtract</strong>.</p><p>Change the first shape to the circle and use Subtract again. What is different?</p>", deck=deck(only("A square and a circle", *TWO), tools=["place", "size"], adv=["merge"]),
          after="<p>The first shape stays, and it gives its colour. The order is important.</p>", rem=True),
    q("The first shape is blue, the second is yellow. You choose Union. Which colour has the new shape?", ["Blue", "Yellow", "Green", "It has no colour"], "The new shape takes the look of the shape that you selected first.", title="Predict the result"),
    fill("Complete the commands.", ["Both as one: [[Union]]", "A hole in the middle: [[Combine]]", "Cut one out: [[Subtract]]", "Select [[two]] shapes first."], ["Crop", "no"], "Look at the picture of the three commands if you are not sure."),
    task("Find the mistake: a hole that is not a hole", "<p>The price tag has a white circle. But the slide is yellow, so everybody sees that it is not a real hole.</p><ol><li>Cut the circle out of the red shape with <strong>Subtract</strong>.</li></ol>", deck(TAG, tools=["place"], adv=["merge"]),
         [ex("merged", "The red tag has a real hole", slide=1, op="subtract", fill="red")], sol([TAG], "[Merge, slide 1: Rounded Rectangle 1, Oval 2, Subtract]"), "The red shape is the first one. The white circle is the second one."),
    task("Your turn: a pin for the map", "<p>Thimble Hill needs a pin for its six caf\u00e9s on a map.</p><ol><li>Join <strong>Oval 1</strong> and <strong>Decision 2</strong> with <strong>Union</strong>.</li><li>Cut <strong>Oval 3</strong> out of the new shape with <strong>Subtract</strong>. The new shape is now called <strong>Freeform 1</strong>.</li><li>Save as <strong>map-pin</strong> in the <strong>Work</strong> folder.</li></ol>", deck(only("Find us here", *PIN), tools=["place"], adv=["merge"], save=SAVE_IN),
         [ex("merged", "The pin has a hole", slide=1, op="subtract", fill="red"), ex("merged", "The pin is made of two joined shapes", slide=1, op="subtract", **{"with": "union"}), saved("map-pin")], sol([only("Find us here", *PIN)], "[Merge, slide 1: Oval 1, Decision 2, Union]", "[Merge, slide 1: Freeform 1, Oval 3, Subtract]", save_line("map-pin")), "After Union, open the lists again. First shape: Freeform 1. Second shape: Oval 3.",
         tip=tip("keep the parts", "You cannot take a merged shape apart again. Duplicate the slide first, and keep the old shapes there.")),
], note("Merge Shapes makes one new shape from simple ones. Union joins them, Combine makes a hole where they overlap, and Subtract cuts the second out of the first.", ["Put the shapes on top of each other.", "Click the main shape first.", "Hold <kbd>Shift</kbd> and click the other shape.", "Choose <strong>Shape Format</strong> &gt; <strong>Merge Shapes</strong>.", "Choose Union, Combine or Subtract."], MERGE, "union-combine-subtract",
        ("A ring", "<p>Subtract the small circle from the big one.</p>", deck(only("A ring", r("oval", 1, 11, 6, 10, 10), r("oval", 2, 14, 9, 4, 4, "orange")), tools=["place"], adv=["merge"]), ["First shape: the big circle.", "Second shape: the small one.", "Subtract gives a ring."]),
        ("Covering a part with a white shape", "It shows on every other background.", "Cut it out with Subtract"),
        [practice("Easy", "One hill from two", "<p>Join the two ovals with <strong>Union</strong>.</p>", deck(only("Hills", r("oval", 1, 5, 8, 12, 7, "green"), r("oval", 2, 13, 6, 14, 9, "green")), tools=[], adv=["merge"], save=SAVE_IN), deck(only("Hills", own("fz1", 5, 6, 22, 9, zf="green", mg={"w": 22, "h": 9, "op": "union", "n": {"o": "union", "a": {"s": "oval", "x": 0, "y": 2, "w": 12, "h": 7}, "b": {"s": "oval", "x": 8, "y": 0, "w": 14, "h": 9}}}))), "<p>Now it is one object.</p>"),
         practice("Medium", "A moon", "<p>Make a moon: cut <strong>Oval 2</strong> out of <strong>Oval 1</strong>.</p>", deck(only("Good night", r("oval", 1, 11, 6, 10, 10, "yellow"), r("oval", 2, 15, 5, 9, 9, "blue")), tools=[], adv=["merge"], save=SAVE_IN), deck(only("Good night", own("fz1", 11, 6, 10, 10, zf="yellow", mg={"w": 10, "h": 10, "op": "subtract", "n": {"o": "subtract", "a": {"s": "oval", "x": 0, "y": 0, "w": 10, "h": 10}, "b": {"s": "oval", "x": 4, "y": -1, "w": 9, "h": 9}}}))), "<p>First shape: the yellow one.</p>")]))

LEAF2 = [r("oval", 1, 6, 6, 10, 10, "green"), r("oval", 2, 19, 6, 10, 10, "green")]
VENN = only("Who buys our coffee?", r("oval", 1, 5, 5, 11, 11, "blue"), r("oval", 2, 12, 5, 11, 11, "green"), lab(3, 4.5, 16.6, "Only in the shop", 7), lab(4, 12.6, 16.6, "Both", 3), lab(5, 17.5, 16.6, "Only online", 7))
S.lesson("keep-and-split-shapes", "Keep and Split Shapes", "Use Intersect to keep the middle, and Fragment to get all the pieces.", [
    learn("The part in the middle", "<p>Sometimes the most interesting part is where two shapes overlap. It can be a leaf, or the customers of two shops.</p>", terms=["Intersect", "Fragment"], img="intersect-and-fragment", box=MERGE2,
          cheat=[("Intersect", "Keeps only the overlap"), ("Fragment", "Breaks the shapes into pieces")]),
    q("Two circles overlap. You choose Fragment. How many pieces do you get?", ["Three", "One", "Two", "Four"], "The left part, the middle and the right part."),
    learn("Make a leaf", "<p>Try it: open <strong>Merge Shapes</strong> and click <strong>Intersect</strong>. You get a leaf. Click <strong>Undo</strong>.</p><p>Now click <strong>Fragment</strong>. Drag the pieces apart.</p>", deck=deck(only("Two circles", r("oval", 1, 7, 6, 10, 10, "green"), r("oval", 2, 12, 6, 10, 10, "yellow")), tools=["place", "delete"], adv=["merge"]),
          after="<p>All the pieces have the colour of the first shape. You can give each piece its own colour.</p>", rem=True),
    q("Two shapes lie next to each other and do not touch. You choose Intersect. What is left?", ["Nothing", "Both shapes", "The first shape", "A line between them"], "There is no overlap, so nothing stays. PowerPoint takes both shapes away. Use Undo.", title="Predict the result"),
    fill("Complete the commands.", ["Keep the middle: [[Intersect]]", "Get all pieces: [[Fragment]]", "They must [[overlap]].", "Wrong result? [[Undo]]"], ["Save", "sleep"], "Move the mouse over a command first. PowerPoint shows the result before you click."),
    task("Find the mistake: no leaf", "<p>Emil wants a leaf. He chose Intersect, and everything went away. The circles do not overlap.</p><ol><li>Move <strong>Oval 2</strong> to <strong>11 cm</strong> from the left.</li><li>Then use <strong>Intersect</strong>.</li></ol>", deck(only("Good for the forest", *LEAF2), tools=["place", "exact", "size"], adv=["merge"]),
         [ex("merged", "There is a green leaf", slide=1, op="intersect", fill="green"), chk("exact", "The leaf has the right width", "The leaf {got}.", slide=1, of={"pic": "fz1"}, w=5)], sol([only("Good for the forest", *LEAF2)], "[Shape Oval 2, slide 1: 11 cm from the left]", "[Merge, slide 1: Oval 1, Oval 2, Intersect]"), "Select Oval 2 and type 11 in the Format pane. Then open Merge Shapes."),
    task("Your turn: customers in the shop and online", "<p>The two circles show customers in the shop and online. The middle shows people who do both.</p><ol><li>Use <strong>Fragment</strong> with <strong>Oval 1</strong> first and <strong>Oval 2</strong> second.</li><li>Open <strong>Shape Fill</strong>. Give the middle piece, <strong>Freeform 2</strong>, the colour <strong>Yellow</strong>.</li><li>Give the right piece, <strong>Freeform 3</strong>, the colour <strong>Green</strong>.</li><li>Save as <strong>customers</strong> in the <strong>Work</strong> folder.</li></ol>", deck(VENN, tools=["place"], adv=["merge", "freeform"], save=SAVE_IN),
         [ex("merged", "There are three pieces", slide=1, op="fragment", n=3), chk("adv", "The middle is yellow", "{got}.", key="zf", is_="yellow", slide=1, of={"pic": "fz2"}), chk("adv", "The right piece is green", "{got}.", key="zf", is_="green", slide=1, of={"pic": "fz3"}), saved("customers")],
         sol([VENN], "[Merge, slide 1: Oval 1, Oval 2, Fragment]", "[Set Freeform 2, slide 1: Fill color Yellow]", "[Set Freeform 3, slide 1: Fill color Green]", save_line("customers")), "Freeform 1 is on the left, 2 is in the middle and 3 is on the right.",
         tip=tip("say what the middle means", "In a diagram with two circles, always write one word under the middle part. Without it, everybody guesses.")),
], note("Intersect keeps only the overlap. Fragment breaks the shapes into pieces that you can move and colour.", ["Move the shapes until they overlap.", "Select the first shape, then the second.", "Choose <strong>Intersect</strong> to keep the middle.", "Choose <strong>Fragment</strong> to get all the pieces.", "Delete the pieces you do not need."], MERGE2, "intersect-and-fragment",
        ("Half a circle", "<p>Intersect the circle with the rectangle.</p>", deck(only("Half a circle", r("oval", 1, 10, 6, 10, 10, "orange"), r("rect", 2, 8, 6, 14, 5, "blue")), tools=["place"], adv=["merge"]), ["First: the circle.", "Second: the rectangle.", "The upper half stays."]),
        ("Intersect without an overlap", "Everything goes away.", "Move the shapes together first"),
        [practice("Easy", "The upper half", "<p>Keep only the upper half of the circle with <strong>Intersect</strong>. The circle is the first shape.</p>", deck(only("Sunrise", r("oval", 1, 11, 6, 10, 10, "yellow"), r("rect", 2, 9, 6, 14, 5, "blue")), tools=[], adv=["merge"], save=SAVE_IN), deck(only("Sunrise", own("fz1", 11, 6, 10, 5, zf="yellow", mg={"w": 10, "h": 5, "op": "intersect", "n": {"o": "intersect", "a": {"s": "oval", "x": 0, "y": 0, "w": 10, "h": 10}, "b": {"s": "rect", "x": -2, "y": 0, "w": 14, "h": 5}}}))), "<p>It has the colour of the first shape.</p>")]))

WORD = own("letters", 4, 6, 26, 9, "", lw="CAFE", zf="orange")
BEANS = own("beanphoto", 2.5, 4.8, 29, 12, "Coffee beans")


def cut(w, photo, x, y, wd, h, px, py, pw, ph, alt):   # letters with a photo in them, as the merge makes them
    return own("fz1", x, y, wd, h, alt, mg={"w": wd, "h": h, "op": "intersect", "n": {"o": "intersect", "a": {"s": "photo", "x": px - x, "y": py - y, "w": pw, "h": ph}, "b": {"s": "abc", "t": w, "x": 0, "y": 0, "w": wd, "h": h}}}, zp={"k": photo, "x": round((px - x) / wd, 2), "y": round((py - y) / h, 2), "w": round(pw / wd, 2), "h": round(ph / h, 2)})


S.lesson("pictures-inside-letters", "Pictures inside Letters", "Fill a big word with a picture.", [
    learn("One word, one picture", "<p>A big word with coffee beans inside is a strong start for a talk. It needs only one text box, one picture and one command.</p>", img="a-picture-inside-letters", box=LET,
          cheat=[("Picture first, then text", "The order for Intersect"), ("A thick font", "More of the picture is visible")]),
    q("You select the text first and then the picture. You choose Intersect. What do you get?", ["Letters in one colour, without the picture", "A picture in the letters, as you wanted", "A picture without letters", "Two pictures"], "The first object gives the look. So click the picture first."),
    learn("Try it", "<p>Try it: open <strong>Merge Shapes</strong>. Choose <strong>Bean photo</strong> as the first shape and <strong>Big letters</strong> as the second. Click <strong>Intersect</strong>.</p><p>Undo it, and change the word in <strong>Shape Fill</strong> first.</p>", deck=deck(only("", BEANS, WORD), tools=["place", "order"], adv=["merge", "freeform"]),
          after="<p>The letters are a picture now. Nobody can correct a spelling mistake in them. So check the word before you merge.</p>", rem=True),
    q("Which font works best for a picture inside letters?", ["A very thick one", "A very thin one", "A handwriting font", "The smallest one"], "Thick letters have more space for the picture.", title="Predict the result"),
    fill("Complete the steps.", ["1. Write a [[short]] word.", "2. Click the [[picture]].", "3. Then click the [[text]].", "4. Choose [[Intersect]].", "5. Write the [[alt]] text."], ["Union", "long"], "A screen reader cannot read letters in a picture. The alt text says the word."),
    task("Find the mistake: the picture is gone", "<p>Nadia merged the letters with the picture, and the picture was gone. She clicked the letters first.</p><ol><li>Do it in the right order: <strong>Bean photo</strong> first, <strong>Big letters</strong> second.</li><li>Choose <strong>Intersect</strong>.</li></ol>", deck(only("", BEANS, WORD), tools=["place"], adv=["merge"]),
         [ex("merged", "The beans are inside the word CAFE", slide=1, op="intersect", photo="beanphoto", letters="CAFE")], sol([only("", BEANS, WORD)], "[Merge, slide 1: Bean photo, Big letters, Intersect]"), "Look at the first list in the box. It must say Bean photo."),
    task("Your turn: a start slide", "<ol><li>Open <strong>Shape Fill</strong> and change the word to <strong>BEANS</strong>.</li><li>Put the photo into the letters.</li><li>Give the new object the alt text <strong>The word BEANS, filled with coffee beans</strong>.</li><li>Save as <strong>start-slide</strong> in the <strong>Work</strong> folder.</li></ol>", deck(only("", BEANS, WORD), tools=["place", "alt"], adv=["freeform", "merge"], save=SAVE_IN),
         [ex("merged", "The beans are inside the word BEANS", slide=1, op="intersect", photo="beanphoto", letters="BEANS"), ex("altwords", "It has alt text with the word BEANS", slide=1, of={"pic": "fz1"}, has=["BEANS"]), saved("start-slide")],
         sol([only("", BEANS, WORD)], "[Set Big letters, slide 1: Words BEANS]", "[Merge, slide 1: Bean photo, Big letters, Intersect]", "[Description of Freeform 1, slide 1: The word BEANS, filled with coffee beans]", save_line("start-slide")), "Change the word first. After the merge, it is a picture.",
         tip=tip("letters that you can still change", "Do you want to change the word later? Then use <strong>Shape Format</strong> &gt; <strong>Text Fill</strong> &gt; <strong>Picture</strong>. The text stays text.")),
], note("Put a picture into big letters with Intersect. Click the picture first and the text second.", ["Type a short word in a thick font, 150 pt or more.", "Insert a picture that is larger than the word.", "Click the picture, hold <kbd>Shift</kbd>, click the text box.", "Choose <strong>Merge Shapes</strong> &gt; <strong>Intersect</strong>.", "Write alt text with the word."], LET, "a-picture-inside-letters",
        ("The finished word", "<p>Move it and make it larger. The picture stays inside.</p>", deck(only("", cut("CAFE", "beanphoto", 4, 6, 26, 9, 2.5, 4.8, 29, 12, "The word CAFE, filled with coffee beans")), tools=["place", "size"]), ["It is one object.", "The picture fills each letter.", "The alt text says the word."]),
        ("Putting a long sentence into it", "Nobody can read it.", "One short word"),
        [practice("Easy", "TEA", "<p>Change the word to <strong>TEA</strong> and give it the colour <strong>Green</strong>.</p>", deck(only("", WORD), tools=[], adv=["freeform"]), deck(only("", {**WORD, "ad": {"lw": "TEA", "zf": "green"}})), "<p>Now it is still text.</p>"),
         practice("Medium", "CAFE with beans", "<p>Put the photo into the letters.</p>", deck(only("", BEANS, WORD), tools=[], adv=["merge"], save=SAVE_IN), deck(only("", cut("CAFE", "beanphoto", 4, 6, 26, 9, 2.5, 4.8, 29, 12, "The word CAFE, filled with coffee beans"))), "<p>First shape: Bean photo.</p>")]))

BUMP = only("We sell more every month", own("fz1", 4, 6, 20, 9, "A blue area that goes up", zf="blue", pts=[[0, 0.9], [0.5, 0.95], [1, 0], [1, 1], [0, 1]]))
SIGN = only("This way to the roastery", r("rect", 1, 5, 7, 15, 5, "green"))
S.lesson("edit-points", "Edit Points: Change Any Shape", "Move, add and smooth the corners of a shape.", [
    learn("Every shape is made of points", "<p>A rectangle is four points with lines between them. When you move one point, you get a new shape.</p>", terms=["Edit Points", "Freeform", "Smooth point"], img="edit-points", box=EDP,
          cheat=[("Edit Shape > Edit Points", "Shows the black points"), ("Right-click a point", "Add, delete or smooth it")]),
    q("You move the top left point of a rectangle to the right. What do you get?", ["A shape with one sloping side", "A rectangle with more width", "A circle", "Two shapes"], "Only this corner moves. The two lines at this corner follow."),
    learn("Move the points", "<p>Try it: open <strong>Edit Points</strong>. Drag point 2 down. Then choose point 2 in the list and click <strong>Smooth Point</strong>.</p><p>Click <strong>Add Point</strong> and drag the new point.</p>", deck=deck(only("A rectangle", r("rect", 1, 7, 6, 16, 9, "blue")), tools=["place"], adv=["points", "freeform"]),
          after="<p>After the first change, the shape has a new name: Freeform. PowerPoint does the same.</p>", rem=True),
    q("A shape has five points. You delete one. How many sides has the new shape?", ["Four", "Five", "Six", "None"], "Between two points there is always one line. Four points make four sides.", title="Predict the result"),
    fill("Complete the commands.", ["See the points: [[Edit]] Points", "One more corner: [[Add]] Point", "A curve: [[Smooth]] Point", "One corner less: [[Delete]] Point"], ["Print", "Copy"], "In PowerPoint, right-click exactly on the point."),
    task("Find the mistake: a dip in the line", "<p>The blue area should go up in a straight line. One point in the middle pulls it down.</p><ol><li>Delete <strong>point 2</strong>.</li></ol>", deck(BUMP, tools=["place"], adv=["points"]),
         [ex("corners", "The shape has four points and goes straight up", slide=1, n=4, at=[[4, 14.1], [24, 6]])], sol([BUMP], "[Edit Points, slide 1: Freeform 1, delete 2]"), "Choose Point 2 in the list. Then click Delete Point."),
    task("Your turn: a sign that points to the right", "<p>Make a sign with a tip on the right side.</p><ol><li>Choose <strong>point 2</strong> of the rectangle and click <strong>Add Point</strong>. The new point 3 is in the middle of the right side.</li><li>Move point 3 to <strong>24 cm</strong> from the left. It stays at <strong>9.5 cm</strong> from the top.</li><li>Save as <strong>sign</strong> in the <strong>Work</strong> folder.</li></ol>", deck(SIGN, tools=["place"], adv=["points", "freeform"], save=SAVE_IN),
         [ex("corners", "The sign has five points and a tip at 24 cm", slide=1, n=5, at=[[24, 9.5], [20, 7], [20, 12]]), saved("sign")], sol([SIGN], "[Edit Points, slide 1: Rectangle 1, add after 2 at 24, 9.5]", save_line("sign")), "Point 2 is at the top right. A new point comes after it.",
         tip=tip("trace a picture", "Put a photo on the slide and draw over it with <strong>Insert</strong> &gt; <strong>Shapes</strong> &gt; <strong>Freeform</strong>. Correct the line with Edit Points. Then delete the photo.")),
], note("Edit Points shows the corners of a shape. You can move, add, delete and smooth them.", ["Select the shape.", "Choose <strong>Shape Format</strong> &gt; <strong>Edit Shape</strong> &gt; <strong>Edit Points</strong>.", "Drag a black point.", "Right-click a point to add, delete or smooth it.", "Press <kbd>Esc</kbd>."], EDP, "edit-points",
        ("A hill", "<p>The point at the top is smooth.</p>", deck(only("A hill", own("fz1", 8, 6, 16, 8, "A green hill", zf="green", pts=[[0.5, 0, 1], [1, 1], [0, 1]])), tools=["place"], adv=["points"]), ["Three points only.", "Point 1 is smooth.", "Make it a corner again: it becomes a triangle."]),
        ("Adding many points", "The line gets bumps, and it is hard to repair.", "Use few points"),
        [practice("Easy", "A sloping roof", "<p>Move <strong>point 1</strong> of the rectangle to <strong>9 cm</strong> from the top.</p>", deck(only("Roof", r("rect", 1, 8, 6, 14, 8, "red")), tools=[], adv=["points"]), deck(only("Roof", own("fz1", 8, 6, 14, 8, zf="red", pts=[[0, 0.375], [1, 0], [1, 1], [0, 1]]))), "<p>Type 9 in the second box.</p>"),
         practice("Medium", "A round top", "<p>Make <strong>point 1</strong> of the triangle a smooth point.</p>", deck(only("A hill", r("tri", 1, 8, 6, 16, 8, "green")), tools=[], adv=["points"]), deck(only("A hill", own("fz1", 8, 6, 16, 8, zf="green", pts=[[0.5, 0, 1], [1, 1], [0, 1]]))), "<p>Point 1 is at the top.</p>")]))


def ic(k, x, y=7, w=4, **ad):
    return own("ic_" + k, x, y, w, w, "", **ad)


WAYS = only("Four ways to get our coffee", ic("shop", 4), ic("van", 11), ic("cup", 18, gst="solid", ico="red"), ic("clock", 25), lab(1, 4.5, 12, "In the shop", 5), lab(2, 11.4, 12, "By van", 4), lab(3, 18.4, 12, "In a cafe", 4), lab(4, 24.7, 12, "At any time", 5))
GOOD = only("What makes our coffee good", ic("leaf", 5, 6, 5, iw=4, ico="red"), lab(1, 5.8, 12, "Clean farms", 5), lab(2, 14.6, 12, "Good beans", 5), lab(3, 23.6, 12, "Slow roasting", 5))
S.lesson("an-icon-set", "An Icon Set That Belongs Together", "Give all the icons one style, one weight, one colour and one size.", [
    learn("Small pictures, big mess", "<p>Icons from five websites have five styles. It looks as if five people made the slide. A professional uses one set.</p>", terms=["Icon set", "Line weight", "SVG"], img="an-icon-set", box=ICO,
          cheat=[("Style, weight, colour, size", "The four things that must be the same"), ("Graphics Format", "The tab for icons")]),
    q("Which icon belongs to a set of thin green line icons?", ["A thin green line icon of the same size", "A solid green icon", "A thick green line icon of the same size", "A photo of a cup"], "Style, weight, colour and size are the same."),
    learn("From mixed to matching", "<p>Try it: open <strong>Icons</strong>. Choose an icon in the list <strong>Object</strong> and change its style, line weight and colour.</p><p>Then click <strong>Give This Look to All Icons</strong>. PowerPoint has no button like this. There, select all the icons and change them together.</p>", deck=deck(only("Three icons", ic("cup", 4, 6, 6, ico="red", iw=5), ic("van", 13, 8, 3, gst="solid", ico="blue"), ic("leaf", 20, 6, 5)), tools=["size", "place"], adv=["icons"]),
          after="<p>Now they look like one family.</p>", rem=True),
    q("There is a small van beside your phone number, and no words. What do people think?", ["They must guess: a delivery? a taxi? a repair?", "Everybody knows that it means delivery", "They do not see it", "They call at once"], "An icon helps the eye, but a word gives the meaning. Use both.", title="Predict the result"),
    fill("Complete the rules for an icon set.", ["One [[style]]: line or solid", "One line [[weight]]", "One [[colour]]", "One [[size]]", "A [[word]] beside it"], ["song", "photo"], "You can check the size on the Graphics Format tab, at the right."),
    task("Find the mistake: one is different", "<p>One of the four icons does not belong to the set.</p><ol><li>Give it the style <strong>Line</strong> and the colour <strong>Dark Teal</strong>, like the others.</li></ol>", deck(WAYS, tools=["size", "place"], adv=["icons"]),
         [ex("iconset", "The four icons look like one set", slide=1, of=["shop", "van", "cup", "clock"], want={"gst": "line", "ico": "teal", "iw": 2})], sol([WAYS], "[Set Cup icon, slide 1: Style Line; Icon color Dark Teal]"), "It is the red one. Choose it in the list Object."),
    task("Your turn: three reasons", "<ol><li>Insert the icons <strong>Bean</strong> and <strong>Clock</strong>.</li><li>Move Bean to <strong>14.5 cm</strong> and Clock to <strong>24 cm</strong> from the left. Both are <strong>6 cm</strong> from the top.</li><li>All three icons: style <strong>Line</strong>, weight <strong>3 pt</strong>, colour <strong>Green</strong>, size <strong>5 x 5 cm</strong>.</li><li>Save as <strong>three-reasons</strong> in the <strong>Work</strong> folder.</li></ol>",
         deck(GOOD, tools=["size", "place", "exact"], adv=["icons"], ad={"icl": ["bean", "clock", "jar"]}, save=SAVE_IN),
         [ex("iconset", "Three icons, all with the same look", slide=1, of=["leaf", "bean", "clock"], want={"gst": "line", "ico": "green", "iw": 3, "w": 5}), chk("exact", "The bean is in its place", "The bean {got}.", slide=1, of={"pic": "ic_bean"}, x=14.5, y=6), chk("exact", "The clock is in its place", "The clock {got}.", slide=1, of={"pic": "ic_clock"}, x=24, y=6), saved("three-reasons")],
         sol([GOOD], "[Insert Icon, slide 1: Bean, 14.5, 6]", "[Insert Icon, slide 1: Clock, 24, 6]", "[Set Leaf icon, slide 1: Line weight 3 pt; Icon color Green]", "[Look of Leaf icon to all icons, slide 1]", save_line("three-reasons")), "Repair the leaf first: it already has the right size. Then give its look to all icons.",
         tip=tip("make a slide of icons", "Put twenty icons of one set on a hidden slide in your template. Then everybody in the company uses the same ones.")),
], note("Icons belong together when style, line weight, colour and size are the same.", ["Choose all the icons from one collection.", "Select them together.", "Set the fill, the outline and the weight.", "Type the same height for all.", "Write a word beside each one."], ICO, "an-icon-set",
        ("A finished set", "<p>Four icons, one look.</p>", deck(only("Our service", *[ic(k, 4 + n * 7, 7, 4, ico="blue") for n, k in enumerate(("cup", "van", "shop", "clock"))]), tools=["size"], adv=["icons"]), ["All are line icons.", "All have 2 pt and blue.", "All are 4 x 4 cm."]),
        ("Taking icons from an image search", "They have other styles, and often you may not use them.", "Use Insert > Icons, or a set with a free licence"),
        [practice("Easy", "Make it green", "<p>Give the van the colour <strong>Green</strong>.</p>", deck(only("We deliver", ic("van", 14, 7, 5)), tools=[], adv=["icons"]), deck(only("We deliver", ic("van", 14, 7, 5, ico="green"))), "<p>The colour is in the box Icons.</p>"),
         practice("Medium", "Two of a kind", "<p>Give the jar the look of the leaf.</p>", deck(only("Fresh and clean", ic("leaf", 8, 7, 5, ico="green", iw=3), ic("jar", 19, 8, 3, gst="solid", ico="orange")), tools=["size"], adv=["icons"]), deck(only("Fresh and clean", ic("leaf", 8, 7, 5, ico="green", iw=3), ic("jar", 19, 8, 5, ico="green", iw=3))), "<p>Choose the leaf, then give its look to all icons.</p>")]))

CUP = own("cupphoto", 4, 5.5, 18, 12, "A red cup of coffee with a spoon")
BADCUP = {**CUP, "ad": {"rb": {"k": [], "r": []}}}
BAG = own("bagphoto", 8, 5, 18, 12, "A brown bag of coffee with a green bean on the label")
S.lesson("remove-the-background", "Remove the Background of a Photo", "Cut out the main thing and correct the edges.", [
    learn("Only the cup", "<p>A photo has a wall, a table and a lamp. You need only the cup. PowerPoint can take the rest away. But it only guesses, so you must help.</p>", terms=["Remove Background", "Cut-out"], img="remove-background", box=RBG,
          cheat=[("Purple", "This part goes away"), ("Mark Areas to Keep", "Bring a part back"), ("Mark Areas to Remove", "Take a part away")]),
    q("The handle of the cup is purple. What does this mean?", ["It will go away", "It will stay", "It is the most important part", "The photo is broken"], "Purple parts go away. Use Mark Areas to Keep on the handle."),
    learn("Help the program", "<p>Try it: open <strong>Remove Background</strong> and click the button. The spoon is purple, and the lamp is not. Both are wrong.</p><p>Click <strong>Mark Areas to Keep</strong> and then the spoon. Click <strong>Mark Areas to Remove</strong> and then the lamp.</p>", deck=deck(only("Take a break", CUP), tools=["place", "size"], adv=["removebg"]),
          after="<p>The result is on the slide at once. In PowerPoint, click <strong>Keep Changes</strong>.</p>", rem=True),
    q("Which photo is easiest to cut out?", ["A red cup in front of a white wall", "A white cup in front of a white wall", "A cat in long grass", "Twenty people in a street"], "Strong colours and a quiet background help. Hair and grass are hard.", title="Predict the result"),
    fill("Complete the steps.", ["1. [[Remove]] Background", "2. Look at the [[purple]] parts.", "3. Mark areas to [[keep]].", "4. Mark areas to [[remove]].", "5. [[Keep]] Changes"], ["green", "Print"], "Zoom in and look at the edges before you finish."),
    task("Find the mistake: a cup without a spoon", "<p>Tom clicked the button and did not look. The spoon is gone, and a lamp hangs in the air.</p><ol><li>Keep the <strong>spoon</strong>.</li><li>Remove the <strong>lamp</strong>.</li></ol>", deck(only("Take a break", BADCUP), tools=["place"], adv=["removebg"]),
         [ex("cutout", "The cup and the spoon are there, and nothing else", slide=1, photo="cupphoto")], sol([only("Take a break", BADCUP)], "[Remove Background, slide 1: Cup photo; keep spoon; remove lamp]"), "Choose the tool first. Then click the part, or its button."),
    task("Your turn: a bag for the online shop", "<ol><li>Remove the background of the photo.</li><li>Only the bag and its label may stay.</li><li>Move the photo to <strong>14 cm</strong> from the left.</li><li>Save as <strong>shop-bag</strong> in the <strong>Work</strong> folder.</li></ol>", deck(only("New: Morning Roast", BAG), tools=["place", "exact", "size"], adv=["removebg"], save=SAVE_IN),
         [ex("cutout", "Only the bag and its label are there", slide=1, photo="bagphoto"), chk("exact", "The photo is in its place", "The photo {got}.", slide=1, of={"pic": "bagphoto"}, x=14), saved("shop-bag")],
         sol([only("New: Morning Roast", BAG)], "[Remove Background, slide 1: Bag photo; keep label; remove plant]", "[Picture Bag photo, slide 1: 14 cm from the left]", save_line("shop-bag")), "The label is purple at first, and the plant is not.",
         tip=tip("keep it honest", "A cut-out is fine for a cup. Do not use it to put people into places where they never were.")),
], note("Remove Background makes a cut-out. Purple parts go away. You correct the guess with two pens.", ["Select the photo.", "Choose <strong>Picture Format</strong> &gt; <strong>Remove Background</strong>.", "Draw with <strong>Mark Areas to Keep</strong> over parts that must stay.", "Draw with <strong>Mark Areas to Remove</strong> over parts that must go.", "Choose <strong>Keep Changes</strong>."], RBG, "remove-background",
        ("A good cut-out", "<p>Only the cup and the spoon are left.</p>", deck({**only("Take a break", {**CUP, "ad": {"rb": {"k": ["spoon"], "r": ["lamp"]}}}), "skin": "bg:paleyellow"}, tools=["place", "size"], adv=["removebg"]), ["The background of the slide shows through.", "The photo is still the same size.", "Discard All Changes brings the wall back."]),
        ("Taking the first guess", "Parts are missing, or bits of the wall are left.", "Zoom in and mark the areas"),
        [practice("Easy", "Everything back", "<p>Bring the whole photo back.</p>", deck(only("Our cup", BADCUP), tools=[], adv=["removebg"]), deck(only("Our cup", CUP)), "<p>Discard All Changes does it.</p>"),
         practice("Medium", "Only the cup", "<p>Remove the background. The cup and the spoon stay.</p>", deck(only("Our cup", CUP), tools=[], adv=["removebg"]), deck(only("Our cup", {**CUP, "ad": {"rb": {"k": ["spoon"], "r": ["lamp"]}}})), "<p>One area to keep, one area to remove.</p>")]))

MX = [7, 13.5, 20, 26.5]
HEADS = [shape("rect", k + 1, MX[k], 5, 6.5, 1.4, m, "deep", "white", ts=18) for k, m in enumerate(["January", "February", "March", "April"])]


def bar(n, x, y, w, t, f):
    return shape("rect", n, x, y, w, 2, t, f, "deep", ts=18, tc="black" if f in ("paleblue", "palegreen", "paleyellow") else "white")


def names(*rows):
    return [lab(5 + k, 1.6, 7.6 + k * 3, t, 5) for k, t in enumerate(rows)]


PLAN = only("Station Road opens on 26 April", *HEADS, *names("Shop", "Team", "Menu"), bar(8, 7, 7.2, 13, "Build and paint", "paleblue"), bar(9, 13.5, 10.2, 13, "Find and train people", "palegreen"), bar(10, 13.5, 13.2, 9.75, "Test the menu", "paleyellow"))
PLANOK = only("Station Road opens on 26 April", *HEADS, *names("Shop", "Team", "Menu"), bar(8, 7, 7.2, 13, "Build and paint", "paleblue"), bar(9, 13.5, 10.2, 13, "Find and train people", "palegreen"), bar(10, 20, 13.2, 9.75, "Test the menu", "paleyellow"))
NEWP = only("The online shop starts in April", *HEADS, *names("Website", "Photos", "Boxes"), bar(8, 7, 7.2, 19.5, "Build and test", "paleblue"), bar(9, 7, 10.2, 6.5, "Take photos", "palegreen"), bar(10, 7, 13.2, 6.5, "Order", "paleyellow"))
S.lesson("a-road-map", "A Road Map on One Slide", "Show who does what, and when.", [
    learn("The whole plan at a glance", "<p>Managers ask: when are you ready, and who does what? A road map answers both questions on one slide.</p>", terms=["Road map", "Milestone"], img="a-road-map", box=RMP,
          cheat=[("Row", "One team or one topic"), ("Bar", "Its length is the time"), ("Diamond", "One important day")]),
    q("A job starts in February and ends in March. Each month is 6.5 cm wide. How wide is its bar?", ["13 cm", "6.5 cm", "19.5 cm", "3 cm"], "Two months: 2 x 6.5 = 13 cm. When the length is right, people can trust the picture."),
    learn("Read the plan", "<p>Try it: select <strong>Rectangle 9</strong> and look at its place in the Format pane. February starts at 13.5 cm. Make the bar longer: how wide is it when the job ends in April?</p>", deck=deck(PLANOK, tools=["place", "size", "exact"]),
          after="<p>From the start of February to the end of April are three months: 19.5 cm.</p>", rem=True),
    q("Your plan has 45 jobs. How do you show it to the managers?", ["Four rows with the big jobs, and a list of all jobs in the appendix", "45 rows with small letters, so that every job is on the slide", "45 slides", "Only the last job"], "A road map is an overview. The details are for the team.", title="Predict the result"),
    fill("Complete the rules for a road map.", ["One [[row]] for each team", "Long bar = long [[time]]", "A [[diamond]] is one day", "Three to [[five]] rows"], ["song", "fifty"], "The title says the end: what is ready, and when."),
    task("Find the mistake: too early", "<p>The team tests the menu in <strong>March and April</strong>. But the bar <strong>Test the menu</strong> starts in February.</p><ol><li>Move the bar to the start of March, at <strong>20 cm</strong> from the left.</li><li>Do not change its width.</li></ol>", deck(PLAN, tools=["place", "size", "exact"]),
         [chk("exact", "The bar starts in March", "The bar {got}.", slide=1, of={"id": 10}, x=20, y=13.2, w=9.75)], sol([PLAN], "[Shape Rectangle 10, slide 1: 20 cm from the left]"), "Select the bar and type 20 in the Format pane."),
    task("Your turn: finish the road map", "<p>Each month is <strong>6.5 cm</strong> wide. January starts at 7 cm, February at 13.5 cm, March at 20 cm and April at 26.5 cm.</p><ol><li><strong>Take photos</strong> is in February and March. Move the bar and change its width.</li><li><strong>Order</strong> is only in March. Move the bar.</li><li>Insert the shape <strong>Decision</strong> for the first day. It is <strong>2 x 2 cm</strong>, <strong>27 cm</strong> from the left and <strong>16 cm</strong> from the top. Fill: <strong>Red</strong>.</li><li>Save as <strong>road-map</strong> in the <strong>Work</strong> folder.</li></ol>",
         deck(NEWP, tools=["place", "size", "exact", "shape", "fill"], shapes=["diamond", "rect"], save=SAVE_IN),
         [chk("exact", "Take photos is in February and March", "The bar {got}.", slide=1, of={"id": 9}, x=13.5, w=13), chk("exact", "Order is in March", "The bar {got}.", slide=1, of={"id": 10}, x=20, w=6.5), chk("exact", "The first day is a red diamond in April", "The diamond {got}.", slide=1, of={"kind": "diamond"}, x=27, y=16, w=2, h=2, fill="red"), saved("road-map")],
         sol([NEWP], "[Shape Rectangle 9, slide 1: 13 cm wide, 13.5 cm from the left]", "[Shape Rectangle 10, slide 1: 20 cm from the left]", "[Insert Decision on slide 1]", "[Shape Decision 11, slide 1: 2 cm wide, 2 cm high, 27 cm from the left, 16 cm from the top, Fill Red]", save_line("road-map")), "Two months are 13 cm. Type the numbers in the Format pane.",
         tip=tip("add a line for today", "In a meeting, draw a thin red line at today\u2019s date. Everybody sees at once what is late.")),
], note("A road map shows a plan on one page. Rows are teams, bars are jobs and diamonds are important days.", ["Write the months at the top, all with the same width.", "Make one row for each team.", "Draw a bar from the start to the end of each job.", "Mark important days with a diamond.", "Say the end in the title."], RMP, "a-road-map",
        ("A finished plan", "<p>Three teams and four months.</p>", deck(PLANOK, tools=["place", "size", "exact"]), ["Shop: January and February.", "Team: February and March.", "Menu: March to the middle of April."]),
        ("Bars with any length", "People read the length as time, so the picture is wrong.", "Type the width"),
        [practice("Easy", "One month", "<p>The job <strong>Print</strong> takes only January. Make the bar <strong>6.5 cm</strong> wide.</p>", deck(only("New menu", *HEADS, bar(5, 7, 7.2, 13, "Print", "paleblue")), tools=["size", "exact"]), deck(only("New menu", *HEADS, bar(5, 7, 7.2, 6.5, "Print", "paleblue"))), "<p>One month is 6.5 cm.</p>"),
         practice("Medium", "Later", "<p>The job <strong>Print</strong> moves to April. Move the bar.</p>", deck(only("New menu", *HEADS, bar(5, 7, 7.2, 6.5, "Print", "paleblue")), tools=["place", "exact"]), deck(only("New menu", *HEADS, bar(5, 26.5, 7.2, 6.5, "Print", "paleblue"))), "<p>April starts at 26.5 cm.</p>")]))

W1 = {**first("Bring it here, use it again", "Wren Street Recycling Centre")}
W2 = only("What you can bring", ic("paper", 5, 6, 5, gst="solid", ico="orange"), lab(1, 6.2, 12, "Paper", 4), lab(2, 15.4, 12, "Cans", 4), lab(3, 24.2, 12, "Glass", 4))
W3 = only("", own("canphoto", 2.5, 4.8, 29, 12, "Many cans"), own("letters", 4, 6, 26, 9, "", lw="CANS", zf="orange"))
W4 = only("Glass bottles: take off the cap", own("bottlephoto", 4, 5.5, 18, 12, "A green bottle with a blue cap"))
W5 = only("Come in here", r("round", 1, 5, 6, 15, 8, "green"), r("oval", 2, 7, 8, 4, 4, "white"))
S.lesson("section-3-quiz-and-project", "Section 3 Quiz and Project", "Test yourself, then draw the graphics for a recycling centre.", [
    learn("What you can do now", "<p>Now you can:</p><ul><li>join, cut and split shapes</li><li>put a picture into letters</li><li>change a shape with its points</li><li>make an icon set</li><li>cut out a photo and draw a road map</li></ul><p>This lesson has a short quiz and a project.</p>"),
    q("Which command makes one shape from two and keeps everything?", ["Union", "Intersect", "Subtract", "Fragment"], "Union joins the shapes."),
    q("With Subtract, it does not matter which shape you select first.", False, "The first shape stays. The second is cut out of it."),
    q("What is the best way to get a leaf from two circles?", ["Move them so that they overlap, then Intersect", "Union, then Smooth Point", "Group them", "Combine them, and then save them as a picture"], "The overlap of two circles has the shape of a leaf."),
    q("You put a picture into the word SALE. A week later you want the word SALES. What do you do?", ["Make it again, because the letters are now a picture", "Click behind the last letter and type an S", "Use Find and Replace", "Use Spelling"], "After the merge, the letters are not text any more."),
    q("What must be the same in an icon set?", ["Style, weight, colour and size", "Only the colour", "Only the file name", "The file name and the colour"], "If one of the four is different, the icon looks wrong."),
    q("In Remove Background, purple parts stay.", False, "Purple parts go away."),
    fill("Complete the table.", ["Overlap only: [[Intersect]]", "All pieces: [[Fragment]]", "A curve: [[Smooth]] Point", "One day in a plan: [[diamond]]", "A job in a plan: [[bar]]"], ["Print", "song"], "Five words from five lessons."),
    task("Project: Wren Street Recycling Centre", "<p>Make the graphics for the talk of the recycling centre.</p><ol><li>Slide 2: insert the icons <strong>Can</strong> and <strong>Jar</strong>. All three icons: style <strong>Line</strong>, <strong>2 pt</strong>, <strong>Green</strong>, <strong>5 x 5 cm</strong>. [4]</li><li>Slide 2: move Can to <strong>14.5 cm</strong> and Jar to <strong>23.5 cm</strong> from the left, both 6 cm from the top. [2]</li><li>Slide 3: put the photo of the cans into the letters <strong>CANS</strong>. [2]</li><li>Slide 4: remove the background. The bottle and its cap stay. [2]</li>"
         "<li>Slide 5: cut the white circle out of the green shape. [1]</li><li>Save as <strong>wren-street</strong> in the <strong>Work</strong> folder. [1]</li></ol><p>12 marks.</p>",
         deck(W1, W2, W3, W4, W5, tools=["place", "size", "exact"], adv=["icons", "merge", "removebg"], ad={"icl": ["can", "jar", "leaf"]}, save=SAVE_IN),
         [ex("iconset", "Slide 2 has three icons with one look", slide=2, of=["paper", "can", "jar"], want={"gst": "line", "ico": "green", "iw": 2, "w": 5}), chk("exact", "The can is in its place", "The can {got}.", slide=2, of={"pic": "ic_can"}, x=14.5, y=6), chk("exact", "The jar is in its place", "The jar {got}.", slide=2, of={"pic": "ic_jar"}, x=23.5, y=6),
          ex("merged", "The cans are inside the letters", slide=3, op="intersect", photo="canphoto", letters="CANS"), ex("cutout", "Only the bottle and its cap are left", slide=4, photo="bottlephoto"), ex("merged", "The green shape has a hole", slide=5, op="subtract", fill="green"), saved("wren-street")],
         sol([W1, W2, W3, W4, W5], "[Insert Icon, slide 2: Can, 14.5, 6]", "[Insert Icon, slide 2: Jar, 23.5, 6]", "[Set Paper icon, slide 2: Style Line; Icon color Green]", "[Look of Paper icon to all icons, slide 2]", "[Merge, slide 3: Can photo, Big letters, Intersect]", "[Remove Background, slide 4: Bottle photo; keep cap; remove box]", "[Merge, slide 5: Rounded Rectangle 1, Oval 2, Subtract]", save_line("wren-street")),
         "Repair the paper icon first and give its look to all. On slide 3, choose the photo first.", tip=tip("check at a distance", "Look at your graphics from three metres. If you cannot see what they are, make them simpler."), project=True),
    learn("Now try it in PowerPoint", "<p>Do the same project in the real program.</p><ol><li>Download the practice file and open it.</li><li>Slide 2: <strong>Insert</strong> &gt; <strong>Icons</strong>. Search for a can and a jar.</li><li>Slide 3: click the photo, hold <kbd>Shift</kbd>, click the letters. Then <strong>Merge Shapes</strong> &gt; <strong>Intersect</strong>.</li><li>Slide 4: <strong>Picture Format</strong> &gt; <strong>Remove Background</strong>.</li><li>Slide 5: <strong>Merge Shapes</strong> &gt; <strong>Subtract</strong>.</li></ol>", practice=True,
          after="<p>Compare your work with the model answer. The icons and photos in the files are drawings from this course, so your icons can look a little different.</p>"),
])
if __name__ == "__main__":
    S.write()
