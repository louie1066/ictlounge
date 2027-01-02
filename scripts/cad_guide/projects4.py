"""The five projects of the guide "Design Your Own Product" (Advanced). The help gets smaller: projects 1 and 2 have full steps, project 3
has part steps, project 4 a plan and a drawing, project 5 a checklist. A "goal" is a step that the reader works out alone: its actions are
still done in the tool by shots.py, so its picture and the shape table are right. All sizes are in mm. Use it with:
  shots.py SHOTS --guide=4   then   motion4.py SHOTS (fits and moving parts)   and   build.py SHOTS --guide=4"""
from contextlib import contextmanager

import bench
import projects3 as P3
import worksheets4
from bench import AXES      # noqa: F401  (used by shots.py as P.AXES)
from projects import COURSE, TOOL

BASIC, MIDDLE, WORKING = P3.BASIC, P3.MIDDLE, "five-working-3d-models.html"
CAD, TOP, IN, ROUND, SIDES = P3.CAD, P3.TOP, P3.IN, "Rounded edges (mm)", "Points"
SHEETS_PAGE = "design-your-own-product-worksheets.html"
SHEETS_PDF = "files/guides/Design_Your_Own_Product_Worksheets.pdf"
DRAWINGS = "drawings4"
COVER = "desk-tray-set"


class Bench(bench.Bench):
    def ungroup(self, parts, note=""):
        """parts: [(key, name)] of the shapes that come out of the selected group."""
        self.step("ungroup", note)
        self.shapes = [s for s in self.shapes if s["key"] != self.now] + [{"key": k, "name": n, "hole": False} for k, n in parts]
        self.now = None

    def delete(self, key):
        self.step("delete", picked=None if self.now == key else self.where(key))
        self.shapes = [s for s in self.shapes if s["key"] != key]
        self.now = None

    @contextmanager
    def goal(self, text, note="", **more):
        start = len(self.steps)
        yield
        inside, self.steps[start:] = self.steps[start:], []
        self.step("goal", note, text=text, steps=inside, **more)


def words(s):
    if s["do"] == "goal":
        return s["text"]
    if s["do"] == "ungroup":
        return "Press **Ungroup**."
    return bench.words(s)


# ---------- 1. Drawer Divider ----------
b = Bench()
b.head("Make the long wall", "The long wall goes from the left side of the drawer to the right side. Everything lies flat on the plate for now. This is also the best way to print it.")
b.part("wall", "Box", (199, 40, 3), (0, 60, 0), "Blue", note="Width is your A minus 1. Depth is your C minus 10, because the wall is 40 high when it stands up. The wall is 3 thick.", what="Long wall")
b.part("f1", "Box", (3, 40, 15), (-98, 60, 0), "Blue", note="A foot at each end stops the wall from falling over. Half of 199 is 99.5, and half of the foot is 1.5: 99.5 - 1.5 = 98.", what="Foot")
b.again("f2", at=(98, 60, 0), what="Foot")
b.head("Add the channels", "Two ribs make a channel that holds the end of a short wall. The short wall is 3 thick and slides down into the channel, so the gap is 0.4 on each side: 3 + 0.4 + 0.4 = 3.8.")
b.part("r1", "Box", (3, 40, 9), (-21.4, 60, 0), "Blue", note="The first short wall will be at -18. The middle of a rib is half a channel and half a rib away: 1.9 + 1.5 = 3.4. So this rib is at -18 - 3.4 = -21.4.", what="Rib")
b.again("r2", at=(-14.6, 60, 0), note="The other side of the channel: -18 + 3.4 = -14.6.", what="Rib")
b.again("r3", at=(41.6, 60, 0), note="The second short wall will be at 45: 45 - 3.4 = 41.6.", what="Rib")
b.again("r4", at=(48.4, 60, 0), note="45 + 3.4 = 48.4.", what="Rib")
b.fuse("LONG", note="This is the long wall. The ribs stick out by 6, because 3 of their 9 is inside the wall.")
b.head("Make the short walls")
b.part("cross", "Box", (106, 40, 3), (0, 10, 0), "Orange", note="Width is B - D - 3 - 1 = 160 - 50 - 3 - 1 = 106. The 3 is the long wall, and the 1 leaves a gap of 0.5 at each end.", what="Short wall")
b.part("cf", "Box", (3, 40, 15), (-51.5, 10, 0), "Orange", note="This foot will lie against the front of the drawer. Half of 106 is 53, and 53 - 1.5 = 51.5.", what="Foot")
b.fuse("S1", ["cross", "cf"])
b.again("S2", at=(0, -40, 0), note="Both short walls are the same, so one copy is enough.", what="Second short wall")
b.look("These are the three parts. Press **Save** now and keep this file. The parts are laid out ready to print.")
b.head("Stand the walls up", "Now put the parts in the places that you planned. The middle of the drawer is at 0, so its left side is at -100, its front is at -80 and its back is at 80.")
b.place("LONG", turn={"X": 90}, at=(0, 22.5, 3.2), note="The back strip is 50 deep: 80 - 50 = 30. So the wall goes from 27 to 30. Its feet reach 15 forward, and the middle of 15 and 30 is 22.5. The floor of the drawer will be 3 thick, and 0.2 more keeps the wall separate from it in the test.")
b.place("S1", turn={"X": 90, "Z": 90}, at=(-12, -26.5, 3.2), note="The wall is at -18. Its foot sticks out to the right, so the middle of the whole part is 6 further: -18 + 6 = -12.")
b.place("S2", turn={"X": 90, "Z": 90}, at=(51, -26.5, 3.2), note="45 + 6 = 51.")
b.head("Build a stand-in for the drawer", "A stand-in is a simple model of a real object. It has the right sizes and nothing else. You will use this trick in every project, because it shows mistakes before you print.")
b.part("outer", "Box", (206, 166, 53), (0, 0, 0), "White", note="The inside is 200 × 160 × 50. Walls and a floor of 3 make it 206 × 166 × 53.", what="Stand-in for the drawer")
b.part("inner", "Box", (200, 160, 60), (0, 0, 3), hole=True, note="This is the space that you measured. It is higher than the drawer, so the top is open.", what="Inside of the drawer")
b.fuse("DRAWER", ["outer", "inner"])
b.view("Top", "Look for the thin gap at the ends of every wall. Is each space big enough for the things that you want to keep in it?", zoom=0.9)
b.look("Your divider fits the drawer.")
DRAWER = {
    "slug": "drawer-divider", "title": "Drawer Divider", "kind": "Measure a real space", "minutes": 30, "colour": "#1f5fa8", "bench": b, "pieces": 4, "end": "Top", "zoom": 0.8,
    "help": "Full steps", "drawing": ("drawing-drawer", "The example drawer from above, with the four sizes that you measure and choose. C is the height, so you cannot see it from here. All sizes are in mm."),
    "drawing_alt": "A plan of a drawer from above. A is the inside width, 200. B is the inside depth, 160. D is the depth of the back strip, 50. A long wall runs from left to right, and two short walls divide the front into three spaces.",
    "summary": "Measure your own drawer, work out every size in a table, and design three walls that slot together inside it.",
    "description": "Free advanced 3D design project: measure a drawer, fill in a size table and design a divider that fits. {n} steps with real screenshots.",
    "alt": "A 3D drawer divider in a white drawer. A blue wall runs from side to side, and two orange walls divide the front into three spaces.",
    "learn": ["Measure a real space and decide which number to use", "Turn measurements into model sizes with a size table", "Check a design with a stand-in for the real object"],
    "tools": "Box, Duplicate, Group, Turn, Make hole, View list",
    "parts": [["Long wall", "199 × 40, 3 thick", "Two feet 15 long, two channels 3.8 wide"], ["Short wall (2)", "106 × 40, 3 thick", "One foot 15 long"], ["Drawer (stand-in)", "206 × 166 × 53", "Inside 200 × 160 × 50. Do not print it"]],
    "before": [("h2", "Measure first"),
               ("ul", ["Empty the drawer. Measure the inside **width** at the back, in the middle and at the front. Drawers are often not quite straight.",
                       "Measure the inside **depth** and the inside **height** in three places too.",
                       "Write all the numbers in the [size table](" + SHEETS_PAGE + "). For a space that a part goes **into**, use the **smallest** number.",
                       "Measure the things that you want to keep in the drawer. In the example, sticky notes are 76 wide, so the left space must be wider than 76."]),
               ("table", ["Size", "How to get it", "Example", "Yours"],
                [["A: inside width", "Smallest of three measurements", "200", ""], ["B: inside depth", "Smallest of three measurements", "160", ""], ["C: inside height", "Smallest of three measurements", "50", ""],
                 ["D: depth of the back strip", "You choose", "50", ""], ["Length of the long wall", "A - 1", "199", ""], ["Height of all walls", "C - 10", "40", ""], ["Length of a short wall", "B - D - 3 - 1", "106", ""],
                 ["Places of the short walls", "You choose, measured from the middle", "-18 and 45", ""]]),
               ("tip", "**Use the example or your own sizes?** You can do both. Build the example first and then change the numbers, or type your own numbers from the start. Your picture will look a little different. Is a wall longer than the plate of your printer? Then divide the drawer the other way round, or make a divider for only a part of it.")],
    "plan": ["Make all parts lying flat, with feet and ribs that point up. They then print without supports. Supports are extra plastic that holds up parts that hang in the air.", "Use the same wall height and thickness everywhere.", "Stand the walls up in the places that you planned.", "Build a stand-in for the drawer and check the gaps."],
    "test": ["In the **View** list, choose **Top**. All the walls should be inside the drawer, and no wall should touch a side.",
             "The left space is 77 wide between the left foot of the long wall and the first short wall, so a 76 mm block of sticky notes fits. Keep it near the front, because the rib makes the space a little narrower at the back. Do the same check with your own things."],
    "print": "Open the file that you saved before you stood the walls up. The drawer is not in it, and all the parts lie flat.",
    "wrong": [("The message says fewer than 4 pieces.", "Two parts touch. Check the ends of the walls first. Then check that the two ribs of each channel are 6.8 apart, from middle to middle."),
              ("A short wall points the wrong way.", "Its foot must lie against the front of the drawer. Check both Turn boxes: X is 90 and Z is 90."),
              ("The printed wall is too long for the drawer.", "You may have used the largest number. Measure again and use the smallest one.")],
    "play": ("Challenge: Make it change with you", "Add a third channel to the long wall, so you can move a short wall when you need a bigger space. Where should it be to hold your longest object?"),
}

