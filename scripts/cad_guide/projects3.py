"""The five projects of the guide "Five 3D Models That Work" (Advanced). The steps are made with bench.py: a routine shape with all its
settings is one step, and every new or difficult action is a step of its own. All sizes are in mm. Use it with:
  shots.py SHOTS --guide=3   then   motion3.py SHOTS (fits and moving parts)   and   build.py SHOTS --guide=3"""
from bench import AXES, Bench, words      # noqa: F401  (used by shots.py and build.py as P.AXES and P.words)
from projects import COURSE, TOOL

BASIC, MIDDLE = "five-3d-models.html", "five-useful-3d-models.html"
CAD = f"[3D CAD Designer]({TOOL})"
WALL, TOP, IN = "Wall thickness (mm)", "Width of the top (%)", "Inner size (%)"
SAVE = "Press **Save** now and keep this file. The parts are laid out ready to print, before you put them together."


# ---------- 1. Slot-Together Plant Stand ----------
b = Bench()
b.head("Make the first leg", "Both legs start as the same board with an arch, so you build it once. The board lies flat on the plate. This is also the best way to print it.")
b.part("board", "Box", (90, 50, 5), (-50, -28, 0), "Green", note="Width is the length of the leg, and Depth is its height when it stands up.", what="Leg")
b.part("arch", "Cylinder", (60, 30, 20), (-50, -53, -5), hole=True, note="A cylinder 60 wide and 30 deep is an oval. Its middle is on the bottom edge of the board (-28 - 25 = -53), so it cuts an arch 15 high.", what="Arch")
b.fuse("A", note="The leg now has two feet. Two feet stand better on a bumpy table than one long edge.")
b.again("B", at=(-50, 28, 0), note="This is the second leg. Copy it before you cut the slots, because the slots are different.", what="Second leg")
b.head("Cut the slots", "Each leg gets a slot that goes halfway. The slots hook into each other, like the cardboard dividers in a box of glasses. The leg is 5 thick. This joint should be snug, so the gap is only 0.2 on each side: 5 + 0.2 + 0.2 = 5.4 wide.")
b.part("slotA", "Box", (5.4, 30.2, 20), (-50, -13.1, -5), hole=True, note="The top edge of the leg is at -3. Half of 50 is 25, and 0.2 extra makes the slot 25.2 deep. So it runs from -28.2 to 2, which sticks out past the edge. Its middle is (-28.2 + 2) ÷ 2 = -13.1.", what="Slot in the top edge")
b.fuse("A1", ["A", "slotA"], note="The first leg has a slot in its **top** edge.")
b.part("slotB", "Box", (5.4, 30.2, 20), (-50, 13.1, -5), hole=True, note="The same slot, mirrored: -13.1 becomes 13.1.", what="Slot in the bottom edge")
b.fuse("B1", ["B", "slotB"], note="The second leg has a slot in its **bottom** edge. If both slots were at the top, the legs could not cross.")
b.head("Make the top", "The top has a rim, so a pot cannot slide off. Two grooves underneath sit on the legs and stop them from turning.")
b.part("disc", "Cylinder", (96, 96, 6), (52, 0, 0), "Brown", what="Top")
b.part("rim", "Tube", (96, 96, 5), (52, 0, 5), "Brown", sets={WALL: 3}, note="It starts at 5 and the top is 6 high, so the two shapes overlap by 1. Inside the rim there is 96 - 3 - 3 = 90 for the pot.", what="Rim")
b.part("g1", "Box", (90.8, 5.4, 8), (52, 0, -5), hole=True, note="The leg is 90 long, so the groove is 90.8: a gap of 0.4 at each end. It reaches from -5 to 3, so it cuts 3 deep and leaves 3 of the top above it.", what="Groove")
b.again("g2", turn={"Z": 90}, at=(52, 0, -5), note="The second groove crosses the first one.", what="Groove across")
b.fuse("top", ["disc", "rim", "g1", "g2"])
b.look("These are the three parts. " + SAVE)
b.view("Below", "Check the cross under the top. The legs fit in here.", focus="top")
b.head("Put it together", "Now test the joint on the screen. This is free, and a print takes hours.")
b.place("A1", turn={"X": 90}, at=(0, 0, 0), note="The leg stands up, with its slot at the top.")
b.place("B1", turn={"X": 90, "Z": 90}, at=(0, 0, 0), note="This leg crosses the first one. Its slot points down.")
b.place("top", at=(0, 0, 47.2), note="The legs are 50 high and the groove is 3 deep: 50 - 3 = 47. The extra 0.2 keeps the parts separate on the screen.")
b.look("Your plant stand is ready.")
STAND = {
    "slug": "plant-stand", "title": "Slot-Together Plant Stand", "kind": "An interlocking joint", "minutes": 25, "colour": "#2b6a3c", "bench": b, "pieces": 3, "drawing": ("drawing-stand", "Dimensioned drawing of the two legs, lying flat. All sizes are in mm."),
    "drawing_alt": "A technical drawing of two boards, each 90 wide and 50 high with an arch 60 wide and 15 high. Leg A has a slot 5.4 wide and 25.2 deep in the middle of its top edge. Leg B has the same slot in its bottom edge.",
    "summary": "Make a stand for a small plant pot from three flat parts that lock together without glue or screws.",
    "description": "Free advanced 3D design project: plan a plant stand from a drawing and cut an interlocking joint. {n} steps with real screenshots.",
    "alt": "A 3D plant stand. Two green boards with arched feet cross in the middle and hold up a round brown top with a low rim.",
    "learn": ["Plan a model from a dimensioned drawing", "Cut two slots that lock into each other", "Work out a snug clearance"],
    "tools": "Box, Cylinder, Tube, Turn, Duplicate, Make hole, Group, View list",
    "parts": [["Leg A", "90 × 50 × 5", "Slot 5.4 wide and 25.2 deep in the top edge"], ["Leg B", "90 × 50 × 5", "The same slot in the bottom edge"], ["Top", "96 across, 10 high", "Rim 3 wide, two grooves 90.8 × 5.4 and 3 deep"]],
    "plan": ["Build one leg with its arch and copy it. The legs are then sure to match.", "Cut a different slot in each leg.", "Make the top last. Its grooves depend on the length and the thickness of the legs.", "Stand the legs up, cross them and lower the top onto them."],
    "test": ["In the **View** list, choose **Front**, then **Right**. Both legs should touch the plate, and the top should be level."],
    "print": "Open the file that you saved before you put the parts together. All three parts lie flat, so they need no supports. Flat boards are also strong, because the layers run along the leg and not across it.",
    "wrong": [("The message says 1 or 2 pieces.", "Two parts touch. Check that both slots are 5.4 wide and 30.2 long, and that the top is at 47.2."),
              ("The top is too low or too high.", "The legs must stand on the plate. Type `0` in **Above base** for both of them."),
              ("The printed joint is too tight.", "Printers are different. Make both slots 0.2 wider and print the legs again. If the top is tight, make its grooves wider too.")],
    "play": ("Challenge: A stand for your plant", "Measure a real plant pot or saucer. Redesign the stand so that the pot fits inside the rim, and make it twice as high. What must you change so that tall legs do not wobble?"),
}

