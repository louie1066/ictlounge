Revert for v118 (batch 3 guide upgrades: furniture)
====================================================
v118 rewrote five guides to the knife-sharpening standard: fix-loose-table-leg, re-glue-chair-joint,
tighten-wobbly-chair, assemble-flat-pack-shelves, fix-squeaky-drawer-runner.

This folder holds the v117 versions:
  guides.csv      the whole v117 guides.csv (copy over ../guides.csv to undo the text changes)
  images/         the old diagrams for those five guides (copy into ../images/)

To undo completely:
 1. Copy guides.csv over ../guides.csv.
 2. In ../images/ delete the files starting with the five guide ids, then copy the files from images/ here back in.
 3. Optional: delete scripts/furnlib.py, make_tableleg/chairjoint/wobblychair/shelves/runner_diagrams.py,
    rows_tableleg/chairjoint/wobblychair/shelves/runner.py and the matching *_alts.json. The site does not read them.
 4. Tool icons: v118 added exact-name entries to tool_icons.json (Old blanket, Blanket or cardboard, Wooden cocktail sticks,
    Wax candle or silicone spray). Harmless to leave.
 5. Run: python3 -I generate.py   and   python3 -I generate.py --preview
