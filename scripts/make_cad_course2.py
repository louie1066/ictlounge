"""Writes content/cad-course-2: course.json and section-1.json to section-4.json (3D Design Intermediate, /cad-course-2/).
Change the words here and run it again. Never edit the JSON. The tasks (steps, sizes, checks) come from cad_course2_builds.py.
Pictures: make_cad_diagrams2.py (drawn) and test_cad_courses.py --shots (taken from the 3D tool)."""
import json

from cad_course2_builds import CHECKS, T
from cad_steps import make_task
from make_cad_course import ROOT, bullets, cheat, fill, learn, quiz, steps, table, term

FOLDER = "cad-course-2"
OUT = ROOT / "content" / FOLDER
BASIC = "../cad-course/index.html"


# ---------- Helpers ----------
def pic(name, alt, w=640, h=480):
    return {"src": f"{FOLDER}/{name}", "alt": alt, "width": w, "height": h}


def render(name, alt):
    return pic(f"{name}.webp", alt, 800, 600)


def tool(name, alt):
    return pic(f"tool-{name}.webp", alt, 1200, 768)


def make(name, title, intro, alt, hint, done):
    return make_task(FOLDER, T[name], CHECKS[name], title, intro, name, alt, hint, done)


# What each screenshot shows
ALT = {
    "pegs": "A flat blue strip with five short orange pegs standing in a row on it.",
    "pen-1": "A teal block with rounded edges. One grey, see-through cylinder stands in it near the left end.",
    "pen-2": "A teal block with rounded edges and a row of four grey, see-through cylinders standing in it.",
    "pen-3": "A teal block with rounded edges and two rows of four round holes in its top.",
    "sign-1": "A flat navy board with a raised yellow frame round its edges.",
    "sign-2": "A navy sign with a yellow frame. The word OPEN is cut right through it in stencil letters, and there is a small hole near each top corner.",
    "hook-1": "A long red plate lying flat. A red post stands on it, with an orange wedge sloping against one side of the post.",
    "hook-2": "The red hook lying on its back. A yellow cone and a yellow half ball make a round cap on the end of the post.",
    "hook-3": "The finished wall hook lying on its back, with a round yellow cap, an orange brace and a screw hole near each end of the red plate.",
    "box-1": "An open purple box with thin walls and a floor.",
    "box-2": "An open purple box. In front of it, the yellow lid lies upside down, with its raised lip facing up.",
    "box-3": "The finished box and lid. The open purple box has a half round notch in the top of its front wall, and the yellow lid lies in front of it.",
    "box-3-below": "The box and lid seen from below. The word KEYS can be read on the underside of the lid.",
    "tight-lid": "A purple box with its yellow lid on top.",
    "own": "An open green coin tube with a round window in its side. An orange cap with a raised ring lies beside it.",
}


def shot(name):
    return render(name, ALT[name])


