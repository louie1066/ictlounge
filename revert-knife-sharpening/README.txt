v108 - Knife sharpening guide rewrite (sharpen-kitchen-knives)

WHAT CHANGED
- guides.csv: only the sharpen-kitchen-knives row. 8 steps became 15 (plain-language wording, parts of the knife,
  angle trick, marker check, grip, test strokes, burr check, flip side, finer side, paper test, steel, store).
  Also changed in that row: tools (+ Felt-tip marker, Sheet of paper), safety, image_alt, step_images,
  step_image_alts, time (20 to 30 minutes), troubleshooting (+2 entries).
- images/: 12 new diagrams, sharpen-kitchen-knives.svg and -step1,2,4,5,6,7,8,10,11,13,14.svg.
  The old -step3.svg is no longer used and was deleted.
- scripts/make_knife_sharpening_diagrams.py (new): draws the diagrams. scripts/knife_alts.json: their alt text.
- Nothing else (CSS, JS, templates, generate.py, sizing) was touched.

TO REVERT
1. Copy revert-knife-sharpening/guides.csv over guides.csv.
2. Delete images/sharpen-kitchen-knives*.svg, then copy the 4 files in revert-knife-sharpening/images/ into images/.
3. Optional: delete scripts/make_knife_sharpening_diagrams.py and scripts/knife_alts.json.
4. Run python3 check.py, then python3 generate.py.
