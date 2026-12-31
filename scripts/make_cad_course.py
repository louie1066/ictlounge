"""Writes content/cad-course: course.json and section-1.json to section-4.json (3D Design Basic, /cad-course/).
Change the words here and run it again. Never edit the JSON. Afterwards run make_cad_section_pictures.py (it adds the section
pictures to course.json) and generate.py. The task format is explained at the top of js/cad-course.js.
Pictures: make_cad_diagrams.py (drawn) and make_cad_renders.py (taken from the 3D tool)."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "cad-course"
BLUE, YELLOW, GREEN, RED, TEAL, WHITE, ORANGE, PURPLE = "#1c7ed6", "#f5c211", "#2f9e44", "#e03131", "#0c8599", "#f1f3f5", "#f08c00", "#7048e8"
POS = [2, 0, 3, 1]      # where the right answer of each quiz goes (0 = A), so no letter is favoured
count = {"quiz": 0}


# ---------- Helpers ----------
def pic(name, alt, w=640, h=480):
    return {"src": f"cad-course/{name}", "alt": alt, "width": w, "height": h}


def render(name, alt):
    return pic(f"{name}.webp", alt, 800, 600)


def term(word, say, eg=""):
    return {"word": word, "say": say, "eg": eg} if eg else {"word": word, "say": say}


def cheat(*pairs):
    return [{"code": a, "say": b} for a, b in pairs]


def learn(title, html, **more):
    return {"type": "learn", "title": title, "html": html, **more}


def quiz(ask, options, explain, **more):
    """The right answer is the first option."""
    count["quiz"] += 1
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, "pos": POS[count["quiz"] % 4], **more}


def fill(ask, lines, extra, explain, title="Fill in the blanks"):
    return {"type": "fill", "title": title, "ask": ask, "code": lines, "extra": extra, "explain": explain}


def task(title, html, cad, checks, solution, hint, done, **more):
    return {"type": "code", "title": title, "html": html, "cad": cad, "checks": checks, "solution": solution, "hint": hint, "done": done, **more}


def check(what, label, fail, **more):
    return {"type": what, "label": label, "fail": fail, **more}


def steps(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def bullets(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(head, *rows):
    return ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


# ---------- The phone stand, stage by stage (all sizes in mm) ----------
BASE = {"t": "box", "size": [60, 80, 5], "at": [0, 0], "above": 0, "color": BLUE, "name": "Box"}
WALL = {"t": "box", "size": [60, 5, 80], "at": [0, 0], "above": 3, "color": YELLOW, "name": "Box 2"}
HOLE = {"t": "box", "size": [28, 20, 28], "turn": [0, 45, 0], "at": [0, 0], "above": 23, "hole": True, "name": "Box 3"}
WINDOW = {"group": [WALL, HOLE], "at": [0, 0], "above": 3, "name": "Group"}
LEANING = {**WINDOW, "turn": [-20, 0, 0]}
LIP = {"t": "box", "size": [60, 5, 15], "at": [0, -37.5], "above": 0, "color": GREEN, "name": "Box 4"}
NAME = {"t": "text", "letter": 8, "thick": 2, "width": 56, "params": {"text": "ALEX"}, "turn": [90, 0, 0], "at": [0, -40.5], "above": 3.5, "color": WHITE}
STAND = {1: [BASE], 2: [BASE, WALL], 3: [BASE, WINDOW], 4: [BASE, LEANING], 5: [BASE, LEANING, LIP], 6: [{"group": [BASE, LEANING, LIP, NAME], "name": "Phone stand"}]}


def stand(stage):
    cad = {"name": "phone-stand", "stand": stage, "answer": STAND[min(stage, 6)]}
    if stage > 1:
        cad["start"] = STAND[stage - 1]
    return cad


ONE_PIECE = check("pieces", "Is all one piece", "Move the shapes so they overlap a little.")
ON_BASE = check("on_base", "Sits flat on the plate", "Select everything and press Drop.")

# ====================================================== Section 1 ======================================================
S1 = [
    {"id": "1d-2d-and-3d", "title": "1D, 2D and 3D", "summary": "Find out what the D means, and see how a line grows into a flat shape and then into a solid.", "steps": [
        learn("What does the D mean?", "<p>The D in 3D means <strong>dimension</strong>. A dimension is a direction that you can measure.</p><!--term-->"
              + bullets("A line has 1 dimension: length.", "A square has 2 dimensions: length and width.", "A cube has 3 dimensions: length, width and height."),
              terms=[term("Dimension", "A direction that you can measure.", "Height")],
              image=pic("dimensions.svg", "Four drawings in a row. A point has no size. A line is 1D and has a length. A square is 2D and has a length and a width. A cube is 3D and has a length, a width and a height."),
              cheat=cheat(("1D", "One direction: a line"), ("2D", "Two directions: flat"), ("3D", "Three directions: solid"))),
        learn("Try it: grow a line into a solid", "<p>Move the sliders and read what happens.</p>" + steps("Change only <strong>Length</strong>. This is 1D.", "Add some <strong>Width</strong>. Now it is flat: 2D.", "Add some <strong>Height</strong>. Now it is solid: 3D."), demo="dims"),
        quiz("How many numbers do you need to describe the size of a cardboard box?", ["3", "1", "2", "6"], "A box is 3D. You need its length, its width and its height."),
        learn("1D, 2D and 3D images", "<p>Images have dimensions too.</p>"
              + table(["Image", "What it is", "Example"], ["1D", "A line", "A straight line. It has length, but no width or height. (We draw it a little thick, so you can see it.)"],
                      ["2D", "A flat picture", "A photo, a drawing or a QR code. It goes across and down."], ["3D", "A model of a solid object", "A game character or a CAD design. You can turn it round and see the back."]),
              image=pic("line-photo-model.svg", "Three images side by side. 1D: a straight line with its length marked. 2D: a flat photo of a mug, which goes across and down. 3D: a model of a mug with an arrow round it, to show that it can turn."),
              cheat=cheat(("1D image", "A line: it only has length"), ("2D image", "Flat: a photo"), ("3D model", "Solid: you can see every side"))),
        learn("A 3D model on a flat screen", "<p>Your screen is flat, so it can only show 2D pictures. How can it show a 3D model?</p><p>The computer stores the <strong>whole</strong> object, even the parts that you cannot see. It then draws a new 2D picture each time you turn the model.</p>"
              "<p>A photo is different. Turn a photo over and you do not see the back of the mug. You see the back of the paper!</p>",
              remember=["1D is a line, 2D is flat and 3D is solid.", "A 3D model holds the shape of every side, not only the side that you see."]),
        quiz("You have a photo of a toy car and a 3D model of the same car. What can you do only with the 3D model?", ["Turn it round to see the back", "See its colour", "Show it on a screen", "Make it look bigger"],
             "The model holds the shape of every side. The photo only holds the side that the camera saw."),
        fill("Tap the words to finish each sentence.", ["A line is [[1D]].", "A photo is [[2D]].", "A football is [[3D]].", "A direction that you can measure is a [[dimension]]."], ["4D", "pixel"], "Count the directions: a line has one, a flat photo has two and a solid ball has three."),
    ]},
    {"id": "what-is-cad", "title": "What Is CAD?", "summary": "Learn what CAD is, who uses it, and how a design becomes a real object.", "steps": [
        learn("Design it before you make it", "<p>Would you build a house without a plan? A mistake in a wall is slow and expensive to fix. A mistake on a screen takes one second to fix.</p><p>That is why people design objects on a computer first. This is called <strong>CAD</strong>.</p><!--term-->",
              terms=[term("CAD", "Computer-aided design: using a computer to design objects.", "A phone case design")], cheat=cheat(("CAD", "Computer-aided design"))),
        learn("Who uses CAD?", table(["Who", "What they design"], ["Engineers", "Car parts, bridges and machines"], ["Architects", "Houses, schools and shops"], ["Product designers", "Shoes, toys, chairs and phone cases"], ["Dentists", "Crowns that fit one person's tooth"], ["You", "A stand for your own phone"])
              + "<p>CAD is useful for four reasons:</p>" + bullets("Sizes are exact.", "You can turn the design and check every side.", "Changes are quick, and Undo fixes mistakes.", "You can send the design to a machine that makes it.")),
        learn("CAD designs have real sizes", "<p>A picture is measured in pixels. A CAD design is measured in real units. Our tool uses <strong>millimetres</strong> (mm). There are 10 mm in 1 cm.</p><!--term-->"
              + table(["Object", "Size"], ["A bank card", "85.6 mm wide"], ["A pencil", "About 7 mm thick"], ["A can of drink (330 ml)", "About 66 mm wide"]) + "<p><strong>Tip:</strong> keep a ruler beside your computer. Measure real objects before you design.</p>",
              terms=[term("Millimetre (mm)", "The unit for sizes in CAD. 10 mm make 1 cm.", "5 mm")], cheat=cheat(("mm", "Millimetre. 10 mm = 1 cm"))),
        quiz("You want a box that is 6 cm wide. What do you type in the tool?", ["60", "6", "0.6", "600"], "The tool uses millimetres. 6 cm is 60 mm, because there are 10 mm in each centimetre."),
        learn("From an idea to a real object", "<p>A <strong>3D printer</strong> can turn your CAD design into a real object. There are four steps:</p>"
              + steps("<strong>Design</strong> the object in a CAD tool.", "<strong>Export</strong> it as an STL file. This file holds the shape.", "<strong>Slice</strong> it. A slicer program cuts the shape into thin layers.", "<strong>Print</strong> it, one layer on top of another.") + "<p>You will do step 1 and step 2 in this course, and learn how to do step 3 and step 4.</p>",
              image=pic("idea-to-object.svg", "Four steps joined by arrows. 1, Design: a phone stand on a screen. 2, Export: an STL file. 3, Slice: the stand cut into layers. 4, Print: a 3D printer builds the stand."),
              cheat=cheat(("Design, export, slice, print", "The four steps from an idea to an object"))),
        fill("Put the four steps in the right order.", ["First [[design]] the object.", "Then [[export]] an STL file.", "Then [[slice]] it into layers.", "Last, [[print]] it."], ["paint", "scan"], "Design, export, slice, print. You will use these four words again in Section 4.", title="Put the steps in order"),
        learn("What you will make", "<p>In Section 2 you will build this <strong>phone stand</strong>, one part in each lesson. It has your name on the front.</p><p>Then you will make a key ring, a pencil pot, a medal and a design of your own.</p>",
              image=render("stand-6", "The finished phone stand in the 3D tool. A blue base holds a yellow back that leans away. The back has a diamond window. A green lip at the front has the name ALEX in raised white letters."),
              remember=["CAD means computer-aided design.", "Sizes in CAD are real sizes, in millimetres.", "Design, export, slice, print."]),
    ]},
]

# ====================================================== Section 2 ======================================================
S2 = [
    {"id": "meet-the-designer", "title": "Meet the 3D CAD Designer", "summary": "Find your way round the tool, add your first shapes, then make the base of your phone stand.", "steps": [
        learn("The parts of the tool", "<p>This is our free 3D CAD Designer. It works in your browser.</p>" + steps("<strong>Shapes:</strong> press one to add it.", "<strong>The base plate:</strong> your design stands here, as it will on a printer.", "<strong>Edit buttons:</strong> they appear when you select a shape.", "<strong>Settings:</strong> type exact sizes and places here. On a phone, they are under the picture.", "<strong>Undo:</strong> takes back your last change. Try things out. You cannot break it!"),
              image=pic("tool-parts.webp", "The 3D CAD Designer with five numbered parts. 1, the shape buttons on the left. 2, the base plate in the middle, with a red box on it. 3, the edit buttons above the view. 4, the settings on the right. 5, the Undo button at the top.", 1200, 780),
              cheat=cheat(("Base plate", "The flat grid that your design stands on"), ("Undo", "Takes back the last change"))),
        learn("How to look round", "<p>Looking round does not change your design. It only moves your view.</p>"
              + table(["To do this", "Mouse", "Touchscreen"], ["Turn the view", "Hold the right button and drag", "Drag an empty part with one finger"], ["Zoom", "Turn the wheel", "Pinch with two fingers"], ["Slide the view", "Hold the left and right buttons and drag", "Drag with two fingers"])
              + "<p><strong>Lost?</strong> Press <strong>Fit to the view</strong>, in the corner of the picture. Or choose <strong>Corner</strong> in the View list.</p>",
              cheat=cheat(("Right button + drag", "Turn the view (one finger on a touchscreen)"), ("Fit to the view", "Brings your design back to the middle"))),
        task("Your turn: add two shapes", steps("Press <strong>Box</strong>.", "Press <strong>Sphere</strong>.", "Drag the sphere to a new place.", "Turn the view and look at your shapes from behind.", "Press the box. In the settings, make its <strong>Width</strong> 40.", "Press <strong>Submit</strong>, under the tool."),
             {"name": "first-shapes", "answer": [{"t": "box", "size": [40, 20, 20], "at": [0, 0]}, {"t": "sphere", "at": [35, 10], "above": 0}]},
             [check("part", "Has a box that is 40 mm wide", "Press Box to add a box.", kind="box", size=[40, None, None]), check("part", "Has a sphere", "Press Sphere to add a ball.", kind="sphere")],
             ["Press Box.", "Press Sphere.", "Press the box. Type 40 in Width."], "Press a shape once to select it. Its sizes are then in the settings.", "You can add shapes, move them and change their size."),
        quiz("You turn the view to see the back of your box. What has changed?", ["Only your view", "The size of the box", "The place of the box on the plate", "The colour of the box"], "Turning the view is like walking round a table. The things on the table stay where they are."),
        learn("Three directions in the tool", "<p>The tool needs three numbers for every place, because the space is 3D.</p>" + bullets("<strong>Left / right</strong> (X, red): 0 is the middle. A number below 0 is to the left.", "<strong>Front / back</strong> (Y, green): 0 is the middle. A number below 0 is nearer to you.", "<strong>Above base</strong> (Z, blue): 0 is on the plate.")
              + "<p>You can find these boxes under <strong>Position and turn</strong>. Press the words to open them.</p>",
              image=pic("axes.svg", "A base plate with three arrows from its middle. The red X arrow goes left and right. The green Y arrow goes to the front and the back. The blue Z arrow goes up."),
              cheat=cheat(("X (red)", "Left and right"), ("Y (green)", "Front and back"), ("Z (blue)", "Up and down"), ("Position and turn", "Opens the boxes for exact places and angles"))),
        task("Phone stand 1: the base", "<p>A good stand must not fall over, so it needs a wide, flat base.</p>" + steps("Press <strong>Box</strong>.", "In the settings, type: <strong>Width 60</strong>, <strong>Depth 80</strong>, <strong>Height 5</strong>.", "Open <strong>Position and turn</strong>. Check that Left / right, Front / back and Above base are all <strong>0</strong>.", "Pick a colour that you like."),
             stand(1), [check("part", "Has a base: 60 mm wide, 80 mm deep and 5 mm high", "Press Box to add the base.", kind="box", size=[60, 80, 5]), check("part", "The base is in the middle of the plate", "Press Box to add the base.", kind="box", size=[60, 80, 5], at=[0, 0], above=0)],
             ["Press Box.", "Type Width 60, Depth 80 and Height 5.", "Open Position and turn. Type 0 in all three Position boxes."], "Width goes left and right, Depth goes to the back and Height goes up.", "The base is ready. You will use it again in the next lesson.", project=True,
             image=render("stand-1", "A thin, flat blue box on the base plate: 60 mm wide, 80 mm deep and 5 mm high.")),
        learn("Remember", "<p>Your stand is saved in this browser. The next lesson carries on with it.</p>", remember=["Press a shape to select it. Then type its exact size.", "Left / right 0 and Front / back 0 is the middle of the plate."]),
    ]},
    {"id": "build-the-back", "title": "Build the Back", "summary": "Put one shape on another, and learn why shapes must overlap.", "steps": [
        learn("Touching is not enough", "<p>Your stand must be <strong>one solid piece</strong>. If there is a gap between two parts, the printer makes two loose parts.</p><p>Always push one shape a little way <strong>into</strong> the other. This is called an <strong>overlap</strong>. The tool joins them when you export.</p><!--term-->",
              terms=[term("Overlap", "When two shapes share some space.", "2 mm inside the base")],
              image=pic("overlap.svg", "Two drawings from the side. On the left, a wall floats above a base with a gap: two pieces, marked with a cross. On the right, the wall goes 2 mm into the base: one piece, marked with a tick."), cheat=cheat(("Overlap", "Push shapes 1 or 2 mm into each other to join them"))),
        quiz("The base is 5 mm high. You want the back to go 2 mm into it. What is Above base for the back?", ["3", "5", "7", "2"], "5 - 2 = 3. The back starts 3 mm above the plate, so its lowest 2 mm are inside the base."),
        task("Phone stand 2: the back", "<p>The phone will lean on this part.</p>" + steps("Press <strong>Box</strong>. A new box appears beside the base.", "Type: <strong>Width 60</strong>, <strong>Depth 5</strong>, <strong>Height 80</strong>.", "In <strong>Position and turn</strong>, type: Left / right <strong>0</strong>, Front / back <strong>0</strong>, Above base <strong>3</strong>.", "Give it a new colour, so you can tell the parts apart."),
             stand(2), [check("part", "Has a back: 60 mm wide, 5 mm deep and 80 mm high", "Press Box to add the back.", kind="box", size=[60, 5, 80]), check("part", "The back is in the middle, 3 mm above the plate", "Press Box to add the back.", kind="box", size=[60, 5, 80], at=[0, 0], above=3), ONE_PIECE],
             ["Press Box.", "Type Width 60, Depth 5 and Height 80.", "Open Position and turn. Type 0, 0 and 3 in the Position boxes."], "The back is thin from front to back, so its Depth is the small number.", "The back and the base are now one solid piece.", project=True,
             image=render("stand-2", "The blue base with a tall, thin yellow wall standing across the middle of it.")),
        learn("Two ways to put a shape in place", "<p>You typed the position. You can also use <strong>Line up</strong>. It appears when you select two or more shapes.</p>" + steps("Press <strong>Select several</strong>.", "Tap each shape.", "Press <strong>Middle</strong> in the first row of Line up. The shapes now have the same middle from left to right.")
              + "<p>The three rows are: left to right, front to back, and bottom to top.</p>", cheat=cheat(("Select several", "Choose more than one shape. Or hold Shift and click"), ("Line up", "Gives the selected shapes the same side or middle"))),
        fill("Tap the words to finish each sentence.", ["Shapes must [[overlap]] to print as one piece.", "Above base 0 means [[on the plate]].", "Line up needs [[two or more]] shapes."], ["only one", "in the air"], "Shapes that overlap are joined when you export. A gap gives you loose parts."),
        learn("Remember", "<p>Small overlaps make strong objects.</p>", remember=["Push shapes 1 or 2 mm into each other.", "A gap means that you get two loose parts."]),
    ]},
    {"id": "cut-a-window", "title": "Cut a Window", "summary": "Use a hole shape to cut a diamond out of the back.", "steps": [
        learn("How a hole works", "<p>In CAD you do not dig a hole. You use one shape to <strong>cut</strong> another, like a cookie cutter in dough.</p>" + steps("Add a shape that is the size of the hole.", "Press <strong>Make hole</strong>. The shape turns grey and see-through.", "Move it into the solid shape. It must stick out at the front and the back.", "Select both shapes and press <strong>Group</strong>. The hole is cut.") + "<!--term-->",
              terms=[term("Hole", "A shape that cuts other shapes in its group.", "Make hole"), term("Group", "Shapes that are joined and act as one.", "Group")],
              image=pic("hole-before-after.webp", "Two pictures from the 3D tool. Before: a grey, see-through diamond shape goes through a yellow wall. After: the wall has a diamond window.", 1000, 480),
              cheat=cheat(("Make hole", "Turns the shape into a cutter"), ("Group", "Joins the shapes and cuts the holes"), ("Ungroup", "Gives you the separate shapes again"))),
        quiz("You pressed Make hole and put the shape in the wall, but there is still no hole. What did you forget?", ["To group the two shapes", "To delete the grey shape", "To change its colour", "To export the design"], "A hole only cuts when it is in the same group as the solid shape."),
        learn("Why a window? Why a diamond?", "<p>The window makes the stand lighter. It uses less plastic and prints faster.</p><p>A 3D printer builds from the bottom to the top, and it cannot print on air. The top of a square window is a flat bridge over nothing. The top of a diamond <strong>slopes</strong>, so each layer rests on the layer under it.</p>",
              image=pic("window-shapes.svg", "Two walls with windows. The square window has a flat top, which can sag when it is printed. The diamond window has a sloping top, so each layer has something under it.")),
        task("Phone stand 3: the window", steps("Press <strong>Box</strong>. Type: Width <strong>28</strong>, Depth <strong>20</strong>, Height <strong>28</strong>.", "In <strong>Position and turn</strong>, type <strong>45</strong> in Turn <strong>Y (green)</strong>. The box is now a diamond.", "Type the position: Left / right <strong>0</strong>, Front / back <strong>0</strong>, Above base <strong>23</strong>.", "Press <strong>Make hole</strong>.", "Press <strong>Select several</strong>. Select the <strong>back</strong> and the <strong>hole</strong>, but <strong>not</strong> the base.", "Press <strong>Group</strong>.")
             + "<p><strong>Tip:</strong> is a shape hard to tap? Use the list <strong>Shapes in your design</strong> in the settings.</p>",
             stand(3), [check("part", "Has a hole: 28 × 20 × 28 mm, turned 45 degrees on Y", "Add a box and press Make hole.", kind="box", hole=True, size=[28, 20, 28], turn=[None, 45, None]),
                        check("cut", "The hole cuts a window in the back", "Select the hole and the back, then press Group.", kind="box", parts=2), check("part", "The base is still a separate shape", "The base is missing. Press Undo.", kind="box", size=[60, 80, 5], at=[0, 0]), ONE_PIECE],
             ["Press Box. Type Width 28, Depth 20 and Height 28.", "In Position and turn, type 45 in Turn Y. Type 0, 0 and 23 in the Position boxes.", "Press Make hole.", "Press Select several. Tap the back and the hole, but not the base.", "Press Group."],
             "Did you group the base too? Press Undo, then select only the back and the hole.", "The back now has a window. It is one group, so you can move it as one shape.", project=True,
             image=render("stand-3", "The blue base with the yellow wall. The wall now has a big diamond window.")),
        learn("Remember", "<p>Holes are one of the most useful tools in CAD. You will cut more of them in Section 3.</p>", remember=["Make hole, move it in, select both, Group.", "A hole only cuts the shapes in its own group.", "The hole must stick out on both sides to go all the way through."]),
    ]},
    {"id": "lean-it-back", "title": "Lean It Back", "summary": "Turn the back to a comfortable angle and add a lip, so the phone cannot slide off.", "steps": [
        learn("Turning a shape", "<p>Every shape can turn in three ways. Think of a door, a wheel and a rocking chair.</p>"
              + table(["Turn", "It turns like", "In our stand"], ["X (red)", "A rocking chair: forwards and backwards", "Leans the back"], ["Y (green)", "A wheel that faces you", "Made the diamond"], ["Z (blue)", "A door", "Not used"])
              + "<p>Angles are in <strong>degrees</strong>. A quarter turn is 90 degrees. A number below 0 turns the other way.</p>", cheat=cheat(("Turn X", "Leans forwards or backwards"), ("Turn Y", "Turns like a wheel that faces you"), ("Turn Z", "Turns like a door"))),
        learn("Which angle is best?", "<p>If the back stands straight up, the phone tips forwards. If it leans too far, you cannot see the screen well. We will lean it back by <strong>20 degrees</strong>.</p><p>A shape turns round its own middle, so its bottom edge moves. After you turn a part, <strong>always check Above base again</strong>.</p>",
              image=pic("lean-side-view.svg", "The phone stand from the side. The back leans away from the lip by 20 degrees. A phone rests on the base, against the lip, and leans on the back.")),
        task("Phone stand 4: lean the back", steps("Select the back with the window (the <strong>Group</strong>).", "In <strong>Position and turn</strong>, type <strong>-20</strong> in Turn <strong>X (red)</strong>.", "Type <strong>3</strong> in <strong>Above base</strong>.", "Choose <strong>Right</strong> in the View list to look from the side. Then go back to <strong>Corner</strong>."),
             stand(4), [check("part", "The back leans by -20 degrees on X", "The back is not a group. Go back to the last lesson, or press Start this task again.", kind="group", turn=[-20, None, None]), check("part", "The back starts 3 mm above the plate", "The back is not a group.", kind="group", turn=[-20, None, None], above=3), ONE_PIECE],
             ["Press the back to select the group.", "Open Position and turn. Type -20 in Turn X.", "Type 3 in Above base."], "Does the back lean towards you? Then the minus sign is missing. Type -20.", "The back leans at a good angle and is still joined to the base.", project=True,
             image=render("stand-4", "The phone stand. The yellow back with the diamond window now leans away from you.")),
        quiz("You turned the back by 20 in place of -20. What happens?", ["It leans to the front", "It leans to the back", "It turns like a door", "Nothing happens"], "The minus sign chooses the direction. Press Undo and type -20."),
        task("Phone stand 5: the lip", "<p>The lip is a low wall at the front. It stops the phone from sliding off.</p><p>The front edge of the base is at -40, because the base is 80 mm deep and 0 is its middle. The lip is 5 mm deep, so its own middle is at -37.5.</p>" + steps("Press <strong>Box</strong>. Type: Width <strong>60</strong>, Depth <strong>5</strong>, Height <strong>15</strong>.", "Type the position: Left / right <strong>0</strong>, Front / back <strong>-37.5</strong>, Above base <strong>0</strong>."),
             stand(5), [check("part", "Has a lip: 60 mm wide, 5 mm deep and 15 mm high", "Press Box to add the lip.", kind="box", size=[60, 5, 15]), check("part", "The lip is at the front edge", "Press Box to add the lip.", kind="box", size=[60, 5, 15], at=[0, -37.5], above=0), ONE_PIECE,
                        check("overall", "The whole stand is about 60 × 80 × 80 mm", "It should be about 60 × 80 × 80 mm. Check the size and the place of each part.", size=[60, 80, 79.9], tol=1)],
             ["Press Box. Type Width 60, Depth 5 and Height 15.", "Open Position and turn. Type 0, -37.5 and 0 in the Position boxes."], "Front / back is a minus number, because the front is on the side near you.", "The stand can hold a phone. There is a gap of about 18 mm for it at the bottom.", project=True,
             image=render("stand-5", "The phone stand with a low green wall along its front edge.")),
        learn("Remember", "<p>Only one thing is missing: your name.</p>", remember=["Turn X leans a shape forwards or backwards.", "After you turn a shape, check Above base again.", "A minus sign changes the direction."]),
    ]},
    {"id": "add-your-name", "title": "Add Your Name", "summary": "Put raised letters on the front, then join everything into one finished design.", "steps": [
        learn("Raised letters", "<p>Text in the tool is a solid shape, like a box. It has a thickness, so you can print it.</p>" + bullets("<strong>Raised letters</strong> stick out. Sink them a little way into the object, so they are joined.", "<strong>Cut letters</strong> go in. Make the text a hole and group it.")
              + "<p>We will use raised letters: 2 mm thick, with 0.5 mm sunk into the lip.</p>",
              image=pic("raised-letters.svg", "Two blocks from the side. On the first, a letter sticks out and its bottom part is sunk into the block. On the second, a letter is cut into the block."), cheat=cheat(("Text", "Adds letters as a solid shape"), ("Letter height", "How tall the letters are"), ("Thickness", "How far the letters go up"))),
        learn("Letters lie down at first", "<p>New text lies flat on the plate, like a sheet of paper on a table. The front of your stand is upright, so the text must stand up.</p><p>Turn it by <strong>90 degrees</strong> on X, like a rocking chair that tips up.</p>",
              image=pic("text-turn.webp", "Two pictures from the 3D tool. On the left, the word ALEX lies flat on the plate. On the right, the same word stands up and faces the front.", 1000, 480)),
        quiz("The front of the lip is at -40. The text is 2 mm thick and its middle is at -40.5. How much of it sticks out?", ["1.5 mm", "2 mm", "0.5 mm", "Nothing"], "The text goes from -41.5 to -39.5. The part from -41.5 to -40 sticks out: that is 1.5 mm. The other 0.5 mm is inside the lip, so the letters are joined."),
        task("Phone stand 6: your name", steps("Press <strong>Text</strong>. (On a small screen, press <strong>Text and draw</strong> first.)", "Type your name in <strong>Your words</strong>.", "Type <strong>8</strong> in Letter height and <strong>2</strong> in Thickness.", "In <strong>Position and turn</strong>, type <strong>90</strong> in Turn <strong>X (red)</strong>.", "Type the position: Left / right <strong>0</strong>, Front / back <strong>-40.5</strong>, Above base <strong>3.5</strong>.", "Is the name wider than the stand? Make the Letter height smaller.", "Press <strong>Select several</strong>, then <strong>All</strong>, then <strong>Group</strong>."),
             stand(6), [check("words", "Has your own words", "Press Text to add your name."), check("part", "The text stands up: turned 90 degrees on X", "Press Text to add your name.", kind="text", turn=[90, None, None]), check("part", "Everything is in one group", "Press Select several, then All, then Group.", kind="group"), ONE_PIECE, ON_BASE,
                        check("overall", "The stand is no wider than 60 mm, and the name is on the front", "It should be about 60 × 81.5 × 80 mm. Is the name on the front of the lip? Is it too wide?", size=[60, 81.5, 79.9], tol=1.2)],
             ["Press Text. Type your name in Your words.", "Type 8 in Letter height and 2 in Thickness.", "Open Position and turn. Type 90 in Turn X.", "Type 0, -40.5 and 3.5 in the Position boxes.", "Press Select several, then All, then Group."],
             "Do the letters lie flat? Type 90 in Turn X. Are the letters hidden? Check Front / back: it is -40.5.", "Your phone stand is finished! You will export it in Section 4.", project=True,
             image=render("stand-6", "The finished phone stand. A blue base, a yellow back with a diamond window, and a green lip with the name ALEX in raised white letters.")),
        learn("Save your design as a file", "<p>This course keeps your stand in your browser. It is good to have a copy as a file too.</p>" + bullets("<strong>Save</strong> makes a design file. Open it later with <strong>File</strong>, then <strong>Open a design or STL file</strong>. You can still change every part.", "<strong>Export STL</strong> makes a file for a 3D printer. It holds only the finished shape.")
              + "<p>You can open the design file in the full <a href=\"../tools/3d-designer.html\">3D CAD Designer</a> on our Tools page.</p>", cheat=cheat(("Save", "A design file that you can change later"), ("Export STL", "A shape file for a 3D printer")),
              remember=["Text is a solid shape. Sink it in a little so it is joined.", "Save keeps the design. Export STL is for the printer.", "Group everything when the design is finished."]),
        quiz("You want to change the name on your stand next week. Which file do you need?", ["The design file from Save", "The STL file from Export STL", "A photo of the stand", "A screenshot"], "The design file keeps the separate parts, so you can ungroup them and change the text. An STL file holds only the finished shape."),
    ]},
]

# ====================================================== Section 3 ======================================================
S3 = [
    {"id": "name-key-ring", "title": "Project: Name Key Ring", "summary": "A small, flat tag with a hole and your name. It is a good first object to print.", "steps": [
        learn("The plan", "<p>The key ring has three parts: a flat tag, a hole for the ring and a name.</p>" + table(["Part", "Shape", "Size"], ["Tag", "Box with rounded edges", "60 × 22 × 3 mm"], ["Hole", "Cylinder, made a hole", "5 mm wide"], ["Name", "Text", "9 mm high, 2 mm thick"]),
              image=render("keyring", "A flat blue tag with rounded edges. It has a small round hole on the left and the name SAM in raised white letters.")),
        quiz("The tag is 3 mm thick. The hole must go all the way through. Which height is best for the hole?", ["10 mm", "3 mm", "2 mm", "1 mm"], "The hole must stick out at the top and the bottom. If it is exactly 3 mm, the tool may leave a very thin skin."),
        task("Make the key ring", steps("Press <strong>Box</strong>. Type 60, 22 and 3. In <strong>Rounded edges</strong>, type <strong>1</strong>. Put it at 0, 0.", "Press <strong>Cylinder</strong>. Type 5, 5 and 10. Position: Left / right <strong>-25</strong>, Front / back <strong>0</strong>, Above base <strong>-3</strong>. Press <strong>Make hole</strong>.", "Press <strong>Text</strong>. Type your name. Letter height <strong>9</strong>, Thickness <strong>2</strong>. Position: Left / right <strong>4</strong>, Front / back <strong>0</strong>, Above base <strong>2.5</strong>.", "Is the name too wide? Make the Letter height smaller.", "Press <strong>Select several</strong>, <strong>All</strong>, <strong>Group</strong>."),
             {"name": "key-ring", "answer": [{"group": [{"t": "box", "size": [60, 22, 3], "at": [0, 0], "above": 0, "color": BLUE, "params": {"round": 1}}, {"t": "cylinder", "size": [5, 5, 10], "at": [-25, 0], "above": -3, "hole": True}, {"t": "text", "letter": 9, "thick": 2, "width": 44, "at": [4, 0], "above": 2.5, "color": WHITE, "params": {"text": "SAM"}}], "name": "Key ring"}]},
             [check("part", "Has a tag: 60 × 22 × 3 mm, with rounded edges", "Press Box to add the tag.", kind="box", size=[60, 22, 3], round=1), check("words", "Has your own words", "Press Text to add your name."), check("cut", "The hole for the ring is cut", "Add a cylinder, press Make hole, then group it with the tag.", kind="cylinder"), ONE_PIECE, ON_BASE,
              check("overall", "The name fits on the tag", "The name is wider or higher than the tag. Make the Letter height smaller, or check Above base.", max=[61, 23, 6])],
             ["Press Box. Type 60, 22 and 3, and Rounded edges 1. Position 0, 0, 0.", "Press Cylinder. Type 5, 5 and 10. Position -25, 0, -3. Press Make hole.", "Press Text. Type your name. Letter height 9, Thickness 2. Position 4, 0, 2.5.", "Press Select several, then All, then Group."],
             "The letters must start inside the tag. The tag is 3 mm high, so Above base is 2.5 for the text.", "Your key ring is ready to export.", project=True),
        learn("Make it your own", bullets("Use a <strong>Heart</strong> or a <strong>Star</strong> for the tag. (They are under Flat shapes.)", "Change the font to <strong>Rounded</strong> or <strong>Pixel</strong>.", "Make labels for your school bag, your keys and your lunch box.") + "<p>Press <strong>Export STL</strong> in the tool when you want to print it. Section 4 shows you what to do next.</p>",
              remember=["A hole must stick out on both sides.", "Small, flat objects are the best first prints."]),
    ]},
    {"id": "pencil-pot", "title": "Project: Pencil Pot", "summary": "Make a hollow pot by cutting one cylinder out of another.", "steps": [
        learn("How to make something hollow", "<p>A pot is a big cylinder with a smaller cylinder cut out of it. The smaller one starts a little higher, so the pot has a floor.</p>" + bullets("Outside: 70 mm wide.", "Inside: 62 mm wide.", "The wall is (70 - 62) ÷ 2 = <strong>4 mm</strong> thick on each side.", "The floor is <strong>4 mm</strong> thick, because the hole starts 4 mm above the plate."),
              image=pic("pot-cutaway.svg", "A pencil pot cut in half. The outside is 70 mm wide, the inside is 62 mm wide, and the wall and the floor are 4 mm thick."), cheat=cheat(("Hollow shape", "Cut a smaller shape out of a bigger one"), ("Wall thickness", "(outside width - inside width) ÷ 2"))),
        quiz("A cup is 50 mm wide on the outside and 44 mm wide on the inside. How thick is its wall?", ["3 mm", "6 mm", "44 mm", "94 mm"], "50 - 44 = 6. There is a wall on each side, so divide by 2: each wall is 3 mm thick."),
        task("Make the pencil pot", steps("Press <strong>Cylinder</strong>. Type 70, 70 and <strong>90</strong>. Position 0, 0, 0.", "Press <strong>Cylinder</strong> again. Type 62, 62 and 90. Position: 0, 0 and Above base <strong>4</strong>.", "Press <strong>Make hole</strong>.", "Press <strong>Select several</strong>, <strong>All</strong>, <strong>Group</strong>.") + "<p>The hole is higher than the pot, so the top is open.</p>",
             {"name": "pencil-pot", "answer": [{"group": [{"t": "cylinder", "size": [70, 70, 90], "at": [0, 0], "above": 0, "color": TEAL}, {"t": "cylinder", "size": [62, 62, 90], "at": [0, 0], "above": 4, "hole": True}], "name": "Pencil pot"}]},
             [check("part", "Has a pot: 70 mm wide and 90 mm high", "Press Cylinder to add the pot.", kind="cylinder", hole=False, size=[70, 70, 90]), check("part", "Has a hole that is 62 mm wide", "Add another cylinder and press Make hole.", kind="cylinder", hole=True, size=[62, 62, None]), check("cut", "The pot is hollow, with a floor and even walls", "Group the hole and the pot.", kind="cylinder", middle=True, floor=4), ON_BASE],
             ["Press Cylinder. Type 70, 70 and 90. Position 0, 0, 0.", "Press Cylinder. Type 62, 62 and 90. Position 0, 0, 4.", "Press Make hole.", "Press Select several, then All, then Group."], "If the pot has no floor, press Undo and set Above base of the hole to 4.", "Your pot is hollow and has a floor.", project=True,
             image=render("pot", "A round teal pencil pot, open at the top.")),
        learn("Make it your own", bullets("Change <strong>Sides</strong> to 6 for both cylinders. Now it is a hexagon pot. Try 8 and 3 too.", "Cut stars in the side. (Open <strong>File</strong>, then the <strong>Pen pot</strong> example, to see how.)", "Put your name on it. Turn the text by 90 on X, as you did for the phone stand.") + "<p>The pot can hold pencils, but do not use a 3D print for food or drink. Food can stay in the tiny gaps between the layers, and it is hard to clean.</p>",
              remember=["To make something hollow, cut a smaller shape out of a bigger one.", "Start the hole above the plate, so there is a floor."]),
    ]},
    {"id": "draw-a-medal", "title": "Project: Draw a Medal", "summary": "Use Free draw to turn your own drawing into a 3D shape.", "steps": [
        learn("From a 2D drawing to a 3D shape", "<p>In Lesson 1, a flat shape became solid when you gave it a height. The tool can do this with your own drawing!</p>" + steps("Press <strong>Free draw</strong>. You now look straight down at the plate.", "Choose <strong>Filled shape</strong> to draw round the edge of a shape, or <strong>Line</strong> to draw with a thick pen.", "Draw with the left mouse button or your finger.", "Press <strong>Done</strong>. Your drawing is now 3D.") + "<!--term-->",
              terms=[term("Extrude", "To give a flat shape a height, so it becomes solid.", "A drawing, 3 mm high")], image=pic("extrude.svg", "A flat drawing of a fish, then an arrow, then the same fish as a solid shape with a height of 3 mm."), cheat=cheat(("Free draw", "Turns your drawing into a solid shape"), ("Extrude", "Give a flat shape a height"))),
        quiz("What does extrude mean?", ["To give a flat shape a height", "To cut a hole", "To make a shape smaller", "To print a file"], "You extrude a 2D shape to make it 3D. Free draw does it for you when you press Done."),
        task("Make the medal", steps("Press <strong>Cylinder</strong>. Type 60, 60 and 3. Position 0, 0, 0. Pick yellow.", "Press <strong>Free draw</strong>. Draw a picture <strong>inside</strong> the circle: a fish, a boat, a cat or the number 1.", "Press <strong>Done</strong>. Type <strong>3</strong> in Height and <strong>2</strong> in Above base.", "Press <strong>Cylinder</strong>. Type 6, 6 and 10. Position: 0, <strong>24</strong>, <strong>-3</strong>. Press <strong>Make hole</strong>. This is for the ribbon.", "Press <strong>Select several</strong>, <strong>All</strong>, <strong>Group</strong>."),
             {"name": "medal", "answer": [{"group": [{"t": "cylinder", "size": [60, 60, 3], "at": [0, 0], "above": 0, "color": YELLOW}, {"t": "sketch", "color": BLUE, "high": 3, "above": 2, "strokes": [[[-17, -2], [-12, 5], [-4, 9], [5, 8], [11, 3], [19, 10], [17, -1], [20, -11], [11, -6], [4, -11], [-5, -12], [-12, -9]]]}, {"t": "cylinder", "size": [6, 6, 10], "at": [0, 24], "above": -3, "hole": True}], "name": "Medal"}]},
             [check("part", "Has a disc: 60 mm wide and 3 mm high", "Press Cylinder to add the disc.", kind="cylinder", size=[60, 60, 3]), check("part", "Has your own drawing", "Press Free draw, draw a picture and press Done.", kind="sketch"), check("cut", "The hole for the ribbon is cut", "Add a small cylinder, press Make hole, then group it with the disc.", kind="cylinder"),
              check("pieces", "Is all one piece", "The drawing must sink into the disc. Its Above base is 2."), ON_BASE, check("overall", "The drawing fits on the disc", "Part of your drawing is outside the disc, or too high. Make it smaller or move it.", max=[61, 61, 6])],
             ["Press Cylinder. Type 60, 60 and 3. Position 0, 0, 0.", "Press Free draw. Draw inside the circle. Press Done.", "Type Height 3 and Above base 2 for the drawing.", "Press Cylinder. Type 6, 6 and 10. Position 0, 24, -3. Press Make hole.", "Press Select several, then All, then Group."],
             "Is the disc small on your screen? Zoom in with the + button before you draw. Is the drawing too big? Tick Keep the proportions, then type a smaller Width. Then set Height back to 3.", "You made a medal from your own drawing.", project=True,
             image=render("medal", "A round yellow medal with a raised blue fish on it and a small hole at the top for a ribbon.")),
        learn("Make it your own", bullets("Draw your team's animal or your school's initials.", "Make a set of counters for a board game.", "Use <strong>Line</strong> to sign your own name.") + "<p>Do not make the lines too thin. For most home printers, 1 mm is the least. 2 mm is better.</p>", remember=["Extrude means to give a flat shape a height.", "Lines in a drawing should be at least 1 mm thick."]),
    ]},
    {"id": "design-your-own", "title": "Project: Design Your Own", "summary": "Plan, measure and build an object that solves a problem for you.", "steps": [
        learn("Start with a problem", "<p>Good designers do not start with a shape. They start with a problem.</p>" + table(["Problem", "Idea"], ["My earphones are always in a knot", "A flat card with two slots to wrap the cable round"], ["I lose my dice", "A small tray with low walls"], ["My plants all look the same", "A label on a stick for each pot"], ["My door closes by itself", "A wedge to hold it open"], ["My little brother likes houses", "A tiny house for his toy town"])),
        learn("Plan before you build", steps("<strong>Sketch</strong> your idea on paper. Draw it from the front and from above.", "<strong>Measure</strong> the things that must fit. Add 0.5 mm of space on each side, so they are not too tight.", "<strong>List</strong> the shapes that you need.", "<strong>Build</strong> it from the bottom to the top.", "<strong>Check</strong> it from every side."),
              image=pic("plan-sketch.svg", "A sketch on squared paper of a small house, from the front and from the side, with its sizes written on it: 40 mm wide, 30 mm deep, 30 mm to the roof and 50 mm in all."), cheat=cheat(("Space to fit", "Leave about 0.5 mm on each side when one part goes into another"))),
        quiz("A pencil is 7 mm thick. How wide should its hole be?", ["8 mm", "7 mm", "6 mm", "20 mm"], "Leave about 0.5 mm of space on each side: 7 + 0.5 + 0.5 = 8 mm. A hole of exactly 7 mm would be too tight."),
        task("Build your own design", "<p>Use your plan. It can be anything, if it passes the checks below.</p><p><strong>No idea yet?</strong> Make a tiny house: a box, a <strong>Roof</strong> on top, and a door cut out of the front.</p>",
             {"name": "my-own-design", "answer": [{"group": [{"t": "box", "size": [40, 30, 30], "at": [0, 0], "above": 0, "color": ORANGE}, {"t": "roof", "size": [40, 30, 21], "at": [0, 0], "above": 29, "color": RED}, {"t": "box", "size": [10, 20, 16], "at": [0, -15], "above": -1, "hole": True}], "name": "Tiny house"}]},
             [check("shapes", "Uses at least 3 shapes", "Add more shapes. You need at least 3.", min=3), check("cut", "Has at least one hole that cuts", "Add a shape, press Make hole, then group it with a solid shape."), ONE_PIECE, ON_BASE, check("thick", "Every solid shape is at least 2 mm thick", "Make the thin parts thicker.", min=2),
              check("overall", "Is no bigger than 150 mm in any direction, so it fits most printers", "Make it smaller. The most is 150 mm.", max=[150, 150, 150])],
             ["Press Box. Type 40, 30 and 30. Position 0, 0, 0.", "Press Roof. Type 40, 30 and 21. Position 0, 0, 29.", "Press Box. Type 10, 20 and 16. Position 0, -15, -1. Press Make hole.", "Press Select several, then All, then Group."],
             "Build the big part first. Put it in the middle of the plate. Then add the small parts.", "You planned and built your own object. That is what designers do!", project=True,
             image=render("house", "A tiny orange house with a red roof and a door cut out of the front.")),
        learn("Test and improve", "<p>The first version of a design is almost never the best one. Designers make it, test it, change it and make it again. Each test version is called a <strong>prototype</strong>.</p><!--term--><p>Ask a friend: What would you change? Then try it.</p>", terms=[term("Prototype", "A first version that you make to test an idea.", "Version 1")],
              cheat=cheat(("Prototype", "A first version, made to test an idea")), remember=["Start with a problem, then sketch and measure.", "Leave about 0.5 mm of space on each side of a part that must fit.", "Make it, test it, improve it."]),
    ]},
]

# ====================================================== Section 4 ======================================================
ROBOT_BAD = [{"t": "box", "size": [24, 18, 24], "at": [0, 0], "above": 5, "color": TEAL, "name": "Body"}, {"t": "box", "size": [16, 16, 12], "at": [0, 0], "above": 31, "color": ORANGE, "name": "Head"}, {"t": "cylinder", "size": [0.4, 0.4, 10], "at": [0, 0], "above": 42.5, "color": RED, "name": "Antenna"}]
ROBOT_GOOD = [{**ROBOT_BAD[0], "above": 0}, {**ROBOT_BAD[1], "above": 23}, {**ROBOT_BAD[2], "size": [3, 3, 10], "above": 34}]
S4 = [
    {"id": "how-a-3d-printer-works", "title": "How a 3D Printer Works", "summary": "See how a printer builds a solid object from very thin layers.", "steps": [
        learn("A hot glue gun that a computer moves", "<p>Most home and school printers work like a glue gun. They melt plastic and draw with it.</p>" + steps("<strong>Filament</strong> goes in. It is a long plastic string on a reel.", "The hot <strong>nozzle</strong> melts it and draws one layer.", "The plastic cools and becomes hard.", "The nozzle moves up a little and draws the next layer on top.") + "<!--term-->",
              terms=[term("Filament", "The plastic string that a 3D printer melts.", "PLA, 1.75 mm thick"), term("Nozzle", "The hot tip that the melted plastic comes out of.", "About 210 °C for PLA")],
              image=pic("printer-parts.svg", "A 3D printer with labels. A reel of filament at the top feeds the nozzle. The nozzle draws layers of plastic on the bed, and a half-finished stand is on the bed."), cheat=cheat(("Filament", "Plastic string on a reel"), ("Nozzle", "The hot tip that draws the layers"), ("Bed", "The plate that the object is printed on"))),
        learn("Try it: print the phone stand", "<p>Press <strong>Print it</strong>, or move the slider. Look at the yellow layer: it always has something under it.</p>", demo="layers"),
        quiz("Your phone stand is 80 mm high. Each layer is 0.2 mm thick. How many layers does it have?", ["400", "80", "160", "16"], "80 ÷ 0.2 = 400. That is why a 3D print can take hours."),
        learn("What is it made of?", table(["Material", "Good for", "Be careful"], ["PLA", "Beginners. It is easy to print.", "It goes soft at about 60 °C, so do not leave it in a hot car."], ["PETG", "Stronger objects, and warmer places", "It can leave thin strings."], ["TPU", "Things that bend, such as phone cases", "It is slow to print."])
              + "<p>Some printers do not use filament. A <strong>resin printer</strong> uses light to make a liquid hard. It can print very small details, but the liquid is harmful to touch, so it is not for beginners.</p>", cheat=cheat(("PLA", "The easiest material for beginners"))),
        quiz("Which material should a beginner choose?", ["PLA", "Resin", "TPU", "Metal powder"], "PLA is easy to print and does not cost much. That is why most schools use it."),
        learn("Remember", "<p>Now you know how the printer builds. Next, check that your design is ready for it.</p>", remember=["A 3D printer builds from the bottom to the top, in thin layers.", "Every layer needs something under it.", "PLA is the easiest material for beginners."]),
    ]},
    {"id": "ready-to-print", "title": "Is It Ready to Print?", "summary": "Check a design before you print it, and mend a robot that would go wrong.", "steps": [
        learn("Four checks before you print", steps("<strong>Flat:</strong> does it sit flat on the plate?", "<strong>Joined:</strong> is it one piece, with no gaps?", "<strong>Thick:</strong> are the thin parts at least 1 mm thick? 2 mm is better.", "<strong>Supported:</strong> does every part have something under it?"),
              image=pic("four-checks.svg", "Four pairs of small drawings, each with a wrong and a right one. Flat: a block in the air, and a block on the plate. Joined: two blocks with a gap, and two blocks that overlap. Thick: a very thin pole, and a thick pole. Supported: a wide flat top over nothing, and a sloping top."), cheat=cheat(("Flat, joined, thick, supported", "The four checks before you print"))),
        learn("Overhangs and supports", "<p>A part that sticks out over nothing is called an <strong>overhang</strong>.</p><!--term-->" + bullets("Slopes of up to about <strong>45 degrees</strong> from straight up usually print well.", "Flatter slopes need <strong>supports</strong>: thin towers that hold the plastic up. You break them off afterwards.") + "<p>Supports take time and plastic, and they leave marks. A good designer needs few of them. Your phone stand needs none: the back leans by only 20 degrees, and the window has sides of 45 degrees.</p>",
              terms=[term("Overhang", "A part that sticks out with nothing under it.", "The arms of a letter T"), term("Support", "Extra plastic that holds up an overhang while it prints.", "Break it off at the end")],
              image=pic("overhangs.svg", "Three shapes from the side. A Y shape with arms at 45 degrees prints without help. A T shape with flat arms droops. The same T shape with thin support towers under its arms prints well."), cheat=cheat(("Overhang", "A part with nothing under it"), ("45 degrees", "Steeper than this usually prints without supports"), ("Support", "Extra plastic that you break off afterwards"))),
        quiz("The letter T stands up on the plate. How can you print it with no supports?", ["Lay it flat on its back", "Print it upside down in the air", "Make it taller", "Use another colour"], "When the T lies flat, every part touches the plate, so nothing hangs over. (Standing on its head also works!)"),
        task("Mend the robot", "<p>This robot would not print. It fails three of the four checks.</p>" + steps("Select the <strong>Antenna</strong>. (Use the list <strong>Shapes in your design</strong>.) It is only 0.4 mm thick. Type <strong>3</strong> in Width and <strong>3</strong> in Depth.", "Select the <strong>Head</strong>. There is a gap under it. Type <strong>28</strong> in Above base, so it goes into the body.", "The head moved down, so the antenna must move too. Type <strong>39</strong> in its Above base.", "Press <strong>Select several</strong>, <strong>All</strong>, <strong>Group</strong>. Now the robot is one object.", "The whole robot is still in the air. Press <strong>Drop</strong>."),
             {"name": "robot", "start": ROBOT_BAD, "answer": [{"group": ROBOT_GOOD, "name": "Robot"}]},
             [check("shapes", "Still has its body, head and antenna", "A part is missing. Press Undo.", min=3), check("thick", "Every part is at least 2 mm thick", "Make the antenna thicker.", min=2), check("pieces", "Is all one piece", "Put the head into the body, and the antenna into the head."), check("on_base", "Sits flat on the plate", "Group the robot, then press Drop."),
              check("overall", "The robot is still standing up", "It should be about 24 × 18 × 44 mm. Did the parts fall down? Press Undo. Group them first, then press Drop.", min=[23, 17, 42])],
             ["Select the Antenna. Type 3 in Width and 3 in Depth.", "Select the Head. Type 28 in Above base.", "Select the Antenna. Type 39 in Above base.", "Press Select several, then All, then Group.", "Press Drop."],
             "Drop moves each shape by itself. A group drops as one shape, so group the robot first.", "The robot is flat, joined and thick enough. It is ready to print.",
             image=render("robot-bad", "A small robot in the 3D tool. Its body floats above the plate, its head floats above the body, and its antenna is as thin as a hair.")),
        fill("Tap the words to finish each sentence.", ["A design must sit [[flat]] on the plate.", "Its parts must be [[joined]].", "Walls should be at least [[1 mm]] thick.", "A flat overhang needs [[supports]]."], ["0.1 mm", "holes"], "Flat, joined, thick, supported. Check these four things every time."),
        learn("Remember", "<p>One minute of checking can save hours of printing.</p>", remember=["Check: flat, joined, thick, supported.", "Slopes up to about 45 degrees from straight up usually need no supports.", "Group a design before you press Drop."]),
    ]},
    {"id": "export-and-slice", "title": "Export and Slice", "summary": "Export your phone stand as an STL file, and learn what to do with it in a slicer.", "steps": [
        learn("What is an STL file?", "<p>An <strong>STL file</strong> holds the outside of your object as many small triangles. Nearly every 3D printer program can open it.</p><!--term-->" + bullets("It holds only the shape. It has <strong>no colours</strong>. The colour comes from the filament.", "It does not say which unit it uses. If the slicer asks, choose <strong>millimetres</strong>."),
              terms=[term("STL file", "A file that holds a 3D shape as triangles.", "phone-stand.stl")], image=pic("stl-triangles.svg", "A smooth ball on the left. On the right, the same ball made of many small flat triangles."), cheat=cheat(("STL", "A 3D shape stored as triangles. No colours"))),
        task("Export your phone stand", "<p>This is your own stand from Section 2.</p>" + steps("Turn the view and do the four checks: flat, joined, thick, supported.", "Press <strong>Export STL</strong> at the top of the tool. The file goes to your Downloads folder.", "Read the line under the 3D view. It tells you the size and the number of pieces.", "Press <strong>Submit</strong>."),
             stand(7), [ONE_PIECE, ON_BASE, check("overall", "The stand has the right size", "It should be about 60 × 81.5 × 80 mm.", size=[60, 81.5, 79.9], tol=1.2), check("exported", "You exported the STL file", "Press Export STL at the top of the tool.")],
             ["Press Select several, then All, then Group, if it is not one group yet.", "Press Export STL."], "The Export STL button is at the top right of the tool.", "You have a file that a 3D printer program can use.", project=True),
        learn("What does a slicer do?", "<p>A printer cannot read an STL file. It needs a list of moves, such as: go here, push out plastic, go up. A <strong>slicer</strong> makes this list. It cuts your shape into layers and plans the path of the nozzle.</p><!--term--><p>These slicers are free: <strong>UltiMaker Cura</strong>, <strong>PrusaSlicer</strong>, <strong>OrcaSlicer</strong> and <strong>Bambu Studio</strong>. Use the one that the maker of your printer suggests. You install it on a computer.</p>",
              terms=[term("Slicer", "A program that cuts a 3D shape into layers for a printer.", "PrusaSlicer"), term("G-code", "The list of moves that the printer follows.", "G1 X20 Y10")], cheat=cheat(("Slicer", "Cuts the shape into layers and makes the G-code"), ("G-code", "The moves that the printer follows"))),
        learn("How to slice your design", steps("Open the slicer and choose <strong>your printer</strong> and <strong>your filament</strong>.", "Open your STL file. It appears on a plate, as in our tool.", "Check that it sits flat and has the right size.", "Choose the settings. (See the table.)", "Press <strong>Slice</strong>. The slicer tells you how long the print takes and how much plastic it needs.", "Look at the <strong>preview</strong>. Move its slider to see each layer.", "Send the print to the printer, or save the file on a memory card or USB stick.")
              + "<p><strong>How long does it take?</strong> In our test in PrusaSlicer, the key ring needed about 20 minutes and the phone stand about 3 hours. Your printer may be faster or slower.</p>"
              + table(["Setting", "What it is", "Start with"], ["Layer height", "How thick each layer is. Thin layers look smoother but take longer.", "0.2 mm"], ["Infill", "How full the inside is. Objects do not need to be solid.", "15%"], ["Supports", "Towers under overhangs", "Off for the phone stand"], ["Material", "The filament in the printer", "PLA"]),
              image=pic("infill.svg", "A block cut open at three levels of infill. 0 percent is empty inside, 15 percent has a light grid inside, and 100 percent is solid."), cheat=cheat(("Layer height", "Start with 0.2 mm"), ("Infill", "How full the inside is. Start with 15%"))),
        quiz("You change the infill from 15% to 100%. What happens?", ["The print takes longer and uses more plastic", "The print is quicker and uses less plastic", "The object gets bigger and takes up more space", "The outer walls get thinner to save plastic"], "100% means that the inside is solid. The size stays the same, but the printer has much more to fill. 15% is strong enough for most objects."),
        fill("Tap the words to finish each sentence.", ["The CAD tool makes an [[STL file]].", "The [[slicer]] cuts it into layers.", "The printer follows the [[G-code]]."], ["photo", "barcode"], "Design, export, slice, print. The STL file holds the shape and the G-code holds the moves."),
        learn("Remember", "<p>You are one step away from holding your own design.</p>", remember=["Export STL makes the file for the slicer.", "Start with 0.2 mm layers, 15% infill and PLA.", "Always look at the preview before you print."]),
    ]},
    {"id": "print-it", "title": "Print It", "summary": "Print safely, watch the first layer, and find out what to do if you do not have a printer.", "steps": [
        learn("Stay safe", "<aside class=\"callout callout-red\"><p><strong>Warning:</strong> parts of a 3D printer get very hot. The nozzle can be over 200 °C and the bed about 60 °C. If you are under 18, print with an adult.</p></aside>"
              + bullets("Do not touch the nozzle, the bed or the moving parts while it prints.", "Open a window or use a room with good air. Hot plastic gives off tiny particles and fumes. Do not sit close to the printer for a long time.", "Let the bed cool down before you take off the print.", "Be careful with scrapers and with supports. They can be sharp.", "Do not leave a printer running when nobody is there.")),
        learn("Print your design", steps("Check that the bed is clean and that there is enough filament.", "Start the print.", "Watch the <strong>first layer</strong>. The lines must stick to the bed and touch each other. If they do not, stop the print and start again.", "Wait. The printer shows how much time is left.", "Let it cool. Bend the bed plate a little, or use a scraper, and lift the object off.", "Remove the supports, if there are any."),
              image=pic("first-layer.svg", "Two first layers from above. Good: the lines lie side by side with no gaps. Bad: the lines are apart and one has come loose."), cheat=cheat(("First layer", "Watch it. It must stick to the bed"))),
        quiz("The first layer does not stick to the bed. What should you do?", ["Stop the print and start again", "Wait and see if it gets better", "Push it down with your finger", "Make the room darker"], "Every other layer stands on the first one. If it is loose, the print will fail. Never touch it: the nozzle and the bed are hot."),
        learn("What went wrong?", table(["Problem", "What to try"], ["It came off the bed", "Clean the bed. Add a brim in the slicer: a thin, flat edge round the first layer."], ["The bottom of an overhang looks messy", "Turn supports on, or turn the object."], ["A part snapped off", "Make it thicker, or add a support block behind it. Check that the whole edge is inside the other part."], ["It is too tight", "Leave more space. Add 0.2 mm on each side and try again."], ["There are thin strings", "Dry the filament, or print a little cooler."])
              + "<p>Then go back to your design, change it, export it and print it again. Every designer does this.</p>", cheat=cheat(("Brim", "A thin edge that helps the first layer to stick"))),
        learn("No printer? No problem", bullets("<strong>School:</strong> ask your computing or design teacher.", "<strong>Library or makerspace:</strong> many have a 3D printer that you can use. You take your STL file on a USB stick.", "<strong>Online printing service:</strong> you upload the STL file, choose a material and pay. They print it and post it to you. Ask an adult first.") + "<p>Before you pay for a print, do the four checks again.</p>"),
        fill("One last look at the whole journey.", ["You [[design]] the object in the CAD tool.", "You [[export]] an STL file.", "You [[slice]] it with 0.2 mm layers.", "You [[print]] it and watch the first layer.", "You [[improve]] the design and try again."], ["delete", "scan"], "That is the whole journey, from an idea to an object in your hand.", title="The whole journey"),
        quiz("Which stand will use the least plastic?", ["One with a window and 15% infill", "One with a window and 100% infill", "One with no window and 100% infill", "One with no window and 15% infill"], "The window takes plastic away, and low infill leaves the inside mostly empty. You designed that!"),
        learn("What next?", bullets("Print your phone stand, or give the STL file to someone who can.", "Use the full <a href=\"../tools/3d-designer.html\">3D CAD Designer</a> for your own ideas. It is free.", "Write down one thing you would change in your stand. Then change it.") + "<p>Press <strong>Finish lesson</strong> to get your certificate.</p>", remember=["Hot parts, moving parts, fumes: print with care.", "The first layer is the most important one.", "Make it, test it, improve it."]),
    ], "certificate": True, "certificate_text": "and can design an object in 3D and get it ready to print."},
]

COURSE = {
    "title": "3D Design Basic: Make It Real",
    "page_title": "3D Design and Printing for Beginners: Free CAD Course",
    "intro": "Design real objects on your screen, then get them ready for a 3D printer. You start with the difference between 1D, 2D and 3D. Then you build a phone stand with your name on it in our free 3D CAD tool, one part in each lesson.",
    "description": "A free 3D design course for beginners. Learn 1D, 2D and 3D, build a phone stand in our online CAD tool, then export an STL file and get it ready to 3D print.",
    "level": "Beginner", "workload": "PT3H",
    "teaches": "3D design (CAD) for beginners: dimensions, solid shapes, holes, groups, text, STL files, slicing and 3D printing",
    "before": "You do not need to know anything first, and you do not need a 3D printer. For ages 11 and up, and for adults.",
    "device_note": "Best on a tablet or computer. It works on a phone too.",
    "how": ["<strong>Learn:</strong> each lesson explains one idea with a picture.", "<strong>Check:</strong> answer quick quiz questions and fill in the blanks.",
            "<strong>Build:</strong> make the objects in the 3D CAD Designer, right on the lesson page. <strong>Submit</strong> measures your design and tells you what to change.",
            "<strong>One big project:</strong> your phone stand grows from lesson to lesson in Section 2. In Section 4 you export it.",
            "<strong>Stuck?</strong> Open the hint, or ask for more help under the tool. It can show you the steps, or the finished design.",
            "<strong>Save:</strong> your progress and your designs are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
            "<strong>Design your own:</strong> the full <a href=\"../tools/3d-designer.html\">3D CAD Designer</a> is free to use at any time."],
    "sections": [
        {"number": 1, "title": "Flat or Solid?", "summary": "Learn what 1D, 2D and 3D mean, what CAD is, and how a design becomes a real object.", "file": "section-1.json", "notes": "notes-1.json"},
        {"number": 2, "title": "Build a Phone Stand", "summary": "Learn the 3D CAD tool with one big project: shapes, sizes, holes, turning and text.", "file": "section-2.json", "notes": "notes-2.json"},
        {"number": 3, "title": "Four Small Projects", "summary": "Make a key ring, a pencil pot, a medal and an object of your own.", "file": "section-3.json", "notes": "notes-3.json"},
        {"number": 4, "title": "From Screen to 3D Printer", "summary": "See how a 3D printer works, check your design, export it, slice it and print it safely.", "file": "section-4.json", "notes": "notes-4.json"},
    ],
    # The free guide, shown on the last lesson and at the end of the course page
    "bonus": {"href": "../guides/five-3d-models.html", "title": "Five Fun 3D Models",
              "text": "Ready to build more? Make a snowman, a racing car, a castle, a space rocket and a trophy in the 3D CAD Designer. Every step has a picture.",
              "label": "Start the free guide", "image": "../images/guides/five-3d-models/castle-finished.webp"},
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "course.json").write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for n, lessons in enumerate((S1, S2, S3, S4), 1):
        (OUT / f"section-{n}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    every = [s for part in (S1, S2, S3, S4) for lesson in part for s in lesson["steps"]]
    print(f"{sum(len(p) for p in (S1, S2, S3, S4))} lessons, {len(every)} steps, {sum(s['type'] == 'code' for s in every)} tasks, {sum(s['type'] == 'quiz' for s in every)} quizzes")
