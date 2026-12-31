"""Writes content/cad-course-3: course.json and section-1.json to section-4.json (3D Design Advanced, /cad-course-3/).
Change the words here and run it again. Never edit the JSON. The builds and checks are in cad_course3_builds.py.
Pictures: make_cad_diagrams3.py (drawn, with the section pictures) and test_cad_courses.py --shots (taken from the 3D tool)."""
import json
import pathlib

from cad_course3_builds import CHECKS, T
from cad_steps import make_task
from make_cad_course import bullets, cheat, fill, learn, quiz, steps, table, term

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDER = "cad-course-3"
OUT = ROOT / "content" / FOLDER


# ---------- Helpers ----------
def pic(name, alt, w=640, h=480):
    return {"src": f"{FOLDER}/{name}", "alt": alt, "width": w, "height": h}


def render(name, alt):
    return pic(f"{name}.webp", alt, 800, 600)


def shot(name, alt):
    return pic(f"{name}.webp", alt, 1200, 768)


def task(key, title, intro, alt, hint, done):
    return make_task(FOLDER, T[key], CHECKS[key], title, intro, key, alt, hint, done)


# ====================================================== Section 1 ======================================================
S1 = [
    {"id": "plan-the-lantern", "title": "Plan the Lantern", "summary": "Learn to build from a table of parts, then make the hollow body of a lantern.", "steps": [
        learn("The plan", "<p>This lantern is a round pot with 12 tall slots. A small battery light stands inside and shines through them.</p>"
              "<p>This course gives you less help than the courses before it. You get a <strong>table of parts</strong> with their sizes. Written steps cover only joining and new moves.</p>"
              "<aside class=\"callout callout-red\"><p><strong>Warning:</strong> use a battery LED light only. Never put a candle or any flame in a printed lantern.</p></aside>",
              image=render("lantern-3", "The finished lantern in the 3D tool: a round orange pot, open at the top, with tall narrow slots all the way round.")),
        learn("Read the drawing", "<p>A <strong>dimensioned drawing</strong> is a drawing with the sizes written on it. All sizes are in mm.</p><!--term-->"
              + bullets("The body is 70 wide and 80 high.", "The space inside is 64 wide.", "The floor is 3 thick.", "Each slot is 8 wide and 40 high. It starts 20 above the plate."),
              image=pic("lantern-plan.svg", "A drawing of the lantern from the front, cut in half, with sizes: 70 wide outside, 64 wide inside, 80 high, a 3 mm floor, and slots 40 high that start 20 above the plate."),
              terms=[term("Dimensioned drawing", "A drawing with the sizes written on it.", "70 mm wide")], cheat=cheat(("Dimensioned drawing", "A drawing with the sizes on it"))),
        learn("Read the table", "<p>Each row of a table is one shape. Add the shapes in order, from A downwards.</p>"
              + table(["Column", "What to do"], ["Part and shape", "The second line is the shape. Press the button with this name."], ["Size and settings", "Type Width, Depth and Height. Then do what the other lines say, such as turn it, pick a colour or press <strong>Make hole</strong>."], ["Position", "Type Left / right, Front / back and Above base."])
              + "<p>Work from left to right. A turn after you type the position would move the shape.</p><p>The numbered steps under the table tell you when to add each part.</p>", cheat=cheat(("Parts table", "One row for each shape: size, position and settings"))),
        quiz("The body is 70 mm wide outside and 64 mm wide inside. How thick is the wall?", ["3 mm", "6 mm", "7 mm", "12 mm"], "70 - 64 = 6. There is a wall on each side, so each one is 3 mm thick."),
        task("lantern-1", "Lantern 1: the body", "<p>The body holds the light. Its floor keeps the light from falling through.</p>",
             "A round orange pot with thin walls, a floor and an open top.",
             "No floor? The inside cylinder needs Above base 3. Press Undo and type it again.", "The body is hollow and ready for its slots."),
        learn("Remember", "<p>A good plan saves time. Check each row before you move to the next one.</p>",
              remember=["A dimensioned drawing shows every size you need.", "Each row of the table is one shape.", "Use a battery LED light only, never a flame."]),
    ]},
    {"id": "copies-round-a-centre", "title": "Copies Round a Centre", "summary": "Cut 12 evenly spaced slots by turning copies of one cutter round the middle.", "steps": [
        learn("One bar, two slots", "<p>A long bar through the middle of a pot goes through the wall twice. So one bar cuts <strong>2</strong> slots.</p><p>Turn a copy by 90 degrees and you have a cross. A cross cuts <strong>4</strong> slots.</p>"
              "<p>You want 12 slots, all the same distance apart. A full turn is 360 degrees, so the angle between two slots is 360 ÷ 12 = <strong>30 degrees</strong>.</p><!--term-->",
              image=pic("angles.svg", "Three rings seen from above. One bar through the middle cuts 2 slots. A cross cuts 4 slots. Three crosses, turned by 30 degrees each time, cut 12 slots."),
              terms=[term("Circular pattern", "Copies spaced evenly round a centre point.", "12 slots, 30 degrees apart")],
              cheat=cheat(("Circular pattern", "Copies spaced evenly round a centre"), ("360 ÷ number", "The angle between the copies"))),
        learn("Turn a copy", "<p>Press <strong>Duplicate</strong>, then type an angle in Turn <strong>Z (blue)</strong>. The copy turns round its own middle.</p>"
              "<p>Keep the cutter at Left / right 0 and Front / back 0. Then every copy turns round the middle of the lantern.</p>",
              image=shot("tool-turn-copy", "The 3D CAD Designer after Duplicate. A second slot cutter crosses the first one. The Turn boxes are outlined, with Z (blue) set to 90."),
              cheat=cheat(("Duplicate, then Turn Z", "Makes a turned copy round the middle"))),
        quiz("You want 8 slots. You build them from crosses of 4 slots. How far do you turn the second cross?", ["45 degrees", "30 degrees", "60 degrees", "90 degrees"], "360 ÷ 8 = 45. A turn of 90 degrees would put the second cross on top of the first one."),
        task("lantern-2", "Lantern 2: the first cross", "<p>You group two bars into one cutter. Then you can copy four slots at once.</p>",
             "The orange lantern with two grey see-through bars through it, crossed at right angles.",
             "Only two slots showing? The copy has not turned. Select it and type 90 in Turn Z.", "You have a cross that cuts four slots."),
        task("lantern-3", "Lantern 3: all 12 slots", "<p>Two more crosses fill the gaps between the first four slots.</p>",
             "The orange lantern with 12 tall slots spaced evenly round it.",
             "Are some slots very wide? Two crosses have nearly the same angle. Undo, then check that you typed 30 and 60.", "Your lantern is finished."),
        learn("Remember", "<p><strong>Make it your own:</strong> use two crosses, turned 45 degrees apart, for 8 wider gaps between the slots.</p>",
              remember=["The angle between copies is 360 divided by the number.", "Put the cutter in the middle before you turn copies of it."]),
    ]},
    {"id": "make-a-gear", "title": "Make a Gear", "summary": "Turn a star into a gear with a middle hole and a handle.", "steps": [
        learn("The plan", "<p>A <strong>gear</strong> is a wheel with teeth. The teeth of one gear push the teeth of the next one.</p><!--term--><p>You will make two gears and a base with two pegs. Each gear turns on a peg.</p>",
              image=render("gears-4", "A yellow gear and a teal gear side by side on two blue pegs. Each gear has a small handle, and their teeth fit into each other."),
              terms=[term("Gear", "A wheel with teeth that turns another wheel.", "The gears in a bicycle")], cheat=cheat(("Gear", "A toothed wheel that turns another"))),
        learn("A star with many points", "<p>Press <strong>Star</strong>. It has two settings that make it into a gear.</p>"
              + bullets("<strong>Points:</strong> the number of teeth. We use 12.", "<strong>Inner size:</strong> how far in the gaps go. We use 70%."),
              image=shot("tool-star", "The 3D CAD Designer with a yellow star selected. The Shape settings are outlined: Points is 12 and Inner size is 70 percent."),
              cheat=cheat(("Points", "The number of teeth on a star gear"), ("Inner size", "How deep the gaps between the teeth go"))),
        learn("Sizes of the gear", "<p>The gear is 48 mm wide across the points. The peg is 8 mm wide, but the hole is <strong>8.6 mm</strong>. That leaves a gap of 0.3 mm on each side, so the gear can turn.</p>"
              "<aside class=\"callout callout-red\"><p><strong>Warning:</strong> small gears are a choking risk. They are not for children under 3.</p></aside>",
              image=pic("gear-plan.svg", "A gear with 12 teeth seen from above, with sizes: 48 mm across the points, 33.6 mm across the gaps, a middle hole 8.6 mm wide, and a handle 11 mm from the middle.")),
        fill("Tap the numbers to finish each sentence.", ["The gear has [[12]] teeth.", "The peg is [[8]] mm wide.", "The hole is [[8.6]] mm wide.", "The gap on each side is [[0.3]] mm."], ["0.6", "70"], "The hole is 0.6 mm wider than the peg. Half of that is on each side."),
        task("gears-1", "Gears 1: the first gear", "<p>The middle hole lets the gear turn on its peg. The handle lets you turn it with one finger.</p>",
             "A flat yellow gear with 12 pointed teeth, a round hole in the middle and a short red handle.",
             "Does the star have the wrong number of points? Type 12 in Points and 70 in Inner size, then type the size again.", "The first gear is ready."),
        learn("Remember", "<p>The gear looks sharp, but it only needs to turn slowly by hand.</p>",
              remember=["A star with many points makes a simple gear.", "A hole must be a little wider than its peg so the part can turn."]),
    ]},
    {"id": "gears-that-mesh", "title": "Gears That Mesh", "summary": "Place a second gear so that its teeth sit in the gaps of the first one.", "steps": [
        learn("Closer than the width", "<p>Each gear is 48 mm wide. If their middles were 48 mm apart, only the tips could touch. So we put the middles <strong>42 mm</strong> apart, and the teeth go into the gaps.</p><!--term-->",
              image=pic("gears-mesh.svg", "Two drawings of two gears from above, with middles 42 mm apart. On the left, two teeth crash into each other. On the right, the second gear is turned by 15 degrees and a tooth sits in a gap."),
              terms=[term("Mesh", "When the teeth of one gear sit in the gaps of another.", "Two gears that turn together")], cheat=cheat(("Mesh", "Teeth of one gear sit in the gaps of the other"))),
        learn("Half a tooth turn", "<p>A copy of a gear has its teeth in the same places. So two teeth would meet tip to tip.</p><p>Turn the copy by <strong>half a tooth</strong>. One tooth takes 360 ÷ 12 = 30 degrees. Half of that is <strong>15 degrees</strong>.</p>",
              cheat=cheat(("Half a tooth", "360 ÷ teeth ÷ 2"))),
        quiz("Two gears each have 10 teeth. How far do you turn the copy so that the teeth fit into the gaps?", ["18 degrees", "36 degrees", "15 degrees", "10 degrees"], "One tooth takes 360 ÷ 10 = 36 degrees. Half of that is 18 degrees."),
        task("gears-2", "Gears 2: the second gear", "<p>The second gear is a copy, so it fits the first one exactly.</p>",
             "A yellow gear and a teal gear side by side, with the teeth of one in the gaps of the other.",
             "Are the teeth crashing into each other? Select the teal gear and check that Turn Z is 15.", "The two gears mesh without touching."),
        quiz("Both gears have 12 teeth. You turn the yellow gear once, the same way as a clock. What does the teal gear do?", ["Turns once, the other way", "Turns once, the same way", "Turns twice, the other way", "Turns half a turn, the same way"],
             "Each tooth pushes one tooth, so 12 teeth move 12 teeth. Where the gears meet, they move together, so they turn in opposite directions."),
        learn("Remember", "<p>A small gear that drives a big one turns it more slowly. With 12 teeth driving 24, the big gear turns once for every two turns of the small one.</p>",
              remember=["Meshing gears have middles closer than their width.", "Turn the copy by half a tooth.", "Two meshing gears turn in opposite directions."]),
    ]},
    {"id": "test-on-the-pegs", "title": "Test on the Pegs", "summary": "Make a base with two pegs and try the gears on it before you print.", "steps": [
        learn("Pegs in the right places", "<p>The pegs must be the same distance apart as the middles of the gears: 42 mm. So they go 21 mm left and 21 mm right of the middle.</p><p>Each peg is 14 high and starts 3 above the plate, inside a base that is 4 high.</p>",
              image=render("gears-3", "The two gears lying flat, and in front of them a blue base with two round pegs standing on it.")),
        learn("Test before you print", "<p>In a <strong>virtual test</strong> you move the parts on screen into the places they will have when you use them. It costs no plastic.</p><!--term-->"
              + bullets("Lift each gear onto its peg.", "Set Above base to 4.3. The top of the base is at 4, so the gap is 0.3 mm.", "Look from every side. Nothing should touch."),
              terms=[term("Virtual test", "Moving parts on screen to see if they will fit.", "Gears on their pegs")], cheat=cheat(("Virtual test", "Try the fit on screen before you print"))),
        quiz("The top of the base is 4 mm above the plate. A gear has Above base 4.3. How big is the gap under it?", ["0.3 mm", "4.3 mm", "0.7 mm", "No gap"], "4.3 - 4 = 0.3. The gap shows on screen that the gear does not stick to the base."),
        task("gears-3", "Gears 3: the base", "<p>The base holds the gears at the right distance from each other.</p>",
             "Two flat gears and, in front of them, a blue base with two round pegs.",
             "Did a gear join the base? Press Undo, then select only the Box and the two Cylinder shapes before you press Group.", "You have three separate parts, ready to print flat."),
        task("gears-4", "Gears 4: the virtual test", "<p>Now check that both gears fit on their pegs and mesh.</p>",
             "Both gears sit on the blue pegs, side by side, with their teeth meshed.",
             "Is a peg not through its hole? Check Left / right: -21 for the first gear and 21 for the second.", "Both gears fit on their pegs. The test has passed."),
        learn("Lay them flat again", "<p>The gears now float above the base, so do not export them like this. Press <strong>Undo</strong> until all three parts lie flat again. (Did you reload the page? Then press <strong>Start this task again</strong>.) Then press <strong>Export STL</strong>.</p>"
              "<p>A printer gets very hot. Ask an adult, and see Section 4 of <a href=\"../cad-course/index.html\">3D Design Basic</a> before you print.</p>"
              "<p>Printers differ. If a gear is too tight on its peg, make the hole 0.1 mm wider. If it is too loose, make it 0.1 mm narrower.</p>",
              remember=["Test the fit on screen before you print.", "Undo the test so that all parts lie flat before Export STL.", "Print a small test piece and change the gap by 0.1 mm if needed."]),
    ]},
]