# ---------- 2. Remote Control Stand ----------
b = Bench()
b.head("Build a stand-in for the remote control", "This time the real object comes first. You design the stand round it.")
b.part("remote", "Box", (44, 18, 150), (0, 0, 23), "Black", sets={ROUND: 6}, note="Use your own four numbers here. It floats at 23, because the floor of the stand will be under it.", what="Stand-in for the remote")
b.head("Make the pocket and the body", "The remote must go in and out easily, so the pocket is 1 bigger on every side. Look at the drawing: when a shape grows by 1, its round edges grow by 1 as well. Only then is the gap the same all the way round.")
b.again("pocket", sets={ROUND: 7}, size=(46, 20, 152), at=(0, 0, 22), hole=True, note="Each size is 2 bigger: 1 for each side. It starts at 22, which is 1 lower. The edges go from 6 to 7.", what="Pocket")
b.part("body", "Box", (56, 30, 64), (0, 0, 0), "Teal", sets={ROUND: 12}, note="The wall is 5 thick, so the body is 46 + 5 + 5 = 56 wide and 20 + 5 + 5 = 30 deep. Its edges are 7 + 5 = 12. The height is a little less than half of the remote.", what="Body")
b.part("window", "Box", (28, 16, 60), (0, -15, 38), hole=True, sets={ROUND: 6}, note="This window in the front wall lets you reach the lower buttons.", what="Window")
b.fuse("S", ["pocket", "body", "window"], note="The remote must stay a separate shape. Do not put it in this group.")
b.head("Lean it back", "Turning two parts by the same amount and keeping them in line is hard. Group them, turn them once, and ungroup them.")
b.fuse("T", note="This group is only for the turn.")
b.place("T", turn={"X": -15}, at=(0, 10, -16), note="Minus 15 degrees leans it to the back. It is now 16 below the base on purpose. You will cut that part off.")
b.ungroup([("S", "Group"), ("remote", "Box")], note="The stand and the remote are two shapes again, and both are turned by the same amount.")
b.head("Make a flat bottom and a foot")
b.part("knife", "Box", (120, 120, 40), (0, 0, -40), hole=True, note="This hole is a big knife. Its top is exactly at 0, so it cuts away everything under the base.", what="Knife")
b.part("foot", "Cylinder", (80, 80, 4), (0, 0, 0), "Teal", note="The remote leans back, so its weight is not above the body. Without a foot, the stand falls over.", what="Foot")
b.fuse("STAND", ["S", "knife", "foot"])
b.view("Right", "The remote should lean back in the pocket, with the same gap in front of it and behind it.", zoom=0.9)
b.look("Your stand is ready.")
REMOTE = {
    "slug": "remote-control-stand", "title": "Remote Control Stand", "kind": "Design round an object", "minutes": 30, "colour": "#0b6570", "bench": b, "pieces": 2, "end": "Right",
    "help": "Full steps", "drawing": ("drawing-remote", "The remote, the pocket and the body from above, before they lean back. R is the size of the round edges. All sizes are in mm."),
    "drawing_alt": "Three rounded rectangles inside each other. The remote is 44 by 18 with edges of 6, the pocket is 46 by 20 with edges of 7, and the body is 56 by 30 with edges of 12.",
    "summary": "Design a stand for your own remote control, with a pocket that follows its round edges and a foot that stops it from falling over.",
    "description": "Free advanced 3D design project: design a stand round a remote control with curved edges. {n} steps with real screenshots.",
    "alt": "A black 3D remote control that leans back in a teal stand. The stand has round edges, a window in the front and a round foot.",
    "learn": ["Design a part round an object with curved edges", "Keep a gap equal all the way round", "Turn two parts together, and check that a design will not fall over"],
    "tools": "Box, Rounded edges, Cylinder, Duplicate, Make hole, Group, Ungroup, Turn, View list",
    "parts": [["Stand", "80 across, about 47 high", "Pocket 46 × 20, walls 5 thick, leans back 15 degrees"], ["Remote (stand-in)", "44 × 18 × 150", "Round edges of 6. Do not print it"]],
    "before": [("h2", "Measure first"),
               ("ul", ["Measure the width, thickness and length of your remote at its **widest** places. An object that goes into your part needs the **largest** number.",
                       "Now measure the round edges. Hold one end of the remote on paper and draw round it. Draw two straight lines along the sides until they meet in a corner. Measure from that corner to the place where the curve starts. In the example, this is 6.",
                       "Write the numbers in the [size table](" + SHEETS_PAGE + ")."]),
               ("table", ["Size", "How to get it", "Example", "Yours"],
                [["Remote: width, thickness, length", "Largest of three measurements", "44, 18, 150", ""], ["Remote: round edges", "From your drawing on paper", "6", ""], ["Pocket: width, thickness, length", "Remote + 2", "46, 20, 152", ""],
                 ["Pocket: round edges", "Remote + 1", "7", ""], ["Body: width and depth", "Pocket + 10", "56 and 30", ""], ["Body: round edges", "Pocket + 5", "12", ""]])],
    "plan": ["Build the stand-in first. The pocket is a bigger copy of it.", "Build everything upright, because straight shapes are easy to measure.", "Lean the stand and the remote back together.", "Cut the bottom flat and add a foot."],
    "test": ["**Will it fall over?** Press the remote (**Box**) and read its number in **Front / back**. In the example it is about 13. This is the middle of the remote. The foot goes from -40 to 40, so the middle is well above the foot, and the stand is safe.",
             "With your own sizes, the middle of the remote should be at least 15 inside the edge of the foot. If it is not, make the foot bigger or lean the stand back less."],
    "print": "Press **Save** first, so you keep the design with the remote in it. Then press the remote, press **Delete** and export only the stand. The bottom is flat and the walls lean by only 15 degrees, so it needs no supports.",
    "wrong": [("The message says 1 piece.", "The remote touches the pocket. Check that the pocket is 2 bigger in all three sizes and starts 1 lower than the remote."),
              ("The body has a hole in the bottom.", "It is too low, so the knife cuts into the pocket. Press **Undo** until the group is back. Then type a higher number in Above base, such as `-14`."),
              ("The gap is wide at the sides and narrow at the corners.", "Check the round edges: 6, 7 and 12 in the example.")],
    "play": ("Challenge: Two in one", "Many homes have more than one remote. Design a stand for two of them, side by side. How wide must the wall between the two pockets be? Does the foot still work?"),
}

