v109 - Bug hotel guide rewrite (make-a-bug-hotel)

WHAT CHANGED
- guides.csv: only the make-a-bug-hotel row. 8 steps became 10, in plain language with the reason for each step.
  Also in that row: tools (more specific, + Safety glasses, Bark and twigs, Bricks or a shelf, Chicken wire), safety,
  image_alt, step_images, step_image_alts, troubleshooting (+ birds pulling the filling out).
- images/: 7 new diagrams: make-a-bug-hotel.svg and -step1,2,4,6,9,10.svg. The old -step7.svg is no longer used and was deleted.
- scripts/make_bug_hotel_diagrams.py (new) draws them; scripts/bug_alts.json holds their alt text.
- Nothing else (CSS, JS, templates, generate.py, sizing) was touched.

TO REVERT
1. Copy revert-bug-hotel/guides.csv over guides.csv.  (Note: this file also contains the v108 knife row as it was in v108, i.e. before the bug hotel change. If you want to keep the knife changes, only restore the make-a-bug-hotel row.)
2. Delete images/make-a-bug-hotel*.svg, then copy the 3 files in revert-bug-hotel/images/ into images/.
3. Optional: delete scripts/make_bug_hotel_diagrams.py and scripts/bug_alts.json.
4. Run python3 check.py, then python3 generate.py.