# ---------- 2. Sliding-Lid Battery Box ----------
b = Bench()
b.head("Make the lid", "The lid has sloping sides: it is wider at the bottom than at the top. This shape is called a dovetail. The box holds on to the slopes, so the lid can slide but it cannot lift off.")
b.part("lidbox", "Box", (52.6, 40, 4), (30, 0, 0), "Yellow", note="The lid will slide from left to right, so its long side is the Width.", what="Lid")
b.part("w1", "Wedge", (6, 60, 6), (30, 18, -1), turn={"Z": 90}, flip=["Up / down"], hole=True, note="The wedge is as wide as it is high, so its slope is 45 degrees. Printers can make a 45 degree slope without supports. Flip puts the slope on the lower side.", what="Slope cutter")
b.again("w2", turn={"Z": -90}, at=(30, -18, -1), note="Turn it the other way and mirror its place: 18 becomes -18.", what="Slope cutter")
b.fuse("lid", note="The lid is 40 deep at the bottom. Each slope goes in by 4, the same as the height, so the top is 40 - 4 - 4 = 32 deep.")
b.head("Turn a copy into the channel", "The box needs a channel with the same slopes. Do not build it again. A slightly bigger copy of the lid is the perfect cutter.")
b.again("channel", size=(60, 41.2, 4), at=(-35, 0, 54.2), hole=True, what="Channel (copy of the lid)",
        note="Why 1.2 deeper? The lid needs a gap of 0.4 on each side. It also floats 0.2 above the floor, and on a 45 degree slope, 0.2 up uses 0.2 of the side gap. So each side needs 0.4 + 0.2 = 0.6, and two sides need 1.2.")
b.head("Make six battery holes", "An AA battery is 14.5 across and 50.5 long. Each hole is 14.5 + 0.4 + 0.4 = 15.3 wide.")
b.part("h1", "Cylinder", (15.3, 15.3, 52), (-57.5, -8.75, 3), hole=True, note="The floor of the box is 3 thick. The hole reaches up to 55, just inside the channel. If it were longer, it would damage the slopes above it.", what="Battery hole")
b.again("h2", at=(-40, -8.75, 3), note="The middles are 17.5 apart, so the wall between two holes is 17.5 - 15.3 = 2.2.", what="Battery hole")
b.again("h3", note="Duplicate repeats the last move, so the third hole is in the right place at once.", what="Battery hole")
b.fuse("row", ["h1", "h2", "h3"], note="Three holes are now one row.")
b.again("row2", at=(-40, 8.75, 3), note="The second row is 17.5 behind the first one: from -8.75 to 8.75.", what="Second row of holes")
b.head("Add the box and cut it", "All the cutters are in place. Now build the solid part round them.")
b.part("block", "Box", (56, 46, 58), (-40, 0, 0), "Blue", sets={"Rounded edges (mm)": 2}, note="The channel is 41.2 deep, so the walls beside it are (46 - 41.2) ÷ 2 = 2.4 thick. The channel sticks out 0.2 at the top, so it cuts cleanly.", what="Box")
b.fuse("box", ["channel", "row", "row2", "block"], note="The first Group is the lid. It must stay a separate part.")
b.head("Add a grip", "Three small grooves stop your finger from slipping when you push the lid.")
b.part("r1", "Box", (2, 16, 4), (44, 0, 3), hole=True, note="The lid is 4 high and the groove starts at 3, so it is only 1 deep.", what="Grip groove")
b.again("r2", at=(48, 0, 3), what="Grip groove")
b.again("r3", what="Grip groove")
b.fuse("lid2", ["lid", "r1", "r2", "r3"])
b.look("These are the two parts. " + SAVE)
b.head("Put it together and test the slide")
b.place("lid2", at=(-38.3, 0, 54.4), note="The floor of the channel is at 54.2, and 0.2 more lets the lid slide. The channel starts at -65, so a lid 52.6 long with its middle at -38.3 leaves a gap of 0.4 there.")
b.view("Right", "You are looking into the open end of the channel. Look for the thin gap all the way round the lid.", focus="lid2", zoom=0.95)
b.place("lid2", at=(-8.3, 0, 54.4), note="The lid moves 30 to the right: -38.3 + 30 = -8.3. Only Left / right has changed, so it slides straight.")
b.look("Your battery box is ready.")
BATTERY = {
    "slug": "battery-box", "title": "Sliding-Lid Battery Box", "kind": "A lid that slides", "minutes": 30, "colour": "#1f5fa8", "bench": b, "pieces": 2, "end": "Right",
    "summary": "Store six AA batteries in a box with a lid that slides in a channel and cannot fall off when you turn the box over.",
    "description": "Free advanced 3D design project: build a battery box with a dovetail sliding lid. {n} steps with real screenshots.",
    "alt": "A blue 3D battery box with a yellow lid that is half open. You can see round battery holes in the open part.",
    "learn": ["Make a dovetail: a lid that slides but does not lift", "Turn a copy of one part into the cutter for the other part", "Work out a clearance on a slope"],
    "tools": "Box, Wedge, Cylinder, Turn, Flip, Duplicate, Make hole, Group, View list",
    "parts": [["Box", "56 × 46 × 58", "Six holes 15.3 across, channel 41.2 deep at its floor"], ["Lid", "52.6 × 40 × 4", "40 deep at the bottom, 32 at the top, 45 degree slopes"]],
    "plan": ["Make the lid first, because the channel is a bigger copy of it.", "Place the channel and the six holes as cutters.", "Build the box round the cutters and cut everything at once.", "Add the grip to the lid last. If you added it earlier, the channel would get it too."],
    "test": ["Press the lid and type different numbers in **Left / right**, between `-38.3` and `20`. The lid should slide without touching the box.", "Now type `-38.3` in Left / right and `55.4` in **Above base**, which is 1 too high. The slopes of the lid go into the box, so a real lid cannot lift off. To go back to the finished model, type `-8.3` in Left / right and `54.4` in Above base."],
    "print": "Open the file that you saved before you put the parts together. Both parts print as they stand. The slopes in the channel lean in by 45 degrees, so they need no supports.",
    "wrong": [("The message says 1 piece.", "The lid touches the box. Check that the channel is 41.2 deep and that the lid is at 54.4 above the base."),
              ("The battery holes are missing or cut through the top rim.", "Check that the holes are 52 high and start at 3."),
              ("The printed lid is too loose and slides out.", "Make the lid 0.2 deeper, so 40.2. Change it in small amounts, because both slopes get closer.")],
    "play": ("Challenge: Click!", "The lid stays in by friction only. Design something small that holds it shut, such as a bump and a dent that click together. How big can the bump be before the lid cannot pass it?"),
}