# ====================================================== Section 1 ======================================================
S1 = [
    {"id": "duplicate-and-repeat", "title": "Duplicate and Repeat", "summary": "See what is new in this course, then make a row of equal pegs with one button.", "steps": [
        learn("Make it fit", "<p>You can already build with shapes, exact sizes, holes, groups and text. Now you will make parts that are <strong>equally spaced</strong>, parts that <strong>match</strong> and parts that <strong>fit together</strong>.</p>"
              "<p>You start with a warm-up: a row of five pegs. Then you make a pen block, a stencil sign, a wall hook, a box with a lid and a design of your own.</p>",
              image=shot("pegs")),
        learn("How to read the steps", "<p>The steps in this course are shorter. Two words stand for three numbers each.</p>"
              + table(["In the steps", "What you type"], ["Size: 8, 8, 12", "Width 8, Depth 8, Height 12"], ["Position: -36, 0, 3", "Left / right -36, Front / back 0, Above base 3"])
              + "<p>Type the numbers in that order. The position boxes are under <strong>Position and turn</strong>.</p>",
              cheat=cheat(("Size", "Width, Depth, Height"), ("Position", "Left / right, Front / back, Above base"))),
        learn("Duplicate", "<p><strong>Duplicate</strong> makes a copy of the selected shape, with the same size and colour.</p><!--term--><p>It can also repeat a move:</p>"
              + steps("Press <strong>Duplicate</strong>.", "Type the new place for the copy.", "Press <strong>Duplicate</strong> again straight away. The next copy moves by the same amount."),
              terms=[term("Duplicate", "To make an exact copy of a shape.", "Five equal pegs")],
              image=tool("duplicate", "The 3D tool with the Duplicate button outlined. A blue strip holds two orange pegs, and the copy is selected."),
              cheat=cheat(("Duplicate", "Copies the selected shape, and can repeat the last move"))),
        quiz("A peg is at Left / right -36. You duplicate it and move the copy to -18. Then you press Duplicate again. Where is the third peg?", ["0", "-18", "-36", "18"],
             "The copy moved 18 mm to the right, so the next copy moves 18 mm to the right again: -18 + 18 = 0."),
        make("pegs", "Warm-up: a row of pegs", "<p>Five pegs by hand would mean typing five sizes and five places. Duplicate does most of the work.</p>", ALT["pegs"],
             "Are the copies in the wrong places? Press Undo. After you move the first copy, do not press anything else before you press Duplicate again.",
             "You have five equal pegs, all 18 mm apart."),
        learn("Remember", "<p>Copies are quick, and they are exactly the same as the first shape.</p>",
              remember=["Size means Width, Depth, Height.", "Position means Left / right, Front / back, Above base.", "Duplicate, move the copy, then Duplicate again to repeat the move."]),
    ]},
    {"id": "the-pen-block", "title": "The Pen Block", "summary": "Work out equal spacing, then cut a row of four pen holes.", "steps": [
        learn("The plan", "<p>A pen block is a heavy block with holes that hold your pens upright. Yours has two rows of four holes.</p>"
              + table(["Part", "Shape", "Size (mm)"], ["Block", "Box with rounded edges", "96, 56, 40"], ["Each hole", "Cylinder, made a hole", "12, 12, 50"])
              + "<p>The holes start 5 mm above the plate, so the block has a floor.</p>",
              image=shot("pen-3")),
        learn("Spacing: middle to middle", "<p>Positions give the <strong>middle</strong> of a shape. So we measure spacing from the middle of one hole to the middle of the next.</p><!--term-->"
              "<p>Spacing = hole width + gap between the holes. For us: 12 + 10 = <strong>22 mm</strong>.</p>",
              terms=[term("Spacing", "The distance from the middle of one thing to the middle of the next.", "22 mm between pen holes")],
              image=pic("spacing.svg", "Four round holes in a row, seen from above. Each hole is 12 mm wide, there is a gap of 10 mm between two holes, and the middles are 22 mm apart."),
              cheat=cheat(("Spacing", "Middle to middle: width + gap"))),
        quiz("Holes are 8 mm wide. You want a gap of 6 mm between them. How far apart are their middles?", ["14 mm", "6 mm", "8 mm", "2 mm"],
             "Add the width and the gap: 8 + 6 = 14 mm."),
        make("pen-1", "Pen block 1: the block and one hole", "<p>Start with the block and the first hole. Rounded edges make the block nicer to hold.</p>", ALT["pen-1"],
             "Is the cylinder solid? Select it and press Make hole. Check that the minus signs are in its Position.",
             "The first hole is in place. It will cut when you group it later."),
        make("pen-2", "Pen block 2: a row of holes", "<p>The other three holes are copies, each 22 mm further to the right.</p>", ALT["pen-2"],
             "Is the spacing wrong? Undo the copies. Duplicate once, type the position, then press Duplicate twice more with nothing in between.",
             "You have a row of four holes, equally spaced."),
        learn("Remember", "<p>Do not group yet. The row has one more job in the next lesson.</p>",
              remember=["Positions give the middle of a shape.", "Spacing is the width of a hole plus the gap."]),
    ]},
    {"id": "cut-a-whole-row", "title": "Cut a Whole Row", "summary": "Group four holes into one cutter, copy it and finish the pen block.", "steps": [
        learn("A group of holes is one cutter", "<p>You can group holes with each other. The result is one hole shape with several parts.</p><!--term-->"
              + bullets("It moves as one shape.", "One press of <strong>Duplicate</strong> copies every hole in it.", "When you group it with a solid, all the holes cut at once."),
              terms=[term("Cutter", "A hole shape, or a group of holes, that you use to cut.", "A row of four holes")],
              image=tool("group-holes", "Four grey holes grouped together in a teal block. The list of shapes is outlined and shows Box and Group (hole)."),
              cheat=cheat(("Cutter", "A group of holes that moves, copies and cuts as one"))),
        quiz("A cutter has 4 holes. You duplicate it once, move the copy and group both with a block. How many holes does the block get?", ["8", "4", "2", "5"],
             "Each cutter has 4 holes, and you have two cutters: 4 + 4 = 8."),
        make("pen-3", "Pen block 3: two rows", "<p>Make the row into one cutter, copy it for the second row, then cut both.</p>", ALT["pen-3"],
             "Only one hole copied? You duplicated a single cylinder. Press Undo, then group the four holes before you press Duplicate.",
             "Your pen block is finished, with eight equal holes."),
        learn("Remember", "<p>Build one row well, then copy it. It works for window grids, game boards and vents too.</p>",
              remember=["A group of holes is one cutter.", "Group first, then duplicate the whole row."]),
    ]},
]

