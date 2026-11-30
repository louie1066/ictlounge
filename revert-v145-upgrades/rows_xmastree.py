"""v143: new guide decorate-a-christmas-tree (category life-hacks, status blank = draft, like the other Christmas drafts).
Creates the row after the last life-hacks draft, then fills it with rowlib.set_row. Run once; safe to re-run (the row is only created if missing)."""
import csv, io, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row, CSV

GID = "decorate-a-christmas-tree"

raw = CSV.read_bytes().decode("utf-8")
rows = list(csv.reader(io.StringIO(raw, newline="")))
h = rows[0]; ix = {k: i for i, k in enumerate(h)}
if not any(r and r[0] == GID for r in rows):
    last = max(i for i, r in enumerate(rows) if r and r[0] != "id" and r[ix["category"]] == "life-hacks")
    nr = [""] * len(h)
    nr[ix["id"]] = GID; nr[ix["category"]] = "life-hacks"; nr[ix["title"]] = "How to decorate a Christmas tree"
    nr[ix["summary"]] = "x"
    rows.insert(last + 1, nr)
    out = io.StringIO(); csv.writer(out, lineterminator="\r\n").writerows(rows)
    CSV.write_bytes(out.getvalue().encode("utf-8"))
    print("added row", GID)

steps = [
    "Stand the tree in its stand on a flat floor, away from radiators, fires and heaters. Gently push it to check it is straight and does not wobble.",
    "If your tree is real, fill the water bowl in the stand now, and top it up every day so the tree stays fresh. If your tree is artificial, skip this step.",
    "Fluff the branches. Pull each branch away from the pole, then spread its tips out in every direction until the tree looks full and no gaps show.",
    "Lay out all your decorations on a table or sheet, within reach. Choose two or three main colours, so the finished tree looks planned and not random.",
    "Check each string of lights before it goes near the tree. Do not use it if a bulb holder is cracked, a wire is bare or frayed, or the plug is damaged. Throw it away.",
    "Plug each string in at the socket, away from the tree, and check every bulb lights up. If some do not, follow the maker's instructions, or use a different string.",
    "Unplug the string at the socket, then carry it to the tree. Keep all the lights unplugged until the very end.",
    "Tuck the end of the string that is furthest from the plug in at the top of the tree, close to the pole. The plug end will finish at the bottom, near the socket.",
    "Wind the string down and round the tree in loose loops. On some branches, weave the wire in towards the pole and back out to the tip, so the bulbs sit at different depths.",
    "Only if the box says you can join strings, push the next string's plug into the socket on the end of the last one. Never join more strings than the box allows.",
    "Plug the lights in and step back. Squint your eyes: dark patches show where the tree needs more light. Unplug the lights at the socket before you move any wire.",
    "If you are using garland or ribbon, tuck one end in at the top and drape it down the tree in loose loops. Tuck the other end in near the bottom. Skip this step if you are not using any.",
    "Push an ornament hook through the loop on top of a bauble, or loop thin string through it. Hang it over a thick, sturdy part of a branch, not on a thin tip that will bend.",
    "Hang the biggest baubles first, spread evenly all around the tree, high and low. Put a few near the pole, deep inside, and a few near the tips, so the tree has depth.",
    "Add the medium baubles in the biggest gaps, then the small ones in the small gaps. Hang the heaviest baubles on the lower, stronger branches.",
    "Step back a few paces and look at the tree from different sides. Move any baubles that look bunched together or leave a bare patch.",
    "Fit the topper last. Ask someone to hold sturdy steps on a flat floor, then slide the topper down onto the top branch. If it leans, straighten the branch.",
    "Fit the tree skirt, or a large cloth, around the base to hide the stand. If your tree is real, leave a gap so you can still reach the water bowl.",
    "Lay the lead along a wall to the socket, where nobody will walk on it or trip over it.",
    "Plug the lights in. Switch them off at the socket when you leave the room, go out or go to bed.",
]
for i, st in enumerate(steps, 1):
    assert len(st) < 230, (i, len(st))

tools = ["Sturdy step stool or steps", "Indoor Christmas tree lights", "Garland or ribbon", "Baubles and other tree decorations",
         "Ornament hooks or thin string", "Tree topper (star or angel)", "Tree skirt or a large cloth"]
safety = [
    "Keep the lights unplugged at the socket while you put them on the tree, move them or change anything. Plug them in only to test them and at the very end.",
    "Never use a string of lights with a cracked bulb holder, bare or frayed wire, or a damaged plug. Throw it away.",
    "Use only lights made for indoor use that carry the safety mark for your country, and follow the instructions on the box.",
    "Never join more strings of lights than the box allows.",
    "Never plug more into one socket or extension lead than the maximum shown on it.",
    "Do not run a lead under a rug or carpet, or across a doorway where people walk.",
    "Switch the lights off at the socket when you leave the room, go out or go to bed.",
    "Keep the tree well away from radiators, fires and heaters. A dry tree burns very quickly. If the tree is real, keep the stand filled with water.",
    "Use sturdy steps on a flat floor, never a chair. Ask someone to hold the steps, and climb down to move them instead of leaning sideways.",
    "Glass baubles can break and cut. Hang breakable ones out of the reach of young children and pets.",
    "Keep small baubles, hooks and tinsel away from young children and pets, who can swallow them.",
]
trouble = [
    ("The tree leans or wobbles.", "Check the stand is tight on the pole, or that the legs of an artificial tree are fully locked. Move the heaviest baubles to the lower branches on the side that leans."),
    ("Some of the lights do not work.", "Push the plug in fully and check the string is joined to the next one properly. If they still do not light, use a different string. Never use a string with damaged wire."),
    ("The tree looks bare or patchy.", "Fluff the branches again and spread the tips out. Move baubles from crowded parts to bare patches, and hang a few near the pole to fill the depth."),
    ("The baubles keep falling off.", "Hang them on a thicker part of the branch, closer to the pole. Close the ornament hook around the branch, or use a loop of thin string or ribbon."),
    ("The topper leans to one side.", "Take it off and make sure the top branch is straight. Put the topper back on, and tie it to the branch with a piece of soft ribbon if it still leans."),
    ("A glass bauble breaks.", "Keep children and pets away. Wear gloves, pick up the large pieces and wrap them in newspaper, then vacuum the small pieces."),
]
set_row(GID, steps, tools=tools, safety=safety, trouble=trouble, time="About 1 to 2 hours", difficulty="Easy",
        summary="Decorate a Christmas tree in a safe, sensible order: fluff the branches, add the lights, then garland, baubles, the topper and the skirt, so it looks full and balanced.",
        images={3: "3", 5: "5", 9: "9", 10: "10", 11: "11", 13: "13", 14: "14", 17: "17", 20: "20"}, alts_file="xmastree_alts.json", main_alt=True,
        extra={"image": "decorate-a-christmas-tree.svg", "video_url": "https://www.youtube.com/watch?v=B853eQQqIOQ", "video_title": "How To Decorate A Christmas Tree Step-By-Step"})