# ====================================================== Section 2 ======================================================
S2 = [
    {"id": "hollow-it-out", "title": "Hollow It Out", "summary": "Start the ball cage: a block with a round room inside and a window on every side.", "steps": [
        learn("The plan", "<p>This is a ball inside a cage. The ball rolls and spins, but it cannot come out. You print both together, so there is nothing to put together.</p>"
              "<aside class=\"callout callout-red\"><p><strong>Warning:</strong> a loose ball is a choking risk. This is not for children under 3.</p></aside>",
              image=render("cage-3", "A rounded purple cage with a round window on each side. A yellow ball sits loose inside it.")),
        learn("Cut through the middle", "<p>Look at the drawing. It shows the cage cut in half.</p>"
              + bullets("The block is 50 × 50 and 45 high.", "The round room inside is 47 wide.", "Each window is 32 wide.", "The ball will be 42 wide, so it is too big for any window."),
              image=pic("cage-cutaway.svg", "The cage cut in half from the front, with sizes: 50 wide and 45 high, a room 47 wide, a ball 42 wide, windows 32 wide and a gap of 2.5 mm round the ball.")),
        learn("Three windows, six openings", "<p>One long cylinder goes right through the block and opens two sides. You need one for each direction: up and down, front to back, and left to right.</p>"
              "<p>For front to back, turn it 90 degrees on X. For left to right, turn it 90 degrees on Y.</p>",
              cheat=cheat(("Turn X 90", "A cylinder points front to back"), ("Turn Y 90", "A cylinder points left to right"))),
        quiz("The ball is 42 mm wide and each window is 32 mm wide. Why can the ball not get out?", ["It is wider than every window", "It is joined to the floor", "It is heavier than the cage", "It is taller than the block"],
             "A ball is the same width in every direction. No way of turning it makes it fit through a 32 mm window."),
        task("cage-1", "Cage 1: the room and windows", "<p>The round room leaves space for the ball. The windows let you see it and push it.</p>",
             "A purple block with a large round window in each face, hollow inside.",
             "A window is missing? Check the two turned cylinders: one has Turn X 90 and the other Turn Y 90.", "The block is hollow, with six openings."),
        learn("Remember", "<p>The sphere starts below the plate on purpose. Its middle then sits 20 mm above the plate.</p>",
              remember=["One cylinder through a block opens two sides.", "A part cannot get out of a window that is narrower than the part."]),
    ]},
    {"id": "the-inside-out-cutter", "title": "The Inside-Out Cutter", "summary": "Make a cutter that keeps only what is inside a ball, and round off the cage.", "steps": [
        learn("Keep the inside", "<p>A normal hole removes what is inside its shape. This time you want the opposite: keep what is inside a ball and remove the rest.</p>"
              + steps("Take a block that is much bigger than the cage.", "Cut a ball out of it.", "Make the result a hole.", "Group it with the cage.") + "<!--term-->",
              image=pic("inside-out.svg", "Three drawings from the front. A big block with a round space in it is the cutter. The cutter lies over the square cage. The result is a cage with rounded corners."),
              terms=[term("Inside-out cutter", "A big hole with a space in it, which keeps only what is inside that space.", "A block with a ball cut out")],
              cheat=cheat(("Inside-out cutter", "Keeps what is inside a shape and removes the rest"))),
        learn("A hole inside a hole group", "<p>Group the big block with the ball. Then press <strong>Make hole</strong> for the whole group. The button now reads <strong>Make solid</strong>.</p>"
              "<p>The cage is hard to see behind the big block. Choose shapes in <strong>Shapes in your design</strong> in place of pressing them in the view.</p>",
              image=shot("tool-inside-out", "The 3D CAD Designer with a large grey see-through group round the purple cage. The Make solid button is outlined, so the group is now a hole.")),
        quiz("You group the cage with the inside-out cutter. Which parts of the cage stay?", ["The parts inside the 66 mm ball", "The parts outside the 66 mm ball", "The parts inside the 32 mm windows", "All of the cage and the big block"],
             "The cutter is solid hole everywhere except inside the ball. So only the parts of the cage inside the ball are left."),
        task("cage-2", "Cage 2: round the corners", "<p>Sharp corners are cut away, so the cage feels round in your hand.</p>",
             "The purple cage with round corners, keeping its round window on each side.",
             "Did the cage disappear? Press Undo. The big block and the ball must be grouped and made a hole before you group everything.", "The cage is now rounded."),
        learn("Remember", "<p>You can use the same trick with any shape, such as a cylinder or a heart.</p>",
              remember=["A hole inside a hole group leaves a space in the cutter.", "An inside-out cutter keeps only what is inside that space."]),
    ]},
    {"id": "trap-the-ball", "title": "Trap the Ball", "summary": "Add a loose ball with a flat foot, so the whole toy prints in one go.", "steps": [
        learn("Print in place", "<p><strong>Print in place</strong> means that the moving parts are printed already put together. A gap keeps them from sticking.</p><!--term--><p>The room is 47 wide and the ball is 42 wide. So the gap is (47 - 42) ÷ 2 = <strong>2.5 mm</strong> all round.</p>",
              image=pic("cage-cutaway.svg", "The cage cut in half from the front, showing a gap of 2.5 mm between the ball and the wall of the room, and the flat foot under the ball."),
              terms=[term("Print in place", "Printing parts that move as one job, already put together.", "A ball in a cage")], cheat=cheat(("Print in place", "Moving parts printed already put together"))),
        learn("A flat foot", "<p>A ball touches a flat plate at one tiny point. It could come loose while it prints. So cut 1 mm off the bottom to give it a <strong>flat foot</strong>.</p><!--term--><p>The foot rests on the plate, through the bottom window.</p>",
              terms=[term("Flat foot", "A small flat bottom that helps a round part stick to the plate.", "1 mm cut off a ball")], cheat=cheat(("Flat foot", "A flat bottom that helps a round part stick"))),
        quiz("A ball is 30 mm wide, inside a round room that is 36 mm wide. Both have the same middle. How big is the gap round the ball?", ["3 mm", "6 mm", "1.5 mm", "33 mm"], "36 - 30 = 6. The space is shared between two sides, so the gap is 3 mm."),
        task("cage-3", "Cage 3: the ball", "<p>The ball is grouped only with its own cutter, so it stays loose from the cage.</p>",
             "A rounded purple cage with a loose yellow ball inside it.",
             "Did the ball join the cage? Press Undo, then group only the Sphere and the Box hole.", "The ball is trapped but free to move."),
        learn("Remember", "<p>In your slicer, leave supports off, or you may not get them out of the cage. The lowest part of the ball may look a bit rough.</p><p><strong>Make it your own:</strong> try smaller windows. Keep them narrower than the ball.</p>",
              remember=["Print in place needs a gap all round the moving part.", "A flat foot helps a ball stick to the plate.", "Print a small test piece and change the gap by 0.1 mm if needed."]),
    ]},
]