# ---------- 3. Replacement Knob ----------
b = Bench()
X1, X2 = -30, 25
b.head("Full steps: a stand-in for the shaft", "The shaft is the small metal rod that the knob sits on. This one has one flat side, so the knob cannot slip round. It is called a D-shaft, because its end looks like the letter D.")
b.part("rod", "Cylinder", (6, 6, 12), (X1, 0, 3), "White", note="The example shaft is 6 across and sticks out 12.", what="Shaft")
b.part("flat", "Box", (10, 5, 20), (X1, 4, 3), hole=True, note="Across the flat side, the shaft is only 4.5. The middle is 3 from the round side, so the flat side is 4.5 - 3 = 1.5 behind the middle. The box is 5 deep, so its middle is at 1.5 + 2.5 = 4.", what="Flat side")
b.fuse("SHAFT", note="Look at the end of the rod. It has the shape of a D.")
b.part("panel", "Box", (50, 50, 3), (X1, 0, 0), "White", what="Front panel")
b.fuse("PANEL", ["SHAFT", "panel"])
b.head("Your turn: the cutter for the hole", "The steps are shorter now. You get the sizes and a picture of the result. You have used all these buttons before. Stuck? The table Check your shapes has every number.")
with b.goal(f"Build a second D at Left / right `{X2}`. It is the hole for the shaft, so it has a gap of 0.2 on each side. The rod is at Front / back `0`. It is `6.4` across and `12.6` high and starts at `-1`. For the flat side, add a box `10` wide, `5` deep and `20` high that starts at `-3`. Work out its Front / back place and press **Make hole**. Then group it with the rod and press **Make hole** again.",
            "The flat side moves 0.2 further from the middle: 1.5 + 0.2 = 1.7. The box is 5 deep, so its middle is at 1.7 + 2.5 = 4.2.", zoom=0.75):
    b.part("rod2", "Cylinder", (6.4, 6.4, 12.6), (X2, 0, -1), what="Hole for the shaft")
    b.part("flat2", "Box", (10, 5, 20), (X2, 4.2, -3), hole=True, what="Flat side of the hole")
    b.fuse("D", ["rod2", "flat2"], hole=True)
b.head("Your turn: the knob")
with b.goal(f"Add a **Star** for the grip, `30` across and `18` high, with `24` points and an inner size of `92`. Add a **Cone** for the skirt, `36` across and `6` high, and set **Width of the top** to `85`%. Both are at Left / right `{X2}` and Front / back `0`, and they stand on the base.",
            "The hole ends at 11.6 above the base. The knob is 18 high, so 6.4 of solid material is left above the hole.", zoom=0.75):
    b.part("grip", "Star", (30, 30, 18), (X2, 0, 0), "Navy", sets={SIDES: 24, IN: 92}, what="Grip")
    b.part("skirt", "Cone", (36, 36, 6), (X2, 0, 0), "Navy", sets={TOP: 85}, what="Skirt")
