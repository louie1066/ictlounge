Revert for v120 (batch 5: patch-nail-hole, fix-squeaky-floorboard, fix-running-toilet,
check-car-tyre-tread-depth, parallel-park-a-car).

To go back to v119:
1. Copy guides.csv from this folder over the one in the site root.
2. Copy everything in images/ from this folder into the site images/ folder
   (this restores the old diagrams, including isolation-valve-on-off.svg if present).
3. Delete the new v120 images for these five guides (their names start with the guide id)
   that are not in this folder, then run: python3 -I generate.py
Also revert tool_icons.json (Eye protection, Drill with a small drill bit, or a screwdriver).
