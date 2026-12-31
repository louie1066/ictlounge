"""Writes content/cad-course-2/notes-1.json to notes-4.json (the section notes of 3D Design Intermediate).
Change the words here and run it again. Never edit the JSON. Check with: python3 scripts/check_basic_notes.py cad-course-2 1 2 3 4"""
import json

from make_cad_course2 import ALT, FOLDER, OUT

GROUP_ALL = "Press <strong>Select several</strong>, then <strong>All</strong>, then <strong>Group</strong>."


def svg(name, alt):
    return {"src": f"{FOLDER}/{name}.svg", "alt": alt, "width": 640, "height": 480}


def shot(name):
    return {"src": f"{FOLDER}/{name}.webp", "alt": ALT[name], "width": 800, "height": 600}


def screen(name, alt):
    return {"src": f"{FOLDER}/tool-{name}.webp", "alt": alt, "width": 1200, "height": 768}


def terms(*pairs):
    return [{"term": a, "say": b} for a, b in pairs]


def mistake(wrong, why, right):
    return {"wrong": wrong, "why": why, "right": right}


def practice(level, title, task, solution, points, tool=False):
    out = {"level": level, "title": title, "task": f"<p>{task}</p>", "solution": solution,
           "explain": '<ul class="pc-points">' + "".join(f"<li>{p}</li>" for p in points) + "</ul>"}
    if tool:
        out["tool"] = True
    return out


def concept(cid, lesson, title, intro, words, steps, images, example, mistakes, tasks, remember):
    name, about, explain = example
    return {"id": cid, "lesson": lesson, "title": title, "intro": f"<p>{intro}</p>", "terms": words, "steps": steps, "images": images,
            "example": {"title": name, "intro": f"<p>{about}</p>", "explain": explain}, "mistakes": mistakes, "practice": tasks, "remember": remember}