with b.goal(f"Add a pointer at Left / right `{X2}`: a red **Box**, `3` wide, `12` deep and `2` high. Put it on top of the knob, above the flat side of the hole. It should sink 1 into the knob.",
            "The flat side is at the back, so the pointer goes to the back too: Front / back 8. The knob is 18 high, so Above base is 17.", zoom=0.75):
    b.part("pointer", "Box", (3, 12, 2), (X2, 8, 17), "Red", what="Pointer")
with b.goal("Group the grip, the skirt, the pointer and the cutter. Leave the panel out of the group.", "From above nothing changes, because the hole is under the knob.", zoom=0.75):
    b.fuse("KNOB", ["D", "grip", "skirt", "pointer"])
b.look("These are the two parts. Press **Save** now and keep this file.")
b.view("Below", "Look for the D in the bottom of the knob.", focus="KNOB")
b.head("Your turn: put it together")
with b.goal("Put the knob on the shaft. Leave a gap of 1 between the knob and the panel, so that the knob does not rub.", f"The panel is 3 thick: 3 + 1 = 4. So the position is {X1}, 0, 4.", zoom=0.85):
    b.place("KNOB", at=(X1, 0, 4))
KNOB = {
    "slug": "replacement-knob", "title": "Replacement Knob", "kind": "Copy a small, exact shape", "minutes": 35, "colour": "#7a3e9d", "bench": b, "pieces": 2, "end": "Right",
    "help": "Part steps: full steps for the shaft, then only sizes and pictures", "drawing": ("drawing-knob", "The end of the shaft and the hole in the knob. The gap is 0.2 on each side. All sizes are in mm."),
    "drawing_alt": "Two D shapes. The shaft is 6 across and 4.5 from its flat side to the other side. The hole is 6.4 across and 4.9 from its flat side to the other side.",
    "summary": "Repair something instead of throwing it away. Copy the size of a shaft with one flat side and design a new knob for it.",
    "description": "Free advanced 3D design project: measure a D-shaped shaft and design a replacement knob. {n} steps, some without full help.",
    "alt": "A navy blue 3D knob with a grooved grip, a wide skirt and a red pointer. It sits on a white panel.",
    "learn": ["Measure a D-shaft and copy it with a small gap", "Use a hole that has a hole in it as a cutter", "Work from sizes and pictures, without every button press"],
    "tools": "Cylinder, Box, Star, Cone, Make hole, Group, View list",
    "parts": [["Knob", "36 across, 19 high", "D hole 6.4 across, 4.9 over the flat side, 11.6 deep"], ["Panel and shaft (stand-in)", "50 × 50 × 15", "Shaft 6 across, 4.5 over the flat side, 12 long. Do not print it"]],
    "warn": "**Be careful.** Only make knobs for low-power things that stay cool, such as a battery radio or a toy. Switch the device off and take out the batteries before you pull off a knob. Do not make a knob for an oven, a cooker, a heater or anything with gas. PLA, a common printing plastic, goes soft at about 60 °C, and a wrong knob can be dangerous.",
    "before": [("h2", "Measure first"),
               ("ul", ["Pull off the old knob, or look at the bare shaft. Use a calliper if you can. A ruler is not exact enough for a shaft.",
                       "Measure the shaft **across the round part** and then **over the flat side**. Measure how far it sticks out.",
                       "Turn the shaft to its off position. Write down which way the flat side points. The pointer of your knob depends on it."]),
               ("table", ["Size", "How to get it", "Example", "Yours"],
                [["Shaft: across", "Largest of three measurements", "6", ""], ["Shaft: over the flat side", "Largest of three measurements", "4.5", ""], ["Shaft: how far it sticks out", "Largest of three measurements", "12", ""],
                 ["Hole: across", "Shaft + 0.4", "6.4", ""], ["Hole: over the flat side", "Shaft + 0.4", "4.9", ""], ["Hole: depth", "How far the shaft sticks out - 1 (gap above the panel) + 0.6 (space above the shaft)", "11.6", ""]])],
    "plan": ["Build the shaft with the panel behind it.", "Build the same D again, a little bigger, and use it as a cutter.", "Build the knob round the cutter.", "Test the knob on the shaft."],
    "test": ["Press the knob and type `10` in the **Z (blue)** Turn box. Press **Export STL**. The message says 1 piece, because the flat sides now push into each other. This is good: a real knob turns the shaft and does not slip. Press **Undo** to go back."],
    "print": "Press **Open** and choose the file that you saved. Delete the panel. The knob prints as it stands, and the small hole in its bottom needs no supports. Print it once and try it. Then change the hole by 0.1 at a time.",
    "wrong": [("The message says 1 piece before you turn the knob.", "The knob touches the shaft. Check that the flat side of the hole is at 4.2 and that the knob is at 4 above the base."),
              ("The hole is round and not a D.", "The flat side was not cut. Make the small box a hole **before** you group it with the rod. Then make the whole group a hole."),
              ("The pointer shows the wrong place.", "The flat side of your shaft points another way. Move the pointer, or turn it round the knob.")],
    "play": ("Challenge: A knob for cold hands", "Design a knob that is easy to turn with gloves on, or for a person with weak fingers. Would you make it wider, or give it a bar or wings? Keep the same hole."),
}

# ---------- 4. Desk Tray Set ----------
b = Bench()


