"""The five projects of the guide "Five Fun 3D Models": every step is an action in the 3D CAD Designer. The words of the step are
made from the action (words() below), so the text, the screenshots (shots.py), the web pages and the PDF (build.py) always agree.
All sizes are in mm. Order in each add: shape button, colour. size = Width, Depth, Height. pos = Left / right, Front / back, Above base."""

TOOL = "../tools/3d-designer.html"


# ---------- Actions ----------
def head(title, text=""): return {"do": "head", "title": title, "text": text}
def add(shape, colour=None, note=""): return {"do": "add", "shape": shape, "colour": colour, "note": note}
def size(w, d, h, note=""): return {"do": "size", "v": [w, d, h], "note": note}
def pos(x, y, z, note=""): return {"do": "pos", "v": [x, y, z], "note": note}
def turn(axis, angle, note=""): return {"do": "turn", "axis": axis, "angle": angle, "note": note}
def setting(name, value, note=""): return {"do": "setting", "name": name, "v": value, "note": note}
def dup(note="", times=1): return {"do": "dup", "note": note, "times": times}      # times: pressed again and again (guide 2)
def hole(note=""): return {"do": "hole", "note": note}
def join(*names, note="", label=""): return {"do": "join", "names": list(names), "note": note, "label": label}     # the shape added last is still selected
def group_all(note="", label="", at=None): return {"do": "all", "note": note, "label": label, "at": at}     # label, at: the name and place of the group in "Check your shapes"
def flip(way, note=""): return {"do": "flip", "way": way, "note": note}
def text(words, note=""): return {"do": "text", "v": words, "note": note}
def letter_height(v, note=""): return {"do": "letters", "v": v, "note": note}
def thickness(v, note=""): return {"do": "thick", "v": v, "note": note}
def look(note=""): return {"do": "look", "note": note}


# Used by the second guide only (projects2.py)
def move(name, v, note=""): return {"do": "move", "name": name, "v": v, "note": note}                      # one Position box
def pick(*names, note=""): return {"do": "pick", "names": list(names), "note": note}                       # adds to the selection
def line_up(*rows, at, note=""): return {"do": "lineup", "rows": list(rows), "at": at, "note": note}       # (row 0-2, place 0-2); at: where the shape ends up
def centre(note=""): return {"do": "centre", "note": note}
def view(way, note="", zoom=1.12): return {"do": "view", "way": way, "note": note, "zoom": zoom}
def choose(name, nth, note=""): return {"do": "choose", "name": name, "nth": nth, "note": note}            # one shape in the list, by its place (None: the only one)


AXES = {"X": "X (red)", "Y": "Y (green)", "Z": "Z (blue)"}
FLAT = ("Star", "Heart", "Hexagon")
ALIGN = [["Left", "Middle", "Right"], ["Front", "Middle", "Back"], ["Bottom", "Middle", "Top"]]
NTH = ["first", "second", "third"]
TIMES = {2: "two more times", 3: "three more times", 4: "four more times", 5: "five more times", 6: "six more times"}