# ---------- 3. Twist-Lock Pot ----------
b = Bench()
b.head("Build the pot", "The pot has a body, a narrower neck and two small blocks that stick out of the neck. The blocks are called lugs. They hold the lid down.")
b.part("pot", "Cylinder", (54, 54, 38), (-35, 0, 0), "Teal", what="Body")
b.part("neck", "Cylinder", (42, 42, 11), (-35, 0, 37), "Teal", note="It overlaps the body by 1, so 10 of it stands above the body.", what="Neck")
b.part("lugs", "Box", (46, 6, 3), (-35, 0, 42), "Teal", note="One bar makes two lugs. It is 46 long and the neck is 42 across, so 2 sticks out at each end. The hollow will cut away the middle.", what="Lugs")
b.part("mark", "Box", (4, 58, 3), (-35, 0, 33), "Red", note="This bar makes two marks, one at the front and one at the back. They show you how to put the lid on.", what="Marks")
b.head("Hollow it in three stages", "The inside is wide at the bottom and narrow at the neck. A sudden step between them would be a flat ceiling in the air, and that is hard to print. A cone joins them with a slope.")
b.part("cav", "Cylinder", (48, 48, 24), (-35, 0, 3), hole=True, note="The floor is 3 thick, and the wall is (54 - 48) ÷ 2 = 3 thick. This cutter is hidden inside the solid, so you only see its handles. Check its numbers.", what="Wide hollow")
b.part("cone", "Cone", (48, 48, 6), (-35, 0, 26.5), sets={TOP: 75}, hole=True, note="75% of 48 is 36, the width of the neck hole. Each side goes in by (48 - 36) ÷ 2 = 6, and the cone is 6 high, so the slope is 45 degrees. It starts 0.5 lower than the top of the wide hollow, so the two cutters overlap.", what="Sloping hollow")
b.part("bore", "Cylinder", (36, 36, 40), (-35, 0, 20), hole=True, note="It goes up through the neck. The wall of the neck is (42 - 36) ÷ 2 = 3 thick.", what="Neck hole")
b.fuse("POT", note="The hollow cuts the two bars as well. Only the lugs and the marks are left of them.")
b.head("Build the lid", "A star with many short points makes a good grip for your fingers.")
b.part("lid", "Star", (58, 58, 14), (35, 0, 0), "Orange", sets={"Points": 24, IN: 92}, note="Between two points the lid is 58 × 92% = 53.4 across. You need this number to check the wall later.", what="Lid")
b.part("mark2", "Box", (4, 62, 3), (35, 0, 10.5), "Red", note="These are the marks of the lid. They are above the space for the neck, so the bar stays inside the solid top.", what="Marks")
b.head("Cut the lock", "The lock has three cutters: a space for the neck, a way in for the lugs, and a groove where the lugs can turn.")
b.part("sock", "Cylinder", (42.8, 42.8, 11.4), (35, 0, -1), hole=True, note="The neck is 42, and 0.4 on each side makes 42.8. The cutter reaches up to 10.4, because the neck is 10 high.", what="Space for the neck")
b.part("entry", "Box", (47.2, 6.8, 5), (35, 0, -1), hole=True, note="The lugs are 6 wide, so the way in is 6 + 0.4 + 0.4 = 6.8. It stops inside the groove.", what="Way in for the lugs")
b.part("groove", "Cylinder", (47.2, 47.2, 3.8), (35, 0, 3.4), hole=True, what="Groove",
       note="The corners of a lug are 23.2 from the middle. Add 0.4 and double it: 47.2 across. The lugs are 3 high, so the groove is 3 + 0.4 + 0.4 = 3.8 high. The wall outside it is (53.4 - 47.2) ÷ 2 = 3.1 thick.")
b.fuse("LID", ["lid", "mark2", "sock", "entry", "groove"])
b.look("These are the two parts. " + SAVE)
b.view("Below", "Look into the lid. The two gaps in the ring are the way in for the lugs. The groove is hidden behind the ring.", focus="LID")
b.head("Put the lid on and lock it")
b.place("LID", at=(-35, 0, 38.2), note="The body is 38 high, and 0.2 keeps the parts separate. The marks on the lid are above the marks on the pot: this is the open position.")
b.place("LID", turn={"Z": 90}, note="A quarter turn. The lugs are now over the solid part of the ring, so the lid is locked. Its marks have moved to the sides.")
b.look("Your pot is ready.")
POT = {
    "slug": "twist-lock-pot", "title": "Twist-Lock Pot", "kind": "A lid that turns and locks", "minutes": 35, "colour": "#0b6570", "bench": b, "pieces": 2,
    "summary": "Make a small pot for screws, beads or pins. Push the lid on, give it a quarter turn and it locks.",
    "description": "Free advanced 3D design project: build a pot with a twist-lock lid, lugs and a hidden groove. {n} steps with real screenshots.",
    "alt": "A round teal 3D pot with an orange lid. The lid has 24 points round its edge for grip, and there are small red marks on the lid and on the pot.",
    "learn": ["Design a twist lock with lugs and a groove", "Build one shape from many solids and cutters", "Use slopes so that a hollow prints without supports"],
    "tools": "Cylinder, Box, Cone, Star, Width of the top, Points, Inner size, Make hole, Group, Turn, View list",
    "parts": [["Pot", "54 across, 48 high", "Neck 42 across, two lugs 2 long, 6 wide and 3 high"], ["Lid", "58 across, 14 high", "Space for the neck 42.8 across, groove 47.2 across and 3.8 high"]],
    "plan": ["Build all the solid shapes of the pot, then all its cutters, and group once.", "Build the lid in the same order. Every size in the lock comes from the neck or the lugs of the pot.", "Lower the lid with the marks in line, then turn it."],
    "test": ["Press the lid. In **Turn (degrees)**, type `0`, `30`, `60` and `90` in the **Z (blue)** box. The lid should turn freely at each angle.", "Leave it at `90` and type `39.2` in **Above base**, which is 1 too high. The ring of the lid goes into the lugs, so the lock holds. Type `38.2` again."],
    "print": "Open the file that you saved before you put the parts together. Press the lid, type `180` in the **X (red)** Turn box and press **Drop**. The lid now lies on its flat top. The lugs and the ring stick out by about 2, which is short, so they should not need supports.",
    "wrong": [("The message says 1 piece.", "The lid touches the pot. Check the groove first: 47.2 across, 3.8 high and 3.4 above the base."),
              ("The lid does not go down over the lugs.", "The way in must point to the left and right, like the lugs. Check that it is 47.2 wide and 6.8 deep."),
              ("The printed lid is hard to turn.", "Make the groove 0.2 higher and 0.4 wider, and print the lid again. The pot can stay the same.")],
    "play": ("Challenge: Know when it is locked", "This lid can turn past the locked position. Change the design so that it stops after exactly a quarter turn. Where could you leave some material in the groove?"),
}