def tray(key, w, h, x, y, colour, spots, stages, name):
    """One tray with its middle at x, y. spots: the middles of the modules, for the joints at the front and the back. stages: texts of the goals."""
    e = w / 2

    def shell():
        b.part(key + "o", "Box", (w - .4, 79.6, h + 10), (x, y, -5), colour, sets={ROUND: 5}, what=name + ": outside")
        b.part(key + "i", "Box", (w - 6.4, 73.6, h + 20), (x, y, 3), sets={ROUND: 2}, hole=True, what=name + ": inside")
        b.part(key + "k", "Box", (200, 120, 20), (x, y, -20), hole=True, what=name + ": knife under the base")
        b.again(key + "l", at=(x, y, h), what=name + ": knife at the top")
        b.fuse(key + "S", [key + c for c in "oikl"])

    def tabs():
        b.part(key + "t1", "Cylinder", (6, 6, 16), (x + e + 3.5, y, 0), colour, what=name + ": tab, right")
        b.part(key + "n1", "Box", (6, 3, 16), (x + e + 1, y, 0), colour, what=name + ": neck, right")
        for m in spots:
            b.part(f"{key}t{m}", "Cylinder", (6, 6, 16), (x + m, y + 43.5, 0), colour, what=name + ": tab, back")
            b.part(f"{key}n{m}", "Box", (3, 6, 16), (x + m, y + 41, 0), colour, what=name + ": neck, back")

    def blocks():
        b.part(key + "b1", "Box", (9, 12, 20), (x - e + 4.7, y, 0), colour, what=name + ": block, left")
        for m in spots:
            b.part(f"{key}b{m}", "Box", (12, 9, 20), (x + m, y - 35.3, 0), colour, what=name + ": block, front")

    def sockets():
        b.part(key + "c1", "Cylinder", (6.8, 6.8, 17.4), (x - e + 3.5, y, -1), hole=True, what=name + ": socket, left")
        b.part(key + "d1", "Box", (5, 3.8, 17.4), (x - e + 1.5, y, -1), hole=True, what=name + ": socket neck, left")
        for m in spots:
            b.part(f"{key}c{m}", "Cylinder", (6.8, 6.8, 17.4), (x + m, y - 36.5, -1), hole=True, what=name + ": socket, front")
            b.part(f"{key}d{m}", "Box", (3.8, 5, 17.4), (x + m, y - 38.5, -1), hole=True, what=name + ": socket neck, front")

    def join():
        b.fuse(key, [s["key"] for s in b.shapes if s["key"].startswith(key) and s["key"] != key])

    for (text, note, work) in stages:
        with b.goal(text, note, zoom=0.95, way="Top" if work == ["tabs"] else None):
            for one in work:
                {"shell": shell, "tabs": tabs, "blocks": blocks, "sockets": sockets, "join": join}[one]()


b.head("Checkpoint 1: the small tray", "There are no button presses in this project. Work from the drawing and the plan. Compare your design with the picture at each checkpoint. Stuck? The table Check your shapes has every number.")
tray("A", 80, 25, -47, 47, "Orange", [0], [
    ("Build the empty tray: `79.6` × `79.6` and `25` high, with walls and a floor of 3 and round upright edges of 5.", "Hint: use the knife from the Remote Control Stand. Make a rounded box 10 higher than you need. Cut 5 off the bottom and 5 off the top.", ["shell"]),
    ("Add a tab in the middle of the right side and a tab in the middle of the back.", "Hint: a tab is a round rod and a thin box. Its middle is 43.5 from the middle of the tray.", ["tabs"]),
    ("Add a block inside the left wall and a block inside the front wall. They give the sockets enough material. Each block is 20 high.", "Hint: a block is 12 along the wall, and it reaches 9 in from the outside of the wall. So the left block has Width 9 and Depth 12, and the front block has Width 12 and Depth 9. Group the empty tray first, or its inside will cut the blocks away.", ["blocks"]),
    ("Cut the two sockets and group the tray.", "Hint: a socket has the shape of a tab, with 0.4 more on each side. Start it at -1 and stop at 16.4. Its middle is 36.5 from the middle of the tray.", ["sockets", "join"])], "Small tray")
b.head("Checkpoint 2: the long tray")
tray("B", 160, 25, 0, -48, "Blue", [-40, 40], [
    ("Build a tray that is two units wide: `159.6` × `79.6` and `25` high. It has two tabs at the back, two sockets in the front, one tab on the right and one socket on the left.",
     "Hint: the middles of its two units are 40 to the left and 40 to the right of its own middle. All joints go there.", ["shell", "tabs", "blocks", "sockets", "join"])], "Long tray")
b.head("Checkpoint 3: the pen pot")
tray("C", 80, 90, 47, 47, "Green", [0], [
    ("Build a pen pot: the same as the small tray, but `90` high. Keep all joints at the same height as before.", "Hint: only the outside, the inside and the knife at the top change. The joints are the same for every tray. This is why the set works.", ["shell", "tabs", "blocks", "sockets", "join"])], "Pen pot")
b.head("Checkpoint 4: link them")
with b.goal("Save your file. Then link the trays. Type Left / right and Front / back: small tray `-40` and `40`, long tray `0` and `-40`, pen pot `40` and `40`. Every tab that faces another tray should now be inside its socket.", "Hint: the gap between two trays is 0.4, because every tray is 0.4 smaller than its unit. The long tray is in front, and its two tabs go into the other two trays. The middles of two units are always 80 apart.", way="Top"):
    b.place("A", at=(-40, 40, 0))
    b.place("B", at=(0, -40, 0))
    b.place("C", at=(40, 40, 0))
TRAYS = {
    "slug": "desk-tray-set", "title": "Desk Tray Set", "kind": "One joint for many parts", "minutes": 60, "colour": "#b45309", "bench": b, "pieces": 3, "end": "Top",
    "help": "A plan, a drawing and checkpoints", "drawing": ("drawing-tray", "The small tray from above, and its joint four times bigger. All sizes are in mm."),
    "drawing_alt": "A plan of a square tray, 79.6 wide, with a tab on the right and at the back, and a socket on the left and at the front. Next to it, a tab 6 across with a neck 3 wide sits in a socket 6.8 across with a neck 3.8 wide.",
    "summary": "Design trays that link together like puzzle pieces. Plan one joint and one unit, and every new tray fits all the others.",
    "description": "Free advanced 3D design project: plan desk trays with one joint that links them all. A plan, a drawing and checkpoints instead of steps.",
    "alt": "Three 3D desk trays linked together: a long blue tray in front, and a small orange tray and a tall green pen pot behind it.",
    "learn": ["Plan a set of parts round one unit of size", "Design one joint and use it on every part", "Build from a drawing, without steps"],
    "tools": "Box, Rounded edges, Cylinder, Make hole, Duplicate, Group",
    "parts": [["Small tray", "79.6 × 79.6 × 25", "1 unit wide. Tabs: 1 back, 1 right. Sockets: 1 front, 1 left"], ["Long tray", "159.6 × 79.6 × 25", "2 units wide. Tabs: 2 back, 1 right. Sockets: 2 front, 1 left"], ["Pen pot", "79.6 × 79.6 × 90", "1 unit wide, same joints as the small tray"]],
    "before": [("h2", "The rules of the set"),
               ("ul", ["**One unit is 80.** A tray is 1, 2 or 3 units wide. The real size is always 0.4 less, so that two trays do not rub: 80 - 0.4 = 79.6.",
                       "**Tabs** are on the right and at the back. **Sockets** are on the left and in the front. A tab always meets a socket.",
                       "**Joints are in the middle of each unit**, and they all start at the base and have the same height.",
                       "**The trays link from above.** You lower a socket over a tab. After that, the trays cannot slide apart."]),
               ("table", ["Part of the joint", "Size", "Distance from the middle of the unit"],
                [["Tab: round rod", "6 across, 16 high", "43.5"], ["Tab: neck", "3 wide, 6 long, 16 high", "41"], ["Socket: round hole", "6.8 across, from -1 to 16.4", "36.5"], ["Socket: neck", "3.8 wide, 5 long, from -1 to 16.4", "38.5"], ["Block behind the socket", "12 wide, 9 long, 20 high", "35.3"]]),
               ("p", "Wide means along the wall, and long means away from the wall. So Width and Depth change places between the left and right joints and the front and back joints."),
               ("p", "Why 43.5 and 36.5? They add up to 80. When two units are 80 apart, the tab is exactly in the middle of the socket.")],
    "plan": ["Make the small tray first. Test every size on it.", "Build each tray apart from the others, so that they stay separate.", "Keep the joint sizes the same for every tray. Change only the tray.", "Move the trays together at the end."],
    "test": ["Press the pen pot and add 1 to **Left / right**. Press **Export STL**. The message says 1 piece, because the pot now pushes into the tabs of both other trays. So the trays cannot slide apart. Press **Undo**.",
             "Now add 30 to **Above base** and export again. There are 3 pieces, because the pot lifts off freely. Press **Undo**."],
    "print": "Press **Open** and choose the file that you saved before you moved the trays together. They print as they stand. The top of a socket is a short bridge of about 7: a flat part that is printed across a gap. So it should not need supports. Print the small tray twice first and test one joint.",
    "wrong": [("The message says fewer than 3 pieces.", "Two trays touch. Check that their middles are 80 apart and that each tray is 0.4 smaller than its units."),
              ("The blocks are gone.", "The inside of the tray cut them away. Group the empty tray first. Then add the blocks."),
              ("A tab does not meet a socket.", "The joints of a long tray are 40 from its middle, not in its middle.")],
    "play": ("Challenge: Grow the set", "Design one more tray for something that you own, such as a phone, earphones or a stapler. Follow the rules of the set. It should link to your first trays without any changes to them."),
}