def words(s):
    """The sentence of a step. **bold** is a button or box in the tool, `code` is something to type."""
    k = s["do"]
    if k == "add":
        return f"Press **{s['shape']}**." + (f" Under **Colour**, press **{s['colour']}**." if s["colour"] else "")
    if k == "size":
        return "In **Size (mm)**, type Width `{}`, Depth `{}` and Height `{}`.".format(*s["v"])
    if k == "pos":
        return "In **Position (mm)**, type Left / right `{}`, Front / back `{}` and Above base `{}`.".format(*s["v"])
    if k == "turn":
        return f"In **Turn (degrees)**, type `{s['angle']}` in the **{AXES[s['axis']]}** box."
    if k == "setting":
        return f"In **Shape**, type `{s['v']}` in the **{s['name']}** box."
    if k == "dup":
        return "Press **Duplicate**." if s["times"] == 1 else f"Press **Duplicate** {TIMES[s['times']]}."
    if k == "move":
        return f"In **Position (mm)**, type `{s['v']}` in the **{s['name']}** box."
    if k == "pick":
        return "Press **Select several**. In **Shapes in your design**, press " + " and ".join(f"**{n}**" for n in s["names"]) + "."
    if k == "lineup":
        return "Under **Line up**, press " + " and ".join(f"**{ALIGN[a][i]}** in the {NTH[a]} row" for a, i in s["rows"]) + ". Then press **Done**."
    if k == "centre":
        return "Open **Flip and centre**. Under **Line up**, press **Centre on the plate**."
    if k == "view":
        return f"In the **View** list, choose **{s['way']}**."
    if k == "choose":
        return "In **Shapes in your design**, press " + (f"the {NTH[s['nth']]} " if s["nth"] is not None else "") + f"**{s['name']}**."
    if k == "hole":
        return "Press **Make hole**."
    if k == "join":
        return "Press **Select several**. In **Shapes in your design**, press " + " and ".join(f"**{n}**" for n in s["names"]) + ". Then press **Group**."
    if k == "all":
        return "Press **Select several**, then **All**, then **Group**."
    if k == "flip":
        return f"Open **Flip and centre**. Under **Flip**, press **{s['way']}**."
    if k == "text":
        return f"In **Your words**, delete the word Text and type `{s['v']}`."
    if k == "letters":
        return f"In **Words**, type `{s['v']}` in the **Letter height (mm)** box."
    if k == "thick":
        return f"In **Size (mm)**, type `{s['v']}` in the **Thickness** box."
    if k == "look":
        return "Click an empty part of the view. Then press **Fit to the view**, in the corner of the view."
    raise ValueError(k)


ENTER = "Press Enter after the last number."
COURSE = "../cad-course/"

SNOWMAN = {
    "slug": "snowman", "title": "Never-Melt Snowman", "kind": "Simple shapes", "minutes": 15, "colour": "#0b6570",
    "summary": "Stack three snowballs, add a scarf and a top hat, and build a snowman that lasts all year.",
    "description": "Free 3D design project for beginners: build a snowman from spheres and cylinders. {n} short steps with real screenshots.",
    "alt": "A 3D snowman on a round blue base. It has three white snowballs, a red scarf, a black top hat, black eyes and buttons, and an orange nose.",
    "learn": [("Add shapes and type exact sizes", "Meet the 3D CAD Designer", "meet-the-designer"), ("Make shapes overlap, so they join", "Build the Back", "build-the-back"),
              ("Copy a shape and group a design", "Cut a Window", "cut-a-window")],
    "steps": [
        head("Make the icy base", "The base keeps the snowman steady. Balls roll. Flat bases do not."),
        add("Cylinder", "Blue", "The new shape is selected, so its settings appear."),
        size(50, 50, 4, "Press Enter after the last number. The cylinder is now a thin, round base."),
        head("Stack the snowballs", "Each ball sinks a little way into the one below. Shapes that overlap become one solid piece."),
        add("Sphere", "White", "It lands beside the base. You will move it soon."),
        size(40, 40, 36, "Height is smaller than Width, so the ball looks a little squashed, like real snow."),
        pos(0, 0, 2, "Left / right 0 and Front / back 0 is the middle. The base is 4 high, so the ball sinks 2 into it."),
        add("Sphere", "White", "This is his tummy."),
        size(30, 30, 28),
        pos(0, 0, 32),
        add("Sphere", "White", "This is his head."),
        size(22, 22, 22),
        pos(0, 0, 55, "Now he has a head. He has nothing to see with yet."),
        head("Dress him up"),
        add("Ring", "Red", "A ring makes a good scarf."),
        size(24, 24, 6),
        pos(0, 0, 55, "The scarf wraps round his neck."),
        add("Cylinder", "Black", "This is the brim: the flat part of the hat."),
        size(26, 26, 2),
        pos(0, 0, 73),
        add("Cylinder", "Black", "This is the top of the hat."),
        size(17, 17, 15),
        pos(0, 0, 74, "Very smart."),
        head("Give him a face"),
        add("Sphere", "Orange", "This is his nose."),
        size(5, 5, 5),
        pos(0, -11, 63, "A minus number in Front / back moves a shape towards the front."),
        add("Sphere", "Black", "This is his first eye."),
        size(3, 3, 3),
        pos(-4, -9.5, 68),
        dup("You get a copy with the same size and colour. It is hiding in the hat, but it is selected, so you can move it."),
        pos(4, -9.5, 68, "Now he can see you."),
        head("Add the buttons"),
        dup("Copy the eye again. This one will be a button."),
        pos(0, -14.5, 48),
        dup(),
        pos(0, -15, 42),
        head("Join everything"),
        group_all("The shapes are now one design. You can move it without losing his nose."),
        look("Your snowman is ready."),
    ],
    "test": "Turn the view and look at him from every side. Hold the right mouse button and drag, or drag an empty part with one finger.",
    "wrong": [("A ball is beside the snowman.", "Press **Undo** until it is loose. Then type 0 in Left / right and Front / back."),
              ("The nose or eyes are missing.", "They are inside the head. Check the minus sign in Front / back.")],
    "play": ("Make it yours: Snow family", "Press your snowman and press **Duplicate**. Tick **Keep the proportions** and type `25` for Width. Drag the small one away from the big one, and untick the box. Can you make a family of four?"),
    "next": ["Change the scarf and the hat to your favourite colours.", "Swap the nose for a carrot. Delete the orange ball. Add an orange **Cone**, 5 wide, 5 deep and 12 high. Turn it by `90` in the **X (red)** box and put it at 0, -14, 63.", "Give him arms made from two long, thin brown cylinders."],
}

