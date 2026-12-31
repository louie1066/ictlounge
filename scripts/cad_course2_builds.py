"""3D Design Intermediate: the builds, stage by stage (all sizes in mm). The words round them are in make_cad_course2.py."""
from cad_steps import Build

T = {}

# Warm-up: a row of pegs
b = Build("pegs")
b.add("Box", (90, 20, 4), at=(0, 0, 0), colour="Blue")
b.add("Cylinder", (8, 8, 12), at=(-36, 0, 3), colour="Orange")
b.copy(at=(-18, 0, 3))
b.again(3, "Each new copy moves by the same 18 mm.")
b.pick().group()
T["pegs"] = b.stage()

# Project 1: pen block
b = Build("penblock")
b.add("Box", (96, 56, 40), at=(0, 0, 0), round=3, colour="Teal")
b.add("Cylinder", (12, 12, 50), at=(-33, -12, 5), hole=True)
T["pen-1"] = b.stage()
b.pick(1).copy(at=(-11, -12, 5))
b.again(2)
T["pen-2"] = b.stage()
b.pick(1, 2, 3, 4, by="all four <strong>Cylinder (hole)</strong> shapes").group(why="Now the row is one cutter.")
b.copy(at=(0, 12, 5))
b.pick().group()
T["pen-3"] = b.stage()

# Project 2: stencil sign
b = Build("sign")
b.add("Box", (120, 50, 3), at=(0, 0, 0), colour="Navy")
b.add("Box", (120, 4, 4), at=(0, 0, 2), colour="Yellow")
b.pick(0, 1).line_up((1, 0), at=(0, -23, 2))
b.add("Box", (120, 4, 4), at=(0, 0, 2), colour="Yellow")
b.pick(0, 2).line_up((1, 2), at=(0, 23, 2))
b.add("Box", (4, 50, 4), at=(0, 0, 2), colour="Yellow")
b.pick(0, 3).line_up((0, 0), at=(-58, 0, 2))
b.add("Box", (4, 50, 4), at=(0, 0, 2), colour="Yellow")
b.pick(0, 4).line_up((0, 2), at=(58, 0, 2))
T["sign-1"] = b.stage()
b.add("Cylinder", (5, 5, 10), at=(-50, 15, -3), hole=True)
b.copy(at=(50, 15, -3))
b.add("Text", text="OPEN", font="stencil", bold=False, letter=20, high=10, at=(0, 0, -3), hole=True)
b.pick().group()
T["sign-2"] = b.stage()

# Project 3: wall hook, lying on its back
b = Build("hook")
b.add("Box", (30, 100, 5), at=(0, 0, 0), round=1, colour="Red")
b.add("Box", (14, 10, 40), at=(0, -10, 3), colour="Red")
b.add("Wedge", (20, 14, 20), turn=(0, 0, 90), at=(0, -24, 4), colour="Orange")
T["hook-1"] = b.stage()
b.add("Cone", (22, 22, 6), flip=2, at=(0, -10, 37), top=50, colour="Yellow")
b.add("Half ball", (22, 22, 11), at=(0, -10, 42.5), colour="Yellow")
T["hook-2"] = b.stage()
b.add("Cylinder", (4.5, 4.5, 12), at=(0, 42, -3), hole=True)
b.add("Cone", (9, 9, 3), flip=2, at=(0, 42, 2.1), top=50, hole=True)
b.pick(5, 6).group(why="This is your screw hole cutter.")
b.copy(at=(0, -42, -3))
b.pick().group()
T["hook-3"] = b.stage()

# Project 4: box with a lid
b = Build("box")
b.add("Box", (80, 60, 40), at=(0, 0, 0), colour="Purple")
b.add("Box", (74, 54, 40), at=(0, 0, 3), hole=True)
b.pick().group()
T["box-1"] = b.stage()
b.add("Box", (80, 60, 3), at=(0, -70, 0), colour="Yellow")
b.add("Box", (73.4, 53.4, 6), at=(0, -70, 2), colour="Yellow")
b.add("Box", (67.4, 47.4, 10), at=(0, -70, 3), hole=True)
b.pick(1, 2, 3).group()
T["box-2"] = b.stage()
b.add("Cylinder", (20, 20, 10), turn=(90, 0, 0), at=(0, -30, 30), hole=True)
b.pick(0, 2, by="the <strong>first Group</strong> (the box) and <strong>Cylinder (hole)</strong>").group()
b.add("Text", text="KEYS", letter=14, high=2, flip=1, at=(0, -70, -1), hole=True)
b.pick(0, 2, by="the <strong>first Group</strong> (the lid) and <strong>Text (hole)</strong>").group()
T["box-3"] = b.stage()

# Mend a tight lid: the lip is as wide as the inside of the box
b = Build()
b.add("Box", (80, 60, 40), at=(0, 0, 0), colour="Purple")
b.add("Box", (74, 54, 40), at=(0, 0, 3), hole=True)
b.pick().group()
b.add("Box", (80, 60, 3), at=(0, 0, 40.5), colour="Yellow")
b.add("Box", (74, 54, 6), at=(0, 0, 35.5), colour="Yellow")
b.pick(1, 2).group()
b.begin()
b.pick(1, by="the <strong>second Group</strong>, the lid").ungroup()
b.pick(2).set(Width=73.4, Depth=53.4)
b.pick(1, 2).group()
T["tight-lid"] = b.stage()