# ====================================================== Section 2 ======================================================
S2 = [
    {"id": "line-up-a-frame", "title": "Line Up a Frame", "summary": "Use Line up to put four strips exactly on the edges of a sign, with no sums.", "steps": [
        learn("The plan", "<p>You will make a sign with a raised frame and words cut right through it. First comes the frame.</p>"
              + table(["Part", "Shape", "Size (mm)"], ["Board", "Box", "120, 50, 3"], ["Front and back strips", "Box", "120, 4, 4"], ["Side strips", "Box", "4, 50, 4"]),
              image=shot("sign-2")),
        learn("Line up moves to the edge", "<p><strong>Line up</strong> gives the selected shapes the same side or middle. A side button uses the <strong>outermost</strong> edge of all the selected shapes.</p>"
              "<p>So put a new strip in the middle of the board first. The board then has the outermost edge, and only the strip moves.</p>",
              image=pic("line-up.svg", "Two boards seen from above. Before: a thin strip lies across the middle of the board. After pressing Front: the strip lies along the front edge of the board, and the board has not moved."),
              cheat=cheat(("Line up, side button", "Moves shapes to the outermost edge of the selection"))),
        learn("The Line up buttons", "<p>Select two or more shapes to see the buttons. There are three rows.</p>"
              + table(["Row", "Buttons"], ["First", "Left, Middle, Right"], ["Second", "Front, Middle, Back"], ["Third", "Bottom, Middle, Top"])
              + "<p>After you line up, press <strong>Done</strong> to stop selecting several shapes.</p>",
              image=tool("line-up", "The 3D tool with the three rows of Line up buttons outlined. A navy board and a yellow strip are selected, and the strip is on the front edge.")),
        quiz("A strip lies in the middle of a board. You select both and press Right in the first row. What moves?", ["Only the strip, to the right edge", "Only the board, to the left", "Both shapes, to the middle of the plate", "Nothing moves"],
             "The board already has the right-most edge. The strip moves until its right side is level with it."),
        make("sign-1", "Sign 1: the board and frame", "<p>A frame makes the sign stronger and looks finished. Line up puts each strip exactly on an edge.</p>", ALT["sign-1"],
             "Did the wrong shape move? Press Undo. Add the strip at its Position first, then select only the board and that strip.",
             "The frame follows the edges of the board exactly."),
        learn("Remember", "<p>Line up saves you from working out half widths.</p>",
              remember=["Side buttons move shapes to the outermost edge.", "Start the small part in the middle of the big part."]),
    ]},
    {"id": "cut-out-letters", "title": "Cut Out Letters", "summary": "Cut words right through a sign, and stop the middles of letters falling out.", "steps": [
        learn("Why middles fall out", "<p>Cut an O right through a board. The middle of the O is not joined to anything, so it drops out as a loose piece. The same happens with P, A, B, D and R.</p>"
              "<p>The answer is a <strong>bridge</strong>: a thin strip that holds the middle in place.</p><!--term-->",
              terms=[term("Bridge", "A thin strip that keeps the middle of a cut letter joined.", "The two gaps in a stencil O")],
              image=pic("bridges.svg", "Two yellow plates. On the first, a plain letter O is cut through and its round middle is loose. On the second, the O has two bridges, so its middle stays joined."),
              cheat=cheat(("Bridge", "Holds the middle of a cut letter in place"))),
        learn("The Stencil font", "<p>The <strong>Stencil</strong> font has bridges built in. Choose it in the <strong>Font</strong> list.</p><!--term--><p>Press <strong>Bold</strong> to turn it <strong>off</strong>. Bold makes the letters fatter, and that closes the bridges.</p>",
              terms=[term("Stencil", "A plate or a font where cut letters keep their middles.", "Letters painted on a crate")],
              image=tool("stencil", "The 3D tool with the Bold button outlined and turned off. The Font list says Stencil, and the word OPEN is a hole on the framed sign."),
              cheat=cheat(("Stencil font", "Cut letters with bridges; turn Bold off"))),
        fill("Tap the words to finish each sentence.", ["The middle of a cut O needs a [[bridge]].", "Use the [[Stencil]] font to cut letters.", "Turn [[Bold]] off, so the gaps stay open."], ["Plain", "Italic"],
             "The Stencil font leaves bridges. Bold would fill them in."),
        make("sign-2", "Sign 2: holes and letters", "<p>Two small holes let you hang the sign. The words are a hole too, taller than the board, so they cut right through.</p>"
             "<p>You can type your own short word in place of OPEN.</p>", ALT["sign-2"],
             "Do bits of a letter fall out? Choose the Stencil font and turn Bold off. Do the letters run into the frame? Make the Letter height smaller.",
             "Your words are cut right through, and no part falls out."),
        learn("Remember", "<p>Look at every cut letter from above before you print.</p>",
              remember=["A cut middle falls out without a bridge.", "Use Stencil with Bold off.", "A text hole must be taller than the board to cut through."]),
    ]},
    {"id": "build-a-wall-hook", "title": "Build a Wall Hook", "summary": "Build a strong hook with a brace and a sloped cap that prints without supports.", "steps": [
        learn("The plan", "<p>This hook is screwed to a wall. It has a back plate, an arm, a brace and a cap that stops things sliding off. It is for <strong>light things only</strong>, such as a hat or earphones.</p>"
              "<p>You build it <strong>lying on its back</strong>, and print it that way too. The arm points up from the plate.</p>",
              image=shot("hook-3")),
        learn("A brace and Turn Z", "<p>An arm joined only at its end can snap. A sloping <strong>brace</strong> under it shares the pull.</p><!--term-->"
              "<p>Our brace is a <strong>Wedge</strong>. It needs to face the other way, so you turn it on <strong>Z</strong>, like a door.</p>",
              terms=[term("Brace", "A sloping part that makes a joint stronger.", "The wedge under the arm")],
              image=shot("hook-1"),
              cheat=cheat(("Brace", "A sloping part that strengthens a joint"), ("Wedge", "A shape with one sloping side"), ("Turn Z", "Turns a shape like a door"))),
        make("hook-1", "Hook 1: plate, arm and brace", "<p>The back plate takes the screws, the arm holds your things and the wedge props up the arm.</p>", ALT["hook-1"],
             "Does the wedge slope the wrong way? Check that Turn Z is 90, not Turn X or Turn Y.",
             "The arm and its brace are one strong shape with the plate."),
        learn("A cap with a slope", "<p>A flat cap on the arm would have nothing under its edge. A <strong>cone</strong> under the cap gives a slope instead.</p>"
              + bullets("<strong>Width of the top</strong> at 50% makes the narrow end half as wide as the wide end.", "<strong>Flip and centre</strong>, then <strong>Up / down</strong>, turns the cone upside down.", "A <strong>Half ball</strong> on top rounds it off.") + "<!--term-->",
              terms=[term("Flip", "To mirror a shape, such as top to bottom.", "A cone with its wide end up")],
              image=tool("flip", "The 3D tool with the Flip and centre panel outlined. A yellow cone sits upside down on the end of the red arm."),
              cheat=cheat(("Cone, Width of the top", "How wide the top is, as a percentage"), ("Flip, Up / down", "Turns a shape upside down"), ("Half ball", "A rounded cap with a flat base"))),
        quiz("Why does the hook have a cone under its round cap?", ["So each layer has something under it", "So the hook can hold water", "So the screws are hidden", "So the arm can turn round"],
             "A 3D printer cannot print on air. The sloping cone grows outwards a little with each layer."),
        make("hook-2", "Hook 2: the cap", "<p>The cap stops things sliding off the end of the arm.</p>", ALT["hook-2"],
             "Is the wide end of the cone at the bottom? Select the cone, open Flip and centre and press Up / down once.",
             "The cap is rounded on top and sloped underneath."),
        learn("Remember", "<p>Next, the hook needs holes for its screws.</p>",
              image=pic("hook-slope.svg", "Two hooks seen from the side as they are printed. A flat cap has edges with nothing under them. A cap with a cone under it has sloping edges that are supported."),
              remember=["Think about how a part will print while you design it.", "A brace makes an arm much stronger.", "A slope can take the place of a flat overhang."]),
    ]},
    {"id": "holes-for-screws", "title": "Holes for Screws", "summary": "Make a countersunk screw hole, copy it and finish the wall hook.", "steps": [
        learn("Countersunk holes", "<p>Many screws have a head shaped like a cone. A hole with a matching cone at the top lets the head sit level with the surface.</p><!--term-->"
              + table(["Part of the cutter", "Shape", "Size (mm)"], ["For the thread", "Cylinder", "4.5, 4.5, 12"], ["For the head", "Cone, flipped", "9, 9, 3"]),
              terms=[term("Countersunk hole", "A screw hole with a cone shaped top, so the screw head sits level.", "The holes in a hinge")],
              image=pic("countersink.svg", "A plate cut in half through a screw hole. The hole is 4.5 mm wide and opens out to 9 mm at the top. The head of a screw sits level with the top of the plate."),
              cheat=cheat(("Countersunk hole", "A thin hole plus a cone, so the screw head is level"))),
        quiz("What goes wrong if a screw head sticks out from your hook?", ["It can scratch or catch your things", "The hole cannot be cut at all", "The back plate becomes thicker", "The brace stops working"],
             "A level screw head leaves a smooth front. That is the job of the cone."),
        make("hook-3", "Hook 3: the screw holes", "<p>Join a cylinder and a cone into one screw hole cutter, then copy it to the other end.</p>", ALT["hook-3"],
             "No cone shaped top in the hole? Check that the cone is flipped Up / down and that both cutters are holes before you group.",
             "Your hook is finished, with two countersunk holes."),
        learn("Remember", "<p><strong>Safety:</strong> ask an adult to help you with screws and tools. Use your hook for light things only.</p>",
              remember=["A cone cutter lets a screw head sit level.", "Make one cutter, then copy it for each screw."]),
    ]},
]