CAR = {
    "slug": "racing-car", "title": "Speedy Racing Car", "kind": "Turned shapes", "minutes": 15, "colour": "#7a3e9d",
    "summary": "Build a low, fast racing car with round edges, four wheels, bright lights and a big rear wing.",
    "description": "Free 3D design project for beginners: build a racing car with rounded edges and turned wheels. {n} short steps with real screenshots.",
    "alt": "A red 3D racing car with a blue cabin, four black wheels, two yellow headlights and a yellow rear wing.",
    "learn": [("Round off sharp edges", "Project: Name Key Ring", "name-key-ring"), ("Turn a shape by 90 degrees", "Lean It Back", "lean-it-back"),
              ("Use one shape four times", "Build the Back", "build-the-back")],
    "steps": [
        head("Build the body", "The car is long from left to right. The front is on the left."),
        add("Box", "Red"),
        size(70, 30, 12, ENTER),
        setting("Rounded edges (mm)", 3, "Fast cars do not have sharp corners."),
        pos(0, 0, 5, "The body floats 5 above the plate. The wheels will hold it up."),
        add("Box", "Blue", "This is the cabin, where the driver sits."),
        size(28, 24, 14),
        setting("Rounded edges (mm)", 4),
        pos(4, 0, 15, "The top of the body is at 17, so the cabin sinks 2 into it."),
        head("Add four wheels", "A new cylinder lies flat, like a coin on a table. A wheel must stand up, so you will turn it."),
        add("Cylinder", "Black"),
        size(18, 18, 8),
        turn("X", 90, "90 degrees is a quarter turn. The cylinder now stands on its edge."),
        pos(22, -16, 0, "Turn first, then type the position. A shape can move up or down when it turns."),
        dup("The copy is turned too."),
        pos(22, 16, 0, "This wheel is on the far side."),
        dup(),
        pos(-22, 16, 0),
        dup(),
        pos(-22, -16, 0, "Four wheels. It could roll away!"),
        head("Switch on the lights"),
        add("Sphere", "Yellow", "A ball that is half inside the car looks like a headlight."),
        size(6, 6, 6),
        pos(-34, -9, 9),
        dup(),
        pos(-34, 9, 9),
        head("Fit the rear wing", "A wing pushes a racing car down onto the road, so it does not slide in the corners."),
        add("Box", "Black", "This part holds the wing up."),
        size(4, 20, 12),
        pos(31, 0, 15),
        add("Box", "Yellow", "This is the wing."),
        size(10, 34, 3),
        pos(31, 0, 25),
        head("Join everything"),
        group_all("Body, wheels and wing are now one car."),
        look("Ready, steady, go!"),
    ],
    "test": "In the **View** list, choose **Front**. The wheels should touch the plate. Then choose **Corner** to go back.",
    "wrong": [("A wheel lies flat.", "Its Turn is still 0. Press **Undo** until it is loose. Then type 90 in the X (red) box."),
              ("A wheel is too high or too low.", "Type 0 in Above base after you turn it.")],
    "play": ("Make it yours: Race team", "Every team has its own colours. Press the car and press **Ungroup**. Click an empty part of the view. Then press each part and choose a new colour. Then make a second car for your biggest rival."),
    "next": ["Make the two wheels under the wing bigger: type `22` for Width and Depth, and `0` for Above base.", "Stretch the body to `90` for a very long car. Then move the lights and the wheels to match.", "Add a number to the roof with **Text**."],
}