# ---------- 5. Your Own Product ----------
b = Bench()


def hook(v, arm):
    """The desk hook lying on its side. arm: the top of the arm (Front / back)."""
    b.part(v + "top", "Box", (56, 5, 30), (23, 27.7, 0), "Orange", what="Top plate")
    b.part(v + "under", "Box", (47, 5, 30), (18.5, -2.7, 0), "Orange", what="Plate under the desk")
    b.part(v + "back", "Box", (5, round(30.2 - arm + 5, 1), 30), (-2.5, round((30.2 + arm - 5) / 2, 1), 0), "Orange", what="Back")
    b.part(v + "arm", "Box", (47, 5, 30), (18.5, round(arm - 2.5, 1), 0), "Orange", what="Arm")
    b.part(v + "lip", "Box", (5, 15, 30), (39.5, round(arm + 2.5, 1), 0), "Orange", what="Lip")
    b.fuse(v + "H", [v + n for n in ("top", "under", "back", "arm", "lip")])


def world(v, x, y):
    """The stand-ins: a piece of the desk, and the headband with its middle at x, y. Then everything stands up."""
    b.part(v + "desk", "Box", (90, 25, 40), (45.2, 12.5, -5), "Brown", what="Stand-in for the desk")
    b.part(v + "band", "Box", (35, 15, 60), (x, y, -15), "Black", sets={ROUND: 6}, what="Stand-in for the headband")
    b.fuse(v + "W")
    b.place(v + "W", turn={"X": 90}, at=(0, 0, 0))


b.head("Version 1")
with b.goal("Version 1 in the test", zoom=0.9, way="Front"):
    hook("a", -29.2)
    world("a", 39.5, -12.9)
V1_ROWS = len(b.rows)
b.head("Version 2")
with b.goal("Version 2, ready to print", zoom=0.95):
    b.delete("aW")
    hook("b", -37.2)
with b.goal("Version 2 in the test", zoom=0.9, way="Front"):
    world("b", 18.5, -29.5)
OWN = {
    "slug": "your-own-product", "title": "Your Own Product", "kind": "From an idea to a tested design", "minutes": 90, "colour": "#9a3412", "bench": b, "pieces": 3, "end": "Front",
    "help": "A checklist and one example",
    "summary": "Find a small problem at home or at school and design something that solves it. You write the brief, draw, measure, build, test and improve.",
    "description": "Free advanced 3D design project: take your own idea from a brief to a tested 3D design, with a checklist, worksheets and an example.",
    "alt": "An orange 3D hook on the edge of a brown desk. A black headband hangs on the arm of the hook, under the desk.",
    "learn": ["Write a short brief and test your design against it", "Plan a model on paper before you build it", "Test, write down the result and improve"],
}


def finish(projects):
    for p in P3.finish(projects):
        for i, s in enumerate(p["steps"]):      # a picture of the finished model follows at once
            s["last"] = i == len(p["steps"]) - 1
    return projects


PROJECTS = finish([DRAWER, REMOTE, KNOB, TRAYS, OWN])

GUIDE = {
    "id": "design-your-own-product", "title": "Design Your Own Product", "level": "Advanced", "pdf": "Design_Your_Own_Product_Advanced.pdf",
    "header": "Design Your Own Product · Advanced", "edition": "First edition, January 2027",
    "doc_title": "Design Your Own Product (Advanced): Measure, design and test a drawer divider, a remote control stand, a knob, a tray set and your own idea in 3D",
    "cover": "Advanced guide: measure real things, design parts that fit them, and take your own idea from a brief to a tested design",
    "for": "Advanced level, after Five Working 3D Models, ages 12 to adult",
    "intro": "Measure real things and design parts that fit them in our free 3D CAD Designer. You start with full steps, and the help gets smaller in each project. At the end, you design a product of your own. For ages 12 and up, and for adults.",
    "contents_note": "Work in order. The help gets smaller each time: two projects with full steps, one with part steps, one with a plan, and one with only a checklist.",
    "contents_heading": "The five projects and the worksheets",
    "menu_blurb": "Advanced: measure, design and test your own ideas", "image": "remote-control-stand", "page_title": "Advanced 3D Design Guide",
    "summary": "Measure real things, design parts that fit them, and take your own idea from a brief to a tested design. With four worksheets to print. Read it online or download the PDF.",
    "related": f"Not ready yet? First try [Five Fun 3D Models]({BASIC}), [Five Useful 3D Models]({MIDDLE}) and [Five Working 3D Models]({WORKING}). The free course [3D Design Basic](../cad-course/index.html) explains the tool and 3D printing. Ready to build? Open the [3D CAD Designer](../tools/3d-designer.html).",
    "after": WORKING,
}