# ---------- 4. Photo Frame with a Fold-Out Leg ----------
b = Bench()
b.head("Make the back panel", "The back panel slides into the frame, like the lid of the Battery Box. So you make the panel first and use a copy of it as a cutter.")
b.part("panel", "Box", (60, 97.6, 3), (30, 0, 0), "Yellow", what="Back panel")
b.part("e1", "Wedge", (5, 110, 5), (58.5, 0, -1), flip=["Up / down"], hole=True, note="It cuts a 45 degree slope along the right side.", what="Slope cutter")
b.again("e2", flip=["Left / right"], at=(1.5, 0, -1), note="The middle of the panel is at 30. The first cutter is 28.5 to the right of it, so this one is 28.5 to the left: 30 - 28.5 = 1.5.", what="Slope cutter")
b.fuse("back")
b.head("Cut the frame", "The frame lies on its front. From the front to the back it has a window, a pocket for the photo and a channel for the panel.")
b.again("chan", size=(61.2, 110, 3), at=(-45, 10, 3.2), hole=True, note="It is 1.2 wider than the panel, for the same reason as in the Battery Box. From front to back it goes from -45 to 65. That is past the top edge of the frame at 53, so the panel can slide in from the top.", what="Channel (copy of the panel)")
b.part("frame", "Box", (74, 106, 6), (-45, 0, 0), "Blue", what="Frame")
b.part("win", "Box", (46, 78, 20), (-45, 0, -5), hole=True, what="Window")
b.part("pock", "Box", (54.8, 86.8, 5), (-45, 0, 2), hole=True, note="A mini instant photo is 54 × 86. With 0.4 on each side, that is 54.8 × 86.8. The pocket is bigger than the window, so a rim 2 thick holds the photo at the front.", what="Photo pocket")
b.fuse("FRAME", ["chan", "frame", "win", "pock"])
b.head("Add the hinge to the panel", "The leg will turn round a rod 5 thick. Two posts hold the rod above the panel, so the leg has space to turn.")
b.part("post", "Box", (5, 8, 9), (21.1, 3, 2), "Yellow", note="The leg is 12 wide. With a gap of 0.4 on each side, the space between the posts must be 12.8. So the middle of each post is 12.8 ÷ 2 + 5 ÷ 2 = 8.9 from the middle of the panel.", what="Post")
b.again("post2", at=(38.9, 3, 2), note="30 + 8.9 = 38.9.", what="Post")
b.part("rod", "Cylinder", (5, 5, 20), (30, 3, 6), "Yellow", turn={"Y": 90}, note="The middle of the rod is at 6 + 2.5 = 8.5. The panel is 3 thick, so the rod is 5.5 above the panel. Remember this number.", what="Rod")
b.fuse("BACK", ["back", "post", "post2", "rod"])
b.head("Make the leg with a snap hinge", "The leg lies on its side. Then every printed layer is a complete C, and the clip can bend without breaking. If it stood up, the layers could split apart.")
b.part("clip", "Cylinder", (10.2, 10.2, 12), (80, 35, 0), "Red", note="This is the outside of the clip. Its edge is 5.1 from the middle and the rod is 5.5 above the panel, so there is a gap of 0.4 under it.", what="Clip")
b.part("arm", "Box", (4, 58.4, 12), (80, 5.8, 0), "Red", note="The leg starts in the middle of the clip, at 35, and goes 58.4 towards the front.", what="Leg")
b.part("heel", "Box", (4, 7.5, 12), (80, 38.75, 0), "Red", note="This short heel is the stop. When the leg is 30 degrees open, the heel meets the panel and the leg cannot open any further.", what="Heel")
b.part("hh", "Cylinder", (5.8, 5.8, 20), (80, 35, -5), hole=True, note="The rod is 5, and 0.4 on each side makes 5.8. The leg can turn freely.", what="Hole for the rod")
b.part("op", "Box", (10, 4.4, 20), (85, 35, -5), hole=True, note="This is the snap. The way in is 4.4 but the rod is 5, so the clip must open by 0.6 to let it in. Then it springs back and holds the rod.", what="Snap opening")
b.fuse("LEG", ["clip", "arm", "heel", "hh", "op"])
b.look("These are the three parts. " + SAVE)
b.head("Put it together")
b.place("BACK", at=(-45, 4.2, 3.4), note="The channel starts at 3.2, and 0.2 more lets the panel slide. A real photo goes in first, with the picture facing down.")
b.place("LEG", turn={"X": -90, "Y": 90, "Z": -90}, at=(-45, -18.2, 7.3), note="Three turns lay the leg along the panel, with the snap opening facing the panel. This is the closed position. The middle of the clip is now exactly on the middle of the rod.")
b.view("Left", "Look along the rod. The clip goes round it with a small gap.", focus="LEG", zoom=1.2)
b.place("LEG", turn={"Y": 60}, at=(-45, -14.7, 6.5), note="90 - 60 = 30, so the leg is 30 degrees open. The tool turns a shape round its own middle and not round the rod. That is why the position changes too.")
b.view("Left", "The heel has reached the panel. The leg stops here.", focus="LEG", zoom=1.2)
b.head("Stand it up")
b.fuse("ALL", note="Now the three parts turn together. They are still separate parts inside the group, because they do not touch.")
b.place("ALL", turn={"X": 104.5, "Z": 180}, at=(0, 0, 0), note="90 stands the frame up, and 14.5 more leans it back until the leg reaches the plate. The 180 turns its front towards you.")
b.view("Right", "The frame and the tip of the leg both stand on the plate.", zoom=0.95)
b.look("Your photo frame is ready.")
FRAME = {
    "slug": "photo-frame", "title": "Photo Frame with a Fold-Out Leg", "kind": "A snap-fit hinge", "minutes": 45, "colour": "#7a3e9d", "bench": b, "pieces": 3, "zoom": 0.9, "end": "Right", "drawing": ("drawing-hinge", "The hinge from the side, closed and open. All sizes are in mm."),
    "drawing_alt": "Two drawings of the hinge from the side. In the first, the leg is parallel to the panel, and the middle of the rod is 5.5 above the panel. In the second, the leg is 30 degrees open, and the heel touches the panel.",
    "summary": "Frame a mini instant photo. The back panel slides in, and a leg snaps onto a hinge and folds out to hold the frame up.",
    "description": "Free advanced 3D design project: build a photo frame with a sliding back and a snap-fit hinge. {n} steps with real screenshots.",
    "alt": "A blue 3D photo frame that leans back on a red leg. A yellow panel closes the back of the frame.",
    "learn": ["Design a snap-fit hinge", "Build in a stop, so a part opens to an exact angle", "Choose a print direction that makes a part strong"],
    "tools": "Box, Wedge, Cylinder, Flip, Turn on three axes, Duplicate, Make hole, Group, View list",
    "parts": [["Frame", "74 × 106 × 6", "Window 46 × 78, photo pocket 54.8 × 86.8, channel 61.2 wide"], ["Back panel", "60 × 97.6 × 11", "3 thick, with a rod 5 thick between two posts"], ["Leg", "65.9 long, 12 wide", "Clip 10.2 across, hole 5.8, snap opening 4.4, heel 7.5"]],
    "plan": ["Make the back panel first, because the frame needs a bigger copy of it as a cutter.", "Cut the frame.", "Add the hinge posts and the rod to the panel. Do this after the copy, or the cutter would have posts too.", "Make the leg on its side, next to the other parts.", "Slide, snap and open the parts, then stand the frame up."],
    "test": ["Look at the frame from the **Right** view. It should lean back by about 15 degrees and stand on two places: its own bottom edge and the tip of the leg.",
             "Check the stop with numbers. In the drawing, the heel is 7.5 long and the leg is 2 thick on each side of its middle. At 30 degrees the end of the heel is 7.5 × 0.5 + 2 × 0.87 = 5.49 below the middle of the rod. The panel is 5.5 below it. So the heel stops just as it gets there."],
    "print": "Open the file that you saved before you put the parts together. All the parts lie in the best direction. The rod is a short bridge, which means that it is printed across the gap between the posts. It should not need supports, but its underside can be a little rough.",
    "wrong": [("The message does not say 3 separate pieces.", "Press **Undo** until the parts are loose again. Then check the numbers in the two steps that place the leg."),
              ("The leg snaps when you push it on.", "Check that it was printed on its side. If it was, make the snap opening 4.6, so the clip bends less."),
              ("The clip falls off the rod.", "The opening is too wide. Make it 4.2.")],
    "play": ("Challenge: Landscape or portrait?", "This frame stands on its short side only. Design a back panel that can hold the frame both ways. You could add a second rod or move the hinge. Which way should the leg point each time?"),
}