# ====================================================== Section 3 ======================================================
S3 = [
    {"id": "the-box", "title": "The Box", "summary": "Plan the walls with a short sum, then make a hollow box.", "steps": [
        learn("The plan", "<p>You will make a small box for keys or coins, with a lid that stays on. The box and the lid are two separate parts, printed side by side.</p>",
              image=shot("box-3")),
        learn("Walls from two sizes", "<p>You choose the outside size and the <strong>wall thickness</strong>. The inside is smaller by two walls, one on each side.</p><!--term-->"
              + table(["Direction", "Sum", "Inside"], ["Width", "80 - 3 - 3", "74 mm"], ["Depth", "60 - 3 - 3", "54 mm"])
              + "<p>The hole for the inside starts at Above base 3, so the floor is 3 mm thick.</p>",
              terms=[term("Wall thickness", "How thick the side of a hollow object is.", "3 mm")],
              image=pic("box-walls.svg", "The box cut in half, seen from the front. It is 80 mm wide outside and 74 mm wide inside, with walls and a floor 3 mm thick."),
              cheat=cheat(("Inside size", "Outside size - 2 × wall thickness"))),
        quiz("A box is 100 mm wide outside, with walls 2 mm thick. How wide is the inside?", ["96 mm", "98 mm", "104 mm", "50 mm"],
             "There are two walls: 100 - 2 - 2 = 96 mm."),
        make("box-1", "Box 1: the hollow box", "<p>The inside is a hole that is taller than the space left in the box, so the top is open.</p>", ALT["box-1"],
             "No floor? The hole's Above base must be 3. Select it before you group, and check its Position.",
             "The box is hollow, with 3 mm walls and floor."),
        learn("Remember", "<p>Write down your inside size. The lid depends on it.</p>",
              remember=["Inside size is the outside size take away two walls.", "The hole starts as high as the floor is thick."]),
    ]},
    {"id": "a-lid-that-fits", "title": "A Lid That Fits", "summary": "Leave a small gap round the lip, so the lid goes on without getting stuck.", "steps": [
        learn("Same size will not fit", "<p>The lid has a <strong>lip</strong>: a raised ring that goes inside the box.</p><!--term--><p>A lip of 74 mm will not go into a 74 mm box. Printed plastic spreads a little, so you must leave room. This room is the <strong>clearance</strong>. Designers also talk about <strong>tolerance</strong>: how far a real size may be from the planned size.</p><!--term--><!--term-->",
              terms=[term("Lip", "A raised edge on a lid that goes inside the box.", "Under the lid of a lunch box"),
                     term("Clearance", "A small gap left so that two parts can fit together.", "0.3 mm on each side"),
                     term("Tolerance", "How far a real size may be from the planned size.", "A print 0.2 mm too wide")],
              image=pic("lid-gap.svg", "The lid on the box, cut in half. The inside of the box is 74 mm and the lip is 73.4 mm, so there is a gap of 0.3 mm on each side. The gap is drawn larger than it is."),
              cheat=cheat(("Lip", "The raised edge of a lid that goes inside the box"), ("Clearance", "The gap between two parts that fit together"), ("Tolerance", "How far a real size may be from the plan"))),
        quiz("The inside of a box is 50 mm wide. You want 0.3 mm of clearance on each side. How wide is the lip?", ["49.4 mm", "49.7 mm", "50.6 mm", "50.3 mm"],
             "There is a gap on each side: 50 - 0.3 - 0.3 = 49.4 mm."),
        fill("Tap the words to finish each sentence.", ["Our box is [[74]] mm wide inside.", "Our lip is [[73.4]] mm wide.", "So the gap on each side is [[0.3]] mm."], ["0.6", "80"],
             "74 - 73.4 = 0.6, and half of 0.6 is 0.3.", title="The lid sum"),
        make("box-2", "Box 2: the lid", "<p>The lid is printed upside down, with its flat top on the plate and the lip pointing up.</p>", ALT["box-2"],
             "Did the box change too? Press Undo. Select only Box, Box 2 and Box 3 (hole) before you group.",
             "You have a box and a lid with a 0.3 mm gap on each side."),
        learn("Remember", "<p>The gap is small, but it decides if the lid fits.</p>",
              remember=["Parts that fit need clearance.", "0.6 mm smaller gives 0.3 mm on each side.", "Printers differ, so test the fit."]),
    ]},
    {"id": "mend-a-tight-lid", "title": "Mend a Tight Lid", "summary": "Ungroup a finished part, change one size and group it again.", "steps": [
        learn("Change one part of a group", "<p>A group acts as one shape, so you cannot type a new size for one part of it. <strong>Ungroup</strong> gives you the parts again.</p>"
              + steps("Select the group.", "Press <strong>Ungroup</strong>.", "Change the part that is wrong.", "Select the same parts and press <strong>Group</strong>."),
              image=tool("ungroup", "A box with its lid after Ungroup. The list of shapes is outlined, and the two parts of the lid, Box and Box 2, are selected."),
              cheat=cheat(("Ungroup, change, Group", "How to mend one part of a finished shape"))),
        quiz("A lip is the same width as the inside of its box, 74 mm. What width gives 0.3 mm on each side?", ["73.4 mm", "73.7 mm", "74.6 mm", "68 mm"],
             "Take the gap off twice: 74 - 0.3 - 0.3 = 73.4 mm."),
        make("tight-lid", "Mend the tight lid", "<p>This lid has a lip as wide as the inside of the box, so it would jam. Make the lip smaller in both directions.</p>", ALT["tight-lid"],
             "Is the message still about one piece? Change Box 2, the lip, not Box. Set both Width and Depth.",
             "The lip now has a gap all round."),
        learn("Remember", "<p>Designers often print, find a tight part and change one number.</p>",
              remember=["Ungroup to change one part, then group again.", "Change the width and the depth of a lip."]),
    ]},
    {"id": "notch-and-label", "title": "Notch and Label", "summary": "Add a finger notch to the box and cut a label into the top of the lid.", "steps": [
        learn("A finger notch", "<p>A tight, neat lid can be hard to lift. A <strong>notch</strong> in the front wall gives your finger a place to push the lid up.</p><!--term-->"
              "<p>It is a cylinder hole lying on its side, half above the top of the box.</p>",
              terms=[term("Notch", "A small cut in an edge.", "A half circle in a box wall")],
              image=shot("box-3"),
              cheat=cheat(("Notch", "A small cut in an edge, for a finger"))),
        learn("Words on the underside", "<p>The lid lies upside down, so the face on the plate is its <strong>top</strong>. The label is cut into that face.</p>"
              + bullets("<strong>Flip</strong> the text <strong>Front / back</strong>. It then reads correctly when you turn the lid over.", "The text starts at Above base -1, so it cuts 1 mm deep."),
              cheat=cheat(("Flip, Front / back", "Mirrors words that are cut underneath"))),
        quiz("The text hole is 2 mm thick and its Above base is -1. How deep does it cut into the lid?", ["1 mm", "2 mm", "3 mm", "0.5 mm"],
             "The hole goes from -1 to 1. Only the part above the plate, from 0 to 1, is inside the lid."),
        make("box-3", "Box 3: notch and label", "<p>The notch helps you open the box, and the label says what is inside. You can type your own short word in place of KEYS.</p>", ALT["box-3"],
             "Did the box and lid join into one group? Press Undo. Each time, select only the two shapes in the step.",
             "Your box and lid are finished."),
        learn("Read it from below", "<p>Choose <strong>Below</strong> in the View list to check your label. The words should read the right way round. Then choose <strong>Corner</strong> again.</p>",
              image=shot("box-3-below"),
              remember=["A notch gives your finger a place to push.", "Check words underneath with the Below view."]),
    ]},
]