def start_blocks(picture):
    return [
        ("p", f"This guide is for you if you can already build parts that fit together, with a gap that you worked out yourself. If you need that first, go back to [Five Working 3D Models]({WORKING})."),
        ("wide", picture("tool", 0.69, "The 3D CAD Designer with a finished desk tray set in it.")),
        ("h2", "What is new in this guide"),
        ("ul", ["**Your sizes, not ours.** You measure your own drawer, remote control or shaft. The numbers in the steps are an example to compare with.",
                "**Stand-ins.** You build a simple model of the real object and test your design on it before you print.",
                "**Less help each time.** By project 5 you only need a checklist."]),
        ("table", ["Project", "Help that you get"], [[f"{n}. {p['title']}", p["help"]] for n, p in enumerate(PROJECTS, 1)]),
        ("h2", "What you need"),
        ("ul", [f"The [3D CAD Designer]({TOOL}) on a laptop, desktop computer or tablet. All sizes are in millimetres (mm).",
                "A ruler or a tape measure. A calliper is better for small parts. It is a tool that measures the outside and the inside of small things.",
                f"Paper, a pencil and the four [worksheets to print]({SHEETS_PAGE})."]),
        ("h2", "How to measure"),
        ("ul", ["Measure each size three times, in different places.",
                "For a space that your part goes **into**, use the **smallest** number.",
                "For an object that goes **into your part**, use the **largest** number.",
                "Then add or take away the gap: 0.2 on each side for a joint that must hold, 0.4 for a part that must move, and about 1 for an object that you put in and take out every day."]),
        ("h2", "How to use the steps"),
        ("ul", ["Type the settings in the order of the sentence. Press Enter after the last number in each row of boxes. Leave **Keep the proportions** without a tick.",
                "The small text under a step shows the sum. Use the same sum with your own numbers.",
                "**Shapes in your design** lists shapes in the order that you made them. New groups go to the end of the list."]),
        ("tip", f"**Do you want to print your designs?** Read [Is It Ready to Print?]({COURSE}ready-to-print.html) in our free course, [3D Design Basic]({COURSE}index.html). The fits in this guide were checked in the 3D CAD Designer, not on a real printer. Printers are different, so print one small joint first and change the gap if you need to."),
    ]


def own_blocks(p, picture, size, pieces):
    slug = p["slug"]
    shot = {s["text"]: picture(f"{slug}-{s['n']:02d}", 0.85, alt) for s, alt in zip([s for s in p["steps"] if s["do"] == "goal"], (
        "Version 1 of the hook on a piece of desk. The black headband is stuck between the desk and the lip of the hook.",
        "Version 2 of the hook, lying on its side.",
        "Version 2 of the hook on a piece of desk. The black headband lies on the arm, behind the lip."))}
    table = P3.rows({"bench": type("B", (), {"rows": b.rows[V1_ROWS:]})})
    return [
        ("hero", picture(f"{slug}-finished", 1, p["alt"]), "The example product: a hook that holds headphones under a desk"),
        ("h2", "Skills covered"), ("learn", [(a, None, None) for a in p["learn"]]),
        ("p", f"This project has no steps. Work through the six parts of the checklist and fill in the [worksheets]({SHEETS_PAGE}). After the checklist, you can see how one product was designed in the same way."),
        ("h2", "1. Find a problem and write the brief"),
        ("ul", ["☐ Look round your room, your kitchen or your classroom. What falls over, gets lost or is hard to reach?", "☐ Choose a small problem. A good first product has one to three parts and fits on the plate of your printer.",
                "☐ Fill in the **Design brief**. Write down what the product must do and must not do.", "☐ Write three tests. Each test should have a clear answer: yes or no."]),
        ("p", "A brief is a short list of what the product must do. It tells you later if your design is good."),
        ("p", "**Need an idea?** A plant label, a toothbrush holder, a bag clip, a battery tray, a door stop, a holder for a key card, a phone stand for the kitchen."),
        ("tip", "**Keep it safe.** Do not design something that carries a person, holds hot or heavy things, touches food, or is part of anything that plugs into the mains. Small parts are not safe for children under 3."),
        ("h2", "2. Sketch"),
        ("ul", ["☐ Draw at least three quick ideas. They can be ugly. Choose the simplest one that passes your tests.", "☐ Draw it on the **Sketch grid** from the front, from the side and from the top.", "☐ Draw the real object in your sketch too.", "☐ Write a letter next to every size that you need."]),
        ("h2", "3. Measure and work out the sizes"),
        ("ul", ["☐ Measure the real object three times and fill in the **Size table**.", "☐ Use the smallest number for a space, and the largest number for an object.", "☐ Add the gap. Make walls at least 2 thick, and 4 to 5 thick where they carry weight."]),
        ("h2", "4. Build"),
        ("ul", ["☐ Build a stand-in of the real object first.", "☐ List the solid shapes and the cutters that you need.", "☐ Build the part that other parts depend on first.", "☐ Save a new file after each part, such as hook-1 and hook-2."]),
        ("h2", "5. Test"),
        ("ul", ["☐ Put the product and the stand-in together. Look at them from the front, the side and the top.", "☐ Move the object along the path that it takes in real life. Stop at the narrowest place and press **Export STL**.",
                "☐ Count the pieces in the message. Fewer pieces than parts means that something touches.", "☐ Write the result in the **Test record**, even when it is bad."]),
        ("h2", "6. Improve"),
        ("ul", ["☐ Change one thing at a time. Then test again.", "☐ Stop when all three tests in your brief say yes.", "☐ Show it to the person who will use it. Ask what is hard to use.", "☐ Lay the parts flat, delete the stand-ins and export the file."]),
        ("h2", "The example: a headphone hook"),
        ("p", "This is how the same six parts looked for a hook that hangs on the edge of a desk. Your own notes can be just as short."),
        ("table", ["Design brief", "Answer"], [["My product is", "A hook for headphones"], ["Who will use it?", "Someone with a small, full desk"], ["What problem does it solve?", "Headphones take up space on the desk and fall off"],
                                               ["It must", "Fit the desk without screws. Hold the headband. Keep it from sliding off"], ["It must not", "Scratch the desk. Stick out more than 5 in front of it"], ["Three tests", "Does it fit on the desk? Can the headband go in? Does the lip hold it?"]]),
        ("table", ["Size", "Measured", "Gap or wall", "In the model"], [["Thickness of the desk", "25", "0.2 on each side", "Space of 25.4"], ["Width of the headband", "35", "1 on each side", "Arm with 37 of space"], ["Thickness of the headband", "15", "9 to move it in", "Space of 24 above the arm"], ["Lip", "You choose", "–", "10 high"]]),
        ("h2", "Version 1 fails"),
        ("p", "The headband fits on the arm. But can it get there? The ear cups are too big to slide in from the side, so the headband must go in over the lip. In the test, the stand-in moves to the narrowest place, above the lip. The space above the arm is 24 and the lip is 10 high, so only 14 is left. The headband is 15 thick. The message says 2 pieces and not 3: the headband touches the lip."),
        ("end", shot["Version 1 in the test"], "Version 1: the headband cannot pass the lip"),
        ("h2", "Version 2 works"),
        ("p", "Only the space for the headband changes. The back is 8 longer, so the arm and the lip move down by 8. The space above the arm is now 32. Now 32 - 10 = 22 is left above the lip, and a headband of 15 passes easily."),
        ("end", shot["Version 2 in the test"], "Version 2: the headband lies on the arm, and the lip holds it"),
        ("table", ["Version", "What was tested", "What should happen", "What happened", "Change"], [["1", "Headband above the lip", "3 pieces", "2 pieces. It touches", "Arm and lip 8 lower"], ["2", "Headband above the lip", "3 pieces", "3 pieces", "None"], ["2", "Headband on the arm", "3 pieces, behind the lip", "3 pieces, and the lip is in front of it", "None"]]),
        ("h2", "Ready to print"),
        ("p", "The hook lies on its side. The layers then run along the arm, so the arm is much harder to break. It also needs no supports. The real weight test can only be done with a real print: start with a light object and hold your hand under it."),
        ("end", shot["Version 2, ready to print"], "Version 2 on its side", 72),
        ("h2", "Shapes in the example"), ("p", "These are the shapes of version 2, lying on its side, with the two stand-ins. Size is Width × Depth × Height. Position is Left / right, Front / back, Above base. "
                                          f"To stand everything up, group it and turn it by 90 in the X (red) box. The message should then say {size} and {pieces}."),
        ("table", ["What it is", "Shape", "Size (mm)", "Position (mm)", "Colour and settings"], [r[:5] for r in table]),
        ("play", "Now share it", "Give your product a name. Press **Fit to the view** and take a screenshot. Then write three sentences: the problem, your idea, and the best thing that you learned from a test that failed."),
    ]