# ---------- 5. Marble Dispenser ----------
b = Bench()
X = -70
b.head("Base: the solid shapes", "The base does three jobs. It holds the tower, guides the slider and lets the marble roll out. Its top lock is a smaller copy of the lock on the Twist-Lock Pot.")
b.part("body", "Box", (46, 84, 48), (X, 0, 0), "Navy", what="Base")
b.part("neck", "Cylinder", (24, 24, 9), (X, 2, 47), "Navy", note="It overlaps the base by 1, so 8 stands above it. The hole for the marbles will be 18, so the wall is (24 - 18) ÷ 2 = 3.", what="Neck")
b.part("lugs", "Box", (28, 5, 3), (X, 2, 51), "Navy", note="28 - 24 = 4, so each lug sticks out by 2.", what="Lugs")
b.head("Base: the path of the marble", "A marble is about 16 across. The slider is 16 high too, so it carries one marble and no more.")
b.part("chan", "Box", (26.8, 84, 16.8), (X, -4, 28), hole=True, note="The slider is 26 wide and 16 high. With 0.4 all round, the channel is 26.8 × 16.8. Its roof is at 44.8, so 48 - 44.8 = 3.2 is left above it.", what="Channel for the slider")
b.part("bore", "Cylinder", (18, 18, 20), (X, 2, 40), hole=True, note="The marble drops from the tower into the channel here. The hole is 18 wide, so there is 1 on each side of the marble.", what="Way in")
b.part("exit", "Cylinder", (18, 18, 20), (X, -22, 10), hole=True, note="The way out is 24 nearer to the front: 2 - 24 = -22. So the slider must move 24.", what="Way out")
b.part("ramp", "Box", (20, 40, 17), (X, -33, 1.4), turn={"X": 10}, hole=True, note="A box that is turned by 10 degrees cuts a sloping tunnel, and the marble rolls out by itself. At the front edge the floor of the tunnel is 3 above the plate. The tray will need this number.", what="Ramp")
b.head("Base: the joint for the tray", "The tray will hook into the base like a piece of a jigsaw puzzle. A narrow neck with a round head cannot pull out. So you build the slots open at the bottom, and the base goes down over the tray.")
b.part("s1", "Box", (4.4, 12, 11.4), (X - 16.5, -40, -1), hole=True, note="This joint should be snug, as in the Plant Stand. So the gap is 0.2 on each side: 4 + 0.2 + 0.2 = 4.4.", what="Slot")
b.part("s1h", "Cylinder", (8.4, 8.4, 11.4), (X - 16.5, -34, -1), hole=True, note="8 + 0.2 + 0.2 = 8.4. The slot is 10.4 high, because the hook is 10 high.", what="Round end of the slot")
b.fuse("key", ["s1", "s1h"])
b.again("key2", at=(X + 16.5, -37.9, -1), note="-70 - 16.5 = -86.5 on the left, and -70 + 16.5 = -53.5 on the right. The slot goes from -46 to -29.8, so the middle of the whole group is -37.9.", what="Second slot")
b.fuse("BASE", note="Everything is cut at once. Only the base is on the plate, so **All** is safe here.")
b.head("Slider", "The slider has one pocket. Push it in, and a marble drops into the pocket. Pull it out, and the marble falls down the way out.")
b.part("slide", "Box", (26, 79, 16), (-25, 0, 0), "Yellow", what="Slider")
b.part("pocket", "Cylinder", (18, 18, 30), (-25, 4.5, -5), hole=True, note="Inside the base, the middle of the slider will be at -2.5 and the way in is at 2. So the pocket is 2 - (-2.5) = 4.5 behind the middle.", what="Pocket")
b.part("knob", "Cylinder", (14, 14, 10), (-25, -43.5, 1), "Red", turn={"X": 90}, what="Knob")
b.fuse("SLIDER", ["slide", "pocket", "knob"], note="Behind the pocket there is a long solid part. It closes the way in while the slider is out, so the next marble has to wait.")
b.head("Tower: the tube and the hinge", "The tower holds the marbles in one line, so they cannot get stuck side by side. At the top it has the same hinge rod as the Photo Frame.")
b.part("tube", "Cylinder", (36, 36, 95), (70, 0, 0), "Teal", what="Tower")
b.part("post", "Box", (5, 15, 10), (61.1, 19.5, 85), "Teal", note="70 - 8.9 = 61.1. The posts are 12.8 apart, as on the Photo Frame.", what="Hinge post")
b.part("slope", "Wedge", (12, 5, 12), (61.1, 21, 73.5), "Teal", turn={"Z": -90}, flip=["Up / down"], note="A post that sticks out in the air cannot be printed. This wedge holds it up with a 45 degree slope.", what="Slope under the post")
b.fuse("arm", ["post", "slope"])
b.again("arm2", at=(78.9, 19.5, 73.5), what="Second hinge post")
b.part("rod", "Cylinder", (5, 5, 20), (70, 23.5, 90.6), "Teal", turn={"Y": 90}, note="Its middle is at 90.6 + 2.5 = 93.1. The lid will lie on the top of the tower, so the rod is a little lower than the top.", what="Rod")
b.head("Tower: the hole and the lock", "The space for the neck, the way in and the groove are like those in the lid of the Twist-Lock Pot, but smaller.")
b.part("tb", "Cylinder", (18, 18, 120), (70, 0, -10), hole=True, what="Hole for the marbles")
b.part("so", "Cylinder", (24.8, 24.8, 9.2), (70, 0, -1), hole=True, note="24 + 0.4 + 0.4 = 24.8. It reaches up to 8.2. The tower will stand 0.2 above the base and the neck is 8 high, so there is a gap of 0.4 above the neck.", what="Space for the neck")
b.part("co", "Cone", (24, 24, 3), (70, 0, 8), sets={TOP: 75}, hole=True, note="75% of 24 is 18. Each side goes in by 3 and the cone is 3 high: 45 degrees again.", what="Slope above the neck")
b.part("en", "Box", (5.8, 29.4, 4), (70, 0, -1), hole=True, note="The way in goes from front to back here, but the lugs go from left to right. So the tower goes on a quarter turn round, and the hinge is at the back when it is locked.", what="Way in for the lugs")
b.part("gr", "Cylinder", (29.4, 29.4, 3.8), (70, 0, 2.4), hole=True, note="The corners of the lugs are 14.2 from the middle. With a gap of 0.5, a little more than usual, that is 14.7, so 29.4 across. The wall outside is (36 - 29.4) ÷ 2 = 3.3 thick.", what="Groove")
b.part("wi", "Box", (6, 60, 45), (70, 0, 25), sets={"Rounded edges (mm)": 2.5}, hole=True, note="This window goes right through, so you can count the marbles. It is 6 wide, and a marble of 16 cannot fall out.", what="Window")
b.fuse("TOWER", ["tube", "arm", "arm2", "rod", "tb", "so", "co", "en", "gr", "wi"], note="**All** selects every shape on the plate. The base and the slider are finished, so take them out of the selection first.")
b.head("Lid", "The lid is a disc with a snap clip, as on the leg of the Photo Frame. This time the clip opens downwards, so you push the lid on from above.")
b.part("disc", "Cylinder", (36, 36, 3), (70, -70, 7.2), "Orange", note="It floats for now. The clip under it needs the space: 7.2 + 3 = 10.2, the height of the clip.", what="Lid")
b.part("tab", "Box", (12, 10, 3), (70, -90, 7.2), "Orange", note="This is a tab for your finger.", what="Finger tab")
b.part("la", "Box", (12, 13, 3), (70, -53, 7.2), "Orange", note="It joins the disc to the clip.", what="Bar")
b.part("ring", "Cylinder", (10.2, 10.2, 12), (70, -46.5, 0), "Orange", turn={"Y": 90}, note="The rod is 23.5 behind the middle of the tower, so the clip is 23.5 behind the middle of the lid: -70 + 23.5 = -46.5.", what="Clip")
b.part("rh", "Cylinder", (5.8, 5.8, 20), (70, -46.5, 2.2), turn={"Y": 90}, hole=True, note="(10.2 - 5.8) ÷ 2 = 2.2, so the hole is in the middle of the clip.", what="Hole for the rod")
b.part("ro", "Box", (20, 4.4, 10.1), (70, -46.5, -5), hole=True, note="The snap opening: 4.4 for a rod of 5.", what="Snap opening")
b.fuse("LID", ["disc", "tab", "la", "ring", "rh", "ro"])
b.head("Tray", "The tray catches the marble. It is open at the back, where the ramp ends.")
b.part("tray", "Box", (46, 50, 16), (20, 0, 0), "Green", what="Tray")
b.part("tin", "Box", (40, 50, 20), (20, 3, 3), hole=True, note="The floor is 3 thick, the same height as the end of the ramp. The marble rolls across without a step.", what="Inside of the tray")
b.fuse("t", ["tray", "tin"], note="Cut the tray first and add the hooks afterwards. In one group, the cutter would also cut the hooks.")
b.part("t1", "Box", (4, 20, 10), (3.5, 24, 0), "Green", note="20 - 16.5 = 3.5. It lies 11 along the floor of the tray, so the joint is strong.", what="Hook")
b.part("t1h", "Cylinder", (8, 8, 10), (3.5, 33.4, 0), "Green", what="Round head")
b.fuse("k", ["t1", "t1h"])
b.again("k2", at=(36.5, 25.7, 0), what="Second hook")
b.fuse("TRAY", ["t", "k", "k2"])
b.look("These are the five parts. " + SAVE)
b.head("Put it together", "Work from the bottom to the top.")
b.place("TRAY", at=(X, -61.2, 0), note="The heads of the hooks are now inside the round ends of the slots. A real base goes down over the hooks.")
b.view("Below", "Look at the two hooks. There is a thin gap all round each one.", focus="TRAY", zoom=0.9)
b.place("SLIDER", at=(X, -7, 28.4), note="The floor of the channel is at 28, and 0.4 is the gap. The pocket is now under the way in.")
b.place("TOWER", turn={"Z": 90}, at=(X - 4.5, 2, 48.2), note="The tower goes on with its hinge at the side, so the lugs can pass through the way in. The hinge makes the tower longer on one side, so its middle is 4.5 away from the middle of the tube.")
b.place("TOWER", turn={"Z": 0}, at=(X, 6.5, 48.2), note="A quarter turn locks the tower. The hinge is at the back: 2 + 4.5 = 6.5.")
b.place("LID", at=(X, 3.8, 136.7), note="The clip is round the rod, and the lid lies 0.2 above the tower. This is the closed position.")
b.head("Test the moving parts")
b.place("SLIDER", at=(X, -31, 28.4), note="Pull the slider out by 24: -7 - 24 = -31. The pocket is now above the way out.")
b.place("SLIDER", at=(X, -7, 28.4), note="Push it back in for the next marble.")
b.place("LID", turn={"X": -90}, at=(X, 25.7, 136.2), note="The lid is open. As with the photo frame, the position changes because the tool turns a shape round its own middle.")
b.look("Your marble dispenser is ready.")
MARBLE = {
    "slug": "marble-dispenser", "title": "Marble Dispenser", "kind": "Everything together", "minutes": 80, "colour": "#3a4a9a", "bench": b, "pieces": 5, "zoom": 0.8, "drawing": ("drawing-marble", "The base cut in half, seen from the side, with the slider pushed in. All sizes are in mm."),
    "drawing_alt": "A side view of the base cut in half. Marbles stand in a line in the tower. One marble is in the pocket of the slider. The way out is 24 nearer to the front, above a ramp that slopes 10 degrees down to the front.",
    "summary": "Build a machine that gives you exactly one marble each time you pull the slider. It has five parts and uses every joint in this guide.",
    "description": "Free advanced 3D design project: build a five-part marble dispenser with a slider, a twist lock and a hinge. {n} steps with real screenshots.",
    "alt": "A 3D marble dispenser. A teal tower with a tall window and an open orange lid stands on a navy base. A yellow slider with a red knob and a green tray are at the front.",
    "learn": ["Plan a machine with five parts", "Reuse joints from earlier projects in new sizes", "Work out how far a part must move"],
    "tools": "Box, Cylinder, Cone, Wedge, Turn, Flip, Duplicate, Make hole, groups inside groups, Group, View list",
    "parts": [["Base", "46 × 84 × 56", "Channel 26.8 × 16.8, two holes 18 across and 24 apart, ramp at 10 degrees"], ["Slider", "26 × 88 × 16", "Pocket 18 across, with a knob"], ["Tower", "36 × 45 × 95.6", "Hole 18 across, twist lock, hinge rod 5 thick"], ["Lid", "36 × 53.6 × 9.7", "3 thick, clip with a hole of 5.8 and an opening of 4.4"], ["Tray", "46 × 62.4 × 16", "Floor 3 thick, two hooks 8 across"]],
    "plan": ["Start with the base, because all the other parts fit into it or onto it.", "Make the slider, the tower, the lid and the tray next to it, one at a time. Finish and group each part before you start the next one.",
             "From the Plant Stand you use the snug joint (tray), from the Battery Box the slider, from the Twist-Lock Pot the lugs and the groove (tower), and from the Photo Frame the snap hinge (lid).", "Put the parts together from the bottom to the top and test every movement."],
    "warn": "**Marbles are small.** Keep them away from children under 3 and from pets, because they can choke on them.",
    "test": ["Press the slider and type numbers between `-7` and `-31` in **Front / back**. It should move without touching the base. At `-7` the pocket is under the tower, and at `-31` it is above the way out. Type `-7` at the end.",
             "Add a **Sphere** with a size of `16` × `16` × `16` and put it at -70, -22, 10. This is a marble that has just fallen down the way out. Press **Export STL**. The message should say 6 separate pieces, so the marble does not touch anything. Then press the sphere and press **Delete**."],
    "print": "Open the file that you saved before you put the parts together. The base, the slider, the tower and the tray print as they stand. Press the lid, type `180` in the **X (red)** Turn box and press **Drop**, so that it lies on its flat side. Turn on supports for the knob of the slider and for the roof of the channel in the base. The roof is a bridge: a flat part that is printed across a gap, here 26.8 wide.",
    "wrong": [("The message does not say 5 separate pieces.", "Two parts touch, or a part is missing. Look at each part from the **Below** and **Right** views and compare its position with the steps."),
              ("The whole tower is solid, or a part disappeared.", "A cutter was in the wrong group. Press **Undo** until the parts of the tower are loose, and group them again from the list."),
              ("A real marble gets stuck.", "Measure it. This design is for marbles of up to 16.5. For bigger ones, the holes, the pocket and the slider must grow too.")],
    "play": ("Challenge: Your own dispenser", "Choose something else that is round, such as wooden beads or table tennis balls. Measure it and write down which sizes depend on it before you change anything. Can you also add a stop, so that the slider cannot come all the way out?"),
}