CASTLE = {
    "slug": "castle", "title": "Mighty Castle", "kind": "Holes", "minutes": 20, "colour": "#a8481c",
    "summary": "Cut a gate and battlements out of a solid block, then guard your castle with four pointed towers.",
    "description": "Free 3D design project for beginners: build a castle and cut holes for its gate and walls. {n} short steps with real screenshots.",
    "alt": "A 3D castle with brown walls, notches along the top, a round-topped gate and four white towers with pointed blue roofs.",
    "learn": [("Cut shapes with a hole", "Cut a Window", "cut-a-window"), ("Make a hollow shape with a floor", "Project: Pencil Pot", "pencil-pot"),
              ("Group a few shapes and copy the group", "Cut a Window", "cut-a-window")],
    "steps": [
        head("Start with a solid block"),
        add("Box", "Brown"),
        size(60, 60, 25, ENTER),
        head("Hollow it out", "A hole is a shape that cuts. It looks grey and see-through until you group it."),
        add("Box"),
        size(46, 46, 25, "It is 14 smaller than the block, so each wall will be 7 thick."),
        pos(0, 0, 4, "The hole starts 4 above the plate, so the castle has a floor."),
        hole("The box turns grey. It has not cut anything yet."),
        head("Cut the gate"),
        add("Cylinder", None, "A cylinder on its side makes a gate with a round top."),
        size(18, 36, 20),
        turn("X", 90, "The cylinder now points at the front wall."),
        pos(0, -30, -18, "Half of it is under the plate, so only the round top cuts the wall."),
        hole(),
        head("Cut the battlements", "Battlements are the gaps along the top of a castle wall. One long hole cuts the front wall and the back wall together."),
        add("Box"),
        size(8, 70, 6),
        pos(-9, 0, 20),
        hole(),
        dup("A copy of a hole is a hole too."),
        pos(9, 0, 20),
        dup("Now cut the side walls."),
        turn("Z", 90, "The long hole now goes from left to right."),
        pos(0, -9, 20),
        dup(),
        pos(0, 9, 20),
        group_all("All the holes are cut at once. Now it looks like a castle!"),
        head("Build one tower"),
        add("Cylinder", "White"),
        size(18, 18, 36),
        pos(-30, -30, 0),
        add("Cone", "Blue", "This is the roof."),
        size(24, 24, 20),
        pos(-30, -30, 35),
        join("Cylinder", note="The cone is still selected, so you only need to add the cylinder. The tower is now one shape."),
        head("Copy the tower"),
        dup("The whole tower is copied, with its roof."),
        pos(30, -30, 0),
        dup(),
        pos(30, 30, 0),
        dup(),
        pos(-30, 30, 0, "Four towers. Nobody can get in without a ticket."),
        head("Join everything"),
        group_all("The towers and the walls are now one castle."),
        look("Your castle is ready."),
    ],
    "test": "In the **View** list, choose **Top**. You should see the floor inside the walls and a tower on each corner. Then choose **Corner** to go back.",
    "wrong": [("The gate or a gap is not cut.", "That shape was not a hole when you grouped. Press **Undo** until it is loose. Then press **Make hole** and group again."),
              ("The castle has no floor.", "Type 4 in Above base for the big hole.")],
    "play": ("Make it yours: Siege!", "Attackers are coming! Add a wall in front of the gate: 30 wide, 4 deep and 12 high. Then design a machine that could knock it down, such as a ram on four wheels."),
    "next": ["Put a tall tower in the middle of the castle.", "Cut a small window in a tower with a thin box hole.", "Type `6` in the **Sides** box of a tower and its roof to give them six sides."],
}

