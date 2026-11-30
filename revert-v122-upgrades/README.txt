Revert for v122 (batch 7: check-tyre-pressure-bike, clean-bike, check-bike-before-ride,
adjust-bike-saddle-height, store-bike-indoors).

To go back to v121:
1. Copy guides.csv from this folder over the one in the site root (tool_icons.json is unchanged in v122).
2. Copy everything in images/ from this folder into the site images/ folder. This restores the old
   diagrams for these five guides and the shared pictures they used
   (bike-parts, bike-tyre-sidewall, bike-presta-nut, bike-clean-order, bike-twist-rock-test).
3. Delete the new v122 images for these five guides that are not in this folder, then run:
   python3 -I generate.py
