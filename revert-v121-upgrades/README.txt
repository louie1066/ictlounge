Revert for v121 (batch 6: adjust-bike-brakes, adjust-bike-gears, lubricate-bike-chain,
change-bike-inner-tube, lock-bike-securely).

To go back to v120:
1. Copy guides.csv from this folder over the one in the site root.
2. Copy everything in images/ from this folder into the site images/ folder. This restores the old
   diagrams for these five guides and the shared bike-*.svg pictures they used
   (bike-pad-wear, bike-barrel-adjuster, bike-pad-centring, bike-lube-zones).
3. Delete the new v121 images for these five guides that are not in this folder, then run:
   python3 -I generate.py
Also revert tool_icons.json (three exact names added: inner tube, spanner or Allen key, chain lubricant).