ROCKET = {
    "slug": "space-rocket", "title": "Space Rocket", "kind": "Shape settings", "minutes": 20, "colour": "#4a4aa8",
    "summary": "Build a rocket with a pointed nose, an engine, four sharp fins and round windows for the crew.",
    "description": "Free 3D design project for beginners: build a space rocket with cones, fins and windows. {n} short steps with real screenshots.",
    "alt": "A white 3D space rocket with a red nose cone, a red stripe, four blue fins, a black engine and two round windows with yellow frames.",
    "learn": [("Change a shape with its own settings", "Meet the 3D CAD Designer", "meet-the-designer"), ("Turn a copy to make a cross", "Lean It Back", "lean-it-back"),
              ("Build a part from two shapes and use it twice", "Cut a Window", "cut-a-window")],
    "steps": [
        head("Build the body"),
        add("Cylinder", "White"),
        size(24, 24, 50, ENTER),
        pos(0, 0, 10, "It floats, because the engine goes underneath."),
        add("Cone", "Red", "This is the nose. A point cuts through the air."),
        size(24, 24, 26),
        pos(0, 0, 59),
        add("Cylinder", "Red", "This is a stripe round the body."),
        size(26, 26, 4),
        pos(0, 0, 56, "It covers the join. It is a little wider than the body, so it sticks out all the way round."),
        head("Add the engine", "A cone does not need a point. Its settings can give it a flat top."),
        add("Cone", "Black"),
        size(20, 20, 12),
        setting("Width of the top (%)", 60, "The top is now 60% as wide as the bottom."),
        pos(0, 0, 0),
        head("Fit the fins", "A very thin pyramid makes two fins at once. The middle part is hidden inside the rocket."),
        add("Pyramid", "Blue"),
        size(60, 4, 36),
        pos(0, 0, 0),
        dup(),
        turn("Z", 90, "Z turns a shape like a door. The copy now crosses the first one."),
        pos(0, 0, 0, "Four fins, and the rocket can stand up."),
        head("Make a window"),
        add("Ring", "Yellow", "This is the window frame."),
        size(13, 13, 4),
        setting("Ring thickness (mm)", 2, "A smaller number makes a thinner ring with a bigger gap."),
        turn("X", 90, "The ring stands up and faces the front."),
        pos(0, -12, 38),
        add("Half ball", "Blue", "This is the glass."),
        size(9, 9, 4),
        turn("X", 90, "The round side now points to the front."),
        pos(0, -12.5, 40),
        join("Ring", note="The half ball is still selected, so you only need to add the ring. Scroll down the list to find it."),
        dup("The whole window is copied."),
        pos(0, -12.5, 22, "Two windows. Everyone gets a view."),
        head("Join everything"),
        group_all("Nothing can fall off in space."),
        look("3, 2, 1, lift-off!"),
    ],
    "test": "In the **View** list, choose **Front**. The two windows should be one above the other, with a fin on each side. Then choose **Corner** to go back.",
    "wrong": [("The windows are inside the rocket.", "Check the minus sign in Front / back."),
              ("There are only two fins.", "The copy was not turned. Type 90 in the Z (blue) box.")],
    "play": ("Make it yours: Mission badge", "Give your rocket a name and a mission. Add the first letter of its name to the body with **Text**. Then show a friend and ask them to guess where it is going."),
    "next": ["Add two boosters: thin cylinders with half balls on top.", "Type `3` in the **Sides** box of the nose for a very strange spaceship.", "Put the rocket on a round launch pad, 80 wide and 4 high."],
}

