"""Writes content/cad-course-3/notes-1.json to notes-4.json (the section notes of 3D Design Advanced).
Change the words here and run it again. Never edit the JSON. Check with: python3 scripts/check_basic_notes.py cad-course-3 1 2 3 4"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "cad-course-3"
ALL = "Press <strong>Select several</strong>, then <strong>All</strong>, then <strong>Group</strong>."


def svg(name, alt):
    return {"src": f"cad-course-3/{name}.svg", "alt": alt, "width": 640, "height": 480}


def render(name, alt):
    return {"src": f"cad-course-3/{name}.webp", "alt": alt, "width": 800, "height": 600}


def points(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def practice(level, title, task, solution, explain, tool=False):
    got = {"level": level, "title": title, "task": f"<p>{task}</p>", "solution": solution, "explain": points(*explain)}
    if tool:
        got["tool"] = True
    return got


def concept(cid, lesson, title, intro, terms, steps, images, example, mistakes, tasks, remember):
    got = {"id": cid, "lesson": lesson, "title": title, "intro": f"<p>{intro}</p>"}
    if terms:
        got["terms"] = [{"term": t, "say": s} for t, s in terms]
    got.update(steps=steps, images=images, example={"title": example[0], "intro": f"<p>{example[1]}</p>", "explain": example[2]},
               mistakes=[{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], practice=tasks, remember=remember)
    return got


NOTES = []

# ---------- Section 1 ----------
NOTES.append(("Patterns That Turn", "Detailed notes for Section 1 of 3D Design Advanced: dimensioned drawings, circular patterns, gear teeth that mesh and virtual tests, with diagrams, worked examples, common mistakes and practice tasks.", [
    concept("reading-a-drawing", "plan-the-lantern", "Drawings and parts tables",
            "A dimensioned drawing shows what an object should look like and how big it is. A parts table lists every shape you need. Together they are like a recipe.",
            [("Dimensioned drawing", "A drawing with the sizes written on it.")],
            ["Look at the drawing and find the outside size.", "Find the wall, floor and hole sizes.", "Add the shapes in the order of the table.", "Check each row before you go on."],
            [svg("lantern-plan", "A lantern cut in half, with its sizes: 70 wide outside, 64 inside, 80 high, a 3 mm floor and 40 mm slots.")],
            ("a small tub", "This tub is 40 wide and 25 high, with a wall and a floor of 2 mm.",
             ["Press <strong>Cylinder</strong>. Type 40, 40 and 25. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Type 36, 36 and 25. Position 0, 0, 2. Press <strong>Make hole</strong>.", ALL, "Wall: (40 - 36) ÷ 2 = 2 mm."]),
            [("The wall is the outside width take away the inside width.", "That gives both walls added together.", "Take away, then divide by 2.")],
            [practice("Easy", "Wall sum", "A pot is 56 mm wide outside and 50 mm inside. How thick is the wall?", ["3 mm."], ["(56 - 50) ÷ 2 = 3."]),
             practice("Medium", "Read the sizes", "A tub is 60 mm wide and 30 mm high. Its wall and floor are 3 mm. What size is the inside cylinder, and where does it go?",
                      ["The inside is 54, 54 and 30.", "Position it at 0, 0, 3."], ["60 - 3 - 3 = 54.", "The floor is 3, so the hole starts 3 above the plate."]),
             practice("Challenge", "Tall cup", "Build a cup 44 mm wide and 60 mm high, with walls and floor 2.5 mm thick.",
                      ["Press Cylinder. Type 44, 44 and 60. Position 0, 0, 0.", "Press Cylinder. Type 39, 39 and 60. Position 0, 0, 2.5. Press Make hole.", "Press Select several, then All, then Group."],
                      ["44 - 2.5 - 2.5 = 39."], True)],
            ["A drawing shows the sizes.", "A table lists the shapes."]),
    concept("circular-patterns", "copies-round-a-centre", "Copies round a centre",
            "A circular pattern is a set of copies spaced evenly round one point, like the numbers on a clock. You make one by duplicating a cutter and turning the copy.",
            [("Circular pattern", "Copies spaced evenly round a centre point.")],
            ["Put the cutter in the middle of the plate.", "Work out the angle: 360 divided by the number of copies.", "Press <strong>Duplicate</strong> and type the angle in Turn Z.", "Group the cutters with the solid shape."],
            [svg("angles", "Seen from above: one bar cuts 2 slots, a cross cuts 4 and three crosses cut 12.")],
            ("a pot with 6 slots", "Three bars through the middle cut six slots, 60 degrees apart.",
             ["Press <strong>Cylinder</strong>. Type 50, 50 and 20. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Type 44, 44 and 20. Position 0, 0, 3. Press <strong>Make hole</strong>.", ALL,
              "Press <strong>Box</strong>. Type 5, 70 and 10. Position 0, 0, 8. Press <strong>Make hole</strong>.", "Press <strong>Duplicate</strong>. Turn Z 60. Position 0, 0, 8.",
              "Press <strong>Duplicate</strong>. Turn Z 120. Position 0, 0, 8.", ALL]),
            [("For 12 slots I need 12 bars.", "Each bar goes through both sides of the pot.", "6 bars make 12 slots."),
             ("I moved the cutter off the middle and then turned copies.", "A copy turns round its own middle, so the pattern goes wrong.", "Keep Left / right and Front / back at 0.")],
            [practice("Easy", "Angle sum", "You want 9 copies spaced evenly round a centre. What is the angle between them?", ["40 degrees."], ["360 ÷ 9 = 40."]),
             practice("Medium", "Bars and slots", "You want 8 slots from long bars. How many bars do you need, and at which angles?", ["4 bars.", "Turn them 0, 45, 90 and 135 degrees."], ["Each bar cuts two slots."]),
             practice("Challenge", "Slotted ring", "Make a ring 40 mm wide and 12 mm high, with a 3 mm wall and 4 slots that are 4 mm wide.",
                      ["Press Cylinder. Type 40, 40 and 12. Position 0, 0, 0.", "Press Cylinder. Type 34, 34 and 20. Position 0, 0, -4. Press Make hole.", "Press Box. Type 4, 50 and 6. Position 0, 0, 3. Press Make hole.",
                       "Press Duplicate. Turn Z 90. Position 0, 0, 3.", "Press Select several, then All, then Group."], ["The slots go from 3 to 9, so the ring stays in one piece."], True)],
            ["Angle = 360 ÷ number of copies.", "Turn copies round the middle."]),
    concept("gear-teeth", "gears-that-mesh", "Teeth that mesh",
            "Two gears work when the teeth of one sit in the gaps of the other. This needs the right distance between their middles and the right turn.",
            [("Gear", "A wheel with teeth that turns another wheel."), ("Mesh", "When the teeth of one gear sit in the gaps of another.")],
            ["Make one gear from a star.", "Duplicate it, so both have teeth of the same size.", "Turn the copy by half a tooth: 360 ÷ teeth ÷ 2.", "Put the middles closer than the width of a gear."],
            [svg("gears-mesh", "Two gears with tips that crash, and the same gears meshing after the second one is turned by 15 degrees."), render("gears-2", "A yellow gear and a teal gear meshing side by side.")],
            ("gears with 8 teeth", "These smaller gears have middles 35 mm apart.",
             ["Press <strong>Star</strong>. Points 8, Inner size 70. Type 40, 40 and 6. Position -17.5, 0, 0.", "Press <strong>Cylinder</strong>. Type 6, 6 and 20. Position -17.5, 0, -5. Press <strong>Make hole</strong>.", ALL,
              "Press <strong>Duplicate</strong>. Turn Z 22.5. Position 17.5, 0, 0."]),
            [("The middles are as far apart as the width of a gear.", "Then only the tips can touch, and they slip.", "Move the middles closer, so teeth reach into gaps.")],
            [practice("Easy", "Half a tooth", "A gear has 6 teeth. How far do you turn its copy?", ["30 degrees."], ["360 ÷ 6 = 60, and half of 60 is 30."]),
             practice("Medium", "Speed", "A gear with 8 teeth turns a gear with 24 teeth. How many turns of the small gear make one turn of the big one?", ["3 turns."], ["24 ÷ 8 = 3. The big gear turns more slowly."]),
             practice("Challenge", "A gear with 8 teeth", "Make one gear with 8 teeth, 40 mm wide and 6 mm high, with a 6 mm middle hole.",
                      ["Press Star. Points 8, Inner size 70. Type 40, 40 and 6. Position 0, 0, 0.", "Press Cylinder. Type 6, 6 and 20. Position 0, 0, -5. Press Make hole.", "Press Select several, then All, then Group."],
                      ["The hole cylinder sticks out above and below the gear."], True)],
            ["Turn the copy by half a tooth.", "Meshing gears turn in opposite directions."]),
    concept("virtual-tests", "test-on-the-pegs", "Testing on screen",
            "A virtual test moves the parts into their working places on screen. It finds clashes before you use any plastic. It cannot show how your printer will behave.",
            [("Virtual test", "Moving parts on screen to see if they will fit.")],
            ["Make the part that holds the others.", "Lift each moving part into its working place.", "Leave a small gap under and round it.", "Press <strong>Undo</strong> until the parts lie flat again."],
            [render("gears-4", "Two meshing gears sitting on the two pegs of a blue base.")],
            ("pegs for the 8 tooth gears", "The gears have 6 mm holes and middles 35 mm apart, so the pegs are 5.4 mm wide.",
             ["Press <strong>Box</strong>. Type 55, 16 and 4. Position 0, -40, 0.", "Press <strong>Cylinder</strong>. Type 5.4, 5.4 and 14. Position -17.5, -40, 3.", "Press <strong>Duplicate</strong>. Position 17.5, -40, 3.",
              "Select only the Box and the two Cylinder shapes. Press <strong>Group</strong>."]),
            [("I export the design with the gears lifted on the pegs.", "Parts in mid air do not print well.", "I undo the test first, so every part lies flat.")],
            [practice("Easy", "Gap", "A base is 5 mm high. A gear on it has Above base 5.4. How big is the gap?", ["0.4 mm."], ["5.4 - 5 = 0.4."]),
             practice("Medium", "Peg size", "A gear has a 10 mm hole. You want a 0.3 mm gap on each side. How wide is the peg?", ["9.4 mm."], ["10 - 0.3 - 0.3 = 9.4."])],
            ["Test on screen, then print a small test piece.", "Lay the parts flat before Export STL."]),
]))

# ---------- Section 2 ----------
NOTES.append(("A Ball in a Cage", "Detailed notes for Section 2 of 3D Design Advanced: windows cut right through, inside-out cutters and printing moving parts in place, with diagrams, worked examples, common mistakes and practice tasks.", [
    concept("through-windows", "hollow-it-out", "Windows right through",
            "A long cylinder that pokes out of both sides of a block cuts two openings at once. Turn it to reach the other sides.", [],
            ["Make the block.", "Add a cylinder longer than the block and make it a hole.", "Turn copies or new cylinders on X or Y.", "Group everything."],
            [render("cage-1", "A purple block with a round window in each face.")],
            ("a block with one tunnel", "This block has a tunnel from top to bottom.",
             ["Press <strong>Box</strong>. Type 30, 30 and 30. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Type 20, 20 and 50. Position 0, 0, -10. Press <strong>Make hole</strong>.", ALL]),
            [("The cylinder is exactly as long as the block is wide.", "A very thin skin may be left over the opening.", "Make the cylinder longer, so it sticks out at both ends.")],
            [practice("Easy", "Count the openings", "You cut three long cylinders through a block, one in each direction. How many openings are there?", ["6."], ["Each cylinder opens two faces."]),
             practice("Challenge", "Three tunnels", "Make a 30 mm cube with a round window 18 mm wide in all six faces.",
                      ["Press Box. Type 30, 30 and 30. Position 0, 0, 0.", "Press Cylinder. Type 18, 18 and 50. Position 0, 0, -10. Press Make hole.", "Press Cylinder. Type 18, 18 and 50. Turn X 90. Position 0, 0, 6. Press Make hole.",
                       "Press Cylinder. Type 18, 18 and 50. Turn Y 90. Position 0, 0, 6. Press Make hole.", "Press Select several, then All, then Group."], ["The middle of each window is 15 mm above the plate."], True)],
            ["Make through cutters longer than the block."]),
    concept("inside-out", "the-inside-out-cutter", "Inside-out cutters",
            "An inside-out cutter keeps what is inside a shape and removes all the rest. It is like pressing a pastry cutter and keeping only the middle.",
            [("Inside-out cutter", "A big hole with a space in it, which keeps only what is inside that space.")],
            ["Add a block much bigger than your object.", "Add the shape to keep and make it a hole.", "Group the two, then press <strong>Make hole</strong>.", "Group the result with your object."],
            [svg("inside-out", "A block with a round space is laid over a square cage, leaving a cage with rounded corners.")],
            ("a rounded cube", "A ball keeps the middle of a 30 mm cube and trims its corners.",
             ["Press <strong>Box</strong>. Type 30, 30 and 30. Position 0, 0, 0.", "Press <strong>Box</strong>. Type 60, 60 and 60. Position 0, 0, -15.", "Press <strong>Sphere</strong>. Type 40, 40 and 40. Position 0, 0, -5. Press <strong>Make hole</strong>.",
              "Select only the big box and the sphere. Press <strong>Group</strong>, then <strong>Make hole</strong>.", ALL]),
            [("I group everything at once.", "The ball then just cuts a hole in the middle.", "Group the block and ball first, and make that group a hole.")],
            [practice("Easy", "What stays", "A cutter has a round space 50 mm wide. Which parts of your object stay?", ["Only the parts inside the space."], ["Everything outside is cut away."]),
             practice("Challenge", "Round tile", "Make a 40 by 40 by 5 mm tile with rounded corners, using a 48 mm cylinder as the shape to keep.",
                      ["Press Box. Type 40, 40 and 5. Position 0, 0, 0.", "Press Box. Type 80, 80 and 10. Position 0, 0, -2.", "Press Cylinder. Type 48, 48 and 20. Position 0, 0, -7. Press Make hole.",
                       "Select only the big box and the cylinder. Press Group, then Make hole.", "Press Select several, then All, then Group."], ["The sides of the tile stay flat, and the corners are cut round."], True)],
            ["Group the cutter first, then make it a hole."]),
    concept("print-in-place", "trap-the-ball", "Moving parts in one print",
            "Print in place means that the parts come off the printer already put together. A gap round each moving part keeps them from sticking.",
            [("Print in place", "Printing parts that move as one job, already put together."), ("Flat foot", "A small flat bottom that helps a round part stick to the plate.")],
            ["Work out the gap round the moving part.", "Check that the part cannot pass through any opening.", "Give round parts a flat foot.", "Group the moving part on its own."],
            [svg("cage-cutaway", "The cage cut in half, showing a 2.5 mm gap round the ball and its flat foot."), render("cage-3", "A rounded purple cage with a loose yellow ball inside.")],
            ("a ball with a flat foot", "Cutting 1 mm off the bottom of a 20 mm ball gives it a foot.",
             ["Press <strong>Sphere</strong>. Type 20, 20 and 20. Position 0, 0, -1.", "Press <strong>Box</strong>. Type 30, 30 and 10. Position 0, 0, -10. Press <strong>Make hole</strong>.", ALL]),
            [("The smaller the gap, the better.", "A very small gap can melt together, and then nothing moves.", "Leave a gap, and test it with a small print.")],
            [practice("Easy", "Ball gap", "A ball is 25 mm wide in a round room 30 mm wide, with the same middle. What is the gap?", ["2.5 mm."], ["(30 - 25) ÷ 2 = 2.5."]),
             practice("Medium", "Room size", "A ball is 36 mm wide. You want a 2 mm gap all round. How wide is the room?", ["40 mm."], ["36 + 2 + 2 = 40."])],
            ["Every moving part needs a gap all round.", "Loose small parts are not for children under 3."]),
]))

# ---------- Section 3 ----------
NOTES.append(("A Box That Folds", "Detailed notes for Section 3 of 3D Design Advanced: hinges and hinge lines, 45 degree slopes, gaps at moving joints and testing a lid on screen, with diagrams, worked examples and practice tasks.", [
    concept("hinges", "how-a-hinge-works", "The parts of a hinge",
            "A hinge lets two parts turn about one straight line. Knuckles sit along that line, and a rod runs through them.",
            [("Hinge", "A joint that lets two parts turn about one line."), ("Knuckle", "One of the round parts of a hinge."), ("Hinge line", "The straight line that the parts turn about.")],
            ["Make both halves the same height.", "Put the hinge line level with the tops.", "Keep both halves the same distance from the line.", "Join the knuckles to one half or the other."],
            [svg("hinge-side", "The hinge from the side, with the hinge line 16 mm above the plate and each half 4.6 mm from it.")],
            ("halves 20 mm high", "For taller halves, the hinge moves up with them.",
             ["The hinge line is 20 mm above the plate.", "A knuckle 8 mm wide has Above base 20 - 4 = 16.", "A rod 4 mm wide has Above base 20 - 2 = 18."]),
            [("I put the hinge line in the middle of the height.", "The lid would hit the box before it closed.", "The hinge line is level with the tops of both halves.")],
            [practice("Easy", "Line height", "Both halves of a box are 25 mm high. How high is the hinge line?", ["25 mm."], ["It is level with the tops."]),
             practice("Medium", "Knuckle place", "The hinge line is 25 mm high. What is Above base for a lying knuckle 10 mm wide?", ["20."], ["25 - 5 = 20."])],
            ["The hinge line is level with the tops."]),
    concept("slopes", "build-the-knuckles", "Slopes that hold things up",
            "A printer cannot start a layer in mid air. A slope of 45 degrees under a ledge gives each layer something to rest on.",
            [("45 degree slope", "A slope halfway between flat and upright, which usually prints without supports.")],
            ["Find the part that hangs in mid air.", "Add a wedge under it.", "Flip the wedge so that its flat face is on top.", "Sink it a little into both neighbours, then group."],
            [render("hinge-2", "The blue half of the box with two knuckles and a rod.")],
            ("a shelf with a slope", "A wall holds a ledge 12 mm deep, with a slope under it.",
             ["Press <strong>Box</strong>. Type 30, 4 and 20. Position 0, 0, 0.", "Press <strong>Box</strong>. Type 30, 12 and 4. Position 0, -7, 16.",
              "Press <strong>Wedge</strong>. Type 8, 30 and 8. Turn Z 90. Open <strong>Flip and centre</strong> and press <strong>Up / down</strong>. Position 0, -5.5, 8.2.", ALL]),
            [("The wedge only touches the wall.", "Parts that only touch may print as loose pieces.", "Let the wedge go a little way into the wall and the ledge.")],
            [practice("Easy", "Slope height", "A 45 degree slope reaches 6 mm out from a wall. How high is it?", ["6 mm."], ["At 45 degrees, out and up are equal."]),
             practice("Medium", "Why slope", "Which prints better without supports: a flat ledge or a ledge with a 45 degree slope under it?", ["The ledge with the slope."], ["Each layer rests on the one below."])],
            ["45 degrees usually needs no supports."]),
    concept("joint-gaps", "hang-the-lid", "Gaps at a moving joint",
            "A joint needs space round the rod and space at each end of the knuckle. Without it, the parts print as one solid lump.", [],
            ["Make the hole wider than the rod.", "Make the middle knuckle shorter than its space.", "Group the hole only with the parts it should cut."],
            [svg("hinge-gaps", "The hinge from above, with a 0.5 mm gap at each end of the middle knuckle.")],
            ("a test joint", "A loose sleeve turns on a rod held by two posts. It tests a 0.5 mm gap.",
             ["Press <strong>Tube</strong>. Type 10, 10 and 12. Wall thickness 2. Turn Y 90. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Type 5, 5 and 30. Turn Y 90. Position 0, 0, 2.5.",
              "Press <strong>Box</strong>. Type 4, 10 and 8. Position -13, 0, 0.", "Press <strong>Duplicate</strong>. Position 13, 0, 0.", "Select the cylinder and both boxes. Press <strong>Group</strong>."]),
            [("The hole is 4 mm and the rod is 4 mm.", "There is no space, so the joint sticks.", "Make the hole 5 mm for a 4 mm rod.")],
            [practice("Easy", "Hole size", "A rod is 3 mm wide. You want 0.5 mm all round. How wide is the hole?", ["4 mm."], ["3 + 0.5 + 0.5 = 4."]),
             practice("Medium", "Middle knuckle", "Two knuckles are 30 mm apart. You want 0.5 mm at each end. How long is the middle knuckle?", ["29 mm."], ["30 - 0.5 - 0.5 = 29."])],
            ["Leave a gap round the rod and at both ends.", "Print a small test piece first."]),
    concept("closing-test", "fold-it-shut", "Closing the lid on screen",
            "Turning the lid by 180 degrees and moving it over the box shows how it will close. If it clashes, you change the design before printing.", [],
            ["Select the lid group.", "Type 180 in Turn X.", "Type the new position.", "Look from the back, then press <strong>Undo</strong>."],
            [render("hinge-4", "The closed box seen from the back, with the lid on top and the hinge between them.")],
            ("our box", "The lid lands 0.2 mm above the box.",
             ["Select the second Group, the lid.", "Turn X 180. Position 0, -20.3, 12.2.", "Choose <strong>Back</strong> in the View list.", "Press <strong>Undo</strong> until the box is open."]),
            [("I export the box while it is shut.", "The lid would print in mid air, on top of the box.", "I export the box open and flat.")],
            [practice("Easy", "Half turn", "How many degrees do you turn a lid to move it from open flat to shut?", ["180 degrees."], ["It is a half turn."]),
             practice("Medium", "Small gap", "A lid fits exactly at Above base 20. What do you type to see a 0.3 mm gap?", ["20.3."], ["20 + 0.3 = 20.3."])],
            ["Close the lid on screen.", "Export it open."]),
]))

# ---------- Section 4 ----------
NOTES.append(("Your Own Moving Design", "Detailed notes for Section 4 of 3D Design Advanced: choosing a movement, trapping the moving part, setting gaps and testing, with diagrams, a worked example, common mistakes and practice tasks.", [
    concept("trapping-parts", "plan-a-mechanism", "Planning a mechanism",
            "A mechanism moves in a planned way and stays together. Decide what moves, what traps it, how big the gap is and how it prints.",
            [("Mechanism", "Parts that move in a planned way.")],
            ["Choose turn, slide, fold or roll.", "Draw the trap: the shape that stops the part falling out.", "Write the gap on your drawing.", "Check how each part rests on the plate."],
            [svg("spinner-cutaway", "A spinner cut in half. The wheel is wider in the middle than the openings of the ring.")],
            ("a wheel under a cap", "The cap is wider than the hole in the wheel, so the wheel cannot come off.",
             ["Press <strong>Cylinder</strong>. Type 30, 30 and 3. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Type 8, 8 and 12. Position 0, 0, 2.", "Press <strong>Cylinder</strong>. Type 12, 12 and 3. Position 0, 0, 13.", ALL,
              "Press <strong>Cylinder</strong>. Type 24, 24 and 6. Position 0, 0, 3.5.", "Press <strong>Cylinder</strong>. Type 9, 9 and 20. Position 0, 0, 0. Press <strong>Make hole</strong>.",
              "Select only the two new cylinders. Press <strong>Group</strong>."]),
            [("The cap is the same width as the hole.", "The wheel could slide off the top.", "Make the trap clearly wider than the opening.")],
            [practice("Easy", "Name the trap", "What keeps the ball inside its cage?", ["Windows that are narrower than the ball."], ["The ball cannot pass through them."]),
             practice("Medium", "Sliding lid", "A lid 40 mm wide slides in a groove. You want 0.4 mm on each side. How wide is the groove?", ["40.8 mm."], ["40 + 0.4 + 0.4 = 40.8."])],
            ["Every moving part needs a trap and a gap."]),
    concept("testing-gaps", "make-something-that-moves", "Test and improve",
            "Printers differ, so a gap that works on one may stick on another. A small test piece saves time and plastic.", [],
            ["Check on screen that the parts do not touch.", "Print only the joint as a small test.", "Change the gap by 0.1 mm.", "Print the whole design when the test moves well."],
            [render("own", "A red spinner ring with a white wheel in the middle.")],
            ("a tight spinner", "A wheel that will not turn needs a little more room.",
             ["Break the wheel free gently. Do not force it.", "In the design, make both wheel cones 0.2 mm narrower. That adds 0.1 mm of gap on each side.", "Print again and compare."]),
            [("I change the gap, the size and the shape all at once.", "You cannot tell which change helped.", "Change one thing, then test.")],
            [practice("Easy", "Too loose", "A part rattles. Do you make the gap bigger or smaller?", ["Smaller, by about 0.1 mm."], ["A smaller gap gives less play."]),
             practice("Medium", "Narrower wheel", "A wheel is 31 mm wide. You want 0.1 mm more gap on each side. What width do you type?", ["30.8 mm."], ["31 - 0.1 - 0.1 = 30.8."])],
            ["Test small, then print big.", "Change one thing at a time."]),
]))

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for n, (name, summary, concepts) in enumerate(NOTES, 1):
        data = {"title": f"Section {n} Notes: {name}", "summary": summary, "concepts": concepts}
        (OUT / f"notes-{n}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(NOTES)} notes files written")