# ====================================================== Section 1 ======================================================
N1 = [
    concept("duplicate", "duplicate-and-repeat", "Duplicate and repeat a move",
            "<strong>Duplicate</strong> makes an exact copy of a shape. If you move the copy and press Duplicate again, the tool repeats the move. It is like stamping the same print along a line.",
            terms(("Duplicate", "To make an exact copy of a shape."), ("Position", "Left / right, Front / back and Above base, in that order.")),
            ["Add the first shape and place it.", "Press <strong>Duplicate</strong>.", "Type the new position of the copy.", "Press <strong>Duplicate</strong> again for each extra copy."],
            [screen("duplicate", "The 3D tool with the Duplicate button outlined. A blue strip holds two orange pegs, and the copy is selected."), shot("pegs")],
            ("four posts", "These posts stand on a strip, 20 mm apart.",
             ["Press <strong>Box</strong>. Size 80, 20, 4. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Size 8, 8, 12. Position -30, 0, 3.",
              "Press <strong>Duplicate</strong>. Position -10, 0, 3.", "Press <strong>Duplicate</strong> two more times. The posts land at 10 and 30.", GROUP_ALL]),
            [mistake("I move the copy, select another shape, then come back and duplicate.", "The tool forgets the move when you change what is selected.", "I press Duplicate again straight after I place the copy."),
             mistake("I type each new shape and its size by hand.", "It is slow, and one wrong number makes a shape different.", "I duplicate the first shape.")],
            [practice("Easy", "Where next?", "A peg is at Left / right -30. Its copy is at -15. You press Duplicate again. Where is the third peg?",
                      ["The move was 15 mm to the right.", "-15 + 15 = 0."], ["The third peg is at 0."]),
             practice("Medium", "Five posts, front to back", "Make a strip 20 wide and 80 deep, 4 mm high. Stand five posts on it, 15 mm apart. Each post is 6, 6, 10.",
                      ["Press Box. Size 20, 80, 4. Position 0, 0, 0.", "Press Cylinder. Size 6, 6, 10. Position 0, -30, 3.", "Press Duplicate. Position 0, -15, 3.", "Press Duplicate three more times.", "Press Select several, then All, then Group."],
                      ["The posts move along Front / back this time.", "The last post is at 30."], True)],
            ["Duplicate copies the size and the colour.", "Duplicate, move, then Duplicate again repeats the move."]),
    concept("spacing", "the-pen-block", "Equal spacing",
            "Things look and work best when they are equally spaced, like the teeth of a comb. In CAD a position gives the <strong>middle</strong> of a shape, so you measure from middle to middle.",
            terms(("Spacing", "The distance from the middle of one thing to the middle of the next.")),
            ["Choose the width of each hole.", "Choose the gap between holes.", "Add them. This is the spacing.", "Add the spacing to each position to find the next one."],
            [svg("spacing", "Four round holes in a row, seen from above. Each hole is 12 mm wide, there is a gap of 10 mm between two holes, and the middles are 22 mm apart.")],
            ("the pen block row", "The holes are 12 mm wide with 10 mm between them.",
             ["Spacing: 12 + 10 = <strong>22 mm</strong>.", "The first hole is at -33.", "The next holes are at -11, 11 and 33.", "The row is the same on both sides of the middle."]),
            [mistake("The gap is 10 mm, so the middles are 10 mm apart.", "The holes would overlap, because each hole is wider than 10 mm.", "The middles are 12 + 10 = 22 mm apart.")],
            [practice("Easy", "Middle to middle", "Holes are 10 mm wide with a 5 mm gap. What is the spacing?", ["10 + 5 = 15 mm."], ["Add one width and one gap."]),
             practice("Medium", "Brush holder", "Make a block 70, 20, 20 with four holes 10 mm wide and 15 mm apart. Leave a 5 mm floor.",
                      ["Press Box. Size 70, 20, 20. Position 0, 0, 0.", "Press Cylinder. Size 10, 10, 30. Position -22.5, 0, 5. Press Make hole.", "Press Duplicate. Position -7.5, 0, 5.", "Press Duplicate two more times.", "Press Select several, then All, then Group."],
                      ["The holes are at -22.5, -7.5, 7.5 and 22.5.", "The row is in the middle of the block."], True),
             practice("Challenge", "How wide a block?", "Five holes are 8 mm wide with 6 mm gaps. You want 6 mm of block left at each end. How wide is the block?",
                      ["Five holes: 5 × 8 = 40.", "Four gaps: 4 × 6 = 24.", "Two ends: 2 × 6 = 12.", "40 + 24 + 12 = 76 mm."], ["Five holes have four gaps between them."])],
            ["Positions give the middle of a shape.", "Spacing is width plus gap."]),
    concept("cutters", "cut-a-whole-row", "A group of holes as one cutter",
            "Holes can be grouped with each other. The group is one <strong>cutter</strong>, like a biscuit cutter that stamps several shapes at once.",
            terms(("Cutter", "A hole shape, or a group of holes, that you use to cut.")),
            ["Make one row of holes.", "Select only the holes and press <strong>Group</strong>.", "Duplicate the group for the next row.", "Select everything and press <strong>Group</strong>."],
            [screen("group-holes", "Four grey holes grouped together in a teal block. The list of shapes is outlined and shows Box and Group (hole)."), shot("pen-3")],
            ("a peg board", "A board gets nine round dips, three rows of three.",
             ["Press <strong>Box</strong>. Size 60, 60, 8. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Size 10, 10, 6. Position -18, -18, 5. Press <strong>Make hole</strong>.",
              "Press <strong>Duplicate</strong>. Position 0, -18, 5. Press <strong>Duplicate</strong> once more.",
              "Press <strong>Select several</strong>, then <strong>None</strong>. In the list, press all three holes. Press <strong>Group</strong>.",
              "Press <strong>Duplicate</strong>. Position 0, 0, 5. Press <strong>Duplicate</strong> once more.", GROUP_ALL]),
            [mistake("I group the holes with the block first, then try to copy a row.", "The holes are now part of the block, so you cannot copy them alone.", "I group the holes by themselves, copy them, and cut last.")],
            [practice("Easy", "Count the holes", "A cutter has 3 holes. You duplicate it twice. How many holes can you cut?", ["3 cutters × 3 holes = 9."], ["Count the first cutter too."]),
             practice("Medium", "Vent plate", "Make a plate 70, 40, 3 with five slots. Each slot is 4 wide and 24 deep. Put them 12 mm apart.",
                      ["Press Box. Size 70, 40, 3. Position 0, 0, 0.", "Press Box. Size 4, 24, 10. Position -24, 0, -3. Press Make hole.", "Press Duplicate. Position -12, 0, -3.", "Press Duplicate three more times.", "Press Select several, then All, then Group."],
                      ["The slots are at -24, -12, 0, 12 and 24.", "Each slot sticks out above and below the plate."], True)],
            ["Group holes to make one cutter.", "Copy the cutter before you cut."]),
]