# ====================================================== Section 3 ======================================================
S3 = [
    {"id": "how-a-hinge-works", "title": "How a Hinge Works", "summary": "Learn the parts of a hinge and make the two halves of a box.", "steps": [
        learn("The plan", "<p>This box has a lid on a hinge. It prints open and flat, in one job. Then you fold it shut.</p>",
              image=render("hinge-4", "The closed box seen from the back. The teal lid rests on the blue box, joined by a hinge with two blue parts and one teal part.")),
        learn("The parts of a hinge", "<p>A <strong>hinge</strong> lets two parts turn about one line. Look for it on a door.</p><!--term--><!--term--><!--term--><!--term-->"
              + bullets("The blue half has two knuckles and the rod.", "The teal half has one knuckle that goes round the rod."),
              image=pic("hinge-side.svg", "The hinge from the side, with the box open. The hinge line is 16 mm above the plate, and each half of the box is 4.6 mm from it. The knuckle is 8 wide, the rod 4 and the hole 5."),
              terms=[term("Hinge", "A joint that lets two parts turn about one line.", "A door"), term("Knuckle", "One of the round parts of a hinge.", "This hinge has three"),
                     term("Rod", "The thin bar that the knuckles turn on.", "4 mm wide"), term("Hinge line", "The straight line that the parts turn about.", "The middle of the rod")],
              cheat=cheat(("Hinge", "A joint that turns about one line"), ("Knuckle", "A round part of a hinge"), ("Rod", "The bar that the knuckles turn on"), ("Hinge line", "The line that the hinge turns about"))),
        learn("Why these places?", "<p>The hinge line runs from left to right, <strong>16 mm</strong> above the plate. That is the height of each half.</p>"
              "<p>Both halves are <strong>4.6 mm</strong> from the line. When the lid turns over, its edge lands on top of the edge of the box.</p>"),
        quiz("Each half of a box is 20 mm high and prints open and flat. How high is the hinge line, if the halves meet when shut?", ["20 mm", "10 mm", "40 mm", "4.6 mm"], "The line is level with the tops of both halves. Then the two rims meet when the lid turns over."),
        task("hinge-1", "Hinge 1: the two halves", "<p>Both halves are the same, so you make one and copy it.</p>",
             "Two open trays side by side, a blue one in front and a teal one behind, with a small space between them.",
             "Is there no floor? The inside box needs Above base 3.", "You have two halves, 9.2 mm apart."),
        learn("Remember", "<p>Keep both halves the same height. It makes the hinge much simpler to work out.</p>",
              remember=["A hinge turns about one line.", "The hinge line is level with the top of each half.", "Both halves are the same distance from the hinge line."]),
    ]},
    {"id": "build-the-knuckles", "title": "Build the Knuckles", "summary": "Add two knuckles and a rod to the blue half, with a slope that helps them print.", "steps": [
        learn("Hold up the knuckle", "<p>Each knuckle hangs outside the box, high above the plate. An <strong>arm</strong> joins it to the wall.</p>"
              "<p>Under the arm goes a <strong>wedge</strong> with a slope of 45 degrees. Each layer then rests on the one below, so it prints without supports.</p><!--term-->",
              image=pic("hinge-side.svg", "The hinge from the side. Under the arm of the teal knuckle, a wedge slopes at 45 degrees. The blue knuckles have the same shape of wedge."),
              terms=[term("45 degree slope", "A slope halfway between flat and upright, which usually prints without supports.", "The wedge under a knuckle")],
              cheat=cheat(("Arm", "Joins a knuckle to the wall"), ("45 degree slope", "Usually prints without supports"))),
        learn("Groups inside groups", "<p>You group the knuckle, arm and wedge. Then you <strong>Duplicate</strong> the group to make the second knuckle.</p>"
              "<p>Last, you group both knuckles and the rod with the blue half. A group can hold other groups, and they move as one.</p>",
              cheat=cheat(("Group of groups", "Small groups joined into one bigger group"))),
        quiz("Why is there a sloping wedge under each arm?", ["So the knuckle prints without supports", "So the lid can turn all the way round", "So the rod does not need a hole", "So the box can hold more things"],
             "A flat arm would start in mid air. The slope gives each layer something to rest on."),
        task("hinge-2", "Hinge 2: knuckles and rod", "<p>These parts belong to the blue half, so they turn with it.</p>",
             "The two box halves. The blue half now has two knuckles with a thin rod between them.",
             "Did the teal half join too? Press Undo. Select only the first, third and fourth Group, and the Cylinder.", "The blue half has its knuckles and rod."),
        learn("Remember", "<p>The rod ends inside both knuckles, so it is held at each end.</p>",
              remember=["A 45 degree slope helps a part print without supports.", "A group can hold other groups."]),
    ]},
    {"id": "hang-the-lid", "title": "Hang the Lid", "summary": "Add the middle knuckle to the teal half, with a hole that lets it turn on the rod.", "steps": [
        learn("Gaps all round", "<p>The teal knuckle must turn freely. So it needs space round the rod and beside the other knuckles.</p>"
              + bullets("The rod is 4 wide and the hole is 5 wide: <strong>0.5 mm</strong> all round.", "The space between the blue knuckles is 28. The teal knuckle is 27 long: <strong>0.5 mm</strong> at each end."),
              image=pic("hinge-gaps.svg", "The hinge from above, with sizes: two blue knuckles 12 long, a teal knuckle 27 long between them, a gap of 0.5 mm at each end, and a rod 42 long.")),
        learn("Pick from the list", "<p>There are now several groups. The list <strong>Shapes in your design</strong> shows them in order, so you can pick the right ones.</p>",
              image=shot("tool-list", "The 3D CAD Designer with the list Shapes in your design outlined. It shows three groups, and the third one is selected."),
              cheat=cheat(("Shapes in your design", "A list that picks shapes that are hard to press"))),
        quiz("The space between two knuckles is 28 mm. The knuckle in the middle is 27 mm long. How big is the gap at each end?", ["0.5 mm", "1 mm", "0.1 mm", "2 mm"], "28 - 27 = 1. It is shared between two ends, so each gap is 0.5 mm."),
        task("hinge-3", "Hinge 3: the middle knuckle", "<p>The hole goes through the teal parts only, so the rod stays whole.</p>",
             "The open box with its finished hinge: two blue knuckles and a teal knuckle between them.",
             "Is the rod cut or joined to the lid? Press Undo. The hole belongs in the group with the teal knuckle, arm and wedge only.", "The hinge is complete, and the two halves are loose from each other."),
        learn("Remember", "<p>A hole only cuts the shapes in its own group. That is why the rod is safe.</p>",
              remember=["A moving joint needs a gap round it and at both ends.", "Group a hole only with the parts that it should cut."]),
    ]},
    {"id": "fold-it-shut", "title": "Fold It Shut", "summary": "Close the lid on screen to check that nothing gets in the way, then export the open box.", "steps": [
        learn("A test on screen", "<p>Shutting the lid is a half turn: <strong>180 degrees</strong> on X. The lid also moves to the front, over the box.</p>"
              "<p>You set Above base to 12.2. A value of 12 would make the two rims touch. The extra 0.2 mm shows that nothing overlaps.</p>",
              cheat=cheat(("Turn X 180", "Turns the lid right over"))),
        quiz("The lid fits exactly at Above base 12. You set it to 12.2. What do you see?", ["A gap of 0.2 mm between the rims", "The lid sinking 0.2 mm into the box", "A lid that is 0.2 mm higher than before", "A hinge line 0.2 mm lower than before"],
             "12.2 - 12 = 0.2. The whole lid is raised, so the two rims do not touch."),
        task("hinge-4", "Hinge 4: close the lid", "<p>Closing the lid shows that the hinge works. Afterwards, choose <strong>Back</strong> in the View list to look at it.</p>",
             "The closed box seen from the back, with the teal lid on the blue box and the hinge between them.",
             "Is the lid under the plate or far away? Select the second Group and check Turn X 180, then the three Position values.", "The lid closes without touching the box."),
        learn("Open it again and export", "<p>Press <strong>Undo</strong> until the box is open and both halves lie flat. (Did you reload the page? Then press <strong>Start this task again</strong>.) Then press <strong>Export STL</strong>.</p>"
              "<p>After printing, let it cool. Then turn the lid gently to break the hinge free. If it will not move, do not force it. Make the hole 0.1 mm wider and print again.</p>"
              "<p><strong>Make it your own:</strong> cut your initials into the floor of the box.</p>",
              remember=["Close a hinged design on screen to check it.", "Export the box open and flat.", "Free a printed hinge gently."]),
    ]},
]

