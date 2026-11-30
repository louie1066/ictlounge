Revert for v117 (batch 2 guide upgrades)
=========================================
v117 rewrote five guides to the knife-sharpening standard: hang-picture-straight, descale-kettle,
seal-bath-with-silicone, fix-a-squeaky-door-hinge, tighten-a-loose-door-handle.

This folder holds the v116 versions:
  guides.csv      the whole v116 guides.csv (copy over ../guides.csv to undo the text changes)
  images/         the old diagrams for those five guides (copy into ../images/)

To undo completely:
 1. Copy guides.csv over ../guides.csv.
 2. Delete images/<guide-id>-step*.svg for the five guides in ../images/, then copy the files from images/ here back in.
 3. Optional: delete scripts/guidelib.py, rowlib.py, make_*_diagrams.py (picture, kettle, bath, hinge, handle),
    rows_*.py and *_alts.json (picture, kettle, bath, hinge, handle). They are not read by the site.
 4. Tool icons: v117 added images/tools/{scales,steps,kettle,sealant-gun,craft-knife,oil-can}.svg and three
    entries in tool_icons.json (Bathroom scales, Stable steps..., Pliers (to hold the nail)). Harmless to leave.
 5. Run: python3 -I generate.py   and   python3 -I generate.py --preview