# ====================================================== Section 2 ======================================================
N2 = [
    concept("line-up", "line-up-a-frame", "Line up shapes on an edge",
            "<strong>Line up</strong> puts the sides or middles of shapes level, like pushing books against a wall. A side button uses the outermost edge of the selected shapes.",
            terms(("Line up", "To give selected shapes the same side or middle.")),
            ["Add the big part.", "Add the small part near the middle of it.", "Select both shapes.", "Press a button in the row you need, then <strong>Done</strong>."],
            [svg("line-up", "Two boards seen from above. Before: a thin strip lies across the middle of the board. After pressing Front: the strip lies along the front edge of the board, and the board has not moved."), shot("sign-1")],
            ("a tray edge", "A thin wall goes along the front of a flat tray.",
             ["Press <strong>Box</strong>. Size 80, 40, 3. Position 0, 0, 0.", "Press <strong>Box</strong>. Size 80, 3, 6. Position 0, 0, 2.",
              "Press <strong>Select several</strong>, then <strong>All</strong>. Press <strong>Front</strong> in the second row. Press <strong>Done</strong>.", GROUP_ALL]),
            [mistake("The small part is already past the edge of the big part.", "Then the small part has the outermost edge, and the big part moves.", "I start the small part in the middle.")],
            [practice("Easy", "Which button?", "You want a strip on the right edge of a board. Which button do you press?", ["Right, in the first row."], ["The first row works from left to right."]),
             practice("Medium", "Corner guide", "Make a board 60, 60, 3. Add a strip 60, 4, 5 on the back edge and a strip 4, 60, 5 on the left edge.",
                      ["Press Box. Size 60, 60, 3. Position 0, 0, 0.", "Press Box. Size 60, 4, 5. Position 0, 0, 2.", "Select both. Press Back in the second row, then Done.", "Press Box. Size 4, 60, 5. Position 0, 0, 2.",
                       "Press Select several, then None. In the list, press Box and Box 3. Press Left in the first row, then Done.", "Press Select several, then All, then Group."],
                      ["Each strip moves to an edge of the board.", "No half widths to work out."], True)],
            ["Side buttons use the outermost edge.", "Start the small part in the middle."]),
    concept("stencil-bridges", "cut-out-letters", "Bridges and stencil letters",
            "When you cut a letter right through, its middle may be joined to nothing. A <strong>bridge</strong> holds it, like the small ties in a painting stencil.",
            terms(("Bridge", "A thin strip that keeps the middle of a cut letter joined."), ("Stencil", "A plate or a font where cut letters keep their middles.")),
            ["Press <strong>Text</strong> and type your words.", "Choose the <strong>Stencil</strong> font.", "Turn <strong>Bold</strong> off.", "Make the text thicker than the plate, make it a hole, and group."],
            [svg("bridges", "Two yellow plates. On the first, a plain letter O is cut through and its round middle is loose. On the second, the O has two bridges, so its middle stays joined."), shot("sign-2")],
            ("a book box label", "The word BOOK is cut through a small plate.",
             ["Press <strong>Box</strong>. Size 80, 30, 3. Position 0, 0, 0.", "Press <strong>Text</strong>. Type <strong>BOOK</strong>. Font: <strong>Stencil</strong>. Turn <strong>Bold</strong> off.",
              "Letter height <strong>16</strong>, Thickness <strong>10</strong>. Position 0, 0, -3. Press <strong>Make hole</strong>.", GROUP_ALL]),
            [mistake("I use the Plain font for a cut word with an O in it.", "The middle of the O falls out as a loose piece.", "I use the Stencil font."),
             mistake("I leave Bold on.", "The fatter letters can close the gaps that make the bridges.", "I turn Bold off.")],
            [practice("Easy", "Which fall out?", "In the Plain font, which letters in BOOK have a middle that falls out?", ["B, O and O."], ["K has no closed middle."]),
             practice("Medium", "Name plate", "Cut MAX through a plate 90, 34, 3, with letters 18 mm high. Add a 5 mm hole at Left / right -38 and another at 38.",
                      ["Press Box. Size 90, 34, 3. Position 0, 0, 0.", "Press Text. Type MAX. Font Stencil, Bold off. Letter height 18, Thickness 10. Position 0, 0, -3. Press Make hole.",
                       "Press Cylinder. Size 5, 5, 10. Position -38, 0, -3. Press Make hole.", "Press Duplicate. Position 38, 0, -3.", "Press Select several, then All, then Group."],
                      ["Every hole starts below the plate and ends above it.", "The A keeps its middle in the Stencil font."], True)],
            ["A cut middle falls out without a bridge.", "Use Stencil with Bold off."]),
    concept("brace-and-slope", "build-a-wall-hook", "Braces and slopes",
            "A good part is strong and can be printed. A <strong>brace</strong> makes a joint strong, like the angled bar under a shelf. A slope holds up what is above it while it prints.",
            terms(("Brace", "A sloping part that makes a joint stronger."), ("Flip", "To mirror a shape, such as top to bottom.")),
            ["Think which way up the part will print.", "Add a wedge where an arm meets a plate.", "Put a flipped cone under a wide cap."],
            [svg("hook-slope", "Two hooks seen from the side as they are printed. A flat cap has edges with nothing under them. A cap with a cone under it has sloping edges that are supported."), shot("hook-3")],
            ("a round peg", "A short peg stands on a square plate and has a sloped cap.",
             ["Press <strong>Box</strong>. Size 30, 30, 4. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Size 10, 10, 30. Position 0, 0, 3.",
              "Press <strong>Cone</strong>. Size 18, 18, 5. Width of the top 50. Flip <strong>Up / down</strong>. Position 0, 0, 32.", "Press <strong>Half ball</strong>. Size 18, 18, 9. Position 0, 0, 36.5.", GROUP_ALL]),
            [mistake("I put a wide flat disc on top of a thin post.", "The edge of the disc has nothing under it while it prints.", "I add a cone under the disc, with its wide end up.")],
            [practice("Easy", "Which turn?", "Which turn makes a shape spin like a door?", ["Turn Z."], ["The wedge of the hook uses it."]),
             practice("Medium", "Small bracket", "Make a plate 30, 60, 4. Stand an arm 10, 8, 30 in the middle. Brace it with a wedge 16, 10, 16, turned 90 on Z.",
                      ["Press Box. Size 30, 60, 4. Position 0, 0, 0.", "Press Box. Size 10, 8, 30. Position 0, 0, 3.", "Press Wedge. Size 16, 10, 16. Turn Z 90. Position 0, -11, 3.", "Press Select several, then All, then Group."],
                      ["The wedge goes 1 mm into the arm and 1 mm into the plate."], True)],
            ["Brace an arm that has to hold something.", "Use a slope in place of a flat overhang."]),
    concept("countersink", "holes-for-screws", "Countersunk screw holes",
            "A <strong>countersunk</strong> hole has a cone at the top. The head of the screw sinks in until it is level with the surface.",
            terms(("Countersunk hole", "A screw hole with a cone shaped top, so the screw head sits level.")),
            ["Make a thin cylinder hole for the thread.", "Make a cone for the head and flip it, so the wide end is up.", "Make both holes and group them into one cutter.", "Duplicate the cutter and group everything."],
            [svg("countersink", "A plate cut in half through a screw hole. The hole is 4.5 mm wide and opens out to 9 mm at the top. The head of a screw sits level with the top of the plate.")],
            ("one screw hole", "This plate is 5 mm thick. Ask an adult to help you with real screws.",
             ["Press <strong>Box</strong>. Size 40, 20, 5. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Size 4.5, 4.5, 12. Position 0, 0, -3. Press <strong>Make hole</strong>.",
              "Press <strong>Cone</strong>. Size 9, 9, 3. Width of the top 50. Flip <strong>Up / down</strong>. Position 0, 0, 2.1. Press <strong>Make hole</strong>.", GROUP_ALL]),
            [mistake("The cone has its narrow end up.", "The screw head cannot sink into it.", "I flip the cone Up / down, so the wide end is at the top.")],
            [practice("Easy", "Which end?", "Which end of the cone cutter is at the surface?", ["The wide end."], ["The screw head is wide at the top."]),
             practice("Challenge", "Strap with two holes", "Make a strap 60, 20, 5 with a countersunk hole 20 mm left and right of the middle.",
                      ["Press Box. Size 60, 20, 5. Position 0, 0, 0.", "Press Cylinder. Size 4.5, 4.5, 12. Position -20, 0, -3. Press Make hole.", "Press Cone. Size 9, 9, 3. Width of the top 50. Flip Up / down. Position -20, 0, 2.1. Press Make hole.",
                       "Press Select several, then None. In the list, press the two holes. Press Group.", "Press Duplicate. Position 20, 0, -3.", "Press Select several, then All, then Group."],
                      ["One cutter gives two holes that match."], True)],
            ["Thin hole plus cone makes a countersunk hole.", "Ask an adult to help with screws."]),
]