def finish(projects):
    for p in projects:
        n = 0
        p["steps"] = p["bench"].steps
        for s in p["steps"]:
            if s["do"] != "head":
                n += 1
                s["n"] = n
        p["count"] = n
        p["description"] = p["description"].format(n=n)
    return projects


PROJECTS = finish([STAND, BATTERY, POT, FRAME, MARBLE])

GUIDE = {
    "id": "five-working-3d-models", "title": "Five Working 3D Models", "level": "Advanced", "pdf": "Five_Working_3D_Models_Advanced.pdf",
    "header": "Five Working 3D Models · Advanced", "edition": "First edition, January 2027",
    "doc_title": "Five Working 3D Models (Advanced): Build a plant stand, a battery box, a twist-lock pot, a photo frame and a marble dispenser in 3D",
    "cover": "Advanced guide: build parts that slide, turn, snap and lock together with the 3D CAD Designer",
    "for": "Advanced level, after the intermediate guide, ages 12 to adult",
    "intro": "Build a plant stand, a battery box, a twist-lock pot, a photo frame and a marble dispenser in our free 3D CAD Designer. This is an advanced guide about parts that slide, turn, snap and lock together. For ages 12 and up, and for adults.",
    "contents_note": "The projects go from easiest to hardest. Project 5 uses the joints from the first four, so it is best to work in order. Each project starts from an empty design.",
    "menu_blurb": "Advanced: five objects with joints that work", "image": "marble-dispenser", "page_title": "Advanced 3D Modelling Guide",
    "summary": "Build five objects with parts that slide, turn, snap and lock. Learn to plan joints and work out clearances. Read it online or download the PDF.",
    "related": f"Not ready yet? Start with the basic guide, [Five Fun 3D Models]({BASIC}), or the intermediate guide, [Five Useful 3D Models]({MIDDLE}). The free course [3D Design Basic](../cad-course/index.html) explains the tool and 3D printing. Ready to build? Open the [3D CAD Designer](../tools/3d-designer.html). Ready to design for yourself? Go on to [Design Your Own Product](design-your-own-product.html).",
    "after": MIDDLE,
}