# ====================================================== Section 4 ======================================================
S4 = [
    {"id": "plan-a-mechanism", "title": "Plan a Mechanism", "summary": "Choose a movement, then plan the gap, what holds the parts together and how they print.", "steps": [
        learn("Choose a movement", "<p>A <strong>mechanism</strong> is a set of parts that move in a planned way. Start by choosing the movement.</p><!--term-->"
              + table(["Movement", "Example", "What holds it together"], ["Turn", "A wheel or a spinner", "A wider middle, or a peg with a cap"], ["Slide", "A box with a sliding lid", "Grooves along both sides"], ["Fold", "A hinged box", "A rod through knuckles"], ["Roll", "A ball in a cage", "Windows smaller than the ball"]),
              terms=[term("Mechanism", "Parts that move in a planned way.", "A hinge")], cheat=cheat(("Mechanism", "Parts that move in a planned way"))),
        learn("Four questions", steps("<strong>Movement:</strong> does it turn, slide, fold or roll?", "<strong>Trap:</strong> what stops it from falling apart?", "<strong>Gap:</strong> how much space is there all round the moving part?", "<strong>Printing:</strong> how does it sit on the plate, and does anything hang in mid air?")
              + "<p>Draw your idea from the front and from above, and write the sizes on it.</p>", cheat=cheat(("Trap", "The shape that stops a moving part falling out"))),
        learn("A spinner, cut in half", "<p>Our example is a small spinner. The wheel is widest in the middle. The room round it has the same shape and is a little bigger.</p>",
              image=pic("spinner-cutaway.svg", "The spinner cut in half from the front, with sizes: a ring 46 wide and 10 high, a wheel 31 wide in the middle and 24.8 at its faces, and a room 32 wide in the middle and 25.6 at its openings.")),
        quiz("The wheel of the spinner is 31 mm wide in the middle. Each opening of the ring is 25.6 mm wide. Why does the wheel stay in?", ["Its middle is wider than the openings", "It is stuck to the ring at one point", "Its faces are wider than the ring", "The openings are wider than its middle"],
             "A 31 mm middle cannot pass a 25.6 mm opening, whether it goes up or down."),
        learn("Remember", "<p>Write your answers to the four questions before you add a shape.</p>",
              remember=["Choose the movement first.", "Every moving part needs a trap and a gap.", "Plan how it will print before you build."]),
    ]},
    {"id": "make-something-that-moves", "title": "Make Something That Moves", "summary": "Build your own moving design, or the spinner, then test it and improve it.", "steps": [
        learn("Your project", "<p>Build your own plan, or build our spinner from the table. To use it, pinch the middle between finger and thumb, then flick the ring.</p>"
              "<p>Your design passes if it has at least 6 shapes, two parts that do not touch and a hole that cuts. It must sit on the plate and be no bigger than 150 mm.</p>",
              image=render("own", "A round red spinner ring with a white wheel in the middle. The wheel has a hole through its centre.")),
        quiz("In the spinner, the upper half of the wheel starts at 5 and the lower half is 5.1 high. Why the extra 0.1 mm?", ["So the two halves overlap into one piece", "So the wheel is wider than the ring", "So the grip hole can cut less deep", "So the wheel sticks to the ring"],
             "The lower half reaches 5.1 and the upper half starts at 5. They share 0.1 mm, so they join."),
        make_task(FOLDER, T["own"], CHECKS["own"], "Build your moving design",
                  "<p>Use your own plan, or make our spinner. The wheel and ring share a shape, with about 0.4 mm of space between them.</p>",
                  "own", "A round red spinner ring with a white wheel inside it and a hole through the middle of the wheel.",
                  "Does it say the parts are joined? Leave a gap all round the moving part, and group it on its own.", "You designed something that moves."),
        learn("Test, then improve", "<p>Test each gap on screen. Then print a small test piece.</p>"
              + bullets("Stuck? Make the gap 0.1 mm bigger.", "Rattling? Make the gap 0.1 mm smaller.", "Change one thing at a time, so you know what helped.")
              + "<p>A printer gets very hot. Ask an adult, and see Section 4 of <a href=\"../cad-course/index.html\">3D Design Basic</a> before you print.</p>"),
        learn("What you can do now", bullets("Read a table of parts and a dimensioned drawing.", "Space copies round a centre.", "Make gears, a hinge and parts that print in place.", "Plan and test a mechanism of your own.")
              + "<p>Keep designing in the full <a href=\"../tools/3d-designer.html\">3D CAD Designer</a>. It is free.</p><p>Press <strong>Finish lesson</strong> to get your certificate.</p>",
              remember=["Plan, build, test on screen, print a small piece, improve."]),
    ], "certificate": True, "certificate_text": "and can design moving parts in 3D, from gears to a hinge that prints in place."},
]