def project_blocks(p, picture, export, plain):
    slug = p["slug"]
    size, pieces = export
    assert pieces == f"{p['pieces']} separate pieces", (slug, pieces)
    if p is OWN:
        return own_blocks(p, picture, size, pieces)
    out = [("hero", picture(f"{slug}-finished", 1, p["alt"]), "The finished example in the 3D CAD Designer"),
           ("h2", "Skills covered"), ("learn", [(a, None, None) for a in p["learn"]]),
           ("table", ["At a glance", "Details"], [["Help in this project", p["help"]], ["Tools used", p["tools"]], ["Overall size", size.replace(" mm", "") + " mm, put together"], ["Time", f"About {p['minutes']} minutes"]])]
    if p.get("warn"):
        out.append(("tip", p["warn"]))
    out += [*p["before"], ("drawing", picture(p["drawing"][0], 1, p["drawing_alt"]), p["drawing"][1]),
            ("h2", "Parts list for the example"), ("table", ["Part", "Size (mm)", "Important dimensions (mm)"], p["parts"]), ("h2", "Design plan"), ("ul", p["plan"]),
            ("tip", f"**Start with an empty design.** Open the {CAD}. If there are shapes in it already, press **File** and choose **New design**. If the tool asks, press **Yes, continue**.")]
    for s in p["steps"]:
        if s["do"] == "head":
            out.append(("h2", s["title"]))
            if s["text"]:
                out.append(("p", s["text"]))
            continue
        text = words(s)
        what = f"Step {s['n']}: {plain(text)} " + ("The picture shows the result." if s["do"] in ("goal", "look") else "The boxes or buttons to use are framed in orange, beside the 3D view.")
        out.append(("step", s["n"], text, s["note"], picture(f"{slug}-{s['n']:02d}", {"look": 0.62, "goal": 0.85}.get(s["do"], 1), what)))
    out += [("h2", "Test and improve")] + [("p", t) for t in p["test"]]
    out += [("p", f"To check the example, press **Export STL**. The message under the view should say {size} and {pieces}. Your own sizes give other numbers, but the number of pieces should be the same."), ("p", "**To print it:** " + p["print"]),
            ("table", ["What goes wrong", "How to fix it"], [list(r) for r in p["wrong"]]),
            ("h2", "Check your shapes"), ("p", "These are the shapes of the example in the order that they were made. Size is Width × Depth × Height. Position is Left / right, Front / back, Above base."),
            *shape_tables(p),
            ("h2", "The finished example"),
            ("end", picture(f"{slug}-front", 1, f"The finished {p['title'].lower()}. View: {p['end']}."), f"This is how it looks when you choose {p['end']} in the View list"),
            ("play", *p["play"])]
    return out


def shape_tables(p):
    """One table, or one for each tray (project 4)."""
    if p is not TRAYS:
        return P3.shape_tables(p)
    out = []
    for name in ("Small tray", "Long tray", "Pen pot"):
        rows = [[r[0].split(": ")[1].capitalize()] + r[1:5] for r in P3.rows(p) if r[0].startswith(name)]
        out.append(("table", [name, "Shape", "Size (mm)", "Position (mm)", "Colour and settings"], rows))
    return out


def extra_parts(picture):
    """Parts after the projects: (settings of the page, blocks)."""
    page = {"title": "Worksheets to print", "slug": SHEETS_PAGE.removeprefix(GUIDE["id"] + "-").removesuffix(".html"), "label": "Worksheets", "kind": "4 pages to print",
            "summary": "A design brief, a sketch grid, a size table and a test record. Use them for project 5, or for any design of your own.",
            "description": "Free 3D design worksheets to print: a design brief, a 5 mm sketch grid, a size table and a test record. One PDF with four A4 pages."}
    blocks = [("p", f"Print one set for each product that you design. Choose **100%** or **Actual size** in the print window, so that the squares of the sketch grid are exactly 5 mm. You can [download the four worksheets as one PDF](../{SHEETS_PDF})."),
              ("ul", [f"**{s['title']}:** {s['what'][0].lower() + s['what'][1:]}" for s in worksheets4.SHEETS])]
    return [(page, blocks + [("sheet", s, picture(s["slug"], 1.4, s["alt"])) for s in worksheets4.SHEETS])]