# ====================================================== Section 4 ======================================================
S4 = [
    {"id": "test-the-fit", "title": "Test the Fit", "summary": "Choose a loose, sliding or tight fit, and test it with a small print first.", "steps": [
        learn("Three kinds of fit", "<p>The gap decides how two parts behave. These are good <strong>starting points</strong> for the gap on each side.</p><!--term--><!--term--><!--term-->"
              + table(["Fit", "Gap on each side", "Use it for"], ["Tight", "0.1 mm", "A peg that should stay in"], ["Sliding", "0.3 mm", "A lid that you take off often"], ["Loose", "0.5 mm", "A rod that must turn freely"])
              + "<p>We checked the designs in this course in the tool. We did not print them, and printers differ.</p>",
              terms=[term("Tight fit", "Parts that push together and stay.", "A peg in a model"), term("Sliding fit", "Parts that move on and off by hand.", "A box lid"),
                     term("Loose fit", "Parts that move freely.", "A wheel on a rod")],
              image=pic("fits.svg", "Three pegs in holes, cut in half. The tight fit has a gap of 0.1 mm on each side, the sliding fit 0.3 mm and the loose fit 0.5 mm. The gaps are drawn larger than they are."),
              cheat=cheat(("Tight fit", "About 0.1 mm on each side"), ("Sliding fit", "About 0.3 mm on each side"), ("Loose fit", "About 0.5 mm on each side"))),
        learn("Print a small test piece", "<p>Do not spend hours on a box to find that the lid jams. Print a small piece first, such as one corner or one peg and hole.</p><!--term-->"
              + bullets("Too tight: make the gap 0.1 mm bigger on each side.", "Too loose: make the gap 0.1 mm smaller on each side.", "Change one thing, then print again.")
              + f"<p>A 3D printer gets very hot. If you are under 18, print with an adult. See <a href=\"{BASIC}\">3D Design Basic, Section 4</a>.</p>",
              terms=[term("Test piece", "A small print that checks one thing before the whole object.", "A peg and a hole")],
              cheat=cheat(("Test piece", "A small print to check a fit first"))),
        quiz("A 10 mm peg should slide in and out. Which hole width is a good start?", ["10.6 mm", "10 mm", "10.3 mm", "9.4 mm"],
             "A sliding fit has about 0.3 mm on each side: 10 + 0.3 + 0.3 = 10.6 mm."),
        fill("Sort the jobs: which fit does each one need?", ["A lid you lift off every day: [[sliding]].", "A wheel that spins on its rod: [[loose]].", "A peg that must never fall out: [[tight]]."], ["sticky", "solid"],
             "The more the parts must move, the bigger the gap.", title="Choose the fit"),
        learn("Remember", "<p>Now you can plan two parts of your own.</p>",
              remember=["Gaps are given for each side.", "Start with 0.1 mm tight, 0.3 mm sliding, 0.5 mm loose.", "Print a small test piece and change the gap by 0.1 mm."]),
    ]},
    {"id": "plan-two-parts", "title": "Plan Two Parts", "summary": "Write a short brief and a parts list before you build your own design.", "steps": [
        learn("Write a brief", "<p>Before you build, write a <strong>brief</strong> in a few lines.</p><!--term-->"
              + table(["Question", "Our coin tube"], ["What goes in?", "Coins up to 25 mm wide"], ["How do the parts join?", "A ring on the cap goes into the tube"], ["How will it print?", "Both parts flat on the plate, open side up"]),
              terms=[term("Brief", "A short note of what a design must do.", "Hold coins and have a cap")],
              image=pic("tube-plan.svg", "A dimensioned drawing of the coin tube and its cap, cut in half. The tube is 32 mm wide, 26 mm inside and 50 mm high. The cap is 32 mm wide and 8 mm high, with a ring 25.4 mm wide."),
              cheat=cheat(("Brief", "What it holds, how it joins, how it prints"))),
        learn("Make a parts list", "<p>A <strong>parts list</strong> names every shape and its size. It shows mistakes in your sums before you build.</p><!--term-->"
              + table(["Part", "Shape", "Size (mm)"], ["Tube wall", "Tube, wall 3", "32, 32, 50"], ["Tube floor", "Cylinder", "32, 32, 3"], ["Cap top", "Cylinder", "32, 32, 3"], ["Cap ring", "Tube, wall 2", "25.4, 25.4, 6"], ["Window", "Cylinder, made a hole", "12, 12, 60"])
              + "<p>A <strong>Tube</strong> is a new shape: a cylinder that is already hollow. You set its <strong>Wall thickness</strong>.</p>",
              terms=[term("Parts list", "A table of every part with its shape and size.", "Tube, 32 × 32 × 50 mm")],
              cheat=cheat(("Parts list", "Every part, its shape and its size"), ("Tube", "A hollow cylinder; you set the wall thickness"))),
        quiz("A tube is 40 mm wide with a wall 3 mm thick. A ring must slide into it with 0.3 mm on each side. How wide is the ring?", ["33.4 mm", "34 mm", "39.4 mm", "36.4 mm"],
             "The inside is 40 - 3 - 3 = 34 mm. Then take off two gaps: 34 - 0.6 = 33.4 mm."),
        fill("Tap the words to finish each sentence.", ["A [[brief]] says what the design must do.", "A [[parts list]] gives each shape and size.", "Parts that fit need [[clearance]]."], ["notch", "brace"],
             "Plan the job, then the parts, then the gaps."),
        learn("Remember", "<p>Sketch your two parts on paper now, with sizes. You will use the sketch next.</p>",
              remember=["Ask what goes in, how the parts join and how they print.", "Write a parts list before you build."]),
    ]},
    {"id": "make-your-own-design", "title": "Make Your Own Design", "summary": "Build your own two-part object, or a coin tube with a cap, then test and improve it.", "steps": [
        learn("The plan", "<p>Make something with <strong>two parts</strong> that fit together. Use your own plan, or build our coin tube. Its window shows how full it is.</p>",
              image=shot("own")),
        learn("How your design is checked", "<p><strong>Submit</strong> checks general things, so your design can be different from ours.</p>"
              + bullets("There are two separate parts.", "It uses at least 5 shapes and at least one hole.", "It sits flat on the plate.", "Every solid shape is at least 2 mm thick.", "It is no bigger than 150 mm in any direction.")
              + "<p>Submit cannot tell if your two parts fit, so check your gap sums yourself.</p>"),
        quiz("Your two parts touch each other on the plate. What will Submit say?", ["The design is not in two separate parts", "The design is bigger than 150 mm", "There is no hole in the design", "The shapes are too thin"],
             "Parts that touch count as one piece. Move one part away until there is a clear space."),
        make("own", "Build your two-part design", "<p>Use your own plan, or build our coin tube with these steps. Keep the two parts apart on the plate.</p>", ALT["own"],
             "Is it all one piece? Move one part further away. Each part must be grouped by itself.",
             "You have designed an object with two parts that fit together."),
        learn("Test, improve and what next", "<p>Print a test piece of the join first: for the tube, a short ring of the tube and the cap. If it is tight or loose, change the gap by 0.1 mm.</p>"
              + bullets("<strong>Make it your own:</strong> add a label, change the width or make a second cap.", f"Printing help is in <a href=\"{BASIC}\">3D Design Basic, Section 4</a>.", "Next is <a href=\"../cad-course-3/index.html\">3D Design Advanced</a>, where your parts move.")
              + "<p>Press <strong>Finish lesson</strong> to get your certificate.</p>",
              remember=["Check the gap, print a test piece, then improve.", "Spacing, Line up, cutters and clearance work in any design."]),
    ], "certificate": True, "certificate_text": "and can design parts in 3D that fit together."},
]