TROPHY = {
    "slug": "winners-trophy", "title": "Winner’s Trophy", "kind": "Everything together", "minutes": 20, "colour": "#3b6b2a",
    "summary": "Make a golden cup with two handles, a star and raised letters. Then award it to somebody who deserves it.",
    "description": "Free 3D design project for beginners: build a trophy cup with handles, a star and letters. {n} short steps with real screenshots.",
    "alt": "A yellow 3D trophy cup with two handles and a red star. It stands on a black base with the word WINNER in raised white letters.",
    "learn": [("Turn a shape upside down with Flip", "Lean It Back", "lean-it-back"), ("Hollow out a round cup", "Project: Pencil Pot", "pencil-pot"),
              ("Add raised letters", "Add Your Name", "add-your-name")],
    "steps": [
        head("Build the base and the stem"),
        add("Box", "Black"),
        size(46, 46, 14, ENTER),
        setting("Rounded edges (mm)", 2),
        add("Cone", "Yellow", "This is the stem. It holds the cup."),
        size(22, 22, 18),
        setting("Width of the top (%)", 50),
        pos(0, 0, 13),
        head("Make the cup", "A cup is half a ball, upside down."),
        add("Half ball", "Yellow"),
        size(44, 44, 30),
        flip("Up / down", "The flat side is now at the top."),
        pos(0, 0, 30),
        dup("The copy will hollow out the cup."),
        size(38, 38, 28, "It is 6 smaller, so the sides of the cup will be 3 thick."),
        pos(0, 0, 33),
        hole("It cuts the cup when you group everything at the end."),
        head("Add two handles"),
        add("Ring", "Yellow"),
        size(24, 24, 5),
        setting("Ring thickness (mm)", 5, "You need a gap that is big enough for fingers."),
        turn("X", 90),
        pos(-21, 0, 35, "Half of the ring is inside the cup. The hole will cut that part away."),
        dup(),
        pos(21, 0, 35),
        head("Add a star"),
        add("Star", "Red"),
        size(16, 16, 4),
        turn("X", 90),
        pos(0, -20, 40),
        head("Write on the base"),
        add("Text", "White"),
        text("WINNER"),
        letter_height(7, "The letters get narrower too, so the word fits on the base."),
        thickness(2, "This is how far the letters will stick out."),
        turn("X", 90, "The letters stand up and face the front."),
        pos(0, -23.5, 3.5, "The letters sink a little way into the base, so they are joined."),
        head("Cut and join everything"),
        group_all("The cup is hollow, and the handles stop at its sides."),
        look("And the winner is... you!"),
    ],
    "test": "Turn the view and look down into the cup. It should be empty, with no pieces of handle inside.",
    "wrong": [("The cup is solid.", "The second half ball is not a hole. Press **Undo** until it is loose. Then press **Make hole** and group again."),
              ("The letters lie flat or are missing.", "Type 90 in the X (red) Turn box. Then check the minus sign in Front / back.")],
    "play": ("Make it yours: Silly awards", "Give the trophy to somebody you know. Press **Ungroup**, click an empty part of the view and press the word WINNER. Change it to BEST DAD, TOP CHEF or NO. 1 CAT, with Letter height `6`. Then group everything again."),
    "next": ["Swap the star for a **Heart**.", "Make a bronze trophy: paint the stem, the cup and the handles brown.", "Type `6` in the **Sides** box of the stem to give it six sides."],
}

def number_steps(projects):
    for p in projects:
        n = 0
        for s in p["steps"]:
            if s["do"] != "head":
                n += 1
                s["n"] = n
        p["count"] = n
        p["description"] = p["description"].format(n=n)
    return projects


PROJECTS = number_steps([SNOWMAN, CAR, CASTLE, ROCKET, TROPHY])