# ====================================================== Section 3 ======================================================
N3 = [
    concept("box-walls", "the-box", "Wall sums for a hollow box",
            "A box is a big block with a smaller block cut out. The walls are what is left over, like the crust round the soft middle of a loaf.",
            terms(("Wall thickness", "How thick the side of a hollow object is.")),
            ["Choose the outside size.", "Choose the wall thickness.", "Take two walls from the width and from the depth.", "Start the hole as high as the floor is thick."],
            [svg("box-walls", "The box cut in half, seen from the front. It is 80 mm wide outside and 74 mm wide inside, with walls and a floor 3 mm thick."), shot("box-1")],
            ("the course box", "The box is 80, 60, 40 with 3 mm walls.",
             ["Inside width: 80 - 3 - 3 = <strong>74</strong>.", "Inside depth: 60 - 3 - 3 = <strong>54</strong>.", "The hole starts at Above base 3, so the floor is 3 mm."]),
            [mistake("The wall is 3 mm, so the inside is 77 mm.", "There is a wall on each side, so you take away two.", "The inside is 74 mm.")],
            [practice("Easy", "Inside width", "A box is 60 mm wide with 2 mm walls. How wide is the inside?", ["60 - 2 - 2 = 56 mm."], ["Take away one wall for each side."]),
             practice("Medium", "Thin box", "Make an open box 50, 40, 30 with walls and floor 2 mm thick.",
                      ["Press Box. Size 50, 40, 30. Position 0, 0, 0.", "Press Box. Size 46, 36, 30. Position 0, 0, 2. Press Make hole.", "Press Select several, then All, then Group."],
                      ["The hole goes past the top, so the box is open."], True),
             practice("Challenge", "Two spaces", "Make a box 80, 50, 20 with two equal spaces. All walls, the floor and the middle wall are 2 mm thick.",
                      ["Press Box. Size 80, 50, 20. Position 0, 0, 0.", "Press Box. Size 37, 46, 20. Position -19.5, 0, 2. Press Make hole.", "Press Duplicate. Position 19.5, 0, 2.", "Press Select several, then All, then Group."],
                      ["Widths: 2 + 37 + 2 + 37 + 2 = 80."], True)],
            ["Inside is outside take away two walls.", "The hole starts at the floor thickness."]),
    concept("clearance", "a-lid-that-fits", "Clearance: room to fit",
            "Two parts of exactly the same size will not fit together. You need <strong>clearance</strong>, the same way a drawer needs a little room to slide.",
            terms(("Clearance", "A small gap left so that two parts can fit together."), ("Tolerance", "How far a real size may be from the planned size."), ("Lip", "A raised edge on a lid that goes inside the box.")),
            ["Find the inside size of the box.", "Choose the gap on each side.", "Take two gaps from the inside size. This is the lip."],
            [svg("lid-gap", "The lid on the box, cut in half. The inside of the box is 74 mm and the lip is 73.4 mm, so there is a gap of 0.3 mm on each side. The gap is drawn larger than it is."), shot("box-2")],
            ("the course lid", "The box is 74 by 54 mm inside and the gap is 0.3 mm.",
             ["Lip width: 74 - 0.6 = <strong>73.4</strong>.", "Lip depth: 54 - 0.6 = <strong>53.4</strong>.", "The top of the lid is 80 by 60, the same as the box."]),
            [mistake("I take 0.3 mm off the width, so the gap is 0.3 mm on each side.", "The 0.3 mm is shared, so each side gets only 0.15 mm.", "I take 0.6 mm off the width.")],
            [practice("Easy", "Lip size", "A box is 40 mm wide inside. The gap is 0.3 mm on each side. How wide is the lip?", ["40 - 0.3 - 0.3 = 39.4 mm."], ["Two sides, two gaps."]),
             practice("Challenge", "Round pot and lid", "Make a pot 40 wide and 20 high, 34 wide inside, with a 2 mm floor. Make its lid with a lip 33.4 wide, beside it.",
                      ["Press Cylinder. Size 40, 40, 20. Position 0, 0, 0.", "Press Cylinder. Size 34, 34, 20. Position 0, 0, 2. Press Make hole.", "Press Select several, then All, then Group.", "Press Cylinder. Size 40, 40, 3. Position 50, 0, 0.",
                       "Press Cylinder. Size 33.4, 33.4, 6. Position 50, 0, 2.", "Press Select several, then None. In the list, press Cylinder and Cylinder 2. Press Group."],
                      ["The gap is (34 - 33.4) ÷ 2 = 0.3 mm on each side.", "The pot and the lid stay as two parts."], True)],
            ["Gaps are counted on each side.", "Take two gaps off the size."]),
    concept("mend-a-group", "mend-a-tight-lid", "Ungroup to mend a part",
            "You can change a finished shape. <strong>Ungroup</strong> takes it apart, like opening a toy to swap one brick.",
            terms(("Ungroup", "To split a group into its separate shapes again.")),
            ["Select the group and press <strong>Ungroup</strong>.", "Select the part that is wrong.", "Type the new size.", "Select the same parts and press <strong>Group</strong>."],
            [screen("ungroup", "A box with its lid after Ungroup. The list of shapes is outlined, and the two parts of the lid, Box and Box 2, are selected."), shot("tight-lid")],
            ("a tight lid", "A lip is 74 by 54, the same as the inside of its box.",
             ["Ungroup the lid.", "Select the lip.", "Type Width <strong>73.4</strong> and Depth <strong>53.4</strong>.", "Group the lid again."]),
            [mistake("I type a new width while the whole lid group is selected.", "That changes the whole lid, not only the lip.", "I ungroup first, then change the lip.")],
            [practice("Easy", "Which button?", "Which button gives you the separate shapes of a group again?", ["Ungroup."], ["Group them again when you have finished."]),
             practice("Medium", "Looser fit", "A lip 73.4 by 53.4 is still tight. Give it 0.1 mm more gap on each side. What is its new size?",
                      ["73.4 - 0.2 = 73.2.", "53.4 - 0.2 = 53.2."], ["0.1 mm on each side is 0.2 mm in all."])],
            ["Ungroup, change one part, group again.", "Change the width and the depth."]),
    concept("underside-label", "notch-and-label", "Notches and words underneath",
            "Small extras make a box nicer to use. A <strong>notch</strong> helps your finger, and a cut label says what is inside.",
            terms(("Notch", "A small cut in an edge."), ("Flip", "To mirror a shape, such as front to back.")),
            ["Lay a cylinder on its side with Turn X 90, make it a hole and cut the box wall.", "Add text and make it a hole.", "Flip it <strong>Front / back</strong> and let it cut 1 mm into the face on the plate.", "Check with the <strong>Below</strong> view."],
            [shot("box-3"), shot("box-3-below")],
            ("a label under a tag", "The word PINS is cut into the underside of a flat plate.",
             ["Press <strong>Box</strong>. Size 60, 30, 3. Position 0, 0, 0.", "Press <strong>Text</strong>. Type <strong>PINS</strong>. Letter height <strong>12</strong>, Thickness <strong>2</strong>.",
              "Flip <strong>Front / back</strong>. Position 0, 0, -1. Press <strong>Make hole</strong>.", GROUP_ALL, "Look from <strong>Below</strong>."]),
            [mistake("I do not flip the words.", "They read backwards when you turn the lid over.", "I flip the text Front / back.")],
            [practice("Easy", "How deep?", "A text hole is 2 mm thick and starts at Above base -1. How deep is the cut?", ["It goes from -1 to 1.", "1 mm is inside the plate."], ["Only the part above the plate cuts."]),
             practice("Medium", "Notch size", "A notch cylinder is 20 wide and its middle is level with the top of the box. How deep is the notch?", ["Half of 20 is 10 mm."], ["The top half of the circle is in the air."])],
            ["A notch helps your finger.", "Check words underneath with the Below view."]),
]

