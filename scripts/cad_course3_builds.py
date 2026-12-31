"""3D Design Advanced: the builds, stage by stage (all sizes in mm). The words round them are in make_cad_course3.py."""
from cad_course2_builds import BASE, ONE, check, same
from cad_steps import Build

T = {}

# Project 1: LED lantern
b = Build("lantern")
b.add("Cylinder", (70, 70, 80), at=(0, 0, 0), colour="Orange", part="Outside")
b.add("Cylinder", (64, 64, 80), at=(0, 0, 3), hole=True, part="Inside")
b.pick().group()
T["lantern-1"] = b.stage(table=True)
b.add("Box", (8, 100, 40), at=(0, 0, 20), hole=True, part="Slot cutter")
b.copy(at=(0, 0, 20), turn=(0, 0, 90))
b.pick(1, 2, by="both <strong>Box (hole)</strong> shapes").group(why="You have a cross that cuts four slots.")
T["lantern-2"] = b.stage(table=True)
b.pick(1).copy(at=(0, 0, 20), turn=(0, 0, 30))
b.copy(at=(0, 0, 20), turn=(0, 0, 60))
b.pick().group()
T["lantern-3"] = b.stage(table=True)

# Project 2: a pair of gears
b = Build("gears")
b.add("Star", (48, 48, 8), at=(-21, 0, 0), points=12, inner=70, colour="Yellow", part="Gear")
b.add("Cylinder", (8.6, 8.6, 20), at=(-21, 0, -5), hole=True, part="Middle hole")
b.add("Cylinder", (6, 6, 12), at=(-10, 0, 7), colour="Red", part="Handle")
b.pick().group()
T["gears-1"] = b.stage(table=True)
b.pick(0).copy(at=(21, 0, 0), turn=(0, 0, 15), colour="Teal")
T["gears-2"] = b.stage(table=True)
b.add("Box", (80, 20, 4), at=(0, -45, 0), round=1, colour="Blue", part="Base")
b.add("Cylinder", (8, 8, 14), at=(-21, -45, 3), colour="Blue", part="Left peg")
b.copy(at=(21, -45, 3))
b.pick(2, 3, 4, by="<strong>Box</strong> and both <strong>Cylinder</strong> shapes").group()
T["gears-3"] = b.stage(table=True)
b.pick(0, by="the <strong>first Group</strong>").set(at=(-21, -45, 4.3))
b.pick(1, by="the <strong>second Group</strong>").set(at=(21, -45, 4.3))
T["gears-4"] = b.stage(table=True)

# Project 3: ball in a cage. The middle of every ball is 20 mm above the plate
b = Build("cage")
b.add("Box", (50, 50, 45), at=(0, 0, 0), colour="Purple", part="Cage")
b.add("Sphere", (47, 47, 47), at=(0, 0, -3.5), hole=True, part="Room for the ball")
b.add("Cylinder", (32, 32, 80), at=(0, 0, -20), hole=True, part="Window, up and down")
b.add("Cylinder", (32, 32, 80), turn=(90, 0, 0), at=(0, 0, 4), hole=True, part="Window, front to back")
b.add("Cylinder", (32, 32, 80), turn=(0, 90, 0), at=(0, 0, 4), hole=True, part="Window, left to right")
b.pick().group()
T["cage-1"] = b.stage(table=True)
b.add("Box", (90, 90, 90), at=(0, 0, -25), colour="Black", part="Big block")
b.add("Sphere", (66, 66, 66), at=(0, 0, -13), hole=True, part="Part to keep")
b.pick(1, 2).group(hole=True, why="This cutter keeps only what is inside the ball.")
b.pick().group()
T["cage-2"] = b.stage(table=True)
b.add("Sphere", (42, 42, 42), at=(0, 0, -1), colour="Yellow", part="Loose ball")
b.add("Box", (60, 60, 10), at=(0, 0, -10), hole=True, part="Flat foot cutter")
b.pick(1, 2).group()
T["cage-3"] = b.stage(table=True)

