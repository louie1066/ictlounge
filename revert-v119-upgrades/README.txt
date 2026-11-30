Revert for v119 (batch 4 guide upgrades: rest of home repairs)
==============================================================
v119 rewrote five guides to the knife-sharpening standard: sink-plunger, loose-hinge, fix-sticking-drawer,
unstick-window, replace-cabinet-handle.

This folder holds the v118 versions:
  guides.csv      the whole v118 guides.csv (copy over ../guides.csv to undo the text changes)
  images/         the old diagrams for those five guides (copy into ../images/)

To undo completely:
 1. Copy guides.csv over ../guides.csv.
 2. In ../images/ delete the files starting with the five guide ids, then copy the files from images/ here back in.
 3. Optional: delete scripts/repairlib.py, make_sinkplunger/loosehinge/stickingdrawer/unstickwindow/cabinethandle_diagrams.py,
    rows_batch4.py and the matching *_alts.json. The site does not read them.
 4. Tool icons: v119 added drain-snake, sanding-block and dust-mask icons (images/tools, scripts/make_tool_icons.py) and
    exact-name entries in tool_icons.json. Harmless to leave.
 5. Run: python3 -I generate.py   and   python3 -I generate.py --preview