def section(number, title, summary, name, alt):
    return {"number": number, "picture": {"src": f"{FOLDER}/{name}", "width": 480, "height": 340, "alt": alt}, "title": title, "summary": summary,
            "file": f"section-{number}.json", "notes": f"notes-{number}.json"}


COURSE = {
    "title": "3D Design Intermediate: Make It Fit",
    "page_title": "3D Design Intermediate: Free CAD Course",
    "intro": "Make parts that are equally spaced, match each other and fit together. You build a pen block, a stencil sign, a wall hook and a box with a lid in our free 3D CAD tool, then design two parts of your own.",
    "description": "A free intermediate 3D design (CAD) course. Make a pen block, stencil sign, wall hook and a box with a lid that fits, in our free online tool.",
    "level": "Intermediate", "workload": "PT4H",
    "teaches": "3D design (CAD): duplicating, equal spacing, lining up, stencil lettering, braces, screw holes, clearance and two-part designs",
    "before": f"Do <a href=\"{BASIC}\">3D Design Basic</a> first: this course uses its shapes, exact sizes, holes, groups, turning and text. You do not need a 3D printer. For ages 12 and up, and for adults.",
    "device_note": "Best on a tablet or computer. It works on a phone too.",
    "how": ["<strong>Learn:</strong> each lesson explains one idea with a picture.", "<strong>Check:</strong> answer quick quiz questions and fill in the blanks.",
            "<strong>Build:</strong> make the objects in the 3D CAD Designer, right on the lesson page. <strong>Submit</strong> measures your design and tells you what to change.",
            "<strong>Full steps:</strong> every task lists each shape with its size and place. In your own design at the end, you can choose everything yourself.",
            "<strong>Stuck?</strong> Open the hint, or ask for more help under the tool. It can show you the steps, or the finished design.",
            "<strong>Save:</strong> your progress and your designs are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
            "<strong>Design your own:</strong> the full <a href=\"../tools/3d-designer.html\">3D CAD Designer</a> is free to use at any time."],
    "sections": [
        section(1, "Copies and Cutters", "Duplicate shapes, space them equally and cut a whole row of holes at once.", "section-1-copies.svg",
                "A block with two rows of four round holes, seen from above"),
        section(2, "Signs and Hooks", "Line up a frame, cut stencil letters and build a wall hook with screw holes.", "section-2-signs-hooks.svg",
                "A framed sign with the word OPEN, and a wall hook seen from the side"),
        section(3, "A Box with a Lid", "Make a hollow box, a lid that fits, a finger notch and a label.", "section-3-box-lid.svg",
                "An open box with its lid lifted above it"),
        section(4, "Your Own Two-Part Design", "Choose a fit, plan two parts and build an object of your own.", "section-4-two-parts.svg",
                "A tube and its cap, with an arrow to show that the cap goes into the tube"),
    ],
    "next_course": {"href": "../cad-course-3/index.html", "label": "Next: 3D Design Advanced"},
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "course.json").write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for n, lessons in enumerate((S1, S2, S3, S4), 1):
        (OUT / f"section-{n}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    every = [s for part in (S1, S2, S3, S4) for lesson in part for s in lesson["steps"]]
    print(f"{sum(len(p) for p in (S1, S2, S3, S4))} lessons, {len(every)} steps, {sum(s['type'] == 'code' for s in every)} tasks, {sum(s['type'] == 'quiz' for s in every)} quizzes")