# ====================================================== Section 4 ======================================================
N4 = [
    concept("fits", "test-the-fit", "Loose, sliding and tight fits",
            "The gap between two parts decides how they move. Printers differ, so treat these gaps as <strong>starting points</strong> and test them.",
            terms(("Tight fit", "Parts that push together and stay."), ("Sliding fit", "Parts that move on and off by hand."), ("Loose fit", "Parts that move freely."), ("Test piece", "A small print that checks one thing before the whole object.")),
            ["Decide how the parts should move.", "Start with 0.1 mm, 0.3 mm or 0.5 mm on each side.", "Print a small test piece.", "Change the gap by 0.1 mm and try again."],
            [svg("fits", "Three pegs in holes, cut in half. The tight fit has a gap of 0.1 mm on each side, the sliding fit 0.3 mm and the loose fit 0.5 mm. The gaps are drawn larger than they are.")],
            ("a fit tester", "One 8 mm peg and three holes show you which gap your printer needs. The tester was checked in the tool, not printed.",
             ["Press <strong>Box</strong>. Size 50, 20, 5. Position 0, 0, 0.", "Press <strong>Cylinder</strong>. Size 8.2, 8.2, 10. Position -15, 0, -3. Press <strong>Make hole</strong>.",
              "Press <strong>Cylinder</strong>. Size 8.6, 8.6, 10. Position 0, 0, -3. Press <strong>Make hole</strong>.", "Press <strong>Cylinder</strong>. Size 9, 9, 10. Position 15, 0, -3. Press <strong>Make hole</strong>.",
              GROUP_ALL, "Press <strong>Cylinder</strong>. Size 8, 8, 12. Position 0, 25, 0. This is the peg."]),
            [mistake("I print the whole box to find out if the lid fits.", "A wrong gap then wastes hours and plastic.", "I print a small test piece first.")],
            [practice("Easy", "Name the fit", "A wheel must turn freely on a rod. Which fit do you choose?", ["A loose fit, about 0.5 mm on each side."], ["Moving parts need the most room."]),
             practice("Medium", "Hole for a peg", "A 12 mm peg needs a sliding fit. How wide is the hole?", ["12 + 0.3 + 0.3 = 12.6 mm."], ["Add a gap for each side."]),
             practice("Challenge", "Too tight", "A 6 mm peg will not go into a 6.2 mm hole. Which hole do you try next, with 0.1 mm more on each side?", ["6.2 + 0.2 = 6.4 mm."], ["Change one thing, then test again."])],
            ["Start with 0.1, 0.3 or 0.5 mm on each side.", "Print a small test piece."]),
    concept("brief-and-parts", "plan-two-parts", "A brief and a parts list",
            "A plan saves time, like a shopping list saves a second trip. A <strong>brief</strong> says what the design must do. A <strong>parts list</strong> says what to build.",
            terms(("Brief", "A short note of what a design must do."), ("Parts list", "A table of every part with its shape and size."), ("Tube", "A hollow cylinder with a wall thickness that you set.")),
            ["Write what goes in.", "Write how the parts join.", "Write how each part will print.", "List every shape with its size."],
            [svg("tube-plan", "A dimensioned drawing of the coin tube and its cap, cut in half. The tube is 32 mm wide, 26 mm inside and 50 mm high. The cap is 32 mm wide and 8 mm high, with a ring 25.4 mm wide.")],
            ("the coin tube sums", "The tube is 32 mm wide with a 3 mm wall.",
             ["Inside: 32 - 3 - 3 = <strong>26 mm</strong>.", "Ring of the cap: 26 - 0.6 = <strong>25.4 mm</strong>.", "So there is 0.3 mm on each side."]),
            [mistake("I start building and work out sizes as I go.", "Parts that must fit end up with sizes that do not match.", "I write the parts list first.")],
            [practice("Easy", "Three questions", "Name the three questions in a brief.", ["What goes in?", "How do the parts join?", "How will it print?"], ["Answer each in one line."]),
             practice("Medium", "Ring size", "A tube is 50 mm wide with a 2 mm wall. A ring slides into it with 0.3 mm on each side. How wide is the ring?", ["Inside: 50 - 4 = 46.", "Ring: 46 - 0.6 = 45.4 mm."], ["Work out the inside first."])],
            ["Ask what goes in, how parts join and how they print.", "Write a parts list before you build."]),
    concept("test-and-improve-parts", "make-your-own-design", "Test and improve two parts",
            "A first design is a test. Check it on screen, print a small piece, change one number and try again.",
            terms(("Prototype", "A first version that you make to test an idea.")),
            ["Check that there are two separate parts, flat on the plate.", "Check every gap sum.", "Print a test piece of the join.", "Change the gap by 0.1 mm if you need to."],
            [shot("own")],
            ("a tight cap", "The ring of a cap is 25.4 mm wide and will not go into the tube.",
             ["Ungroup the cap.", "Select the ring and type Width <strong>25.2</strong> and Depth <strong>25.2</strong>.", "Group the cap again.", "The gap is now 0.4 mm on each side."]),
            [mistake("I change the gap, the height and the wall all at once.", "You cannot tell which change mended the fit.", "I change one thing at a time.")],
            [practice("Easy", "Two parts", "Why must the two parts not touch on the plate?", ["Parts that touch count as one piece, and may print stuck together."], ["Leave a clear space between them."]),
             practice("Medium", "Too loose", "A cap ring is 25.0 mm wide in a 26 mm tube. Choose a ring width for a sliding fit.", ["26 - 0.6 = 25.4 mm."], ["A sliding fit starts at 0.3 mm on each side."])],
            ["Check the gap, print a test piece, then improve.", "Change one thing at a time."]),
]

PAGES = (
    ("Copies and Cutters", "Detailed notes for Section 1 of 3D Design Intermediate: duplicating shapes, equal spacing and cutting a whole row of holes, with examples and practice.", N1),
    ("Signs and Hooks", "Detailed notes for Section 2 of 3D Design Intermediate: lining up shapes, stencil letters, braces, slopes and countersunk screw holes, with practice.", N2),
    ("A Box with a Lid", "Detailed notes for Section 3 of 3D Design Intermediate: wall sums, clearance, mending a group, notches and labels, with examples and practice.", N3),
    ("Your Own Two-Part Design", "Detailed notes for Section 4 of 3D Design Intermediate: loose, sliding and tight fits, test pieces, briefs, parts lists and improving a design.", N4),
)

if __name__ == "__main__":
    for n, (name, summary, concepts) in enumerate(PAGES, 1):
        data = {"title": f"Section {n} Notes: {name}", "summary": summary, "concepts": concepts}
        (OUT / f"notes-{n}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Notes written: {sum(len(p[2]) for p in PAGES)} concepts")