def start_blocks(picture):
    return [
        ("p", f"This guide is for you if you can already type exact sizes, line up parts, cut holes, hollow a shape and repeat a cut. These skills are not explained again here. If you need them, go back to the intermediate guide, [Five Useful 3D Models]({MIDDLE}), or the basic guide, [Five Fun 3D Models]({BASIC})."),
        ("wide", picture("tool", 0.69, "The 3D CAD Designer with a finished marble dispenser in it.")),
        ("h2", "What is new in this guide"),
        ("ul", ["**Assemblies:** every project has two to five separate parts that fit together.",
                "**Joints:** parts lock with slots, slide in a channel, turn in a groove or snap onto a rod.",
                "**Clearance with a reason:** you work out every gap yourself. A joint that must hold gets 0.2 mm on each side. A part that must move gets 0.4 mm.",
                "**Design for printing:** you choose slopes and print directions, so that parts are strong and need few supports."]),
        ("h2", "How to use this guide"),
        ("ul", [f"Open [computelounge.com/tools/3d-designer.html]({TOOL}) on a laptop, desktop computer or tablet. All sizes are in millimetres (mm).",
                "A routine shape is one step: add it, then type all its settings in the order of the sentence. Press Enter after the last number in each row of boxes.",
                "Leave **Keep the proportions** without a tick. If you do not see the Position boxes, press **Position and turn**.",
                "Each step that depends on another part shows the sum. Read it, because you need these sums when you change a design.",
                "**Shapes in your design** lists shapes in the order that you made them. New groups go to the end of the list.",
                "Made a mistake? Press **Undo**. To start the next project, press **File** and choose **New design**."]),
        ("tip", f"**Do you want to print your models?** Read [Is It Ready to Print?]({COURSE}ready-to-print.html) in our free course, [3D Design Basic]({COURSE}index.html). The fits in this guide were checked in the 3D CAD Designer, not on a real printer. Printers are different, so print one small joint first and change the gap if you need to."),
    ]