def section(number, title, summary, picture, alt):
    return {"number": number, "title": title, "summary": summary, "file": f"section-{number}.json", "notes": f"notes-{number}.json",
            "picture": {"src": f"{FOLDER}/{picture}", "width": 480, "height": 340, "alt": alt}}


COURSE = {
    "title": "3D Design Advanced: Make It Move",
    "page_title": "Free 3D Design (CAD) Course: Advanced Moving Parts",
    "intro": "Design things that move: a slotted lantern, meshing gears, a ball in a cage, a hinged box and a moving design of your own. You work from tables of parts and dimensioned drawings in our free 3D CAD tool.",
    "description": "A free advanced 3D design (CAD) course. Make gears, a hinged box and print-in-place parts in our online tool, with drawings, tables and self-checks.",
    "level": "Advanced", "workload": "PT5H",
    "teaches": "Advanced 3D design (CAD): circular patterns, gears, inside-out cutters, print-in-place parts, hinges, clearances and planning a mechanism",
    "before": "Do <a href=\"../cad-course-2/index.html\">3D Design Intermediate</a> first. You do not need a 3D printer. For ages 13 and up, and for adults.",
    "device_note": "Best on a tablet or computer. It works on a phone too.",
    "how": ["<strong>Learn:</strong> each lesson explains one idea with a picture or a drawing.", "<strong>Check:</strong> answer quick quiz questions and fill in the blanks.",
            "<strong>Build:</strong> work from a table of parts in the 3D CAD Designer, right on the lesson page. <strong>Submit</strong> measures your design and tells you what to change.",
            "<strong>Less help:</strong> the written steps cover only joining and new moves. You read the sizes and places from the table.",
            "<strong>Stuck?</strong> Open the hint, or ask for more help under the tool. It can show you the steps, or the finished design.",
            "<strong>Save:</strong> your progress and your designs are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
            "<strong>Design your own:</strong> the full <a href=\"../tools/3d-designer.html\">3D CAD Designer</a> is free to use at any time."],
    "sections": [
        section(1, "Patterns That Turn", "Build a slotted lantern, then two gears that mesh and a base to test them on.", "section-1-patterns.svg", "A lantern with tall slots beside two gears whose teeth fit into each other"),
        section(2, "A Ball in a Cage", "Trap a loose ball inside a rounded cage that prints in one go.", "section-2-ball-cage.svg", "A yellow ball inside a purple cage with round windows"),
        section(3, "A Box That Folds", "Print a box and its lid as one job, joined by a hinge that turns.", "section-3-hinged-box.svg", "An open box with two halves joined by a hinge, and an arrow that shows the lid folding over"),
        section(4, "Your Own Moving Design", "Plan a mechanism, build it, then test and improve it.", "section-4-moving-design.svg", "A round spinner with a wheel in the middle and curved arrows that show it turning"),
    ],
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "course.json").write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for n, lessons in enumerate((S1, S2, S3, S4), 1):
        (OUT / f"section-{n}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    every = [s for part in (S1, S2, S3, S4) for lesson in part for s in lesson["steps"]]
    print(f"{sum(len(p) for p in (S1, S2, S3, S4))} lessons, {len(every)} steps, {sum(s['type'] == 'code' for s in every)} tasks, {sum(s['type'] == 'quiz' for s in every)} quizzes")