# Project 4: hinged box, printed open. The hinge line runs from left to right, 16 mm above the plate
b = Build("hinge")
b.add("Box", (70, 40, 16), at=(0, -24.6, 0), colour="Blue", part="Outside")
b.add("Box", (64, 34, 16), at=(0, -24.6, 3), hole=True, part="Inside")
b.pick().group()
b.copy(at=(0, 24.6, 0), colour="Teal")
T["hinge-1"] = b.stage(table=True)
b.add("Cylinder", (8, 8, 12), turn=(0, 90, 0), at=(-20, 0, 12), colour="Blue", part="Knuckle")
b.add("Box", (12, 5.6, 4), at=(-20, -2.8, 12), colour="Blue", part="Arm")
b.add("Wedge", (8, 12, 8), turn=(0, 0, -90), flip=2, at=(-20, -1.6, 4.4), colour="Blue", part="Slope under the arm")
b.pick(2, 3, 4).group()
b.copy(at=(20, -0.8, 4.4))
b.add("Cylinder", (4, 4, 42), turn=(0, 90, 0), at=(0, 0, 14), colour="Blue", part="Rod")
b.pick(0, 2, 3, 4, by="the <strong>first</strong>, <strong>third</strong> and <strong>fourth Group</strong>, and <strong>Cylinder</strong>").group()
T["hinge-2"] = b.stage(table=True)
b.add("Cylinder", (8, 8, 27), turn=(0, 90, 0), at=(0, 0, 12), colour="Teal", part="Knuckle")
b.add("Box", (27, 5.6, 4), at=(0, 2.8, 12), colour="Teal", part="Arm")
b.add("Wedge", (8, 27, 8), turn=(0, 0, 90), flip=2, at=(0, 1.6, 4.4), colour="Teal", part="Slope under the arm")
b.add("Cylinder", (5, 5, 40), turn=(0, 90, 0), at=(0, 0, 13.5), hole=True, part="Hole for the rod")
b.pick(2, 3, 4, 5).group()
b.pick(0, 2, by="the <strong>first</strong> and <strong>third Group</strong>").group()
T["hinge-3"] = b.stage(table=True)
b.pick(1, by="the <strong>second Group</strong>, the lid").set(turn=(180, 0, 0), at=(0, -20.3, 12.2))
T["hinge-4"] = b.stage(table=True)

# Project 5, our example: a finger spinner in one print
b = Build()
b.add("Cylinder", (46, 46, 10), at=(0, 0, 0), colour="Red", part="Ring")
b.add("Cone", (32, 32, 5.1), at=(0, 0, 5), top=80, hole=True, part="Room, upper half")
b.add("Cone", (32, 32, 5.1), flip=2, at=(0, 0, -0.1), top=80, hole=True, part="Room, lower half")
b.pick().group()
b.add("Cone", (31, 31, 5), at=(0, 0, 5), top=80, colour="White", part="Wheel, upper half")
b.add("Cone", (31, 31, 5.1), flip=2, at=(0, 0, 0), top=80, colour="White", part="Wheel, lower half")
b.add("Cylinder", (12, 12, 20), at=(0, 0, -5), hole=True, part="Grip hole")
b.pick(1, 2, 3).group()
T["own"] = b.stage(table=True)


def cuts(label="The holes are cut"):
    return check("cut", label, "Group the holes with the solid shape.")


def loose(n, label):
    return check("pieces", label, f"It should be in {n} separate parts. Two parts touch, or one is missing. Check the places in the table.", **{"is": n})


CHECKS = {
    "lantern-1": [cuts("The lantern is hollow, with a floor"), BASE, same()],
    "lantern-2": [check("part", "Has a cross-shaped cutter: 100 \u00d7 100 \u00d7 40 mm", "Make both slot cutters holes, then group them.", kind="group", hole=True, size=[100, 100, 40]), check("match", "The cutter is in the middle", "Add the slot cutter and press Make hole.", holes=True)],
    "lantern-3": [cuts("The slots are cut"), ONE, BASE, same("There are 12 slots, 30 degrees apart")],
    "gears-1": [check("part", "Has a gear with 12 teeth: 48 mm wide and 8 mm high", "Press Star to add the gear.", kind="star", size=[48, 48, 8]), cuts("The middle hole is cut"), ONE, BASE, same()],
    "gears-2": [check("part", "Has two gears", "Duplicate the gear.", kind="group", min=2), loose(2, "The teeth sit in the gaps and do not touch"), same("The second gear is 42 mm away and turned by 15 degrees")],
    "gears-3": [loose(3, "Is in three separate parts"), BASE, same()],
    "gears-4": [loose(3, "Nothing touches when the gears are on their pegs"), same("Both gears are on the pegs, just above the base")],
    "cage-1": [cuts("The space and the windows are cut"), ONE, BASE, same()],
    "cage-2": [cuts("The corners are cut round"), ONE, BASE, same()],
    "cage-3": [loose(2, "The ball is loose inside the cage"), BASE, same()],
    "hinge-1": [cuts("Both halves are hollow"), loose(2, "Is in two separate parts"), BASE, same()],
    "hinge-2": [loose(2, "The knuckles and the rod are joined to the blue half only"), BASE, same()],
    "hinge-3": [loose(2, "The lid is loose, with a gap round the rod"), BASE, same()],
    "hinge-4": [loose(2, "The closed lid does not touch the box"), same("The lid is upside down on top of the box")],
    "own": [check("shapes", "Uses at least 6 shapes", "Add more shapes. You need at least 6.", min=6), check("pieces", "Has two parts that do not touch", "Leave a gap all round the moving part.", **{"is": 2}), cuts("Has at least one hole that cuts"), BASE, check("overall", "Is no bigger than 150 mm in any direction", "Make it smaller. The most is 150 mm.", max=[150, 150, 150])],
}