def rows(p):
    """Check your shapes: every shape in the order that you made it."""
    num, out = (lambda v: f"{v:g}"), []
    for what, shape, size, at, colour, turn, sets, flip, hole, section in p["bench"].rows:
        more = (["Hole"] if hole else [colour] if colour else []) + [f"{k.split(' (')[0]} {num(v)}{'%' if '%' in k else ''}" for k, v in sets.items()] + [f"Turn {a} {num(v)}" for a, v in turn.items()] + ["Flip " + f.lower() for f in flip]
        out.append([what, shape, " × ".join(map(num, size)) if size else "As copied", ", ".join(map(num, at)) if at else "Same move again", ", ".join(more) or "–", section])
    return out


def shape_tables(p):
    """One table, or one for each part when the list is too long for a page (project 5)."""
    names, every = ["What it is", "Shape", "Size (mm)", "Position (mm)", "Colour and settings"], rows(p)
    if len(every) < 26:
        return [("table", names, [r[:5] for r in every])]
    parts = list(dict.fromkeys(r[5] for r in every))
    return [b for part in parts for b in (("table", [part] + names[1:], [r[:5] for r in every if r[5] == part]),)]


def project_blocks(p, picture, export, plain):
    slug = p["slug"]
    size, pieces = export
    assert pieces == f"{p['pieces']} separate pieces", (slug, pieces)
    out = [("hero", picture(f"{slug}-finished", 1, p["alt"]), "The finished model in the 3D CAD Designer"),
           ("h2", "Skills covered"), ("learn", [(a, None, None) for a in p["learn"]]),
           ("table", ["At a glance", "Details"], [["Tools used", p["tools"]], ["Number of parts", str(p["pieces"])], ["Overall size", size.replace(" mm", "") + " mm, put together"], ["Time", f"About {p['minutes']} minutes"]])]
    if p.get("warn"):
        out.append(("tip", p["warn"]))
    out += [("h2", "Parts list"), ("table", ["Part", "Size (mm)", "Important dimensions (mm)"], p["parts"]), ("h2", "Design plan"), ("ul", p["plan"])]
    if p.get("drawing"):
        out.append(("drawing", picture(p["drawing"][0], 1, p["drawing_alt"]), p["drawing"][1]))
    out.append(("tip", f"**Start with an empty design.** Open the {CAD}. If there are shapes in it already, press **File** and choose **New design**. If the tool asks, press **Yes, continue**."))
    for s in p["steps"]:
        if s["do"] == "head":
            out.append(("h2", s["title"]))
            if s["text"]:
                out.append(("p", s["text"]))
            continue
        text = words(s)
        what = f"Step {s['n']}: {plain(text)} The {'whole model' if s['do'] == 'look' else 'boxes or buttons to use are framed in orange, beside the 3D view'}."
        out.append(("step", s["n"], text, s["note"], picture(f"{slug}-{s['n']:02d}", 0.62 if s["do"] == "look" else 1, what)))
    out += [("h2", "Test and improve")] + [("p", t) for t in p["test"]]
    out += [("p", f"Press **Export STL**. The message under the view should say {size} and {pieces}."), ("p", "**To print it:** " + p["print"]),
            ("table", ["What goes wrong", "How to fix it"], [list(r) for r in p["wrong"]]),
            ("h2", "Check your shapes"), ("p", "These are the shapes in the order that you made them. Size is Width × Depth × Height. Position is Left / right, Front / back, Above base."),
            *shape_tables(p),
            ("h2", "Your finished model"),
            ("end", picture(f"{slug}-front", 1, f"The finished {p['title'].lower()}. View: {p.get('end', 'Front')}."), f"This is how it looks when you choose {p.get('end', 'Front')} in the View list"),
            ("play", *p["play"])]
    return out