# Project 5, our example: a coin tube with a cap
b = Build()
b.add("Tube", (32, 32, 50), at=(0, 0, 0), wall=3, colour="Green")
b.add("Cylinder", (32, 32, 3), at=(0, 0, 0), colour="Green")
b.pick(0, 1).group()
b.add("Cylinder", (32, 32, 3), at=(45, 0, 0), colour="Orange")
b.add("Tube", (25.4, 25.4, 6), at=(45, 0, 2), wall=2, colour="Orange")
b.pick(1, 2).group()
b.add("Cylinder", (12, 12, 60), turn=(90, 0, 0), at=(0, 0, 20), hole=True)
b.pick(0, 2, by="the <strong>first Group</strong> (the tube) and <strong>Cylinder 2 (hole)</strong>").group()
T["own"] = b.stage()


def check(what, label, fail, **more):
    return {"type": what, "label": label, "fail": fail, **more}


ONE = check("pieces", "Is all one piece", "Move the shapes so they overlap a little.")
TWO = check("pieces", "Is in two separate parts", "The two parts must not touch. Check their places in the steps.", **{"is": 2})
BASE = check("on_base", "Sits flat on the plate", "Select everything, group it and press Drop.")


def same(label="Every size and place is right"):
    return check("match", label, "Compare your design with the steps.")


CHECKS = {
    "pegs": [check("part", "Has 5 pegs: 8 mm wide and 12 mm high", "Press Duplicate to add more pegs. You need 5.", kind="cylinder", size=[8, 8, 12], min=5), ONE, same("The pegs are 18 mm apart")],
    "pen-1": [check("part", "Has a block: 96 \u00d7 56 \u00d7 40 mm, with rounded edges", "Press Box to add the block.", kind="box", size=[96, 56, 40], round=3), check("match", "The first hole is in the right place", "Add a cylinder and press Make hole.", holes=True)],
    "pen-2": [check("part", "Has 4 holes: 12 mm wide", "Press Duplicate to add more holes. You need 4.", kind="cylinder", hole=True, size=[12, 12, 50], min=4), check("match", "The holes are 22 mm apart", "Press Duplicate to copy the hole.", holes=True)],
    "pen-3": [check("part", "Has 8 holes", "Copy the row of holes, so there are two rows.", kind="cylinder", hole=True, min=8), check("cut", "The holes are cut", "Group the holes with the block."), BASE, same()],
    "sign-1": [check("part", "Has a board: 120 \u00d7 50 \u00d7 3 mm", "Press Box to add the board.", kind="box", size=[120, 50, 3]), check("shapes", "Has a frame made of 4 strips", "The frame needs 4 strips.", min=5), ONE, same("The frame follows the edges of the board")],
    "sign-2": [check("words", "Has your own words", "Press Text to add your words."), check("cut", "The letters are cut right through", "Make the text a hole, then group everything.", kind="text"), check("part", "Has 2 holes to hang it up", "Add a hole near each top corner.", kind="cylinder", hole=True, min=2),
               check("pieces", "The sign is one piece, and no part of a letter falls out", "Use the Stencil font and turn Bold off. Do the letters touch the frame? Make the Letter height smaller."), BASE, check("overall", "The sign has the right size", "It should be 120 \u00d7 50 \u00d7 6 mm.", size=[120, 50, 6])],
    "hook-1": [check("part", "Has a back plate: 30 \u00d7 100 \u00d7 5 mm", "Press Box to add the plate.", kind="box", size=[30, 100, 5]), check("part", "Has a wedge that is turned by 90 degrees", "Press Wedge to add the brace.", kind="wedge", size=[20, 14, 20], turn=[None, None, 90]), ONE, same()],
    "hook-2": [check("part", "Has a cone and a half ball at the end of the arm", "Add the cone and the half ball.", kind="dome", size=[22, 22, 11]), ONE, same("The cone is upside down, with the half ball on top of it")],
    "hook-3": [check("cut", "The screw holes are cut", "Group the cutters with the hook."), check("part", "Has 2 screw holes", "Duplicate the cutter for the second hole.", kind="cylinder", hole=True, min=2), ONE, BASE, same()],
    "box-1": [check("cut", "The box is hollow, with a floor", "Make the inside a hole and group it with the box.", kind="box", middle=True, floor=3), BASE, same()],
    "box-2": [TWO, check("part", "The lip is 73.4 \u00d7 53.4 mm", "Add the lip of the lid.", kind="box", size=[73.4, 53.4, 6]), BASE, same()],
    "box-3": [check("words", "Has your own words", "Press Text to add a label."), check("cut", "The words are cut into the lid", "Make the text a hole and group it with the lid.", kind="text"), check("cut", "The box has a round notch", "Make the cylinder a hole and group it with the box.", kind="cylinder"), TWO, BASE],
    "tight-lid": [check("pieces", "The lid does not touch the box", "The lip is still too wide.", **{"is": 2}), check("part", "The lip is 73.4 \u00d7 53.4 mm", "Change the lip, not the top of the lid.", kind="box", size=[73.4, 53.4, 6]), same()],
    "own": [TWO, check("shapes", "Uses at least 5 shapes", "Add more shapes. You need at least 5.", min=5), check("cut", "Has at least one hole that cuts", "Add a shape, press Make hole, then group it with a solid shape."), BASE, check("thick", "Every solid shape is at least 2 mm thick", "Make the thin parts thicker.", min=2), check("overall", "Is no bigger than 150 mm in any direction", "Make it smaller. The most is 150 mm.", max=[150, 150, 150])],
}
